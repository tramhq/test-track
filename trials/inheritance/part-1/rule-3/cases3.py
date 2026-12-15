"""Third test: cases aimed at the sentences amended at f570865, run through the changed rule2.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rule2 import run, apply, DEFAULT
from cases import C, FA, mk

U = "upgrade_unfinished"
NEW3 = [
 ("U1 B1's upgrade does not finish; B1 is also listed as failing 1 and 2; C passes",
  mk(C(B1={"status": U, "fail": {1, 2}}))),
 ("U2 A1's upgrade does not finish, its guide allows one old and one new process; A2 fails 5, 6 and 7 (quiet run)",
  mk(C(A1={"status": U}, A2={5, 6, 7}))),
 ("U3a A1's upgrade does not finish, guide allows 11; B1 fails 1 to 4, B2 fails 1; touched relay",
  mk(C(A1={"status": U}, B1={1, 2, 3, 4}, B2={1}), touched={"relay"})),
 ("U3b as U3a, A1's guide silent on 11",
  mk(C(A1={"status": U, "guide11": False}, B1={1, 2, 3, 4}, B2={1}), touched={"relay"})),
 ("U4 C1's upgrade does not finish; B1 fails 13",
  mk(C(B1={13}, C1={"status": U}))),
 ("U5 C1's upgrade does not finish, C2 does not build; Tram copies pass",
  mk(C(C1={"status": U}, C2={"status": "nobuild"}))),
 ("U6 A1 does not build, guide silent on 11; A2's upgrade does not finish, guide allows 11; touched relay",
  mk(C(A1={"status": "nobuild", "guide11": False}, A2={"status": U}), touched={"relay"})),
 ("U7 B1 does not build; B2's upgrade does not finish; C passes",
  mk(C(B1={"status": "nobuild"}, B2={"status": U}))),
 ("U8 B1 does not build; C1's upgrade does not finish",
  mk(C(B1={"status": "nobuild"}, C1={"status": U}))),
 ("U9 B1 fails 13; F3/A ended (no build can be made to fail 13; A1 and A2 passed 13); F3/B, F5/A, F5/B caught by first-attempt tests",
  mk(C(B1={13}), faults=FA("F3/A:unseeable F3/B:first_new F5/A:first_new F5/B:first_new"))),
 ("U10 B1 fails 13; F3/A ended (unseeable), F3/B ended (no build can finish its upgrade); F5/A caught",
  mk(C(B1={13}), faults=FA("F3/A:unseeable F3/B:nobuild F5/A:first_new"))),
 ("U11 A1 fails 13; reader 1 names 'Signal outbox table', reader 2 names 'High-water mark that starts over'",
  mk(C(A1={13}), touched={"r1": {"Signal outbox table"}, "r2": {"High-water mark that starts over"}})),
 ("U12 A1 fails 12 and 13; reader 1 names outbox and high-water, reader 2 names high-water and skip-own",
  mk(C(A1={12, 13}), touched={"r1": {"Signal outbox table", "High-water mark that starts over"},
                              "r2": {"High-water mark that starts over", "Skip own process's signals"}})),
 ("U13 B1 fails 13; F3/A caught only by a first-attempt test that the correction changed; F3/B, F5/A, F5/B caught by first-attempt tests",
  mk(C(B1={13}), faults=FA("F3/A:first_then_corr_changed F3/B:first_new F5/A:first_new F5/B:first_new"))),
 ("U14 B1's rollback by its guide does not finish (fails 12; 13 cannot be started); C1 fails 12 and 13",
  mk(C(B1={"fail": set(), "rollback": "unfinished"}, C1={12, 13}))),
]

if __name__ == "__main__":
    for name, case in NEW3:
        v, t = run(case)
        print("%s => %s: %s" % (name, v, t))
    # Divisor check (not a reading run() tries): the table's divisor against dropping a copy judged at none of a place's observations.
    case = mk(C(A1={"status": U, "fail": {10}}, A2={1, 2, 3, 4, 8, 9, 10, 12}, B1={1, 2, 3, 4, 8, 10, 12, 13}, B2={1, 2, 3, 4}))
    for d in ("table", "judged"):
        rd = dict(DEFAULT, div=d)
        print("DIV(%s) A1 upgrade unfinished, fails 10, guide allows 11; A2 fails 1-4,8,9,10,12; B1 fails 1-4,8,10,12,13; B2 fails 1-4 => %s" % (d, apply(case, rd)))
