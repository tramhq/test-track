package controllers

import (
	"errors"

	"example.com/board/app/models"
	"example.com/board/app/views/pages"
	"example.com/board/routes"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
)

type CardsController struct{}

func (*CardsController) Index(ctx *app.Context) error {
	return listCards(ctx, false)
}

func listCards(ctx *app.Context, pinsOnly bool) error {
	session, err := auth.Require(ctx)
	if errors.Is(err, app.Unauthorized) {
		return ctx.Redirect(routes.SessionsPath())
	}
	if err != nil {
		return err
	}
	cards, err := models.ListCards(ctx, session.ID, pinsOnly)
	if err != nil {
		return err
	}
	title := "All cards"
	if pinsOnly {
		title = "My pins"
	}
	return ctx.HTML(pages.Index(title, cards, pinsOnly, session.Email, session.FormToken))
}

func (*CardsController) Show(ctx *app.Context, id int64) error {
	session, err := auth.Require(ctx)
	if err != nil {
		return err
	}
	card, err := models.OpenCard(ctx, session.ID, id)
	if err != nil {
		return err
	}
	destinations, err := models.MoveDestinations(ctx, session.ID, card.BoardID)
	if err != nil {
		return err
	}
	return ctx.HTML(pages.Show(card, destinations, session.Email, session.FormToken))
}
