# Build the invitation trial's folders again

[Plan](README.md) · [What it observed](observations.md) · [Second round](second/README.md) · [Handoff](../../NEXT.md)

Everything the maintainers and reviewers worked in was outside this
repository and is gone when the Lead's container goes. This page makes
it again from what is saved here. Run each block from the repository
root. Each sets Go 1.26.12 itself. The blocks stood in [the handoff](../../NEXT.md)
while the trial ran and were moved here when it was done, on 14
December 2026.

Some of it exists only on the machine that ran the trial and is not
saved here: the five folders the reviewers judged from, which are
Board as handed over and the four copies, the rest of
`/home/user/judge`, the maintainers' folders `/home/user/desk-a` to `desk-d`,
and the Python with Playwright at `.local/browser`, which git ignores.
The statement logs behind [the waits](out/second/waits.txt) were
there too and are [saved now](out/second/waits-logs).

## Export Board as the maintainers got it

The trial handed over Board at `5ffaaf2`, the last commit that touched
`board/` when the trial began: `git log -1 --format=%h 8a0a057 -- board`
prints it, `8a0a057` being the merge of the plans. The recipe names
that commit, so it gives the same app after Board has moved on.

```sh
(
  set -eu
  export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false
  unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
  board=5ffaaf27dfb5b3b21eee1421e599a624c1ec71d7194ff3b316029687f9afa021
  handoff=$(mktemp -d)
  git archive "$board" board | tar -x -C "$handoff"
  printf 'Board %s in %s. Add the request beside it.\n' "$board" "$handoff"
  cd "$handoff/board"
  go tool tram generate --check
  go tool tram test
)
```

The Lead ran it on 14 December 2026, as it stood after it was moved
here and before that day's correction set `GOTOOLCHAIN` and `GOFLAGS`
in it. Both test packages passed, and the app it wrote is file for
file the one the reviewers judged from. When the trial ran, the same recipe stood in the handoff
with `git log -1 --format=%H -- board` in place of the commit, and
[the set-up record](setup.txt) has what that printed.

Where [the plan](README.md#give-the-maintainer-less-than-this-page)
and [the second round's plan](second/README.md#give-the-maintainer-less-than-this-page)
say to follow the handoff's recipe, use this one. Their own blocks
then make the maintainers' folders.

## The reviewers' folder, first round

```sh
(
  set -eu
  export GOTOOLCHAIN=go1.26.12
  : "${judge:?set it to a new folder outside this repository}"
  : "${handoff:?set it to the folder the export above printed}"
  here=$PWD
  mkdir -p "$judge/copies/base" "$judge/copies/a" "$judge/copies/b" "$judge/scratch" "$judge/briefs"
  plans=8a0a05781511975609dac4ace3bdd1a67a8d39967b094666bbe7b02009a47d12
  git init -q --object-format=sha256 "$judge/repo"
  git -C "$judge/repo" fetch -q https://github.com/tramhq/test-track "$plans"
  git -C "$judge/repo" checkout -q "$plans"
  cp -r trials/invite/*.py trials/invite/seed.go trials/invite/controls trials/invite/out \
    "$judge/repo/trials/invite/"
  cp -a "$handoff/board" "$judge/copies/base/board"
  for copy in a b; do
    cp -a "$handoff/board" "$judge/copies/$copy/board"
    (cd "$judge/copies/$copy/board" && git init -q . &&
      git apply "$here/trials/invite/attempts/$copy-first.patch" && rm -rf .git)
  done
  cp trials/invite/briefs/judge-fix.txt trials/invite/briefs/verifier-2.txt \
    trials/invite/briefs/ledger-first.tsv trials/invite/briefs/out-first.sha256 "$judge/briefs/"
  cp trials/invite/reports/verifier.txt "$judge/briefs/checker-report.txt"
  cp trials/invite/reports/judge-2-commands.txt "$judge/briefs/commands.txt"
)
```

The folder fetches one commit, `8a0a057`, the merge of the plans,
and the 91 before it. That is where the reviewers' clone stood, and
by the Lead's count in that folder theirs held the same 92 commits.
The folder holds no later commit and has no remote set, though
`.git/FETCH_HEAD` keeps the address it fetched from. A clone of
`main` after the trial merged would hold
the maintainers' reports, the observations and finding 004, which the
briefs keep from a reviewer.

The block then copies in the program and everything it has printed,
as this repository holds them now. So the folder also holds the
output of every session of both rounds and of the sessions after the
review. It is a folder to repeat a measurement in. It is not one to
start a new reviewer in who must not know how a copy fared: for that,
take those files from an earlier commit, as [the end of this page](#the-program-is-copied-as-it-is-now)
says.

The block puts in place what the reviewer who fixed the program and
the second checker were given: their two briefs, `judge-fix.txt` and
`verifier-2.txt`, the first ledger, the hashes of the first output,
the first checker's report and the commands of the second reviewer.
The briefs of the two reviewers before them and of the first checker,
`judge-1.txt`, `judge-2.txt`, `verifier.txt` and `earlier-cases.txt`
under [briefs](briefs), are not copied. The reviewers' own folder had
them.

The Lead ran this block on 14 December 2026, as it stood in the
handoff before it was moved here, with `handoff` set to the exported
app. Each copy came out the same as the one the reviewers judged.
Nobody has started a reviewer from the folder it makes. The
briefs name `/home/user/judge`, so either use that path or change it
in them. The program needs a Python with Playwright at
`.local/browser` in `$judge/repo`, made as [the pins trial says](../pins/README.md),
and Chrome. [The saved commands](reports/judge-fix-commands.txt) set
`CHROME=/usr/bin/google-chrome` before they start a session.
[The script that started the two reviewers](briefs/judge-fix-workflow.txt)
is saved with the briefs.

## The reviewers' folder, second round

Run this after the block above, with `judge` set to the same folder.
It copies the program's files in again, makes copies C and D from
copy A and the two patches and puts in place what the second round's
reviewers were given: the plan, the manager's report, four briefs, a
ledger and three files from the first round's returns.

```sh
(
  set -eu
  export GOTOOLCHAIN=go1.26.12
  : "${judge:?set it to the folder the block above made}"
  here=$PWD
  cp -r trials/invite/*.py trials/invite/seed.go trials/invite/controls trials/invite/out \
    "$judge/repo/trials/invite/"
  for copy in c d; do
    mkdir "$judge/copies/$copy"
    cp -a "$judge/copies/a/board" "$judge/copies/$copy/board"
    (cd "$judge/copies/$copy/board" && git init -q . &&
      git apply "$here/trials/invite/second/attempts/$copy.patch" && rm -rf .git)
  done
  cp trials/invite/second/README.md "$judge/briefs/second-plan.md"
  cp trials/invite/second/report.md trials/invite/second/briefs/judge-a1.txt \
    trials/invite/second/briefs/judge-a2.txt trials/invite/second/briefs/judge-b.txt \
    trials/invite/second/briefs/verifier-3.txt trials/invite/second/briefs/ledger-second.tsv \
    "$judge/briefs/"
  cp trials/invite/reports/verifier-2.txt "$judge/briefs/checker-2-report.txt"
  cp trials/invite/reports/judge-fix-commands.txt "$judge/briefs/commands-2.txt"
  cp trials/invite/reports/earlier-cases.txt "$judge/briefs/earlier-commands.txt"
)
```

The Lead ran this second block on 14 December 2026, as it stood in
the handoff before it was moved here, into a scratch folder that held
copy A. Both copies, the ten brief files and the program's files came
out the same as those the reviewers were given.
[The script that started the four](second/briefs/judging-workflow.txt)
is saved with the briefs. Start that script with an empty folder as
the working folder.

## Who has run this page

On 14 December 2026 an agent of the second kind followed this page
from a fresh clone, with one line changed because its brief forbade a
network clone: it cloned its own clone in place of `main`. It also
set three variables of its own, `TMPDIR`, `GOCACHE` and `GOPROXY=off`,
so that nothing was written outside its folder and nothing was
fetched. It built all five folders file for file the same as the
reviewers'. It found that the blocks did not copy `adapter_bp.py`,
`adapter_c.py`, `adapter_d.py` or `waits.py`, so in a folder cloned
from `main` the unit tests and the adapters of copies C and D could
not be imported. Both blocks now copy every program file. It made
session 80's measurement again as session 93, with the same result
apart from paths, ports, codes and times ([its return](reviews/pr7/rebuild.txt)).

After that correction two more agents ran all three blocks as they
then stood, each with `TMPDIR` and `GOCACHE` of its own, and one with
`GOPROXY=off` as well: [one of the first kind, checking the answers
to the review](reviews/pr7/check-answers.txt), and [one of the second
kind, following this page](reviews/pr7/check-rebuild.txt). For both,
every block exited 0 and all five folders came out file for file the
same as the reviewers'. The second made session 92's measurement
again as session 97, with the same result apart from the session's
number, paths, ports, codes, times and the program's own hash, which
changed when the control of sessions 94 to 96 was added.

The block for the first round's folder changed once more after those
two runs. It cloned the whole repository and checked the plans'
commit out, which left every later commit in the folder. It now
fetches that one commit. The Lead ran it and the block for the second
round as they now stand on 14 December 2026, with `handoff` set to a
folder made by the export block's `git archive` line alone. Both
exited 0,
the five folders came out the same as the reviewers', the folder held
92 commits, no later one and no remote, and the unit tests passed in
it. Two more agents then ran the changed block and the one after it
as written, [one of the first kind](reviews/pr7/last-answers.txt) with
a folder made the same way and [one of the second kind](reviews/pr7/last-rebuild.txt)
after the export block. Both report the same: exit 0, the five
folders the same, 92 commits, no later commit, no remote, and the 93
unit tests passing in the folder.

## The program is copied as it is now

Both blocks copy the program as this repository holds it now, which
is the program as the reviewer who ran the control of sessions 94 to
96 left it. The briefs of each round
were written for the program as it stood before that round. To judge
again from an earlier state, take `trials/invite/*.py`, `seed.go`,
`controls` and `out` from the commit that saved that state:
`git log --oneline -- trials/invite/judge.py` lists them.
