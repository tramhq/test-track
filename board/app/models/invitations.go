package models

import (
	"crypto/rand"
	"database/sql"
	"errors"
	"strings"

	"github.com/tramhq/tram/db"
)

// An invite link lets anyone who opens it while signed in join a board as
// an ordinary member, until the number of people the manager chose have
// joined. Each board has one link at most. Replacing it changes the token,
// so the old link stops working at once, and starts counting again.
//
// A link lets each person in once. invite_uses records who joined through
// which token. Someone who joined and was then removed is refused by that
// link, and a place they used stays used. A new link has a new token and
// so lets them in again.

// MaxInviteJoins is the largest number of people one link can let in.
const MaxInviteJoins int64 = 100

// InvitePeopleRule is what the form says when the number is not accepted.
const InvitePeopleRule = "Enter a whole number of people from 1 to 100."

// InviteLinkChanged is what the form says when the link it was sent for is
// no longer the board's link. Another manager may have made or replaced
// it, or this manager's own earlier press did.
const InviteLinkChanged = "This board’s invite link had changed by the time this was sent. This press saved nothing. The link shown here is the one that works now, while it has places left."

// Links are made and replaced only through SaveInviteLink, which checks
// that the actor manages the board and picks the token itself.
func (InvitationParams) Validate() error {
	return db.Invalid("Make invite links with SaveInviteLink.")
}

// A use is recorded only by JoinWithInvite, together with the place it
// counts and the membership it gives.
func (InviteUseParams) Validate() error {
	return db.Invalid("Record a use of an invite link with JoinWithInvite.")
}

// InviteTokenInCapitals puts the letters of a code a person sent into
// capitals. rand.Text makes codes of capital letters and digits, and a
// person may retype one in lower case or get it from a program that lowers
// addresses. Only a to z change, so no other character can become a letter
// of a code.
func InviteTokenInCapitals(token string) string {
	return strings.Map(func(c rune) rune {
		if 'a' <= c && c <= 'z' {
			return c - 'a' + 'A'
		}
		return c
	}, token)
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
// and a new limit. shown is the token the manager's page showed, or empty
// if it showed no link. The save happens only if that is still the board's
// link, in the same statement, so a page opened before another manager
// made or replaced a link changes nothing.
//
// Someone who does not manage the board and a manager whose page was out
// of date both get sql.ErrNoRows. The caller tells them apart.
func SaveInviteLink(ctx db.Context, actor string, boardID int64, shown string, maxJoins int64) (Invitation, error) {
	if maxJoins < 1 || maxJoins > MaxInviteJoins {
		return Invitation{}, db.Invalid(InvitePeopleRule)
	}
	if err := db.ValidateText(actor, shown); err != nil {
		return Invitation{}, err
	}
	return readInvitationProjection(ctx.DB().QueryRowContext(ctx, `
		INSERT INTO invitations (board_id, token, max_joins, joins, created_by)
		SELECT $2, $3, $4, 0, $1
		WHERE EXISTS (SELECT 1 FROM memberships WHERE board_id = $2 AND account_id = $1 AND manager)
		  AND ($5 = '' OR EXISTS (SELECT 1 FROM invitations WHERE board_id = $2 AND token = $5))
		ON CONFLICT (board_id) DO UPDATE
		SET token = excluded.token, max_joins = excluded.max_joins, joins = 0, created_by = excluded.created_by
		WHERE invitations.token = $5
		RETURNING `+invitationProjection, actor, boardID, rand.Text(), maxJoins, shown))
}

// InviteStatus says what a signed-in visitor can do with a link.
type InviteStatus int

const (
	// InviteUnusable is a link that is unknown, replaced or used up, and
	// a link this visitor has already joined through and was removed after.
	InviteUnusable InviteStatus = iota
	InviteMember                // the visitor is already on the board
	InviteOpen                  // the visitor can join
)

// InviteForVisitor reads the board behind a link for this visitor. It
// reveals the board's name only for a link that still works for them or to
// a member.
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
		       AND NOT EXISTS (SELECT 1 FROM invite_uses u WHERE u.token = i.token AND u.account_id = $2)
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
// member, counts the place and records that this person used the link.
// A visitor who is already a member uses no place. It returns the board
// and whether the visitor joined now.
//
// Call it inside ctx.Transaction, so the three writes are saved together
// or not at all. What holds the limit depends on the database.
//
// On SQLite, which Board runs on, Tram's Transaction reserves the writer
// before the first read. Joins then run one at a time, also across server
// processes on one file, and the read at the start already sees every
// earlier join. A person who sends several Joins at once gets one
// membership and uses one place.
//
// On PostgreSQL Tram's Transaction reserves nothing, so two joins can read
// at the same moment. The limit still holds there, because the UPDATE in
// takeInvitePlace checks it again itself and the database lets one UPDATE
// of a row finish before the next one looks. The unique indexes on
// invite_uses and on memberships refuse a second row for the same person,
// and the failed transaction gives the place back. That person's extra
// request then gets an error page instead of "You're on". A reviewer who
// ran Board on PostgreSQL saw both: the count held, and one person who
// pressed Join many times at once was shown error pages. Board's tests run
// on SQLite only. They call takeInvitePlace without the read, so each of
// these two guards has a test of its own.
func JoinWithInvite(ctx db.Context, visitor, displayName, token string) (Board, InviteStatus, error) {
	board, status, err := InviteForVisitor(ctx, visitor, token)
	if err != nil || status != InviteOpen {
		return board, status, err
	}
	joined, err := takeInvitePlace(ctx, visitor, displayName, token)
	if err != nil || !joined {
		return Board{}, InviteUnusable, err
	}
	return board, InviteOpen, nil
}

// takeInvitePlace is the write step of a join, without the read before
// it. It counts one place on the link only while the link has one left,
// records that the visitor used the link and adds the membership. It
// reports false, and writes nothing, when the link is unknown or full.
func takeInvitePlace(ctx db.Context, visitor, displayName, token string) (bool, error) {
	var boardID int64
	err := ctx.DB().QueryRowContext(ctx, `
		UPDATE invitations SET joins = joins + 1
		WHERE token = $1 AND joins < max_joins
		RETURNING board_id`, token).Scan(&boardID)
	if errors.Is(err, sql.ErrNoRows) {
		return false, nil
	}
	if err != nil {
		return false, err
	}
	if _, err := ctx.DB().ExecContext(ctx, `
		INSERT INTO invite_uses (token, account_id) VALUES ($1, $2)`, token, visitor); err != nil {
		return false, err
	}
	if _, err := ctx.DB().ExecContext(ctx, `
		INSERT INTO memberships (account_id, board_id, display_name, manager)
		VALUES ($1, $2, $3, false)`, visitor, boardID, displayName); err != nil {
		return false, err
	}
	return true, nil
}
