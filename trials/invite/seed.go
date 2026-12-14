// Build as a separate program against a copy of Board, as judge.py does.
// Run beside a newly migrated SQLite database with the fixture on stdin.
// It adds one board, its manager, members, people who have an account and
// no membership, and cards. If the fixture names a second board it adds
// that too, with one person who manages it and is not on the first. The
// random sign-ins go to stdout and never to disk. Modelled on
// ../pins/seed.go. It uses only what Board had when it was handed over,
// so it builds against every copy.
package main

import (
	"context"
	"crypto/rand"
	"encoding/json"
	"errors"
	"log"
	"os"
	"strings"

	"example.com/board/app/models"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/db"
)

type fixture struct {
	Board   string   // the board's name
	Manager string   // one person who manages it
	Members []string // people on the board who do not manage it
	People  []string // people with an account and no membership
	Cards   []string // titles of cards on the board

	OtherBoard   string // a second board, if named
	OtherManager string // the one person on it, who manages it
}

type login struct {
	Email, Password, ID string
}

type seeded struct {
	Board  int64            // the board's id
	Logins map[string]login // by the name the fixture gave
}

func main() {
	var input fixture
	if err := json.NewDecoder(os.Stdin).Decode(&input); err != nil {
		log.Fatal(err)
	}
	output, err := seed(context.Background(), input)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(output); err != nil {
		log.Fatal(err)
	}
}

func seed(ctx context.Context, input fixture) (seeded, error) {
	output := seeded{Logins: make(map[string]login)}
	if os.Getenv("DATABASE_URL") != "" || input.Board == "" || input.Manager == "" {
		return output, errors.New("use a fresh local database and name a board and its manager")
	}
	database, err := db.Open(ctx, "")
	if err != nil {
		return output, err
	}
	defer database.Close()
	tx, err := database.BeginTx(ctx, nil)
	if err != nil {
		return output, err
	}
	defer tx.Rollback()
	var populated bool
	if err := tx.QueryRowContext(ctx, "SELECT EXISTS(SELECT 1 FROM boards)").Scan(&populated); err != nil {
		return output, err
	}
	if populated {
		return output, errors.New("refusing to seed over existing boards")
	}

	work := app.NewTx(ctx, tx, nil)
	board, err := models.Boards().Create(work, models.BoardParams{Name: input.Board})
	if err != nil {
		return output, err
	}
	output.Board = board.ID
	account := func(name string) (auth.Account, error) {
		if _, taken := output.Logins[name]; taken {
			return auth.Account{}, errors.New("the fixture names " + name + " twice")
		}
		password := rand.Text()
		email := strings.ToLower(strings.ReplaceAll(name, " ", "-")) + "@example.test"
		created, err := auth.Create(work, email, password, false)
		if err != nil {
			return auth.Account{}, err
		}
		output.Logins[name] = login{created.Email, password, created.ID}
		return created, nil
	}
	for position, name := range append([]string{input.Manager}, input.Members...) {
		created, err := account(name)
		if err != nil {
			return output, err
		}
		_, err = board.Memberships().Create(work, models.MembershipParams{
			AccountID: created.ID, DisplayName: name, Manager: position == 0,
		})
		if err != nil {
			return output, err
		}
	}
	for _, name := range input.People {
		if _, err := account(name); err != nil {
			return output, err
		}
	}
	for _, title := range input.Cards {
		if _, err := board.Cards().Create(work, models.CardParams{Title: title, Body: "Notes for " + title}); err != nil {
			return output, err
		}
	}
	if input.OtherBoard != "" {
		other, err := models.Boards().Create(work, models.BoardParams{Name: input.OtherBoard})
		if err != nil {
			return output, err
		}
		created, err := account(input.OtherManager)
		if err != nil {
			return output, err
		}
		_, err = other.Memberships().Create(work, models.MembershipParams{
			AccountID: created.ID, DisplayName: input.OtherManager, Manager: true,
		})
		if err != nil {
			return output, err
		}
	}
	return output, tx.Commit()
}
