// This file is never part of Board. measure.py adds it to a scratch copy
// of Tram's db package, beside a one-line change that routes db.Open
// through it. A Tram whose db.Open calls sql.Open(driver, name) takes
// counted around the driver name. One that builds its pool with
// sql.OpenDB(connector) takes countedConnector around the connector.
// Both write the same lines to the same log. With QUIET_SQL_LOG unset
// neither does anything.
package db

import (
	"context"
	"database/sql"
	"database/sql/driver"
	"fmt"
	"os"
	"strings"
	"sync"
	"time"
)

var (
	countedDrivers sync.Map
	countedOnce    sync.Once
	countedFile    *os.File
)

// countedLog opens the log once per process, whichever shape asks first.
func countedLog(path string) *os.File {
	countedOnce.Do(func() {
		file, err := os.OpenFile(path, os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o600)
		if err != nil {
			panic(err)
		}
		countedFile = file
	})
	return countedFile
}

// counted wraps the named driver so every statement reaches a log first.
func counted(name string) string {
	path := os.Getenv("QUIET_SQL_LOG")
	if path == "" {
		return name
	}
	wrapped := name + "-counted"
	if _, loaded := countedDrivers.LoadOrStore(wrapped, true); !loaded {
		probe, err := sql.Open(name, "")
		if err != nil {
			panic(err)
		}
		inner := probe.Driver()
		probe.Close()
		sql.Register(wrapped, &countingDriver{inner: inner, log: countedLog(path)})
	}
	return wrapped
}

// countedConnector wraps the connector db.Open built, so every statement
// on its pool reaches the log first. Connect logs as countingDriver.Open does.
func countedConnector(inner driver.Connector) driver.Connector {
	path := os.Getenv("QUIET_SQL_LOG")
	if path == "" {
		return inner
	}
	return countingConnector{inner: inner, d: &countingDriver{inner: inner.Driver(), log: countedLog(path)}}
}

type countingConnector struct {
	inner driver.Connector
	d     *countingDriver
}

func (c countingConnector) Connect(ctx context.Context) (driver.Conn, error) {
	conn, err := c.inner.Connect(ctx)
	if err != nil {
		return nil, err
	}
	c.d.note("connect", "")
	return &countingConn{Conn: conn, d: c.d}, nil
}

// Driver is the counting driver, as sql.Open(counted(driver), name) gave.
func (c countingConnector) Driver() driver.Driver { return c.d }

type countingDriver struct {
	inner driver.Driver
	log   *os.File
}

var countedMu sync.Mutex

func (d *countingDriver) note(kind, query string) {
	line := fmt.Sprintf("%d\t%s\t%s\n", time.Now().UnixNano(), kind, strings.Join(strings.Fields(query), " "))
	countedMu.Lock()
	defer countedMu.Unlock()
	d.log.WriteString(line)
}

func (d *countingDriver) Open(name string) (driver.Conn, error) {
	conn, err := d.inner.Open(name)
	if err != nil {
		return nil, err
	}
	d.note("connect", "")
	return &countingConn{Conn: conn, d: d}, nil
}

type countingConn struct {
	driver.Conn
	d *countingDriver
}

func (c *countingConn) QueryContext(ctx context.Context, query string, args []driver.NamedValue) (driver.Rows, error) {
	inner, ok := c.Conn.(driver.QueryerContext)
	if !ok {
		return nil, driver.ErrSkip
	}
	c.d.note("query", query)
	return inner.QueryContext(ctx, query, args)
}

func (c *countingConn) ExecContext(ctx context.Context, query string, args []driver.NamedValue) (driver.Result, error) {
	inner, ok := c.Conn.(driver.ExecerContext)
	if !ok {
		return nil, driver.ErrSkip
	}
	c.d.note("exec", query)
	return inner.ExecContext(ctx, query, args)
}

// A prepared statement is logged once, when prepared, and never when it
// runs. Board prepares none. measure.py stops a count whose log holds a
// "prepare" line. To count an app that prepares, wrap statements here too.
func (c *countingConn) PrepareContext(ctx context.Context, query string) (driver.Stmt, error) {
	c.d.note("prepare", query)
	if inner, ok := c.Conn.(driver.ConnPrepareContext); ok {
		return inner.PrepareContext(ctx, query)
	}
	return c.Conn.Prepare(query)
}

func (c *countingConn) BeginTx(ctx context.Context, opts driver.TxOptions) (driver.Tx, error) {
	c.d.note("begin", "")
	var tx driver.Tx
	var err error
	if inner, ok := c.Conn.(driver.ConnBeginTx); ok {
		tx, err = inner.BeginTx(ctx, opts)
	} else {
		tx, err = c.Conn.Begin()
	}
	if err != nil {
		return nil, err
	}
	return countingTx{Tx: tx, d: c.d}, nil
}

type countingTx struct {
	driver.Tx
	d *countingDriver
}

func (t countingTx) Commit() error {
	t.d.note("commit", "")
	return t.Tx.Commit()
}

func (t countingTx) Rollback() error {
	t.d.note("rollback", "")
	return t.Tx.Rollback()
}

func (c *countingConn) Ping(ctx context.Context) error {
	if inner, ok := c.Conn.(driver.Pinger); ok {
		return inner.Ping(ctx)
	}
	return nil
}

func (c *countingConn) ResetSession(ctx context.Context) error {
	if inner, ok := c.Conn.(driver.SessionResetter); ok {
		return inner.ResetSession(ctx)
	}
	return nil
}

func (c *countingConn) IsValid() bool {
	if inner, ok := c.Conn.(driver.Validator); ok {
		return inner.IsValid()
	}
	return true
}

func (c *countingConn) CheckNamedValue(value *driver.NamedValue) error {
	if inner, ok := c.Conn.(driver.NamedValueChecker); ok {
		return inner.CheckNamedValue(value)
	}
	return driver.ErrSkip
}
