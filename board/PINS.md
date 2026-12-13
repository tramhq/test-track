# Try personal pins

Start in a fresh copy of this app with Go 1.26 or newer and no local
`tram.sqlite3`. These commands use the app's pinned Tram version.

```sh
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
go tool tram generate --check
go tool tram test
go tool tram db:migrate
go run ./cmd/demo
go tool tram dev
```

The demo prints a new password for each invented development account.
Keep those passwords for repeat visits. The seed command refuses to add
another set of boards. To start over, use another clean copy. To resume
with the same data, run only `go tool tram dev`.

1. Open [All cards](http://127.0.0.1:3000/cards) as `maya@example.test`.
   In a private window, sign in as `leo@example.test`. Both can open **Night
   market** and **Site visit** cards. Only Maya sees **Print studio**.
2. Pin **Print the posters** as Maya. Leo's [My pins](http://127.0.0.1:3000/pins)
   should still be empty. Pin the same card as Leo. As Maya, also pin
   **Map the side entrance**.
3. In Maya's window choose **Account**, then **Sign out**. Sign in again,
   open **My pins** and follow the poster link. **Unpin** it. Maya should
   still see her map, and Leo should still see his poster.

## Check a move or membership change

Run `go test -count=1 -run TestPinVisibilityFollowsMovesAndMembership -v ./app/controllers`.
The test moves the poster to Maya's private board, revokes Leo's market
membership and restores access. It checks the list, direct card links and
stale submissions in the same browsers. Tests use isolated databases.
Board administration is outside the web UI.

The card and pin queries in [visible_cards.go](app/models/visible_cards.go)
check the card's current board. Losing access hides a saved pin until access
returns. The database allows one pin per account and card. The form posts
`card_id`, `pinned` and a session token to `/pins`. Only the signed-in session
supplies the account ID.
