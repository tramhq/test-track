// Command demo adds two local-only sign-ins and sample cards to a fresh database.
package main

import (
	"context"
	"crypto/rand"
	"fmt"
	"log"
	"os"

	"example.com/board/internal/demo"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
	"github.com/tramhq/tram/db"
)

func main() {
	if err := seed(context.Background()); err != nil {
		log.Fatal(err)
	}
}

func seed(ctx context.Context) error {
	if os.Getenv("DATABASE_URL") != "" {
		return fmt.Errorf("use a fresh local tram.sqlite3 with DATABASE_URL unset")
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
		return fmt.Errorf("boards already exist, use a fresh copy for the demo")
	}

	work := app.NewTx(ctx, tx, nil)
	firstPassword, secondPassword := rand.Text(), rand.Text()
	first, err := auth.Create(work, "maya@example.test", firstPassword, true)
	if err != nil {
		return err
	}
	second, err := auth.Create(work, "leo@example.test", secondPassword, true)
	if err != nil {
		return err
	}
	if _, err := demo.Populate(work, first, second); err != nil {
		return err
	}
	if err := tx.Commit(); err != nil {
		return err
	}
	fmt.Printf("Development sign-ins (save these passwords locally)\n%s  %s\n%s  %s\n", first.Email, firstPassword, second.Email, secondPassword)
	return nil
}
