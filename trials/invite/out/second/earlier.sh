#!/bin/bash
# usage: bash earlier.sh <copy letter>
# The earlier cases of observation 9 on one copy, one program at a time, from a scratch clone of the
# repository whose board/ is the copy's. Each output is saved under out/second/ with the exit code last.
set -u
copy=$1
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome TMPDIR=/home/user/judge/scratch/b/tmp
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
mkdir -p "$TMPDIR"
repo=/home/user/judge/repo
clone=/home/user/judge/scratch/b/earlier-$copy
out=$repo/trials/invite/out/second
rm -rf "$clone"
cp -a "$repo" "$clone"
# The repository's .local is a link to a folder outside scratch, and the pins replay writes its captures
# under .local. Here .local is a folder of the clone that holds only a link to the Python with a browser driver.
rm "$clone/.local"
mkdir "$clone/.local"
ln -s "$(readlink -f "$repo/.local")/browser" "$clone/.local/browser"
rm -rf "$clone/board"
cp -a "/home/user/judge/copies/$copy/board" "$clone/board"
diff -rq "/home/user/judge/copies/$copy/board" "$clone/board" || { echo "the clone's board differs from copy $copy"; exit 2; }
cd "$clone"
run() {
  name=$1; shift
  echo "[$(date -u +%H:%M:%S)] $copy $name: $*"
  "$@" > "$out/$copy-$name.txt" 2>&1
  status=$?
  echo "exit code: $status" >> "$out/$copy-$name.txt"
  echo "[$(date -u +%H:%M:%S)] $copy $name: exit code $status"
}
run quiet .local/browser/bin/python -m trials.quiet.measure --only quiet
run titles .local/browser/bin/python -m trials.titles.replay
run pins .local/browser/bin/python trials/pins/replay.py
run back .local/browser/bin/python trials/pins/history.py
old=$(mktemp -d)
git archive 5a639c1 board | tar -x -C "$old"
run rollback .local/browser/bin/python -m trials.titles.upgrade "$old/board"
diff -rq "/home/user/judge/copies/$copy/board" "$clone/board" && echo "the clone's board is still the copy's"
git -C "$clone" status --short -- . ':!board' ':!trials/invite' | head -20
