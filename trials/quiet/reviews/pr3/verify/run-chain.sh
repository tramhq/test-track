#!/bin/bash
# Verifier's browser runs, one at a time, each after pgrep -fc "trials\." prints 0.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
V=/home/user/review/pr3-verify
export TMPDIR=$V/tmp PYTHONPATH=$V/work
py=/home/user/test-track/.local/browser/bin/python
O=/home/user/work/pr3-fix/trials/quiet/reviews/pr3/verify
PC=$V/work/trials/quiet/reviews/pr3/pagecount.py
RS=$V/work/trials/quiet/reviews/pr3/after/resubmit.py
EDGE=$O/edge.py
LOG=$O/chain.log
cd $V/work || exit 2
clear_to_start() {
  tries=0
  until [ "$(pgrep -fc 'trials\.')" = 0 ]; do
    tries=$((tries + 1)); [ $tries -gt 120 ] && { echo "### gave up $(date +%T)" >> $LOG; return 1; }
    sleep 5
  done
}
step() {
  name=$1; shift
  clear_to_start || return 1
  echo "### $name $(date +%T) pgrep $(pgrep -fc 'trials\.') load $(cut -d' ' -f1-3 /proc/loadavg): $*" >> $LOG
  "$@" > "$O/$name.txt" 2> "$O/$name.stderr.txt"
  echo "### $name exit $? $(date +%T)" >> $LOG
}
step c1-blocked-with $py $PC blocked --app $V/work/board --rounds 5
step c1-blocked-undone $py $PC blocked --app $V/u1/board --rounds 5
step c2-refuse40-with $py $PC f9 --app $V/work/board --after 0 --watch 40
step c2-refuse40-undone $py $PC f9 --app $V/u2/board --after 0 --watch 40
step c2-drop03-with $py $PC f9 --app $V/work/board --after 0.3
step c2-drop03-undone $py $PC f9 --app $V/u2/board --after 0.3
step c4-resubmit-with $py $RS --app $V/work/board
step c4-resubmit-undone $py $RS --app $V/u4/board
step f6-with $py $PC f6 --app $V/work/board --rounds 6
step refuse40-base $py $PC f9 --app $V/base/board --after 0 --watch 40
for c in dropped network twice inflight; do
  step edge-$c-with $py $EDGE $c --app $V/work/board
  step edge-$c-base $py $EDGE $c --app $V/base/board
done
echo "### done $(date +%T)" >> $LOG
