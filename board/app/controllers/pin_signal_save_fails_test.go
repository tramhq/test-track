package controllers_test

// Adopted from the code review of pull request 2 (finding F4).

import (
	"testing"
	"time"
)

// When a signal cannot be saved, tabs on the saving process still hear of
// the change.
func TestTabsOnTheSavingProcessHearWhenTheSignalSaveFails(t *testing.T) {
	a, maya, leo := newLiveApp(t)
	maya.pin(a.Poster, true)
	leo.pin(a.Poster, true)
	mayaTab, leoTab := maya.listen(), leo.listen()
	// Stand in for a locked or full database: every signal save fails.
	if _, err := a.DB().ExecContext(a, `CREATE TRIGGER review_fail BEFORE INSERT ON pin_signals BEGIN SELECT RAISE(FAIL, 'review'); END`); err != nil {
		t.Fatal(err)
	}
	leo.pin(a.Stalls, true)
	if m, err := leoTab.read(2 * time.Second); err != nil {
		t.Errorf("own pin with a failing save: Leo's tab on the same process heard nothing: %v", err)
	} else {
		t.Logf("own pin with a failing save: Leo's tab on the same process got %d bytes", len(m))
	}
	leoTab = leo.listen()
	maya.rename(a.Poster, a.Market, a.Poster.Title, "Hang the posters")
	if m, err := leoTab.read(2 * time.Second); err != nil {
		t.Errorf("rename with a failing save: Leo's tab on the same process heard nothing in 2s: %v", err)
	} else {
		t.Logf("rename with a failing save: Leo's tab got %d bytes", len(m))
	}
	if m, err := mayaTab.read(2 * time.Second); err != nil {
		t.Errorf("rename with a failing save: Maya's tab on the same process heard nothing in 2s: %v", err)
	} else {
		t.Logf("rename with a failing save: Maya's tab got %d bytes", len(m))
	}
}
