package migrate

import "github.com/tramhq/tram/db"

func init() {
	db.Migration("20261213231000", func(m *db.Migrator) error {
		// Board can run as several server processes on one database. They
		// share nothing else, and a Tram broadcast stays inside the process
		// that sent it. A row here tells the other processes that an
		// account's My pins may have changed. The existing tables cannot
		// say so, since an unpin, a removal and a sign-out only delete rows.
		// Each account keeps one row, so the table stays small.
		if err := m.CreateTable("pin_signals", func(t *db.Table) {
			t.String("account_id").Null(false)
			// Rises with each saved signal, in the order they commit.
			t.Integer("seq").Null(false)
			// The process that saved the signal has told its own tabs.
			t.String("server").Null(false)
		}); err != nil {
			return err
		}
		if err := m.AddUniqueIndex("pin_signals", "account_id"); err != nil {
			return err
		}
		return m.AddIndex("pin_signals", "seq")
	})
}
