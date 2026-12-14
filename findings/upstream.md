# For Tram

What our findings ask of Tram and what came of each request. Test Track
owns the evidence. The Tram team decides what belongs upstream. Sending
anything to Tram is contact with another team and needs
[Drew's yes](../AGENTS.md#who-decides-what).

A row moves through **drafted** in a finding, **ready** with the smallest
example in Tram's adoption blocker form, **sent** with a link, **answered**
with their decision and **verified** once Board passes on a newer pin
without the workaround. A row can also be **dropped** with the reason.

## Requests

| # | What we would tell Tram | Kind | Evidence | Status |
| --- | --- | --- | --- | --- |
| U1 | Show Back after a teammate revokes access while the reader stays signed in. Chromium restored the old page without a request despite `no-store`. | Guide example | [Finding 001](001-personal-pins.md) | Drafted 13 December 2026. No record that it was sent. |
| U2 | Show a private list beside the public stream example. Two signed-in readers, one membership changes while the update waits, the notice carries no content and each reader reads again under their current login. | Guide example | [Finding 002](002-delayed-titles.md) | Drafted 13 December 2026. No record that it was sent. |

The inheriting Lead could not read Tram's issue tracker. Reading it
needed credentials that could also write to Tram, and the Lead declined
them. Check the tracker by hand for a duplicate before sending either row.

## Friction with no request yet

Each cost a builder or maintainer time. None has justified a change.
Promote one when a second independent case appears.

| # | First confusing step | Workaround | Source |
| --- | --- | --- | --- |
| F1 | `Form: true` on a route named `pins` failed with `pins has a table, remove Form or choose a different form name`. | Name the form `personal_pins` and keep the URL with `Segment: "pins"`. | [Pins observations](../trials/pins/observations.md#cost-and-inheritance) |
| F2 | `go doc` on the pinned dependency wanted more module metadata in an exported copy. | `go list -m -f '{{.Dir}}' github.com/tramhq/tram` located the source. | [Titles observations](../trials/titles/observations.md#what-changed-hands) |
| F3 | Upgrading to `46ec0ae78252` renamed a generated reader that a hand-written query used. The build failed with `undefined: scanBoard`. | Scan the two needed columns beside the query. Tram's upgrade guide explains the rename. We asked for no alias. | [Titles observations](../trials/titles/observations.md#rollback-has-two-parts) |
| F4 | The same upgrade rewrote `db/schema.json`. The earlier generator refused the new dump. | Roll back the module pin, the dump and the generated files together. | Same section |
| F5 | A Go build in an export under a parent with incomplete Git metadata failed obtaining VCS status. | `GOFLAGS=-buildvcs=false`. This is Go's behavior, recorded so nobody blames Tram. | [Board's guide](../board/PINS.md) |

## Read in Tram's source and waiting for a run

Nothing here is a finding. [The current trial](../NEXT.md) decides
whether any of it matters to an application.

| # | What the source says at the pin | What would test it |
| --- | --- | --- |
| I1 | `Broadcast` is a method on a request's context. A job receives a transaction. Nothing else reaches the subscribers. | Change a card from a job or outside the app with a list open. |
| I2 | Subscribers live in one router's memory. Tram's own decision D66 says private streams and delivery across processes need separate evidence. | Edit through a second process with a list open on the first. |
| I3 | A job is enqueued by name alone and takes no arguments. Fizzy's pin job takes the card. | Ask a maintainer for "update the pins for this card later". |
| I4 | Each process opens SQLite with a single connection and a five-second busy timeout. | Hold one slow read and time an unrelated request. |
