# Next assignment · leave My pins open

**Can Board keep a quiet list current across two server processes with
fewer repeated reads?** Use the [request](trials/quiet/request.md). Decide
whether ordinary reads should stay, a small application change pays for
itself or a specific gap in Tram deserves a separate example.

[Lead instructions](AGENTS.md) · [Why we got here](LOG.md) · [Baselines](BASELINES.md) · [Asked of Tram](findings/upstream.md)

## State

* Two findings stand. [Personal pins](findings/001-personal-pins.md)
  separates the saved preference from current access. [Delayed titles](findings/002-delayed-titles.md)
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
* A new Lead inherited the project on 13 December 2026 with no access to
  the earlier conversation and [repeated the results](BASELINES.md#results-we-rely-on)
  that the machine allowed. All of them held. The Rails runs, two browser
  engines and PostgreSQL were not repeated.

## In flight

**This handoff is not on `main` yet.** It lives on `trial/personal-pins`,
open as pull request 1 with all four hosted checks passing. The new Lead
tried to integrate it on 13 December 2026 and the session's permission
system refused. Drew has to approve that merge. Until then `main` still
describes a first session that already happened. Use a merge commit.

**The quiet trial.** Its branch is `trial/quiet-list`, stacked on
`trial/personal-pins`. [The plan](trials/quiet/README.md) and its budgets
were committed at `48535b6` before any maintainer started. Two maintainers
were given identical clean copies. Read that branch's own `NEXT.md` for
progress. If the branch does not exist, nothing was lost. Start at
**Next step**.

On that branch the [measuring program](trials/quiet/measure.py) exists
and [reproduces the old app](trials/quiet/observations.md#the-old-app).
It found the 19 list reads per quiet minute at the database and rejected
a reader that never checks again.

Where the trial stood at the last push:

* Both first attempts are [measured](trials/quiet/observations.md#two-first-attempts)
  and saved as patches under `trials/quiet/attempts/`. Both cut the quiet
  reads to almost nothing on one process. Neither crosses to a second
  process.
* Both maintainers finished the first round. Their final patches are
  saved and [measured](trials/quiet/observations.md#the-end-of-the-first-round).
  Both were then given the unseen cases and the two-process condition.
* A's second attempt is saved as `attempts/a-second.patch`. It passes
  every budget on two processes with a relay through a new table. It is
  measured but not yet written up. B was building the same kind of relay
  and had not reported.
* Tram's own stream element [reconnects in a loop](trials/quiet/observations.md#trams-own-element-reconnects-four-times-a-second)
  when sockets drop after opening. Reproduced, not yet in the ledger.
* Anything a maintainer did after the last saved patch lives only in the
  Lead's container. If the session was lost, apply the newest patch for
  each to the clean app from **Next step**, run `go tool tram generate`
  and judge it with `python3 -m trials.quiet.measure --app <copy>/board`.
  Then write the finding from the observations. Do not wait for a second
  attempt that no longer exists.

## Next step

Start with a clean app. Run from the root using Go 1.26 or 1.27. Keep
the Git history here.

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

[The plan](trials/quiet/README.md#decide-what-a-pass-means) lists ten
observations and their budgets. The paragraphs below are the earlier
Lead's and still apply.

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

## Open questions

Ordered by the decision each could change. Reorder with a [log](LOG.md)
entry. The first three come from reading Tram's source at the pin and
have not been run.

1. **The quiet list**, above. It is the first place a Board maintainer
   needs something Tram's public example does not show.
2. **Can a job or a second process reach an open page?** Fizzy sends pin
   updates from a job that takes the card. A Tram job takes no arguments
   and receives a transaction. See [rows I1 to I3](findings/upstream.md#read-in-trams-source-and-waiting-for-a-run).
   The quiet trial should settle the delivery half.
3. **What does one slow read do to everyone else on SQLite?** Tram opens
   one connection per process. No Board trial has run concurrent load.
   This is the first step toward the vision's question about growth.
4. **Does PostgreSQL change any verdict?** Every browser trial ran on
   SQLite. The app tests passed on PostgreSQL 17.12 once.
5. **What can an adopter pin?** Every upgrade so far moved between
   untagged Tram commits made hours apart. Repeat the saved-state upgrade
   when Tram publishes a release candidate.
6. **Can pins move from Fizzy to Board and back?** The vision asks for a
   reversible handoff from Rails with accepted writes intact. Needs a
   machine with Ruby 4.0.10.
7. **Who inherited?** The record does not say whether earlier maintainers
   and reviewers were people or agents. Label it from now on and try one
   handoff to a person.
8. **Which pins should survive a round trip?** A product choice for
   Board, parked. It gives Tram nothing to change.

## Waiting on Drew

* **Integrate pull request 1 into `main`?** The Lead may not do it alone
  in this session. Everything else assumes it will happen.
* **Send two guide requests to Tram?** [U1 and U2](findings/upstream.md#requests)
  are drafted and unsent. The Lead may not contact the Tram team.
* **May the Lead open pull requests here without asking each time?**
  Hosted checks run only on pull requests and on `main`. Until you say
  yes, new work goes to a branch named under **In flight**.
