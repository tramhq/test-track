# Which refusals an app on Tram can answer with its own page: a run

[The finding](../../../../findings/005-arranged-pins.md#what-tram-gives) · [Row F18 of the ledger](../../../../findings/upstream.md#friction-with-no-request-yet) · [The check that asked for it](../pr14/README.md#the-check-of-the-answers) · [The script and its briefs](workflow.txt)

Finding 005 and row F18 said of several refusals that no action of
an app's can answer them, so that an app which wants its own page
there has only a wrapper round the router. Agents had read that in
Tram's source more than once. Nobody had run it. On 15 December 2026 the
check of the Lead's answers showed the sentence too wide for forms,
and the Lead had three agents run all of it at Board's pin,
`7ecde694adb9`.

## Who ran what

Three AI coding agents of the second kind, each with a clone of its
own from the public repository at `main`. None was told what the
finding says or what the Lead expected, and each was told not to
open the findings, the log, the handoff or the reviews.

| File | Who wrote it and what it did |
| --- | --- |
| [fresh.txt](fresh.txt) | An agent that made a fresh app the way `bin/try-tram` does, gave it one table, a form with a whole-number field and sign-in, and tried six refusals against the running server |
| [board.txt](board.txt) | An agent that did the same in a copy of Board, and ran Board's tests before and after |
| [refute.txt](refute.txt) | An agent given both reports. It made a fresh app of its own, repeated each claim from the lines the two give, and tried to break each |
| [workflow.txt](workflow.txt) | The Lead's script, with every brief in it. The word that names the kind of agent is replaced by `<second kind>` |

The returns are as they came, with a last line break added. The
three made 137 tool calls in 723 seconds, by the tool's own notice.

Each was asked the same thing of six cases: what the app answers as
it stands, and whether the app's own code can make that answer a
page of its own, with its layout and a sentence, without wrapping
the router's handler and without changing Tram or a generated file
by hand.

## What they found

All three got the same answers from an app as it stands. Each is
plain text.

| The request | Tram answers | The app's own page, without a wrapper |
| --- | --- | --- |
| An address that matches no route | 404, `404 page not found` | **Yes.** In `main.go` the generated router is asserted to Tram's router type and a route is registered for the pattern `/`. All three did it. It also takes over every answer to a wrong method, which had been a 405 with an `Allow` header, and the app's tests do not see it, because they build the router without `main.go` |
| A method the route does not take | 405, `Method Not Allowed`, with an `Allow` header | **In part.** A route with no method for each address, written by hand in `main.go`. The `Allow` header is lost, because an action has no way to set a header |
| An id in the address that is not a number | 404, `404 page not found` | **For the page of one record.** The route is declared a second way in the route table, so that the action gets the id as text and reads it itself. Registering the same address again in `main.go` stops the server at start. In Board the routes nested under a card still read the id in generated code |
| A form field that is not the whole number the route table names | 400, `Invalid form` | **Yes.** The field is taken out of the route's list and read in the action. A signed-out person then gets a 401 where they got a 400 |
| A form body that cannot be read, or one too large | 400, `Invalid form`, or 413 | **Only outside the route table.** The generated router reads the form for every such route before the action runs. Taking the route out of the table and registering it in `main.go` works, and in Board it broke twenty tests, which no longer found the route |
| A write from another origin | 403, with a sentence from Go's own library | **No.** The check runs in front of the routes, inside the handler that the generated router embeds. No setting or hook reaches it. The one exported name that does is that embedded handler, and to replace it is to wrap it. A catch-all route does not see it |
| A signed-in write with no form token or a wrong one | 403, `Forbidden` | **Yes, from the action**, which is the way Tram's guide shows. The action gets the error and can send a page |

## What the Lead takes from it

* The finding was wrong about an address that is not
  there. An app can answer it with a few lines in `main.go` and a
  view. Neither maintainer who wrapped the router used that way, and
  Tram's guide does not show it.
* It was right about a request from another origin: the run found
  no way to answer one short of a wrapper. It was right only in part
  about the other two. An id can be answered for the page of one
  record, by declaring the route another way. A form body the router
  cannot read can be answered by taking the route out of the route
  table, which in Board broke twenty tests. Short of those changes
  to how routes are declared, a wrapper is what answers them. An
  earlier version of this page called all three "what a wrapper is
  still for", and [a check](../pr14/README.md#the-third-check) held
  that against the table above.
* The catch-all is not free. It turns a 405 into a 404 page, and a
  test of the app does not exercise it.
* A missing or wrong form token needs no wrapper. The action gets
  the error, as Tram's guide shows for an expired form.

## What this does not show

* **Public `main` was not run.** It was read, and the table of
  refusals there is the same.
* **Three agents of one kind in twelve minutes.** No person has
  repeated it. The apps they built were on the Lead's machine and
  are not saved. Each report quotes the lines that matter.
* **The third agent's shell once ran in the Lead's own checkout.**
  By its report, one command changed folder in the background. It
  made a test file there, ran it and deleted it, and a listing
  showed it the names of files the Lead had changed. It says it
  opened none. The Lead found the checkout with its own changes and
  nothing else.
* **Nested routes, uploads, streams and PostgreSQL** are in the
  agents' own lists of what they did not check.
* **Whether anyone wants these pages.** That is [the finding's open
  question](../../../../findings/005-arranged-pins.md#what-would-change-the-leads-mind),
  and this run does not bear on it.
