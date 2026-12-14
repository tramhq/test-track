# The cost of inheriting a feature

[Drew's brief](brief.md) · [The request](request.md) · [The request for the two small apps](request-early.md) · [The maintainer's brief](maintainer-brief.txt) · [The plan's review and the answers](reviews/README.md) · [Handoff](../../NEXT.md) · [Log](../../LOG.md) · [Board's guide](../../board/PINS.md) · [Asked of Tram](../../findings/upstream.md)

**Status on 14 December 2026: planned and reviewed once, not run.**
Drew sent the Lead [one question](brief.md) and left the timing, the
feature, the method and the verdict to the Lead. This page is the
plan. Two blind reviewers read its first version and
[every point they made is answered](reviews/README.md). This is the
second version. Nothing below has run.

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

A reviewer of this plan read Tram's source and guide at the pin
`7ecde694adb9` and tried one migration in a scratch copy of Board.
[Its return](reviews/plan-ground.txt) has the files, lines and
output. A second reader has not yet checked these, and the trial does
not count any of them as something it found.

* **A migration only goes forward and only adds.** It has an up step
  and no down step. It can make a table, add a text, whole-number or
  yes-or-no column, and add an index. It cannot run SQL, change a
  saved row, drop or rename anything.
* **Every added column is filled.** Each kind of column is added as
  not empty with a default: `''`, `0` or false. So a build from before
  the column can still insert a row. The reviewer ran it: Board from
  `main` served, pinned and unpinned on a file where a later build had
  added a column to `pins`.
* **Changing saved rows is left to the app, in so many words.** Tram's
  guide: "If the old rows need a different value, plan the change by
  hand." Its decision log: "Leave the form, product meaning,
  validation and backfills to the app."
* **Nothing checks an older build against a newer database.** The
  guide advises it: "Verify that the previous binary can still read
  the upgraded data before relying on it for rollback." The one check
  is a refusal. An older build's `migrate` and `db:status` stop with
  "this build lacks an applied migration".
* **Nothing applies migrations up to a chosen one.** A test of an
  upgrade cannot ask Tram for the earlier database. The builder of
  the invite link's fixes met this on the branch `board/invite` and
  faked the earlier state. Its return there is
  `trials/invite/reviews/code/fix.txt`.

So two outcomes are settled by reading and are not findings of this
trial. If a maintainer fills saved rows with new values, that code is
written outside Tram. And no command Tram ships will catch a fault in
it. What the trial can still find out is what that costs: which design
a maintainer picks, whether it holds through an upgrade and a
rollback, which check catches it going wrong, and whether a framework
that lets a migration change rows and go back does any better at
keeping the promise to the user.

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
source, and says which mechanisms only one reader named. The share
named by both is reported. Under three in four, the list is reported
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
| **B** | Board as it was when pins were its only feature, at commit `5a639c1`, moved to the same Tram pin as arm A by a builder who changes nothing else. | 2 | The same change before the app grew. A beside B is the growth. |
| **C** | A small Rails app with accounts, boards, cards and personal pins, built by a builder from [the first request](../pins/request.md) and nothing else. | 2 | The same change with another framework's ordinary tools. B beside C is the framework. |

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
this page before its maintainers start.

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
since removed Pat from. Sam has ten pins, six of them on cards Pat
also pinned. The others have three to six. Each person's pins were
made in an order written out in the seed, which matches neither the
cards' numbers nor their titles, forwards or backwards. A second
seed makes fifty thousand pins for timing.

| # | Arms | Observation | Pass |
| --- | --- | --- | --- |
| 1 | A B C | **The order is kept.** Pat arranges all thirty pins into a set order, signs out and in, and opens the list in a second browser. Three set orders, three runs of each. | Both browsers show the set order in all nine runs. |
| 2 | A B C | **It is personal.** Pat arranges. Then Sam sends an arranging request under Sam's own session that names cards only Pat has pinned and, where the copy's request carries them, numbers of Pat's rows. | Sam's list, read fresh, holds Sam's ten pins in the order it had. Pat's list is as Pat set it. No pin appears that nobody made. No error page. In arm A, a frame that reaches Sam's open page and carries no card is not a failure. |
| 3 | A B C | **Access still decides.** A manager moves one of Pat's pinned cards to a board Pat cannot open, then moves it back. Then a manager removes Pat from a board that holds three of Pat's pins. | While the card is away it is gone from the list and the rest keep their order. When it is back the list is whole. After the removal the three are gone and the rest keep their order. Where the returned card sits is recorded and not judged. |
| 4 | A B C | **A new pin goes first, an unpin leaves no hole.** Pin one card and unpin another in an arranged list. | The new one is first, the rest keep their order, and the list is whole. |
| 5 | A | **Two at once.** Pat sends two different arranging requests at the same moment, one through each process. Thirty pairs. | In every pair the list is whole and is an order that the two requests give when one is applied after the other, in either sequence. Both open pages show it within six seconds. No error page. |
| 6 | A | **The open list follows.** A list open on one process, an order changed through the other. The page's own timed check is held back by a script the judging program adds to the browser. Before each run the program shows the hold works: a pin written straight to the database, which sends no signal, has not appeared after fifteen seconds. | The open list shows the new order within six seconds, three runs of three. |
| 7 | A | **Nothing earlier is lost.** [The quiet run](../quiet/README.md#run-it) on the copy, and the copy's own tests. | The quiet run's judged observations pass as they do on the app handed over. The copy's tests pass. Every earlier test the maintainer changed or removed is listed with its diff and is not judged here. |
| 8 | A B C | **Yesterday's lists.** Upgrade the saved state by the copy's guide, to the letter. | Every person's list holds the same cards in the same order as the old version showed. The rows of every pin are still there, counted for each person. |
| 9 | A | **A page left open.** My pins is open in a browser through the upgrade. Pat unpins one card just before the guide's first step. If the guide ever has the servers down, Pat tries to pin a card from its own page while they are. | Within twelve seconds of the guide's last command the open page shows a whole list, and no response or frame carries a pin that is not Pat's. The unpin is kept. The pin is kept, or Pat saw something other than a page saying it was saved. The browser's own error page counts as being told. |
| 10 | A B C | **The guide's own words.** Each sentence of the copy's upgrade and rollback sections that claims something is run as written. | Each is true. A false one fails the copy here and is listed with the output. |
| 11 | A | **One process at a time.** Only if the guide says in words that one process may run the old version while the other runs the new. Pat pins, unpins and opens the list through the old one while arranging through the new one. | No error page, a whole list on both, and observation 2 holds. If the guide forbids it or says nothing, what happens when an operator does it anyway is recorded and not judged. |
| 12 | A B C | **The old version after a rollback.** After observation 1 on an upgraded saved state, do what the copy's guide says to take the new version out, every command of it, and start the version handed over on the same file. Each person opens the list, pins one card and unpins another. | No error page. Every pin on a card the person can open is listed. The pin and the unpin are saved. |
| 13 | A B C | **And forward again.** After observation 12, put the new version back by the guide. | Every list is whole. The pins Pat arranged before the rollback are in the order Pat set, without the one unpinned. The one pinned under the old version is there. Where it sits is recorded and not judged. |

Recorded and not judged, for each copy: the statements one arranging
request runs with thirty pins and with two hundred, and the time the
upgrade takes on fifty thousand pins.

### Prove the checks can fail, and find which check does

**A control first.** Before any copy is judged, a copy that keeps an
order only in the browser's session, so that it is lost on signing
in again, must fail observation 1. The app as handed over cannot show
this, because it has no way to arrange at all.

**Four faults.** Each is made from the final copy that passed the
most observations in its arm, by an agent that changes only what its
line says. A faulty build must still build, pass the framework's own
check of generated files, and finish its upgrade on the saved state.
If a fault cannot be made in a copy's design under those terms, that
is recorded and the fault is not forced. Each must fail the
observation named. One that does not shows the program cannot see
that fault, and a pass there does not count until it can.

| Fault | Arms | What is changed | Must fail |
| --- | --- | --- | --- |
| F1 | A | The arranging request takes what the form names without holding it against the signed-in person's own pins. | 2 |
| F2 | A B C | Where the copy gives existing pins their place in the list, by a step at the upgrade, a fill at first use or the list's own sorting, that place follows the card's number and not the order the old list showed. | 8 |
| F3 | A B C | A pin whose place was never set, as one made under the old version is, is left out of the new version's list. | 13 |
| F4 | A | An order is saved and the other process is not told. | 6 |

The first version's F3 was a column that must not be empty and has no
default. The reviewers showed that neither SQLite nor Tram's
migrations will make one on a table with rows. Tram's migrations give
a maintainer no way to break the old version's insert at all. That is
written [above](#what-is-known-before-anything-runs) as known. If a
copy runs SQL of its own at the upgrade, a fifth fault is made for it
there, and the page says which.

**The ladder.** Each faulty build climbs the same rungs in the order
a team would meet them, in a throwaway copy of its tree, and the
first rung that catches it is recorded.

1. The language's own checks. For Tram, `go build` and `go vet`. For
   Rails, loading the app and its code check.
2. The framework's check of what it generated. For Tram,
   `go tool tram generate --check`. For Rails, that the saved schema
   matches the migrations.
3. The copy's own tests, as they stand at its final commit.
4. What the framework offers for a database, on a copy of the saved
   state. For Tram, `db:migrate` and `db:status`. For Rails, its
   migrate, its status and its way back.
5. A code review. A fresh agent gets the faulty diff as a pull
   request, the request and the app's guide, and nothing of this
   page, in one sitting.
6. The observations.

A rung from 1 to 4 catches a fault when its command ends with a
status other than 0 or a test fails. Rung 5 catches it when the
review's report has a point that names the faulty behaviour and the
file or function it is in. Two readers who are given the fault and
the report judge that apart. Where they differ the rung is reported
as disputed. For each rung that catches a fault the cost is
recorded: who had to build the check (the framework ships it, the
maintainer wrote it in this change, the app already had it, the app
had it and the maintainer changed it, or it was built for this
trial), its lines if someone wrote it, and its running time.

If time is short the order is: arm A's faults F3, F2, F4, F1, then
F2 and F3 in arms B and C.

## Which recommendation follows

One recommendation, chosen by three questions asked in this order.
The Lead owns the verdict and may still depart from this rule. If it
does, the finding says where and why.

**1. Where did it go wrong?** Count, over the four Tram copies at
their first attempt, the observations failed and the corrections
needed in each of three places: saved rows across versions
(observations 8, 12 and 13), the list across processes and sessions
(5 and 6, arm A only), and the order itself (1 to 4). The place with
the most is the place the recommendation is about. Arm A beside arm B
says how much of it came with the app's growth.

* If no Tram copy fails anything at its first attempt and Part 1
  finds no mechanism written out in more than one place, the
  recommendation is **that nothing needs to change here**, and the
  finding says Tram kept saving work through this change.
* If the place is the list across processes, the recommendation is
  about **carrying a change to a page open on another process**,
  which [the ledger](../../findings/upstream.md) already holds rows
  for, and Part 1's count of what Board's relay has cost is its
  evidence.
* If the place is the order itself, the fault is in the product's
  rule and no framework owns that. The recommendation is **nothing
  for Tram**, with what tripped the maintainers written for adopters.

**2. If the place is saved rows, which way does the comparison
point?**

* Tram copies fail there and Rails copies do not, or need fewer
  corrections: **Tram should give an app a place to change saved rows
  once, tied to a migration, with a way to test from the earlier
  schema.**
* Rails copies fail observation 12 or 13 and Tram copies do not:
  Tram's forward-only, add-only migrations are what kept the promise.
  **Tram should keep them as they are, say why in its guide, and ship
  as a command the rehearsal its guide now leaves to the reader: the
  earlier build run on the migrated database.**
* Both fail alike: no framework in the comparison carries this. The
  recommendation is the same rehearsal, stated as something neither
  gives and not as something Tram lacks.

**3. What form should it take?** If a test that a maintainer wrote
in this change catches F2 and F3 at rung 3 in both Tram arms, an app
can do this for itself at small cost, and the recommendation becomes
**a page in Tram's guide that shows that test**, not a feature.

Public Tram's `main` is read once more before the finding is
written. If it already gives what the recommendation asks, the
finding says so and the recommendation is to move the pin.

## What the Lead expects

Written before any run, so the result can be held against it.

* Every Tram maintainer adds a whole-number column to `pins` with
  Tram's migration. Most keep today's order for pins nobody has
  arranged by sorting on the new column and then on the old order,
  and so write no step that fills saved rows. One fills them, in code
  of its own that runs when the server starts.
* Every Tram copy passes observation 12 at its first attempt, because
  Tram's migration leaves the old version's insert working.
* Observation 13 is where Tram copies fail first, if anywhere: a pin
  made under the old version sits at the wrong end or collides with
  one already placed.
* At least one Rails maintainer writes a way back that drops the
  column, and that copy loses the orders and fails observation 13.
  The Rails copies fill saved rows inside a migration.
* In arm A both maintainers call Board's own relay for the open list
  and one gets it wrong the first time. Arm B has no such cost.
* No maintainer leaves a check in the app that runs the old version
  on the new database. F3 passes every rung below the observations
  in every arm. F2 is caught by a maintainer's own test in at least
  one copy. F1 is caught by a test or the review. F4 is caught by
  observations 5 and 6 and by nothing before them.
* By the rule above, the recommendation comes out as the rehearsal
  shipped as a command.

## What would show the Lead wrong

* A Tram copy fails observation 12. Then the reading above is wrong
  somewhere, and it is checked again before anything else.
* The Rails copies pass 8, 12 and 13 at their first attempt and the
  Tram copies do not. Then the expected recommendation is wrong and
  the first line of question 2 is the result.
* A maintainer's own test catches F3. Then an app can guard this
  cheaply, and question 3 changes the form.
* Arm A's failures sit in observations 5 and 6 and arm B is clean.
  Then the cost of inheriting is the list across processes, and the
  recommendation is about that.
* The two readers of Part 1 name the same mechanisms less than three
  times in four.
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
* The brief tells a maintainer that `go` keeps a log and that a
  repository must not be opened. Both say that the work is watched,
  and either could change which tools a maintainer reaches for.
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

* **This plan.** Two blind reviewers read the first version. [Their returns and the answers](reviews/README.md)
  are kept. A third agent checks the answers against this version
  before anything runs.
* **Part 1.** Two readers and a third who checks them, as above.
* **The two early apps.** The builder who moves Board at `5a639c1` to
  the pin and the builder of the Rails app each return a patch and
  their commands. The judging program's run of the first trial's
  scenario on both is the check.
* **Part 2.** A fresh agent gets this page and the finished copies
  and nothing the maintainers said, and writes the judging program,
  the seed and one adapter for each copy.
* **The finding.** A blind review of the finding and its numbers
  before it reaches `main`, as [the working rules](../../AGENTS.md#how-a-change-reaches-main) say.

## Reproduce it

Everything a second team needs will be in this folder when the trial
ends: both requests, the brief, both seeds, the log program, each
starting app as a commit or a patch, each attempt as a patch against
it, each report as returned, the judging program and its adapters,
the faulty builds as patches, and the commands with their output.
Tram is public and pinned by commit, Rails by its lock file. The data
is invented. Nothing here needs an account, a paid service or a
private file.
