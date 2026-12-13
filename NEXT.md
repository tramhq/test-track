# Current assignment

**Can a Tram app keep a personal pin list correct when access changes after a save?** Use the [Fizzy trial](trials/pins/README.md) to decide whether ordinary app code is sufficient and where a maintainer first needs help.

| Evidence | Starting state |
| --- | --- |
| Reference | Public Fizzy tests inspected. No live Rails replay yet. |
| Evaluator | Synthetic input and checker controls available. |
| Tram | Public revision pinned in [bin/try-tram](bin/try-tram). Installation and app behavior await a verified run. |
| Verdict | Open. No framework change requested. |

## First session

1. On a clean checkout run the [starting checks](README.md#run-the-two-starting-checks). Record the Go version and actual module version. If installation fails, distinguish local tooling or network failures from a reproducible Tram problem.
2. Run `./bin/try-tram --create` once to create `board/`. It refuses to overwrite an existing app. Commit the working starter and module files separately so a later team can reproduce the starting point. If the app already exists, read its guide and run its pinned checks.
3. Give the builder the [user request](trials/pins/request.md) and the starter. Build a first version with persistent boards, membership, cards and personal pins. Start with SQLite. Keep the first working revision, a repeatable seed and a guide a newcomer can follow.
4. Have an independent reviewer run the [comparison](trials/pins/README.md). Record what changes when a card moves, then when a membership changes. Prove a wrong implementation would be caught. Keep the outcomes for the two applications separate.
5. Write a [finding](findings/README.md), including first friction and the strongest counterexample. Decide whether there is anything for Tram to change. Update this page before handing off.

## After the first verdict

Keep the same app and records. Give a fresh maintainer the next request. “When a card title changes, update my pinned view even if the update is delivered later.” What if access changes while delivery waits? Use the [Fizzy job tests](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/test/models/card/pinnable_test.rb) to design the follow-up.

Choose later work by the uncertainty it resolves. An upgrade with saved state, a second database, a reversible Rails handoff or a workload with a busy board may each be more useful than another feature.
