package main

import (
	"context"
	"log"

	_ "example.com/board/db/migrate"
	"example.com/board/db/setup"
	"github.com/tramhq/tram/db"
)

func main() {
	if err := db.Migrate(context.Background(), "db/schema.json", setup.Systems...); err != nil {
		log.Fatal(err)
	}
}
