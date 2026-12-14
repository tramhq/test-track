package controllers

import (
	"errors"
	"net/http"

	"example.com/board/app/views/sessions"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
)

type SessionsController struct{}

type SessionParams struct {
	Email    string
	Password string
}

func (c *SessionsController) Index(ctx *app.Context) error {
	return c.form(ctx, http.StatusOK)
}

func (c *SessionsController) Create(ctx *app.Context, params SessionParams) error {
	// Signing in replaces this browser's session, even for the same account.
	previous, err := auth.Current(ctx)
	if err != nil {
		return err
	}
	if err := auth.SignIn(ctx, params.Email, params.Password); err != nil {
		var invalid app.Invalid
		if errors.As(err, &invalid) {
			return c.form(ctx, http.StatusUnprocessableEntity, invalid.Error())
		}
		return err
	}
	// A My pins tab left open here switches to the new session's list and forms.
	signalPins(ctx, previous.ID)
	return ctx.Redirect(afterSignIn(ctx))
}

func (c *SessionsController) form(ctx *app.Context, status int, messages ...string) error {
	token, err := auth.LoginToken(ctx)
	if err != nil {
		return err
	}
	session, err := auth.Current(ctx)
	if err != nil {
		return err
	}
	notice := passwordChangedNotice(ctx, -1)
	changed := ctx.Method() == http.MethodGet && ctx.Cookie(notice.Name) == notice.Value
	if changed {
		ctx.SetCookie(notice)
	}
	return ctx.HTMLStatus(status, sessions.Index(token, session.Email, session.FormToken, changed, joiningAfterSignIn(ctx), messages...))
}
