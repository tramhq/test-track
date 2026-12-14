# Delayed titles · 13 December 2026

[Decision](../../findings/002-delayed-titles.md) · [Test plan and commands](README.md) · [Request](request.md)

## What changed hands

A fresh maintainer got Board `5a639c1`, its guide and the [request](request.md).
The [plan](README.md) was recorded at `4ff4489` before the handoff.
Before changing code the maintainer pinned the poster as both Maya and
Leo and pinned the map as Maya. The maintainer used the same demo
database throughout. The original two migrations are still the only ones.

Refreshing the existing list already read the title through the card's
current board. The open document had no way to notice an edit. There was
also no rename action. The maintainer chose managers of the current board
as editors. The request did not settle that policy.

The first need for outside context was how to signal a private change.
`go doc` wanted additional module metadata. `go list -m -f '{{.Dir}}' github.com/tramhq/tram`
located the pinned dependency. The [stream contract](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/app/stream.go#L43-L49)
describes public snapshots on this router. A personal list includes
per-session forms. The maintainer chose a read under the current login.
No Tram checkout, change or consultation was needed.

| Component | What ran |
| --- | --- |
| Board | First build `fbc5446`, in-place refresh `62b229a`, smaller reads `43655a2`, draft recovery `d7f8d36`, rollback `e64af7c`, menu `2206469`, focus `509c8fb` |
| Tram | [`v0.0.0-20261213164257-48de5321250d`](https://github.com/tramhq/tram/tree/48de5321250d36b72c17d9c306bd8b9286251962), Go 1.26.12 on Linux amd64, SQLite via `modernc.org/sqlite v1.64.0` |
| Browser | Python 3.12.14, Playwright 1.62.0, full headless Chromium 156.0.8078.79, Firefox 153.0, WebKit 26.5 |
| Rails | [Fizzy `64df0b6fdd34`](https://github.com/basecamp/fizzy/tree/64df0b6fdd348923989161c127be383ab020779c), Ruby 4.0.10, Bundler 4.0.18, locked Rails 8.2.0.alpha (`439aad5ac9b0`), SQLite |

## What reached the open list

The [replay](replay.py) uses two signed-in browser contexts. Lee moves
Signal to Studio. Lee and Jules pin it above Map and Tide respectively.
A separate editor tab saves **Print at noon** and later **Print at dusk**.
Each row starts fresh. A held response has already come from Board.
The browser receives it only when the test releases it.

| What waited | While it waited | What we observed |
| --- | --- | --- |
| Each reader's first 64-byte notice | Save dusk | Both tabs read dusk once and kept their unrelated pins. |
| Same notices | Save dusk and remove Jules. Confirm the old card link now gives Jules 404. | Lee saw dusk. Jules kept only Tide. Neither new title appeared in Jules's notice or list responses. |
| Faulty copy of the sender | Save dusk and remove Jules, then send the saved noon title to both original recipients | Both screens matched fresh pages. Jules's notice contained noon. The response check rejected that delivery. |
| The HTML list containing noon | Save dusk | The first build showed noon before catching up. The current page discarded that list. A browser observer recorded dusk without noon. |
| The last matching confirmation for noon | Remove Jules, then save dusk | Jules's tab could display noon briefly. Both the HTML and the check had left Board while Jules could read it. Dusk never appeared. The next read matched the fresh Tide-only list. |

The faulty sender is an intentional test substitution, outside Board.
The test reads the title from the editor's page and replaces the body of
a real delayed notice. It requires the ordinary page to load the right
list in either case. The two additional failures we guarded against were
doing nothing and sending an empty list to everyone.

The [separate job test](queue_test.go) enqueued one named Tram job.
At enqueue, both readers could see Noon. With the job still pending,
we removed the second reader and changed the title to Dusk. Both pin
rows remained. When we performed the job, Board's query in the job's
transaction returned Dusk only for the manager. Tram's
[test queue](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/apptest/jobs.go#L17-L23)
takes a handler supplied by the test. This establishes read timing only.
It exercises neither worker registration nor browser delivery.

## What Fizzy sent

The [five integration tests](fizzy_test.rb) signed in as David and
renamed the logo card through HTTP PUT. Kevin and JZ had pins. We
performed only `Card::BroadcastPinUpdatesJob` while holding
`Board::CleanInaccessibleDataJob` separately. We counted each user's
`pins_tray` messages and checked the Turbo action, target and title.

| Sequence in the Rails test adapter | Kevin | JZ |
| --- | --- | --- |
| First rename | Noon twice | Noon twice |
| Same edit after creating only the system watch | Noon once | Noon once |
| Remove JZ with two pin rows still present, then release both jobs | Noon twice | None |
| Two edits before either batch runs | Dusk three times | Dusk three times |
| Release the first batch, edit again, remove JZ and release the rest | Noon twice, then dusk once | Noon twice |

My initial expectation of one job per edit failed. In this fixture a
[title event](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/eventable.rb)
creates a [system comment](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/eventable/system_commenter.rb#L10-L14).
The [comment callback](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/comment.rb#L39-L41)
[creates a watch](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/watchable.rb#L19-L21)
which [touches the card](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/watch.rb#L4).
The [preview flag](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/broadcastable.rb#L11-L16)
is retained and the [callback](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/pinnable.rb#L7)
queues a second job. Priming the watch alone removed that extra send.

The [broadcast](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/pinnable.rb#L29-L32)
selected accessible pins at execution. Cleanup later removed JZ's row
without adding a removal on this tray. This says nothing about other
channels, how a production queue schedules work or what an open Fizzy
browser displays. All 16 upstream tests, four earlier integration cases
and five new cases passed in repeated runs.

## Where the first solution failed

An independent reviewer received clean exports with the request and the
app guide. On `fbc5446` a changed digest caused a full reload. It lost
focus, let one 503 replace the list, and a stopped form submission left
the tab unobserved. The first observer also lost response bodies across
navigation. For that build the replay captured each response before
forwarding it. The current replay checks responses on the open page.

| Revision | Additional observation and result |
| --- | --- |
| `62b229a` | Replace the list in place, stop on page exit, retry failed reads and check the returned list's version. The test can press Enter on the original Unpin after a 503 and act on the right card. |
| `43655a2` | The reviewer confirmed recovery and delayed removals. Submitting a draft after another tab saved a new title returned 404 and lost the draft. The reviewer also reproduced the final confirmation race. |
| `d7f8d36` | A current manager now gets a 409 with both titles and can keep the save or resubmit. The write checks the original board, title and management right together. A matching retry succeeds. |
| `e64af7c` | The reviewer confirmed both choices across another edit and a move. Transient 404 and 503 responses recovered. A delayed last check still showed the pre-move title at 0.4 seconds and agreed with fresh by 3.6 seconds in that run. |
| `509c8fb` | A long title previously pushed the next focused button below a 320 × 480 window. The fix keeps it visible unless the reader already scrolled away. This last fix was verified by the author using the reviewer's example. |

The final ten cases passed in each of the three browser engines. All
three recorded the brief display in `final-check`. Neither that result
nor the observed times imply an upper bound during disconnection.
We also reran the [first trial](../pins/README.md) on Chromium, including
the restart, two faulty copies and eight actual history restores.
Its first text check mistakenly matched the fixture Signal inside
`AbortSignal`. The checker now decodes entities and matches word boundaries.
The intentionally hidden Signal still fails in three responses.

Use the browser setup from the [replay guide](README.md#run-board).
These commands should fail against their respective earlier builds.
For the first one, repeat with `--case canceled` and `--case after-read`.

```sh
py="$PWD/.local/browser/bin/python"
early=$(mktemp -d)
git archive a314b42 board trials | tar -x -C "$early"
(cd "$early" && "$py" -m trials.titles.replay --case recovery)
small=$(mktemp -d)
git archive 07c10c4 board trials | tar -x -C "$small"
(cd "$small" && "$py" -m trials.titles.replay --case narrow)
```

## Cost of an unchanged list

The [change check](../../board/app/controllers/personal_pins.go) computes
a session-specific digest from the visible rows in list order. The
digest only answers whether to read again. Board checks membership in
the [query](../../board/app/models/visible_cards.go) for each request.
A visible tab normally checks every three seconds after the last check
finishes. A changed result costs a list read and a confirmation. An open
tab can miss an intermediate edit. No title notifications are stored.

The [allocation plan](README.md#questions-raised-by-the-first-attempts)
was committed at `42400d8` before measuring. The first query selected
card bodies that neither the digest nor the list used. The second
selects only the summary. The [test](read_test.go) warms up and checks
32 pins in order with zero or 65,536 bytes per body. Each cell is Go
heap bytes per list from three runs of 100 reads each.

| Query | Empty bodies | 2 MiB of bodies |
| --- | --- | --- |
| `62b229a` | 14,629 / 14,628 / 14,618 | 2,111,975 / 2,111,973 / 2,111,962 |
| `43655a2` | 11,780 / 11,780 / 11,781 | 11,296 / 11,296 / 11,296 |

The median increase was 2,097,345 bytes on the first build. The second
stayed within the 65,536-byte budget. Treat the small negative difference
as no observed growth. This measures the model read alone. It gives no
estimate of SQLite page reads, total latency or throughput.

```sh
export GOWORK=off GOMAXPROCS=1
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
work=$(mktemp -d)
for version in 62b229a 43655a2; do
  mkdir "$work/$version"
  git archive "$version" board | tar -x -C "$work/$version"
done
for run in 1 2 3; do
  for version in 62b229a 43655a2; do
    echo "$version, run $run"
    go -C "$work/$version/board" test -count=1 -benchtime=100x -v "$PWD/trials/titles/read_test.go"
  done
done
```

Compared with `5a639c1`, the app at `509c8fb` added 274 lines and
removed 44 across 12 files, excluding generated files, guides and
tests. The [85-line browser view](../../board/app/views/pages/watch_pins.html)
owns retries, confirmation, focus and rollback. If manual refresh were
acceptable the version route and that view could go. The rename,
draft review and smaller query remain useful independently.

## Two server processes

The [plan](README.md#cost-of-leaving-a-tab-open) at `74e9caa` asked
whether an idle tab or missed edits should come first. The initial
attempt counted 19 checks and saw an edit but failed to open a comparison
tab. Playwright's single-page shortcut does not support a second tab.
We created an explicit browser context and repeated all three runs.

| Visible tab with two pins | Quiet HTTP requests in 60 s | Quiet list downloads | Edit from second process |
| --- | --- | --- | --- |
| Run 1 | 19 | 0 | Check, list, check. Matched fresh. |
| Run 2 | 19 | 0 | Check, list, check. Matched fresh. |
| Run 3 | 19 | 0 | Check, list, check. Matched fresh. |

All 57 quiet requests went to `/pin-version`. The handler calls
`ListCards` once per check. We counted browser requests and inspected
that code. No database profiler ran. This is enough to prioritize
[idle work](../../NEXT.md) over a new cross-process delivery API.
Repeat on the current app with `.local/browser/bin/python -m trials.titles.idle`.

## Rollback has two parts

The [binary test](README.md#repeat-the-rollback) starts `5a639c1`,
signs in two invented users and saves two pins. Running the new binary's
`migrate` command twice left every board, membership, card and pin row unchanged. A new tab
followed the rename. A tab still running the old page needed one reload.

On rollback the old server ignored `?version` on `/pins` and sent HTML.
The client kept retrying after a successful unpin. The failure remains
reproducible at `44e7c1c`. Board now uses `GET /pin-version`. Generation
rejected `Form: true` on an index-only route. Dropping that option was
enough. A 404 from the old server triggers a read of the actual `/pins`
page. Only the older signed-in page without a version prompts a reload.
The new tab saw the unpin and the new server read both writes after
restart. This was a stopped-server switch with a held request. It does
not measure uninterrupted traffic through a rolling deployment.

The **source upgrade** is separate. We kept Board pinned and tried
[Tram `46ec0ae78252`](https://github.com/tramhq/tram/tree/46ec0ae782523ee2c692a02406829f187d874391)
in a clean export. On Board `e64af7c` the first generation check named
four stale model files. Regenerating made the move menu fail to compile
with `undefined: scanBoard`. The [upgrade guide](https://github.com/tramhq/tram/blob/46ec0ae782523ee2c692a02406829f187d874391/README.md#L136-L142)
explains the renamed reader and changed column order. The menu only
needs ID and name, so `2206469` [scans those two columns](../../board/app/models/board_access.go)
beside the query. The same code compiles with either version. Keep the
compiler error and the guide. No compatibility alias is needed here.

After that change, regeneration alone changed four generated models
plus `go.mod` and `go.sum`. The full upgrade additionally rewrote
`db/schema.json`, adding the format marker (`"$tram": 2`) and reordering
fields. The earlier generator refused the new dump. Roll back the
module pin, dump and generated files together. The old compiled app
still understood the on-disk database.

Reproduce in a separate directory. Use a checkout containing the
historical commits. Substitute `e64af7c` for `3d5b09c` to see the old
move query fail at build time.

```sh
(
  set -eu
  export GOWORK=off GOFLAGS=-buildvcs=false
  unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
  work=$(mktemp -d)
  git archive 3d5b09c board trials | tar -x -C "$work"
  cd "$work/board"
  go tool tram db:migrate
  go get github.com/tramhq/tram@v0.0.0-20261213202332-46ec0ae78252
  go mod tidy
  go tool tram db:status
  go tool tram db:migrate
  go mod tidy
  go tool tram generate --check
  go tool tram test
  go test -count=1 ../trials/titles/queue_test.go
)
```

In an export under a parent with incomplete Git metadata, the Go build
failed obtaining VCS status. The flag above disables stamping in that
copy. A normal checkout passed without it.

## Verification boundaries

The pinned app passed module verification, generation checks before
and after `go tool tram test`, `go vet` and Go race checks on 1.26.12
and 1.27.5. The public starter ran separately on 1.27.5. The app and
test job passed on SQLite and a dedicated PostgreSQL 17.12 instance
with Tram `48de5321250d` and `46ec0ae78252`. To repeat the latter database
check, set `TRAM_TEST_POSTGRES_URL`
to an empty PostgreSQL test database with permission to create schemas,
then run `go -C board test -count=1 ./...` and the job check.

The browser runs used SQLite. The newer Tram build passed all ten
Chromium cases and rollback after regeneration. We also repeated the
delayed removal and rollback after the full migration. The two additional
engines ran against the repository's pin. No live Rails process delivered
to a browser. No result measures production infrastructure.

Later on 13 December, the public branch changed again, including
`apptest/jobs.go`. We repeated the full upgrade recipe with
[`v0.0.0-20261213204813-35023b1de938`](https://github.com/tramhq/tram/tree/35023b1de938c6636b8f5ca13e0ccdaf684c0bdc).
The SQLite app tests, test job, vet, ten Chromium cases and rollback
passed without further edits. The repository pin is unchanged.
