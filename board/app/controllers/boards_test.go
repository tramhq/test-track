package controllers_test

import (
	"net/http"
	"strconv"
	"testing"

	"example.com/board/apptest"
	"example.com/board/routes"
)

func moveForm(from, to int64) apptest.Form {
	return apptest.Form{"from": strconv.FormatInt(from, 10), "to": strconv.FormatInt(to, 10)}
}

func TestManagerMovesCardWithoutChangingPins(t *testing.T) {
	g := newTeam(t)
	for _, user := range []*apptest.Session{g.maya, g.leo} {
		user.Post(routes.PersonalPinsPath(), pinForm(g.Poster, true)).AssertRedirect(routes.PersonalPinsPath())
	}
	card := routes.CardPath(g.Poster.ID)
	move := routes.CardMovesPath(g.Poster.ID)
	away := moveForm(g.Market.ID, g.Studio.ID)
	menu := g.maya.Get(card)
	menu.AssertContains(`action="` + move + `"`)
	menu.AssertContains(`<option value="` + strconv.FormatInt(g.Studio.ID, 10) + `">` + g.Studio.Name + `</option>`)
	menu.AssertContains(`<option value="` + strconv.FormatInt(g.Site.ID, 10) + `">` + g.Site.Name + `</option>`)
	menu.AssertNotContains(`<option value="` + strconv.FormatInt(g.Market.ID, 10) + `">`)
	g.leo.Get(card).AssertNotContains("Move card")
	g.leo.Post(move, away).AssertStatus(http.StatusNotFound)
	g.maya.Post(move, moveForm(g.Market.ID, 999)).AssertStatus(http.StatusNotFound)
	g.maya.Post(move, away).AssertRedirect(card)
	g.maya.Post(move, away).AssertStatus(http.StatusNotFound)
	g.maya.Get(card).AssertContains(g.Studio.Name)
	g.maya.Get(routes.PersonalPinsPath()).AssertContains(g.Poster.Title)
	g.leo.Get(card).AssertStatus(http.StatusNotFound)
	g.leo.Get(routes.PersonalPinsPath()).AssertNotContains(g.Poster.Title)

	g.maya.Post(move, moveForm(g.Studio.ID, g.Market.ID)).AssertRedirect(card)
	g.leo.Get(routes.PersonalPinsPath()).AssertContains(g.Poster.Title)
}

func TestMoveChecksBothBoardsAtWriteTime(t *testing.T) {
	g := newTeam(t)
	move := routes.CardMovesPath(g.Poster.ID)
	for _, id := range []int64{g.Market.ID, g.Site.ID} {
		if _, err := g.maya.DB().ExecContext(g.maya,
			"UPDATE memberships SET manager = (board_id <> $1) WHERE account_id = $2", id, g.first.ID); err != nil {
			t.Fatal(err)
		}
		g.maya.Post(move, moveForm(g.Market.ID, g.Site.ID)).AssertStatus(http.StatusNotFound)
		g.maya.Get(routes.CardPath(g.Poster.ID)).AssertContains(g.Market.Name)
	}
}

func TestRemovalIsLimitedToMembersOfOneManagedBoard(t *testing.T) {
	g := newTeam(t)
	boards := routes.BoardsPath()
	remove := routes.BoardRemovalsPath(g.Market.ID)
	member := apptest.Form{"member": g.second.ID}
	list := g.maya.Get(boards)
	list.AssertContains(`action="` + remove + `"`)
	list.AssertContains(g.second.Email)
	g.leo.Get(boards).AssertNotContains(g.Studio.Name)
	g.leo.Get(boards).AssertNotContains("Remove access")
	g.leo.Post(remove, member).AssertStatus(http.StatusNotFound)
	g.maya.Post(remove, apptest.Form{"member": g.first.ID}).AssertStatus(http.StatusNotFound)
	g.maya.Post(remove, apptest.Form{"member": []string{g.first.ID, g.second.ID}}).AssertStatus(http.StatusBadRequest)
	g.maya.Post(remove, apptest.Form{"member": g.second.ID, "_csrf": "invalid"}).AssertStatus(http.StatusForbidden)
	g.maya.Post(routes.BoardRemovalsPath(g.Studio.ID), member).AssertStatus(http.StatusNotFound)
	g.leo.Get(routes.CardPath(g.Poster.ID)).AssertContains(g.Poster.Title)
	g.maya.Post(remove, member).AssertRedirect(boards)
	g.maya.Get(boards).AssertNotContains(`action="` + remove + `"`)
	g.maya.Post(remove, member).AssertStatus(http.StatusNotFound)
	g.leo.Get(boards).AssertNotContains(g.Market.Name)
	g.leo.Get(routes.CardPath(g.Poster.ID)).AssertStatus(http.StatusNotFound)
	g.leo.Get(routes.CardPath(g.Map.ID)).AssertContains(g.Map.Title)
	g.maya.Get(routes.CardPath(g.Poster.ID)).AssertContains(g.Poster.Title)
}
