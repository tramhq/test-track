package controllers

import (
	"example.com/board/app/models"
	"example.com/board/routes"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
)

type PersonalPinsController struct{}

func (*PersonalPinsController) Index(ctx *app.Context) error {
	return listCards(ctx, true)
}

func (*PersonalPinsController) Create(ctx *app.Context) error {
	session, err := auth.Require(ctx)
	if err != nil {
		return err
	}
	form, err := ctx.Form()
	if err != nil {
		return err
	}
	cardID, err := ctx.FormInt64(form, "card_id", false)
	if err != nil {
		return err
	}
	pinned, err := ctx.FormBool(form, "pinned", false)
	if err != nil {
		return err
	}
	if err := models.SetPinned(ctx, session.ID, cardID, pinned); err != nil {
		return err
	}
	return ctx.Redirect(routes.PersonalPinsPath())
}
