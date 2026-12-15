#!/bin/sh
# After the corrections: stores what each maintainer changed and puts
# the six final copies where the judging program reads copies.
#
#   export-final.sh REPO DESKS KIT
#
# REPO   a checkout of this repository on the branch trial/inheritance
# DESKS  the folder that holds the six maintainers' folders, a1 to c2
# KIT    the folder the judging program reads: copies, handed, gems
#
# For a copy with commits after its first attempt it writes
# attempts/<copy>-final.patch, the difference from the first attempt
# to the final copy, and attempts/<copy>-final-commits, one file for
# each commit. A copy with no new commit gets neither and is listed.
#
# The first attempts move to KIT/copies-first unchanged. Every final
# copy goes to KIT/copies as a plain tree, also one that did not
# change, so that a run of a final copy always reads KIT/copies.
# It stops before it moves anything if a desk is not clean or a
# desk's history does not hold its first attempt.
set -eu

repo=$(cd "$1" && pwd)
desks=$(cd "$2" && pwd)
kit=$(cd "$3" && pwd)
attempts=$repo/trials/inheritance/attempts
test -d "$attempts"
test -f "$kit/copies/commits.txt"
test ! -e "$kit/copies-first"

app_of() {
  if test -d "$desks/$1/board"; then echo "$desks/$1/board"; else echo "$desks/$1/pins"; fi
}

for copy in a1 a2 b1 b2 c1 c2; do
  app=$(app_of "$copy")
  test -z "$(git -C "$app" status --porcelain)"
  first=$(grep "^$copy " "$kit/copies/commits.txt" | cut -d' ' -f2)
  test -n "$first"
  git -C "$app" merge-base --is-ancestor "$first" HEAD
  test ! -e "$attempts/$copy-final.patch"
  test ! -e "$attempts/$copy-final-commits"
done

mv "$kit/copies" "$kit/copies-first"
mkdir "$kit/copies"
for copy in a1 a2 b1 b2 c1 c2; do
  app=$(app_of "$copy")
  first=$(grep "^$copy " "$kit/copies-first/commits.txt" | cut -d' ' -f2)
  last=$(git -C "$app" rev-parse HEAD)
  count=$(git -C "$app" rev-list --count "$first..HEAD")
  if test "$count" -gt 0; then
    git -C "$app" diff --binary "$first" HEAD > "$attempts/$copy-final.patch"
    git -C "$app" format-patch -q -o "$attempts/$copy-final-commits" "$first..HEAD"
  fi
  mkdir "$kit/copies/$copy"
  git -C "$app" archive HEAD | tar -x -C "$kit/copies/$copy"
  printf '%s %s\n' "$copy" "$last" >> "$kit/copies/commits.txt"
  echo "$copy: $count commits after the first attempt, final $last"
done

# What must not be there.
if grep -rIl -e 'Facts and observations only' "$kit/copies" 2>/dev/null | grep -q .; then
  echo "a brief is inside a copy" >&2
  exit 1
fi
