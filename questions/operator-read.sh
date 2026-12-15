#!/bin/sh
# Makes questions/operator-read.txt. Run inside an anonymous clone of public Tram; $1 is this repository's checkout.
set -eu
REPO=$1
PIN=7ecde694adb97a70bc272eeed1f4463cb93c98f6
HEAD_=8c87a98e4cc13cc191fe51b3ba05f9d548c15d3e
test "$(git rev-parse origin/main)" = "$HEAD_"
show() { printf '$ %s\n' "$1"; }
echo "What the Lead read in public Tram for the operator question. Commands and their output, nothing run from Tram."
echo "Made by the Lead on 14 December 2026 (UTC) in an anonymous clone of https://github.com/tramhq/tram,"
echo "and made again the same day after a review, with wider searches."
echo
echo "pin  = $PIN  (Board's pin; committed $(git log -1 --format=%cI $PIN))"
echo "head = $HEAD_  (public main when fetched; committed $(git log -1 --format=%cI $HEAD_))"
echo "commits from pin to head: $(git rev-list --count $PIN..$HEAD_), of them not merges: $(git rev-list --count --no-merges $PIN..$HEAD_)"
echo
echo "Git prints the revision and a colon before each line a search finds. That prefix is taken off below."
echo "Long lines are cut at 170 characters."
echo
for r in $PIN $HEAD_; do
  show "git grep -n -E '^#+ .*(Count(ing)? SQL|SQL calls)' $r -- '*.md'"
  git grep -n -E '^#+ .*(Count(ing)? SQL|SQL calls)' $r -- '*.md' | sed "s#^$r:##" || true
  echo "(end of output)"; echo
done
show "git log --format='%h %cI %s' --no-merges $PIN..$HEAD_ -- apptest/sql.go"
git log --format='%h %cI %s' --no-merges $PIN..$HEAD_ -- apptest/sql.go
echo
show "git show $HEAD_:apptest/sql.go | sed -n '13,16p;34,44p;53,57p'"
git show $HEAD_:apptest/sql.go | sed -n '13,16p;34,44p;53,57p'
echo
show "git show $HEAD_:internal/generate/adapter.go | sed -n '59,64p'"
git show $HEAD_:internal/generate/adapter.go | sed -n '59,64p'
echo
show "git show $HEAD_:REFERENCE.md | sed -n '1646,1656p' | cut -c1-400"
git show $HEAD_:REFERENCE.md | sed -n '1646,1656p' | cut -c1-400
echo
show "git show $HEAD_:blog/testdata/pressure/service_test.go | sed -n '50,52p'"
git show $HEAD_:blog/testdata/pressure/service_test.go | sed -n '50,52p'
echo
show "git show $HEAD_:blog/testdata/pressure/readers_test.go | grep -n 'func Test\\|liveBlog\\|CountSQLCalls'"
git show $HEAD_:blog/testdata/pressure/readers_test.go | grep -n 'func Test\|liveBlog\|CountSQLCalls'
echo
for r in $PIN $HEAD_; do
  show "git grep -n -E '_pragma|_txlock|SetMaxOpenConns|journal_mode' $r -- '*.go' ':!*_test.go' ':!blog'"
  git grep -n -E '_pragma|_txlock|SetMaxOpenConns|journal_mode' $r -- '*.go' ':!*_test.go' ':!blog' | sed "s#^$r:##"
  echo
done
echo "What a served app built on Tram can write to its output. Two searches at each revision."
echo "The first is over the Go packages of Tram. Left out: tests, the sample blog, the tram command (cmd),"
echo "Tram's checks of itself (internal/check), its development watcher (internal/dev), and the code that"
echo "writes an app's files (internal/generate, internal/project). None of those runs inside a served app."
echo "The second is over the templates that an app's own main files are made from."
echo "The pattern takes any call on log or slog, and any fmt print to standard output or standard error."
echo
P='\b(log|slog)\.[A-Z][A-Za-z]*\(|fmt\.Print(f|ln)?\(|fmt\.Fprint(f|ln)?\(os\.Std'
for r in $PIN $HEAD_; do
  show "git grep -n -E '$P' $r -- '*.go' ':!*_test.go' ':!blog' ':!cmd' ':!internal/check' ':!internal/dev' ':!internal/generate' ':!internal/project'"
  git grep -n -E "$P" $r -- '*.go' ':!*_test.go' ':!blog' ':!cmd' ':!internal/check' ':!internal/dev' ':!internal/generate' ':!internal/project' | sed "s#^$r:##" | cut -c1-170
  echo "(end of output)"; echo
  show "git grep -n -E '$P' $r -- '*.go.tmpl'"
  git grep -n -E "$P" $r -- '*.go.tmpl' | sed "s#^$r:##" | cut -c1-170
  echo "(end of output)"; echo
done
show "git show $HEAD_:app/http.go | sed -n '332,348p'"
git show $HEAD_:app/http.go | sed -n '332,348p'
echo
show "git show $HEAD_:internal/serve/serve.go | sed -n '60,68p'"
git show $HEAD_:internal/serve/serve.go | sed -n '60,68p'
echo
echo "In this repository, at the commit that added this file:"
echo
show "git grep -n -E '$P' -- 'board/*.go' ':!*_test.go'"
git -C "$REPO" grep -n -E "$P" -- 'board/*.go' ':!*_test.go'
echo
show "grep -n 'settings =\\|SetMaxOpenConns' board/internal/sqlcount/sqlcount.go"
grep -n 'settings =\|SetMaxOpenConns' "$REPO/board/internal/sqlcount/sqlcount.go"
echo
show "grep -n 'sqlcount.Open' board/app/controllers/*_test.go"
(cd "$REPO" && grep -n 'sqlcount.Open' board/app/controllers/*_test.go)
echo
show "grep -rln 'os/exec' board --include='*_test.go'"
(cd "$REPO" && grep -rln 'os/exec' board --include='*_test.go') || true
echo "(end of output)"
echo
show "sed -n '1325,1331p' trials/quiet/attempts/a-verify.patch"
sed -n '1325,1331p' "$REPO/trials/quiet/attempts/a-verify.patch"
echo
echo "The line the Lead's statement log changes in Tram, at each revision, and the two programs here that change it."
echo
for r in $PIN $HEAD_; do
  show "git grep -n 'sql.Open' $r -- db/db.go"
  git grep -n 'sql.Open' $r -- db/db.go | sed "s#^$r:##"
  echo
done
show "grep -n '^OPEN = \\|code.count(OPEN)' trials/quiet/measure.py trials/invite/judge.py"
(cd "$REPO" && grep -n '^OPEN = \|code.count(OPEN)' trials/quiet/measure.py trials/invite/judge.py)
echo
show "grep -n '^PIN = \\|endswith(PIN)' trials/invite/judge.py | cut -c1-170"
(cd "$REPO" && grep -n '^PIN = \|endswith(PIN)' trials/invite/judge.py | cut -c1-170)
