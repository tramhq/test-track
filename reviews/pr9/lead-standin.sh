#!/usr/bin/env bash
# Run the block under step 6 of "How a change reaches main", as AGENTS.md has it,
# against a stand-in for GitHub built on this machine. Nothing here talks to github.com.
#
#   bash reviews/pr9/lead-standin.sh <a checkout of this repository> <an empty work folder>
#
# The stand-in is a bare copy with main at the checkout's origin/main and the branch
# handoff/addresses at the checkout's HEAD. A two-line program named gh stands in for
# GitHub's answer about the hosted checks. Invented addresses only.
set -u
repo=$(cd "$1" && pwd); work=$2
mkdir -p "$work/bin" && cd "$work" || exit 2
printf '#!/bin/sh\ncat "$GH_SAYS"\n' > bin/gh; chmod +x bin/gh
printf 'success\n' > succeeded; printf ' success\n' > running; : > none
python3 - "$repo/AGENTS.md" > block.sh <<'PY'
import sys
page = open(sys.argv[1], encoding="utf-8").read()
start = page.index("```sh\n(\n  set -eux\n  number=<number>") + len("```sh\n")
print(page[start:page.index("```", start)].replace("<number>", "9").replace("<branch>", "handoff/addresses"), end="")
PY
git init -q --bare --object-format="$(git -C "$repo" rev-parse --show-object-format)" seed.git
git -C "$repo" -c push.negotiate=false push -q "$work/seed.git" origin/main:refs/heads/main HEAD:refs/heads/handoff/addresses
git -C seed.git symbolic-ref HEAD refs/heads/main
start=$(git -C seed.git rev-parse --short main)
echo "The stand-in starts with main at $start and the branch at $(git -C seed.git rev-parse --short handoff/addresses)."

lead() {  # lead <name>: a fresh remote and a Lead's checkout of it, with a pinned address
  rm -rf "$1" "$1.git"; cp -r seed.git "$1.git"; git clone -q "$work/$1.git" "$1"
  git -C "$1" config user.name Lead; git -C "$1" config user.email 0+lead@users.noreply.github.com
  git -C "$1" config commit.gpgsign false; git -C "$1" config push.negotiate false
}
run() {  # run <name> <what gh says> [script]
  ( cd "$1" && PATH="$work/bin:$PATH" GH_SAYS="$work/$2" GIT_CONFIG_GLOBAL=/dev/null sh "${3:-$work/block.sh}" ) > "$1.out" 2>&1
  echo "  exit $?, last line run: $(grep '^+ ' "$1.out" | tail -1 | cut -c1-90)"
}
remote() { echo "  remote main: $(git -C "$1.git" log -1 --format='%h, parents %p' main), merges named for pull request 9: $(git -C "$1.git" log --format=%s main | grep -c 'Merge pull request #9')"; }

echo "A. Nothing moved and every check succeeded."; lead a; run a succeeded; remote a
echo "   The Lead's checkout: $(git -C a status -sb | head -1), at $(git -C a rev-parse --short HEAD)."
echo "F. The block once more in the same checkout."; run a succeeded; remote a
echo "D. One check still running."; lead d; run d running; remote d
echo "D2. No check has run."; lead d2; run d2 none; remote d2
echo "E. An uncommitted change in the checkout."; lead e; echo x >> e/README.md; run e succeeded; remote e
echo "I. The checkout has pinned no address."; lead i; git -C i config --unset user.email
( cd i && PATH="$work/bin:$PATH" GH_SAYS="$work/succeeded" GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_EMAIL=0+lead@users.noreply.github.com GIT_COMMITTER_EMAIL=0+lead@users.noreply.github.com sh "$work/block.sh" ) > i.out 2>&1
echo "  exit $?, last line run: $(grep '^+ ' i.out | tail -1 | cut -c1-90)"; echo "  it said: $(grep -o 'this checkout has no address of its own' i.out | head -1)"; remote i
echo "B. main moved after the branch last took it in."; lead b
git -C b commit -q --allow-empty -m "main moves"; git -C b push -q origin HEAD:main; run b succeeded; remote b
echo "   Then main is merged into the branch and pushed, and the block is run again."
git -C b switch -q -c handoff/addresses origin/handoff/addresses; git -C b merge -q origin/main -m "Take main in"
git -C b push -q origin handoff/addresses; git -C b switch -q main; run b succeeded; remote b
echo "G. The Lead's own main holds two commits that were never pushed."; lead g
git -C g commit -q --allow-empty -m one; git -C g commit -q --allow-empty -m two; run g succeeded; remote g
echo "   Of those two commits, on the remote: $(git -C g.git log --format=%s main | grep -cE '^(one|two)$')."
echo "   The Lead's checkout: $(git -C g status -sb | head -1)."
echo "H. main moves between the block's fetch and its push."; lead h
sed 's|^  git push origin HEAD:main$|  git -C "$MOVER" push -q origin HEAD:main\n  git push origin HEAD:main|' block.sh > block-h.sh
rm -rf mover; git clone -q "$work/h.git" mover; git -C mover -c user.name=Other -c user.email=0+other@users.noreply.github.com -c commit.gpgsign=false commit -q --allow-empty -m "moved meanwhile"
MOVER="$work/mover" run h succeeded "$work/block-h.sh"; remote h
echo "J. The same block joined to a command with &&, and one check still running."; lead j
{ sed '$d' block.sh; echo ') && echo joined'; } > block-j.sh; run j running "$work/block-j.sh"; remote j
