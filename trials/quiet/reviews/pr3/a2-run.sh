#!/bin/bash
# A2: can crossed_test.go still fail? Three changes that should fail it, and the unchanged test.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/review/pr3-scratch
export TMPDIR=$S/tmp
A=$S/a2
W=$S/work
run() { # name, dir
  echo "=== $1"
  (cd "$2/board" && go test -count=1 -v ../trials/quiet/crossed_test.go 2>&1 | grep -v "^=== RUN" | cut -c1-600)
  echo "exit status of go test for $1: ${PIPESTATUS[0]}"
}
copy() { # name, rev
  rm -rf "$A/$1"; mkdir -p "$A/$1/trials/quiet"
  git -C "$W" archive "$2" board | tar -x -C "$A/$1"
  cp "$W/trials/quiet/crossed_test.go" "$A/$1/trials/quiet/"
}

copy head HEAD
run "unchanged, branch head, run 1" "$A/head"
run "unchanged, branch head, run 2" "$A/head"

# 1. Tram's connections open the earlier way: the app on the old pin, the test as it is on the branch.
copy oldpin 2c4ef8b^
grep -n "tramhq/tram " "$A/oldpin/board/go.mod"
run "the branch's test against Tram 48de5321250d" "$A/oldpin"

# 2. The control stops seeing the fault: its connections take the write lock as a transaction begins.
copy control HEAD
python3 - "$A/control/trials/quiet/crossed_test.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = 'file+"?_pragma=foreign_keys(1)&_pragma=busy_timeout(5000)")'
assert s.count(old) == 1
open(p, "w").write(s.replace(old, 'file+"?_pragma=foreign_keys(1)&_pragma=busy_timeout(5000)&_txlock=immediate")'))
EOF
run "the control opened with _txlock=immediate" "$A/control"

# 3. The test stops arranging the crossing: neither side waits for the other.
copy nowait HEAD
python3 - "$A/nowait/trials/quiet/crossed_test.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = "const patience = 250 * time.Millisecond"
assert s.count(old) == 1
open(p, "w").write(s.replace(old, "const patience = 0 * time.Millisecond"))
EOF
run "no waiting for the other side (patience 0)" "$A/nowait"
