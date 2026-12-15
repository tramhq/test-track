# The runs of record

[The plan](../README.md) · [The judging program](../judge/judge.py) · [How it was checked](../reviews/judge/README.md) · [The script that makes one run](../kit/run-of-record.sh) · [The script that makes them in turn](../kit/runs-of-record.sh)

These are the Lead's runs of the judging program, and the only runs
whose verdicts count. Each is made from commit `554ed6c` of this
repository by the run script, on a machine where no agent is at
work, one at a time. The program prints sixteen characters of a
hash of its own files at the top of each run, and the script prints
the same sixteen worked out from the commit.

Each folder is named for the copy, the number the program gave the
run, and the kind of run. It holds the small files as the program
wrote them and `log.txt`, which is everything the program printed.
The full output of a run, with every request and answer, stays on
the machine that made it and is not in the repository.

## The controls, 15 December 2026

[The plan](../README.md#prove-the-checks-can-fail-and-find-which-check-does)
has the first copy of each arm changed so that an order is forgotten
at sign-out. Each must fail observation 1 before a copy of its arm
is judged. [The log](../../../LOG.md) adds that a control counts
only when its line names lists that differ from the set order.

| Run | Observation 1 | Counts |
| --- | --- | --- |
| [a1-1-control](a1-1-control/verdicts.txt) | FAIL. After signing out and in the first browser shows the list newest first, and the set order begins with other cards. 18 of 18 lists read differ | Yes |
| [b1-1-control](b1-1-control/verdicts.txt) | FAIL, in the same words. 18 of 18 lists read differ | Yes |
| [c1-1-control](c1-1-control/verdicts.txt) | FAIL, in the same words. 18 of 18 lists read differ | Yes |

All three print the hash the script worked out from the commit. The
one-minute load average was under 0.30 at the start and at the end
of each. The runs took 5, 5 and 196 seconds.
