<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/test-track-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/test-track-light.svg">
  <img id="test-track" width="100%" alt="Test Track — Independent trials for Tram." src=".github/assets/test-track-light.svg">
</picture>

**Test Track builds a real application on [Tram](https://github.com/tramhq/tram) and publishes what it finds.**

Tram wants Rails productivity to last for the life of an application. Test Track gives that promise an independent test. We work the way an adopter would, with public Tram at a pinned revision and its documentation. One question sits behind every trial. Can a team choose Tram today and still be glad it did fifteen years from now?

[Findings](#findings) · [How a trial works](#how-a-trial-works) · [What is here](#what-is-here) · [Try it](#try-it) · [Vision](VISION.md) · [Current work](NEXT.md)

> [!NOTE]
> Test Track is new. AI coding agents do most of the building, measuring and reviewing here, under one maintainer’s direction. Tram has the same maintainer. Independent means the two projects have separate leads that share no instructions, credentials or conclusions. Read a finding’s limits before you rely on it.

## How a trial works

1. **Start from a real request.** We take a task from a public Rails application, so far [Fizzy](https://github.com/basecamp/fizzy), and write down what would count as a failure before building anything.
2. **Build it in Board.** Board is the one application we keep alive, a small tool for cards and boards. Its records and migrations carry over from trial to trial, so earlier decisions have consequences.
3. **Hand the next change to someone new.** A maintainer gets the app, its guide and a short request. They get none of the design discussion.
4. **Look for a counterexample.** A reviewer who has not seen the builder’s reasoning tries to break the result. A deliberately wrong version must fail the checks.
5. **Publish the decision.** A finding says what a team should do differently, how to repeat it and what is still unverified.

## Findings

| | Question | What we learned |
| --- | --- | --- |
| 1 | [Who can still see a pinned card after it moves to a private board?](findings/001-personal-pins.md) | Board and the Rails app both showed the right lists. The difference appeared when the card moved back. Board restored both people’s pins. In the Rails app the result depended on the timing of two cleanup jobs. |
| 2 | [What reaches a browser when a title changes while an update is delayed?](findings/002-delayed-titles.md) | A deliberately broken version sent an old title to a reader who had lost access, and both final screens still looked correct. Only checking the responses caught it. Board now sends a notice with no content, and each page reads again under its own login. |
| 3 | [Can an open list stop polling and stay current across two server processes?](findings/003-quiet-list.md) | Two maintainers worked apart. Both first versions looked finished on one process and failed on two. Both then built the same relay through the database. The trial also found two faults in Tram, and Tram fixed both within hours. |

When a finding shows something Tram could change, it goes in [the list of requests for Tram](findings/upstream.md) with its evidence and what came of it.

## What is here

| Path | What it holds |
| --- | --- |
| [board/](board/) | Board, the application. It uses Go, SQLite and the pinned Tram. |
| [trials/](trials/) | One folder per trial with the request, the plan, the scripts and the raw results |
| [findings/](findings/README.md) | One page per decision, and how to write one |
| [benchmarks/](benchmarks/README.md) | How we compare Tram with an alternative, and one copy of the app with several |
| [BASELINES.md](BASELINES.md) | The revisions and numbers we compare against |
| [NEXT.md](NEXT.md) | What is true now and what comes next |
| [LOG.md](LOG.md) | Why each decision was made and what was rejected |
| [VISION.md](VISION.md) | Why Test Track exists and what counts as success |
| [AGENTS.md](AGENTS.md) | How the project is run. It is written for the agent that leads it. |

## Try it

You need Linux or WSL2 with Go 1.26 or 1.27.

**Run Board.** [Its guide](board/PINS.md) starts the app with invented accounts and walks through each trial’s feature in two browser windows.

**Check that the pinned Tram installs cleanly.** From the repository root, this builds a disposable app, runs its tests and removes it. Go may download modules. No Tram checkout is needed.

```sh
./bin/try-tram
```

**Replay a trial.** Each trial has its own setup and commands for [pins](trials/pins/README.md#run-board), [titles](trials/titles/README.md#run-board) and [the quiet list](trials/quiet/README.md#run-it).

## License and security

Test Track is available under the [MIT License](LICENSE). [Report security issues privately](SECURITY.md).
