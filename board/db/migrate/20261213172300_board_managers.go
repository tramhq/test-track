package migrate

import "github.com/tramhq/tram/db"

func init() {
	db.Migration("20261213172300", func(m *db.Migrator) error {
		// Existing members keep their access and get no new privileges.
		if err := m.AddBoolean("memberships", "manager"); err != nil {
			return err
		}
		if err := m.AddString("memberships", "display_name"); err != nil {
			return err
		}
		return m.AddIndex("memberships", "board_id")
	})
}
