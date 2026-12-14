package models

// Decision 6 of the review of pull request 11. On PostgreSQL two joins can
// read a link at the same moment, so the limit and the one use per person
// rest on the write step alone: the UPDATE's own check and the unique
// index on invite_uses. On SQLite the read at the start of JoinWithInvite
// already refuses both cases, so a test through the app cannot see either
// guard. These tests call the write step, takeInvitePlace, without the
// read, as a second PostgreSQL join that read before the first one saved.

import (
	"context"
	"database/sql"
	"path/filepath"
	"testing"

	_ "example.com/board/db/migrate"
	"github.com/tramhq/tram/db"
)

type guardDB struct {
	context.Context
	database *db.Database
}

func (g guardDB) DB() db.Executor { return g.database.DB }

// newGuardDB migrates a new SQLite file and adds a board with a link for
// max people, none of whom has joined.
func newGuardDB(t *testing.T, max int64) (guardDB, int64, string) {
	t.Helper()
	database, err := db.Open(t.Context(), filepath.Join(t.TempDir(), "board.sqlite3"))
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(func() { database.Close() })
	if err := db.Apply(t.Context(), database); err != nil {
		t.Fatal(err)
	}
	g := guardDB{t.Context(), database}
	var board int64
	if err := database.QueryRowContext(g, "INSERT INTO boards (name) VALUES ('Night market') RETURNING id").Scan(&board); err != nil {
		t.Fatal(err)
	}
	token := "GUARDTESTGUARDTESTGUARDTES"
	if _, err := database.ExecContext(g, `INSERT INTO invitations (board_id, token, max_joins, joins, created_by) VALUES ($1, $2, $3, 0, 'maker')`, board, token, max); err != nil {
		t.Fatal(err)
	}
	return g, board, token
}

func (g guardDB) count(t *testing.T, query string, args ...any) int {
	t.Helper()
	var n int
	if err := g.database.QueryRowContext(g, query, args...).Scan(&n); err != nil {
		t.Fatal(err)
	}
	return n
}

// The UPDATE counts a place only while the link has one left.
func TestWriteStepRefusesAFullLinkWithoutTheRead(t *testing.T) {
	g, board, token := newGuardDB(t, 1)
	if joined, err := takeInvitePlace(g, "ana", "ana@example.test", token); err != nil || !joined {
		t.Fatalf("the first person did not join: %t, err %v", joined, err)
	}
	// Ben read the link while Ana's place was still open.
	joined, err := takeInvitePlace(g, "ben", "ben@example.test", token)
	if err != nil || joined {
		t.Fatalf("a full link let one more person in: joined %t, err %v", joined, err)
	}
	joins := g.count(t, "SELECT joins FROM invitations WHERE token = $1", token)
	members := g.count(t, "SELECT count(*) FROM memberships WHERE board_id = $1", board)
	uses := g.count(t, "SELECT count(*) FROM invite_uses WHERE token = $1", token)
	if joins != 1 || members != 1 || uses != 1 {
		t.Fatalf("a link for 1: %d joins, %d members, %d uses, want 1 each", joins, members, uses)
	}
}

// The unique index on invite_uses refuses a second use of a link by one
// person, and the transaction around the write gives the place back.
// Ana joined, then was removed, while her second join had already read
// the link and found it open.
func TestWriteStepRefusesASecondUseWithoutTheRead(t *testing.T) {
	g, board, token := newGuardDB(t, 3)
	if joined, err := takeInvitePlace(g, "ana", "ana@example.test", token); err != nil || !joined {
		t.Fatalf("Ana did not join: %t, err %v", joined, err)
	}
	if _, err := g.database.ExecContext(g, "DELETE FROM memberships WHERE account_id = 'ana'"); err != nil {
		t.Fatal(err)
	}
	tx, err := g.database.BeginTx(g, nil)
	if err != nil {
		t.Fatal(err)
	}
	joined, err := takeInvitePlace(txDB{g, tx}, "ana", "ana@example.test", token)
	if rollback := tx.Rollback(); rollback != nil {
		t.Fatal(rollback)
	}
	if err == nil {
		t.Fatalf("the database took a second use of one link by one person: joined %t", joined)
	}
	joins := g.count(t, "SELECT joins FROM invitations WHERE token = $1", token)
	members := g.count(t, "SELECT count(*) FROM memberships WHERE board_id = $1", board)
	uses := g.count(t, "SELECT count(*) FROM invite_uses WHERE token = $1", token)
	if joins != 1 || members != 0 || uses != 1 {
		t.Fatalf("after a refused second use: %d joins, %d members, %d uses, want 1, 0 and 1", joins, members, uses)
	}
}

type txDB struct {
	context.Context
	tx *sql.Tx
}

func (t txDB) DB() db.Executor { return t.tx }
