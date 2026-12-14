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
// The crossing is arranged, not left to the scheduler. Each side begins and,
// if its shape reads, reads. Then it waits for the other side to have done
// the same before it writes. So both hold their read when the first write
// comes, on one CPU as on four. A side that takes the write lock when it
// begins keeps the other from beginning at all. The first side waits out
// its patience, saves alone and the second follows.
//
// At Tram 48de5321250d the second shape failed in every pair. Tram then
// changed db.Open to take the write lock as a transaction begins, and from
// 7ecde694adb9 the test expects no failure through Tram's connections. The
// third shape opens the file the way the earlier Tram did and must still
// fail in every pair. If it stops failing, this test can no longer see the
// fault and its first two shapes prove nothing.
func TestCrossedSaves(t *testing.T) {
	file := filepath.Join(t.TempDir(), "crossed.sqlite3")
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	var processes, earlier [2]*sql.DB
	for n := range processes {
		database, err := db.Open(ctx, file)
		if err != nil {
			t.Fatal(err)
		}
		defer database.Close()
		processes[n] = database.DB
		// The driver and settings of the earlier Tram. A transaction takes
		// no lock until its first statement.
		pool, err := sql.Open("sqlite", file+"?_pragma=foreign_keys(1)&_pragma=busy_timeout(5000)")
		if err != nil {
			t.Fatal(err)
		}
		defer pool.Close()
		pool.SetMaxOpenConns(1)
		earlier[n] = pool
	}
	if _, err := processes[0].ExecContext(ctx, `CREATE TABLE cards (id INTEGER PRIMARY KEY, title TEXT NOT NULL)`); err != nil {
		t.Fatal(err)
	}
	if _, err := processes[0].ExecContext(ctx, `INSERT INTO cards (id, title) VALUES (1, 'Signal'), (2, 'Tide')`); err != nil {
		t.Fatal(err)
	}

	// How long a side waits for the other to be ready before it writes
	// alone. Long, so that a busy machine does not undo the crossing.
	const patience = 250 * time.Millisecond
	const rounds = 20

	type result struct {
		err   error
		alone bool          // wrote before the other side was ready
		took  time.Duration // from the write to the end of the transaction
	}
	// save closes ready once this side has begun and read, or cannot.
	save := func(database *sql.DB, card int, reads bool, ready chan<- struct{}, other <-chan struct{}) (r result) {
		tx, err := database.BeginTx(ctx, nil)
		if err != nil {
			close(ready)
			return result{err: err}
		}
		query, args := `UPDATE cards SET title = title || '.' WHERE id = $1`, []any{card}
		if reads {
			var title string
			err = tx.QueryRowContext(ctx, `SELECT title FROM cards WHERE id = $1`, card).Scan(&title)
			query, args = `UPDATE cards SET title = $1 WHERE id = $2`, []any{title + ".", card}
		}
		close(ready)
		if err != nil {
			tx.Rollback()
			return result{err: err}
		}
		select {
		case <-other:
		case <-time.After(patience):
			r.alone = true
		}
		wrote := time.Now()
		defer func() { r.took = time.Since(wrote) }()
		if _, r.err = tx.ExecContext(ctx, query, args...); r.err != nil {
			tx.Rollback()
			return r
		}
		r.err = tx.Commit()
		return r
	}

	shapes := []struct {
		name      string
		processes [2]*sql.DB
		reads     bool
		fails     bool
	}{
		{"write only, opened by Tram", processes, false, false},
		{"read then write, opened by Tram", processes, true, false},
		{"read then write, opened the earlier way", earlier, true, true},
	}
	for _, shape := range shapes {
		var took []time.Duration
		errors := map[string]int{}
		failed, alone := 0, 0
		for round := 0; round < rounds; round++ {
			var wait sync.WaitGroup
			var results [2]result
			ready := [2]chan struct{}{make(chan struct{}), make(chan struct{})}
			for n, database := range shape.processes {
				wait.Add(1)
				go func() {
					defer wait.Done()
					results[n] = save(database, n+1, shape.reads, ready[n], ready[1-n])
				}()
			}
			wait.Wait()
			pairFailed, pairAlone := false, false
			for _, r := range results {
				took = append(took, r.took)
				pairAlone = pairAlone || r.alone
				if r.err != nil {
					pairFailed = true
					errors[r.err.Error()]++
				}
			}
			if pairFailed {
				failed++
			}
			if pairAlone {
				alone++
			}
		}
		sort.Slice(took, func(a, b int) bool { return took[a] < took[b] })
		t.Logf("%s: a save failed in %d of %d pairs, errors %v. In %d pairs one side wrote before the other was ready. "+
			"From the write to the end of a transaction: median %v, slowest %v",
			shape.name, failed, rounds, errors, alone,
			took[len(took)/2].Round(time.Microsecond), took[len(took)-1].Round(time.Millisecond))
		want := 0
		if shape.fails {
			want = rounds
		}
		if failed != want {
			t.Errorf("%s: a save failed in %d of %d pairs, recorded behavior is fails=%v, so %d. "+
				"In %d pairs one side wrote before the other was ready. Only a side that takes the write lock as it begins should do that",
				shape.name, failed, rounds, shape.fails, want, alone)
		}
	}
}
