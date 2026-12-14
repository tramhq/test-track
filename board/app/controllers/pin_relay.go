package controllers

import (
	"context"
	"crypto/rand"
	"log"
	"sync"
	"time"

	"example.com/board/app/models"
	"github.com/tramhq/tram/app"
)

// pinRelayEvery is how often a server process with an open My pins stream
// looks for signals saved by the other processes. Two seconds leaves room
// for one failed read before a tab has waited six.
var pinRelayEvery = 2 * time.Second

// A pinRelay passes on the signals that other server processes saved.
//
// Tram's Broadcast reaches the streams of one process, and only a request
// can call it. So the open My pins streams do the relaying themselves. One
// of them at a time reads the new signals and broadcasts each to the
// streams of this process. The cost is one small read every period however
// many tabs are open, and nothing while none is.
type pinRelay struct {
	// server names this process in the signals it saves. It broadcasts
	// those itself, so the relay leaves them out.
	server string
	// turn is held by the stream that is reading.
	turn chan struct{}

	mu      sync.Mutex
	streams int
	seen    int64 // the newest signal already passed on
}

// A server process opens one database and so has one relay. Tests open
// several. Signal outside a transaction, which has an executor of its own.
var pinRelays sync.Map // db.Executor → *pinRelay

func relayFor(ctx *app.Context) *pinRelay {
	database := ctx.DB()
	if relay, ok := pinRelays.Load(database); ok {
		return relay.(*pinRelay)
	}
	relay, _ := pinRelays.LoadOrStore(database, &pinRelay{server: rand.Text(), turn: make(chan struct{}, 1)})
	return relay.(*pinRelay)
}

// join counts a stream in, or a request for one. After a time with no
// streams, start from the newest signal. The tab that is connecting checks
// for everything older.
func (r *pinRelay) join(ctx *app.Context) error {
	r.mu.Lock()
	defer r.mu.Unlock()
	if r.streams == 0 {
		seen, err := models.LastPinSignal(ctx)
		if err != nil {
			return err
		}
		r.seen = seen
	}
	r.streams++
	return nil
}

func (r *pinRelay) leave() {
	r.mu.Lock()
	defer r.mu.Unlock()
	r.streams--
}

// pass waits for the turn, then reads for the whole process until this
// stream ends. The next stream takes over where it stopped.
func (r *pinRelay) pass(reading context.Context, ctx *app.Context) {
	select {
	case r.turn <- struct{}{}:
		defer func() { <-r.turn }()
	case <-reading.Done():
		return
	}
	period := time.NewTicker(pinRelayEvery)
	defer period.Stop()
	failing := false
	for {
		// Read at once. The stream before this one may have ended just
		// short of its next read.
		err := r.read(ctx)
		if reading.Err() != nil {
			return
		}
		// Say it once. Until a read works again, tabs on this process
		// only catch up on their own slow check.
		if err != nil && !failing {
			log.Print("pins: cannot read the signals saved by other server processes")
		}
		failing = err != nil
		select {
		case <-period.C:
		case <-reading.Done():
			return
		}
	}
}

func (r *pinRelay) read(ctx *app.Context) error {
	r.mu.Lock()
	seen := r.seen
	r.mu.Unlock()
	signals, err := models.PinSignalsAfter(ctx, seen)
	if err != nil {
		return err
	}
	for _, signal := range signals {
		seen = max(seen, signal.Seq)
		if signal.Server != r.server {
			ctx.Broadcast(pinsTopic(signal.AccountID))
		}
	}
	r.mu.Lock()
	r.seen = max(r.seen, seen)
	r.mu.Unlock()
	return nil
}
