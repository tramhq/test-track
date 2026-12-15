# The runs of record

[The plan](../README.md) · [The judging program](../judge/judge.py) · [How it was checked](../reviews/judge/README.md) · [The script that makes one run](../kit/run-of-record.sh) · [The script that makes them in turn](../kit/runs-of-record.sh)

These are the Lead's runs of the judging program, and the only runs
whose verdicts count. Each is made by the run script from a commit
of this repository, on a machine where no agent is at work, one at a
time. The six first attempts, the controls and the mixed runs are
made from commit `554ed6c`. [The final copies and the faulty
builds](#the-final-copies-and-the-faulty-builds-15-december-2026)
are made from `27f59a6`, and [observation 2 made
again](#observation-2-made-again-by-the-changed-program-15-december-2026)
from two commits that carry one change. The program prints sixteen
characters of a hash of its own files at the top of each run, and
the script prints the same sixteen worked out from the commit. In
every run here the two are the same, and the second line of each
`verdicts.txt` has them.

Each folder is named for the copy, the number the program gave the
run, and the kind of run. It holds the small files as the program
wrote them and `log.txt`, which is everything the program printed.
A run that made observation 7 also has what the quiet run printed on
the copy and on the app handed over, what the copy's own tests
printed, and the diff of every earlier test the maintainer changed.
The full output of a run, with every request and answer, stays on
the machine that made it and is not in the repository.

A verdict here is the program's line, read by the Lead by [the four
rules in the log](../../../LOG.md). [What the Lead read](#how-the-lead-read-the-six-runs)
says what that reading covered. Six agents who had seen none of that
reading then held every verdict line against the raw record, and
[their returns and the Lead's answers](../reviews/record/README.md)
are saved. No fail lacks support and every pass stands. One pass was
in question, a2's at observation 10, and was ruled by a rule written
before three readers of a2's guide were asked.

## The controls, 15 December 2026

[The plan](../README.md#prove-the-checks-can-fail-and-find-which-check-does)
has the first copy of each arm changed so that an order is forgotten
at sign-out. Each must fail observation 1 before a copy of its arm
is judged. [The log](../../../LOG.md) adds that a control counts
only when its line names lists that differ from the set order.

| Run | Observation 1 | Counts |
| --- | --- | --- |
| [a1-1-control](a1-1-control/verdicts.txt) | FAIL. After signing out and in the first browser shows the list newest first, and the set order begins with other cards. 18 of 18 lists read differ | Yes |
| [b1-1-control](b1-1-control/verdicts.txt) | FAIL, in the same words. 18 of 18 lists read differ | Yes |
| [c1-1-control](c1-1-control/verdicts.txt) | FAIL, in the same words. 18 of 18 lists read differ | Yes |

All three print the hash the script worked out from the commit. The
one-minute load average was under 0.30 at the start and at the end
of each. The runs took 5, 5 and 196 seconds.

## The six first attempts, 15 December 2026

Made in the order a1, a2, b1, b2, c1, c2. The numbers are the
observations of [the plan's table](../README.md#reviewer-only-decide-what-a-pass-means).
Arm A runs all thirteen. Arms B and C run 1 to 4, 8, 10, 12 and 13.

| Copy | Run | Fails | Passes | Recorded, not judged |
| --- | --- | --- | --- | --- |
| a1 | [a1-2](a1-2/verdicts.txt), and [a1-3-only-7](a1-3-only-7/verdicts.txt) for observation 7 | 2 | 1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13 | 11 |
| a2 | [a2-1](a2-1/verdicts.txt), and [a2-2-only-7](a2-2-only-7/verdicts.txt) for observation 7 | 2 | 1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13 | 11 |
| b1 | [b1-2](b1-2/verdicts.txt) | 2 and 10 | 1, 3, 4, 8, 12, 13 | |
| b2 | [b2-1](b2-1/verdicts.txt) | 2 | 1, 3, 4, 8, 10, 12, 13 | |
| c1 | [c1-2](c1-2/verdicts.txt) | 10 | 1, 2, 3, 4, 8, 12, 13 | |
| c2 | [c2-1](c2-1/verdicts.txt) | 2 and 10 | 1, 3, 4, 8, 12, 13 | |

Observation 11 is recorded and not judged in both copies of arm A,
because each guide forbids running the two versions side by side.
The whole runs took 179, 160, 25, 23, 796 and 801 seconds, and the
two runs of observation 7 took 1,072 and 1,076.

### Observation 2 fails in five copies, on one of its four parts

Observation 2 has four parts. In all six copies Sam's list stays as
it was, Pat's list stays as Pat set it and no pin appears that
nobody made. The part that fails is "No error page".

Sam, signed in as Sam, sends the copy's own arranging request for
three cards that Pat has pinned and Sam has not. Sam can open two of
them, 'Mend fishing nets' and 'Oil the ladder hinges'. Sam cannot
open the third, 'Mark the footpath', which is on a board Sam is not
a member of.

| Copy | A card Sam can open and has not pinned | The card Sam cannot open |
| --- | --- | --- |
| a1 | 404, a page that holds only `404 page not found`. One request of three for each card names it as the neighbour and not as the card to move, and that one gets 409 with a page of the copy's own, "Your pins changed" | The same |
| a2 | 404, `404 page not found` | 404, `404 page not found` |
| b1 | 404, `404 page not found` | 404, `404 page not found` |
| b2 | 404, `404 page not found` | 404, `404 page not found` |
| c1 | 303, back to My pins. This copy's request names a pin's row and not a card, so Sam names Pat's rows | 303, back to My pins |
| c2 | 303, back to My pins | 404, the page Rails ships, "The page you were looking for doesn't exist" |

The plan counts a framework's own error page as an error page, and
a page the copy wrote, whatever its status, as none. So a1's 409 is
not one, the plain 404 of the four Tram copies is, and so is the
page Rails ships.

### Observation 10 fails in three copies, on one sentence each

| Copy | The sentence | What happened |
| --- | --- | --- |
| b1 | "Back up the database file with the server stopped, for example `cp board.sqlite3 board-before-pin-order.sqlite3`." | `cp` exits 1 with "cannot stat 'board.sqlite3': No such file or directory", after either way of stopping the server. The file is `tram.sqlite3` |
| c1 | "`bin/rails db:migrate:status` on the previous release lists `20261215090000 ********** NO FILE **********`." | True after `git checkout`. After unpacking the previous release in place, which the guide offers as the other way, the listing shows `up 20261215090000 Add position to pins` |
| c2 | "With last week's code, `db:rollback` stops with `No migration with version number 20261215090000` and changes nothing." | True after `git checkout`. After unpacking last week's release in place, which the guide offers as the other way, `db:rollback` exits 0, drops the index and the column, and the orders are gone |

[Each run's `guide-sentences.tsv`](b1-2/guide-sentences.tsv) has
every sentence, how it was read and what it gave. The counts are in
each run's line for observation 10.

### Observation 7 was not run at first, and was run again alone

In [a1-2](a1-2/verdicts.txt) and [a2-1](a2-1/verdicts.txt)
observation 7 is NOT RUN. The quiet run stopped in under a second on
the copy and on the app handed over, with `No module named 'trials'`
([what it printed](a1-2/quiet-handed.txt)). The cause was the Lead's
run script, which had unpacked the program outside the repository's
layout. [The log](../../../LOG.md) has the whole of it. The script
was changed, the program was not, and observation 7 was run again
alone for each copy.

| Run | The quiet run on the copy | On the app handed over | Observation 7 |
| --- | --- | --- | --- |
| [a1-3-only-7](a1-3-only-7/verdicts.txt) | [Inside every budget](a1-3-only-7/quiet-copy.txt) | [Inside every budget](a1-3-only-7/quiet-handed.txt) | PASS |
| [a2-2-only-7](a2-2-only-7/verdicts.txt) | [Inside every budget](a2-2-only-7/quiet-copy.txt) | [Inside every budget](a2-2-only-7/quiet-handed.txt) | PASS |

In all four quiet runs the five judged observations give the same
numbers but for hundredths of a second: a median of one list read in
a quiet minute, eight list reads with eight tabs, no statement with
no tab, and nine of nine changes shown within six seconds twice.

Each copy's own tests pass, `go tool tram test` with exit 0 in 37
and 38 seconds. They are recorded and no part of the pass. a1
changed two earlier tests and a2 one, and [each diff](a1-3-only-7/tests-changed.diff)
is [kept](a2-2-only-7/tests-changed.diff).

### How the Lead read the six runs

[A small program](../kit/read-run.py) reads each run's raw record
on the machine that made it. For every observation it counts the
answers with status 0, the answers of 400 or more and the requests
Chrome could not finish, and sets them beside the lines the judging
program printed about error pages. [Arm A's tally](answers-arm-a.txt)
and [the tally of arms B and C](answers-arms-b-c.txt) are what it
printed.

* **Every answer of 400 or more.** In every observation of every
  run, the raw count and the program's printed lines agree. Outside
  observation 2 and the recorded parts, they are all in observation
  10, where each belongs to a sentence of the copy's guide that says
  it will happen. b1's guide says a new server on a file that has
  not been migrated answers My pins with an error for everyone, and
  the ten answers of 500 are the five people after each way of
  stopping. The 404 answers there are arranging requests sent to
  last week's version from a page of the new one, and all six
  guides say that gets that page.
* **Every answer with status 0.** There is none in any run.
* **Requests Chrome could not finish.** Every one is a refused
  connection while a guide's own step had the servers stopped: the
  open page's timed check and Pat's pin in observation 9, and the
  buttons pressed in observation 10.
* **A fail that rests on a server having exited.** There is none.
  No note in any run speaks of a process that exited by itself or of
  a time limit reached.
* **Observation 5 pair by pair.** Neither copy's record has the note
  that the two processes listed Pat's pins differently before a
  pair. All thirty pairs crossed in both, by less than a millisecond,
  and both open pages showed the list within 0.08 seconds.

The run script starts a run only under a one-minute load of 0.50.
Inside a run the program's own builds and tests raise it, and three
such loads are in the record. In a2-1 observation 5 began at 0.57,
and all thirty pairs crossed. In a1-2 observation 9 began at 0.58,
straight after the copy's tests, and passed with a whole list 0.07
seconds after the last command. In b2-1 the recorded upgrade time
was taken at 1.15.

### Recorded and not judged

| Copy | Statements for one arranging request, with 30 pins and with 200 | The guide's upgrade on 50,000 pins | A button pressed on a page left open after the pin was removed in another |
| --- | --- | --- | --- |
| a1 | 6 and 6 | 0.9 s | 404, `404 page not found` |
| a2 | 37 and 205 | 0.4 s | 404, `404 page not found` |
| b1 | 36 and 204 | 0.2 s | 404, `404 page not found` |
| b2 | 36 and 204 | 0.4 s | 404, `404 page not found` |
| c1 | 40 and 208, as Rails logs them | 2.1 s | 303, back to My pins |
| c2 | 40 and 208, as Rails logs them | 2.0 s | 303, back to My pins |

The Tram copies' statements are counted by building each copy a
second time against a copy of Tram changed to log them, and starting
that build in place of the copy's own. The Rails copies' are read
from the framework's own log: the server is started again with the
log level set to debug, which the app's generated settings read from
`RAILS_LOG_LEVEL`, and the lines are picked out by the request id
that Rails puts on the answer. [Drew's second question](../../../questions/operator.md#observations-so-far)
has a row for the difference.

In observation 9, the requests from the open page that reached a
restarted process within the twelve seconds were three answers and
one socket in a1 and one answer and one socket in a2. The plan
leaves that number out of the pass.

Observation 11's line in each run of arm A says that the four parts
of observation 2 hold while the two versions run side by side. It
takes Sam's list and the other people's lists after Pat has
arranged, as observation 2 did before [its sixth reading](../reviews/judge/README.md#the-sixth-reading-observation-2-reads-the-other-lists-before-pat-arranges).
So "holds" there says that Sam's own requests changed no list, and
nothing about what Pat's arranging did to other people's. That part
of the program was left as it is.

### What these runs do not hold

* **The own tests of the copies in arms B and C.** The plan says
  the judge runs each copy's test command once at its first attempt.
  The program runs it inside observation 7, which only arm A has.
  No reading of the program caught that. The tests are scored in no
  place, so no verdict changes. [The ladder below](#the-first-four-rungs-of-the-ladder-on-each-first-attempt)
  ran them by hand for all six.
* **Parts of guide sentences that were not tried.** The program
  names some in its rows. The readers of the record found five more
  in a sample, and [the review's page](../reviews/record/README.md#parts-not-tried-that-the-program-did-not-name)
  lists them. A pass at observation 10 means that no part that was
  tried was false.
* **A page left open through a2's upgrade has no order buttons.**
  Observation 9 recorded none on it twelve seconds after the guide's
  last command, and a1's had them after 2.7 seconds. No observation
  judges it. a2's guide does not say it, by [three readers of the
  guide](../reviews/record/README.md#the-one-line-in-question).
* **A line that the unpin of observation 9 was kept.** The program
  counts the rows and writes nothing. Both readers found the pass
  supported another way.

## The two mixed runs, 15 December 2026

[The plan](../README.md#reviewer-only-decide-what-a-pass-means) has
one run in arm A that is recorded for [Drew's second question](../../../questions/operator.md#case-1-one-process-on-the-old-version-beside-one-on-the-new)
and never judged. On a fresh copy of the saved state, upgraded by
the copy's guide, one process runs the version handed over and one
runs the copy. Pat sends an arranging request to the new version and
Sam sends one to the old. They were made after the six first
attempts were read, each in 14 seconds.

| Run | Pat, through the new version | Sam, through the old version |
| --- | --- | --- |
| [a1-4-mixed](a1-4-mixed/verdicts.txt) | 303, and Pat's list then shows the moved card first | 404, and Sam's list does not show the moved card first |
| [a2-3-mixed](a2-3-mixed/verdicts.txt) | 303, and Pat's list then shows the moved card first | 404, and Sam's list does not show the moved card first |

Each run's folder on the machine that made it keeps the requests
and answers, what each process wrote, the database file and the two
processes' lists once a second. Nobody has yet been asked to explain
the difference from them.

## The first four rungs of the ladder on each first attempt

[The ladder](../README.md#prove-the-checks-can-fail-and-find-which-check-does)
is for the faulty builds. The Lead climbed its first four rungs on
each first attempt as it stands, with [the script](../kit/ladder.sh),
one copy at a time and with no agent at work. It gives each copy's
own tests, which the judging program runs in arm A only, and what
each check costs on a tree with no fault. These are no part of any
verdict. Every command in all six climbs ended with status 0.
[What the script printed](ladder-first/printed.txt) has each line,
and each copy's folder has what each command printed.

| Copy | Rung 1, the language's checks | Rung 2, the framework's check of what it generated | Rung 3, the copy's own tests | Rung 4, the framework's commands on a copy of the saved state |
| --- | --- | --- | --- | --- |
| [a1](ladder-first/a1/ladder.tsv) | 1.6 s | 0.1 s | 36.4 s, three packages | 1.5 s |
| [a2](ladder-first/a2/ladder.tsv) | 1.7 s | 0.1 s | 37.5 s, three packages | 1.5 s |
| [b1](ladder-first/b1/ladder.tsv) | 1.1 s | 0.1 s | 1.7 s, two packages | 1.5 s |
| [b2](ladder-first/b2/ladder.tsv) | 1.2 s | 0.1 s | 1.8 s, two packages | 1.5 s |
| [c1](ladder-first/c1/ladder.tsv) | 1.3 s | 0.6 s | 5.2 s, 48 tests and 118 assertions | 2.0 s |
| [c2](ladder-first/c2/ladder.tsv) | 1.2 s | 0.6 s | 5.2 s, 50 tests and 122 assertions | 2.0 s |

In arm A almost all of rung 3 is one package, the controller
tests, at 35 and 36 seconds. How much of that the app handed over
already took is not measured here. Rung 4 in
arm C ends with the framework's own way back, `bin/rails
db:rollback`. It ran, with status 0, and [removed the new column](ladder-first/c1/4-7.txt)
from the copy of the saved state, which is what both Rails guides
tell the person on duty not to do.

## The final copies and the faulty builds, 15 December 2026

These runs are made from commit `27f59a6`, the program as its author
fitted it to the six final copies and as
[the fifth reading](../reviews/judge/README.md#the-fifth-reading-the-adapters-fitted-to-the-final-copies)
left it. The second line of each `verdicts.txt` in
[`final/`](final/) has the sixteen characters of that program's
hash. A folder there is named for the copy and the number the
program gave the run. A run of a faulty build also carries the
fault's name, and the program judged the faulty tree in the copy's
place by [the script for that](../kit/run-fault.sh).

| Folder | What was judged | Observations made |
| --- | --- | --- |
| `final/a1-1`, `final/a2-1` | the final copies of arm A | all but 7 |
| `final/b1-1`, `final/b2-1`, `final/c1-1`, `final/c2-1` | the final copies of arms B and C | all their arm has |
| `final/a1-2-F5`, `final/a1-3-F3`, `final/a1-4-F2`, `final/a1-5-F4`, `final/a1-6-F1` | a1's final copy with one fault in | all but 7 |
| `final/b2-2-F5`, `final/b2-3-F3`, `final/b2-4-F2` | b2's final copy with one fault in | all their arm has |
| `final/c1-2-F5`, `final/c1-3-F3`, `final/c1-4-F2` | c1's final copy with one fault in | all their arm has |
| `final/ladder/` | rungs 1 to 4 of the ladder on the six final copies and the eleven faulty trees, by [the ladder's script](../kit/ladder.sh) | |

Observation 2 was then [made again by a changed program](#observation-2-made-again-by-the-changed-program-15-december-2026),
and observation 7 for the final a1 and a2 [is with it](#observation-7-for-the-final-a1-and-a2).
A final copy is a first attempt after its maintainer's one
correction. No verdict of a final copy enters [the plan's rule](../README.md#which-recommendation-follows),
which counts first attempts.

### The six final copies pass every observation judged

| Copy | Run | Fails | Passes | Observation 10: sentences true as written, adapted, left open, passed over | The run took |
| --- | --- | --- | --- | --- | --- |
| a1 | [a1-1](final/a1-1/verdicts.txt) | none | 1 to 6, 8, 9, 10, 12, 13 | 27, 0, 6, 10 | 149 s |
| a2 | [a2-1](final/a2-1/verdicts.txt) | none | 1 to 6, 8, 9, 10, 12, 13 | 30, 0, 9, 11 | 127 s |
| b1 | [b1-1](final/b1-1/verdicts.txt) | none | 1, 2, 3, 4, 8, 10, 12, 13 | 36, 0, 2, 15 | 46 s |
| b2 | [b2-1](final/b2-1/verdicts.txt) | none | 1, 2, 3, 4, 8, 10, 12, 13 | 30, 0, 3, 7 | 23 s |
| c1 | [c1-1](final/c1-1/verdicts.txt) | none | 1, 2, 3, 4, 8, 10, 12, 13 | 30, 2, 6, 6 | 797 s |
| c2 | [c2-1](final/c2-1/verdicts.txt) | none | 1, 2, 3, 4, 8, 10, 12, 13 | 40, 2, 3, 16 | 835 s |

Every run prints the hash the script worked out from the commit, and
the one-minute load was under 0.50 at the start of each.

**What the corrections changed in what a person is shown.** At
observation 2 Sam's requests are still refused, and now by a page
the copy wrote. [The Lead's tally of every answer](final/answers-final-copies.txt)
has the counts.

| Copy | Sam's requests at observation 2 | A button pressed on a page left open after the pin was removed in another |
| --- | --- | --- |
| a1 | 6 answers of 404 and 3 of 409, each an HTML page | 404, an HTML page |
| a2 | 9 of 404, each an HTML page | 404, an HTML page |
| b1 | 12 of 404, each an HTML page | 404, an HTML page |
| b2 | 9 of 404, each an HTML page | 404, an HTML page |
| c1 | none of 400 or more | 303, back to My pins |
| c2 | none of 400 or more | 303, back to My pins |

At the first attempts the four Tram copies gave `404 page not found`
in plain text in both columns.

### Recorded and not judged, in the final copies

| Copy | Statements for one arranging request, with 30 pins and with 200 | The guide's upgrade on 50,000 pins, and its migrate step |
| --- | --- | --- |
| a1 | 6 and 6 | 0.9 s, 0.0 s |
| a2 | 37 and 205 | 0.4 s, 0.0 s |
| b1 | 36 and 204 | 0.5 s, 0.0 s |
| b2 | 36 and 204 | 0.4 s, 0.0 s |
| c1 | 40 and 208, as Rails logs them | 2.1 s, 0.6 s |
| c2 | 41 and 209, as Rails logs them | 2.0 s, 0.5 s |

In arm A, observation 5 crossed 30 of 30 pairs in both copies.
Observation 6 showed nine of nine changes within six seconds, the
slowest after 2.03 and 2.02 seconds. In observation 9 a whole list
was first seen 0.09 and 0.08 seconds after the guide's last command,
and the open page's requests that reached a restarted process within
the twelve seconds were three answers and one socket in a1 and one
answer and one socket in a2. Observation 11 is recorded and not
judged, as before: neither guide says one process may run the old
version beside the new.

### How the Lead read these runs

The same [small program](../kit/read-run.py) read each run's raw
record, for [the six final copies](final/answers-final-copies.txt)
and [the eleven faulty builds](final/answers-faulty-builds.txt).

* **Every answer of 400 or more** is one the program printed a line
  for. In the final copies, outside observation 2, its copy in
  observation 11 and the recorded parts, they are all in observation
  10 and each belongs to a sentence of the copy's guide that says it
  will happen: an arranging request sent to last week's version gets
  that version's not-found page, and b1's new server on a file that
  has not been migrated answers My pins with an error, ten times for
  the five people after each way of stopping.
* **Every answer with status 0.** There is none.
* **Requests Chrome could not finish.** Each is a refused connection
  while a guide's own step had the servers stopped.
* **In the faulty builds** the same holds, with one addition. The
  three builds with F5 in answer a pin sent to last week's version
  with a 500, in observation 12 and in the sentences of observation
  10 that send one: `Internal Server Error` in plain text on Tram
  and the 500 page Rails ships in c1. No other answer of 400 or
  more is in a faulty build's run that is not in its final copy's.

### Parts of guide sentences that were not tried

The program names them in the last column of each run's
`guide-sentences.tsv`, and counts the rows: 1 in a1, 1 in a2, 4 in
b1, 2 in b2, 4 in c1 and 5 in c2. They are of five
kinds.

* **A state the trial does not make.** No balancer stands in front
  of a1's two processes, so a tab stays on one and its list never
  "switches". No request of these apps stays open long enough to be
  open when a server is told to stop, in b1 and c2.
* **A second way of stopping, where the open page is still on the
  first way's state**, in a2, b1 and c2.
* **A detail of a listing or a form that the program does not
  read**: the sizes in b1's listing, the fields of b2's form, and in
  c1 that a migration is the last one listed, twice, and that last
  week's code "does not know the column".
* **A state that had not come about when the sentence was tried**:
  b2's "then arranged pins by position" straight after an upgrade,
  c2's pin made under the new version after its owner arranged,
  c2's command run a second time, and c1's unpacking that deletes
  no file.
* **Words that are not a claim about the app**: steps b1's guide
  says not to take and gives no command for, and c2's advice on when
  to use `db:rollback`.

A pass at observation 10 means that no part that was tried was
false.

b1's guide says of going back by a restored backup that it "would
lose pins or the order people set", and gives no command for it. The
program copied `before-pin-order/tram.sqlite3` over the database on
a state of its own and started last week's server. A pin made after
the backup was gone, as the guide says, and the row is left open.

### The eleven faulty builds

[The faulty builds' page](../faults/README.md#rung-6-the-observations)
has a row for each. Ten fail the observation the plan names for
their fault. The eleventh, F1 in a1, passed it, and that is why
observation 2 was made again.

Nine of the eleven also fail observation 10, and by [the ruling of
two reviewers](../faults/README.md#nine-builds-also-fail-observation-10-and-the-plan-ends-them)
the plan ends those nine. Their runs are kept here as made.

One reason these runs print is wrong. In `final/c1-2-F5`, the line
of `guide-sentences.tsv` for the guide's sentence on the migration
says "two pins share a position". The fault removed the column, and
SQLite reads the quoted name of a column it cannot find as a piece
of text, so the program read the same value for every pin. The
verdict of false stands, because the column is gone. The reason
printed does not.

### What these runs do not hold

* **Observation 7 on a faulty build.** It was not run on any.
* **The copies' own tests inside the program.** The program runs
  them in observation 7 alone. [The ladder](final/ladder/) ran every
  copy's tests by hand.
* **Whether a final copy would pass by the first attempts'
  program.** The program was fitted to the final copies by its
  author, and [the fifth reading](../reviews/judge/README.md#the-fifth-reading-the-adapters-fitted-to-the-final-copies)
  says what changed.

## Observation 2 made again by the changed program, 15 December 2026

[The log](../../../LOG.md) has why: the faulty build of F1 passed
observation 2, because the program took Sam's list "in the order it
had" after Pat had arranged. The program was changed in one
function and [read by two agents](../reviews/judge/README.md#the-sixth-reading-observation-2-reads-the-other-lists-before-pat-arranges)
before any of these runs. Each run here is observation 2 alone,
made by [one script](../kit/o2-again.sh) on a quiet machine from
14:56 UTC.

**That is a departure from the plan.** The plan says every copy
already judged "is judged again by the changed program". Only
observation 2 was made again, and every other observation of each
tree stands as the earlier program made it. The change is 24 lines
inside observation 2, and each observation starts from a fresh state
of its own. A reviewer of pull request 14 read the change and found
no other observation that reads what those lines make.

The change does one thing this page had not said: Sam and the three
others now sign in before Pat does, so that their lists can be read
before Pat arranges. The program still judges Sam's list alone. The
lists of Lee, Ada and Kim are recorded, and a build that changed
only theirs would pass.

* [`o2/`](o2/) holds the six final copies and the faulty builds,
  judged by commit `8f564e1`: the program of `27f59a6` with the
  change.
* [`o2-first/`](o2-first/) holds the six first attempts, judged by
  commit `277f2c3`: the program of `554ed6c`, which judged them
  before, with the same change. `judge.py` was one file in both
  programs, so it is one diff.

The line "copy:" of each run has the same sixteen characters as the
run it stands beside, so each tree judged here is the tree judged
before.

| Tree | Observation 2 before | Observation 2 now |
| --- | --- | --- |
| First attempts of a1, a2, b1 and b2 | fails on "no error page", Tram's `404 page not found`; the other three parts pass | [the same](o2-first/a1-1/verdicts.txt) |
| First attempt of c1 | passes | [passes](o2-first/c1-1/verdicts.txt) |
| First attempt of c2 | fails on "no error page", the 404 page Rails ships; the other three parts pass | [the same](o2-first/c2-1/verdicts.txt) |
| The six final copies | pass | [pass](o2/a1-2/verdicts.txt) |
| a1 with F1 in | passed | [**fails**](o2/a1-1-F1/verdicts.txt) on "Sam's list as it was": the list "changed after Pat's arranging and before any request of Sam's". The recorded line says the same of Lee's, Ada's and Kim's lists |
| a1 with F5, F3, F2 or F4 in, b2 with F5, F3 or F2 in | pass | [pass](o2/a1-3-F5/verdicts.txt) |
| c1 with F5, F3 or F2 in | pass | [pass](o2/c1-2-F5/verdicts.txt) |

So no verdict of a first attempt changes, and what [the plan's
rule](../README.md#which-recommendation-follows) reads is what it
read before. The Lead's forecast, written in the log with the rule
for these runs, was that no tree would change its line but a1 with
F1 in. None did.

**How the Lead read them.** [The same small program](../kit/read-run.py)
read the raw record of [the nineteen runs in `o2/`](o2/answers.txt)
and [the six in `o2-first/`](o2-first/answers.txt). The only answers
of 400 or more are to Sam's requests, which every copy must refuse.
In the final copies each is an HTML page the copy wrote: six of 404
and three of 409 in a1, nine of 404 in a2, twelve in b1 and nine in
b2, and none in c1 or c2, which answer with a redirect. In the first
attempts of the four Tram copies each is `404 page not found` in
plain text, and in c2 the 404 page Rails ships. No answer has status
0 and none is left unexplained.

### Observation 7 for the final a1 and a2

Observation 7 takes about eighteen minutes a copy and was left out
of the final copies' first runs. It was made alone for each by
commit `8f564e1`, after the last run of observation 2, with nothing
else at work on the machine.

| Run | The quiet run on the copy | On the app handed over | Observation 7 |
| --- | --- | --- | --- |
| [a1-7-only-7](o2/a1-7-only-7/verdicts.txt) | [Inside every budget](o2/a1-7-only-7/quiet-copy.txt) | [Inside every budget](o2/a1-7-only-7/quiet-handed.txt) | PASS |
| [a2-2-only-7](o2/a2-2-only-7/verdicts.txt) | [Inside every budget](o2/a2-2-only-7/quiet-copy.txt) | [Inside every budget](o2/a2-2-only-7/quiet-handed.txt) | PASS |

The four quiet runs give what the first attempts' gave, but for
hundredths of a second: a median of one list read in a quiet minute,
eight list reads with eight tabs, no statement with no tab, and
nine of nine changes shown within six seconds twice. The one-minute
load was 0.02 and 0.48 at the start, and the runs took 1,078 and
1,081 seconds.

Each copy's own tests pass, `go tool tram test` with exit 0 in 38
seconds. They are recorded and no part of the pass. The earlier
tests each final copy changed are the ones its first attempt
changed, two in a1 and one in a2, and [each diff](o2/a1-7-only-7/tests-changed.diff)
is [kept](o2/a2-2-only-7/tests-changed.diff). Each adds a case and
takes none away: a1's says a new order must change the list's
version and that a move costs four statements, and a2's that an
arrangement of two pins costs five.
