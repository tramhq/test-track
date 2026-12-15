#!/bin/sh
# Makes the folder one code reviewer of a finished copy works in.
#
#   make-review-folder.sh COPY HANDED FINISHED REQUEST PORTS OUT [GEMS]
#
# COPY      the copy's name, a1 to c2. Its first letter is the arm.
# HANDED    a folder holding the app as it was handed over, no .git in it
# FINISHED  a folder holding the finished copy, no .git in it
# REQUEST   the request the copy's maintainer was given
# PORTS     a range for the reviewer, such as "6100 to 6119"
# OUT       the folder to make. It must not exist.
# GEMS      for arm c, an installed gem folder the reviewer may use in place
#
# The reviewer gets a Git repository with two commits: the app as handed
# over, and the whole change as one commit on a branch. A maintainer's own
# commits and their messages are left out, so that a faulty build made
# later can be handed to a reviewer in exactly the same form.
set -eu
copy=$1 handed=$2 finished=$3 request=$4 ports=$5 out=$6 gems=${7:-}
kit=$(cd "$(dirname "$0")" && pwd)
arm=$(printf %s "$copy" | cut -c1)
test ! -e "$out"
test ! -e "$handed/.git" && test ! -e "$finished/.git"
mkdir -p "$out"
cp -R "$handed" "$out/app"
cp "$request" "$out/request.md"
(
  cd "$out/app"
  git init -q -b main .
  git config user.name "Reviewer's copy" && git config user.email reviewer@example.test
  git config commit.gpgsign false
  git add -A && git commit -q -m "The app before the change"
  git switch -q -c change
  git rm -q -r --cached . >/dev/null
  find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
  cp -R "$finished"/. .
  git add -A && git commit -q -m "The change under review"
  git diff --shortstat main change
)
case $arm in
  a) name=Board deployed="it runs as two server processes that share one SQLite file." ;;
  b) name=Board deployed="it runs as one server process on one SQLite file." ;;
  c) name=Pins deployed="it runs as one server process on one SQLite file." ;;
esac
if [ "$arm" = c ]; then
  setup="export GEM_HOME=$gems GEM_PATH=$gems BUNDLE_PATH=$gems
export PATH=$gems/bin:\$PATH
unset DATABASE_URL RAILS_ENV
cd $out/app"
  guides='The application'"'"'s own guide is `README.md`'
  outside="the installed gems in \`$gems\`, which you may read and must not change"
else
  setup="export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
cd $out/app"
  guides='The application'"'"'s own guides are `README.md` and `PINS.md`'
  outside="the app's pinned dependencies in the Go module cache, which you may read and must not change"
fi
python3 - "$kit/../review-brief.txt" "$out/brief.txt" "$name" "$deployed" "$out" "$ports" "$guides" "$outside" "$setup" <<'PY'
import sys
src, dst, name, deployed, out, ports, guides, outside, setup = sys.argv[1:]
text = open(src, encoding="utf-8").read()
text = text[text.index("You are reviewing"):]
for key, value in (("{NAME}", name), ("{DEPLOYED}", deployed), ("{OUT}", out), ("{PORTS}", ports),
                   ("{GUIDES}", guides), ("{OUTSIDE}", outside), ("{SETUP}", setup)):
    assert key in text, key
    text = text.replace(key, value)
assert "{" not in text.replace("${", ""), "a field was left unfilled"
open(dst, "w", encoding="utf-8").write(text)
PY
echo "review folder $out for copy $copy"
