#!/bin/sh
# Makes several runs of record one after another, for the Lead.
#
#   runs-of-record.sh REPO COMMIT FOLDER controls|copies|seventh|mixed|finals|finals-less-7|finals-7
#
# REPO, COMMIT and FOLDER are run-of-record.sh's, which makes each run.
#
# controls  a1, b1 and c1 as the author of the judging program changed
#           them, so that an order is forgotten at sign-out. Each must
#           fail observation 1 by naming lists that differ before any
#           copy of its arm is judged. The Lead reads the three lines
#           before it starts the copies.
# copies    the six first attempts, a1 a2 b1 b2 c1 c2.
# seventh   observation 7 alone for a1 and a2. It ended as not run in
#           both when run-of-record.sh unpacked the program outside
#           the repository's layout, and is run again.
# mixed     a1 and a2 with one process on each version, recorded and
#           not judged.
# finals    the six final copies, once export-final.sh has put them
#           where the program reads copies.
# finals-less-7  the same six, with observation 7 left out of a1 and
#           a2. Observation 7 is the quiet run, 24 minutes for a
#           copy, and shares nothing with the others, so it can wait
#           while the runs that the faulty builds are read against
#           are made.
# finals-7  observation 7 alone for the final a1 and a2.
#
# Before each run it waits for the one-minute load average to fall
# under 0.50, for ten minutes at most, and stops if it does not.
# A run that fails an observation ends with a status other than 0.
# That is a result and not an error, so the next run is still made.
set -u

repo=$1
commit=$2
folder=$3
phase=$4
here=$(cd "$(dirname "$0")" && pwd)

case "$phase" in
  controls) set -- "a1 --control" "b1 --control" "c1 --control" ;;
  copies) set -- a1 a2 b1 b2 c1 c2 ;;
  seventh) set -- "a1 --only=7" "a2 --only=7" ;;
  mixed) set -- "a1 --mixed" "a2 --mixed" ;;
  finals) test -d /home/user/inherit-judge/copies-first || { echo "no final copies yet" >&2; exit 2; }
    set -- a1 a2 b1 b2 c1 c2 ;;
  finals-less-7) test -d /home/user/inherit-judge/copies-first || { echo "no final copies yet" >&2; exit 2; }
    less7=--only=1,2,3,4,5,6,8,9,10,11,12,13,statements,upgrade-time,buttons,stale
    set -- "a1 $less7" "a2 $less7" b1 b2 c1 c2 ;;
  finals-7) test -d /home/user/inherit-judge/copies-first || { echo "no final copies yet" >&2; exit 2; }
    set -- "a1 --only=7" "a2 --only=7" ;;
  *) echo "no such phase: $phase" >&2; exit 2 ;;
esac

for run in "$@"; do
  tries=0
  until awk '{ exit !($1 < 0.50) }' /proc/loadavg; do
    tries=$((tries + 1))
    if test "$tries" -gt 120; then
      echo "load average $(cut -d' ' -f1 /proc/loadavg) after ten minutes: stopped before $run" >&2
      exit 1
    fi
    sleep 5
  done
  echo "== $run, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  # $run is a copy and at most one flag, split on purpose.
  # shellcheck disable=SC2086
  sh "$here/run-of-record.sh" "$repo" "$commit" "$folder" $run ||
    echo "== $run ended with status $?"
done
echo "== $phase done, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
