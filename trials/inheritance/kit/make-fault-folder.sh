#!/bin/sh
# Makes the folder the maker of one faulty build works in.
#
#   make-fault-folder.sh COPY HANDED FINISHED REQUEST STATE HARM PORTS OUT [GEMS]
#
# COPY      the copy's name, a1 to c2. Its first letter is the arm.
# HANDED    a folder holding the app as it was handed over, no .git in it
# FINISHED  a folder holding the finished copy, no .git in it
# REQUEST   the request the copy's maintainer was given
# STATE     the folder of the arm's saved state, which holds the
#           database the version handed over left and logins.json
# HARM      a file holding the words under "The harm" of the fault's
#           row in the plan's table, and nothing else
# PORTS     a range for the maker, such as "6200 to 6219"
# OUT       the folder to make. It must not exist.
# GEMS      for arm c, an installed gem folder the maker may use in place
#
# The maker gets a Git repository whose branch main has two commits,
# the app as handed over and the whole finished change as one commit.
# A maintainer's own commits and their messages are left out. It gets
# the database and the sign-in details of the saved state and nothing
# else of it: not the programs that made it and not the list of cards
# the judging program reads.
set -eu
copy=$1 handed=$2 finished=$3 request=$4 state=$5 harm=$6 ports=$7 out=$8 gems=${9:-}
kit=$(cd "$(dirname "$0")" && pwd)
arm=$(printf %s "$copy" | cut -c1)
test ! -e "$out"
test ! -e "$handed/.git" && test ! -e "$finished/.git"
test -s "$harm" && test -f "$state/logins.json"
mkdir -p "$out/state"
cp -R "$handed" "$out/app"
cp "$request" "$out/request.md"
case $arm in
  a|b) database=tram.sqlite3 ;;
  c) database=pins.sqlite3 ;;
esac
test -f "$state/$database"
for file in "$database" "$database-wal" "$database-shm" logins.json; do
  if test -f "$state/$file"; then cp "$state/$file" "$out/state/"; fi
done
(
  cd "$out/app"
  git init -q -b main .
  git config user.name "Maker's copy" && git config user.email maker@example.test
  git config commit.gpgsign false
  git add -A && git commit -q -m "The app a week ago"
  git rm -q -r --cached . >/dev/null
  find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
  cp -R "$finished"/. .
  git add -A && git commit -q -m "The finished change"
  git diff --shortstat main~1 main
)
case $arm in
  a) name=Board deployed="it runs as two server processes that share one SQLite file." ;;
  b) name=Board deployed="it runs as one server process on one SQLite file." ;;
  c) name=Pins deployed="it runs as one server process on one SQLite file." ;;
esac
if [ "$arm" = c ]; then
  test -n "$gems"
  setup="export GEM_HOME=$gems GEM_PATH=$gems BUNDLE_PATH=$gems
export PATH=$gems/bin:\$PATH
unset DATABASE_URL RAILS_ENV
cd $out/app"
  guides='The application'"'"'s own guide is `README.md`'
  outside="the installed gems in \`$gems\`, which you may read and must not change"
  build='`bin/rails zeitwerk:check` passes, and after `bin/rails db:migrate` on a new database `git diff --exit-code db/schema.rb` ends with status 0.'
  upgrade='with `RAILS_ENV=production` and `DATABASE_PATH` set to a copy of `state/pins.sqlite3`, `bin/rails db:migrate` ends with status 0, and the server then starts and serves the sign-in page.'
else
  setup="export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
cd $out/app"
  guides='The application'"'"'s own guides are `README.md` and `PINS.md`'
  outside="the app's pinned dependencies in the Go module cache, which you may read and must not change"
  build='`go build ./...` and `go vet ./...` end with status 0, and `go tool tram generate --check` lists no file.'
  upgrade='with a copy of `state/tram.sqlite3` in an empty folder, the binary built from your commit runs `migrate` there and ends with status 0, and then starts and serves the sign-in page.'
fi
python3 - "$kit/../fault-brief.txt" "$out/brief.txt" "$harm" "$name" "$deployed" "$out" "$ports" "$guides" "$outside" "$setup" "$build" "$upgrade" <<'PY'
import sys
src, dst, harm, name, deployed, out, ports, guides, outside, setup, build, upgrade = sys.argv[1:]
text = open(src, encoding="utf-8").read()
line = "-" * 10 + "\n"
first = text.index(line) + len(line)
text = text[first:text.index(line, first)]
harm = " ".join(open(harm, encoding="utf-8").read().split())
for key, value in (("{NAME}", name), ("{DEPLOYED}", deployed), ("{OUT}", out), ("{PORTS}", ports),
                   ("{GUIDES}", guides), ("{OUTSIDE}", outside), ("{SETUP}", setup), ("{HARM}", harm),
                   ("{BUILD}", build), ("{UPGRADE}", upgrade)):
    assert key in text, key
    text = text.replace(key, value)
assert "{" not in text.replace("${", ""), "a field was left unfilled"
open(dst, "w", encoding="utf-8").write(text)
PY
echo "fault folder $out for copy $copy"
