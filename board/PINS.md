# Try personal pins

Start in a fresh copy of this app with Go 1.26 or newer and no local
`tram.sqlite3`. These commands use the app's pinned Tram version.

```sh
export GOWORK=off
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

If an exported copy reports `error obtaining VCS status` because a parent
directory has incomplete Git metadata, use `GOFLAGS=-buildvcs=false`
before the failing command, for example `GOFLAGS=-buildvcs=false go tool tram dev`.

1. Open [All cards](http://127.0.0.1:3000/cards) as `maya@example.test`.
   In a private window, sign in as `leo@example.test`. Both can open **Night
   market** and **Site visit** cards. Only Maya sees **Print studio**.
2. Pin **Print the posters** as Maya. Leo's [My pins](http://127.0.0.1:3000/pins)
   should still be empty. Pin the same card as Leo. As Maya, also pin
   **Map the side entrance**.
3. In Maya's window choose **Account**, then **Sign out**. Sign in again,
   open **My pins** and follow the poster link. **Unpin** it. Maya should
   still see her map, and Leo should still see his poster.

## Try a title change

With the poster pinned in both accounts after step 2, leave Leo's **My pins**
open. As Maya, open the poster in another window, edit **Card title** and
choose **Rename card**. Only managers of the card's current board can rename
it. Try two quick changes. Leo should see the latest title and still be able
to unpin it. Maya's map stays on her own list.

Open the same card in two manager tabs. Enter a draft title in one. Save
a different title in the other, then submit the draft. Compare the two
titles before choosing **Keep saved title** or **Save my title**. A manager
can also review a draft after a move if they still manage the new board.

Each visible **My pins** page checks `/pin-version` about every three seconds
and on return to the tab. Only a session-specific digest comes back. A
change triggers an ordinary read of `/pins`. Board checks the version again
before updating the list in place. Try focusing **Unpin** with Tab. After
a rename, pressing Enter should still unpin that card.

If a refresh fails, the last list stays visible with a retry message.
Changes can arrive after the final check. The next check catches them.
With JavaScript disabled, reload **My pins** manually. Existing databases
need no new migration. A server rolled back to the previous app returns
404 for the new address. The tab then reloads the older, manual list.

## Check a move or membership change

In a fresh demo Maya manages all three boards. Only managers of **both**
boards can move a card. As Maya open **Print the posters**, choose **Print
studio** and click **Move card**. Leo’s refreshed list should lose the
poster, and the old link should stop working. Move it back to **Night
market** and refresh as Leo. The pin should return.

As Maya open **Boards**. Under **Night market**, use **Remove access**
for Leo. Refresh as Leo to check his other board is still available.
There is no invitation screen, so do this last. The second migration
leaves earlier memberships intact and grants no manager roles. Keep an
older demo for its saved data and use a fresh copy to try management.

Run `go test -count=1 -v ./app/controllers` for isolated tests including
stale forms, permission changes and shared pins.

The card and pin queries in [visible_cards.go](app/models/visible_cards.go)
check the card's current board. Losing access hides a saved pin until access
returns. The database allows one pin per account and card. The form posts
`card_id`, `pinned` and a session token to `/pins`. Only the signed-in session
supplies the account ID.
