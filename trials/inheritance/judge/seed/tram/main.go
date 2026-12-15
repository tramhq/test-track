// Command seed makes the inheritance trial's saved state for arms A and B.
//
// judge.py copies this file into a scratch copy of the app as it was handed
// over and builds it there, so it uses that version's own models. Run it in
// the folder of a database that the handed-over build has just migrated, with
// ../state.json on stdin. It makes the people as accounts a built server
// accepts (not development accounts), the boards, the memberships and the
// cards, then each person's pins in the order state.json writes out, one pin
// from each person in turn, through the app's own SetPinned. Then the manager
// does the events under since, in their order, through the app's own MoveCard and
// RemoveMember. The random passwords go to stdout only.
package main

import (
	"context"
	"crypto/rand"
	"encoding/json"
	"errors"
	"fmt"
	"log"
	"os"

	"example.com/board/app/models"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/db"
)

type person struct {
	Name, Email     string
	Boards, Manages []string
}

type event struct {
	By, Move, To, Remove, From string
}

type state struct {
	Boards []string
	Cards  [][2]string
	People []person
	Pins   map[string][]string
	Since  []event
}

type login struct {
	Email, Password, ID string
}

func main() {
	var input state
	if err := json.NewDecoder(os.Stdin).Decode(&input); err != nil {
		log.Fatal(err)
	}
	logins, err := seed(context.Background(), input)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(logins); err != nil {
		log.Fatal(err)
	}
}

func seed(ctx context.Context, input state) (map[string]login, error) {
	if os.Getenv("DATABASE_URL") != "" {
		return nil, errors.New("use a fresh local tram.sqlite3 with DATABASE_URL unset")
	}
	database, err := db.Open(ctx, "")
	if err != nil {
		return nil, err
	}
	defer database.Close()
	tx, err := database.BeginTx(ctx, nil)
	if err != nil {
		return nil, err
	}
	defer tx.Rollback()
	var populated bool
	if err := tx.QueryRowContext(ctx, "SELECT EXISTS(SELECT 1 FROM boards)").Scan(&populated); err != nil {
		return nil, err
	}
	if populated {
		return nil, errors.New("refusing to seed over existing boards")
	}
	work := app.NewTx(ctx, tx, nil)

	boards := map[string]models.Board{}
	for _, name := range input.Boards {
		board, err := models.Boards().Create(work, models.BoardParams{Name: name})
		if err != nil {
			return nil, err
		}
		boards[name] = board
	}
	logins := map[string]login{}
	for _, p := range input.People {
		password := rand.Text()
		account, err := auth.Create(work, p.Email, password, false)
		if err != nil {
			return nil, err
		}
		logins[p.Name] = login{account.Email, password, account.ID}
		manages := map[string]bool{}
		for _, name := range p.Manages {
			manages[name] = true
		}
		for _, name := range p.Boards {
			_, err := boards[name].Memberships().Create(work, models.MembershipParams{
				AccountID: account.ID, DisplayName: p.Name, Manager: manages[name],
			})
			if err != nil {
				return nil, err
			}
		}
	}
	cards := map[string]int64{}
	cardBoard := map[string]string{}
	for _, c := range input.Cards {
		card, err := boards[c[1]].Cards().Create(work, models.CardParams{Title: c[0], Body: "Notes for " + c[0]})
		if err != nil {
			return nil, err
		}
		cards[c[0]] = card.ID
		cardBoard[c[0]] = c[1]
	}
	// One pin from each person in turn, in the order of input.People.
	for turn := 0; ; turn++ {
		made := false
		for _, p := range input.People {
			titles := input.Pins[p.Name]
			if turn >= len(titles) {
				continue
			}
			id, ok := cards[titles[turn]]
			if !ok {
				return nil, fmt.Errorf("no card %q", titles[turn])
			}
			if err := models.SetPinned(work, logins[p.Name].ID, id, true); err != nil {
				return nil, fmt.Errorf("pin %q for %s: %w", titles[turn], p.Name, err)
			}
			made = true
		}
		if !made {
			break
		}
	}
	for _, e := range input.Since {
		actor := logins[e.By].ID
		switch {
		case e.Move != "":
			from := boards[cardBoard[e.Move]].ID
			if err := models.MoveCard(work, actor, cards[e.Move], from, boards[e.To].ID); err != nil {
				return nil, fmt.Errorf("move %q: %w", e.Move, err)
			}
			cardBoard[e.Move] = e.To
		case e.Remove != "":
			if err := models.RemoveMember(work, actor, boards[e.From].ID, logins[e.Remove].ID); err != nil {
				return nil, fmt.Errorf("remove %s: %w", e.Remove, err)
			}
		}
	}
	return logins, tx.Commit()
}
