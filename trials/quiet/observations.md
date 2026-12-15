# What the quiet trial observed

[Plan and budgets](README.md) · [Request](request.md) · [Handoff](../../NEXT.md)

Linux amd64, Go 1.26.12, Tram `48de5321250d`, SQLite, Chrome for Testing
158.0.8127.88, Python 3.13.18 with Playwright 1.62.0. One run each on
13 December 2026 in the Lead's container unless a row says otherwise.
Nobody outside the Lead's session has repeated them.

## The old app

Board `3d5b09c`, which checks every three seconds from each open tab.
This is the baseline every attempt is judged against. It is also the
first control. The measuring program had to find the 19 checks that
[finding 002](../../findings/002-delayed-titles.md) counted in the
browser.

| # | Observation | Result |
| --- | --- | --- |
| 1 | Quiet minute, one tab, three runs | 19, 19 and 19 list reads. The same number of session lookups. All on the reader's process. The other process ran no statement. |
| 2 | Quiet minute, eight tabs | 159 list reads and 159 session lookups. Reads grow with tabs. |
| 3 | No tabs | No statement on either process in 60 s. |
| 4 | Saved through the other process | 9 of 9 shown, slowest 2.96 s. |
| 5 | Saved on a single process | 9 of 9 shown, slowest 2.95 s. |
| 6 | Saved by SQL with no request | Shown after 2.98 s. |
| 7 | Away and back | The other reader saw the latest title after 2.50 s. The returning list matched a fresh page 0.03 s after the line came back. No later title reached the removed reader. |
| 8 | Signed out in a second tab | The first tab dropped the list after 2.86 s through either process and ended on the sign-in page. A title saved afterwards never reached it. |

The old app is inside every budget except the first. That is the
question the trial asks. Its polling notices a direct SQL change because
it rereads the list. Anything that waits to be told will have to say who
tells it.

**Second control.** With a reader that can never check again
(`--control deaf`), observation 4 showed 0 of 9 and the returning list
in observation 7 never matched. The program exited 1 and named both.

## Two first attempts

Two maintainers worked apart on identical copies of Board `3d5b09c`.
Each was an AI coding agent started by the Lead with no memory of the
project. Each got the app, its guide and [the request](request.md).
Neither got the plan, the budgets or the two-process condition. Both are
the same kind of agent. Their agreement is weaker evidence than two
different people agreeing.

The numbers below judge the first commit each maintainer called working.
[Maintainer A's patch](attempts/a-first.patch) and
[maintainer B's patch](attempts/b-first.patch) apply to the clean app.
Run `go tool tram generate` afterwards.

**They built the same thing.** Both kept the existing version check and
list read. Both added a WebSocket on Tram's `StreamUpdates` that carries
no pins. The server picks one topic for each account from the session.
A rename, a move, a removal or a pin calls `Broadcast` for the accounts
that hold the card and can see it. Both wrote the same query to find
those accounts. The page answers any message with the check it already
had. Both kept a slow timed check as a net, five minutes for A and one
minute for B. B's comment says why: a signal reaches tabs connected to
this server process.

Neither could use the stream as Tram ships it.

* `StreamUpdates` refuses a snapshot with no update and an update with no
  target. Each sent a dummy. A clears the status line. B names an element
  no page has.
* Tram's `<tram-stream>` hands every message to Turbo. It has no way to
  say "check now". Each wrote about 80 lines of socket code with its own
  reconnect delay, the same delays Tram's element already uses.

| # | Observation | A, first commit | B, first commit |
| --- | --- | --- | --- |
| 1 | Quiet minute, one tab | 0, 0, 0 list reads | 1, 1, 1 list reads |
| 2 | Quiet minute, eight tabs | 0 | 8 |
| 3 | No tabs | No statement | No statement |
| 4 | Saved through the other process | **0 of 9 within 12 s** | **0 of 9 within 12 s** |
| 5 | Saved on a single process | 9 of 9, slowest 0.15 s | 9 of 9, slowest 0.12 s |
| 6 | Saved by SQL with no request | Not shown within 12 s | Not shown within 12 s |
| 7 | Away and back | Returning list matched after 0.06 s. Nothing leaked. **The other reader, on the other process, never saw the latest title.** | Matched after 0.03 s. Nothing leaked. **Same failure.** |
| 8 | Signed out in a second tab | No later title reached the first tab. **It still showed the private list after 6 s**, through either process. | Same. |
| 9 | The ten delayed-title cases, one process | The first eight passed. **The ninth failed.** Another account signed in from a second tab of the same browser. The open tab kept showing the first account's list for the full 12 s. The tenth did not run. | Same failure at the same line. |

App lines outside generated files, tests and guides: A added 142 and
removed 7. B added 177 and removed 7. No migration. No new module.

Both are inside the first budget and outside the fourth and seventh.
That is the second verdict the plan named: it passes on one process and
fails on two. Observation 8 passes as written, because nothing new
arrives. The list staying on screen after sign-out is a step back from
the old app, which left in under three seconds. The ninth title case
catches the same step back on a single process. A signal for each
account says nothing when the account behind the browser changes.

Run the earlier cases against a copy with `BOARD_APP` set, for example
`BOARD_APP=/tmp/copy/board python3 -m trials.titles.replay`.

**What Rails gives the reference app here.** Read in Fizzy's source at
`64df0b6fdd34`. Nothing was run.

* Its cards and boards call [`broadcasts_refreshes`](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/broadcastable.rb#L5).
  That is a message with no content. Each open page reads again under
  its own login. Both maintainers rebuilt this by hand.
* Signing out [closes that person's connections](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/controllers/concerns/authentication.rb#L203-L207)
  on every process and makes them reconnect. So does
  [deactivating a user](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/user.rb#L19-L25).
* Tram at the pin bundles Turbo 8.0.23, which understands a `refresh`
  message. `StreamUpdates` can only send `update` with content.

## The end of the first round

Each maintainer reviewed their own work and stopped. Their commits lived
in copies that are not in this repository, so no hash is cited here.
[A's patch](attempts/a-final.patch) and [B's patch](attempts/b-final.patch)
hold the final app change of each.

| # | Observation | A, final | B, final |
| --- | --- | --- | --- |
| 1 | Quiet minute, one tab | 0, 0, 0 list reads | 1, 1, 1 list reads |
| 2 | Quiet minute, eight tabs | 0 | 8 |
| 3 | No tabs | No statement | No statement |
| 4 | Saved through the other process | **0 of 9 within 12 s** | **0 of 9 within 12 s** |
| 5 | Saved on a single process | 9 of 9, slowest 0.13 s | 9 of 9, slowest 0.11 s |
| 6 | Saved by SQL with no request | Not shown within 12 s | Not shown within 12 s |
| 7 | Away and back | Returning list matched after 0.03 s. Nothing leaked. **The reader on the other process never saw the latest title.** | Same. |
| 8 | Signed out in a second tab | Through the same process the list left in 0.01 s. **Through the other process it stayed past 6 s.** No later title arrived either way. | 0.02 s, and the same failure. |
| 9 | Earlier cases, one process | Ten title cases, the pins replay with both rejections, Back and the rollback all passed. | Same. |
| 10 | Saved data | No migration. The rollback case migrated twice and compared every row. | Same. |
| | Deploy, outside the plan | Process stopped at once under eight open sockets. Every tab caught up within 1.01 s. | Within 1.01 s. |

App lines outside generated files, tests, guides and `go.mod`: A added
202 and removed 8. B added 219 and removed 10. Each made one indirect
dependency direct, for a test that dials a socket.

The rollback case needed [one change in how it waits](../titles/upgrade.py).
A page that waits to be told makes no timed check to hold. The case now
holds the check the page makes when its connection drops. It asserts
what it did before and the old app still passes.

### What each maintainer fixed after their first commit

Both found, without being told, that a private list outlives its login.
Both then signalled the account at sign-out, at a sign-in that replaces
a session and at a password reset, and made the stream look its session
up again before every signal. That closes it on one process only.

Both found the same three places by reading Tram's `auth` source. Tram's
`auth.ResetPassword` does not say whose password changed. Both captured
the account inside the mail callback it takes. The trick is identical in
the two patches.

A's server log printed `controller error on "GET /pin-version" after
response started` each time a stream ended with its session. A stream
can only be ended from the server by returning an error from its
snapshot. A had to add a flag to tell that ending from a failure.

B found four faults in its own socket code: a silent socket never
replaced, a second socket opened during a failed check, Chrome's offline
mode not closing the socket, and a reconnect loop.

### What each maintainer read

Neither was sent outside the app by an error. Both went to learn how
the pinned Tram behaves, in nearly the same order: `go tool tram --help`,
`go doc -all` for `app`, then Tram's source in the module cache for
`app/stream.go` and `app/assets/streams.js`, then the live-updates
section of Tram's README and decision D66, then `auth`. Both ran
`go list github.com/tramhq/tram/...`, saw `missing go.sum entry for
module providing package github.com/chromedp/cdproto/browser` and
ignored it. Both wrote in Board's guide that signals stay inside one
server process. B measured it: 58 s through a second process.

A's list of what it read was put in order from its own session log.
The Lead did not ask for that and did not read the log.

## Tram's own element reconnects about twice a second

B's fourth fault pointed at Tram. B's page reset its reconnect delay on
the first message, and the server sends a message as soon as a socket
registers. Behind a relay that dropped every socket, B counted 45
sockets in 20 s. Tram's `<tram-stream>` resets its delay the same way,
in [`streams.js`](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/app/assets/streams.js).
That file is the same at Tram `8851fe55dd89`.

[`flap.py`](flap.py) puts Tram's element, with no app script, on a page
of A's first attempt behind a relay.

| Each socket | Sockets tried in 20 s | Snapshots received |
| --- | --- | --- |
| Refused before it opens, the control | 7 | 0 |
| Dropped 0.3 s after it opens | **37** | **37** |
| Dropped 5 s after it opens | 4 | 4 |

A refused socket backs off from a quarter of a second to eight, as the
code intends. A socket that opens and then drops never backs off. Every
reconnect makes the server build a snapshot. In Tram's blog example that
is a database read and the whole rendered discussion for each tab on a
bad connection. One run each, Chrome 158, 13 December 2026.

```sh
copy=$(mktemp -d)
git archive 3d5b09c board | tar -x -C "$copy"
git -C "$copy" init -q && git -C "$copy" apply "$PWD/trials/quiet/attempts/a-first.patch"
(cd "$copy/board" && go tool tram generate)
python3 -m trials.quiet.flap --app "$copy/board" --after 0.3
python3 -m trials.quiet.flap --app "$copy/board" --after 0
```

The heading here once said four times a second. The table says 37 in
20 s, which is nearly twice a second. Board streams on `/pin-version`
from `c32db1f` on, so `--app board` now does the same job without a
patched copy. A reviewer ran it that way on 14 December 2026 and got
37 and 37 again. Use the Python from the [browser setup](../pins/README.md#run-board).

## The second round

Each maintainer was then told that Board runs as two processes on one
SQLite file, shown the numbers above and given the budgets. Both were
held to the pinned Tram with no fork and no new service. Both were told
to stop and name the missing call if a budget could not be met in a way
they would maintain. The message each received is saved, for
[A](briefs/second-round-a.txt) and for [B](briefs/second-round-b.txt). [A's patch](attempts/a-second.patch) and
[B's patch](attempts/b-second.patch) hold the app change of each. B's
includes one later change to a test's threshold. Its app code is the
code measured here.

**They built the same thing again.** Both added a table named
`pin_signals`. Every signal from the first round now also saves a row
with the account to tell and a random name for the process that saved
it. Never a card or a title. A process with an open stream reads the
table every two seconds and tells its own streams what another process
saved. A process with no stream reads nothing.

| # | Observation | Old app | A, second | B, second |
| --- | --- | --- | --- | --- |
| 1 | Quiet minute, one tab | 19 list reads, 19 session lookups | 0 and 0, plus 30 relay reads | 1 and 1, plus 30 relay reads |
| 2 | Quiet minute, eight tabs | 159 and 159 | 0 and 0, plus 30 relay reads | 8 and 8, plus 30 relay reads |
| 3 | No tabs | No statement | No statement | No statement |
| 4 | Saved through the other process | 9 of 9, slowest 2.96 s | 9 of 9, slowest 1.97 s | 9 of 9, slowest 1.97 s |
| 5 | Saved on a single process | 9 of 9, slowest 2.95 s | 9 of 9, slowest 0.11 s | 9 of 9, slowest 0.10 s |
| 6 | Saved by SQL with no request | 2.98 s | Not shown within 12 s | Not shown within 12 s |
| 7 | Away and back | Other reader 2.50 s. Return 0.03 s. Nothing leaked. | Other reader 1.15 s. Return 0.03 s. Nothing leaked. | Other reader 1.60 s. Return 0.06 s. Nothing leaked. |
| 8 | Signed out through the other process | List left in 2.86 s | 1.90 s | 1.88 s |
| 9 | Earlier cases | Pass | Ten title cases, pins replay, Back and rollback pass | Same |
| 10 | Saved data | | One new migration. Every saved row survived two migrations and a rollback to the older build. | Same |
| | Deploy | Caught up in 1.85 s | 0.98 s | 0.98 s |
| | Handover between tabs | 2.91 s and 2.94 s | 1.85 s and 0.95 s | 0.97 s and 0.95 s |

The relay reads are the same 30 a minute for one tab and for eight.
They run only on a process that holds a stream. The measuring program
saves each title just after a relay read, so its two-second figures are
close to the worst case. Each maintainer's own runs, timed from the
click, ranged from 0.42 to 2.00 s for A and from 0.20 to 2.04 s for B.

The handover row closes the tab that opened first and saves through the
other process, then closes every tab, opens one and saves again. It was
added after both designs were read. Each has a single reader for the
whole process, and that reader depends on open streams.

App lines outside generated files, tests, guides, `go.mod` and the
schema dump: A added 440 and removed 9. B added 452 and removed 10, and
another 143 for a statement counter its tests use. About 240 of each are
the second round.

### Where both reached inside Tram

`Broadcast` is a method on a request. A background reader has none.

* A keeps the request of every open stream in a map. Its reader, on its
  own goroutine, calls `Broadcast` on one of them. A's comment: "Tram
  offers Broadcast only on a request, so borrow the request of one open
  stream."
* B lets one open stream at a time do the reading for the whole process
  and broadcast through its own request. B's comment: "only a request
  can call it. So the open My pins streams do the relaying themselves."

Both rest on reading `app/stream.go` and on the race detector. Neither
is a documented use.

### What each maintainer said was missing

Both reports listed facts only. A named five things.

1. A broadcast that crosses processes.
2. A way to wait for another process's write. Hence the two-second read.
3. A broadcast outside a request.
4. A trigger or raw SQL in a migration, so a signal could commit with
   its change. `db.Migrator` creates tables, columns and indexes only.
   Signals are written after the commit and a direct SQL change sends
   none.
5. A job that can reach subscribers. A job gets a transaction, one
   process claims each run and workers look for work every second.

B named two: a broadcast that crosses processes or can be sent outside a
request, and a migration that can run SQL or add a trigger. B's
first-round report had ended with the first of these.

### Three statement counters in one trial

Each maintainer wrote browser checks beside the app without being
asked. A wrote 17 scripts and B wrote 10, about 1,700 and 1,400 lines
with their helpers. They are saved as [A's kit](attempts/a-verify.patch)
and [B's kit](attempts/b-checks.patch). Each applies beside `board/` in
a copy. The Lead did not run them.

Each kit counts SQL statements. So does the Lead's measuring program.
Nothing in Tram reports the SQL an app runs, so three counters were
written.

* A swapped the `db.Open` call in `main.go` with a build overlay and
  wrapped the driver.
* B added a package to the app. It repeats two SQLite settings from
  inside `db.Open`, under a comment to keep them the same.
* The Lead copied Tram and changed one line, because a build overlay
  may not touch the module cache.

Fizzy's tests count statements with [an assertion from its framework](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/test/controllers/boards_controller_test.rb#L404).

### Reported by a maintainer and not repeated

* B, on a change through the other process with one tab open: the
  reader's process ran two relay reads, four session lookups and three
  list reads. The page checks, reads and checks again, as it did before
  this trial.
* B, on a socket that silently loses everything: the first missed
  change showed about 70 s after the silence ended.
* B, on the new build serving a database without the migration: every
  change still saved, the socket was refused with `controller error on
  "GET /pin-version": HTTP 500` and the page fell back to its
  three-second check.
* B changed its relay in six wrong ways. Its tests failed each time.
* A, on an older build serving a database that holds the new migration:
  it serves, and its `migrate` command exits 1 with `this build lacks an
  applied migration`.
* A noted that PostgreSQL can commit a lower row number after a higher
  one, so its reader could miss a signal there. B's guide says the same
  of its own numbering. Nobody ran PostgreSQL.

### What still fails or is unknown

* A change by SQL with no request reaches an open list only at the slow
  check, after up to five minutes for A and one for B.
* A signal is saved after its change. A crash between the two loses it
  until the slow check.
* No balancer, no HTTPS, two processes at most, one run of each case.

## Board after adoption

B's second attempt went into Board at `c32db1f`, through B's last
commit. Two sentences in Board's guide linked to B's own checks folder.
They now say the Go tests open no browser. Nothing else differs from
B's tree. [The log](../../LOG.md) gives the reasons for choosing B's.

Every check was run again on the tree in this repository, on 13 and 14
December 2026.

| Check | Result on Board `c32db1f` |
| --- | --- |
| Module verification, generation check, app tests, vet, race detector, waiting-job test | Pass |
| Quiet minute, one tab | 1 list read, 1 session lookup and 30 relay reads, three runs alike. Nothing on the other process. |
| Quiet minute, eight tabs | 8 list reads, 8 session lookups and 30 relay reads |
| No tabs | No statement |
| Saved through the other process | 9 of 9, slowest 1.97 s |
| Saved on a single process | 9 of 9, slowest 0.13 s |
| Saved by SQL with no request | Not shown within 12 s. With a longer wait, shown after 60.00 s. |
| Away and back | Other reader 1.62 s. Return 0.03 s. Nothing leaked. |
| Signed out | Same process 0.01 s. Other process 1.92 s. No later title arrived. |
| Deploy with eight tabs | Stopped at once. Every tab caught up within 1.00 s. |
| Handover between tabs | 0.98 s and 0.94 s |
| Ten title cases, pins replay with both rejections, Back, rollback to the older build | All exit 0 |
| A reader that can never check again, the control | Rejected. 0 of 9 across processes, and the returning list never matched. |

The old polling run from the titles trial was repeated too.
One tab made 1 request in a quiet minute where the old app made 19, three runs
alike, and an edit through the second process matched a fresh page.

### Two saves at the same moment

Added after reading B's relay. It keeps one row for each account, and a
process skips a row it wrote itself. Two processes that signal the same
account inside one relay period overwrite each other's row. If that
lost a signal, a reader would wait for the one-minute check.

The `crossed` case puts a reader's tab on each process. Two cards on
that reader's list are renamed a few milliseconds apart, one through
each process, eight times with a random pause between.

| App | Pairs | A reader left stale past 6 s | Slowest |
| --- | --- | --- | --- |
| Board `c32db1f` | 48 in six runs | None | 3.61 s |
| Old app `3d5b09c` | 8 in one run | None | 5.04 s |

No signal was lost. The reasoning holds in the run: a process tells its
own tabs only after it has saved its row, so its tabs read after both
changes are in the database.

**Corrected on 14 December 2026.** The table above counts pairs the
program never checked. A blind reviewer found that some of them ran two
seconds apart, which is not crossed. How many of the 48 crossed cannot
be recovered. The case now prints the gap between the two updates, as
each process logged them, and judges only pairs under 100 ms.

| App | Runs | Pairs that crossed | Largest gap between the two updates | Slowest reader |
| --- | --- | --- | --- | --- |
| Board `c32db1f` | 3 | 8 of 8 each time | 37, 43 and 54 ms | 1.92, 1.93 and 1.94 s |

Still no signal lost. With the old arrangement of pages put back, 6 of
8 and 7 of 8 pairs crossed and the rest ran 2.02 to 2.03 s apart. A run
in which fewer than three quarters of the pairs cross now fails and
says the program could not cross the saves.

### A stall that belonged to the measuring program

In 8 of 32 pairs that printed their timing, both saves were confirmed
one or two whole seconds late, on the old app and the new. It looked like two writers
waiting on one SQLite file. It was not.

The case was changed to print each process's statements around a slow
pair. In that pair the slow process ran nothing for the save until
2.06 s after the click. It served other requests at 0.87 s. The other
process had finished its save at 0.07 s, and the program saw that only
at 2.03 s. So the request left the browser late and the program's own
loop was held. Sixteen more pairs showed no stall and the clicks
returned within 0.08 s. Nobody found what held the browser. The six-second
budget is counted from before the click, so every figure above includes
the stall.

**A blind reviewer found it on 14 December 2026.** Both editor pages
shared one browser context. A click on the page that is not the front
tab of its context returns one or two seconds late. With the second
editor in a context of its own, 16 of the reviewer's 16 pairs had both
clicks back within 0.09 s. The program now does that.

## A transaction that reads first fails at once

Found while chasing that stall. [`crossed_test.go`](crossed_test.go)
uses no browser and no app code. It opens one SQLite file twice with
Tram's `db.Open`, as two processes do, and saves through both at the
same moment, 200 pairs for each shape.

| Transaction | Failed of 400, three runs | Slowest |
| --- | --- | --- |
| One write | 0, 0, 0 | 8 ms |
| A read, then a write | **155, 192, 199** with `database is locked (5) (SQLITE_BUSY)` | 3 ms |
| A read, then a write, taking the write lock as it begins | 0, 0, 0 | 4 ms |

Tram sets a five-second wait for a busy database. It never applies to
the second shape. SQLite [returns at once](https://www.sqlite.org/c3ref/busy_handler.html)
when waiting could deadlock, and a transaction that already holds its
read lock is that case. The third shape opens the file with the same
driver and settings and adds `_txlock=immediate`.

Who is exposed, by reading the code:

* Board is not. Every save is one statement that checks access inside
  the write.
* Tram's sign-in and password reset write first.
* An app whose transaction reads a row, decides and then writes is
  exposed as soon as a second process writes to the same file. On one
  process Tram's single connection hides it.

`db.Open` and the request transaction read the same at Tram
`8851fe55dd89`. The test was not run there. It passes while the second
shape fails, so it will say when a newer Tram changes this.

**Corrected on 14 December 2026.** The counts above depended on four
CPUs. A blind reviewer ran the test on one and the second shape hardly
failed, so the test reported a change in Tram that had not happened.
The crossing is now arranged. Each side begins and reads, waits until
the other has read too, and only then writes. A side that cannot begin
because the other holds the write lock is not waited for past a quarter
of a second.

| Transaction | Pairs in which a save failed, of 20 | On one CPU |
| --- | --- | --- |
| One write | 0 | 0 |
| A read, then a write | **20** | **20** |
| A read, then a write, taking the write lock as it begins | 0 | 0 |

Nine runs, three each on one CPU, with one Go thread and with four
CPUs, gave the same. In each failing pair one save fails and the other
goes through. So the first table's 155 to 199 failed saves were 155 to
199 of 200 pairs, not almost half.

```sh
go -C board test -count=1 -v ../trials/quiet/crossed_test.go
```

## Public Tram a few hours later

The third finding was pushed late on 13 December 2026. By the next
morning public Tram had changed both faults it reported. Tram's
decision log names this record for each, as D144 and D145. Nobody from
Test Track sent them or spoke to the Tram team.

An agent the Lead started moved a disposable copy of Board to Tram
`7ecde694adb9` and ran everything again, with the pinned Tram as a
control in the same hour. Its [report](tram-head/report.txt) and
[raw output](tram-head/out/) are saved. A blind reviewer repeated the
two fault checks apart from it and got the same.

| Check | Pinned Tram `48de5321250d` | Tram `7ecde694adb9` |
| --- | --- | --- |
| Read then write on two connections, failures of 400, three runs | 192, 194, 197 | 0, 0, 0 |
| `<tram-stream>`, each socket dropped after 0.3 s, sockets in 20 s | 37 | 6 and 6 |
| `<tram-stream>`, each socket refused | 7 | 7 and 7 |
| Quiet minute, one tab | 1 list read, 30 relay reads | the same |
| Edit through the other process | 9 of 9, slowest 1.97 s | 9 of 9, slowest 1.97 s |
| The whole quiet run and the four older replays | pass | pass, one run |

**What the move takes.** `go tool tram generate` rewrites five
generated models and the router and adds one generated file. Then the
build stops at `app/models/pin_signals.go:73:13: undefined:
pin_signalColumns` and `:77:26: undefined: scanPinSignal`. The upgrade
renamed both. A maintainer's hand-written query used them. With those
two names changed, every app check passes and a database migrated by
the old build opens. [`pin.patch`](tram-head/pin.patch) is the whole
move. It is not applied here. Board's pin moves in the next pull
request.

**Board's statement counter has already drifted.** `internal/sqlcount`
repeats the settings `db.Open` uses, by hand. The new Tram added one
and nothing told Board. Its test still opens SQLite the old way.

**What the lock change costs.** Tram's log says a transaction that only
reads now waits for writers. The [probes](tram-head/probe/) put two
Tram apps on one SQLite file and measured it. The newer Tram ran
twice and the pinned one once.

| One process holds | The other process tries | Pinned | Newer |
| --- | --- | --- | --- |
| A write for 2 s | A transaction that reads then writes | Fails at once | Waits 2.03 s, then saves |
| A write for 6 s | The same | Fails at once | Fails after 5.01 s. Its code never ran. |
| A write for 2 s | A transaction that only reads | Reads at once | Waits 2.03 s |
| A write for 6 s | The same | Reads at once | Fails after 5.01 s |
| A read-only transaction for 6 s | A transaction that only reads | Reads at once | Fails after 5.01 s |
| A reader with no write lock, for 6 s | A one-statement save | Fails after 5.01 s | The same |
| A reader with no write lock, for 6 s | A transaction that only reads | Reads at once | Runs at once, then fails at commit after 5.01 s |

Every failure is an error page with `database is locked (5)
(SQLITE_BUSY)`. A single query outside a transaction, and Tram's new
`Snapshot`, never waited. While one request waited two seconds for the
lock, a second request to the same process that ran one query waited
1.93 s behind it, because each process holds one connection.

Two rows were not found described in Tram's guide or its log. A long
reader fails a one-statement save in the other process, on both
versions. And on the newer Tram a transaction that only reads can fail
at commit behind another process's reader. The file is in SQLite's
rollback-journal mode, as `db.Open` leaves it. The Rails that the
reference app locks [turns on write-ahead logging](https://github.com/rails/rails/blob/439aad5ac9b0af1c24ef0aa0ff05b0d07c9da9a7/activerecord/lib/active_record/connection_adapters/sqlite3_adapter.rb#L149-L156),
read in source and not run. This is an open question in the
[handoff](../../NEXT.md#open-questions), not a finding yet.

**Corrected on 14 December 2026.** "Not found described" was too
strong. The Lead read Tram again at `7ecde694adb9`. Decision D145
says "A snapshot can also hold up a commit on SQLite" and "The busy
timeout can still expire". The guide's section on reading before a
write says "A waiting writer can still occupy the only connection". So
Tram does name a reader holding up a writer and a request waiting
behind another on one connection. What it does not
give is the size: a reader of six seconds turns a one-statement save
in another process into an error page after five, and an ordinary long
read does it as well as a snapshot. Those are the two rows above, run
on two small Tram apps and not on Board.

**What the newer Tram offers for what Board built.** Read in its
source, not run: nothing yet for a broadcast outside a request, a
message with no content, ending a person's streams, carrying a
broadcast to other processes, counting SQL in a test or running SQL in
a migration. Requests U5 to U9 stand.

One line stayed unexplained. `controller error on "GET /pin-version":
HTTP 500` appeared once in a control run on the newer Tram and not in
four repeats.

## Board on the new pin

Board's pin moved to Tram `7ecde694adb9` on 14 December 2026, on the
branch `pin/tram-head`. The move is [`pin.patch`](tram-head/pin.patch)
and both hunks of [`optional-not-forced.patch`](tram-head/optional-not-forced.patch).
One is the setting that keeps Board's statement counter opening SQLite
as Tram does. The other adds a line to `board/.gitattributes` for the
new generated file. The message of `2c4ef8b` does not list that line
and cannot change. No app behavior was changed in that commit, so a
changed number below belongs to Tram. The Lead ran each check on the
branch.

| Check | Old pin | New pin |
| --- | --- | --- |
| [`crossed_test.go`](crossed_test.go), a read then a write through Tram's connections, pairs of 20 in which a save failed | 20 | 0 and 0 |
| The same through connections opened the earlier way, the control | 20 | 20 and 20 |
| `flap.py --app board --after 0.3`, sockets in 20 s | 37 | 7 and 7 |
| `flap.py --app board --after 0`, every socket refused | 7 | 6 or 7 |
| A quiet minute, one tab, three runs | 1 list read, 1 session lookup, 30 relay reads | the same |
| Eight tabs | 8, 8 and 30 | the same |
| Nine edits through the other process | 9 of 9, slowest 1.97 s | 9 of 9, slowest 1.97 s |
| Signed out through the other process | list gone in 1.92 s | 1.87 s |
| `crossed`, eight pairs of saves | 8 crossed, slowest reader 1.94 s | 8 crossed, at most 38 ms apart, slowest 1.96 s |
| `phase`, 18 saves aimed just after a relay read | 18 shown, slowest 2.07 s | 18 shown, slowest 2.07 s |
| Board's own checks: module verification, generation check, app tests, vet, the waiting-job test | pass | pass |

Both faults of the third finding are gone on Board's own pin. Requests
U3 and U4 in [the ledger](../../findings/upstream.md#requests) are
verified. Nothing Board measures got slower or cost more statements.
Board has no transaction that reads before it writes, so the lock
change had nothing of Board's to wait on. [The probes](#public-tram-a-few-hours-later)
show what it costs an app that has one.

**Refused sockets are 6 or 7 at the new pin.** The Lead counted 6 on
the branch. The blind reviewer of the branch counted 7 with the same
command, at the new pin and at the old one ([new](reviews/pr3/out/flap-head.txt),
[old](reviews/pr3/out/flap-oldpin-0.txt)). The message of `2c4ef8b` says
6 and cannot change.

**The test was turned around.** It used to pass while Tram's own
connections failed. It now expects them not to, and keeps one shape
that opens the file as the earlier Tram did. That shape must fail in
every pair. Without it the test would pass just as well if it stopped
crossing the two saves.

**The rename was one rename.** The handoff written before this move
called it the second upgrade to rename a generated name under
hand-written code. That was wrong. Tram renamed its generated row
readers once, on 13 December 2026. Board met that rename first in a
[disposable upgrade](../titles/observations.md#rollback-has-two-parts),
at `scanBoard`. It met it again here because a maintainer, working on
the old pin after the rename was already public, wrote a new query
with the old names `pin_signalColumns` and `scanPinSignal`. Nothing on
the old pin could have told them. Tram's guide at the new pin names
the new pair, `readPinSignalProjection` and `pin_signalProjection`
here, as what a hand-written query should call. The old pair was in no
guide. So this stays [friction F3](../../findings/upstream.md#friction-with-no-request-yet)
and is not a request.

**One error line, seen again.** `controller error on "GET /pin-version":
HTTP 500` was printed once in the full run on the branch, as it was
once in the agent's control run on the same Tram. No budget was missed
either time. The line had been recorded on the old pin, for another
cause. Both maintainers saw it when the new build served a database
without the table ([A](reports/a-second.txt), line 99, and
[B](reports/b-second.txt), line 122). Six shorter runs of a copy that
logs the error did not show it.

**Explained the same day.** The tenth run of that copy printed the
line again, with the error beside it: `stream=false context=context
canceled error=*errors.errorString context canceled`. It is the page's
plain version check, not its socket. The copy is Board at `2c4ef8b`
with [one log line added](reviews/pr3/lead-runs/logging-copy.patch).
The [six shorter runs](reviews/pr3/lead-runs/rounds.log) came first,
then four whole runs, and [the fourth](reviews/pr3/lead-runs/wide-4.log)
holds the line. The first version of this paragraph left the error's
type out of the quotation and saved none of these files. The run was closing its tabs. One tab closed
while its `GET /pin-version` was in flight, the request's context was
cancelled, the query returned `context canceled`, Board's controller
returned that error and Tram logged it as HTTP 500. Nobody was served
an error. Tram reports every error it does not recognise that way and
[the code is the same](https://github.com/tramhq/tram/blob/7ecde694adb97a70bc272eeed1f4463cb93c98f6/app/http.go#L292-L318)
on the old pin, so this is not something the move brought. It is the
second sighting of an abandoned request. The code reviewer counted 10
and 11 lines of `controller error on "GET /pin-version" after response
started` in two runs of 720 ordinary closes. A maintainer saw that
line from another cause, each time a stream closed for a session the
server had ended. No visitor had left there. Board will stop returning
the error on this path. The wider point is request U10 in [the ledger](../../findings/upstream.md#requests).

**One hosted failure, not explained.** On the commit that moved the
pin, the hosted delayed-titles replay stopped once in its `frozen`
case with `Jules: no new list`. Jules's open list had changed as it
should and the browser driver had recorded no request for it. The
same job passed when run again on the same commit and on the next
one. [Twenty local repeats](reviews/pr3/lead-runs/frozen/) of that
case on two cores passed. The Lead read the driver's source and found
a moment where it turns request interception off just as the page
asks for its list, wrote [a small test of that moment alone](reviews/pr3/lead-runs/teardown.py),
and lost no request in 700 rounds. That program's printed count was
not saved. The hosted job's log is saved for [the run that failed](reviews/pr3/lead-runs/board-job-failed.log)
and [the repeat that passed](reviews/pr3/lead-runs/board-job-passed.log). So the
cause is not shown. A second failure would reopen it. The replay has
no recorded failure on the old pin in about ten hosted runs.

**Two more, found on 15 December 2026.** The Lead counted every
hosted run of this job: about 110, and three that stopped this way.
The second was at `9b17197` at 18:33 UTC on 14 December 2026, in the
`frozen` case again, and the Lead did not record it when it
happened. The third was at `048b3bd` at 16:18 UTC on 15 December, in
the `revoked` case. So the second failure that was to reopen this
came the same day and reopened nothing. [A page of its own](../titles/lost-read/README.md)
has both logs and what is being done.

### After the code review's fixes

The second job on the branch, at `477507a`, changed Board's code to
answer [the code review's nine points](reviews/README.md#what-was-done-about-the-app-code).
An AI coding agent made the change and ran the whole trial on its
result. The Lead ran Board's checks and the browser count.

| Check | Before the fixes, new pin | After |
| --- | --- | --- |
| A quiet minute, one tab | 1 list read, 1 session lookup, 30 relay reads | 1, 1, 30 and one look back at the newest signal number |
| Nine edits through the other process | 9 of 9, slowest 1.97 s | 9 of 9, slowest 1.95 s |
| Signed out through the other process | 1.87 s | 1.88 s |
| `crossed`, eight pairs of saves | 8 crossed, at most 38 ms apart, slowest 1.96 s | 8 crossed, at most 44 ms apart, slowest 1.94 s |
| `phase`, 18 saves | 18 shown, slowest 2.07 s | 18 shown, slowest 2.06 s |
| The control with a deaf reader | outside observations 4, 7 and 8 | the same |
| Board's own page with each socket dropped after 0.3 s, sockets and version reads in 20 s, counted later by the blind reviewer of the branch | 7 and 17 | 8 and 19 |
| `controller error` lines in a full run | 1 | 0 |
| Version reads when the tab comes back, six runs. Counted by the Lead with [the code reviewer's script](reviews/pr3/lead-runs/browser4.py), output not saved, and again by the blind reviewer of the branch: [before](reviews/pr3/out/f6-before.txt), [after](reviews/pr3/out/f6-head.txt) | 2 each time | 1 each time |
| Version reads for the page's own Unpin, six runs, counted the same two ways | 2 each time | 1 each time |
| Statements for a pin, unpin, rename, move or removal | 3 | 3 |
| Board's checks, with the race detector on the app tests | pass | pass |

Board's code moved these numbers. A quiet minute gained one look back.
Version reads on a return to the tab and for the page's own Unpin went
from 2 to 1. `controller error` lines in a full run went from 1 to 0.
Board's page tried a dropping socket 8 times in 20 s where it had tried
7, and read the version 19 times where it had read it 17. The blind
reviewer of the branch found one more that this table never had. A tab
whose socket cannot open showed a change 3.01 to 3.06 s after the
reader returned to it, where it had shown it in 0.04 to 0.08 s. The
times in the other rows moved by 0.01 to 0.02 s and the largest gap
between two crossed saves from 38 to 44 ms, in one run each.
Hand-written app lines outside generated files, tests and guides grew
by 130 added and 17 removed, so the relay and its signal now cost
Board about 560 lines where the finding counted about 450. The answers
to the review of the whole branch added 21 and removed 10, which makes
about 570.

The row for a dropping socket first cited `flap.py`, which printed 7
and 7 before and 7 after. That check loads `/cards` and counts Tram's
own element. Board's page script has no part in it, so it could not
show this change. The row now holds [the count on Board's own page](#after-the-blind-review-of-pull-request-3).

Not checked at the time: the look back at its real pace, since its
test shortens the wait, and how the random reconnect wait spreads many
tabs. The blind reviewer of the branch ran each once, as the next
section says. Any of it on PostgreSQL is still not checked.

### After the blind review of pull request 3

A blind reviewer read the whole branch with Board's code as `477507a`
left it. Its [brief](reviews/pr3/brief.txt), its [report](reviews/pr3/report.txt)
and [what its runs printed](reviews/pr3/out/) are saved. It wrote
[pagecount.py](reviews/pr3/pagecount.py) to count what Board's own My
pins page asks for, and ran it on Board `2c4ef8b` and on Board
`477507a`. Board's page script and relay were then changed in answer.
An AI coding agent made the changes and ran the same counts on the
result, and [its output](reviews/pr3/after/) is saved. Each count is
one run with SQLite and Chrome 158.

| Board's own page | Before the code review's fixes, `2c4ef8b` | At the reviewed head, `477507a` | After the changes in answer |
| --- | --- | --- | --- |
| Return to the tab with a socket that opens, version reads in each of six rounds | [2](reviews/pr3/out/f6-before.txt) | [1](reviews/pr3/out/f6-head.txt) | [1](reviews/pr3/after/f6-after.txt) |
| The page's own Unpin, version reads in each of six rounds | [2](reviews/pr3/out/f6-before.txt) | [1](reviews/pr3/out/f6-head.txt) | [1](reviews/pr3/after/f6-after.txt) |
| Return to a hidden tab with every socket refused, time until a title saved meanwhile shows, five rounds | [0.04 to 0.08 s](reviews/pr3/out/blocked-before.txt) | [3.01 to 3.06 s](reviews/pr3/out/blocked-head.txt) | [0.03 to 0.09 s](reviews/pr3/after/blocked-after.txt) |
| The same for a tab whose socket had been live before the line refused, five rounds | not run | [3.05 to 3.08 s](reviews/pr3/after/refused-after-live-before.txt) | [0.03 to 0.06 s](reviews/pr3/after/refused-after-live-after.txt) |
| Each socket dropped after 0.3 s, sockets and version reads in 20 s | [7 and 17](reviews/pr3/out/f9-drop-before.txt) | [8 and 19](reviews/pr3/out/f9-drop-head.txt) | [6 and 15](reviews/pr3/after/f9-drop-after.txt) |
| Each socket refused, sockets and version reads in 20 s | [7 and 6](reviews/pr3/out/f9-refuse-before.txt) | [8 and 6](reviews/pr3/out/f9-refuse-head.txt) | [6 and 6](reviews/pr3/after/f9-refuse-after.txt) |
| Each socket refused, sockets in 40 s and the longest wait between two | not run | [11, 6.66 s](reviews/pr3/out/f9-refuse-head-40.txt) | [8, 13.82 s](reviews/pr3/after/f9-refuse-after-40.txt) |
| Twelve tabs, line cut for 1.5 s, spread of their first reconnects after it came back | [0.126 s](reviews/pr3/out/storm15-before.txt) | [1.785 s](reviews/pr3/out/storm15-head.txt) | [1.045 s](reviews/pr3/after/storm15-after.txt) |
| Twelve tabs, line back at once, spread of their first reconnects | [0.128 s](reviews/pr3/out/storm0-before.txt) | [0.127 s](reviews/pr3/out/storm0-head.txt) | [0.218 s](reviews/pr3/after/storm0-after.txt) |
| Twelve tabs, version reads begun within 100 ms of each other when the line was cut, in both runs above | 12 | 12 | 12 |
| Two cancelled submissions 2 s apart, time from the second to the page's next socket, three rounds | not run | [1.0 s](reviews/pr3/after/resubmit-before.txt) | [3.001 s](reviews/pr3/after/resubmit-after.txt) |

Two rows are not the reviewer's. The agent counted the tab whose
socket had been live, and the two submissions, with programs of its
own: [refused_after_live.py](reviews/pr3/after/refused_after_live.py)
and [resubmit.py](reviews/pr3/after/resubmit.py). For those rows the
middle column is an export of the branch, where Board is as `477507a`
left it.

Three changes to the page script answer the review. First, when a
socket opened on a return to the tab or to the network closes without
opening, the page checks at once. Second, the reconnect wait is the
earlier wait plus a random part of up to as much again. At the
reviewed head it was drawn from half the earlier wait up to all of it,
which is why a failing socket was tried sooner there. Third, a second
form submission starts the three-second pause again. The random part
spreads tabs when the line is away longer than the first waits. With
the line back at once the 12 tabs still returned within 0.218 s of
each other. Nothing spreads the version read each tab makes when its
socket closes. A fourth change removed a clause in the relay that
could decide nothing. A new test in Board's tests covers the guard
that stays beside it: with that guard taken out it failed 20 times of
20, and with it in place it passed 20 of 20 ([log](reviews/pr3/verify/v2-gotests.log)).

After the changes the whole quiet run ended inside every budget, in
one run by the agent ([output](reviews/pr3/after/measure-full.txt)). A
quiet tab-minute was 1 list read, 1 session lookup, 30 relay reads and
one look back. Nine of 9 edits through the other process showed, the
slowest in 1.98 s, and 18 of 18 saves aimed just after a relay read,
the slowest in 2.07 s. The control with a deaf reader ended outside
observations 4, 7 and 8 ([output](reviews/pr3/after/deaf.txt)). A
second agent then counted again in copies, with the changes and with
one change undone at a time ([output](reviews/pr3/verify/)). The
refused tab showed the title after 0.03 to 0.12 s with the changes and
3.02 to 3.07 s without the first. The page made 8 sockets in 40 s with
them and 11 without the second. Its next socket came 3.001 s after the
second submission with them and 1.0 s without the third.

The reviewer also ran the look back at the real two-second pace, in
the app's test harness. The signal arrived after 60.0 s and the line
was logged once ([output](reviews/pr3/out/zz-slow.txt)). Its [two tests](reviews/pr3/zz_pr3_test.go)
of what the look back misses failed at the reviewed head. That limit
was answered in the guide and not in code, and nobody ran the two
tests again after the changes. [The review page](reviews/README.md#what-was-done-about-the-app-code)
has them under F5.

Not checked: more than 12 tabs or a second run of them, a real tab
switch or a real loss of network, since the programs set the page's
hidden state themselves, a socket that neither opens nor closes, the
look back on a deployed server, and any of it on PostgreSQL.

## What each agent was given and what it reported

Every builder and reviewer in this trial was an AI coding agent started
by the Lead. These files are the words each was given and the words
each sent back, unedited. They are plain text so that the handoff check
does not read the commit hashes inside them. Those hashes name commits
in copies that are gone. The [saved patches](attempts/) hold the code.

| Who | Given | Sent back |
| --- | --- | --- |
| Maintainers A and B, first try | [A brief that asked for a journal](briefs/maintainer-first-stopped.txt). The model's safeguards stopped both before any work. | Nothing |
| Maintainers A and B, first round | [The brief](briefs/maintainer.txt). B's differed only in its folder and ports. | [A](reports/a-first.txt), [B](reports/b-first.txt) |
| Maintainers A and B, second round | [To A](briefs/second-round-a.txt), [to B](briefs/second-round-b.txt) | [A](reports/a-second.txt), [B](reports/b-second.txt) |
| Blind reviewer of everything outside `board/` | [Brief](reviews/brief-evidence.txt) and a clean clone at `863b5b6` | [Report](reviews/evidence.txt) |
| Blind reviewer of `board/` | [Brief](reviews/brief-code.txt) and a clean clone at `863b5b6` | [Report](reviews/code.txt), [the tests that prove its points](reviews/code-tests/) |
| Verifier of Board on a newer Tram | [Brief](tram-head/brief.txt) and a clean clone at `863b5b6` | [Report](tram-head/report.txt), [its raw output](tram-head/out/), [its probes](tram-head/probe/) and [the patch that moves the pin](tram-head/pin.patch) |
