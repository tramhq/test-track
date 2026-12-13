# Pins after a board move

**Decision.** Is a personal list with changing access rules straightforward to build and maintain using the public Tram dependency? Identify the least costly improvement the evidence supports. Give a builder only [the request](request.md) and the application.

## Public reference

[Fizzy’s pin list](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/controllers/my/pins_controller.rb) starts with the current user’s pins. The [model](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/pin.rb) checks access to the card’s current board. The [request tests](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/test/controllers/my/pins_controller_test.rb) cover moves to accessible and inaccessible boards and loss of membership.

These links establish the comparison from source. The people, names and sequence here are invented. If you run Fizzy, capture its revision, setup and output separately. The reference application is never required to build the Tram app.

## Reviewer procedure

Use [scenario.json](scenario.json) as the input. Each board lists its members. Each card starts on the board named beside it. Lee can move cards and manage Studio membership. Start with no pins and distinct signed-in sessions for all three people.

1. **Pinned.** Mira pins Map and Jules pins Tide. Both pin Signal. Read all three lists.
2. **Moved.** Lee moves Signal to Studio. Confirm the move as Lee. Refresh all three lists before any cleanup can remove an obsolete pin.
3. **Revoked.** Lee revokes Jules’s Studio access. Confirm the change as Lee. Refresh all three lists again.

Collect each list from the actual response or rendered page. Keep every occurrence. Use titles because the fixture titles are unique. Never derive the list from database access rules or the expected answers. A successful empty response and a failed request are different observations. Stop on a failed setup or request.

Save one JSON object per run under `.local/` at the repository root. The top-level keys are `pinned`, `moved` and `revoked`. Each value is an object with keys `Mira`, `Jules` and `Lee`. Values are arrays of titles, including `[]` for an empty list. For example, the **first** snapshot alone looks like this.

```json
{"pinned":{"Mira":["Map","Signal"],"Jules":["Tide","Signal"],"Lee":[]}}
```

Run from the repository root after collecting all three snapshots.

```sh
python3 trials/pins/check.py .local/tram.json
```

The same command accepts a separate Fizzy capture or `-` for standard input. Exit 0 means all nine lists match, ignoring order. Exit 1 means a mismatch or malformed capture. A missing file or bad invocation exits 2.

## What would change our minds?

Mira must lose Signal at the move. Jules must keep it until revocation. Both keep their unrelated cards. Lee has access but never pinned anything. Returning every saved row, deleting everybody’s pin or showing an empty list to everyone should all fail.

Check the full response separately for stale board or card details. Repeat with a restart and verify one user can unpin without affecting another. A matching JSON file alone proves neither the capture’s origin nor these additional behaviors. Before closing the trial, repeat it from a clean checkout and make a disposable faulty copy fail by ignoring the move.

The first run covers sequential requests. Broadcasts, concurrent edits, large lists, restoration after revocation and production throughput remain separate questions.

## A separate question before we run the comparison

Can identical results here conceal different saved preferences? After the last
snapshot, have Lee move Signal back to Commons without anyone touching a pin.
Confirm both people can open it again. Read their lists and Lee’s once more.
A missing pin on a readable card distinguishes forgetting from temporarily
hiding it. The request leaves that choice open, so keep this observation out
of the nine-list score.

Fizzy queues cleanup on a [card move](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/accessible.rb)
and on [access removal](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/access.rb).
On fresh copies, vary just two things.

* Run card cleanup just after the moved snapshot or wait until Signal returns.
* Run membership cleanup just after the revoked snapshot or wait until Signal returns.

Drain the remaining cleanup jobs after the return. Compare all four schedules
with the same uninterrupted user actions. Record the first three snapshots
in every run. For an app without those jobs, run the round trip once and
repeat it across a process restart. If timing alone changes the outcome, a
team needs to choose and test a retention policy before adopting a cleanup
strategy. That result alone would give us no reason to change Tram.

### Run the Rails comparison separately

Use Ruby 4.0.10, Bundler 4.0.18, Git, Bash, Python 3.10+, a C toolchain,
MySQL client headers for the locked driver and libvips. From Test Track
with a local clone of [Fizzy](https://github.com/basecamp/fizzy) containing
the reference commit, run the following.

```sh
trials/pins/replay-fizzy /path/to/fizzy
```

The script extracts the pinned Git tree into a fresh temporary directory,
uses the frozen public bundle and prepares SQLite test databases. It runs
Fizzy’s own pin request and broadcast tests first. Our [integration test](fizzy_test.rb)
creates a separate synthetic account per schedule. Three Rails integration
sessions sign in through Fizzy’s test helper. Requests pin, move and change
membership. The test compares JSON titles with the rendered HTML list,
checks denied reads and counts the selected jobs. Test mail stays local.
This exercises Rails in process with its test queue and forgery protection
disabled. It cannot measure production job timing or browser updates.

Each run leaves four captures and four separate return observations in
`.local/fizzy.*`. The script applies the unchanged nine-list checker only
to the first three snapshots. The `late/late` run leaves both cleanup jobs
pending until the card is back.
