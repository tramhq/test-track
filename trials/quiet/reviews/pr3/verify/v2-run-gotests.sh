#!/bin/bash
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S="$1"  # the scratch folder holding the copies work2, c3x, u3, base
export TMPDIR=$S/tmp
O=/home/user/work/pr3-fix/trials/quiet/reviews/pr3/verify
LOG=$O/v2-gotests.log
NEW='^TestPinStreamThatLeavesDuringASignalReadLogsNothing$'
OLD1='^TestPinStreamsThatCloseOrLeaveEarlyLogNothing$'
OLD2='^TestPinChecksCutShortLogNothing$'
clear_to_start() { tries=0; until [ "$(pgrep -fc 'trials\.')" = 0 ]; do tries=$((tries+1)); [ $tries -gt 120 ] && { echo "### gave up $(date +%T)" >> $LOG; return 1; }; sleep 5; done; }
count() { echo "pass $(grep -c -- '--- PASS' $1) fail $(grep -c -- '--- FAIL' $1) pinslines $(grep -c 'pins: cannot read' $1)"; }
t() { # name dir envprefix... -- args
  name=$1; dir=$2; shift 2
  clear_to_start || return 1
  echo "### $name $(date +%T) pgrep $(pgrep -fc 'trials\.') load $(cut -d' ' -f1-3 /proc/loadavg): (cd $dir/board) $*" >> $LOG
  (cd $dir/board && env "$@") > $O/$name.txt 2>&1
  e=$?; echo "### $name exit $e $(count $O/$name.txt) $(date +%T)" >> $LOG
}
for c in c3x work2 u3; do (cd $S/$c/board && go tool tram generate --check && go build ./...) >> $LOG 2>&1; echo "### prep $c exit $? $(date +%T)" >> $LOG; done
t v2-c3x-old1 $S/c3x go test -v -count=20 -run "$OLD1" ./app/controllers
t v2-c3x-old2 $S/c3x go test -v -count=20 -run "$OLD2" ./app/controllers
t v2-c3x-new $S/c3x go test -v -count=20 -run "$NEW" ./app/controllers
t v2-c3x-new-gomaxprocs1 $S/c3x GOMAXPROCS=1 go test -v -count=20 -run "$NEW" ./app/controllers
t v2-work2-new $S/work2 go test -v -count=20 -run "$NEW" ./app/controllers
t v2-work2-new-gomaxprocs1 $S/work2 GOMAXPROCS=1 go test -v -count=20 -run "$NEW" ./app/controllers
t v2-work2-new-race $S/work2 go test -race -v -count=20 -run "$NEW" ./app/controllers
t v2-work2-old1 $S/work2 go test -v -count=20 -run "$OLD1" ./app/controllers
t v2-work2-old2 $S/work2 go test -v -count=20 -run "$OLD2" ./app/controllers
t v2-u3-new $S/u3 go test -v -count=20 -run "$NEW" ./app/controllers
t v2-c3x-package $S/c3x go test -count=1 ./app/controllers
# busy loops: compiled binaries
for c in c3x work2; do (cd $S/$c/board && go test -c -o $S/tmp/$c.test ./app/controllers) >> $LOG 2>&1; done
for c in c3x work2; do
  clear_to_start || exit 1
  pids=""; for i in 1 2 3 4; do (while :; do :; done) & pids="$pids $!"; done
  echo "### v2-$c-new-busy4 $(date +%T) busy pids$pids load $(cut -d' ' -f1-3 /proc/loadavg)" >> $LOG
  (cd $S/$c/board/app/controllers && $S/tmp/$c.test -test.v -test.count=20 -test.run "$NEW") > $O/v2-$c-new-busy4.txt 2>&1
  e=$?; kill $pids; wait $pids 2>/dev/null
  echo "### v2-$c-new-busy4 exit $e $(count $O/v2-$c-new-busy4.txt) $(date +%T)" >> $LOG
done
echo "### done $(date +%T)" >> $LOG
