// A probe, not a check. It asserts nothing about Tram and prints what it saw.
// Run from a copy of board/ so the copy's go.mod chooses the Tram revision:
//
//	go test -count=1 -v -timeout 20m <scratch>/probe/probe_test.go                      # the pinned Tram
//	go test -count=1 -v -timeout 20m <scratch>/probe/probe_test.go <scratch>/probe/snapshot_head_test.go
//
// One SQLite file is opened twice with Tram's db.Open, as two server
// processes do. Each handle keeps Tram's single connection. Requests go
// through app.NewRouter so the transaction is the one a controller gets.
package probe_test

import (
	"context"
	"database/sql"
	"fmt"
	"net/http/httptest"
	"os"
	"path/filepath"
	"sort"
	"strings"
	"sync"
	"testing"
	"time"

	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/db"
)

// What one caller saw.
type result struct {
	enter  time.Duration // until its callback began, or its only statement returned
	total  time.Duration
	err    error
	stage  string // where err came from
	status int    // what the router answered, 0 when no router was used
	ran    bool   // its transaction callback started
}

// Whole milliseconds, or tens of microseconds for anything shorter.
func short(d time.Duration) time.Duration {
	if d < time.Millisecond {
		return d.Round(10 * time.Microsecond)
	}
	return d.Round(time.Millisecond)
}

func (r result) String() string {
	text := fmt.Sprintf("entered after %v, done after %v", short(r.enter), short(r.total))
	if r.err != nil && r.stage == "begin, its callback never ran" {
		text = fmt.Sprintf("never entered, done after %v", short(r.total))
	}
	if r.status != 0 {
		text += fmt.Sprintf(", HTTP %d", r.status)
	}
	if r.err != nil {
		text += fmt.Sprintf(", FAILED at %s: %v", r.stage, r.err)
	}
	return text
}

// A shape is one thing a process does. It calls entered once it is inside
// its transaction, or just before its only statement returns control.
type shape struct {
	name string
	run  func(ctx context.Context, database *db.Database, card int, inside func()) result
}

// The transaction shapes leave stage as pending until a statement fails.
// An error with stage still pending came from begin if the callback never
// ran, and from commit if it did.
const pending = "begin or commit"

func request(ctx context.Context, database *db.Database, method string, action func(c *app.Context, r *result, began time.Time) error) result {
	var res result
	router := app.NewRouter(database)
	began := time.Now()
	router.Handle(method+" /", func(c *app.Context) error {
		err := action(c, &res, began)
		res.err = err
		if err != nil && res.stage == pending {
			res.stage = "begin, its callback never ran"
			if res.ran {
				res.stage = "commit, after its callback returned"
			}
		}
		return err
	})
	recorder := httptest.NewRecorder()
	router.ServeHTTP(recorder, httptest.NewRequestWithContext(ctx, method, "/", nil))
	res.total = time.Since(began)
	res.status = recorder.Code
	return res
}

const (
	readSQL   = `SELECT title FROM cards WHERE id = $1`
	writeSQL  = `UPDATE cards SET title = $1 WHERE id = $2`
	appendSQL = `UPDATE cards SET title = title || '.' WHERE id = $1`
)

var (
	oneWrite = shape{"one statement write, no transaction", func(ctx context.Context, database *db.Database, card int, inside func()) result {
		return request(ctx, database, "POST", func(c *app.Context, r *result, began time.Time) error {
			_, err := c.DB().ExecContext(c, appendSQL, card)
			r.enter, r.stage = time.Since(began), "the write"
			inside()
			return err
		})
	}}
	readThenWrite = shape{"read then write in Transaction", func(ctx context.Context, database *db.Database, card int, inside func()) result {
		return request(ctx, database, "POST", func(c *app.Context, r *result, began time.Time) error {
			r.stage = pending
			return c.Transaction(func(tx *app.Tx) error {
				r.enter, r.ran = time.Since(began), true
				var title string
				if err := tx.DB().QueryRowContext(tx, readSQL, card).Scan(&title); err != nil {
					r.stage = "the read"
					return err
				}
				inside()
				if _, err := tx.DB().ExecContext(tx, writeSQL, title+".", card); err != nil {
					r.stage = "the write"
					return err
				}
				return nil
			})
		})
	}}
	readInTransaction = shape{"read only in Transaction", func(ctx context.Context, database *db.Database, card int, inside func()) result {
		return request(ctx, database, "GET", func(c *app.Context, r *result, began time.Time) error {
			r.stage = pending
			return c.Transaction(func(tx *app.Tx) error {
				r.enter, r.ran = time.Since(began), true
				var title string
				if err := tx.DB().QueryRowContext(tx, readSQL, card).Scan(&title); err != nil {
					r.stage = "the read"
					return err
				}
				inside()
				return nil
			})
		})
	}}
	oneRead = shape{"one query, no transaction", func(ctx context.Context, database *db.Database, card int, inside func()) result {
		return request(ctx, database, "GET", func(c *app.Context, r *result, began time.Time) error {
			var title string
			err := c.DB().QueryRowContext(c, readSQL, card).Scan(&title)
			r.enter, r.stage = time.Since(began), "the read"
			inside()
			return err
		})
	}}
	readOnlyOption = shape{"read in BeginTx with sql.TxOptions{ReadOnly: true}", func(ctx context.Context, database *db.Database, card int, inside func()) result {
		var res result
		began := time.Now()
		res.err = func() error {
			res.stage = "begin"
			tx, err := database.BeginTx(ctx, &sql.TxOptions{ReadOnly: true})
			if err != nil {
				return err
			}
			defer tx.Rollback()
			res.enter = time.Since(began)
			var title string
			if err := tx.QueryRowContext(ctx, readSQL, card).Scan(&title); err != nil {
				res.stage = "the read"
				return err
			}
			inside()
			res.stage = "commit"
			return tx.Commit()
		}()
		res.total = time.Since(began)
		return res
	}}
	// The holder that the task names: a write transaction kept open.
	heldWrite = shape{"a write transaction", func(ctx context.Context, database *db.Database, card int, inside func()) result {
		return request(ctx, database, "POST", func(c *app.Context, r *result, began time.Time) error {
			r.stage = pending
			return c.Transaction(func(tx *app.Tx) error {
				r.enter, r.ran = time.Since(began), true
				if _, err := tx.DB().ExecContext(tx, appendSQL, card); err != nil {
					r.stage = "the write"
					return err
				}
				inside()
				return nil
			})
		})
	}}
)

// Head adds to these in snapshot_head_test.go.
var (
	readers = []shape{readInTransaction, readOnlyOption}
	others  = []shape{oneWrite, readThenWrite, oneRead, readInTransaction, readOnlyOption}
	holders = []shape{heldWrite, readInTransaction, readOnlyOption}
)

func open(t *testing.T) (context.Context, [2]*db.Database) {
	t.Helper()
	ctx := context.Background()
	file := filepath.Join(t.TempDir(), "probe.sqlite3")
	var processes [2]*db.Database
	for n := range processes {
		database, err := db.Open(ctx, file)
		if err != nil {
			t.Fatal(err)
		}
		t.Cleanup(func() { database.Close() })
		processes[n] = database
	}
	for _, statement := range []string{
		`CREATE TABLE cards (id INTEGER PRIMARY KEY, title TEXT NOT NULL)`,
		`INSERT INTO cards (id, title) VALUES (1, 'Signal'), (2, 'Tide')`,
	} {
		if _, err := processes[0].ExecContext(ctx, statement); err != nil {
			t.Fatal(err)
		}
	}
	var mode string
	var busy int
	if err := processes[0].QueryRowContext(ctx, `PRAGMA journal_mode`).Scan(&mode); err != nil {
		t.Fatal(err)
	}
	if err := processes[1].QueryRowContext(ctx, `PRAGMA busy_timeout`).Scan(&busy); err != nil {
		t.Fatal(err)
	}
	t.Logf("journal_mode %s, busy_timeout %d ms, as db.Open left them", mode, busy)
	return ctx, processes
}

func failures(results []result) map[string]int {
	found := map[string]int{}
	for _, r := range results {
		if r.err != nil {
			found[r.stage+": "+r.err.Error()]++
		}
	}
	return found
}

// (a) Two transactions that only read, one on each connection, begun at the same moment.
func TestTwoReadersAtOnce(t *testing.T) {
	ctx, processes := open(t)
	const rounds = 200
	for _, kind := range readers {
		var all []result
		for round := 0; round < rounds; round++ {
			var wait sync.WaitGroup
			var mu sync.Mutex
			start := make(chan struct{})
			for n, database := range processes {
				wait.Add(1)
				go func() {
					defer wait.Done()
					<-start
					r := kind.run(ctx, database, n+1, func() {})
					mu.Lock()
					all = append(all, r)
					mu.Unlock()
				}()
			}
			close(start)
			wait.Wait()
		}
		sort.Slice(all, func(a, b int) bool { return all[a].total < all[b].total })
		t.Logf("(a) %s, on both connections at once, nothing held: %d transactions in %d pairs, median %v, slowest %v, failures %v",
			kind.name, len(all), rounds, all[len(all)/2].total.Round(time.Microsecond),
			short(all[len(all)-1].total), failures(all))
	}
	// The same, with each reader staying inside its transaction for 100 ms.
	// Readers that overlap finish together. Readers that queue take twice as long.
	const stay = 100 * time.Millisecond
	for _, kind := range readers {
		var pairs, waits []time.Duration
		var all []result
		for round := 0; round < 5; round++ {
			var wait sync.WaitGroup
			var mu sync.Mutex
			start := make(chan struct{})
			began := time.Now()
			for n, database := range processes {
				wait.Add(1)
				go func() {
					defer wait.Done()
					<-start
					r := kind.run(ctx, database, n+1, func() { time.Sleep(stay) })
					mu.Lock()
					all = append(all, r)
					waits = append(waits, r.enter)
					mu.Unlock()
				}()
			}
			close(start)
			wait.Wait()
			pairs = append(pairs, time.Since(began))
		}
		sort.Slice(pairs, func(a, b int) bool { return pairs[a] < pairs[b] })
		sort.Slice(waits, func(a, b int) bool { return waits[a] < waits[b] })
		t.Logf("(a) %s, each staying 100 ms inside: 5 pairs took %v to %v, the longest wait to get inside was %v, failures %v",
			kind.name, pairs[0].Round(time.Millisecond), pairs[len(pairs)-1].Round(time.Millisecond),
			short(waits[len(waits)-1]), failures(all))
	}
}

func holds() []time.Duration {
	if os.Getenv("PROBE_SHORT") != "" {
		return []time.Duration{200 * time.Millisecond}
	}
	return []time.Duration{200 * time.Millisecond, 2 * time.Second, 6 * time.Second}
}

// (b) One connection stays inside a transaction for a while. The other acts meanwhile.
func TestHeldOpen(t *testing.T) {
	ctx, processes := open(t)
	for _, holder := range holders {
		for _, hold := range holds() {
			for _, other := range others {
				inside, released := make(chan struct{}), make(chan result, 1)
				go func() {
					released <- holder.run(ctx, processes[0], 1, func() {
						close(inside)
						time.Sleep(hold)
					})
				}()
				select {
				case <-inside:
				case r := <-released:
					t.Logf("(b) holder %q never got inside: %v", holder.name, r)
					continue
				}
				seen := other.run(ctx, processes[1], 2, func() {})
				held := <-released
				line := fmt.Sprintf("(b) process 0 holds %s for %v. Process 1, %s: %v.", holder.name, hold, other.name, seen)
				if held.err != nil {
					line += fmt.Sprintf(" THE HOLDER FAILED at %s after %v: %v", held.stage, short(held.total), held.err)
				} else {
					line += fmt.Sprintf(" The holder finished after %v.", short(held.total))
				}
				t.Log(line)
			}
		}
	}
	var titles []string
	rows, err := processes[0].QueryContext(ctx, `SELECT title FROM cards ORDER BY id`)
	if err != nil {
		t.Fatal(err)
	}
	defer rows.Close()
	for rows.Next() {
		var title string
		if err := rows.Scan(&title); err != nil {
			t.Fatal(err)
		}
		titles = append(titles, fmt.Sprintf("%s plus %d", strings.TrimRight(title, "."), strings.Count(title, ".")))
	}
	t.Logf("(b) rows at the end, each dot one committed write: %v", titles)
}

// (c) The waiting process has one connection. What happens to its next request?
func TestBystander(t *testing.T) {
	ctx, processes := open(t)
	const hold = 2 * time.Second
	for _, waiting := range []shape{oneWrite, readThenWrite} {
		inside, released := make(chan struct{}), make(chan result, 1)
		go func() {
			released <- heldWrite.run(ctx, processes[0], 1, func() {
				close(inside)
				time.Sleep(hold)
			})
		}()
		<-inside
		writer := make(chan result, 1)
		go func() { writer <- waiting.run(ctx, processes[1], 2, func() {}) }()
		time.Sleep(100 * time.Millisecond)
		bystander := oneRead.run(ctx, processes[1], 2, func() {})
		t.Logf("(c) process 0 holds a write transaction for %v. Process 1, %s: %v. A second request to process 1, 100 ms later, %s: %v. The holder: %v",
			hold, waiting.name, <-writer, oneRead.name, bystander, <-released)
	}
}
