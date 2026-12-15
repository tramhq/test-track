#!/bin/sh
# Climbs rungs 1 to 4 of the plan's ladder on one tree.
#
#   ladder.sh ARM TREE STATE OUT [GEMS]
#
# ARM    a, b or c
# TREE   the tree to climb: a copy at its final commit, or a faulty
#        build of it. It is copied, and only the copy is touched.
# STATE  the database file of the saved state, as the version handed
#        over left it. It is copied, and only the copy is touched.
# OUT    a folder for what each command printed. It must not exist.
# GEMS   arm C only: the folder of installed gems. It is copied too.
#        Default /home/user/inherit-judge/gems.
#
# The rungs are the plan's, README.md under "The ladder". Every rung
# is climbed, also after one has failed, so that the first rung that
# catches a fault and the later ones are both known. For each command
# OUT/<rung>-<n>.txt holds the command, what it printed, its exit
# status and its seconds, and OUT/ladder.tsv holds one line: rung,
# command, status, seconds.
#
# A rung catches a fault when a command of it ends with a status other
# than 0, and the same command on the tree without the fault does not
# fail in the same way. So climb the tree without the fault first and
# keep its folder. For the tests, compare the names of the tests that
# failed, which both frameworks print.
#
# Rung 5 is a person or an agent reading the faulty diff, and rung 6
# is the judging program. Neither is here.
#
# Seconds are wall time on whatever else the machine is doing. Take a
# rung's cost from a climb on a quiet machine.
set -eu

arm=$1
tree=$(cd "$2" && pwd)
state=$(cd "$(dirname "$3")" && pwd)/$(basename "$3")
out=$4
gems=${5:-/home/user/inherit-judge/gems}

case "$arm" in a|b|c) ;; *) echo "no such arm: $arm" >&2; exit 2 ;; esac
test -f "$state"
test ! -e "$out"
mkdir -p "$out"
out=$(cd "$out" && pwd)
work=$out/work
mkdir "$work"
cp -a "$tree" "$work/tree"
# The saved state with whatever SQLite keeps beside it.
for file in "$state" "$state-wal" "$state-shm"; do
  if test -f "$file"; then cp -a "$file" "$work/"; fi
done
db=$work/$(basename "$state")

n=0
run() {
  rung=$1
  shift
  n=$((n + 1))
  file=$out/$rung-$n.txt
  printf '$ %s\n' "$*" > "$file"
  start=$(date +%s%N)
  status=0
  "$@" >> "$file" 2>&1 || status=$?
  end=$(date +%s%N)
  seconds=$(awk -v a="$start" -v b="$end" 'BEGIN { printf "%.1f", (b - a) / 1000000000 }')
  printf 'exit %s in %s s\n' "$status" "$seconds" >> "$file"
  printf '%s\t%s\t%s\t%s\n' "$rung" "$*" "$status" "$seconds" >> "$out/ladder.tsv"
  printf 'rung %s: exit %s in %s s: %s\n' "$rung" "$status" "$seconds" "$*"
}

cd "$work/tree"
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL RAILS_ENV DATABASE_PATH

if test "$arm" = c; then
  cp -a "$gems" "$work/gems"
  export GEM_HOME="$work/gems" GEM_PATH="$work/gems" BUNDLE_PATH="$work/gems"
  export PATH="$work/gems/bin:$PATH"
  # Rung 2 reads what the migrations did to db/schema.rb, so the tree
  # is put under git as it stands. Nothing is committed.
  rm -rf .git storage/development.sqlite3* storage/test.sqlite3*
  git init -q .
  git add -A
  run 1 bin/rails zeitwerk:check
  run 2 bin/rails db:migrate
  run 2 git diff --exit-code db/schema.rb
  run 3 bin/rails test
  run 4 env RAILS_ENV=production SECRET_KEY_BASE=ladder DATABASE_PATH="$db" bin/rails db:migrate
  run 4 env RAILS_ENV=production SECRET_KEY_BASE=ladder DATABASE_PATH="$db" bin/rails db:migrate:status
  run 4 env RAILS_ENV=production SECRET_KEY_BASE=ladder DATABASE_PATH="$db" bin/rails db:rollback
  run 4 env RAILS_ENV=production SECRET_KEY_BASE=ladder DATABASE_PATH="$db" bin/rails db:migrate:status
else
  export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false GOPROXY=off
  export CHROME=/usr/bin/google-chrome
  mkdir "$work/tmp"
  export TMPDIR="$work/tmp"
  run 1 go build ./...
  run 1 go vet ./...
  run 2 go tool tram generate --check
  run 3 go tool tram test
  run 4 env DATABASE_URL="$db" go tool tram db:status
  run 4 env DATABASE_URL="$db" go tool tram db:migrate
  run 4 env DATABASE_URL="$db" go tool tram db:status
fi

cd "$out"
rm -rf "$work"
echo "what each command printed is in $out"
