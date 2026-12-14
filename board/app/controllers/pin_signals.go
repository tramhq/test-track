package controllers

import (
	"context"
	"errors"
	"log"

	"example.com/board/app/models"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
)

// Each account has one topic. The server picks it from the session, so
// a browser can only listen for its own account.
func pinsTopic(accountID string) string { return "pins " + accountID }

// pinsSignal is the whole message. It names an element no page has.
const pinsSignal = "pins-changed"

var errSessionEnded = errors.New("the session that opened this stream has ended")

// watchPins keeps a My pins tab informed without sending it the list. The
// stream only says "check now", once on connection and again after each
// signal. The tab then reads its version and its list through the ordinary
// requests, which check the session every time. Titles, forms and tokens
// stay out of the socket.
func watchPins(ctx *app.Context, opened auth.Session) error {
	// Join before the stream opens. If the signals cannot be read, say on
	// a database without their table, the handshake fails and the tab
	// keeps to its timed check. Joining first also means no signal falls
	// between the relay's starting point and the tab's first check.
	relay := relayFor(ctx)
	if err := relay.join(ctx); err != nil {
		return ended(ctx, err)
	}
	defer relay.leave()
	reading, stop := context.WithCancel(ctx)
	defer stop()
	open := false
	var failed error // a session lookup that failed while the tab was still there
	err := ctx.StreamUpdates(pinsTopic(opened.ID), func() ([]app.Update, error) {
		// A socket can outlive its sign-in. Stop once that session ends.
		session, err := auth.Current(ctx)
		if err != nil {
			if ctx.Err() == nil {
				failed = err
			}
			return nil, err
		}
		if session.ID != opened.ID {
			return nil, errSessionEnded
		}
		// The first call means the stream is open. Take a turn at relaying.
		if !open {
			open = true
			go relay.pass(reading, ctx)
		}
		return []app.Update{{Target: pinsSignal}}, nil
	})
	switch {
	case failed != nil:
		return failed
	case errors.Is(err, errSessionEnded):
		return nil
	case err != nil && ctx.Err() != nil:
		// The tab closed or its connection dropped, perhaps while a lookup
		// or a write was in flight. That is how every stream ends.
		return nil
	}
	return err
}

// signalPins asks this account's open My pins tabs to check their version.
// Call it after the write has committed and outside a transaction. An empty
// account is skipped. Tabs connected to this server process hear at once.
// The saved signal reaches the other processes' tabs through their relays.
func signalPins(ctx *app.Context, accountID string) {
	if accountID == "" {
		return
	}
	// The change is already saved, so a failure here must not fail the
	// request. Log without the error, which can quote private data.
	if err := models.SignalPins(ctx, relayFor(ctx).server, accountID); err != nil {
		log.Print("pins: a signal was not saved for the other server processes")
	}
	ctx.Broadcast(pinsTopic(accountID))
}

// signalCardPins does the same for everyone who pinned the card and can
// see it on either board.
func signalCardPins(ctx *app.Context, cardID, from, to int64) {
	accounts, err := models.SignalCardPins(ctx, relayFor(ctx).server, cardID, from, to)
	if err != nil {
		// Tell this process's tabs all the same, as signalPins does.
		log.Printf("pins: the signals for card %d were not saved for the other server processes", cardID)
		accounts, err = models.CardPinAccounts(ctx, cardID, from, to)
	}
	if err != nil {
		log.Printf("pins: no live signal after a change to card %d", cardID)
		return
	}
	for _, accountID := range accounts {
		ctx.Broadcast(pinsTopic(accountID))
	}
}
