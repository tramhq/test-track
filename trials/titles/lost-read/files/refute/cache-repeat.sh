#!/bin/bash
source /home/user/titles-fix/refute/env.sh
out=/home/user/titles-fix/refute/out/cache-repeat; mkdir -p $out
for i in 1 2 3 4 5; do for c in both revoked frozen; do for v in test-track changed; do
  cd /home/user/titles-fix/refute/$v
  BOARD_APP=/home/user/titles-fix/refute/faults/cache $PY -m trials.titles.replay --case $c > $out/$i-$c-$v.txt 2>&1
  rc=$?
  echo "$i $c $v rc=$rc :: $(grep -E '^(AssertionError|RuntimeError)|Actual value|open lists' $out/$i-$c-$v.txt | tr '\n' '|' | cut -c1-160)" >> $out/summary.txt
done; done; done
echo done >> $out/summary.txt
