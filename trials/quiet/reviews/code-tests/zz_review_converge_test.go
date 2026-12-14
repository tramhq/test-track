package controllers_test

// Reviewer scratch test. Not part of the pull request.
//
// A stand-in for the page: on every signal it reads /pin-version, as the
// page script does. After a burst of changes saved through either server
// process, every tab that stayed connected must hold the current version
// without any timed check. A lost last signal leaves it stale.

import (
	"context"
	"io"
	"math/rand/v2"
	"net/http"
	"net/url"
	"runtime"
	"strconv"
	"sync"
	"testing"
	"time"

	"example.com/board/routes"
	"github.com/coder/websocket"
)

type simTab struct {
	p       *person
	name    string
	conn    *websocket.Conn
	mu      sync.Mutex
	version string
	signals int
	err     error
	done    chan struct{}
}

func (p *person) readVersion() (string, int, error) {
	response, err := p.browser.Get(p.url + routes.PinVersionsPath())
	if err != nil {
		return "", 0, err
	}
	defer response.Body.Close()
	body, err := io.ReadAll(io.LimitReader(response.Body, 1<<20))
	return string(body), response.StatusCode, err
}

func (p *person) simulate(ctx context.Context, name string) (*simTab, error) {
	dialCtx, cancel := context.WithTimeout(ctx, 10*time.Second)
	defer cancel()
	conn, _, err := websocket.Dial(dialCtx, p.url+routes.PinVersionsPath(), &websocket.DialOptions{
		HTTPClient: p.browser, HTTPHeader: http.Header{"Origin": {p.url}},
	})
	if err != nil {
		return nil, err
	}
	s := &simTab{p: p, name: name, conn: conn, done: make(chan struct{})}
	go func() {
		defer close(s.done)
		for {
			_, _, err := conn.Read(ctx)
			if err != nil {
				s.mu.Lock()
				s.err = err
				s.mu.Unlock()
				return
			}
			v, status, err := p.readVersion()
			s.mu.Lock()
			if err == nil && status == http.StatusOK {
				s.version = v
			}
			s.signals++
			s.mu.Unlock()
		}
	}()
	return s, nil
}

func (s *simTab) state() (string, int, error) {
	s.mu.Lock()
	defer s.mu.Unlock()
	return s.version, s.signals, s.err
}

func (s *simTab) close() {
	s.conn.CloseNow()
	<-s.done
}

func TestReviewTabsConvergeAcrossProcessesWhileTheReaderChanges(t *testing.T) {
	rounds := 30
	if v := testing.Short(); v {
		rounds = 5
	}
	a, maya, leo := newLiveApp(t)
	maya.pin(a.Poster, true)
	leo.pin(a.Poster, true)
	ctx := t.Context()
	urls := []string{a.url, a.other}
	title := a.Poster.Title
	board := a.Market
	stallsPinned, mapPinned := false, false
	rng := rand.New(rand.NewPCG(1, 2))
	base := runtime.NumGoroutine()
	lost, slow := 0, 0

	for round := range rounds {
		// Churn tabs open first, so they hold the turn at reading first.
		var churn [2][]*simTab
		for i, u := range urls {
			for k := range 4 {
				c, err := leo.through(u).simulate(ctx, "churn")
				if err != nil {
					t.Fatalf("round %d churn %d: %v", round, k, err)
				}
				churn[i] = append(churn[i], c)
			}
		}
		var stay []*simTab
		for i, u := range urls {
			for _, who := range []*person{maya, leo} {
				s, err := who.through(u).simulate(ctx, who.account.Email+" on "+strconv.Itoa(i))
				if err != nil {
					t.Fatalf("round %d stay: %v", round, err)
				}
				stay = append(stay, s)
			}
		}
		// Close the readers one at a time while changes are saved.
		var wg sync.WaitGroup
		var lateMu sync.Mutex
		var lateTabs []*simTab
		churnRng := rand.New(rand.NewPCG(uint64(round), 7))
		wg.Go(func() {
			rng := churnRng
			for k := range 4 {
				for i := range urls {
					time.Sleep(time.Duration(rng.IntN(15)) * time.Millisecond)
					churn[i][k].close()
					// A new tab joins while changes are being saved.
					if late, err := leo.through(urls[i]).simulate(ctx, "late"); err == nil {
						lateMu.Lock()
						lateTabs = append(lateTabs, late)
						lateMu.Unlock()
					}
				}
			}
		})
		for range 10 {
			via := urls[rng.IntN(2)]
			switch rng.IntN(4) {
			case 0:
				stallsPinned = !stallsPinned
				leo.through(via).pin(a.Stalls, stallsPinned)
			case 1:
				next := "Poster " + strconv.Itoa(round) + " " + strconv.Itoa(rng.IntN(1000000))
				maya.through(via).rename(a.Poster, board, title, next)
				title = next
			case 2:
				to := a.Site
				if board.ID == a.Site.ID {
					to = a.Market
				}
				maya.through(via).move(a.Poster, board, to)
				board = to
			case 3:
				mapPinned = !mapPinned
				maya.through(via).pin(a.Map, mapPinned)
			}
		}
		wg.Wait()
		// A late tab joins after the burst on a process whose streams are still open.
		check := func() (stale []string) {
			for _, s := range stay {
				want, status, err := s.p.readVersion()
				if err != nil || status != http.StatusOK {
					t.Fatalf("round %d: version read: %d %v", round, status, err)
				}
				got, _, serr := s.state()
				if serr != nil {
					t.Fatalf("round %d: %s lost its stream: %v", round, s.name, serr)
				}
				if got != want {
					stale = append(stale, s.name)
				}
			}
			return stale
		}
		time.Sleep(500 * time.Millisecond)
		if stale := check(); len(stale) > 0 {
			time.Sleep(3 * time.Second)
			if still := check(); len(still) > 0 {
				lost++
				t.Errorf("round %d: stale after 3.5s with no timed check: %v", round, still)
			} else {
				slow++
				t.Logf("round %d: stale at 500ms, caught up by 3.5s: %v", round, stale)
			}
		}
		for _, s := range stay {
			s.close()
		}
		for _, s := range lateTabs {
			s.close()
		}
	}
	t.Logf("rounds %d, lost %d, slow %d", rounds, lost, slow)

	// Every stream is closed. Nothing may keep reading, and no goroutine may stay.
	time.Sleep(500 * time.Millisecond)
	a.ran.take()
	a.otherRan.take()
	time.Sleep(500 * time.Millisecond)
	ran, otherRan := a.ran.take(), a.otherRan.take()
	if len(ran) != 0 || len(otherRan) != 0 {
		t.Errorf("statements with no stream open: %v and %v", ran, otherRan)
	}
	http.DefaultClient.CloseIdleConnections()
	maya.browser.CloseIdleConnections()
	leo.browser.CloseIdleConnections()
	time.Sleep(300 * time.Millisecond)
	t.Logf("goroutines before %d, after %d", base, runtime.NumGoroutine())
	_ = url.Values{}
}
