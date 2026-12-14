#!/bin/bash
# F1 and F7 of the table, by running.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/review/pr3-scratch
export TMPDIR=$S/tmp
F=$S/f17
W=$S/work
rm -rf "$F/old" "$F/new" "$F/data"; mkdir -p "$F/old" "$F/new" "$F/data"
git -C "$W" archive 3d5b09c board | tar -x -C "$F/old"
git -C "$W" archive HEAD board | tar -x -C "$F/new"

echo "=== F1: the branch's statement test in a copy of Board 3d5b09c (before the signals), sqlcount from c32db1f"
mkdir -p "$F/old/board/internal/sqlcount"
git -C "$W" show c32db1f:board/internal/sqlcount/sqlcount.go > "$F/old/board/internal/sqlcount/sqlcount.go"
cp "$W/board/app/controllers/statements_per_write_test.go" "$F/old/board/app/controllers/"
(cd "$F/old/board" && go test -count=1 -v -run TestStatementsPerWrite ./app/controllers 2>&1 | grep -E "^COUNT|ran [0-9]+ statements|^(--- |FAIL|ok)" | cut -c1-200)
rm "$F/old/board/app/controllers/statements_per_write_test.go"; rm -r "$F/old/board/internal/sqlcount"

echo "=== F1: the same test on the branch head"
(cd "$F/new/board" && go test -count=1 -v -run TestStatementsPerWrite ./app/controllers 2>&1 | grep -E "^COUNT|^      [0-9]+x|ran [0-9]+ statements|^(--- |FAIL|ok)" | cut -c1-200)

echo "=== F7: the build from before the signals on a database migrated by the branch head"
(cd "$F/old/board" && go build -o "$F/board-old" .) && (cd "$F/new/board" && go build -o "$F/board-new" .)
cd "$F/data"
env -i "$F/board-new" migrate; echo "new build migrate: exit $?"
env -i "$F/board-new" migrate; echo "new build migrate again: exit $?"
env -i "$F/board-old" migrate; echo "old build migrate: exit $?"
env -i ADDR=127.0.0.1:38471 "$F/board-old" > "$F/old-server.out" 2> "$F/old-server.err" &
pid=$!
sleep 1.5
curl -s -o /dev/null -w "old build GET /sessions: HTTP %{http_code}\n" http://127.0.0.1:38471/sessions
curl -s -o /dev/null -w "old build GET /pins signed out: HTTP %{http_code}\n" http://127.0.0.1:38471/pins
kill -TERM $pid; wait $pid; echo "old server exit $?"; cat "$F/old-server.out" "$F/old-server.err"
(cd "$F/new/board" && cp "$F/data/tram.sqlite3" . && go tool tram db:status; rm -f tram.sqlite3)
