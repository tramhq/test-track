package controllers

import (
	"testing"

	"example.com/board/app/models"
)

func TestPinsVersionTracksWhatTheSessionCanSee(t *testing.T) {
	cards := []models.VisibleCard{{Card: models.Card{ID: 1, BoardID: 2, Title: "Original"}, BoardName: "Shared"}}
	before := pinsVersion(cards, "one")
	if before == pinsVersion(nil, "one") || before == pinsVersion(cards, "two") {
		t.Fatal("a removed pin or a new session must refresh the page")
	}
	cards[0].Body = "Only visible on the card page"
	if before != pinsVersion(cards, "one") {
		t.Fatal("a body-only edit must leave the pins page alone")
	}
	cards[0].Title = "Renamed"
	if before == pinsVersion(cards, "one") {
		t.Fatal("renaming a pinned card must change the version")
	}
}
