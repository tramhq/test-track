# Test Track

**Can a team choose Tram today and still be glad it did fifteen years from now?**

Test Track is the independent application team for [Tram](https://github.com/tramhq/tram). We take a task from a real Rails application, build it through Tram’s public interface and give the next change to someone who missed the design discussion. We keep the app and its history so future decisions have consequences.

[Vision](VISION.md) · [Current assignment](NEXT.md) · [How to report a result](findings/README.md) · [Lead instructions](AGENTS.md)

## First trial — who can still see a pinned card?

Mira and Jules pin the same card. Lee moves it to a board only Jules and Lee can open. Mira should lose the card, Jules should keep it, and Lee should still have no pins. Now Jules loses access too.

**[First finding](findings/001-personal-pins.md)** — Both applications passed all nine fresh lists. Moving the card back exposed four different outcomes in Fizzy. Using Back exposed a stale page in Board.

* [Try Board with two accounts](board/PINS.md) using Go and SQLite.
* [Replay the three-person comparison](trials/pins/README.md) in Board or in the pinned Rails app.
* [Inspect the observations and repeat an upgrade](trials/pins/observations.md).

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

The first check tests the evaluator. The second tests installation. **Neither answers the pins question.** Use the [browser replay](trials/pins/README.md#run-board) for that. Keep the existing `board/` directory and its migrations.
