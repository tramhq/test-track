package controllers_test

// Adopted from the code review of pull request 2 (finding F5).

import "testing"

// The table is emptied while a tab stays connected, as a restore or a
// clean-up under running servers would do. The other process's tab must
// still hear the next change.
func TestPinRelayStartsOverWhenTheNumberingGoesBack(t *testing.T) {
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
	leoTab.signaled("after the rows were deleted and the card renamed")
}
