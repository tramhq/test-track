package migrate

import "github.com/tramhq/tram/db"

func init() {
	db.Migration("20261213171600", func(m *db.Migrator) error {
		if err := m.CreateTable("boards", func(t *db.Table) {
			t.NoIDReuse()
			t.String("name").Null(false)
		}); err != nil {
			return err
		}
		if err := m.CreateTable("cards", func(t *db.Table) {
			t.NoIDReuse()
			t.References("board").Null(false).ForeignKey(true)
			t.String("title").Null(false)
			t.Text("body").Null(false)
		}); err != nil {
			return err
		}
		if err := m.AddIndex("cards", "board_id"); err != nil {
			return err
		}
		// Tram auth supplies opaque string account IDs, independent of email.
		if err := m.CreateTable("memberships", func(t *db.Table) {
			t.String("account_id").Null(false)
			t.References("board").Null(false).ForeignKey(true)
		}); err != nil {
			return err
		}
		if err := m.AddUniqueIndex("memberships", "account_id", "board_id"); err != nil {
			return err
		}
		if err := m.CreateTable("pins", func(t *db.Table) {
			t.String("account_id").Null(false)
			t.References("card").Null(false).ForeignKey(true)
		}); err != nil {
			return err
		}
		return m.AddUniqueIndex("pins", "account_id", "card_id")
	})
}
