Development starts made while the adapters and controls for copies C and D were written. None of them is a
session of the plan. They ran with --out and --scratch under /home/user/judge/scratch/a2/dev, so they took no
number in ../ledger.tsv. ledger.tsv here is their own. Every one was printed by judge.py fce95ceaa739, the
program that printed sessions 58 to 92 in the folder above, with adapter_c.py 68a76e0e023c or adapter_d.py
8f7b76688478. judge.py was not changed.

  1   copy C, a whole session at three pairs, three double submissions, three races, two returns. Shake-down.
  2   copy C, control obs5 with copy A's patch as it is, its line numbers moved (obs5-as-copy-a-on-c.patch),
      three races. Shake-down. The first replacement was answered 303 and the second and third 500: the copy
      writes the secret it replaces to replaced_invites, the control keeps the secret, and the table's unique
      index refuses it the second time.
  3   copy C, control obs5 as saved in ../../controls/c/obs5.patch, which also takes that write out, three
      races. Shake-down. No error page.
  4   copy C, control answered, four pairs. Shake-down.
  5   copy C, the measurement.
  6   copy D, a whole session at three pairs, three double submissions, three races, two returns. Shake-down.
  7   copy D, control obs5 as saved in ../../controls/d/obs5.patch, three races. Shake-down. No error page.
  8   copy D, control answered, four pairs. Shake-down.
  9   copy D, the measurement.
  10  copy C, the measurement, started through shown.py.
  11  copy D, the measurement, started through shown.py.
  12  copy D, control obs5 with copy A's patch as it is, its line numbers moved (obs5-as-copy-a-on-d.patch),
      three races. Shake-down. The first replacement was answered 303 and the second and third 500, as in 2,
      here on retired_invites. For this start that patch stood in ../../controls/d/obs5.patch. The saved
      patch was put back afterwards and is the one that session 87 in the folder above and session 7 here printed.

shown.py adds one thing in memory and changes nothing on disk: wherever the measurement prints the page a
person is shown, by its status, address and heading, it also prints every paragraph of that page. No rule
and no verdict changes. Sessions 10 and 11 say so on their second line.

    cd /home/user/judge/repo
    PYTHONPATH=$PWD .local/browser/bin/python -B trials/invite/out/a2-dev/shown.py --adapter c \
        --app /home/user/judge/copies/c/board --scratch /home/user/judge/scratch/a2/dev \
        --out /home/user/judge/scratch/a2/dev/out --measure answered

patches.sh holds each of copy A's control patches against copies C and D: whether it applies to the new copy
as it is, and whether the patch saved for the new copy makes the same tree. patches.txt is what it printed.

    cd /home/user/judge/repo
    bash trials/invite/out/a2-dev/patches.sh /home/user/judge/scratch/a2/patches /home/user/judge/copies
