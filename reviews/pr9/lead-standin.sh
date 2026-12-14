#!/usr/bin/env bash
# Run the block under step 6 of "How a change reaches main", as AGENTS.md has it,
# against a stand-in for GitHub built on this machine. Nothing here talks to github.com.
#
#   bash reviews/pr9/lead-standin.sh <a checkout of this repository> <an empty work folder>
#
# The stand-in is a bare copy with main at the checkout's origin/main and the branch
# handoff/addresses at the checkout's HEAD. A program named gh stands in for GitHub:
# it runs the block's own jq expression over answers shaped like GitHub's, written
# below. Invented addresses only. The one that stands for a real inbox is used only
# as a tagger, and only a count of tags is printed.
set -u
repo=$(cd "$1" && pwd); work=$(mkdir -p "$2" && cd "$2" && pwd) || exit 2
mkdir -p "$work/bin" "$work/answers" && cd "$work" || exit 2
echo "What reviews/pr9/lead-standin.sh printed, $(date -u '+%d %B %Y') (UTC)."
echo "Every merge named below was made in a work folder against a stand-in. None is on GitHub."
echo

# The stand-in for gh. It refuses any question the block should not ask, so a run
# also shows the endpoint and the page size. Each question is logged.
cat > bin/gh <<'SH'
#!/bin/sh
echo "$2" >> "$GH_LOG"
case "$1 $2 $3" in
  "api repos/tramhq/test-track/commits/"*"/check-runs?per_page=100 --jq") exec jq -r "$4" "$GH_ANSWER" ;;
esac
echo "gh stand-in: unexpected question: $*" >&2; exit 1
SH
chmod +x bin/gh

# Answers shaped like GitHub's: total_count, and each run's name, status and conclusion.
python3 - answers <<'PY'
import json, sys
jobs = ["Pins checker controls", "A fresh Lead can recover the project",
        "Fresh app from pinned public Tram", "Board, personal pins and delayed titles",
        "A quiet list on two server processes"]
def answer(runs):
    return {"total_count": len(runs), "check_runs": [
        {"id": 1000 + i, "name": name, "status": status, "conclusion": conclusion}
        for i, (name, status, conclusion) in enumerate(runs)]}
done = [(name, "completed", "success") for name in jobs]
cases = {
    "succeeded": done,
    "failed": done[:1] + [(jobs[1], "completed", "failure")] + done[2:],
    "running": done[:2] + [(jobs[2], "in_progress", None)] + done[3:],
    "none": [],
    "one-missing": done[:4],
}
for name, runs in cases.items():
    with open(f"{sys.argv[1]}/{name}.json", "w") as out:
        json.dump(answer(runs), out, indent=1)
PY

python3 - "$repo/AGENTS.md" block.sh after.sh <<'PY'
import sys
page = open(sys.argv[1], encoding="utf-8").read()
start = page.index("```sh\n(\n  set -eux\n  number=<number>") + len("```sh\n")
end = page.index("```", start)
open(sys.argv[2], "w").write(page[start:end].replace("<number>", "9").replace("<branch>", "handoff/addresses"))
# The line after the block that brings a local main up to date.
start = page.index("```sh\n", end + 3) + len("```sh\n")
open(sys.argv[3], "w").write(page[start:page.index("```", start)])
PY
git init -q --bare --object-format="$(git -C "$repo" rev-parse --show-object-format)" seed.git
git -C "$repo" -c push.negotiate=false push -q "$work/seed.git" origin/main:refs/heads/main HEAD:refs/heads/handoff/addresses
git -C seed.git symbolic-ref HEAD refs/heads/main
echo "The stand-in starts with main at $(git -C seed.git rev-parse --short main) and the branch at $(git -C seed.git rev-parse --short handoff/addresses)."
echo "The line after the block: $(cat after.sh)"

lead() {  # lead <name>: a fresh remote and a Lead's checkout of it, with a pinned address
  rm -rf "$1" "$1.git" "$1.log"; cp -r seed.git "$1.git"; git clone -q "$work/$1.git" "$1"
  git -C "$1" config user.name Lead; git -C "$1" config user.email 0+lead@users.noreply.github.com
  git -C "$1" config commit.gpgsign false; git -C "$1" config push.negotiate false
}
# run <name> <answer> [script]. IN is a folder inside the checkout to start from,
# SHELL_IS the shell, GLOBAL a file of global settings. Each defaults to none, sh, none.
run() {
  ( cd "$1/${IN:-}" && PATH="$work/bin:$PATH" GH_ANSWER="$work/answers/$2.json" GH_LOG="$work/$1.log" \
      GIT_CONFIG_GLOBAL="${GLOBAL:-/dev/null}" ${SHELL_IS:-sh} "${3:-$work/block.sh}" ) > "$1.out" 2>&1
  echo "  exit $?, last line run: $(last "$1.out")"
}
# The last line of the trace, with each full hash cut to seven characters so the end shows.
last() { grep '^+ ' "$1" | tail -1 | sed 's/\([0-9a-f]\{7\}\)[0-9a-f]\{33,\}/\1/g' | cut -c1-100; }
remote() { echo "  remote main: $(git -C "$1.git" log -1 --format='%h, parents %p' main), merges named for pull request 9: $(git -C "$1.git" log --format=%s main | grep -c 'Merge pull request #9')"; }
said() { echo "  it said: $(grep -v '^+' "$1.out" | grep -m1 "$2")"; }
where() { echo "   The Lead's checkout: $(git -C "$1" status -sb | head -1), at $(git -C "$1" rev-parse --short HEAD)."; }

echo "A. Nothing moved and every check succeeded."; lead a; run a succeeded; remote a
said a 'is merged'; where a
echo "   gh was asked: $(sed 's/[0-9a-f]\{64\}/<head>/' a.log)"
echo "   Then the line after the block."; ( cd a && GIT_CONFIG_GLOBAL=/dev/null sh "$work/after.sh" ) > a-after.out 2>&1
echo "  exit $?"; where a
echo "F. The block once more in the same checkout, after the merge."; run a succeeded; remote a
echo "T. The branch named is main itself."; lead t
sed "s|^  branch='handoff/addresses'$|  branch='main'|" block.sh > block-t.sh; run t succeeded "$work/block-t.sh"; remote t
echo "D. One check still running."; lead d; run d running; remote d; said d '^null'
echo "D2. No check has run."; lead d2; run d2 none; remote d2
echo "K. One check failed."; lead k; run k failed; remote k; said k '^failure'
echo "L. One check never ran. The block passes: it reads the checks that exist, not the ones that should. A known limit."
lead l; run l one-missing; remote l; echo "  check runs in the answer: $(jq '.check_runs | length' answers/one-missing.json), of the workflow's five jobs"
echo "E. An uncommitted change in the checkout."; lead e; echo x >> e/README.md; run e succeeded; remote e
echo "I. The checkout has pinned no address."; lead i; git -C i config --unset user.email
( cd i && PATH="$work/bin:$PATH" GH_ANSWER="$work/answers/succeeded.json" GH_LOG="$work/i.log" GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_EMAIL=0+lead@users.noreply.github.com GIT_COMMITTER_EMAIL=0+lead@users.noreply.github.com sh "$work/block.sh" ) > i.out 2>&1
echo "  exit $?, last line run: $(last i.out)"; echo "  it said: $(grep -o 'this checkout has no address of its own' i.out | head -1)"; remote i
echo "   The checkout is left on no branch: $(git -C i status -sb | head -1). Then git checkout - as the page says."
git -C i checkout -q -; echo "  exit $?"; where i
echo "B. main moved after the branch last took it in."; lead b
git -C b commit -q --allow-empty -m "main moves"; git -C b push -q origin HEAD:main; run b succeeded; remote b
echo "   Then main is merged into the branch and pushed, and the block is run again."
git -C b switch -q -c handoff/addresses origin/handoff/addresses; git -C b merge -q origin/main -m "Take main in"
git -C b push -q origin handoff/addresses; git -C b switch -q main; run b succeeded; remote b
echo "G. The Lead's own main holds two commits that were never pushed."; lead g
git -C g commit -q --allow-empty -m one; git -C g commit -q --allow-empty -m two; run g succeeded; remote g
echo "   Of those two commits, on the remote: $(git -C g.git log --format=%s main | grep -cE '^(one|two)$')."
where g
echo "   Then the line after the block, which will not move a main that holds work of its own."
( cd g && GIT_CONFIG_GLOBAL=/dev/null sh "$work/after.sh" ) > g-after.out 2>&1; echo "  exit $?"; where g
echo "H. main moves between the block's fetch and its push."; lead h
sed 's|^  git push --no-follow-tags origin HEAD:refs/heads/main$|  git -C "$MOVER" push -q origin HEAD:main\n&|' block.sh > block-h.sh
rm -rf mover; git clone -q "$work/h.git" mover; git -C mover -c user.name=Other -c user.email=0+other@users.noreply.github.com -c commit.gpgsign=false commit -q --allow-empty -m "moved meanwhile"
MOVER="$work/mover" run h succeeded "$work/block-h.sh"; remote h; where h
echo "M. A local branch named origin/main, at the commit before main."; lead m
git -C m branch origin/main refs/remotes/origin/main^1; run m succeeded; remote m
echo "   Lines that say a name is ambiguous: $(grep -c ambiguous m.out)."
echo "   Control: the same, with main named origin/main as the block had it."; lead m0
git -C m0 branch origin/main refs/remotes/origin/main^1
sed 's|^  main=refs/remotes/origin/main$|  main=origin/main|' block.sh > block-m0.sh; run m0 succeeded "$work/block-m0.sh"; remote m0
echo "N. push.followTags is set, and an annotated tag points at the branch's last commit."; lead n
printf '[push]\n\tfollowTags = true\n' > followtags.config
git -C n -c user.name=Mara -c user.email=mara@mail.internal tag -a review-mark -m "Reviewed" refs/remotes/origin/handoff/addresses
GLOBAL="$work/followtags.config" run n succeeded; remote n
echo "   Tags on the remote: $(git -C n.git tag | wc -l). Tags in the checkout: $(git -C n tag | wc -l)."
echo "   Control: the same, with the push line the block had before."; lead n0
git -C n0 -c user.name=Mara -c user.email=mara@mail.internal tag -a review-mark -m "Reviewed" refs/remotes/origin/handoff/addresses
sed 's|^  git push --no-follow-tags origin HEAD:refs/heads/main$|  git push origin HEAD:main|' block.sh > block-n0.sh
GLOBAL="$work/followtags.config" run n0 succeeded "$work/block-n0.sh"; remote n0
echo "   Tags on the remote: $(git -C n0.git tag | wc -l)."
echo "W. A run from a folder that is no checkout."; lead w; mkdir -p outside
( cd outside && PATH="$work/bin:$PATH" GH_ANSWER="$work/answers/succeeded.json" GH_LOG="$work/w.log" GIT_CONFIG_GLOBAL=/dev/null sh "$work/block.sh" ) > w.out 2>&1
echo "  exit $?, last line run: $(last w.out)"; remote w
echo "O. A run from a folder inside the checkout."; lead o; IN=board run o succeeded; remote o; where o
echo "P. A commit that cannot be signed."; lead p
git -C p config commit.gpgsign true; git -C p config gpg.program false; run p succeeded; remote p
echo "   A half-made merge: $(git -C p rev-parse -q --verify MERGE_HEAD >/dev/null && echo yes || echo no), with $(git -C p diff --cached --name-only | wc -l) files staged. $(git -C p status -sb | head -1)."
echo "   Then what the page says: git merge --abort, git checkout -, fix what stopped it, run again."
git -C p merge --abort; echo "  merge --abort: exit $?"; git -C p checkout -q -; echo "  checkout -: exit $?"
git -C p config commit.gpgsign false; where p
run p succeeded; remote p
echo "Q. The block joined to a command with ||, and one check failed."; lead q
{ sed '$d' block.sh; echo ') || echo "block failed"'; } > block-q.sh; run q failed "$work/block-q.sh"; remote q
echo "J. The block joined to a command with &&, and one check still running."; lead j
{ sed '$d' block.sh; echo ') && echo joined'; } > block-j.sh; run j running "$work/block-j.sh"; remote j
echo "R. A branch whose name holds \$(id)."; lead r
git -C r.git branch 'handoff/x$(id)' handoff/addresses
sed "s|^  branch='handoff/addresses'$|  branch='handoff/x\$(id)'|" block.sh > block-r.sh; run r succeeded "$work/block-r.sh"; remote r
echo "   Lines that show id was run: $(grep -c 'uid=' r.out). The merge's message: $(git -C r.git log -1 --format=%s main)"
echo "X. Lines a tool adds to its commit messages, put in message after an empty line."; lead x
sed 's|^  message="Merge pull request #$number from tramhq/$branch"$|  message="Merge pull request #$number from tramhq/$branch\n\nMade-with: an invented tool"|' block.sh > block-x.sh
run x succeeded "$work/block-x.sh"; remote x
echo "   The merge's message, its lines joined by |: $(echo "$(git -C x.git log -1 --format=%B main)" | paste -sd'|')"
echo "V. The branch tracks a file that the checkout holds as an ignored file of its own."; lead v
git -C v switch -q -c capture origin/handoff/addresses; mkdir -p v/.local; echo "from the branch" > v/.local/capture.txt
git -C v add -f .local/capture.txt; git -C v commit -q -m "Track a capture"; git -C v push -q origin capture:handoff/addresses
git -C v switch -q main; git -C v branch -q -D capture; mkdir -p v/.local; echo "the Lead's own" > v/.local/capture.txt
echo "   Before: git status --porcelain --ignored says $(git -C v status --porcelain --ignored)"
run v succeeded; remote v
echo "   After: the checkout's .local/capture.txt $(cat v/.local/capture.txt 2>/dev/null || echo 'is gone'). Git said nothing of it: $(grep -ci 'capture.txt.*\(overwritten\|untracked\)' v.out)."
echo "U. The last line fails: a hook stops the move back to the branch."; lead u
printf '#!/bin/sh\n! git symbolic-ref -q HEAD >/dev/null\n' > u/.git/hooks/post-checkout; chmod +x u/.git/hooks/post-checkout
run u succeeded; remote u; echo "  the line before it said: $(grep -B1 '^+ git checkout -$' u.out | head -1)"
for shell in bash dash; do
  echo "S. Case A under $shell."; lead "s-$shell"; SHELL_IS=$shell run "s-$shell" succeeded; remote "s-$shell"
  echo "S. Case K under $shell."; lead "sk-$shell"; SHELL_IS=$shell run "sk-$shell" failed; remote "sk-$shell"
done
