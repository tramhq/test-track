#!/bin/sh
# Makes the folder the readers who count each copy work in.
#
#   make-count-folder.sh REPO DESKS OUT
#
# REPO   a checkout of this repository on the branch trial/inheritance
# DESKS  the folder that holds the six maintainers' folders, a1 to c2
# OUT    the folder to make. It must not exist.
#
# A reader gets the three apps as handed over, the six finished copies,
# each copy's difference and commits, the log of the commands its
# maintainer typed, the request, Part 1's list and the brief. It gets
# no report, no review, no judging program and nothing the Lead wrote
# about a copy.
set -eu

repo=$(cd "$1" && pwd)
desks=$(cd "$2" && pwd)
out=$3
test ! -e "$out"
mkdir -p "$out/handed" "$out/copies" "$out/patches" "$out/commits" "$out/commands"
trial=$repo/trials/inheritance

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
  cp "$trial/attempts/$copy-first.patch" "$out/patches/$copy.patch"
  cp -R "$trial/attempts/$copy-first-commits" "$out/commits/$copy"
  cp "$trial/logs/$copy-first-commands.log" "$out/commands/$copy.log"
done

cp "$trial/request.md" "$trial/machinery.md" "$out/"
cp "$trial/count-brief.txt" "$out/brief.txt"

# What must not be there.
if grep -rIl -e 'Facts and observations only' "$out/copies" "$out/handed" 2>/dev/null | grep -q .; then
  echo "a brief is inside a copy" >&2
  exit 1
fi
find "$out" -maxdepth 2 | sort
du -sh "$out"
