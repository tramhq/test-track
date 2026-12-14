# Leave My pins open

[Request](request.md) · [Starting numbers](../titles/observations.md#two-server-processes) · [Handoff](../../NEXT.md) · [Baselines](../../BASELINES.md)

**Decision before building.** Board checks for changes every three
seconds from every open tab. Each check reads the whole list. Can a
maintainer cut that quiet work and still pass every earlier case across
two server processes? Three verdicts are possible. Keep the ordinary
reads and publish their price. Keep a small application change. Or show
the exact place where Tram's live updates stop short of a private list.

This plan was committed before any maintainer saw the request. The
[first budgets](https://github.com/tramhq/test-track/blob/48535b6d5b61ff6bdf9318d3ed9c2f15c7aa41be5cf0359ade35b3b34a2a3c77/NEXT.md#reviewer-only)
came from the earlier Lead. The rest are the inheriting Lead's
additions. That link and the recipe below point at the handoff as it
stood at `48535b6`. Today's handoff describes a later trial.

## What the two frameworks offer

Read in source. Nothing in this section was run.

**Fizzy** at `64df0b6fdd34` gives each person a private stream. A
[job that takes the card](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/jobs/card/broadcast_pin_updates_job.rb)
picks the readers when it runs and
[sends each one a rendered pin](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/pinnable.rb#L29-L32).
Its [cable configuration](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/config/cable.yml)
uses Solid Cable with a polling interval of a tenth of a second. A Rails
process with listeners pays for those small reads whether one tab is open
or a thousand. Delivery crosses processes through the database. An idle
tab reads no list.

**Tram** at the pin offers [`StreamUpdates` and `Broadcast`](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/app/stream.go#L43-L49).
A broadcast carries no data. Each subscriber renders its own snapshot.
That matches [what finding 002 chose](../../findings/002-delayed-titles.md).
The subscribers live in one router's memory and `Broadcast` is a method
on a request. Tram's guide calls the snapshots public and its
[decision log](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/DECISIONS.md#d66-keep-an-open-discussion-current)
says private streams and delivery across processes need separate evidence.

Board today pays per tab. Rails pays per process. Tram's stream pays
nothing while quiet and reaches one process. The trial measures which
of these a maintainer lands on and what it costs to finish the job.

## Give the maintainer less than this page

Follow the [handoff recipe](https://github.com/tramhq/test-track/blob/48535b6d5b61ff6bdf9318d3ed9c2f15c7aa41be5cf0359ade35b3b34a2a3c77/NEXT.md#next-step).
The maintainer gets the exported app, its guide and [the request](request.md). They do
not get this page, the two-process condition or the reference notes.
Run two maintainers separately on identical copies. One attempt is an
anecdote. Record for each who they were, what they chose first and the
first thing they needed from outside the app and its pinned dependency.
Then share the cases below and record the second attempt.

## Decide what a pass means

Count at the database, not in the browser. A socket or a held request
moves work off the request count. [`measure.py`](measure.py) builds the
app unchanged against a scratch copy of its Tram. In that copy
[`counted.go`](counted.go) logs every SQL statement for each process.
Nothing in `board/` changes. Before trusting it, point it at Board
`3d5b09c`. It must report the known baseline of 19 list reads in a quiet
minute for one tab. An instrument that cannot reproduce the old number
cannot judge the new one. [It does](observations.md#the-old-app).

All runs use Linux amd64, Go 1.26.12, Tram `48de5321250d`, one fresh
local SQLite file, two Board processes and Chrome. The reader is on one
process. Edits arrive through the other. These are trial budgets. None
is a user requirement or a capacity claim.

| # | Observation | Pass |
| --- | --- | --- |
| 1 | **Quiet work, one tab.** Three 60-second runs, one visible tab, two pins. Count whole-list reads, session lookups, other statements, HTTP requests and socket frames on both processes. | Median of at most two whole-list reads. |
| 2 | **Quiet work, eight tabs.** Same reader, eight visible tabs. | Report the count. Reads that grow in step with tabs mean the polling moved and did not shrink. |
| 3 | **No tabs.** Both processes running, nothing open. | Report every statement. Standing work with nobody watching is a cost. |
| 4 | **Fresh across processes.** Rename through the other process. | The open list matches a fresh page within six seconds, three runs of three. |
| 5 | **Fresh on one process.** The same edit with a single process. | Same budget. |
| 6 | **A write that is not a request.** Change the title with a direct SQL update on the same file. This stands in for a job, a console or a repair. | Report it apart from the score. The request names a teammate. |
| 7 | **Away and back.** Take the reader offline. Rename twice. Remove the reader from the board. Reconnect. | Within six seconds of reconnecting the list matches a fresh page. No title saved after the removal reaches that browser in any response or frame. The other reader sees the latest title. |
| 8 | **Signed out elsewhere.** Sign out in a second tab. | The first tab stops receiving private content within six seconds. |
| 9 | **Earlier cases.** The [ten delayed-title cases](../titles/README.md#run-board), the [pins replay](../pins/README.md#run-board), Back and the [binary rollback](../titles/README.md#repeat-the-rollback). | All keep their meaning. A reviewer may change how a case holds a message. Never what it asserts. |
| 10 | **Saved data.** Keep the seeded database through the change. | Both migrations and every row survive. A new migration needs a reason. |

Also record the app lines added outside generated files, tests and
guides, any new dependency and what could be deleted if polling stayed.

## What would change our minds

* **App code alone passes 1, 4, 5, 7, 8, 9 and 10.** Keep it in Board.
  Publish the pattern and what the app had to own. That would be a
  third finding with no change for Tram. Ask why we keep choosing
  questions that end there.
* **It passes on one process and fails on two.** Tram's own open item,
  seen from an application. Write down the smallest thing that would
  have let the maintainer finish.
* **Nothing beats polling without losing a case.** Keep polling and
  publish its price per tab.

## Prove the checks can fail

* A copy that tells only the writer's process must fail observation 4.
* A copy that never checks again must fail observations 4 and 7.
* The measuring program on the old app must count 19, as above.

Results go in [observations](observations.md). The verdict goes in
[findings](../../findings/README.md).

## Run it

Use the [browser setup](../pins/README.md#run-board) from the pins
trial. It makes the Python below. A plain `python3` has no Playwright.

```sh
py=.local/browser/bin/python
$py -m trials.quiet.measure                      # every observation, about 12 minutes
$py -m trials.quiet.measure --only quiet         # observation 1
$py -m trials.quiet.measure --app ../copy/board  # judge another copy
$py -m trials.quiet.measure --only fresh --only away --control deaf
$py -m trials.quiet.measure --only direct --direct-wait 75   # time an app's slow check
$py -m trials.quiet.measure --only crossed       # two saves at one moment
$py -m trials.quiet.measure --only phase         # saves timed to land just after a relay read
QUIET_TIMELINE=1 $py -m trials.quiet.measure --only crossed   # and each server's statements around a slow pair
go -C board test -count=1 -v ../trials/quiet/crossed_test.go  # the same without a browser or an app
```

The fourth line is the second control. The reader's pages load and submit
forms but can never check again. It must end with observations 4 and 7
outside their budgets.

## Changed after the plan was committed

The observations and budgets above stand as written at `48535b6`. The
measuring program differs from the plan. The first four differences
were settled on the old app, before reading either maintainer's work.
Each later one says when it came.

* The plan said to log HTTP requests in each process. The program counts
  them in the browser, by method and path. Statements are still logged
  in each process.
* A Go overlay cannot replace files in the module cache. The program
  copies Tram to a scratch directory and points a scratch `go.mod` at it.
* Observation 7 cuts real connections through a small relay and also
  tells the browser it is offline. After the reader returns it saves one
  more title. A removed reader who is connected again is the sharper
  case.
* Observation 8 signs out twice, once through each process.
* Three cases were added that the plan does not list: `deploy`,
  `handover` and `crossed`. Each is reported apart from the ten
  observations. The last two were written after reading the
  maintainers' designs, to break them.
* `--direct-wait` lets observation 6 wait longer than 12 seconds, to
  time an app's slow check.
* [`crossed_test.go`](crossed_test.go) is not part of the plan. It
  [records a fault](observations.md#a-transaction-that-reads-first-fails-at-once)
  in how Tram `48de5321250d` opened SQLite. Since Board's pin moved it
  expects no failure through Tram's connections, and it still opens
  the file the earlier way to prove it can see the fault.

Two [blind reviews](reviews/README.md) on 14 December 2026 found
defects in the program. These changes answer them. Each was proved on
a copy made to fail.

* **Observation 8 is stricter than the plan.** A private list that
  stays on screen after sign-out now fails it. The plan only asked that
  no later title arrive.
* The program stops if loading the reader's list runs no statement it
  recognises as a list read. It knows that read by its spelling. An old
  app with one table name quoted polled 19 times a minute and passed
  observation 1 before this.
* The program stops if the app prepares a statement. The counter logs a
  prepared statement once and would count its later runs as nothing.
* `crossed` gives the second editor a browser context of its own,
  prints how far apart the two updates ran and judges only pairs under
  100 ms. It fails when fewer than three quarters of the pairs cross.
* `phase` is new. It aims each save a few milliseconds after the
  reader's process has looked for signals, the slowest moment. It
  knows the relay read by its spelling too. Board must show one. A
  copy without a relay is reported as not run.
* `crossed_test.go` arranges the crossing so that it does not depend on
  how many CPUs the machine has.
* The program downloads Tram's module before it looks for it, so a
  cold cache no longer stops the run.
* The hosted check also counts the old app at `3d5b09c` and passes only
  if that run ends outside the budget of observation 1.
