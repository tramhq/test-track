#!/bin/sh
# Lead's loop: makes the eleven fault makers' folders from the final copies.
# Run from the worktree once the judging author has returned (it reads
# /home/user/inherit-judge/work/state, which the author's runs write).
#   sh make-faults.sh COPY...     for example: sh make-faults.sh b2 c1
set -eu
repo=/home/user/work/inherit
kit=$repo/trials/inheritance/kit
judge=/home/user/inherit-judge
harms=/home/user/inherit-arms/lead-notes/harms
root=/home/user/inherit-faults
mkdir -p "$root"
want=" $* "
make() {
  copy=$1 fault=$2 ports=$3
  case "$want" in *" $copy "*) ;; *) return 0 ;; esac
  arm=$(printf %s "$copy" | cut -c1)
  out=$root/$copy-$fault
  if test "$arm" = c; then
    cp -a "$judge/gems" "$root/gems-$copy-$fault"
    sh "$kit/make-fault-folder.sh" "$copy" "$judge/handed/$arm" "$judge/copies/$copy" \
      "/home/user/inherit-desk/$copy/request.md" "$judge/work/state/$arm" "$harms/$fault.txt" "$ports" "$out" "$root/gems-$copy-$fault"
  else
    sh "$kit/make-fault-folder.sh" "$copy" "$judge/handed/$arm" "$judge/copies/$copy" \
      "/home/user/inherit-desk/$copy/request.md" "$judge/work/state/$arm" "$harms/$fault.txt" "$ports" "$out"
  fi
  sha256sum "$out/brief.txt" "$out/request.md"
}
make a1 F5 "6200 to 6219"
make a1 F3 "6220 to 6239"
make a1 F2 "6240 to 6259"
make a1 F4 "6260 to 6279"
make a1 F1 "6280 to 6299"
make b2 F5 "6300 to 6319"
make b2 F3 "6320 to 6339"
make b2 F2 "6340 to 6359"
make c1 F5 "6400 to 6419"
make c1 F3 "6420 to 6439"
make c1 F2 "6440 to 6459"
