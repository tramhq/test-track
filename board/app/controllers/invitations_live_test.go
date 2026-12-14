package controllers_test

import (
	"crypto/rand"
	"fmt"
	"io"
	"net/http"
	"net/http/httptest"
	"net/url"
	"path/filepath"
	"strings"
	"sync"
	"testing"

	"example.com/board/app/models"
	"example.com/board/db/setup"
	"example.com/board/internal/demo"
	"example.com/board/internal/router"
	"example.com/board/internal/sqlcount"
	"example.com/board/routes"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/db"
)

// stranger adds an account that belongs to no board and signs it in
// through the first server process.
func stranger(t *testing.T, a *liveApp, email string) *person {
	t.Helper()
	secret := rand.Text()
	account, err := auth.Create(a, email, secret, false)
	if err != nil {
		t.Fatal(err)
	}
	p := &person{t: t, app: a, url: a.url, account: account, secret: secret}
	p.newBrowser().signIn(p)
	return p
}

// send posts a form with this session's form token and returns the status
// and the page. The token comes from the sign-out form, which every
// signed-in account has, on or off a board.
func (p *person) send(path string, form url.Values) (int, string) {
	p.t.Helper()
	tokens := hiddenToken.FindAllStringSubmatch(p.page(routes.SessionsPath()), -1)
	if len(tokens) != 2 {
		p.t.Fatalf("the account page has %d form tokens, want the sign-in and sign-out forms", len(tokens))
	}
	form.Set("_csrf", tokens[1][1])
	response, err := p.browser.PostForm(p.url+path, form)
	if err != nil {
		p.t.Fatal(err)
	}
	defer response.Body.Close()
	body, err := io.ReadAll(io.LimitReader(response.Body, 1<<20))
	if err != nil {
		p.t.Fatal(err)
	}
	return response.StatusCode, string(body)
}

// liveLink makes a board's invite link through the first process and
// returns its code.
func liveLink(t *testing.T, a *liveApp, manager *person, board models.Board, people int) string {
	t.Helper()
	manager.post(routes.BoardsPath(), routes.BoardInviteLinksPath(board.ID), url.Values{"link": {""}, "people": {fmt.Sprint(people)}})
	invite, err := board.Invitations().Last(a)
	if err != nil {
		t.Fatal(err)
	}
	return invite.Token
}

// Decision 5 of the code review, break m04b: with the transaction taken out
// of a join and the UPDATE's own check kept, one person who sent several
// Joins at once through both processes could use more than one place, and
// no test noticed.
func TestOnePersonJoiningThroughBothProcessesAtOnceUsesOnePlace(t *testing.T) {
	a, maya, _ := newLiveApp(t)
	const people, presses = 5, 8
	token := liveLink(t, a, maya, a.Market, people)
	before, err := a.Market.Memberships().All(a)
	if err != nil {
		t.Fatal(err)
	}
	for i := range people {
		p := stranger(t, a, fmt.Sprintf("presser%d@example.test", i))
		form := url.Values{"token": {token}, "_csrf": {p.token(routes.InvitePath(token))}}
		start := make(chan struct{})
		statuses := make([]int, presses)
		var wg sync.WaitGroup
		for n := range presses {
			// The same browser, half its requests to each process.
			through := p
			if n%2 == 1 {
				through = p.through(a.other)
			}
			wg.Go(func() {
				<-start
				response, err := through.browser.PostForm(through.url+routes.JoinsPath(), form)
				if err != nil {
					t.Error(err)
					return
				}
				response.Body.Close()
				statuses[n] = response.StatusCode
			})
		}
		close(start)
		wg.Wait()
		joined, member := 0, 0
		for _, status := range statuses {
			switch status {
			case http.StatusSeeOther:
				joined++
			case http.StatusOK:
				member++
			default:
				t.Errorf("person %d: a Join got HTTP %d", i, status)
			}
		}
		if joined != 1 || member != presses-1 {
			t.Errorf("person %d: %d Joins let them in and %d said they were on the board, want 1 and %d", i, joined, member, presses-1)
		}
	}
	after, err := a.Market.Memberships().All(a)
	if err != nil {
		t.Fatal(err)
	}
	invite, err := a.Market.Invitations().Last(a)
	if err != nil {
		t.Fatal(err)
	}
	uses, err := models.InviteUses().All(a)
	if err != nil {
		t.Fatal(err)
	}
	if len(after)-len(before) != people || invite.Joins != people || len(uses) != people {
		t.Fatalf("%d people pressed Join %d times each: %d new members, %d places used, %d uses remembered", people, presses, len(after)-len(before), invite.Joins, len(uses))
	}
}

// Decision 5, break m08: a join could save the signal row and tell no tab
// on the process that took it, and no test noticed. The other process
// learns of it from the saved row, so only the first tab shows the break.
func TestJoinSignalsTheJoinersTabsOnBothProcesses(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	leo.pin(a.Poster, true)
	maya.write(routes.BoardRemovalsPath(a.Market.ID), url.Values{"member": {leo.account.ID}})
	token := liveLink(t, a, maya, a.Market, 1)
	here, there := leo.listen(), leo.through(a.other).listen()
	mayaTab := maya.listen()

	leo.post(routes.InvitePath(token), routes.JoinsPath(), url.Values{"token": {token}})
	here.signaled("on the process that took his join")
	there.signaled("on the other process")
	mayaTab.quiet("when someone else joined")
}

// Decision 5, break m18: the other half of TestReturnCookieSettings. Over
// plain HTTP on a loopback address the cookie cannot be Secure, or the
// browser would drop it. Anywhere else it must be.
func TestReturnCookieOnLoopbackHTTP(t *testing.T) {
	a, maya, _ := newLiveApp(t)
	token := liveLink(t, a, maya, a.Market, 1)
	guest := (&person{t: t, app: a, url: a.url}).newBrowser()
	signInToken := guest.token(routes.SessionsPath())
	for _, host := range []string{"", "board.example"} {
		for name, request := range map[string]func() (*http.Request, error){
			"opening the link": func() (*http.Request, error) {
				return http.NewRequest(http.MethodGet, a.url+routes.InvitePath(token), nil)
			},
			"a join": func() (*http.Request, error) {
				form := url.Values{"token": {token}, "_csrf": {signInToken}}
				r, err := http.NewRequest(http.MethodPost, a.url+routes.JoinsPath(), strings.NewReader(form.Encode()))
				if err == nil {
					r.Header.Set("Content-Type", "application/x-www-form-urlencoded")
				}
				return r, err
			},
		} {
			r, err := request()
			if err != nil {
				t.Fatal(err)
			}
			when := name + " on loopback HTTP"
			if host != "" {
				r.Host = host
				when = name + " with the host " + host
			}
			response, err := guest.browser.Do(r)
			if err != nil {
				t.Fatal(err)
			}
			response.Body.Close()
			if response.StatusCode != http.StatusSeeOther || response.Header.Get("Location") != routes.SessionsPath() {
				t.Fatalf("%s: HTTP %d to %q, want the sign-in page", when, response.StatusCode, response.Header.Get("Location"))
			}
			cookie, err := http.ParseSetCookie(response.Header.Get("Set-Cookie"))
			if err != nil {
				t.Fatalf("%s: %v", when, err)
			}
			checkReturnCookie(t, when, cookie, token, host != "")
		}
	}
}

// Decision 2. A database the build before invite_uses migrated holds a link
// that counted joins and remembered nobody. After the migration those
// joiners stay members, the count stays, and the link does not remember
// them: one of them removed can come back through it once more.
func TestLinkJoinedBeforeTheLinkRememberedPeopleKeepsWorking(t *testing.T) {
	ctx := t.Context()
	file := filepath.Join(t.TempDir(), "board.sqlite3")
	database, err := sqlcount.Open(ctx, file, func(string) {})
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(func() { database.Close() })
	// Build the earlier schema: every migration of that build and not the
	// one after it. Tram applies all registered versions, so mark the new
	// one as done first, then take that mark away to upgrade. Only this
	// test's mark is removed, never a version that ran.
	const added = "20261214190000"
	if _, err := database.ExecContext(ctx, "CREATE TABLE tram_migrations (version TEXT PRIMARY KEY)"); err != nil {
		t.Fatal(err)
	}
	if _, err := database.ExecContext(ctx, "INSERT INTO tram_migrations (version) VALUES ($1)", added); err != nil {
		t.Fatal(err)
	}
	if err := db.Apply(ctx, database); err != nil {
		t.Fatal(err)
	}
	for _, install := range setup.Systems {
		if _, err := install(ctx, database); err != nil {
			t.Fatal(err)
		}
	}
	var tables int
	if err := database.QueryRowContext(ctx, "SELECT count(*) FROM sqlite_master WHERE type = 'table' AND name IN ('invitations', 'invite_uses')").Scan(&tables); err != nil || tables != 1 {
		t.Fatalf("the earlier schema has %d of the two invite tables, want invitations alone, err %v", tables, err)
	}
	a := &liveApp{Context: ctx, database: database, file: file}
	people := map[string]*person{}
	for _, name := range []string{"first", "other", "ana", "ben", "cleo"} {
		secret := rand.Text()
		account, err := auth.Create(a, name+"@example.test", secret, false)
		if err != nil {
			t.Fatal(err)
		}
		people[name] = &person{t: t, app: a, account: account, secret: secret}
	}
	cards, err := demo.Populate(a, people["first"].account, people["other"].account)
	if err != nil {
		t.Fatal(err)
	}
	a.Cards = cards
	// What the earlier build saved for a link for 4 that Ana and Ben used:
	// the count and two memberships, and nothing about who joined.
	token := rand.Text()
	if _, err := database.ExecContext(ctx, `INSERT INTO invitations (board_id, token, max_joins, joins, created_by) VALUES ($1, $2, 4, 2, $3)`,
		cards.Market.ID, token, people["first"].account.ID); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"ana", "ben"} {
		if _, err := database.ExecContext(ctx, `INSERT INTO memberships (account_id, board_id, display_name, manager) VALUES ($1, $2, $3, false)`,
			people[name].account.ID, cards.Market.ID, people[name].account.Email); err != nil {
			t.Fatal(err)
		}
	}

	// The upgrade.
	if _, err := database.ExecContext(ctx, "DELETE FROM tram_migrations WHERE version = $1", added); err != nil {
		t.Fatal(err)
	}
	if err := db.Apply(ctx, database); err != nil {
		t.Fatal(err)
	}
	server := httptest.NewServer(app.WithMailQueue(router.New(database), a))
	t.Cleanup(server.Close)
	a.url = server.URL
	for _, p := range people {
		p.url = server.URL
		p.newBrowser().signIn(p)
	}
	maya, ana, cleo := people["first"], people["ana"], people["cleo"]
	link := routes.InvitePath(token)

	// The earlier joiners are members and the count is kept.
	for _, name := range []string{"ana", "ben"} {
		if page := people[name].page(routes.CardPath(cards.Poster.ID)); !strings.Contains(page, cards.Poster.Title) {
			t.Errorf("%s cannot open a card of the board they joined", name)
		}
		if status, page := people[name].send(routes.JoinsPath(), url.Values{"token": {token}}); status != http.StatusOK || !strings.Contains(page, "You’re on "+cards.Market.Name) {
			t.Errorf("%s pressing Join again: HTTP %d, want 200 and You're on", name, status)
		}
	}
	boards := maya.page(routes.BoardsPath())
	for _, want := range []string{"2 of 4 joined", "ana@example.test", "ben@example.test", `value="` + link + `"`} {
		if !strings.Contains(boards, want) {
			t.Errorf("the manager's Boards page lacks %q", want)
		}
	}
	if uses, err := models.InviteUses().All(a); err != nil || len(uses) != 0 {
		t.Fatalf("the migration remembered %d people, err %v", len(uses), err)
	}

	// The link does not remember Ana. Removed, she can use one of its
	// places again.
	maya.write(routes.BoardRemovalsPath(cards.Market.ID), url.Values{"member": {ana.account.ID}})
	if page := ana.page(link); !strings.Contains(page, "Join "+cards.Market.Name) {
		t.Fatal("Ana, removed after joining before the upgrade, is not offered the link")
	}
	if status, _ := ana.send(routes.JoinsPath(), url.Values{"token": {token}}); status != http.StatusSeeOther {
		t.Fatalf("Ana's return: HTTP %d, want 303", status)
	}
	if !strings.Contains(maya.page(routes.BoardsPath()), "3 of 4 joined") {
		t.Error("Ana's return did not use a place")
	}
	// From now on the link remembers her, and its last place is Cleo's.
	maya.write(routes.BoardRemovalsPath(cards.Market.ID), url.Values{"member": {ana.account.ID}})
	if status, page := ana.send(routes.JoinsPath(), url.Values{"token": {token}}); status != http.StatusNotFound || strings.Contains(page, cards.Market.Name) {
		t.Errorf("Ana's second return: HTTP %d, want 404 with no board name", status)
	}
	if status, _ := cleo.send(routes.JoinsPath(), url.Values{"token": {token}}); status != http.StatusSeeOther {
		t.Errorf("a newcomer after the upgrade: HTTP %d, want 303", status)
	}
	if !strings.Contains(maya.page(routes.BoardsPath()), "4 of 4 joined. This link no longer lets anyone in.") {
		t.Error("the count did not reach 4 of 4")
	}
}

// page reads a page this person can open.
func (p *person) page(path string) string {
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
	return string(body)
}

// Decision 5 of the review of pull request 11, and piece r3 of decision
// 7. Another site can set the cookie that returns a person to a link, so
// its value comes in like any other code. One in lower case is put into
// capitals. One no link could have sends the person to the start page, not
// to an address of the other site's choosing.
func TestReturnCookieSetElsewhereIsCheckedAtSignIn(t *testing.T) {
	a, maya, _ := newLiveApp(t)
	token := liveLink(t, a, maya, a.Market, 1)
	sessions, err := url.Parse(a.url + routes.SessionsPath())
	if err != nil {
		t.Fatal(err)
	}
	for i, c := range []struct {
		planted, lands string
		joining        bool
	}{
		{strings.ToLower(token), routes.InvitePath(token), true},
		{token[:13] + strings.ToLower(token[13:]), routes.InvitePath(token), true},
		{"nope", "/", false},
		{strings.Repeat("1", 26), "/", false},
	} {
		secret := rand.Text()
		account, err := auth.Create(a, fmt.Sprintf("planted%d@example.test", i), secret, false)
		if err != nil {
			t.Fatal(err)
		}
		p := (&person{t: t, app: a, url: a.url, account: account, secret: secret}).newBrowser()
		p.browser.Jar.SetCookies(sessions, []*http.Cookie{{Name: "board_join", Value: c.planted, Path: routes.SessionsPath()}})
		if joining := strings.Contains(p.page(routes.SessionsPath()), "Sign in to open your invite link"); joining != c.joining {
			t.Errorf("cookie %d: the sign-in page mentions a link: %t, want %t", i, joining, c.joining)
		}
		form := url.Values{"email": {account.Email}, "password": {secret}, "_csrf": {p.token(routes.SessionsPath())}}
		response, err := p.browser.PostForm(a.url+routes.SessionsPath(), form)
		if err != nil {
			t.Fatal(err)
		}
		response.Body.Close()
		// The failure names no address, which can hold a working code.
		if response.StatusCode != http.StatusSeeOther || response.Header.Get("Location") != c.lands {
			t.Errorf("cookie %d: sign-in answered HTTP %d, not 303 to the address wanted", i, response.StatusCode)
		}
	}
}
