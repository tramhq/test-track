// Only for a Tram that has Context.Snapshot. Pass this file after probe_test.go.
package probe_test

import (
	"context"
	"testing"
	"time"

	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/db"
)

var snapshot = shape{"two reads in Snapshot", func(ctx context.Context, database *db.Database, card int, inside func()) result {
	return request(ctx, database, "GET", func(c *app.Context, r *result, began time.Time) error {
		r.stage = pending
		return c.Snapshot(func(tx *app.Snapshot) error {
			r.enter, r.ran = time.Since(began), true
			var title string
			if err := tx.DB().QueryRowContext(tx, readSQL, card).Scan(&title); err != nil {
				r.stage = "the first read"
				return err
			}
			inside()
			if err := tx.DB().QueryRowContext(tx, readSQL, card).Scan(&title); err != nil {
				r.stage = "the second read"
				return err
			}
			return nil
		})
	})
}}

func init() {
	readers = append(readers, snapshot)
	others = append(others, snapshot)
	holders = append(holders, snapshot)
}

// A write inside Snapshot, tried two ways, and whether the connection writes again afterwards.
func TestSnapshotRefusesWrites(t *testing.T) {
	ctx, processes := open(t)
	res := request(ctx, processes[0], "POST", func(c *app.Context, r *result, began time.Time) error {
		r.stage = "the write"
		return c.Snapshot(func(tx *app.Snapshot) error {
			r.enter = time.Since(began)
			_, err := tx.DB().ExecContext(tx, appendSQL, 1)
			return err
		})
	})
	t.Logf("a write through the snapshot: %v", res)
	res = request(ctx, processes[0], "POST", func(c *app.Context, r *result, began time.Time) error {
		r.stage = "the write"
		return c.Snapshot(func(tx *app.Snapshot) error {
			r.enter = time.Since(began)
			_, err := c.DB().ExecContext(c, appendSQL, 1)
			return err
		})
	})
	t.Logf("a write through the request while its snapshot is open: %v", res)
	after := oneWrite.run(ctx, processes[0], 1, func() {})
	t.Logf("a one statement write on the same connection afterwards: %v", after)
	var title string
	if err := processes[1].QueryRowContext(ctx, readSQL, 1).Scan(&title); err != nil {
		t.Fatal(err)
	}
	t.Logf("card 1 is now %q", title)
}
