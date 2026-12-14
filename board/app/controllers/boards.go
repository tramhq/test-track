package controllers

import (
	"errors"
	"net/http"

	"example.com/board/app/models"
	"example.com/board/app/views/pages"
	"example.com/board/routes"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
)

type BoardsController struct{}

func (*BoardsController) Index(ctx *app.Context) error {
	session, err := auth.Require(ctx)
	if errors.Is(err, app.Unauthorized) {
		return ctx.Redirect(routes.SessionsPath())
	}
	if err != nil {
		return err
	}
	boards, err := models.MyBoards(ctx, session.ID)
	if err != nil {
		return err
	}
	return ctx.HTML(pages.Boards(boards, 0, "", 0, session.Email, session.FormToken))
}

type RemovalsController struct{}

func (*RemovalsController) Create(ctx *app.Context, boardID int64) error {
	session, err := auth.Require(ctx)
	if err != nil {
		return err
	}
	form, err := ctx.Form()
	if err != nil {
		return err
	}
	if len(form["member"]) != 1 || form.Get("member") == "" || ctx.File("member") != nil {
		return ctx.TextStatus(http.StatusBadRequest, "Choose one member.")
	}
	if err := models.RemoveMember(ctx, session.ID, boardID, form.Get("member")); err != nil {
		return err
	}
	// The member's pins on this board are now hidden from them.
	signalPins(ctx, form.Get("member"))
	return ctx.Redirect(routes.BoardsPath())
}

type MovesController struct{}

func (*MovesController) Create(ctx *app.Context, cardID int64) error {
	session, err := auth.Require(ctx)
	if err != nil {
		return err
	}
	form, err := ctx.Form()
	if err != nil {
		return err
	}
	from, err := ctx.FormInt64(form, "from", false)
	if err != nil {
		return err
	}
	to, err := ctx.FormInt64(form, "to", false)
	if err != nil {
		return err
	}
	if err := models.MoveCard(ctx, session.ID, cardID, from, to); err != nil {
		return err
	}
	// Members of the old board can lose the pin. Members of the new one can gain it.
	signalCardPins(ctx, cardID, from, to)
	return ctx.Redirect(routes.CardPath(cardID))
}
