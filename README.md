<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/test-track-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/test-track-light.svg">
  <img id="test-track" width="100%" alt="Test Track — Independent trials for Tram." src=".github/assets/test-track-light.svg">
</picture>

**Test Track builds a real application on [Tram](https://github.com/tramhq/tram) and publishes what it finds.**

It uses Tram the way an adopter would, with a pinned public revision and the published documentation. Each trial takes a feature from a public Rails application, builds it with Tram and records what worked, what did not and what Tram could change.

[Findings](#findings) · [How a trial works](#how-a-trial-works) · [What is here](#what-is-here) · [Try it](#try-it) · [Vision](VISION.md) · [Current work](NEXT.md)

## How a trial works

1. Take a feature from a public Rails application, so far [Fizzy](https://github.com/basecamp/fizzy), and write down what would count as a failure.
2. Build it in Board, a small application for cards and boards that lives in this repository. Board’s records and migrations carry over between trials, so each change has to work with what is already there.
3. Give the next change to a maintainer who has only the app, its guide and a short request.
4. Have a reviewer who has not seen the builder’s reasoning look for a counterexample. A deliberately wrong version must fail the checks.
5. Write up a finding that says what a team should do differently, how to reproduce it and what is still unverified.

## Findings

| | Question | What we learned |
| --- | --- | --- |
| 1 | [Who can still see a pinned card after it moves to a private board?](findings/001-personal-pins.md) | Board and the Rails application both showed the correct lists. They differed when the card moved back. Board restored both users’ pins. The Rails result depended on the timing of two cleanup jobs. |
| 2 | [What reaches a browser when a title changes while an update is delayed?](findings/002-delayed-titles.md) | A deliberately broken version sent an old title to a reader who had lost access, and both final screens still looked correct. Inspecting the responses caught it. Board now sends a notice with no content, and each page reads its list again under its own login. |
| 3 | [Can an open list stop polling and stay current across two server processes?](findings/003-quiet-list.md) | Two separate implementations both worked on one process and failed on two. Both then used the same relay through the database. The trial also found two faults in Tram, both since fixed. |
| 4 | [Does an invite link keep its limit when two people join at the same moment?](findings/004-invite-link.md) | Two separate implementations both kept the limit on two server processes. One reads the link and then writes inside a transaction. That pattern used to end in an error page on Tram, and after a change in Tram it did not. The other could tell a person it had just let in that the link does not work, if a manager swapped the link for a new one at that moment. Two maintainers were each given that version and a user’s report, and after each one’s change such a person was told they were on the board, each time it was measured. One changed version also tells them the link was swapped, and counting that as meeting the rule written beforehand is our judgement. |
| 5 | [When a feature gets one more change, what does the framework still carry?](findings/005-arranged-pins.md) | People asked to put their pins in their own order. Several maintainers who had never seen the app each made that change, some to Board and some to a small Rails application. On Tram every pin and every order came through an upgrade and a rollback at the first attempt. Every Board version answered a request it refuses, such as a button pressed on an out-of-date page, with a bare “404 page not found”. Nobody had asked for anything better there. Once told, every maintainer on Tram replaced that page the way Tram documents, one action at a time. Some then wrapped the whole application as well, taking the complaint to be about every page, and Tram has no one place for an application’s own error page. By the rule we fixed before the trial, that is nothing to ask of Tram. We disagreed at first and drafted a request. A review showed we had misread how the Rails version was mended and had made too much of Board's own history, and we withdrew it. Whether what is left should still be a request is a close call, and the finding argues it both ways. The same afternoon, Tram's public version gained a page an application can name for a record that is gone. We have read it and not yet run it, and it does not cover the other refusals. The deliberately broken versions that count under our plan were caught by tests their own maintainers had written. Most of the ones we made do not count, and the finding says why. |

Requests for Tram that come out of a finding are tracked in [findings/upstream.md](findings/upstream.md) with their evidence and status.

## What is here

| Path | What it holds |
| --- | --- |
| [board/](board/) | Board, the application. It uses Go, SQLite and the pinned Tram. |
| [trials/](trials/) | One folder per trial with the request, the plan, the scripts and the raw results |
| [findings/](findings/README.md) | One page per decision, and how to write one |
| [benchmarks/](benchmarks/README.md) | How we compare Tram with an alternative, and one copy of the app with several |
| [questions/](questions/operator.md) | A question answered beside other work: its brief, the plan and what is seen so far |
| [BASELINES.md](BASELINES.md) | The revisions and numbers we compare against |
| [NEXT.md](NEXT.md) | What is true now and what comes next |
| [LOG.md](LOG.md) | Why each decision was made and what was rejected |
| [VISION.md](VISION.md) | Why Test Track exists and what counts as success |
| [AGENTS.md](AGENTS.md) | Working conventions for this repository |

## Try it

You need Linux or WSL2 with Go 1.26 or 1.27.

**Run Board.** [Its guide](board/PINS.md) starts the app with invented accounts and walks through each trial’s feature in two browser windows.

**Check that the pinned Tram installs cleanly.** From the repository root, this builds a disposable app, runs its tests and removes it. Go may download modules. No Tram checkout is needed.

```sh
./bin/try-tram
```

**Replay a trial.** Each trial has its own setup and commands for [pins](trials/pins/README.md#run-board), [titles](trials/titles/README.md#run-board), [the quiet list](trials/quiet/README.md#run-it) and [the invite link](trials/invite/rebuild.md).

## License and security

Test Track is available under the [MIT License](LICENSE). [Report security issues privately](SECURITY.md).
