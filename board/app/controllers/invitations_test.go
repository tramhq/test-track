package controllers_test

import (
	"net/http"
	"strconv"
	"testing"

	"example.com/board/app/models"
	"example.com/board/apptest"
	"example.com/board/routes"
	tramtest "github.com/tramhq/tram/apptest"
	"github.com/tramhq/tram/apptest/authtest"
)

func peopleForm(n int) apptest.Form {
	return apptest.Form{"people": strconv.Itoa(n)}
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

func TestManagerInvitesPeopleWithALink(t *testing.T) {
	g := newTeam(t)
	boards := routes.BoardsPath()
	create := routes.BoardInviteLinksPath(g.Market.ID)
	landing := boards + "#board-" + strconv.FormatInt(g.Market.ID, 10)

	// Only a manager of the board sees and uses the form.
	page := g.maya.Get(boards)
	page.AssertContains(`action="` + create + `"`)
	page.AssertContains("Create invite link")
	g.leo.Get(boards).AssertNotContains("Invite link for")
	g.leo.Post(create, peopleForm(3)).AssertStatus(http.StatusNotFound)
	g.leo.Post(routes.BoardInviteLinksPath(g.Studio.ID), peopleForm(3)).AssertStatus(http.StatusNotFound)

	g.maya.Post(create, peopleForm(2)).AssertRedirect(landing)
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
	if j, m := joinCount(t, g, g.Market); j != 1 || m != 3 {
		t.Fatalf("after one join: %d joins, %d members", j, m)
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
	if j, m := joinCount(t, g, g.Market); j != 2 || m != 4 {
		t.Fatalf("after the limit: %d joins, %d members", j, m)
	}

	// Replacing the link stops the old one and starts a new count.
	g.maya.Post(create, peopleForm(1)).AssertRedirect(landing)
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
	g.maya.Post(routes.BoardInviteLinksPath(g.Site.ID), peopleForm(5)).AssertRedirect(boards + "#board-" + strconv.FormatInt(g.Site.ID, 10))
	if site := inviteToken(t, g, g.Site); site == fresh {
		t.Fatal("two boards share a link")
	}
	g.maya.Get(routes.InvitePath(fresh)).AssertContains("You’re on " + g.Market.Name)
}

func TestInviteLinkFormIsChecked(t *testing.T) {
	g := newTeam(t)
	create := routes.BoardInviteLinksPath(g.Market.ID)
	for _, people := range []string{"0", "-1", "101"} {
		g.maya.Post(create, apptest.Form{"people": people}).AssertStatus(http.StatusUnprocessableEntity)
	}
	for _, form := range []apptest.Form{{}, {"people": ""}, {"people": "2.5"}, {"people": "two"}, {"people": []string{"1", "2"}}} {
		g.maya.Post(create, form).AssertStatus(http.StatusBadRequest)
	}
	g.maya.Post(create, apptest.Form{"people": "1", "_csrf": "invalid"}).AssertStatus(http.StatusForbidden)
	g.maya.Post(routes.BoardInviteLinksPath(999), peopleForm(1)).AssertStatus(http.StatusNotFound)
	if all, err := g.Market.Invitations().All(g.maya); err != nil || len(all) != 0 {
		t.Fatalf("%d links after rejected forms, err %v", len(all), err)
	}
	if _, err := g.Market.Invitations().Create(g.maya, models.InvitationParams{Token: "CHOSEN", MaxJoins: 9}); err == nil {
		t.Error("a link was created with a chosen token")
	}

	g.maya.Post(create, peopleForm(1)).AssertRedirect(routes.BoardsPath() + "#board-" + strconv.FormatInt(g.Market.ID, 10))
	token := inviteToken(t, g, g.Market)
	ana := newcomer(g, "third")
	for _, bad := range []string{"", "nope", token[:25], token + "A", "abcdefghijklmnopqrstuvwxyz"} {
		join(ana, bad).AssertStatus(http.StatusNotFound)
	}
	ana.Post(routes.JoinsPath(), apptest.Form{"token": []string{token, token}}).AssertStatus(http.StatusBadRequest)
	ana.Post(routes.JoinsPath(), apptest.Form{}).AssertStatus(http.StatusBadRequest)
	ana.Post(routes.JoinsPath(), apptest.Form{"token": token, "_csrf": "invalid"}).AssertStatus(http.StatusForbidden)
	ana.Get(routes.InvitePath("nope")).AssertStatus(http.StatusNotFound)
	if j, m := joinCount(t, g, g.Market); j != 0 || m != 2 {
		t.Fatalf("rejected joins changed the board: %d joins, %d members", j, m)
	}
}

func TestSignedOutVisitorReturnsToTheLinkAfterSignIn(t *testing.T) {
	g := newTeam(t)
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), peopleForm(1)).AssertStatus(http.StatusSeeOther)
	token := inviteToken(t, g, g.Market)
	link := routes.InvitePath(token)

	visitor := g.maya.NewBrowser()
	visitor.Get(link).AssertRedirect(routes.SessionsPath())
	join(visitor, token).AssertStatus(http.StatusUnauthorized)
	visitor.Get(routes.SessionsPath()).AssertContains("Sign in to open your invite link")
	authtest.SignIn(visitor.Session, visitor.LoginAccount("third"), routes.SessionsPath()).AssertRedirect(link)
	visitor.Get(link).AssertContains("Join " + g.Market.Name)
	// The return happens once. The next sign-in goes to the start page.
	visitor.Get(routes.SessionsPath()).AssertNotContains("invite link")
	authtest.SignIn(visitor.Session, visitor.LoginAccount("third"), routes.SessionsPath()).AssertRedirect("/")
	join(visitor, token).AssertRedirect(routes.BoardsPath() + "#board-" + strconv.FormatInt(g.Market.ID, 10))

	// A signed-out visit to a broken link sets nothing to return to.
	other := g.maya.NewBrowser()
	other.Get(routes.InvitePath("nope")).AssertRedirect(routes.SessionsPath())
	other.Get(routes.SessionsPath()).AssertNotContains("invite link")
	authtest.SignIn(other.Session, other.LoginAccount("fourth"), routes.SessionsPath()).AssertRedirect("/")
}

// A removed member keeps pins they made. Rejoining through a link shows
// them again, and their open My pins page hears about it.
func TestRejoiningThroughALinkRestoresPins(t *testing.T) {
	g := newTeam(t)
	pins := routes.PersonalPinsPath()
	g.leo.Post(pins, pinForm(g.Poster, true)).AssertRedirect(pins)
	g.maya.Post(routes.BoardRemovalsPath(g.Market.ID), apptest.Form{"member": g.second.ID}).AssertRedirect(routes.BoardsPath())
	g.leo.Get(pins).AssertNotContains(g.Poster.Title)
	g.maya.Post(routes.BoardInviteLinksPath(g.Market.ID), peopleForm(1)).AssertStatus(http.StatusSeeOther)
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
