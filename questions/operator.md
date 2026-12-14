# What can the next operator find out?

**Where this stands on 14 December 2026: the question is recorded,
two things are read in Tram's source and nothing is run.**
[Drew's brief](operator-brief.md) is saved unchanged. This page is the
Lead's reading of it, where the answer will come from, and the
observations as they arrive. It is not a trial and it changes no
trial's criteria.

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

**Two people, one change, two experiences.** One person's save
waits while another keeps working. One person's list keeps the order
they chose and another's goes back. One open page follows a change
and another stays as it was. Each of the three pieces of work in hand
can produce one of these without being bent to do it.

**What an ordinary adopter has.** Three kinds of thing can explain
a difference, and the answer depends on which kind did.

| Kind | What is in it |
| --- | --- |
| Given | What the running program writes without being changed. The pinned public Tram, its documents and its commands. The database file and SQLite's own program. Go's standard tools. The process list. A browser. |
| Built by the team | What Board's source carries because a trial needed it and Tram did not have it: [its statement counter](../board/internal/sqlcount/sqlcount.go), its tests with two server processes, the lines its relay writes to the log. The next maintainer has these, and somebody maintains them. |
| Built for the occasion | Anything the maintainer writes to find the cause: a wrapper round the driver, a build of the app against a changed Tram, a line added to a handler. |

An adopter who is not Board's team has the first kind only. So the
answer counts each explanation by the kinds it needed.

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
[The commands and their output](operator-read.txt) are saved, with the
two revisions: Board's pin `7ecde694adb9`, and public `main` at
`8c87a98e4cc1`, 143 commits later.

* **At the pin Tram counts no SQL. Later public Tram counts it in a
  test.** `apptest.NewWithSQLCounts` gives a test session whose
  answers carry `SQLCalls`, and `CountSQLCalls` counts across a
  function. An app gets them when it generates again after the
  upgrade. [The saved read of 14 December 2026](../findings/upstream-tram-9c17d6c.json)
  already said this partly answers [request U9](../findings/upstream.md#requests)
  and does not cover Board's counter for two processes.
* **Tram's own comments say where its counter differs from an
  ordinary run.** Requests have to be made one at a time. Only one
  pool in one process is counted. It returns a number of calls, not
  the statements. And `Conn.Raw` sees a wrapper in a counted session.
  The last is Tram saying that the measured session is not the plain
  one.
* **The settings Board's counter copies are the same at both
  revisions.** `db.Open` adds one string to a SQLite filename and
  keeps one connection. Board's counter repeats both. The string
  reads the same at the pin and at `8c87a98e4cc1`.
  [The ledger's row U9](../findings/upstream.md#requests) records the
  day it did not: Tram added a setting, Board's counter went on
  without it and no check failed.
* **Neither revision writes a line for a request that succeeds.**
  The search found ten log calls in Tram at `8c87a98e4cc1` outside its
  tests and its blog. Two are in a sample app its checker reads. The
  other eight report a controller error or a cancelled request or
  stream, a public stream check failing and recovering, a password
  reset that could not be queued, and a job, a mail delivery or their
  database being tried again. None names a person, a process or a
  time taken. Board's own source adds five lines, all about its
  relay, and three that end the program when it cannot start. So a
  save that waited four seconds and then succeeded leaves nothing in
  either program's output, as read. Whether that holds when run is
  one of the things below.

## Where the answer comes from

Nothing here adds an assignment. Each part rides on work already
planned and changes none of its criteria.

### 1. The inheritance trial, running now

[Its plan](../trials/inheritance/README.md) has observations in which
two signed-in people can meet one change differently: a page left open
across the upgrade, one process on the old version beside one on the
new where the guide allows it, and the old version after a rollback.
The second arm is a Rails app, which writes a line for every request
without being asked.

* The judging keeps what each server process writes, by observation
  and by process. It is recorded and not judged. No verdict of that
  trial reads it.
* After the first attempts are judged, take the first observation, in
  the plan's order, at which two people in one copy got different
  results from the same action. Take the same observation in a Rails
  copy if it differs there too.
* A fresh maintainer gets the finished copy, its guide, the database
  file as the run left it, what the servers wrote, and the difference
  in two users' own words. It does not get the judging program or its
  record. It is asked for the cause and for what shows it.
* The Lead knows the cause from the judging program's record. A
  second fresh agent checks that everything the answer cites exists
  and shows what the answer says.
* Record whether the cause was named, how long it took, and which of
  the three kinds each cited thing was. One maintainer for each
  framework. A second only where the first is wrong or needed
  something built for the occasion.

The result goes into that trial's own observations, marked as outside
its criteria, with one row in the table at the foot of this page.

### 2. The pin move

[Step 2 of the handoff](../NEXT.md#next-step) moves Board to public
Tram. Three counters exist today.

| Counter | Where it is | What it needs | To settle on the new pin |
| --- | --- | --- | --- |
| A maintainer's, by a build overlay that swaps the `db.Open` call | [Saved kit](../trials/quiet/attempts/a-verify.patch), never in Board | A separate build | Nothing to retire. Listed so the count of three stays honest. |
| A maintainer's package, now Board's | [`board/internal/sqlcount`](../board/internal/sqlcount/sqlcount.go), 143 lines, used by four test files | A copied setting: `db.Open`'s string and its one connection | Try each of the four test files on Tram's helper. Count the lines that go and the lines that stay, and say why each stays. The tests name kinds of statement and run two routers on one file, and Tram's helper returns a number for one. |
| The Lead's, a scratch copy of Tram with one line changed | [`trials/quiet/counted.go`](../trials/quiet/counted.go), used by two judging programs | A separate build of Tram | Is there now a way to see the statements of a running Board, by process and by time, without building against a changed Tram? If not, this one stays and the page says so. |

Two checks go with it.

* **The copied setting must be able to fail.** Change the copy in
  Board's counter so it no longer matches `db.Open`, and see which
  check notices. If none does, the drift the ledger records can
  happen again unseen, and that is the finding.
* **Measured against plain.** Run the same tests and the same
  crossed pairs of the invite link's join on a plain build, on Board's
  counter and on Tram's counted session. Compare the answers, the
  number that waited and how long. A difference in any of the three is
  a measuring tool changing what it measures, and it is reported with
  both numbers. So is finding none.

### 3. The backup trial

[Its plan](../trials/backup/README.md) already times every save and
read while a backup runs, and already asks what a slow request waited
behind. That is the brief's own example, one person's save waiting
while somebody else keeps working. The plan's criteria stay as
written.

One thing is added after its run, outside its criteria. For the
slowest save of a failing run, write down what an operator would have
had at that moment from the first kind alone: what the two server
processes wrote, what the process list showed, what the database file
and its journal looked like. Then say whether that is enough to tell
who waited and behind what, or whether it took the trial's own
program to know.

## When the Lead would recommend a separate trial

**If, in two of the three places, the cause could not be named from
what is given.** Then the gap is not one feature's. The trial would
be called the operator's view. Board on the new pin with two
processes, a handful of invented people, and four differences made
on purpose: a save that waits behind a long read, one process left
on an old build, a stream closed when a sign-in is lost, and a job
tried again. A maintainer gets a report in the users' words and the
given kind only. The same reports go to the Rails app with its
ordinary log. Count the causes named, the time, and what each
maintainer built to find out.

**The decision it would inform.** Whether Board should carry its own
record of each request, which every adopter in its place would then
write too, or whether one request for Tram covers it: a line for each
request with the process, the route, the time taken and the wait.
Drafting that request is the Lead's. Sending it needs Drew's yes.

**If the given kind is enough in all three, or fails in one,** no
trial. The page says which, the one gap goes into the ledger as
friction, and Board's guide gains a short part on what to look at
first.

**What would change this.** A difference in the inheritance trial
that neither kind explains would bring the separate trial forward,
ahead of the backup trial. Drew would be asked first, because the
brief keeps the order.

## Observations so far

| Date | Work that exposed it | What was seen | Kind | Where it is recorded |
| --- | --- | --- | --- | --- |
| 14 December 2026 | Reading Tram for this page | Later public Tram counts SQL calls in a test. Its own comments say the counted session differs from a plain one in four ways. Read, not run. | Given, after the pin moves | [operator-read.txt](operator-read.txt) |
| 14 December 2026 | Reading Tram for this page | Neither Tram revision, nor Board, writes a line for a request that succeeds. Read, not run. | Given | [operator-read.txt](operator-read.txt) |
