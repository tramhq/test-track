#!/bin/bash
# Repair round: the three page counts on the worktree, one at a time,
# each after pgrep -fc "trials\." prints 0.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/work/pr3-fix-scratch
W=/home/user/work/pr3-fix
export TMPDIR=$S/repair/tmp PYTHONPATH=$W
py=/home/user/test-track/.local/browser/bin/python
R=$W/trials/quiet/reviews/pr3
O=$R/after
LOG=$O/repair-chain.log
cd $W || exit 2
clear_to_start() {
  tries=0
  until [ "$(pgrep -fc 'trials\.')" = 0 ]; do
    tries=$((tries + 1)); [ $tries -gt 120 ] && { echo "### gave up $(date +%T)" >> $LOG; return 1; }
    sleep 5
  done
}
step() { # name, command...
  name=$1; shift
  clear_to_start || return 1
  echo "### $name $(date +%T) pgrep printed $(pgrep -fc 'trials\.') load $(cut -d' ' -f1-3 /proc/loadavg): $*" >> $LOG
  "$@" > "$O/$name.txt" 2> "$O/$name.stderr.txt"
  echo "### $name exit $? $(date +%T)" >> $LOG
}
echo "### chain started $(date +%T) at $(git -C $W rev-parse --short HEAD) with uncommitted edits" > $LOG
step repair-f6 $py $R/pagecount.py f6 --app $W/board --rounds 6
step repair-blocked $py $R/pagecount.py blocked --app $W/board --rounds 5
step repair-f9-refuse-40 $py $R/pagecount.py f9 --app $W/board --after 0 --watch 40
echo "### done $(date +%T)" >> $LOG
