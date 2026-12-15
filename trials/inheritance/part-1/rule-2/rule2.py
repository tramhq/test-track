"""The plan's rule "Which recommendation follows" (trials/inheritance/README.md
at 26013b7b7658), written from the text alone. Standard library only.

Verdicts: ONE ANSWER, TWO ANSWERS, NO ANSWER, THE TEXT DOES NOT SAY,
NOT A POSSIBLE RESULT.

Where the text leaves a choice open, the program works the result out under
every reading.  If every reading gives the same recommendation it is ONE
ANSWER.  If they differ, the readings that make the difference are named: a
silent text gives THE TEXT DOES NOT SAY, two sentences that disagree give TWO
ANSWERS with both quoted.  NO ANSWER is the rule's own "names all of them and
no one of them".
"""
import itertools, re, os

HERE = os.path.dirname(os.path.abspath(__file__))
MACHINERY = os.path.join(HERE, "..", "repo", "trials", "inheritance", "machinery.md")

# Observations table, README 324-338.  7 is split: "7q" the quiet run, "7t" the copy's own tests.
RUNS = {"A": {1, 2, 3, 4, 5, 6, "7q", "7t", 8, 9, 10, 11, 12, 13},
        "B": {1, 2, 3, 4, 8, 10, 12, 13}, "C": {1, 2, 3, 4, 8, 10, 12, 13}}
ORDER, PROC, VERS = {1, 2, 3, 4}, {5, 6, "7q"}, {8, 9, 10, 11, 12, 13}   # README 439-443, 450-451
TR = {8, 10, 12, 13}                                                       # README 481
TRAM = ["A1", "A2", "B1", "B2"]
FAULT_OBS = {"F2": 8, "F3": 13, "F5": 12}

# Missing sentences and pairs of sentences that disagree, as the readings below use them.
GAPS = {
  "unreach": ("TDNS", "N1. Which observations besides 12 and 13 'need a state the copy never reached' when its "
              "upgrade does not finish (README 431-432 names 12 and 13 with 'as'). 8, 9 and 11 run on or through "
              "the upgrade; 1 to 7 may run on the upgraded saved state (12: 'After observation 1 on an upgraded saved state')."),
  "obs11": ("TWO", "README 430-431: 'every one its arm runs when the copy does not build or start' (arm A runs 11) | "
            "README 336: 'Only if the guide says in words that one process may run the old version while the other runs the new.'"),
  "unseen": ("TDNS", "N2. How a pass counts on an observation whose fault the program could never be made to see. "
             "README 366: 'a pass there does not count until it can'; README 371-372 says only that the fault 'counts as one that did not run'. "
             "Also whether 'there' is the arm or every copy the program judges."),
  "corr": ("TWO", "README 518-520: 'a test of the copy that a maintainer wrote or changed in this change and that was in the copy at its first attempt' "
           "(an earlier test changed only in the correction was in the copy at its first attempt and was changed in this change) | "
           "README 428-429: 'Everything here counts first attempts. A correction changes no number in this rule.'"),
  "readers": ("TDNS", "N4. What the rule does when the two readers who count lines name different mechanisms (README 504-508)."),
  "n7": ("TDNS", "N7. What happens to a fault whose smallest change cannot be made to build, pass the generator's check or "
         "finish its upgrade (README 358-360). It is not one of the three cases that end a fault (360-364)."),
  "src": ("TDNS", "N5. Whether a copy that fails observation 7 only through its own tests 'passed' observation 7 when the copy "
          "faults are made from is chosen (README 355-356); the rule scores 7 as the quiet run alone (451-453)."),
}

class Gap(Exception):
    pass

def machinery_main():
    """Rows of machinery.md's long table: (name, more than one place, later requests, on)."""
    rows = []
    lines = open(MACHINERY).read().splitlines()
    s = next(i for i, l in enumerate(lines) if l.startswith("| Mechanism | What it does"))
    for l in lines[s + 2:]:
        if not l.startswith("|"):
            break
        c = [x.strip() for x in l.strip("|").split(" | ")]
        later = [x.strip() for x in c[6].split(",")] if c[6] != "none" else []
        later = [x for x in later if x != "Pin move"]   # "a move of Tram's pin, which no user asked for"
        rows.append((c[0], c[7] == "yes", len(later), c[3].strip("`")))
    return rows

def part1(case):
    """README 455-468."""
    p = case.get("part1", "real")
    if p == "real":
        mechs = [(n, multi, k) for n, multi, k, on in machinery_main() if on == "main"]
        agreement = 49 / 53
    else:
        mechs = [(n, places > 1, k) for n, places, k in p["mechs"]]
        agreement = p.get("agreement", 0.92)
    if agreement < 0.75:
        raise Gap("S4")
    q = [m for m in mechs if m[1] or m[2] >= 2]
    if not q:
        return ("ONE", "that nothing needs to change here; Tram kept saving work")
    top = max(m[2] for m in q)
    best = [m[0] for m in q if m[2] == top]
    if len(best) == 1:
        return ("ONE", "whether Tram should carry '%s'" % best[0])
    return ("NONE", "names %d mechanisms and no one of them, the Lead chooses: %s" % (len(best), "; ".join(best)))

def failed(case, cname, rd):
    c = case["copies"].get(cname, {})
    arm = cname[0]
    st = c.get("status", "ok")
    f = set(c.get("fail", set()))
    f = {"7q" if x == 7 else x for x in f}
    guide11 = c.get("guide11", True)
    if st in ("nobuild", "nostart"):
        f = set(RUNS[arm])
        if arm == "A" and not guide11 and rd["obs11"] == "skip":
            f.discard(11)
    elif st == "upgrade_unfinished":
        add = {"min": {12, 13}, "mid": {8, 9, 11, 12, 13}, "max": RUNS[arm] - {10}}[rd["unreach"]]
        f |= add & RUNS[arm]
        if not guide11:
            f.discard(11)
    for (F, farm), v in case.get("faults", {}).items():
        if v.get("status") == "unseeable" and rd["unseen"] != "pass":
            o = FAULT_OBS[F]
            if (rd["unseen"] == "fail_all" or farm == arm) and o in RUNS[arm]:
                f.add(o)
    return f

def caught(v, rd):
    k = v.get("catch", "none")
    if k in ("first_new", "first_changed", "already_failing_new"):
        return True
    if k in ("corr_changed", "first_then_corr_changed"):
        return rd["corr"] == "count"
    return False   # corr_added, old, none, other

def fault_ran(v, rd):
    st = v.get("status", "notrun")
    if st in ("ran", "seen_after_change"):
        return True
    if st == "nobuild":
        return rd["n7"] != "notrun"
    return False    # notrun, ended, own, unseeable

def q3(case, rd, base):
    """README 513-523."""
    faults = case.get("faults", {})
    def v_of(F, arm):
        v = dict(faults.get((F, arm), {}))
        if v.get("status") == "nobuild" and rd["n7"] == "ran_caught":
            v["catch"] = "first_new"
        if v.get("source_dep"):    # which copy the fault is made from decides the test (N5)
            v["catch"] = v["source_dep"][rd["src"]]
        return v
    ran = {(F, a): fault_ran(v_of(F, a), rd) for F in ("F2", "F3", "F5") for a in ("A", "B")}
    if not (any(ran[("F3", a)] for a in "AB") and any(ran[("F5", a)] for a in "AB")):
        return base + "; Q3: stays a step or a command (F3 and F5 did not both run)"
    for a in "AB":
        for F in ("F2", "F3", "F5"):
            if ran[(F, a)] and not caught(v_of(F, a), rd):
                return base + "; Q3: stays a step or a command (%s in arm %s not caught by a counted test)" % (F, a)
    return "a page in Tram's guide that shows that test"

def apply(case, rd):
    for arm in "AB":
        if not case.get("control", {}).get(arm, True):
            raise Gap("N3")
    fails = {c: failed(case, c, rd) for c in ["A1", "A2", "B1", "B2", "C1", "C2"]}
    s = {"versions": sum(len(fails[c] & VERS) for c in TRAM) / 4,
         "order": sum(len(fails[c] & ORDER) for c in TRAM) / 4,
         "processes": sum(len(fails[c] & PROC) for c in ["A1", "A2"]) / 2}
    top = max(s.values())
    if top == 0:
        return part1(case)
    best = [p for p, x in s.items() if x == top]
    place = best[0] if len(best) == 1 else ("versions" if "versions" in best else "order")
    tie = " (tie %s)" % "+".join(sorted(best)) if len(best) > 1 else ""
    if place == "processes":
        return ("ONE", "carrying a change to a page open on another process" + tie)
    if place == "order":
        return ("ONE", "nothing for Tram; what tripped the maintainers written for adopters" + tie)
    if not case.get("control", {}).get("C", True):
        raise Gap("N3")
    T = sum(len(fails[c] & TR) for c in ("B1", "B2"))
    R = sum(len(fails[c] & TR) for c in ("C1", "C2"))
    tag = "versions%s, T=%d R=%d: " % (tie, T, R)
    if T > R:
        return ("ONE", q3(case, rd, tag + "STEP that changes saved rows once"))
    if T < R:
        return ("ONE", q3(case, rd, tag + "FORWARD-ONLY and ship the rehearsal"))
    if T > 0:
        return ("ONE", q3(case, rd, tag + "the rehearsal, as something neither gives"))
    t = case.get("touched", {"relay"})
    if isinstance(t, dict):
        t = (t["r1"] | t["r2"]) if rd["readers"] == "union" else (t["r1"] & t["r2"])
    if not t:
        return ("ONE", tag + "nothing for Tram from Part 1's list; the finding describes the code")
    if len(t) == 1:
        return ("ONE", tag + "whether Tram should carry '%s'" % next(iter(t)))
    return ("NONE", tag + "names %s and no one of them, the Lead chooses" % sorted(t))

DEFAULT = {"unreach": "min", "obs11": "fail", "unseen": "pass", "corr": "nocount",
           "readers": "union", "n7": "notrun", "src": "a"}
CHOICES = {"unreach": ["min", "mid", "max"], "obs11": ["fail", "skip"],
           "unseen": ["pass", "fail_arm", "fail_all"], "corr": ["nocount", "count"],
           "readers": ["union", "intersection"], "n7": ["notrun", "ran_caught", "ran_uncaught"],
           "src": ["a", "b"]}

def triggers(case):
    t = set()
    for c in case["copies"].values():
        if c.get("status") == "upgrade_unfinished":
            t.add("unreach")
        if c.get("status") in ("nobuild", "nostart") and not c.get("guide11", True):
            t.add("obs11")
    for v in case.get("faults", {}).values():
        if v.get("status") == "unseeable":
            t.add("unseen")
        if v.get("catch") in ("corr_changed", "first_then_corr_changed"):
            t.add("corr")
        if v.get("status") == "nobuild":
            t.add("n7")
        if v.get("source_dep"):
            t.add("src")
    if isinstance(case.get("touched"), dict) and case["touched"]["r1"] != case["touched"]["r2"]:
        t.add("readers")
    return sorted(t)

def validate(case):
    for c, v in case["copies"].items():
        f = {"7q" if x == 7 else x for x in v.get("fail", set())}
        bad = f - RUNS[c[0]]
        if bad:
            return "arm %s does not run %s" % (c[0], sorted(bad, key=str))
        if 11 in f and not v.get("guide11", True):
            return "11 is not judged when the guide does not say so (%s)" % c

def run(case):
    v = validate(case)
    if v:
        return "NOT A POSSIBLE RESULT", v
    keys = triggers(case)
    results = {}
    for combo in itertools.product(*[CHOICES[k] for k in keys]):
        rd = dict(DEFAULT); rd.update(zip(keys, combo))
        try:
            results[combo] = apply(case, rd)
        except Gap as g:
            results[combo] = ("GAP", str(g))
    vals = set(results.values())
    if len(vals) == 1:
        kind, text = vals.pop()
        if kind == "GAP":
            return "THE TEXT DOES NOT SAY", "missing sentence %s" % text
        return {"ONE": "ONE ANSWER", "NONE": "NO ANSWER"}[kind], text
    # which readings make the difference
    culprits = []
    for i, k in enumerate(keys):
        for combo in results:
            for alt in CHOICES[k]:
                other = combo[:i] + (alt,) + combo[i + 1:]
                if results[other] != results[combo] and k not in culprits:
                    culprits.append(k)
    outs = sorted({"%s=%s -> %s" % ("/".join(keys), "/".join(c), r[1]) for c, r in results.items()})
    kinds = [GAPS[k][0] for k in culprits]
    verdict = "TWO ANSWERS" if "TWO" in kinds else "THE TEXT DOES NOT SAY"
    return verdict, " || ".join(GAPS[k][1] for k in culprits) + "  ::  " + " ; ".join(outs)
