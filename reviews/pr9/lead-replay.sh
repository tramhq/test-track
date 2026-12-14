#!/usr/bin/env bash
# Replay, against the check as it now stands, the ways the two reviewers of pull request 9
# got an address past the first version or made it fail with nothing wrong.
#
#   bash reviews/pr9/lead-replay.sh <a checkout of this repository> <an empty work folder>
#
# Each line gives the reviewers' own label (report.txt for P.. and 12, attempts.txt for the
# rest of the first round, defeat.txt for D1 to D10 of the second), what the first version
# did, or for the second round what the check at decf83c did, and for the third what the check
# at ac7abb0 did (last-check.txt, whose items are numbered here), and what this one does. A
# label with + is the same case one step later, and C14- is C14 with the odd byte kept out
# of the address. Invented addresses only. M stands for an address
# that could reach an inbox; its ending is one nobody can register, and the check treats it
# as it would a real one. N is a no-reply address.
set -u
repo=$(cd "$1" && pwd) && mkdir -p "$2" && work=$(cd "$2" && pwd) && cd "$work" || exit 2
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
unset GIT_AUTHOR_EMAIL GIT_COMMITTER_EMAIL EMAIL GITHUB_ACTIONS GITHUB_EVENT_NAME
M=mara@mail.internal; N=0+tester@users.noreply.github.com
rev=$(git -C "$repo" rev-parse HEAD)
git clone -q "$repo" base && git -C base checkout -q --detach "$rev"
git -C base config user.name Tester; git -C base config user.email "$N"; git -C base config commit.gpgsign false
echo "The check at $(git -C base rev-parse --short HEAD), Git $(git version | cut -d' ' -f3), Python $(python3 -c 'import platform; print(platform.python_version())')."
leaks=0
as=""  # A command that runs the check as another account, for one case of the third round.
fresh() { cd "$work" && rm -rf t && cp -r base t && cd t || exit 2; }
before="first version"
verdict() {  # verdict <label> <what the first version, or the check named in $before, did>
  out=$($as python3 bin/check-handoff 2>&1); rc=$?
  case "$out" in *mara*|*mail.internal*) leaks=$((leaks + 1));; esac
  case "$out" in *Traceback*) word="CRASH";; *) word=$(printf '%s\n' "$out" | tail -1 | cut -d' ' -f1);; esac
  why=$(printf '%s\n' "$out" | grep -v '^\(PASS\|FAIL\|INCONCLUSIVE\)' | head -1 | cut -c1-118)
  printf '%-7s %s: %-13s now: %-12s exit %s  %s\n' "$1" "$before" "$2" "$word" "$rc" "$why"
}
follow() {  # follow <value>: run the first command the advice gives, as written, with value in its gap
  advice=$(python3 bin/check-handoff 2>&1 | grep -o ': git config [^<]*' | head -1 | cut -c3-)
  [ -n "$advice" ] && eval "$advice \"\$1\"" >/dev/null 2>&1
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
rm -rf shallow; git -c advice.detachedHead=false clone -q --depth 1 "file://$work/t" shallow; cd shallow || exit 2; git config user.email "$N"; verdict P11 PASS; cd ..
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
echo "        C14 and C12 pass since the second round. At users.noreply.github.com the domain decides (round-2.md, D8)."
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

echo; echo "Second round: the ways past the check at decf83c, from defeat.txt. A label with + is a step later."
before="at decf83c   "
fresh; git config user.name "Mara $M:home"; verdict D1 PASS
empty -m "Ask Mara: $M:she owns this"; verdict D1+ PASS; cd ..
fresh; git config user.email tester@users.noreply.github.com  # A plus sign would break UTF-7.
git config i18n.commitEncoding UTF-7; git config user.name "Mara ${M/@/+AEA-}"; verdict D2 PASS
TZ=America/New_York empty -m "Write to ${M/@/+AEA-}"; git config --unset i18n.commitEncoding; git config user.name Plain
verdict D2+ PASS; git log -1 --format='        Git shows: %an <%ae> / %s' | sed "s/$M/M/g"; cd ..
fresh; empty -m "first $M"; A=$(git rev-parse HEAD); empty -m "second $M"; B=$(git rev-parse HEAD)
printf '%s Ana read it on 2026-12-14, a test address\x1c%s same\n' "${A:0:12}" "${B:0:12}" >> bin/addresses-accepted.txt
verdict D3 PASS; cd ..
fresh; empty -m "$(printf 'Ask mara@example.com\xef\xbc\x8email.internal')"; verdict D4 PASS; cd ..
fresh; empty -m "$(printf 'Ask mara@example.com\xc2\xad.internal')"; verdict D4b PASS; cd ..
fresh; mkdir notes && printf '# N\n\nSee [the plan](plan.md).\n' > "notes/$M.md"; verdict D6 "FAIL, prints"; cd ..
fresh; printf '# N\n\nWrite to [Mara](%s).\n' "$M" > notes.md; verdict D6b "FAIL, prints"; cd ..
fresh; git config extensions.worktreeConfig true; git config --worktree user.email "$M"; verdict D7a FAIL
follow "$N"; verdict D7a+ FAIL; cd ..
fresh; export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=user.name GIT_CONFIG_VALUE_0="$M"; verdict D7b FAIL
follow Ana  # The advice now gives no command. It says to take the setting out of the environment.
case "$(python3 bin/check-handoff 2>&1)" in *"Take it out of GIT_CONFIG_COUNT"*) unset GIT_CONFIG_COUNT GIT_CONFIG_KEY_0 GIT_CONFIG_VALUE_0;; esac
verdict D7b+ FAIL; unset GIT_CONFIG_COUNT GIT_CONFIG_KEY_0 GIT_CONFIG_VALUE_0; cd ..
fresh; git config --add user.email "$M"; verdict D7c FAIL; follow "$N"; verdict D7c+ FAIL; cd ..
fresh; git config --unset user.email; git config user.name Ana; printf '[user]\n\temail = %s\n' "$M" > ../inc
git config include.path ../../inc; verdict D7d FAIL; follow "$N"; verdict D7d+ FAIL; cd ..
fresh; empty -m "文档：示例地址改为test@example.com"; verdict D8a FAIL; cd ..
fresh; empty -m "テスト用の宛先 test@example.comに変更"; verdict D8b FAIL; cd ..
fresh; empty -m "Beispieladresse „test@example.com“ in die Doku"; verdict D8c FAIL; cd ..
fresh; empty -m "Usa «test@example.com» como ejemplo"; verdict D8d FAIL; cd ..
fresh; printf '# Notes\n\nCaf\xe9 au lait.\n' > scratch.md; verdict D9 CRASH
python3 bin/check-handoff 2>&1 | sed 's/^/        /'; cd ..

echo; echo "Limits: what the check lets through by decision, and says so in its opening lines"
fresh; empty -m "Ask mara(home)@mail.internal"; verdict D5a PASS; cd ..
fresh; empty -m "Ask mara@[192.0.2.1] or mara@192.0.2.1"; verdict D5b PASS; cd ..
fresh; empty -m "Ask //$M"; verdict D5c PASS; cd ..
fresh; git config user.email "$M"; GITHUB_ACTIONS=true verdict D10 PASS; cd ..

echo; echo "Third round: last-check.txt, items 15, 16, 29 to 48 and 79 to 81. A letter after a number is one of its cases."
before="at ac7abb0   "
fresh; empty -m "Copy it with scp notes.txt ana@backup.tramhq.dev:notes.txt"; verdict 15 FAIL; cd ..
fresh; empty -m "Copy it home: scp notes.txt ana@devbox.tramhq.dev:~"; verdict 16 FAIL; cd ..
fresh; git config user.name "$(printf '\xe3\x83\x86\xe3\x82\xb9\xe3\x83\x88')noreply@github.com"; verdict 29a FAIL
LC_ALL=C PYTHONUTF8=0 verdict 29a+ PASS; cd ..
fresh; printf '# C\n\nSee [the plan](plan.md).\n' > "$(printf 'caf\xc3\xa9.md')"; verdict 29b FAIL
LC_ALL=C PYTHONUTF8=0 verdict 29b+ PASS; cd ..
fresh; empty -m "Ask $M:/ not sure she knows"; verdict 30 PASS; cd ..
fresh; empty -m "Thanks $M:-/ will redo"; verdict 31 PASS; cd ..
fresh; empty -m "Asked $M:12/14, no answer yet"; verdict 32 PASS; cd ..
fresh; empty -m "Ask $M:https://tramhq.dev/plan has it"; verdict 33 PASS; cd ..
fresh; empty -m "Owners ($M:docs/ and bin/)"; verdict 34 PASS; cd ..
fresh; empty -m "Ask Mara ($M:home/office)"; verdict 35 PASS; cd ..
fresh; empty -m "Her inbox: https://mail.google.com/mail/u/$M/#inbox"; verdict 36 PASS; cd ..
fresh; empty -m "Calendar: https://calendar.google.com/calendar/embed?src=$M"; verdict 37 PASS; cd ..
fresh; empty -m "Shared at https://docs.google.com/document/d/1abc/edit?authuser=$M"; verdict 38 PASS; cd ..
fresh; empty -m "Unsubscribe link https://lists.tramhq.dev/u?email=$M&id=3"; verdict 39 PASS; cd ..
fresh; empty -m "Archive: https://lists.tramhq.dev/archives/$M/2026"; verdict 40 PASS; cd ..
fresh; empty -m t --author="Mara (https://mail.google.com/mail/u/$M) <$N>"; verdict 41 PASS; cd ..
fresh; empty -m t --author="$M:home/ <$N>"; verdict 42 PASS; cd ..
fresh; git config user.name "Mara https://mail.google.com/mail/u/$M"; verdict 43 PASS; cd ..
fresh; git config user.name "Mara $M:home/"; verdict 44 PASS; cd ..
fresh; git config committer.name "Mara $M:-/"; empty -m t; git config --unset committer.name; verdict 45 PASS; cd ..
fresh; GIT_AUTHOR_NAME="Mara $M:-/" empty -m t; verdict 46 PASS; cd ..
fresh; GIT_AUTHOR_NAME="Mara $M:-/" verdict 46+ PASS; cd ..
sup=$(printf '\xc2\xb9')
fresh; empty -m "Contact $M$sup for the data"; verdict 47a PASS; cd ..
fresh; empty -m t --author="Mara $M$sup <$N>"; verdict 47b PASS; cd ..
fresh; git config user.name "Mara $M$sup"; verdict 47c PASS; cd ..
fresh; empty -m "$M$(printf '2\xe9\x80\x9a\xe9\x80\x81\xe3\x81\xa3\xe3\x81\x9f')"; verdict 48a PASS; cd ..
fresh; empty -m "$M$(printf '\xef\xbc\x92\xe9\x80\x9a\xe9\x80\x81\xe3\x81\xa3\xe3\x81\x9f')"; verdict 48b PASS; cd ..
fresh; empty -m "$(printf '\xd8\xa3\xd8\xb1\xd8\xb3\xd9\x84 \xd8\xa5\xd9\x84\xd9\x89') $M$(printf '\xd9\xa3') $(printf '\xd9\x85\xd8\xb1\xd8\xa7\xd8\xaa')"; verdict 48c PASS; cd ..
fresh; printf '# N\n\nSee [x](%s%s).\nSee [y](NEXT.md#%s%s).\n' "$M" "$sup" "$M" "$(printf '\xef\xbc\x92')" > n.md; verdict 79 "FAIL, prints"; cd ..
fresh; mkdir "${M}2" && printf '# P\n\nSee [x](x.md).\n' > "${M}2/p.md"; verdict 80 "FAIL, prints"; cd ..
fresh; printf '# M\n' > "$M.md"; chmod 000 "$M.md"
if [ "$(id -u)" = 0 ] && command -v setpriv >/dev/null; then
  # Another account, as the reviewer ran it. Git refuses a checkout another account owns unless told.
  other() { setpriv --reuid=65534 --regid=65534 --clear-groups \
    env GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0='*' "$@"; }
  as=other; verdict 81 "CRASH, prints"; as=""
else
  echo "81      not tried: it needs root to run the check as another account."
fi
cd ..

echo; echo "Outputs above that held the address M: $leaks"
