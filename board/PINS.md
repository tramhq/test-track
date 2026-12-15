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
they pinned and can open, their own pin or unpin in another tab, their
removal from a board and their joining one through an invite link.
Renaming a card Leo hasn't pinned sends his page nothing.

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

To try it on one machine, start two processes on one file. With the demo
data, run each of these in its own terminal in this folder. Both use
`tram.sqlite3` here.

```sh
ADDR=127.0.0.1:3001 go tool tram dev
ADDR=127.0.0.1:3002 go tool tram dev
```

A browser sends the same cookies to both ports of one address, so one
sign-in covers both processes, as it would behind a balancer. For the
built program, build it as in [Run the compiled app](README.md#run-the-compiled-app),
which makes `./board` in a new folder. In that folder start it twice, each
in its own terminal, and add accounts with `env -i ./board account:add`.
Only `tram dev` lets the demo's development accounts sign in.

```sh
env -i ./board migrate
env -i ADDR=127.0.0.1:3001 ./board
env -i ADDR=127.0.0.1:3002 ./board
```

A fresh database has no boards, and Board has no page that makes one, so
the accounts you add see none. Start the built program on a copy of a
`tram.sqlite3` whose boards have a manager who can sign in to it, or use
the two `tram dev` commands above with the demo data.

The process that saves a change still signals its own pages at once. Every
other process with a **My pins** page connected reads the new rows every two
seconds and signals its own pages. A rename, a move, a pin, a removal, a
join through an invite link, a sign-out, a sign-in as someone else and a
password reset all cross within about two seconds. Both processes must run
this build.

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

The invite link came after the signals. A join through a link runs six
statements: the session, a read of the link, the count, the record of who
used the link, the membership and the signal. Making or replacing a link
runs two, the session and the save. A Join from someone already on the
board runs two, the session and the read, and saves nothing.
[statements_per_write_test.go](app/controllers/statements_per_write_test.go)
holds the count of each write.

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

### When two people see different things

Two people on the same Board can be answered by different processes. If
one process is still an older build, the same click can get two answers.
Board keeps no record of which process answered a request. A process
writes one line when it starts to listen and no line for a request it
answers, unless something fails. So take this while it is still
happening, in the folder the servers run in. Afterwards it cannot be had.

```sh
date -u
for pid in $(pgrep -x board); do
  printf '%s  %s  started %s\n' "$pid" "$(readlink "/proc/$pid/exe")" "$(ps -o lstart= -p "$pid")"
  sha256sum "/proc/$pid/exe"
  lsof -nP -a -p "$pid" -iTCP -sTCP:LISTEN | tail -n +2
done
sha256sum ./board
```

For each server process it prints three lines: the process id with the
file it runs and when it started, the SHA-256 of the program it is
running, and the address it listens on. The last line is the SHA-256 of
the file that is in the folder now. A process whose file is followed by
`(deleted)` was started before that file was replaced. Its SHA-256 then
differs from the last line, and it is still running the older build.

Keep the output with the time and with what each person says they saw.
It shows which builds were running and where each listened. It does not
show which process answered a given person. Behind a balancer that is in
the balancer's own log, if it keeps one.

This was tried on Linux with three processes of the built program, two
started before `./board` was built again and one after. It needs `lsof`.
It finds processes named `board` and so not the ones `tram dev` starts.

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

The request, as the manager asked for it:

> I manage Night market and three new people start on Monday. Today I
> have no way to let them in. Give me a link I can send them. Whoever
> opens it while signed in joins the board. It should stop working once
> the number of people I chose have joined. If it gets out, I need to be
> able to replace it.

Board has no sign-up screen. Whoever runs it adds each person's account
with `account:add`. Under `go tool tram dev` only development accounts can
sign in, so add them with `go run . account:add --dev`. A deployed server
takes accounts added without `--dev`. A manager then lets them into a
board with a link.

1. As a manager open **Boards**. Under the board, enter how many people
   can join, from 1 to 100, and choose **Create invite link**. The link
   appears in **Invite link**, above the form. Copy it and send it. The
   page's script shows the whole address. With JavaScript off the field
   shows only the path, `/join/` and the code. Put the server's address
   in front of it.
2. The person opens it. If they are signed out, Board asks them to sign
   in and then returns to the link. The return happens once, in the same
   browser, within an hour. Signing out forgets it. The page names the
   board. They choose **Join**, become an ordinary member and land on
   **Boards**. If their session ended while the page was open, **Join**
   sends them to sign in and then back to the link. A code typed in
   lower case, or in mixed case, works the same. Board puts it into
   capitals, and the address after sign-in holds it in capitals.
3. The manager's **Boards** page counts the people who joined, for
   example `1 of 3 joined`. It lists every member who is not a manager
   with **Remove access**, whether they came through a link or not.
   Nothing marks who came through a link. The page does not update by
   itself. Reload it to see new joins.
4. Once the number is reached the link lets nobody else in. Someone who
   is not on the board gets "This invite link doesn't work", with status
   404 and no board name. Someone already on the board gets "You're on
   Night market".
5. If the link gets out, choose **Replace link**. The number starts at
   the places still open on the current link, or at 1 when none is open.
   For a link for 3 that 2 people used, it starts at 1. The old address
   stops working at once and the count starts again. Any manager of the
   board can do this.

Opening the link alone changes nothing. Joining takes the button. A page
that joined on opening would join for anything that fetches the address,
such as a chat app making a preview.

A number outside 1 to 100, an empty one or one that is not a whole number
comes back on **Boards** with status 422 and a sentence at that board's
form. The field then starts at the places still open, as on a page just
loaded, and not at the refused number. The sentence gives the rule.

Two managers of one board can have **Boards** open at once. If one makes
or replaces the link, the other's **Create invite link** or **Replace
link** saves nothing. The same happens when the same form is sent again,
because the first send changed the link. That can be a press after the
first answer never arrived, or the same page sent from a second tab. The
**Boards** page comes back with status 409, the link as it is now and
this sentence at that board's form: "This board’s invite link had changed
by the time this was sent. This press saved nothing. The link shown here
is the one that works now, while it has places left." The field keeps the
number that was sent. Pressing the button again replaces the link shown
with that number.

A link lets each person in once. Board remembers who joined through which
link. A Join from someone already on the board uses no place. Someone who
joined through the link and was then removed is refused by it. They get
the same page as a stranger, and their place stays used. To let them back
in, replace the link and send them the new one. Someone removed who never
used the link can still join with it. That is how Leo comes back above.

Removing someone does not give a place back. The count says how many
people the link let in, not how many are still on the board. One
exception: a link made before `20261214190000` can count one person
twice, someone who joined through it before that upgrade, was removed and
joined through it again. See
[Upgrade to the invite link](#upgrade-to-the-invite-link).

The page for a link that does not work is one page, with status 404 and
no board's name, and its words are the same for everyone who sees it: a
stranger with a wrong code, someone whose link was replaced or is full,
and someone who joined through the link and was removed. It says the
link may be mistyped or replaced, that everyone it was meant for may have
joined, or that the visitor may have joined through it before, and to ask
the board's manager for a new link. It also says that someone on the
board now finds it on their **Boards** page. A replaced link is gone, so
Board cannot tell which board it was for or whether the visitor is on
it.

Each board has one link. There is no way to switch a link off.
**Replace link** always leaves a working link for at least one person.
The request did not ask for a way to switch one off.

### What holds the link

A join runs in one transaction. A read checks the link, then an UPDATE
adds one to the count only while fewer than the number have joined, then
two INSERTs record who used the link and add the membership. On SQLite,
Tram's transaction takes the writer before the read. Joins then run one at
a time, also across two server processes on one file. A person who sends
several Joins at once gets one membership and uses one place.

On PostgreSQL, Tram's transaction takes no lock first. The UPDATE's own
check holds the number there, and unique indexes refuse a second use or a
second membership for one person. Board's tests run on SQLite only. Two of
them call the write step of a join without the read before it, so each of
those two guards fails a test when it is taken out. A reviewer ran Board
on PostgreSQL with two server processes. The count held. One person
pressing **Join** many times at once joined once, and some of their
presses were shown an error page with status 500 instead of "You're on".

A join signals the joiner's open **My pins** tabs on every server process.
Pins they kept from an earlier membership then show again.

The code in a link is 26 capital letters and digits from `crypto/rand`,
about 130 bits. Board puts a code into capitals where it comes in: when a
link is opened, when **Join** is pressed and when sign-in returns to a
link. Wrong codes are neither slowed down nor logged. The code is stored
as it is made, in the `invitations` table, because the manager's page
shows the link on every load. A backup of the database therefore holds
working links. Keep backups as private as the links themselves.

While a signed-out visitor signs in, the code waits in the `board_join`
cookie for up to an hour. The cookie is HttpOnly, SameSite Lax and sent
only to the sign-in page. It is Secure except over plain HTTP on a
loopback address.

The cookie belongs to the browser, not to a person. A visitor who opens a
link and never signs in leaves it for whoever signs in next in that
browser within the hour. Another site can set it too, by sending a
signed-out browser to a link. Either way the person who signs in lands on
the link's page, which names the board, and nothing happens until they
press **Join**. Whoever holds a link can already see the board's name.

### Upgrade to the invite link

The link needs two migrations. `20261214090000` adds the `invitations`
table. `20261214190000` adds `invite_uses`, where Board remembers who
joined through which link. Stop the servers, back up `tram.sqlite3`, run
`./board migrate`, then start this build. Migrate first. This build on a
database without `invitations` answers 500 on **Boards** for everyone,
managers and members alike, and on a link opened by someone signed in.
Without `invite_uses`, opening a link and **Join** answer 500 to someone
signed in. A signed-out visitor is sent to sign in first and gets the 500
when sign-in returns them to the link.

The log does not say a migration is missing. It shows one line for each
such request, which names the route and HTTP 500 and names no table, for
example `controller error on "GET /boards": HTTP 500`. The line is Tram's
and leaves the cause out. If you see it after starting this build, stop
the servers, back up the file and run `./board migrate`, or `go tool tram
db:migrate` in development, then start them again. `go tool tram
db:status` in this folder, with `DATABASE_URL` set to a copy of the file,
lists the versions still pending.

A database with `20261214090000` and without `20261214190000` comes from
a build of this branch from before the second migration existed, or from
a migrate that stopped between the two. No build with the first alone
reached `main`. A database from `main` gets both migrations in one run
that finishes.

A link that people joined through before `20261214190000` keeps working
and keeps its count. Those people stay members, but the link does not
remember them. If you remove one of them, they can come back through that
link while it has places. Replace the link after removing someone who
joined before the upgrade.

An older build still serves a migrated database but refuses to run
`migrate` on it. A build from before the links answers a link and **Join**
with a bare "404 page not found", so during a mixed rollout a link works
only through the new processes. The build from before `invite_uses` counts
a join but does not remember who made it. It also has no check for an
out-of-date page. During a mixed rollout a manager's **Replace link** sent
through one of its processes replaces the link even after another manager
replaced it, with no 409. No command takes a migration back. To go back,
restore the backup you made before migrating.

Run `go test -count=1 -v ./app/...` for isolated tests including
stale forms, permission changes, shared pins and the signals each account
receives over a real WebSocket. They run two routers on one database file
for the signals that cross between server processes, and count the
statements a quiet process runs. They do not open a browser, so they do not
cover the page's own script.

The invite link's tests add an account that manages one board only, so
they can check what a manager may do to another board's link. They also
send many Joins through both server processes at once, build a database
as the build before `invite_uses` left it, and call the write step of a
join without its read. Each piece of the link that reviewers took out to
test the tests now fails a test, or is gone from the code because nothing
a person sees depended on it. Some things no test sees. The tests
run on SQLite only, so nothing PostgreSQL does differently is tested,
such as the error pages above. They do not open a browser. With the
Boards page's script removed the field shows a path instead of the whole
address, and what a browser does with the return cookie across sites is
not tested. A code made from the clock instead of `crypto/rand` looks the
same to a test. On SQLite the read before a join always decides, so no
test reaches the answer a join gives when the write step then finds the
link full or gone.

The card and pin queries in [visible_cards.go](app/models/visible_cards.go)
check the card's current board. Losing access hides a saved pin until access
returns. The database allows one pin per account and card. The form posts
`card_id`, `pinned` and a session token to `/pins`. Only the signed-in session
supplies the account ID.
