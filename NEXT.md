# Next assignment · a late title change

**Can the same Board app update an already-open pin list after a delay
without sending the new title to someone who lost access while waiting?**
Decide whether a fresh read in app code is sufficient or the public
delivery tools leave a recurring gap.

## Starting evidence

* [First decision](findings/001-personal-pins.md) and [replays](trials/pins/README.md).
  The independent builder started at `57d16c7`. The reviewer checked
  `5322b73` and `5a639c1`. Keep Board at `5a639c1` as the next baseline
  with Tram `48de5321250d` and both SQLite migrations.
* Board retains hidden pins and checks membership on every fresh read.
  Fizzy’s queued cleanup changed which preferences survived a round trip.
  A restored browser document can still be stale with scripts disabled.
  We have no evidence yet about an open tab receiving a delayed update.
* The pinned [Fizzy broadcast tests](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/test/models/card/pinnable_test.rb)
  passed in the Rails run. Read the [delivery code](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/pinnable.rb)
  before designing the comparison. The first trial controlled cleanup
  jobs only.

## Prepare a clean inheritance trial

From the repository root with Go 1.26 or 1.27, run

```sh
(
  set -eu
  export GOWORK=off
  unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
  handoff=$(mktemp -d)
  printf 'App and request in %s\n' "$handoff"
  git archive 5a639c1 board | tar -x -C "$handoff"
  cp trials/titles/request.md "$handoff/request.md"
  cd "$handoff/board"
  go tool tram generate --check
  go tool tram test
)
```

Give a fresh maintainer only that directory. Keep the original history
here, including the saved-state [upgrade recipe](trials/pins/observations.md#repeat-the-saved-state-check).
Use [Board’s own guide](board/PINS.md) to seed a development copy once.
Have both people pin the poster and Maya pin the map before changing code.
Keep that database through the change. Record the first attempt and the
first need for outside context before sharing the reviewer’s cases.

## Reviewer only

Start by asking what refreshing the page already achieves. Then hold a
title update, remove one reader’s access and release it. Check the bytes
sent to each session as well as the displayed titles. The remaining
reader should see the current title. A revoked reader receiving the new
title is a failure even if the page hides it. Compare against a broken
copy that chooses recipients only at enqueue time. Keep job execution
and permission changes separately observable. No framework change is
requested.
