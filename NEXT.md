# Next assignment · a save that reads before it writes

**Can a Board maintainer add a rule that must read before it saves, and
keep it correct on two server processes?** At Board's pin such a save
[fails at once](trials/quiet/observations.md#a-transaction-that-reads-first-fails-at-once)
when another process is writing. Tram changed that within hours of our
finding. Two things come before the question can be asked fairly. Move
Board to the Tram that holds the change, and answer what a reviewer
found in Board's own code. Then give a maintainer a feature that needs
such a save and see what they write.

[Lead instructions](AGENTS.md) · [Why we got here](LOG.md) · [Baselines](BASELINES.md) · [Asked of Tram](findings/upstream.md)

## State

* Three findings stand. [Personal pins](findings/001-personal-pins.md)
  separates the saved preference from current access. [Delayed titles](findings/002-delayed-titles.md)
  checks the responses and the final screen independently. [The quiet list](findings/003-quiet-list.md)
  keeps My pins current across two processes with a signal and a relay
  that Board owns.
* Board is `c32db1f`. It uses three SQLite migrations and public Tram
  `48de5321250d`. An open My pins page waits on a WebSocket and reads
  again under its own login. A quiet tab costs 1 list read a minute
  where it cost 19. An edit through the other process shows in about
  two seconds, 2.07 s at worst. Every earlier case still passes. Keep
  the [rollback check](trials/titles/README.md#repeat-the-rollback).
* Board carries about 450 lines and one table only because of what Tram
  leaves out. [Requests U5 to U8](findings/upstream.md#requests) say
  what would let Board delete them. None has been sent.
* **Tram answered two requests that nobody sent.** Its team read the
  third finding in this public repository and changed both faults it
  reported, U3 and U4, the same night. Disposable copies of Board on
  Tram `7ecde694adb9` no longer show either fault. Board's pin has not
  moved yet.
* Two blind reviewers read the third trial on 14 December 2026. Their
  [reports and the Lead's answers](trials/quiet/reviews/README.md) are
  with the trial. They found defects in the measuring program, which
  are fixed, and nine small ones in Board's code, which are not yet.
* Known limits of the quiet list: a change made by SQL with no request
  shows at the one-minute check. A crash between a change and its
  signal waits for that check too. Nobody ran several processes on
  PostgreSQL, a balancer, HTTPS or a third process.
* The Lead, both maintainers and both reviewers were AI coding agents
  of one kind. No person has repeated a run.
* **The vision gained a question on 14 December 2026**, from Drew:
  [how far can one binary and a database take us?](VISION.md#how-far-can-one-binary-and-a-database-take-us)
  [benchmarks/](benchmarks/README.md) holds the method and a proposed
  first trial. Nothing there has run. The pin move and the invitation
  trial stay first. The open questions below on the slow read, on
  PostgreSQL and on several copies are where it lands.

## In flight

**Pull request 2 merged on 14 December 2026.** Two branches are in
flight. `vision/benchmarks` is pull request 4 and brought this
paragraph, the vision's new section and [the comparisons page](benchmarks/README.md).
If you are reading this on `main`, it has merged. `pin/tram-head` is
pull request 3. It carries a newer copy of this page. If the two
disagree, that branch is right about the pin move and this one about
the vision. Whichever merges second takes a merge from `main` and
settles both by hand.

**The branch `pin/tram-head`.** It does two jobs in two commits, so
that a changed number can be traced to one of them.

1. **Move Board's pin to Tram `7ecde694adb9`.** A disposable copy
   showed what it takes. `go tool tram generate` rewrites the generated
   models. Then `board/app/models/pin_signals.go` no longer builds,
   because the upgrade renamed two generated helpers it uses:
   `pin_signalColumns` is now `pin_signalProjection` and
   `scanPinSignal` is now `readPinSignalProjection`. That is the second
   upgrade to rename a generated name under hand-written code. The
   first is [friction F3](findings/upstream.md#friction-with-no-request-yet),
   and a second case promotes it to a request. Then set the expected
   results in [`crossed_test.go`](trials/quiet/crossed_test.go) for the
   new Tram, keep a case that opens SQLite the earlier way and must
   still fail, repeat [the quiet run](trials/quiet/README.md#run-it)
   and `flap.py`, and mark U3 and U4 verified in the
   [ledger](findings/upstream.md#requests) if they pass.
2. **Answer the code reviewer's nine points in Board.** They are listed
   with the Lead's answer to each in [the review folder](trials/quiet/reviews/README.md#the-app-code).
   The reviewer's [four tests](trials/quiet/reviews/code-tests/) prove
   the points and belong in Board's own tests once they pass.

The branch is on the remote. Nothing irreplaceable lives outside the
repository.

## Next step

After `pin/tram-head` is on `main`, write the plan and its budgets in
`trials/invite/README.md` and get it onto `main` before any maintainer
starts. Then export the app as it stands. Run from the root using Go
1.26 or 1.27. Keep the Git history here.

```sh
(
  set -eu
  export GOWORK=off
  unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
  board=$(git log -1 --format=%H -- board)
  handoff=$(mktemp -d)
  git archive "$board" board | tar -x -C "$handoff"
  printf 'Board %s in %s. Add the request beside it.\n' "$board" "$handoff"
  cd "$handoff/board"
  go tool tram generate --check
  go tool tram test
)
```

The request, to be committed with the plan: "I manage Night market and
three new people start on Monday. Today I have no way to let them in.
Give me a link I can send them. Whoever opens it while signed in joins
the board. It should stop working once the number of people I chose
have joined. If it gets out, I need to be able to replace it."

It replaces the request this page carried before, a limit of three
pins. [The log](LOG.md) says why. Board's guide says it has no
invitation screen. The reference app has this feature as a join code
with a limit, and its save takes a row lock, checks and counts. Give a
new maintainer only the app, its guide and the request, and say that
Board runs as two processes on one SQLite file. The quiet trial already
showed what happens when that is left out.

## Reviewer only

Decide these before reading an attempt.

* Three ways to write the join can all pass on one process. A count and
  then an insert as two statements can let one person too many in. The
  same two inside a transaction failed with `database is locked` at the
  earlier pin and should now wait. One statement that checks inside the
  write does neither. Predict which a maintainer writes and record the
  prediction.
* The sharp case: one place left, two people who are not members join
  at the same moment through both processes. Exactly one may join.
  Neither may see an error page. Release the two requests together
  from a program. Clicks in a browser cross only sometimes, and the
  quiet trial [was misled by that once](trials/quiet/observations.md#a-stall-that-belonged-to-the-measuring-program).
  Print how far apart the two saves ran and count only the pairs that
  crossed.
* A new member is a new way to gain access. An open My pins list hears
  about it only if the code that adds the member signals the account.
  Check that a pin hidden by a removal comes back on an open list when
  its owner joins again through the other process.
* Build a faulty copy for each check and see it fail. A copy on the
  earlier pin must show the error page the new Tram removed.
* Run two processes from the first attempt. In the quiet trial one
  process hid the failure for a whole round.
* Make the instrument prove it can see the app before it judges. The
  quiet program [once passed an app that still polled](trials/quiet/reviews/README.md#everything-outside-the-app),
  because it knew the list read by its spelling.
* Keep every earlier case and [the quiet run](trials/quiet/README.md#run-it).
* Ask a maintainer for changes, commands, output and what stayed
  unverified. Never for an account of its reasoning. That brief
  [stopped two maintainers](trials/quiet/briefs/maintainer-first-stopped.txt)
  on 13 December 2026.

## Open questions

Ordered by the decision each could change. Reorder with a [log](LOG.md)
entry.

1. **Does Tram's own fix hold for Board?** `pin/tram-head`, above. It
   decides whether U3 and U4 are verified or reopened.
2. **The save that reads first**, above. It decides whether Tram's
   change is enough for a feature a maintainer writes unprompted, and
   whether its guide leads them to it.
3. **What does one slow read do to everyone else on SQLite?** Tram
   keeps SQLite's rollback journal. The Rails that the reference app
   locks turns on write-ahead logging, read in its source and not run.
   In [probes](trials/quiet/observations.md#public-tram-a-few-hours-later)
   on two small Tram apps at `7ecde694adb9`, a read held open for six
   seconds in one process made a save in the other fail after five
   with an error page. Tram's guide
   tells an adopter to back up a running database with `VACUUM INTO`,
   which is a long read. Tram's decision log asks for a full
   application comparison before it changes the journal mode. A trial
   that backs up Board while people save would be that comparison.
4. **Does PostgreSQL change any verdict?** Every browser trial ran on
   SQLite. Both maintainers said the relay's numbering could skip a
   signal there. The app tests passed on PostgreSQL 16 and 17 with one
   process. Nobody ran two.
5. **Does the relay hold with three processes, a balancer and HTTPS?**
   Each process was reached on its own port. [Compare one copy with
   several](benchmarks/README.md#start-with-my-pins) after the PostgreSQL
   check above. How much more work can they finish at the same standard
   of service? What does Board have to own?
6. **What can an adopter pin?** Every upgrade so far moved between
   untagged Tram commits made hours apart, and two of them renamed
   generated names that hand-written code used. Repeat the saved-state
   upgrade when Tram publishes a release candidate.
7. **Does Board run on MySQL?** Tram now says MySQL is first class for
   new and inherited applications. The reference app ships a MySQL
   configuration. Board has never run on it.
8. **Can pins move from Fizzy to Board and back?** The vision asks for a
   reversible handoff from Rails with accepted writes intact. Needs a
   machine with Ruby 4.0.10.
9. **Would a person inherit as these agents did?** Every maintainer so
   far whose kind is recorded was an AI coding agent. Try one handoff
   to a person.
10. **Which pins should survive a round trip?** A product choice for
    Board, parked. It gives Tram nothing to change.

## Waiting on Drew

* **Send requests to Tram?** [U1, U2 and U5 to U9](findings/upstream.md#requests)
  are drafted and unsent. The Lead may not contact the Tram team. The
  Tram team reads this public record and acted on U3 and U4 without
  being asked, so sending may add little. U7 concerns what a signed-out
  browser can still receive, so it may belong in Tram's private
  channel.
