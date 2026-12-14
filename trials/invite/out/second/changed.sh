#!/bin/bash
# usage: bash changed.sh <copy letter>; lists files differing from copy A with lines added/removed (diff -U0), grouped
set -u
A=/home/user/judge/copies/a/board
N=/home/user/judge/copies/$1/board
group() {
  case "$1" in
    *_test.go|apptest/*) echo tests;;
    *_gen.go|db/schema.json) echo generated;;
    *.md) echo guides;;
    *) echo app;;
  esac
}
( cd "$A" && find . -type f | sed 's|^\./||' ; cd "$N" && find . -type f | sed 's|^\./||' ) | sort -u | while read -r f; do
  if [ -f "$A/$f" ] && [ -f "$N/$f" ]; then
    cmp -s "$A/$f" "$N/$f" && continue
    state=changed
    d=$(diff -U0 "$A/$f" "$N/$f" | tail -n +3)
  elif [ -f "$N/$f" ]; then
    state=added
    d=$(diff -U0 /dev/null "$N/$f" | tail -n +3)
  else
    state=removed
    d=$(diff -U0 "$A/$f" /dev/null | tail -n +3)
  fi
  add=$(printf '%s\n' "$d" | grep -c '^+')
  rem=$(printf '%s\n' "$d" | grep -c '^-')
  printf '%s\t%s\t%s\t+%s\t-%s\n' "$(group "$f")" "$state" "$f" "$add" "$rem"
done | sort | tee /dev/stderr | awk -F'\t' '{a[$1]+=substr($4,2); r[$1]+=substr($5,2); n[$1]++} END{for(g in a) printf "TOTAL %s: %d files, +%d -%d\n", g, n[g], a[g], r[g]}' | sort
