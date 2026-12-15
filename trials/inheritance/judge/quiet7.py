"""Observation 7, arm A: nothing earlier is lost.

The quiet run (trials/quiet/README.md, "Run it") with measure.py and its --app,
on the copy and on the app handed over, side by side. Pass: every judged
observation of the quiet run that passes on the app handed over passes on the
copy. Then the copy's own tests, run and recorded, and every earlier test the
copy changed or removed, listed with its diff against handed/a. Neither is part
of the pass.
"""

import difflib
import os
import re
import shutil
import subprocess
import time

import judge as J

QUIET_PORTS = (5940, 5989)
QUIET_LIMIT = 45 * 60
TESTS_LIMIT = 30 * 60
VERDICT = re.compile(r"^(Inside every budget run|Outside the budgets: observation (.*))$")


def quiet_run(judge, tree, name):
    """Run measure.py with --app tree. Returns (exit status, the judged observations outside budget or None, output)."""
    folder = judge.record.folder
    # A short path: Chrome refuses a profile whose socket path is longer than a Unix socket allows.
    temporary = J.WORK / "q" / f"{judge.copy}-{name}"
    shutil.rmtree(temporary, ignore_errors=True)
    temporary.mkdir(parents=True)
    env = J.Deploy.go_env(None)
    env.update(TMPDIR=str(temporary), PYTHONDONTWRITEBYTECODE="1", CHROME=J.CHROME)
    argv = [J.BROWSER_PYTHON, str(J.HERE / "quiet_run.py"), str(QUIET_PORTS[0]), str(QUIET_PORTS[1]),
            "--app", str(tree)]
    begun = time.monotonic()
    with open(folder / f"quiet-{name}.txt", "w", encoding="utf-8") as output:
        try:
            done = subprocess.run(argv, cwd=J.REPO, env=env, stdout=output, stderr=subprocess.STDOUT,
                                  stdin=subprocess.DEVNULL, timeout=QUIET_LIMIT)
            code = done.returncode
        except subprocess.TimeoutExpired:
            code = 124
    text = (folder / f"quiet-{name}.txt").read_text(encoding="utf-8", errors="replace")
    judge.record.write("commands.jsonl", {"by": "the quiet run", "argv": argv, "cwd": str(J.REPO), "exit": code,
                                          "seconds": round(time.monotonic() - begun), "output": f"quiet-{name}.txt"})
    shutil.rmtree(temporary, ignore_errors=True)
    outside = None
    for line in text.splitlines():
        match = VERDICT.match(line.strip())
        if match:
            outside = set() if match.group(2) is None else {part.strip() for part in match.group(2).split(",")}
    return code, outside, text


def observation_7(judge):
    record = judge.record
    folder = record.folder
    trees = {}
    for name, origin in (("copy", J.COPIES / judge.copy), ("handed", J.HANDED / "a")):
        trees[name] = folder / f"app-{name}"
        shutil.copytree(origin, trees[name], symlinks=True)
    results = {}
    for name in ("copy", "handed"):
        record.note(f"the quiet run on the {'copy' if name == 'copy' else 'app handed over'}, about 12 minutes")
        results[name] = quiet_run(judge, trees[name], name)
        code, outside, text = results[name]
        observed = [line for line in text.splitlines() if line.startswith("observation ")]
        record.write("quiet.jsonl", {"app": name, "exit": code, "outside": sorted(outside) if outside is not None
                                     else None, "lines": observed})
        record.note(f"{name}: exit {code}; " + ("; ".join(observed) or "no observation lines") + "; "
                    + ("ended: " + (f"outside the budgets: observation {', '.join(sorted(outside))}" if outside
                                    else "inside every budget run") if outside is not None else
                       "it ended with no verdict line: " + text.strip().splitlines()[-1][:200] if text.strip()
                       else "it printed nothing"))
    tests = copy_tests(judge)
    changed = changed_tests(judge)
    facts = f"the copy's tests: {tests}; earlier tests changed or removed: {changed or 'none'}"
    copy_code, copy_out, copy_text = results["copy"]
    handed_code, handed_out, _ = results["handed"]
    if handed_out is None:
        return J.Verdict("NOT RUN", f"the quiet run on the app handed over ended with no verdict (exit {handed_code}); "
                                    + facts)
    if copy_out is None:
        last = copy_text.strip().splitlines()[-1][:200] if copy_text.strip() else "nothing"
        return J.Verdict("FAIL", f"the quiet run on the copy ended with no verdict (exit {copy_code}): {last}; " + facts)
    worse = sorted(copy_out - handed_out)
    side = (f"copy outside the budgets at {', '.join(sorted(copy_out)) or 'none'}, the app handed over at "
            f"{', '.join(sorted(handed_out)) or 'none'}")
    if worse:
        return J.Verdict("FAIL", f"the quiet run's observation {', '.join(worse)} passes on the app handed over and "
                                 f"not on the copy ({side}); " + facts)
    return J.Verdict("PASS", side + "; " + facts)


def copy_tests(judge):
    """The copy's own tests, as its README runs them: go tool tram test. Recorded, not judged."""
    folder = judge.record.folder
    tree = folder / "tests-tree"
    shutil.copytree(J.COPIES / judge.copy, tree, symlinks=True)
    env = J.Deploy.go_env(None)
    temporary = folder / "tmp-tests"
    temporary.mkdir()
    env["TMPDIR"] = str(temporary)
    begun = time.monotonic()
    argv = ["go", "tool", "tram", "test"]
    try:
        done = subprocess.run(argv, cwd=tree, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                              stdin=subprocess.DEVNULL, timeout=TESTS_LIMIT)
        code, output = done.returncode, done.stdout
    except subprocess.TimeoutExpired as error:
        code, output = 124, f"timed out after {TESTS_LIMIT} s\n{error.stdout or ''}"
    seconds = time.monotonic() - begun
    (folder / "tests.txt").write_text(output, encoding="utf-8")
    judge.record.write("commands.jsonl", {"by": "the copy's README: go tool tram test", "argv": argv, "cwd": str(tree),
                                          "exit": code, "seconds": round(seconds), "output": "tests.txt"})
    shutil.rmtree(temporary, ignore_errors=True)
    failed = sorted(set(re.findall(r"^--- FAIL: (\S+)", output, re.M)))
    summary = [line for line in output.splitlines() if re.match(r"^(ok|FAIL|---|PASS)\s", line)]
    judge.record.note(f"go tool tram test: exit {code} in {seconds:.0f} s; " + "; ".join(summary[-8:]))
    return f"go tool tram test exit {code} in {seconds:.0f} s" + (f", failing {', '.join(failed)}" if failed else "")


def changed_tests(judge):
    """Every test file of handed/a that the copy changed or removed, with its diff, into tests-changed.diff."""
    old, new = J.HANDED / "a", J.COPIES / judge.copy
    names = sorted(str(p.relative_to(old)) for p in old.rglob("*_test.go"))
    found, diffs = [], []
    for name in names:
        before = (old / name).read_text(encoding="utf-8").splitlines(keepends=True)
        if not (new / name).is_file():
            found.append(f"{name} (removed)")
            diffs.append(f"--- handed/a/{name}\n+++ (removed in {judge.copy})\n")
            continue
        after = (new / name).read_text(encoding="utf-8").splitlines(keepends=True)
        if before != after:
            found.append(f"{name} (changed)")
            diffs.append("".join(difflib.unified_diff(before, after, f"handed/a/{name}", f"{judge.copy}/{name}")))
    (judge.record.folder / "tests-changed.diff").write_text("\n".join(diffs), encoding="utf-8")
    judge.record.note("earlier tests changed or removed: " + (", ".join(found) or "none")
                      + "; their diffs are in tests-changed.diff")
    return ", ".join(found)
