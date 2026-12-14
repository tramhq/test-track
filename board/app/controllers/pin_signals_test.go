package controllers_test

import (
	"context"
	"crypto/rand"
	"database/sql"
	"errors"
	"io"
	"net/http"
	"net/http/cookiejar"
	"net/http/httptest"
	"net/url"
	"path/filepath"
	"regexp"
	"slices"
	"strconv"
	"strings"
	"sync"
	"testing"
	"time"

	"example.com/board/app/controllers"
	"example.com/board/app/models"
	"example.com/board/db/setup"
	"example.com/board/internal/demo"
	"example.com/board/internal/router"
	"example.com/board/internal/sqlcount"
	"example.com/board/routes"
	"github.com/coder/websocket"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/db"
	"github.com/tramhq/tram/mail"
)

// The whole message. It names no card, board, person or token.
const signal = `<turbo-stream action="update" target="pins-changed"><template></template></turbo-stream>`

func TestPinSignalsAreSavedForAccountsWhoCanSeeTheCardTheyPinned(t *testing.T) {
	g := newTeam(t)
	pins := routes.PersonalPinsPath()
	g.maya.Post(pins, pinForm(g.Poster, true)).AssertRedirect(pins)
	g.maya.Post(pins, pinForm(g.Map, true)).AssertRedirect(pins)
	g.leo.Post(pins, pinForm(g.Poster, true)).AssertRedirect(pins)
	both := []string{g.first.ID, g.second.ID}
	slices.Sort(both)
	last, err := models.LastPinSignal(g.maya)
	if err != nil {
		t.Fatal(err)
	}
	for _, tc := range []struct {
		name     string
		card     models.Card
		from, to models.Board
		want     []string
	}{
		{"a card both pinned on a shared board", g.Poster, g.Market, g.Market, both},
		{"a card only Maya pinned", g.Map, g.Site, g.Site, []string{g.first.ID}},
		{"a card nobody pinned", g.Stalls, g.Market, g.Market, nil},
		{"a board Leo cannot open", g.Poster, g.Studio, g.Studio, []string{g.first.ID}},
		{"a move away from Leo's board", g.Poster, g.Market, g.Studio, both},
		{"a move to Leo's board", g.Poster, g.Studio, g.Site, both},
	} {
		got, err := models.SignalCardPins(g.maya, "a server", tc.card.ID, tc.from.ID, tc.to.ID)
		slices.Sort(got)
		if err != nil || !slices.Equal(got, tc.want) {
			t.Errorf("%s: got %d accounts, want %d, err %v", tc.name, len(got), len(tc.want), err)
		}
		// Every statement numbers its signals above all earlier ones.
		saved, err := models.PinSignalsAfter(g.maya, last)
		if err != nil || len(saved) != len(tc.want) {
			t.Fatalf("%s: %d new signals, want %d, err %v", tc.name, len(saved), len(tc.want), err)
		}
		for _, signal := range saved {
			if signal.Seq != last+1 || signal.Server != "a server" || !slices.Contains(tc.want, signal.AccountID) {
				t.Errorf("%s: signal %d from %q, want %d", tc.name, signal.Seq, signal.Server, last+1)
			}
		}
		if len(saved) > 0 {
			last++
		}
	}
	// Each account keeps one row however often it is signaled.
	if all, err := models.PinSignalsAfter(g.maya, 0); err != nil || len(all) != 2 {
		t.Errorf("%d rows for two accounts, err %v", len(all), err)
	}
	if _, err := models.PinSignals().Create(g.maya, models.PinSignalParams{AccountID: g.first.ID, Seq: 1}); err == nil {
		t.Error("a signal was created with a chosen number")
	}
}

func TestPinStreamNeedsSignInAndTheSameOrigin(t *testing.T) {
	g := newTeam(t)
	check := routes.PinVersionsPath()
	guest := g.maya.NewBrowser()
	guest.GetWithHeader(check, "Upgrade", "websocket").AssertStatus(http.StatusUnauthorized)
	// Test requests carry no Origin header, like a script outside a browser.
	g.leo.GetWithHeader(check, "Upgrade", "websocket").AssertStatus(http.StatusForbidden)
	// Tabs opened by an earlier build keep reading the version here.
	version := g.leo.GetWithHeader(check, "Accept", "*/*")
	version.AssertHeader("Content-Type", "text/plain; charset=utf-8")
	version.AssertHeader("Cache-Control", "no-store")
}

// liveApp serves the app on real listeners. A stream needs a connection
// to take over. Two database handles on one file, each with its own
// router, stand for two server processes. A browser's cookies work on both.
type liveApp struct {
	demo.Cards
	context.Context
	database *db.Database
	otherDB  *db.Database // the second process's own handle
	file     string       // the database file every process opens
	url      string       // the server most requests go through
	other    string       // a second server process on the same database
	ran      tally        // the statements of the first process
	otherRan tally        // and of the second
	mu       sync.Mutex
	outbox   []mail.Message
}

// tally counts a server's SQL statements by kind.
type tally struct {
	mu    sync.Mutex
	kinds map[string]int
}

func (c *tally) add(query string) {
	c.mu.Lock()
	defer c.mu.Unlock()
	if c.kinds == nil {
		c.kinds = make(map[string]int)
	}
	c.kinds[sqlcount.Kind(query)]++
}

// take returns the counts since the last call.
func (c *tally) take() map[string]int {
	c.mu.Lock()
	defer c.mu.Unlock()
	kinds := c.kinds
	c.kinds = nil
	return kinds
}

func (a *liveApp) DB() db.Executor { return a.database.DB }

func (a *liveApp) EnqueueMail(_ context.Context, _ *sql.Tx, message mail.Message) error {
	a.mu.Lock()
	defer a.mu.Unlock()
	a.outbox = append(a.outbox, message)
	return nil
}

func (a *liveApp) lastMail() string {
	a.mu.Lock()
	defer a.mu.Unlock()
	if len(a.outbox) == 0 {
		return ""
	}
	return a.outbox[len(a.outbox)-1].Text
}

type person struct {
	t       *testing.T
	app     *liveApp
	url     string
	account auth.Account
	secret  string
	browser *http.Client
}

// through sends this person's next requests to that server, in the same browser.
func (p *person) through(url string) *person {
	q := *p
	q.url = url
	return &q
}

func newLiveApp(t *testing.T) (*liveApp, *person, *person) {
	t.Helper()
	a := &liveApp{Context: t.Context()}
	file := filepath.Join(t.TempDir(), "board.sqlite3")
	a.file = file
	for _, server := range []struct {
		url *string
		ran *tally
	}{{&a.url, &a.ran}, {&a.other, &a.otherRan}} {
		database, err := sqlcount.Open(t.Context(), file, server.ran.add)
		if err != nil {
			t.Fatal(err)
		}
		t.Cleanup(func() { database.Close() })
		if a.database != nil {
			a.otherDB = database
		}
		if a.database == nil {
			a.database = database
			if err := db.Apply(t.Context(), database); err != nil {
				t.Fatal(err)
			}
			for _, install := range setup.Systems {
				if _, err := install(t.Context(), database); err != nil {
					t.Fatal(err)
				}
			}
		}
		listener := httptest.NewServer(app.WithMailQueue(router.New(database), a))
		t.Cleanup(listener.Close)
		*server.url = listener.URL
	}
	people := make([]*person, 2)
	for i, email := range []string{"first@example.test", "other@example.test"} {
		secret := rand.Text()
		account, err := auth.Create(a, email, secret, false)
		if err != nil {
			t.Fatal(err)
		}
		people[i] = &person{t: t, app: a, url: a.url, account: account, secret: secret}
	}
	cards, err := demo.Populate(a, people[0].account, people[1].account)
	if err != nil {
		t.Fatal(err)
	}
	a.Cards = cards
	for _, p := range people {
		p.newBrowser().signIn(p)
	}
	return a, people[0], people[1]
}

func (p *person) newBrowser() *person {
	p.t.Helper()
	jar, err := cookiejar.New(nil)
	if err != nil {
		p.t.Fatal(err)
	}
	p.browser = &http.Client{Jar: jar, CheckRedirect: func(*http.Request, []*http.Request) error {
		return http.ErrUseLastResponse
	}}
	return p
}

var hiddenToken = regexp.MustCompile(`name="_csrf" value="([^"]+)"`)

// token reads the form token from a page, as a browser would submit it.
func (p *person) token(path string) string {
	p.t.Helper()
	response, err := p.browser.Get(p.url + path)
	if err != nil {
		p.t.Fatal(err)
	}
	defer response.Body.Close()
	body, err := io.ReadAll(io.LimitReader(response.Body, 1<<20))
	if err != nil {
		p.t.Fatal(err)
	}
	match := hiddenToken.FindSubmatch(body)
	if response.StatusCode != http.StatusOK || match == nil {
		p.t.Fatalf("no form token on %s, HTTP %d", path, response.StatusCode)
	}
	return string(match[1])
}

func (p *person) post(tokenPage, path string, form url.Values) {
	p.t.Helper()
	form.Set("_csrf", p.token(tokenPage))
	response, err := p.browser.PostForm(p.url+path, form)
	if err != nil {
		p.t.Fatal(err)
	}
	response.Body.Close()
	if response.StatusCode != http.StatusSeeOther {
		p.t.Fatalf("POST %s: HTTP %d", path, response.StatusCode)
	}
}

// signIn uses this browser's cookies to sign in as who, possibly someone else.
func (p *person) signIn(who *person) {
	p.t.Helper()
	p.post(routes.SessionsPath(), routes.SessionsPath(), url.Values{"email": {who.account.Email}, "password": {who.secret}})
}

func (p *person) write(path string, form url.Values) {
	p.t.Helper()
	p.post(routes.CardsPath(), path, form)
}

func (p *person) pin(card models.Card, pinned bool) {
	p.t.Helper()
	p.write(routes.PersonalPinsPath(), url.Values{"card_id": {strconv.FormatInt(card.ID, 10)}, "pinned": {strconv.FormatBool(pinned)}})
}

func (p *person) rename(card models.Card, board models.Board, from, to string) {
	p.t.Helper()
	p.write(routes.CardRenamesPath(card.ID), url.Values{"from": {strconv.FormatInt(board.ID, 10)}, "original": {from}, "title": {to}})
}

func (p *person) move(card models.Card, from, to models.Board) {
	p.t.Helper()
	p.write(routes.CardMovesPath(card.ID), url.Values{"from": {strconv.FormatInt(from.ID, 10)}, "to": {strconv.FormatInt(to.ID, 10)}})
}

type tab struct {
	t    *testing.T
	name string
	conn *websocket.Conn
}

func (p *person) dial(origin string) (*websocket.Conn, *http.Response, error) {
	ctx, cancel := context.WithTimeout(p.t.Context(), 5*time.Second)
	defer cancel()
	return websocket.Dial(ctx, p.url+routes.PinVersionsPath(), &websocket.DialOptions{
		HTTPClient: p.browser, HTTPHeader: http.Header{"Origin": {origin}},
	})
}

// listen opens My pins' stream and reads the signal sent on connection.
func (p *person) listen() *tab {
	p.t.Helper()
	conn, _, err := p.dial(p.url)
	if err != nil {
		p.t.Fatalf("%s could not open a stream: %v", p.account.Email, err)
	}
	p.t.Cleanup(func() { conn.CloseNow() })
	opened := &tab{p.t, p.account.Email, conn}
	opened.signaled("on connection")
	return opened
}

func (p *person) refused(origin string, status int) {
	p.t.Helper()
	conn, response, err := p.dial(origin)
	if err == nil {
		conn.CloseNow()
		p.t.Fatalf("a stream opened for origin %q", origin)
	}
	if response == nil || response.StatusCode != status {
		p.t.Fatalf("stream refusal for origin %q: %v, want HTTP %d", origin, err, status)
	}
}

func (w *tab) read(wait time.Duration) (string, error) {
	ctx, cancel := context.WithTimeout(w.t.Context(), wait)
	defer cancel()
	_, data, err := w.conn.Read(ctx)
	return string(data), err
}

func (w *tab) signaled(when string) {
	w.t.Helper()
	if message, err := w.read(5 * time.Second); err != nil || message != signal {
		w.t.Fatalf("%s got no plain signal %s: %d bytes, %v", w.name, when, len(message), err)
	}
}

// quiet ends the tab. A read that times out closes its connection.
func (w *tab) quiet(when string) {
	w.t.Helper()
	if message, err := w.read(300 * time.Millisecond); !errors.Is(err, context.DeadlineExceeded) {
		w.t.Fatalf("%s got an unexpected signal or lost the stream %s: %d bytes, %v", w.name, when, len(message), err)
	}
}

func (w *tab) closed(when string) {
	w.t.Helper()
	if message, err := w.read(5 * time.Second); err == nil || errors.Is(err, context.DeadlineExceeded) {
		w.t.Fatalf("%s kept the stream %s: %d bytes, %v", w.name, when, len(message), err)
	}
}

func TestPinSignalsReachOnlyAccountsWhoseListCanChange(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	maya.pin(a.Poster, true)
	maya.pin(a.Map, true)
	leo.pin(a.Poster, true)
	mayaTab, leoTab := maya.listen(), leo.listen()

	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	mayaTab.signaled("after renaming a card both pinned")
	leoTab.signaled("after a teammate renamed his pinned card")

	// A stale form and an unchanged title save nothing and signal nobody.
	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	maya.rename(a.Map, a.Site, a.Map.Title, "Map the main entrance")
	mayaTab.signaled("after renaming a card only she pinned")

	maya.move(a.Poster, a.Market, a.Studio)
	mayaTab.signaled("after moving the card")
	leoTab.signaled("after the card left his boards")
	maya.rename(a.Poster, a.Studio, "Hang the posters", "Print the posters again")
	mayaTab.signaled("after renaming the card on her private board")
	maya.move(a.Poster, a.Studio, a.Market)
	mayaTab.signaled("after moving the card back")
	leoTab.signaled("after the card came back")

	leo.pin(a.Stalls, true)
	leoTab.signaled("after he pinned a card in another tab")
	maya.write(routes.BoardRemovalsPath(a.Market.ID), url.Values{"member": {leo.account.ID}})
	leoTab.signaled("after losing a board")

	// Every signal above was read. Anything left over went to the wrong tab.
	leoTab.quiet("for changes that cannot alter his list")
	mayaTab.quiet("for Leo's own pins and access")
}

func TestPinStreamEndsWithItsSession(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	leo.pin(a.Poster, true)
	guest := (&person{t: t, app: a, url: a.url}).newBrowser()
	guest.refused(a.url, http.StatusUnauthorized)
	leo.refused("https://elsewhere.example", http.StatusForbidden)

	// Signing out in one tab ends the stream of another.
	leoTab := leo.listen()
	leo.write(routes.SignOutsPath(), url.Values{})
	leoTab.closed("after signing out")
	leo.refused(a.url, http.StatusUnauthorized)

	// Signing in again, here as someone else, replaces the session.
	leo.signIn(leo)
	leoTab = leo.listen()
	leo.signIn(maya)
	leoTab.closed("after the browser signed in again")
	leo.newBrowser().signIn(leo)

	// An expired session hears nothing more, whatever the browser does.
	leoTab, mayaTab := leo.listen(), maya.listen()
	if _, err := a.DB().ExecContext(a, "UPDATE _tram_auth_sessions SET expires_at = 0 WHERE account_id = $1", leo.account.ID); err != nil {
		t.Fatal(err)
	}
	maya.pin(a.Poster, true)
	mayaTab.signaled("after her own pin")
	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	mayaTab.signaled("after her rename")
	leoTab.closed("after his session expired")

	// A password reset signs the account out everywhere, from any browser.
	leo.newBrowser().signIn(leo)
	leoTab = leo.listen()
	forgot := (&person{t: t, app: a, url: a.url}).newBrowser()
	forgot.post(routes.PasswordsPath(), routes.PasswordsPath(), url.Values{"email": {leo.account.Email}})
	code, _, _ := strings.Cut(a.lastMail(), "\n")
	secret := rand.Text()
	forgot.post(routes.PasswordResetsPath(), routes.PasswordResetsPath(), url.Values{
		"code": {code}, "password": {secret}, "confirmation": {secret},
	})
	leoTab.closed("after a password reset")
	leo.refused(a.url, http.StatusUnauthorized)
	mayaTab.quiet("for Leo's sessions")
}

// Leo's and Maya's tabs stay connected to one server process while the
// changes are saved through the other.
func TestPinSignalsCrossToAnotherServerProcess(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	maya.pin(a.Poster, true)
	leo.pin(a.Poster, true)
	// The first stream to open reads for its process. When it ends,
	// another takes over.
	reader := leo.listen()
	mayaTab, leoTab := maya.listen(), leo.listen()
	reader.conn.CloseNow()
	elsewhere := maya.through(a.other)

	elsewhere.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	mayaTab.signaled("after her rename through the other process")
	leoTab.signaled("after a rename through the other process")
	// Nobody pinned the map, so nobody hears of it.
	elsewhere.rename(a.Map, a.Site, a.Map.Title, "Map the main entrance")

	leo.through(a.other).pin(a.Stalls, true)
	leoTab.signaled("after his pin through the other process")
	elsewhere.move(a.Poster, a.Market, a.Studio)
	mayaTab.signaled("after her move through the other process")
	leoTab.signaled("after the card left his boards")
	elsewhere.write(routes.BoardRemovalsPath(a.Market.ID), url.Values{"member": {leo.account.ID}})
	leoTab.signaled("after losing a board through the other process")

	// It works both ways, and the saving process tells its own tabs once.
	otherTab := leo.through(a.other).listen()
	leo.pin(a.Map, true)
	leoTab.signaled("after a pin through his tab's own process")
	otherTab.signaled("after a pin through the first process")

	leoTab.quiet("after every signal was read")
	otherTab.quiet("after every signal was read")
	mayaTab.quiet("for Leo's own pins and access")
}

func TestPinStreamEndsWhenAnotherServerProcessEndsItsSession(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	leoTab := leo.listen()
	leo.through(a.other).write(routes.SignOutsPath(), url.Values{})
	leoTab.closed("after signing out through the other process")
	leo.refused(a.url, http.StatusUnauthorized)

	leo.signIn(leo)
	leoTab = leo.listen()
	leo.through(a.other).signIn(maya)
	leoTab.closed("after signing in as someone else through the other process")
	leo.newBrowser().signIn(leo)

	leoTab, mayaTab := leo.listen(), maya.listen()
	forgot := (&person{t: t, app: a, url: a.other}).newBrowser()
	forgot.post(routes.PasswordsPath(), routes.PasswordsPath(), url.Values{"email": {leo.account.Email}})
	code, _, _ := strings.Cut(a.lastMail(), "\n")
	secret := rand.Text()
	forgot.post(routes.PasswordResetsPath(), routes.PasswordResetsPath(), url.Values{
		"code": {code}, "password": {secret}, "confirmation": {secret},
	})
	leoTab.closed("after a password reset through the other process")
	leo.refused(a.url, http.StatusUnauthorized)
	mayaTab.quiet("for Leo's sessions")
}

// A server started on a database without the signals table still saves
// changes. It refuses streams, so each tab keeps to its timed check.
func TestPinsWorkWithoutTheSignalsTable(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	leo.pin(a.Poster, true)
	if _, err := a.DB().ExecContext(a, "DROP TABLE pin_signals"); err != nil {
		t.Fatal(err)
	}
	leo.refused(a.url, http.StatusInternalServerError)
	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	leo.pin(a.Stalls, true)
	response, err := leo.browser.Get(a.url + routes.PinVersionsPath())
	if err != nil {
		t.Fatal(err)
	}
	response.Body.Close()
	if response.StatusCode != http.StatusOK {
		t.Errorf("the timed check got HTTP %d", response.StatusCode)
	}
	cards, err := models.ListCards(a, leo.account.ID, true)
	if err != nil || len(cards) != 2 || cards[1].Title != "Hang the posters" {
		t.Errorf("Leo's pins after the changes: %d cards, err %v", len(cards), err)
	}
}

// The tests read signals every 20ms. A server reads every two seconds.
const relayPeriod = 20 * time.Millisecond

// A process pays for its open streams with one small read each period,
// however many they are. With none it runs nothing, and neither does a
// process whose tabs are all connected elsewhere.
func TestQuietPinStreamsCostOneSmallReadEachPeriod(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	maya.pin(a.Poster, true)
	leo.pin(a.Poster, true)
	quiet := func(when string, readers bool) {
		t.Helper()
		// Let the requests above finish before counting.
		time.Sleep(5 * relayPeriod)
		a.ran.take()
		a.otherRan.take()
		const periods = 15
		time.Sleep(periods * relayPeriod)
		ran, otherRan := a.ran.take(), a.otherRan.take()
		reads := ran["signal read"]
		delete(ran, "signal read")
		// Now and then the reader checks that the numbering has not gone back.
		if looks := ran["signal start"]; looks <= reads/controllers.PinRelayLooksBack+1 {
			delete(ran, "signal start")
		}
		if len(ran) != 0 || len(otherRan) != 0 {
			t.Errorf("%s: other statements %v, on the second process %v", when, ran, otherRan)
		}
		// A busy machine can skip periods. It cannot add reads.
		if readers && (reads == 0 || reads > periods+5) {
			t.Errorf("%s: %d signal reads in %d periods", when, reads, periods)
		}
		if !readers && reads != 0 {
			t.Errorf("%s: %d signal reads with nobody listening", when, reads)
		}
	}
	quiet("with no tab", false)
	tabs := []*tab{leo.listen()}
	quiet("with one tab", true)
	for range 7 {
		tabs = append(tabs, leo.listen(), maya.listen())
	}
	quiet("with fifteen tabs", true)
	for _, tab := range tabs {
		tab.conn.CloseNow()
	}
	quiet("after every tab closed", false)
}
