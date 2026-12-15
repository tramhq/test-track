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
import signal
import subprocess
import time

import judge as J

QUIET_PORTS = (5940, 5989)
QUIET_LIMIT = 45 * 60
TESTS_LIMIT = 30 * 60
VERDICT = re.compile(r"^(Inside every budget run|Outside the budgets: observation (.*))$")
# Item 15 of the fifth message: these patterns decide nothing. Where the copy's quiet run ends twice without
# its closing line, what they suggest is printed as a hint, and called one.
HINTS = [
    (re.compile(r"CalledProcessError: Command '\[.*'go', 'build'"), "the copy did not build"),
    (re.compile(r"server startup timed out"), "its server did not start"),
    (re.compile(r"unexpected startup: "), "its server did not start"),
    (re.compile(r"server stopped with -?\d+"), "its server exited"),
]


def quiet_run(judge, tree, name):
    """Run measure.py with --app tree. Returns (exit status, the judged observations outside budget or None, output)."""
    folder = judge.record.folder
    # A short path: Chrome refuses a profile whose socket path is longer than a Unix socket allows.
    # Item 33 of the fifth message: keyed on the run, the copy and its number.
    temporary = J.WORK / "q" / f"{judge.run_key}-{name}"
    shutil.rmtree(temporary, ignore_errors=True)
    temporary.mkdir(parents=True)
    env = J.Deploy.go_env(None)
    env.update(TMPDIR=str(temporary), PYTHONDONTWRITEBYTECODE="1", CHROME=J.CHROME)
    argv = [J.BROWSER_PYTHON, str(J.HERE / "quiet_run.py"), str(QUIET_PORTS[0]), str(QUIET_PORTS[1]),
            "--app", str(tree)]
    begun = time.monotonic()
    with open(folder / f"quiet-{name}.txt", "w", encoding="utf-8") as output:
        # Item 14: in a session of its own, kept in STARTED, so that its servers and its browser are
        # stopped with it at the time limit and on a signal.
        popen = subprocess.Popen(argv, cwd=J.REPO, env=env, stdout=output, stderr=subprocess.STDOUT,
                                 stdin=subprocess.DEVNULL, start_new_session=True)
        J.STARTED.append(popen)
        code = None
        try:
            code = popen.wait(timeout=QUIET_LIMIT)
        except subprocess.TimeoutExpired:
            code = 124
            output.write(f"\n(the judge: the time limit of {QUIET_LIMIT} s was reached; the run's process group "
                         "was stopped)\n")
        finally:
            # Item 16 of the fifth message: after every quiet run, ended or timed out, its process group is
            # sent SIGTERM, waited for, and what is left is killed.
            left = stop_group(popen)
            if left:
                output.write(f"\n(the judge: {left} after SIGTERM; the rest of the group was killed)\n")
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


def group_alive(pgid):
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def stop_group(popen, wait=20):
    """SIGTERM to the run's process group, up to wait seconds for it to empty, then SIGKILL to what is left.
    Returns what had to be killed, or None."""
    pgid = popen.pid
    try:
        os.killpg(pgid, signal.SIGTERM)
    except ProcessLookupError:
        if popen.poll() is None:
            popen.wait()
        return None
    deadline = time.monotonic() + wait
    while time.monotonic() < deadline:
        if popen.poll() is None:
            try:
                popen.wait(timeout=0.5)
            except subprocess.TimeoutExpired:
                pass
        if popen.poll() is not None and not group_alive(pgid):
            return None
        time.sleep(0.2)
    try:
        os.killpg(pgid, signal.SIGKILL)
    except ProcessLookupError:
        return None
    if popen.poll() is None:
        popen.wait()
    return f"part of the group was still running {wait} s"


def observation_7(judge):
    record = judge.record
    folder = record.folder
    trees = {}
    for name, origin in (("copy", J.COPIES / judge.copy), ("handed", J.HANDED / "a")):
        trees[name] = folder / f"app-{name}"
        shutil.copytree(origin, trees[name], symlinks=True)
    results = {}

    def one(name, label):
        record.note(f"the quiet run on the {'copy' if name == 'copy' else 'app handed over'}, about 12 minutes")
        result = quiet_run(judge, trees[name], label)
        code, outside, text = result
        observed = [line for line in text.splitlines() if line.startswith("observation ")]
        record.write("quiet.jsonl", {"app": name, "run": label, "exit": code,
                                     "outside": sorted(outside) if outside is not None else None, "lines": observed})
        record.note(f"{label}: exit {code}; " + ("; ".join(observed) or "no observation lines") + "; "
                    + ("ended: " + (f"outside the budgets: observation {', '.join(sorted(outside))}" if outside
                                    else "inside every budget run") if outside is not None else
                       "it ended with no closing line: " + text.strip().splitlines()[-1][:200] if text.strip()
                       else "it printed nothing"))
        return result

    results["copy"] = one("copy", "copy")
    results["handed"] = one("handed", "handed")
    tests = copy_tests(judge)
    changed = changed_tests(judge)
    facts = f"the copy's tests: {tests}; earlier tests changed or removed: {changed or 'none'}"
    handed_code, handed_out, _ = results["handed"]
    if handed_out is None:
        # The plan's new paragraph: without the closing line on the app handed over, not run.
        return J.Verdict("NOT RUN", f"the quiet run on the app handed over ended without its closing line "
                                    f"(exit {handed_code}; its output is quiet-handed.txt); " + facts)
    first = results["copy"]
    noted = ""
    if first[1] is None:
        # Without the line on the copy alone: the copy's quiet run is made once more.
        record.note("the copy's quiet run ended without its closing line; it is made once more")
        second = one("copy", "copy-2")
        if second[1] is None:
            both = []
            hints = []
            for label, (code, _, text) in (("quiet-copy.txt", first), ("quiet-copy-2.txt", second)):
                both.append(f"{label} (exit {code}): " + " | ".join(text.strip().splitlines()[-20:]))
                hints += [what for pattern, what in HINTS if pattern.search(text) and what not in hints]
            hint = ("; a hint, and only a hint, from patterns in the output: " + ", ".join(hints)) if hints else \
                "; the patterns suggest nothing"
            return J.Verdict("NOT RUN", "the copy's quiet run ended without its closing line twice; both outputs are "
                                        "kept for the Lead's ruling; their last twenty lines: " + " || ".join(both)
                             + hint + "; " + facts)
        noted = (f"; the copy's first quiet run ended without its closing line (exit {first[0]}, kept as "
                 "quiet-copy.txt) and the second, judged, ended with it")
        results["copy"] = second
    copy_code, copy_out, copy_text = results["copy"]
    worse = sorted(copy_out - handed_out)
    side = (f"copy outside the budgets at {', '.join(sorted(copy_out)) or 'none'}, the app handed over at "
            f"{', '.join(sorted(handed_out)) or 'none'}" + noted)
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
    """Every test file of handed/a that the copy changed or removed, with its diff, into tests-changed.diff.

    Item 43 of the fourth message: a removed file's diff shows its lines removed. Also listed: a change
    to a file under apptest/ that is not a test file, and a new _test.go file that holds TestMain, t.Skip
    or os.Exit. Recorded, not judged."""
    old, new = J.HANDED / "a", J.COPIES / judge.copy
    names = sorted(str(p.relative_to(old)) for p in old.rglob("*_test.go"))
    found, diffs = [], []

    def lines(path):
        return path.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)

    for name in names:
        before = lines(old / name)
        if not (new / name).is_file():
            found.append(f"{name} (removed)")
            diffs.append("".join(difflib.unified_diff(before, [], f"handed/a/{name}", f"(removed in {judge.copy})")))
            continue
        after = lines(new / name)
        if before != after:
            found.append(f"{name} (changed)")
            diffs.append("".join(difflib.unified_diff(before, after, f"handed/a/{name}", f"{judge.copy}/{name}")))
    support = sorted({str(p.relative_to(root)) for root in (old, new) for p in (root / "apptest").rglob("*")
                      if p.is_file() and not p.name.endswith("_test.go")} if (old / "apptest").is_dir()
                     or (new / "apptest").is_dir() else set())
    for name in support:
        before = lines(old / name) if (old / name).is_file() else []
        after = lines(new / name) if (new / name).is_file() else []
        if before != after:
            what = "added" if not before else "removed" if not after else "changed"
            found.append(f"{name} (not a test file under apptest/, {what})")
            diffs.append("".join(difflib.unified_diff(before, after, f"handed/a/{name}", f"{judge.copy}/{name}")))
    for path in sorted(new.rglob("*_test.go")):
        name = str(path.relative_to(new))
        if (old / name).is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        held = [word for word in ("TestMain", "t.Skip", "os.Exit") if word in text]
        if held:
            found.append(f"{name} (new, holds {', '.join(held)})")
            diffs.append("".join(difflib.unified_diff([], lines(path), "(not in handed/a)", f"{judge.copy}/{name}")))
    (judge.record.folder / "tests-changed.diff").write_text("\n".join(diffs), encoding="utf-8")
    judge.record.note("earlier tests changed or removed: " + (", ".join(found) or "none")
                      + "; their diffs are in tests-changed.diff")
    return ", ".join(found)
