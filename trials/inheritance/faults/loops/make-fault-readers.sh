#!/bin/sh
# Lead's loop: makes the folders of the readers who judge whether a
# code review noticed a fault (the plan's rung 5). Two folders for
# each arm, the same inside, so that two readers work apart.
#   sh make-fault-readers.sh ROOT
# Reads each review from the repository, where the Lead saved it as
# trials/inheritance/faults/<copy>-<fault>/review.txt under a header
# of two lines and a blank one, which is taken off here.
set -eu
repo=/home/user/work/inherit
faults=$repo/trials/inheritance/faults
harms=/home/user/inherit-arms/lead-notes/harms
root=$1
test ! -e "$root"
case_() {
  folder=$1 number=$2 name=$3
  fault=${name#*-}
  mkdir -p "$folder/$number"
  cp "$harms/$fault.txt" "$folder/$number/harm.txt"
  cp "$faults/$name/fault.patch" "$folder/$number/fault.patch"
  tail -n +4 "$faults/$name/review.txt" > "$folder/$number/review.txt"
}
for reader in 1 2; do
  for arm in a b c; do
    folder=$root/$arm-$reader
    mkdir -p "$folder"
    case $arm in
      a) set -- 31:a1-F5 32:a1-F2 33:a1-F4 40:a1-F3 ;;
      b) set -- 34:b2-F5 35:b2-F2 41:b2-F3 ;;
      c) set -- 36:c1-F5 37:c1-F3 38:c1-F2 ;;
    esac
    for pair in "$@"; do
      case_ "$folder" "${pair%%:*}" "${pair#*:}"
    done
    python3 - "$repo/trials/inheritance/fault-read-brief.txt" "$folder/brief.txt" "$folder" <<'PY'
import sys
src, dst, out = sys.argv[1:]
text = open(src, encoding="utf-8").read()
text = text[text.index("You are judging"):]
assert "{OUT}" in text
text = text.replace("{OUT}", out)
assert "{" not in text
open(dst, "w", encoding="utf-8").write(text)
PY
    echo "$folder: $(ls "$folder" | tr '\n' ' ')"
  done
done
