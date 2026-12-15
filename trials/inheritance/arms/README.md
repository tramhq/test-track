# The apps handed to maintainers

[The plan](../README.md#three-starting-points) · [The script that started the builders and their checkers](../bases-workflow.txt) · [Checksums](checksums.txt)

Status on 14 December 2026: both early apps are built, checked by a
second agent and stored here. [The set-up of Part 2](../setup.txt)
says what each maintainer was handed.

The plan's second part gives the same request to maintainers of three
apps. Arm A is Board from `main` on the day and needs nothing stored.
This folder holds the other two, with what each builder and each
checker returned. All four were AI coding agents of the second kind.
Each checker worked in a clone of its own and was given the builder's
account as a stranger's claim to test.

## Arm B: Board when pins were its only feature

Board at commit `5a639c1`, moved to the Tram version arm A uses.

```sh
git archive 5a639c1 board | tar x && cd board
git apply ../trials/inheritance/arms/b/base.patch
git apply ../trials/inheritance/arms/b/lead.patch
```

| | |
| --- | --- |
| [base.patch](b/base.patch) | The builder's. `go.mod` and `go.sum`, six generated files and one line written by hand. |
| [lead.patch](b/lead.patch) | The Lead's. Two files, explained below. |
| [build.txt](b/build.txt) | The builder's return. |
| [verify.txt](b/verify.txt) | The checker's return. |

**What the move cost.** The builder was told to change only what the
build, the generator's check or a test refused. One thing refused: the
newer generator renamed a function that Board's own code called, and
the build stopped on it. Tram's README names the rename under "Upgrade
generated models". One line changed, at the first try. The early
commit's Tram and this one are a day apart.

**What the checker saw.** The patch applies to the early commit and
gives the tree the builder handed over. `go tool tram generate
--check`, `go vet ./...`, `gofmt -l .` and `go tool tram test` all
exit 0. The first trial's replay and its history check pass. The
checker also built the early app on the Tram it had then and compared
44 pages from the two builds: no difference. Each build's server ran
on a database the other had migrated.

**The Lead's two files, and why the plan's wording was left.** The
plan says the builder "changes nothing else". The checker showed what
that leaves behind. `db/schema.json` stays in the form the earlier
Tram wrote, and the first `go tool tram db:migrate`, which the app's
guide tells a maintainer to run, rewrites it and leaves a file Tram
owns changed in the working tree. The generator's check does not
notice either way. `.gitattributes` also lacks a line Tram's upgrade
guide asks for. Arm A's Board has both, because it made the same move.
A maintainer of arm B who met this would be paying for the Tram move
and not for the change under test, and arm A's maintainers would not.
So the Lead ran `go tool tram db:migrate` once in the builder's tree,
kept the rewritten `db/schema.json`, and added the one line to
`.gitattributes`, which is now the same file as arm A's. The four
commands above exit 0 on the result. Nothing else differs from what
the checker checked.

**Left as it is.** The README of the early commit has an "Upgrade
Tram" section shorter than this Tram's own, and one sentence about a
command Board's binary does not have. It is the guide as it was. No
maintainer is asked to upgrade Tram.

**Worth keeping for the finding.** A stale `db/schema.json` passes
`generate --check` and is rewritten by the next migrate. Tram's move
also changed how the app runs without any line of the app changing:
every SQLite transaction now reserves the writer, and the jobs schema
gains an index at the next migrate. None changed a page the checker
compared.

## Arm C: a small Rails app

Built from [the first request](../../pins/request.md) and the plan's
one more sentence. Ruby 3.3.6 as this machine has it, Rails 8.1.4.1,
Bundler 2.5.22, SQLite.

| | |
| --- | --- |
| [c/app](c/app/README.md) | The app, 124 files. Its README is the guide a maintainer gets. |
| [play.py](c/play.py) | The builder's program that plays [the first trial's scenario](../../pins/scenario.json) through the app's forms. |
| [build.txt](c/build.txt) | The builder's return, with the `rails new` line and each generator it ran. |
| [verify.txt](c/verify.txt) | The checker's return. |

```sh
cd trials/inheritance/arms/c/app
export GEM_HOME=/a/folder/of/your/own/gems GEM_PATH=$GEM_HOME BUNDLE_PATH=$GEM_HOME PATH=$GEM_HOME/bin:$PATH
bundle install && bin/rails db:prepare && bin/rails test
```

**What is by hand and what Rails made.** By the builder's count: 6
files written new, 351 lines, of which the scenario program is 232; 24
generated files replaced whole, 527 lines; 10 generated files edited;
86 generated files left as they came, 2172 lines. Nobody has counted
again. The plan's counts by two readers come after the maintainers'
work, on the same footing for all three arms.

**What the checker saw.** The gems install from the lock file alone.
`bin/rails test` gave 33 runs, 81 assertions and no failure, three
times. Each of the seven migrations was taken back one at a time on a
database with a pin in it and run again. The first trial's scenario
gave the nine lists its checker expects. Seventeen probes by hand, one
cookie jar per person, found the lists personal and every move and
removal by someone without the right refused. One process on one
SQLite file ran in production mode.

**One file left out.** The builder's bundle has 125 files. The one
not stored is `config/credentials.yml.enc`, the encrypted file every
new Rails app is made with. Its key was never handed over and the
guide runs production from an environment variable. The Lead ran the
tests and the scenario on the 124 files: 33 runs and no failure, and
`PASS All nine observed pin lists match.`

**Known and left as built.**

* A pin on a card its owner can no longer open cannot be removed, and
  shows again if access returns. Board at the early commit keeps such
  a pin too.
* The guide's second way to back up needs the `sqlite3` command, which
  this machine lacks. Its first way, copying the file with the server
  stopped, works.
* Step 6 of the guide's walk says "his other pins stay" when the steps
  have left none to see.
* A move to the board a card is already on is accepted.
* The generator's sign-in page refuses an address after ten tries in
  three minutes. The judging program signs in often from one address
  and must be written to stay under that. Whether Board refuses
  anything of the kind has not been checked.

## The plan's condition

"Both early apps must show the same lists for the first trial's
scenario before either is handed over." Arm B passed the first
trial's own replay, live and after a restart. Arm C's nine lists
passed the first trial's checker. Both were seen by the builder, by
the checker and, for arm C's stored files, by the Lead.
