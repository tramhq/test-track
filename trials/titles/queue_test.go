// Run from board with go test -count=1 -v ../trials/titles/queue_test.go.
package titles_test

import (
	"maps"
	"testing"

	"example.com/board/app/models"
	"example.com/board/apptest"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/db"
	"github.com/tramhq/tram/jobs"
)

// Keep the job separate from Board's browser refresh. Observe the same query
// at enqueue and execution without a worker, timer or external effects.
func TestWaitingJob(t *testing.T) {
	s := apptest.New(t)
	manager, reader := s.LoginAccount("first").ID, s.LoginAccount("other").ID
	people := []string{manager, reader}
	board, err := models.Boards().Create(s, models.BoardParams{Name: "Studio"})
	if err != nil {
		t.Fatal(err)
	}
	card, err := board.Cards().Create(s, models.CardParams{Title: "Signal"})
	if err != nil {
		t.Fatal(err)
	}
	for _, person := range people {
		params := models.MembershipParams{AccountID: person, Manager: person == manager}
		if _, err := board.Memberships().Create(s, params); err != nil {
			t.Fatal(err)
		}
		if err := models.SetPinned(s, person, card.ID, true); err != nil {
			t.Fatal(err)
		}
	}

	snapshot := func(ctx db.Context) (map[string]string, error) {
		titles := make(map[string]string)
		for _, person := range people {
			pins, err := models.ListCards(ctx, person, true)
			if err != nil {
				return nil, err
			}
			for _, pin := range pins {
				if pin.ID == card.ID {
					titles[person] = pin.Title
				}
			}
		}
		return titles, nil
	}
	if err := models.RenameCard(s, manager, card.ID, board.ID, card.Title, "Noon"); err != nil {
		t.Fatal(err)
	}
	frozen, err := snapshot(s)
	if err != nil || !maps.Equal(frozen, map[string]string{manager: "Noon", reader: "Noon"}) {
		t.Fatalf("expected two readers at enqueue, err %v", err)
	}
	var observed map[string]string
	job := jobs.Define("ObservePins", func(tx *app.Tx) error {
		var err error
		observed, err = snapshot(tx)
		return err
	})
	s.Enqueue(job)
	s.AssertJobEnqueued(job)
	if err := models.RemoveMember(s, manager, board.ID, reader); err != nil {
		t.Fatal(err)
	}
	if err := models.RenameCard(s, manager, card.ID, board.ID, "Noon", "Dusk"); err != nil {
		t.Fatal(err)
	}
	if pins, err := card.Pins().All(s); err != nil || len(pins) != 2 {
		t.Fatalf("expected both saved pins before execution, err %v", err)
	}
	s.AssertJobEnqueued(job)
	s.PerformEnqueued(job)
	s.AssertNoJobEnqueued()
	if !maps.Equal(observed, map[string]string{manager: "Dusk"}) {
		t.Fatal("expected only the remaining reader and the latest title at execution")
	}
}
