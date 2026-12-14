# What can the next operator find out?

**Where this stands on 14 December 2026: the question is recorded,
a few things are read in Tram's source and nothing is run.**
[Drew's brief](operator-brief.md) is saved unchanged. This page is the
Lead's reading of it, the two cases chosen, what the pin move settles,
and the observations as they arrive. It is not a trial and it changes
no trial's criteria, verdict or order. Two blind reviewers read its
first version and [each of their points is answered](../reviews/pr13/README.md).

## The question

> When two people using Board have different experiences of the same
> change, can the next maintainer explain why using what an ordinary
> adopter has?

The brief asks three more things about [the statement counters](../trials/quiet/observations.md#three-statement-counters-in-one-trial)
Board's trials wrote. On the new pin, what can the team retire? What
still needs a copied framework setting or a separate build? Does the
measuring tool change what it measures?

It keeps the inheritance trial, the pin move and the backup trial in
their order, and asks that each observation is recorded beside the
work that exposed it. A separate trial is recommended only if one is
warranted.

## How the Lead reads it

**What an ordinary adopter has.** Everything that could explain a
difference is sorted by who wrote it and when.

| Kind | What is in it |
| --- | --- |
| **Framework and platform** | What nobody on the app's team wrote. Public Tram at the pin, its documents, its commands and what it generates into an app. What a program built on Tram writes to its output by Tram's own code. SQLite's own program and the database file. Go's standard tools. The machine's list of processes. A browser. |
| **The app's committed source** | What Board's team wrote and keeps: [its statement counter](../board/internal/sqlcount/sqlcount.go), its tests that stand two routers on one file, and the five lines its relay writes to the log. |
| **Written to find out** | Any file written, line added or program built during the diagnosis, whatever it calls. A new test that calls a helper of Tram's is this kind, and the row says which helper. |

A command typed into a tool that was already there counts as that
tool. So a query typed into SQLite's program is the first kind, and a
script that runs queries is the third.

An adopter who is not Board's team has the first kind. Board's next
maintainer has the first two. The answer says, for each explanation,
which kinds it rested on.

**At the moment, or afterwards.** A report from a user arrives after
the event. The process list shows what is running now, not what ran
then. So each thing an explanation cites is also marked as written,
when a program left it in a file or its output, or as seen at the
moment, when somebody had to be looking.

**Explain why.** Name the cause in a form somebody else can check:
which request, on which process, waited behind or differed from what,
and which line, file or command shows it. A right guess that cites
nothing is not an explanation.

**A decision it would change.** One of three. Does Board keep a
record of each request, with the process, the person, the time taken
and the answer, as machinery of its own? Does a request go into
[the ledger for Tram](../findings/upstream.md#requests)? Does Board
keep its own counter or use Tram's?

## What is read so far

Read in an anonymous clone of public Tram, not run.
[The commands and their output](operator-read.txt) are saved with
[the script that makes them](operator-read.sh). The two revisions are
Board's pin `7ecde694adb9`, and public `main` at `8c87a98e4cc1`, 143
commits later.

* **At the pin Tram counts no SQL. Later public Tram counts it in a
  test.** `apptest.NewWithSQLCounts` gives a test session whose
  answers carry `SQLCalls`, and `CountSQLCalls` counts across a
  function. An app gets them when it generates again after the
  upgrade. [The saved read of 14 December 2026](../findings/upstream-tram-9c17d6c.json)
  already said this partly answers [request U9](../findings/upstream.md#requests).
* **Tram's comments name one way a counted session differs from a
  plain one, and several limits of the count.** The difference:
  "Conn.Raw sees a wrapper in these tests." The limits: requests one
  at a time, one pool, and a count of attempts at the driver, in
  which a fallback can count twice, one call can hold several
  statements, and preparing a statement or beginning and ending a
  transaction is not counted. Tram's guide counts across two routers
  in one process on one pool.
* **Board's counter differs from that in two ways the tests use.**
  It reports the text of each statement, and Board's tests name kinds
  of statement by it. And each of Board's stand-ins for a server
  process opens a pool of its own on the one file. One of the four
  test files that use it passes a counting function that does
  nothing, so it uses the counter only as a second way to open the
  file.
* **The settings Board's counter copies read the same at both
  revisions.** `db.Open` adds one string to a SQLite filename and
  keeps one connection. Board's counter repeats both.
  [The ledger's row U9](../findings/upstream.md#requests) records the
  day they did not match: Tram added a setting, Board's counter went
  on without it and no check failed.
* **Neither revision has a line that is written for a request that
  succeeds.** Two searches, saved with their patterns and with what
  they leave out. In the packages a served app links, Tram at
  `8c87a98e4cc1` has eight log calls: a controller error or a
  cancelled request or stream, a public stream check failing and
  recovering, a password reset that could not be queued, and a job, a
  mail delivery or their database being tried again. It prints one
  line when a server starts to listen. The templates an app's main
  files are made from have six calls that end a program which cannot
  start. None names a person, a process or a time taken. Board's own
  source adds five lines about its relay. So a save that waited four
  seconds and then succeeded leaves nothing in either program's
  output, as read. Whether that holds when run is what the two cases
  below show.

## What this adds

No trial. These runs and agents, each riding on work already planned.

| Rides on | Added | Agents |
| --- | --- | --- |
| The inheritance trial's judging | One recorded run of about a minute, outside every observation | One to explain, one to check |
| The pin move | Board's tests three times each way with seven calls swapped. Thirty pairs of joins, nine runs. Four changes of one line, each with Board's tests. | None beyond the pin move's own |
| The backup trial | Three recordings in its program's output, and one more baseline run without them | One to explain, one to check |

Every agent is a fresh AI coding agent, and which kind is recorded.
Until 20 December 2026 only the second kind can be started.

## Case 1. One process on the old version beside one on the new

**Why this case.** It is the place in [the inheritance trial](../trials/inheritance/README.md)
where two people on the same Board at the same minute can get
different answers to the same click, by which process they reach.
That trial's observation 11 already runs the two versions side by
side for each copy of arm A, and records what happens when the
copy's guide does not allow it. Arms B and C run one process, so the
case does not exist there and no Rails copy is compared.

**The run.** The copy is a1. If a1's two versions cannot be started
side by side at all, it is a2. If neither can, the case's outcome is
"no case". On the upgraded saved state, one process runs the version
handed over and one runs the copy.

1. Pat and Sam each open My pins through the process on the new
   version.
2. Each sends the arranging request that page offers, moving their
   second pin to first. Pat's goes to the process on the new version
   and Sam's to the one on the old.
3. Each opens My pins again through the process their request went
   to.

Kept: every request and answer with its time, what each process
wrote, and once a second the list of the two server processes with
the file each is running. It is run by the trial's judging program on
the Lead's word, after the first attempts are judged, and no
observation of that trial reads it. If Pat and Sam see the same
thing at step 3, the outcome is "no case".

## The pin move. Three counters

[Step 2 of the handoff](../NEXT.md#next-step) moves Board to public
Tram. Three counters exist today.

| Counter | Where it is | What it needs | To settle on the new pin |
| --- | --- | --- | --- |
| A maintainer's, by a build overlay that swaps the `db.Open` call | [Saved kit](../trials/quiet/attempts/a-verify.patch), never in Board | A separate build, and a copy of `db.Open`'s settings that is already one setting behind | Nothing to retire. Listed so the count of three stays honest. |
| A maintainer's package, now Board's | [`board/internal/sqlcount`](../board/internal/sqlcount/sqlcount.go), 143 lines, used by four test files | A copied setting: `db.Open`'s string and its one connection | Move each of the four test files to Tram's helper where it can be moved. Count the lines that go and the lines that stay, and say why each stays. Read Tram's test across two routers first. |
| The Lead's, a scratch copy of Tram with one line changed | [`trials/quiet/counted.go`](../trials/quiet/counted.go), used by two judging programs | A separate build of Tram | Is there now a way to see the statements of a running Board, by process and by time, without building against a changed Tram? If not, this one stays and the page says so. |

**The copied setting must be able to fail.** Four changes to Board's
counter, one at a time, each followed by Board's tests three times:
leave out `_txlock=immediate`, leave out `busy_timeout(5000)`, leave
out `foreign_keys(1)`, and take away the limit of one connection.
Record for each which test fails. A change that no test notices is
drift that can happen unseen, and that is reported.

**Measured against plain.** Two comparisons, each with its rule
written here before it runs.

* **Tram's counted session.** In a throwaway copy of Board on the new
  pin, generated again, every `apptest.New(t)` in Board's tests,
  seven calls in four files today, becomes
  `apptest.NewWithSQLCounts(t)`. `go test ./... -count=1` three times
  each way. A test that passes all three times one way and fails all
  three the other is a difference, reported with its message. Any
  other mix is reported as unsteady and not counted.
* **The Lead's statement log.** The invite link's join that
  [the invitation trial](../trials/invite/README.md#decide-what-a-pass-means)
  judged: thirty pairs, one request to each process at the same
  moment. Three ways: a plain build, the build against the changed
  Tram with its log off, and the same with its log on. Three runs of
  each, taken in turn on a quiet machine. Read from the client's side
  only, since a plain build has no log: who got in, any error page,
  and the time until the slower answer of each pair. Two ways differ
  when the outcomes differ in kind, or when the three medians of one
  all lie above the three of the other. Both numbers are reported
  whether they differ or not.

Board's own counter has no plain twin to run against, because its
tests assert on what it counts. The four changes above are its check.

## Case 2. A save that waits behind a backup

**Why this case.** It is the brief's own example, and [the backup
trial](../trials/backup/README.md) makes it without being bent: it
times every save and read while a backup runs. Where a mode fails,
that plan already asks what the slow requests waited behind.

**The run.** A case exists when, in a run with a backup, a save took
more than two seconds or was answered with an error page. Two seconds
is that plan's own budget. The run taken is the one with the slowest
such save on Tram's default journal. If that mode has none, the
write-ahead arm's. If neither has, the outcome is "no case". The two
people are the one whose save it was, and the one whose request
nearest to it in time was answered fastest.

**Recorded during every run, and never judged.** The trial's program
keeps what each server process writes. Once a second it keeps the
list of the server processes and of the backup's own, and a listing
of the folder that holds the database: names, sizes and times. [The
plan](../trials/backup/README.md#recorded-for-another-question-and-never-judged)
says so, as a thing to record and with no expectation beside it. One
more baseline run without the recordings shows whether keeping them
changes the slowest save.

## Explaining a case

The same for both cases.

1. **The cause is written down first.** From the run's record the
   Lead writes what happened: which process ran which build, or which
   request held the database from when to when. It is saved and
   pushed before anyone is asked.
2. **The users' words.** The Lead writes what each of the two people
   did and saw and when, as [the inheritance plan](../trials/inheritance/README.md)
   has a correction written: as the person would say it, with
   nothing of how it was tested. Saved before it is sent.
3. **A fresh agent gets** those words, the app as a repository with
   the version before and the version after, its guide, and two
   folders. One holds what was written: each process's output and the
   database file as the run left it. The other holds what could only
   be seen at the moment: the lists taken once a second. It does not
   get the program that made the run, that program's record, this
   page or this repository.
4. **It is asked for** the cause, each thing that shows it, which
   folder each came from, and anything it wrote or built to find out.
5. **A second fresh agent checks.** It gets the answer, the same
   material and the cause the Lead wrote. It says whether each thing
   cited exists and shows what the answer says, and which kind each
   is. The Lead decides the outcome and says why.

| Outcome | When |
| --- | --- |
| **Named from what was written** | The cause is right, and everything it rests on is of the first kind and from the first folder. |
| **Named only at the moment** | The cause is right and rests on the first kind alone, but on something from the second folder. |
| **Named with the app's own or new tools** | The cause is right and rests on Board's committed source or on something written to find out. |
| **Not named** | The cause is wrong, or nothing cited shows it. |
| **No case** | The run produced no difference between two people. |

## When the Lead would recommend a separate trial

The rule reads the two cases. The pin move names no cause and is not
in it. It settles the counters.

| The two outcomes | What follows |
| --- | --- |
| Either case is not named | Recommend the trial. |
| Both are named with the app's own or new tools | Recommend the trial. What is given was enough in neither. |
| Both are no case | The question is unanswered by planned work. Recommend the trial, since nothing else will produce a case. |
| Anything else | No trial. Each outcome other than "named from what was written" becomes a row of friction in [the ledger](../findings/upstream.md#friction-with-no-request-yet), and Board's guide gains what to look at first. |

**The trial** would be called the operator's view. Board on the new
pin with two processes, a handful of invented people, and four
differences made on purpose: a save that waits behind a long read,
one process left on an old build, a stream closed when a sign-in is
lost, and a job tried again. A maintainer gets a report in the users'
words and the first kind only. The same reports go to a Rails app
with its ordinary log. Count the causes named, the time, and what
each maintainer built to find out.

**The decision it would inform.** Whether Board should carry its own
record of each request, which every adopter in its place would then
write too, or whether one request for Tram covers it: a line for each
request with the process, the route, the time taken and the wait.
Drafting that request is the Lead's. Sending it needs Drew's yes.

**What would change this.** A difference met anywhere in the three
pieces of work that nobody can explain becomes a third case, by a
[log](../LOG.md) entry written before its agent is started. The rule
then reads three, and one not named is still enough.

## Where each result is recorded

| Work | Where its record goes |
| --- | --- |
| The inheritance trial | That trial's own observations, in a part marked as outside its criteria |
| The pin move | The record that move writes of what was run on the new pin. The last move kept its in [the quiet trial's observations](../trials/quiet/observations.md#board-on-the-new-pin). |
| The backup trial | `observations.md` in [its folder](../trials/backup/README.md), in a part marked as outside its criteria |

Each also gets one row in the table below, with a link.

## Observations so far

| Date | Work that exposed it | What was seen | Kind | Where it is recorded |
| --- | --- | --- | --- | --- |
| 14 December 2026 | Reading Tram for this page | Later public Tram counts SQL calls in a test. Its comments name one way the counted session differs from a plain one and several limits of the count. Read, not run. | Framework, once the pin moves. Using it means writing a test. | [operator-read.txt](operator-read.txt) |
| 14 December 2026 | Reading Tram for this page | Neither Tram revision, nor Board, has a line that is written for a request that succeeds. Read, not run. | Framework, and the app's committed source | [operator-read.txt](operator-read.txt) |
