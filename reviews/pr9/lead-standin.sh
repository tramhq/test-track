#!/usr/bin/env bash
# Run the block under step 6 of "How a change reaches main", as AGENTS.md has it,
# against a stand-in for GitHub built on this machine. Nothing here talks to github.com.
#
#   bash reviews/pr9/lead-standin.sh <a checkout of this repository> <an empty work folder>
#
# The stand-in is a bare copy with main at the checkout's origin/main and the branch
# handoff/addresses at the checkout's HEAD. Run it in a checkout whose origin/main is
# an ancestor of HEAD, as it is right after the branch has taken main in. In any other
# checkout every case that should merge stops at merge-base and shows nothing. A program named gh stands in for GitHub:
# it runs the block's own jq expressions over answers shaped like GitHub's, written
# below, for the check runs and for the pull request. Invented addresses only. The one
# that stands for a real inbox is used only as a tagger, and only a count of tags is printed.
set -u
repo=$(cd "$1" && pwd); work=$(mkdir -p "$2" && cd "$2" && pwd) || exit 2
mkdir -p "$work/bin" "$work/answers" && cd "$work" || exit 2
echo "What reviews/pr9/lead-standin.sh printed, $(date -u '+%d %B %Y') (UTC)."
echo "Every merge named below was made in a work folder against a stand-in. None is on GitHub."
echo

# The stand-in for gh. It refuses any question the block should not ask, so a run
# also shows the endpoint and the page size. Each question is logged. A pull request
# with no saved answer gets what GitHub gives a number it does not know.
cat > bin/gh <<'SH'
#!/bin/sh
echo "$2" >> "$GH_LOG"
case "$1 $2 $3" in
  "api repos/tramhq/test-track/commits/"*"/check-runs?per_page=100 --jq") exec jq -r "$4" "$GH_ANSWER" ;;
  "api repos/tramhq/test-track/pulls/"*" --jq")
    number=${2#repos/tramhq/test-track/pulls/}
    case "$number" in *[!0-9]*|"") ;; *)
      test -f "$GH_PULLS/$number.json" && exec jq -r "$4" "$GH_PULLS/$number.json"
      echo "gh: Not Found (HTTP 404)" >&2; exit 1 ;;
    esac ;;
esac
echo "gh stand-in: unexpected question: $*" >&2; exit 1
SH
chmod +x bin/gh

# Answers shaped like GitHub's. For check runs: total_count, and on one page of at most
# a hundred, each run's name, status and conclusion. For a pull request: its number,
# state, and the ref of its base and of its head.
python3 - answers <<'PY'
import json, os, sys
jobs = ["Pins checker controls", "A fresh Lead can recover the project",
        "Fresh app from pinned public Tram", "Board, personal pins and delayed titles",
        "A quiet list on two server processes"]
def answer(runs):
    # GitHub counts every run but sends only the first page.
    return {"total_count": len(runs), "check_runs": [
        {"id": 1000 + i, "name": name, "status": status, "conclusion": conclusion}
        for i, (name, status, conclusion) in enumerate(runs)][:100]}
done = [(name, "completed", "success") for name in jobs]
cases = {
    "succeeded": done,
    "failed": done[:1] + [(jobs[1], "completed", "failure")] + done[2:],
    "running": done[:2] + [(jobs[2], "in_progress", None)] + done[3:],
    "none": [],
    "one-missing": done[:4],
    # A hundred and one runs, and the one past the first page failed.
    "past-a-page": [(f"Check {n}", "completed", "success") for n in range(1, 101)]
                   + [("Check 101", "completed", "failure")],
}
for name, runs in cases.items():
    with open(f"{sys.argv[1]}/{name}.json", "w") as out:
        json.dump(answer(runs), out, indent=1)
def pull(number, state, base, head):
    return {"number": number, "state": state, "title": "An invented title",
            "base": {"ref": base}, "head": {"ref": head}}
pulls = {
    "open": [pull(9, "open", "main", "handoff/addresses"), pull(10, "open", "main", "handoff/other")],
    "closed": [pull(9, "closed", "main", "handoff/addresses")],
    "other-base": [pull(9, "open", "release", "handoff/addresses")],
    "x-id": [pull(9, "open", "main", "handoff/x$(id)")],
}
for folder, answers in pulls.items():
    os.makedirs(f"{sys.argv[1]}/pulls/{folder}")
    for one in answers:
        with open(f"{sys.argv[1]}/pulls/{folder}/{one['number']}.json", "w") as out:
            json.dump(one, out, indent=1)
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
# SHELL_IS the shell, GLOBAL a file of global settings, PULLS the folder of answers
# about pull requests. Each defaults to none, sh, none, open.
run() {
  ( cd "$1/${IN:-}" && PATH="$work/bin:$PATH" GH_ANSWER="$work/answers/$2.json" GH_LOG="$work/$1.log" \
      GH_PULLS="$work/answers/pulls/${PULLS:-open}" \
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
echo "   gh was asked: $(sed 's/[0-9a-f]\{64\}/<head>/' a.log | paste -sd' ')"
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
( cd i && PATH="$work/bin:$PATH" GH_ANSWER="$work/answers/succeeded.json" GH_PULLS="$work/answers/pulls/open" GH_LOG="$work/i.log" GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_EMAIL=0+lead@users.noreply.github.com GIT_COMMITTER_EMAIL=0+lead@users.noreply.github.com sh "$work/block.sh" ) > i.out 2>&1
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
sed 's|^  git push --no-follow-tags origin "$merge:refs/heads/main"$|  git -C "$MOVER" push -q origin HEAD:main\n&|' block.sh > block-h.sh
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
sed 's|^  git push --no-follow-tags origin "$merge:refs/heads/main"$|  git push origin "$merge:refs/heads/main"|' block.sh > block-n0.sh
GLOBAL="$work/followtags.config" run n0 succeeded "$work/block-n0.sh"; remote n0
echo "   Tags on the remote: $(git -C n0.git tag | wc -l)."
echo "W. A run from a folder that is no checkout."; lead w; mkdir -p outside
( cd outside && PATH="$work/bin:$PATH" GH_ANSWER="$work/answers/succeeded.json" GH_PULLS="$work/answers/pulls/open" GH_LOG="$work/w.log" GIT_CONFIG_GLOBAL=/dev/null sh "$work/block.sh" ) > w.out 2>&1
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
sed "s|^  branch='handoff/addresses'$|  branch='handoff/x\$(id)'|" block.sh > block-r.sh; PULLS=x-id run r succeeded "$work/block-r.sh"; remote r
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
echo "U. A hook fails when the block goes back to the branch, before the push."; lead u
printf '#!/bin/sh\n! git symbolic-ref -q HEAD >/dev/null\n' > u/.git/hooks/post-checkout; chmod +x u/.git/hooks/post-checkout
run u succeeded; remote u; echo "  lines that say it is merged: $(grep -v '^+' u.out | grep -c 'is merged')"; where u
echo "   Then the hook is taken out and the block is run again."; rm u/.git/hooks/post-checkout; run u succeeded; remote u
for shell in bash dash; do
  echo "S. Case A under $shell."; lead "s-$shell"; SHELL_IS=$shell run "s-$shell" succeeded; remote "s-$shell"
  echo "S. Case K under $shell."; lead "sk-$shell"; SHELL_IS=$shell run "sk-$shell" failed; remote "sk-$shell"
  echo "S. Case C under $shell."; lead "sc-$shell"; SHELL_IS=$shell run "sc-$shell" past-a-page; remote "sc-$shell"
  echo "S. Case PR3 under $shell."; lead "sp-$shell"; PULLS=closed SHELL_IS=$shell run "sp-$shell" succeeded; remote "sp-$shell"
done
echo "C. A hundred and one check runs, and the one past the first page failed."; lead c; run c past-a-page; remote c
echo "  check runs the host reports: $(jq .total_count answers/past-a-page.json), on the page: $(jq '.check_runs | length' answers/past-a-page.json)"
said c '^missing'
# A file of the checkout that the branch does not change, so a mark on it alone decides.
still=$(git -C seed.git ls-tree -r --name-only main | grep -vxF -f <(git -C seed.git diff --name-only main handoff/addresses) | grep -m1 '\.md$')
echo "E2. README.md is marked assume-unchanged and edited."; lead e2
git -C e2 update-index --assume-unchanged README.md; echo "the Lead's own line" >> e2/README.md
echo "   Before: git status --porcelain says '$(git -C e2 status --porcelain)'."
run e2 succeeded; remote e2; echo "   Questions gh was asked: $(cat e2.log 2>/dev/null | wc -l). Fetched: $(grep -c '^+ git fetch' e2.out)."
echo "   The edit: $(grep -c "the Lead's own line" e2/README.md) line still there."; where e2
echo "E3. The same mark with no edit."; lead e3; git -C e3 update-index --assume-unchanged README.md; run e3 succeeded; remote e3
echo "E4. A file marked skip-worktree, $still, which the branch does not change."; lead e4
git -C e4 update-index --skip-worktree "$still"; run e4 succeeded; remote e4
echo "Y. The remote refuses the push."; lead y
printf '#!/bin/sh\necho "the stand-in refuses every push" >&2\nexit 1\n' > y.git/hooks/pre-receive; chmod +x y.git/hooks/pre-receive
run y succeeded; remote y; where y
echo "   A half-made merge: $(git -C y rev-parse -q --verify MERGE_HEAD >/dev/null && echo yes || echo no), with $(git -C y diff --cached --name-only | wc -l) files staged."
echo "PR1. The number of another open pull request, 10, from another branch."; lead pr1
sed 's|^  number=9$|  number=10|' block.sh > block-pr1.sh; run pr1 succeeded "$work/block-pr1.sh"; remote pr1
echo "PR2. A number the host does not know, 99."; lead pr2
sed 's|^  number=9$|  number=99|' block.sh > block-pr2.sh; run pr2 succeeded "$work/block-pr2.sh"; remote pr2; said pr2 'Not Found'
echo "PR3. The pull request is closed."; lead pr3; PULLS=closed run pr3 succeeded; remote pr3
echo "PR4. The pull request is aimed at another branch, release."; lead pr4; PULLS=other-base run pr4 succeeded; remote pr4
for one in pr1 pr2 pr3 pr4; do echo "   $one fetched: $(grep -c '^+ git fetch' $one.out)."; done
