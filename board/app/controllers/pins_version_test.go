package controllers

import (
	"testing"

	"example.com/board/app/models"
)

func TestPinsVersionTracksWhatTheSessionCanSee(t *testing.T) {
	cards := []models.CardSummary{{ID: 1, BoardID: 2, Title: "Original", BoardName: "Shared", Pinned: true}}
	before := pinsVersion(cards, "one")
	if before == pinsVersion(nil, "one") || before == pinsVersion(cards, "two") {
		t.Fatal("a removed pin or a new session must refresh the page")
	}
	cards[0].BoardName = "Studio"
	if before == pinsVersion(cards, "one") {
		t.Fatal("the current board name must change the version")
	}
	cards[0].BoardName = "Shared"
	cards[0].Title = "Renamed"
	if before == pinsVersion(cards, "one") {
		t.Fatal("renaming a pinned card must change the version")
	}
}
