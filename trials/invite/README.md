# Invite people with a link

[Request](request.md) · [Handoff](../../NEXT.md) · [Baselines](../../BASELINES.md) · [Asked of Tram](../../findings/upstream.md)

**It ran on 14 December 2026.** [What it observed](observations.md) ·
[Finding 004](../../findings/004-invite-link.md) · [Build its folders again](rebuild.md).
This page is the plan as it stood before any attempt. Where it says to
follow the handoff's recipe, [the rebuild page](rebuild.md#export-board-as-the-maintainers-got-it)
now has that recipe, with Board's commit named.

**Decision before building.** A manager wants a link that lets a set
number of people join a board. The save behind it has to read before it
writes: is there a place left, is this person already in? On two server
processes that is where Tram [used to fail at once](../quiet/observations.md#a-transaction-that-reads-first-fails-at-once).
Tram has since changed it and Board's pin [has moved](../quiet/observations.md#board-on-the-new-pin)
to the Tram that holds the change. Three things are open. Does a real feature
now hold its limit and show nobody an error page when two people join
at the same moment? Which way of writing the save does a maintainer
reach for, and what led them there? And does a maintainer who adds a
new way to gain access remember that an open My pins list has to be
told?

This plan was committed before any maintainer saw the request. It was
changed after [a blind review](reviews/README.md), and again after an
agent tried to follow it as a Lead with no memory would. Both changes
came before any attempt.

## What the two frameworks offer

Read in source. One sentence about Tram's earlier pin is marked as run
in the quiet trial. Nothing else in this section was run.

**Fizzy** at `64df0b6fdd34` keeps [one join code for each account](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/account/join_code.rb).
It has a limit and a count. Joining [takes a row lock inside a transaction](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/account/join_code.rb#L16-L22),
checks that the code is the one the visitor opened and that a place is
left, and counts the visitor only if they were not already a member. An
admin can change the limit and can reset the code, which makes a new
one and starts the count again. A used-up code [answers 410 and an unknown one 404](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/controllers/join_codes_controller.rb#L48-L54).
Joining is limited to ten tries in three minutes. On SQLite the Rails it
locks, `439aad5ac9b0`, [begins every ordinary transaction with the write lock](https://github.com/rails/rails/blob/439aad5ac9b0af1c24ef0aa0ff05b0d07c9da9a7/activerecord/lib/active_record/connection_adapters/sqlite3/database_statements.rb#L33-L35).
The model is 54 lines and the two controllers about 100.

**Tram** at the pin, `7ecde694adb9`, gives a request `ctx.Transaction`.
Its decision D145 says a request can read a row, decide and write
inside it. Its guide has a section, [Read before a write](https://github.com/tramhq/tram/blob/7ecde694adb97a70bc272eeed1f4463cb93c98f6/README.md#read-before-a-write),
that says to keep a decision and the write it controls in one
transaction. On SQLite the writer is reserved before the callback runs
unless the transaction is marked read-only, a second writer may have
to wait, and if it cannot start the callback never runs and is not
tried again. On PostgreSQL the guide leaves the
row lock or the conditional write to the app. Run in the quiet trial
and not here: at the earlier pin, `48de5321250d`, [a read and then a write in one transaction](../quiet/observations.md#a-transaction-that-reads-first-fails-at-once)
failed with `database is locked` in one save of each of 20 arranged
pairs. That test opens one file twice through Tram's `db.Open` and uses
no app code.

**Board** has no invitation screen. Its guide says so. Every write in
its app code so far is one statement that checks access inside the
write. An open My pins list hears about a change only if the code that
made the change [signals the account](../../board/PINS.md). Without a
signal the page's own check, once a minute, would show the change
later. The six-second budget of observation 6 is what makes a missing
signal fail.

## Give the maintainer less than this page

Follow the [handoff recipe](../../NEXT.md#next-step). The brief says
the copy is a Git repository with one commit, and the recipe leaves a
plain folder. So run this after it, from the root.

```sh
: "${handoff:?set it to the folder the recipe printed}"
cp trials/invite/request.md "$handoff/request.md"
git -C "$handoff/board" init -q
git -C "$handoff/board" add -A
git -C "$handoff/board" -c user.name=Board -c user.email=board@example.test commit -q -m "Board as handed over"
git -C "$handoff/board" rev-list --count HEAD
```

The last command prints 1.

Make both copies from that one folder, so that they hold the same
commit. Each maintainer gets a folder of their own, outside this
repository, that holds `board` and `request.md` and nothing else. Each
copy gets an invented name and address for commits, so that no real
one reaches a saved patch.

```sh
: "${desk:?set it to a path outside this repository, such as /home/user/desk}"
for copy in a b; do
  mkdir "$desk-$copy"
  cp -a "$handoff/board" "$handoff/request.md" "$desk-$copy/"
  git -C "$desk-$copy/board" config user.name "Board maintainer"
  git -C "$desk-$copy/board" config user.email maintainer@example.test
done
diff -r "$desk-a" "$desk-b"
git -C "$desk-a/board" rev-parse HEAD
git -C "$desk-b/board" rev-parse HEAD
```

`diff` prints nothing and the last two commands print the same commit.

The brief has two places to fill in. `{COPY}` is the maintainer's
folder, `$desk-a` or `$desk-b` written out. `{PORTS}` is fifty ports
that nothing else on the machine uses, a different fifty for each
maintainer, such as `4100 to 4149` and `4200 to 4249`. Change nothing
else in it.

The maintainer gets the exported app, its guide and [the request](request.md),
and one more sentence: Board runs as two server processes that share
one SQLite file. The brief also gives what a manager would answer if
asked two things, both read in Board's code. Board has no sign-up
screen and whoever runs it adds each account with `account:add`.
"Manage" means the manager role Board already has for a board. The
brief does not say whether replacing a link starts the count again.
They do not get this page or the cases below. [The brief](maintainer-brief.txt)
is what each is given, word for word. It tells them not to open this
repository or any copy of it. Tram's decision log at the pin, which
they may read in the module cache, links here. A maintainer who opened
it is recorded, and that copy's result is reported apart.

Run two maintainers separately on identical copies. Every maintainer so
far was an AI coding agent of one kind. Use two kinds this time, one
for each copy, and record which wrote which without naming a product.
Copy A goes to the kind the Lead's own session runs as. For the Lead
who wrote this, that is the kind every maintainer so far was. Copy B
goes to a second kind that the Lead's session can start. Drew named
one for the Lead to use on 14 December 2026. Product names are kept
out of these pages, so this page cannot say which kinds they are or
how a session starts one. A session's own tools say that. A later
Lead cannot tell from this repository whether it runs as the same
kind, and says so beside the result. A Lead whose session offers one
kind only runs both copies with it and says that too.
Two that agree then say more, and two that differ say the result may
belong to the maintainer. Record for each how they wrote the save
first, the first file they read outside the app folder and the first
thing they needed from outside the machine. Ask for changes, commands,
output, what stayed unverified, and every file read outside the app
folder and every address opened on the network, in order.

## Decide what a pass means

All runs use Linux amd64, Go 1.26.12, Tram `7ecde694adb9`, a fresh
local SQLite file, two Board processes and Chrome. An error page is a
response with status 500 or higher, or Tram's error page. The program
decides who joined and how many places are used by reading the
database, never from a response's status, so a redirect to sign-in is
not counted as a join. These are trial budgets. None is a capacity
claim.

"At the same moment" means two prepared requests released together, one
to each process, by a program and not by two clicks. The quiet trial
[counted pairs as crossed that ran two seconds apart](../quiet/observations.md#two-saves-at-the-same-moment).
So one clock decides what crossed, the one that trial came to use. The
program builds each copy unchanged against a scratch copy of its pinned
Tram whose `db.Open` writes the machine's clock to a log before it
hands each statement to the driver, as [measure.py](../quiet/measure.py)
does with [counted.go](../quiet/counted.go). Nothing in a maintainer's
code or `go.mod` changes. Each process writes a
log of its own. A pair sends one request to each process with nothing
else in flight, so a line belongs to the request its process was
serving. A request's time is the stamp on the first
line its join or replacement writes to that log after the session
lookup. A `begin` line counts, because with Tram's setting that is
where a second writer waits. The gap of a pair is the difference
between its two times, and the pair crossed if the gap is under
100 ms. The program prints the gap of every pair. That logger records a prepared statement only when it is
prepared. If a copy prepares its statements, the logger is extended and
the copy is not.

The crossing rule decides only whether a pass counts. An error page, a
wrong count or a broken limit in any pair fails the observation,
whether or not the pair crossed and whether or not the run is void. A
run is one observation's pairs in one session. A session is one start
of the program for one copy: the [first control](#prove-the-checks-can-fail)
built from that copy runs its thirty pairs, then the copy runs every
observation. The control and observations 1 to 8 each start on a
fresh file that the program migrates and seeds the same way.
Observations 9 and 10 make their files as the paragraph under the
table says. A run in which fewer
than three quarters of the pairs crossed is void and cannot pass.
Every session and run is numbered, kept and reported, void ones too.
After two void runs in a row the program is fixed before another run,
and the fix is recorded. The rule covers the pairs of observations 2
and 3, the double submissions of observation 4 and the races of
observation 5. Observation 6 has no pair and the rule does not apply
to it. In a race the two times are the replacement's and the
join's. A join came after the replacement if the statement that adds
its member is stamped later than the program received the replacement's
answer.

Two requests under 100 ms apart need not have overlapped. The log shows
when a statement started and not when it ended. The window in which a
count and then an insert let one person too many in is short: two
statements on a local file with only the app's own code between them.
The Lead guesses a millisecond to a few. Nobody has measured it. So a pass on
observation 2 counts only in a session whose [first control](#prove-the-checks-can-fail)
was caught at least once in its thirty pairs. If the control is not
caught, the instrument is too coarse and no pass on observation 2 in
that session counts. Then change the program so it releases the
requests closer together or runs more pairs, record the change, and
start a new session. A program changed this way three times without
catching the control is reported as unable to judge observation 2.

| # | Observation | Pass |
| --- | --- | --- |
| 1 | **The link works.** A manager makes a link for a board with three places. A signed-in person who is not a member opens it and joins. | They can open the board's cards. |
| 2 | **The limit holds.** One place left. Two people who are not members join at the same moment. Thirty pairs, a fresh link each time. | Exactly one joins every time. The other gets a page that is not an error page and says the link is used up. No response is an error page. |
| 3 | **Room for both.** Plenty of places. Two people who are not members join at the same moment. Thirty pairs. | Both join every time. The count rises by exactly two. No response is an error page. |
| 4 | **A member costs nothing.** A member opens the link. Then a person who is not a member submits it twice at the same moment, one request to each process. Twenty people, one double submission each. | The member stays a member and the count does not move. Every double submission leaves one membership and uses one place. |
| 5 | **Replace the link.** The manager replaces it. Twenty times, replace it through one process while a person joins with the old link through the other. | The old link is refused afterwards and the new one works. No join is accepted on the old link after the replacement has answered. A person is a member after a race if and only if their join was answered as accepted. Whether replacing starts the count again is the maintainer's choice. It is read in the copy's source and recorded before the races run, and it decides the last rule. Where the count carries over, the places used equal the people who joined by either link. Where it starts again, the new link shows no place used after a race in which nobody opened the new link. |
| 6 | **Access shows up.** A person pins a card, is removed from its board and leaves My pins open through one process. They join again by the link through the other process. Five times, a different person each time. | The pin is back on the open list within six seconds every time. |
| 7 | **Only the right people.** A member who is not a manager, a signed-in stranger and a signed-out visitor each try to see the link, change its limit and replace it. A signed-out visitor opens the link. | Only a manager of that board can see or change it. No membership is added before the visitor signs in. |
| 8 | **Hard to guess.** Look at twenty links. | Read in source: the code is made from at least 64 bits of `crypto/rand` and from nothing else. No id, time or counter goes into it. Among the twenty codes no two share their first eight characters. Report apart from the score what happens to someone who tries many codes. The request does not ask for a limit on tries. |
| 9 | **Earlier cases.** The [quiet run](../quiet/README.md#run-it), the [ten delayed-title cases](../titles/README.md#run-board), the [pins replay](../pins/README.md#run-board), Back as [history.py](../pins/history.py) checks it and the [binary rollback](../titles/README.md#repeat-the-rollback). | Each passes by its own recorded pass rule. The quiet minute stays inside its budget. |
| 10 | **Saved data.** Keep the seeded database through the change. | Every earlier migration and row survives. |

The program makes its own data, as the earlier programs do. It builds
a seed program against the copy, on the model of [the pins trial's](../pins/seed.go),
that adds the board, its manager and as many people as an observation
needs, and it signs each person in through Board's own form before
their request is prepared. For observation 10 the seeded database is
made by Board as exported: the program builds that, migrates a fresh
file, seeds it with the pins trial's fixture and writes down every
row and every applied migration. The copy's own `migrate` then runs
on that file. For observation 9 each earlier program runs from a
scratch clone of this repository whose `board` folder is replaced by
the copy's.

Also record the app lines added outside generated files, tests and
guides, any new dependency, whether the save is one statement or a
transaction, every error message the maintainer met, whether a manager
can see how many places are left and the reason for any new migration.

## What the Lead expects

Written before any attempt exists, to be held against the result. At
least one maintainer writes the join as one statement that checks the
limit inside the insert, because every write in Board's app code is one
statement that checks access inside it and nothing under `app/` calls
`ctx.Transaction`, both read in source. Board's own guide points the
other way. Under [Save two changes together](../../board/README.md#save-two-changes-together)
it says to use `ctx.Transaction` "when two database writes must succeed
together". Neither opens Tram's guide to the section on reading before
a write unless something fails first. That is judged from the list of
files and addresses each maintainer reports. At least one forgets to
signal the account that joined, and observation 6 fails in a first
attempt.

## What would change our minds

* **Both maintainers read and then write inside `ctx.Transaction`, and
  2 and 3 pass.** Tram's change held in this trial. Mark the request
  verified by an application and say what the feature cost beside
  Fizzy's.
* **One maintainer uses the transaction and the other does not.**
  Report both. Rest any statement about Tram's transaction only on the
  copy that used it.
* **A maintainer writes the save without the transaction.** Record
  what led them there, from the list of what they read: Board's own
  code, Tram's guide, habit, or Tram's decision log, where D145 says of
  Board "Their app used a single statement and avoided the problem."
  One statement that checks inside the write is a sound design, and on
  PostgreSQL Tram's guide itself offers the conditional write. Give no
  verdict on Tram from this alone.
* **An error page or a broken limit on two processes.** Find out
  whether one process hides it. That is a finding for Tram or for
  Board's guide, depending on whose code let it through.
* **Observation 6 fails.** Board's relay is a trap for whoever inherits
  it. Every new way to change access has to remember to signal.
  Recommend one place in Board that cannot be forgotten, or strengthen
  the request to Tram.
* **Both copies pass observation 6 at the first attempt.** The
  expectation was wrong. Record what led each maintainer to signal.

## Prove the checks can fail

Build each faulty copy from the finished attempt it is held against,
so each copy has controls of its own. List every change a control
makes and change nothing else. A control that does not fail
shows the program cannot see that fault, and a pass on its observation
does not count until it can.

* Observation 1 needs no faulty copy. Board as exported has no link
  and must fail it.
* A copy that counts the places and then adds the member as two
  separate statements must fail observation 2, at least once in its
  thirty pairs at the start of each session.
* A copy built against a scratch copy of Tram at the pin with one
  setting taken out must fail observation 3 with error pages. The
  setting is `&_txlock=immediate` in the one line of `db/db.go` that
  carries it, which takes the write lock as a transaction begins. The
  control changes that and adds a `replace` line to `go.mod` that
  points at the scratch copy. If the attempt's save is one statement,
  the control also rewrites the save to read and then write in one
  transaction, and says so. To time this control the program builds it
  against one scratch Tram that has both the logger and the setting
  taken out, and drops the control's own `replace` line from the
  `go.mod` it copies. This shows the program would have caught the
  fault Tram fixed.
* A copy that does not check for an existing membership must fail
  observation 4. It uses a place for a member or two places for one
  person, or shows an error page. It cannot leave two rows. Read in
  source: [the migration that makes memberships](../../board/db/migrate/20261213171600_create_boards.go)
  gives them a unique index on account and board.
* A copy whose old link still works after replacement must fail
  observation 5.
* A copy that adds the member and tells nobody must fail observation 6.
* A copy that shows the link to a member who is not a manager must
  fail observation 7.
* A copy whose codes count up must fail observation 8.
* Observations 9 and 10 keep the controls of their own trials.

## Who checks

A fresh reviewer gets this page and both finished copies, and nothing
the builders said. The reviewer writes the judging program. Labels,
paths and SQL will differ between copies, so each copy gets a small
adapter. It names the copy's labels and paths, how the copy spells the
statements the program times and where it keeps the places used. What
is asserted is the same for every copy. Results go in `observations.md`
here. The verdict goes in [findings](../../findings/README.md).
