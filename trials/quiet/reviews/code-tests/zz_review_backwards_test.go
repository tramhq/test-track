package controllers_test

// Reviewer scratch test. Not part of the pull request.

import (
	"testing"
	"time"
)

// The table is emptied while a tab stays connected, as a restore or a
// clean-up under running servers would do. Does the other process's tab
// still hear the next change?
func TestReviewRelayAfterTheNumberingGoesBack(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	leo.pin(a.Poster, true)
	for range 5 {
		leo.pin(a.Stalls, true)
		leo.pin(a.Stalls, false)
	}
	leoTab := leo.through(a.other).listen()
	if _, err := a.DB().ExecContext(a, "DELETE FROM pin_signals"); err != nil {
		t.Fatal(err)
	}
	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	if m, err := leoTab.read(2 * time.Second); err != nil {
		t.Errorf("after the rows were deleted, the tab on the other process heard nothing in 2s (100 relay periods): %v", err)
	} else {
		t.Logf("heard %d bytes", len(m))
	}
}
