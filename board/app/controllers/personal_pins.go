package controllers

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
	"fmt"
	"net/http"

	"example.com/board/app/models"
	"example.com/board/routes"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
)

type PersonalPinsController struct{}

// The version changes only with this browser's visible list. Bind it to the
// session so signing in again refreshes the page's forms even for identical pins.
func pinsVersion(cards []models.CardSummary, token string) string {
	mac := hmac.New(sha256.New, []byte(token))
	for _, card := range cards {
		fmt.Fprintf(mac, "%d %d %q %q\n", card.ID, card.BoardID, card.BoardName, card.Title)
	}
	return hex.EncodeToString(mac.Sum(nil))
}

// Keep the change check on a separate path. Earlier Board builds ignore
// a query on /pins and send an entire HTML page instead of a version.
// A WebSocket request to the same path waits for signals instead. A build
// without it answers with the version, and the tab keeps checking by timer.
type PinVersionsController struct{}

func (*PinVersionsController) Index(ctx *app.Context) error {
	session, err := auth.Require(ctx)
	if err != nil {
		return ended(ctx, err)
	}
	if ctx.StreamRequested() {
		// The stream sorts its own ordinary closes from failures.
		return watchPins(ctx, session)
	}
	cards, err := models.ListCards(ctx, session.ID, true)
	if err != nil {
		return ended(ctx, err)
	}
	return ctx.TextStatus(http.StatusOK, pinsVersion(cards, session.FormToken))
}

// ended drops the error of a check or handshake whose tab closed while it
// was in flight. That ends the request too. Nobody is left to answer, and
// nothing failed.
func ended(ctx *app.Context, err error) error {
	if ctx.Err() != nil {
		return nil
	}
	return err
}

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
	// The same person may have My pins open in another tab or browser.
	signalPins(ctx, session.ID)
	return ctx.Redirect(routes.PersonalPinsPath())
}
