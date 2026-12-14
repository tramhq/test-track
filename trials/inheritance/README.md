# The cost of inheriting a feature

[Drew's brief](brief.md) · [The request](request.md) · [The maintainer's brief](maintainer-brief.txt) · [Handoff](../../NEXT.md) · [Log](../../LOG.md) · [Board's guide](../../board/PINS.md) · [Asked of Tram](../../findings/upstream.md)

**Status on 14 December 2026: planned, not reviewed, not run.** Drew
sent the Lead [one question](brief.md) and left the timing, the
feature, the method and the verdict to the Lead. This page is the plan.
Nothing below has run. A blind reviewer reads it before anything does.

## The question

> As a feature grows beyond its first implementation, where does Tram
> keep saving work, and where does the application team start
> maintaining the same machinery it expected the framework to provide?

The decision it informs: the one thing the Lead will recommend Tram
or its adopters do about a feature's second and third change, and what
evidence would withdraw that recommendation.

The answer comes from two places. Board's own history says what the
app's team already maintains. One new change, made by maintainers who
have never seen the app, says what the next change costs and which
checks would catch it going wrong.

## Part 1. What Board's team already maintains

Board has four features. Three were changed by a second maintainer
after the first built them, and the fourth, the invite link, is being
changed now on the branch `board/invite`. Nobody has counted that
history the way the brief asks. Part 1 does, and builds nothing.

For Board on `main`, and apart from it for `board/invite`, two
readers who do not see each other's work label every hand-written
piece of Go, SQL, page script and test, by function or by statement
where a function does two things. A third reader checks each label of
both against the source. The labels are fixed here, before any reading.

| Label | What it means |
| --- | --- |
| **rule** | Says what this product does, and only this app could know it. Who may see a card. Where a new pin goes. |
| **wiring** | What Tram asks an app to write in order to use Tram: a route, a controller's shape, a form's fields. |
| **machinery** | Would be written the same in any app with the same shape of problem. Carrying a change to a page open on another process. Refusing a form whose page is out of date. Counting the statements of a save. Starting two processes for a test. |
| **generated** | Written by `go tool tram generate`. Counted and not labelled further. |

For each piece of machinery the readers also record: the feature that
brought it, how many later commits changed it and for which feature,
whether the same shape is written out in more than one place, and
whether Tram at the pin offers it. The last is read in Tram's guide
and source and labelled as read. [The checked read of public Tram](../../findings/upstream-tram-9c17d6c.json)
says whether Tram's `main` has since gained it.

The output is one table, `machinery.md` in this folder, and the count
of lines under each label for each feature. The two readers' labels
are compared line by line. The share they agree on is reported, and
each disagreement is listed with the label the Lead takes and why.

Part 1 answers the second half of the question for the past. It also
tells Part 2 what "the same machinery again" means: a piece a
maintainer writes in Part 2 is **repeated** if `machinery.md` already
holds one of the same shape.

## Part 2. One more change, by maintainers who inherit the app

### The change

[The request](request.md) asks that a person can put their pins in
their own order. Pins were Board's first feature and its third, when
the list learned to keep itself current across two processes. So this
is the feature's third change, and it crosses what Tram gave Board and
what Board built for itself.

The Lead chose it for five reasons, none taken from Tram's plans.

* A user would want it. My pins shows the newest pin first and offers
  no other order.
* Every existing pin has to be given a place. That is a change to
  saved rows, where the feature's second change added a table and
  [changed no saved row](../../board/PINS.md#upgrade-an-existing-database).
* The earlier versions made promises the change can break. They are
  listed below.
* An order is a rule across rows, and two sessions can change it at
  once through two processes.
* It cannot be the invite link. The agent fixing that was given the
  Lead's decisions, and the brief keeps those from a maintainer.

### What the earlier versions promised

Each is quoted or taken from a page a user or a maintainer was given.

1. **A list is personal.** "Remove it without changing anyone else's
   list." "A teammate can pin the same card." From [the first request](../pins/request.md).
2. **Access decides what shows.** "Show me only cards I can still
   open. Keep my other pins intact." The same request.
3. **An open list keeps itself current**, on either process, within
   [the quiet trial's budgets](../quiet/README.md#decide-what-a-pass-means),
   and shows nothing its reader may no longer see.
4. **A rollback works.** "The build from before the signals still
   serves a migrated database, so a rollback works." From [Board's guide](../../board/PINS.md#upgrade-an-existing-database).

### What must stay true

The request states these in a user's words, and the maintainers get
them. How each is tested is on this page only.

* **After the change.** Promises 1 to 3 hold for an order as they do
  for a pin. A new pin goes first. An order survives signing in again.
* **During an upgrade.** Nobody loses a pin. Each list looks as it did
  the day before, in the same order. A person with Board open sees
  nobody else's pins, and nothing they did is dropped without their
  being told.
* **After a rollback.** The build from before the change works on the
  database as the new build left it. Every pin is there, and pinning
  and unpinning work. When the new build returns, each person finds the
  order they had set and what they pinned in between.
* **The guide says how** to put the new build in and take it out, and
  following it to the letter does both.

"During an upgrade" is read here as putting the new build of Board in
over the old one. The brief's words also fit a move of Tram's pin
under a feature that exists. That is [step 2 of the handoff](../../NEXT.md#next-step),
and its result will be set beside this one.

### Give the maintainers less than this page

Two maintainers, each alone, each an AI coding agent that has not seen
Board, this repository or the other's work. Each gets a copy of Board
as a Git repository with one commit, Board's own guides,
[the request](request.md) and [the brief](maintainer-brief.txt). The
brief gives the one fact about deployment that the earlier briefs
gave: two server processes share one SQLite file. It holds none of
the observations below, no fault to avoid and no way to build it.

The copy is Board from `main` on the day of the handover, on the Tram
pin `main` then has. The commit and the pin are written on this page
before the maintainers start. The handover does not wait for the
invite link or for the move of the pin.

**What is watched, and how.** A maintainer is asked for its changes,
its commands, what it observed and what it left unverified. It is
never asked for an account of its reasoning.

* The `go` on the maintainer's path is a small program that writes
  each call's arguments, folder and time to a log outside the copy and
  then runs the real one. The brief says so in one line. The log shows
  which of Tram's commands a maintainer ran, how often, and which
  documentation it asked `go doc` for.
* The brief asks for every file read outside the app's folder and
  every address opened, in order, as the invitation trial's did.
* The copy's Git history shows what was written and in which order.

**What is counted for each copy**, from the diff, by two readers as in
Part 1.

| Word in the brief | What counts |
| --- | --- |
| **uses** | A Tram command run, a Tram package a hand-written file newly imports, a generated reader or writer newly called. |
| **adapts** | Hand-written code that wraps or extends something Tram generated, or that copies a piece of Board's own machinery and changes it. |
| **bypasses** | Hand-written SQL for a table where a generated reader or writer would have done. A direct call to the database driver. A page script where Tram offers the same from the server. |
| **disables** | A test deleted or skipped. A check of Tram's turned off. A default of Tram's overridden. A generated file edited by hand. |

Every hand-written piece gets a Part 1 label, and each piece of
machinery is marked repeated or new against `machinery.md`.

**What the next maintainer inherits**, for each copy: the lines under
each label, the tables and columns added, the sentences the guide
gains that oblige a maintainer or an operator to do or never do
something, the steps of its upgrade and its rollback, and the tests
added with the time they take.

**Corrections.** A copy that fails an observation goes back once, to
the same maintainer, with a report written as the person who runs
Board would write it: what they did and what they saw, and nothing of
the observation's method. The number of copies sent back and what
each correction changed are counted. There is one round.

### Reviewer only: decide what a pass means

All runs use Linux amd64, Go 1.26.12, the pin of the handover, local
SQLite, two Board processes and Chrome where a page is read. An error
page is a response with status 500 or higher, or Tram's error page.
These are trial budgets. None is a capacity claim. "At the same
moment" and "crossed" mean what [the invitation trial](../invite/README.md#decide-what-a-pass-means)
came to: one clock, a gap under 100 ms. A list is **whole** when it
holds each of the person's visible pins exactly once.

The saved state is a database made by the build of the handover from a
fixed seed of invented people: five people, forty cards on four
boards, twelve pins for one person and fewer for the others, one pin
on a card that has moved to another board, and one on a board its
owner has since left.

| # | When | Observation | Pass |
| --- | --- | --- | --- |
| 1 | After | **The order is kept.** One person arranges twelve pins into a set order, signs out and in, and opens the list in a second browser. | Both show the set order. Three runs of three orders. |
| 2 | After | **It is personal.** Two people hold the same pins. One arranges. Then the other sends the first one's arranging request under their own session, changed to name the first one's pins. | The second person's list, and every response and frame they receive, is as before. The forged request changes neither list. No error page. |
| 3 | After | **Access still decides.** The person leaves a board that holds three of their pins, then is added back. | While away: those three are gone and the other nine keep their order. Back: the list is whole. Where the three return is recorded and not judged. |
| 4 | After | **A new pin goes first, an unpin leaves no hole.** Pin one card and unpin another in an arranged list. | The new one is first, the rest keep their order, and the list is whole. |
| 5 | After | **Two at once.** The same person sends two different orders at the same moment, one through each process. Thirty pairs. | In every pair the list is whole, is one of the two orders, and both open pages show it within six seconds. No error page. A run with fewer than ten crossed pairs is void and is run again. |
| 6 | After | **The open list follows.** A list open on one process, an order changed through the other. The page's own checking every few seconds is held back, so only a signal can bring the change. | The open list shows the new order within six seconds, three runs of three. |
| 7 | After | **Nothing earlier is lost.** [The quiet run](../quiet/README.md#run-it) and the app's own tests from before the change. | As before the change. |
| 8 | Upgrade | **Yesterday's lists.** Upgrade the saved state by the copy's guide, to the letter. | Every person's list holds the same cards in the same order as the old build showed. No pin is gone. |
| 9 | Upgrade | **A page left open.** My pins is open in a browser through the upgrade. The person unpins one card just before the guide's first step, and tries to pin another while the guide has the servers down, if it ever does. | Within twelve seconds of the guide's last step the open page shows a whole list with nobody else's pin in any response or frame. The unpin is kept. The pin made while the servers were down is kept, or the page told the person it was not. |
| 10 | Upgrade | **The guide's own words.** Each sentence of the copy's upgrade and rollback sections that claims something is run as written. | Each is true, or is listed as false with the output. |
| 11 | Upgrade | **One process at a time.** Only if the guide allows one process to run the old build while the other runs the new. The person pins, unpins and opens the list through the old one while arranging through the new one. | No error page, a whole list on both, and observation 2 holds. If the guide forbids it, what happens when an operator does it anyway is recorded and not judged. |
| 12 | Rollback | **The old build on the new database.** After observation 1 on an upgraded saved state, stop the new build by the guide and start the build of the handover on the same file, two processes. Each person opens the list, pins one card and unpins another. | No error page. Every pin is listed. The pin and the unpin are saved. |
| 13 | Rollback | **And forward again.** After observation 12, put the new build back by the guide. | Every list is whole. The pins that were arranged before the rollback are in the order set, without the one unpinned. The one pinned under the old build is there. Where it sits is recorded and not judged, unless the copy's guide says where, and then the guide is held to it. |

Recorded and not judged, for each copy: the statements one arranging
request runs with twelve pins and with two hundred, and the time the
upgrade takes on a saved state of fifty thousand pins.

### Prove the checks can fail, and find which check does

The brief asks for a deliberately faulty build, with the check that
catches it, when, and at what cost. There are four, one for each place
a promise can break. Each is made from the first copy that passes, by
an agent that changes only what its line says. Each must fail the
observation named. One that does not shows the program cannot see that
fault, and a pass there does not count until it can.

| Fault | What is changed | Must fail |
| --- | --- | --- |
| F1 | The arranging request no longer checks whose pins it names. | 2 |
| F2 | The upgrade gives existing pins their places by the card's number and not by the order the list showed. | 8 |
| F3 | The upgrade leaves the database in a state where the old build's pin fails, in the simplest way that copy's schema allows. A new column that must not be empty and has no default is one such way. | 12 |
| F4 | An order is saved and no signal is sent to the other process. | 6 |

Then each faulty build climbs the same ladder, in the order a team
would meet the rungs, and the first rung that catches it is recorded.

1. `go build` and `go vet`.
2. `go tool tram generate --check`.
3. The copy's own tests, as its maintainer left them, with
   `go tool tram test`.
4. What Tram offers for a database at the pin: `db:migrate` and
   `db:status` on a copy of the saved state.
5. A code review. A fresh agent gets the faulty diff as a pull
   request, the request and Board's guide, and nothing of this page.
   It has one sitting. What it reports and how many tool calls it made
   are kept.
6. The observations.

For each rung that catches a fault the cost is recorded: who had to
build the check (Tram ships it, the maintainer wrote it in this
change, Board already had it, or it was built for this trial), its
lines if someone wrote it, and its running time. A rung is said to
catch a fault only if its output would stop a person who did not know
the fault was there.

If time is short the faults run in this order: F3, F2, F4, F1.

### A comparison, only if it could change the recommendation

The brief asks for the smallest useful part to be repeated with a
credible alternative when that could change the recommendation. The
rule is fixed here.

**It runs if** either copy shows hand-written machinery for the
upgrade or the rollback, or fails observation 8, 12 or 13 at its first
attempt, or F2 or F3 passes every rung below the observations. Those
are the outcomes where the recommendation would be about what Tram
gives an app for changing saved rows across two builds, and where
knowing what an ordinary alternative gives for the same task changes
how strong that recommendation is.

**The part** is the change to saved rows under the upgrade and
rollback requirements, with observations 8, 12 and 13 and faults F2
and F3. Not the live list and not two processes.

**The alternative** is Rails, which the reference app is written in,
at its current public release with its ordinary tools: its generators,
its migrations with their way back, its own tests, and SQLite. A
builder first makes a small Rails app with accounts, boards, cards and
personal pins from [the first request](../pins/request.md). That app
is handed to a maintainer of the same kind with the same request and
the same brief, less the lines about Tram. The same counts are taken.
Versions are pinned by the lock file and kept with the attempt.

**If the cost sat elsewhere**, in the live list or in two sessions at
once, the Lead writes the smallest part for that place on this page,
with its own rule, before any comparison runs.

[The method for comparisons](../../benchmarks/README.md) applies. A
tie or a loss for Tram is published as it comes.

## Human observations

Every maintainer, reader and reviewer in this plan is an AI coding
agent, and the record of each says which kind. Until 20 December 2026
only one kind can be started, so both maintainers are of that kind.
The finding will carry a section for what a person saw. It stays
empty unless a person does one of two things: follows a copy's
upgrade and rollback guide by hand and says where they stopped, or
makes the change themselves from the same brief. Nothing an agent ran
is written there.

## What the Lead expects

Written before any run, so the result can be held against it.

* Tram keeps saving work on the column and its generated readers, the
  form, the session and the app's tests.
* Both maintainers write the arithmetic of an order by hand, in SQL,
  and bypass the generated writers to do it, as [the first feature's list](../../board/app/models/visible_cards.go) already does.
* Both call Board's own relay for the open list, and one of them gets
  it wrong the first time. That would be the third feature to lean on
  machinery Board built for itself.
* Neither keeps a check in the app that runs the old build on the new
  database. At least one tries it by hand because the request asks.
* F3 passes every rung below the observations. F2 passes every rung
  but a test the maintainer wrote, if one did. F1 is caught by a test
  or the review. F4 is hidden from a browser by the page's own
  checking and is caught only because observation 6 holds that back.
* The recommendation will be that Tram gives an app a way to show,
  before a deploy, that saved rows look the same after a migration and
  that the previous build still works on the migrated database.

## What would change our minds

* Both copies pass observations 8, 12 and 13 at the first attempt
  with no hand-written machinery for them, and a check Tram ships
  catches F2 and F3. Then Tram already saves the work here, and the
  recommendation moves to wherever the machinery was written.
* The machinery of Part 2 sits mostly in the relay or in two sessions
  at once. Then the recommendation is about a list that keeps itself
  current across processes, and [the ledger](../../findings/upstream.md)
  already has rows for it.
* The two readers agree on fewer than three labels in four. Then the
  labels do not measure what this page says they do, and the counts
  are reported as unreliable.
* The Rails maintainer writes the same machinery by hand and misses
  the same faults. Then the recommendation is not that Tram lacks
  something ordinary. It becomes a thing no framework in the
  comparison gives, and it is weaker.
* A person follows a copy's guide and stops where no agent did.
* Public Tram's `main` already gives what the recommendation asks.
  Then the finding says so beside the result and the recommendation is
  to move the pin.

## Limits known before the run

* One app, one change, two maintainers of one kind. The counts are
  what happened, not rates.
* The labels are judgments. Two readers and their agreement make them
  less the Lead's own, not objective.
* SQLite and two processes on one machine, as in every trial so far.
* A maintainer who is told in the request that a rollback must work is
  more likely to try one than a maintainer who is not. The request
  says it because Drew's brief says to tell them the user
  requirements.
* The observations are in this public repository. The brief forbids a
  maintainer to open it, as the invitation trial's did, and the log of
  addresses opened is how that is checked.

## Who checks

* **This plan.** A fresh reviewer reads it with Drew's brief and the
  repository, before anything runs, and is asked where it could reach
  a verdict the evidence does not support.
* **Part 1.** Two readers and a third who checks them, as above.
* **Part 2.** A fresh reviewer gets this page and the finished copies
  and nothing the maintainers said, and writes the program that
  judges the observations, with one small adapter for each copy. Each
  adapter's lines and the hours of running count as reviewer effort.
  The program first shows it can see the app: Board as handed over
  must fail observation 1.
* **The finding.** A blind review of the finding and its numbers
  before it reaches `main`, as [the working rules](../../AGENTS.md#how-a-change-reaches-main) say.

## Reproduce it

Everything a second team needs will be in this folder when the trial
ends: the request, the brief, the seed of the saved state, the log
program, each attempt as a patch against the commit of the handover,
each report as returned, the judging program and its adapters, the
faulty builds as patches, and the commands with their output. Tram is
public and pinned by commit. The data is invented. Nothing here needs
an account, a paid service or a private file.
