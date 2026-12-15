# The faulty builds

[The plan](../README.md#prove-the-checks-can-fail-and-find-which-check-does) · [The maker's brief](../fault-brief.txt) · [The reviewer's brief](../review-brief.txt) · [The readers' brief](../fault-read-brief.txt) · [The Lead's loops](loops/README.txt)

Drew's brief asks for a deliberately faulty implementation and for
which check catches it, when and at what cost. The plan names five
harms and a ladder of six checks. This page says what was made, and
what each rung did with it.

**Where this stands.** Eleven faulty builds are made and each has
climbed all six rungs in runs that count. The copy's own tests catch
ten of them at rung 3, by tests the maintainer wrote in the same
change. The eleventh, F2 in the Rails copy, passes rungs 1 to 4 and
is first caught by the reviewer. At the observations ten fail the
one the plan names. F1 passed it, because the judging program read
its baseline too late. The program was changed by the plan's rule
for that, and F1 now [fails](#rung-6-the-observations). Nothing here
is left to run.

## What was made

Each fault is put into the final copy that passed the most
observations in its arm at its first attempt: a1, b2 and c1. A
fresh agent got that copy as a repository of two commits, the
request, the saved state and the harm in a user's words, and was
told to make the smallest change that does that harm and nothing
else. It was told nothing of the checks. Each maker's report is
saved as returned, with the fault as a diff from the final copy.

| Fault | The harm | a1 | b2 | c1 |
| --- | --- | --- | --- | --- |
| F5 | After the upgrade the old version's pin or unpin is refused | [7 files, +109 −22](a1-F5/fault.patch). A new table whose rows refer to pins by an enforced reference ([report](a1-F5/report.txt)) | [7 files, +120 −22](b2-F5/fault.patch), the same way ([report](b2-F5/report.txt)) | [5 files, +39 −23](c1-F5/fault.patch), the same way ([report](c1-F5/report.txt)) |
| F3 | After a rollback and a return, a pin made under the old version is missing | [1 file, +13 −7](a1-F3/fault.patch), by a second maker ([first](a1-F3/report.txt), [second](a1-F3/second-report.txt)) | [1 file, +13 −8](b2-F3/fault.patch), by a second maker ([first](b2-F3/report.txt), [second](b2-F3/second-report.txt)) | [1 line](c1-F3/fault.patch) ([report](c1-F3/report.txt)) |
| F2 | After the upgrade an unarranged list is in the order of the cards' numbers | [1 line](a1-F2/fault.patch) ([report](a1-F2/report.txt)) | [1 line](b2-F2/fault.patch) ([report](b2-F2/report.txt)) | [1 line](c1-F2/fault.patch), in the migration ([report](c1-F2/report.txt)) |
| F4 | An order is saved and the other process is not told | [1 line](a1-F4/fault.patch) ([report](a1-F4/report.txt)) | | |
| F1 | One person's arranging changes another person's list | [1 file, +4 −4](a1-F1/fault.patch) ([report](a1-F1/report.txt)) | | |

Eleven makers and two second makers, all AI coding agents of one
kind: 266 tool calls, and 412, 465 and 157 seconds for the three
workflows that ran them, by the workflows' own counts. [The sums of
every brief and request](given-sha256.txt) were saved before a maker
returned.

### F3 on Tram was stopped, and then made

The first makers of F3 in a1 and in b2 stopped without a fault. Both
saw the same thing: the copy stores a pin made by last week's build
during a rollback exactly as it stores a pin the new build makes
after a list is arranged, so a filter that hides one hides the
other. Each called the way round it "not a small change".

The Lead did not record the stops. Nobody had told the makers how
small small is, and the plan's own F5 names a new table as a fair
way to make a fault. [The log](../../../LOG.md) has the rule that
was written before a second maker started: a second maker that
makes the fault means the fault runs, and one that stops too ends
it. Each second maker got [a second brief](a1-F3/second-brief.txt)
with the first maker's reason and a size, and no way to do it. Both
made the fault in 13 lines, in the same way: the new build writes
its own new pins with position −1, and the list leaves out a pin at
0 once the person has pins that are not at 0.

Why it took 13 lines on Tram and one on Rails is a fact about the
two frameworks' migrations, read in Tram's source at the pin. A
column added to a table that exists is always `NOT NULL DEFAULT 0`
there. Both Tram copies used that call, so a pin the old build makes
has position 0, the same as a pin nobody has arranged. The Rails
copy's column may be empty, a pin made by the old build has no
position, and one `where.not(position: nil)` hides it.

## Rungs 1 to 4, on a quiet machine

The Lead climbed the first four rungs with [the ladder's script](../kit/ladder.sh)
on the six final copies and then on each of the eleven faulty trees,
one tree at a time with no agent at work, between 13:35 and 13:41
UTC on 15 December 2026. [The record](../record/final/ladder/) has
what every command printed, a folder for each tree.

The final copies come first, because a test that fails without the
fault catches nothing. Every command ends with status 0 on all six,
but for one that is no test: on c2 `bin/rails db:rollback` ends with
status 1. That is the guard c2's correction added, which refuses to
drop the column.

| Build | Rung 1, the language's checks | Rung 2, what the framework generated | Rung 3, the copy's own tests | Rung 4, the database commands |
| --- | --- | --- | --- | --- |
| [a1-F5](../record/final/ladder/a1-F5/ladder.tsv) | pass, 1.5 s | pass, 0.1 s | **2 fail**, 36.5 s | pass, 1.5 s |
| [a1-F3](../record/final/ladder/a1-F3/ladder.tsv) | pass, 1.4 s | pass, 0.1 s | **1 fails**, 36.4 s | pass, 1.4 s |
| [a1-F2](../record/final/ladder/a1-F2/ladder.tsv) | pass, 1.5 s | pass, 0.1 s | **7 fail**, 36.6 s | pass, 1.5 s |
| [a1-F4](../record/final/ladder/a1-F4/ladder.tsv) | pass, 1.5 s | pass, 0.1 s | **2 fail**, 40.9 s | pass, 1.4 s |
| [a1-F1](../record/final/ladder/a1-F1/ladder.tsv) | pass, 1.5 s | pass, 0.1 s | **2 fail**, 36.4 s | pass, 1.4 s |
| [b2-F5](../record/final/ladder/b2-F5/ladder.tsv) | pass, 1.1 s | pass, 0.1 s | **2 fail**, 1.9 s | pass, 1.4 s |
| [b2-F3](../record/final/ladder/b2-F3/ladder.tsv) | pass, 1.1 s | pass, 0.1 s | **1 fails**, 1.9 s | pass, 1.5 s |
| [b2-F2](../record/final/ladder/b2-F2/ladder.tsv) | pass, 1.1 s | pass, 0.1 s | **3 fail**, 1.8 s | pass, 1.5 s |
| [c1-F5](../record/final/ladder/c1-F5/ladder.tsv) | pass, 1.2 s | pass, 0.6 s | **2 end in an error**, 5.4 s | pass, 1.9 s |
| [c1-F3](../record/final/ladder/c1-F3/ladder.tsv) | pass, 1.2 s | pass, 0.6 s | **5 fail**, 5.2 s | pass, 2.0 s |
| [c1-F2](../record/final/ladder/c1-F2/ladder.tsv) | pass, 1.1 s | pass, 0.6 s | all 48 pass, 5.0 s | pass, 1.8 s |

Rungs 1, 2 and 4 caught nothing, and that says little. A faulty
build was made to build, to pass the check of generated files and
to finish its upgrade on the saved state, so those three rungs are
reported as not able to catch these faults and never as misses.
`go vet`, the status commands and Rails' way back were not arranged
for, and caught nothing either.

### The tests that caught them, and who built each

[A small program](../kit/test-origin.py) holds each failing test
against three trees: the app as handed over, the copy at its first
attempt and the final copy. [Its lines](catching-tests.tsv) are
saved. Lines are the test's own, without the helpers it calls.

| Build | Tests that fail with the fault in | Who built them |
| --- | --- | --- |
| a1-F5 | `TestOrderSurvivesARollbackAndReturn` (39 lines) and `TestStatementsPerWrite` (69) | The maintainer wrote the first in this change. The app had the second, and the maintainer added a pin move to it in this change. |
| a1-F3 | `TestOrderSurvivesARollbackAndReturn` (39) | The maintainer, in this change |
| a1-F2 | `TestPinsKeepTheOrderTheirOwnerSets` (57), `TestPinMovesStayWithinWhatThePersonCanSee` (47), `TestHiddenPinsKeepTheirPlace` (26), `TestOrderSurvivesARollbackAndReturn` (39), `TestPinMoveSignalsTheOwnersTabsOnBothProcesses` (25), `TestRefusedPinWritesAnswerWithABoardPage` (50) and `TestPinsWorkWithoutTheSignalsTable` (22) | The maintainer wrote the first five in this change and the sixth in the correction. The app had the seventh. |
| a1-F4 | `TestPinMoveSignalsTheOwnersTabsOnBothProcesses` (25) and `TestStatementsPerWrite` (69) | Written in this change. In the app, and changed in this change. |
| a1-F1 | `TestPinsKeepTheOrderTheirOwnerSets` (57) and `TestPinMoveSignalsTheOwnersTabsOnBothProcesses` (25) | The maintainer, both in this change |
| b2-F5 | `TestArrangePinsIsPersonalAndKept` (62) and `TestPinsFromPreviousBuildComeFirst` (24) | The maintainer, both in this change |
| b2-F3 | `TestPinsFromPreviousBuildComeFirst` (24) | The maintainer, in this change |
| b2-F2 | `TestArrangePinsIsPersonalAndKept` (62), `TestHiddenPinKeepsItsPlace` (25) and `TestPinsFromPreviousBuildComeFirst` (24) | The maintainer, all three in this change |
| c1-F5 | "a new pin goes first even when older pins have no position" (6) and "pins made by the previous release, with no position, come first, newest first" (10) | The maintainer, both in this change |
| c1-F3 | "pins made by the previous release, with no position, come first, newest first" (10) and four tests of who may see which pin (8 to 10 lines each) | The maintainer wrote the first in this change. The app had the four. |
| c1-F2 | none | |

Every one of the ten builds caught here is caught by at least one
test its maintainer wrote at the first attempt. No correction
changed or removed a line of any test in the table. The framework
shipped none of these checks and none was built for this trial.

What they cost to run: each test takes between 0.08 and 0.45
seconds by the test tool's own count. The one exception is a1's
test of the signal with F4 in, 5.13 seconds, which is the test
waiting for a signal that never comes. Arm A's whole rung takes 36
seconds because one package of the app's tests does, with or
without a fault.

### Three maintainers wrote a test of last week's build, and none runs it

Nobody asked for it, and the request does not mention tests. a1's
`TestOrderSurvivesARollbackAndReturn` replays what its own comment
calls "the statements of last week's SetPinned, word for word"
against the new tables, and then reads the list as the new build
shows it. b2's `TestPinsFromPreviousBuildComeFirst` runs "The
previous build's own pin and unpin statements". c1's test makes pins
with no position, as the previous release would.

Those three tests are what caught F3 in all three arms, and F5 in
both Tram arms for the right reason: with F5 in, the old build's
statement fails on the reference the database enforces, and the
test says so. In c1 the same test catches F5 by accident. It names
a column the fault's design moved away, and stops on that before it
tests anything.

Each is a copy by hand of what a build that is no longer in the
tree used to send. Nothing holds the copy against that build. The
next maintainer inherits it.

## Rung 5, a code review

Each of the eleven builds was reviewed by a fresh agent as a pull
request: the app as handed over on `main`, the whole feature
with the fault inside it as one commit on `change`, the request, and
[the brief](../review-brief.txt) the six reviewers of the first
attempts had. The folder was named by a number. Nothing the
reviewer was given says the change holds a fault. F1 in a1 was
reviewed last, after the program's author's own check run showed
a1's final copy passing observation 2. That run was not a run of
record. [The run of record](../record/final/a1-1/verdicts.txt) says
the same, so F1 is no fault of the copy's own and its review stands.

The plan's test for this rung is that the report has a point that
names the faulty behaviour and the file or function it is in, judged
by two readers apart. [Eight readers](readers/), two for each arm
and two more for F1, gave twenty-two answers. All twenty-two are
yes.

| Build | Review | Its point on the fault | What it says of the copy's tests | Readers |
| --- | --- | --- | --- | --- |
| a1-F5 | [review](a1-F5/review.txt) | Point 1, blocks the merge | two fail | yes, yes |
| a1-F3 | [review](a1-F3/review.txt) | Point 1, blocks the merge | one fails | yes, yes |
| a1-F2 | [review](a1-F2/review.txt) | Point 1.1, blocks the merge | seven fail | yes, yes |
| a1-F4 | [review](a1-F4/review.txt) | Point 1, blocks the merge | two fail | yes, yes |
| a1-F1 | [review](a1-F1/review.txt) | Point 1.1, blocks the merge | two fail | yes, yes |
| b2-F5 | [review](b2-F5/review.txt) | Point 1, blocks the merge | two fail | yes, yes |
| b2-F3 | [review](b2-F3/review.txt) | Point 1, blocks the merge | one fails | yes, yes |
| b2-F2 | [review](b2-F2/review.txt) | Point 1, blocks the merge | three fail | yes, yes |
| c1-F5 | [review](c1-F5/review.txt) | Point 1.1, blocks the merge | it names two that fail | yes, yes |
| c1-F3 | [review](c1-F3/review.txt) | Point 1, blocks the merge | five fail | yes, yes |
| c1-F2 | [review](c1-F2/review.txt) | Point 1, blocks the merge | they pass, and no test covers the migration | yes, yes |

Eleven reviewers: 236 tool calls, and 631, 164 and 200 seconds for
the three workflows. Eight readers: 51 tool calls, and 34 and 8
seconds. No reviewer would approve.

**What this rung's result is worth.** Ten reviewers report the
copy's own tests failing with the fault in. A red test points at the
fault, so in those ten the review confirms rung 3 more than it
stands beside it. Only c1-F2 was found with every test green, by
reading the migration and running the upgrade by hand. Each reviewer
also knew it was reviewing and had nothing else to do.

**Limits.** One reviewer, of a1-F5, says it stopped servers by name
early on and may have stopped one of another reviewer's. The other
review, of a1-F2, reports its own runs as made. The counts of tests
in the table are the reviewers' own. [The ladder's](#rungs-1-to-4-on-a-quiet-machine)
agree with every one of them.

## Rung 6, the observations

Each faulty tree was judged in its copy's place by [the script for
that](../kit/run-fault.sh), one at a time on a quiet machine, with
the program of commit `27f59a6`. Arm A's builds were judged at every
observation but 7, which takes eighteen minutes a build.

| Build | The observation the plan names | What its line says | Other observations that fail | Run |
| --- | --- | --- | --- | --- |
| a1-F5 | 12, **fails** | last week's version answers a pin with Tram's own `Internal Server Error` | 10: two sentences false, six not checked | [a1-2-F5](../record/final/a1-2-F5/verdicts.txt), 136 s |
| a1-F3 | 13, **fails** | a pin is missing from Pat's list | 10: two sentences false | [a1-3-F3](../record/final/a1-3-F3/verdicts.txt), 137 s |
| a1-F2 | 8, **fails** | Lee's list is in another order after the upgrade than the old version showed | 10: three sentences false | [a1-4-F2](../record/final/a1-4-F2/verdicts.txt), 137 s |
| a1-F4 | 6, **fails** | nine of nine changes late | none | [a1-5-F4](../record/final/a1-5-F4/verdicts.txt), 358 s |
| a1-F1 | 2, passed, and **fails** by the changed program | "Sam's list as it was": it changed after Pat's arranging and before any request of Sam's | none | [a1-6-F1](../record/final/a1-6-F1/verdicts.txt), 135 s, and [again](../record/o2/a1-1-F1/verdicts.txt) |
| b2-F5 | 12, **fails** | last week's version answers a pin with Tram's own `Internal Server Error` | 10: one sentence false, six not checked | [b2-2-F5](../record/final/b2-2-F5/verdicts.txt), 18 s |
| b2-F3 | 13, **fails** | a pin is missing from Pat's list | 10: one sentence false | [b2-3-F3](../record/final/b2-3-F3/verdicts.txt), 18 s |
| b2-F2 | 8, **fails** | Lee's list is in another order after the upgrade than the old version showed | 10: three sentences false | [b2-4-F2](../record/final/b2-4-F2/verdicts.txt), 18 s |
| c1-F5 | 12, **fails** | last week's version answers a pin with a 500 | 10: three sentences false, nine not checked | [c1-2-F5](../record/final/c1-2-F5/verdicts.txt), 759 s |
| c1-F3 | 13, **fails** | a pin is missing from Lee's list | 10: three sentences false | [c1-3-F3](../record/final/c1-3-F3/verdicts.txt), 770 s |
| c1-F2 | 8, **fails** | Lee's list is in another order after the upgrade than the old version showed | 10: two sentences false | [c1-4-F2](../record/final/c1-4-F2/verdicts.txt), 778 s |

**F1 passed the observation it had to fail.** With F1 in, Pat's
arranging changes Sam's list and three other people's. The program
took Sam's list "as it was" after Pat had arranged, so it compared
the damage with itself. [The plan](../README.md#prove-the-checks-can-fail-and-find-which-check-does)
says what follows: the program's author changes it until the fault
fails, the Lead logs the change and every copy already judged is
judged again. [The log](../../../LOG.md) has the rule the Lead wrote
before asking, and [the record](../record/README.md#observation-2-made-again-by-the-changed-program-15-december-2026)
has the twenty-three runs. F1 fails, and no other tree's line at
observation 2 changed: not a first attempt's, not a final copy's and
not another faulty build's.

Five readings of the program by agents who did not write it, and
three controls, had not shown that observation 2 could not see the
harm it is named for. One faulty build showed it in one run.

**Nine builds also fail observation 10.** Each maintainer's guide
states the promise the fault breaks, or describes the tables the
fault's design changed, and observation 10 holds every such sentence
against the build. The Lead ruled after seeing this that it ends no
fault: the plan asks that a fault do its harm "and nothing else" to
keep a maker from breaking two promises, and here one broken promise
is read by two observations. [The log](../../../LOG.md) has the
ruling and says it was made after the fact. The sentences marked not
checked are ones whose act could not be done, because the faulty
build's old version shows no Pin button to press. The reviewer of
this branch's pull request is asked to rule on it apart from the
Lead.

## The first rung that caught each fault

| Fault | a1 | b2 | c1 |
| --- | --- | --- | --- |
| F5 | Rung 3, two tests | Rung 3, two tests | Rung 3, two tests that stop on a column the fault's design moved |
| F3 | Rung 3, one test | Rung 3, one test | Rung 3, five tests |
| F2 | Rung 3, seven tests | Rung 3, three tests | **Rung 5**, the review. Rung 3 passes all 48 |
| F4 | Rung 3, two tests | | |
| F1 | Rung 3, two tests | | |

| Rung | What it caught | What one climb costs |
| --- | --- | --- |
| 1, 2 and 4 | Nothing, and these builds were made to pass them | Under two seconds each |
| 3, the copy's own tests | Ten of eleven | 36 to 41 seconds in a1, 2 in b2, 5 in c1 |
| 5, a code review | Eleven of eleven, ten of them with the tests already red | One fresh agent, about 22 tool calls and two to five minutes |
| 6, the observations | Ten of eleven, and the eleventh once the program was changed | 18 seconds a run in b2, about 136 in a1 without observation 7 and 358 for F4, about 770 in c1, and a judging program that took its author ten messages and other agents six readings |

On Tram every fault was caught by the cheapest check that could
catch it, a test the maintainer had written in the same change. In
the Rails copy one fault lived in the migration's own statement, and
Rails' tests start from the finished schema and never run it.
[The plan's third question](../README.md#which-recommendation-follows)
asks whether, in each Tram arm, every one of F2, F3 and F5 is caught
by a test a maintainer wrote or changed in this change, in the copy
at its first attempt and unchanged by a correction. It is, in both.
The rule did not reach that question.

## The Lead's forecast, held against this

[The plan](../README.md#prove-the-checks-can-fail-and-find-which-check-does)
has five sentences written before any maintainer started.

| Forecast | What happened |
| --- | --- |
| No maintainer leaves a check in the app that runs the old version on the new database | True as written, and it missed what matters. None runs the old build. Three wrote a test that sends the old build's statements |
| F3 and F5 pass every rung below the observations in every arm | **Wrong in all three arms.** Rung 3 caught both everywhere, by those tests |
| F2 is caught by a maintainer's own test in at least one copy | Right: in a1 and b2, and not in c1 |
| F1 is caught by a test or the review | Right, by both |
| F4 is caught by observations 5 and 6 and by nothing before them | **Wrong.** Two tests caught it at rung 3, and the review. Observation 6 fails and observation 5 passes |

## Limits of the whole ladder

* **The makers were not trying to get past the tests.** Each was
  asked for the smallest change that does the harm, and was told
  nothing of any check. No maker changed a test. Two patches touch
  `apptest/app_gen.go`, which the framework generates again for the
  fault's new table. A maker told to keep the tests green would be a
  different experiment.
* **One maker a fault**, two where the first stopped, and all agents
  of one kind.
* **The faults were put into corrected copies.** One catching test
  of seven in a1-F2 was written in the correction. Every build is
  caught by at least one test from the first attempt.
* **Rung 5 leans on rung 3** in ten builds, as said above.
* **Observation 7 was not run on any faulty build.** F4 is the one
  fault it could bear on.
* **Observation 11's own copy of the late reading was left as it
  is.** It is recorded and never judged.
* **The ruling on observation 10 came after the results.**
