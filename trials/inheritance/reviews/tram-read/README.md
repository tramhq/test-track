# Six questions put to Tram's source, 15 December 2026

The corrections of [the inheritance trial](../../README.md) raised
six questions about what Tram gives an app. The Lead had read some of
the answers in Tram's source and wanted them read by somebody who was
not told what to expect. Nothing here was built or run. Every answer
is a reading of public Tram at two revisions: Board's pin
`7ecde694adb9`, and public `main` at `8c87a98e4cc1`.

**Who.** Three fresh AI coding agents of the second kind, started
from an empty folder by [this script](workflow.txt). Two read the
source apart and answered the same six questions. A third got both
answers, tried to show each wrong, and settled where the two
differed. They made 135 tool calls between them in 425 seconds. Each
worked in a clone of its own, made from the Lead's anonymous clone of
Tram, and was told to fetch nothing, run nothing and open nothing on
the network.

**What they were given.** The six questions as [the script](workflow.txt)
has them, the two revisions, and nothing of this trial: not the plan,
not a copy, not a report, and not what the Lead had read.

| File | What it is |
| --- | --- |
| [read-1.txt](read-1.txt) | The first reader's answers, as returned |
| [read-2.txt](read-2.txt) | The second reader's answers, as returned |
| [refute.txt](refute.txt) | The third agent's return: what stands, what does not, and what both missed |

## What stands, in the third agent's words cut short

| Question | The answer that stands | The same at both revisions |
| --- | --- | --- |
| 1. What a refused request gets, and whether an app can give its own page | One fixed table in `app/http.go` answers nine kinds of failure with plain text: 404, 401, 403, 409, 413, 400 twice, 422 with the record's message, and 500. A request that matches no route gets Go's own 404 or 405. There is no setting for an app's own page, for all of them or for one. An action that wants its own page with a status calls `ctx.HTMLStatus` and returns nothing. A form or an id that cannot be read fails in the generated code before the app's action runs, so the action cannot answer it. | Yes. Only a log line changed. |
| 2. A panic in an action | Nothing in Tram catches it on the path of a request. Go's own server logs it with a stack and closes the connection. Under `tram dev` the proxy in front answers 502 with an empty body. | Yes for actions. |
| 3. Where a build's migrations live, and a database that records one the build lacks | They are compiled into the binary. The binary's `migrate`, `db:migrate` and `db:status` stop before any step with "this build lacks an applied migration". A server that only starts does not make that check. | Yes. Later Tram adds a count before each step. |
| 4. A way back | None. No command or function undoes a migration. Tram's documents say to keep the new schema and to try the older binary on a restored copy, started without its `migrate` command. | Yes. The text moved to another file. |
| 5. Which build is running | A running app cannot be asked. No header, no address, no command. At its start it prints one line, `Listening on` and its address. | Yes. |
| 6. A page left open while the server is replaced | The page's stream connects again and gets a fresh snapshot. A server that is stopped closes its open streams, which is what makes the page connect again. Nothing tells the page that the build changed, and nothing reloads it. | Yes for builds. |

## Where the two readers were corrected

* **An app does hold the router.** One reader said an app gets no
  router it could add a route to. The third agent showed that the
  generated `New` returns Tram's router itself, so an app could
  assert its type and add a route that catches everything. No
  document of Tram's describes that, so whether it is meant to work
  is not settled by reading.
* **Line numbers.** The first reader gave lines in two files that do
  not exist or are a few lines off. The third agent gives the right
  ones, and the second reader's were right.
* **One check is older than a reader said.** The refusal when the
  table of applied migrations changes during a run is at the pin
  too. Later Tram adds a count before each step.

## Limits

* **Read, not run.** What a browser gets when an action panics, and
  what Go's own server writes for a request that matches no route,
  were read in Go 1.24.7's source on this machine. Tram asks for Go
  1.26. The trial's own runs saw `404 page not found` from four
  copies, which agrees with the first of these.
* **One body was not settled.** What Go's cross-origin check answers
  a request it refuses, because the Go source on this machine does
  not have that check.
* **Three agents of one kind, and no person.**
* **The questions are the Lead's.** They name the six things the
  corrections touched. A question the Lead did not think of is not
  answered here.
