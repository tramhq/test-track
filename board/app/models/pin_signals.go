package models

import "github.com/tramhq/tram/db"

// A pin signal says that an account's My pins may have changed. The server
// process that saves one tells its own tabs directly. The other processes
// read it here. See the pin_signals migration for why it is a table.
//
// Each statement below numbers its rows one above the newest, and SQLite
// lets one writer in at a time. So a reader that remembers the highest
// number it saw never misses a later signal. Keep the rows: a deleted
// newest row would hand its number out again.

// Signals are numbered as they are saved. A row created with a chosen
// number could be skipped by a running server, so the generated Create
// always refuses.
func (PinSignalParams) Validate() error {
	return db.Invalid("Save pin signals with SignalPins or SignalCardPins.")
}

const saveSignal = `
	ON CONFLICT (account_id) DO UPDATE SET seq = excluded.seq, server = excluded.server`

// SignalPins saves a signal for one account on behalf of a server process.
// Call it after the change has committed.
func SignalPins(ctx db.Context, server, accountID string) error {
	if err := db.ValidateText(server, accountID); err != nil {
		return err
	}
	_, err := ctx.DB().ExecContext(ctx, `
		INSERT INTO pin_signals (account_id, seq, server)
		VALUES ($1, (SELECT COALESCE(MAX(seq), 0) + 1 FROM pin_signals), $2)`+saveSignal, accountID, server)
	return err
}

// SignalCardPins saves a signal for each account that pinned this card and
// can see it on either board, and returns those accounts. Pass the same
// board twice for a change that stays on one board. Starting from the
// boards' members uses the existing indexes and leaves out a pin hidden by
// lost access.
func SignalCardPins(ctx db.Context, server string, cardID, from, to int64) ([]string, error) {
	if err := db.ValidateText(server); err != nil {
		return nil, err
	}
	rows, err := ctx.DB().QueryContext(ctx, `
		INSERT INTO pin_signals (account_id, seq, server)
		SELECT DISTINCT m.account_id, next.seq, $4
		FROM memberships m
		JOIN pins p ON p.account_id = m.account_id AND p.card_id = $1
		CROSS JOIN (SELECT COALESCE(MAX(seq), 0) + 1 AS seq FROM pin_signals) next
		WHERE m.board_id IN ($2, $3)`+saveSignal+`
		RETURNING account_id`, cardID, from, to, server)
	if err != nil {
		return nil, err
	}
	return db.Collect(rows, func(row db.Scanner) (string, error) {
		var accountID string
		err := row.Scan(&accountID)
		return accountID, err
	})
}

// CardPinAccounts lists the accounts SignalCardPins would signal, without
// saving anything. Use it when that save fails.
func CardPinAccounts(ctx db.Context, cardID, from, to int64) ([]string, error) {
	rows, err := ctx.DB().QueryContext(ctx, `
		SELECT DISTINCT m.account_id
		FROM memberships m
		JOIN pins p ON p.account_id = m.account_id AND p.card_id = $1
		WHERE m.board_id IN ($2, $3)`, cardID, from, to)
	if err != nil {
		return nil, err
	}
	return db.Collect(rows, func(row db.Scanner) (string, error) {
		var accountID string
		err := row.Scan(&accountID)
		return accountID, err
	})
}

// LastPinSignal returns the number of the newest signal, or zero.
func LastPinSignal(ctx db.Context) (int64, error) {
	var seq int64
	err := ctx.DB().QueryRowContext(ctx, `SELECT COALESCE(MAX(seq), 0) FROM pin_signals`).Scan(&seq)
	return seq, err
}

// PinSignalsAfter lists the signals saved after that number, oldest first.
func PinSignalsAfter(ctx db.Context, seq int64) ([]PinSignal, error) {
	rows, err := ctx.DB().QueryContext(ctx,
		`SELECT `+pin_signalProjection+` FROM pin_signals WHERE seq > $1 ORDER BY seq`, seq)
	if err != nil {
		return nil, err
	}
	return db.Collect(rows, readPinSignalProjection)
}
