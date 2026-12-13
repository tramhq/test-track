package models

import "github.com/tramhq/tram/db"

// CardSummary holds just the fields used in a list and its change check.
type CardSummary struct {
	ID, BoardID      int64
	Title, BoardName string
	Pinned           bool
}

type VisibleCard struct {
	CardSummary
	Body    string
	Manager bool
}

// A pin follows the card, but never grants access to it. Reuse the same
// membership join for opening a card, listing cards and changing pins.
const accessibleCards = `
	FROM cards c
	JOIN boards b ON b.id = c.board_id
	JOIN memberships m ON m.board_id = b.id AND m.account_id = $1`

const summaryFields = `SELECT c.id, c.board_id, c.title, b.name, p.id IS NOT NULL`
const cardsWithPins = accessibleCards + `
	LEFT JOIN pins p ON p.card_id = c.id AND p.account_id = m.account_id`

func ListCards(ctx db.Context, accountID string, pinsOnly bool) ([]CardSummary, error) {
	query := summaryFields + cardsWithPins + ` ORDER BY b.name, c.title, c.id`
	if pinsOnly {
		query = summaryFields + cardsWithPins + ` WHERE p.id IS NOT NULL ORDER BY p.id DESC`
	}
	rows, err := ctx.DB().QueryContext(ctx, query, accountID)
	if err != nil {
		return nil, err
	}
	return db.Collect(rows, func(row db.Scanner) (CardSummary, error) {
		var c CardSummary
		err := row.Scan(&c.ID, &c.BoardID, &c.Title, &c.BoardName, &c.Pinned)
		return c, err
	})
}

func OpenCard(ctx db.Context, accountID string, cardID int64) (VisibleCard, error) {
	const query = summaryFields + `, c.body, m.manager` + cardsWithPins + ` WHERE c.id = $2`
	var c VisibleCard
	err := ctx.DB().QueryRowContext(ctx, query, accountID, cardID).
		Scan(&c.ID, &c.BoardID, &c.Title, &c.BoardName, &c.Pinned, &c.Body, &c.Manager)
	return c, err
}

// RenameCard rejects an old edit if the card moved, the title changed or the
// editor lost management rights. The saved pins keep pointing at this card.
func RenameCard(ctx db.Context, actor string, cardID, boardID int64, original, title string) error {
	if err := (CardParams{Title: title}).Validate(); err != nil {
		return err
	}
	if err := db.ValidateText(original, title); err != nil {
		return err
	}
	var id int64
	return ctx.DB().QueryRowContext(ctx, `
		UPDATE cards SET title = $5
		WHERE id = $2 AND board_id = $3 AND title = $4
		  AND EXISTS (SELECT 1 FROM memberships WHERE account_id = $1 AND board_id = $3 AND manager)
		RETURNING id`, actor, cardID, boardID, original, title).Scan(&id)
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
