#!/bin/bash
# Repair round, Go test runs for decision C3. One at a time, none beside a browser run.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/work/pr3-fix-scratch/repair
export TMPDIR=$S/tmp
W=/home/user/work/pr3-fix/board
A=/home/user/work/pr3-fix/trials/quiet/reviews/pr3/after
LOG=$A/repair-gotests.log
OLD=TestPinStreamsThatCloseOrLeaveEarlyLogNothing
OLD2=TestPinChecksCutShortLogNothing
NEW=TestPinStreamThatLeavesDuringASignalReadLogsNothing
clear_to_start() {
  tries=0
  until [ "$(pgrep -fc 'trials\.')" = 0 ]; do
    tries=$((tries + 1)); [ $tries -gt 120 ] && { echo "### gave up $(date +%T)" >> $LOG; return 1; }
    sleep 5
  done
}
# run NAME TREE TEST [env...]: go test -v -count=20 of one test in one tree
run() {
  name=$1; tree=$2; test=$3; shift 3
  clear_to_start || return 1
  echo "### $name $(date +%T) pgrep $(pgrep -fc 'trials\.') load $(cut -d' ' -f1-3 /proc/loadavg): cd $tree && $* go test -v -count=20 -run '^$test\$' ./app/controllers" >> $LOG
  ( cd $tree && env "$@" go test -v -count=20 -run "^$test\$" ./app/controllers ) > $A/$name.txt 2>&1
  code=$?
  echo "### $name exit $code pass $(grep -c -- '--- PASS' $A/$name.txt) fail $(grep -c -- '--- FAIL' $A/$name.txt) $(date +%T)" >> $LOG
}
# busy NAME TREE TEST: the same 20 runs from a compiled test binary beside 4 busy loops
busy() {
  name=$1; tree=$2; test=$3
  clear_to_start || return 1
  bin=$S/tmp/$name.test
  ( cd $tree && go test -c -o $bin ./app/controllers ) || { echo "### $name could not compile" >> $LOG; return 1; }
  pids=""
  for i in 1 2 3 4; do ( while :; do :; done ) & pids="$pids $!"; done
  echo "### $name $(date +%T) pgrep $(pgrep -fc 'trials\.') busy loops$pids: cd $tree/app/controllers && $bin -test.v -test.count=20 -test.run '^$test\$'" >> $LOG
  ( cd $tree/app/controllers && $bin -test.v -test.count=20 -test.run "^$test\$" ) > $A/$name.txt 2>&1
  code=$?
  kill $pids
  wait $pids 2>/dev/null
  rm -f $bin
  echo "### $name exit $code pass $(grep -c -- '--- PASS' $A/$name.txt) fail $(grep -c -- '--- FAIL' $A/$name.txt) $(date +%T)" >> $LOG
}
: > $LOG
# The copy with the whole guard removed (the verifier's c3x, made again here).
run repair-c3x-verifier-command $S/c3x/board $OLD
run repair-c3x-second-old-test $S/c3x/board $OLD2
run repair-c3x-new-test $S/c3x/board $NEW
run repair-c3x-new-test-gomaxprocs1 $S/c3x/board $NEW GOMAXPROCS=1
busy repair-c3x-new-test-busy4 $S/c3x/board $NEW
clear_to_start && {
  echo "### repair-c3x-package $(date +%T): cd $S/c3x/board && go test -count=1 ./app/controllers" >> $LOG
  ( cd $S/c3x/board && go test -count=1 ./app/controllers ) > $A/repair-c3x-package.txt 2>&1
  echo "### repair-c3x-package exit $? $(date +%T)" >> $LOG
}
# The worktree, guard in place.
run repair-work-new-test $W $NEW
run repair-work-new-test-gomaxprocs1 $W $NEW GOMAXPROCS=1
busy repair-work-new-test-busy4 $W $NEW
run repair-work-first-old-test $W $OLD
run repair-work-second-old-test $W $OLD2
# The copy with the removed clause put back.
run repair-u3-new-test $S/u3/board $NEW
echo "### done $(date +%T)" >> $LOG
