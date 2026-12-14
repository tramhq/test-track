"""How long the second of two saves waited at its begin, read from statement logs that judge.py left.

Run from the root of this repository. It only reads.

    python3 -B trials/invite/waits.py
    python3 -B trials/invite/waits.py a=/path/to/session-NNN b=/path/to/session-NNN

Each argument is a copy's letter and the scratch folder of one whole session of that copy. With no
argument it reads the four folders in LATEST, which are the latest whole session of each copy on
14 December 2026: the --scratch of the command that ran it, and the number out/ledger.tsv gave it.

For observation 2 and for observation 3 it reads the two statement logs of the copy's own run, one
log for each server process: run-NN-observation-N/statements-0.tsv and statements-1.tsv. A session
runs its first control on observation 2 before the copy, so of the two folders for observation 2
the copy's is the later one. A line of a log is the machine's clock in nanoseconds, a kind and the
statement, as ../quiet/counted.go writes them before a statement goes to the driver.

A request's begin is a begin line that comes straight after a session lookup in the same log. A
pair is one such begin in each log, stamped under 100 ms apart, which is the plan's rule for a pair
that crossed. A begin with no such partner belongs to no pair: a manager making or replacing a link
sends one request and nothing else is in flight. For every pair the program takes the begin that is
stamped second and gives the time from it to the next line of the same log. With Tram's setting a
transaction takes the write lock as it begins, so that is where a second writer waits.

It prints, for each copy and observation, how many pairs it counted and the smallest, the median and
the largest of those times, then how many of them fell under 0.1 ms, under 2 ms and above, what the
next line was, how far apart the two begins were, how many request begins were outside every pair,
and every file it read.
"""
import statistics
import sys
from collections import Counter
from pathlib import Path

LATEST = {
    "a": "/home/user/judge/scratch/a1/session-059",
    "b": "/home/user/judge/scratch/a1/session-060",
    "c": "/home/user/judge/scratch/a2/session-069",
    "d": "/home/user/judge/scratch/a2/session-081",
}
SESSION_LOOKUP = "FROM _tram_auth_sessions s LEFT JOIN _tram_auth_accounts a"
CROSSED_NS = 100_000_000
READ = []


def lines_of(log):
    READ.append(log)
    rows = []
    for line in log.read_text(encoding="utf-8").splitlines():
        stamp, kind, text = line.split("\t", 2)
        rows.append((int(stamp), kind, text))
    return rows


def request_begins(rows):
    """Where in a log a request began a transaction: the index of each begin straight after a session lookup."""
    return [index for index, (_, kind, _) in enumerate(rows)
            if kind == "begin" and index > 0 and SESSION_LOOKUP in rows[index - 1][2]]


def the_copys_run(session, observation):
    """The folder of the copy's own run of an observation. The first control ran observation 2 before the copy."""
    folders = sorted(session.glob(f"run-[0-9][0-9]-observation-{observation}"))
    wanted = 2 if observation == 2 else 1
    if len(folders) != wanted:
        raise SystemExit(f"{session} holds {len(folders)} runs of observation {observation}, not {wanted}: "
                         "this is not a whole session")
    return folders[-1]


def waits(folder):
    logs = [lines_of(folder / f"statements-{process}.tsv") for process in (0, 1)]
    begins = [request_begins(rows) for rows in logs]
    found, gaps, nexts, paired = [], [], Counter(), [set(), set()]
    for one in begins[1]:
        stamp = logs[1][one][0]
        partners = [zero for zero in begins[0] if abs(logs[0][zero][0] - stamp) < CROSSED_NS]
        if not partners:
            continue
        if len(partners) > 1 or partners[0] in paired[0]:
            raise SystemExit(f"{folder}: a begin of process 1 at {stamp} has more than one partner in process 0")
        zero = partners[0]
        paired[0].add(zero)
        paired[1].add(one)
        process, index = (0, zero) if logs[0][zero][0] > stamp else (1, one)
        if index + 1 == len(logs[process]):
            raise SystemExit(f"{folder}: process {process} logged nothing after its begin at {logs[process][index][0]}")
        after = logs[process][index + 1]
        found.append(after[0] - logs[process][index][0])
        gaps.append(abs(logs[0][zero][0] - stamp))
        nexts[f"{after[1]} {after[2][:60]}".strip()] += 1
    alone = sum(len(begins[process]) - len(paired[process]) for process in (0, 1))
    return found, gaps, nexts, alone


def three(times):
    """The smallest, the median and the largest of some times in nanoseconds, in milliseconds."""
    return " ".join(f"{label} {value / 1e6:.3f} ms" for label, value in (
        ("smallest", min(times)), ("median", statistics.median(times)), ("largest", max(times))))


def main():
    sessions = dict(argument.split("=", 1) for argument in sys.argv[1:]) or LATEST
    print("The time from the begin that is stamped second, in each pair, to the next line of the same process.")
    for copy, session in sessions.items():
        for observation in (2, 3):
            folder = the_copys_run(Path(session), observation)
            found, gaps, nexts, alone = waits(folder)
            if not found:
                print(f"copy {copy} observation {observation}: no pair in {folder}")
                continue
            print(f"copy {copy} observation {observation}: {len(found)} pairs counted, {three(found)}")
            print(f"    of those times, under 0.1 ms: {sum(time < 100_000 for time in found)}; "
                  f"from 0.1 ms to under 2 ms: {sum(100_000 <= time < 2_000_000 for time in found)}; "
                  f"2 ms or more: {sum(time >= 2_000_000 for time in found)}")
            print("    the next line was: " + "; ".join(f"{count} times {text!r}" for text, count in nexts.most_common()))
            print(f"    the two begins of a pair were apart: {three(gaps)}. "
                  f"Request begins outside every pair: {alone}. Read from {folder}")
    print(f"Files read, {len(READ)}:")
    for log in READ:
        print(f"    {log}")


if __name__ == "__main__":
    main()
