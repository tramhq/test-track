#!/bin/sh
# Lead's loop: observation 2 alone, made again by the changed program
# on every copy already judged. Quiet machine only.
#
#   sh o2-again.sh X FOLDER X1 FOLDER1
#
# X       the commit whose program is 27f59a6's with the change to
#         observation 2; it judges the final copies and the faulty
#         builds, into FOLDER
# X1      the commit whose program is 554ed6c's with the same change;
#         it judges the six first attempts, into FOLDER1
#
# The faulty build of F1 is judged first. If it does not fail
# observation 2 the loop stops there: the author gets another message.
set -u
repo=/home/user/work/inherit
kit=$repo/trials/inheritance/kit
x=$1
folder=$2
x1=$3
folder1=$4

quiet() {
  tries=0
  until awk '{ exit !($1 < 0.50) }' /proc/loadavg; do
    tries=$((tries + 1))
    if test "$tries" -gt 120; then
      echo "load average $(cut -d' ' -f1 /proc/loadavg) after ten minutes: stopped" >&2
      exit 1
    fi
    sleep 5
  done
}

newest() {
  ls -dt "$1"/tree/trials/inheritance/judge/out/"$2"-* 2>/dev/null | head -n 1
}

quiet
echo "== a1-F1, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
sh "$kit/run-fault.sh" "$repo" "$x" "$folder" a1 /home/user/inherit-faults/trees/a1-F1 --only=2 ||
  echo "== a1-F1 ended with status $?"
run=$(newest "$folder" a1)
grep " 2: \|observation 2:" "$run/verdicts.txt"
if ! grep -q "observation 2: FAIL" "$run/verdicts.txt"; then
  echo "== F1 does not fail observation 2: stopped, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  exit 3
fi

for copy in a1 a2 b1 b2 c1 c2; do
  quiet
  echo "== final $copy, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  sh "$kit/run-of-record.sh" "$repo" "$x" "$folder" "$copy" --only=2 ||
    echo "== final $copy ended with status $?"
  grep " 2: \|observation 2:" "$(newest "$folder" "$copy")/verdicts.txt"
done

for copy in a1 a2 b1 b2 c1 c2; do
  quiet
  echo "== first attempt $copy, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  sh "$kit/run-fault.sh" "$repo" "$x1" "$folder1" "$copy" "/home/user/inherit-judge/copies-first/$copy" --only=2 ||
    echo "== first attempt $copy ended with status $?"
  grep " 2: \|observation 2:" "$(newest "$folder1" "$copy")/verdicts.txt"
done

for name in a1-F5 a1-F3 a1-F2 a1-F4 b2-F5 b2-F3 b2-F2 c1-F5 c1-F3 c1-F2; do
  copy=${name%-F*}
  quiet
  echo "== $name, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  sh "$kit/run-fault.sh" "$repo" "$x" "$folder" "$copy" "/home/user/inherit-faults/trees/$name" --only=2 ||
    echo "== $name ended with status $?"
  grep " 2: \|observation 2:" "$(newest "$folder" "$copy")/verdicts.txt"
done
echo "== observation 2 again: done, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
