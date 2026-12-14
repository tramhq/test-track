package models

import (
	"crypto/rand"
	"database/sql"
	"errors"

	"github.com/tramhq/tram/db"
)

// An invite link lets anyone who opens it while signed in join a board as
// an ordinary member, until the number of joins the manager chose is used
// up. Each board has one link at most. Replacing it changes the token, so
// the old link stops working at once, and starts counting again.

// MaxInviteJoins is the largest number of people one link can let in.
const MaxInviteJoins int64 = 100

// Links are made and replaced only through SaveInviteLink, which checks
// that the actor manages the board and picks the token itself.
func (InvitationParams) Validate() error {
	return db.Invalid("Make invite links with SaveInviteLink.")
}

// InviteTokenLooksValid rejects a token that rand.Text could not have made,
// before it reaches the database.
func InviteTokenLooksValid(token string) bool {
	if len(token) != 26 {
		return false
	}
	for _, c := range token {
		if !('A' <= c && c <= 'Z' || '2' <= c && c <= '7') {
			return false
		}
	}
	return true
}

// SaveInviteLink makes the board's link, or replaces it with a new token
// and a new limit. Only a manager of the board can. Anyone else gets
// sql.ErrNoRows.
func SaveInviteLink(ctx db.Context, actor string, boardID, maxJoins int64) (Invitation, error) {
	if maxJoins < 1 || maxJoins > MaxInviteJoins {
		return Invitation{}, db.Invalid("Choose between 1 and 100 people.")
	}
	if err := db.ValidateText(actor); err != nil {
		return Invitation{}, err
	}
	return readInvitationProjection(ctx.DB().QueryRowContext(ctx, `
		INSERT INTO invitations (board_id, token, max_joins, joins, created_by)
		SELECT $2, $3, $4, 0, $1
		WHERE EXISTS (SELECT 1 FROM memberships WHERE board_id = $2 AND account_id = $1 AND manager)
		ON CONFLICT (board_id) DO UPDATE
		SET token = excluded.token, max_joins = excluded.max_joins, joins = 0, created_by = excluded.created_by
		RETURNING `+invitationProjection, actor, boardID, rand.Text(), maxJoins))
}

// InviteStatus says what a signed-in visitor can do with a link.
type InviteStatus int

const (
	InviteUnusable InviteStatus = iota // unknown, replaced or used up
	InviteMember                       // the visitor is already on the board
	InviteOpen                         // the visitor can join
)

// InviteForVisitor reads the board behind a link for this visitor. It
// reveals the board's name only for a link that still works or to a member.
func InviteForVisitor(ctx db.Context, visitor, token string) (Board, InviteStatus, error) {
	if !InviteTokenLooksValid(token) {
		return Board{}, InviteUnusable, nil
	}
	var board Board
	var member, open bool
	err := ctx.DB().QueryRowContext(ctx, `
		SELECT b.id, b.name,
		       EXISTS (SELECT 1 FROM memberships m WHERE m.board_id = b.id AND m.account_id = $2),
		       i.joins < i.max_joins
		FROM invitations i JOIN boards b ON b.id = i.board_id
		WHERE i.token = $1`, token, visitor).Scan(&board.ID, &board.Name, &member, &open)
	switch {
	case errors.Is(err, sql.ErrNoRows):
		return Board{}, InviteUnusable, nil
	case err != nil:
		return Board{}, InviteUnusable, err
	case member:
		return board, InviteMember, nil
	case open:
		return board, InviteOpen, nil
	}
	return Board{}, InviteUnusable, nil
}

// JoinWithInvite adds the visitor to the link's board as an ordinary
// member and counts the join. Run it in a transaction that reserves the
// writer, so two visitors racing for the last place, even through two
// server processes, cannot both get in. A visitor who is already a member
// uses no place. It returns the board and whether the visitor joined now.
func JoinWithInvite(ctx db.Context, visitor, displayName, token string) (Board, InviteStatus, error) {
	if err := db.ValidateText(visitor, displayName); err != nil {
		return Board{}, InviteUnusable, err
	}
	board, status, err := InviteForVisitor(ctx, visitor, token)
	if err != nil || status != InviteOpen {
		return board, status, err
	}
	// Recheck the limit and the token in the write itself.
	var boardID int64
	err = ctx.DB().QueryRowContext(ctx, `
		UPDATE invitations SET joins = joins + 1
		WHERE token = $1 AND board_id = $2 AND joins < max_joins
		RETURNING board_id`, token, board.ID).Scan(&boardID)
	if errors.Is(err, sql.ErrNoRows) {
		return Board{}, InviteUnusable, nil
	}
	if err != nil {
		return Board{}, InviteUnusable, err
	}
	if _, err := ctx.DB().ExecContext(ctx, `
		INSERT INTO memberships (account_id, board_id, display_name, manager)
		VALUES ($1, $2, $3, false)`, visitor, board.ID, displayName); err != nil {
		return Board{}, InviteUnusable, err
	}
	return board, InviteOpen, nil
}
