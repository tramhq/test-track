// Reviewer scratch test for pull request 3, request U10. Run from a copy of
// board/ with go test -count=1 -v <this file>. Only Tram and the standard
// library: no Board code.
package u10_test

import (
	"bytes"
	"context"
	"io"
	"log"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"sync"
	"testing"
	"time"

	"github.com/coder/websocket"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/db"
)

type lines struct {
	mu  sync.Mutex
	buf bytes.Buffer
}

func (l *lines) Write(p []byte) (int, error) {
	l.mu.Lock()
	defer l.mu.Unlock()
	return l.buf.Write(p)
}

func (l *lines) take() string {
	l.mu.Lock()
	defer l.mu.Unlock()
	s := l.buf.String()
	l.buf.Reset()
	return s
}

// A query that runs for a few seconds unless its context ends.
const slow = `WITH RECURSIVE c(x) AS (SELECT 1 UNION ALL SELECT x + 1 FROM c WHERE x < 40000000) SELECT count(*) FROM c`

func TestAbandonedRequestIsLoggedAsAServerError(t *testing.T) {
	database, err := db.Open(t.Context(), filepath.Join(t.TempDir(), "u10.sqlite3"))
	if err != nil {
		t.Fatal(err)
	}
	defer database.Close()
	returned := make(chan error, 8)
	router := app.NewRouter(database)
	router.Handle("GET /slow", func(ctx *app.Context) error {
		var n int
		if err := ctx.DB().QueryRowContext(ctx, slow).Scan(&n); err != nil {
			returned <- err
			return err
		}
		returned <- nil
		return ctx.TextStatus(http.StatusOK, "done")
	})
	router.Handle("GET /broken", func(ctx *app.Context) error {
		var n int
		err := ctx.DB().QueryRowContext(ctx, `SELECT count(*) FROM no_such_table`).Scan(&n)
		returned <- err
		return err
	})
	router.Handle("GET /stream", func(ctx *app.Context) error {
		err := ctx.StreamUpdates("topic", func() ([]app.Update, error) {
			var n int
			if err := ctx.DB().QueryRowContext(ctx, slow).Scan(&n); err != nil {
				return nil, err
			}
			return []app.Update{{Target: "x"}}, nil
		})
		returned <- err
		return err
	})
	server := httptest.NewServer(router)
	defer server.Close()
	logged := &lines{}
	log.SetOutput(logged)
	log.SetFlags(0)
	defer log.SetOutput(os.Stderr)

	// 1. A visitor who waits is served and nothing is logged.
	response, err := http.Get(server.URL + "/slow")
	if err != nil {
		t.Fatal(err)
	}
	body, _ := io.ReadAll(response.Body)
	response.Body.Close()
	t.Logf("1. visitor waits:   HTTP %d %q, controller returned %v, log %q", response.StatusCode, body, <-returned, logged.take())

	// 2. A visitor who leaves after 100 ms.
	ctx, cancel := context.WithTimeout(t.Context(), 100*time.Millisecond)
	request, _ := http.NewRequestWithContext(ctx, http.MethodGet, server.URL+"/slow", nil)
	_, err = http.DefaultClient.Do(request)
	cancel()
	left := <-returned
	time.Sleep(100 * time.Millisecond)
	abandoned := logged.take()
	t.Logf("2. visitor leaves:  client saw %v, controller returned %v, log %q", err, left, abandoned)

	// 3. A database that failed, with the visitor still there.
	response, err = http.Get(server.URL + "/broken")
	if err != nil {
		t.Fatal(err)
	}
	response.Body.Close()
	failed := <-returned
	time.Sleep(100 * time.Millisecond)
	broken := logged.take()
	t.Logf("3. database failed: HTTP %d, controller returned %v, log %q", response.StatusCode, failed, broken)

	// 4. A stream whose reader leaves while its first snapshot is being read.
	conn, _, err := websocket.Dial(t.Context(), server.URL+"/stream", &websocket.DialOptions{HTTPHeader: http.Header{"Origin": {server.URL}}})
	if err != nil {
		t.Fatal(err)
	}
	time.Sleep(100 * time.Millisecond) // the first snapshot is running its query
	conn.CloseNow()
	select {
	case streamed := <-returned:
		time.Sleep(100 * time.Millisecond)
		t.Logf("4. reader leaves an open stream mid-snapshot: controller returned %v, log %q", streamed, logged.take())
	case <-time.After(10 * time.Second):
		t.Log("4. the stream did not return in 10 s")
	}

	if abandoned == "" {
		t.Errorf("U10 not shown: an abandoned request logged nothing")
	}
	_ = broken
}
