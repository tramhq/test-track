# Board moves to public Tram

[Handoff](../../NEXT.md#next-step) · [The question this move owes an answer](../../questions/operator.md#the-pin-move-three-counters) · [Baselines](../../BASELINES.md#pins) · [The last move's record](../quiet/observations.md#board-on-the-new-pin)

Board is pinned to Tram `7ecde694adb9` and public Tram is more than
two hundred commits past it. This page is the record of the move.
The last move kept its record in a section of the quiet trial's
observations. This one has a folder, because eight things and three
counters are more than a section holds.

**This part was written on 15 December 2026, before anything below
was run**, but for [one scout](../../findings/upstream-tram-03ac15d-scout.txt),
which showed that Board builds and passes its own tests on Tram
`03ac15df10cc` once eight generated files are made again. Results
are added under each stage as they come, with the date.

## The order

| Stage | What | Where its rule is written |
| --- | --- | --- |
| 0 | At the old pin, before anything moves: does Board built with the Lead's statement log behave like Board built plainly? | [The operator question's page](../../questions/operator.md#the-pin-move-three-counters), under "Measured against plain" |
| 1 | The move itself, in a commit that changes nothing else about the app: the pin, the files Tram generates, and the revision [the fresh-app check](../../bin/try-tram) starts from. Then Board's own checks | This page, below |
| 2 | The statement log on the new pin: either Tram now shows a running app's statements without a changed copy of Tram, or the log is written again, and the hours that takes are recorded | The same page of the operator question, third row of its table |
| 3 | The eight things | This page, below |
| 4 | The three counters | The operator question's page |
| 5 | What Tram's D165 offers for row I3 of [the ledger](../../findings/upstream.md#read-in-trams-source-and-waiting-for-a-run), and its D208 for row I5 | The ledger's two rows |

Tram will have moved again by stage 1. The move goes to whatever
public `main` is that hour. The commits between the last one read
and that one are read first, by an agent and a second that checks
it, as the earlier reads were.

**15 December 2026, and not as the paragraph above says.** Public
`main` at 20:20 UTC was `3ba53b01d12b`, 229 commits after the pin.
Since `03ac15df10cc`, the last revision read, it has two commits,
one of them not a merge. The Lead read that one alone and gave it
to no agent, because it changes ten files of Tram's own example
blog and four of Tram's documents and no file of the framework:
[the commands and what they printed](reports/tram-3ba53b0-read.txt).
Of the documents the Lead read the new headings only, a decision
D231 and a check, both about that blog. Before it, the one commit
that is not a merge between `7b08d80dee48` and `03ac15df10cc` was
also read by the Lead alone, as [its row in the baselines](../../BASELINES.md#external-revisions)
says. So the last four commits of the 229, two of them merges, have
had one reader and no checker.

## Stage 0, and one thing added to its plan

The plan is on the operator question's page and is followed as
written: two builds of the invitation trial's copy B, three ways
each, three runs of each, read from the client's side only, and a
rule for when two ways differ.

**Added by the Lead in the agent's brief, before any run: a planted
difference.** A comparison that finds no difference shows nothing
unless it can find one. So after the eighteen runs the agent makes
a second log that waits 3 milliseconds before each statement, runs
the control build three times with it, and puts those against the
plain control build by the same rule. If the rule reports no
difference there, the page says so and says how large a difference
the rule could have seen. The wait is not tuned until it shows.
The plan's own rule is not changed by this.

A second agent then checks the program against the plan sentence
by sentence, counts every number again from the lines for each
pair, and makes one more round of its own.

### What stage 0 found, 15 December 2026

One agent of the second kind wrote the program and ran it between
19:58 and 20:13 UTC on the Lead's machine, four cores, from a clone
of `main` at `c90be4c`. A second read Tram and ran nothing. A third
checked the first. Kept beside this page:
[the program](log-against-plain/compare.py),
[its table](log-against-plain/results.tsv),
[a line for each pair](log-against-plain/pairs.tsv),
[each run as it printed](log-against-plain/runs),
[the verdicts as it printed them](log-against-plain/verdicts.txt),
[the console](log-against-plain/console.txt),
[which Tram each binary was built against](log-against-plain/built-against.txt)
and [the slowed log](log-against-plain/counted-slow.go). The three
returns are saved as they came:
[the comparison's](reports/stage0-compare.txt),
[the checker's](reports/stage0-check.txt) and
[the reader's](reports/stage0-read.txt), with
[the script that started them](reports/stage0-workflow.txt).

**By the plan's rule, none of the six pairings differ.**

| Build | Way | Pairs of thirty in which both joined, three runs | Median time until the slower answer in ms, three runs |
| --- | --- | --- | --- |
| Copy B | Plain | 0, 0, 0 | 4.525, 4.460, 4.362 |
| Copy B | Log off | 0, 0, 0 | 4.396, 4.332, 4.358 |
| Copy B | Log on | 0, 0, 0 | 4.419, 4.390, 4.372 |
| Control | Plain | 29, 28, 30 | 5.949, 6.316, 6.812 |
| Control | Log off | 29, 30, 29 | 6.116, 6.124, 6.208 |
| Control | Log on | 29, 30, 29 | 6.449, 6.196, 6.109 |

In every pair of the eighteen runs at least one person joined, and
no pair got an error page. In copy B exactly one joined, every time.
No comparison met the second part of the rule, so no further runs
were made of the six ways. The eighteen runs took 540.3 seconds.

**The planted difference was reported, by the time and not by the
count.** The control build with the log that waits 3 ms before each
statement: both joined in 30, 30 and 30 pairs, and the medians were
21.162, 20.964 and 20.131 ms. All three lie above the plain
control's three, so the rule asked for three more runs of each, and
they were taken in turn: 20.316, 20.862 and 20.582 against 5.723,
5.766 and 6.286. Six above six is a difference. The counts did not
separate: 30, 30, 30 against 29, 28, 30.

**What the checker did.** It counted every field of the table again
from the lines for each pair, and no run mismatched. It read the
program against the plan: the plain builds have no replace line, log
off and log on are one binary that differs only in an environment
variable, the order, thirty pairs, the release, and the rule in both
directions are as the plan says. It made one more round of the six
ways with the program's own functions:
[its table](log-against-plain/check/round4/results.tsv) and
[its two programs](log-against-plain/check). Every count of its
round is inside the first agent's three. Four of its six medians
are outside them, by 0.07 to 0.26 ms: 4.466 for copy B with the log
off, 4.255 with it on, 5.904 for the control with the log off and
5.848 with it on. In its round the statement files of the plain way
and of log off had no lines, and those of log on had 792 and 640
lines for copy B and 822 and 635 for the control. So the log wrote
only when it was on.

### What stage 0 does not show

The checker graded one thing "should be fixed": the first agent's
return gave the planted result as showing that the comparison can
report a difference, and it shows that only for a very large one.
The Lead agrees, and the plan's premise about the count was the
Lead's own. Each line below says whether it was run, read or
guessed.

* **How small a difference the rule could have seen.** Counted by
  the checker from the runs: on the control's median a way had to
  lie wholly above 6.812 ms or wholly below 5.723, a shift of about
  1 to 1.5 ms, 15 to 25 in a hundred. On copy B's, about 0.3 ms, 7
  in a hundred. The planted wait moved the median from about 6 ms
  to about 20.6. So the plant shows the rule reports a shift of
  14 ms. It says nothing of a shift a tenth of that. Guessed by the
  Lead and not measured: a log that writes one line a statement
  costs nearer microseconds than milliseconds, which is under what
  this rule can see.
* **The count is nearly blind.** Run: the control sits at 28 to 30
  of thirty whatever the way, and copy B at 0. A rise cannot show
  on the control, and a fall shows only if six runs all have 27 or
  fewer. The plan took the control because "how often both get in
  depends on how closely two requests cross". These runs do not
  show that it does. Released together as the trial releases them,
  both got in nearly every time. The number chosen to be sensitive
  to timing was at its ceiling.
* **The machine was not quiet after the first run.** Run: the
  1-minute load was 0.87 before run 1 and 1.50 to 3.54 before each
  later run. The first agent puts that down to the runs themselves.
  Known to the Lead and not to that agent: the reading agent was at
  work on the same machine in those minutes, with git and text
  searches by its own return, the Lead was running light commands,
  and two idle server processes left by an earlier agent of the
  Lead's were still alive. The checker found those two and the Lead
  stopped them afterwards. The ways were taken in turn, so each had
  the same conditions. Whether a quiet machine would have narrowed
  the spread is not known.
* **The first three planted runs** are held against plain runs made
  7 to 11 minutes earlier. The three more of each were taken in
  turn.
* **No run shows that the two requests of a pair crossed on the
  server.** The trial's own test for that reads the log, which a
  plain build does not have. Read by the Lead from
  [the control's patch](../invite/controls/b/obs2.patch) and not
  run: on the control, both joining is itself a sign that the two
  crossed. For copy B nothing says.
* **Who joined is what the client was told.** The plan asked for
  the client's side only. The first agent kept each run's database
  file and nobody read one against it.
* **"The time until the slower answer"** is the first agent's
  reading of the plan's words: from just before the last byte of
  the first request is sent until the headers of the slower answer
  arrive. A fresh browser was started for each run, where the trial
  uses one for a session.
* **One request, one machine, one afternoon.** The join with one
  place left, thirty pairs a run. Nothing here is about a page that
  holds a stream open, a long read, or a server under load.
* **Never exercised in a run of record:** the part of the program
  that makes three more runs for the six ways. That the builds used
  the trial's Go toolchain rests on the line the program printed.
* **The program's heading says the database is never read.** Read
  by the checker: the trial's set-up reads it once, and its close
  reads the statement files. Neither is used for a result.

**So what can be said.** Run: on this request a Board built against
the changed copy of Tram gave its clients the same answers as a
Board built plainly, with the log off and with it on. Two things in
that bear on a decision already made, Board taking copy B's link.
Copy B let exactly one person in, in all 90 pairs plain as in all
180 with the changed Tram. Its pass on observation 2 of
[the invitation trial](../invite/README.md#decide-what-a-pass-means)
was judged on builds that held the log, and it is now also seen on
a build without it, from the client's side and without that trial's
test that the pairs crossed. And the control's fault showed as
often plain as logged: both got in, in 87 pairs of 90 plain, 88
with the log off and 88 with it on. A log that widened the gap
between a count and an insert could have made a faulty copy look
worse than it is. For this control it did not.

Not shown: that the log changes no timing. An effect under about a
millisecond would have passed this rule unseen. Read by the Lead
from the pages of the trials that used the log, and not run again:
the invitation trial's rule for a crossed pair is a gap under
100 ms, and the quiet trial and the inheritance trial took counts
of statements from the log. The Lead has not gone through every
verdict of those trials to ask whether a shift under a millisecond
could move it.

**The strongest case against that reading**, from the same runs. A
comparison whose most sensitive number sat at its ceiling, and
whose other number could not see under a millisecond, has not
tested what it was planned to test. It has tested that the log is
no gross disturbance. Only observation 2 was run, on one copy and
its control. The invitation trial timed three more observations,
and by [its record](../invite/observations.md#what-the-judging-program-saw)
a control of the same kind built from copy A broke the limit in 27
pairs of 30 and not in 30, which is nearer the middle, and nobody has run
that plain. If a verdict here ever turns on how often a fault
shows, and not on whether it shows, this comparison does not cover
it. What would settle more is a subject whose plain count sits near
the middle: the two requests released a set time apart, the time
chosen so that about half the pairs let both in, and then the three
ways again. The Lead has not planned that. No decision waiting here
turns on it today.

**What the reader found**, by reading Tram at `03ac15df10cc` and
running nothing. A running app's statements cannot be seen by
process and by time without a changed copy of Tram or the app
replacing its own call to `db.Open`. Tram counts SQL calls in tests
only, and what a test gets is a number, with no text, time or
process. Tram's own record of decisions says not to log SQL and
names an observer that a team could install at start-up as
something still to be shown. An app can open its own pool around a
connector that logs, as [Board's counter](../../board/internal/sqlcount/sqlcount.go)
does in tests. That needs the app's main program changed and a
copy of the settings `db.Open` adds, and on PostgreSQL a field the
app cannot set would stay false. The line the Lead's log replaced
is gone, and the reader wrote the change that would stand in for
it, which stage 2 tries. **One reader, and nobody was told to show
it wrong.** It lists what it did not read, among it whether an app
can make a request's own database handle a wrapped one. An agent
told to get the statements of a running Board without a changed
Tram is part of stage 4.

## Stage 1, the move

One commit, as [the last move](../quiet/observations.md#board-on-the-new-pin)
made one. It holds `board/go.mod` and `board/go.sum`, the generated
files, the revision in `bin/try-tram`, and the pin's row in the
baselines. If a hand-written file of Board's has to change for the
app to build or its tests to pass, that change is a second commit
with its reason, and it is a finding. Board's own checks are the
ones the hosted job runs: module verification, the generation
check, the app's tests, `go vet`, and the waiting-job test.

### What the move was, 15 December 2026

The commit is `ae5edaa`, and it is the first agent's patch and
nothing else. [Its return](reports/stage1-move.txt) is saved as it
came, with [what each command printed](reports/stage1-move-logs).
Everything in this section is that one agent's, run in its own
clone at about 20:22 UTC, until the paragraph that says what a
second agent found.

* **What changed.** Twelve files, 34 lines added and 20 removed.
  `go get` and `go mod tidy` moved the pin and added two modules
  that Board does not use directly, fsnotify and golang-lru. The
  generator made eight files again: in each of seven models one
  line of `Create`, which now calls `db.InsertReturning`, and in
  the generated test support eleven lines, among them
  `NewWithSQLCounts`. These are the files and counts
  [the scout](../../findings/upstream-tram-03ac15d-scout.txt) saw
  two commits earlier.
* **No hand-written file had to change.** There is no second
  commit and no finding of that kind.
* **Board's checks, by its report:** module verification, the
  generation check twice, the app's tests (the controllers'
  package took 36.3 s), `go vet` and the waiting-job test all
  passed. Making the generated files a second time changed nothing
  more. Both browser programs passed at the first run, and
  [the fresh-app check](../../bin/try-tram) passed from the new
  revision.
* **The handoff check failed in its clone**, for two reasons the
  Lead expected: the new revision had no row in the baselines, and
  a fresh clone pins no address for commits. The row is on this
  branch, and the check passes here on `ae5edaa`.
* **It broke one rule of its brief** and said so: one command
  changed folder to a temporary one outside its own to print the
  Go version. Nothing was written there.
* **Not run by it:** the quiet trial's measuring program, which
  stops at this pin until the statement log is written again, the
  history check that the hosted job runs only when asked, and
  anything on the hosted checks.

## Stage 2, the statement log on the new pin

The rule is one sentence of [the order](#the-order): either Tram
now shows a running app's statements without a changed copy of
Tram, or the log is written again and the time that takes is
recorded.

### What it took, 15 December 2026

Tram does not show them, by [the one reader](#what-stage-0-found-15-december-2026)
of stage 0, so the log was written again. One agent of the second
kind did it, with the reader's proposal in hand.
[Its return](reports/stage2-log.txt) is saved as it came, and what
its programs printed is in [a folder beside this page](statement-log).
Everything below is that agent's until a second has checked it.

* **The time.** 8 minutes 41 seconds on the clock, from its first
  command to the last comparison holding. At least six of those
  are two browser runs of three quiet minutes each. The reader's
  time before it is not counted in that, and nobody measured it.
* **What changed.** Two files, 72 lines added and 13 removed.
  [`counted.go`](../quiet/counted.go) keeps `counted` for a Tram
  whose `db.Open` passes a driver's name, and gains
  `countedConnector` for a Tram that builds a connector. Both
  write the same lines to one log a process. It is 198 lines now.
  [`measure.py`](../quiet/measure.py) looks for either of the two
  lines in the app's own Tram, wants exactly one of them exactly
  once, and otherwise stops and names both.
* **Why both shapes.** The hosted job for the quiet list also
  measures the app as it was before the quiet trial, which is
  pinned to an older Tram with the older line, and expects it to
  fail. So the old shape cannot be dropped while that control is
  kept.
* **The reader's proposal did not fit as written.** It replaced
  the old shape where both were needed, and its connector answered
  `Driver()` with the driver underneath where the old log answered
  with the counting one. The agent kept the old answer.
* **Seen on the new pin:** `measure --only quiet` on Board counted
  1 list read in a quiet minute in each of three runs, with a
  budget of 2, and exited 0. [What it printed](statement-log/quiet-new-pin.log).
* **Seen on the old shape:** the hosted job's own step on the app
  archived at `3d5b09c` counted 19 list reads in each of three
  runs, closed with `Outside the budgets: observation 1` and
  exited 1, which is what the job requires. [What it printed](statement-log/quiet-old-app.log).
* **The same six requests before the move and after it**, a
  sign-in, three pages and one pin saved, with no browser:
  [28 lines at the old pin](statement-log/old-pin.tsv) and
  [28 at the new](statement-log/new-pin.tsv), the same in kind and
  text once the time is taken off each line.
  [The comparison](statement-log/comparison.txt) and
  [the program that made the requests](statement-log/scenario.py)
  are kept.
* **Found on the way, and it changes thing 6.** No request that
  Board's server answers runs a generated `Create`. Only the demo
  seeder and four tests call one. So Tram's new way of reading a
  row back after an insert can show in a test or a seeder and not
  in a served Board. Read by that agent with a search, not run.
* **Changed by the Lead:** one comment of the patch, which named
  the wrong revision as the one where the line changed.
* **Not run by anyone:** the invitation trial's judging program
  with the new `counted.go`, at either pin, and so stage 0's
  program, which builds through it. The log on a request that
  goes through Tram's new insert. PostgreSQL. `counted.go` built
  against `03ac15df10cc`.

**What this says for [the operator question](../../questions/operator.md#the-pin-move-three-counters).**
The Lead's counter is still a separate build: a file of 198 lines
copied into a scratch copy of Tram, and a program that changes one
line of Tram's and must be looked at again whenever that line
moves. It moved once in the 229 commits between the two pins, which
is under two days of Tram's work. Putting that right took one agent
under nine minutes with a proposal already written, and the
proposal did not fit in two places.

## Stage 3, the eight things

Each is seen on the branch, on Board at the new pin, and written
here with the command and what it printed.

| | Thing | What has to be seen |
| --- | --- | --- |
| 1 | The quiet run | The numbers of [the last move's table](../quiet/observations.md#board-on-the-new-pin): a quiet minute with one tab and with eight, nine edits through the other process, a sign-out through the other process, eight crossed pairs of saves, eighteen saves aimed after a relay read, the two shapes of `crossed_test.go`, and both socket counts. The counts of statements need stage 2 first. |
| 2 | The closes of request U10 | [Row U10](../../findings/upstream.md#requests) says Tram now logs `request canceled on` for a request its visitor abandoned. Take Board's own `ended` out of `board/app/controllers/personal_pins.go`, run the closes again, and count each kind of line. |
| 3 | Log alerts | Tram tells operators to review any alert that matches the old text. Search this repository's programs, checks and guides for one that matches `controller error on` and say what each must become. |
| 4 | The crossed pairs of the invite link's join | Observation 2 of [the invitation trial](../invite/README.md#decide-what-a-pass-means), on Board as it is on the new pin: thirty pairs with one place left, and how many let both in, one in, or showed an error page. |
| 5 | The upgrade test | Board's test of an upgrade writes a migration's row by hand ([row F15](../../findings/upstream.md#friction-with-no-request-yet)). Write it with `apptest.NewDatabaseBefore`, and say whether the hand-written row can go. |
| 6 | `Create` reads the row back | Tram's generated `Create` now reads its row back in a transaction of its own. Say whether Board's statement counter sees the begin and the commit, and whether any count Board's tests assert has moved. |
| 7 | The checks of a deployment | Tram's test database now runs them on every pending migration. Read what they print for each of Board's five migrations. |
| 8 | A page for a missing record | Tram's D227. Name a page on Board's resources, press a button on a page left open after its row has gone, and write down what the page can say, what it cannot, and which refusals still get Tram's bare answer. [Finding 005](../../findings/005-arranged-pins.md#after-the-finding) has what is read so far and the three ways the Lead's call on row F18 could go. |

### How each is settled

Written on 15 December 2026 after stage 0 and the move, and before
any of things 2 to 8 was run. Stage 0 taught two of these lines: a
count is run beside a control that moves it, and a claim that
nothing can be seen gets an agent told to show it wrong.

* **Thing 2.** Board's `ended` goes if, with it out, no request cut
  short by its visitor is logged as `controller error on` in the
  closes run again, and Board's tests pass three times. Then the
  operator can tell the two apart from Tram's line alone and Board
  has nothing to maintain there. If a close still logs the old
  line, `ended` stays, and the kind of close and its count go on
  [row U10](../../findings/upstream.md#requests).
* **Thing 3** is a list. A program of this repository that matches
  the old text is changed. A page that quotes history is not.
* **Thing 4** is a count and has no pass. It is run three times,
  beside a control in which the join counts the places and then
  adds the member in two statements, so that the count is seen to
  move. The client's reading is held against the database after
  each run, which stage 0 did not do.
* **Thing 5.** The hand-written row goes if the test written with
  Tram's function keeps every assertion, passes three times, and
  fails on each faulty Board on which the old test fails. The agent
  that writes it builds three faults. The agent that checks it
  builds its own without reading those.
* **Things 6 and 7** are reports. A count a test of Board's asserts
  that has moved is named with the test.
* **Thing 8.** Board takes a page for a missing record if one view
  can say something true for every resource that shares it, a
  button pressed in a browser on a page left open gets that page,
  Board's tests pass three times, and the checker finds no request
  on those resources that gets a wrong page. What the page cannot
  say, and which refusals still get Tram's plain answer, are
  written down whichever way it goes. The call on
  [row F18](../../findings/upstream.md#friction-with-no-request-yet)
  is the Lead's and is made after the run, with
  [the three readings](../../findings/005-arranged-pins.md#after-the-finding)
  in view.
* **Stage 4** has its rules on [the operator question's page](../../questions/operator.md#the-pin-move-three-counters).
  One thing is added to it: an agent is told to get the statements
  of a running Board, with their text, time and process, out of
  Tram as published, and to show the reader of stage 0 wrong.
* **Who.** Seven agents of the second kind do the work, two at a
  time on one machine, and three more are each told to show two or
  three of the reports wrong. Each change to Board that is kept is
  a commit of its own with its reason.

## What is done so far

**Stage 0 is done**, on 15 December 2026, and its results and their
limits are [above](#what-stage-0-found-15-december-2026).

**Stage 1's commit is on this branch**, `ae5edaa`, and
[what it was](#what-the-move-was-15-december-2026) is above. It has
had one agent's run and no second agent's check yet. **Between that
commit and the one that writes the statement log again, the hosted
job for the quiet list would fail**: its measuring program stops at
a line of Tram that is gone. No hosted check ran on that commit
alone.

**The hosted checks passed on `25b7512`**, the commit that holds
both the move and the log written again. [Pull request 17](https://github.com/tramhq/test-track/pull/17)
was opened at 20:37 UTC on 15 December 2026 so that they would
run, and the Lead read them at 20:50: five of five succeeded. Two
of them matter here. The job for Board builds it at the new pin,
runs its tests and both browser programs, on a machine that is not
the Lead's. The job for the quiet list runs the whole measuring
program on Board at the new pin with the new log, and then on the
app from before the quiet trial, where it must fail. The pull
request is not ready to merge and its description says so.

**Stages 1 and 2 were started together at about 20:20 UTC on 15
December 2026**, four agents one after another. The first is the
move. The second is making the statement log work on both shapes of
`db.Open`, the third runs the quiet trial's table on the new pin,
and the fourth checks all three from a fresh clone. Nothing of the
last three is on this branch until this section says so.

**Stage 2's change is on this branch** at `25b7512`, and
[what it took](#what-it-took-15-december-2026) is above. One
agent's work, not yet checked by the fourth.

**The machine restarted at about 20:43 UTC**, while the third agent
was in the first of three whole runs of the measuring program.
That stopped the session the four agents run in. Their folders
survived. The Lead
set the third agent's folder aside as
`/home/user/pinmove/s1/quiet-interrupted` and started the session
again at 20:48 from the same script, which takes the first two
agents' returns as they were and starts the third from nothing. So
the table of the quiet run will come from a later start, and what
the first start finished, the two shapes of `crossed_test.go` twice
and four runs of aimed saves, is on that machine only and is not a
run of record.

**The Lead stopped the session at 21:01 UTC, at Drew's word, for a
pause.** The third agent was in the second of its three whole runs
and had reported nothing. No program of it was left running. What
it had finished is [kept as it printed](quiet-new-pin/stopped-run):
`crossed_test.go` twice, both passing, four runs of sockets cut
short, and one whole run of the measuring program on Board at the
new pin with the new log. Read by the Lead from that one file: it
closed `Inside every budget run`, with 1 list read in a quiet
minute, 8 with eight tabs, no statement with no tab, nine edits of
nine shown within the budget with the slowest at 1.96 s, and nine
of nine at 0.10 s for the fifth observation. **That is one run
with no agent's report, no comparison with the earlier pins and no
check. It is not the table thing 1 asks for.**

### Where to pick this up

In this order. Nothing here needs the Lead's machine but the first
line.

1. **The quiet table and its check.** [The script](reports/stage1-2-workflow.txt)
   and [the values it was started with](reports/stage1-2-args.txt)
   are saved. On the same machine, start it again and the first
   two agents' returns are reused. On another, the note with the
   values says what to change, which is two lines. The third agent
   needs a quiet machine for about half an hour, and the fourth
   about a quarter.
2. **Write the table here**, under stage 3's thing 1, beside the
   numbers of [the last move](../quiet/observations.md#board-on-the-new-pin),
   held line by line against the agent's return. Answer each point
   of the check with a fix or a reason.
3. **The blind review of pull request 17.** [A draft of its script](reports/review-workflow-draft.txt)
   is saved: three reviewers and one told to show them wrong. Its
   second brief names sections that step 2 writes, so read it
   against the page before starting it. Then post each return,
   answer every point, read the hosted checks on the last commit,
   and merge with the block in [the working rules](../../AGENTS.md#how-a-change-reaches-main).
4. **Things 2 to 8 and stage 4**, on a branch of their own from
   the new `main`, with [their script](reports/stage3-workflow.txt).
5. **Stage 5** has no plan yet beyond [the two rows of the ledger](../../findings/upstream.md#read-in-trams-source-and-waiting-for-a-run).
   Each asks for a maintainer, so write its plan here before one
   is started.

**Things 2 to 8 and stage 4 are not started.** How each is settled
is written [above](#how-each-is-settled).
[The script that starts their ten agents](reports/stage3-workflow.txt)
is saved as written, with every brief in it, and has not been run.
It takes three values: a folder for the agents, the commit they
clone, and the Tram revision. It waits for a quiet machine, so it
starts after the quiet run and its check are done.
