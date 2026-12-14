package migrate

import "github.com/tramhq/tram/db"

func init() {
	db.Migration("20261214190000", func(m *db.Migrator) error {
		// Who has joined through which invite link. A link lets each person
		// in once, so someone a manager removed cannot come back through
		// the link that let them in. A row names the link by its token.
		// Replacing a link changes the token, so the old link's rows stop
		// matching without being deleted. Joins counted before this table
		// existed have no row here.
		if err := m.CreateTable("invite_uses", func(t *db.Table) {
			t.String("token").Null(false)
			t.String("account_id").Null(false)
		}); err != nil {
			return err
		}
		// One use of a link per person, whatever the application does.
		return m.AddUniqueIndex("invite_uses", "token", "account_id")
	})
}
