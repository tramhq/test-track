package controllers_test

import (
	"net/http"
	"os"
	"path/filepath"
	"regexp"
	"strconv"
	"strings"
	"testing"

	"example.com/board/app/models"
	"example.com/board/apptest"
	"example.com/board/routes"
	tramtest "github.com/tramhq/tram/apptest"
	"github.com/tramhq/tram/apptest/authtest"
	"github.com/tramhq/tram/auth"
)

var (
	formElement  = regexp.MustCompile(`(?s)<form\b.*?</form>`)
	inputElement = regexp.MustCompile(`<input\b[^>]*>`)
	shownLink    = regexp.MustCompile(`name="link" value="([^"]*)"`)
)

// boardSection is the part of a Boards page about one board.
func boardSection(t *testing.T, page tramtest.Response, board models.Board) string {
	t.Helper()
	body := page.Body()
	start := strings.Index(body, `<section id="board-`+strconv.FormatInt(board.ID, 10)+`">`)
	if start < 0 {
		t.Fatalf("the page has no section for board %d", board.ID)
	}
	end := strings.Index(body[start:], "</section>")
	if end < 0 {
		t.Fatalf("the section for board %d does not end", board.ID)
	}
	return body[start : start+end]
}

// inviteFormHTML is the form in a board's section that makes or replaces
// its link.
func inviteFormHTML(t *testing.T, section string, board models.Board) string {
	t.Helper()
	for _, form := range formElement.FindAllString(section, -1) {
		if strings.Contains(form, `action="`+routes.BoardInviteLinksPath(board.ID)+`"`) {
			return form
		}
	}
	t.Fatalf("board %d has no invite form", board.ID)
	return ""
}

// inviteForm fills in a board's invite form as this manager's Boards page
// shows it now. The form says which link the page showed, or that it
// showed none. A test that keeps one and posts it later posts an outdated
// page.
func inviteForm(t *testing.T, manager *apptest.Session, board models.Board, people int) apptest.Form {
	t.Helper()
	form := inviteFormHTML(t, boardSection(t, manager.Get(routes.BoardsPath()), board), board)
	shown := shownLink.FindStringSubmatch(form)
	if shown == nil {
		t.Fatal("the invite form does not say which link its page showed")
	}
	return apptest.Form{"link": shown[1], "people": strconv.Itoa(people)}
}

// inviteToken reads the board's current link as a manager would copy it.
func inviteToken(t *testing.T, g team, board models.Board) string {
	t.Helper()
	invite, err := board.Invitations().Last(g.maya)
	if err != nil {
		t.Fatal(err)
	}
	g.maya.Get(routes.BoardsPath()).AssertContains(`value="` + routes.InvitePath(invite.Token) + `"`)
	return invite.Token
}

// newcomer signs a fresh browser in with one of the fixture accounts.
func newcomer(g team, name string) *apptest.Session {
	browser := g.maya.NewBrowser()
	return browser.As(browser.LoginAccount(name))
}

// soleManager signs in a fixture account that manages this board and
// belongs to no other. The team's first account manages every board, so it
// cannot show what a manager may do to a board that is not theirs, or two
// managers of one board.
func soleManager(t *testing.T, g team, board models.Board) (*apptest.Session, auth.Account) {
	t.Helper()
	browser := g.maya.NewBrowser()
	account := browser.LoginAccount("sixth")
	params := models.MembershipParams{AccountID: account.ID, DisplayName: account.Email, Manager: true}
	if _, err := board.Memberships().Create(g.maya, params); err != nil {
		t.Fatal(err)
	}
	return browser.As(account), account
}

func join(s *apptest.Session, token string) tramtest.Response {
	return s.Post(routes.JoinsPath(), apptest.Form{"token": token})
}

func joinCount(t *testing.T, g team, board models.Board) (joins, members int) {
	t.Helper()
	invite, err := board.Invitations().Last(g.maya)
	if err != nil {
		t.Fatal(err)
	}
	all, err := board.Memberships().All(g.maya)
	if err != nil {
		t.Fatal(err)
	}
	return int(invite.Joins), len(all)
}

// usesOf counts the people a link remembers.
func usesOf(t *testing.T, g team, token string) int {
	t.Helper()
	all, err := models.InviteUses().All(g.maya)
	if err != nil {
		t.Fatal(err)
	}
	n := 0
	for _, use := range all {
		if use.Token == token {
			n++
		}
	}
	return n
}

func landingOn(board models.Board) string {
	return routes.BoardsPath() + "#board-" + strconv.FormatInt(board.ID, 10)
}

func TestManagerInvitesPeopleWithALink(t *testing.T) {
	g := newTeam(t)
	boards := routes.BoardsPath()
	create := routes.BoardInviteLinksPath(g.Market.ID)
	landing := landingOn(g.Market)

	// Only a manager of the board sees and uses the form.
	page := g.maya.Get(boards)
	page.AssertContains(`action="` + create + `"`)
	page.AssertContains("Create invite link")
	g.leo.Get(boards).AssertNotContains("Invite link for")
	g.leo.Post(create, apptest.Form{"link": "", "people": "3"}).AssertStatus(http.StatusNotFound)
	g.leo.Post(routes.BoardInviteLinksPath(g.Studio.ID), apptest.Form{"link": "", "people": "3"}).AssertStatus(http.StatusNotFound)

	g.maya.Post(create, inviteForm(t, g.maya, g.Market, 2)).AssertRedirect(landing)
	token := inviteToken(t, g, g.Market)
	link := routes.InvitePath(token)
	g.maya.Get(boards).AssertContains("0 of 2 joined")
	g.maya.Get(boards).AssertContains("Replace link")

	// The first newcomer opens the link, then confirms.
	ana := newcomer(g, "third")
	ana.Get(routes.CardPath(g.Poster.ID)).AssertStatus(http.StatusNotFound)
	open := ana.Get(link)
	open.AssertContains("Join " + g.Market.Name)
	open.AssertContains(`action="` + routes.JoinsPath() + `"`)
	if j, m := joinCount(t, g, g.Market); j != 0 || m != 2 {
		t.Fatalf("opening the link changed the board: %d joins, %d members", j, m)
	}
	join(ana, token).AssertRedirect(landing)
	ana.Get(boards).AssertContains(g.Market.Name)
	ana.Get(boards).AssertNotContains(g.Studio.Name)
	ana.Get(routes.CardPath(g.Poster.ID)).AssertContains(g.Poster.Title)
	ana.Get(routes.CardPath(g.Map.ID)).AssertStatus(http.StatusNotFound)
	// A newcomer is an ordinary member, listed for the manager to remove.
	ana.Get(routes.CardPath(g.Poster.ID)).AssertNotContains("Rename card")
	g.maya.Get(boards).AssertContains("third@example.test")
	g.maya.Get(boards).AssertContains("1 of 2 joined")

	// Joining twice, or as an existing member, uses no place.
	join(ana, token).AssertContains("You’re on " + g.Market.Name)
	g.leo.Get(link).AssertContains("You’re on " + g.Market.Name)
	join(g.leo, token).AssertContains("You’re on " + g.Market.Name)
	g.maya.Get(link).AssertContains("You’re on " + g.Market.Name)
	if j, m := joinCount(t, g, g.Market); j != 1 || m != 3 || usesOf(t, g, token) != 1 {
		t.Fatalf("after one join: %d joins, %d members, %d people remembered", j, m, usesOf(t, g, token))
	}

	// The second place goes, then the link stops.
	ben := newcomer(g, "fourth")
	join(ben, token).AssertRedirect(landing)
	cleo := newcomer(g, "fifth")
	closed := cleo.Get(link).AssertStatus(http.StatusNotFound)
	closed.AssertContains("This invite link doesn’t work")
	closed.AssertNotContains(g.Market.Name)
	join(cleo, token).AssertStatus(http.StatusNotFound)
	cleo.Get(routes.CardPath(g.Poster.ID)).AssertStatus(http.StatusNotFound)
	g.maya.Get(boards).AssertContains("2 of 2 joined. This link no longer lets anyone in.")
	if j, m := joinCount(t, g, g.Market); j != 2 || m != 4 || usesOf(t, g, token) != 2 {
		t.Fatalf("after the limit: %d joins, %d members, %d people remembered", j, m, usesOf(t, g, token))
	}

	// Replacing the link stops the old one and starts a new count.
	g.maya.Post(create, inviteForm(t, g.maya, g.Market, 1)).AssertRedirect(landing)
	fresh := inviteToken(t, g, g.Market)
	if fresh == token {
		t.Fatal("the replaced link kept its token")
	}
	g.maya.Get(boards).AssertContains("0 of 1 joined")
	cleo.Get(link).AssertStatus(http.StatusNotFound)
	join(cleo, token).AssertStatus(http.StatusNotFound)
	join(cleo, fresh).AssertRedirect(landing)
	cleo.Get(routes.CardPath(g.Poster.ID)).AssertContains(g.Poster.Title)

	// Each board keeps its own link.
	g.maya.Post(routes.BoardInviteLinksPath(g.Site.ID), inviteForm(t, g.maya, g.Site, 5)).AssertRedirect(landingOn(g.Site))
	if site := inviteToken(t, g, g.Site); site == fresh {
		t.Fatal("two boards share a link")
	}
	g.maya.Get(routes.InvitePath(fresh)).AssertContains("You’re on " + g.Market.Name)
}

func TestInviteLinkFormIsChecked(t *testing.T) {
	g := newTeam(t)
	create := routes.BoardInviteLinksPath(g.Market.ID)
	for _, people := range []string{"0", "-1", "101"} {
		g.maya.Post(create, apptest.Form{"link": "", "people": people}).AssertStatus(http.StatusUnprocessableEntity)
	}
	// A field sent twice is a malformed request, whatever it holds.
	for _, form := range []apptest.Form{
		{"link": "", "people": []string{"1", "2"}},
		{"link": []string{"", ""}, "people": "1"},
	} {
		g.maya.Post(create, form).AssertStatus(http.StatusBadRequest)
	}
	g.maya.Post(create, apptest.Form{"link": "", "people": "1", "_csrf": "invalid"}).AssertStatus(http.StatusForbidden)
	g.maya.Post(routes.BoardInviteLinksPath(999), apptest.Form{"link": "", "people": "1"}).AssertStatus(http.StatusNotFound)
	if all, err := g.Market.Invitations().All(g.maya); err != nil || len(all) != 0 {
		t.Fatalf("%d links after rejected forms, err %v", len(all), err)
	}
	if _, err := g.Market.Invitations().Create(g.maya, models.InvitationParams{Token: "CHOSEN", MaxJoins: 9}); err == nil {
		t.Error("a link was created with a chosen token")
	}

	g.maya.Post(create, inviteForm(t, g.maya, g.Market, 1)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	ana := newcomer(g, "third")
	if _, err := models.InviteUses().Create(g.maya, models.InviteUseParams{Token: token, AccountID: ana.LoginAccount("third").ID}); err == nil {
		t.Error("a use of the link was recorded without a join")
	}
	for _, bad := range []string{"", "nope", token[:25], token + "A", "abcdefghijklmnopqrstuvwxyz"} {
		join(ana, bad).AssertStatus(http.StatusNotFound)
	}
	ana.Post(routes.JoinsPath(), apptest.Form{"token": []string{token, token}}).AssertStatus(http.StatusBadRequest)
	ana.Post(routes.JoinsPath(), apptest.Form{}).AssertStatus(http.StatusBadRequest)
	ana.Post(routes.JoinsPath(), apptest.Form{"token": token, "_csrf": "invalid"}).AssertStatus(http.StatusForbidden)
	ana.Get(routes.InvitePath("nope")).AssertStatus(http.StatusNotFound)
	if j, m := joinCount(t, g, g.Market); j != 0 || m != 2 || usesOf(t, g, token) != 0 {
		t.Fatalf("rejected joins changed the board: %d joins, %d members, %d people remembered", j, m, usesOf(t, g, token))
	}
}

// Decision 1 of the code review. Pressing Enter in the read-only field
// submitted the form around it and replaced the link with one for a single
// person. The field and the count now sit outside every form. Decision 1
// of the review of pull request 11: the form that replaces a link starts
// from the places still open on it, and from 1 when none is open.
func TestInviteLinkFieldIsOutsideEveryForm(t *testing.T) {
	g := newTeam(t)
	boards := routes.BoardsPath()
	create := routes.BoardInviteLinksPath(g.Market.ID)
	// The form holds the number and its button and nothing else to see.
	onlyTheNumber := func(form, start string) {
		t.Helper()
		var visible []string
		for _, input := range inputElement.FindAllString(form, -1) {
			if !strings.Contains(input, `type="hidden"`) {
				visible = append(visible, input)
			}
		}
		if len(visible) != 1 || !strings.Contains(visible[0], `type="number" name="people"`) {
			t.Fatalf("the invite form shows %d fields, want the number of people alone", len(visible))
		}
		if !strings.Contains(visible[0], ` value="`+start+`"`) {
			t.Errorf("the number of people does not start at %s", start)
		}
		if strings.Count(form, "<button") != 1 {
			t.Errorf("the invite form has %d buttons, want one", strings.Count(form, "<button"))
		}
	}
	outsideForms := func(section string, shown ...string) {
		t.Helper()
		outside := formElement.ReplaceAllString(section, "")
		for i, text := range shown {
			if !strings.Contains(outside, text) {
				t.Errorf("the link's field or its count (%d) is not shown outside the forms", i)
			}
		}
		for _, form := range formElement.FindAllString(section, -1) {
			for _, misplaced := range []string{"data-invite-link", "readonly", " joined"} {
				if strings.Contains(form, misplaced) {
					t.Errorf("a form on the page holds %q", misplaced)
				}
			}
		}
	}

	// With no link there is nothing to copy and the number starts at 1.
	section := boardSection(t, g.maya.Get(boards), g.Market)
	if strings.Contains(section, "data-invite-link") {
		t.Fatal("a board with no link shows a link field")
	}
	onlyTheNumber(inviteFormHTML(t, section, g.Market), "1")

	g.maya.Post(create, inviteForm(t, g.maya, g.Market, 3)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	field := `readonly value="` + routes.InvitePath(token) + `" data-invite-link`
	join(newcomer(g, "third"), token).AssertRedirect(landingOn(g.Market))
	section = boardSection(t, g.maya.Get(boards), g.Market)
	outsideForms(section, field, "1 of 3 joined. Anyone signed in who opens")
	onlyTheNumber(inviteFormHTML(t, section, g.Market), "2")

	join(newcomer(g, "fourth"), token).AssertRedirect(landingOn(g.Market))
	section = boardSection(t, g.maya.Get(boards), g.Market)
	outsideForms(section, field, "2 of 3 joined. Anyone signed in who opens")
	onlyTheNumber(inviteFormHTML(t, section, g.Market), "1")

	// A used-up link is shown the same way, and its form starts at 1.
	join(newcomer(g, "fifth"), token).AssertRedirect(landingOn(g.Market))
	section = boardSection(t, g.maya.Get(boards), g.Market)
	outsideForms(section, field, "3 of 3 joined. This link no longer lets anyone in.")
	onlyTheNumber(inviteFormHTML(t, section, g.Market), "1")
}

// Decision 1 of the review of pull request 11. A link for three got out
// after two people joined. The manager presses Replace as offered, and the
// new link lets in the one person still to join, not three more.
func TestReplacingALinkThatGotOutLetsInOnlyThePeopleStillToJoin(t *testing.T) {
	g := newTeam(t)
	create := routes.BoardInviteLinksPath(g.Market.ID)
	g.maya.Post(create, inviteForm(t, g.maya, g.Market, 3)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	join(newcomer(g, "third"), token).AssertRedirect(landingOn(g.Market))
	join(newcomer(g, "fourth"), token).AssertRedirect(landingOn(g.Market))

	form := inviteFormHTML(t, boardSection(t, g.maya.Get(routes.BoardsPath()), g.Market), g.Market)
	people := regexp.MustCompile(`name="people"[^>]* value="([0-9]+)"`).FindStringSubmatch(form)
	if people == nil {
		t.Fatal("the form shows no number of people")
	}
	n, _ := strconv.Atoi(people[1])
	g.maya.Post(create, inviteForm(t, g.maya, g.Market, n)).AssertRedirect(landingOn(g.Market))
	g.maya.Get(routes.BoardsPath()).AssertContains("0 of 1 joined")
}

// joinedAndRemoved makes a link for two on Night market, lets the third
// fixture account join through it and has the manager remove them.
func joinedAndRemoved(t *testing.T, g team) (ana *apptest.Session, token string) {
	t.Helper()
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 2)).AssertRedirect(landingOn(g.Market))
	token = inviteToken(t, g, g.Market)
	ana = newcomer(g, "third")
	join(ana, token).AssertRedirect(landingOn(g.Market))
	ana.Get(routes.CardPath(g.Poster.ID)).AssertContains(g.Poster.Title)
	removal := apptest.Form{"member": ana.LoginAccount("third").ID}
	g.maya.Post(routes.BoardRemovalsPath(g.Market.ID), removal).AssertRedirect(routes.BoardsPath())
	return ana, token
}

// Decision 2. The link counted joins, so a person the manager removed came
// back through the same link and took a second place.
func TestRemovedPersonIsRefusedByTheLinkTheyUsed(t *testing.T) {
	g := newTeam(t)
	boards := routes.BoardsPath()
	ana, token := joinedAndRemoved(t, g)
	link := routes.InvitePath(token)

	// She gets the page a stranger gets from a link that does not work.
	for _, refused := range []tramtest.Response{ana.Get(link), join(ana, token)} {
		page := refused.AssertStatus(http.StatusNotFound)
		page.AssertContains("This invite link doesn’t work")
		page.AssertNotContains(g.Market.Name)
	}
	ana.Get(routes.CardPath(g.Poster.ID)).AssertStatus(http.StatusNotFound)
	// Her place stays used and she stays off the board.
	page := g.maya.Get(boards)
	page.AssertContains("1 of 2 joined")
	page.AssertNotContains("third@example.test")
	if j, m := joinCount(t, g, g.Market); j != 1 || m != 2 || usesOf(t, g, token) != 1 {
		t.Fatalf("after her refused return: %d joins, %d members, %d people remembered", j, m, usesOf(t, g, token))
	}

	// The other place is still there for a second person.
	ben := newcomer(g, "fourth")
	ben.Get(link).AssertContains("Join " + g.Market.Name)
	join(ben, token).AssertRedirect(landingOn(g.Market))
	g.maya.Get(boards).AssertContains("2 of 2 joined. This link no longer lets anyone in.")
	join(ana, token).AssertStatus(http.StatusNotFound)
	if j, m := joinCount(t, g, g.Market); j != 2 || m != 3 || usesOf(t, g, token) != 2 {
		t.Fatalf("after the second person: %d joins, %d members, %d people remembered", j, m, usesOf(t, g, token))
	}
}

// Decision 2. Letting a removed person back in is the manager's choice,
// made by sending them a new link.
func TestRemovedPersonCanJoinWithANewLink(t *testing.T) {
	g := newTeam(t)
	ana, token := joinedAndRemoved(t, g)
	join(ana, token).AssertStatus(http.StatusNotFound)

	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 1)).AssertRedirect(landingOn(g.Market))
	fresh := inviteToken(t, g, g.Market)
	ana.Get(routes.InvitePath(token)).AssertStatus(http.StatusNotFound)
	ana.Get(routes.InvitePath(fresh)).AssertContains("Join " + g.Market.Name)
	join(ana, fresh).AssertRedirect(landingOn(g.Market))
	ana.Get(routes.CardPath(g.Poster.ID)).AssertContains(g.Poster.Title)
	page := g.maya.Get(routes.BoardsPath())
	page.AssertContains("1 of 1 joined. This link no longer lets anyone in.")
	page.AssertContains("third@example.test")
}

// Decision 2. A link refuses the people who joined through it, not the
// people who were removed. The guide lets Leo back in this way.
func TestRemovedMemberWhoNeverUsedTheLinkCanJoinWithIt(t *testing.T) {
	g := newTeam(t)
	boards := routes.BoardsPath()
	removal := apptest.Form{"member": g.second.ID}
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 2)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	link := routes.InvitePath(token)

	// Leo is on the board already. Opening the link, and pressing Join on
	// a page left open, use no place and are not remembered.
	g.leo.Get(link).AssertContains("You’re on " + g.Market.Name)
	join(g.leo, token).AssertContains("You’re on " + g.Market.Name)
	g.maya.Post(routes.BoardRemovalsPath(g.Market.ID), removal).AssertRedirect(boards)
	g.leo.Get(routes.CardPath(g.Poster.ID)).AssertStatus(http.StatusNotFound)

	g.leo.Get(link).AssertContains("Join " + g.Market.Name)
	join(g.leo, token).AssertRedirect(landingOn(g.Market))
	g.leo.Get(routes.CardPath(g.Poster.ID)).AssertContains(g.Poster.Title)
	g.maya.Get(boards).AssertContains("1 of 2 joined")

	// Now he has used it. Removed again, he is refused like anyone else.
	g.maya.Post(routes.BoardRemovalsPath(g.Market.ID), removal).AssertRedirect(boards)
	g.leo.Get(link).AssertStatus(http.StatusNotFound)
	join(g.leo, token).AssertStatus(http.StatusNotFound)
	g.maya.Get(boards).AssertContains("1 of 2 joined")
}

// Decision 3. A page opened before a link existed, or before another
// manager replaced it, replaced what was there. The form now says which
// link its page showed and saves only if that is still the board's link.
func TestInviteFormFromAnOutdatedPageSavesNothing(t *testing.T) {
	g := newTeam(t)
	nora, noraAccount := soleManager(t, g, g.Site)
	save := routes.BoardInviteLinksPath(g.Site.ID)
	const changed = `<p role="alert">` + linkChanged + `</p>`
	unchanged := func(token string, people, joins int64) {
		t.Helper()
		invite, err := g.Site.Invitations().Last(g.maya)
		if err != nil || invite.Token != token || invite.MaxJoins != people || invite.Joins != joins {
			t.Fatalf("the outdated form changed the link: %d of %d joined, same token %t, err %v",
				invite.Joins, invite.MaxJoins, invite.Token == token, err)
		}
	}

	// A form that names a link while the board has none saves nothing.
	g.maya.Post(save, apptest.Form{"link": "NOPE", "people": "1"}).AssertStatus(http.StatusConflict)
	if all, err := g.Site.Invitations().All(g.maya); err != nil || len(all) != 0 {
		t.Fatalf("a form naming a link the board never had made %d links, err %v", len(all), err)
	}

	// Both managers open Boards while the board has no link. Maya makes
	// one, sends it, and someone joins.
	before := inviteForm(t, nora, g.Site, 1)
	g.maya.Post(save, inviteForm(t, g.maya, g.Site, 3)).AssertRedirect(landingOn(g.Site))
	sent := inviteToken(t, g, g.Site)
	join(newcomer(g, "third"), sent).AssertRedirect(landingOn(g.Site))

	// Nora's page still offers "Create invite link".
	answer := nora.Post(save, before).AssertStatus(http.StatusConflict)
	answer.AssertContains("<h1>Boards</h1>")
	form := inviteFormHTML(t, boardSection(t, answer, g.Site), g.Site)
	if !strings.Contains(form, changed) {
		t.Error("the board's form does not say that the link changed")
	}
	// The page that came back shows the link as it is now.
	if !strings.Contains(form, `name="link" value="`+sent+`"`) || !strings.Contains(boardSection(t, answer, g.Site), "1 of 3 joined") {
		t.Error("the page that came back does not show the current link")
	}
	// Decision 4 of the review of pull request 11: the number Nora sent
	// stays in the field, not the 2 places still open on Maya's link.
	if !strings.Contains(form, `name="people" min="1" max="100" step="1" value="1"`) {
		t.Error("the number of people sent is not in the field")
	}
	unchanged(sent, 3, 1)
	newcomer(g, "fourth").Get(routes.InvitePath(sent)).AssertContains("Join " + g.Site.Name)

	// Maya's page shows the link she made. Nora replaces it from a
	// current page, then Maya submits hers.
	held := inviteForm(t, g.maya, g.Site, 1)
	nora.Post(save, inviteForm(t, nora, g.Site, 5)).AssertRedirect(landingOn(g.Site))
	replaced := inviteToken(t, g, g.Site)
	if replaced == sent {
		t.Fatal("the link was not replaced from a current page")
	}
	if invite, err := g.Site.Invitations().Last(g.maya); err != nil || invite.CreatedBy != noraAccount.ID {
		t.Errorf("the replaced link does not name the manager who replaced it, err %v", err)
	}
	held["people"] = "4"
	answer = g.maya.Post(save, held).AssertStatus(http.StatusConflict)
	form = inviteFormHTML(t, boardSection(t, answer, g.Site), g.Site)
	if !strings.Contains(form, changed) {
		t.Error("the board's form does not say that the link changed")
	}
	// A second press of that form now replaces Nora's link with Maya's 4,
	// not Nora's 5.
	if !strings.Contains(form, `value="4"`) || !strings.Contains(form, `name="link" value="`+replaced+`"`) {
		t.Error("the page that came back does not keep the number sent with the current link")
	}
	// The sentence is at that board's form only.
	if strings.Count(answer.Body(), changed) != 1 {
		t.Errorf("%d forms say that a link changed, want one", strings.Count(answer.Body(), changed))
	}
	unchanged(replaced, 5, 0)

	// A link no page of Board's could have shown is an outdated page too.
	for _, shown := range []string{"nope", strings.ToLower(replaced)} {
		answer = g.maya.Post(save, apptest.Form{"link": shown, "people": "1"}).AssertStatus(http.StatusConflict)
		if !strings.Contains(inviteFormHTML(t, boardSection(t, answer, g.Site), g.Site), changed) {
			t.Error("the board's form does not say that the link changed")
		}
	}
	unchanged(replaced, 5, 0)

	// Someone who does not manage the board is told nothing.
	g.leo.Post(save, held).AssertStatus(http.StatusNotFound)
	g.leo.Post(save, apptest.Form{"link": replaced, "people": "1"}).AssertStatus(http.StatusNotFound)
	unchanged(replaced, 5, 0)
}

// linkChanged is the sentence at a board's form when the link the form
// was sent for is no longer the board's link. It holds when another
// manager changed the link and when this manager pressed twice.
const linkChanged = "This board’s invite link had changed by the time this was sent. This press saved nothing. The link shown here is the one that works now, while it has places left."

// Decision 3 of the review of pull request 11. A manager pressed Create
// twice, or sent the form again. The first press saved a link, so the
// second was told the link had changed while the page was open and that
// nothing was saved. The sentence now holds for this case too.
func TestPressingCreateTwiceKeepsTheFirstLink(t *testing.T) {
	g := newTeam(t)
	save := routes.BoardInviteLinksPath(g.Market.ID)
	form := inviteForm(t, g.maya, g.Market, 2)
	g.maya.Post(save, form).AssertRedirect(landingOn(g.Market))
	first := inviteToken(t, g, g.Market)
	form["people"] = "3"
	answer := g.maya.Post(save, form).AssertStatus(http.StatusConflict)
	shown := inviteFormHTML(t, boardSection(t, answer, g.Market), g.Market)
	if !strings.Contains(shown, `<p role="alert">`+linkChanged+`</p>`) {
		t.Error("the second press does not say the link had changed by the time it was sent")
	}
	if !strings.Contains(shown, `name="link" value="`+first+`"`) || !strings.Contains(boardSection(t, answer, g.Market), `value="`+routes.InvitePath(first)+`"`) {
		t.Error("the page that came back does not show the link the first press made")
	}
	if invite, err := g.Market.Invitations().Last(g.maya); err != nil || invite.Token != first || invite.MaxJoins != 2 {
		t.Fatalf("the second press changed the link, err %v", err)
	}
}

// Decision 1c of the review of the checked patch. Only the form that was
// sent keeps the number sent. Every other board's form starts at its own
// places still open, so a 409 for one board does not offer its number for
// another board's link.
func TestConflictKeepsTheNumberSentAtThatBoardsFormOnly(t *testing.T) {
	g := newTeam(t)
	// Site has a link for 3 that one person used, so 2 places are open.
	// Studio has no link, so its form starts at 1.
	g.maya.Post(routes.BoardInviteLinksPath(g.Site.ID), inviteForm(t, g.maya, g.Site, 3)).AssertRedirect(landingOn(g.Site))
	join(newcomer(g, "third"), inviteToken(t, g, g.Site)).AssertRedirect(landingOn(g.Site))

	save := routes.BoardInviteLinksPath(g.Market.ID)
	form := inviteForm(t, g.maya, g.Market, 2)
	g.maya.Post(save, form).AssertRedirect(landingOn(g.Market))
	form["people"] = "7"
	answer := g.maya.Post(save, form).AssertStatus(http.StatusConflict)

	field := func(people string) string { return `name="people" min="1" max="100" step="1" value="` + people + `"` }
	for _, want := range []struct {
		board  models.Board
		people string
	}{{g.Market, "7"}, {g.Site, "2"}, {g.Studio, "1"}} {
		if !strings.Contains(inviteFormHTML(t, boardSection(t, answer, want.board), want.board), field(want.people)) {
			t.Errorf("after a 409 for %s the field of %s does not start at %s", g.Market.Name, want.board.Name, want.people)
		}
	}
}

// Decision 5, break m02b of the code review: a manager of any one board
// could make or replace the link of another board, and no test noticed.
func TestManagerOfOneBoardCannotChangeAnotherBoardsLink(t *testing.T) {
	g := newTeam(t)
	nora, account := soleManager(t, g, g.Site)
	page := nora.Get(routes.BoardsPath())
	page.AssertContains(g.Site.Name)
	page.AssertContains("You manage this board")
	page.AssertNotContains(g.Market.Name)
	page.AssertNotContains(g.Studio.Name)

	// Boards with no link yet.
	for _, board := range []models.Board{g.Market, g.Studio} {
		nora.Post(routes.BoardInviteLinksPath(board.ID), apptest.Form{"link": "", "people": "5"}).AssertStatus(http.StatusNotFound)
		if all, err := board.Invitations().All(g.maya); err != nil || len(all) != 0 {
			t.Fatalf("a manager of another board made %d links here, err %v", len(all), err)
		}
	}
	// A board with a link, even if she knew which link its page shows.
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 2)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	for _, shown := range []string{"", token} {
		nora.Post(routes.BoardInviteLinksPath(g.Market.ID), apptest.Form{"link": shown, "people": "5"}).AssertStatus(http.StatusNotFound)
	}
	if invite, err := g.Market.Invitations().Last(g.maya); err != nil || invite.Token != token || invite.MaxJoins != 2 {
		t.Fatalf("a manager of another board changed the link, err %v", err)
	}

	// Her own board's link is hers to make.
	nora.Post(routes.BoardInviteLinksPath(g.Site.ID), inviteForm(t, nora, g.Site, 4)).AssertRedirect(landingOn(g.Site))
	if invite, err := g.Site.Invitations().Last(g.maya); err != nil || invite.CreatedBy != account.ID || invite.MaxJoins != 4 {
		t.Fatalf("the manager of the board could not make its link, err %v", err)
	}
}

// Decision 5, break m13: an ordinary member's Boards page could show the
// link and the count, and no test noticed. The only check ran before any
// link existed.
func TestOrdinaryMemberSeesNoInviteLink(t *testing.T) {
	g := newTeam(t)
	boards := routes.BoardsPath()
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 3)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	ana := newcomer(g, "third")
	join(ana, token).AssertRedirect(landingOn(g.Market))
	g.maya.Get(boards).AssertContains("1 of 3 joined")

	for _, member := range []*apptest.Session{g.leo, ana} {
		page := member.Get(boards)
		page.AssertContains(g.Market.Name)
		for _, hidden := range []string{token, "/join/", " joined", "Invite link", routes.BoardInviteLinksPath(g.Market.ID), "Remove access"} {
			page.AssertNotContains(hidden)
		}
	}
	// Neither sees the other.
	g.leo.Get(boards).AssertNotContains("third@example.test")
	ana.Get(boards).AssertNotContains(g.second.Email)

	// The query behind a member's page does not read the link at all, so
	// a change to the page alone cannot show it.
	mine, err := models.MyBoards(g.maya, g.second.ID)
	if err != nil {
		t.Fatal(err)
	}
	for _, board := range mine {
		if board.Invite.Token != "" || board.Invite.MaxJoins != 0 {
			t.Errorf("a member's Boards query read the link of board %d", board.ID)
		}
	}
}

func TestSignedOutVisitorReturnsToTheLinkAfterSignIn(t *testing.T) {
	g := newTeam(t)
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 1)).AssertStatus(http.StatusSeeOther)
	token := inviteToken(t, g, g.Market)
	link := routes.InvitePath(token)

	visitor := g.maya.NewBrowser()
	visitor.Get(link).AssertRedirect(routes.SessionsPath())
	visitor.Get(routes.SessionsPath()).AssertContains("Sign in to open your invite link")
	authtest.SignIn(visitor.Session, visitor.LoginAccount("third"), routes.SessionsPath()).AssertRedirect(link)
	visitor.Get(link).AssertContains("Join " + g.Market.Name)
	// The return happens once. The next sign-in goes to the start page.
	visitor.Get(routes.SessionsPath()).AssertNotContains("invite link")
	authtest.SignIn(visitor.Session, visitor.LoginAccount("third"), routes.SessionsPath()).AssertRedirect("/")
	join(visitor, token).AssertRedirect(landingOn(g.Market))

	// A signed-out visit to a broken link sets nothing to return to.
	other := g.maya.NewBrowser()
	other.Get(routes.InvitePath("nope")).AssertRedirect(routes.SessionsPath())
	other.Get(routes.SessionsPath()).AssertNotContains("invite link")
	authtest.SignIn(other.Session, other.LoginAccount("fourth"), routes.SessionsPath()).AssertRedirect("/")
}

// Decision 5, breaks m18 and m23: the return cookie could be made readable
// by scripts, sent without TLS, sent across sites or kept for one second,
// and no test noticed. This is the cookie over HTTPS, as the test session
// requests it. TestReturnCookieOnLoopbackHTTP has the other case.
func TestReturnCookieSettings(t *testing.T) {
	g := newTeam(t)
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 1)).AssertStatus(http.StatusSeeOther)
	token := inviteToken(t, g, g.Market)
	// Opening the link signed out, and a Join sent with no session.
	for name, response := range map[string]tramtest.Response{
		"opening the link": g.maya.NewBrowser().Get(routes.InvitePath(token)),
		"a join":           join(g.maya.NewBrowser(), token),
	} {
		cookie, err := http.ParseSetCookie(response.AssertStatus(http.StatusSeeOther).Header("Set-Cookie"))
		if err != nil {
			t.Fatalf("%s: %v", name, err)
		}
		checkReturnCookie(t, name, cookie, token, true)
	}
}

// checkReturnCookie holds the cookie that carries a link through sign-in
// to its settings. It names no value in a failure.
func checkReturnCookie(t *testing.T, when string, cookie *http.Cookie, token string, secure bool) {
	t.Helper()
	if cookie.Name != "board_join" || cookie.Value != token {
		t.Errorf("%s: the cookie does not carry the link", when)
	}
	if !cookie.HttpOnly {
		t.Errorf("%s: scripts can read the cookie", when)
	}
	if cookie.SameSite != http.SameSiteLaxMode {
		t.Errorf("%s: SameSite is %d, want Lax (%d)", when, cookie.SameSite, http.SameSiteLaxMode)
	}
	if cookie.Path != routes.SessionsPath() {
		t.Errorf("%s: the cookie's path is %q, want the sign-in path", when, cookie.Path)
	}
	if cookie.MaxAge != 3600 || !cookie.Expires.IsZero() {
		t.Errorf("%s: the cookie lasts %d seconds, want 3600 and no other expiry", when, cookie.MaxAge)
	}
	if cookie.Secure != secure {
		t.Errorf("%s: Secure is %t, want %t", when, cookie.Secure, secure)
	}
	if cookie.Domain != "" {
		t.Errorf("%s: the cookie names a domain", when)
	}
}

// Decision 8. The cookie that carries a link through sign-in outlived a
// sign-out, so whoever signed in next on that browser was sent to the link
// and shown the board's name.
func TestSigningOutClearsTheReturnToALink(t *testing.T) {
	g := newTeam(t)
	sessions := routes.SessionsPath()
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 1)).AssertStatus(http.StatusSeeOther)
	link := routes.InvitePath(inviteToken(t, g, g.Market))
	browser := newcomer(g, "third")
	third := browser.LoginAccount("third")

	// The app sets the cookie only for a request with no session, and
	// signing in uses it up. A browser holds both a session and the cookie
	// when one tab opens the link signed out just as another signs in.
	// Stand for that here: end the session for one request, then bring it
	// back.
	var expires int64
	if err := browser.DB().QueryRowContext(browser, "SELECT expires_at FROM _tram_auth_sessions WHERE account_id = $1", third.ID).Scan(&expires); err != nil {
		t.Fatal(err)
	}
	setExpiry := func(at int64) {
		t.Helper()
		if _, err := browser.DB().ExecContext(browser, "UPDATE _tram_auth_sessions SET expires_at = $1 WHERE account_id = $2", at, third.ID); err != nil {
			t.Fatal(err)
		}
	}
	setExpiry(0)
	browser.Get(link).AssertRedirect(sessions)
	setExpiry(expires)
	held := browser.Get(sessions)
	held.AssertContains("Signed in as " + third.Email)
	held.AssertContains("Sign in to open your invite link")

	browser.Post(routes.SignOutsPath(), nil).AssertRedirect("/")
	// The next person to sign in here is told nothing about a link and
	// starts at the start page.
	browser.Get(sessions).AssertNotContains("invite link")
	authtest.SignIn(browser.Session, browser.LoginAccount("fourth"), sessions).AssertRedirect("/")
}

// Decision 11. A Join sent after the session ended got a bare
// "Unauthorized" and lost the link.
func TestJoinWithNoSessionGoesToSignInAndComesBack(t *testing.T) {
	g := newTeam(t)
	sessions := routes.SessionsPath()
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 2)).AssertStatus(http.StatusSeeOther)
	token := inviteToken(t, g, g.Market)
	link := routes.InvitePath(token)

	// Gus opens the Join page, signs out in another tab and presses Join.
	gus := newcomer(g, "third")
	page := gus.Get(link)
	page.AssertContains("Join " + g.Market.Name)
	left := page.FormToken()
	gus.Post(routes.SignOutsPath(), nil).AssertRedirect("/")
	gus.Post(routes.JoinsPath(), apptest.Form{"token": token, "_csrf": left}).AssertRedirect(sessions)
	if j, m := joinCount(t, g, g.Market); j != 0 || m != 2 {
		t.Fatalf("a join with no session changed the board: %d joins, %d members", j, m)
	}
	gus.Get(sessions).AssertContains("Sign in to open your invite link")
	authtest.SignIn(gus.Session, gus.LoginAccount("third"), sessions).AssertRedirect(link)
	gus.Get(link).AssertContains("Join " + g.Market.Name)
	join(gus, token).AssertRedirect(landingOn(g.Market))

	// A code no link could have goes to sign-in and sets nothing to
	// return to.
	for _, form := range []apptest.Form{
		{"token": "nope"}, {"token": ""}, {}, {"token": strings.ToLower(token[:25])},
		{"token": token + "A"}, {"token": []string{token, token}},
	} {
		other := g.maya.NewBrowser()
		other.Post(routes.JoinsPath(), form).AssertRedirect(sessions)
		other.Get(sessions).AssertNotContains("invite link")
		authtest.SignIn(other.Session, other.LoginAccount("fourth"), sessions).AssertRedirect("/")
	}
	// A body that cannot be read as a form never reaches the action. The
	// router Tram generates reads the form first and answers 400 itself.
	other := g.maya.NewBrowser()
	other.Post(routes.JoinsPath(), apptest.Form{"token": strings.Repeat("A", 2<<20)}).AssertStatus(http.StatusBadRequest)
	other.Get(sessions).AssertNotContains("invite link")
}

// linkDoesNotWork is the one page for a link that does not work. Its words
// hold for everyone who sees it: a stranger with a wrong code, someone
// whose link was replaced or is full, and someone who joined through the
// link and was removed. It names no board.
const linkDoesNotWork = `<h1>This invite link doesn’t work</h1>
  <p>The link may be mistyped or replaced, everyone it was meant for may have joined, or you may have joined through it before. A link lets each person in once. Ask the board’s manager for a new link.</p>
  <p>If you are on the board now, it is on <a href="/boards">your Boards page</a>.</p>`

func assertLinkDoesNotWork(t *testing.T, answer tramtest.Response, board models.Board) {
	t.Helper()
	page := answer.AssertStatus(http.StatusNotFound)
	page.AssertContains(linkDoesNotWork)
	page.AssertNotContains(board.Name)
}

// Decision 12 of the code review and decision 2 of the review of pull
// request 11. A member who opened a replaced link was told to ask the
// manager for a new one, and a person removed after joining through a link
// was told the link may be replaced or full and that the board is on their
// Boards page. The page now says what is true for each of them, and still
// names no board.
func TestUnusableLinkPageIsTrueForEveryoneWhoSeesIt(t *testing.T) {
	g := newTeam(t)
	create := routes.BoardInviteLinksPath(g.Market.ID)
	answers := func(visitor *apptest.Session, token string) []tramtest.Response {
		return []tramtest.Response{visitor.Get(routes.InvitePath(token)), join(visitor, token)}
	}

	// A stranger with a code no link has.
	for _, answer := range answers(newcomer(g, "fifth"), strings.Repeat("A", 26)) {
		assertLinkDoesNotWork(t, answer, g.Market)
	}

	// A link for one, used up.
	g.maya.Post(create, inviteForm(t, g.maya, g.Market, 1)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	ana := newcomer(g, "third")
	join(ana, token).AssertRedirect(landingOn(g.Market))
	for _, answer := range answers(newcomer(g, "fifth"), token) {
		assertLinkDoesNotWork(t, answer, g.Market)
	}

	// The link replaced. Someone who joined through it, a member from
	// before it and a stranger get the same page.
	g.maya.Post(create, inviteForm(t, g.maya, g.Market, 1)).AssertRedirect(landingOn(g.Market))
	for _, visitor := range []*apptest.Session{ana, g.leo, newcomer(g, "fourth")} {
		for _, answer := range answers(visitor, token) {
			assertLinkDoesNotWork(t, answer, g.Market)
		}
	}
	ana.Get(routes.BoardsPath()).AssertContains(g.Market.Name)

	// Someone removed after joining through a link that still has places.
	fresh := inviteToken(t, g, g.Market)
	g.maya.Post(create, apptest.Form{"link": fresh, "people": "2"}).AssertRedirect(landingOn(g.Market))
	open := inviteToken(t, g, g.Market)
	ben := newcomer(g, "fourth")
	join(ben, open).AssertRedirect(landingOn(g.Market))
	g.maya.Post(routes.BoardRemovalsPath(g.Market.ID), apptest.Form{"member": ben.LoginAccount("fourth").ID}).AssertRedirect(routes.BoardsPath())
	g.maya.Get(routes.BoardsPath()).AssertContains("1 of 2 joined. Anyone signed in")
	for _, answer := range answers(ben, open) {
		assertLinkDoesNotWork(t, answer, g.Market)
	}
	ben.Get(routes.BoardsPath()).AssertNotContains(g.Market.Name)
}

// Decision 13. A number of people out of range got a line of plain text,
// and a blank or a fraction got Tram's "Invalid form". Each now comes back
// on the Boards page with a sentence at that board's form.
func TestNumberOfPeopleIsCheckedOnTheBoardsPage(t *testing.T) {
	g := newTeam(t)
	create := routes.BoardInviteLinksPath(g.Market.ID)
	rule := `<p role="alert">` + models.InvitePeopleRule + `</p>`
	rejected := func(form apptest.Form) {
		t.Helper()
		page := g.maya.Post(create, form).AssertStatus(http.StatusUnprocessableEntity)
		page.AssertHeader("Content-Type", "text/html; charset=utf-8")
		page.AssertContains("<h1>Boards</h1>")
		if !strings.Contains(inviteFormHTML(t, boardSection(t, page, g.Market), g.Market), rule) {
			t.Error("the board's form does not say which numbers it takes")
		}
		if strings.Count(page.Body(), `<p role="alert">`) != 1 {
			t.Errorf("%d sentences on the page, want one at the board's form", strings.Count(page.Body(), `<p role="alert">`))
		}
	}
	// Out of range, empty, not a whole number, and no field at all.
	numbers := []any{"0", "-1", "101", "", "2.5", "two", "3abc", " 3", "99999999999999999999", []string{}}
	for _, people := range numbers {
		rejected(apptest.Form{"link": "", "people": people})
	}
	if all, err := g.Market.Invitations().All(g.maya); err != nil || len(all) != 0 {
		t.Fatalf("%d links after rejected numbers, err %v", len(all), err)
	}

	// A rejected number leaves an existing link alone, and the form that
	// comes back still names it.
	g.maya.Post(create, inviteForm(t, g.maya, g.Market, 3)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	for _, people := range numbers {
		rejected(apptest.Form{"link": token, "people": people})
	}
	// The refused number is not shown again. The field starts where the
	// board's form starts, at the 3 places still open.
	for _, people := range []string{"0", "101", "-1"} {
		page := g.maya.Post(create, apptest.Form{"link": token, "people": people}).AssertStatus(http.StatusUnprocessableEntity)
		form := inviteFormHTML(t, boardSection(t, page, g.Market), g.Market)
		if !strings.Contains(form, `name="link" value="`+token+`"`) {
			t.Error("the form that came back does not name the current link")
		}
		if !strings.Contains(form, `step="1" value="3"`) || strings.Contains(form, `value="`+people+`"`) {
			t.Errorf("the form that came back after %q does not start at the places still open", people)
		}
	}
	if invite, err := g.Market.Invitations().Last(g.maya); err != nil || invite.Token != token || invite.MaxJoins != 3 {
		t.Fatalf("a rejected number changed the link, err %v", err)
	}

	// Someone who does not manage the board gets no page about its form.
	g.leo.Post(create, apptest.Form{"link": token, "people": "0"}).AssertStatus(http.StatusNotFound)
	g.leo.Post(create, apptest.Form{"link": token, "people": "two"}).AssertStatus(http.StatusNotFound)
	g.maya.Post(routes.BoardInviteLinksPath(999), apptest.Form{"link": "", "people": ""}).AssertStatus(http.StatusNotFound)
}

// A removed member keeps pins they made. Rejoining through a link shows
// them again, and their open My pins page hears about it.
func TestRejoiningThroughALinkRestoresPins(t *testing.T) {
	g := newTeam(t)
	pins := routes.PersonalPinsPath()
	g.leo.Post(pins, pinForm(g.Poster, true)).AssertRedirect(pins)
	g.maya.Post(routes.BoardRemovalsPath(g.Market.ID), apptest.Form{"member": g.second.ID}).AssertRedirect(routes.BoardsPath())
	g.leo.Get(pins).AssertNotContains(g.Poster.Title)
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 1)).AssertStatus(http.StatusSeeOther)
	last, err := models.LastPinSignal(g.maya)
	if err != nil {
		t.Fatal(err)
	}
	join(g.leo, inviteToken(t, g, g.Market)).AssertStatus(http.StatusSeeOther)
	g.leo.Get(pins).AssertContains(g.Poster.Title)
	saved, err := models.PinSignalsAfter(g.maya, last)
	if err != nil || len(saved) != 1 || saved[0].AccountID != g.second.ID {
		t.Fatalf("%d signals after rejoining, err %v", len(saved), err)
	}
}

// Decision 5 of the review of pull request 11. A code is 26 capital
// letters and digits. A person who retyped one in lower case, or got it
// from a mail program that lowers addresses, got the page for a link that
// does not work. The code is now put into capitals where it comes in:
// opening a link, pressing Join, and the return through sign-in.
func TestCodeInLowerCaseWorks(t *testing.T) {
	g := newTeam(t)
	sessions := routes.SessionsPath()
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 3)).AssertRedirect(landingOn(g.Market))
	token := inviteToken(t, g, g.Market)
	lower := strings.ToLower(token)
	mixed := lower[:13] + token[13:]

	// Opening the link signed in. The Join form sends the code in capitals.
	ana := newcomer(g, "third")
	for _, code := range []string{lower, mixed} {
		page := ana.Get(routes.InvitePath(code))
		page.AssertContains("Join " + g.Market.Name)
		page.AssertContains(`name="token" value="` + token + `"`)
	}
	// Pressing Join with the code in lower case.
	join(ana, lower).AssertRedirect(landingOn(g.Market))
	join(ana, mixed).AssertContains("You’re on " + g.Market.Name)
	if j, _ := joinCount(t, g, g.Market); j != 1 || usesOf(t, g, token) != 1 {
		t.Fatalf("a join in lower case: %d joins, %d people remembered under the code in capitals", j, usesOf(t, g, token))
	}

	// Opening the link signed out. After sign-in the address holds the
	// code in capitals.
	visitor := g.maya.NewBrowser()
	visitor.Get(routes.InvitePath(mixed)).AssertRedirect(sessions)
	visitor.Get(sessions).AssertContains("Sign in to open your invite link")
	authtest.SignIn(visitor.Session, visitor.LoginAccount("fourth"), sessions).AssertRedirect(routes.InvitePath(token))

	// Pressing Join after the session ended.
	late := g.maya.NewBrowser()
	late.Post(routes.JoinsPath(), apptest.Form{"token": lower}).AssertRedirect(sessions)
	late.Get(sessions).AssertContains("Sign in to open your invite link")
	authtest.SignIn(late.Session, late.LoginAccount("fifth"), sessions).AssertRedirect(routes.InvitePath(token))
}

// Decision 1d of the review of the checked patch. Only a to z are put into
// capitals. strings.ToUpper also turns the long s (U+017F) into S and the
// dotless i (U+0131) into I, so a code typed with one of them would open
// a link. Codes are random, so this test gives the link one that holds
// both S and I.
func TestCodeWithLettersThatLookLikeSOrIDoesNotWork(t *testing.T) {
	g := newTeam(t)
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), inviteForm(t, g.maya, g.Market, 3)).AssertRedirect(landingOn(g.Market))
	const token = "INVITESIGNINVITESIGNINVITE"
	if _, err := g.maya.DB().ExecContext(g.maya, "UPDATE invitations SET token = $1 WHERE board_id = $2", token, g.Market.ID); err != nil {
		t.Fatal(err)
	}
	ana := newcomer(g, "third")
	ana.Get(routes.InvitePath(token)).AssertContains("Join " + g.Market.Name)

	for _, code := range []string{
		strings.Replace(token, "S", "ſ", 1),
		strings.Replace(token, "I", "ı", 1),
		strings.Replace(strings.ToLower(token), "s", "ſ", 1),
		strings.Replace(strings.ToLower(token), "i", "ı", 1),
	} {
		if got := models.InviteTokenInCapitals(code); strings.Count(got, "ſ")+strings.Count(got, "ı") != 1 {
			t.Errorf("InviteTokenInCapitals(%q) = %q, want the long s or dotless i left as it is", code, got)
		}
		assertLinkDoesNotWork(t, ana.Get(routes.InvitePath(code)), g.Market)
		assertLinkDoesNotWork(t, join(ana, code), g.Market)
	}
	if j, _ := joinCount(t, g, g.Market); j != 0 {
		t.Fatalf("a code with a long s or dotless i let %d people join", j)
	}
}

// Decision 7 of the review of pull request 11, piece r4. The link field
// is checked before the database sees it. PostgreSQL refuses text that is
// not UTF-8 or holds a null character, so without the check such a form
// would be an error page there.
func TestInviteFormRefusesALinkFieldThatIsNotText(t *testing.T) {
	g := newTeam(t)
	create := routes.BoardInviteLinksPath(g.Market.ID)
	for _, shown := range []string{"\xff", "A\x00"} {
		page := g.maya.Post(create, apptest.Form{"link": shown, "people": "1"}).AssertStatus(http.StatusUnprocessableEntity)
		page.AssertContains("<h1>Boards</h1>")
	}
	if all, err := g.Market.Invitations().All(g.maya); err != nil || len(all) != 0 {
		t.Fatalf("%d links after forms with a broken link field, err %v", len(all), err)
	}
}

// Decision 7 of the review of pull request 11, piece r6. A number of
// people or a link sent as an upload is a malformed request. Without the
// check an upload named link reads as no link shown and makes one.
func TestInviteFormRefusesUploads(t *testing.T) {
	g := newTeam(t)
	create := routes.BoardInviteLinksPath(g.Market.ID)
	file := filepath.Join(t.TempDir(), "people.txt")
	if err := os.WriteFile(file, []byte("3"), 0o600); err != nil {
		t.Fatal(err)
	}
	for _, form := range []apptest.Form{
		{"link": "", "people": apptest.File(file)},
		{"link": apptest.File(file), "people": "3"},
	} {
		g.maya.Post(create, form).AssertStatus(http.StatusBadRequest).AssertBody("Submit one number of people and one invite link.")
	}
	if all, err := g.Market.Invitations().All(g.maya); err != nil || len(all) != 0 {
		t.Fatalf("%d links after uploads, err %v", len(all), err)
	}
}
