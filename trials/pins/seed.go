// Build as a separate program from board/. Run beside a newly migrated
// SQLite database. Keep the randomly generated local sign-ins off disk.
package main

import (
	"context"
	"crypto/rand"
	"encoding/json"
	"errors"
	"fmt"
	"log"
	"maps"
	"os"
	"slices"
	"strings"

	"example.com/board/app/models"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/db"
)

type fixture struct {
	Boards map[string][]string
	Cards  map[string]string
}

type login struct {
	Email, Password string
}

func main() {
	var input fixture
	if err := json.NewDecoder(os.Stdin).Decode(&input); err != nil {
		log.Fatal(err)
	}
	if err := seed(context.Background(), input); err != nil {
		log.Fatal(err)
	}
}

func seed(ctx context.Context, input fixture) error {
	if os.Getenv("DATABASE_URL") != "" || len(input.Boards) == 0 || len(input.Cards) == 0 {
		return errors.New("use a fresh local database and the complete scenario")
	}
	database, err := db.Open(ctx, "")
	if err != nil {
		return err
	}
	defer database.Close()
	tx, err := database.BeginTx(ctx, nil)
	if err != nil {
		return err
	}
	defer tx.Rollback()
	var populated bool
	if err := tx.QueryRowContext(ctx, "SELECT EXISTS(SELECT 1 FROM boards)").Scan(&populated); err != nil {
		return err
	}
	if populated {
		return errors.New("refusing to seed over existing boards")
	}

	work := app.NewTx(ctx, tx, nil)
	accounts := make(map[string]auth.Account)
	users := make(map[string]login)
	boards := make(map[string]models.Board)
	for _, name := range slices.Sorted(maps.Keys(input.Boards)) {
		board, err := models.Boards().Create(work, models.BoardParams{Name: name})
		if err != nil {
			return err
		}
		boards[name] = board
		for _, member := range input.Boards[name] {
			account, ok := accounts[member]
			if !ok {
				password := rand.Text()
				account, err = auth.Create(work, strings.ToLower(member)+"@example.test", password, false)
				if err != nil {
					return err
				}
				users[member] = login{account.Email, password}
				accounts[member] = account
			}
			_, err := board.Memberships().Create(work, models.MembershipParams{
				AccountID: account.ID, DisplayName: member, Manager: member == "Lee",
			})
			if err != nil {
				return err
			}
		}
	}
	for _, title := range slices.Sorted(maps.Keys(input.Cards)) {
		board, ok := boards[input.Cards[title]]
		if !ok {
			return fmt.Errorf("unknown board for %q", title)
		}
		if _, err := board.Cards().Create(work, models.CardParams{Title: title, Body: "Notes for " + title}); err != nil {
			return err
		}
	}
	if err := tx.Commit(); err != nil {
		return err
	}
	return json.NewEncoder(os.Stdout).Encode(users)
}
