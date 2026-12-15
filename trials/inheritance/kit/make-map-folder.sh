#!/bin/sh
# Makes the folder of the readers who say which review points an
# observation of the plan would show.
#
#   make-map-folder.sh REPO OUT
#
# REPO  a checkout of this repository on the branch trial/inheritance
# OUT   the folder to make. It must not exist.
#
# A reader gets the request, the part of the plan from "What the
# earlier versions promised" to the end of "Reviewer only: decide what
# a pass means" without "Give the maintainers less than this page",
# the six reviews and the brief. The copies and the apps handed over
# are read from the folder make-count-folder.sh makes.
set -eu

repo=$(cd "$1" && pwd)
out=$2
test ! -e "$out"
mkdir -p "$out/reviews"
trial=$repo/trials/inheritance

awk '
  /^### What the earlier versions promised/ { on = 1 }
  /^### Give the maintainers less than this page/ { on = 0 }
  /^### Reviewer only: decide what a pass means/ { on = 1 }
  /^### Prove the checks can fail/ { on = 0 }
  on
' "$trial/README.md" > "$out/plan-part-2.md"

for copy in a1 a2 b1 b2 c1 c2; do
  cp "$trial/reports/$copy-review.txt" "$out/reviews/$copy.txt"
done
cp "$trial/request.md" "$out/"
cp "$trial/review-map-brief.txt" "$out/brief.txt"
find "$out" | sort
