#!/bin/bash
# The refused-after-live count again on both trees, after the program learned to go on counting.
. /home/user/work/pr3-fix-scratch/progs/env.sh
cd $W || exit 2
echo "### second chain started $(date +%T): refused_after_live.py now also counts for ten seconds after the return, so both runs are repeated and their first output replaced" >> $LOG
export PYTHONPATH=$W
step refused-after-live-before $py $O/refused_after_live.py --app $S/before/board
step refused-after-live-after $py $O/refused_after_live.py --app $W/board
echo "### done $(date +%T)" >> $LOG
