# What can the next operator find out?

**Where this stands on 15 December 2026: case 1 is run and has its
outcome, [named only at the moment](#what-happened-15-december-2026).
The pin move and case 2 are not run, so the rule for a separate trial
is not yet applied. Three rows of the table at the foot come from
reviewers of the inheritance trial's copies, who ran what they
report.**
[Drew's brief](operator-brief.md) is saved unchanged. This page is the
Lead's reading of it, the two cases chosen, what the pin move settles,
and the observations as they arrive. It is not a trial and it changes
no trial's criteria, verdict or order. Blind readers went over it
three times, and [each of their points is answered](../reviews/pr13/README.md).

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
| **Framework and platform** | What nobody on the app's team wrote. Public Tram at the pin, its documents, its commands and what it generates into an app. What a program built on Tram writes to its output by Tram's own code. SQLite's own program and the database file. Go's standard tools. A shell, Git, the machine's list of processes and its `/proc`. A browser. |
| **The app team's own** | What the team that runs the app wrote and keeps. Board's committed source: [its statement counter](../board/internal/sqlcount/sqlcount.go), its tests that stand two routers on one file, and the lines its own code writes to the log. A copy's guide. An operator's backup job and what that job prints. Building or running one of the app's own versions again. |
| **Written to find out** | Any file written, line added or program built during the diagnosis, whatever it calls. A new test that calls a helper of Tram's is this kind, and the row says which helper. The one exception is a build or a run of one of the app's own versions, which is the second kind however it is typed. |

A command typed into a tool that was already there counts as that
tool, however long the line. So a query typed into SQLite's program
is the first kind. The same text saved to a file and run is the
third.

An adopter who is not Board's team has the first kind. Board's next
maintainer has the first two. The answer says, for each explanation,
which kinds it rested on.

A sentence in a guide or in Tram's documents can say what would
happen. It cannot show what did. So such a sentence is recorded as
what pointed a reader to the cause, and an explanation rests only on
things that show this run did it.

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
* **Neither revision has a line that is written for every request.**
  Two searches, saved with their patterns and with what they leave
  out. In the packages a served app links, Tram at `8c87a98e4cc1` has
  eight log calls: a controller error or a cancelled request or
  stream, a public stream check failing and recovering, a password
  reset that could not be queued, and a job, a mail delivery or their
  database being tried again. It writes two prompts and a newline
  to standard error when an account is added from the command line,
  and it prints one line when a server starts to listen. The templates an
  app's main files are made from have six calls that end a program
  which cannot start. Board's own source adds nine: five lines about
  its relay, three that end a program which cannot start, and one in
  the demo command that prints the development sign-ins. Every log
  line is written when something fails or recovers. Some can stand
  beside an answer of success: Tram's line for a controller error
  after the answer has started, its line for a password reset that
  could not be queued, and three of Board's when a signal for the
  other processes is not saved. None names a person, a
  process or a time taken. So a save that waited four seconds and
  then succeeded leaves nothing in either program's output, as read.
  Whether that holds when run is what the two cases below show.
* **The Lead's statement log does not build on public `main` as it
  is.** It changes one line of Tram's `db/db.go`. At `8c87a98e4cc1`
  that line reads differently. The quiet trial's program looks for
  the line and stops without it, with a message that asks for a
  review of the counter. The invitation trial's stops sooner,
  because it runs only the pin its plan names, and has the same
  check behind that. Read in those programs, not run.

## What this adds

The brief says: "There's no need to create an extra assignment just
to answer this." It also asks for "an actual observation that would
change a decision". The Lead's reading is that no trial and no
maintainer's brief is added, and that the least which produces an
actual observation rides on work already planned.

| Rides on | Added | Agents |
| --- | --- | --- |
| The inheritance trial's judging | One recorded run of about a minute, outside every observation | One to explain, one to check |
| The pin move | Board's tests three times each way with seven calls swapped. At least eighteen runs of thirty pairs of joins. Four changes of one line, each with Board's tests three times, and once more if the counter stays. | None beyond the pin move's own |
| The backup trial | Three recordings in its runs, and twelve more short runs on one journal mode, six with them and six without | One to explain, one to check |

Two of these add to an assignment that exists. The judging program's
author is asked for the one run, and the backup's builder for the
recordings. The four fresh agents are new. They exist because the
Lead, who knows the cause, cannot be the one who is asked to find it.
Drew can say the sentence reads otherwise, and then the agents go and
the page reports what was recorded without an explanation.

Every agent is a fresh AI coding agent, and [which kind](../AGENTS.md#who-decides-what)
is recorded. Until 20 December 2026 only the second kind can be
started.

## Case 1. One process on the old version beside one on the new

**Why this case.** It is the place in [the inheritance trial](../trials/inheritance/README.md)
where two people on the same Board at the same minute can get
different answers to the same click, by which process they reach.
That trial's observation 11 runs the two versions side by side for a
copy of arm A. Pat uses both, arranging through the new one, and Sam
appears only as its observation 2 asks. It does not on purpose send
an arranging request to the old version. This run does. Arms B and C run one process, so
the case does not exist there and no Rails copy is compared. The
decision it bears on is the first: whether Board keeps a record of
each request with the process that answered it.

**The run.** The copy is the first attempt of a1, the attempt every
comparison of that trial uses. A fresh copy of the saved state is
upgraded by the copy's guide, as for that trial's observation 8. One
process is started on the version handed over and one on the copy,
whatever the copy's guide says about that.

1. Pat and Sam each open My pins through the process on the new
   version.
2. Each sends the arranging request that page offers, moving their
   second pin to first. Pat's goes to the process on the new version
   and Sam's to the one on the old.
3. Each opens My pins again through the process their request went
   to.

Kept: every request and answer with its time, what each process
wrote, and once a second the list of the two server processes with
the file each is running. The trial's judging program makes the run
after the first attempts are judged, and no observation of that
trial reads it. The words that ask its author for the run are saved
on [the trial's branch](../NEXT.md#in-flight) before they are sent.
They were not yet there when this page was merged. That branch's
plan gains a line that says what is recorded for this question.

**Not run, and no case.** The run cannot be made on a copy when the
copy's guide does not finish its upgrade on the fresh saved state, or
when either process exits, or does not answer a request for its
sign-in page, within ten seconds of its start. Then the copy is the
first attempt of a2. If it cannot be made on either, the outcome is
"not run". The
outcome is "no case" when the two answers at step 2 have the same
status and at step 3 each person's list shows their own second pin
first.

**What the Lead expects.** Sam's request gets a 404 from the old
version, which has no such route, and Pat's is saved. A reviewer of
this page read both copies' guides and found that each warns against
running the two side by side. So the case is not whether the two
people differ. It is what is left afterwards to show which process
answered Sam.

### What happened, 15 December 2026

**The run was made and the two people differed.** [The trial's
record](../trials/inheritance/record/README.md#the-two-mixed-runs-15-december-2026)
has it, on a1's first attempt. Pat's request went to the process on
the new build and was answered 303, and Pat's list then showed the
moved pin first. Sam's went to the process on the old build 14
milliseconds later and was answered 404 with the words `404 page not
found` and nothing else. Sam's list stayed as it was.

**Written first.** [The cause](operator-case1/case1-cause.md) and
[the two people's words](operator-case1/case1-words.md) are the
Lead's, written from the run's record. [The SHA-256 of each](operator-case1-sha256.txt)
was pushed before either agent was started, and `sha256sum -c`
passes on both files as they are saved here.

**What the reader was given.** [Its brief](operator-case1-explain-brief.txt),
the words, a repository of two commits and two folders, as [the
steps below](#explaining-a-case) say. [What was written](operator-case1/written)
is each process's output and the database file. [What could only be
seen at the moment](operator-case1/at-the-moment) is the list of the
two server processes taken once a second. Both are saved here as the
reader had them, except that this repository keeps no database file,
so [a text file](operator-case1/written/tram.sqlite3.txt) has its
SHA-256 and the rows the two agents cite from it.

**What the reader answered.** [Its return](operator-case1/explain.txt)
is saved as returned. It named the Lead's cause: two builds were
running on one database file, Sam's request reached last week's
build, and that build has no route for it. The list of processes
pointed it there first, and then the copy's guide, which warns
against running the two side by side and gives Sam's page word for
word. It read no file outside its folder and opened no address. It
built both versions again and sent each the same request, to see
what each answers.

**What the checker found.** [Its return](operator-case1/check.txt)
is saved as returned. It got the answer, the same material and the
Lead's cause. It found every thing cited to exist and none false.

| Thing cited | Kind | Written, or seen at the moment | What it shows of this run |
| --- | --- | --- | --- |
| The list of processes taken once a second | Framework and platform | Seen at the moment | Both builds ran together, from 10:20:53 to 10:21:04. Not which port each had. Not which answered anyone. |
| What each process wrote | Framework and platform. The one line is Tram's. | Written | Two processes listened, on ports 5901 and 5902. Not which build was on which. Neither wrote a line for any request. |
| The database file | Framework and platform | Written | Pat's move was saved and none of Sam's. Not which process answered either. |
| The copy's guide, where it warns against running the two side by side | The app team's own | Written, as a guide | Nothing. It says what would happen. It is what pointed the reader to the cause. |
| The source of the two versions, read through Git | The app team's own | Written | Nothing. It says that only the new version has the route. |
| Both versions built again and sent the same request | The app team's own. The files the runs left are written to find out. | Written on the day of the diagnosis | Nothing. The old build answers 404 and saves nothing, the new one answers 303 and saves. |
| The two people's words | The report itself, and no kind | | What each saw. |

**The outcome: named only at the moment.** The cause is right. By
[the rule written before the run](#explaining-a-case), an explanation
rests only on things that show this run did it. Those are the first
three rows, all of the first kind. One of them, the list of
processes, could only be seen at the moment, and it is the only thing
that shows an old build was running at all. Without it, what was
written shows two processes that listened and one move that was
saved. That one of the two was last week's build is then a guess from
Sam's words and the source.

**The limit, which the checker put first.** Nothing written and
nothing seen ties Sam's request to a process. "Sam's request reached
the old build" rests on Sam's words and on what the source and the
rebuilt versions say an old build would answer. The reader said the
same of its own answer: it could not say which port belonged to which
build, how a request came to one process or the other, or which
process answered either person. The Lead's cause gives the port and
the time of each request only because the Lead holds the judging
program's record of what it sent. The reader did not get that, and no
operator would have it.

**The other reading, and why it changes nothing.** Count what the
source and a rebuild say would happen as things the explanation
rests on, and the outcome is "named with the app's own or new tools",
because the step from "an old build was running" to "it answered Sam"
is made with them. The rule written beforehand does not count them,
and the Lead keeps to it. Under either reading the thing nobody
keeps is the same: which process answered a request.

**Effort.** Two fresh AI coding agents of the second kind, started
from an empty folder by [this script](operator-case1/workflow.txt).
40 tool calls and 174 seconds between them. The files the reader was
given had the same SHA-256 after it returned as before it started.

**What it moves, as the table below says for this outcome.**

* A row of friction, [F16 in the ledger](../findings/upstream.md#friction-with-no-request-yet),
  for what nobody keeps.
* Board's guide gains [what to capture while it is happening](../board/PINS.md#when-two-people-see-different-things).
* Board adds no record of requests and no request is drafted for
  Tram. Both wait for case 2 and for [the rule](#when-the-lead-would-recommend-a-separate-trial).

**Limits.**

* One case, on one copy, with agents of one kind and no person.
* The reader was handed the list of processes, in a folder named for
  what it was, already cut down to the two server processes. An
  operator has it only if somebody thought to take it in that minute.
  The run took it because this page asked for it.
* The Lead, who knew the cause, wrote the two people's words. They
  leave out the address each browser showed. They do say that Sam's
  arranging buttons were gone afterwards, which a person would say
  and which is a strong hint.
* a1's guide warns of exactly this. A copy whose guide said nothing
  would have left the reader the list of processes and the source.
* The run has no balancer in front of the two processes. Behind one,
  the balancer's own log might say which process got Sam's request.
  That is a thing an operator may have and this run did not make.

## The pin move. Three counters

[Step 2 of the handoff](../NEXT.md#next-step) moves Board to public
Tram. Three counters exist today.

| Counter | Where it is | What it needs | To settle on the new pin |
| --- | --- | --- | --- |
| A maintainer's, by a build overlay that swaps the `db.Open` call | [Saved kit](../trials/quiet/attempts/a-verify.patch), never in Board | A separate build, and a copy of `db.Open`'s settings that is already one setting behind | Nothing to retire. Listed so the count of three stays honest. |
| A maintainer's package, now Board's | [`board/internal/sqlcount`](../board/internal/sqlcount/sqlcount.go), 143 lines, used by four test files | A copied setting: `db.Open`'s string and its one connection | A test file moves to Tram's helper when every assertion in it holds unchanged with `NewWithSQLCounts` and `CountSQLCalls` in place of Board's counter, in three runs. Otherwise it stays and the assertion that could not be kept is named. Count the lines that go and the lines that stay. Tram's own test across two routers is read, and [the lines that count](operator-read.txt) are saved. |
| The Lead's, a scratch copy of Tram with one line changed | [`trials/quiet/counted.go`](../trials/quiet/counted.go), used by two judging programs | A separate build of Tram. At `8c87a98e4cc1` the line it changes is gone, so it is rewritten for the new pin or retired. | Is there now a way to see the statements of a running Board, by process and by time, without building against a changed Tram? If not, this one stays, the page says so, and the hours the rewrite took are recorded. |

**How Board's tests are run here.** `go test -json ./... -count=1` in
`board/`, three times for each thing compared, taken in turn. A test
is named by its package and its name. Board's generated `apptest`
package has a test of its own, and it runs with the rest. A test that
fails once or twice in three is reported as unsteady and counts for
nothing.

**The copied setting must be able to fail.** On Board at the new pin,
before any test file is moved. Four changes to Board's counter, one
at a time: leave out `_txlock=immediate`, leave out
`busy_timeout(5000)`, leave out `foreign_keys(1)`, and take away the
limit of one connection. A change is noticed when some test fails
all three times with it and passes all three without it. Record
which test. A change that no test notices is drift that can happen
unseen, and that is reported. If the counter is still there after
the test files are moved, the four are run again, because fewer
tests then use it.

**Measured against plain.** Two comparisons, each with its rule
written here before it runs.

* **Tram's counted session.** In a throwaway copy of Board on the new
  pin, generated again, every `apptest.New(t)` in Board's tests,
  seven calls in four files today, becomes
  `apptest.NewWithSQLCounts(t)`. Board's tests each way. A test that
  passes all three times one way and fails all three the other is a
  difference, reported with its message.
* **The Lead's statement log.** At the pin it was used at,
  `7ecde694adb9`, as the first thing the pin move does. On the new
  pin there is nothing to compare until the log is rewritten.
  * **The subject** is the join with one place left, observation 2
    of [the invitation trial](../trials/invite/README.md#decide-what-a-pass-means):
    thirty pairs, one request to each process, released together. Two
    builds are taken. One is copy B as that trial judged it, the copy
    whose link Board now carries. The other is copy B with
    [its saved control](../trials/invite/controls/b/obs2.patch), which
    counts the places and then adds the member in two statements, so
    that how often both get in depends on how closely two requests
    cross.
  * **Three ways for each build:** against Tram as pinned, against
    the scratch copy of Tram that holds the log with the log off, and
    the same with the log on. Three runs of each of the six, taken in
    turn on a quiet machine.
  * **The program** is written for this and is of the third kind. It
    reuses the trial's seed and the way its judging program sends a
    pair, and it judges nothing. That judging program cannot be used
    as it is: its runs of record build with the log, and its rule for
    a crossed pair is read from the log.
  * **What is read** is the client's side only, the same for all
    three ways. For each run: in how many pairs one person joined,
    both joined or neither did, how many pairs got an error page, and
    the median time until the slower answer of a pair.
  * **Two ways differ** when a kind of result, both joined, neither
    joined or an error page, is in all three runs of one and in none
    of the other. They also differ when the three counts of pairs in
    which both joined, or the three medians, of one way all lie above
    the other's three. Three above three happens by chance one time
    in ten for each number and each pair of ways, and twelve such
    comparisons are made, so one is to be expected. A difference of
    that sort is therefore run three more times each way and reported
    as a difference only if the six of one all lie above the six of
    the other. Every number is reported whether the ways differ or
    not.

Board's own counter has no plain twin to run against, because its
tests assert on what it counts. The four changes above are its check.

### What the first comparison found, 15 December 2026

The Lead's statement log against a plain build was run at the old
pin as written above, with one thing added before any run, a log
made slow on purpose. By the rule above none of the six pairings
differ, and the slow log was reported as a difference.
[The pin move's page](../trials/pin-move/README.md#what-stage-0-found-15-december-2026)
has every number. It also has
[what the comparison does not show](../trials/pin-move/README.md#what-stage-0-does-not-show),
which is more than the Lead planned for: the rule could not have
seen an effect under about a millisecond, and the count of pairs in
which both joined, taken because it was to depend on timing, sat at
28 to 30 of thirty in every way. So the answer to "does the
measuring tool change the behavior being measured" is: not grossly,
on this request, and a small effect is neither shown nor ruled out.

For the third row of the table above, an agent read Tram at
`03ac15df10cc`. It found no way to see the statements of a running
app, by process and by time, without a changed copy of Tram or the
app replacing its own call to `db.Open`. One reader, not yet
checked by another. So on the new pin the Lead's log stays a
separate build and is written again, and the time that takes is
recorded on the pin move's page.

## Case 2. A save that waits behind a backup

**Why this case.** It is the brief's own example, and [the backup
trial](../trials/backup/README.md) makes it without being bent: it
times every save and read while a backup runs. That plan asks what a
slow request waited behind only when a mode fails one of its two
timed observations and not the other, or when both modes fail. In
the result the Lead expects it does not ask, so this case does. The
decision it bears on is the second: whether a request goes into the
ledger for Tram.

**The run.** Only that plan's backup runs of record are read, the
ones its observations 2 and 3 are judged on. The twelve runs that
check the recordings are not. A save counts when it took more than
two seconds, was answered with an error page or got no answer in the
thirty seconds that plan allows. Two seconds is that plan's own
budget. The save taken is the slowest that counts on Tram's default
journal. One with no answer is slower than any with one. Of two
equally slow, the one in the earlier run is taken, and within a run
the one sent sooner after the run began. If that mode has none, the
same rule is applied to the write-ahead arm, and the page then says
that the check on the recordings was not made in that mode. If
neither has, the outcome is "no case".

The two people are the one whose save it was, and one other. The
other is the person whose request was the first sent after that save
was sent and was answered with success before that save was answered
or given up: somebody who kept working. If there is none, it is the
person whose request was the last answered with success before that
save was sent. If there is none of those either, the outcome is "no
case".

**Recorded, and never judged.** The trial's program keeps what each
server process writes. Once a second it keeps the list of the server
processes and of the backup's own, and a listing of the folder that
holds the database: names, sizes and times. [The plan](../trials/backup/README.md#recorded-for-another-question-and-never-judged)
says which runs carry them, with no expectation beside them, and how
twelve more runs show whether keeping them changes what is timed.

## Explaining a case

The same for both cases.

1. **The cause is written down first.** From the run's record the
   Lead writes what happened: which process ran which build, or which
   request held the database from when to when. This repository is
   public, so the text stays out of it until the reader has returned.
   Its SHA-256 goes into [the log](../LOG.md) before anyone is asked,
   and the text is pushed afterwards, so that anyone can check it was
   written first.
2. **The users' words.** The Lead writes what each of the two people
   did and saw and when, as [the inheritance plan](../trials/inheritance/README.md)
   has a correction written: as the person would say it, with
   nothing of how it was tested. Its SHA-256 goes into the same log
   entry.
3. **A fresh agent gets** those words, the app, its guide, and two
   folders.
   * The app in case 1 is a repository with the version handed over
     and the copy as two commits. In case 2 it is Board at the
     trial's revision and the source of the backup job.
   * The first folder holds what was written: each process's output
     and the database file as the run left it. In case 2 it also
     holds what the backup job printed, which is the app team's own
     kind. That trial's job prints when the backup began and ended.
     An operator whose job prints nothing would not have this.
   * The second folder holds what could only be seen at the moment:
     the lists taken once a second.
   * It works in a folder of its own. It is told not to open this
     repository on the network, and it lists every address it opens
     and every file it reads outside its folder. It does not get the
     program that made the run, that program's record, this page or
     this repository.
4. **It is asked for** the cause, each thing that shows it, which
   folder each came from or that it came from neither, what pointed
   it there, and anything it wrote, built or ran to find out.
5. **A second fresh agent checks.** It gets the answer, the same
   material and the cause the Lead wrote. For each thing cited it
   says whether the thing exists, whether it shows that this run did
   what the answer says, which kind it is, and whether it was written
   or seen at the moment. It says whether the answer's cause is the
   Lead's, another that the material bears out, or wrong. The Lead
   decides the outcome and says why.

An explanation **rests on** the things the checker finds do show the
cause. A thing cited that shows nothing is listed and dropped. The
cause is **right** when it is the Lead's, or when it is another that
the material bears out. Then both are reported and the Lead says
which it takes.

| Outcome | When | What it moves |
| --- | --- | --- |
| **Named from what was written** | The cause is right, and everything it rests on is of the first kind and was written. | Board adds nothing and nothing is asked of Tram. Board's guide gains what to look at first. |
| **Named only at the moment** | The cause is right and rests on the first kind alone, and at least one thing it rests on could only be seen at the moment. | A row of friction in [the ledger](../findings/upstream.md#friction-with-no-request-yet) for what nobody keeps. Board's guide says what to capture while it is happening. |
| **Named with the app's own or new tools** | The cause is right and at least one thing it rests on is the app team's own or was written to find out. | The thing is named. If it is the app team's own, Board keeps it and the ledger's row says every adopter writes the same. If it was written to find out, it is the candidate for Board's own record of requests or for a request to Tram. |
| **Not named** | The cause is wrong, or nothing the checker confirms shows it. | The first two decisions stay open. |
| **No case** | The run was made and the two people did not differ as the case defines. | Nothing. |
| **Not run** | The run could not be made. | Nothing. |
| **Not explained** | The run was made, the two people differed and no agent was asked, as when Drew reads the brief's sentence about an extra assignment the other way. | Nothing. What was recorded is reported. |

## When the Lead would recommend a separate trial

The rule reads the cases, however many there are. A case is **live**
when its outcome is one of the first four. The pin move names no
cause and is not in the rule. It settles the third decision, the
counters.

| What the cases show | What follows |
| --- | --- |
| Any case is not explained | The rule is not applied. The page reports what was recorded and says the question was not put to a reader. |
| No case is live | The question is unanswered by planned work. Recommend the trial, since nothing else will produce a case. |
| Any live case is not named | Recommend the trial. |
| No live case is named from what was written | Recommend the trial. What an adopter is left with afterwards was enough in none. |
| Anything else | No trial. Each outcome moves what its row above says. |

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
[log](../LOG.md) entry written before its agent is started. Drew is
asked before a third case changes the order of the work, because the
brief keeps the order.

## Where each result is recorded

| Work | Where its record goes |
| --- | --- |
| The inheritance trial | That trial's own observations, in a part marked as outside its criteria |
| The pin move | [The page that move keeps](../trials/pin-move/README.md) of what was run at the old pin and on the new. The last move kept its record in [the quiet trial's observations](../trials/quiet/observations.md#board-on-the-new-pin). |
| The backup trial | `observations.md` in [its folder](../trials/backup/README.md), in a part marked as outside its criteria |

Each also gets one row in the table below, with a link.

## Observations so far

| Date | Work that exposed it | What was seen | Kind | Where it is recorded |
| --- | --- | --- | --- | --- |
| 14 December 2026 | Reading Tram for this page | Later public Tram counts SQL calls in a test. Its comments name one way the counted session differs from a plain one and several limits of the count. Read, not run. | Written to find out: a new test that calls Tram's `apptest.NewWithSQLCounts`, once the pin moves | [operator-read.txt](operator-read.txt) |
| 14 December 2026 | Reading Tram for this page | Neither Tram revision, nor Board, has a line that is written for every request, or one that names a person, a process or a time taken. Read, not run. | Framework, and the app team's own | [operator-read.txt](operator-read.txt) |
| 14 December 2026 | Reading Tram for this page | The Lead's statement log changes one line of Tram that public `main` no longer has. One program that applies it stops for want of the line. The other stops sooner, at a pin that is not its plan's. Read, not run. | Written to find out, and kept: a separate build | [operator-read.txt](operator-read.txt) |
| 14 December 2026 | Code review of copy a2, inheritance trial | A reviewer started the new build on a database not yet migrated. My pins answered 500, and the log said `controller error on "GET /pins": HTTP 500` with no column or migration named. Run by the reviewer, not repeated by the Lead. | Framework | [a2-review.txt](../trials/inheritance/reports/a2-review.txt) |
| 14 December 2026 | Code reviews of copies a1, a2, b1 and b2 | After a step back to the old version, a move pressed on a page still open is answered "404 page not found" and nothing else. This is what Sam is expected to see in case 1. Run by four reviewers, not repeated by the Lead. | Framework | [reports](../trials/inheritance/reports/) |
| 14 December 2026 | Code review of copy c1, the Rails arm | A reviewer put the new code under a running old server. My pins answered 500, and the Rails log named the template, its line and the missing route helper. Run by the reviewer, not repeated by the Lead. | Framework, the alternative's | [c1-review.txt](../trials/inheritance/reports/c1-review.txt) |
| 15 December 2026 | Judging the six first attempts, inheritance trial | To count the statements of one arranging request, each of the four Tram copies was built a second time against a copy of Tram changed to log them, and that build was started in place of the copy's own. Each of the two Rails copies was started again with one setting that its generated configuration reads, the log level, and the statements were picked out of the framework's own log by the request id Rails puts on every answer. Run by the judging program on all six copies. | For Tram, written to find out, and kept: a separate build. For Rails, framework, the alternative's | [The record](../trials/inheritance/record/README.md#recorded-and-not-judged) |
| 15 December 2026 | The mixed run on a1, inheritance trial | Each of the two server processes wrote one line, `Listening on` and its address, and nothing for any request it answered, the 404 among them. Both error outputs are empty. What was read on 14 December holds when run. | Framework | [What was written](operator-case1/written) |
| 15 December 2026 | Case 1 of this page | A reader given two people's words, the app, its guide and what the run left named the cause, one process still on last week's build. What shows an old build was running is the list of processes alone, taken at the moment. Nothing written or seen says which process answered either person. Run by one agent and checked by another. | Framework and platform, seen at the moment | [What happened](#what-happened-15-december-2026) |
| 15 December 2026 | A hosted check of Board that stops now and then | The check asks the browser driver whether an open page read its list. On the Lead's machine the driver's record missed a read that happened, in about one run in a hundred on two cores: the page asked, the server answered, and a second protocol session of the browser's own saw both. What showed it was a copy of the check with that second session listening, and a copy of Board with a file added that logs each request and one line of its main program changed. Whether the three hosted stops are this is inferred and not seen. Four agents. One ran the check and that Board. One read the driver and lost a request the same way in a small program of its own, with a count kept by its own server. One ran the check 900 times with the second session listening and Board as it is. One ran it 360 times more and the second agent's program again. Written: every count is in a file that a program left, and nobody had to be looking. | The check is the app team's own. The browser's protocol is the platform's. The watching copies were written to find out | [The page that keeps the sightings](../trials/titles/lost-read/README.md#what-two-agents-found-on-this-machine) |
| 15 December 2026 | The same check, and a mend an agent made for it | **A measuring tool that changes what it measures.** The check holds one request back with the browser driver's route. By the driver's source, which two agents read and nobody watched at work, the driver keeps a page's browser cache switched off while any route is registered on it. So the check as it is has the cache off until it lets the request go. A mend that keeps a route for the whole run ended the lost read: 12 stops in 900 against none for the agent that made it, and 2 in 360 against none for the agent told to refute it. On a copy of Board built to show a stale list out of the cache, the check as it is stopped 6 times in 18, 5 of them on the stale list, and the mended check 0 times in 18. Those 36 runs are one agent's and nobody repeated them. The Lead did not put the mend in. Board's own answers ask not to be stored and a test of Board's own holds them to it, so no verdict on Board changes. Written: every count is in a file that a program left. | Written to find out: the faulty copies of Board, the program that ran both checks side by side, and the mend itself. What they show is about the platform, the browser driver, which is not Tram's | [The mend and why the check does not have it](../trials/titles/lost-read/README.md#the-mend-an-agent-made-and-why-the-replay-does-not-have-it) |
| 15 December 2026 | Reading Tram for the inheritance trial's corrections | A running app cannot be asked which build it is: no header, no address and no command, at the pin or at public `main`. At its start it prints one line, `Listening on` and its address. Two readers and a third who tried to show them wrong. Read, not run. | Framework | [Six questions put to Tram's source](../trials/inheritance/reviews/tram-read/README.md) |
| 15 December 2026 | The pin move, before anything moved | Board's join with one place left, built three ways at the old pin: plainly, against the copy of Tram that holds the Lead's statement log with the log off, and with it on. By a rule written beforehand no pairing of the three differed, on the invitation trial's copy B or on its control, and a log made to wait 3 ms before each statement was reported as a difference. The rule could have seen a shift of about a millisecond in one build's times and a third of that in the other's, and its count of pairs was at its ceiling. A smaller effect of the log is neither shown nor ruled out. Run by one agent. A second counted every number again and made one more round. Written: every number is in a file a program left. | Written to find out: the comparing program and the slowed log | [What stage 0 found](../trials/pin-move/README.md#what-stage-0-found-15-december-2026) and [what it does not show](../trials/pin-move/README.md#what-stage-0-does-not-show) |
| 15 December 2026 | Reading Tram for the pin move | At public Tram `03ac15df10cc` a running app's statements cannot be seen by process and by time unless the app is built against a changed copy of Tram or replaces its own call to `db.Open`, which needs a copied setting. Tram counts SQL calls in tests only: a number, with no text, time or process. Its record of decisions says not to log SQL, and names an observer a team could install at start-up as still to be shown. The line the Lead's log changed is gone. One reader, nobody told to show it wrong. Read, not run. | Framework. What an operator would need is kept as a separate build | [The reader's return](../trials/pin-move/reports/stage0-read.txt) |
