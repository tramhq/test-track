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

## Stage 1, the move

One commit, as [the last move](../quiet/observations.md#board-on-the-new-pin)
made one. It holds `board/go.mod` and `board/go.sum`, the generated
files, the revision in `bin/try-tram`, and the pin's row in the
baselines. If a hand-written file of Board's has to change for the
app to build or its tests to pass, that change is a second commit
with its reason, and it is a finding. Board's own checks are the
ones the hosted job runs: module verification, the generation
check, the app's tests, `go vet`, and the waiting-job test.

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

## What is done so far

Nothing but the scout. Stage 0 was started at 19:52 UTC on 15
December 2026.
