#!/bin/bash
# Browser runs, one at a time.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
S=/home/user/review/pr3-scratch
export TMPDIR=$S/tmp
py=/home/user/test-track/.local/browser/bin/python
O=$S/out
cd $S/work
step() { # name, command...
  name=$1; shift
  echo "### $name $(date +%T)" >> $O/chain.log
  "$@" > "$O/$name.txt" 2> "$O/$name.stderr.txt"
  echo "### $name exit $? $(date +%T)" >> $O/chain.log
}
step deaf $py -m trials.quiet.measure --only fresh --only away --only signed-out --control deaf
step pins-replay $py trials/pins/replay.py
step titles-replay $py -m trials.titles.replay
step direct75 $py -m trials.quiet.measure --only direct --direct-wait 75
export PYTHONPATH=$S/work
for which in before head; do
  app=$S/before/board; [ $which = head ] && app=$S/work/board
  step f6-$which $py $S/browser/pagecount.py f6 --app $app --rounds 6
  step f9-drop-$which $py $S/browser/pagecount.py f9 --app $app --after 0.3
  step f9-refuse-$which $py $S/browser/pagecount.py f9 --app $app --after 0
  step storm15-$which $py $S/browser/pagecount.py storm --app $app --tabs 12 --outage 1.5
  step storm0-$which $py $S/browser/pagecount.py storm --app $app --tabs 12 --outage 0
  step blocked-$which $py $S/browser/pagecount.py blocked --app $app --rounds 5
done
echo "### done $(date +%T)" >> $O/chain.log
