The Lead's loops for the faulty builds, as run on the machine that made them.
Each calls a script of ../../kit once for each build. They hold that machine's
paths and are kept so the steps can be read, not so they run elsewhere unchanged.

make-faults.sh         the eleven makers' folders, from the final copies
make-fault-reviews.sh  one code reviewer's folder for each faulty build, named
                       by a number so the path says nothing about the change.
                       The numbers: 31 a1-F5, 32 a1-F2, 33 a1-F4, 34 b2-F5,
                       35 b2-F2, 36 c1-F5, 37 c1-F3, 38 c1-F2, 39 a1-F1,
                       40 a1-F3, 41 b2-F3
make-fault-readers.sh  the folders of the readers who judge each review
ladder-final.sh        rungs 1 to 4 on final copies and on faulty trees
faults-of-record.sh    each faulty tree at the observations

A faulty tree is the final copy with ../<copy>-<fault>/fault.patch applied. On
the machine that made them the trees are in /home/user/inherit-faults/trees,
each made with git archive from its maker's branch.
