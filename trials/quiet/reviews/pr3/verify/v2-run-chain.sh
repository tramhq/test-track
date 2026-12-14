#!/bin/bash
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S="$1"  # the scratch folder holding the copies work2, c3x, u3, base
export TMPDIR=$S/tmp PYTHONPATH=$S/work2 PYTHONDONTWRITEBYTECODE=1
py=/home/user/test-track/.local/browser/bin/python
O=/home/user/work/pr3-fix/trials/quiet/reviews/pr3/verify
R=$S/work2/trials/quiet/reviews/pr3
PC=$R/pagecount.py RS=$R/after/resubmit.py EDGE=$R/verify/edge.py
LOG=$O/v2-chain.log
cd $S/work2 || exit 2
clear_to_start() { tries=0; until [ "$(pgrep -fc 'trials\.')" = 0 ]; do tries=$((tries+1)); [ $tries -gt 120 ] && { echo "### gave up $(date +%T)" >> $LOG; return 1; }; sleep 5; done; }
step() {
  name=$1; shift
  clear_to_start || return 1
  echo "### $name $(date +%T) pgrep $(pgrep -fc 'trials\.') load $(cut -d' ' -f1-3 /proc/loadavg): $*" >> $LOG
  "$@" > "$O/$name.txt" 2> "$O/$name.stderr.txt"
  echo "### $name exit $? $(date +%T)" >> $LOG
}
step v2-c1-blocked $py $PC blocked --app $S/work2/board --rounds 5
step v2-c2-refuse40 $py $PC f9 --app $S/work2/board --after 0 --watch 40
step v2-c2-drop03 $py $PC f9 --app $S/work2/board --after 0.3
step v2-c4-resubmit $py $RS --app $S/work2/board
step v2-f6 $py $PC f6 --app $S/work2/board --rounds 6
step v2-refuse40-base $py $PC f9 --app $S/base/board --after 0 --watch 40
for c in dropped network twice inflight; do
  step v2-edge-$c-with $py $EDGE $c --app $S/work2/board
  step v2-edge-$c-base $py $EDGE $c --app $S/base/board
done
echo "### done $(date +%T)" >> $LOG
