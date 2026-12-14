#!/bin/bash
# B4: undo each fix in a scratch copy and run the test that claims to prove it.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/review/pr3-scratch
export TMPDIR=$S/tmp
M=$S/mut
t() { # copy, test regexp, repeats
  for n in $(seq 1 "${3:-1}"); do
    out=$(cd "$M/$1/board" && go test -count=1 -run "$2" ./app/controllers 2>&1)
    status=$?
    echo "--- copy $1, -run '$2', run $n: exit $status"
    echo "$out" | grep -E "^(--- FAIL|--- PASS|FAIL|ok|panic)|_test.go:[0-9]+:|rounds [0-9]+, lost" | cut -c1-330 | head -${4:-14}
  done
}
case "$1" in
real)
  t own 'TestTabsConvergeAcrossProcessesWhileTheReaderChanges|TestPinRelayKeepsSignalsWhileStreamsJoinAndLeave' 3
  t own 'TestPinStreamsThatCloseOrLeaveEarlyLogNothing|TestPinChecksCutShortLogNothing' 3
  t own 'TestTabsOnTheSavingProcessHearWhenTheSignalSaveFails|TestPinRelayStartsOverWhenTheNumberingGoesBack|TestStatementsPerWrite|TestQuietPinStreamsCostOneSmallReadEachPeriod' 1
  ;;
f2)
  for copy in f2a f2b f2c; do
    t $copy 'TestTabsConvergeAcrossProcessesWhileTheReaderChanges' 2
    t $copy 'TestPinRelayKeepsSignalsWhileStreamsJoinAndLeave' 2
    t $copy 'TestPin|TestQuiet' 1 30
  done
  ;;
f3)
  for copy in f3all f3a f3b f3c; do
    t $copy 'TestPinStreamsThatCloseOrLeaveEarlyLogNothing' 3 6
    t $copy 'TestPinChecksCutShortLogNothing' 3 6
  done
  ;;
f45)
  t f4 'TestTabsOnTheSavingProcessHearWhenTheSignalSaveFails' 1
  t f5 'TestPinRelayStartsOverWhenTheNumberingGoesBack' 1
  t f5 'TestQuietPinStreamsCostOneSmallReadEachPeriod' 1
  ;;
esac
