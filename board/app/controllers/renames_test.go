package controllers_test

import (
	"net/http"
	"strconv"
	"testing"

	"example.com/board/app/models"
	"example.com/board/apptest"
	"example.com/board/routes"
)

func renameForm(card models.Card, title string) apptest.Form {
	return apptest.Form{"from": strconv.FormatInt(card.BoardID, 10), "original": card.Title, "title": title}
}

func TestDelayedPinRefreshReadsLatestVisibleTitle(t *testing.T) {
	g := newTeam(t)
	pins := routes.PersonalPinsPath()
	card := routes.CardPath(g.Poster.ID)
	rename := routes.CardRenamesPath(g.Poster.ID)
	for _, user := range []*apptest.Session{g.maya, g.leo} {
		user.Post(pins, pinForm(g.Poster, true)).AssertRedirect(pins)
		user.Get(pins).AssertContains("data-pins-version")
		user.Get(routes.CardsPath()).AssertNotContains("data-pins-version")
	}
	g.maya.Post(pins, pinForm(g.Map, true)).AssertRedirect(pins)
	page := g.maya.Get(card)
	page.AssertContains(`action="` + rename + `"`)
	form := renameForm(g.Poster, "First edit")
	form["_csrf"] = page.FormToken()
	g.maya.Post(rename, form).AssertRedirect(card)

	// Even if this response arrives later, it cannot display a stale title.
	version := g.leo.Get(pins + "?version")
	version.AssertHeader("Cache-Control", "no-store")
	version.AssertHeader("Content-Type", "text/plain; charset=utf-8")
	version.AssertNotContains("First edit")
	version.AssertNotContains(g.leo.Get(card).FormToken())
	version.AssertNotContains(g.second.Email)
	form["original"] = "First edit"
	form["title"] = "  Final <edit>  "
	g.maya.Post(rename, form).AssertRedirect(card)

	for _, user := range []*apptest.Session{g.maya, g.leo} {
		list := user.Get(pins)
		list.AssertContains(`href="` + card + `">Final &lt;edit&gt;</a>`)
		list.AssertContains(`aria-label="Unpin Final &lt;edit&gt;"`)
		list.AssertNotContains("First edit")
		list.AssertNotContains(g.Poster.Title)
		user.Get(card).AssertContains(g.Poster.Body)
	}
	g.maya.Get(pins).AssertContains(g.Map.Title)
	g.leo.Get(pins).AssertNotContains(g.Map.Title)

	// An old notification may also arrive after a move or an unpin.
	g.maya.Post(routes.CardMovesPath(g.Poster.ID), moveForm(g.Market.ID, g.Studio.ID)).AssertRedirect(card)
	g.leo.Get(pins).AssertContains("No pins to show")
	g.maya.Post(pins, pinForm(g.Poster, false)).AssertRedirect(pins)
	g.maya.Get(pins).AssertNotContains("Final")
	g.maya.Get(pins).AssertContains(g.Map.Title)
	g.maya.Post(routes.CardMovesPath(g.Poster.ID), moveForm(g.Studio.ID, g.Market.ID)).AssertRedirect(card)
	g.leo.Get(pins).AssertContains("Final &lt;edit&gt;")
	g.maya.Get(pins).AssertNotContains("Final")
}

func TestRenameRequiresCurrentManagerAndCurrentCard(t *testing.T) {
	g := newTeam(t)
	card := routes.CardPath(g.Poster.ID)
	rename := routes.CardRenamesPath(g.Poster.ID)
	form := renameForm(g.Poster, "New title")
	guest := g.maya.NewBrowser()
	guest.Post(rename, form).AssertStatus(http.StatusUnauthorized)
	guest.Get(routes.PersonalPinsPath() + "?version").AssertRedirect(routes.SessionsPath())
	g.leo.Get(card).AssertNotContains("Rename card")
	form["account_id"] = g.first.ID
	g.leo.Post(rename, form).AssertStatus(http.StatusNotFound)
	form["_csrf"] = g.leo.Get(card).FormToken()
	g.maya.Post(rename, form).AssertStatus(http.StatusForbidden)
	delete(form, "_csrf")
	g.maya.Post(rename, renameForm(g.Poster, "  ")).AssertStatus(http.StatusUnprocessableEntity)
	g.maya.Post(rename, renameForm(g.Poster, "one\ntwo")).AssertStatus(http.StatusUnprocessableEntity)
	duplicate := renameForm(g.Poster, "")
	duplicate["title"] = []string{"one", "two"}
	g.maya.Post(rename, duplicate).AssertStatus(http.StatusBadRequest)
	g.maya.Get(card).AssertContains(g.Poster.Title)

	g.maya.Post(rename, form).AssertRedirect(card)
	review := g.maya.Post(rename, renameForm(g.Poster, "Older <edit>")).AssertStatus(http.StatusConflict)
	review.AssertContains("New title")
	review.AssertContains(`name="original" value="New title"`)
	review.AssertContains(`name="title" value="Older &lt;edit&gt;"`)
	review.AssertContains("Keep saved title")
	review.AssertContains("Save my title")
	// A retry of the already-saved title needs no further decision.
	g.maya.Post(rename, form).AssertRedirect(card)
	g.maya.Get(card).AssertContains("New title")
	form["original"] = "New title"
	form["title"] = "Another edit"
	g.maya.Post(routes.CardMovesPath(g.Poster.ID), moveForm(g.Market.ID, g.Site.ID)).AssertRedirect(card)
	moved := g.maya.Post(rename, form).AssertStatus(http.StatusConflict)
	moved.AssertContains("Saved title on " + g.Site.Name)
	moved.AssertContains(`name="title" value="Another edit"`)
	form["from"] = strconv.FormatInt(g.Site.ID, 10)
	if _, err := g.maya.DB().ExecContext(g.maya,
		"UPDATE memberships SET manager = false WHERE account_id = $1 AND board_id = $2", g.first.ID, g.Site.ID); err != nil {
		t.Fatal(err)
	}
	lost := g.maya.Post(rename, form).AssertStatus(http.StatusNotFound)
	lost.AssertNotContains("New title")
	lost.AssertNotContains("Save my title")
	g.maya.Get(card).AssertContains("New title")
}
