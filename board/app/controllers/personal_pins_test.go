package controllers_test

import (
	"net/http"
	"strconv"
	"testing"

	"example.com/board/app/models"
	"example.com/board/apptest"
	"example.com/board/internal/demo"
	"example.com/board/routes"
	"github.com/tramhq/tram/auth"
)

type team struct {
	demo.Cards
	maya, leo     *apptest.Session
	first, second auth.Account
}

func newTeam(t *testing.T) team {
	t.Helper()
	maya := apptest.New(t)
	leo := maya.NewBrowser()
	first, second := maya.LoginAccount("first"), leo.LoginAccount("other")
	cards, err := demo.Populate(maya, first, second)
	if err != nil {
		t.Fatal(err)
	}
	return team{cards, maya.As(first), leo.As(second), first, second}
}

func pinForm(card models.Card, pin bool) apptest.Form {
	return apptest.Form{"card_id": strconv.FormatInt(card.ID, 10), "pinned": strconv.FormatBool(pin)}
}

func TestPersonalPinsAcrossSessions(t *testing.T) {
	g := newTeam(t)
	pins := routes.PersonalPinsPath()
	card := routes.CardPath(g.Poster.ID)

	g.maya.Get("/").AssertRedirect(routes.CardsPath())
	cards := g.maya.Get(routes.CardsPath())
	cards.AssertContains(`href="` + pins + `"`)
	cards.AssertContains(`href="` + card + `"`)
	page := g.maya.Get(card)
	page.AssertContains(g.Poster.Body)
	page.AssertContains(`action="` + pins + `"`)
	page.AssertContains(`name="pinned" value="true"`)
	form := pinForm(g.Poster, true)
	form["_csrf"] = page.FormToken()
	form["account_id"] = g.second.ID
	g.maya.Post(pins, form).AssertRedirect(pins)
	g.maya.Post(pins, form).AssertRedirect(pins)
	rows, err := g.Poster.Pins().All(g.maya)
	if err != nil || len(rows) != 1 || rows[0].AccountID != g.first.ID {
		t.Fatalf("expected a single pin owned by the signed-in account, got %d rows, err %v", len(rows), err)
	}

	g.leo.Get(pins).AssertNotContains(g.Poster.Title)
	g.leo.Get(card).AssertContains(`name="pinned" value="true"`)
	g.leo.Post(pins, pinForm(g.Poster, true)).AssertRedirect(pins)
	g.maya.Post(pins, pinForm(g.Stalls, true)).AssertRedirect(pins)
	g.maya.Post(pins, pinForm(g.Map, true)).AssertRedirect(pins)
	g.maya.Post(routes.SignOutsPath(), nil).AssertRedirect("/")
	g.maya.Get(pins).AssertRedirect(routes.SessionsPath())
	again := g.maya.NewBrowser().As(g.first)
	list := again.Get(pins)
	list.AssertHeader("Cache-Control", "no-store")
	list.AssertContains(`href="` + card + `"`)
	list.AssertContains(g.Poster.Title)
	list.AssertContains(g.Market.Name)
	list.AssertContains(g.Map.Title)
	list.AssertContains(g.Site.Name)
	list.AssertNotContains(g.Proofs.Title)
	list.AssertContains(`name="pinned" value="false"`)

	remove := pinForm(g.Poster, false)
	remove["_csrf"] = list.FormToken()
	remove["account_id"] = g.second.ID
	remove["pin_id"] = "2"
	again.Post(pins, remove).AssertRedirect(pins)
	again.Post(pins, remove).AssertRedirect(pins)
	remaining := again.Get(pins)
	remaining.AssertNotContains(g.Poster.Title)
	remaining.AssertContains(g.Stalls.Title)
	remaining.AssertContains(g.Map.Title)
	g.leo.Get(pins).AssertContains(g.Poster.Title)
	g.leo.Get(pins).AssertNotContains(g.Map.Title)
}

func TestPinVisibilityFollowsMovesAndMembership(t *testing.T) {
	g := newTeam(t)
	pins := routes.PersonalPinsPath()
	card := routes.CardPath(g.Poster.ID)
	for _, browser := range []*apptest.Session{g.maya, g.leo} {
		for _, c := range []models.Card{g.Poster, g.Stalls, g.Map} {
			browser.Post(pins, pinForm(c, true)).AssertRedirect(pins)
		}
	}
	g.leo.Get(pins).AssertContains(g.Poster.Title)
	stale := g.leo.Get(card).FormToken()
	if _, err := g.maya.DB().ExecContext(g.maya, "UPDATE cards SET board_id = $1 WHERE id = $2", g.Studio.ID, g.Poster.ID); err != nil {
		t.Fatal(err)
	}

	// The card moved to a board only Maya can access.
	g.maya.Get(pins).AssertContains(g.Poster.Title)
	g.maya.Get(pins).AssertContains(g.Studio.Name)
	g.maya.Get(card).AssertContains(g.Studio.Name)
	for _, path := range []string{pins, routes.CardsPath()} {
		page := g.leo.Get(path)
		page.AssertNotContains(g.Poster.Title)
		page.AssertNotContains(g.Studio.Name)
		page.AssertNotContains(`href="` + card + `"`)
		page.AssertContains(g.Stalls.Title)
		page.AssertContains(g.Map.Title)
	}
	g.leo.Get(card).AssertStatus(http.StatusNotFound).AssertNotContains(g.Poster.Body)
	for _, pinned := range []bool{true, false} {
		form := pinForm(g.Poster, pinned)
		form["_csrf"] = stale
		form["board_id"] = strconv.FormatInt(g.Market.ID, 10)
		g.leo.Post(pins, form).AssertStatus(http.StatusNotFound)
	}

	if _, err := g.maya.DB().ExecContext(g.maya, "DELETE FROM memberships WHERE account_id = $1 AND board_id = $2", g.second.ID, g.Market.ID); err != nil {
		t.Fatal(err)
	}
	remaining := g.leo.Get(pins)
	remaining.AssertNotContains(g.Stalls.Title)
	remaining.AssertNotContains(g.Market.Name)
	remaining.AssertContains(g.Map.Title)
	g.leo.Get(routes.CardPath(g.Stalls.ID)).AssertStatus(http.StatusNotFound)
	g.leo.Post(pins, pinForm(g.Stalls, false)).AssertStatus(http.StatusNotFound)
	g.maya.Get(pins).AssertContains(g.Stalls.Title)

	// Both hidden pins are still intact if access returns.
	for _, board := range []models.Board{g.Studio, g.Market} {
		if _, err := board.Memberships().Create(g.maya, models.MembershipParams{AccountID: g.second.ID}); err != nil {
			t.Fatal(err)
		}
	}
	restored := g.leo.Get(pins)
	restored.AssertContains(g.Poster.Title)
	restored.AssertContains(g.Stalls.Title)
	restored.AssertContains(g.Map.Title)
}

func TestPinWriteRequiresSessionTokenAndAccessibleCard(t *testing.T) {
	g := newTeam(t)
	pins := routes.PersonalPinsPath()
	guest := g.maya.NewBrowser()
	guest.Get(routes.CardsPath()).AssertRedirect(routes.SessionsPath())
	guest.Get(pins).AssertRedirect(routes.SessionsPath())
	guest.Get(routes.CardPath(g.Poster.ID)).AssertStatus(http.StatusUnauthorized)
	guest.Post(pins, pinForm(g.Poster, true)).AssertStatus(http.StatusUnauthorized)

	valid := g.leo.Get(routes.CardsPath()).FormToken()
	for _, token := range []any{[]string{}, "invalid", []string{valid, valid}, g.maya.Get(routes.CardsPath()).FormToken()} {
		form := pinForm(g.Poster, true)
		form["_csrf"] = token
		g.leo.Post(pins, form).AssertStatus(http.StatusForbidden)
	}
	for _, form := range []apptest.Form{
		{"card_id": "1"},
		{"card_id": "1.0", "pinned": "true"},
		{"card_id": []string{"1", "2"}, "pinned": "true"},
		{"card_id": "1", "pinned": []string{"true", "false"}},
		{"card_id": "1", "pinned": "on"},
	} {
		g.leo.Post(pins, form).AssertStatus(http.StatusBadRequest)
	}
	g.leo.Get(routes.CardsPath()).AssertNotContains(g.Proofs.Title)
	g.leo.Get(routes.CardPath(g.Proofs.ID)).AssertStatus(http.StatusNotFound)
	g.leo.Post(pins, pinForm(g.Proofs, true)).AssertStatus(http.StatusNotFound)
	g.leo.Post(pins, apptest.Form{"card_id": "999", "pinned": "true"}).AssertStatus(http.StatusNotFound)
	g.leo.Get(pins).AssertContains("No pins to show")
	if rows, err := g.Proofs.Pins().All(g.leo); err != nil || len(rows) != 0 {
		t.Fatalf("unexpected private card pins after rejected requests, err %v", err)
	}
}
