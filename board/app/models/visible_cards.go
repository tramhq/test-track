package models

import (
	"github.com/tramhq/tram/db"
)

// VisibleCard pairs current card and board data with one account's pin state.
type VisibleCard struct {
	Card
	BoardName string
	Pinned    bool
}

// A pin follows the card, but never grants access to it. Reuse the same
// membership join for opening a card, listing cards and changing pins.
const accessibleCards = `
	FROM cards c
	JOIN boards b ON b.id = c.board_id
	JOIN memberships m ON m.board_id = b.id AND m.account_id = $1`

const cardDetails = `
	SELECT c.id, c.board_id, c.title, c.body, b.name, p.id IS NOT NULL` +
	accessibleCards + `
	LEFT JOIN pins p ON p.card_id = c.id AND p.account_id = m.account_id`

func scanVisibleCard(row db.Scanner) (VisibleCard, error) {
	var c VisibleCard
	err := row.Scan(&c.ID, &c.BoardID, &c.Title, &c.Body, &c.BoardName, &c.Pinned)
	return c, err
}

func ListCards(ctx db.Context, accountID string, pinsOnly bool) ([]VisibleCard, error) {
	query := cardDetails + ` ORDER BY b.name, c.title, c.id`
	if pinsOnly {
		query = cardDetails + ` WHERE p.id IS NOT NULL ORDER BY p.id DESC`
	}
	rows, err := ctx.DB().QueryContext(ctx, query, accountID)
	if err != nil {
		return nil, err
	}
	return db.Collect(rows, scanVisibleCard)
}

func OpenCard(ctx db.Context, accountID string, cardID int64) (VisibleCard, error) {
	return scanVisibleCard(ctx.DB().QueryRowContext(ctx, cardDetails+` WHERE c.id = $2`, accountID, cardID))
}

// SetPinned checks access inside the write, including for old forms submitted
// after a card moved. The unique index makes concurrent saves idempotent.
func SetPinned(ctx db.Context, accountID string, cardID int64, pinned bool) error {
	const target = `SELECT c.id` + accessibleCards + ` WHERE c.id = $2`
	query := `DELETE FROM pins WHERE account_id = $1 AND card_id IN (` + target + `)`
	if pinned {
		query = `INSERT INTO pins (account_id, card_id)
			SELECT $1, c.id` + accessibleCards + ` WHERE c.id = $2
			ON CONFLICT (account_id, card_id) DO NOTHING`
	}
	result, err := ctx.DB().ExecContext(ctx, query, accountID, cardID)
	if err != nil {
		return err
	}
	n, err := result.RowsAffected()
	if err != nil || n != 0 {
		return err
	}
	// An allowed retry succeeds. Inaccessible and missing cards both give 404.
	var id int64
	return ctx.DB().QueryRowContext(ctx, target, accountID, cardID).Scan(&id)
}
