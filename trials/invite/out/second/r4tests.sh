#!/bin/bash
# usage: bash r4tests.sh <tree> <label> <Test>...
# Builds the controllers test binary of <tree> once and runs each named test twenty times, one process a time.
# Output of every run goes to /home/user/judge/scratch/b/r4/runs/<label>/<Test>-NN.txt; a summary is printed.
set -u
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome TMPDIR=/home/user/judge/scratch/b/tmp
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
mkdir -p "$TMPDIR"
tree=$1; label=$2; shift 2
out=/home/user/judge/scratch/b/r4/runs/$label
rm -rf "$out"; mkdir -p "$out"
bin=$out/controllers.test
( cd "$tree" && go test -c -o "$bin" ./app/controllers/ ) > "$out/build.txt" 2>&1 || { echo "$label: build failed"; cat "$out/build.txt"; exit 2; }
echo "== $label: $tree"
for name in "$@"; do
  failed=0; first=""
  for n in $(seq -w 1 20); do
    ( cd "$tree/app/controllers" && "$bin" -test.run "^$name\$" -test.count=1 -test.v ) > "$out/$name-$n.txt" 2>&1
    status=$?
    echo "exit $status" >> "$out/$name-$n.txt"
    grep -q "^--- PASS: $name " "$out/$name-$n.txt" && [ $status -eq 0 ] && continue
    failed=$((failed + 1)); [ -z "$first" ] && first="$out/$name-$n.txt"
  done
  echo "$name: failed $failed of 20"
  if [ -n "$first" ]; then echo "  first failure ($(basename "$first")):"; grep -E '^\s+\S+\.go:[0-9]+:|^panic|^\s{8}' "$first" | head -12 | sed 's/^/  /'; fi
done
