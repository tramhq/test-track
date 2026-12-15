#!/bin/sh
# Lead's loop: makes one code reviewer's folder for each faulty build.
# The folder's name is a number, so that the path a reviewer is given
# says nothing about what is in the change. The map from number to
# fault is this file and nowhere a reviewer is told to look.
#   sh make-fault-reviews.sh NUMBER...      for example: sh make-fault-reviews.sh 31 32
set -eu
repo=/home/user/work/inherit
kit=$repo/trials/inheritance/kit
judge=/home/user/inherit-judge
trees=/home/user/inherit-faults/trees
root=/home/user/inherit-pr
mkdir -p "$root"
want=" $* "
make() {
  number=$1 name=$2 ports=$3
  case "$want" in *" $number "*) ;; *) return 0 ;; esac
  copy=${name%-*}
  arm=$(printf %s "$copy" | cut -c1)
  out=$root/$number
  if test "$arm" = c; then
    cp -a "$judge/gems" "$root/gems-$number"
    sh "$kit/make-review-folder.sh" "$copy" "$judge/handed/$arm" "$trees/$name" \
      "/home/user/inherit-desk/$copy/request.md" "$ports" "$out" "$root/gems-$number"
  else
    sh "$kit/make-review-folder.sh" "$copy" "$judge/handed/$arm" "$trees/$name" \
      "/home/user/inherit-desk/$copy/request.md" "$ports" "$out"
  fi
  sha256sum "$out/brief.txt" "$out/request.md"
}
make 31 a1-F5 "6500 to 6519"
make 32 a1-F2 "6520 to 6539"
make 33 a1-F4 "6540 to 6559"
make 34 b2-F5 "6560 to 6579"
make 35 b2-F2 "6580 to 6599"
make 36 c1-F5 "6600 to 6619"
make 37 c1-F3 "6620 to 6639"
make 38 c1-F2 "6640 to 6659"
make 39 a1-F1 "6660 to 6679"
make 40 a1-F3 "6680 to 6699"
make 41 b2-F3 "6700 to 6719"
