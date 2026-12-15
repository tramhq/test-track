#!/bin/sh
# Lead's loop: judges faulty builds one after another (the ladder's
# sixth rung), with kit/run-fault.sh. Quiet machine only.
#   sh faults-of-record.sh COMMIT FOLDER NAME...
# NAME is a faulty build such as a1-F5, read from
# /home/user/inherit-faults/trees. Arm A's builds are judged at every
# observation but 7; arms B and C at every observation they have.
# The recorded runs that give no verdict are left out.
set -u
repo=/home/user/work/inherit
kit=$repo/trials/inheritance/kit
commit=$1
folder=$2
shift 2
for name in "$@"; do
  copy=${name%-F*}
  case $copy in
    a*) only=--only=1,2,3,4,5,6,8,9,10,11,12,13 ;;
    *) only=--only=1,2,3,4,8,10,12,13 ;;
  esac
  tries=0
  until awk '{ exit !($1 < 0.50) }' /proc/loadavg; do
    tries=$((tries + 1))
    if test "$tries" -gt 120; then
      echo "load average $(cut -d' ' -f1 /proc/loadavg) after ten minutes: stopped before $name" >&2
      exit 1
    fi
    sleep 5
  done
  echo "== $name, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  sh "$kit/run-fault.sh" "$repo" "$commit" "$folder" "$copy" "/home/user/inherit-faults/trees/$name" "$only" ||
    echo "== $name ended with status $?"
done
echo "== faults done, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
