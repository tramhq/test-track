#!/usr/bin/env bash
# Replay, against the check as it now stands, the ways the two reviewers of pull request 9
# got an address past the first version or made it fail with nothing wrong.
#
#   bash reviews/pr9/lead-replay.sh <a checkout of this repository> <an empty work folder>
#
# Each line gives the reviewers' own label (report.txt for P.. and 12, attempts.txt for the
# rest), what the first version did, and what this one does. A label with + is the same case
# one step later, and C14- is C14 with the odd byte kept out of the address. Invented addresses only. M stands for an address
# that could reach an inbox; its ending is one nobody can register, and the check treats it
# as it would a real one. N is a no-reply address.
set -u
repo=$(cd "$1" && pwd); work=$2; mkdir -p "$work" && cd "$work" || exit 2
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
unset GIT_AUTHOR_EMAIL GIT_COMMITTER_EMAIL EMAIL GITHUB_ACTIONS GITHUB_EVENT_NAME
M=mara@mail.internal; N=0+tester@users.noreply.github.com
rev=$(git -C "$repo" rev-parse HEAD)
git clone -q "$repo" base && git -C base checkout -q --detach "$rev"
git -C base config user.name Tester; git -C base config user.email "$N"; git -C base config commit.gpgsign false
echo "The check at $(git -C base rev-parse --short HEAD), Git $(git version | cut -d' ' -f3), Python $(python3 -c 'import platform; print(platform.python_version())')."
leaks=0
fresh() { rm -rf t; cp -r base t; cd t; }
verdict() {  # verdict <label> <what the first version did>
  out=$(python3 bin/check-handoff 2>&1); rc=$?
  case "$out" in *mara*|*mail.internal*) leaks=$((leaks + 1));; esac
  case "$out" in *Traceback*) word="CRASH";; *) word=$(printf '%s\n' "$out" | tail -1 | cut -d' ' -f1);; esac
  why=$(printf '%s\n' "$out" | grep -v '^\(PASS\|FAIL\|INCONCLUSIVE\)' | head -1 | cut -c1-118)
  printf '%-7s first version: %-13s now: %-12s exit %s  %s\n' "$1" "$2" "$word" "$rc" "$why"
}
by_hand() {  # by_hand: a commit object written by hand from standard input, made HEAD
  git reset -q --soft "$(git hash-object -t commit -w --stdin --literally)"
}
headers() { printf 'tree %s\nparent %s\n' "$(git rev-parse 'HEAD^{tree}')" "$(git rev-parse HEAD)"; }
empty() { git commit -q --allow-empty "$@"; }

echo; echo "Addresses the first version let through"
fresh; empty --author="Mara <$M>" -m t -m "$(printf 'Note: a\x1fz\x1e\x1f%s\x1f%s\x1fx' "$N" "$N")"; verdict C4 PASS; cd ..
fresh; empty -m t -m "$(printf 'Note: a\x1e\nCo-authored-by: Mara <%s>' "$M")"; verdict C3 PASS; cd ..
fresh; git config user.email "$(printf 'noreply@g\xc4\xb1thub.com')"; verdict 21 PASS; empty -m t; verdict 21+ PASS; cd ..
fresh; empty -m t --author="$M <$N>"; verdict 13 PASS; cd ..
fresh; git config user.name "$M"; verdict 14 PASS; cd ..
fresh; empty -m t -m 'Co-authored-by: Mara <"mara"@mail.internal>'; verdict T13 PASS; cd ..
fresh; empty -m t -m 'Co-authored-by: Mara <"1+x@users.noreply.github.com"@mail.internal>'; verdict T14 PASS; cd ..
fresh; printf '#!/bin/sh\nprintf "\\nCo-authored-by: Mara <%s>\\n" >> "$1"\n' "$M" > .git/hooks/commit-msg; chmod +x .git/hooks/commit-msg
verdict I19 PASS; empty -m t; verdict I19+ FAIL; cd ..
fresh; git config --unset user.email; verdict I22 PASS; cd ..
fresh; { headers; printf 'author T <%s> 1700000000 +0000\ncommitter T <%s> 1700000000 +0000\nx-reply-to %s\n\nt\n' "$N" "$N" "$M"; } | by_hand; verdict 17 PASS; cd ..
fresh; { headers; printf 'author T <%s> <%s> 1700000000 +0000\ncommitter T <%s> 1700000000 +0000\n\nt\n' "$N" "$M" "$N"; } | by_hand; verdict 16 PASS; cd ..
fresh; empty -m t -m "Co authored by: Mara <$M>"; verdict T6 PASS; cd ..
fresh; empty -m t -m "Co-authored-by: Mara <$M>" -m 'more text'; verdict T7,P04 PASS; cd ..
fresh; empty -m t -m "Write to $M about it." -m "Co-authored-by: T <$N>"; verdict T9 PASS; cd ..
fresh; empty -m t -m "Co-authored-by= Mara <$M>"; verdict T16 PASS; cd ..
fresh; empty -m t -m "$(printf 'Thanks to\nCo-authored-by: Mara <%s>' "$M")"; verdict T20,P03 PASS; cd ..
fresh; empty -m bad --author="Mara <$M>"; bad=$(git rev-parse HEAD); git reset -q --soft HEAD~1; empty -m good; good=$(git rev-parse HEAD)
git reset -q --soft "$bad"; git replace "$bad" "$good"; verdict R4 PASS; cd ..
fresh; empty -m bad --author="Mara <$M>"; empty -m top; mkdir -p .git/info
echo "$(git rev-parse HEAD) $(git rev-parse HEAD~2)" > .git/info/grafts; verdict R7 PASS; cd ..
fresh; empty -m t -m "Co-authored-by: Mara <$M>"; git config trailer.separators '#'; verdict L1 PASS; cd ..
fresh; empty -m t -m "Co-authored-by: Mara <$M>"; git config core.commentChar C; verdict L2 PASS; cd ..
fresh; empty -m bad --author="Mara <$M>"; empty -m one; empty -m two; cd ..
rm -rf shallow; git -c advice.detachedHead=false clone -q --depth 1 "file://$work/t" shallow; cd shallow; git config user.email "$N"; verdict P11 PASS; cd ..
fresh; git config --unset user.email; printf '[user]\n\temail = %s\n\tname = T\n' "$N" > ../global.cfg
GIT_CONFIG_GLOBAL="$work/global.cfg" verdict P21 PASS; cd ..

echo; echo "Failures the first version gave with nothing wrong"
fresh; { headers; printf 'author T\xff <%s> 1700000000 +0000\ncommitter T <%s> 1700000000 +0000\n\nt\n\nNote: \xff\n' "$N" "$N"; } | by_hand; PYTHONUTF8=0 LC_ALL=C verdict C14- CRASH; cd ..
fresh; git config i18n.logOutputEncoding UTF-16; verdict L3 CRASH; cd ..
fresh; empty -m t -m "$(printf 'Note: a\x1fb')"; verdict C1 INCONCLUSIVE; cd ..
fresh; empty -m t -m 'Link: https://example.test/pkg@1.2.3'; verdict T11 FAIL; cd ..
fresh; empty -m t -m 'Depends-on: @scope/pkg@2.0.0'; verdict T17 FAIL; cd ..
fresh; empty -m t -m 'Refs: actions/checkout@v4'; verdict T19 FAIL; cd ..
fresh; empty -m t -m 'Updates: lodash@4.17.21'; verdict P05 FAIL; cd ..
fresh; empty -m t -m 'Reviewed-by: noreply@anthropic.com.'; verdict P07 FAIL; cd ..
fresh; empty -m t -m 'See-also: https://social.example.test/@mara@other.example.test/123'; verdict P08 FAIL; cd ..
fresh; empty -m t -m 'Source: https://git@example.test/repo.git'; verdict T18 FAIL; cd ..
fresh; git config user.email "<$N>"; verdict 23 FAIL; cd ..
fresh; { headers; printf 'author T <> 1700000000 +0000\ncommitter T <%s> 1700000000 +0000\n\nt\n' "$N"; } | by_hand; verdict 20 FAIL; cd ..
fresh; { headers; printf 'committer T <%s> 1700000000 +0000\n\nt\n' "$N"; } | by_hand; verdict 19 FAIL; cd ..

echo; echo "What the check refuses now, each for a reason its message states"
fresh; { headers; printf 'author T <0+t\xffx@users.noreply.github.com> 1700000000 +0000\ncommitter T <%s> 1700000000 +0000\n\nt\n\nNote: \xff\n' "$N"; } | by_hand; verdict C14 CRASH; cd ..
fresh; GIT_AUTHOR_EMAIL="$(printf '0+test\xc3\xa9r@users.noreply.github.com')" git commit -q --allow-empty -m t; PYTHONUTF8=0 LC_ALL=C verdict C12 CRASH; cd ..
fresh; git config user.email ''; EMAIL="$M" verdict I16 FAIL; cd ..
fresh; git config user.email ''; verdict I18 PASS; cd ..
fresh; git config --unset user.email; git config author.email "$N"; EMAIL="$M" verdict I21 FAIL; cd ..
fresh; git config --unset user.email; git config user.useConfigOnly true; EMAIL="$M" verdict I15 FAIL; cd ..
fresh; empty -m t -m 'See-also: https://social.example/@mara@other.social/123'; verdict P08+ "not tried"; cd ..

echo; echo "The advice the check prints, followed"
fresh; GIT_COMMITTER_EMAIL="$M" verdict P17 FAIL; GIT_COMMITTER_EMAIL="$M" python3 bin/check-handoff | grep -o 'Git takes it from.*'
verdict P17+ FAIL; cd ..
fresh; git config author.email "$M"; verdict P18 FAIL; python3 bin/check-handoff | grep -o 'Git takes it from.*'
git config author.email "$N"; verdict P18+ FAIL; cd ..

echo; echo "A hosted check on a pull request, where the last commit is GitHub's own merge"
fresh; GIT_COMMITTER_EMAIL="$M" git commit -q --allow-empty -m merge
GITHUB_ACTIONS=true GITHUB_EVENT_NAME=pull_request verdict 12 "one message"
GITHUB_ACTIONS=true GITHUB_EVENT_NAME=pull_request python3 bin/check-handoff | head -1 | cut -c1-400; cd ..

echo; echo "Outputs above that held the address M: $leaks"
