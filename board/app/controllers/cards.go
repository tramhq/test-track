package controllers

import (
	"database/sql"
	"errors"
	"net/http"
	"strings"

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
	version := ""
	if pinsOnly {
		title = "My pins"
		version = pinsVersion(cards, session.FormToken)
		query, err := ctx.Query()
		if err != nil {
			return err
		}
		if query.Has("version") {
			return ctx.TextStatus(http.StatusOK, version)
		}
	}
	return ctx.HTML(pages.Index(title, cards, version, session.Email, session.FormToken))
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

type RenamesController struct{}

func (*RenamesController) Create(ctx *app.Context, cardID int64) error {
	session, err := auth.Require(ctx)
	if err != nil {
		return err
	}
	form, err := ctx.Form()
	if err != nil {
		return err
	}
	boardID, err := ctx.FormInt64(form, "from", false)
	if err != nil {
		return err
	}
	for _, field := range []string{"original", "title"} {
		if len(form[field]) != 1 || ctx.File(field) != nil {
			return ctx.TextStatus(http.StatusBadRequest, "Submit one original and one new card title.")
		}
	}
	title := strings.TrimSpace(form.Get("title"))
	if strings.ContainsAny(title, "\r\n") {
		return app.Invalid("Use a single line for the card title.")
	}
	err = models.RenameCard(ctx, session.ID, cardID, boardID, form.Get("original"), title)
	if errors.Is(err, sql.ErrNoRows) {
		// A lost edit and a lost right to edit both affect zero rows. Only
		// show the saved title and offer a retry to a current manager.
		card, readErr := models.OpenCard(ctx, session.ID, cardID)
		if readErr != nil {
			return readErr
		}
		if !card.Manager {
			return err
		}
		if card.Title != title {
			return ctx.HTMLStatus(http.StatusConflict, pages.ReviewTitle(card, title, session.Email, session.FormToken))
		}
	} else if err != nil {
		return err
	}
	return ctx.Redirect(routes.CardPath(cardID))
}
