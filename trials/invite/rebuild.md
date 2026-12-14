# Build the invitation trial's folders again

[Plan](README.md) · [What it observed](observations.md) · [Second round](second/README.md) · [Handoff](../../NEXT.md)

Everything the maintainers and reviewers worked in was outside this
repository and is gone when the Lead's container goes. This page makes
it again from what is saved here. Run each block from the repository
root with Go 1.26.12. The blocks stood in [the handoff](../../NEXT.md)
while the trial ran and were moved here when it was done, on 14
December 2026.

## Export Board as the maintainers got it

The trial handed over Board at `5ffaaf2`, the last commit that touched
`board/` when the trial began. The recipe names that commit, so it
gives the same app after Board has moved on.

```sh
(
  set -eu
  export GOWORK=off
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

The Lead ran it as written on 14 December 2026. Both test packages
passed, and the app it wrote is file for file the one the reviewers
judged from. When the trial ran, the same recipe stood in the handoff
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
  : "${judge:?set it to a new folder outside this repository}"
  : "${handoff:?set it to the folder the export above printed}"
  here=$PWD
  mkdir -p "$judge/copies/base" "$judge/copies/a" "$judge/copies/b" "$judge/scratch" "$judge/briefs"
  git clone -q --single-branch --branch main https://github.com/tramhq/test-track "$judge/repo"
  cp -r trials/invite/judge.py trials/invite/adapter_a.py trials/invite/adapter_b.py \
    trials/invite/seed.go trials/invite/test_judge.py trials/invite/controls trials/invite/out \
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

The Lead ran this block on 14 December 2026, with `handoff` set to the
exported app. Each copy came out the same as the one the reviewers
judged. Nobody has started a reviewer from the folder it makes. The
briefs name `/home/user/judge`, so either use that path or change it
in them. The program needs a Python with Playwright at
`.local/browser` in the clone, made as [the pins trial says](../pins/README.md).
[The script that started the two reviewers](briefs/judge-fix-workflow.txt)
is saved with the briefs.

## The reviewers' folder, second round

Run this after the block above, with `judge` set to the same folder.
It makes copies C and D from copy A and the two patches and puts the
briefs' files in place.

```sh
(
  set -eu
  : "${judge:?set it to the folder the block above made}"
  here=$PWD
  cp -r trials/invite/judge.py trials/invite/adapter_a.py trials/invite/adapter_b.py \
    trials/invite/adapter_bc.py trials/invite/seed.go trials/invite/test_judge.py \
    trials/invite/controls trials/invite/out "$judge/repo/trials/invite/"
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

The Lead ran this second block on 14 December 2026 into a scratch
folder that held copy A. Both copies, the ten brief files and the
program's files came out the same as those the reviewers were given.
[The script that started the four](second/briefs/judging-workflow.txt)
is saved with the briefs. Start it from an empty folder.

Both blocks copy the program as this repository holds it now, which
is the program as the last reviewer left it. The briefs of each round
were written for the program as it stood before that round. To judge
again from an earlier state, take `trials/invite/judge.py`, its
adapters, `test_judge.py`, `controls` and `out` from the commit that
saved that state: `git log --oneline -- trials/invite/judge.py` lists
them.
