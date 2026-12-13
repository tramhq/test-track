// Package demo supplies the same fictional boards for local trials and tests.
package demo

import (
	"example.com/board/app/models"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/db"
)

type Cards struct {
	Market, Site, Studio        models.Board
	Poster, Stalls, Map, Proofs models.Card
}

// Populate creates two shared boards and one private to the first account.
func Populate(ctx db.Context, first, second auth.Account) (Cards, error) {
	var data Cards
	for _, item := range []struct {
		board   *models.Board
		name    string
		members []auth.Account
	}{
		{&data.Market, "Night market", []auth.Account{first, second}},
		{&data.Site, "Site visit", []auth.Account{first, second}},
		{&data.Studio, "Print studio", []auth.Account{first}},
	} {
		board, err := models.Boards().Create(ctx, models.BoardParams{Name: item.name})
		if err != nil {
			return Cards{}, err
		}
		*item.board = board
		for _, member := range item.members {
			params := models.MembershipParams{AccountID: member.ID, DisplayName: member.Email, Manager: member.ID == first.ID}
			if _, err := board.Memberships().Create(ctx, params); err != nil {
				return Cards{}, err
			}
		}
	}
	for _, item := range []struct {
		card        *models.Card
		board       models.Board
		title, body string
	}{
		{&data.Poster, data.Market, "Print the posters", "Collect 30 copies before the market opens on Friday."},
		{&data.Stalls, data.Market, "Confirm stall numbers", "Give the first two stalls to the bakers."},
		{&data.Map, data.Site, "Map the side entrance", "Mark the step-free route from Cedar Street."},
		{&data.Proofs, data.Studio, "Choose an ink color", "Compare the indigo and rust proofs on cream paper."},
	} {
		card, err := item.board.Cards().Create(ctx, models.CardParams{Title: item.title, Body: item.body})
		if err != nil {
			return Cards{}, err
		}
		*item.card = card
	}
	return data, nil
}
