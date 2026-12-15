#!/bin/sh
# Lead's loop: climbs rungs 1 to 4 (kit/ladder.sh) on final copies and
# on faulty trees, one after the other. Quiet machine only: the
# seconds it prints are the rungs' costs.
#   sh ladder-final.sh OUT NAME...
# NAME is a copy (a1) or a faulty build (a1-F5). A copy is read from
# /home/user/inherit-judge/copies, a faulty build from
# /home/user/inherit-faults/trees. OUT/NAME must not exist.
set -eu
repo=/home/user/work/inherit
kit=$repo/trials/inheritance/kit
judge=/home/user/inherit-judge
out=$1
shift
mkdir -p "$out"
for name in "$@"; do
  case $name in
    *-F*) copy=${name%-F*}; tree=/home/user/inherit-faults/trees/$name ;;
    *) copy=$name; tree=$judge/copies/$name ;;
  esac
  arm=$(printf %s "$copy" | cut -c1)
  case $arm in
    c) state=$judge/work/state/c/pins.sqlite3 ;;
    *) state=$judge/work/state/$arm/tram.sqlite3 ;;
  esac
  echo "== $name $(date -u +%H:%M:%SZ) load $(cut -d' ' -f1-3 /proc/loadavg)"
  sh "$kit/ladder.sh" "$arm" "$tree" "$state" "$out/$name"
done
