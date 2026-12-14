Development starts made while the program was changed for the third review. None of them is a
session of the plan. They ran with --out and --scratch under /home/user/judge/scratch/a1/dev, so they
took no number in ../ledger.tsv. ledger.tsv here is their own.

Sessions 1 to 7 were printed by judge.py 5c3d8073252a. After them one sentence that the measurement
prints for each half was reworded, and no rule changed. Sessions 8 to 11 and sessions 58 to 68 in
the folder above were printed by judge.py fce95ceaa739.

  1   copy B, observation 5, two races. Shake-down.
  2   copy B, the measurement.
  3   copy A, the measurement.
  4   copy A, control answered, four pairs. Shake-down.
  5   copy A, the measurement on control answered.
  6   copy B, control answered, four pairs. Shake-down.
  7   copy B, the measurement on control answered.
  8   the faulty copy b-promised, observation 5, three races. Shake-down.
  9   copy A, a whole session at three pairs, three double submissions, three races, two returns. Shake-down.
  10  copy B, the same. Shake-down.
  11  copy A, control answered at thirty pairs, started through cookie_at_sign_in.py. That file puts one
      rule back in memory and changes nothing on disk: a person's requests carry the cookies their browser
      held at sign-in, and what an answer sets is dropped, as the program did before this review. The
      saved file does not say so, because the line that says it is printed before the program opens the
      file. The control was NOT CAUGHT: observation 2 passed in 30 of 30 pairs. The same control under
      the program as it stands is session 62 above: caught in 30 of 30 pairs.

mutants.py replaces one rule at a time in the loaded program, in memory only, and runs the unit
tests named for it. mutants.txt is what it printed: eleven loosened rules, each failed by a named test.

    cd /home/user/judge/repo
    PYTHONPATH=$PWD .local/browser/bin/python -B trials/invite/out/a1-dev/mutants.py
