#!/bin/sh
# Stands in for a command on a maintainer's path. It writes how it was called to a
# log outside the copy and then runs the real program. make-desk.sh fills in the two
# names. A call made by another logged call is marked "inner", so that what a
# maintainer typed can be told from what a command ran in turn.
log=__LOG__
real=__REAL__
if [ -n "${TT_LOGGED:-}" ]; then depth=inner; else depth=typed; fi
{
  printf '%s\t%s\t%s\t%s' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$depth" "$PWD" "$(basename "$0")"
  for word in "$@"; do printf '\t%s' "$word"; done
  printf '\n'
} >> "$log" 2>/dev/null
TT_LOGGED=1 exec "$real" "$@"
