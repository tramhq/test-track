# Next assignment · a save that reads before it writes

**Can a Board maintainer add a rule that must read before it saves, and
keep it correct on two server processes?** The quiet trial found that
the pinned Tram [fails such a save at once](trials/quiet/observations.md#a-transaction-that-reads-first-fails-at-once)
when another process is writing. Board has no such save yet. Decide
whether a maintainer walks into it, what the person at the keyboard
then sees and whether Tram's guide would have warned them.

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
  where it cost 19. An edit through the other process shows within two
  seconds. Every earlier case still passes. Keep the
  [rollback check](trials/titles/README.md#repeat-the-rollback).
* Board carries about 450 lines and one table only because of what Tram
  leaves out. [Requests U5 to U8](findings/upstream.md#requests) say
  what would let Board delete them. None has been sent.
* Known limits of the quiet list: a change made by SQL with no request
  shows at the one-minute check. A crash between a change and its
  signal waits for that check too. Nobody ran PostgreSQL, a balancer,
  HTTPS or a third process.
* The Lead, both maintainers and the reviewer of this trial were AI
  coding agents of one kind. No person has repeated a run.

## In flight

Both maintainers finished, and every version they built is saved as a
patch under `trials/quiet/attempts/`. Nothing of the trial lives only in
a container.

**Pull request 2 carries this handoff to `main`.** It is
`trial/quiet-list`, opened on 14 December 2026 after Drew
[widened the brief](AGENTS.md#who-decides-what). It holds the quiet
trial, this page, finding 003 and Board `c32db1f`. Its hosted checks
pass. Two blind reviewers were reading it when this was written. Their
reports go on the pull request with the Lead's answers. If you find it
open, look there first. Post any report that is missing, answer what is
unanswered and merge it [the way AGENTS.md says](AGENTS.md#how-a-change-reaches-main).
If you find it merged, this paragraph is history.

Pull request 1 was merged at `06a02b0` on 14 December 2026 with a merge
commit. The merge deleted its branch, `trial/personal-pins`. Every
commit of it is in `main`.

**Next branch: `pin/tram-head`.** Public Tram moved after our third
finding was published and [changed both faults it reported](#open-questions).
The branch moves Board's pin, repeats the two reproductions and marks
the ledger. It does not exist until this pull request is merged. Work
done for it so far is a disposable copy in a container and can be
repeated from open question 4.

## Next step

Write the plan and its budgets in `trials/<name>/README.md` and commit
it before any maintainer starts. Then start with a clean app. Run from
the root using Go 1.26 or 1.27. Keep the Git history here.

```sh
(
  set -eu
  export GOWORK=off
  unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
  handoff=$(mktemp -d)
  git archive c32db1f board | tar -x -C "$handoff"
  printf 'App in %s. Add the request beside it.\n' "$handoff"
  cd "$handoff/board"
  go tool tram generate --check
  go tool tram test
)
```

A request that fits, to be sharpened before use: "My pins should hold
at most three cards. Pinning a fourth should say so and change
nothing." The rule has to count before it saves. Give a new maintainer
only the app and the request, and say that Board runs as two processes
on one SQLite file. The quiet trial already showed what happens when
that is left out. Record the first attempt and the first need for
outside context before sharing any case.

## Reviewer only

Decide these before reading an attempt.

* Three ways to write the rule can all pass on one process. A count and
  then an insert as two statements can let a fourth pin through. The
  same two inside a transaction can fail with `database is locked`. One
  statement that counts inside the insert does neither. Predict which
  a maintainer writes and record the prediction.
* The sharp case: the same person pins two cards at the same moment
  through both processes, starting from two pins. Exactly one may be
  saved. Neither tab may show an error page. Repeat it enough times to
  cross the saves. The browser case in the quiet trial crossed them
  only sometimes. [`crossed_test.go`](trials/quiet/crossed_test.go)
  crossed them in almost half its pairs.
* Run two processes from the first attempt. In the quiet trial one
  process hid the failure for a whole round.
* Print what each server ran before blaming it. A stall in the quiet
  trial [belonged to the measuring program](trials/quiet/observations.md#a-stall-that-belonged-to-the-measuring-program).
* Keep every earlier case and [the quiet run](trials/quiet/README.md#run-it).
* Ask a maintainer for changes, commands, output and what stayed
  unverified. Never for an account of its reasoning. That brief
  [stopped two maintainers](LOG.md) on 13 December 2026.

## Open questions

Ordered by the decision each could change. Reorder with a [log](LOG.md)
entry.

1. **The save that reads first**, above. It decides how hard to press
   [request U4](findings/upstream.md#requests).
2. **Does PostgreSQL change any verdict?** Every browser trial ran on
   SQLite. Both maintainers said the relay's numbering could skip a
   signal there. The app tests passed on PostgreSQL 17.12 once, before
   the relay.
3. **What does one slow read do to everyone else on SQLite?** Tram
   opens one connection per process. Two writers are now measured. A
   slow reader is not.
4. **Does the quiet list hold on a newer Tram?** Public Tram at
   `7ecde694adb9` slows its stream element after a short-lived
   connection and begins a SQLite transaction with the write lock. Its
   decision log names our finding for both, as D144 and D145. That was
   read in source and not run. Nobody sent it to them. Run the quiet
   measurement, `flap.py` and `crossed_test.go` there in a disposable
   copy. `crossed_test.go` passes only while the fault exists, so
   expect it to fail and rewrite it when the pin moves. Then say in the
   [ledger](findings/upstream.md#requests) what was verified.
5. **What can an adopter pin?** Every upgrade so far moved between
   untagged Tram commits made hours apart. Repeat the saved-state
   upgrade when Tram publishes a release candidate.
6. **Does the relay hold with three processes, a balancer and HTTPS?**
   Each process was reached on its own port.
7. **Can pins move from Fizzy to Board and back?** The vision asks for a
   reversible handoff from Rails with accepted writes intact. Needs a
   machine with Ruby 4.0.10.
8. **Would a person inherit as these agents did?** Every maintainer so
   far whose kind is recorded was an AI coding agent. Try one handoff
   to a person.
9. **What held the browser in the crossed case?** Unknown. It cost a
   wrong lead, not a wrong result.
10. **Which pins should survive a round trip?** A product choice for
    Board, parked. It gives Tram nothing to change.

## Waiting on Drew

* **Send requests to Tram?** [U1 to U9](findings/upstream.md#requests)
  are drafted and unsent. The Lead may not contact the Tram team. The
  Tram team reads this public record and has already acted on U3 and
  U4 without being asked. U7 concerns what a signed-out browser can
  still receive, so it may belong in Tram's private channel.
