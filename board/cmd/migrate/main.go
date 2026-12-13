package main

import (
	"context"
	"log"

	_ "example.com/board/db/migrate"
	"github.com/tramhq/tram/db"
)

func main() {
	if err := db.Migrate(context.Background(), "db/schema.json"); err != nil {
		log.Fatal(err)
	}
}
