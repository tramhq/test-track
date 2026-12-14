package models

import "github.com/tramhq/tram/db"

// BoardAccess shows a member their own boards. Only managers see the
// people they can remove. A grant is identified by account and board,
// never by a display name or a recycled SQLite membership row number.
type BoardAccess struct {
	Board
	Manager bool
	Members []Member
	// The board's invite link, shown only to managers. Invite.Token is
	// empty when the board has none.
	Invite Invitation
}

type Member struct {
	AccountID, DisplayName string
}

// InvitePeople is the number the invite form starts from: the places
// still open on the current link, or 1 when the board has no link or none
// is open. A manager who replaces a link that got out then lets in no more
// people than the old link still would.
func (b BoardAccess) InvitePeople() int64 {
	if open := b.Invite.MaxJoins - b.Invite.Joins; b.Invite.Token != "" && open > 0 {
		return open
	}
	return 1
}

func MyBoards(ctx db.Context, accountID string) ([]BoardAccess, error) {
	rows, err := ctx.DB().QueryContext(ctx, `
		SELECT b.id, b.name, mine.manager, COALESCE(peer.account_id, ''), COALESCE(peer.display_name, ''),
		       COALESCE(invite.token, ''), COALESCE(invite.joins, 0), COALESCE(invite.max_joins, 0)
		FROM boards b
		JOIN memberships mine ON mine.board_id = b.id AND mine.account_id = $1
		LEFT JOIN memberships peer ON mine.manager AND peer.board_id = b.id AND NOT peer.manager
		LEFT JOIN invitations invite ON mine.manager AND invite.board_id = b.id
		ORDER BY b.name, b.id, peer.display_name, peer.id`, accountID)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	var boards []BoardAccess
	for rows.Next() {
		var board BoardAccess
		var member Member
		if err := rows.Scan(&board.ID, &board.Name, &board.Manager, &member.AccountID, &member.DisplayName,
			&board.Invite.Token, &board.Invite.Joins, &board.Invite.MaxJoins); err != nil {
			return nil, err
		}
		if len(boards) == 0 || boards[len(boards)-1].ID != board.ID {
			boards = append(boards, board)
		}
		if member.AccountID != "" {
			current := &boards[len(boards)-1]
			current.Members = append(current.Members, member)
		}
	}
	return boards, rows.Err()
}

func RemoveMember(ctx db.Context, actor string, boardID int64, member string) error {
	var id int64
	return ctx.DB().QueryRowContext(ctx, `
		DELETE FROM memberships
		WHERE board_id = $2 AND account_id = $3 AND NOT manager
		  AND EXISTS (SELECT 1 FROM memberships WHERE board_id = $2 AND account_id = $1 AND manager)
		RETURNING id`, actor, boardID, member).Scan(&id)
}

// A move crosses a visibility boundary. Require management of both boards
// and recheck the original board inside the write, even for a stale form.
const destinations = `
	FROM boards b
	JOIN memberships dest ON dest.board_id = b.id AND dest.account_id = $1 AND dest.manager
	JOIN memberships src ON src.board_id = $2 AND src.account_id = $1 AND src.manager
	WHERE b.id <> $2`

func MoveDestinations(ctx db.Context, actor string, from int64) ([]Board, error) {
	rows, err := ctx.DB().QueryContext(ctx, `SELECT b.id, b.name`+destinations+` ORDER BY b.name, b.id`, actor, from)
	if err != nil {
		return nil, err
	}
	// The menu asks for two columns even when the generated board changes.
	return db.Collect(rows, func(row db.Scanner) (Board, error) {
		var board Board
		err := row.Scan(&board.ID, &board.Name)
		return board, err
	})
}

func MoveCard(ctx db.Context, actor string, cardID, from, to int64) error {
	var id int64
	return ctx.DB().QueryRowContext(ctx, `
		UPDATE cards SET board_id = $3
		WHERE id = $4 AND board_id = $2 AND $3 IN (SELECT b.id`+destinations+`)
		RETURNING id`, actor, from, to, cardID).Scan(&id)
}
