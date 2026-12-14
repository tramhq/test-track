# Environment for every run. Sourced by the other scripts here.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/work/pr3-fix-scratch
W=/home/user/work/pr3-fix
export TMPDIR=$S/tmp
py=/home/user/test-track/.local/browser/bin/python
R=$W/trials/quiet/reviews/pr3
O=$R/after
LOG=$O/chain.log
# Wait until no other timing run is going. Ends after ten minutes.
clear_to_start() {
  tries=0
  until [ "$(pgrep -fc 'trials\.')" = 0 ]; do
    tries=$((tries + 1))
    [ $tries -gt 120 ] && { echo "### gave up waiting for other runs $(date +%T)" >> $LOG; return 1; }
    sleep 5
  done
  return 0
}
step() { # name, command...
  name=$1; shift
  clear_to_start || return 1
  echo "### $name $(date +%T) pgrep printed $(pgrep -fc 'trials\.') load $(cut -d' ' -f1-3 /proc/loadavg): $*" >> $LOG
  "$@" > "$O/$name.txt" 2> "$O/$name.stderr.txt"
  echo "### $name exit $? $(date +%T)" >> $LOG
}
