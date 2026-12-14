# For Tram

What our findings ask of Tram and what came of each request. Test Track
owns the evidence. The Tram team decides what belongs upstream. Sending
anything to Tram is contact with another team and needs
[Drew's yes](../AGENTS.md#who-decides-what).

A row moves through **drafted** in a finding, **ready** with the smallest
example in Tram's adoption blocker form, **sent** with a link, **answered**
with their decision and **verified** once Board passes on a newer pin
without the workaround. A row can also be **dropped** with the reason.

## Requests

| # | What we would tell Tram | Kind | Evidence | Status |
| --- | --- | --- | --- | --- |
| U1 | Show Back after a teammate revokes access while the reader stays signed in. Chromium restored the old page without a request despite `no-store`. | Guide example | [Finding 001](001-personal-pins.md) | Drafted 13 December 2026. No record that it was sent. |
| U2 | Show a private list beside the public stream example. Two signed-in readers, one membership changes while the update waits, the notice carries no content and each reader reads again under their current login. | Guide example | [Finding 002](002-delayed-titles.md) | Drafted 13 December 2026. No record that it was sent. **Seen 14 December 2026** at Tram `f43e7fb85be7`, read and not run. Tram's blog now keeps a private list current, by its decision D157. It is one reader in tabs of one browser, told by the browser's BroadcastChannel and not by a stream. It is not the example asked for: no second reader and no change of membership. |
| U3 | `<tram-stream>` never backs off when a socket opens and then drops. Its delay resets on the snapshot every new connection receives. 37 sockets and 37 snapshots in 20 s, against 7 attempts when the socket is refused. The file is unchanged at Tram `8851fe55dd89`. | Fault with a reproduction | [Observations](../trials/quiet/observations.md#trams-own-element-reconnects-about-twice-a-second), [`flap.py`](../trials/quiet/flap.py) | Drafted 13 December 2026. Never sent. **Answered 14 December 2026.** Tram merged `fe6b9636b810` a few hours after the finding was pushed, and its decision D144 names this record. In disposable copies of Board at Tram `7ecde694adb9` the same command opened 6 or 7 sockets in 20 s where the pin opens 37. Two agents ran it apart. **Verified 14 December 2026.** Board's pin moved to that Tram and [the same command on Board](../trials/quiet/observations.md#board-on-the-new-pin) opened 7 sockets in 20 s, twice. |
| U4 | On SQLite a transaction that reads before it writes fails at once with `database is locked (5) (SQLITE_BUSY)` when another process is writing. The five-second wait Tram sets never applies. 155 to 199 of 400 saves failed in three runs on two connections opened by `db.Open`. None failed when the transaction took the write lock as it began. Tram's sign-in and reset write first and Board's saves are single statements, so neither is hit. An app that reads, decides and writes is. | Fault with a reproduction | [Observations](../trials/quiet/observations.md#a-transaction-that-reads-first-fails-at-once), [`crossed_test.go`](../trials/quiet/crossed_test.go) | Drafted 14 December 2026. Never sent. **Answered 14 December 2026.** Tram merged `4cae230c7b33`, which takes the write lock as a transaction begins, and its decision D145 names this record. In disposable copies of Board at Tram `7ecde694adb9` none of 400 saves failed, in runs by two agents apart. Tram's log states the price: a transaction that only reads now waits for writers too. **Verified 14 December 2026.** On Board's new pin no save failed in 20 arranged pairs through Tram's connections. Through connections opened the earlier way, one failed in each of the 20. [What the change costs](../trials/quiet/observations.md#public-tram-a-few-hours-later) is measured and is an open question in the handoff. |
| U5 | Let code outside a request broadcast. Both maintainers needed a background reader to tell this process's streams. One borrowed the request of an open stream from another goroutine. The other made one open stream do the reading for its whole process. Both rest on reading `app/stream.go`, not on a promise. | API | [Finding 003](003-quiet-list.md) | Drafted 13 December 2026. Not sent. Unchanged at Tram `f43e7fb85be7`, read 14 December 2026: `Broadcast` is still a method on a request's context. |
| U6 | Let a stream send a message with no content, and let a page act on it. `StreamUpdates` refuses an empty snapshot and an update with no target, so both maintainers sent a dummy. `<tram-stream>` gives a page no way to hear a message or a closed connection, so both wrote their own socket code. Tram already bundles a Turbo that understands `refresh`. | API | [Finding 003](003-quiet-list.md) | Drafted 13 December 2026. Not sent. **Seen 14 December 2026** at Tram `f43e7fb85be7`, read and not run. `StreamUpdates` still refuses an empty snapshot and an update with no target. For its own blog's private list Tram tried the bundled Turbo's refresh and decided in D157: "Stay with a normal read and explicit replacement of the results." That page uses script of its own, a BroadcastChannel between tabs and an ordinary fetch, with no stream. Board's page wrote its own socket code. |
| U7 | End a person's streams when their login ends. A stream is authorized once. Both maintainers found three places that end a session, signalled at each and looked the session up again inside the snapshot. Ending a stream that way logs a controller error. `auth.ResetPassword` does not say whose password changed, so both read it out of the mail callback. | API | [Finding 003](003-quiet-list.md) | Drafted 13 December 2026. Not sent. It concerns what a signed-out browser can still receive. Drew may prefer Tram's private channel. |
| U8 | Carry a broadcast to the app's other processes. This is the evidence decision D66 asked for. On two processes an edit never arrived within 12 s and a signed-out list stayed on screen. Both maintainers then built the same relay: a table, a read every two seconds while a stream is open, a mark for the process that wrote each row. About 240 app lines and a migration each, with a known gap on PostgreSQL. | API | [Finding 003](003-quiet-list.md) | Drafted 13 December 2026. Not sent. **Answered in part 14 December 2026, for public pages only.** Read and not run. At Tram `f43e7fb85be7`, decision D153 adds `app.WatchPublic` and `app.PollPublic`: a server where the app installs `PollPublic` checks, about once a second, the cache revision and the first upload behind each open `WatchPublic` stream. No process sends a signal to another. Readers poll a revision in the shared database, and Tram's guide says a second server "does not receive the first server’s broadcast". Of `StreamUpdates`, which Board's private list uses, and `StreamPublic` the same guide says: "Neither follows writes on another server." Decision D157 links finding 003 and keeps a private list current only between tabs of one browser: "An app that needs those other writers has a different problem." Board is that app. Its relay stays, and the request stays open for a page that belongs to one account. Nobody sent it. |
| U9 | Give a test a way to count the SQL a request runs. Three counters were written in one trial, by the Lead and by each maintainer. One repeats two settings from inside `db.Open` and must be kept in step by hand. Fizzy's tests use an assertion from Rails. | Test support | [Observations](../trials/quiet/observations.md#three-statement-counters-in-one-trial) | Drafted 14 December 2026. Not sent. The drift it describes happened the same day. Tram added a setting inside `db.Open`, Board's counter went on opening SQLite the old way and nothing failed. The pin move added the setting by hand. **Answered in part 14 December 2026**, read and not run. Tram merged `d7e3cb16f4c7` after Board's pin. Its decision D149 gives a controller test `apptest.NewWithSQLCounts` and the number of SQL calls one request made. Its log does not name this record. It counts while a handler runs. Board's counter also counts a background reader over a quiet minute on two server processes, which that does not cover. Not verified until Board's pin moves and its own counter is tried without. **Extended** at Tram `f43e7fb85be7`, read 14 December 2026: decision D151 adds `CountSQLCalls`, which counts during a function and so can include work after the response. It counts on one test's pool in one process. |
| U10 | Do not report a request its visitor abandoned as a server error. When a browser leaves while a request is in flight, the request's context is cancelled, the query returns `context canceled`, the controller returns it and Tram logs `controller error on "GET /pin-version": HTTP 500`, or `after response started` for a stream. The line hides the error on purpose, so an operator cannot tell a visitor who closed a tab from a database that failed. Two sightings of an abandoned request: a reviewer 10 and 11 times in 720 ordinary closes, and the Lead once in about ten browser runs, which took a copy that logs the error and ten runs to explain. A maintainer saw the stream's line from another cause, each time a stream closed for a session the server had ended. A blind reviewer then showed it with Tram alone and no Board code, at the pin and at the old pin. A visitor who leaves after 100 ms logs `controller error on "GET /slow": HTTP 500`. A missing table with the visitor still there logs `controller error on "GET /broken": HTTP 500`. Nothing in the line tells one from the other. Board swallows the error on `/pin-version` only. It still logs the line for `GET /pins` and `GET /cards`, 102 and 119 times in 400 requests cut short. An app can only avoid it by checking for cancellation in each controller. | Operating | [Quiet observations](../trials/quiet/observations.md#board-on-the-new-pin), [the code review](../trials/quiet/reviews/README.md#the-app-code), [a test that uses only Tram](../trials/quiet/reviews/pr3/u10_test.go) with what it printed [at the pin](../trials/quiet/reviews/pr3/out/u10.txt) and [at the old pin](../trials/quiet/reviews/pr3/out/u10-oldpin.txt), [Board's other reads cut short](../trials/quiet/reviews/pr3/out/zz-own.txt) | Drafted 14 December 2026. Not sent. **Answered 14 December 2026**, read and not run. Nobody sent it. Tram merged `51b2e6a145e7` after Board's pin. Its decision D164 begins "Confirmed for the router" and links the test that uses only Tram by commit, at `8a0a057`, a merge on this repository's `main`. Read in `app/http.go` and `app/stream.go` at Tram `eac4f7b90da0`: a request whose context was cancelled, whose action returns only that cancellation and which has written nothing, now logs `request canceled on "GET /pin-version": HTTP 500` and is still answered 500. If it had begun its response, the line ends ` after response started`. A failed query with the visitor still there keeps `controller error on "GET /pin-version": HTTP 500`. After a cancellation, any other error that Tram answers with 500 logs that line with ` (request canceled)` at its end. An error Tram answers with another status, such as a missing row, was never logged and is not now. A stream logs `stream canceled on`, its route and ` after response started` when its browser closed the socket in an ordinary way while that reader's own snapshot ran, and the snapshot failed with the cancellation alone. A socket that broke another way, or a refresh shared between readers, does not get that line. Tram tells operators to review any alert that matches the old text. Not verified until Board's pin moves, `ended` in `board/app/controllers/personal_pins.go` is taken out and the closes are run again. |

The inheriting Lead could not read Tram's issue tracker. Reading it
needed credentials that could also write to Tram, and the Lead declined
them. Check the tracker by hand for a duplicate before sending any row.

Tram's team reads this record. Its decision D157, at `f43e7fb85be7`,
links finding 003 by commit. [What that revision holds](upstream-tram-f43e7fb.txt)
was read for the Lead by an agent on 14 December 2026 and nothing of it
was run. A second agent then [checked the rows' sentences](upstream-tram-f43e7fb-check.txt)
against Tram's source and corrected seven, and the Lead checked its
corrections there too.

It read it again. Decision D164, at `eac4f7b90da0`, links U10's test
by commit and changes the server log as the row asked. [What that
revision holds](upstream-tram-eac4f7b.txt) was read for the Lead by an
agent on 14 December 2026, from [this brief](upstream-tram-eac4f7b-brief.txt),
and nothing of it was run on Board. Three rows changed: U10, I3 and
I4. The agent found the other rows unchanged. A second agent then
[checked the new sentences](upstream-tram-eac4f7b-check.txt) against
Tram's source and corrected eight. It found no misquotation.

U3 and U4 were faults with a reproduction. Tram changed both within
hours, working from this public record. Nobody sent them and nobody
from Test Track spoke to the Tram team. Both are verified on Board's
own pin, so the ledger has its first two rows that ran the whole
course. U5 is the smallest change that
would have let an application finish without reaching inside Tram. U8
is the largest and makes U5 less urgent if Tram builds it. Send them in
that order, or let the Tram team choose.

## Friction with no request yet

Each cost a builder or maintainer time. None has justified a change.
Promote one when a second independent case appears.

| # | First confusing step | Workaround | Source |
| --- | --- | --- | --- |
| F1 | `Form: true` on a route named `pins` failed with `pins has a table, remove Form or choose a different form name`. | Name the form `personal_pins` and keep the URL with `Segment: "pins"`. | [Pins observations](../trials/pins/observations.md#cost-and-inheritance) |
| F2 | `go doc` on the pinned dependency wanted more module metadata in an exported copy. | `go list -m -f '{{.Dir}}' github.com/tramhq/tram` located the source. | [Titles observations](../trials/titles/observations.md#what-changed-hands) |
| F3 | Upgrading to `46ec0ae78252` renamed a generated reader that a hand-written query used. The build failed with `undefined: scanBoard`. The same rename stopped the build again when Board's pin moved on 14 December 2026, at `undefined: pin_signalColumns` and `undefined: scanPinSignal`. A maintainer had written a new query on the old pin with the old names. One rename met twice is not a second case. | Scan the two needed columns beside the query the first time. Use the new pair of names the second. Tram's upgrade guide explains the rename and now names the new pair as the thing to call. The old names were in no guide. We asked for no alias. | [Titles observations](../trials/titles/observations.md#rollback-has-two-parts), [quiet observations](../trials/quiet/observations.md#board-on-the-new-pin) |
| F4 | The same upgrade rewrote `db/schema.json`. The earlier generator refused the new dump. | Roll back the module pin, the dump and the generated files together. | Same section |
| F5 | A Go build in an export under a parent with incomplete Git metadata failed obtaining VCS status. | `GOFLAGS=-buildvcs=false`. This is Go's behavior, recorded so nobody blames Tram. | [Board's guide](../board/PINS.md) |
| F6 | `go list github.com/tramhq/tram/...` printed `missing go.sum entry for module providing package github.com/chromedp/cdproto/browser`. Both maintainers saw it. | Ignore it. The packages still list. Second case of F2. | [Quiet observations](../trials/quiet/observations.md#what-each-maintainer-read) |
| F7 | A migration can create tables, columns and indexes and nothing else. Both maintainers wanted a trigger so a signal would commit with its change. | Write the signal from the controller after the commit. It is not atomic and a direct SQL change sends none. Both wanted it only to work around U8. Promote it if it appears for another reason. | [Quiet observations](../trials/quiet/observations.md#what-each-maintainer-said-was-missing) |
| F8 | An older build serves a database that holds a newer migration, but its `migrate` command exits 1 with `this build lacks an applied migration`. Reported by one maintainer and not repeated. | None needed. Recorded so a rollback is not mistaken for a failure. | [Quiet observations](../trials/quiet/observations.md#reported-by-a-maintainer-and-not-repeated) |

## Read in Tram's source and waiting for a run

Nothing here is a finding. [The next trial](../NEXT.md) decides
whether any of it matters to an application.

| # | What the source says at the pin | What would test it |
| --- | --- | --- |
| I3 | A job is enqueued by name alone and takes no arguments. Fizzy's pin job takes the card. **At Tram `eac4f7b90da0`**, read 14 December 2026 and not run: decision D165 adds `jobs.DefineWithID`. An app queues `Job.PerformLater(tx, id)` inside the transaction that changed the record, and only the id is saved. The decision cites a Fizzy job that takes one card. It does not name this row. | Ask a maintainer for "update the pins for this card later", once on the pin and once on a Tram that has D165. |
| I4 | Each process opens SQLite with a single connection and a five-second busy timeout. **At Tram `eac4f7b90da0`**, read 14 December 2026 and not run: decisions D166 and D167 try Tram's own blog on two processes and one SQLite file. A worker that held a process's only connection made both pairs of page reads miss a two-second limit. Tram keeps one connection as the default and shows a second, read-only pool for chosen routes, made with `db.OpenReader`, which the pin already has. D166 names the default journal mode and D167 names none. Neither tries another. | Hold one slow read and time an unrelated request. [The backup trial](../trials/backup/README.md) plans it for Board in two journal modes. |

I1 and I2 were run on 13 December 2026 and became U5 and U8. A title
changed by SQL with no request did not reach an open list within 12 s
in either attempt. A second process never heard a broadcast.

I4 was half run on 14 December 2026. Two writers at the same moment
became U4. The slow read was tried once, in [probes](../trials/quiet/observations.md#public-tram-a-few-hours-later)
on two small Tram apps and not on Board. A request behind a waiting
one waited 1.93 s. A six-second reader in one process failed a save in
the other. The handoff carries it as an open question.

One more reading, not run. `jobs.Serve` starts its workers only when the
app passes schedules, and each worker then looks for work once a second.
Board passes none. An app that used the job queue to reach its other
processes would pay that standing read with nobody watching.
