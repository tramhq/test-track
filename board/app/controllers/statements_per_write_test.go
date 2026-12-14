package controllers_test

// Adopted from the code review of pull request 2 (finding F1). It is
// self-contained, so the same file also runs in a copy of an earlier Board
// once the invite link's three writes are taken out of it.
// It counts the SQL statements each write runs and holds them to the
// numbers in PINS.md.

import (
	"context"
	"crypto/rand"
	"database/sql"
	"fmt"
	"io"
	"net/http"
	"net/http/cookiejar"
	"net/http/httptest"
	"net/url"
	"path/filepath"
	"regexp"
	"sort"
	"strconv"
	"strings"
	"sync"
	"testing"

	"example.com/board/db/setup"
	"example.com/board/internal/demo"
	"example.com/board/internal/router"
	"example.com/board/internal/sqlcount"
	"example.com/board/routes"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/db"
	"github.com/tramhq/tram/mail"
)

type rvApp struct {
	context.Context
	database *db.Database
	mu       sync.Mutex
	stmts    []string
	outbox   []mail.Message
}

func (a *rvApp) DB() db.Executor { return a.database.DB }
func (a *rvApp) EnqueueMail(_ context.Context, _ *sql.Tx, m mail.Message) error {
	a.mu.Lock()
	defer a.mu.Unlock()
	a.outbox = append(a.outbox, m)
	return nil
}
func (a *rvApp) add(q string) {
	a.mu.Lock()
	defer a.mu.Unlock()
	a.stmts = append(a.stmts, strings.Join(strings.Fields(q), " "))
}
func (a *rvApp) take() []string {
	a.mu.Lock()
	defer a.mu.Unlock()
	s := a.stmts
	a.stmts = nil
	return s
}

var rvToken = regexp.MustCompile(`name="_csrf" value="([^"]+)"`)

type rvBrowser struct {
	t   *testing.T
	a   *rvApp
	url string
	c   *http.Client
}

func newRvBrowser(t *testing.T, a *rvApp, u string) *rvBrowser {
	jar, _ := cookiejar.New(nil)
	return &rvBrowser{t, a, u, &http.Client{Jar: jar, CheckRedirect: func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse }}}
}

func (b *rvBrowser) token(path string) string {
	b.t.Helper()
	r, err := b.c.Get(b.url + path)
	if err != nil {
		b.t.Fatal(err)
	}
	defer r.Body.Close()
	body, _ := io.ReadAll(r.Body)
	m := rvToken.FindSubmatch(body)
	if m == nil {
		b.t.Fatalf("no token on %s: HTTP %d", path, r.StatusCode)
	}
	return string(m[1])
}

// post fetches the token first, then counts only the statements of the POST.
func (b *rvBrowser) post(name, tokenPage, path string, form url.Values) int {
	b.t.Helper()
	return b.postFor(http.StatusSeeOther, name, tokenPage, path, form)
}

// postFor is post for a write that answers with another status.
func (b *rvBrowser) postFor(status int, name, tokenPage, path string, form url.Values) int {
	b.t.Helper()
	form.Set("_csrf", b.token(tokenPage))
	b.a.take()
	r, err := b.c.PostForm(b.url+path, form)
	if err != nil {
		b.t.Fatal(err)
	}
	r.Body.Close()
	stmts := b.a.take()
	if r.StatusCode != status {
		b.t.Fatalf("%s: POST %s: HTTP %d", name, path, r.StatusCode)
	}
	if name == "" {
		return len(stmts)
	}
	kinds := map[string]int{}
	for _, s := range stmts {
		k := s
		if len(k) > 70 {
			k = k[:70]
		}
		kinds[k]++
	}
	keys := make([]string, 0, len(kinds))
	for k := range kinds {
		keys = append(keys, k)
	}
	sort.Strings(keys)
	fmt.Printf("COUNT %-28s %d statements\n", name, len(stmts))
	for _, k := range keys {
		fmt.Printf("      %dx %s\n", kinds[k], k)
	}
	return len(stmts)
}

// The statements each write runs with the signals. The comments give the
// count before them: this test on Board at 06a02b0, with its own Tram and
// internal/sqlcount copied in.
var statementsPerWrite = map[string]int{
	"sign-in (fresh browser)": 6, // 5
	"pin":                     3, // 2
	"unpin":                   3, // 2
	"rename":                  3, // 2
	"move":                    3, // 2
	"removal":                 3, // 2
	"replaced sign-in":        7, // 5
	"sign-out":                4, // 2
	"password reset":          6, // 5
	// The invite link came after the signals, so these have no earlier
	// count. A repeated join is a Join from someone already on the board.
	"new link":      2,
	"join":          6,
	"repeated join": 2,
	// A Join with a code no link could have runs the session read alone
	// and asks the database nothing about links.
	"join with a malformed code": 1,
}

func TestStatementsPerWrite(t *testing.T) {
	a := &rvApp{Context: t.Context()}
	database, err := sqlcount.Open(t.Context(), filepath.Join(t.TempDir(), "board.sqlite3"), a.add)
	if err != nil {
		t.Fatal(err)
	}
	defer database.Close()
	a.database = database
	if err := db.Apply(t.Context(), database); err != nil {
		t.Fatal(err)
	}
	for _, install := range setup.Systems {
		if _, err := install(t.Context(), database); err != nil {
			t.Fatal(err)
		}
	}
	server := httptest.NewServer(app.WithMailQueue(router.New(database), a))
	defer server.Close()
	secrets := []string{rand.Text(), rand.Text()}
	first, err := auth.Create(a, "first@example.test", secrets[0], false)
	if err != nil {
		t.Fatal(err)
	}
	other, err := auth.Create(a, "other@example.test", secrets[1], false)
	if err != nil {
		t.Fatal(err)
	}
	cards, err := demo.Populate(a, first, other)
	if err != nil {
		t.Fatal(err)
	}
	id := func(n int64) string { return strconv.FormatInt(n, 10) }
	counted := func(name string, n int) {
		t.Helper()
		if want, ok := statementsPerWrite[name]; !ok || n != want {
			t.Errorf("%s ran %d statements, want %d", name, n, want)
		}
	}
	maya, leo := newRvBrowser(t, a, server.URL), newRvBrowser(t, a, server.URL)
	sessions := routes.SessionsPath()
	counted("sign-in (fresh browser)", maya.post("sign-in (fresh browser)", sessions, sessions, url.Values{"email": {first.Email}, "password": {secrets[0]}}))
	leo.post("", sessions, sessions, url.Values{"email": {other.Email}, "password": {secrets[1]}})
	list := routes.CardsPath()
	counted("pin", maya.post("pin", list, routes.PersonalPinsPath(), url.Values{"card_id": {id(cards.Poster.ID)}, "pinned": {"true"}}))
	leo.post("", list, routes.PersonalPinsPath(), url.Values{"card_id": {id(cards.Poster.ID)}, "pinned": {"true"}})
	counted("unpin", maya.post("unpin", list, routes.PersonalPinsPath(), url.Values{"card_id": {id(cards.Poster.ID)}, "pinned": {"false"}}))
	counted("rename", maya.post("rename", list, routes.CardRenamesPath(cards.Poster.ID), url.Values{"from": {id(cards.Market.ID)}, "original": {cards.Poster.Title}, "title": {"Hang the posters"}}))
	counted("move", maya.post("move", list, routes.CardMovesPath(cards.Poster.ID), url.Values{"from": {id(cards.Market.ID)}, "to": {id(cards.Site.ID)}}))
	counted("removal", maya.post("removal", list, routes.BoardRemovalsPath(cards.Market.ID), url.Values{"member": {other.ID}}))
	counted("new link", maya.post("new link", routes.BoardsPath(), routes.BoardInviteLinksPath(cards.Market.ID), url.Values{"link": {""}, "people": {"2"}}))
	var link string
	if err := database.QueryRowContext(a, "SELECT token FROM invitations WHERE board_id = $1", cards.Market.ID).Scan(&link); err != nil {
		t.Fatal(err)
	}
	counted("join", leo.post("join", routes.InvitePath(link), routes.JoinsPath(), url.Values{"token": {link}}))
	counted("repeated join", leo.postFor(http.StatusOK, "repeated join", list, routes.JoinsPath(), url.Values{"token": {link}}))
	counted("join with a malformed code", leo.postFor(http.StatusNotFound, "join with a malformed code", list, routes.JoinsPath(), url.Values{"token": {"nope"}}))
	counted("replaced sign-in", leo.post("replaced sign-in", sessions, sessions, url.Values{"email": {other.Email}, "password": {secrets[1]}}))
	counted("sign-out", leo.post("sign-out", list, routes.SignOutsPath(), url.Values{}))
	forgot := newRvBrowser(t, a, server.URL)
	forgot.post("", routes.PasswordsPath(), routes.PasswordsPath(), url.Values{"email": {other.Email}})
	a.mu.Lock()
	code, _, _ := strings.Cut(a.outbox[len(a.outbox)-1].Text, "\n")
	a.mu.Unlock()
	secret := rand.Text()
	counted("password reset", forgot.post("password reset", routes.PasswordResetsPath(), routes.PasswordResetsPath(), url.Values{"code": {code}, "password": {secret}, "confirmation": {secret}}))
}
