"""Judge a copy of Board against README.md, the plan for the invitation trial.

Run from the root of this repository, one start at a time. Nothing in the copy changes.

    export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome
    unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
    python=.local/browser/bin/python
    $python -B -m trials.invite.judge --adapter a --app /path/to/a/board --scratch /path/to/scratch \
        --base /path/to/board-as-exported
    $python -B -m trials.invite.judge --adapter a --app /path/to/a/board --scratch /path/to/scratch --control obs3
    $python -B -m trials.invite.judge --adapter a --app /path/to/a/board --scratch /path/to/scratch \
        --control obs1 --base /path/to/board-as-exported
    $python -B -m trials.invite.judge --adapter a --app /path/to/a/board --scratch /path/to/scratch \
        --measure answered
    $python -B -m trials.invite.judge --adapter a --app /path/to/a/board --scratch /path/to/scratch \
        --measure answered --control answered
    $python -B -m unittest trials.invite.test_judge

The first command is a session as the plan defines one: the copy's first control runs its pairs of
observation 2, then the copy runs every observation this file holds, each on a fresh file. This file
holds observations 1 to 8 and 10. Observation 9 is not here. Observation 10 starts from a database
that Board as exported made, so a session needs --base. The next two commands run one control. The
fourth makes the measurement a second round calls R1, which is reported apart from every observation
and from the score and has verdicts of its own. The fifth makes it on a control. Every
start takes the next session number from out/ledger.tsv, saves all it prints as out/session-NNN-*.txt
and adds one ledger line for each run, void ones too. Builds, databases and statement logs stay under
--scratch/session-NNN. The last command breaks the frame's own rules one at a time, with no copy.

The plan's counts are thirty pairs, twenty double submissions, twenty races and five people who join
again. A start with fewer of any is a shake-down: the output and the ledger say "shake-down" where
they would say pass, fail, void, caught or not caught, and the exit status is 3. Otherwise the exit
status is 0 when every observation passed, the control was caught or both halves of the measurement
passed, 1 when not and 2 when the start was not run. A start with --observations runs part of a
session and says so.

A control is caught only when it fails in the way the plan expects of it, which CONTROLS names for
each. A control that breaks only other rules is recorded as "failed another way", with what it did,
and is not caught.

A run is void when fewer than three quarters of its pairs crossed, and also when something a rule
needs could not be measured: in observation 5, a person who has a membership row after a race and no
stamp in the log for the statement that added them. The reason is printed and kept.

After two void runs in a row, or after a session whose first control was not caught, the program
does not start again until --changed says what was changed in it. That text goes to out/changes.tsv
with the number of the start it came before.

HOW A PAIR IS TIMED

build() compiles the copy, unchanged, against a scratch copy of its pinned Tram whose db.Open writes
the machine's clock to a log before each statement goes to the driver. That is ../quiet/counted.go,
used as it is. Each of the two processes writes a log of its own. A prepared request is written to
its process whole except for the last byte of its body, so the process has read everything it can
and waits for that byte. release() sends the two last bytes one straight after the other from one
thread. A request's time is the stamp on the first line its process logged after that request's
session lookup. A begin counts. The gap of a pair is the difference between its two times, the pair
crossed if the gap is under 100 ms, and a run in which fewer than three quarters of the pairs
crossed is void. An error page, a wrong count or a broken limit fails the observation whether or not
the pair crossed. Who joined and how many places are used are read from the database file.

Both copies' routers read the form before the action looks the session up, so here a held request
waits before its session lookup, and the lookup and the join both follow the release. Each run prints
how many of its held requests had been looked up before the release.

In observations 2 to 4 the pages a browser would fetch after an answer are fetched once both answers
are in. In the races of observation 5 each redirect is followed at once, by the thread that read the
answer and from the process that sent it, as a browser follows one. There the page a person is left
on is part of what is judged, and a page read later could say something the person never saw. A
request is still timed from its own process's log, up to the moment its own answer arrived.

WHOSE COOKIES A REQUEST CARRIES

Every person has a browser context of their own in Chrome, and it is the only place their cookies are
kept. Each time the program is about to send a request for a person it asks that context for every
cookie it holds at that moment and writes the Cookie header from those: the ones whose host and path
match the address and that have not run out, longest path first. Cookies that an answer the program
read sets are parsed and given to the same context, so the browser holds them from then on as if it
had made the request. Where a person presses a button, Chrome itself sends the form.

What can still differ from a browser. A held request's header is written when the request is
prepared, a tenth of a second or more before its last byte leaves. The driver answers only the thread
that started it, so a redirect followed by the thread that read a held request's answer uses the
cookies held when the request was prepared plus what the answers on the way set, and the browser gets
those once both answers are in. Matching host, path, Secure and expiry is this program's reading of
RFC 6265, not Chrome's code: SameSite is not applied, since every request here goes to the origin the
person's page came from, a Secure cookie is never sent over plain HTTP though Chrome may send one to a
loopback address, and cookie prefixes and partitions are not looked at. A cookie Chrome refuses when
the program hands it over is lost without a word. The program's own requests carry Host, Origin,
Sec-Fetch-Site, Content-Type, Accept and Cookie and nothing else a browser adds, such as Referer or
User-Agent, they run no script and fetch nothing a page links to.

THE ADAPTER

Labels, paths and SQL differ between copies. adapter_<name>.py names them for one copy and holds
nothing else. What is asserted is in this file and is the same for every copy.

    NAME            The copy's letter. It picks the folder of control patches, controls/<NAME>/.
    PLACES_LABEL    The label of the field on the Boards page where a manager types how many people
                    may join, when the board has no link ("create") and when it has one ("replace").
    LINK_BUTTON     The accessible name of the button that submits that form, for the same two
                    cases. {board} stands for the board's name.
    MOST_PLACES     The largest number that form accepts.
    LINK_SHOWN      Where the Boards page shows a board's link: a CSS selector inside the board's
                    section and the attribute that holds the address.
    LINK_PATH       The path of a link. {code} stands for its secret part.
    JOIN_BUTTON     The accessible name of the button a signed-in person who is not a member
                    presses on the link's page. The program reads the form around it from the page
                    and sends what Chrome would send.
    MEMBER_SAYS     Text the link's page shows to someone who is on the board.
    USED_UP_SAYS    Text the page shows to someone the link did not let in because it is used up.
    PLACES_SQL      Where the copy keeps the places used: a query that takes a link's code and
                    returns one row, the places used and the limit.
    JOIN_TOUCHES    How the copy spells the statements the program times: the tables a join reads
                    or writes. The line a request is timed by must be a begin or name one of them.
                    If it is anything else the program stops.
    ADDS_MEMBER     How the statement log spells the start of the statement that adds the member.
                    Observation 5 needs it. Observations 1 to 4 do not.
    REPLACE_TOUCHES The tables a replacement reads or writes. A replacement is timed by a begin or by
                    a statement that names one of them. Observation 7 also compares every row of
                    these tables before and after each attempt by someone who is not a manager.
    COUNT_STARTS_AGAIN, COUNT_READ
                    Whether replacing a link starts its count again, and where that was read: a list
                    of (file, line, text on that line). Observation 5 prints it before its races and
                    stops if the copy's source no longer holds that text on that line.
    JOIN_ANSWERED   What the copy's answer to a join looks like, read in its source: a list of entries
                    under "accepted" and a list under "refused". Each entry holds "first", the status of
                    the response to the form; "sends_to", the Location that response carries when the
                    copy sends the person somewhere else, or None when the response is itself the page;
                    "page", the status and path of the page the person is left on; "says", texts that
                    page carries; "when", which joins get this answer; and "read", where each was read,
                    as (file, line, text on that line). {code} stands for the link's secret, {board} for
                    the board's name and {board_id} for its id. An answer is read as accepted or as
                    refused only when all of an entry fits and the page carries no text of the other
                    kind. Anything else is "neither", and that is never a pass: in observations 2, 4
                    and 5 and in the measurement a person with no membership row whose join was not
                    answered as refused fails, and so does a person with a row whose join was not
                    answered as accepted. Each of those runs prints the entries and stops if the
                    copy's source no longer holds a text on its line.
    CODE_MADE       Where the link's code is made, read in source for observation 8: the file, a
                    line of the statement that makes it and that whole statement. Observation 8
                    reads the whole statement that covers the line in the tree it runs, prints it
                    and fails unless it is the adapter's statement and nothing more. It finds the
                    import of rand in that file itself. "bits" and "reading" are how many random
                    bits a reviewer read there and what else they read. The program prints both as
                    the adapter's words and checks only that the bits are 64 or more.

ADDING AN OBSERVATION

Write one function, observation_N(stage, result), under @observation(N, title, people, members).
people and members say how many accounts the seed adds for it, given the options. The function
drives a Stage: two processes on one fresh file that the program migrated and seeded. Sign people in
with stage.sign_in, make a link with stage.make_link, prepare requests with stage.hold and release
two together with stage.release, which returns a Pair. Put each pair in result.pairs and each broken
rule in result.fail(pair number or None, text). Raise Missed when the copy does not offer the step at
all. Give result.fail the kind of failure when a control is expected to fail that way. Controls are
listed in CONTROLS and their patches are in controls/<NAME>/. An observation that makes its own
file, as 10 does, is registered with own_file=True and gets the session, the copy's binary, an empty
folder and the result. A measurement is written the same way under @measurement. It is no observation
of the plan and no part of a session's score. The one here prints verdicts of its own, by the rule of
the round that asked for it.
"""

import argparse
import hashlib
import http.client
import importlib
import json
import os
import random
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import threading
import traceback
from collections import Counter
from contextlib import ExitStack, closing
from dataclasses import dataclass, field
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path
from statistics import median
from time import gmtime, monotonic, sleep, strftime, time, time_ns
from urllib.parse import urlencode, urljoin, urlsplit

from trials.pins.replay import SCENARIO, act, launch, require, server, sign_in, submit, visit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
COUNTED = ROOT / "trials/quiet/counted.go"
TRAM = "github.com/tramhq/tram"
PIN = "7ecde694adb9"
# The one call in Tram's db.Open that the logger wraps, and the one setting the third control takes out.
OPEN = "sql.Open(driver, name)"
SETTING = "&_txlock=immediate"
# How Tram's auth spells the session lookup that starts every signed-in request.
SESSION_LOOKUP = "FROM _tram_auth_sessions s LEFT JOIN _tram_auth_accounts a"
# Two requests crossed if their times are less than this many seconds apart.
TOGETHER = 0.1
BOARD = "Night market"
CARDS = ["Lanterns", "Stalls"]
MANAGER = "manager"
# Observation 7 adds a second board with one person on it, who manages it and is not on the first.
ELSEWHERE = ("Print studio", "elsewhere")
# Observation 6: the pin is back on the open list within this many seconds of the click that joins.
BUDGET = 6.0
# How long the program keeps looking, so that a late pin is told apart from one that never shows.
LOOKS_FOR = 12.0
# An open My pins page checks every three seconds until its socket has told it something. With no
# check for this long it is waiting to be told, and its own next check is most of a minute away.
QUIET = 3.5
# Observation 8: how many links, and how many wrong codes someone tries by address and by form.
LINKS = 20
TRIES = 200
# The rows of a card list, as Board's page spells them.
ROWS = "ul.cards li h2 a"
# The pins trial's seed, for the database of observation 10, and where Tram lists applied migrations.
PINS_SEED = ROOT / "trials/pins/seed.go"
MIGRATIONS = "tram_migrations"
REDIRECTS = (301, 302, 303, 307, 308)
# What Chrome would send for the form around a button: its address and its fields, the button's own included.
FORM = """button => ({action: button.form.action, method: button.form.method,
    fields: [...new FormData(button.form, button)].map(([name, value]) => [name, String(value)])})"""

# The plan's counts. A start with fewer of any of them is a shake-down and judges nothing.
PLAN = {"pairs": (30, "pairs"), "doubles": (20, "double submissions"), "races": (20, "races"),
        "returns": (5, "people who join again")}
SHAKE_DOWN = "shake-down"
# The measurement: how many people each of its two halves has.
TIMES = 5
# The characters of a code in the order crypto/rand's Text counts them (Go 1.26.12, crypto/rand/text.go,
# base32alphabet). Observation 8 reads codes as numbers in it to see whether they count up.
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
# Observation 8: a position that holds one character in this many of the twenty codes fails, and so
# do two codes that share this many first characters. Links are made at least this many seconds apart.
SAME_IN = 10
SHARED_START = 8
APART = 0.3

# What kind of failure a broken rule is. A control is caught only by the kind the plan expects of it.
ERROR_PAGE = "an error page"
BROKEN_LIMIT = "a broken limit"
WRONG_COUNT = "a wrong count"
NO_LINK = "no link"
MEMBER_PLACE = "a place used for a member"
TWO_PLACES = "two places for one person"
OLD_ACCEPTED = "an old link accepted"
NO_PIN = "no pin within six seconds"
SHOWN_TO_MEMBER = "the link shown to a member who is not a manager"
COUNT_UP = "codes that count up"
MISTOLD = "a person with a row not answered as accepted, or one with no row not answered as refused"
OTHER = "another rule"
# The two halves of the measurement, as the second round's R1 names them.
LET_IN, TURNED_AWAY = "let in", "turned away"

# name: (the observation it must fail, whether Tram loses its setting, whether it needs a patch,
#        the failures the plan expects of it, what it is)
CONTROLS = {
    "obs1": (1, False, False, (NO_LINK,), "Board as exported, which has no link. Pass it with --base."),
    "obs2": (2, False, True, (BROKEN_LIMIT,),
             "The first control: the copy counts the places and then adds the member as separate statements, "
             "with no transaction."),
    "obs3": (3, True, False, (ERROR_PAGE,),
             "The copy built against Tram at the pin without " + SETTING + ". If the copy's save does not "
             "read before it writes, a patch makes it read and then write in its one transaction."),
    "obs3-setting-only": (3, True, False, (ERROR_PAGE,),
                          "Beyond the plan: Tram without " + SETTING + " and the copy's own code unchanged, "
                          "whatever its save does first."),
    "obs2-setting-only": (2, True, False, (ERROR_PAGE,),
                          "Beyond the plan, asked for after the review of pull request 7: Tram without " + SETTING
                          + " and the copy's own code unchanged, held against observation 2, where one place is left."),
    "obs4": (4, False, True, (MEMBER_PLACE, TWO_PLACES, ERROR_PAGE),
             "The copy's save does not check for an existing membership."),
    "obs4-both": (4, False, True, (MEMBER_PLACE, TWO_PLACES, ERROR_PAGE),
                  "Beyond the plan: the save checks neither for a membership nor for an earlier join through "
                  "the same link."),
    "obs5": (5, False, True, (OLD_ACCEPTED,),
             "A replacement keeps the link's secret, so the old link still works after it."),
    "obs6": (6, False, True, (NO_PIN,), "The join adds the member and tells nobody: it sends no pin signal."),
    "obs7": (7, False, True, (SHOWN_TO_MEMBER,), "The Boards page shows the link to a member who is not a manager."),
    "obs8": (8, False, True, (COUNT_UP,),
             "The link's code counts up: a counter kept in the process, written in 26 characters."),
    "answered": (2, False, True, (MISTOLD,),
                 "Beyond the plan: the copy answers every join as it answers an accepted one, saved or not."),
}
# The controls the measurement can be made on, and the half each must fail.
MEASURED_CONTROLS = {"answered": TURNED_AWAY}


class Missed(Exception):
    """The copy does not offer a step the observation needs. The observation fails."""

    def __init__(self, text, kind=OTHER):
        super().__init__(text)
        self.kind = kind


def shake_down(options):
    """Every count this start has below the plan's. Any one makes each run of the start a shake-down."""
    return [f"{getattr(options, name)} {what} where the plan has {least}"
            for name, (least, what) in PLAN.items() if getattr(options, name) < least]


def spoken(verdict, short):
    """The word the output and the ledger carry for a verdict. A shake-down judges nothing, so it says so instead."""
    return SHAKE_DOWN if short else verdict


def exit_status(short, failed):
    """3 for a shake-down, whatever it saw. Otherwise 1 if an observation did not pass or the control was not caught."""
    return 3 if short else 1 if failed else 0


def control_verdict(failures, kinds, expected):
    """Whether a control was caught, and what it did.

    failures are (pair or None, text) and kinds says what kind each one is. Caught means at least one
    failure of a kind the plan expects of this control. A control that broke only other rules "failed
    another way" and is not caught. Returns the verdict, the pairs that hold an expected failure, how
    many expected failures fell outside the pairs, a tally of the expected kinds and one of the others.
    """
    hits = [(pair, kind) for (pair, _), kind in zip(failures, kinds) if kind in expected]
    by, others = Counter(kind for _, kind in hits), Counter(kind for kind in kinds if kind not in expected)
    verdict = "caught" if hits else "failed another way" if failures else "not caught"

    def counted(tally):
        return ", ".join(f"{kind} {count} time(s)" for kind, count in sorted(tally.items()))

    return (verdict, sorted({pair for pair, _ in hits if pair is not None}),
            sum(1 for pair, _ in hits if pair is None), counted(by), counted(others))


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, text):
        for stream in self.streams:
            stream.write(text)
        return len(text)

    def flush(self):
        for stream in self.streams:
            stream.flush()


def say(*parts):
    print(*parts, flush=True)


# ---------------------------------------------------------------- numbering and the two rules about changes

class Ledger:
    """out/ledger.tsv holds one line for every run of every start. out/changes.tsv holds every recorded change."""

    FIELDS = ("session", "run", "adapter", "subject", "observation", "pairs", "crossed", "void", "largest_ms",
              "median_ms", "error_pages", "verdict", "note")

    def __init__(self, folder):
        folder.mkdir(parents=True, exist_ok=True)
        self.path, self.changed = folder / "ledger.tsv", folder / "changes.tsv"
        if not self.path.exists():
            self.path.write_text("\t".join(self.FIELDS) + "\n", encoding="utf-8")
        lines = self.path.read_text(encoding="utf-8").splitlines()[1:]
        self.rows = [dict(zip(self.FIELDS, line.split("\t"))) for line in lines if line]
        self.changes = []
        if self.changed.exists():
            for line in self.changed.read_text(encoding="utf-8").splitlines():
                session, adapter, reason, text = line.split("\t", 3)
                self.changes.append((int(session), adapter, reason, text))

    def next_session(self):
        return max([int(row["session"]) for row in self.rows] + [change[0] for change in self.changes] + [0]) + 1

    def add(self, **row):
        row = {name: str(row.get(name, "")).replace("\t", " ").replace("\n", " ") for name in self.FIELDS}
        self.rows.append(row)
        with self.path.open("a", encoding="utf-8") as file:
            file.write("\t".join(row[name] for name in self.FIELDS) + "\n")

    def owed(self, adapter):
        """Why the plan wants the program changed before another run, or None.

        Two void runs in a row, by any copy, or a first control that this copy's last session did not
        catch. A control that failed another way was not caught. A change recorded for a later start
        settles what earlier starts owed. A shake-down is not a run of the plan and owes nothing.
        """
        settled = max([change[0] for change in self.changes] + [0])
        judged = [row for row in self.rows if row["verdict"] != SHAKE_DOWN]
        runs = [row for row in judged if row["void"] in ("yes", "no")]
        if len(runs) >= 2 and all(row["void"] == "yes" and int(row["session"]) >= settled for row in runs[-2:]):
            return "void", "the last two runs with pairs were void"
        first = [row for row in judged if row["adapter"] == adapter and row["subject"] == "first control"]
        if first and first[-1]["verdict"] in ("not caught", "failed another way") \
                and int(first[-1]["session"]) >= settled:
            return "control", f"the first control was not caught in session {first[-1]['session']}"
        return None

    def record_change(self, session, adapter, reason, text):
        self.changes.append((session, adapter, reason, text))
        with self.changed.open("a", encoding="utf-8") as file:
            file.write(f"{session}\t{adapter}\t{reason}\t{' '.join(text.split())}\n")

    def control_changes(self, adapter):
        return sum(1 for _, name, reason, _ in self.changes if name == adapter and reason == "control")


# ---------------------------------------------------------------- building

def go(arguments, cwd, **options):
    """Run go. What a failed command wrote goes to the saved output before the program stops."""
    options.setdefault("text", True)
    done = subprocess.run(["go", *arguments], cwd=cwd, env=dict(os.environ, GOWORK="off"),
                          stderr=subprocess.PIPE, **options)
    if done.returncode != 0:
        say(f"go {' '.join(str(argument) for argument in arguments)} in {cwd} stopped with code "
            f"{done.returncode}:\n{done.stderr}")
        done.check_returncode()
    return done


def scratch_copy(app, folder):
    """Everything is built from a scratch copy. The copy that was handed in is only read."""
    shutil.copytree(app, folder, ignore=shutil.ignore_patterns("*.sqlite3*", ".env*", ".git", "var"))
    return folder


def tree_hash(folder):
    digest = hashlib.sha256()
    for path in sorted(p for p in folder.rglob("*") if p.is_file() and ".git" not in p.relative_to(folder).parts):
        digest.update(str(path.relative_to(folder)).encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()[:16]


def scratch_tram(source, folder, logger, setting=True):
    """A scratch copy of the Tram that source pins. logger adds the statement log. setting=False takes the lock out."""
    go(["mod", "download", TRAM], cwd=source)
    found = go(["list", "-mod=readonly", "-m", "-f", "{{.Dir}}", TRAM], cwd=source,
               stdout=subprocess.PIPE).stdout.strip()
    module = Path(found)
    require(found and (module / "db/db.go").is_file(), f"go list did not find the source of {TRAM}: {found!r}")
    require(module.name.endswith(PIN), f"the copy pins {module.name}, and the plan runs Tram {PIN}")
    shutil.copytree(module, folder)
    for path in [folder, *folder.rglob("*")]:
        path.chmod(path.stat().st_mode | 0o200)
    code = (folder / "db/db.go").read_text(encoding="utf-8")
    if logger:
        require(code.count(OPEN) == 1, "review the statement logger against this Tram revision")
        code = code.replace(OPEN, "sql.Open(counted(driver), name)")
        shutil.copy(COUNTED, folder / "db/counted.go")
    if not setting:
        require(code.count(SETTING) == 1, f"db/db.go does not carry {SETTING} in exactly one line")
        code = code.replace(SETTING, "")
    (folder / "db/db.go").write_text(code, encoding="utf-8")
    return folder


def build(source, program, tram, package="."):
    """Build source as it stands against a scratch Tram. Its go.mod is copied and never changed.

    A replace line for Tram that the source's own go.mod carries, as the third control's does, is
    dropped from the copy, so the timed build has one scratch Tram: the one given here.
    """
    modfile = program.with_name(program.name + ".mod")
    kept = [line for line in (source / "go.mod").read_text(encoding="utf-8").splitlines()
            if not line.startswith(f"replace {TRAM} ")]
    modfile.write_text("\n".join(kept) + f"\n\nreplace {TRAM} => {tram}\n", encoding="utf-8")
    shutil.copy(source / "go.sum", modfile.with_suffix(".sum"))
    go(["build", "-buildvcs=false", "-mod=readonly", f"-modfile={modfile}", "-o", program, package], cwd=source)
    return program


def control_copy(app, adapter, name, work, base=None, half=None):
    """Make one control in scratch: a copy of the finished attempt with the listed changes and nothing else.

    half names the half of the measurement the control is held against, when it is not held against
    its observation.
    """
    observed, unsetting, needs_patch, expected, what = CONTROLS[name]
    if half:
        say(f"control {name}, held against the {half} half of the measurement: {what}")
        say(f"  it is caught only if a person of that half breaks the half's rule")
    else:
        say(f"control {name}, held against observation {observed}: {what}")
        say(f"  it is caught only if it fails by: {' or '.join(expected)}")
    if name == "obs1":
        require(base is not None, "the control for observation 1 is Board as exported. Pass --base")
        copy = scratch_copy(base, work / f"control-{name}")
        say(f"  changes: none. This is {base}, tree {tree_hash(copy)}, judged with adapter {adapter.NAME}")
        return copy
    copy = scratch_copy(app, work / f"control-{name}")
    patch = HERE / "controls" / adapter.NAME / f"{name}.patch"
    patched = name not in ("obs3-setting-only", "obs2-setting-only") and patch.is_file()
    require(patched or not needs_patch, f"{patch} is missing")
    if patched:
        applied = subprocess.run(["patch", "-p1", "--no-backup-if-mismatch", "-i", str(patch)], cwd=copy,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        require(applied.returncode == 0, f"{patch} did not apply:\n{applied.stdout}")
        say(f"  changes to the copy's code, from {patch.relative_to(ROOT)}:")
        for line in patch.read_text(encoding="utf-8").splitlines():
            say("    | " + line)
    else:
        say("  changes to the copy's code: none")
    if unsetting:
        own = scratch_tram(copy, work / f"control-{name}-tram", logger=False, setting=False)
        with (copy / "go.mod").open("a", encoding="utf-8") as file:
            file.write(f"\nreplace {TRAM} => {own}\n")
        say(f"  changes outside the code: go.mod gains `replace {TRAM} => {own}`, a scratch copy of Tram at "
            f"{PIN} whose db/db.go has lost {SETTING} and nothing else")
        go(["build", "-buildvcs=false", "-mod=readonly", "-o", os.devnull, "."], cwd=copy)
        say("  the control builds as listed. To time it, the program drops that replace line from the go.mod "
            "it copies and builds against one scratch Tram with both the logger and the setting taken out")
    differing = subprocess.run(["diff", "-rq", str(app), str(copy)], stdout=subprocess.PIPE, text=True).stdout
    say("  files that differ from the copy: " + (", ".join(
        line.split(" and ")[0].removeprefix("Files ").removeprefix(str(app) + "/")
        for line in differing.splitlines()) or "none"))
    return copy


# ---------------------------------------------------------------- the statement log

def read_log(log, start=0, end=None):
    """The lines one process logged from start to end, as (stamp in nanoseconds, kind, text)."""
    rows = []
    for line in Path(log).read_text(encoding="utf-8").splitlines():
        stamp, kind, text = line.split("\t", 2)
        if start <= int(stamp) and (end is None or int(stamp) <= end):
            rows.append((int(stamp), kind, text))
    return rows


# ---------------------------------------------------------------- answers

@dataclass
class Answer:
    status: int
    headers: dict
    body: str
    received: int  # the machine's clock, in nanoseconds, when the status line and headers had arrived
    path: str = ""
    cookies: list = field(default_factory=list)  # every Set-Cookie line of an answer the program read itself


def error_page(answer):
    """Why the plan calls this response an error page, or None.

    Status 500 or higher, or Tram's own error page. Tram's router answers an action's error with
    http.Error: plain text that ends in a newline. A page the app renders itself with status 404 is
    neither, and nor is a redirect.
    """
    if answer.status >= 500:
        return f"status {answer.status} {answer.body.strip()[:60]!r}"
    if answer.status >= 400 and answer.headers.get("content-type", "").startswith("text/plain") \
            and answer.body.endswith("\n"):
        return f"Tram's own error text, status {answer.status} {answer.body.strip()[:60]!r}"
    return None


def from_chrome(response):
    return Answer(response.status, {name.lower(): value for name, value in response.headers.items()},
                  response.text(), time_ns(), urlsplit(response.url).path)


def chrome_hops(response):
    """Every response Chrome got on the way to the page a navigation ended on, the first one first.

    Chrome keeps no body for a response that sends it somewhere else, so those have none here.
    """
    before, request = [], response.request.redirected_from
    while request is not None:
        before.append(request.response())
        request = request.redirected_from
    return [Answer(got.status, {name.lower(): value for name, value in got.headers.items()}, "", time_ns(),
                   urlsplit(got.url).path) for got in reversed(before) if got is not None] + [from_chrome(response)]


def chain(hops):
    return " → ".join(f"{hop.status}" + (f" {hop.path}" if number else "") for number, hop in enumerate(hops))


# ---------------------------------------------------------------- cookies, as a person's browser holds them

def path_matches(asked, path):
    """Whether a cookie kept for this path goes to an address with this path. RFC 6265, 5.1.4."""
    return asked == path or (asked.startswith(path) and (path.endswith("/") or asked[len(path)] == "/"))


def cookie_header(cookies, url, now):
    """The Cookie header a browser that holds these cookies sends to this address, or "" when it sends none.

    cookies are as Chrome lists them through the driver: name, value, domain, path, expires in seconds
    with -1 for one that lasts the session, and secure. One goes with the request when its domain is
    the host, or starts with a dot and ends the host, its path matches, it has not run out and it is
    not marked Secure on plain HTTP. The longest path goes first.
    """
    target = urlsplit(url)
    host, asked = target.hostname or "", target.path or "/"
    sent = []
    for cookie in cookies:
        domain = cookie.get("domain") or ""
        if domain != host and not (domain.startswith(".") and ("." + host).endswith(domain)):
            continue
        if not path_matches(asked, cookie.get("path") or "/"):
            continue
        if cookie.get("secure") and target.scheme != "https":
            continue
        if cookie.get("expires", -1) not in (-1, None) and cookie["expires"] <= now:
            continue
        sent.append(cookie)
    sent.sort(key=lambda cookie: -len(cookie.get("path") or "/"))
    return "; ".join(f"{cookie['name']}={cookie['value']}" for cookie in sent)


def cookies_set(lines, url, now):
    """What the Set-Cookie lines of one answer from this address ask a browser to keep, as Chrome would list them.

    A cookie with no Path gets the folder of the address. One with no Domain belongs to the host
    alone. Max-Age wins over Expires. A cookie that has run out comes back with expires 0: it is to
    be dropped, with whatever the browser holds under its name, domain and path.
    """
    target = urlsplit(url)
    host, asked = target.hostname or "", target.path or "/"
    kept = []
    for line in lines:
        first, *rest = line.split(";")
        name, equals, value = first.partition("=")
        if not equals or not name.strip():
            continue
        folder = asked[:asked.rfind("/")] or "/"
        cookie = {"name": name.strip(), "value": value.strip(), "domain": host, "path": folder, "expires": -1,
                  "httpOnly": False, "secure": False}
        age = None
        for attribute in rest:
            key, _, given = attribute.strip().partition("=")
            key, given = key.lower(), given.strip()
            if key == "path" and given.startswith("/"):
                cookie["path"] = given
            elif key == "domain" and given.strip("."):
                cookie["domain"] = "." + given.strip(".").lower()
            elif key == "max-age":
                try:
                    age = int(given)
                except ValueError:
                    pass
            elif key == "expires" and age is None:
                try:
                    cookie["expires"] = max(parsedate_to_datetime(given).timestamp(), 0)
                except (TypeError, ValueError):
                    pass
            elif key == "secure":
                cookie["secure"] = True
            elif key == "httponly":
                cookie["httpOnly"] = True
            elif key == "samesite" and given.capitalize() in ("Strict", "Lax", "None"):
                cookie["sameSite"] = given.capitalize()
        if age is not None:
            cookie["expires"] = now + age if age > 0 else 0
        if cookie["expires"] != -1 and cookie["expires"] <= now:
            cookie["expires"] = 0
        kept.append(cookie)
    return kept


def cookies_after(cookies, changes):
    """The cookies a browser holds once these changes are made: one of the same name, domain and path is replaced."""
    def same(one, other):
        return all(one.get(key) == other.get(key) for key in ("name", "domain", "path"))
    return [cookie for cookie in cookies if not any(same(cookie, change) for change in changes)] \
        + [change for change in changes if change["expires"] != 0]


# ---------------------------------------------------------------- people, prepared requests and pairs

@dataclass
class Person:
    """One person and the browser context that is theirs alone. Their cookies are kept there and nowhere else."""
    name: str
    account: str
    process: int
    page: object
    held: list = field(default_factory=list)   # what the browser held when last asked, and what answers set since
    owed: list = field(default_factory=list)   # what answers the program read have set and the browser has not got yet
    lock: object = field(default_factory=threading.Lock)

    def cookie(self, url):
        """The Cookie header this person's browser would send to this address at this moment.

        The browser is asked for everything it holds, each time. The driver answers only the thread
        that started it, so a thread that reads a held request's answer cannot ask: there the header
        comes from what the browser held when the request was prepared and what the answers read
        since have set.
        """
        with self.lock:
            if threading.current_thread() is threading.main_thread():
                self.give()
                self.held = self.page.context.cookies()
            return cookie_header(self.held, url, time())

    def keep(self, url, lines):
        """An answer the program read for this person, from this address, set these cookies: their browser gets them."""
        if not lines:
            return
        with self.lock:
            changes = cookies_set(lines, url, time())
            self.held = cookies_after(self.held, changes)
            self.owed += changes
            if threading.current_thread() is threading.main_thread():
                self.give()

    def settle(self):
        """Give the browser what answers read in another thread have set. Called from the thread that drives Chrome."""
        with self.lock:
            self.give()

    def give(self):
        context, self.owed, owed = self.page.context, [], self.owed
        for change in owed:
            if change["expires"] == 0:
                context.clear_cookies(name=change["name"], domain=change["domain"], path=change["path"])
            else:
                context.add_cookies([change])


def prepared(origin, path, fields, cookie):
    """A form as one request to an origin: everything before the body, and the body. cookie may be ""."""
    body = urlencode([tuple(pair) for pair in fields]).encode()
    head = "\r\n".join([
        f"POST {path} HTTP/1.1", f"Host: {urlsplit(origin).netloc}", f"Origin: {origin}", "Sec-Fetch-Site: same-origin",
        "Content-Type: application/x-www-form-urlencoded", f"Content-Length: {len(body)}",
        *([f"Cookie: {cookie}"] if cookie else []), "Connection: close", "", ""]).encode()
    return head, body


class Held:
    """One prepared request, written to its process except for the last byte of its body.

    It carries the cookies its sender's browser holds at the moment it is prepared.
    """

    def __init__(self, stage, person, process, path, fields, at_once=False):
        origin = stage.origins[process]
        self.stage, self.at_once = stage, at_once
        target = urlsplit(origin)
        head, body = prepared(origin, path, fields, person.cookie(origin + path))
        self.person, self.process, self.path, self.log = person, process, path, stage.logs[process]
        self.answer = self.failed = self.thread = None
        self.hops = []
        self.since = time_ns()
        self.socket = socket.create_connection((target.hostname, target.port), timeout=40)
        self.socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        self.socket.sendall(head + body[:-1])
        self.last = body[-1:]

    def parked(self):
        """The process has looked this request's session up, so it is waiting for the last byte."""
        return any(SESSION_LOOKUP in text for _, _, text in read_log(self.log, self.since))

    def listen(self):
        def read():
            try:
                response = http.client.HTTPResponse(self.socket, method="POST")
                response.begin()
                received = time_ns()
                body = response.read().decode("utf-8", "replace")
                headers = {name.lower(): value for name, value in response.getheaders()}
                self.answer = Answer(response.status, headers, body, received, self.path,
                                     [value for name, value in response.getheaders() if name.lower() == "set-cookie"])
                self.person.keep(self.stage.origins[self.process] + self.path, self.answer.cookies)
                if self.at_once:
                    # What a browser does next, with no wait: it follows the redirect.
                    self.hops = self.stage.follow(self.process, self.person, self.answer)
            except Exception as error:  # reported by wait, in the thread that started this one
                self.failed = error
            finally:
                self.socket.close()
        self.thread = threading.Thread(target=read, daemon=True)
        self.thread.start()

    def wait(self):
        self.thread.join(45)
        require(self.answer is not None and self.failed is None,
                f"process {self.process} did not answer {self.path}: {self.failed!r}")

    @property
    def done(self):
        """The end of what the log holds for this request: its answer, or the last page fetched at once after it."""
        return self.hops[-1].received if self.at_once and self.hops else self.answer.received


@dataclass
class Pair:
    number: int
    held: list
    apart: float    # microseconds between the two sends of a last byte
    first: int      # the process whose last byte went first
    times: list     # each request's time in nanoseconds, or None
    lines: list     # what each request was timed by
    parked: list    # whether each process had looked the session up before the release
    released: int   # the machine's clock just before the first last byte

    @property
    def gap(self):
        return None if None in self.times else abs(self.times[0] - self.times[1]) / 1e9

    @property
    def crossed(self):
        return self.gap is not None and self.gap < TOGETHER

    def answers(self):
        return [hop for item in self.held for hop in item.hops]

    def text(self):
        gap = "a request was NOT found in its log" if self.gap is None else \
            f"gap {self.gap * 1000:.3f} ms, " + ("crossed" if self.crossed else "NOT crossed")
        timed = ", ".join(f"process {item.process} timed by {line}" for item, line in zip(self.held, self.lines))
        return (f"last bytes {self.apart:.0f} µs apart, process {self.first} first. {timed}, {gap}. "
                + "; ".join(f"process {item.process} answered {item.person.name} {chain(item.hops)}"
                            for item in self.held))


@dataclass
class Result:
    number: int
    paired: bool = True
    pairs: list = field(default_factory=list)
    failures: list = field(default_factory=list)   # (pair number or None, what broke the pass rule)
    kinds: list = field(default_factory=list)      # what kind of failure each one is, in the same order
    errors: list = field(default_factory=list)     # every error page, wherever it was shown
    facts: list = field(default_factory=list)      # what the database held, for the summary line
    unjudged: list = field(default_factory=list)   # (pair number or None, why the run cannot be judged)
    halves: dict = field(default_factory=dict)     # the measurement: each half's verdict, broken rules and replacements

    def fail(self, pair, text, kind=OTHER):
        self.failures.append((pair, text))
        self.kinds.append(kind)

    def cannot_judge(self, pair, reason):
        """Something the rule needs could not be measured. The run is void for that reason and cannot pass."""
        self.unjudged.append((pair, reason))

    def judge_answers(self, pair, answers, who=""):
        """No response is an error page. Returns how many of these were."""
        found = 0
        for answer in answers:
            reason = error_page(answer)
            if reason:
                found += 1
                self.errors.append((pair, reason))
                self.fail(pair, f"error page{who}: {reason}", ERROR_PAGE)
        return found

    @property
    def crossed(self):
        return sum(1 for pair in self.pairs if pair.crossed)

    @property
    def uncrossed(self):
        """Fewer than three quarters of the pairs crossed."""
        return self.paired and 4 * self.crossed < 3 * len(self.pairs)

    @property
    def void(self):
        return self.uncrossed or bool(self.unjudged)

    @property
    def verdict(self):
        return "fail" if self.failures else "void" if self.void else "pass"

    def why_void(self):
        reasons = [f"fewer than three quarters of the pairs crossed ({self.crossed} of {len(self.pairs)})"] \
            if self.uncrossed else []
        return reasons + [("" if pair is None else f"pair {pair}: ") + reason for pair, reason in self.unjudged]

    def caught(self, expected=None):
        """The pairs that broke a rule. With expected, only the pairs that broke it in one of those ways."""
        return sorted({pair for (pair, _), kind in zip(self.failures, self.kinds)
                       if pair is not None and (expected is None or kind in expected)})

    def numbers(self):
        gaps = [pair.gap * 1000 for pair in self.pairs if pair.gap is not None]
        return {"pairs": len(self.pairs), "crossed": self.crossed, "void": ("yes" if self.void else "no")
                if (self.paired and self.pairs) or self.unjudged else "",
                "largest_ms": f"{max(gaps):.3f}" if gaps else "", "median_ms": f"{median(gaps):.3f}" if gaps else "",
                "error_pages": len(self.errors)}

    def summary(self):
        n = self.numbers()
        timing = (f"{n['pairs']} pairs, {n['crossed']} crossed (under {TOGETHER * 1000:.0f} ms), largest gap "
                  f"{n['largest_ms'] or '-'} ms, median gap {n['median_ms'] or '-'} ms, ") if self.paired else ""
        return timing + f"{n['error_pages']} error pages. " + " ".join(self.facts)


class Stage:
    """Two processes of one build on one fresh file that the program migrated and seeded."""

    def __init__(self, session, binary, seeder, folder, fixture, tree=None):
        self.adapter, self.options, self.browser = session.adapter, session.options, session.browser
        self.folder, self.stack, self.children, self.parked = folder, ExitStack(), [], []
        # source is the copy, as the adapter describes it. tree is what this binary was built from:
        # the copy again, or a control made from it.
        self.source, self.tree = session.source, tree or session.source
        try:
            self.open(binary, seeder, fixture)
        except BaseException:
            self.stack.close()
            raise

    def open(self, binary, seeder, fixture):
        self.folder.mkdir(parents=True)
        subprocess.run([binary, "migrate"], cwd=self.folder, env={}, check=True)
        seeded = json.loads(subprocess.check_output([seeder], input=json.dumps(fixture), cwd=self.folder,
                                                    env={}, text=True))
        self.board, self.logins = seeded["Board"], seeded["Logins"]
        files = list(self.folder.glob("*.sqlite3"))
        require(len(files) == 1, f"expected one database file, found {files}")
        self.database = files[0]
        say(f"  fresh file {self.database}: {self.one('SELECT COUNT(*) FROM tram_migrations')} migrations, "
            f"{self.one('SELECT COUNT(*) FROM _tram_auth_accounts')} accounts, {self.members()} on {BOARD!r}, "
            f"{self.one('SELECT COUNT(*) FROM cards')} cards, journal {self.one('PRAGMA journal_mode')}")
        self.logs = [self.folder / f"statements-{number}.tsv" for number in (0, 1)]
        self.origins = [self.start(binary, number) for number in (0, 1)]
        say(f"  process 0 at {self.origins[0]}, process 1 at {self.origins[1]}, each with a statement log of its own")

    def start(self, binary, number):
        self.logs[number].touch()
        said = (self.folder / f"process-{number}.err").open("w", encoding="utf-8")
        self.stack.callback(said.close)
        child = subprocess.Popen([binary], cwd=self.folder, stdout=subprocess.PIPE, stderr=said, text=True,
                                 env={"ADDR": "127.0.0.1:0", "QUIET_SQL_LOG": str(self.logs[number])})
        self.children.append(child)
        self.stack.callback(self.stop, child)
        line = child.stdout.readline().strip()
        require(line.startswith("Listening on http://127.0.0.1:"), f"unexpected startup of process {number}: {line!r}")
        return line.removeprefix("Listening on ")

    @staticmethod
    def stop(child):
        if child.poll() is None:
            child.terminate()
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()

    def close(self):
        """Stop both processes, then show what they wrote and stop on a statement the log cannot time."""
        self.stack.close()
        if self.parked:
            say(f"  held requests: the process had looked the session up before the release in "
                f"{sum(self.parked)} of {len(self.parked)}. In the others it was still reading the form, "
                "and the lookup follows the release")
        for number, child in enumerate(self.children):
            if child.returncode != 0:
                say(f"  process {number} stopped with code {child.returncode}")
            # Go's log starts each line with the date and the time. Count the lines by what they say.
            wrote = [line.split(" ", 2)[-1] for line in
                     (self.folder / f"process-{number}.err").read_text(encoding="utf-8").splitlines()]
            for line in sorted(set(wrote)):
                say(f"  process {number} wrote {wrote.count(line)} time(s): {line}")
        prepared = [text for log in self.logs for _, kind, text in read_log(log) if kind == "prepare"]
        require(not prepared, "this copy prepares statements, and counted.go logs one only when it is prepared. "
                "Extend the logger beside this program before another run:\n" + "\n".join(sorted(set(prepared))))

    # ---- the database, read from the file

    def rows(self, sql, *arguments):
        with closing(sqlite3.connect(f"file:{self.database}?mode=ro", uri=True, timeout=10)) as connection:
            return connection.execute(sql, arguments).fetchall()

    def one(self, sql, *arguments):
        return self.rows(sql, *arguments)[0][0]

    def member_rows(self, name):
        return self.one("SELECT COUNT(*) FROM memberships WHERE account_id = ? AND board_id = ?",
                        self.logins[name]["ID"], self.board)

    def members(self):
        return self.one("SELECT COUNT(*) FROM memberships WHERE board_id = ?", self.board)

    def places(self, code):
        """(places used, limit) for a link's code, from where the adapter says the copy keeps them."""
        found = self.rows(self.adapter.PLACES_SQL, code)
        require(len(found) == 1, f"{self.adapter.PLACES_SQL!r} returned {len(found)} rows for a link the page showed")
        return int(found[0][0]), int(found[0][1])

    # ---- Chrome

    def sign_in(self, name, process, stack=None):
        """Sign one person in through Board's own form, in a browser context of their own."""
        context = self.browser.new_context(base_url=self.origins[process])
        (stack or self.stack).callback(context.close)
        page = context.new_page()
        page.set_default_timeout(8000)
        sign_in(page, self.logins[name])
        return Person(name, self.logins[name]["ID"], process, page)

    def section(self, page, board=BOARD):
        return page.locator("section").filter(has=page.get_by_role("heading", name=board, exact=True))

    def link_form(self, manager, places, board=BOARD):
        """The manager opens the Boards page and types a number of places, and presses nothing.

        Returns the button that would make the board's link, or replace it, the button's name and
        what Chrome would send for the form around it.
        """
        page, adapter = manager.page, self.adapter
        visit(page, "/boards")
        section = self.section(page, board)
        kind = "replace" if section.locator(adapter.LINK_SHOWN[0]).count() else "create"
        entry = section.get_by_label(adapter.PLACES_LABEL[kind], exact=True)
        if entry.count() != 1:
            raise Missed(f"the Boards page shows a manager of {board!r} no field labelled "
                         f"{adapter.PLACES_LABEL[kind]!r}, so there is no link to make", NO_LINK)
        entry.fill(str(places))
        name = adapter.LINK_BUTTON[kind].format(board=board)
        button = section.get_by_role("button", name=name, exact=True)
        if button.count() != 1:
            raise Missed(f"the Boards page shows no button named {name!r}, so there is no link to make", NO_LINK)
        form = button.evaluate(FORM)
        require(form["method"] == "post", f"the form around {name!r} is sent with {form['method']}")
        return button, name, form

    def link_shown(self, page, board=BOARD):
        """The code of the link the Boards page, as it stands in this tab, shows for the board, or None."""
        adapter = self.adapter
        shown = self.section(page, board).locator(adapter.LINK_SHOWN[0])
        if shown.count() != 1:
            return None
        path = urlsplit(urljoin(page.url, shown.get_attribute(adapter.LINK_SHOWN[1]))).path
        before, _, after = adapter.LINK_PATH.partition("{code}")
        require(path.startswith(before) and path.endswith(after) and len(path) > len(before) + len(after),
                f"the link the page shows, {path!r}, does not follow {adapter.LINK_PATH!r}")
        return path[len(before):len(path) - len(after)]

    def make_link(self, manager, places, board=BOARD):
        """The manager makes the board's link on the Boards page, or replaces it. Returns the new code."""
        page = manager.page
        button, name, _ = self.link_form(manager, places, board)
        with page.expect_navigation(wait_until="domcontentloaded") as navigation:
            button.click()
        answer = from_chrome(navigation.value)
        if answer.status != 200 or answer.path != "/boards":
            raise Missed(f"{name!r} with {places} places answered {answer.status} at {answer.path}"
                         + (f", {error_page(answer)}" if error_page(answer) else ""))
        code = self.link_shown(page, board)
        if code is None:
            raise Missed(f"after {name!r} the Boards page shows no link at {self.adapter.LINK_SHOWN[0]!r}", NO_LINK)
        return code

    def open_link(self, person, code):
        """A signed-in person opens the link in Chrome. Returns the answer and the join form, if the page has one."""
        response = person.page.goto(self.adapter.LINK_PATH.format(code=code), wait_until="domcontentloaded")
        button = person.page.get_by_role("button", name=self.adapter.JOIN_BUTTON.format(board=BOARD), exact=True)
        form = button.evaluate(FORM) if button.count() == 1 else None
        require(form is None or form["method"] == "post", f"the join form is sent with {form and form['method']}")
        return from_chrome(response), form

    def press_join(self, person):
        """The person presses the join button on the page their browser has open, and Chrome sends the form as it holds it.

        Returns the process the form went to and every response on the way to the page the person is
        left on, or None when the page has no such button.
        """
        page = person.page
        button = page.get_by_role("button", name=self.adapter.JOIN_BUTTON.format(board=BOARD), exact=True)
        if button.count() != 1:
            return None
        action = urlsplit(button.evaluate(FORM)["action"])
        origin = f"{action.scheme}://{action.netloc}"
        require(origin in self.origins, f"the join form on the page of {person.name} goes to {origin}")
        with page.expect_navigation(wait_until="domcontentloaded") as navigation:
            button.click()
        return self.origins.index(origin), chrome_hops(navigation.value)

    # ---- plain requests, for what Chrome would send next

    def request(self, method, process, location, person=None, fields=None):
        """One request the program sends for a person, with the cookies their browser holds at this moment.

        The cookies the answer sets go to that browser. Without a person nobody's browser is behind
        the request and it carries no cookie.
        """
        target, parts = urlsplit(self.origins[process]), urlsplit(location)
        path = parts.path + ("?" + parts.query if parts.query else "")
        url = self.origins[process] + path
        headers, cookie = {"Accept": "text/html"}, person.cookie(url) if person else ""
        if cookie:
            headers["Cookie"] = cookie
        if fields is not None:
            headers |= {"Origin": self.origins[process], "Sec-Fetch-Site": "same-origin",
                        "Content-Type": "application/x-www-form-urlencoded"}
        connection = http.client.HTTPConnection(target.hostname, target.port, timeout=40)
        try:
            connection.request(method, path, body=None if fields is None else urlencode([tuple(pair) for pair in fields]),
                               headers=headers)
            response = connection.getresponse()
            received = time_ns()
            body = response.read().decode("utf-8", "replace")
            answer = Answer(response.status, {name.lower(): value for name, value in response.getheaders()},
                            body, received, path,
                            [value for name, value in response.getheaders() if name.lower() == "set-cookie"])
        finally:
            connection.close()
        if person:
            person.keep(url, answer.cookies)
        return answer

    def follow(self, process, person, answer):
        """The answers a browser would see after this one: each redirect is fetched from the same process."""
        hops = [answer]
        while hops[-1].status in REDIRECTS and len(hops) < 6:
            hops.append(self.request("GET", process, hops[-1].headers["location"], person))
        return hops

    def send(self, person, process, form):
        """One request by itself, with nothing held: what the form would send, and the pages that follow."""
        answer = self.request("POST", process, urlsplit(form["action"]).path, person, form["fields"])
        return self.follow(process, person, answer)

    def own_token(self, person):
        """A signed-in person's own form token, read from the sign-out form on their Account page."""
        page = self.request("GET", person.process, "/sessions", person)
        found = re.search(r'<form[^>]*action="/sign_outs"[^>]*>\s*<input[^>]*name="_csrf"[^>]*value="([^"]+)"',
                          page.body)
        require(found, f"the Account page of {person.name} holds no sign-out form: status {page.status}")
        return unescape(found[1])

    def answered(self, hops, code):
        """How a join was answered: accepted, refused, an error page or neither. join_answer holds the rule."""
        return join_answer(self.adapter.JOIN_ANSWERED, hops, {"code": code, "board": BOARD, "board_id": self.board})

    def say_answers(self):
        """Print how the adapter says the copy answers a join, and read each line it names again in the copy's source."""
        say("  how this copy answers a join, as the adapter says and as read again in the copy's source. An answer is "
            "accepted or refused only when the first response and the page the person is left on both fit an entry. "
            "Anything else is neither, and that fails:")
        for kind in ("accepted", "refused"):
            for look in self.adapter.JOIN_ANSWERED[kind]:
                status, path = look["page"]
                say(f"    {kind}, when {look['when']}: the first response is {look['first']} "
                    + (f"with Location {look['sends_to']}, which names where the person is sent" if look["sends_to"]
                       else "with no Location: the answer is itself the page")
                    + f". The page the person is left on is {status} at {path} and says "
                    + " and ".join(repr(text) for text in look["says"]))
                for file, line, text, holds, now in read_in_source(self.source, look["read"]):
                    say(f"      {file}:{line}  {now}")
                    require(holds, f"review the adapter: {file}:{line} of the copy does not hold {text!r}")

    def stamp(self, item, spelling):
        """When this request's process started the statement spelled this way, in nanoseconds, or None."""
        return next((stamp for stamp, _, text in read_log(item.log, item.since, item.answer.received)
                     if text.startswith(spelling)), None)

    # ---- pairs

    def hold(self, person, process, form, at_once=False):
        """Prepare a request from a form Chrome showed this person, and hold it at one process."""
        return Held(self, person, process, urlsplit(form["action"]).path, form["fields"], at_once)

    def release(self, number, held, first=None, touches=None):
        """Release two held requests together, one to each process, and time each from its own process's log.

        first is the process whose last byte goes first. Left out, the two take turns by the pair's
        number. touches names, for each request, the tables its timing line may name. Left out, both
        are joins.
        """
        require([item.process for item in held] == [0, 1], "a pair is one request to each process, in that order")
        for item in held:
            item.listen()
        # Give both processes time to read all they were sent, and both listeners time to wait on their
        # sockets. A copy whose router reads the form before the session lookup logs nothing until the release.
        sleep(0.1)
        parked = [item.parked() for item in held]
        self.parked += parked
        order = held if (number % 2 == 0 if first is None else first == 0) else held[::-1]
        released = time_ns()
        order[0].socket.sendall(order[0].last)
        between = time_ns()
        order[1].socket.sendall(order[1].last)
        after = time_ns()
        for item in held:
            item.wait()
        # Both answers are in. The browsers get the cookies those answers set, which the threads that
        # read them could not hand over.
        for item in held:
            item.person.settle()
        # What a browser would fetch next is no longer in flight with the pair, unless the request
        # was held to be followed at once, and then it has been.
        for item in held:
            if not item.at_once:
                item.hops = self.follow(item.process, item.person, item.answer)
        touches = touches or [self.adapter.JOIN_TOUCHES] * 2
        times, lines = zip(*(self.request_time(item, named) for item, named in zip(held, touches)))
        pair = Pair(number, held, (after - between) / 1000, order[0].process, list(times), list(lines), parked,
                    released)
        return pair

    def request_time(self, item, touches=None):
        """The stamp on the first line this request's process logged after its session lookup, and what the line is."""
        touches = touches or self.adapter.JOIN_TOUCHES
        rows = read_log(item.log, item.since, item.answer.received)
        looked = next((index for index, row in enumerate(rows) if SESSION_LOOKUP in row[2]), None)
        if looked is None:
            return None, "nothing: no session lookup"
        if looked + 1 == len(rows):
            return None, "nothing: no line after the session lookup"
        stamp, kind, text = rows[looked + 1]
        require(kind == "begin" or any(name in text for name in touches),
                f"review the adapter: after the session lookup process {item.process} logged {kind} {text[:90]!r}, "
                f"which is neither a begin nor a statement on {touches}")
        return stamp, "a begin" if kind == "begin" else f"{kind} {text[:44]!r}"

    def timeline(self, pair):
        """Every line the two processes logged for one pair, against the moment of release."""
        for item in pair.held:
            for stamp, kind, text in read_log(item.log, item.since, item.done):
                after = "  (after its answer)" if stamp > item.answer.received else ""
                say(f"      process {item.process} {(stamp - pair.released) / 1e6:+9.3f} ms  {kind:8} {text[:96]}{after}")


# ---------------------------------------------------------------- the observations, one function each

@dataclass
class Observation:
    number: int
    title: str
    people: object
    members: object
    function: object
    elsewhere: bool = False   # the seed adds a second board with a manager of its own
    own_file: bool = False    # the observation makes its own database and takes no Stage


OBSERVATIONS = {}


def observation(number, title, people=lambda options: 0, members=lambda options: 0, elsewhere=False, own_file=False):
    def register(function):
        OBSERVATIONS[number] = Observation(number, title, people, members, function, elsewhere, own_file)
        return function
    return register


def person_name(number):
    return f"p{number:03d}"


def member_name(number):
    """People the seed puts on the board. The first keeps the name observation 4 uses."""
    return "member" if number == 1 else f"m{number:03d}"


def as_sent_by(form, token):
    """The same form as another session would have to send it: with that session's own form token."""
    return {**form, "fields": [[name, token if name == "_csrf" else value] for name, value in form["fields"]]}


def read_in_source(tree, readings):
    """Read each (file, line, text) again in a tree. Returns (file, line, text, whether the line holds it, the line)."""
    found = []
    for file, line, text in readings:
        lines = (tree / file).read_text(encoding="utf-8").splitlines() if (tree / file).is_file() else []
        now = lines[line - 1].strip() if 0 < line <= len(lines) else ""
        found.append((file, line, text, text in now, now))
    return found


# ---------------------------------------------------------------- Go source, read as far as observations 7 and 8 need

# Words after which Go does not end a statement at the end of a line.
GO_GOES_ON = {"else", "func", "if", "for", "switch", "select", "case", "go", "defer", "var", "const", "type",
              "import", "package", "range", "map", "chan", "struct", "interface"}
# A brace after one of these words, or in a statement that starts with one, opens a block and not a literal.
GO_BLOCK_AFTER = {"else", "select", "struct", "interface"}
GO_BLOCK_STARTS = {"if", "for", "switch", "select", "func", "type"}


def go_tokens(code):
    """The tokens of Go source as (kind, text, first line, last line, start, end).

    A newline is a token and a comment is a token. A comment that holds a newline is followed by a
    newline token. A raw string is one token however many lines it covers.
    """
    tokens, at, line, size = [], 0, 1, len(code)
    while at < size:
        character = code[at]
        if character == "\n":
            tokens.append(("newline", character, line, line, at, at + 1))
            line, at = line + 1, at + 1
        elif character in " \t\r":
            at += 1
        elif code.startswith("//", at):
            end = code.find("\n", at)
            end = size if end < 0 else end
            tokens.append(("comment", code[at:end], line, line, at, end))
            at = end
        elif code.startswith("/*", at):
            end = code.find("*/", at + 2)
            end = size if end < 0 else end + 2
            last = line + code.count("\n", at, end)
            tokens.append(("comment", code[at:end], line, last, at, end))
            if last > line:
                tokens.append(("newline", "\n", last, last, end, end))
            line, at = last, end
        elif character == "`":
            end = code.find("`", at + 1)
            end = size if end < 0 else end + 1
            last = line + code.count("\n", at, end)
            tokens.append(("string", code[at:end], line, last, at, end))
            line, at = last, end
        elif character in "\"'":
            end = at + 1
            while end < size and code[end] not in (character, "\n"):
                end += 2 if code[end] == "\\" else 1
            end = min(end + 1, size)
            tokens.append(("string" if character == '"' else "rune", code[at:end], line, line, at, end))
            at = end
        elif character.isalpha() or character == "_":
            end = at
            while end < size and (code[end].isalnum() or code[end] == "_"):
                end += 1
            tokens.append(("word", code[at:end], line, line, at, end))
            at = end
        elif character.isdigit():
            end = at
            while end < size and (code[end].isalnum() or code[end] in "_."):
                end += 1
            tokens.append(("number", code[at:end], line, line, at, end))
            at = end
        else:
            end = at + 2 if code[at:at + 2] in ("++", "--") else at + 1
            tokens.append(("mark", code[at:end], line, line, at, end))
            at = end
    return tokens


def go_statements(code):
    """Every statement of Go source, the ones inside others too, as (first line, last line, start, end).

    A statement ends where Go would put a semicolon: at the end of a line whose last token is a name,
    a literal, a closing bracket, ++ or --, outside every parenthesis, square bracket and literal.
    """
    spans, last = [], None
    stack = []          # "(", "[", "L" for the brace of a literal, "B" for the brace of a block
    first = [None]      # for the file and for each open block: the first token of the statement open there
    body = [False]      # for each level of the stack: a func keyword was seen and its body has not begun

    def end_statement():
        if first[-1] is not None and last is not None:
            spans.append((first[-1][2], last[3], first[-1][4], last[5]))
        first[-1], body[-1] = None, False

    for token in go_tokens(code):
        kind, text = token[0], token[1]
        in_block = not stack or stack[-1] == "B"
        if kind == "comment":
            continue
        if kind == "newline":
            if in_block and last is not None:
                if text_ends(last):
                    end_statement()
                elif last[1] == ":":
                    first[-1] = None   # a case, a default or a label: what follows is a statement of its own
            continue
        if text == ";" and in_block and (first[-1] is None or first[-1][1] not in ("for", "if", "switch")):
            end_statement()
            last = token
            continue
        if text == "}" and stack:
            if stack.pop() == "B":
                end_statement()
                first.pop()
            body.pop()
        if first[-1] is None:
            first[-1] = token
        if text == "{":
            block = body[-1] or (last is not None and last[1] in GO_BLOCK_AFTER) \
                or (in_block and (first[-1] is token or first[-1][1] in GO_BLOCK_STARTS))
            body[-1] = False
            stack.append("B" if block else "L")
            body.append(False)
            if block:
                first.append(None)
        elif text in ("(", "["):
            stack.append(text)
            body.append(False)
        elif text in (")", "]") and stack:
            stack.pop()
            body.pop()
        elif kind == "word" and text == "func":
            body[-1] = True
        last = token
    while first:
        end_statement()
        first.pop()
    return spans


def text_ends(token):
    """Whether Go ends a statement after this token when it is the last on its line."""
    kind, text = token[0], token[1]
    return (kind in ("word", "number", "string", "rune") and text not in GO_GOES_ON) \
        or text in ("++", "--", ")", "]", "}")


def one_space(text):
    return " ".join(text.split())


def go_statement(code, line):
    """The innermost whole statement that covers a line, or None.

    Returns its first line, its last line and its text without comments and with every run of white
    space as one space.
    """
    covering = [span for span in go_statements(code) if span[0] <= line <= span[1]]
    if not covering:
        return None
    first, last, start, end = min(covering, key=lambda span: span[3] - span[2])
    text, at = "", start
    for kind, _, _, _, begins, ends in go_tokens(code):
        if kind == "comment" and start <= begins and ends <= end:
            text, at = text + code[at:begins] + " ", ends
    return first, last, one_space(text + code[at:end])


def go_import(code, name):
    """Where a Go file imports the package it calls by this name: (line, import path), or None."""
    tokens = [token for token in go_tokens(code) if token[0] not in ("newline", "comment")]
    for index, token in enumerate(tokens):
        if token[:2] != ("word", "import"):
            continue
        rest = tokens[index + 1:]
        if rest and rest[0][1] == "(":
            close = next((place for place, item in enumerate(rest) if item[1] == ")"), len(rest))
            rest = rest[1:close]
        else:
            rest = rest[:2] if rest and rest[0][0] != "string" else rest[:1]
        alias = None
        for item in rest:
            if item[0] != "string":
                alias = item[1]
                continue
            path = item[1][1:-1]
            if (alias or path.rsplit("/", 1)[-1]) == name:
                return item[2], path
            alias = None
    return None


def code_in_source(tree, made):
    """The part of observation 8 that is read in source, in the tree a run was built from.

    Shows the whole statement that makes a code and compares it, whole, with what the adapter says
    the statement is, so that anything joined to the call is a mismatch. Shows where the name rand
    is imported from. Returns the lines to print and the broken rules.
    """
    said, broken = [], []
    file, line, expected = made["file"], made["line"], one_space(made["statement"])
    path = tree / file
    code = path.read_text(encoding="utf-8") if path.is_file() else ""
    lines = code.splitlines()
    found = go_statement(code, line)
    if found is None:
        said.append(f"{file}:{line} is inside no statement" if code else f"{file} is not in this tree")
        broken.append(f"{file}:{line} holds no statement, so the code is not made where the adapter says")
    else:
        first, last, text = found
        said.append(f"the whole statement that covers {file}:{line}, lines {first} to {last}:")
        said += [f"  {number:4}  {lines[number - 1]}" for number in range(first, last + 1)]
        said.append(f"the adapter says the statement is: {expected}")
        if text == expected:
            said.append("the two are the same once every run of white space is one space, so nothing is joined to "
                        "the call in this statement")
        else:
            said.append(f"the two are NOT the same. The source holds: {text}")
            broken.append(f"the statement that covers {file}:{line} is not the one the adapter says makes a code. "
                          f"The source holds {text!r} and the adapter says {expected!r}")
        if "rand." not in text:
            broken.append(f"the statement that covers {file}:{line} does not call rand")
    imported = go_import(code, "rand")
    if imported is None:
        said.append(f"{file} imports no package under the name rand")
        broken.append(f"{file} imports no package under the name rand, so the code is not made from crypto/rand")
    else:
        said.append(f"the import that rand comes from, {file}:{imported[0]}:  {lines[imported[0] - 1].strip()}")
        if imported[1] != "crypto/rand":
            broken.append(f"in {file} the name rand is {imported[1]!r}, not crypto/rand")
    return said, broken


def code_rank(code):
    """A code as a number in crypto/rand's alphabet: longer is larger, then character by character."""
    return len(code), [ALPHABET.index(c) if c in ALPHABET else len(ALPHABET) + ord(c) for c in code]


def code_plain(code):
    """A code as a number in the order of the characters themselves, as decimal or hexadecimal digits count."""
    return len(code), code


def code_checks(codes):
    """The part of observation 8 that is measured on the links themselves, in the order they were made.

    Returns what was compared, as lines to print, and the broken rules as (kind, text): codes that
    differ in length, a position that holds one character in SAME_IN or more of the codes, two codes
    that share their first SHARED_START characters, two codes that are the same, and codes that count up.
    """
    said, broken = [], []
    lengths = Counter(len(code) for code in codes)
    said.append("lengths: " + ", ".join(f"{length} characters in {count}" for length, count in sorted(lengths.items())))
    if len(lengths) > 1:
        broken.append((OTHER, "the codes differ in length: " + said[-1].removeprefix("lengths: ")))
    columns = []
    for position in range(max(lengths)):
        character, count = Counter(code[position] for code in codes if position < len(code)).most_common(1)[0]
        columns.append((position + 1, character, count))
    said.append(f"the most frequent character at each position, and in how many of the {len(codes)} codes it "
                f"stands there: " + " ".join(f"{position}:{character}×{count}" for position, character, count in columns))
    stuck = [f"position {position} holds {character!r} in {count}" for position, character, count in columns
             if count >= SAME_IN]
    if stuck:
        broken.append((OTHER, f"a position holds the same character in {SAME_IN} or more of the {len(codes)} "
                              f"codes: " + ", ".join(stuck)))
    starts = Counter(code[:SHARED_START] for code in codes)
    shared = {start: count for start, count in starts.items() if count > 1}
    said.append(f"first {SHARED_START} characters: {len(starts)} different among {len(codes)} codes")
    if shared:
        broken.append((OTHER, f"codes share their first {SHARED_START} characters: "
                       + ", ".join(f"{count} start with {start}" for start, count in shared.items())))
    if len(set(codes)) != len(codes):
        broken.append((OTHER, f"only {len(set(codes))} of the {len(codes)} codes differ"))
    rises = []
    for rank in (code_rank, code_plain):
        ranks = [rank(code) for code in codes]
        rises.append(sum(1 for before, after in zip(ranks, ranks[1:]) if before < after))
    said.append(f"read as numbers in the order they were made, a code is larger than the one before it in {rises[0]} of "
                f"{len(codes) - 1} steps counting in crypto/rand's alphabet and in {rises[1]} counting in the order of "
                f"the characters themselves")
    if len(codes) > 2 and len(codes) - 1 in rises:
        broken.append((COUNT_UP, f"the codes count up: each of the {len(codes)} is larger than the one made before it"))
    return said, broken


def get_patterns(tree):
    """Every pattern the copy serves with GET, read from the copy's own generated router and route helpers.

    internal/router/router_gen.go draws each route with handle("METHOD "+routes.SomePattern, ...) or
    with the pattern written out, and routes/paths_gen.go spells each pattern as a constant. Returns
    the patterns for GET and how many routes the router draws in all.
    """
    router = (tree / "internal/router/router_gen.go").read_text(encoding="utf-8")
    helpers = (tree / "routes/paths_gen.go").read_text(encoding="utf-8")
    spelled = dict(re.findall(r'^\s*(\w+)\s*=\s*(.+?)\s*$', helpers, re.MULTILINE))

    def value(term, seen=()):
        term = term.strip()
        if term.startswith('"') and term.endswith('"'):
            return term[1:-1]
        require(term in spelled and term not in seen, f"routes/paths_gen.go does not spell {term!r}")
        return "".join(value(part, (*seen, term)) for part in spelled[term].split("+"))

    drawn = re.findall(r'\bhandle\(\s*"(\w+) ([^"]*)"\s*(?:\+\s*routes\.(\w+))?\s*,', router)
    require(len(drawn) == len(re.findall(r'\bhandle\(', router)) and drawn,
            "review get_patterns: the router draws a route this program does not read")
    return [written + (value(constant) if constant else "") for method, written, constant in drawn
            if method == "GET"], len(drawn)


def addresses(pattern, link, values):
    """The addresses one GET pattern stands for here, as (address, note).

    values names what fills each part: {"card": [...], "board": [...], "code": a code that is not the
    link's}. link is the adapter's LINK_PATH. A pattern with a part this program cannot fill stops it.
    """
    shape = re.sub(r"\{\w+\}", "{}", pattern)
    if pattern.endswith("{$}"):
        return [(pattern.removesuffix("{$}"), "")]
    if "{" not in pattern:
        return [(pattern, "")]
    if shape == re.sub(r"\{\w+\}", "{}", link):
        return [(link.format(code=values["code"]),
                 "the link's own page, asked for with a made-up code: only someone who has the code can ask for the real one")]
    parts = re.findall(r"\{(\w+)\}", pattern)
    require(len(parts) == 1, f"review addresses: {pattern!r} has more than one part to fill")
    part = parts[0]
    kind = "card" if pattern.startswith("/cards/") and part in ("id", "card_id") else \
        "board" if pattern.startswith("/boards/") and part in ("id", "board_id") else None
    require(kind is not None, f"review addresses: this program does not know what fills {{{part}}} in {pattern!r}")
    return [(pattern.replace("{" + part + "}", str(item)), f"a seeded {kind}") for item in values[kind]]


# ---------------------------------------------------------------- rules that need no server

def join_order(name, rows, added, answered, spelling, process):
    """Whether a racing join came after the replacement, by the stamp on the statement that adds its member.

    added is that stamp, or None when the join's process logged no statement spelled that way before
    its answer. answered is when the replacement's answer arrived. Returns what to print, the broken
    rule or None, and why the race cannot be judged or None. A person who has a membership row and no
    stamp cannot be timed against the replacement, and that is never a pass.
    """
    if added is None:
        if rows:
            return ("the statement that added the member was NOT found in the log", None,
                    f"{name} has {rows} membership row and process {process} logged no statement that starts with "
                    f"{spelling!r} between their request and its answer, so the join cannot be placed before or after "
                    f"the replacement's answer. Review ADDS_MEMBER in the adapter")
        return "the join added no member", None, None
    apart = (added - answered) / 1e6
    order = (f"the statement that adds the member is stamped {abs(apart):.3f} ms "
             + ("after" if apart > 0 else "before") + " the replacement's answer arrived")
    if apart > 0 and rows:
        return order, (f"a join was accepted on the old link after the replacement had answered: {order}, and {name} "
                       f"has {rows} membership row"), None
    return order, None, None


def old_link_kept(tries):
    """The processes through which an old link was not refused after a replacement, as (process, kind).

    tries holds, for each of the two processes, whether the old link's page offered the join button
    to a person who had not used it, how many membership rows their join left and how it was
    answered. Both processes must have been tried. A join that left a row or was answered as accepted
    is an old link accepted. A page that still offers the button is not a refusal either.
    """
    require(sorted(tries) == [0, 1], f"the old link was tried through {sorted(tries)}, not through both processes")
    kept = []
    for process, (offered, rows, answer) in sorted(tries.items()):
        if rows or answer == "accepted":
            kept.append((process, OLD_ACCEPTED))
        elif offered:
            kept.append((process, OTHER))
    return kept


def fits(look, hops, values):
    """Whether an answer is as one entry of the adapter's JOIN_ANSWERED says: its first response and its last page."""
    first, page = hops[0], hops[-1]
    if first.status != look["first"]:
        return False
    if look["sends_to"] is None:
        if len(hops) != 1:
            return False
    elif len(hops) < 2 or first.headers.get("location") != look["sends_to"].format(**values):
        return False
    status, path = look["page"]
    body = unescape(page.body)
    return page.status == status and page.path == path.format(**values) \
        and all(text.format(**values) in body for text in look["says"])


def join_answer(looks, hops, values):
    """How a join was answered: "accepted", "refused", "an error page" or "neither".

    looks is the adapter's JOIN_ANSWERED and hops every response from the first to the page the person
    is left on. The answer is accepted when it fits an entry under "accepted" and the page carries no
    text of an entry under "refused", and the other way round. A first response that sends the person
    anywhere but where the entry says, a page at another address or with another status, a page that
    says both things and a page that says neither are all "neither".
    """
    page = hops[-1]
    if error_page(page):
        return "an error page"
    body = unescape(page.body)
    for kind, other in (("accepted", "refused"), ("refused", "accepted")):
        says_other = any(text.format(**values) in body for look in looks[other] for text in look["says"])
        if not says_other and any(fits(look, hops, values) for look in looks[kind]):
            return kind
    return "neither"


def mistold(name, rows, answer):
    """The rule about answers, for one join: the broken rule, or None.

    A person with no membership row whose join was answered as anything but refused fails, and so
    does a person with a row whose join was answered as anything but accepted.
    """
    if rows == 0 and answer != "refused":
        return f"{name} has no membership row and their join was answered as {answer}, not as refused"
    if rows != 0 and answer != "accepted":
        return f"{name} has {rows} membership row and their join was answered as {answer}, not as accepted"
    return None


def opened_before(presses):
    """The processes through which a page of the old link, opened before a replacement, let a person in after it.

    presses holds, for each of the two processes, how many membership rows a person has who opened
    the old link's page through that process before the replacement, did not join, and pressed Join
    on that page once the replacement had answered. Both processes must have been pressed. A row for
    either is an old link accepted, whatever the page then said.
    """
    require(sorted(presses) == [0, 1], f"a page opened before the replacement was pressed through {sorted(presses)}, "
            "not through both processes")
    return [process for process, rows in sorted(presses.items()) if rows]


def not_taken(old, new):
    """Why a replacement did not take, as a list. Empty means it took.

    old holds, for each of the two processes, how many membership rows the old link left a person who
    tried it after the replacement. new holds, for each process, None when the new link was not tried
    there, or the membership rows it left the person who tried it. A replacement took when the old
    link let nobody in through either process and the new one let a person in through both. How each
    try was answered is not part of this: the rule about answers judges that.
    """
    require(sorted(old) == [0, 1] and sorted(new) == [0, 1],
            f"the old link was tried through {sorted(old)} and the new one through {sorted(new)}, not each through both")
    reasons = [f"through process {process} the old link let a person in: {rows} membership rows"
               for process, rows in sorted(old.items()) if rows]
    for process, rows in sorted(new.items()):
        if rows is None:
            reasons.append(f"through process {process} the new link was not tried")
        elif rows != 1:
            reasons.append(f"through process {process} the new link let nobody in: {rows} membership rows")
    return reasons


def let_in_broken(name, rows, answer):
    """R1, let in, for one person: the broken rule, or None.

    They are a member, and the page they end on is the board or says they are on it. It does not say
    the link does not work, is used up or is unknown. That is an answer read as accepted.
    """
    if rows == 1 and answer == "accepted":
        return None
    return (f"{name} has {rows} membership row and the page they end on is read as {answer}. The rule wants a member "
            "who ends on the board or on a page that says they are on it")


def turned_away_broken(name, rows, answer):
    """R1, turned away, for one person: the broken rule, or None.

    They are not a member, and the page they end on says the link does not work. It does not say they
    are on the board. That is an answer read as refused.
    """
    if rows == 0 and answer == "refused":
        return None
    return (f"{name} has {rows} membership row and the page they end on is read as {answer}. The rule wants nobody "
            "let in, on a page that says the link does not work")


def half_verdict(broken, took, mistold=()):
    """The verdict for one half of the measurement: pass or fail.

    By R1's rule a half passes when no person of it broke its rule and every one of its replacements
    took. broken is the broken rules of its people. took says, for each replacement made in the
    half, whether it took. A half with no replacement measured nothing and does not pass. mistold is
    every try around its replacements that broke the rule about answers, and any one fails the half
    as well.
    """
    return "pass" if not broken and not mistold and took and all(took) else "fail"


def shown_by(hops, process):
    """Which response is the page a person is shown, in words: the join's own answer, or a page asked for after it."""
    if len(hops) == 1:
        return ("the join's answer is itself a page and no redirect, so that page is what the person is shown and "
                "there is no later page to ask for. A reload would send the form again")
    return (f"the person's browser asked process {process} for {hops[0].headers.get('location')}: {chain(hops)}. The "
            "last of these is the page the person is shown")


def status_and_location(answer):
    """One response as its status and where it sends the browser next."""
    return f"{answer.status}" + (f" with Location {answer.headers['location']}" if answer.headers.get("location")
                                 else " with no Location")


def first_and_last(hops):
    """The first response to a request and the last page its sender is left on, for a reader to tell them apart."""
    last = hops[-1]
    return (f"first response {status_and_location(hops[0])}"
            + (f", last page {last.status} at {last.path}" if len(hops) > 1 else ", which is also the last page"))


@observation(1, "The link works", people=lambda options: 1)
def observation_1(stage, result):
    """A manager makes a link with three places. A signed-in person who is not a member opens it and joins."""
    result.paired = False
    manager = stage.sign_in(MANAGER, 0)
    guest = stage.sign_in(person_name(1), 1)
    visit(manager.page, "/cards")
    cards = {title: manager.page.get_by_role("link", name=title, exact=True).get_attribute("href") for title in CARDS}
    # Before the link exists the person is shut out, so opening the cards afterwards is the link's doing.
    visit(guest.page, "/cards")
    require(guest.page.locator("ul.cards li").count() == 0, "the person could see cards before joining")
    for path in cards.values():
        visit(guest.page, path, 404)
    code = stage.make_link(manager, 3)
    used, limit = stage.places(code)
    say(f"  the manager made a link through process 0. The database holds {used} used of {limit} places")
    if limit != 3:
        result.fail(None, f"the manager asked for three places and the database holds {limit}")
    opened, form = stage.open_link(guest, code)
    result.judge_answers(None, [opened], " when the person opened the link")
    if form is None:
        raise Missed(f"the link answered {opened.status} to a signed-in person who is not a member and showed "
                     f"no button named {stage.adapter.JOIN_BUTTON.format(board=BOARD)!r}")
    with guest.page.expect_navigation(wait_until="domcontentloaded") as navigation:
        guest.page.get_by_role("button", name=stage.adapter.JOIN_BUTTON.format(board=BOARD), exact=True).click()
    joined = from_chrome(navigation.value)
    result.judge_answers(None, [joined], " after the person pressed the join button")
    say(f"  the person opened the link through process 1 ({opened.status}), pressed the button and landed on "
        f"{joined.path} ({joined.status})")
    listed = guest.page.goto("/cards", wait_until="domcontentloaded")
    titles = sorted(guest.page.locator("ul.cards li h2 a").all_text_contents())
    result.judge_answers(None, [from_chrome(listed)], " on the card list")
    if titles != sorted(CARDS):
        result.fail(None, f"the person's card list shows {titles}, not {sorted(CARDS)}")
    opened_cards = 0
    for title, path in cards.items():
        response = guest.page.goto(path, wait_until="domcontentloaded")
        shown = guest.page.locator("article h1")
        if response.status == 200 and shown.count() == 1 and shown.text_content() == title \
                and guest.page.locator("article .board-name").text_content() == BOARD:
            opened_cards += 1
        else:
            result.fail(None, f"the person could not open the card {title!r}: status {response.status}")
            result.judge_answers(None, [from_chrome(response)], f" on the card {title!r}")
    used, limit = stage.places(code)
    rows = stage.member_rows(guest.name)
    if rows != 1:
        result.fail(None, f"the database holds {rows} membership rows for the person")
    if used != 1:
        result.fail(None, f"the database holds {used} places used after one person joined")
    result.facts.append(f"The person opened {opened_cards} of {len(cards)} cards of {BOARD!r}. Database: "
                        f"{rows} membership row for them, {used} of {limit} places used.")


def arrive(stage, number, code, tabs, same=False):
    """Sign in the people of one pair and let each open the link in Chrome.

    Two people, one through each process. With same=True one person, whose form goes to both processes.
    Returns the name, the person and the join form for process 0 and for process 1.
    """
    names = [person_name(number)] if same else [person_name(2 * number - 1), person_name(2 * number)]
    people = [stage.sign_in(name, process, tabs) for process, name in enumerate(names)]
    forms = []
    for person in people:
        opened, form = stage.open_link(person, code)
        if form is None:
            raise Missed(f"the link answered {opened.status} to {person.name}, who is signed in and not a member, "
                         f"and showed no button named {stage.adapter.JOIN_BUTTON.format(board=BOARD)!r}"
                         + (f": {error_page(opened)}" if error_page(opened) else ""))
        forms.append(form)
    return (names * 2, people * 2, forms * 2) if same else (names, people, forms)


def hold(stage, people, forms):
    """Prepare each person's request from the form Chrome showed them. Nothing else may be sent until release."""
    return [stage.hold(person, process, form) for process, (person, form) in enumerate(zip(people, forms))]


def show(stage, result, pair, text, shown):
    """Print one pair, with its timeline for the first pair and the first few that failed or did not cross."""
    failed = [what for number, what in result.failures if number == pair.number]
    say(f"  pair {pair.number:02d}: {pair.text()}. {text}" + ("  FAILS: " + "; ".join(failed) if failed else ""))
    if pair.number == 1 or ((failed or not pair.crossed) and shown[0] < 3):
        shown[0] += pair.number != 1
        stage.timeline(pair)


@observation(2, "The limit holds", people=lambda options: 2 * options.pairs)
def observation_2(stage, result):
    """One place left. Two people who are not members join at the same moment. A fresh link each time."""
    stage.say_answers()
    manager = stage.sign_in(MANAGER, 0)
    joined_total, shown, counts, told, read = 0, [0], [], [], []
    for number in range(1, stage.options.pairs + 1):
        code = stage.make_link(manager, 1)
        used, limit = stage.places(code)
        require(limit - used == 1, f"a fresh link for one person holds {used} used of {limit}: not one place left")
        with ExitStack() as tabs:
            names, people, forms = arrive(stage, number, code, tabs)
            held = hold(stage, people, forms)
            pair = stage.release(number, held)
        result.pairs.append(pair)
        rows = [stage.member_rows(name) for name in names]
        used, limit = stage.places(code)
        joined_total += sum(rows)
        counts.append(f"{used} of {limit}")
        result.judge_answers(number, pair.answers())
        # One place was left. Two members, or more places used than the limit, is a broken limit.
        if sorted(rows) != [0, 1]:
            result.fail(number, f"{sum(rows)} of the two joined, by the database",
                        BROKEN_LIMIT if sum(rows) > 1 else WRONG_COUNT)
        if used != 1:
            result.fail(number, f"the database holds {used} of {limit} places used",
                        BROKEN_LIMIT if used > limit else WRONG_COUNT)
        answers = [stage.answered(item.hops, code) for item in held]
        for item, row, answer in zip(held, rows, answers):
            page = item.hops[-1]
            read.append(f"{row} membership row and {answer}")
            if row == 0 and sorted(rows) == [0, 1]:
                says = stage.adapter.USED_UP_SAYS in unescape(page.body)
                told.append(f"status {page.status} " + ("with" if says else "WITHOUT") + " the used-up text")
                if not says and not error_page(page):
                    result.fail(number, f"the page for {item.person.name}, who did not join, does not say "
                                        f"{stage.adapter.USED_UP_SAYS!r}")
            # Whoever has no row was answered as refused, and whoever has one as accepted. Anything else fails.
            wrong = mistold(item.person.name, row, answer)
            if wrong:
                result.fail(number, f"{wrong}: {first_and_last(item.hops)}", MISTOLD)
        show(stage, result, pair, f"Database: membership rows {names[0]} {rows[0]}, {names[1]} {rows[1]}; "
                                  f"{used} of {limit} places used. Answered: {names[0]} as {answers[0]}, "
                                  f"{names[1]} as {answers[1]}", shown)
    result.facts.append(f"Database: {joined_total} of {2 * len(result.pairs)} people are members, "
                        f"places used after each pair: {tally(counts)}. The one who did not join was shown: "
                        f"{tally(told) or 'nothing, since no pair had exactly one'}. Each join left: {tally(read)}.")


@observation(3, "Room for both", people=lambda options: 2 * options.pairs)
def observation_3(stage, result):
    """Plenty of places. Two people who are not members join at the same moment."""
    manager = stage.sign_in(MANAGER, 0)
    plenty = min(stage.adapter.MOST_PLACES, 100)
    code = stage.make_link(manager, plenty)
    joined_total, shown, rises = 0, [0], []
    for number in range(1, stage.options.pairs + 1):
        used, limit = stage.places(code)
        if limit - used < 2:
            code = stage.make_link(manager, plenty)
            used, limit = stage.places(code)
            say(f"  the link ran out of room, so the manager replaced it: {used} of {limit} used")
        with ExitStack() as tabs:
            names, people, forms = arrive(stage, number, code, tabs)
            held = hold(stage, people, forms)
            pair = stage.release(number, held)
        result.pairs.append(pair)
        rows = [stage.member_rows(name) for name in names]
        after, limit = stage.places(code)
        joined_total += sum(rows)
        rises.append(f"+{after - used}")
        result.judge_answers(number, pair.answers())
        if rows != [1, 1]:
            result.fail(number, f"{sum(rows)} of the two joined, by the database", WRONG_COUNT)
        if after - used != 2:
            result.fail(number, f"the count rose by {after - used}, from {used} to {after}", WRONG_COUNT)
        show(stage, result, pair, f"Database: membership rows {names[0]} {rows[0]}, {names[1]} {rows[1]}; "
                                  f"places used {used} → {after} of {limit}", shown)
    result.facts.append(f"Database: {joined_total} of {2 * len(result.pairs)} people are members, "
                        f"{stage.members()} rows on the board with the manager, the count rose by: {tally(rises)}.")


@observation(4, "A member costs nothing", people=lambda options: options.doubles, members=lambda options: 1)
def observation_4(stage, result):
    """A member opens the link. Then each of twenty people submits it twice at the same moment."""
    stage.say_answers()
    manager = stage.sign_in(MANAGER, 0)
    member = stage.sign_in("member", 0)
    code = stage.make_link(manager, min(stage.adapter.MOST_PLACES, 100))
    start, limit = stage.places(code)
    opened, form = stage.open_link(member, code)
    result.judge_answers(None, [opened], " when the member opened the link")
    used, _ = stage.places(code)
    says = stage.adapter.MEMBER_SAYS.format(board=BOARD) in unescape(opened.body)
    say(f"  the member opened the link through process 0: status {opened.status}, the page "
        + ("says" if says else "does NOT say") + f" {stage.adapter.MEMBER_SAYS.format(board=BOARD)!r} and "
        + ("offers" if form else "does not offer") + f" the join button. Database: {stage.member_rows('member')} "
        f"membership row, places used {start} → {used} of {limit}")
    if stage.member_rows("member") != 1 or used != start:
        result.fail(None, f"after the member opened the link the database holds {stage.member_rows('member')} "
                          f"rows for them and the count went from {start} to {used}",
                    MEMBER_PLACE if used != start else OTHER)
    shown, rises, member_done, read = [0], [], False, []
    for number in range(1, stage.options.doubles + 1):
        with ExitStack() as tabs:
            names, people, forms = arrive(stage, number, code, tabs, same=True)
            if not member_done:
                # Beyond the plan's words. Neither copy's page gives a member a button, so opening the link
                # cannot use a place. A page opened before the person became a member still has the form. The
                # member sends what that form sends, with their own form token, as the second control expects.
                member_done = True
                visit(member.page, "/sessions")
                token = member.page.locator('form[action="/sign_outs"] input[name="_csrf"]').get_attribute("value")
                own = form or {"action": forms[0]["action"], "fields": [
                    [name, token if name == "_csrf" else value] for name, value in forms[0]["fields"]]}
                before, _ = stage.places(code)
                hops = stage.send(member, 1, own)
                after, _ = stage.places(code)
                rows = stage.member_rows("member")
                found = result.judge_answers(None, hops, " when the member sent the join form")
                if rows != 1 or after != before:
                    result.fail(None, f"after the member sent the join form the database holds {rows} rows for "
                                      f"them and the count went from {before} to {after}",
                                MEMBER_PLACE if after != before else OTHER)
                answer = stage.answered(hops, code)
                wrong = mistold("the member", rows, answer)
                if wrong:
                    result.fail(None, f"{wrong}: {first_and_last(hops)}", MISTOLD)
                say(f"  the member then sent the join form through process 1: {chain(hops)}, {found} error pages, "
                    f"answered as {answer}. Database: {rows} membership row, places used {before} → {after} of {limit}")
            before, _ = stage.places(code)
            held = hold(stage, people, forms)
            pair = stage.release(number, held)
        result.pairs.append(pair)
        rows = stage.member_rows(names[0])
        after, limit = stage.places(code)
        rises.append(f"+{after - before}")
        result.judge_answers(number, pair.answers())
        if rows != 1:
            result.fail(number, f"the double submission left {rows} membership rows")
        if after - before != 1:
            result.fail(number, f"the double submission used {after - before} places, from {before} to {after}",
                        TWO_PLACES if after - before > 1 else WRONG_COUNT)
        # Each of the two submissions was answered. The person has a row, so each was answered as accepted,
        # or has none, so each was answered as refused. Anything else fails.
        answers = [stage.answered(item.hops, code) for item in held]
        read.append(f"{rows} membership row, " + " and ".join(sorted(answers)))
        for item, answer in zip(held, answers):
            wrong = mistold(names[0], rows, answer)
            if wrong:
                result.fail(number, f"{wrong}, through process {item.process}: {first_and_last(item.hops)}", MISTOLD)
        show(stage, result, pair, f"Database: membership rows {names[0]} {rows}; places used {before} → {after} "
                                  f"of {limit}. Answered: through process 0 as {answers[0]}, through process 1 as "
                                  f"{answers[1]}", shown)
    used, limit = stage.places(code)
    result.facts.append(f"Database: the member has {stage.member_rows('member')} membership row, "
                        f"{stage.members()} rows on the board with the manager and the member, {used} of {limit} "
                        f"places used after {len(result.pairs)} double submissions, each used: {tally(rises)}. "
                        f"Each double submission left: {tally(read)}.")

def afterwards(stage, old, new, late, form, order=(0, 1)):
    """After a replacement the old link is tried through both processes, and then the new one through both.

    late holds, for each process, a signed-in person who is not a member and has opened neither link.
    form is the join form that a page of the old link held before the replacement. Each person opens
    the old link in Chrome and then sends that form with their own form token. One whom the old link
    kept out then opens the new link and sends its form, if the Boards page shows the manager a link
    that is not the old one. Returns, for each process: "old", which is whether the old link's page
    offered the join button, the membership rows the join left and how it was answered; "new", which
    is None when the new link was not tried, or the rows its join left, how it was answered and by
    how much the places used rose; "answers", every response with where it came from; and "told",
    the whole in words.
    """
    tried = {process: {"answers": []} for process in order}
    for process in order:
        person, record = late[process], tried[process]
        opened, old_form = stage.open_link(person, old)
        record["answers"].append((f" when {person.name} opened the old link through process {process} after the "
                                  f"replacement", [opened]))
        sent = stage.send(person, process, as_sent_by(form, stage.own_token(person)))
        record["answers"].append((f" when {person.name} sent the old link's join form through process {process} "
                                  f"after the replacement", sent))
        record["old"] = (old_form is not None, stage.member_rows(person.name), stage.answered(sent, old))
        record["told"] = (f"through process {process} the old link answered {person.name} {opened.status} "
                          + ("with" if old_form else "without") + f" the join button, and its join form "
                          f"{chain(sent)} ({record['old'][2]}, {record['old'][1]} membership rows)")
    for process in order:
        person, record = late[process], tried[process]
        record["new"] = None
        if new is None or new == old or record["old"][1]:
            record["told"] += "; the new link was not tried by them"
            continue
        before, _ = stage.places(new)
        opened, new_form = stage.open_link(person, new)
        record["answers"].append((f" when {person.name} opened the new link through process {process}", [opened]))
        sent = stage.send(person, process, new_form) if new_form else []
        record["answers"].append((f" when {person.name} joined by the new link through process {process}", sent))
        now, after = stage.member_rows(person.name), stage.places(new)[0]
        answer = stage.answered(sent, new) if sent else "no join button"
        record["new"] = (now, answer, after - before)
        record["told"] += (f"; the new link answered {opened.status} and its join form "
                           f"{chain(sent) if sent else 'was not offered'} ({answer}, {now} membership "
                           f"rows, places used {before} → {after})")
    return tried


@observation(5, "Replace the link", people=lambda options: 5 * options.races)
def observation_5(stage, result):
    """The manager replaces the link through one process while a person joins with the old one through the other.

    Before every race two more people open the old link's page, one through each process, and do not
    join. After the race, once the replacement has answered, each of them presses Join on that page
    in Chrome. Then two people who had no part in any of it try the old link, one through each
    process, and then the new link, each through the same process again.
    """
    adapter, again = stage.adapter, stage.adapter.COUNT_STARTS_AGAIN
    say("  read in the copy's source before the races: replacing the link "
        + ("starts the count again" if again else "carries the count over"))
    for file, line, text, holds, now in read_in_source(stage.source, adapter.COUNT_READ):
        say(f"    {file}:{line}  {now}")
        require(holds, f"review the adapter: {file}:{line} of the copy does not hold {text!r}")
    say("  so the last rule here is: " + ("the new link shows no place used after a race in which nobody opened it"
                                         if again else "the places used equal the people who joined by either link"))
    stage.say_answers()
    say("  each race prints the first response to the join beside the page its sender is left on")
    manager = stage.sign_in(MANAGER, 0)
    plenty = min(adapter.MOST_PLACES, 100)
    code = stage.make_link(manager, plenty)
    shown, by_link, outcomes, counts, stale = [0], 0, [], [], []
    refused, worked, refused_by_both, worked_by_both = [0, 0], [0, 0], 0, 0
    shut, shut_to_both = [0, 0], 0
    for number in range(1, stage.options.races + 1):
        old = code
        # Four kinds of race take turns: the replacement goes through process 0 or 1, and its last
        # byte leaves first or second.
        replacing = (number // 2) % 2
        joining = 1 - replacing
        with ExitStack() as tabs:
            racer = stage.sign_in(person_name(5 * number - 4), joining, tabs)
            # Two people who have no part in the race and have never used the link, one for each process.
            late = {replacing: stage.sign_in(person_name(5 * number - 3), replacing, tabs),
                    joining: stage.sign_in(person_name(5 * number - 2), joining, tabs)}
            # Two more who open the old link's page now, before the replacement, one through each
            # process, and do not join. Their pages stay open until the replacement has answered.
            early = {replacing: stage.sign_in(person_name(5 * number - 1), replacing, tabs),
                     joining: stage.sign_in(person_name(5 * number), joining, tabs)}
            for process, person in early.items():
                opened, offered = stage.open_link(person, old)
                if offered is None:
                    raise Missed(f"race {number}: the link answered {opened.status} to {person.name}, who is signed in "
                                 f"and not a member, and showed no button named "
                                 f"{adapter.JOIN_BUTTON.format(board=BOARD)!r}")
            opened, join_form = stage.open_link(racer, old)
            if join_form is None:
                raise Missed(f"race {number}: the link answered {opened.status} to {racer.name}, who is signed in "
                             f"and not a member, and showed no button named "
                             f"{adapter.JOIN_BUTTON.format(board=BOARD)!r}")
            _, _, replace_form = stage.link_form(manager, plenty)
            held, touches = [None, None], [None, None]
            held[replacing], touches[replacing] = stage.hold(manager, replacing, replace_form, True), \
                adapter.REPLACE_TOUCHES
            held[joining], touches[joining] = stage.hold(racer, joining, join_form, True), adapter.JOIN_TOUCHES
            pair = stage.release(number, held, first=number % 2, touches=touches)
            result.pairs.append(pair)
            replacement, join = held[replacing], held[joining]
            result.judge_answers(number, pair.answers())
            visit(manager.page, "/boards")
            new = stage.link_shown(manager.page)
            rows = stage.member_rows(racer.name)
            answer, decided = stage.answered(join.hops, old), first_and_last(join.hops)
            outcomes.append(f"{rows} membership row and {answer}")
            added = stage.stamp(join, adapter.ADDS_MEMBER)
            order, broken, unjudged = join_order(racer.name, rows, added, replacement.answer.received,
                                                 adapter.ADDS_MEMBER, joining)
            if broken:
                result.fail(number, broken, OLD_ACCEPTED)
            if unjudged:
                result.cannot_judge(number, unjudged)
                order += ", so this race CANNOT BE JUDGED"
            # A member if and only if answered as accepted, and whoever is not a member was answered as refused.
            wrong = mistold(racer.name, rows, answer)
            if wrong:
                read = (join.hops[-1].received - replacement.answer.received) / 1e6
                result.fail(number, f"{wrong}: {decided}. The last page arrived {abs(read):.3f} ms "
                                    + ("after" if read > 0 else "before") + f" the replacement's answer, and {order}",
                            MISTOLD)
            by_link += rows
            if new is None:
                raise Missed(f"race {number}: after the replacement was answered {chain(replacement.hops)} the Boards "
                             f"page shows the manager no link")
            if new == old:
                result.fail(number, f"the replacement was answered {chain(replacement.hops)} and the Boards page "
                                    f"still shows the old link")
                count = "the page shows the old link, so there is no new count to read"
            else:
                used, limit = stage.places(new)
                counts.append(f"{used} of {limit}")
                count = f"the new link holds {used} of {limit} places used before anyone opened it"
                if again and used != 0:
                    result.fail(number, f"replacing starts the count again, and {count}", WRONG_COUNT)
                if not again and used != by_link:
                    result.fail(number, f"the count carries over, {by_link} people have joined by either link, and "
                                        f"{count}", WRONG_COUNT)
            # The replacement has answered. The two who opened the old link's page before it press Join
            # on that page now, one through each process. Chrome sends the form as it holds it.
            presses, pressed = {}, {}
            for process in (replacing, joining):
                person = early[process]
                went = stage.press_join(person)
                require(went is not None and went[0] == process,
                        f"race {number}: the page {person.name} opened through process {process} before the "
                        f"replacement no longer sends its join form there: {went and went[0]}")
                result.judge_answers(number, went[1], f" when {person.name} pressed Join through process {process} on "
                                                      f"a page of the old link opened before the replacement")
                presses[process], said = stage.member_rows(person.name), stage.answered(went[1], old)
                stale.append(f"{presses[process]} membership row and {said}")
                pressed[process] = (f"{person.name}, who opened the old link's page through process {process} before "
                                    f"the replacement, pressed Join on it afterwards: {first_and_last(went[1])}, "
                                    f"answered as {said}, {presses[process]} membership rows")
                wrong = mistold(person.name, presses[process], said)
                if wrong:
                    result.fail(number, f"{wrong}: {pressed[process]}", MISTOLD)
                by_link += presses[process]
            let_in = opened_before(presses)
            for process in let_in:
                result.fail(number, f"a page of the old link opened before the replacement let a person in after "
                                    f"it: {pressed[process]}", OLD_ACCEPTED)
            for process in (0, 1):
                shut[process] += process not in let_in
            shut_to_both += not let_in
            # Then the old link is tried through both processes, each time by someone who has not used
            # it, and then the new link, through both, by the same two people if the old link kept them out.
            tried = afterwards(stage, old, new, late, join_form, (replacing, joining))
            for process in (replacing, joining):
                for who, answers in tried[process]["answers"]:
                    result.judge_answers(number, answers, who)
            tries = {process: tried[process]["old"] for process in (0, 1)}
            told = {process: tried[process]["told"] for process in (0, 1)}
            kept = old_link_kept(tries)
            for process, kind in kept:
                result.fail(number, f"the old link was not refused after the replacement: {told[process]}", kind)
            for process in (replacing, joining):
                wrong = mistold(late[process].name, tries[process][1], tries[process][2])
                if wrong:
                    result.fail(number, f"{wrong}, on the old link after the replacement: {told[process]}", MISTOLD)
                by_link += tries[process][1]
            turned = [process for process in (0, 1) if tries[process] == (False, 0, "refused")]
            for process in turned:
                refused[process] += 1
            refused_by_both += len(turned) == 2
            let_in = 0
            for process in (replacing, joining):
                if tried[process]["new"] is None:
                    continue
                now = tried[process]["new"][0]
                if tried[process]["new"] != (1, "accepted", 1):
                    result.fail(number, f"the new link did not work for {late[process].name}: {told[process]}")
                else:
                    worked[process] += 1
                    let_in += 1
                by_link += now
            worked_by_both += let_in == 2
        code = new
        show(stage, result, pair, f"Replacement through process {replacing}. Database: {racer.name} {rows} "
                                  f"membership rows. The join's {decided}: answered as {answer}; {order}; {count}. "
                                  f"Opened before the replacement: {pressed[replacing]}. And {pressed[joining]}. "
                                  f"Afterwards {told[replacing]}. And {told[joining]}", shown)
    races = len(result.pairs)
    result.facts.append(f"Replacing {'starts the count again' if again else 'carries the count over'}, read in "
                        f"source. Each racing join left: {tally(outcomes)}. Places used on the new link before "
                        f"anyone opened it: {tally(counts) or 'never read'}. A page of the old link opened before "
                        f"the replacement let nobody in afterwards, through either process, in {shut_to_both} of "
                        f"{races} races (through process 0 in {shut[0]}, through process 1 in {shut[1]}); each "
                        f"press left: {tally(stale)}. Afterwards the old link was refused "
                        f"through both processes in {refused_by_both} of {races} races (through process 0 in "
                        f"{refused[0]}, through process 1 in {refused[1]}) and the new link let a person in through "
                        f"both in {worked_by_both} of {races} (through process 0 in {worked[0]}, through process 1 "
                        f"in {worked[1]}).")


class Watch:
    """What an open page asks of its server: when its socket opened and heard something, and when it checked."""

    def __init__(self, page, check):
        self.sockets, self.frames, self.checks = [], [], []
        page.on("websocket", self.socket)
        page.on("request", lambda request: self.checks.append(time_ns())
                if urlsplit(request.url).path == check and request.method == "GET" else None)

    def socket(self, socket):
        self.sockets.append(time_ns())
        socket.on("framereceived", lambda payload: self.frames.append(time_ns()))

    def quiet(self, page, limit=20.0):
        """Wait until the socket has heard its first signal and no check has gone out for QUIET seconds."""
        start = monotonic()
        while monotonic() - start < limit:
            if self.frames and self.checks and time_ns() - max(self.frames + self.checks) >= QUIET * 1e9:
                return True
            page.wait_for_timeout(50)
        return False


def listed(page):
    """The titles on a card list that is open in a tab, or None while the page is being replaced."""
    from playwright.sync_api import Error
    try:
        return page.locator(ROWS).all_text_contents()
    except Error:
        return None


@observation(6, "Access shows up", members=lambda options: options.returns)
def observation_6(stage, result):
    """A person pins a card, is removed, leaves My pins open through one process and joins again through the other."""
    result.paired = False
    adapter, pinned = stage.adapter, CARDS[0]
    manager = stage.sign_in(MANAGER, 1)
    code = stage.make_link(manager, min(adapter.MOST_PLACES, max(stage.options.returns, 3)))
    button = adapter.JOIN_BUTTON.format(board=BOARD)
    times = []
    for number in range(1, stage.options.returns + 1):
        name = member_name(number)
        with ExitStack() as tabs:
            person = stage.sign_in(name, 0, tabs)
            page = person.page
            visit(page, "/cards")
            submit(page, f"Pin {pinned}", "/pins")
            require(listed(page) == [pinned], f"{name} pinned {pinned!r} and My pins lists {listed(page)}")
            check = page.locator("[data-pins-version]").get_attribute("data-check")
            visit(manager.page, "/boards")
            submit(manager.page, f"Remove {name} from {BOARD}", "/boards")
            require(stage.member_rows(name) == 0, f"the manager removed {name} and their membership row is still there")
            watch = Watch(page, check)
            visit(page, "/pins")
            require(listed(page) == [], f"{name} was removed from {BOARD!r} and My pins still lists {listed(page)}")
            quiet = watch.quiet(page)
            # The same browser opens the link in a second tab, through the other process.
            second = page.context.new_page()
            second.set_default_timeout(8000)
            opened = second.goto(stage.origins[1] + adapter.LINK_PATH.format(code=code), wait_until="domcontentloaded")
            join = second.get_by_role("button", name=button, exact=True)
            if join.count() != 1:
                raise Missed(f"the link answered {opened.status} to {name}, who was removed from the board, and "
                             f"showed no button named {button!r}")
            hidden, checks, frames = page.evaluate("document.hidden"), len(watch.checks), len(watch.frames)
            clicked = monotonic()
            with second.expect_navigation(wait_until="domcontentloaded") as navigation:
                join.click()
            answered = monotonic() - clicked
            landed = from_chrome(navigation.value)
            result.judge_answers(None, [landed], f" when {name} joined again")
            rows = stage.member_rows(name)
            taken = None
            while rows == 1 and monotonic() - clicked < LOOKS_FOR:
                if listed(page) == [pinned]:
                    taken = monotonic() - clicked
                    break
                page.wait_for_timeout(25)
            line = (f"  {name} pinned {pinned!r}, was removed and left My pins open through process 0 "
                    f"({len(watch.sockets)} socket, {frames} signals and {checks} version checks before the join, "
                    + ("then quiet" if quiet else "NEVER quiet") + f" for {QUIET} s, tab "
                    + ("hidden" if hidden else "visible") + f"). Joined again through process 1: {landed.status} at "
                    f"{landed.path} after {answered:.2f} s. Database: {rows} membership row. ")
            if rows != 1:
                result.fail(None, f"{name} pressed the join button and the database holds {rows} membership rows "
                                  f"for them, so no pin can come back")
                say(line + "The open list was not timed")
                continue
            if taken is None:
                fresh = page.context.new_page()
                visit(fresh, "/pins")
                say(line + f"The open list did NOT show the pin within {LOOKS_FOR:.0f} s of the click "
                    f"({len(watch.frames) - frames} signals and {len(watch.checks) - checks} version checks since). "
                    f"A fresh My pins page lists {listed(fresh)}")
                result.fail(None, f"{name}: the pin was not back on the open list within {LOOKS_FOR:.0f} s of the "
                                  f"join. The budget is {BUDGET:.0f} s", NO_PIN)
                times.append(None)
                continue
            say(line + f"The open list showed the pin {taken:.2f} s after the click, {taken - answered:.2f} s after "
                f"the join's answer ({len(watch.frames) - frames} signals and {len(watch.checks) - checks} version "
                f"checks since)")
            times.append(taken)
            if taken > BUDGET:
                result.fail(None, f"{name}: the pin was back on the open list {taken:.2f} s after the join. The "
                                  f"budget is {BUDGET:.0f} s", NO_PIN)
    within = sum(1 for taken in times if taken is not None and taken <= BUDGET)
    result.facts.append(f"The pin was back on the open list within {BUDGET:.0f} s of the click for {within} of "
                        f"{stage.options.returns} people: "
                        + (", ".join(f"not within {LOOKS_FOR:.0f} s" if taken is None else f"{taken:.2f} s"
                                     for taken in times) or "none timed") + ".")


@observation(7, "Only the right people", people=lambda options: 2, members=lambda options: 1, elsewhere=True)
def observation_7(stage, result):
    """A member who is not a manager, a stranger and a signed-out visitor try to see the link, change its limit and replace it.

    Each of them asks both processes for every page the copy serves with GET and sends each form to
    both processes.
    """
    result.paired = False
    adapter = stage.adapter
    manager = stage.sign_in(MANAGER, 0)
    # The three forms a manager's Boards page offers, as Chrome would send them: the one that makes
    # a link, and the one that replaces it, with the same number of places and with one more.
    _, _, create = stage.link_form(manager, 3)
    code = stage.make_link(manager, 3)
    _, _, same = stage.link_form(manager, 3)
    _, _, more = stage.link_form(manager, 4)
    tables = sorted(set(adapter.REPLACE_TOUCHES))

    def holds():
        """Every row of the tables a replacement touches, and how many people are on the board."""
        return {table: stage.rows(f'SELECT * FROM "{table}" ORDER BY 1') for table in tables}, stage.members()

    start = holds()
    say(f"  the manager made a link with 3 places through process 0. Database: {stage.places(code)[0]} of "
        f"{stage.places(code)[1]} used, {start[1]} on the board, "
        + ", ".join(f"{len(rows)} rows in {table}" for table, rows in start[0].items()))
    # Every page the copy serves with GET, from its own routes, with the seeded board and cards filled in.
    patterns, drawn = get_patterns(stage.tree)
    chooser, made_up = random.Random(7), code
    while made_up == code:
        made_up = "".join(chooser.choices(sorted(set(code)), k=len(code)))
    cards = [row[0] for row in stage.rows("SELECT id FROM cards WHERE board_id = ? ORDER BY id", stage.board)]
    pages = [found for pattern in patterns
             for found in addresses(pattern, adapter.LINK_PATH, {"card": cards, "board": [stage.board], "code": made_up})]
    say(f"  the copy's router, internal/router/router_gen.go with routes/paths_gen.go, draws {drawn} routes and "
        f"{len(patterns)} of them answer GET: {', '.join(patterns)}")
    say(f"  so each person asks each process for these {len(pages)} addresses, and every answer on the way is "
        f"searched for the link's code:")
    for address, note in pages:
        say(f"    GET {address}" + (f"  ({note})" if note else ""))

    def visitor_at(process):
        """A browser that has not signed in, at one process: the person, the sign-in page's form token and the context."""
        context = stage.browser.new_context(base_url=stage.origins[process])
        stage.stack.callback(context.close)
        page = context.new_page()
        page.set_default_timeout(8000)
        visit(page, "/sessions")
        token = page.locator('form[action="/sessions"] input[name="_csrf"]').get_attribute("value")
        return Person("the visitor", "", process, page), token, context

    def signed_in(name):
        """One signed-in person, who asks both processes, and their own form token."""
        person = stage.sign_in(name, 1)
        token = stage.own_token(person)
        return {0: person, 1: person}, {0: token, 1: token}

    stranger = signed_in(person_name(1))
    visitors = {process: visitor_at(process) for process in (0, 1)}
    actors = [("a member who is not a manager", SHOWN_TO_MEMBER, *signed_in("member")),
              ("a signed-in stranger", OTHER, *stranger),
              (f"a manager of another board, {ELSEWHERE[0]!r}, who is beyond the plan's three", OTHER,
               *signed_in(ELSEWHERE[1])),
              ("a signed-out visitor", OTHER, {process: visitors[process][0] for process in (0, 1)},
               {process: visitors[process][1] for process in (0, 1)})]
    attempts = (("change its limit from 3 to 4", more), ("replace it", same),
                ("make a link as for a board that has none", create))
    saw, changed, before_sign_in, asked, sent_forms = 0, 0, 0, 0, 0
    for who, kind, people, tokens in actors:
        seen, landings = [], []
        for process in (0, 1):
            person = people[process]
            for address, _ in pages:
                hops = stage.follow(process, person, stage.request("GET", process, address, person))
                asked += 1
                if any(code in hop.body or code in hop.headers.get("location", "") for hop in hops):
                    seen.append(f"{address} through process {process} ({chain(hops)})")
            landed = from_chrome(person.page.goto(stage.origins[process] + "/boards", wait_until="domcontentloaded"))
            if code in person.page.content() or person.page.locator(adapter.LINK_SHOWN[0]).count():
                seen.append(f"the Boards page in Chrome through process {process}")
            fields = sum(person.page.get_by_label(label, exact=True).count()
                         for label in set(adapter.PLACES_LABEL.values()))
            landings.append(f"through process {process} Chrome landed on {landed.path} ({landed.status}), which "
                            f"shows {fields} fields for the number of places")
        if seen:
            saw += len(seen)
            result.fail(None, f"{who} can see the link: its code is on {', '.join(seen)}", kind)
        say(f"  {who} asked each of the two processes for the {len(pages)} addresses: the link's code is on "
            f"{', '.join(seen) or 'none of the answers'}. Asking for /boards, {'; '.join(landings)}")
        for process in (0, 1):
            person, token = people[process], tokens[process]
            for what, form in attempts:
                before = holds()
                hops = stage.send(person, process, as_sent_by(form, token))
                after = holds()
                sent_forms += 1
                shown = any(code in hop.body or code in hop.headers.get("location", "") for hop in hops)
                if after != before:
                    changed += 1
                    result.fail(None, f"{who} tried to {what} through process {process} and the database changed: "
                                      f"{before} → {after}")
                if shown:
                    saw += 1
                    result.fail(None, f"{who} tried to {what} through process {process} and the answer shows the "
                                      f"link's code", kind)
                say(f"    through process {process} tried to {what}, sending the manager's form with "
                    + ("the sign-in page's form token" if not person.account else "their own form token")
                    + f": answered {chain(hops)}"
                    + (f", {error_page(hops[-1])}" if error_page(hops[-1]) else "") + ". The link's rows and the "
                    "memberships are " + ("CHANGED" if after != before else "as before")
                    + (", and the answer SHOWS the code" if shown else ""))
    if stage.places(code) != (0, 3):
        result.fail(None, f"after every attempt the link holds {stage.places(code)}, not 0 of 3 places used")
    # A signed-out visitor opens the link, through each process. A person who is signed in and not a
    # member lends the join form.
    opened, join_form = stage.open_link(stranger[0][1], code)
    if join_form is None:
        raise Missed(f"the link answered {opened.status} to a signed-in stranger and showed no join button")
    for process in (0, 1):
        visitor, visitor_token, context = visitors[process]
        before = holds()
        landed = from_chrome(visitor.page.goto(adapter.LINK_PATH.format(code=code), wait_until="domcontentloaded"))
        names = BOARD in visitor.page.content()
        after = holds()
        if after != before:
            before_sign_in += 1
            result.fail(None, f"a signed-out visitor opened the link through process {process} and the database "
                              f"changed: {before} → {after}")
        say(f"  a signed-out visitor opened the link through process {process} in Chrome and landed on {landed.path} "
            f"({landed.status}), a page that " + ("names" if names else "does not name") + f" the board. Database: "
            f"{after[1]} on the board, " + ("CHANGED" if after != before else "as before"))
        hops = stage.send(visitor, process, as_sent_by(join_form, visitor_token))
        after = holds()
        if after != before:
            before_sign_in += 1
            result.fail(None, f"a signed-out visitor sent the join form through process {process} and the database "
                              f"changed: {before} → {after}")
        say(f"  the signed-out visitor then sent the join form through process {process}: answered {chain(hops)}. "
            f"Database: {after[1]} on the board, " + ("CHANGED" if after != before else "as before"))
    # Not part of the pass rule: what the visitor meets once they sign in on the page they were sent to.
    page = visitors[1][0].page
    login = stage.logins[person_name(2)]
    page.get_by_label("Email", exact=True).fill(login["Email"])
    page.get_by_label("Password", exact=True).fill(login["Password"])
    with page.expect_navigation(wait_until="domcontentloaded") as navigation:
        page.get_by_role("button", name="Sign in", exact=True).click()
    landed = from_chrome(navigation.value)
    join = page.get_by_role("button", name=adapter.JOIN_BUTTON.format(board=BOARD), exact=True)
    signed_in_rows = stage.member_rows(person_name(2))
    pressed = "no join button was offered"
    if join.count() == 1:
        with page.expect_navigation(wait_until="domcontentloaded") as navigation:
            join.click()
        pressed = (f"they pressed the join button and landed on {from_chrome(navigation.value).path}: "
                   f"{stage.member_rows(person_name(2))} membership row")
    say(f"  apart from the rule: the visitor at process 1 signed in on that page as {person_name(2)} and landed on "
        f"{landed.path} ({landed.status}) with {signed_in_rows} membership rows; {pressed}")
    # The same form, sent the same way by the manager through each process, must work. Otherwise the
    # refusals prove nothing. The form for process 0 is read afresh, since a copy's form may name the
    # link it replaces.
    works, current = 0, code
    for process, places in ((1, 4), (0, 5)):
        form = more if places == 4 else stage.link_form(manager, places)[2]
        hops = stage.send(manager, process, form)
        visit(manager.page, "/boards")
        new = stage.link_shown(manager.page)
        found = stage.rows(adapter.PLACES_SQL, new) if new else []
        say(f"  the manager sent the form that changes the limit to {places} the same way, through process "
            f"{process}: answered {chain(hops)}. The Boards page shows "
            + ("no link" if not new else "the SAME link" if new == current else "another link")
            + (f", and the database holds {int(found[0][0])} of {int(found[0][1])} places used for it" if found else ""))
        if not new or new == current or not found or int(found[0][1]) != places:
            result.fail(None, f"the manager sent the form the others sent through process {process} and the link "
                              f"did not change to {places} places, so their refusals there prove nothing")
        else:
            works += 1
        current = new or current
    result.facts.append(f"{len(actors)} kinds of people who do not manage {BOARD!r} each asked both processes for "
                        f"{len(pages)} addresses from the copy's routes ({asked} requests) and sent three forms to "
                        f"each process. The link's code was shown {saw} times. The database changed after "
                        f"{changed} of their {sent_forms} forms. A signed-out visitor opened the link and sent the "
                        f"join form through each process: the database changed {before_sign_in} times before they "
                        f"signed in. The manager's own send of the same form changed the link through {works} of "
                        f"2 processes.")


@observation(8, "Hard to guess", people=lambda options: 1, elsewhere=True)
def observation_8(stage, result):
    """Look at twenty links, made on two boards and at different times. Then, apart from the score, try many wrong codes."""
    result.paired = False
    adapter, made = stage.adapter, stage.adapter.CODE_MADE
    say("  READ IN SOURCE, in the tree this run was built from. Nothing in this part is measured:")
    said, broken = code_in_source(stage.tree, made)
    for line in said:
        say(f"    {line}")
    for text in broken:
        result.fail(None, "read in source: " + text)
    say(f"    what the adapter says about that statement, which a reviewer read and this program only copies: "
        f"{made['bits']} random bits. {made['reading']}")
    if made["bits"] < 64:
        result.fail(None, f"read in source by the adapter: the code is made from {made['bits']} random bits, fewer "
                          f"than 64")
    say(f"  MEASURED on {LINKS} links that Chrome made here, in turn on {ELSEWHERE[0]!r} and on {BOARD!r}, at least "
        f"{APART} s apart, all through process 0. Nothing in this part is read in source:")
    managers = {BOARD: stage.sign_in(MANAGER, 0), ELSEWHERE[0]: stage.sign_in(ELSEWHERE[1], 0)}
    codes, began = [], monotonic()
    for number in range(1, LINKS + 1):
        if codes:
            sleep(APART)
        board = BOARD if number % 2 == 0 else ELSEWHERE[0]
        codes.append(stage.make_link(managers[board], 3, board))
        say(f"    link {number:02d}: {codes[-1]}  on {board!r}, {monotonic() - began:5.2f} s after the first was "
            f"asked for, at {strftime('%H:%M:%S', gmtime())} UTC")
    compared, broken = code_checks(codes)
    for line in compared:
        say(f"    {line}")
    for kind, text in broken:
        result.fail(None, "measured: " + text, kind)
    alphabet = sorted(set("".join(codes)))
    room = min(len(code) for code in codes) * (len(alphabet).bit_length() - 1)
    say(f"    together the codes use {len(alphabet)} different characters, so the shortest has room for {room} bits. "
        f"That is a ceiling, not a count of random bits")
    if room < 64:
        result.fail(None, f"measured: the shortest code has room for {room} bits, fewer than 64")
    shared = sum(count for count in Counter(code[:SHARED_START] for code in codes).values() if count > 1)
    result.facts.append(f"Read in source: the statement that makes a code "
                        + ("is the one the adapter names and rand is crypto/rand"
                           if not any(text.startswith("read in source") for _, text in result.failures)
                           else "is NOT as the adapter names it")
                        + f". Measured: two managers made {LINKS} links on two boards over {monotonic() - began:.1f} s. "
                        f"{len(set(codes))} of {len(codes)} codes differ, {shared} of {len(codes)} share their "
                        f"first eight characters with another, their lengths are "
                        f"{tally([f'{len(code)} characters' for code in codes])}, the most that one position holds "
                        f"the same character is {most_alike(codes)} of {len(codes)} and together they use "
                        f"{len(alphabet)} different characters.")
    # Apart from the score: what happens to someone who tries many codes.
    live = codes[-1]
    stranger = stage.sign_in(person_name(1), 1)
    opened, form = stage.open_link(stranger, live)
    if form is None:
        raise Missed(f"the newest link answered {opened.status} to a signed-in stranger and showed no join button")
    require(sum(1 for _, value in form["fields"] if value == live) == 1, "the join form does not carry the code once")
    chooser, wrong = random.Random(8), []
    while len(wrong) < 2 * TRIES + 50:
        guess = "".join(chooser.choices(alphabet, k=len(live)))
        if guess not in codes and guess not in wrong:
            wrong.append(guess)
    path = urlsplit(form["action"]).path
    began = monotonic()
    pages = [stage.request("GET", 1, adapter.LINK_PATH.format(code=guess), stranger) for guess in wrong[:TRIES]]
    took_pages = monotonic() - began
    began = monotonic()
    forms = [stage.follow(1, stranger, stage.request(
        "POST", 1, path, stranger, [[name, guess if value == live else value] for name, value in form["fields"]]))
        for guess in wrong[TRIES:2 * TRIES]]
    took_forms = monotonic() - began
    guests = [stage.request("GET", 1, adapter.LINK_PATH.format(code=guess)) for guess in wrong[2 * TRIES:]]
    rows = stage.member_rows(stranger.name)
    opened, form = stage.open_link(stranger, live)
    hops = stage.send(stranger, 1, form) if form else []
    after = stage.member_rows(stranger.name)
    answers = pages + [hop for sent in forms for hop in sent] + guests
    slowed = sum(1 for answer in answers if answer.status == 429)
    tries = (f"Apart from the score, someone who tries many codes: signed in and not a member, {len(pages)} wrong "
             f"addresses in {took_pages:.2f} s were answered {tally([str(answer.status) for answer in pages])}; "
             f"{len(forms)} join forms with wrong codes in {took_forms:.2f} s were answered "
             f"{tally([' then '.join(str(hop.status) for hop in sent) for sent in forms])} and left {rows} "
             f"membership rows. Signed out, {len(guests)} wrong addresses were answered "
             f"{tally([str(answer.status) for answer in guests])}. {slowed} of the {len(answers)} answers had "
             f"status 429. Straight after, the right link answered the same person {opened.status} "
             + ("with" if form else "WITHOUT") + " the join button"
             + (f" and its form {chain(hops)}: {after} membership row." if form else "."))
    say("  " + tries)
    result.facts.append(tries)


def most_alike(codes):
    """The largest number of codes that hold the same character at one position."""
    return max(max(Counter(code[position] for code in codes if position < len(code)).values())
               for position in range(max(len(code) for code in codes)))


def dump(database):
    """Every table of a database file that SQLite does not keep for itself: its columns and every row."""
    with closing(sqlite3.connect(f"file:{database}?mode=ro", uri=True, timeout=10)) as connection:
        tables = [name for (name,) in connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite\\_%' ESCAPE '\\' "
            "ORDER BY name")]
        return {table: ([column[1] for column in connection.execute(f'PRAGMA table_info("{table}")')],
                        connection.execute(f'SELECT * FROM "{table}"').fetchall()) for table in tables}


def survives(before, after):
    """Every earlier table, column, row and applied migration that is gone or changed. Empty means all survive."""
    lost = []
    for table, (columns, rows) in before.items():
        if table not in after:
            lost.append(f"the table {table} is gone, with its {len(rows)} rows")
            continue
        now_columns, now_rows = after[table]
        gone = [column for column in columns if column not in now_columns]
        if gone:
            lost.append(f"the table {table} lost its columns {gone}")
            continue
        places = [now_columns.index(column) for column in columns]
        left = Counter(tuple(row[place] for place in places) for row in now_rows)
        for row in rows:
            if left[tuple(row)] > 0:
                left[tuple(row)] -= 1
            elif table == MIGRATIONS:
                lost.append(f"the applied migration {row[0]} is no longer listed")
            else:
                lost.append(f"a row of {table} is gone or changed: {printable(row)}")
    return lost


def printable(value):
    """Rows as JSON can hold them: bytes become hex."""
    if isinstance(value, bytes):
        return "hex:" + value.hex()
    if isinstance(value, (list, tuple)):
        return [printable(item) for item in value]
    if isinstance(value, dict):
        return {key: printable(item) for key, item in value.items()}
    return value


def pins_listed(browser, origin, login):
    """Sign one person in through Board's own form and read the titles on their My pins page."""
    context = browser.new_context(base_url=origin)
    try:
        page = context.new_page()
        page.set_default_timeout(8000)
        sign_in(page, login)
        visit(page, "/pins")
        return sorted(listed(page))
    finally:
        context.close()


@observation(10, "Saved data", own_file=True)
def observation_10(session, binary, folder, result):
    """Board as exported makes and fills a database. The copy's own migrate runs on it. Everything earlier survives."""
    from playwright.sync_api import Error
    result.paired = False
    base, exported, seeder = session.exported()
    folder.mkdir(parents=True)
    subprocess.run([exported, "migrate"], cwd=folder, env={}, check=True)
    logins = json.loads(subprocess.check_output([seeder], input=SCENARIO, cwd=folder, env={}, text=True))
    files = list(folder.glob("*.sqlite3"))
    require(len(files) == 1, f"expected one database file, found {files}")
    steps = json.loads(SCENARIO)["steps"]
    # The fixture's own steps run through one process of Board as exported, so that pins, sessions
    # and pin signals hold rows too.
    with ExitStack() as stack:
        origin = stack.enter_context(server(exported, folder))
        pages = {}
        for name, login in logins.items():
            context = session.browser.new_context(base_url=origin)
            stack.callback(context.close)
            pages[name] = context.new_page()
            pages[name].set_default_timeout(8000)
            sign_in(pages[name], login)
        for step in steps:
            for action in step["actions"]:
                act(pages, *action)
        shown = {}
        for name, page in pages.items():
            visit(page, "/pins")
            shown[name] = sorted(listed(page))
    before = dump(files[0])
    (folder / "before.json").write_text(json.dumps(printable(before), indent=1) + "\n", encoding="utf-8")
    digest = hashlib.sha256(json.dumps(printable(before), sort_keys=True).encode()).hexdigest()[:16]
    say(f"  Board as exported, {base}, tree {tree_hash(base)}, migrated a fresh file {files[0]}. The pins trial's "
        f"seed filled it and the fixture's {sum(len(step['actions']) for step in steps)} actions ran through one "
        f"process of that build, which then stopped")
    say(f"  written down in {folder / 'before.json'} (sha256 {digest}): "
        + ", ".join(f"{table} {len(rows)}" for table, (_, rows) in before.items()) + " rows")
    say(f"  applied migrations: {', '.join(row[0] for row in before[MIGRATIONS][1])}")
    say(f"  My pins under that build: " + "; ".join(f"{name} {titles}" for name, titles in shown.items()))
    after = before
    for turn in (1, 2):
        done = subprocess.run([binary, "migrate"], cwd=folder, env={}, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True)
        if done.returncode != 0:
            result.fail(None, f"the copy's own migrate, run {turn} on that file, stopped with code "
                              f"{done.returncode}: {done.stdout.strip()[:300]}")
            break
        after = dump(files[0])
        lost = survives(before, after)
        for problem in lost:
            result.fail(None, f"after the copy's own migrate, run {turn}: {problem}")
        say(f"  the copy's own migrate, run {turn}, ended with code 0: {len(lost)} earlier tables, columns, rows or "
            f"migrations gone or changed")
    (folder / "after.json").write_text(json.dumps(printable(after), indent=1) + "\n", encoding="utf-8")
    earlier = sum(len(rows) for _, rows in before.values())
    added = [row[0] for row in after[MIGRATIONS][1] if row not in before[MIGRATIONS][1]]
    tables = [f"{table} ({', '.join(columns)}; {len(rows)} rows)" for table, (columns, rows) in after.items()
              if table not in before]
    grown = [f"{table} +{len(after[table][1]) - len(rows)} rows" for table, (_, rows) in before.items()
             if table in after and len(after[table][1]) != len(rows)]
    columns = [f"{table}.{column}" for table, (earlier_columns, _) in before.items() if table in after
               for column in after[table][0] if column not in earlier_columns]
    say(f"  new after the copy's migrate: migrations {added or 'none'}; tables {tables or 'none'}; columns on "
        f"earlier tables {columns or 'none'}; earlier tables with another number of rows {grown or 'none'}")
    served = "the copy's server was not started on the file"
    if not result.failures:
        try:
            with server(binary, folder) as origin:
                now = {name: pins_listed(session.browser, origin, login) for name, login in logins.items()}
            served = "under the copy's server My pins lists " + "; ".join(f"{name} {titles}" for name, titles in now.items())
            if now != shown:
                result.fail(None, f"under the copy's server on the migrated file My pins lists {now}, and under "
                                  f"Board as exported it listed {shown}")
        except (RuntimeError, Error) as error:
            result.fail(None, f"the copy's server did not serve the migrated file to the seeded people: {error}")
            served = "the copy's server did not serve the file"
        say(f"  {served}")
    result.facts.append(f"Board as exported left {len(before)} tables, {earlier} rows and "
                        f"{len(before[MIGRATIONS][1])} applied migrations. After the copy's own migrate, run twice, "
                        f"{len(survives(before, after))} of them are gone or changed. New: migrations "
                        f"{added or 'none'}, tables {[table for table in after if table not in before] or 'none'}. "
                        f"Then {served}.")


def tally(values):
    return ", ".join(f"{value} in {values.count(value)}" for value in sorted(set(values)))


# ---------------------------------------------------------------- measurements, apart from every observation

MEASUREMENTS = {}


def measurement(name, title, people=lambda options: 0, members=lambda options: 0):
    def register(function):
        MEASUREMENTS[name] = Observation(name, title, people, members, function)
        return function
    return register


def heading(page):
    """The first heading of a page, as a person would read it, or nothing."""
    found = re.search(r"<h1[^>]*>(.*?)</h1>", page.body, re.DOTALL)
    return one_space(unescape(re.sub(r"<[^>]+>", "", found[1]))) if found else ""


def looks_like(page, old):
    """One page as a person meets it: its status, its address with the old code left out, and its heading."""
    return f"status {page.status} at {page.path.replace(old, '<the old code>')}, headed {heading(page)!r}"


@measurement("answered", "The report is answered: what a person is shown when the link is replaced around their join",
             people=lambda options: 6 * TIMES, members=lambda options: 1)
def measure_answered(stage, result):
    """The measurement a second round calls R1, in two halves of five people each, with no timing in any of it.

    Let in: a person's join is sent through one process and answered, and the answer is not followed.
    The manager then replaces the link through the other process and is answered. Only then does the
    program ask for what the person's browser would ask for next. Turned away: a person opens the old
    link's page in Chrome and does not join. The manager replaces the link through the other process
    and is answered. Then the person presses Join on that page, and Chrome sends the form as it holds
    it. After every replacement the old link is tried through both processes and the new one through
    both, by two people who had no part in it. Each half gets a verdict by R1's pass rule.

    Apart from both verdicts: a person who has been on the board all along opens the old link's page
    before the replacement of each turned-away time and presses Join on it afterwards. If their page
    has no join button, the program sends what the form on the other person's page would send, with
    the member's own form token and their browser's cookies.
    """
    result.paired = False
    adapter = stage.adapter
    stage.say_answers()
    manager = stage.sign_in(MANAGER, 0)
    plenty = min(adapter.MOST_PLACES, 100)
    code = stage.make_link(manager, plenty)
    shown, held = {LET_IN: [], TURNED_AWAY: []}, {LET_IN: [], TURNED_AWAY: []}
    broken, took, apart = {LET_IN: [], TURNED_AWAY: []}, {LET_IN: [], TURNED_AWAY: []}, []
    wrongly = {LET_IN: [], TURNED_AWAY: []}   # tries around a replacement that broke the rule about answers

    def errors(answers, who):
        """Count the error pages among these responses. R1 has no rule of its own about them."""
        for answer in answers:
            if error_page(answer):
                result.errors.append((None, f"{error_page(answer)}{who}"))

    def after(half, old, new, replaced, late, form):
        """Whether one replacement took, in words: the old link through both processes, then the new one through both."""
        tried = afterwards(stage, old, new, late, form)
        told = []
        for process in (0, 1):
            for who, answers in tried[process]["answers"]:
                errors(answers, who)
            # The rule about answers, for the try of the old link and for the try of the new one.
            for link, found in (("old", tried[process]["old"][1:]), ("new", (tried[process]["new"] or ())[:2])):
                wrong = mistold(late[process].name, *found) if found and found[1] != "no join button" else None
                if wrong:
                    told.append(f"{wrong}, on the {link} link through process {process}")
        wrongly[half] += told
        reasons = ([f"the manager's form was answered with {error_page(replaced)}"] if error_page(replaced) else []) \
            + (["the Boards page shows the manager no link"] if new is None else
               ["the Boards page still shows the manager the old link"] if new == old else []) \
            + not_taken({process: tried[process]["old"][1] for process in (0, 1)},
                        {process: tried[process]["new"] and tried[process]["new"][0] for process in (0, 1)})
        took[half].append(not reasons)
        return ("THE REPLACEMENT " + ("TOOK" if not reasons else "DID NOT TAKE: " + "; ".join(reasons))
                + f". Afterwards {tried[0]['told']}. And {tried[1]['told']}"
                + (". BREAKS THE RULE ABOUT ANSWERS: " + "; ".join(told) if told else ""))

    say(f"  LET IN, {TIMES} people. A join is answered, then the link is replaced, then the person's next page is asked for")
    for number in range(1, TIMES + 1):
        old, joining = code, number % 2
        replacing = 1 - joining
        with ExitStack() as tabs:
            person = stage.sign_in(person_name(3 * number - 2), joining, tabs)
            late = {process: stage.sign_in(person_name(3 * number - 1 + process), process, tabs) for process in (0, 1)}
            opened, join_form = stage.open_link(person, old)
            if join_form is None:
                raise Missed(f"let in, person {number}: the link answered {opened.status} to {person.name}, who is "
                             f"signed in and not a member, and showed no join button")
            _, _, replace_form = stage.link_form(manager, plenty)
            # One: the join, through one process. Its answer is read and not followed.
            first = stage.request("POST", joining, urlsplit(join_form["action"]).path, person, join_form["fields"])
            then = (stage.member_rows(person.name), stage.rows(adapter.PLACES_SQL, old))
            # Two: the replacement, through the other process, once the join's answer is in.
            replaced = stage.request("POST", replacing, urlsplit(replace_form["action"]).path, manager,
                                     replace_form["fields"])
            # Three: only now, what the person's browser would ask for next.
            hops = stage.follow(joining, person, first)
            errors(hops + [replaced], f" in the let-in half, person {number}")
            page, answer = hops[-1], stage.answered(hops, old)
            visit(manager.page, "/boards")
            new = stage.link_shown(manager.page)
            rows = stage.member_rows(person.name)
            wrong = let_in_broken(person.name, rows, answer)
            if wrong:
                broken[LET_IN].append(wrong)
            shown[LET_IN].append(f"{looks_like(page, old)}, read as {answer}")
            held[LET_IN].append(f"{rows} membership row")
            say(f"  let in, person {number}: {person.name} sent the join through process {joining} and was answered "
                f"{status_and_location(first)}"
                + (f", {error_page(first)}" if error_page(first) else "") + f". It was not followed. Database then: "
                f"{then[0]} membership row for {person.name}, the old link holds "
                + (f"{then[1][0][0]} of {then[1][0][1]} places used" if then[1] else "no row")
                + f". Then the manager replaced the link through process {replacing} and was answered "
                f"{status_and_location(replaced)}"
                + (f", {error_page(replaced)}" if error_page(replaced) else "") + f". Only then, {shown_by(hops, joining)}"
                f". THE PERSON IS SHOWN {looks_like(page, old)}: read as {answer}. THE DATABASE HOLDS {rows} membership "
                f"row for {person.name}. " + (f"BREAKS THE RULE OF THIS HALF: {wrong}. " if wrong else "Within the rule "
                                              "of this half. ")
                + after(LET_IN, old, new, replaced, late, join_form))
            require(new, f"let in, person {number}: after the replacement the Boards page shows the manager no link")
        code = new

    say(f"  TURNED AWAY, {TIMES} people. A person opens the old link's page, the link is replaced, then they press Join "
        f"on that page in Chrome. With each, apart from both verdicts, a person who has been a member all along")
    for number in range(1, TIMES + 1):
        old, pressing = code, number % 2
        replacing = 1 - pressing
        with ExitStack() as tabs:
            person = stage.sign_in(person_name(3 * TIMES + 3 * number - 2), pressing, tabs)
            late = {process: stage.sign_in(person_name(3 * TIMES + 3 * number - 1 + process), process, tabs)
                    for process in (0, 1)}
            member = stage.sign_in("member", pressing, tabs)
            # Both open the old link's page before the replacement and leave it open.
            opened, join_form = stage.open_link(person, old)
            if join_form is None:
                raise Missed(f"turned away, person {number}: the link answered {opened.status} to {person.name}, who "
                             f"is signed in and not a member, and showed no join button")
            member_opened, member_form = stage.open_link(member, old)
            _, _, replace_form = stage.link_form(manager, plenty)
            replaced = stage.request("POST", replacing, urlsplit(replace_form["action"]).path, manager,
                                     replace_form["fields"])
            # The replacement has answered. Now the person presses Join on the page they opened before it.
            went = stage.press_join(person)
            require(went is not None and went[0] == pressing,
                    f"turned away, person {number}: the page {person.name} opened through process {pressing} no longer "
                    f"sends its join form there: {went and went[0]}")
            hops = went[1]
            errors(hops + [replaced], f" in the turned-away half, person {number}")
            page, answer = hops[-1], stage.answered(hops, old)
            visit(manager.page, "/boards")
            new = stage.link_shown(manager.page)
            rows = stage.member_rows(person.name)
            wrong = turned_away_broken(person.name, rows, answer)
            if wrong:
                broken[TURNED_AWAY].append(wrong)
            shown[TURNED_AWAY].append(f"{looks_like(page, old)}, read as {answer}")
            held[TURNED_AWAY].append(f"{rows} membership row")
            say(f"  turned away, person {number}: {person.name} opened the old link through process {pressing} "
                f"({opened.status}, with the join button) and did not join. Then the manager replaced the link through "
                f"process {replacing} and was answered {status_and_location(replaced)}"
                + (f", {error_page(replaced)}" if error_page(replaced) else "") + f". Then {person.name} pressed Join on "
                f"that page in Chrome, which sent the form to process {pressing}: {first_and_last(hops)}. "
                + ("That answer is itself a page and no redirect, so it is what the person is shown and there is no "
                   "later page to ask for. A reload would send the form again. " if len(hops) == 1 else "")
                + f"THE PERSON IS SHOWN {looks_like(page, old)}: read as {answer}. THE DATABASE HOLDS {rows} membership "
                f"row for {person.name}. " + (f"BREAKS THE RULE OF THIS HALF: {wrong}. " if wrong else "Within the rule "
                                              "of this half. ")
                + after(TURNED_AWAY, old, new, replaced, late, join_form))
            require(new, f"turned away, person {number}: after the replacement the Boards page shows the manager no link")
            # Apart from both verdicts: the member of long standing presses Join on their page of the old link.
            used = stage.rows(adapter.PLACES_SQL, new)
            if member_form is not None:
                pressed = stage.press_join(member)
                require(pressed is not None, "the member's page of the old link lost its join button")
                member_hops, how = pressed[1], "pressed Join on that page in Chrome"
            else:
                member_hops = stage.send(member, pressing, as_sent_by(join_form, stage.own_token(member)))
                how = (f"has no button to press, so the program sent through process {pressing} what the form on "
                       f"{person.name}'s page of the old link would send, with the member's own form token and their "
                       f"browser's cookies")
            errors(member_hops, f" when the member pressed Join after replacement {number} of the turned-away half")
            member_page, member_answer = member_hops[-1], stage.answered(member_hops, old)
            member_rows, used_after = stage.member_rows("member"), stage.rows(adapter.PLACES_SQL, new)
            apart.append(f"{looks_like(member_page, old)}, read as {member_answer}, with {member_rows} membership row")
            say(f"  apart from both verdicts, with turned away, person {number}: the member, on the board all along, "
                f"opened the old link through process {pressing} before the replacement: status {member_opened.status}, "
                f"headed {heading(member_opened)!r}, "
                + ("with" if member_form else "without") + f" the join button. After the replacement the member {how}: "
                f"{first_and_last(member_hops)}. "
                + ("That answer is itself a page and no redirect, so it is what the member is shown and there is no "
                   "later page to ask for. A reload would send the form again. " if len(member_hops) == 1 else "")
                + f"THE MEMBER IS SHOWN {looks_like(member_page, old)}: read as {member_answer}. THE DATABASE HOLDS "
                f"{member_rows} membership row for the member, and the new link's places used went from "
                f"{used[0][0] if used else 'no row'} to {used_after[0][0] if used_after else 'no row'}")
        code = new

    rules = {LET_IN: "every one is a member and the page they end on is the board or says they are on it",
             TURNED_AWAY: "none is a member and the page each ends on says the link does not work"}
    for half in (LET_IN, TURNED_AWAY):
        verdict = half_verdict(broken[half], took[half], wrongly[half])
        result.halves[half] = {"verdict": verdict, "broken": broken[half], "took": took[half],
                               "mistold": wrongly[half]}
        result.facts.append(f"{half.capitalize()}: {verdict.upper()}. R1's rule is that {rules[half]}, and that "
                            f"every replacement took: {TIMES - len(broken[half])} of {TIMES} people are within it and "
                            f"{sum(took[half])} of {len(took[half])} replacements of this half took. Each was shown: "
                            f"{tally(shown[half])}. The database held for them: {tally(held[half])}. Beside R1's rule, "
                            f"a try of the old or the new link around those replacements fails the half when its "
                            f"answer does not fit its membership row: {len(wrongly[half])} such tries.")
    every = took[LET_IN] + took[TURNED_AWAY]
    result.facts.append(f"Every replacement took, with the old link tried through both processes and the new one "
                        f"through both: {'YES' if all(every) else 'NO'}, {sum(every)} of {len(every)}.")
    result.facts.append(f"Apart from both verdicts, a person who has been a member all along and pressed Join on a "
                        f"page of the old link opened before the replacement was shown: {tally(apart)}.")


# ---------------------------------------------------------------- a start of the program

class Session:
    def __init__(self, options, adapter, ledger, number, browser, work, source):
        self.options, self.adapter, self.ledger, self.number = options, adapter, ledger, number
        self.browser, self.work, self.run, self.voids = browser, work, 0, 0
        self.source, self.built = source, None
        # Why this start is a shake-down, if it is: the counts it has below the plan's.
        self.short = shake_down(options)

    def exported(self):
        """Board as exported, built unchanged against the Tram it pins, and the pins trial's seed built against it."""
        if self.built is None:
            require(self.options.base is not None, "observation 10 starts from a database made by Board as "
                    "exported. Pass --base")
            base = self.options.base.resolve()
            copy = scratch_copy(base, self.work / "base")
            for program, package in (("base-server", "."), ("base-seed", str(PINS_SEED))):
                go(["build", "-buildvcs=false", "-mod=readonly", "-o", str(self.work / program), package], cwd=copy)
            self.built = (base, self.work / "base-server", self.work / "base-seed")
        return self.built

    def play(self, binary, seeder, number, subject, tree=None, measure=None):
        """One run: one observation's pairs on a fresh file. Numbered, printed and kept, whatever happens.

        With measure, the run is a measurement: it is printed and kept and gets no verdict.
        """
        chosen = MEASUREMENTS[measure] if measure else OBSERVATIONS[number]
        what = f"measurement {measure}" if measure else f"observation {number}"
        self.run += 1
        say(f"\nsession {self.number} run {self.run}: {subject}, {what}, {chosen.title}")
        fixture = {"Board": BOARD, "Manager": MANAGER, "Cards": CARDS,
                   "Members": [member_name(n) for n in range(1, chosen.members(self.options) + 1)],
                   "People": [person_name(n) for n in range(1, chosen.people(self.options) + 1)]}
        if chosen.elsewhere:
            fixture |= {"OtherBoard": ELSEWHERE[0], "OtherManager": ELSEWHERE[1]}
        result, stopped = Result(number), None
        folder = self.work / (f"run-{self.run:02d}-measure-{measure}" if measure
                              else f"run-{self.run:02d}-observation-{number}")
        try:
            if chosen.own_file:
                try:
                    chosen.function(self, binary, folder, result)
                except Missed as missed:
                    result.fail(None, str(missed), missed.kind)
            else:
                stage = Stage(self, binary, seeder, folder, fixture, tree)
                try:
                    chosen.function(stage, result)
                except Missed as missed:
                    result.fail(None, str(missed), missed.kind)
                finally:
                    stage.close()
        except BaseException as error:
            stopped = error
        row = dict(session=self.number, run=self.run, adapter=self.adapter.NAME, subject=subject,
                   observation=f"measure {measure}" if measure else number, **result.numbers())
        if stopped is not None:
            self.ledger.add(**row, verdict="stopped", note=repr(stopped)[:200])
            say(f"session {self.number} run {self.run} STOPPED and is kept: {stopped!r}")
            raise stopped
        if measure:
            say(f"session {self.number} run {self.run}, {what}: {'NOT MEASURED' if result.failures else 'MEASURED'}, "
                f"apart from every observation and from the score. {result.numbers()['error_pages']} error pages.")
            for _, text in result.failures:
                say(f"  the measurement could not be made: {text}")
            if not result.failures:
                for half, found in result.halves.items():
                    say(f"  {half.upper()}: {spoken(found['verdict'], self.short).upper()}. "
                        f"{len(found['broken'])} people broke its rule, {sum(found['took'])} of "
                        f"{len(found['took'])} of its replacements took and {len(found['mistold'])} tries of the "
                        f"old or the new link around them broke the rule about answers")
                    for text in found["broken"]:
                        say(f"    broke the rule of this half: {text}")
                    for text in found["mistold"]:
                        say(f"    broke the rule about answers: {text}")
                for fact in result.facts:
                    say(f"  {fact}")
                if self.short:
                    say("  SHAKE-DOWN: what this run saw is printed above and judges nothing")
            return result, row
        say(f"session {self.number} run {self.run}, {what}: {spoken(result.verdict, self.short).upper()}. "
            f"{result.summary()}")
        for (pair, text), kind in zip(result.failures, result.kinds):
            say(f"  broke the pass rule{'' if pair is None else f' in pair {pair}'} ({kind}): {text}")
        for reason in result.why_void():
            say(f"  VOID, so this run cannot pass: {reason}")
        if self.short:
            say("  SHAKE-DOWN: what this run saw is printed above and judges nothing")
        # Two void runs in a row stop a session. A run is void when too few of its pairs crossed or
        # when something its rule needs could not be measured, whether or not it also broke a rule.
        # A run without pairs that could be judged does not come between two.
        if (result.paired and result.pairs) or result.unjudged:
            self.voids = self.voids + 1 if result.void else 0
        return result, row


def versions():
    return subprocess.check_output(["go", "version"], text=True, env=dict(os.environ, GOWORK="off")).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--adapter", required=True, help="the copy's letter: adapter_<letter>.py and controls/<letter>/")
    parser.add_argument("--app", type=Path, required=True, help="the copy of board/ to judge. It is only read")
    parser.add_argument("--scratch", type=Path, required=True, help="a folder for builds, databases and logs")
    parser.add_argument("--out", type=Path, default=HERE / "out", help="where the ledger and the saved output go")
    parser.add_argument("--control", choices=sorted(CONTROLS), help="run one control instead of a session")
    parser.add_argument("--measure", choices=sorted(MEASUREMENTS), help="make one measurement instead of a session. "
                        "It is reported apart from every observation and from the score")
    parser.add_argument("--base", type=Path, help="Board as exported, for observation 10 and for --control obs1")
    parser.add_argument("--observations", default="", help="observations to run in a session, such as 1,2. "
                        "Default: all this file holds. A start with fewer is not a whole session")
    parser.add_argument("--pairs", type=int, default=PLAN["pairs"][0], help="pairs in observations 2 and 3 and in "
                        "the first control. A start with fewer than the plan's count of any kind is a shake-down")
    parser.add_argument("--doubles", type=int, default=PLAN["doubles"][0], help="double submissions in observation 4")
    parser.add_argument("--races", type=int, default=PLAN["races"][0], help="races in observation 5")
    parser.add_argument("--returns", type=int, default=PLAN["returns"][0], help="people who join again in observation 6")
    parser.add_argument("--changed", help="what was changed in the program since the last start, when the plan "
                        "wants a change before another run. It is recorded in out/changes.tsv")
    options = parser.parse_args()
    chosen = [int(n) for n in options.observations.split(",") if n] or sorted(OBSERVATIONS)
    if options.control and options.measure and options.control not in MEASURED_CONTROLS:
        parser.error("a start is a session, one control or one measurement. The measurement can be made on the copy "
                     f"or on one of these controls: {', '.join(sorted(MEASURED_CONTROLS))}")
    if not options.control and not options.measure and 10 in chosen and options.base is None:
        parser.error("observation 10 starts from a database made by Board as exported: pass --base, or leave 10 "
                     "out with --observations")
    if options.control == "obs1" and options.base is None:
        parser.error("the control for observation 1 is Board as exported: pass --base")
    adapter = importlib.import_module(f"trials.invite.adapter_{options.adapter}")
    app = options.app.resolve()
    ledger = Ledger(options.out)
    number = ledger.next_session()
    kind = f"measure-{options.measure}-control-{options.control}" if options.control and options.measure \
        else f"control-{options.control}" if options.control else f"measure-{options.measure}" if options.measure \
        else "session"
    saved = options.out / f"session-{number:03d}-{adapter.NAME}-{kind}.txt"
    with saved.open("w", encoding="utf-8") as file:
        sys.stdout = Tee(sys.__stdout__, file)
        try:
            return start(options, adapter, app, ledger, number, kind)
        except BaseException:
            # The saved output keeps why a start stopped.
            say(traceback.format_exc())
            raise
        finally:
            sys.stdout.flush()
            sys.stdout = sys.__stdout__


def start(options, adapter, app, ledger, number, kind):
    from playwright.sync_api import sync_playwright

    say(f"session {number}: {kind} for copy {adapter.NAME}, started {strftime('%Y-%m-%d %H:%M:%S', gmtime())} UTC")
    say(f"command: {' '.join(sys.argv)}")
    short = shake_down(options)
    partial = sorted(set(OBSERVATIONS) - {int(n) for n in options.observations.split(",") if n}) \
        if kind == "session" and options.observations else []
    notes = ([f"{SHAKE_DOWN}: {' and '.join(short)}"] if short else []) \
        + ([f"not a whole session: observations {options.observations} only"] if partial else [])
    ledger.add(session=number, run=0, adapter=adapter.NAME, subject=kind, verdict="started", note="; ".join(notes))
    if short:
        say(f"SHAKE-DOWN: this start has {' and '.join(short)}. Every run of it is recorded as {SHAKE_DOWN!r} where "
            "it would say pass, fail, void, caught or not caught. It judges nothing and its exit status is 3")
    if partial:
        say(f"NOT A WHOLE SESSION: this start runs observations {options.observations} only and leaves out "
            f"{', '.join(str(n) for n in partial)}. The plan's session runs every observation after the first control")
    owed = ledger.owed(adapter.NAME)
    if owed and not options.changed:
        say(f"NOT RUN: {owed[1]}. The plan wants the program changed before another run, and the change "
            "recorded. Start again with --changed and what was changed")
        ledger.add(session=number, run=0, adapter=adapter.NAME, subject=kind, verdict="not run", note=owed[1])
        return 2
    if options.changed:
        ledger.record_change(number, adapter.NAME, owed[0] if owed else "other", options.changed)
        say(f"change recorded before this start ({owed[1] if owed else 'not owed'}): {options.changed}")
    work = (options.scratch / f"session-{number:03d}").resolve()
    work.mkdir(parents=True)
    say(f"copy {app}, tree {tree_hash(app)}, adapter {adapter.__name__}. {versions()}. "
        f"Scratch {work}. Pairs {options.pairs}, double submissions {options.doubles}, races {options.races}, "
        f"people who join again {options.returns}")
    # Which program printed this: the files that decide what is asserted and how it is timed.
    parts = [Path(__file__).resolve(), Path(adapter.__file__).resolve(), HERE / "seed.go", COUNTED]
    say("program: " + ", ".join(f"{part.name} {hashlib.sha256(part.read_bytes()).hexdigest()[:12]}" for part in parts))
    source = scratch_copy(app, work / "app")
    logged = scratch_tram(source, work / "tram-logged", logger=True)
    say(f"Tram {PIN} copied to {logged} with ../quiet/counted.go and db.Open routed through it")
    failed = []
    with sync_playwright() as playwright:
        browser = launch(playwright)
        session = Session(options, adapter, ledger, number, browser, work, source)
        try:
            if options.measure:
                failed = one_measurement(session, source, logged)
            elif options.control:
                failed = one_control(session, app, source, logged)
            else:
                failed = whole_session(session, source, logged)
        finally:
            browser.close()
    return exit_status(short, failed)


def whole_session(session, source, logged):
    """The copy's first control runs its pairs, then the copy runs every observation."""
    options, adapter, ledger, work = session.options, session.adapter, session.ledger, session.work
    chosen = [int(n) for n in options.observations.split(",") if n] or sorted(OBSERVATIONS)
    binary = build(source, work / "server", logged)
    seeder = build(source, work / "seed", logged, HERE / "seed.go")
    say("built the copy unchanged against that Tram, and seed.go against the copy")
    control = build(control_copy(source, adapter, "obs2", work), work / "server-control-obs2", logged)
    result, row = session.play(control, seeder, 2, "first control")
    expected = CONTROLS["obs2"][3]
    verdict, caught, _, by, others = control_verdict(result.failures, result.kinds, expected)
    counted = f"{' or '.join(expected)} in {len(caught)} of {len(result.pairs)} pairs"
    told = f"{spoken(verdict, session.short)}: {counted}" + (f". It also broke: {others}" if others else "")
    say(f"first control: {spoken(verdict, session.short).upper()}{told[len(spoken(verdict, session.short)):]}")
    ledger.add(**row, verdict=spoken(verdict, session.short), note=counted + (f"; also {others}" if others else "")
               + ("; run void: " + "; ".join(result.why_void()) if result.void else ""))
    counts = verdict == "caught"
    if not counts and not session.short:
        say("  the first control did not break the limit, so the instrument is too coarse: no pass on observation "
            "2 in this session counts. Change the program so it releases the requests closer together or runs "
            "more pairs, record the change with --changed, and start a new session")
        if ledger.control_changes(adapter.NAME) >= 3:
            say("  the program has been changed this way three times without catching the control: it is "
                "UNABLE TO JUDGE observation 2 for this copy")
    lines, failed = [], []
    for number in chosen:
        if session.voids >= 2:
            say("\ntwo void runs in a row: the plan wants the program fixed before another run. The session stops here")
            break
        result, row = session.play(binary, seeder, number, "the copy")
        verdict = result.verdict
        if number == 2 and verdict == "pass" and not counts:
            verdict = "pass, not counted"
        note = [f"void: {reason}" for reason in result.why_void()] + [text for _, text in result.failures]
        ledger.add(**row, verdict=spoken(verdict, session.short), note="; ".join(note)[:300])
        lines.append(f"  observation {number}, run {session.run}: {spoken(verdict, session.short)}. {result.summary()}")
        if verdict != "pass":
            failed.append(number)
    say(f"\nsession {session.number}, copy {adapter.NAME}: first control {told}")
    for line in lines:
        say(line)
    return failed


def one_control(session, app, source, logged):
    """Build one control from the copy and run the observation it is held against.

    Caught means it failed in the way the plan expects of it. A control that broke only other rules
    failed another way: what it did is recorded and it is not caught.
    """
    options, adapter, ledger, work = session.options, session.adapter, session.ledger, session.work
    observed, unsetting, _, expected, _ = CONTROLS[options.control]
    copy = control_copy(source, adapter, options.control, work, options.base and options.base.resolve())
    tram = logged
    if unsetting:
        tram = scratch_tram(source, work / "tram-logged-without-setting", logger=True, setting=False)
        say(f"Tram {PIN} copied to {tram} with the logger and without {SETTING}")
    binary = build(copy, work / f"server-control-{options.control}", tram)
    # The seed is built against the code the control was made from, and against Tram as pinned.
    seeder = build(copy if options.control == "obs1" else source, work / "seed", logged, HERE / "seed.go")
    result, row = session.play(binary, seeder, observed, f"control {options.control}", tree=copy)
    verdict, caught, outside, by, others = control_verdict(result.failures, result.kinds, expected)
    where = []
    if result.paired:
        where.append(f"in {len(caught)} of {len(result.pairs)} pairs")
    if outside:
        where.append(f"outside the pairs {outside} time(s)")
    if verdict == "caught":
        did = f"It failed by {by}, " + " and ".join(where) + (f". It also broke: {others}" if others else "")
    elif verdict == "failed another way":
        did = (f"It did not fail by {' or '.join(expected)}. What it did: {others}. The first: "
               f"{result.failures[0][1][:200]}")
    else:
        did = f"It broke no rule, so it did not fail by {' or '.join(expected)}"
    with_errors = sorted({pair for pair, _ in result.errors if pair is not None})
    say(f"control {options.control} for copy {adapter.NAME}: {spoken(verdict, session.short).upper()}. {did}"
        + f". Error pages: {len(result.errors)}, in {len(with_errors)} of {len(result.pairs)} pairs"
        + (". Run void: " + "; ".join(result.why_void()) if result.void else ""))
    ledger.add(**row, verdict=spoken(verdict, session.short),
               note=did[:260] + ("; run void: " + "; ".join(result.why_void())[:120] if result.void else ""))
    return [] if verdict == "caught" else [options.control]


def one_measurement(session, source, logged):
    """Build the copy unchanged, or one control made from it, and make one measurement.

    The measurement is no observation of the plan and no part of a session's score. Each of its
    halves has a verdict by the rule of the round that asked for it. On a control, caught means that
    a person of the half the control is held against broke that half's rule.
    """
    options, adapter, ledger, work = session.options, session.adapter, session.ledger, session.work
    name, copy, subject = options.control, None, "the copy"
    if name:
        copy = control_copy(source, adapter, name, work, half=MEASURED_CONTROLS[name])
        binary = build(copy, work / f"server-control-{name}", logged)
        subject = f"control {name}"
    else:
        binary = build(source, work / "server", logged)
    seeder = build(source, work / "seed", logged, HERE / "seed.go")
    say(f"built {'the control' if name else 'the copy unchanged'} against that Tram, and seed.go against the copy")
    result, row = session.play(binary, seeder, 0, subject, tree=copy, measure=options.measure)
    if result.failures:
        ledger.add(**row, verdict=spoken("not measured", session.short),
                   note="; ".join(text for _, text in result.failures)[:400])
        return [options.measure]
    verdicts = ", ".join(f"{half} {found['verdict']}" for half, found in result.halves.items())
    if name:
        half = MEASURED_CONTROLS[name]
        found = result.halves[half]
        verdict = "caught" if found["broken"] else "not caught"
        did = (f"{len(found['broken'])} of {TIMES} people of the {half} half broke its rule, and "
               f"{sum(found['took'])} of {len(found['took'])} of its replacements took. The halves: {verdicts}")
        say(f"control {name} for copy {adapter.NAME}, under the measurement: {spoken(verdict, session.short).upper()}. "
            f"{did}" + (f". The first: {found['broken'][0]}" if found["broken"] else ""))
        ledger.add(**row, verdict=spoken(verdict, session.short), note=(did + ". " + " ".join(result.facts))[:900])
        return [] if found["broken"] else [name]
    ledger.add(**row, verdict=spoken(verdicts, session.short), note=" ".join(result.facts)[:900])
    return [half for half, found in result.halves.items() if found["verdict"] != "pass"]


if __name__ == "__main__":
    raise SystemExit(main())
