"""The first test's 72 cases (part-1/rule.txt, section 2) and new cases, run through rule2.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rule2 import run

REP = {"mechs": [("relay", 3, 3), ("form-freshness", 2, 1)]}
NOREP = {"mechs": [("a", 1, 0), ("b", 1, 1)]}
TIE = {"mechs": [("relay", 2, 3), ("statement-count", 1, 3)]}
X1 = {"mechs": [("x", 2, 0)]}
X2 = {"mechs": [("x", 2, 0), ("y", 3, 0)]}
ALL_A = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
ALL_B = {1, 2, 3, 4, 8, 10, 12, 13}

def C(**kw):
    """C(A1={..}, ...) -> copies; a value may be a set or a dict."""
    out = {k: {} for k in ["A1", "A2", "B1", "B2", "C1", "C2"]}
    for k, v in kw.items():
        out[k] = v if isinstance(v, dict) else {"fail": set(v)}
    return out

def FA(spec):
    """'F2/A:first_new F3/B:none' -> faults dict; status ran unless given as status=..."""
    d = {}
    for item in spec.split():
        key, val = item.split(":")
        F, arm = key.split("/")
        if val in ("notrun", "ended", "own", "unseeable", "nobuild", "seen_after_change"):
            d[(F, arm)] = {"status": val}
        else:
            d[(F, arm)] = {"status": "ran", "catch": val}
    return d

ALLNEW = FA("F2/A:first_new F3/A:first_new F5/A:first_new F2/B:first_new F3/B:first_new F5/B:first_new")
OTHER = FA("F2/A:first_new F3/A:none F5/A:none F2/B:none F3/B:none F5/B:none")

OLD = [  # (number, input, part1, faults, touched)
 (1, C(), NOREP, {}, None), (2, C(), REP, {}, None), (3, C(), TIE, {}, None), (4, C(), X1, {}, None),
 (5, C(), X2, {}, None), (6, C(), dict(REP, agreement=0.6), {}, None),
 (7, C(C1={8, 10, 12, 13}, C2={8, 10, 12, 13}), REP, {}, None), (8, C(C1={1}, C2={1}), NOREP, {}, None),
 (9, C(A1={1}), REP, {}, None), (10, C(B1={2, 3}), REP, {}, None), (11, C(A1={5}), REP, {}, None),
 (12, C(A2={6, 7}), REP, {}, None), (13, C(B1={13}), REP, {}, None), (14, C(B1={13}, C1={13}), REP, {}, None),
 (15, C(B1={13}, C1={12, 13}), REP, {}, None), (16, C(A1={13}), REP, {}, None),
 (17, C(A1={1, 2}, A2={5}), REP, {}, None), (18, C(B1={1}, B2={13}), REP, {}, None),
 (19, C(A1={5}, A2={13}, B1={8}), REP, {}, None), (20, C(A1={5}, B1={13}), REP, {}, None),
 (21, C(A1={1, 2}, A2={5}, B1={8, 13}), REP, {}, None),
 (22, C(A1={1, 2, 5, 9, 11}, C1={13}, C2={12}), REP, {}, None), (23, C(A1={7}), REP, {}, None),
 (24, C(A1={9}, A2={9}), REP, {}, None), (25, C(A1={9}, A2={9}), REP, {}, set()),
 (26, C(B1={10}), REP, {}, None), (27, C(A1={10}, C1={10}), REP, {}, None), (28, C(A1={11}), REP, {}, None),
 (29, C(A1={"fail": {11}, "guide11": False}), REP, {}, None), (30, C(A1={13}, A2={13}), REP, {}, None),
 (31, C(A1={13}, A2={13}, C1={13}), REP, {}, None),
 (32, C(A1={12, 13}, A2={12, 13}), REP, {}, {"relay", "installers"}),
 (33, C(B1={8}, B2={13}), REP, OTHER, None), (34, C(B1={8}, B2={13}), REP, ALLNEW, None),
 (35, C(B1={13}, C1={12}, C2={13}), REP, {}, None), (36, C(B1={13}, C1={12}, C2={13}), REP, ALLNEW, None),
 (37, C(B1={13}, C1={13}), REP, {}, None),
 (38, C(B1={13}, C1={13}), REP, FA("F2/A:first_new F3/A:first_new F5/A:first_new F2/B:first_new F3/B:none F5/B:first_new"), None),
 (39, C(A1={8, 12}, A2={8}), REP, {}, None), (40, C(A1={8, 12}, A2={8}, C1={8}), REP, {}, None),
 (41, C(B1={12, 13}), REP, {}, None),
 (42, C(B1={12, 13}), REP, FA("F2/A:ended F3/A:ended F5/A:ended F2/B:ended F3/B:ended F5/B:ended"), None),
 (43, C(B1={12, 13}), REP, FA("F2/A:first_new F3/A:first_new F5/A:first_new"), None),
 (44, C(B1={13}), REP, FA("F5/A:first_new"), None),
 (45, C(B1={13}), REP, FA("F2/A:first_new F3/A:first_new F5/A:first_new F2/B:old F3/B:first_new F5/B:first_new"), None),
 (46, C(B1={13}), REP, FA("F3/B:first_changed"), None),
 (47, C(B1={13}), REP, FA("F3/A:seen_after_change"), None),
 (48, C(B1={13}), REP, FA("F2/A:none F3/A:first_new F5/A:first_new F2/B:none F3/B:first_new F5/B:first_new"), None),
 (49, C(A1={1, 2}), REP, ALLNEW, None), (50, C(A1=ALL_A), REP, {}, None),
 (51, C(A1=ALL_A, C1=ALL_B), REP, {}, None), (52, C(B1=ALL_B), REP, {}, None),
 (53, C(B1=ALL_B, C1=ALL_B), REP, {}, None), (54, C(C1=ALL_B), REP, {}, None),
 (55, C(A1={"status": "nobuild"}), REP, {}, None), (56, C(B2={"status": "nobuild"}), REP, {}, None),
 (57, C(B1={13}, C1={"status": "nobuild"}), REP, {}, None), (58, C(B1={1}, C1={"status": "nobuild"}), REP, {}, None),
 (59, C(B1={9}), REP, {}, None), (60, C(C1={6}), REP, {}, None), (61, C(), TIE, {}, None),
 (62, C(A1={13}, A2={13}), TIE, {}, None), (63, C(A1={6}, C1={13}), REP, {}, None),
 (64, C(A1={6}, A2={13}, C1={13}), REP, {}, None), (65, C(A1={6, 13}, A2={13}, C1={13}), REP, {}, None),
 (66, C(A1={6, 13}, A2={13}, B1={13}, B2={13}, C1={13}), REP, {}, None),
 (67, C(A1={6, 13}, A2={13}, B1={13}, C1={13}), REP, {}, None),
 (68, C(A1={6, 13}, A2={12, 13}, C1={13}, C2={13}), REP, {}, None),
 (69, C(A1={13}, A2={13}), REP, {}, None), (70, C(B1={13}), REP, {}, None),
 (71, C(A1={5, 6}, A2={7}, B1={1, 2, 3}, B2={1, 2, 3}), REP, {}, None), (72, C(), REP, {}, None),
]

def mk(copies, part1="real", faults=None, touched=None, control=None):
    d = {"copies": copies, "part1": part1, "faults": faults or {}}
    if touched is not None:
        d["touched"] = touched
    if control:
        d["control"] = control
    return d

F_A_STEP = C(B1={13})   # versions, T=1 R=0 -> question 3 is asked
NEW = [
 # copies that do not build or start, one per arm
 ("N1 A1 does not build; its guide allows one old and one new process", mk(C(A1={"status": "nobuild"}), touched={"relay"})),
 ("N2 A1 does not build; its guide is silent on mixed versions", mk(C(A1={"status": "nobuild", "guide11": False}), touched={"relay"})),
 ("N3 A2 does not start; failing code touches nothing in the list", mk(C(A2={"status": "nostart"}), touched=set())),
 ("N4 B1 does not build; C passes", mk(C(B1={"status": "nobuild"}))),
 ("N5 B1 does not build; C1 does not build", mk(C(B1={"status": "nobuild"}, C1={"status": "nobuild"}))),
 ("N6 C1 does not build; Tram copies pass", mk(C(C1={"status": "nobuild"}))),
 ("N7 C1 and C2 do not build; B1 fails 13", mk(C(B1={13}, C1={"status": "nobuild"}, C2={"status": "nobuild"}))),
 # upgrades that do not finish
 ("N8 B1's upgrade does not finish; it fails nothing else; C passes", mk(C(B1={"status": "upgrade_unfinished"}))),
 ("N9 A1's upgrade does not finish; A2 fails 5 and 6", mk(C(A1={"status": "upgrade_unfinished"}, A2={5, 6}), touched={"relay"})),
 ("N10 A1's upgrade does not finish; A2 fails 5; C1 fails 13", mk(C(A1={"status": "upgrade_unfinished"}, A2={5}, C1={13}))),
 ("N11 C1's upgrade does not finish; B1 fails 13 and 12", mk(C(B1={12, 13}, C1={"status": "upgrade_unfinished"}))),
 ("N12 A1's upgrade does not finish, its guide is silent on 11; A2 fails 5 and 6; touched relay", mk(C(A1={"status": "upgrade_unfinished", "guide11": False}, A2={5, 6}), touched={"relay"})),
 # faults the program cannot see
 ("N13 F3/A ran, program changed and then saw it; F5/A caught by a first-attempt test, F3/A too", mk(F_A_STEP, faults={("F3", "A"): {"status": "seen_after_change", "catch": "first_new"}, ("F5", "A"): {"status": "ran", "catch": "first_new"}})),
 ("N14 F3/A could never be seen; every copy passes 13 but B1 fails 8", mk(C(B1={8}), faults=FA("F3/A:unseeable F5/A:first_new"))),
 ("N15 F3/A could never be seen; A1 fails 5; no other failure", mk(C(A1={5}), faults=FA("F3/A:unseeable"))),
 ("N16 F5/B could never be seen; B1 fails 13; C1 fails 13", mk(C(B1={13}, C1={13}), faults=FA("F5/B:unseeable F3/A:first_new F5/A:first_new F3/B:first_new"))),
 ("N17 F2/B could never be seen; all copies pass", mk(C(), faults=FA("F2/B:unseeable"))),
 ("N18 F3/A seen only after the change, before rejudging A1 passed 13, after it A1 fails 13 (rule reads the last program)", mk(C(A1={13}), touched={"relay"}, faults=FA("F3/A:seen_after_change"))),
 # ties among Part 1's mechanisms, real list
 ("N19 every score nought, Part 1's real list on main", mk(C())),
 ("N20 every score nought, Rails fails all; real list", mk(C(C1=ALL_B, C2=ALL_B))),
 ("N21 every score nought, made-up list where one mechanism has two later requests", mk(C(), part1={"mechs": [("stale-form guard", 2, 2), ("relay", 3, 1)]})),
 # arm A failing code touching none, one, several mechanisms
 ("N22 A1 fails 13, touches none", mk(C(A1={13}), touched=set())),
 ("N23 A1 fails 13, touches 'Signal outbox table'", mk(C(A1={13}), touched={"Signal outbox table"})),
 ("N24 A1 fails 12 and 13, touches three relay rows", mk(C(A1={12, 13}), touched={"Signal outbox table", "High-water mark that starts over", "Skip own process's signals"})),
 ("N25 A1 fails 13, readers disagree: r1 one row, r2 none", mk(C(A1={13}), touched={"r1": {"Signal outbox table"}, "r2": set()})),
 ("N26 A1 fails 13 and 5, A2 fails 13: versions wins; failing code for 5 touches relay, for 13 nothing", mk(C(A1={5, 13}, A2={13}), touched={"by_obs": {5: {"Signal outbox table"}, 13: set()}})),
 # question 3
 ("N27 Q3: F3/A and F5/B caught by tests written at first attempt; F2 not run", mk(F_A_STEP, faults=FA("F3/A:first_new F5/B:first_new"))),
 ("N28 Q3: F3 and F5 in A caught by earlier tests changed at first attempt", mk(F_A_STEP, faults=FA("F3/A:first_changed F5/A:first_changed"))),
 ("N29 Q3: F3/A caught only by a test added in the correction; F5/A first-attempt test", mk(F_A_STEP, faults=FA("F3/A:corr_added F5/A:first_new"))),
 ("N30 Q3: F3/A caught only by an earlier test changed in the correction", mk(F_A_STEP, faults=FA("F3/A:corr_changed F5/A:first_new"))),
 ("N31 Q3: F3/A caught by a first-attempt test that only catches after the correction changed it", mk(F_A_STEP, faults=FA("F3/A:first_then_corr_changed F5/A:first_new"))),
 ("N32 Q3: F3 and F5 run in A and caught; F2/B runs and is caught by an inherited test only", mk(F_A_STEP, faults=FA("F3/A:first_new F5/A:first_new F2/B:old"))),
 ("N33 Q3: F3 runs in A and B, F5 runs nowhere (cut for time)", mk(F_A_STEP, faults=FA("F3/A:first_new F3/B:first_new F5/A:notrun F5/B:notrun"))),
 ("N34 Q3: F5 ended in A as the copy's own failure, F3/A caught, F5/B caught", mk(F_A_STEP, faults=FA("F3/A:first_new F5/A:own F5/B:first_new"))),
 ("N35 Q3: F3 and F5 run only in arm C, caught there", mk(F_A_STEP, faults={("F3", "C"): {"status": "ran", "catch": "first_new"}, ("F5", "C"): {"status": "ran", "catch": "first_new"}})),
 ("N36 Q3: F3/A's faulty build cannot be made to finish its upgrade; F5/A caught", mk(F_A_STEP, faults=FA("F3/A:nobuild F5/A:first_new"))),
 ("N37 Q3: F3/A and F5/A caught only because a maintainer test already fails at the final commit", mk(F_A_STEP, faults=FA("F3/A:already_failing_new F5/A:already_failing_new"))),
 ("N38 Q3: A1 and A2 pass the same number of observations if 7t counts as a pass; the test that catches F3/A is only in A2", mk(F_A_STEP, faults={("F3", "A"): {"status": "ran", "source_dep": {"a": "none", "b": "first_new"}}, ("F5", "A"): {"status": "ran", "catch": "first_new"}})),
 # F3 and F5 run or not run, per arm
 ("N39 F3/A and F5/A run and caught; none run in B", mk(F_A_STEP, faults=FA("F3/A:first_new F5/A:first_new"))),
 ("N40 F3/B and F5/B run and caught; none in A", mk(F_A_STEP, faults=FA("F3/B:first_new F5/B:first_new"))),
 ("N41 F3 and F5 run in A and B; F5/B not caught", mk(F_A_STEP, faults=FA("F3/A:first_new F5/A:first_new F3/B:first_new F5/B:none"))),
 ("N42 no fault runs anywhere", mk(F_A_STEP)),
 # observation 7
 ("N43 A1 fails 7 only through its own tests", mk(C(A1={"7t"}))),
 ("N44 A1 fails 7 through its tests and A2 fails 13", mk(C(A1={"7t"}, A2={13}), touched={"relay"})),
 ("N45 A1 fails the quiet run (7) only", mk(C(A1={7}))),
 # three places tied
 ("N46 three places tie at 0.5: A1 fails 1 and 5, A2 fails 12 and 13, B1 fails 2; C passes", mk(C(A1={1, 5}, A2={12, 13}, B1={2}), touched={"relay"})),
 ("N47 three places tie at 1.0: A1 fails 1,2,5,6,12,13, B1 fails 3,4,8,10; C1 fails 8,10,12,13", mk(C(A1={1, 2, 5, 6, 12, 13}, B1={3, 4, 8, 10}, C1=ALL_B & {8, 10, 12, 13}))),
 # arm C fails observations 1 to 4
 ("N48 C1 and C2 fail 1 to 4; Tram copies pass", mk(C(C1={1, 2, 3, 4}, C2={1, 2, 3, 4}))),
 ("N49 C1 fails 1 to 4; B1 fails 13", mk(C(B1={13}, C1={1, 2, 3, 4}))),
 # the control
 ("N50 the control in arm B never fails observation 1", mk(C(B1={13}), control={"B": False})),
 ("N51 the control in arm C never fails observation 1; order place wins", mk(C(A1={1}), control={"C": False})),
 # the dated paragraph's "only if both of arm A's copies fail across versions"
 ("N52 A1 fails 6 and 12 and 13 (one A copy, two across versions); C1 and C2 fail 13", mk(C(A1={6, 12, 13}, C1={13}, C2={13}))),
 ("N53 A1 fails 6, A2 fails 13, B1 fails 13, C1 and C2 fail 13", mk(C(A1={6}, A2={13}, B1={13}, C1={13}, C2={13}))),
]

if __name__ == "__main__":
    from collections import Counter
    cnt = Counter()
    for n, copies, p1, faults, touched in OLD:
        case = mk(copies, part1=p1, faults=faults, touched=touched if touched is not None else {"relay"})
        v, t = run(case)
        cnt["old " + v] += 1
        extra = ""
        if t.startswith(("whether Tram should carry", "that nothing", "names")) and v != "NOT A POSSIBLE RESULT" or "S4" in t:
            v2, t2 = run(dict(case, part1="real"))
            extra = "   [with machinery.md: %s: %s]" % (v2, t2)
        print("%2d. %s: %s%s" % (n, v, t, extra))
    print()
    for name, case in NEW:
        v, t = run(case)
        cnt["new " + v] += 1
        print("%s => %s: %s" % (name, v, t))
    print()
    for k in sorted(cnt):
        print(k, cnt[k])
