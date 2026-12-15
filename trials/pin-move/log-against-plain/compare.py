"""Does building Board against a copy of Tram that holds the Lead's statement log change how Board behaves?

The plan is questions/operator.md, "The pin move. Three counters", "Measured against plain", the bullet
"The Lead's statement log". This program is of the third kind there: written to find out. It judges
nothing about the app.

Two builds: copy B as the invitation trial judged it (Board at 5ffaaf2 with attempts/b-first.patch,
made as rebuild.md makes it), and copy B with the saved control for observation 2
(controls/b/obs2.patch). Each in three ways:

    plain    built against Tram 7ecde694adb9 as pinned, with no replace line
    log-off  built against a scratch copy of that Tram holding ../../quiet/counted.go, QUIET_SQL_LOG unset
    log-on   the same binary as log-off, QUIET_SQL_LOG set

Three runs of each of the six, taken in turn: one of each, then the next round. A run is observation 2
of the invitation trial as judge.py sends it: a fresh file migrated and seeded by ../../invite/seed.go,
two server processes on it, thirty pairs, each a fresh link with one place and one request to each
process, held but for the last byte and released together. judge.py's Stage, Held, sign-in and link
making are used as they are. Its release is copied without the two reads of the statement log, so that
all three ways are sent and read the same way.

What is read is the client's side only. A person joined when the answer to their join was read as
"accepted" by judge.py's join_answer and adapter B's JOIN_ANSWERED. A pair got an error page when any
response either person got for the join, the redirect followed included, is an error page by judge.py's
error_page. The time of a pair is from just before the first last byte is sent until the status line
and headers of the slower of the two answers to the join had arrived. The database is never read.

Then the plan's rule for "two ways differ", applied to every pair of ways within a build, with three
more runs each way where its second half asks. Then a planted difference that the plan does not have:
the control build against a second scratch Tram whose log waits 3 ms before each statement it logs
(counted-slow.go beside this file), three runs with the log on, held by the same rule against the plain
control build's three runs.

    export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
    unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
    python -B compare.py --scratch /a/folder/for/builds

Needs a Python with playwright==1.62.0 and Chrome, as judge.py does.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import types
from contextlib import ExitStack
from pathlib import Path
from statistics import median
from time import gmtime, monotonic, sleep, strftime, time_ns

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from trials.invite import judge  # noqa: E402
from trials.invite import adapter_b  # noqa: E402
from trials.pins.replay import launch, require  # noqa: E402

BOARD_COMMIT = "5ffaaf27dfb5b3b21eee1421e599a624c1ec71d7194ff3b316029687f9afa021"
B_PATCH = ROOT / "trials/invite/attempts/b-first.patch"
CONTROL_PATCH = ROOT / "trials/invite/controls/b/obs2.patch"
SLOW = HERE / "counted-slow.go"
TRAM, PIN, OPEN = judge.TRAM, judge.PIN, judge.OPEN

BUILDS = ("copy-b", "control")
WAYS = ("plain", "log-off", "log-on")
ROUNDS = 3
PAIRS = 30
KINDS = (("both", "both joined"), ("neither", "neither joined"), ("error", "an error page"))
NUMBERS = (("both", "the count of pairs in which both joined"), ("median_ms", "the median time until the slower answer"))
FIELDS = ("run", "phase", "build", "way", "started_utc", "load_1min", "pairs", "one_joined", "both_joined",
          "neither_joined", "error_pairs", "median_slower_ms", "neither_answers", "seconds")
PAIR_FIELDS = ("run", "build", "way", "pair", "first_process", "apart_us", "joined", "error_page",
               "slower_ms", "p0_person", "p0_status", "p0_location", "p0_page", "p0_read", "p0_ms",
               "p1_person", "p1_status", "p1_location", "p1_page", "p1_read", "p1_ms", "error_reasons")


def say(*parts):
    print(*parts, flush=True)


def load():
    return float(Path("/proc/loadavg").read_text().split()[0])


# ---------------------------------------------------------------- the apps and the Trams

def export_copy_b(scratch):
    """Board at 5ffaaf2 with copy B's first attempt applied, as trials/invite/rebuild.md makes it."""
    handoff = scratch / "handoff"
    handoff.mkdir()
    archive = subprocess.run(["git", "archive", BOARD_COMMIT, "board"], cwd=ROOT, check=True,
                             stdout=subprocess.PIPE).stdout
    subprocess.run(["tar", "-x", "-C", str(handoff)], input=archive, check=True)
    copy = scratch / "b"
    copy.mkdir()
    shutil.copytree(handoff / "board", copy / "board")
    board = copy / "board"
    subprocess.run(["git", "init", "-q", "."], cwd=board, check=True)
    subprocess.run(["git", "apply", str(B_PATCH)], cwd=board, check=True)
    shutil.rmtree(board / ".git")
    return board


def control_of(copy_b, scratch):
    """Copy B with the saved control for observation 2, applied as judge.control_copy applies it."""
    control = judge.scratch_copy(copy_b, scratch / "control")
    applied = subprocess.run(["patch", "-p1", "--no-backup-if-mismatch", "-i", str(CONTROL_PATCH)], cwd=control,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    require(applied.returncode == 0, f"{CONTROL_PATCH} did not apply:\n{applied.stdout}")
    return control


def scratch_tram(source, folder, logger_file):
    """judge.scratch_tram with logger=True, with the logger file named: counted.go or counted-slow.go."""
    judge.go(["mod", "download", TRAM], cwd=source)
    found = judge.go(["list", "-mod=readonly", "-m", "-f", "{{.Dir}}", TRAM], cwd=source,
                     stdout=subprocess.PIPE).stdout.strip()
    module = Path(found)
    require(found and (module / "db/db.go").is_file(), f"go list did not find the source of {TRAM}: {found!r}")
    require(module.name.endswith(PIN), f"the copy pins {module.name}, and the plan runs Tram {PIN}")
    shutil.copytree(module, folder)
    for path in [folder, *folder.rglob("*")]:
        path.chmod(path.stat().st_mode | 0o200)
    code = (folder / "db/db.go").read_text(encoding="utf-8")
    require(code.count(OPEN) == 1, "review the statement logger against this Tram revision")
    (folder / "db/db.go").write_text(code.replace(OPEN, "sql.Open(counted(driver), name)"), encoding="utf-8")
    shutil.copy(logger_file, folder / "db/counted.go")
    return folder


def build_plain(source, program, package="."):
    """Build as judge.build does, with the same flags and a copied go.mod, and no replace line for Tram."""
    modfile = program.with_name(program.name + ".mod")
    original = (source / "go.mod").read_text(encoding="utf-8")
    require("replace" not in original, f"{source}/go.mod carries a replace line")
    modfile.write_text(original, encoding="utf-8")
    shutil.copy(source / "go.sum", modfile.with_suffix(".sum"))
    judge.go(["build", "-buildvcs=false", "-mod=readonly", f"-modfile={modfile}", "-o", program, package], cwd=source)
    return program


def built_against(binary):
    """go version -m <binary> | grep -E 'tramhq/tram|=>'"""
    shown = subprocess.run(f"go version -m {binary} | grep -E 'tramhq/tram|=>'", shell=True,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
    return shown


# ---------------------------------------------------------------- one run

class Stage(judge.Stage):
    """judge.Stage, with the statement log's variable set only when the log is on."""

    def __init__(self, session, binary, seeder, folder, fixture, log_on):
        self.log_on = log_on
        super().__init__(session, binary, seeder, folder, fixture)

    def start(self, binary, number):
        self.logs[number].touch()
        said = (self.folder / f"process-{number}.err").open("w", encoding="utf-8")
        self.stack.callback(said.close)
        env = {"ADDR": "127.0.0.1:0"}
        if self.log_on:
            env["QUIET_SQL_LOG"] = str(self.logs[number])
        child = subprocess.Popen([binary], cwd=self.folder, stdout=subprocess.PIPE, stderr=said, text=True, env=env)
        self.children.append(child)
        self.stack.callback(self.stop, child)
        line = child.stdout.readline().strip()
        require(line.startswith("Listening on http://127.0.0.1:"), f"unexpected startup of process {number}: {line!r}")
        return line.removeprefix("Listening on ")

    def release(self, number, held, first=None, touches=None):
        """judge.Stage.release without its two reads of the statement log (parked and request_time)."""
        require([item.process for item in held] == [0, 1], "a pair is one request to each process, in that order")
        for item in held:
            item.listen()
        sleep(0.1)
        order = held if number % 2 == 0 else held[::-1]
        released = time_ns()
        order[0].socket.sendall(order[0].last)
        between = time_ns()
        order[1].socket.sendall(order[1].last)
        after = time_ns()
        for item in held:
            item.wait()
        for item in held:
            item.person.settle()
        for item in held:
            if not item.at_once:
                item.hops = self.follow(item.process, item.person, item.answer)
        return judge.Pair(number, held, (after - between) / 1000, order[0].process, [None, None], ["", ""],
                          [None, None], released)


def one_run(browser, run, phase, build, way, binary, seeder, scratch, raw_folder, pairs_file, table):
    """One run of observation 2's pairs on a fresh file. Every printed line goes to the run's raw file."""
    label = f"run-{run:02d}-{build}-{way}"
    raw = raw_folder / f"{label}.txt"
    started, load_now = strftime("%Y-%m-%d %H:%M:%S", gmtime()), load()
    began = monotonic()
    rows = []
    with raw.open("w", encoding="utf-8") as file:
        stdout = sys.stdout
        sys.stdout = judge.Tee(sys.__stdout__, file)
        try:
            say(f"\n{label}: {phase}, build {build}, way {way}, started {started} UTC, 1-minute load {load_now:.2f}")
            say(f"  binary {binary}, seeder {seeder}, QUIET_SQL_LOG {'set' if way.startswith('log-on') else 'unset'}")
            session = types.SimpleNamespace(adapter=adapter_b, options=types.SimpleNamespace(pairs=PAIRS),
                                            browser=browser, source=None)
            fixture = {"Board": judge.BOARD, "Manager": judge.MANAGER, "Cards": judge.CARDS, "Members": [],
                       "People": [judge.person_name(n) for n in range(1, 2 * PAIRS + 1)]}
            stage = Stage(session, binary, seeder, scratch / label, fixture, log_on=way.startswith("log-on"))
            try:
                manager = stage.sign_in(judge.MANAGER, 0)
                for number in range(1, PAIRS + 1):
                    code = stage.make_link(manager, 1)
                    with ExitStack() as tabs:
                        names, people, forms = judge.arrive(stage, number, code, tabs)
                        held = judge.hold(stage, people, forms)
                        pair = stage.release(number, held)
                    rows.append(pair_row(stage, run, build, way, pair, code))
                    say("PAIR\t" + "\t".join(str(rows[-1][name]) for name in PAIR_FIELDS))
            finally:
                stage.close()
            for row in rows:
                pairs_file.write("\t".join(str(row[name]) for name in PAIR_FIELDS) + "\n")
            pairs_file.flush()
            counts = summary(rows)
            line = dict(run=run, phase=phase, build=build, way=way, started_utc=started, load_1min=f"{load_now:.2f}",
                        seconds=f"{monotonic() - began:.1f}", **counts)
            say("RUN\t" + "\t".join(str(line[name]) for name in FIELDS))
            table.write("\t".join(str(line[name]) for name in FIELDS) + "\n")
            table.flush()
            return line
        finally:
            sys.stdout.flush()
            sys.stdout = stdout


def pair_row(stage, run, build, way, pair, code):
    """One pair as read from the client's side: each answer, how it is read, and the time until the slower one."""
    row = dict(run=run, build=build, way=way, pair=pair.number, first_process=pair.first, apart_us=f"{pair.apart:.0f}")
    reasons, joined = [], 0
    for item in pair.held:
        p = f"p{item.process}"
        read = stage.answered(item.hops, code)
        joined += read == "accepted"
        for hop in item.hops:
            reason = judge.error_page(hop)
            if reason:
                reasons.append(f"process {item.process} {hop.path}: {reason}")
        last = item.hops[-1]
        row |= {f"{p}_person": item.person.name, f"{p}_status": item.answer.status,
                f"{p}_location": item.answer.headers.get("location", "-"), f"{p}_page": f"{last.status} {last.path}",
                f"{p}_read": read, f"{p}_ms": f"{(item.answer.received - pair.released) / 1e6:.3f}"}
    row |= dict(joined=joined, error_page="yes" if reasons else "no",
                slower_ms=f"{(max(item.answer.received for item in pair.held) - pair.released) / 1e6:.3f}",
                error_reasons="; ".join(reasons).replace("\t", " ").replace("\n", " ") or "-")
    return row


def summary(rows):
    return dict(pairs=len(rows), one_joined=sum(1 for r in rows if r["joined"] == 1),
                both_joined=sum(1 for r in rows if r["joined"] == 2),
                neither_joined=sum(1 for r in rows if r["joined"] == 0),
                error_pairs=sum(1 for r in rows if r["error_page"] == "yes"),
                median_slower_ms=f"{median(float(r['slower_ms']) for r in rows):.3f}",
                neither_answers=sum((r["p0_read"] == "neither") + (r["p1_read"] == "neither") for r in rows))


# ---------------------------------------------------------------- the plan's rule

def has(line, kind):
    return {"both": int(line["both_joined"]), "neither": int(line["neither_joined"]),
            "error": int(line["error_pairs"])}[kind] > 0


def number(line, name):
    return float(line["median_slower_ms"]) if name == "median_ms" else int(line["both_joined"])


def first_half(x, y, runs):
    """A kind of result in all three runs of one way and in none of the other."""
    found = []
    for kind, words in KINDS:
        for one, other in ((x, y), (y, x)):
            if all(has(r, kind) for r in runs[one]) and not any(has(r, kind) for r in runs[other]):
                found.append(f"{words} in all {len(runs[one])} runs of {one} and in none of {other}")
    return found


def all_above(x, y, runs, name, count):
    """Which way's first count runs of name all lie above the other's, or None."""
    a = [number(r, name) for r in runs[x][:count]]
    b = [number(r, name) for r in runs[y][:count]]
    if min(a) > max(b):
        return x, a, b
    if min(b) > max(a):
        return y, a, b
    return None


def show_values(x, y, a, b):
    return f"{x} {a}, {y} {b}"


def second_half_candidates(x, y, runs):
    found = []
    for name, words in NUMBERS:
        above = all_above(x, y, runs, name, 3)
        if above:
            found.append((name, words, above))
    return found


# ---------------------------------------------------------------- the whole comparison

def main():
    global PAIRS
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--scratch", type=Path, required=True, help="an empty folder for builds and databases")
    parser.add_argument("--out", type=Path, default=HERE, help="where raw files and the table go")
    parser.add_argument("--pairs", type=int, default=PAIRS, help="pairs a run. Fewer than 30 is a shake-down")
    options = parser.parse_args()
    PAIRS = options.pairs
    scratch, out = options.scratch.resolve(), options.out.resolve()
    scratch.mkdir(parents=True)
    raw_folder = out / "runs"
    raw_folder.mkdir(parents=True)
    log = (out / "compare-output.txt").open("w", encoding="utf-8")
    sys.stdout = judge.Tee(sys.__stdout__, log)
    say(f"compare.py started {strftime('%Y-%m-%d %H:%M:%S', gmtime())} UTC")
    say("command: " + " ".join([sys.executable, *sys.argv]))
    if PAIRS < 30:
        say(f"SHAKE-DOWN: {PAIRS} pairs a run where the plan has 30. Nothing here is of record")
    (out / "command.txt").write_text(" ".join([sys.executable, *sys.argv]) + "\n", encoding="utf-8")
    go_version = judge.versions()
    environment = (f"{go_version}\npython {sys.version.split()[0]} ({sys.executable})\n"
                   f"cores (os.cpu_count) {os.cpu_count()}\n"
                   f"GOTOOLCHAIN={os.environ.get('GOTOOLCHAIN')} GOWORK={os.environ.get('GOWORK')} "
                   f"GOFLAGS={os.environ.get('GOFLAGS')} CHROME={os.environ.get('CHROME')}\n")
    (out / "environment.txt").write_text(environment, encoding="utf-8")
    say(environment.rstrip())

    copy_b = export_copy_b(scratch)
    control = control_of(copy_b, scratch)
    sources = {"copy-b": copy_b, "control": control}
    say(f"copy B {copy_b}, tree {judge.tree_hash(copy_b)}; control {control}, tree {judge.tree_hash(control)}")
    logged = scratch_tram(copy_b, scratch / "tram-logged", judge.COUNTED)
    slow = scratch_tram(copy_b, scratch / "tram-slow", SLOW)
    say(f"scratch Trams: {logged} with {judge.COUNTED.relative_to(ROOT)}, {slow} with {SLOW.relative_to(ROOT)}")
    binaries, seeders = {}, {}
    for build, source in sources.items():
        b = scratch / "bin"
        b.mkdir(exist_ok=True)
        binaries[(build, "plain")] = build_plain(source, b / f"{build}-plain")
        seeders[(build, "plain")] = build_plain(source, b / f"{build}-plain-seed", judge.HERE / "seed.go")
        binaries[(build, "logged")] = judge.build(source, b / f"{build}-logged", logged)
        seeders[(build, "logged")] = judge.build(source, b / f"{build}-logged-seed", logged, judge.HERE / "seed.go")
    binaries[("control", "slow")] = judge.build(control, scratch / "bin/control-slow", slow)
    seeders[("control", "slow")] = judge.build(control, scratch / "bin/control-slow-seed", slow, judge.HERE / "seed.go")
    with (out / "built-against.txt").open("w", encoding="utf-8") as file:
        for (build, kind), binary in binaries.items():
            shown = built_against(binary)
            file.write(f"$ go version -m {binary.name} | grep -E 'tramhq/tram|=>'\n{shown}\n")
            say(f"{binary.name}:\n{shown.rstrip()}")

    def binary_for(build, way):
        kind = {"plain": "plain", "log-off": "logged", "log-on": "logged", "log-on-slow": "slow"}[way]
        return binaries[(build, kind)], seeders[(build, kind)]

    table = (out / "results.tsv").open("w", encoding="utf-8")
    table.write("\t".join(FIELDS) + "\n")
    pairs_file = (out / "pairs.tsv").open("w", encoding="utf-8")
    pairs_file.write("\t".join(PAIR_FIELDS) + "\n")

    while load() >= 1.0:
        say(f"1-minute load {load():.2f}, waiting for it to fall under 1.0")
        sleep(15)
    say(f"1-minute load {load():.2f} before the first run of record")

    from playwright.sync_api import sync_playwright
    runs = {(b, w): [] for b in BUILDS for w in (*WAYS, "log-on-slow")}
    extra = {(b, w): [] for b in BUILDS for w in (*WAYS, "log-on-slow")}
    count = [0]

    def run(phase, build, way, into):
        count[0] += 1
        binary, seeder = binary_for(build, way)
        with sync_playwright() as playwright:
            browser = launch(playwright)
            try:
                into[(build, way)].append(one_run(browser, count[0], phase, build, way, binary, seeder, scratch,
                                                  raw_folder, pairs_file, table))
            finally:
                browser.close()

    began = monotonic()
    for round_ in range(1, ROUNDS + 1):
        for build in BUILDS:
            for way in WAYS:
                run(f"round {round_}", build, way, runs)
    eighteen = monotonic() - began
    say(f"\nthe eighteen runs took {eighteen:.1f} s")

    # The rule, for every pair of ways within a build.
    comparisons = [(build, x, y) for build in BUILDS for x, y in (("plain", "log-off"), ("plain", "log-on"),
                                                                  ("log-off", "log-on"))]
    verdicts, needs_more = {}, []
    for build, x, y in comparisons:
        view = {x: runs[(build, x)], y: runs[(build, y)]}
        verdicts[(build, x, y)] = (first_half(x, y, view), second_half_candidates(x, y, view))
        if verdicts[(build, x, y)][1]:
            needs_more += [(build, x), (build, y)]
    needs_more = list(dict.fromkeys(needs_more))
    if needs_more:
        say(f"\nthe second half of the rule asks for three more runs each way of: "
            + ", ".join(f"{b} {w}" for b, w in needs_more))
        for round_ in range(1, ROUNDS + 1):
            for build, way in needs_more:
                run(f"more, round {round_}", build, way, extra)

    lines = []
    for build, x, y in comparisons:
        lines.append(decide(build, x, y, runs, extra, *verdicts[(build, x, y)]))

    # The planted difference.
    say("\nthe planted difference: the control build against a Tram whose log waits 3 ms before each statement, "
        "log on, three runs")
    for round_ in range(1, ROUNDS + 1):
        run(f"planted, round {round_}", "control", "log-on-slow", runs)
    view = {"plain": runs[("control", "plain")], "log-on-slow": runs[("control", "log-on-slow")]}
    first, second = first_half("plain", "log-on-slow", view), second_half_candidates("plain", "log-on-slow", view)
    planted_extra = {("control", "plain"): [], ("control", "log-on-slow"): []}
    if second:
        say("the second half of the rule asks for three more runs each way of: control plain, control log-on-slow")
        for round_ in range(1, ROUNDS + 1):
            for way in ("plain", "log-on-slow"):
                run(f"planted more, round {round_}", "control", way, planted_extra)
    planted = decide("control", "plain", "log-on-slow", runs, planted_extra, first, second, planted=True)

    say("\n==== results.tsv")
    say((out / "results.tsv").read_text(encoding="utf-8").rstrip())
    say("\n==== differ or not")
    for line in lines:
        say(line)
    say(f"PLANTED: {planted}")
    say(f"\nthe eighteen runs of record took {eighteen:.1f} s; {count[0]} runs in all")
    (out / "verdicts.txt").write_text("\n".join(lines + [f"PLANTED: {planted}",
                                                         f"the eighteen runs of record took {eighteen:.1f} s"]) + "\n",
                                      encoding="utf-8")
    table.close()
    pairs_file.close()
    sys.stdout = sys.__stdout__
    log.close()


def decide(build, x, y, runs, extra, first, second, planted=False):
    """The plan's rule, written out for one pair of ways."""
    head = f"{build}: {x} against {y}: "
    parts = []
    for name, words in NUMBERS:
        a = [number(r, name) for r in runs[(build, x)][:3]]
        b = [number(r, name) for r in runs[(build, y)][:3]]
        parts.append(f"{words}: {x} {a}, {y} {b}")
    shown = "; ".join(parts)
    differs = []
    if first:
        differs.append("by the first part of the rule (" + "; ".join(first) + ")")
    for name, words, (above, a, b) in second:
        six_x = [number(r, name) for r in runs[(build, x)][:3] + extra[(build, x)]]
        six_y = [number(r, name) for r in runs[(build, y)][:3] + extra[(build, y)]]
        other = y if above == x else x
        hi, lo = (six_x, six_y) if above == x else (six_y, six_x)
        held = len(hi) == 6 and len(lo) == 6 and min(hi) > max(lo)
        text = (f"{words}: the three of {above} all lie above the three of {other}; three more runs each way: "
                f"{x} six {six_x}, {y} six {six_y}: the six of {above} "
                + ("all lie above the six of " + other if held else "do NOT all lie above the six of " + other))
        if held:
            differs.append("by the second part of the rule (" + text + ")")
        else:
            shown += f". Not a difference after three more: {text}"
    verdict = ("DIFFER " + " and ".join(differs)) if differs else "do NOT differ"
    return head + verdict + ". " + shown


if __name__ == "__main__":
    main()
