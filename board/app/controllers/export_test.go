package controllers

import (
	"time"

	"github.com/tramhq/tram/db"
)

// Tests should not wait two seconds for each signal from another server
// process. Set this before any stream opens.
func init() { pinRelayEvery = 20 * time.Millisecond }

// PinRelayLooksBack is how many empty reads pass between checks that the
// signal numbering has not gone back.
const PinRelayLooksBack = pinRelayLooksBack

// SlowRelay makes the server process on this database read the signals of
// the others only this often, so a test can act between two reads. Call it
// before any stream opens there.
func SlowRelay(database db.Executor, every time.Duration) {
	pinRelays.Store(database, newPinRelay(every))
}
