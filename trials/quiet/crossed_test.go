// Run from board with go test -count=1 -v ../trials/quiet/crossed_test.go.
package quiet_test

import (
	"context"
	"database/sql"
	"path/filepath"
	"sort"
	"sync"
	"testing"
	"time"

	"github.com/tramhq/tram/db"
)

// Two server processes share one SQLite file and each holds one connection,
// opened by Tram. Open the file twice the same way and save through both at
// the same moment. No browser, no router, no app code.
//
// The test passes while the pinned Tram behaves as recorded in the quiet
// trial's observations. If the second case stops failing on a newer Tram,
// this test fails and the record needs a dated update.
func TestCrossedSaves(t *testing.T) {
	file := filepath.Join(t.TempDir(), "crossed.sqlite3")
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	var processes, immediate [2]*sql.DB
	for n := range processes {
		database, err := db.Open(ctx, file)
		if err != nil {
			t.Fatal(err)
		}
		defer database.Close()
		processes[n] = database.DB
		// The same driver and settings, with one more: take the write lock
		// when the transaction begins.
		pool, err := sql.Open("sqlite", file+"?_pragma=foreign_keys(1)&_pragma=busy_timeout(5000)&_txlock=immediate")
		if err != nil {
			t.Fatal(err)
		}
		defer pool.Close()
		pool.SetMaxOpenConns(1)
		immediate[n] = pool
	}
	if _, err := processes[0].ExecContext(ctx, `CREATE TABLE cards (id INTEGER PRIMARY KEY, title TEXT NOT NULL)`); err != nil {
		t.Fatal(err)
	}
	if _, err := processes[0].ExecContext(ctx, `INSERT INTO cards (id, title) VALUES (1, 'Signal'), (2, 'Tide')`); err != nil {
		t.Fatal(err)
	}

	write := func(tx *sql.Tx, card int) error {
		_, err := tx.ExecContext(ctx, `UPDATE cards SET title = title || '.' WHERE id = $1`, card)
		return err
	}
	readThenWrite := func(tx *sql.Tx, card int) error {
		var title string
		if err := tx.QueryRowContext(ctx, `SELECT title FROM cards WHERE id = $1`, card).Scan(&title); err != nil {
			return err
		}
		_, err := tx.ExecContext(ctx, `UPDATE cards SET title = $1 WHERE id = $2`, title+".", card)
		return err
	}
	shapes := []struct {
		name      string
		processes [2]*sql.DB
		save      func(tx *sql.Tx, card int) error
		fails     bool
	}{
		{"write only, opened by Tram", processes, write, false},
		{"read then write, opened by Tram", processes, readThenWrite, true},
		{"read then write, begun immediate", immediate, readThenWrite, false},
	}
	const rounds = 200
	for _, shape := range shapes {
		processes := shape.processes
		var took []time.Duration
		failures := map[string]int{}
		for round := 0; round < rounds; round++ {
			var wait sync.WaitGroup
			var mu sync.Mutex
			start := make(chan struct{})
			for n, database := range processes {
				wait.Add(1)
				go func() {
					defer wait.Done()
					<-start
					began := time.Now()
					err := func() error {
						tx, err := database.BeginTx(ctx, nil)
						if err != nil {
							return err
						}
						if err := shape.save(tx, n+1); err != nil {
							tx.Rollback()
							return err
						}
						return tx.Commit()
					}()
					mu.Lock()
					defer mu.Unlock()
					took = append(took, time.Since(began))
					if err != nil {
						failures[err.Error()]++
					}
				}()
			}
			close(start)
			wait.Wait()
		}
		sort.Slice(took, func(a, b int) bool { return took[a] < took[b] })
		slow := 0
		for _, d := range took {
			if d >= 500*time.Millisecond {
				slow++
			}
		}
		t.Logf("%s: %d saves in %d crossed pairs. median %v, slowest %v, %d took half a second or more, failures %v",
			shape.name, len(took), rounds, took[len(took)/2].Round(time.Microsecond),
			took[len(took)-1].Round(time.Millisecond), slow, failures)
		if failed := len(failures) != 0; failed != shape.fails {
			t.Errorf("%s: failures %v, recorded behavior is fails=%v", shape.name, failures, shape.fails)
		}
	}
}
