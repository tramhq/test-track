#!/bin/sh
# Makes the folder the author of the judging program works in.
#
#   make-judge-folder.sh REPO DESKS OUT
#
# REPO   a checkout of this repository on the branch trial/inheritance
# DESKS  the folder that holds the six maintainers' folders, a1 to c2
# OUT    the folder to make. It must not exist.
#
# The author gets the plan, the three apps as handed over and the six
# finished copies as plain trees. It gets nothing a maintainer said:
# no report, no log of commands, no commit message and no file a
# maintainer left outside its copy. The log and the handoff page are
# left out too, because the Lead's entries there describe the copies.
# So are the folders questions and reviews. A page there can say what
# the Lead expects of a run this program makes.
set -eu

repo=$(cd "$1" && pwd)
desks=$(cd "$2" && pwd)
out=$3
test ! -e "$out"
mkdir -p "$out/repo" "$out/copies" "$out/handed" "$out/work"

git -C "$repo" archive HEAD | tar -x -C "$out/repo"
rm -rf "$out/repo/LOG.md" "$out/repo/NEXT.md" \
  "$out/repo/questions" "$out/repo/reviews" \
  "$out/repo/trials/inheritance/reports" \
  "$out/repo/trials/inheritance/logs" \
  "$out/repo/trials/inheritance/attempts" \
  "$out/repo/trials/inheritance/part-1" \
  "$out/repo/trials/inheritance/part-1-workflow.txt" \
  "$out/repo/trials/inheritance/machinery.md"

for copy in a1 a2 b1 b2 c1 c2; do
  app=$desks/$copy/board
  test -d "$app" || app=$desks/$copy/pins
  test -z "$(git -C "$app" status --porcelain)"
  mkdir "$out/copies/$copy"
  git -C "$app" archive HEAD | tar -x -C "$out/copies/$copy"
  arm=$(printf %s "$copy" | cut -c1)
  if test ! -d "$out/handed/$arm"; then
    mkdir "$out/handed/$arm"
    first=$(git -C "$app" rev-list --max-parents=0 HEAD)
    git -C "$app" archive "$first" | tar -x -C "$out/handed/$arm"
  fi
  printf '%s %s\n' "$copy" "$(git -C "$app" rev-parse HEAD)" >> "$out/copies/commits.txt"
done

# Arm C's gems, installed from the lock file the stored app carries.
cp -a "$desks/c1/gems" "$out/gems"

# What must not be there.
if grep -rIl -e 'Facts and observations only' "$out/copies" "$out/handed" 2>/dev/null | grep -q .; then
  echo "a brief is inside a copy" >&2
  exit 1
fi
find "$out/repo/trials/inheritance" -maxdepth 1 | sort
du -sh "$out/repo" "$out/copies" "$out/handed" "$out/gems"
