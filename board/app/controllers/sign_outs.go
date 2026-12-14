package controllers

import (
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
)

type SignOutsController struct{}

func (c *SignOutsController) Create(ctx *app.Context) error {
	// Note whose tabs to tell before the session is gone.
	session, err := auth.Current(ctx)
	if err != nil {
		return err
	}
	if err := auth.SignOut(ctx); err != nil {
		return err
	}
	// An open My pins tab in this browser then stops showing the list.
	signalPins(ctx, session.ID)
	// A link waiting to be returned to after sign-in belonged to this
	// visit. The next person to sign in here starts at the start page.
	ctx.SetCookie(joinCookie(ctx, "", -1))
	return ctx.Redirect("/")
}
