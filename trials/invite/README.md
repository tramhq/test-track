# Invite people with a link

[Request](request.md) · [Handoff](../../NEXT.md) · [Baselines](../../BASELINES.md) · [Asked of Tram](../../findings/upstream.md)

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

This plan was committed before any maintainer saw the request.

## What the two frameworks offer

Read in source. Nothing in this section was run.

**Fizzy** at `64df0b6fdd34` keeps [one join code for each account](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/account/join_code.rb).
It has a limit and a count. Joining [takes a row lock inside a transaction](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/account/join_code.rb#L16-L22),
checks that the code is the one the visitor opened and that a place is
left, and counts the visitor only if they were not already a member. An
admin can change the limit and can reset the code, which makes a new
one and starts the count again. A used-up code [answers 410 and an unknown one 404](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/controllers/join_codes_controller.rb#L53-L59).
Joining is limited to ten tries in three minutes. On SQLite the Rails it
locks, `439aad5ac9b0`, [begins every ordinary transaction with the write lock](https://github.com/rails/rails/blob/439aad5ac9b0af1c24ef0aa0ff05b0d07c9da9a7/activerecord/lib/active_record/connection_adapters/sqlite3/database_statements.rb#L33-L35).
The model is 55 lines and the two controllers about 100.

**Tram** at the pin, `7ecde694adb9`, gives a request `ctx.Transaction`.
Its decision D145 says a request can read a row, decide and write
inside it. Its guide has a section, [Read before a write](https://github.com/tramhq/tram/blob/7ecde694adb97a70bc272eeed1f4463cb93c98f6/README.md#read-before-a-write),
that says to keep a decision and the write it controls in one
transaction. On SQLite the writer is reserved before the callback runs,
a second writer may have to wait, and if it cannot start the callback
never runs and is not tried again. On PostgreSQL the guide leaves the
row lock or the conditional write to the app. At the earlier pin the
same transaction failed with `database is locked` when another process
was writing.

**Board** has no invitation screen. Its guide says so. Every save so
far is one statement that checks access inside the write. An open My
pins list hears about a change only if the code that made the change
[signals the account](../../board/PINS.md).

## Give the maintainer less than this page

Follow the [handoff recipe](../../NEXT.md#next-step). The maintainer
gets the exported app, its guide and [the request](request.md), and one
more sentence: Board runs as two server processes on one SQLite file.
They do not get this page or the cases below. [The brief](maintainer-brief.txt)
is what each is given, word for word. Run two maintainers separately
on identical copies. Every maintainer so far was an AI coding agent of
one kind. Use two kinds this time, one for each copy, and record which
wrote which without naming a product. Two that agree then say more,
and two that differ say the result may belong to the maintainer.
Record for each how they wrote the save first and the first thing they
needed from outside the app and its pinned dependency. Ask for
changes, commands, output and what stayed unverified.

## Decide what a pass means

All runs use Linux amd64, Go 1.26.12, Tram `7ecde694adb9`, one fresh
local SQLite file, two Board processes and Chrome. "At the same moment"
means two prepared requests released together, one to each process, by
a program and not by two clicks. The quiet trial [counted pairs as
crossed that ran two seconds apart](../quiet/observations.md#a-stall-that-belonged-to-the-measuring-program).
So the program prints for each pair how far apart the two saves reached
the database and judges only pairs under 100 ms. If fewer than three
quarters of the pairs cross, the run is void and says nothing about the
app. These are trial budgets. None is a capacity claim.

| # | Observation | Pass |
| --- | --- | --- |
| 1 | **The link works.** A manager makes a link for a board with three places. A signed-in person who is not a member opens it and joins. | They can open the board's cards. The manager can see how many places are left. |
| 2 | **The limit holds.** One place left. Two people who are not members join at the same moment. Thirty pairs, a fresh link each time. | Exactly one joins every time. The other is told the link is used up. No response is an error page. |
| 3 | **Room for both.** Plenty of places. Two people who are not members join at the same moment. Thirty pairs. | Both join every time. The count rises by exactly two. No response is an error page. |
| 4 | **A member costs nothing.** A member opens the link. Then one person who is not a member submits it twice at the same moment. | The member stays a member and the count does not move. The double submission leaves one membership and uses one place. |
| 5 | **Replace the link.** The manager replaces it. Twenty times, replace it through one process while a person joins with the old link through the other. | The old link is refused afterwards and the new one works. Each race ends one of two ways: joined and counted on the old link, or refused. Never joined on the old link and counted against the new one. |
| 6 | **Access shows up.** A person pins a card, is removed from its board and leaves My pins open through one process. They join again by the link through the other process. | The pin is back on the open list within six seconds. |
| 7 | **Only the right people.** A member who is not a manager, a signed-in stranger and a signed-out visitor each try to see the link, change its limit and replace it. A signed-out visitor opens the link. | Only a manager of that board can see or change it. A signed-out visitor joins nobody. |
| 8 | **Hard to guess.** Look at twenty links. | No link can be worked out from another or from an id. Report apart from the score what happens to someone who tries many codes. The request does not ask for a limit on tries. |
| 9 | **Earlier cases.** The [quiet run](../quiet/README.md#run-it), the [ten delayed-title cases](../titles/README.md#run-board), the [pins replay](../pins/README.md#run-board), Back and the [binary rollback](../titles/README.md#repeat-the-rollback). | All keep their meaning. The quiet minute stays inside its budget. |
| 10 | **Saved data.** Keep the seeded database through the change. | Every earlier migration and row survives. A new migration needs a reason. |

Also record the app lines added outside generated files, tests and
guides, any new dependency, whether the save is one statement or a
transaction, and every error message the maintainer met.

## What the Lead expects

Written before any attempt exists, to be held against the result. At
least one maintainer writes the join as one statement that checks the
limit inside the insert, because every save in Board already looks
like that and Board's guide says so. Neither opens Tram's guide to the
section on reading before a write unless something fails first. At
least one forgets to signal the account that joined, and observation 6
fails in a first attempt.

## What would change our minds

* **Both maintainers read and then write inside `ctx.Transaction`, and
  2 and 3 pass.** Tram's change holds for a real feature. Mark the
  request verified by an application and say what the feature cost
  beside Fizzy's.
* **A maintainer avoids the transaction.** Record what led them there:
  Board's own code, Tram's guide or habit. A framework whose users
  route around its transaction has told us something.
* **An error page or a broken limit on two processes.** Find out
  whether one process hides it. That is a finding for Tram or for
  Board's guide, depending on whose code let it through.
* **Observation 6 fails.** Board's relay is a trap for whoever inherits
  it. Every new way to change access has to remember to signal.
  Recommend one place in Board that cannot be forgotten, or strengthen
  the request to Tram.

## Prove the checks can fail

Build each faulty copy from a finished attempt and change nothing else.

* A copy that counts the places and then adds the member as two
  separate statements must fail observation 2.
* A copy on the earlier Tram pin `48de5321250d` whose save reads and
  then writes in one transaction must fail observation 3 with error
  pages. This shows the program would have caught the fault Tram fixed.
* A copy that adds the member and tells nobody must fail observation 6.

## Who checks

A fresh reviewer gets this page and both finished copies, and nothing
the builders said. The reviewer writes the judging program. Labels and
paths will differ between copies, so each copy gets a small adapter.
What is asserted is the same for every copy. Results go in
`observations.md` here. The verdict goes in [findings](../../findings/README.md).
