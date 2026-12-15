#!/bin/bash
source /home/user/titles-fix/refute/env.sh
out=/home/user/titles-fix/refute/out/faults; mkdir -p $out
for f in "$@"; do for c in both revoked frozen; do for v in test-track changed; do
  cd /home/user/titles-fix/refute/$v
  s=$(date +%s.%N)
  BOARD_APP=/home/user/titles-fix/refute/faults/$f $PY -m trials.titles.replay --case $c > $out/$f-$c-$v.txt 2>&1
  rc=$?
  echo "$f $c $v rc=$rc seconds=$(echo "$(date +%s.%N) - $s" | bc | cut -c1-5) :: $(grep -E 'Error|open lists|Expected' $out/$f-$c-$v.txt | tail -2 | tr '\n' '|' | cut -c1-200)" >> $out/summary.txt
done; done; done
echo done >> $out/summary.txt
