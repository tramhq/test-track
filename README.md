<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/test-track-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/test-track-light.svg">
  <img id="test-track" width="100%" alt="Test Track — Independent trials for Tram." src=".github/assets/test-track-light.svg">
</picture>

**Can a team choose Tram today and still be glad it did fifteen years from now?**

Test Track is the independent application team for [Tram](https://github.com/tramhq/tram). We take a task from a real Rails application, build it through Tram’s public interface and give the next change to someone who missed the design discussion. We keep the app and its history so future decisions have consequences.

[Vision](VISION.md) · [Current assignment](NEXT.md) · [How to report a result](findings/README.md) · [Lead instructions](AGENTS.md) · [Decision log](LOG.md) · [Baselines](BASELINES.md) · [Comparisons](benchmarks/README.md)

## First trial — who can still see a pinned card?

Mira and Jules pin the same card. Lee moves it to a board only Jules and Lee can open. Mira should lose the card, Jules should keep it, and Lee should still have no pins. Now Jules loses access too.

**[First finding](findings/001-personal-pins.md)** — Both applications passed all nine fresh lists. Moving the card back exposed four different outcomes in Fizzy. Using Back exposed a stale page in Board.

* [Try Board with two accounts](board/PINS.md) using Go and SQLite.
* [Replay the three-person comparison](trials/pins/README.md) in Board or in the pinned Rails app.
* [Inspect the observations and repeat an upgrade](trials/pins/observations.md).

## Second trial — a title changes while My pins is open

A new maintainer inherited Board with the original pins and a [one-sentence request](trials/titles/request.md). Lee changes a title twice while an update waits. Jules loses access before it arrives. What reached each browser?

**[Second finding](findings/002-delayed-titles.md)** — A broken sender produced two correct lists. Checking the responses caught the extra title. A separate trial showed that even a 64-byte change notice could cost over 2 MiB of Go heap per read.

* [Try a rename or recover a competing edit](board/PINS.md#try-a-title-change).
* [Delay the responses, run a queued job or roll back a live tab](trials/titles/README.md#run-board).
* [Compare the Rails messages, query costs and Tram upgrade](trials/titles/observations.md).

## Third trial — leave My pins open and stay quiet

Board runs as two server processes on one database. An open My pins page asked for the whole list 19 times a minute with nothing changing. Two new maintainers each got the app and a [short request](trials/quiet/request.md). Could the page go quiet and still show a teammate's edit made through the other process?

**[Third finding](findings/003-quiet-list.md)** — Both first versions looked finished on one process and failed on two. Both then built the same relay through the database. Board keeps one. Two faults in Tram turned up on the way, each with a small reproduction. Tram changed both within hours, working from this public record.

* [Read how an open list stays current](board/PINS.md) and what it costs.
* [Count the database work of a quiet tab on two processes](trials/quiet/README.md#run-it).
* [Inspect both rounds, the saved attempts and the two faults](trials/quiet/observations.md).
* [See what three blind reviewers found wrong](trials/quiet/reviews/README.md) and what was done about each point.

## Fourth trial — invite people with a link

A manager wants a link that lets a set number of people join a board and can be replaced if it gets out. Two maintainers each got Board and [her request](trials/invite/request.md). The join has to read before it writes, which on two processes is where Tram used to fail at once. Then two more maintainers got one of the results and a complaint in the manager's words.

**[Fourth finding](findings/004-invite-link.md)** — The copy that reads first kept its limit in 240 crossed pairs on the Tram that changed, and showed an error page in 29 or 30 of 30 without that change. The other copy passed every count and could still tell a person it had just let in that the link does not work. Both inheriting maintainers answered the complaint and left a test that fails on the code they were handed.

* [Inspect both rounds, the four saved copies and every session's output](trials/invite/observations.md).
* [See how the judging program was wrong twice](trials/invite/observations.md#what-the-program-still-cannot-see) and what still gets past it.
* [Build the folders again](trials/invite/rebuild.md) from what is saved here.

## Run the two starting checks

From the repository root, check the evaluator offline with Python 3.10 or newer.

```sh
python3 -m unittest discover -s trials/pins -v
```

On Linux or WSL2 with Bash, a current Go 1.26 or 1.27 toolchain and network access, try a clean install of the pinned Tram revision.

```sh
./bin/try-tram
```

The script creates a disposable app, verifies its dependency, checks generated files, runs the app tests and removes the temporary copy. Go may download modules. It ignores workspace overrides and database URLs. No Tram checkout is needed.

The first check tests the evaluator. The second tests installation. Use the browser replays for [board moves](trials/pins/README.md#run-board) and [delayed titles](trials/titles/README.md#run-board). Keep the existing `board/` directory and its migrations.
