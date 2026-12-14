#!/bin/bash
# Browser and timing runs on the changed tree, one at a time.
. /home/user/work/pr3-fix-scratch/progs/env.sh
cd $W || exit 2
echo "### chain started $(date +%T) at $(git -C $W rev-parse --short HEAD) with uncommitted edits" >> $LOG
B=$S/before/board
A=$W/board
export PYTHONPATH=$W
step f6-after $py $R/pagecount.py f6 --app $A --rounds 6
step f9-drop-after $py $R/pagecount.py f9 --app $A --after 0.3
step f9-refuse-after $py $R/pagecount.py f9 --app $A --after 0
step f9-refuse-after-40 $py $R/pagecount.py f9 --app $A --after 0 --watch 40
step storm15-after $py $R/pagecount.py storm --app $A --tabs 12 --outage 1.5
step storm0-after $py $R/pagecount.py storm --app $A --tabs 12 --outage 0
step blocked-after $py $R/pagecount.py blocked --app $A --rounds 5
step resubmit-before $py $O/resubmit.py --app $B
step resubmit-after $py $O/resubmit.py --app $A
step refused-after-live-before $py $O/refused_after_live.py --app $B
step refused-after-live-after $py $O/refused_after_live.py --app $A
unset PYTHONPATH
step measure-full $py -m trials.quiet.measure
step deaf $py -m trials.quiet.measure --only fresh --only away --only signed-out --control deaf
step pins-replay $py trials/pins/replay.py
step titles-replay $py -m trials.titles.replay
step flap $py -m trials.quiet.flap --app board --after 0.3
echo "### done $(date +%T)" >> $LOG
