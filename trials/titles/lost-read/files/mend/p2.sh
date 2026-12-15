#!/bin/bash
. /home/user/titles-fix/mend/env.sh
cd /home/user/titles-fix/mend
(uptime; date -u) > runs/p2-start.txt
(cd orig && taskset -c 0,1 $PY ../runner.py --rounds 300 --out ../runs/p2-orig > ../runs/p2-orig.log 2>&1) &
a=$!
(cd test-track && taskset -c 2,3 $PY ../runner.py --rounds 300 --out ../runs/p2-changed > ../runs/p2-changed.log 2>&1) &
b=$!
echo "$a $b" > runs/p2-pids.txt
( while kill -0 $a 2>/dev/null || kill -0 $b 2>/dev/null; do echo "$(date -u +%H:%M:%S) $(cut -d' ' -f1 /proc/loadavg)" >> runs/p2-load.txt; sleep 30; done ) &
wait $a; echo "orig exit $?" >> runs/p2-exit.txt
wait $b; echo "changed exit $?" >> runs/p2-exit.txt
(uptime; date -u) > runs/p2-end.txt
