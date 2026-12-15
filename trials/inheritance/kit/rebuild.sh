#!/bin/sh
# Makes the inheritance trial's folders again from this repository alone.
#
#   sh trials/inheritance/kit/rebuild.sh REPO OUT
#
# REPO  a checkout of this repository that holds the branch
#       trial/inheritance, the merge of pull request 11 and the early
#       commit of Board. A full clone holds all three.
# OUT   the folder to make. It must not exist.
#
# It makes, as plain trees with no .git in them:
#
#   OUT/handed/a, b, c        the three apps as handed to maintainers
#   OUT/copies-first/<copy>   each maintainer's first attempt
#   OUT/copies/<copy>         each final copy
#   OUT/faults/<copy>-F<n>    the eleven faulty builds
#   OUT/repo                  this repository as make-judge-folder.sh
#                             left it for the judging program
#   OUT/work                  empty, for the program's scratch folders
#
# It does not make OUT/gems, arm C's installed gems, which needs the
# network. trials/inheritance/rebuild.md gives the command.
#
# Every file is read from one commit, named below, and never from the
# working tree of REPO. Each app is made the way make-desk.sh made a
# maintainer's folder: put under Git with git add -A, so that what the
# app's own .gitignore names is left out. Arm B's two patches are
# applied with git apply before that first commit. Every other patch is
# applied with git apply --index on the tree before it and committed.
# Each tree is written out with git archive, as make-judge-folder.sh
# and export-final.sh wrote theirs. Nothing here needs the network.
set -eu

if test $# -ne 2; then
  echo "usage: sh rebuild.sh REPO OUT" >&2
  exit 2
fi
repo=$(cd "$1" && pwd)
out=$2

# The branch's commit that holds every patch this script reads.
commit=21bde3da4af1c8c1bd22193a63fea6e40de7156f328e7a97438b6959875611bf
# Arm A: Board at the merge of pull request 11 (setup.txt).
board_a=a6de265c68595e9d02b98c66bb15f915c7a6e6f1768e9b66c4a9ecf3c4836cbb
# Arm B: the early commit of Board (arms/checksums.txt).
board_b=5a639c101df1b373943a035f136fa7dcb4fc26833e0f2ff0c43c33618ac00098

copies="a1 a2 b1 b2 c1 c2"
faults="a1-F1 a1-F2 a1-F3 a1-F4 a1-F5 b2-F2 b2-F3 b2-F5 c1-F2 c1-F3 c1-F5"

if test -e "$out"; then
  echo "$out exists: give a folder that does not" >&2
  exit 1
fi
for c in "$commit" "$board_a" "$board_b"; do
  if ! git -C "$repo" cat-file -e "$c^{commit}" 2>/dev/null; then
    echo "$repo does not hold commit $c" >&2
    exit 1
  fi
done

# Git as it comes, whatever the reader's own settings say.
GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
g() {
  git -c user.name=Rebuild -c user.email=rebuild@example.test \
    -c commit.gpgsign=false -c core.autocrlf=false "$@"
}

# A missing parent stops the script, so no folder is made outside OUT.
mkdir "$out"
out=$(cd "$out" && pwd)
scratch=$out/.rebuild
mkdir "$scratch"
stored=$scratch/stored
mkdir "$stored"
git -C "$repo" archive "$commit" trials/inheritance | tar -x -C "$stored"
t=$stored/trials/inheritance

# start FOLDER: puts the app in FOLDER under Git as one commit.
start() {
  (cd "$1" && g init -q -b main . && g add -A && g commit -q -m "The app as handed over")
}
# step FOLDER PATCH: applies PATCH to the last commit in FOLDER and commits.
# A patch that is not there stops the script. An empty patch commits
# nothing.
step() {
  test -f "$2"
  if test -s "$2"; then
    (cd "$1" && g apply --index "$2" && g commit -q -m "$(basename "$2")")
  fi
}
# put FOLDER DEST: writes the last commit in FOLDER to DEST as a plain tree.
put() {
  mkdir -p "$2"
  git -C "$1" archive HEAD | tar -x -C "$2"
}

# The three apps as handed over.
mkdir "$scratch/a" "$scratch/b" "$scratch/c"
git -C "$repo" archive "$board_a" board | tar -x -C "$scratch/a"
start "$scratch/a/board"
git -C "$repo" archive "$board_b" board | tar -x -C "$scratch/b"
(
  cd "$scratch/b/board"
  g init -q -b main .
  g apply "$t/arms/b/base.patch"
  g apply "$t/arms/b/lead.patch"
)
(cd "$scratch/b/board" && g add -A && g commit -q -m "The app as handed over")
cp -R "$t/arms/c/app" "$scratch/c/pins"
start "$scratch/c/pins"
for arm in a b c; do
  app=$scratch/$arm/board
  test -d "$app" || app=$scratch/$arm/pins
  put "$app" "$out/handed/$arm"
  echo "handed/$arm: $(find "$out/handed/$arm" -type f | wc -l | tr -d ' ') files"
done

# Each copy: the first attempt, then the final copy.
for copy in $copies; do
  arm=$(printf %s "$copy" | cut -c1)
  work=$scratch/copy-$copy
  mkdir "$work"
  cp -R "$out/handed/$arm" "$work/app"
  start "$work/app"
  step "$work/app" "$t/attempts/$copy-first.patch"
  put "$work/app" "$out/copies-first/$copy"
  step "$work/app" "$t/attempts/$copy-final.patch"
  put "$work/app" "$out/copies/$copy"
  echo "copies-first/$copy and copies/$copy: $(find "$out/copies/$copy" -type f | wc -l | tr -d ' ') files in the final copy"
done

# The faulty builds, each from its final copy.
for name in $faults; do
  copy=${name%-F*}
  final=$(git -C "$scratch/copy-$copy/app" rev-parse HEAD)
  test -s "$t/faults/$name/fault.patch"
  step "$scratch/copy-$copy/app" "$t/faults/$name/fault.patch"
  put "$scratch/copy-$copy/app" "$out/faults/$name"
  (cd "$scratch/copy-$copy/app" && g reset -q --hard "$final")
  echo "faults/$name: $(find "$out/faults/$name" -type f | wc -l | tr -d ' ') files"
done

# The repository as make-judge-folder.sh left it for the program.
mkdir "$out/repo"
git -C "$repo" archive "$commit" | tar -x -C "$out/repo"
rm -rf "$out/repo/LOG.md" "$out/repo/NEXT.md" \
  "$out/repo/questions" "$out/repo/reviews" \
  "$out/repo/trials/inheritance/reports" \
  "$out/repo/trials/inheritance/logs" \
  "$out/repo/trials/inheritance/attempts" \
  "$out/repo/trials/inheritance/part-1" \
  "$out/repo/trials/inheritance/part-1-workflow.txt" \
  "$out/repo/trials/inheritance/machinery.md"
mkdir "$out/work"

rm -rf "$scratch"
echo "made $out from commit $commit. Not made: $out/gems"
