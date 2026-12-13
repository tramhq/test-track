# Next assignment · leave My pins open

**Can Board keep a quiet list current across two server processes with
fewer repeated reads?** Use the [request](trials/quiet/request.md). Decide
whether ordinary reads should stay, a small application change pays for
itself or a specific gap in Tram deserves a separate example.

## What we know

* [Personal pins](findings/001-personal-pins.md) separates the saved
  preference from current access. [Delayed titles](findings/002-delayed-titles.md)
  checks the responses and the final screen independently. Keep both
  behaviors and the [rollback check](trials/titles/README.md#repeat-the-rollback).
* Board `3d5b09c` includes the application at `509c8fb` and the updated
  guide. It uses two SQLite migrations and public Tram `48de5321250d`.
  Keep that pin for the comparison. A [separate upgrade](trials/titles/observations.md#rollback-has-two-parts)
  to `46ec0ae78252` passed after fixing one custom query. That took no
  change in the delivery design.
* The [quiet run](trials/titles/observations.md#two-server-processes)
  kept a visible pin list open on one process and edited on another.
  All three runs saw the edit. Each minute without an edit cost 19
  version checks. Each check still reads every visible pin. A smaller
  response alone will not answer this question.
* An earlier title already read before a move can briefly appear after
  it. Automatic recovery needs scripts and a connection. Preserve those
  limits when interpreting a pass.

## Start with a clean app

Run from the root using Go 1.26 or 1.27. Keep the Git history here.

```sh
(
  set -eu
  export GOWORK=off
  unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
  handoff=$(mktemp -d)
  git archive 3d5b09c board | tar -x -C "$handoff"
  cp trials/quiet/request.md "$handoff/request.md"
  printf 'App and request in %s\n' "$handoff"
  cd "$handoff/board"
  go tool tram generate --check
  go tool tram test
)
```

Give a new maintainer only that directory. Use [Board's guide](board/PINS.md)
to seed once, pin the poster as both people and pin the map as Maya.
Leave Leo's list open. Keep the same database through the change. Record
the first attempt and first need for outside context before sharing the
following cases.

## Reviewer only

Repeat `.local/browser/bin/python -m trials.titles.idle` after the
[browser setup](trials/pins/README.md#run-board). Count HTTP requests,
other messages and actual database reads separately in the next trial.
A socket can hide repetitive work from the request count. Record any
extra writes and what happens when no tabs are open.

Use three fresh 60-second quiet runs with two processes, one local
SQLite file, one visible tab and two pins. Target a median of at most
two whole-list reads per quiet minute. Check that a committed edit in
the other process reaches the foreground tab within six seconds on the
same local setup. This is twice the old check interval and a trial
budget only. Measure recovery from the moment connectivity returns.

Then lose the connection, edit twice and remove one reader before
reconnecting. Check both readers against fresh pages. Try the simpler
case with a single process too. A change delivered only to subscribers
on the writer's process should fail the two-process check. Inspect
[Tram's public example](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/README.md#watch-replies-arrive)
before attributing a result to Tram. Keep the current design if the
alternative merely shifts equal work elsewhere or loses recovery.
