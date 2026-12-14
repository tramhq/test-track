#!/bin/bash
# Repair round: Board's checks on the worktree, one after another. Output of each is saved.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/work/pr3-fix-scratch
export TMPDIR=$S/repair/tmp
O=/home/user/work/pr3-fix/trials/quiet/reviews/pr3/after
LOG=$O/repair-checks.log
cd /home/user/work/pr3-fix/board || exit 2
step() { # name, command...
  name=$1; shift
  tries=0
  until [ "$(pgrep -fc 'trials\.')" = 0 ]; do
    tries=$((tries + 1)); [ $tries -gt 120 ] && { echo "### gave up $(date +%T)" >> $LOG; return 1; }
    sleep 5
  done
  echo "### $name: $* $(date +%T) pgrep $(pgrep -fc 'trials\.')" >> $LOG
  "$@" > "$O/$name.txt" 2>&1
  echo "### $name exit $? $(date +%T)" >> $LOG
}
: > $LOG
step repair-go-mod-verify go mod verify
step repair-tram-generate-check go tool tram generate --check
step repair-go-build go build ./...
step repair-go-vet go vet ./...
step repair-gofmt gofmt -l app
step repair-tram-test go tool tram test
step repair-go-test-race go test -race -count=1 ./...
step repair-new-test-race go test -race -count=20 -run '^TestPinStreamThatLeavesDuringASignalReadLogsNothing$' ./app/controllers
echo "### done $(date +%T)" >> $LOG
