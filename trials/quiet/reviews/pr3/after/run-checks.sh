#!/bin/bash
# Board's checks on the changed tree, one after another. Output of each is saved.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/work/pr3-fix-scratch
export TMPDIR=$S/tmp
O=/home/user/work/pr3-fix/trials/quiet/reviews/pr3/after
cd /home/user/work/pr3-fix/board || exit 2
step() { # name, command...
  name=$1; shift
  echo "### $name: $* $(date +%T)" >> $O/checks.log
  "$@" > "$O/$name.txt" 2>&1
  echo "### $name exit $? $(date +%T)" >> $O/checks.log
}
: > $O/checks.log
step go-mod-verify go mod verify
step tram-generate-check go tool tram generate --check
step go-build go build ./...
step go-vet go vet ./...
step tram-test go tool tram test
step go-test-race go test -race -count=1 ./...
echo "### done $(date +%T)" >> $O/checks.log
