package controllers

import (
	"errors"
	"net/http"

	"example.com/board/app/mailers"
	"example.com/board/app/views/password_resets"
	"example.com/board/routes"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/mail"
)

type PasswordResetsController struct{}

type PasswordResetParams struct {
	Code, Password, Confirmation string
}

func (c *PasswordResetsController) Index(ctx *app.Context) error {
	return c.form(ctx, http.StatusOK)
}

func (c *PasswordResetsController) Create(ctx *app.Context, params PasswordResetParams) error {
	var changed string
	confirm := func(account auth.Account) mail.Message {
		changed = account.ID
		return mailers.PasswordChanged(account)
	}
	if err := auth.ResetPassword(ctx, params.Code, params.Password, params.Confirmation, confirm); err != nil {
		if errors.Is(err, app.Forbidden) {
			return c.form(ctx, http.StatusForbidden, "This form expired. If your code is still valid, try again with the same code.")
		}
		var invalid app.Invalid
		if errors.As(err, &invalid) {
			return c.form(ctx, http.StatusUnprocessableEntity, invalid.Error())
		}
		return err
	}
	// The reset signed this account out everywhere. Tell its open My pins tabs.
	signalPins(ctx, changed)
	ctx.SetCookie(passwordChangedNotice(ctx, 60))
	return ctx.Redirect(routes.SessionsPath())
}

func (c *PasswordResetsController) form(ctx *app.Context, status int, messages ...string) error {
	token, err := auth.LoginToken(ctx)
	if err != nil {
		return err
	}
	return ctx.HTMLStatus(status, password_resets.Index(token, messages...))
}

// This cookie only selects a fixed notice on the next sign-in page.
func passwordChangedNotice(ctx *app.Context, maxAge int) *http.Cookie {
	return &http.Cookie{
		Name: "tram_password_changed", Value: "1", Path: routes.SessionsPath(),
		MaxAge: maxAge, HttpOnly: true, Secure: !ctx.LoopbackHTTP(), SameSite: http.SameSiteLaxMode,
	}
}
