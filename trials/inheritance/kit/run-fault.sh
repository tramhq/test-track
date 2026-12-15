#!/bin/sh
# Judges one faulty build with the judging program, for the Lead.
# This is the ladder's sixth rung.
#
#   run-fault.sh REPO COMMIT FOLDER COPY TREE [--only=N[,N...]]
#
# REPO, COMMIT, FOLDER and COPY are run-of-record.sh's, and so is
# --only. TREE is the faulty build as a plain tree with no .git in
# it, made from the final copy named COPY.
#
# The program reads a copy from /home/user/inherit-judge/copies/COPY
# and from nowhere else. So the final copy is moved aside, the faulty
# tree is put in its place, the whole program is run, and the final
# copy is put back, also when the run fails or is stopped. The
# program's line "copy:" carries a hash of the tree it judged, so a
# run says which tree it was. The script prints the output folder the
# program numbered for this run.
#
# One run at a time, on a quiet machine, as run-of-record.sh says.
set -eu

repo=$1
commit=$2
folder=$3
copy=$4
tree=$(cd "$5" && pwd)
kind=${6:-}
here=$(cd "$(dirname "$0")" && pwd)
kit=/home/user/inherit-judge

test -d "$kit/copies/$copy"
test ! -e "$kit/copies/$copy.final"
test ! -e "$tree/.git"

mv "$kit/copies/$copy" "$kit/copies/$copy.final"
restore() {
  rm -rf "$kit/copies/$copy"
  mv "$kit/copies/$copy.final" "$kit/copies/$copy"
}
trap restore EXIT
trap 'exit 130' INT TERM
cp -R "$tree" "$kit/copies/$copy"

out=$folder/tree/trials/inheritance/judge/out
before=$(ls -d "$out/$copy"-* 2>/dev/null | wc -l)
status=0
# $kind is one flag or nothing.
# shellcheck disable=SC2086
sh "$here/run-of-record.sh" "$repo" "$commit" "$folder" "$copy" $kind || status=$?
after=$(ls -d "$out/$copy"-* 2>/dev/null | wc -l)
echo "faulty tree $tree judged as $copy: $((after - before)) new output folder, newest $(ls -dt "$out/$copy"-* 2>/dev/null | head -n 1)"
exit "$status"
