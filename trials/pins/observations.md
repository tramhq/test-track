# Pins · 13 December 2026

[Decision](../../findings/001-personal-pins.md) · [Run the checks](README.md) · [Original request](request.md)

## What ran

| Baseline | Version |
| --- | --- |
| Test Track | Initial setup `3262e30`, generated starter `57d16c7`, independent first app `807f1a1`, management UI `5322b73`, history fix `5a639c1`, expanded checks `7c6a3d0` |
| [Tram](https://github.com/tramhq/tram/tree/48de5321250d36b72c17d9c306bd8b9286251962) | `v0.0.0-20261213164257-48de5321250d`, SQLite via `modernc.org/sqlite v1.64.0` |
| [Fizzy](https://github.com/basecamp/fizzy/tree/64df0b6fdd348923989161c127be383ab020779c) | Ruby 4.0.10, Bundler 4.0.18, locked Rails 8.2.0.alpha (`439aad5ac9b0`), SQLite 3.54.1 |
| Tools | Linux amd64, Go 1.27.5 with a second check on 1.26.12, Python 3.12.14, Playwright 1.62.0, full Chromium 156.0.8078.79 headless |

The first `go` on the path rejected `go env GOVERSION`. A Go toolchain
and network access for public dependencies resolved setup. Rails needed
Ruby, native build dependencies and libvips. Its first database preparation
failed without libvips. The four evaluator controls and the disposable
Tram starter passed independently of the app.

## Fresh lists

We used [one fixture](scenario.json) and separate captures. Board ran
through the browser uninterrupted and again with a restart after each
snapshot. Fizzy ran through three Rails integration sessions per schedule.
Its 16 upstream tests passed first. The four additional tests matched
JSON and HTML, checked jobs and denied reads, and wrote fresh captures.

| After | Mira | Jules | Lee |
| --- | --- | --- | --- |
| Pinning | Map, Signal | Signal, Tide | Empty |
| Moving Signal to Studio | Map | Signal, Tide | Empty |
| Removing Jules from Studio | Map | Tide | Empty |

Direct reads of the inaccessible card gave 404. No forbidden Signal
details appeared in those users’ pin responses. Both Board runs survived
a new login. Unpinning Signal as Mira after its return left Jules’s pin
in place. In an independent HTTP replay the reviewer removed Jules
from **Commons instead**. Jules kept only Signal, then lost it on return.
A stale unpin by Mira after the move gave 404.

Two faulty copies test different claims. Ignoring membership in the pin
query failed at `moved` for Mira. Adding hidden Signal text passed every
title check but failed inspection of three responses. The reviewer also
forced the original board in a separate copy and caught the same first
mismatch.

## Who still had a Signal pin when Lee moved it back?

Everyone could open Signal in Commons. Nobody touched a pin during the
round trip. The table shows who found Signal on their personal list
after all selected cleanup completed.

| Application | Card cleanup | Membership cleanup | Signal visible in My pins |
| --- | --- | --- | --- |
| Board, both runs | None | None | Mira and Jules |
| Fizzy | After return | After return | Mira and Jules |
| Fizzy | After move | After return | Jules |
| Fizzy | After return | After revocation | Mira |
| Fizzy | After move | After revocation | Neither |

The [card cleanup](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/accessible.rb#L12)
looks up members of the card’s board when it runs. The
[board cleanup](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/board/accessible.rb#L43)
deletes the removed member’s pins for cards still there. Moving the card
back before either job can therefore save both preferences. The Rails
test controlled job order, with two card jobs and one membership job
executed per schedule. It says nothing about their frequency in production.

## Back in the same session

On the older app, leave My pins via Map as Mira. Without changing Mira’s
session, have Lee move Signal. Go Back as Mira. Compare with a fresh
`GET /pins`. Tram already [documents the browser behavior](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/DECISIONS.md#when-back-restores-the-whole-page).
Here a different account changed access while the session cookie stayed put.

| Independent reviewer’s Back check | `5322b73` | `5a639c1` with scripts |
| --- | --- | --- |
| Mira after move | Signal in Commons | No Signal |
| Jules after move | Signal in Commons | Signal in Studio |
| Jules after revocation | Signal in Studio | No Signal |

Both builds sent `Cache-Control: no-store`. The old document returned
without a request. The new page had no rows at the persisted `pageshow`
sample and made one new GET. The expanded check also covers card links,
All cards and Jules’s Boards. All eight cases failed before the fix,
passed with scripts in four successive runs, and failed with scripts
disabled. Chrome for Testing 151.0.7922.34 reproduced all three outcomes
and passed the full Board replay. Reproduce both failures after
[setting up the browser](README.md#run-board).

```sh
old=$(mktemp -d)
git archive b4e63c9 | tar -x -C "$old"
cp trials/pins/replay.py trials/pins/history.py "$old/trials/pins/"
.local/browser/bin/python "$old/trials/pins/history.py"
.local/browser/bin/python trials/pins/history.py --no-javascript
```

Each command running Python should report stale documents in the tested
Chromium builds. Playwright’s Firefox 153.0 and WebKit 26.5 on Linux
made fresh requests on all eight Back navigations in each of the three
conditions. Even the old build showed the right pages. Those runs cannot
establish whether the restoration handler works. Repeat each command
with `--engine firefox` or `--engine webkit` to check that distinction.

The [page script](../../board/app/views/pages/navigation.html)
costs one request per restored view and discards unsent selections. Only
the card, list and board pages use it. These DOM observations cannot
exclude a transient frame or establish behavior in other builds, offline,
in open tabs or during concurrent edits.

## Cost and inheritance

The builder got only the starter and request. The guide’s single-column
example led to `go doc github.com/tramhq/tram/db.Migrator.AddUniqueIndex`.
The builder also read package source to check references, form binding
and session behavior. The first generator error was
`pins has a table, remove Form or choose a different form name`.
Removing `Form` added a generated model parameter. The separate
[form name and segment](../../board/config/routes.go) kept the handler
free to parse one strict card ID and one boolean.

The app owns the [69-line access and pin model](../../board/app/models/visible_cards.go),
[37-line pin controller](../../board/app/controllers/personal_pins.go),
constraints, views and tests. These are file sizes, not total feature cost.
The first build exercised moves by changing test rows. We added manager
actions so the reviewer could change access through ordinary signed-in
requests. The reviewer received clean exports of `5322b73` and `5a639c1`,
the procedure, fixture and run instructions without the builder’s reasoning.
Their first obstacle was setting up three accounts from a two-person demo.
The [standalone setup](README.md#run-the-exact-three-person-fixture-by-hand)
now fills that gap.

## Repeat the saved-state check

From a Git checkout, start a disposable copy of the first app.

```sh
export GOWORK=off
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
work=$(mktemp -d)
mkdir "$work/old" "$work/new"
git archive 807f1a1 board | tar -x -C "$work/old"
git archive 5a639c1 board | tar -x -C "$work/new"
(cd "$work/old/board" && go tool tram db:migrate && go run ./cmd/demo && go tool tram dev)
```

Use two browser profiles. Both people pin **Print the posters**. Maya also
pins **Map the side entrance**. Stop with Ctrl+C. Keep the browser sessions.
In the same shell, use a copy of the stopped database.

```sh
python3 - "$work/old/board/tram.sqlite3" "$work/try.sqlite3" <<'PY'
import sqlite3, sys
with sqlite3.connect(sys.argv[1]) as source, sqlite3.connect(sys.argv[2]) as target:
    source.backup(target)
PY
(
  set -e
  cd "$work/new/board"
  export DATABASE_URL="$work/try.sqlite3"
  go tool tram db:status
  go tool tram db:migrate
  go tool tram db:status
  go tool tram db:migrate
  go tool tram dev
)
```

We saw one pending migration, then none. The three pins, four cards,
three boards and five memberships retained their original values.
No existing member became a manager. Refresh both lists. Unpin the
poster as Maya, then stop the server. To test the older reader only,
run the following without running its migrations.

```sh
(cd "$work/old/board" && DATABASE_URL="$work/try.sqlite3" go tool tram dev)
```

Maya still had the map and Leo still had the poster. The schema stayed
upgraded. This checks one backwards-compatible read after a new write.

## Two public Tram upgrades

We tried each revision separately in a disposable checkout. Inside
`board/`, run `go get github.com/tramhq/tram@fc37cfcda2e2` (or use
the other hash below) and `go mod tidy`. Point `db:status` and
`db:migrate` at a fresh copy of the
upgraded database above. Unset `DATABASE_URL` before running the
[Board checks](README.md#run-board).

| Tram revision | Resolved version | Test Track checkout |
| --- | --- | --- |
| `4c2061f34de3d37be3bb857ad0738302d5f9730c` | `v0.0.0-20261213173005-4c2061f34de3` | `5a639c1` |
| `fc37cfcda2e2d58eebe235513a260b1ab79bdbde` | `v0.0.0-20261213174153-fc37cfcda2e2` | `8ed3f3c` |

Only `go.mod` and `go.sum` changed. Both runs preserved all four tables
including the two remaining pins. Generation, tests, vet and both
browser checks passed. The research app retains its original dependency.
