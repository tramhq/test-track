package migrate

import "github.com/tramhq/tram/db"

func init() {
	db.Migration("20261214090000", func(m *db.Migrator) error {
		// A manager's invite link. Each board has at most one live link.
		// Replacing it gives the row a new token, so the old link stops
		// working, and starts counting joins again.
		if err := m.CreateTable("invitations", func(t *db.Table) {
			t.References("board").Null(false).ForeignKey(true)
			// The secret part of the link.
			t.String("token").Null(false)
			// How many people may join with this token, and how many have.
			t.Integer("max_joins").Null(false)
			t.Integer("joins").Null(false)
			// The manager who made or last replaced the link.
			t.String("created_by").Null(false)
		}); err != nil {
			return err
		}
		if err := m.AddUniqueIndex("invitations", "board_id"); err != nil {
			return err
		}
		return m.AddUniqueIndex("invitations", "token")
	})
}
