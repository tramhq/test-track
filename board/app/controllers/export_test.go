package controllers

import "time"

// Tests should not wait two seconds for each signal from another server
// process. Set this before any stream opens.
func init() { pinRelayEvery = 20 * time.Millisecond }
