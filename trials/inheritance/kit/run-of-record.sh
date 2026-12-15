#!/bin/sh
# Makes one run of record of the judging program, for the Lead.
#
#   run-of-record.sh REPO COMMIT FOLDER COPY [--control | --mixed | --only=N[,N...]]
#
# REPO    a checkout of this repository that holds COMMIT
# COMMIT  the full name of the commit whose judging program was read
#         by people who did not write it
# FOLDER  where the commit is unpacked and where the output stays.
#         Made on first use. One folder serves every run of one COMMIT.
# COPY    a1, a2, b1, b2, c1 or c2
#
# --only=N makes the observations named and nothing else. It is for an
# observation that ended as not run and is run again.
#
# A run of record is made by the lines that were read, so the whole
# commit is unpacked with git archive into FOLDER/tree and never taken
# from a working tree. The program runs from
# FOLDER/tree/trials/inheritance/judge, the place the commit gives it.
# It looks for the quiet run of an earlier trial three folders above
# itself, so it cannot run from a folder of its own. This script's
# first form unpacked the program alone, and observation 7 ended as
# not run in both copies of arm A for that reason. The log has it.
#
# The script prints sixteen characters of a hash of the program's own
# files, worked out as the program works them out. The program prints
# the same sixteen in its line "program:". If the two differ the run
# is no run of record.
#
# The program needs the folder make-judge-folder.sh makes, at
# /home/user/inherit-judge: the six copies, the three apps as handed
# over and arm C's gems. It only reads them. It also starts the quiet
# run inside that folder's copy of the repository and takes one file
# of the quiet trial from there, so the script stops unless that
# folder's trials/quiet is the commit's.
#
# One run at a time, on a quiet machine. The script refuses to start
# while a program of another trial runs, while another run of this
# program runs, or while the one-minute load average is 0.50 or more.
# It does not know whether an agent is at work. The Lead does, and
# starts no run of record while one is.
#
# The program's own output goes to
# FOLDER/tree/trials/inheritance/judge/out/COPY-N, which the program
# numbers and never removes. What it prints goes to FOLDER/logs. Read
# every answer of 400 or more and every answer with status 0 in a
# run's folder before writing a verdict down.
set -eu

repo=$(cd "$1" && pwd)
commit=$2
mkdir -p "$3"
folder=$(cd "$3" && pwd)
copy=$4
kind=${5:-}
py=/home/user/test-track/.local/browser/bin/python
kit=/home/user/inherit-judge
tree=$folder/tree
judge=$tree/trials/inheritance/judge

case "$copy" in a1|a2|b1|b2|c1|c2) ;; *) echo "no such copy: $copy" >&2; exit 2 ;; esac
case "$kind" in ''|--control|--mixed|--only=*) ;; *) echo "no such kind of run: $kind" >&2; exit 2 ;; esac
test "$(git -C "$repo" rev-parse --verify "$commit^{commit}")" = "$commit"
test -d "$kit/copies/$copy"
test -d "$kit/handed"
test -x "$py"

others=$(pgrep -fc 'trials\.' || true)
if test "$others" != 0; then
  echo "a program of another trial is running: wait" >&2
  exit 1
fi
if pgrep -f '[j]udge\.py' >/dev/null; then
  echo "another run of the judging program is running: wait" >&2
  exit 1
fi
load=$(cut -d' ' -f1 /proc/loadavg)
if ! awk -v l="$load" 'BEGIN { exit !(l < 0.50) }'; then
  echo "load average $load: wait for a quiet machine" >&2
  exit 1
fi

if test ! -d "$tree"; then
  mkdir -p "$folder/logs" "$tree"
  git -C "$repo" archive "$commit" | tar -x -C "$tree"
  printf '%s\n' "$commit" > "$folder/commit.txt"
fi
test "$(cat "$folder/commit.txt")" = "$commit"

cd "$judge"
hash=$(python3 -c '
import hashlib, pathlib
here = pathlib.Path(".")
h = hashlib.sha256()
for path in sorted(list(here.glob("*.py")) + list((here / "control").glob("*.patch"))):
    h.update(path.name.encode() + path.read_bytes())
print(h.hexdigest()[:16])
')
# Nothing in FOLDER/tree was edited since it was unpacked. The one
# thing added is the program's own folder of output.
rm -rf "$folder/fresh"
mkdir "$folder/fresh"
git -C "$repo" archive "$commit" | tar -x -C "$folder/fresh"
changed=$(diff -rq -x __pycache__ "$folder/fresh" "$tree" | grep -vxF "Only in $judge: out" || true)
if test -n "$changed"; then
  echo "the tree in $tree is not the commit's:" >&2
  printf '%s\n' "$changed" | head -n 5 >&2
  exit 1
fi
rm -rf "$folder/fresh"
if ! diff -rq -x __pycache__ "$tree/trials/quiet" "$kit/repo/trials/quiet" >/dev/null; then
  echo "$kit/repo/trials/quiet is not the commit's" >&2
  exit 1
fi
log=$folder/logs/$copy$kind-$(date -u +%Y%m%dT%H%M%SZ).log
{
  echo "commit $commit"
  echo "program hash $hash"
  echo "load average before: $(cat /proc/loadavg)"
} > "$log"
echo "program hash $hash, log $log"

status=0
# $kind is one flag or nothing.
# shellcheck disable=SC2086
"$py" judge.py "$copy" $kind >> "$log" 2>&1 || status=$?
echo "load average after: $(cat /proc/loadavg)" >> "$log"
echo "judge.py exited $status" >> "$log"
tail -n 3 "$log"
exit "$status"
