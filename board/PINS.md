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

Each visible **My pins** page opens a WebSocket to `/pin-version` and waits
for a signal. The server sends one when the page connects and one whenever
that account's list may have changed. That covers a rename or move of a card
they pinned and can open, their own pin or unpin in another tab and their
removal from a board. Renaming a card Leo hasn't pinned sends his page nothing.

A signal is a fixed message with no data. The page answers it by reading
`/pin-version` as before. Only a session-specific digest comes back. A change triggers an
ordinary read of `/pins`. Board checks the version again before updating the
list in place. Titles, forms and tokens never travel over the socket. Try
focusing **Unpin** with Tab. After a rename, pressing Enter should still
unpin that card.

If a refresh fails, the last list stays visible with a retry message.
With JavaScript disabled, reload **My pins** manually. A database from
before the signals needs [one migration](#upgrade-an-existing-database).

## Lose the connection and come back

Leave Leo's **My pins** open. In his browser's developer tools, set the
network to offline. The retry message appears within a few seconds. Rename
the poster as Maya, then set Leo's network back to online. His list should
show the new title within a few seconds, and the message should clear.

The page reconnects on its own. Its wait starts at a quarter of a second
and doubles after each attempt that fails or drops early, up to eight
seconds. A random part of up to as much again is added to each wait. So the
first wait is a quarter to half a second and the longest is 8 to 16 seconds.

The random part keeps tabs from all reconnecting at the same moment when a
server has been away longer than the first waits. When the server is back
at once, every tab still returns within about a quarter of a second of the
others. The random part does not spread the version check each tab makes
when its socket closes, or the checks every three seconds while it has no
socket. When a server stops, every tab it served makes that first check at
the same moment.

The page also reconnects when the browser reports that the network is back
and when you return to a hidden tab. A hidden tab hangs up and sends
nothing. Each new connection starts with a signal, so the page checks for
anything it missed.

While the socket is open the page also checks once a minute. That covers
three cases the signal can miss.

* A network can drop a connection without telling the browser. The page
  replaces a socket that stayed silent about a change or through a failed
  check. The first missed change can take over a minute to appear.
* A change written straight to the database saves no signal. Neither does
  a server still running the build from before the signals. Pages catch up
  within about a minute.
* A session ends after eight hours. The page then reloads to the sign-in
  page.

Without an open socket the page checks every three seconds, as the previous
app always did. This happens while it reconnects, behind a proxy that blocks
WebSockets and after a rollback. A server rolled back to the previous app
answers the WebSocket request with a plain version, so the handshake fails
and the timed check carries on. A page opened before the upgrade keeps its
own three-second check against the new server. A server rolled back further
returns 404 for the check address. The tab then reloads the older, manual
list.

Behind a reverse proxy, pass WebSocket upgrades through and keep the
browser's `Host` header, including its port. Tram refuses a stream whose
`Origin` doesn't match the host with 403. It expects HTTPS except on a local
loopback address.

Signing out, signing in again in the same browser or resetting the password
closes that session's sockets. An open **My pins** tab then shows the sign-in
page or the new session's list. Try signing out in a second tab.

## Run more than one server

Board can run as several server processes on one database, behind a
balancer that sends each request to any of them. A page's WebSocket then
stays with one process while a teammate's change is saved by another. Tram
delivers a signal only inside the process that sent it. So Board also saves
each signal in the `pin_signals` table, one row per account, numbered in the
order they were saved.

The process that saves a change still signals its own pages at once. Every
other process with a **My pins** page connected reads the new rows every two
seconds and signals its own pages. A rename, a move, a pin, a removal, a
sign-out, a sign-in as someone else and a password reset all cross within
about two seconds. Both processes must run this build.

While a process has at least one **My pins** page connected, it runs one
small indexed read every two seconds, however many pages there are. One of
its open streams does the reading for all of them, because Tram only lets a
request send a signal. A process with no page connected reads nothing. Each
page also keeps its own check once a minute. After about a minute of reads
that find nothing new, the reading stream also checks whether the newest
number is below the highest one it has read.

Saving a change costs more statements than before. A pin, an unpin, a
rename, a move, a removal, a password reset and a sign-in in a browser that
was signed out each run one more. A sign-out and a sign-in that replaces
another session each run two more, one to find whose session it was and one
to save the signal.

The numbering relies on SQLite letting one writer in at a time. On
PostgreSQL two signals saved at the same moment could share a number, and
a process could skip one. Check that before running several processes
there.

Keep the rows in `pin_signals`. Deleting the newest row hands its number
out again, and a restored backup can number its signals again from below.
A running process remembers the highest number it has read and asks only
for higher ones. Unless the process notices and starts over, as below, it never relays a
signal saved at or below that number. So restart every server process after
deleting rows, as after restoring a backup.

A process left running notices in one case only. After about a minute with
nothing to relay, its reading stream looks at the newest number. If that is
still below the one it remembers, it logs a line and starts again from the
lowest number. If new signals have reached the old number by then, it
notices nothing and logs nothing. Its pages catch up on what it did not
relay only through their own check once a minute.

## Upgrade an existing database

The signals need one new table. Stop the servers, back up `tram.sqlite3`
and run `go tool tram db:migrate`, or `./board migrate` for a deployed
binary. The migration adds `pin_signals` and changes no saved row.
`go tool tram db:status` then lists `20261213231000` as applied.

The build from before the signals still serves a migrated database, so a
rollback works. Its `migrate` command refuses to run there, because the
database has a migration that build lacks, and exits with status 1. A
deploy step that always runs `./board migrate` therefore fails on rollback.
Skip that step when rolling back.

A server started on a database without the table still saves every change.
It refuses the WebSocket and logs an error for each attempt, so the pages
keep checking every three seconds, as they did before the signals.

## Check a move or membership change

In a fresh demo Maya manages all three boards. Only managers of **both**
boards can move a card. As Maya open **Print the posters**, choose **Print
studio** and click **Move card**. Leo’s refreshed list should lose the
poster, and the old link should stop working. Move it back to **Night
market** and refresh as Leo. The pin should return.

As Maya open **Boards**. Under **Night market**, use **Remove access**
for Leo. Refresh as Leo to check his other board is still available.
To let him back in, use an invite link as below. The second migration
leaves earlier memberships intact and grants no manager roles. Keep an
older demo for its saved data and use a fresh copy to try management.

## Invite people with a link

Board has no sign-up screen. Whoever runs it adds each person's account
with `account:add`. A manager then lets them into a board with a link.

1. As a manager open **Boards**. Under the board, enter how many people
   can join and choose **Create invite link**. Copy the address in
   **Invite link** and send it.
2. The person opens it. If they are signed out, Board asks them to sign
   in and then returns to the link. The page names the board. They choose
   **Join**, become an ordinary member and land on **Boards**. Opening
   the link alone changes nothing.
3. The manager's **Boards** page counts the joins, for example `1 of 3
   joined`, and lists each newcomer with **Remove access**. Once the
   number is reached the link shows "This invite link doesn't work" and
   lets nobody else in.
4. If the link gets out, choose **Replace link** with a new number. The
   old address stops working at once and the count starts again. Any
   manager of the board can do this.

A member who opens the link again, or an existing member, uses no place.
Each board has one link. The count is checked inside the same write as
the new membership, which holds with two server processes on one SQLite
file. A removed member who still has a working link can use it to come
back, so replace the link after removing someone.

The link is stored in the `invitations` table, added by migration
`20261214090000`. Stop the servers, back up `tram.sqlite3` and run
`./board migrate` before starting this build. A build from before the
links still serves a migrated database but refuses to run `migrate` on it.

Run `go test -count=1 -v ./app/controllers` for isolated tests including
stale forms, permission changes, shared pins and the signals each account
receives over a real WebSocket. They run two routers on one database file
for the signals that cross between server processes, and count the
statements a quiet process runs. They do not open a browser, so they do not
cover the page's own script.

The card and pin queries in [visible_cards.go](app/models/visible_cards.go)
check the card's current board. Losing access hides a saved pin until access
returns. The database allows one pin per account and card. The form posts
`card_id`, `pinned` and a session token to `/pins`. Only the signed-in session
supplies the account ID.
