// Package sqlcount opens the app's SQLite database and reports every
// statement sent to it. The tests and the browser checks use it to hold
// My pins to its query budget. The server never imports it.
package sqlcount

import (
	"context"
	"database/sql"
	"database/sql/driver"
	"strings"

	"github.com/tramhq/tram/db"
)

// db.Open adds these to a SQLite filename and keeps one connection.
// Keep both the same here, or the counts describe another database setup.
const settings = "?_pragma=foreign_keys(1)&_pragma=busy_timeout(5000)&_txlock=immediate"

// Open works like db.Open for a SQLite file and calls each with the text
// of every statement before it runs. Transactions begin and end uncounted.
func Open(ctx context.Context, file string, each func(query string)) (*db.Database, error) {
	// Let db.Open check the filename and choose the driver.
	plain, err := db.Open(ctx, file)
	if err != nil {
		return nil, err
	}
	inner := plain.Driver()
	if err := plain.Close(); err != nil {
		return nil, err
	}
	pool := sql.OpenDB(connector{inner, file + settings, each})
	pool.SetMaxOpenConns(1)
	if err := pool.PingContext(ctx); err != nil {
		pool.Close()
		return nil, err
	}
	return &db.Database{DB: pool}, nil
}

// Kind names the statements that matter to My pins and shortens the rest.
func Kind(query string) string {
	query = strings.Join(strings.Fields(query), " ")
	switch {
	case strings.Contains(query, "INSERT INTO pin_signals"):
		return "signal save"
	case strings.Contains(query, "FROM pin_signals WHERE seq >"):
		return "signal read"
	case strings.Contains(query, "FROM pin_signals"):
		return "signal start"
	case strings.Contains(query, "FROM cards c") && strings.Contains(query, "WHERE p.id IS NOT NULL ORDER BY"):
		return "pins list"
	case strings.HasPrefix(query, "SELECT") && strings.Contains(query, "_tram_auth_sessions"):
		return "session lookup"
	}
	if len(query) > 60 {
		query = query[:60]
	}
	return query
}

type connector struct {
	inner driver.Driver
	name  string
	each  func(string)
}

func (c connector) Driver() driver.Driver { return c.inner }

func (c connector) Connect(context.Context) (driver.Conn, error) {
	conn, err := c.inner.Open(c.name)
	if err != nil {
		return nil, err
	}
	return counted{conn, c.each}, nil
}

// counted forwards the optional interfaces database/sql looks for. Without
// them it would prepare each statement and convert arguments differently.
type counted struct {
	driver.Conn
	each func(string)
}

func (c counted) QueryContext(ctx context.Context, query string, args []driver.NamedValue) (driver.Rows, error) {
	queryer, ok := c.Conn.(driver.QueryerContext)
	if !ok {
		return nil, driver.ErrSkip
	}
	c.each(query)
	return queryer.QueryContext(ctx, query, args)
}

func (c counted) ExecContext(ctx context.Context, query string, args []driver.NamedValue) (driver.Result, error) {
	execer, ok := c.Conn.(driver.ExecerContext)
	if !ok {
		return nil, driver.ErrSkip
	}
	c.each(query)
	return execer.ExecContext(ctx, query, args)
}

func (c counted) PrepareContext(ctx context.Context, query string) (driver.Stmt, error) {
	c.each(query)
	if preparer, ok := c.Conn.(driver.ConnPrepareContext); ok {
		return preparer.PrepareContext(ctx, query)
	}
	return c.Conn.Prepare(query)
}

func (c counted) BeginTx(ctx context.Context, opts driver.TxOptions) (driver.Tx, error) {
	if beginner, ok := c.Conn.(driver.ConnBeginTx); ok {
		return beginner.BeginTx(ctx, opts)
	}
	return c.Conn.Begin()
}

func (c counted) Ping(ctx context.Context) error {
	if pinger, ok := c.Conn.(driver.Pinger); ok {
		return pinger.Ping(ctx)
	}
	return nil
}

func (c counted) ResetSession(ctx context.Context) error {
	if resetter, ok := c.Conn.(driver.SessionResetter); ok {
		return resetter.ResetSession(ctx)
	}
	return nil
}

func (c counted) IsValid() bool {
	if validator, ok := c.Conn.(driver.Validator); ok {
		return validator.IsValid()
	}
	return true
}

func (c counted) CheckNamedValue(value *driver.NamedValue) error {
	if checker, ok := c.Conn.(driver.NamedValueChecker); ok {
		return checker.CheckNamedValue(value)
	}
	return driver.ErrSkip
}
