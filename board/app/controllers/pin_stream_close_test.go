package controllers_test

import (
	"bytes"
	"context"
	"log"
	"math/rand/v2"
	"net/http"
	"os"
	"strings"
	"sync"
	"testing"
	"time"

	"example.com/board/routes"
	"github.com/coder/websocket"
)

// logLines keeps what the server logs during a test.
type logLines struct {
	mu  sync.Mutex
	buf bytes.Buffer
}

func (l *logLines) Write(p []byte) (int, error) {
	l.mu.Lock()
	defer l.mu.Unlock()
	return l.buf.Write(p)
}

func (l *logLines) String() string {
	l.mu.Lock()
	defer l.mu.Unlock()
	return l.buf.String()
}

// Browsers leave My pins all the time: during the handshake, while the
// stream looks up its session and while a signal is being written. None of
// that is a server error, so none of it may write a log line.
func TestPinStreamsThatCloseOrLeaveEarlyLogNothing(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	maya.pin(a.Poster, true)
	leo.pin(a.Poster, true)
	logged := &logLines{}
	log.SetOutput(logged)
	t.Cleanup(func() { log.SetOutput(os.Stderr) })
	leo.listen()
	leo.through(a.other).listen()

	rng := rand.New(rand.NewPCG(3, 4))
	var wg sync.WaitGroup
	for i := range 400 {
		p := leo.through([]string{a.url, a.other}[i%2])
		leave := time.Duration(rng.IntN(4000)) * time.Microsecond
		hold := time.Duration(rng.IntN(30)) * time.Millisecond
		wg.Go(func() {
			// Some leave before the handshake ends, the rest a little later.
			ctx, cancel := context.WithTimeout(t.Context(), leave)
			defer cancel()
			conn, _, err := websocket.Dial(ctx, p.url+routes.PinVersionsPath(), &websocket.DialOptions{
				HTTPClient: p.browser, HTTPHeader: http.Header{"Origin": {p.url}},
			})
			if err == nil {
				time.Sleep(hold)
				conn.CloseNow()
			}
		})
		if i%8 == 0 {
			leo.through(p.url).pin(a.Stalls, i%16 == 0)
		}
	}
	wg.Wait()
	time.Sleep(10 * relayPeriod)
	out := logged.String()
	errors, pins := strings.Count(out, "controller error"), strings.Count(out, "pins:")
	if errors != 0 || pins != 0 {
		t.Errorf("400 streams that closed early logged %d controller errors and %d pins lines:\n%s", errors, pins, out)
	}
}

// A tab that closes while its plain version check is in flight cancels the
// request. That is no server error either.
func TestPinChecksCutShortLogNothing(t *testing.T) {
	a, _, leo := newLiveApp(t)
	leo.pin(a.Poster, true)
	logged := &logLines{}
	log.SetOutput(logged)
	t.Cleanup(func() { log.SetOutput(os.Stderr) })

	rng := rand.New(rand.NewPCG(5, 6))
	var wg sync.WaitGroup
	for range 400 {
		leave := time.Duration(rng.IntN(3000)) * time.Microsecond
		wg.Go(func() {
			ctx, cancel := context.WithTimeout(t.Context(), leave)
			defer cancel()
			request, err := http.NewRequestWithContext(ctx, http.MethodGet, a.url+routes.PinVersionsPath(), nil)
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
	time.Sleep(10 * relayPeriod)
	if out := logged.String(); strings.Contains(out, "controller error") {
		t.Errorf("400 checks cut short logged %d controller errors:\n%s", strings.Count(out, "controller error"), out)
	}
}
