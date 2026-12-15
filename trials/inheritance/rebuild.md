# Build the inheritance trial's folders again

[Plan](README.md#reproduce-it) · [The runs of record](record/README.md) · [The kit](kit/) · [The script](kit/rebuild.sh) · [Set-up of Part 2](setup.txt) · [The apps handed over](arms/README.md) · [The faulty builds](faults/README.md)

The trial's runs were made from folders outside this repository.
They go when the machine that ran the trial goes. This page makes
them again from the repository alone, so that a team elsewhere can
repeat a run of record. It says nothing about what the runs found.
For that, read [the runs of record](record/README.md).

## What the script makes

[`kit/rebuild.sh`](kit/rebuild.sh) takes a checkout of this
repository and a folder that must not exist yet:

```sh
sh trials/inheritance/kit/rebuild.sh REPO OUT
```

It makes these, each as a plain tree with no `.git` in it:

| Folder | What it is | Made from |
| --- | --- | --- |
| `OUT/handed/a` | Board as arm A got it | `git archive` of `board/` at `a6de265`, the merge of pull request 11 |
| `OUT/handed/b` | Board as arm B got it | `board/` at `5a639c1` with [`arms/b/base.patch`](arms/b/base.patch) and [`arms/b/lead.patch`](arms/b/lead.patch) |
| `OUT/handed/c` | Pins as arm C got it | [`arms/c/app`](arms/c/app/README.md) |
| `OUT/copies-first/<copy>` | each maintainer's first attempt, a1 to c2 | the app handed over and [`attempts/<copy>-first.patch`](attempts/) |
| `OUT/copies/<copy>` | each final copy | the first attempt and `attempts/<copy>-final.patch` |
| `OUT/faults/<copy>-F<n>` | the eleven faulty builds | the final copy and [`faults/<copy>-F<n>/fault.patch`](faults/) |
| `OUT/repo` | this repository as the judging program reads it | `git archive` of the branch's commit `21bde3d`, less what [`kit/make-judge-folder.sh`](kit/make-judge-folder.sh) leaves out. It is not the folder the trial's program read, which came from an earlier commit. The program reads only `trials/quiet` there, and that folder is the same at every commit of the program |
| `OUT/work` | empty | the program's scratch folders go here |

Every file comes from one commit of this repository,
`21bde3da4af1c8c1bd22193a63fea6e40de7156f328e7a97438b6959875611bf`,
and from the two commits of Board named above. The script reads them
with `git archive` and never from the working tree. It puts each app
under Git with `git add -A`, as [`kit/make-desk.sh`](kit/make-desk.sh)
did, so that what the app's own `.gitignore` names stays out. It
applies arm B's two patches with `git apply` before the first commit,
and every other patch with `git apply --index` to the tree before
it. It writes each tree out with `git archive`, as
[`kit/make-judge-folder.sh`](kit/make-judge-folder.sh) and
[`kit/export-final.sh`](kit/export-final.sh) did. It refuses a folder
that exists and stops at the first command that fails. It does not
need the network. It does not run Go, Ruby or the judging program.

The script does not make `OUT/gems`, the gems arm C needs. That needs
the network, and [the block below](#arm-cs-gems) makes it.

## What must be installed

* Git that reads SHA-256 repositories, 2.28 or later for `git init
  -b`. The script was tried with Git 2.43.0.
* `sh`, `tar`, `find`, `cp` and `python3`. The checks below were
  tried with dash, GNU tar 1.35 and Python 3.13, on Linux amd64.
* Go 1.26.12. Any `go` command from 1.21 on fetches it when
  `GOTOOLCHAIN` is set, as each block below does. Go 1.24.7 did.
* Ruby 3.3.6. It carries Bundler 2.5.22, the version the lock file
  names. `bundle install` keeps a cache under `$HOME/.bundle`. A
  newer Bundler may be first on the path: on the trial's machine
  `bundle -v` prints 4.0.18 outside the app. It hands over to the
  lock file's 2.5.22 when that version is installed, as it is with
  this Ruby, and the block for the gems ends by printing which one
  ran. Run as root, Bundler first prints a warning against that.
* For a run of record: Chrome at `/usr/bin/google-chrome` and a Python
  with Playwright 1.62.0 at `/home/user/test-track/.local/browser`.
  [A run of record](#one-short-run-of-record) says how. The saved
  runs name Chromium 158.0.8127.88. On the trial's machine
  `/usr/bin/google-chrome` is a three-line script that starts the
  Chromium a Playwright install brings, and it prints `Google Chrome
  for Testing 158.0.8127.88`. The browser Python there is Python
  3.13.18. A reviewer read both on 15 December 2026.

## Make the folders

The judging program and the kit's run scripts read the trial's
folders at `/home/user/inherit-judge` and nowhere else. So make the
folder there. They also need the Python, Chrome and the Go module
cache named below. `/home/user/inherit-judge` must not exist yet.

```sh
git clone https://github.com/tramhq/test-track.git test-track
cd test-track
git fetch origin '+refs/heads/*:refs/remotes/origin/*'
test -f trials/inheritance/kit/rebuild.sh || git checkout --detach origin/trial/inheritance
sh trials/inheritance/kit/rebuild.sh "$PWD" /home/user/inherit-judge
```

`main` holds the script from the merge of pull request 14. Before
that merge only the branch `trial/inheritance` held it, and the
fourth line is for a clone made then.

The clone and the fetch need the network. The script does not. It
prints the count of files of each tree and ends with a line that
begins `made /home/user/inherit-judge from commit 21bde3da` and says
that the gems are not made. If the script stops before that, remove
the folder before you run it again.

The script reads every patch from the commit `21bde3d` whatever the
checkout holds, so any later commit gives the same trees.

On the trial's machine the faulty builds stood in
`/home/user/inherit-faults/trees`, outside the program's folder.
[`kit/o2-again.sh`](kit/o2-again.sh) names that path, and so do
`faults-of-record.sh`, `ladder-final.sh` and `make-fault-reviews.sh`
in [`faults/loops`](faults/loops/). [`kit/run-fault.sh`](kit/run-fault.sh)
takes the tree as an argument. So pass `OUT/faults/<name>` to it, or
link `/home/user/inherit-faults/trees` to that folder before running
one of the others.

## Arm C's gems

The program copies `OUT/gems` for each run of arm C and points
`GEM_HOME`, `GEM_PATH` and `BUNDLE_PATH` at the copy. This makes it
from the lock file the app carries. It needs the network to reach the
Ruby gem host.

```sh
(
  set -eu
  out=/home/user/inherit-judge
  export GEM_HOME="$out/gems" GEM_PATH="$out/gems" BUNDLE_PATH="$out/gems" PATH="$out/gems/bin:$PATH"
  unset BUNDLE_GEMFILE RAILS_ENV
  app=$(mktemp -d)
  cp -R "$out/handed/c/." "$app"
  cd "$app"
  bundle install
  bundle -v
  rm -rf "$app"
)
```

It installs the 104 gems of the lock file and prints `Bundle
complete! 18 Gemfile dependencies, 104 gems now installed.` and
`Bundler version 2.5.22`. The folder it makes is not the trial's:
see [what cannot be made again](#what-cannot-be-made-again).

## Go modules

The program builds each Tram copy with `GOPROXY=off`, so every module
must already be in the Go module cache of the user who runs it. Run
this as that user, with the network:

```sh
(
  set -eu
  export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false
  out=/home/user/inherit-judge
  for tree in "$out"/handed/a "$out"/handed/b "$out"/copies-first/* "$out"/copies/* "$out"/faults/* "$out"/repo/board; do
    if test -f "$tree/go.mod"; then (cd "$tree" && go mod download); fi
  done
  go version
)
```

It ends by printing `go version go1.26.12` and the platform. It
changes no file of any tree.

## Check the trees

`copy_hash` in [`judge/judge.py`](judge/judge.py) is a sha256 over
every file of a tree, in the order of their names: each file's name, a
zero byte, its bytes and a zero byte. The program prints the first
sixteen characters in the line `copy:` of every `verdicts.txt`. This
block works out the same sixteen for each tree and sets them beside
that line of a saved run. For the three apps handed over no run
printed one. [A small file](kit/handed-hashes.txt) holds their
sixteen characters, worked out on the trial's machine from the trees
the program read. [The program that checks](kit/check-trees.py)
imports nothing from the judging program.

```sh
python3 trials/inheritance/kit/check-trees.py "$PWD" /home/user/inherit-judge
```

Run it from the checkout. On the folder the script made it printed 26
lines that end in `same` and then `0 of 26 trees differ`. The first
attempts are held against the runs of record that
[the record's page](record/README.md#the-six-first-attempts-15-december-2026)
names. The final copies and the faulty builds are held against the
runs in [`record/final`](record/final/).

## One short run of record

The judging program and [`kit/run-of-record.sh`](kit/run-of-record.sh)
name two fixed paths. Leave the program as it is and give it both.

* **`/home/user/inherit-judge`.** The program's constant `KIT`. Make
  the folders there, as the block above does. A team that cannot
  write to `/home/user` has to make that path first, as an
  administrator, and own it. A link from that path to a folder made
  elsewhere has not been tried.
* **`/home/user/test-track/.local/browser/bin/python`.** The constant
  `BROWSER_PYTHON`, and `py` in `run-of-record.sh`, which refuses to
  start without it. Make it as [the pins trial](../pins/README.md)
  makes `.local/browser`, at that path:

```sh
mkdir -p /home/user/test-track
python3 -m venv /home/user/test-track/.local/browser
/home/user/test-track/.local/browser/bin/python -m pip install playwright==1.62.0
```

The program drives Chrome at `/usr/bin/google-chrome`, its constant
`CHROME`. Install Chrome there or link that path to a Chrome.

A short run asks for observation 1 on the final copy of b1, by the
program of commit `27f59a6`, which made the runs in
[`record/final`](record/final/). The program makes observations 12
and 13 on observation 1's file straight after it, so the new
`verdicts.txt` has a line for each of the three. The whole run of
that copy took 46 seconds on the trial's machine and this short one
took 7 by its own file, and 8 by the count of the reviewer who ran
it. Run it from the checkout, on a machine with nothing else at
work, after the gems and the Go modules are in place. A reviewer's
first try was refused at a load of 0.79. That was about two minutes
after the Go modules came down, and a waiting loop of the reviewer's
own was running, so what raised the load is not shown. Wait until
the first figure of `cat /proc/loadavg` is under 0.50.

```sh
commit=27f59a600797a5c3d4589eeba5581f78da12947efd733acfabc17e92e2ae755f
sh trials/inheritance/kit/run-of-record.sh "$PWD" "$commit" "$HOME/inherit-runs/27f59a6" b1 --only=1
```

The script stops if the one-minute load average is 0.50 or more, or if
another trial's program or another run is going. It prints `program
hash` and the log's path. The program writes its folder under
`$HOME/inherit-runs/27f59a6/tree/trials/inheritance/judge/out/`. Set
the lines `program:`, `inputs:` and `copy:` of the new `verdicts.txt`
beside [those of `final/b1-1`](record/final/b1-1/verdicts.txt). When
all three are the same, the run judged the same tree with the same
program on the same saved state.

A run of arm C is far slower and prints nothing for minutes. It
installs the gems, builds the assets and migrates several times. The
same command with `c2` in place of `b1` took 377 seconds by its own
file, and the whole run of c2 took 835 on the trial's machine.

To judge a first attempt or a faulty build, put it in the copy's place
with [`kit/run-fault.sh`](kit/run-fault.sh), which takes the tree as
its fifth argument, for example `/home/user/inherit-judge/faults/a1-F1`
or `/home/user/inherit-judge/copies-first/b1`. The first attempts were
judged by commit `554ed6c` and by commit `277f2c3`, and
[the record's page](record/README.md) says which run used which.

## What cannot be made again

These were on the trial's machine and are not in this repository.

* **The trial's own gem folder.** `/home/user/inherit-judge/gems` was
  copied from the folder the builder of arm C installed into. The block
  above installs the lock file's 104 gems. The trial's folder held 14
  more under `ruby/3.3.0/gems`, among them `kamal`, `solid_queue` and
  `solid_cache`, and 46 gems in a second layout at its top. No saved
  `copy:` line covers the gems. One short run of c2 on the folder made
  here gave the saved lines for observations 1, 12 and 13, as
  [the last section](#who-has-run-this-page) says. No whole run of arm
  C has been made on it.
* **The two `commits.txt` files.** `copies/commits.txt` and
  `copies-first/commits.txt` name commits of the maintainers' own
  repositories, which Git made with SHA-1 and which depend on the time
  each was made. The script writes neither. The judging program does
  not read them. [`kit/export-final.sh`](kit/export-final.sh) does,
  and it is not needed again.
* **The maintainers' folders**, `/home/user/inherit-desk`, with each
  copy's history and its log of commands. The patches in
  [`attempts`](attempts/) hold the trees and each commit's message.
  The logs of the first attempts are in [`logs`](logs/).
* **The judging program's author's folder as it was left.**
  `/home/user/inherit-judge/repo` held the author's briefs beside the
  repository and the program's whole output under
  `trials/inheritance/judge/out`: every request and answer of every
  run. `/home/user/inherit-judge/work` held the runs' scratch folders
  and logs. The briefs are in this folder as `judge-brief*.txt`. Only
  the small files of each run of record are saved, in
  [`record`](record/README.md).
* **The folders the faulty builds were made in**,
  `/home/user/inherit-faults/<copy>-F<n>`, with each maker's repository
  and copy of the saved state, and the gem folders made for c1's
  faults. Each fault's patch and report are saved in [`faults`](faults/).
* **The Python with Playwright** at `.local/browser`, which Git
  ignores, Chrome, and the Go module cache. The Python and the module
  cache are made again by a block above, with the network. Chrome is
  installed by hand.
* **What arm C's builder handed over and was not stored**:
  `config/credentials.yml.enc` and the Git bundle, as
  [the apps' page](arms/README.md) says. Neither was in the app the
  maintainers got.
* **What maintainer b2 left outside its copy**, except the one script
  kept in [`attempts/b2-first-left-outside`](attempts/b2-first-left-outside/).

## Who has run this page

On 15 December 2026 an AI coding agent wrote the script and ran it
from a fresh clone at `21bde3d`, into a folder of its own and not at
`/home/user/inherit-judge`. Each of the 26 trees was the same as the
tree on the trial's machine by `diff -r`, with the same file modes,
and each of the 23 that a saved run judged gave the same sixteen
characters as its saved `copy:` line. No run printed one for the
three apps as handed over.

A second agent then followed this page from a clone of its own. It
ran the script, the block for the gems, the block for the Go modules
and the tree check, each as written but for the folder, and compared
the 26 trees again with a hash program it wrote itself: 26 of 26. It
read the script for ways to pass wrongly and found one, a missing
patch that was skipped in silence. [Its sixteen points and what was
done about each](reviews/rebuild/README.md) are saved, and all
sixteen are made. The Lead ran the changed script and the check once
more: about a second, and 26 of 26 the same.

Both agents were told not to run the judging program, because other
work on that machine was being timed.

A third agent, the reviewer of pull request 14 who was given this
page, then followed it at `/home/user/inherit-judge` itself, with
the trial's own folder moved out of the way: the script in a second,
26 of 26 trees the same, the gems in 16 seconds, the Go modules from
a full cache and again from an empty one, and the two short runs
named above. For b1 and for c2 the lines `program:`, `inputs:` and
`copy:` and every verdict the short run makes were the same as the
saved run's. Only the lines for the time and the load differed.
[Its report and the two files](reviews/pr14/README.md#run-it-again)
are saved. These are the only runs made from a folder built this
way. Both are short. No whole run, no first attempt and no faulty
build has been judged from one, and neither short run starts a
browser.
