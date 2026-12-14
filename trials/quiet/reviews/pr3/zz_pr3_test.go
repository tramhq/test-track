package controllers_test

// Reviewer scratch tests for pull request 3. Not part of the pull request.

import (
	"context"
	"log"
	"math/rand/v2"
	"net/http"
	"os"
	"strings"
	"sync"
	"testing"
	"time"

	"example.com/board/app/controllers"
	"example.com/board/routes"
)

const saveElsewhere = `INSERT INTO pin_signals (account_id, seq, server)
	VALUES ($1, (SELECT COALESCE(MAX(seq), 0) + 1 FROM pin_signals), 'elsewhere')
	ON CONFLICT (account_id) DO UPDATE SET seq = excluded.seq, server = excluded.server`

// The table says: a session lookup that fails while the tab is still there
// is still returned and logged.
func TestZZSessionLookupThatFailsUnderAnOpenTabIsLogged(t *testing.T) {
	a, _, leo := newLiveApp(t)
	leo.pin(a.Poster, true)
	logged := &logLines{}
	log.SetOutput(logged)
	t.Cleanup(func() { log.SetOutput(os.Stderr) })
	leoTab := leo.listen()
	if _, err := a.DB().ExecContext(a, "ALTER TABLE _tram_auth_sessions RENAME TO zz_sessions"); err != nil {
		t.Fatal(err)
	}
	// A signal saved by another process reaches the tab through the relay.
	if _, err := a.DB().ExecContext(a, saveElsewhere, leo.account.ID); err != nil {
		t.Fatal(err)
	}
	leoTab.closed("after its session lookup failed")
	time.Sleep(10 * relayPeriod)
	out := logged.String()
	t.Logf("log after a failed lookup under an open tab:\n%s", out)
	if n := strings.Count(out, `controller error on "GET /pin-version" after response started`); n != 1 {
		t.Errorf("want one controller error line for the failed lookup, got %d", n)
	}
}

// cutShort sends n plain GETs to path and abandons each after up to 3 ms.
func cutShort(t *testing.T, leo *person, url string, n int) {
	rng := rand.New(rand.NewPCG(5, 6))
	var wg sync.WaitGroup
	for range n {
		leave := time.Duration(rng.IntN(3000)) * time.Microsecond
		wg.Go(func() {
			ctx, cancel := context.WithTimeout(t.Context(), leave)
			defer cancel()
			request, err := http.NewRequestWithContext(ctx, http.MethodGet, url, nil)
			if err != nil {
				t.Error(err)
				return
			}
			if response, err := leo.browser.Do(request); err == nil {
				response.Body.Close()
			}
		})
	}
	wg.Wait()
}

// What the page's refresh reads, GET /pins, and the list of all cards, when
// their tab closes mid-request. Counted, not asserted.
func TestZZOtherReadsCutShort(t *testing.T) {
	a, _, leo := newLiveApp(t)
	leo.pin(a.Poster, true)
	for _, path := range []string{routes.PersonalPinsPath(), routes.CardsPath(), routes.PinVersionsPath()} {
		logged := &logLines{}
		log.SetOutput(logged)
		cutShort(t, leo, a.url+path, 400)
		time.Sleep(10 * relayPeriod)
		log.SetOutput(os.Stderr)
		out := logged.String()
		line := ""
		if i := strings.Index(out, "controller error"); i >= 0 {
			line = strings.SplitN(out[i:], "\n", 2)[0]
		}
		t.Logf("400 GET %s cut short: %d controller error lines, first: %s", path, strings.Count(out, "controller error"), line)
	}
}

// The look back at the server's real two-second period.
func TestZZLookBackAtTheRealPeriod(t *testing.T) {
	if os.Getenv("ZZ_SLOW") == "" {
		t.Skip("set ZZ_SLOW=1")
	}
	a, maya, leo := newLiveApp(t)
	controllers.SlowRelay(a.otherDB.DB, 2*time.Second)
	leo.pin(a.Poster, true)
	for range 5 {
		leo.pin(a.Stalls, true)
		leo.pin(a.Stalls, false)
	}
	logged := &logLines{}
	log.SetOutput(logged)
	t.Cleanup(func() { log.SetOutput(os.Stderr) })
	leoTab := leo.through(a.other).listen()
	a.ran.take()
	a.otherRan.take()
	if _, err := a.DB().ExecContext(a, "DELETE FROM pin_signals"); err != nil {
		t.Fatal(err)
	}
	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	began := time.Now()
	message, err := leoTab.read(90 * time.Second)
	t.Logf("heard %d bytes after %.1f s, err %v", len(message), time.Since(began).Seconds(), err)
	t.Logf("statements on the tab's process meanwhile: %v", a.otherRan.take())
	t.Logf("log: %s", logged.String())
	if err != nil {
		t.Errorf("no signal within 90 s")
	}
}

// The numbering goes back and then passes the old number again before the
// reader has looked back. Does the tab hear of the change saved meanwhile?
func TestZZNumberingGoesBackAndPassesTheOldNumber(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	// Look back only after 30 reads of one second, so the test can act first.
	controllers.SlowRelay(a.otherDB.DB, time.Second)
	leo.pin(a.Poster, true) // seq 1
	maya.pin(a.Map, true)   // seq 2
	leoTab := leo.through(a.other).listen()
	if _, err := a.DB().ExecContext(a, "DELETE FROM pin_signals"); err != nil {
		t.Fatal(err)
	}
	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters") // numbered 1 again, for Leo
	// Maya's own changes pass the old number.
	maya.pin(a.Map, false)
	maya.pin(a.Map, true)
	maya.pin(a.Map, false)
	message, err := leoTab.read(45 * time.Second)
	t.Logf("Leo's tab on the other process: %d bytes, err %v", len(message), err)
	if err != nil {
		t.Errorf("the rename saved after the numbering went back never reached the tab in 45 s (the look back comes after 30 s here)")
	}
}

// PINS.md: "Deleting the newest row hands its number out again." The next
// signal then has the number the reader already passed on.
func TestZZNewestRowDeletedThenOneChange(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	// Look back after 30 reads of 100 ms, so five look backs fit in the wait.
	controllers.SlowRelay(a.otherDB.DB, 100*time.Millisecond)
	leo.pin(a.Poster, true) // numbered 1, Leo
	maya.pin(a.Map, true)   // numbered 2, Maya, the newest
	leoTab := leo.through(a.other).listen()
	logged := &logLines{}
	log.SetOutput(logged)
	t.Cleanup(func() { log.SetOutput(os.Stderr) })
	if _, err := a.DB().ExecContext(a, "DELETE FROM pin_signals WHERE seq = (SELECT MAX(seq) FROM pin_signals)"); err != nil {
		t.Fatal(err)
	}
	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	var seq int64
	if err := a.DB().QueryRowContext(a, "SELECT seq FROM pin_signals WHERE account_id = $1", leo.account.ID).Scan(&seq); err != nil {
		t.Fatal(err)
	}
	t.Logf("the rename's signal for Leo is numbered %d", seq)
	message, err := leoTab.read(15 * time.Second)
	t.Logf("Leo's tab on the other process: %d bytes, err %v; log: %q", len(message), err, logged.String())
	if err != nil {
		t.Errorf("the rename saved after the newest row was deleted never reached the tab in 15 s (look backs every 3 s here)")
	}
}
