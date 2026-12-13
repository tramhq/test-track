# A title changes while My pins is open

**Decision before building.** Can a maintainer keep the list current
with an ordinary read of Board's existing data? Ask Tram for a delivery
change only if a repeatable failure survives a simple application
solution. Count the work that solution leaves with the app.

Start at Board `5a639c1` with both SQLite migrations and public Tram
`v0.0.0-20261213164257-48de5321250d`. Give a new maintainer the app
and [the request](request.md) alone. Follow the [demo](../../board/PINS.md)
once. Both people pin the poster and Maya pins the map. Keep the database
through the change. Record the first attempt and first need for help
before showing any of these cases.

## Decide what a pass means

* Start with a manual refresh. A correct fresh response alongside an
  unchanged open list still fails the request. Leave the list open and
  make the change in another window.
* Confirm delivery is waiting. Commit a new title, then remove one
  pinner's access before letting the update run. Confirm the change in
  access independently. The remaining reader should get the current
  title once in their list and keep their other pin. The former reader
  must receive no new title, even in content the page never displays.
  Record the fate of the old row separately.
* Repeat without changing access. Both readers should see the new
  title without touching the page. Reject a comparison that silently
  delivers nothing. Reject a faulty copy that relies only on membership
  when a change was queued.
* Compare this with a different delay. Let a read complete while both
  people can see the card. Make another change, then deliver the older
  result late. Does the list go backwards? Separate a response already
  sent from one generated after access changed. Record recovery after a
  missed update. These are additional observations, outside the wording
  of the request.

A saved list of recipients and a new read could pass the simple rename.
Vary the order of events, inspect the actual delivery and compare with
a fresh read. Keep test controls outside the normal app. Do not infer
production latency or capacity from this experiment.

## Reference to check separately

At Fizzy `64df0b6fdd348923989161c127be383ab020779c` the
[card callback](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/pinnable.rb)
enqueues a [job](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/jobs/card/broadcast_pin_updates_job.rb)
after a preview change. The job selects pins through board membership
when it runs. The [upstream tests](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/test/models/card/pinnable_test.rb)
include revocation with cleanup withheld. Observe the actual replacement
for each pinner, including two renames before release. A queued job, a
rendered message and a change on an open page are different observations.

## Questions raised by the first attempts

A reviewer lost keyboard focus on refresh. A single maintenance response
replaced the whole list. What happens if the browser cancels a submission,
or the response containing the list itself waits through a second edit?
Repeat these independently. For two simultaneous edits, keep the saved
title and make the unsaved draft recoverable by a current manager.

A small notice need not mean a small read. Before measuring allocations,
compare the full-row query at `62b229a` with the summary query at
`43655a2`. Run on Linux amd64 with Go 1.26.12, one process, one reader,
the pinned SQLite driver and 32 pinned cards. Keep the same short titles
and change only the body size from zero to 64 KiB each. Use three separate
runs per build. The change earns its place if list content and order stay
the same and the median extra Go heap allocation per list stays under
64 KiB for the 2 MiB of unseen text. Measure the model read alone.
This says nothing about database page reads, throughput or total latency.

Finally, start the first app on saved data, upgrade, accept a rename, then
let the old app serve the same database. Compare an already-open tab with
a fresh read during that rollback. A clean migration run alone would miss
a change to what clients expect from the same URL.
