// Run from board with go test -count=3 -benchtime=100x -v ../trials/titles/read_test.go.
package titles_test

import (
	"fmt"
	"strings"
	"testing"

	"example.com/board/app/models"
	"example.com/board/apptest"
)

func TestPinRead(t *testing.T) {
	const count = 32
	s := apptest.New(t)
	reader := s.LoginAccount("first")
	board, err := models.Boards().Create(s, models.BoardParams{Name: "Market"})
	if err != nil {
		t.Fatal(err)
	}
	if _, err := board.Memberships().Create(s, models.MembershipParams{AccountID: reader.ID}); err != nil {
		t.Fatal(err)
	}
	for i := 1; i <= count; i++ {
		card, err := board.Cards().Create(s, models.CardParams{Title: fmt.Sprintf("Poster %02d", i)})
		if err != nil {
			t.Fatal(err)
		}
		if err := models.SetPinned(s, reader.ID, card.ID, true); err != nil {
			t.Fatal(err)
		}
	}

	for _, size := range []int{0, 64 << 10} {
		if _, err := s.DB().ExecContext(s, "UPDATE cards SET body = $1", strings.Repeat("x", size)); err != nil {
			t.Fatal(err)
		}
		// Warm the read and verify exactly what the list needs, outside the measurement.
		cards, err := models.ListCards(s, reader.ID, true)
		if err != nil || len(cards) != count {
			t.Fatalf("read %d cards, err %v", len(cards), err)
		}
		for i, card := range cards {
			if card.Title != fmt.Sprintf("Poster %02d", count-i) || !card.Pinned || card.BoardName != board.Name {
				t.Fatalf("wrong card at position %d", i)
			}
		}
		sample := testing.Benchmark(func(b *testing.B) {
			for b.Loop() {
				list, err := models.ListCards(s, reader.ID, true)
				if err != nil || len(list) != count {
					b.Fatal("read failed")
				}
			}
		})
		if sample.N == 0 {
			t.Fatal("no completed reads")
		}
		t.Logf("body=%d B, %d reads, %d Go heap B/list", size, sample.N, sample.AllocedBytesPerOp())
	}
}
