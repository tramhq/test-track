# A private list can go quiet, and the app pays for what Tram leaves out

**Keep a signal with no content and a small relay in Board. Ask Tram
for the pieces both maintainers had to build.** Two maintainers worked
apart from the same app and request. Each cut a quiet tab from 19 list
reads a minute to one or none and kept the list current across two
server processes in about two seconds. Each got there by building the
same things, and by calling Tram in a way Tram does not promise.

## The result one process hid

The first version from each maintainer looked finished. On one process
an edit reached the open list in a tenth of a second and the quiet
reads were gone. By the end of that round every earlier case passed.

On two processes it failed quietly. An edit saved through the other
process never arrived in 12 seconds, 0 of 9 for both. After a sign-out
handled by the other process the private list stayed on screen. The old
app cleared it in under three seconds either way.

Both maintainers knew. Each wrote in Board's guide that a signal stays
inside one server process and kept a slow timed check for it. One
measured the delay at 58 seconds. Neither called it a failure, because
nobody had told them Board runs as two.

**A control proved the checks can fail.** A reader that can never check
again failed the same two observations, on the old app and on the new.
The measuring program found the old app's 19 reads before it judged
anything.

## What both built

| | Old app | First round | Second round |
| --- | --- | --- | --- |
| List reads in a quiet tab-minute | 19 | 0 and 1 | 0 and 1 |
| Other statements in that minute | 19 session lookups | 0 and 1 | 30 relay reads on a process with a tab, plus 0 and 1 |
| Edit through the same process | under 3 s | 0.1 s | 0.1 s |
| Edit through the other process | under 3 s | never in 12 s | about 2 s, 2.07 s at worst |
| Sign-out through the other process | list gone in 3 s | list stays | gone in about 2 s |
| App lines added | | about 200 | about 450, and a migration |

1. **A message with no content.** One topic for each account, chosen by
   the server. The page answers by reading again under its own login,
   as [finding 002](002-delayed-titles.md) requires. `StreamUpdates`
   refuses an empty snapshot, so each sent a dummy update.
2. **Their own socket code.** `<tram-stream>` hands every message to
   Turbo and tells the page nothing. Each wrote about 80 lines with the
   same reconnect delays Tram's element uses. The version Board ran at
   `c32db1f` had 96. Since pull request 3 Board's longest wait is 8 to
   16 s, twice the element's.
3. **An end to the stream when the login ends.** Sign-out, a sign-in
   that replaces a session and a password reset each signal the
   account. The stream looks its session up again before it speaks.
4. **A relay between processes.** A table, a read every two seconds
   while a stream is open and a mark for the process that saved each
   row. To tell its own streams the reader needs `Broadcast`, which
   exists only on a request. One maintainer borrowed the request of an
   open stream. The other made an open stream do the reading.

Each also wrote a counter for SQL statements, as the Lead had. Tram
reports none.

The reference Rails app gets the first, third and fourth from its
framework. Its cards [broadcast a refresh](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/broadcastable.rb#L5)
with no content. Signing out [closes that person's connections](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/controllers/concerns/authentication.rb#L203-L207)
on every process. Its cable reads a database table ten times a second.
That was read in source, not run.

## What Board runs now

Board took the second maintainer's version at `c32db1f`. Its table
holds one row for each account. Its reader runs inside an open stream's
own request. Each page still checks once a minute, which is what
catches a lost signal. Run again in this repository it gave 1 list
read, 1 session lookup and 30 relay reads in a quiet tab-minute. An
edit through the other process showed in 1.97 s at worst. A sign-out
through the other process cleared the list in 1.92 s. Every earlier
case passed. [The log](../LOG.md) records why this version and not the
other.

Two cards renamed at the same moment through both processes never left
a reader stale, in 24 pairs that the program showed had crossed.

## Two faults found on the way

**Tram's own `<tram-stream>` never slows down when a socket opens and
then drops.** Its delay resets on the snapshot every new connection
gets. With each socket dropped after 0.3 seconds it opened 37 sockets
and drew 37 snapshots in 20 seconds. With each socket refused it tried
7. One maintainer hit the same loop in its own code first.
[Reproduce it](../trials/quiet/observations.md#trams-own-element-reconnects-about-twice-a-second).

**On SQLite a transaction that reads before it writes fails at once
when another process is writing.** Between 155 and 199 of 400 saves
failed with `database is locked` in three runs of a test that uses only
Tram's `db.Open`. The five-second wait Tram sets never applies. Taking
the write lock as the transaction begins removed every failure. Board
is not exposed, because each of its saves is one statement. An app that
reads, decides and writes is.
[Reproduce it](../trials/quiet/observations.md#a-transaction-that-reads-first-fails-at-once).

## The price of this choice

Board now owns about 450 lines and one table that exist only because of
what Tram leaves out, and 143 more for a statement counter its tests
use. The code review's fixes later brought the 450 to about 560, and
the answers to the review of the whole branch to about 570.
Remove them when a newer Tram lets Board pass [the same run](../trials/quiet/README.md#run-it)
without them.

Every save pays for the signal. A reviewer counted the statements each
request runs, before and after. A pin, an unpin, a rename, a move and a
removal each went from two to three. A sign-out went from two to four
and a sign-in that replaces a session from five to seven.

A change made by SQL with no request reaches an open list at the
one-minute check. It took 60 seconds in one run. The old app showed it
in three because it reread the list. A signal is saved after its
change, so a crash between the two loses it until that check. On
PostgreSQL the relay could miss a row that commits late. Nobody ran
PostgreSQL.

## Limits

Both maintainers were AI coding agents of the same kind, started by the
Lead with no memory of the project. They chose the same query, the same
table name and the same two seconds. Count their agreement as one
strong case. The Lead, an agent of that kind too, wrote the plan and
the measuring program and judged the result. Three blind reviewers,
agents again, repeated the runs afterwards. No person has. Every figure
is one run, or three for the quiet minute, in one container on 13 and
14 December 2026 with SQLite and Chrome 158, and since then in the
hosted check, whose logs are read on the pull request and not kept. There was no balancer and no HTTPS, and never more than
two processes.

## After the finding

**Tram changed both faults within hours.** Its decision log names this
record for each. Nobody sent a request, and the other requests stay
drafted and unsent. On 14 December 2026, in
disposable copies of Board on Tram `7ecde694adb9`, neither fault
appeared: no save failed of 400, and a dropping socket was retried 6
times in 20 seconds where it had been 37. Board's pin then moved to
that Tram and [the same checks on Board itself](../trials/quiet/observations.md#board-on-the-new-pin)
agree, so the [ledger](upstream.md#requests) marks both verified. Tram
offers nothing yet for the four things both maintainers built.
[What was run](../trials/quiet/observations.md#public-tram-a-few-hours-later).

**Two blind reviews corrected this page, and a third did again further
down.** The first version said an
edit arrived in under two seconds. Timed to land at the worst moment it
takes 2.07 s. It said 48 crossed pairs. The program had not checked
that they crossed, and some had not. It said no hosted check had run.
One runs now on every pull request, with the old app as a control that
must fail. The reviews found nothing lost and nothing leaked in Board's
code. They found nine small defects in it. [Every point and its answer](../trials/quiet/reviews/README.md).

**The nine defects were answered in pull request 3**, after the pin
move and apart from it. A relay with nothing to relay now looks back
about once a minute. That costs one more statement a minute on a
process with a tab, so the 30 relay reads above are now 30 and one look
back. It notices signal numbers that start again, as after a restore,
only while the newest number is still below the one it had reached. If
it does not notice, a signal numbered at or below that one is never
relayed. So every process must restart after rows are deleted, as
after a restore. A closed tab
no longer leaves a server error in the log for `/pin-version`.
`GET /pins` and `GET /cards` still log one when a visitor leaves
mid-request, 102 and 119 times in 400 requests cut short in a
reviewer's test. That is [request U10](upstream.md#requests). Returning
to the tab and the page's own Unpin read the version once where they
read it twice. Every other number on this page came out the same on
the new pin with the fixes.
[What changed and how it was shown](../trials/quiet/reviews/README.md#what-was-done-about-the-app-code).
The blind reviewer of pull request 3 showed the two limits above. It
also found two numbers this page does not carry that the fixes had
moved. A tab whose socket cannot open showed a change about 3 s after
the reader returned to it, where it had shown it at once. Board's page
tried a failing socket 8 times in 20 s where it had tried 7. Both were
changed in answer: the first shows at once again and the second is 6.
[The counts](../trials/quiet/observations.md#after-the-blind-review-of-pull-request-3).

Board `c32db1f`, from `3d5b09c` · Tram `48de5321250d` · Fizzy `64df0b6fdd34`

[Plan and budgets](../trials/quiet/README.md) · [Evidence and limits](../trials/quiet/observations.md) · [Asked of Tram](upstream.md) · [Next decision](../NEXT.md)
