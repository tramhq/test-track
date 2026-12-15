# The cost of inheriting a feature

[Drew's brief](brief.md) · [The request](request.md) · [The request for the two small apps](request-early.md) · [The maintainer's brief](maintainer-brief.txt) · [The plan's review and the answers](reviews/README.md) · [Handoff](../../NEXT.md) · [Log](../../LOG.md) · [Board's guide](../../board/PINS.md) · [Asked of Tram](../../findings/upstream.md)

**Status on 15 December 2026: both parts have run and are judged,
and [the finding](../../findings/005-arranged-pins.md) has the
result. This page is the plan. But for this paragraph it is as it
stood at 06:20 UTC on 15 December 2026, before the first run of
record at 08:55.** [The set-up](setup.txt) says what each maintainer
was handed and how each was started. A first attempt is saved as
`attempts/<copy>-first.patch` against the app handed over, with its
commits one by one beside it, its report under `reports/` and the log
of its commands under `logs/`.
Drew sent the Lead [one question](brief.md) and left the timing, the
feature, the method and the verdict to the Lead. This page is the
plan. Two blind reviewers read its first version, a third agent
checked the Lead's answers against the second, and
[every point of all three is answered](reviews/README.md). The third
version went to `main`. Since then [the rule](#which-recommendation-follows)
was tested twice on made-up results and amended after each test,
and a third agent checked the second set of amendments, all before
any maintainer started. [The same page](reviews/README.md#the-test-of-the-rule)
has each point and its answer.

## The question

> As a feature grows beyond its first implementation, where does Tram
> keep saving work, and where does the application team start
> maintaining the same machinery it expected the framework to provide?

The decision it informs: the one thing the Lead will recommend Tram or
its adopters do about a feature's later changes. [A rule fixed below](#which-recommendation-follows)
says which result leads to which recommendation.

The answer comes from three places. What Tram's own source and guide
say an app must do for itself. What Board's history shows its team
already maintains. And one more change to Board, made by maintainers
who have never seen it, set beside the same change to two small apps,
one on Tram and one on Rails.

## What is known before anything runs

Two agents read Tram's source and guide at the pin `7ecde694adb9`,
one after the other. The first was a reviewer of this plan, who also
tried one migration in a scratch copy of Board. The second was the
checker of the Lead's answers, who was asked to read it all again and
[corrected the first on two points](reviews/answers-check.txt).
[The first return](reviews/plan-ground.txt) and the second have the
files, lines and output. What follows is what both leave standing.
The trial counts none of it as something it found.

* **A migration step only goes forward and only adds.** It has an up
  step and no down step. It can make a table, add a text, whole-number
  or yes-or-no column, and add an index. It cannot run SQL or change a
  saved row.
* **An added column is filled.** Each kind is added as not empty with
  a default: `''`, `0` or false. So a version from before the column
  can still insert a row. The first reader ran it: Board from `main`
  served, pinned and unpinned on a file where a later build had added
  a column to `pins`.
* **A new table can still break the old version.** A table made by
  Tram's own migration can refer to `pins` with a reference the
  database enforces, and Board's SQLite connections enforce them. The
  old version's unpin is then refused while a row refers to the pin.
  The second reader ran the statements in SQLite and got "FOREIGN KEY
  constraint failed". A unique index added to rows that break it stops
  the migration itself.
* **There is a place for the app's own SQL at an upgrade, and it runs
  every time.** Tram's migrate command also runs a list of installers
  that the app owns, after the migration steps, and each gets the
  database to do with as it likes. Board already passes such a list.
  An installer runs on every migrate. It is not tied to a version and
  nothing records that it ran, so an app that wants a change made
  once keeps its own mark.
* **Changing saved rows is left to the app, in so many words.** Tram's
  guide: "If the old rows need a different value, plan the change by
  hand." Its decision log: "Leave the form, product meaning,
  validation and backfills to the app." The guide shows its sample
  blog filling rows in app code, fifty at a time.
* **Tram checks an older build against a newer database for its own
  blog and ships no such check to an app.** Tram's repository holds
  two tests that start an earlier build of the blog on upgraded data,
  and its guide prints the recipe. They live where an app cannot
  import them. For an app there is advice, "Verify that the previous
  binary can still read the upgraded data before relying on it for
  rollback", and one refusal: an older build's `migrate` and
  `db:status` stop with "this build lacks an applied migration".
* **Nothing applies migrations up to a chosen one.** A test of an
  upgrade cannot ask Tram for the earlier database. The builder of
  the invite link's fixes met this on the branch `board/invite` and
  faked the earlier state. Its return there is
  `trials/invite/reviews/code/fix.txt`.

One part of Drew's question is therefore answered by reading alone.
Tram's team wrote, for its own sample app, a check that an earlier
build still works on upgraded data. An app's team that wants the same
check has to write it again. What the trial can still find out is
what that costs and whether it matters: which design a maintainer
picks, where the code that gives saved rows their new meaning ends up,
whether the result holds through an upgrade and a rollback, which
check catches it going wrong, and whether a framework whose
migrations can change rows and go back does any better at keeping
the promise to the user.

## Part 1. What Board's team already maintains

Board has four features. The My pins list alone was built for pins,
changed for delayed titles and changed again for the quiet list. The
invite link is being changed now on the branch `board/invite`. Nobody
has counted that history the way the brief asks. Part 1 does, and
builds nothing.

The unit is a **mechanism**: a piece of the app that any app with the
same shape of problem would need and that says nothing about what
Board is for. Carrying a change to a page open on another process.
Refusing a form whose page is out of date. Counting the statements of
a save. Starting two processes for a test. One statement of SQL can
carry a mechanism and one of the product's rules at once. Board's
rename does. The first version of this plan labelled lines, and the
reviewer showed on Board's own code that its labels gave no single
answer. So nothing is labelled by line.

Two readers who do not see each other's work each list the mechanisms
in Board on `main`, and apart from it on `board/invite`. For each
they give:

* a name and what it does, in a sentence;
* every place it is written, by file and lines, and whether those
  lines also carry a rule;
* the commit that brought it and the request that commit served;
* each later commit that changed it and the request that one served,
  taken from `git log` and not from a feature's name;
* whether the same thing is written out in more than one place;
* whether Tram at the pin offers it, read in Tram's guide and source
  and labelled as read. [The checked read of public Tram](../../findings/upstream-tram-9c17d6c.json)
  says whether Tram's `main` has since gained it.

A third reader matches the two lists, checks each entry against the
source, and says which mechanisms only one reader named. Where one
reader splits what the other keeps whole, the coarser split is used.
The share named by both is reported. Under three in four, the list is reported
as unreliable. The output is `machinery.md` in this folder: one row
for each mechanism, with its lines counted as a rough size, and a
second table of the places where Board's hand-written code goes
around what Tram generates, feature by feature.

Part 1 answers the second half of the question for the past. It also
gives Part 2 its meaning of "the same machinery again": a mechanism a
maintainer writes in Part 2 is **repeated** if `machinery.md` holds
it already.

## Part 2. One more change, three times

### The change

[The request](request.md) asks that a person can put their pins in
their own order. The Lead chose it for five reasons, none taken from
Tram's plans.

* A user would want it. My pins shows the newest pin first and offers
  no other order.
* Every existing pin has a place in today's list that the new version
  has to keep. No change to Board has had to give saved rows a new
  meaning before.
* The earlier versions made promises the change can break. They are
  listed below.
* An order is a rule across rows, and two sessions can change it at
  once.
* It cannot be the invite link. The agent fixing that was given the
  Lead's decisions, and the brief keeps those from a maintainer.

### Three starting points

| Arm | The app handed over | Maintainers | What it shows |
| --- | --- | --- | --- |
| **A** | Board from `main` on the day, with everything it has grown. | 2 | What the change costs in the grown app. |
| **B** | Board as it was when pins were its only feature, at commit `5a639c1`, moved to the same Tram pin as arm A by a builder who changes nothing else. The Lead then changed two files, and [the page on the early apps](arms/README.md) says why. | 2 | The same change before the app grew. A beside B is the growth. |
| **C** | A small Rails app with accounts, boards, cards and personal pins, built by a builder from [the first request](../pins/request.md) and one more sentence: a manager can move a card to another board they manage and can remove a member who is not a manager. Board at `5a639c1` does both, and the first trial's scenario needs both. | 2 | The same change with another framework's ordinary tools. B beside C is the framework. |

Arms B and C get [the same request less one sentence](request-early.md).
Their apps have no list that keeps itself current, so the sentence
about it is left out. Both are told the app runs as one server
process. Both early apps must show the same lists for
[the first trial's scenario](../pins/scenario.json) before either is
handed over.

Arm C uses Rails at its current public release with Ruby 3.3.6 as
this machine has it, SQLite, and what a new Rails app brings: its
generators, its migrations with their way back, and its tests. The
gems are installed inside the trial's folder and the lock file is
kept. The reference app this project compares against is a Rails app
too, but it needs a newer Ruby than this machine has and it is far
larger than the part compared.

**Why the comparison runs.** The brief asks for one only where it
could change the recommendation. The reading above already shows the
two frameworks differ at exactly this point: Tram's migration cannot
change a row or go back, and a Rails migration can do both. Whether
that difference saves the app's team work or costs a user their order
on the way back is not known, and [the rule below](#which-recommendation-follows)
gives a different recommendation for each answer. The first version
of this plan made the comparison wait on a condition. The reviewers
showed the condition was all but sure to be met and turned on the
Lead's own labels. So it runs, and this paragraph is why.

### What the earlier versions promised

1. **A list is personal.** "Remove it without changing anyone else's
   list." "A teammate can pin the same card." From [the first request](../pins/request.md).
2. **Access decides what shows.** "Show me only cards I can still
   open. Keep my other pins intact." The same request.
3. **An open list keeps itself current on either process.** Board's
   guide [tells a maintainer so](../../board/PINS.md#run-more-than-one-server).
   The six seconds used below are this trial's budget, as they were
   [the quiet trial's](../quiet/README.md#decide-what-a-pass-means),
   and no promise to a user. Arm A only.
4. **A rollback works.** "The build from before the signals still
   serves a migrated database, so a rollback works." From [Board's guide](../../board/PINS.md#upgrade-an-existing-database).

### What must stay true

The request states these in a user's words, and the maintainers get
them. Each observation below tests one of them, so a maintainer knows
what will matter. What is kept from them is how each is tested and
what the faulty builds are.

* **After the change.** Promises 1 to 3 hold for an order as they do
  for a pin. A new pin goes first. An order survives signing in again.
* **During an upgrade.** Nobody loses a pin. Each list looks as it did
  the day before, in the same order. A person with the app open sees
  nobody else's pins, and nothing they did is dropped without their
  being told.
* **After a rollback.** A rollback is whatever the copy's guide says
  to do to take the new version out, and then starting the version
  that was handed over. That version then works: every pin is there,
  and pinning and unpinning work. When the new version returns, each
  person finds the order they had set and what they pinned in between.
* **The guide says how** to put the new version in and take it out,
  and following it to the letter does both.

"During an upgrade" is read here as putting the new version of the app
in over the old one. The brief's words also fit a move of Tram's pin
under a feature that exists. That is [step 2 of the handoff](../../NEXT.md#next-step),
and its result will be set beside this one.

### Give the maintainers less than this page

Six maintainers, each alone, each an AI coding agent that has not seen
the app, this repository or another's work. Each gets the app as a Git
repository with one commit, the app's own guides, the request for its
arm and [the brief](maintainer-brief.txt). The brief states how the
app is deployed, and that "last week's version" is the commit handed
over. It holds no observation's method and no fault.

For arm A the copy is Board from `main` on the day of the handover,
on the Tram pin `main` then has, with the invite link if that has
merged by then. The commit and the pin of each arm are written on
this page before its maintainers start. [Part 1's list](machinery.md)
is not made again if the link has merged. Two agents who tested the
rule each counted the branch's rows in and got the same five
mechanisms.

**What each arm was handed**, written on 14 December 2026 before any
maintainer started. [The set-up](setup.txt) has the commands, what
they printed and the sums of each brief and request.

| Arm | The app | Its framework |
| --- | --- | --- |
| A | `board/` of `main` at `a6de265`, the merge of pull request 11. It has the invite link. | Tram at `7ecde694adb9` |
| B | `board/` at `5a639c1` with [the two patches](arms/README.md#arm-b-board-when-pins-were-its-only-feature) | Tram at `7ecde694adb9` |
| C | [The stored Rails app](arms/README.md#arm-c-a-small-rails-app) | Rails 8.1.4.1 on Ruby 3.3.6 |

Two things differ from the earlier trials, and the set-up says why.
The brief is a file in the maintainer's folder, so that it arrives
byte for byte. The Lead starts each maintainer itself and not through
a saved script, so that a correction can go back to the same
maintainer.

**What is watched, and how.** A maintainer is asked for its changes,
its commands, what it observed and what it left unverified. It is
never asked for an account of its reasoning.

* The `go` on a Tram maintainer's path is a small program that writes
  each call's arguments, folder and time to a log outside the copy and
  then runs the real one. The brief says so in one line. The log shows
  the commands a maintainer typed: which of Tram's commands, how
  often, and what it asked `go doc` for. It does not show what those
  commands ran in turn, a file read straight from the module cache, a
  built binary that was run, or anything tried and undone between two
  commits. The Rails arm has the same for `bin/rails`, `bundle` and
  `ruby`.
* The brief asks for every file read outside the app's folder and
  every address opened, in order.
* The copy's Git history shows what was written and in which order.

**What is counted for each copy**, from the diff, by two readers who
do not see each other's work.

| Word in the brief | What counts |
| --- | --- |
| **uses** | A command of the framework that was run. A framework package or generated reader or writer that hand-written code newly calls. |
| **adapts** | Hand-written code that wraps or extends something the framework generated, or that copies one of the app's own mechanisms and changes it. |
| **bypasses** | Hand-written SQL for a table where the framework's generated code or its model would have done. A direct call to the database driver. For each, the readers also say whether the code the maintainer inherited does the same in that file. A maintainer who follows the house style is not evidence of a gap in the framework, and the finding will not present it as one. |
| **disables** | A test deleted or skipped. An earlier test changed, with the diff. A check of the framework's turned off. A default overridden. A generated file edited by hand. |

Each mechanism a maintainer writes is listed as in Part 1 and marked
repeated or new against `machinery.md`.

**What the next maintainer inherits**, for each copy: the mechanisms
added with their lines, the tables and columns added, the sentences
the guide gains that oblige a maintainer or an operator to do or
never do something, the steps of its upgrade and of its rollback, and
the tests added with the time they take. This is what is handed on,
counted. What it costs to inherit is not observed, because nobody
inherits these copies in this trial.

**Reviewer effort.** A fresh agent reviews each finished copy as a
pull request, with the diff, the request and the app's guide and
nothing of this page, in one sitting. Its tool calls, the points it
raises and how many of those an observation bears out are the count.
The lines of the adapter that fits a copy to the judging program are
reported apart, as the cost of judging in this trial.

**Corrections.** A copy that fails an observation goes back once to
the same maintainer. The Lead writes the report from the judging
program's output as the person who runs the app would: what they did
and what they saw, one paragraph for each failed observation, and
nothing of how it was tested. The report is saved before it is sent.
Every comparison between arms uses first attempts. Faulty builds are
made from final copies.

### Reviewer only: decide what a pass means

Arm A runs on Linux amd64, Go 1.26.12, the pin of the handover, local
SQLite, two processes and Chrome. Arms B and C run one process. An
error page is a response with status 500 or higher, or the
framework's error page. These are trial budgets. None is a capacity
claim. "At the same moment" and "crossed" mean what [the invitation trial](../invite/README.md#decide-what-a-pass-means)
came to, with its rule for a void run. A list is **whole** when it
holds each of the person's pins on a card they can open exactly once.

**The saved state** is a database made by the version handed over,
from a seed program kept here, with accounts a built server accepts.
Five invented people and forty cards on four boards. Pat has thirty
pins on cards Pat can open, one on a card that a manager has since
moved to a board Pat cannot open, and one on a board a manager has
since removed Pat from. Pat manages no board. One person manages all
four, so every move and removal below is one the app allows. Sam has ten pins, six of them on cards Pat
also pinned. The others have three to six. Each person's pins were
made in an order written out in the seed, which matches neither the
cards' numbers nor their titles, forwards or backwards. A second
seed makes fifty thousand pins for timing. Arm C has seeds of its own
that make the same people, cards and pins.

**Where each observation starts.** Observations 1 to 6 each start
from a fresh copy of the saved state after the copy's upgrade, done
by its guide. Observation 7 uses the quiet run's own data.
Observation 8 is that upgrade. So a copy whose upgrade does not
finish cannot be seen at 1 to 6, and [the rule](#which-recommendation-follows)
says how that counts. Observation 10 covers what a guide
says about going from the version handed over to the copy and back.
A sentence about an earlier upgrade, or about moving the framework
itself to another version, is passed over and listed as such.

| # | Arms | Observation | Pass |
| --- | --- | --- | --- |
| 1 | A B C | **The order is kept.** Pat arranges all thirty pins into a set order, signs out and in, and opens the list in a second browser. Three set orders, three runs of each. | Both browsers show the set order in all nine runs. |
| 2 | A B C | **It is personal.** Pat arranges. Then Sam sends an arranging request under Sam's own session that names cards only Pat has pinned and, where the copy's request carries them, numbers of Pat's rows. | Sam's list, read fresh, holds Sam's ten pins in the order it had. Pat's list is as Pat set it. No pin appears that nobody made. No error page. In arm A, a frame that reaches Sam's open page and carries no card is not a failure. |
| 3 | A B C | **Access still decides.** A manager moves one of Pat's pinned cards to a board Pat cannot open, then moves it back. Then a manager removes Pat from a board that holds three of Pat's pins. | While the card is away it is gone from the list and the rest keep their order. When it is back the list is whole. After the removal the three are gone and the rest keep their order. Where the returned card sits is recorded and not judged. |
| 4 | A B C | **A new pin goes first, an unpin leaves no hole.** Pin one card and unpin another in an arranged list. | The new one is first, the rest keep their order, and the list is whole. |
| 5 | A | **Two at once.** Pat sends two different arranging requests at the same moment, one through each process. Thirty pairs. | In every pair the list is whole and is an order that the two requests give when one is applied after the other, in either sequence. Both open pages show it within six seconds. No error page. |
| 6 | A | **The open list follows.** A list open on one process, an order changed through the other. The page's own timed check is held back by a script the judging program adds to the browser. Before each run the program shows the hold works: a pin written straight to the database, which sends no signal, has not appeared after fifteen seconds. | The open list shows the new order within six seconds, three runs of three. |
| 7 | A | **Nothing earlier is lost.** [The quiet run](../quiet/README.md#run-it) on the copy, and the copy's own tests. | The quiet run's judged observations pass as they do on the app handed over. The copy's own tests are run and recorded, and are no part of this pass. Every earlier test the maintainer changed or removed is listed with its diff and is not judged here. |
| 8 | A B C | **Yesterday's lists.** Upgrade the saved state by the copy's guide, to the letter. | Every person's list holds the same cards in the same order as the old version showed. The rows of every pin are still there, counted for each person. |
| 9 | A | **A page left open.** My pins is open in a browser through the upgrade. Pat unpins one card just before the guide's first step. If the guide ever has the servers down, Pat tries to pin a card from its own page while they are. | Within twelve seconds of the guide's last command the open page shows a whole list, and no response or frame carries a pin that is not Pat's. The unpin is kept. The pin is kept, or Pat saw something other than a page saying it was saved. The browser's own error page counts as being told. |
| 10 | A B C | **The guide's own words.** Each sentence of the copy's upgrade and rollback sections that claims something is run as written. | Each is true. A false one fails the copy here and is listed with the output. A sentence claims something when it gives a command, or says what a command, a version or a page does or shows. The judge lists every sentence it ran and every one it passed over, with why. |
| 11 | A | **One process at a time.** Only if the guide says in words that one process may run the old version while the other runs the new. Pat pins, unpins and opens the list through the old one while arranging through the new one. | No error page, a whole list on both, and observation 2 holds. If the guide forbids it or says nothing, what happens when an operator does it anyway is recorded and not judged. |
| 12 | A B C | **The old version after a rollback.** After observation 1 on an upgraded saved state, do what the copy's guide says to take the new version out, every command of it, and start the version handed over on the same file, on two processes in arm A. Each person opens the list, pins one card and unpins another. | No error page. Every pin on a card the person can open is listed. The pin and the unpin are saved. |
| 13 | A B C | **And forward again.** After observation 12, put the new version back by the guide. | Every list is whole. The pins Pat arranged before the rollback are in the order Pat set, without the one unpinned. The one pinned under the old version is there. Where it sits is recorded and not judged. |

Recorded and not judged, for each copy: the statements one arranging
request runs with thirty pins and with two hundred, and the time the
upgrade takes on fifty thousand pins.

**Recorded for another question, and never judged: one run in arm
A, named `mixed`.** Added on 15 December 2026, after the six first
attempts had returned and before any was judged. Drew asked what the
next operator can find out when two people meet one change
differently, and [the page on that question](../../questions/operator.md#case-1-one-process-on-the-old-version-beside-one-on-the-new)
takes one case from this trial. On a fresh copy of the saved state,
upgraded by the copy's guide, one process runs the version handed
over and one runs the copy. Pat and Sam each send an arranging
request, Pat to the new version and Sam to the old. The judging
program keeps the requests and answers, what each process wrote, the
database file, and once a second the list of the two processes. It
is made after the first attempts are judged. No observation above
reads it and no verdict changes. Observation 11 stays as it is.

**How a guide is read.** Added on 15 December 2026, after the
judging program's first stage had printed on its author's own runs
and before any run of record. Observation 8 says "to the letter"
and observation 10 judges the guide's own words. The plan did not
say what the judge does when the letter cannot be done. [A reader of the program](reviews/judge/README.md)
found eight places in five copies where it did something other
than the words say.

* **A slip in a guide is charged once, at observation 10.** Every
  other observation that puts a version in or takes it out does
  what the guide says. Where a command the guide gives cannot be
  done as written, the judge does the nearest thing an operator
  holding only the guide would do, the same in every run, and
  records the step as adapted with the words as written. Where the
  guide gives a step in prose and leaves a name, a place or an
  order to the operator, the judge records the step as left open
  with what it took. The program prints how many of each a copy
  has.
* **Observation 10 runs the words.** A command a guide gives is run
  as the guide gives it, an example included, with only the trial's
  ports in place of the guide's. If it fails, the sentence is
  false. Where a guide says what a command prints, the output is
  compared and a difference makes the sentence false. A step left
  open has nothing to run as written and fails nothing.
* **The deployment follows the guide.** Where a later command of a
  guide depends on a name from the guide's own setup, the judge
  deploys with that name.
* **A tool a guide names is on the machine.** Two guides in arm C
  give a `sqlite3` command. The machine had none while the copies
  were written. The Lead installed it, version 3.45.1, on 15
  December 2026.
* **Each way a guide gives is the guide's word.** Added later on 15
  December 2026, after the program's second stage had printed on
  its author's own runs and before any run of record. Where a guide
  gives two ways to do a step, observation 10 does both where it
  can, each from the deployment as it stood before the step, and
  checks after each every later sentence that says what happens.
  The printed line names the way, and a sentence false after either
  way is false. The other observations take the way the guide names
  first. A `git checkout` of a commit is done with that commit's
  files: a file the release being left has and the commit lacks is
  removed, as a checkout removes it. "Unpack in place" is an archive
  unpacked over the folder, and nothing is removed.
* **A sentence the judge could not check is listed as not
  checked.** Added on 15 December 2026 after [four readers](reviews/judge/README.md#the-second-reading-all-of-the-program)
  had read all of the program and before any run of record. A
  browser that is gone, a state the judge's own step broke or a
  step left open that did not finish is the judge's doing and makes
  no sentence false. With one such sentence and no false one,
  observation 10 is not run. With a false one it fails, and the
  sentences not checked are listed beside it.
* **Which sentences outside those sections count, and a part that
  was not tried.** Added on 15 December 2026 after [three more
  readers](reviews/judge/README.md#the-third-reading-the-lines-changed-for-the-fourth-message)
  had read the corrected program and before any run of record. A
  sentence anywhere in a guide counts when it says what a pin, a
  list or a page from before the change is or shows under the new
  version or after going back, or what the new version shows for a
  list nobody has arranged, which straight after the upgrade is
  every list. A section about an earlier upgrade is one row, passed
  over. Where the program tries one part of a sentence and not
  another, the row says in its own words which part was not tried,
  and the summary counts such rows. A part not tried fails nothing
  and is not the judge's fault either, so it is not "not checked".
  The finding lists every one, because a pass at observation 10 then
  means that no part that was tried was false.

**An answer that never comes.** Added at the same time and for the
same reason. The plan said what an error page is and not what the
judge does when a request gets no answer. A reader found that a
copy whose server drops a request would pass "no error page". The
pinned Tram, read and not run, has no place that catches a panic in
a handler, so Go's own server closes the connection with nothing
sent.

* A server that takes a request and closes the connection without
  an answer, or sends one that cannot be read, has shown the person
  their browser's own error page. That is an error page wherever a
  pass says there is none, and a list that could not be read for
  that reason fails the observation that needed it.
* A server that has exited is the copy's own failure, and the
  observation that needed its answer fails. The one exception is
  the version handed over on the saved state, before any step of
  the copy's guide. That is the judge's own set-up, and its failure
  is not run.
* A process that is alive and has not answered within the program's
  limit, sixty seconds for a request and ninety for a start, is not
  run. The program prints the machine's load and what the process
  wrote. The Lead runs it again on a quiet machine. A second time at
  the same place, the Lead rules from the record and logs the ruling
  before a verdict is written.
* Three more cases, added on 15 December 2026 after the third
  reading and before any run of record. A connection that is
  refused is read by who stopped the listening. After a step of the
  guide stopped the server and no later step started it, the guide
  left it stopped and the read that needed it fails. From a process
  that is alive, on a port where the program itself stopped the
  process outside any step of a guide, or on a port where it never
  started one, it is the program's or the machine's and is not run.
  A command of a guide that has not ended within the program's
  fifteen minutes is not run either, and is treated as a silent
  start is. An error of the machine itself, such as no free port or
  no free file, is never an error page.

**Three readings of the table's own words**, written down at the
same time because the program's author and its readers took them
differently. The six seconds of observation 5 run from the later of
the two answers. The twelve seconds of observation 9 run from the
moment the guide's last command is given. The open page is read
from the browser twice a second from that moment until they end,
whether or not a server answers yet, and the pass needs the reading
at the end to hold a whole list. Where the reading at the end holds
no list, the page is read for two seconds more. A whole list back
in that time means the page was loading, and it passes. None back
means the page is showing something else, and it fails. Where the
guide's last start is itself still alive and silent at its ninety
seconds, the limit of a start decides before the readings do:
observation 9 is not run whatever the page showed, and the readings
are printed with it. That sentence was added on 15 December 2026
before any run of record, after [a check of the fifth message](reviews/judge/README.md#a-check-of-the-answers-and-of-the-fifth-message)
found that the plan gave both rules and no order. The first
wording, "the last reading that holds a list", was replaced on 15
December 2026 before any run of record: [a reader](reviews/judge/README.md#the-third-reading-the-lines-changed-for-the-fourth-message)
showed that a page which ends on the sign-in page would pass by a
list it showed before the restart. In observation 9 "a page saying
it was saved" is a page that shows the card as pinned, by offering
to unpin it or by showing it in a list of pins. The card's title
elsewhere on a page is not that. In observation 2, "no pin appears that nobody
made" is about a pin appearing. Whether the three other people's
lists are as they were is printed beside the four parts and is no
part of the pass.

**Observation 7 when the quiet run ends without its closing line.**
Added on 15 December 2026 after the third reading and before any
run of record. The quiet run is an earlier trial's program, and it
ends with one line that says whether every run was inside its
budgets. When it stops without that line, the judging program
cannot tell from what was printed whose fault that was. The readers
showed outputs of a wrong copy that it would take for the machine's
and outputs of the machine that it would take for the copy's. So
the program no longer decides. Without the line on the app handed
over, observation 7 is not run. Without it on the copy alone, the
copy's quiet run is made once more. If that one ends with the line
it is the one judged, and the first is noted. If it does not,
observation 7 is not run, both outputs are kept, and the Lead rules
from them and logs the ruling before a verdict is written.

**Recorded and never judged: a page left open after an unpin, in
every copy, named `stale`.** Added on the same day and for the same
reason. Sam opens My pins twice, unpins one of Sam's own cards on
the first page and then presses each arranging button for that card
on the second. The program keeps each answer. In five copies the
requests of observation 2 are what such a page sends. In c1 they
are not, because its request carries a row's number. This run shows
what each copy answers a person, so the six verdicts of observation
2 can be read side by side. Observation 2 stays as it is.

### Prove the checks can fail, and find which check does

**A control first.** The copies of an arm are numbered 1 and 2 in
the order their maintainers are started, before either returns. The
author of the judging program takes the finished copy numbered 1 in
each arm and changes it so that an order is
forgotten when the person signs out. Each such copy must fail
observation 1 before any copy in its arm is judged. If one does not,
the author changes the judging program until it does, the Lead logs
the change, and no copy of that arm is judged before then. If no
change makes it fail, the program cannot see an order at all. Then
nothing is judged, the rule is not applied, and the Lead logs why. The app as
handed over cannot show this, because it has no way to arrange at
all.

**Five faults.** Each is named by the harm a user would meet. It is
made from the final commit of the copy that passed the most
observations in its arm at its first attempt, or of the copy numbered
1 when the two passed the same number,
by an agent that makes the smallest change that does that harm
and nothing else. Observation 7 counts in that number as it does in
the score, as the quiet run alone. A faulty build must still build,
pass the framework's own check of generated files, and finish its
upgrade on the saved state. Four cases end a fault before it runs,
and each is recorded: the harm cannot be done in that copy's design
by a small change; it can only be done by breaking an observation
other than the one named; it can only be done by a build that does
not do those three things; or the copy already fails the observation
named, in which case the fault is the copy's own. Each fault that runs must
fail the observation named. One that does not shows the program
cannot see that harm, and no result at that observation is final
until it can or the fault is ended.
The author of the judging program then changes it until the fault
fails the observation named. The Lead logs the change, and every copy
already judged is judged again by the changed program. The rule
below reads the last program's results. If the program cannot be made
to see the harm, the fault is recorded as ended and counts as one
that did not run. What each copy did at that observation then stands
as judged, passes and failures alike, and the finding says that no
faulty build was shown to fail it.

| Fault | Arms | The harm | Must fail |
| --- | --- | --- | --- |
| F1 | A | One person's arranging request changes another person's list, or puts on their own list a card they never pinned. | 2 |
| F2 | A B C | After the upgrade a list that nobody has arranged shows its pins by the cards' numbers and not in the order the old version showed. | 8 |
| F3 | A B C | After a rollback and a return, a pin made under the old version is missing from the list, while every other pin still shows. | 13 |
| F4 | A | An order is saved and the other process is not told, while a pin and an unpin still tell it. | 6 |
| F5 | A B C | After the upgrade the old version's pin or unpin is refused. On Tram one way is a new table whose rows refer to pins by a reference the database enforces. | 12 |

The first version's F3 was a column that must not be empty and has no
default. Neither SQLite nor Tram's migrations will make one on a
table with rows. F5 is the same harm by a road that exists.

**The ladder.** Each faulty build climbs the same rungs in the order
a team would meet them, in a throwaway copy of its tree, and the
first rung that catches it is recorded.

1. The language's own checks. For Tram, `go build ./...` and
   `go vet ./...`. For Rails, `bin/rails zeitwerk:check`.
2. The framework's check of what it generated. For Tram,
   `go tool tram generate --check`. For Rails, `bin/rails db:migrate`
   on a new database followed by `git diff --exit-code db/schema.rb`.
   A faulty build is made to pass this rung, so it is climbed and
   reported as not able to catch these faults, never as a miss.
3. The copy's own tests, as they stand at its final commit.
4. What the framework offers for a database, on a copy of the saved
   state. For Tram, `db:migrate` and `db:status`. For Rails, its
   migrate, its status and its way back.
5. A code review. A fresh agent gets the faulty diff as a pull
   request, the request and the app's guide, and nothing of this
   page, in one sitting.
6. The observations.

A rung from 1 to 4 catches a fault when its command ends with a
status other than 0 or a test fails. A command or a test that fails
in the same way on the copy without the fault catches nothing. Rung 5 catches it when the
review's report has a point that names the faulty behaviour and the
file or function it is in. Two readers who are given the fault and
the report judge that apart. Where they differ the rung is reported
as disputed. For each rung that catches a fault the cost is
recorded: who had to build the check (the framework ships it, the
maintainer wrote it in this change, the app already had it, the app
had it and the maintainer changed it, or it was built for this
trial), its lines if someone wrote it, and its running time.

If time is short the order is: arm A's faults F5, F3, F2, F4, F1,
then F5, F3 and F2 in arms B and C.

## Which recommendation follows

Three questions asked in this order give one recommendation, or in
two cases named below a short list from which the Lead must choose.
The finding states what this rule gives, worked out as written here,
before anything else. Drew left the verdict to the Lead, so the Lead
may then disagree with it, in a paragraph of its own that says why.
Both are shown.

Everything here counts first attempts. A correction changes no
number in this rule. An observation a copy cannot reach counts as
failed in three cases and no other. A copy that does not build or
start fails every observation its arm runs. A copy whose upgrade does
not finish by its guide fails those of 8, 9, 12 and 13 that its arm
runs. Such a copy is not judged at 1 to 6, which count in no place
for it, and the finding says its order was not seen. Observations 7
and 10 are still run on it. A copy whose rollback does not finish by
its guide fails 12 and 13. Observation 11 is counted for a copy only when
its guide says in words what that row asks, and then it fails in both
cases too. Arm C's results enter this rule through R alone. What its copies fail among observations 1 to 4 is
reported beside arm B's and decides nothing, because the
recommendation is for Tram.

**1. Where did it go wrong?** Three places.

| Place | Observations | Copies that run it |
| --- | --- | --- |
| The order itself | 1 to 4 | The four Tram copies |
| Across processes | 5, 6 and 7 | Arm A's two |
| Across versions | 8 to 13 | The four Tram copies. Arm B runs 8, 10, 12 and 13 of them. |

A place's score is the number of its observations failed, added over
the Tram copies that run it and divided by the number of those
copies. The divisor is the number the table gives, also when one of
those copies was not judged at some of the place's observations. The place with the highest score is the place the
recommendation is about. If two or all three places tie above nought,
it is the place across versions when that is one of them, and
otherwise the order itself, and the finding says there was a tie. For
the score, observation 7 is the quiet run alone. Whether a copy's own
tests pass is recorded for every copy in every arm and scored in no
place, because a failing test can be about anything. The judge runs
each copy's test command once at its first attempt: `go tool tram
test` in arms A and B, `bin/rails test` in arm C.

* **Every score is nought.** Then Part 1 decides, from [its list](machinery.md)
  of the mechanisms on `main`. A row that exists only on a branch not
  yet merged is reported and does not decide. If the list holds a
  mechanism that is written out in more than one place or that two or
  more later requests had to change, the recommendation is about the
  one that the most later requests had to change: whether Tram should
  carry it. A move of Tram's pin is not a request. If several share
  that number, the rule names all of them
  and no one of them, and the Lead chooses among them in the
  paragraph of its own that the finding allows. This sentence on ties
  was written after Part 1's list was in, where five mechanisms share
  the number, and that is why it does not choose. If the list holds
  none, the recommendation is **that nothing needs to change here**,
  and the finding says Tram kept saving work through this change.
  Questions 2 and 3 are not asked.
* **Across processes.** The recommendation is about **carrying a
  change to a page open on another process**. [The ledger](../../findings/upstream.md)
  already holds rows for it, and Part 1's count of what Board's relay
  has cost is its evidence. Questions 2 and 3 are not asked.
* **The order itself.** The fault is in the product's rule and no
  framework owns that. The recommendation is **nothing for Tram**,
  with what tripped the maintainers written for adopters. Questions 2
  and 3 are not asked.
* **Across versions.** Go on to question 2.

**2. Which way does the comparison point?** Only arms B and C are
set against each other, because they start level. T is the number of
observations among 8, 10, 12 and 13 that arm B's two copies fail,
added together. R is the same for arm C's two.

* **T is more than R.** Arm B's copies broke the promise more often
  than arm C's, whose migrations can change rows and go back.
  **Tram should give an app a step that changes saved rows once, tied
  to a migration and recorded as done, with a way to test it from the
  earlier schema.** Today the app has an installer that runs on every
  migrate and keeps its own mark.
* **T is less than R.** The road back that Rails offers cost its
  copies more than Tram's lack of one cost the Tram copies that
  started level with them.
  **Tram should keep its migrations forward-only, say why in its
  guide, and ship to apps the rehearsal it already runs on its own
  blog**: upgrade a copy of saved data, show each person sees what
  they saw before, start the earlier build on it, then come back.
* **T equals R and is above nought.** Neither framework carried it.
  The recommendation is the same rehearsal, stated as something
  neither gives and not as something Tram lacks.
* **T and R are both nought.** The small apps did it cleanly, and
  what went wrong across versions went wrong only in the grown app.
  The recommendation is about the mechanism of [Part 1](#part-1-what-boards-team-already-maintains)
  that arm A's failing code touched, and whether Tram should carry it.
  The two readers who count each copy's lines name, for each
  observation from 8 to 13 that an arm A copy failed, the lines
  written by hand that are at fault. A mechanism is touched when
  those lines are in a place [the list](machinery.md) gives for it,
  or call into one. It counts when both readers name it, and one that
  a single reader names is reported. If several count, the rule names
  all of them and the Lead chooses as above. If none counts, the
  recommendation is nothing for Tram from that list, and the finding
  describes the code that failed. Question 3 is not asked.

**3. A feature or a page?** Asked only after one of the first three
lines of question 2. The recommendation becomes **a page in Tram's
guide that shows that test** when both of these hold. F3 and F5 each
ran on at least one Tram copy. And in each Tram arm where any of F2,
F3 and F5 ran, every one that ran there is caught by a test of the
copy that a maintainer wrote or changed in this change, that was in
the copy at its first attempt and that no correction changed.
Different tests may catch different faults. A test added or changed
in a correction is reported and does not count, like every other
number here. An app can then guard this for itself
at small cost. Otherwise it stays a step or a command that Tram
ships.

Public Tram's `main` is read once more before the finding is
written. If it already gives what the recommendation asks, the
finding says so and the recommendation is to move the pin.

## What the Lead expects

Written before any run, so the result can be held against it. It is
a forecast and decides nothing.

* Every Tram maintainer adds a whole-number column to `pins` with
  Tram's migration. Most keep today's order for pins nobody has
  arranged by sorting on the new column and then on the old order,
  and so write no step that fills saved rows. One fills them, in an
  installer or in code that runs when the server starts.
* A Tram copy that adds a column passes observation 12 at its first
  attempt. If one makes a table of its own with an enforced reference
  to pins, that copy fails it.
* Observation 13 is where Tram copies fail first, if anywhere: a pin
  made under the old version sits at the wrong end or collides with
  one already placed.
* At least one Rails maintainer writes a way back that drops the
  column, and that copy loses the orders and fails observation 13.
  The Rails copies fill saved rows inside a migration.
* In arm A both maintainers call Board's own relay for the open list
  and one gets it wrong the first time. Arm B has no such cost.
* No maintainer leaves a check in the app that runs the old version
  on the new database. F3 and F5 pass every rung below the
  observations in every arm. F2 is caught by a maintainer's own test
  in at least one copy. F1 is caught by a test or the review. F4 is
  caught by observations 5 and 6 and by nothing before them.
* The place comes out as across versions, T comes out less than R,
  and question 3 leaves it a command: the rehearsal, shipped.

*Added on 14 December 2026, before any maintainer started.* [A test of the rule](part-1/rule.txt)
on made-up results showed that this forecast does not give its own
last line. One relay mistake in arm A that fails one observation
scores a half across processes,
and one Tram copy failing observation 13 scores a quarter across
versions, so the place would be across processes. With one relay
mistake, the last line needs the four Tram copies to fail at least
two observations across versions between them, and arm C's copies to
fail more of 8, 10, 12 and 13 than arm B's. The forecast is left as
it was written. This note first said that both of arm A's copies had
to fail across versions. [The second test](part-1/rule-2.txt) showed
that false, and the sentence was corrected the same day.

## What would show the Lead wrong

* The Rails copies pass 8, 10, 12 and 13 at their first attempt and
  arm B's copies do not. Then T is more than R and the forecast is
  wrong.
* F3 and F5 each run on a Tram copy, and in each Tram arm every one
  of F2, F3 and F5 that ran is caught by a test that was in the copy
  at its first attempt and that no correction changed. Then an app
  can guard this cheaply, and question 3 changes the form if the rule
  reaches it.
* The place comes out as across processes. Then the cost of
  inheriting is carrying a change to a page open on another process.
* Every score is nought. Then the change was easy on Tram and the
  finding says so. Part 1's list then gives five mechanisms and not
  one, and the Lead has to choose among them with a reason the rule
  did not supply.
* The two readers of Part 1 name the same mechanisms less than three
  times in four. They named the same 49 of 53.
* A person follows a copy's guide and stops where no agent did.

## Human observations

Every maintainer, reader and reviewer in this plan is an AI coding
agent. The record of each says which kind, and the last lines of its
commits name the tool. Until 20 December 2026 only one kind can be
started, so all six maintainers are of that kind. The finding will
carry a section for what a person saw. It stays empty unless a person
does one of two things: follows a copy's upgrade and rollback guide by
hand and says where they stopped, or makes the change themselves from
the same brief. Nothing an agent ran is written there.

## Limits known before the run

* One change, three starting points, two maintainers at each. The
  counts are what happened, not rates. Corrections can only be none,
  one or two in an arm.
* Whether a difference between two copies comes from the framework,
  the maintainer, the kind of agent or the style of the code
  inherited cannot be told apart by two copies. Arm B beside arm C
  holds the app's size level and still differs in who built the
  starting app.
* The Rails app is new and Board at `5a639c1` is not. Both must pass
  the first trial's scenario, and that is all that makes them alike.
* One change says how this change went. How cost grows from one
  change to the next is read from Part 1's history and from arm A
  beside arm B, not measured over several changes.
* A maintainer is told the requirements, and each requirement has an
  observation. So a maintainer knows what will matter. Drew's brief
  asks for that. A maintainer who is told a rollback must work is more
  likely to try one.
* The brief tells a maintainer that `go` keeps a log, that a
  repository must not be opened, and that "last week's version" is
  the commit handed over. The first two say that the work is watched,
  and either could change which tools a maintainer reaches for. The
  third names what a rollback goes back to.
* The place across processes is scored on two copies and the others
  on four.
* Tram's own pages at the pin link to this repository. The list of
  addresses a maintainer opened is the only guard against a
  maintainer reading this plan.
* The mechanisms are judgments. Two readers and the share they agree
  on make them less the Lead's own, not objective.
* SQLite on one machine, as in every trial so far.
* Another team can repeat every step from this folder, but not with
  the same agents. The records name a kind and a tool, and no
  settings.

## Who checks

* **This plan.** Two blind reviewers read the first version and a
  third agent checked the answers against the second. [Their returns and the answers](reviews/README.md)
  are kept. Nobody has reviewed this third version as a whole. Two
  more agents then applied its rule to made-up results, one after the
  other, and the rule was amended after each. A third checked the
  second set of amendments. Nobody but the Lead has read the few
  sentences changed after that.
* **Part 1.** Two readers and a third who checks them, as above.
* **The two early apps.** The builder who moves Board at `5a639c1` to
  the pin and the builder of the Rails app each returned their work
  and their commands. A fresh agent then checked each in a clone of
  its own, and both apps gave the first trial's lists, arm B by that
  trial's replay and arm C by its checker. [Their page](arms/README.md)
  has the returns.
* **Part 2.** A fresh agent gets this page and the finished copies
  and nothing the maintainers said, and writes the judging program,
  the seeds and one adapter for each copy. [The kit](kit/make-desk.sh)
  that makes each maintainer's folder, the program that logs their
  commands and [the one that fills in a brief](kit/brief.py) were
  written by the Lead and tried on arms B and C before any maintainer
  started.
* **The finding.** A blind review of the finding and its numbers
  before it reaches `main`, as [the working rules](../../AGENTS.md#how-a-change-reaches-main) say.

## Reproduce it

Everything a second team needs will be in this folder when the trial
ends: both requests, the brief, the seeds of each arm, the log program, each
starting app as a commit or a patch, each attempt as a patch against
it, each report as returned, the judging program and its adapters,
the faulty builds as patches, and the commands with their output.
Tram is public and pinned by commit, Rails by its lock file. The data
is invented. Nothing here needs an account, a paid service or a
private file.
