#!/bin/sh
# Makes one run of record of the judging program, for the Lead.
#
#   run-of-record.sh REPO COMMIT FOLDER COPY [--control | --mixed]
#
# REPO    a checkout of this repository that holds COMMIT
# COMMIT  the full name of the commit whose judging program was read
#         by people who did not write it
# FOLDER  where the program is unpacked and where its output stays.
#         Made on first use. One folder serves every run of one COMMIT.
# COPY    a1, a2, b1, b2, c1 or c2
#
# A run of record is made by the lines that were read, so the program
# is taken from COMMIT with git archive and never from a working tree.
# The script prints sixteen characters of a hash of the program's own
# files, worked out as the program works them out. The program prints
# the same sixteen in its line "program:". If the two differ the run
# is no run of record.
#
# The program needs the folder make-judge-folder.sh makes, at
# /home/user/inherit-judge: the six copies, the three apps as handed
# over and arm C's gems. It only reads them.
#
# One run at a time, on a quiet machine. The script refuses to start
# while a program of another trial runs, while another run of this
# program runs, or while the one-minute load average is 0.50 or more.
# It does not know whether an agent is at work. The Lead does, and
# starts no run of record while one is.
#
# The program's own output goes to FOLDER/judge/out/COPY-N, which the
# program numbers and never removes. What it prints goes to
# FOLDER/logs. Read every answer of 400 or more and every answer with
# status 0 in a run's folder before writing a verdict down.
set -eu

repo=$(cd "$1" && pwd)
commit=$2
folder=$3
copy=$4
kind=${5:-}
py=/home/user/test-track/.local/browser/bin/python
kit=/home/user/inherit-judge

case "$copy" in a1|a2|b1|b2|c1|c2) ;; *) echo "no such copy: $copy" >&2; exit 2 ;; esac
case "$kind" in ''|--control|--mixed) ;; *) echo "no such kind of run: $kind" >&2; exit 2 ;; esac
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

if test ! -d "$folder/judge"; then
  mkdir -p "$folder/logs"
  git -C "$repo" archive "$commit" trials/inheritance/judge |
    tar -x -C "$folder" --strip-components=2
  printf '%s\n' "$commit" > "$folder/commit.txt"
fi
test "$(cat "$folder/commit.txt")" = "$commit"

cd "$folder/judge"
hash=$(python3 -c '
import hashlib, pathlib
here = pathlib.Path(".")
h = hashlib.sha256()
for path in sorted(list(here.glob("*.py")) + list((here / "control").glob("*.patch"))):
    h.update(path.name.encode() + path.read_bytes())
print(h.hexdigest()[:16])
')
# Nothing in FOLDER was edited since it was unpacked.
rm -rf "$folder/fresh"
mkdir "$folder/fresh"
git -C "$repo" archive "$commit" trials/inheritance/judge |
  tar -x -C "$folder/fresh" --strip-components=2
if ! diff -r -x out -x __pycache__ "$folder/fresh/judge" . >/dev/null; then
  echo "the program in $folder/judge is not the commit's" >&2
  exit 1
fi
rm -rf "$folder/fresh"
log=$folder/logs/$copy$kind-$(date -u +%Y%m%dT%H%M%SZ).log
{
  echo "commit $commit"
  echo "program hash $hash"
  echo "load average before: $(cat /proc/loadavg)"
} > "$log"
echo "program hash $hash, log $log"

status=0
"$py" judge.py "$copy" $kind >> "$log" 2>&1 || status=$?
echo "load average after: $(cat /proc/loadavg)" >> "$log"
echo "judge.py exited $status" >> "$log"
tail -n 3 "$log"
exit "$status"
