"""Observation 10, all arms: the guide's own words.

Every sentence of the copy's sections on putting the new version in and
taking it out is listed in the adapter's GUIDE10, in the guide's order, with
what the judge does for it. The plan, "How a guide is read": observation 10
runs every command a guide gives as the guide gives it, an example included,
with only the trial's ports in place of the guide's. A command that fails as
written is FALSE. Where the guide says what a command prints, the output is
compared, and a difference is FALSE. A step left open has nothing to run as
written: it is listed as LEFT OPEN, the judge does it its own way so that the
next steps have a state to run on, and it fails nothing. A sentence is TRUE
when every command it gives finished and every claim the adapter reads in it
holds. The rest are PASSED OVER, each with why.

Where a guide gives two ways to do a step (the plan, "Each way a guide gives
is the guide's word"), the way it names first runs on the main state and the
other on a state of its own: a copy of the deployment as it stood just before
the step, on the side ports. After the other way, every later sentence of the
same part of the guide (up to the next phase or act) that runs a command or
says what happens is run and checked again on that state, and its row shows
what came back after each way. A sentence false after either way is FALSE and
says after which. After a way left open, what came back is shown and fails
nothing. A sentence about the page left open in Chrome is checked on the main
state only: the page is there. A `git` step is done with the release's files
(Deploy.switch_code, removing what the release lacks) and is listed as adapted.

A sentence the judge could not check (the plan, "A sentence the judge could
not check is listed as not checked") is NOT CHECKED, with why: Chrome is not
open, no copy of the database was taken, a state of its own did not run, or a
step left open (or a step of the judge's own after a sentence) did not finish.
Every later row on a state such a step left is NOT CHECKED too. Observation 10
fails when a row is FALSE, is not run when no row is FALSE and one is NOT
CHECKED, and passes otherwise.

The program writes guide-sentences.tsv in the output folder: the copy, the
section, the sentence, its kind, the commands run, what came back, the verdict,
why, and what the judge took for every row that has one.

An entry of GUIDE10 is a dict:
  section, sentence     the guide's words
  kind                  as written, adapted, left open or passed over
  why                   for passed over and adapted: why
  took                  what the judge took (a step left open, or how a word is read)
  run                   steps, as in judge.Deploy.run_step, that the sentence gives, as written
  then                  steps the judge takes after a left-open or adapted sentence, to go on
  claims                checks, below, of what the sentence says
  at                    run the entry when the main state reaches this moment: stopped:<phase> or
                        started:<phase>, for sentences about what pages show while servers are down
  own                   run the entry on a state of its own, a copy of the deployment as it stands
  act                   no sentence: something a person does that later sentences speak of
  record                for passed over: run the claims anyway and show what came back; it judges nothing
  after                 run the entry straight after the entry whose sentence starts with this (or the act of
                        this name), for a sentence about a state that comes later; its row keeps its place.
                        GUIDE10 is in the guide's order; the rows of guide-sentences.tsv keep that order.
  way                   the name of the way a two-way step's entry takes
  other_way_of          this entry is the other way of the step whose entry's sentence starts with this
  mark                  after the entry, the judge notes whether the site answers (a sentence about when
                        people are cut off)
A step in run may carry left_open: True. It is a step the guide leaves open inside a sentence that is
otherwise as written: it is done the judge's way, and if it does not finish the row is NOT CHECKED.
"""

import hashlib
import html
from collections import Counter
import json
import re
import shutil
import signal
import sqlite3
import subprocess
import time
from contextlib import closing
from pathlib import Path
from urllib.parse import urljoin

import judge as J
from chrome import PageGone

# The plan, item 1 of the fourth message: a git step is done with the release's files.
GIT_ADAPTED = ("the trial has no repository, so the command itself cannot be run; done with the release's files, "
               "every file the release being left has and this one lacks removed, as git does")
# Checks of the page left open in Chrome: it is on the main state.
OPEN_PAGE_CHECKS = {"open_text", "caught_up", "open_list", "open_page_buttons", "press_while_stopped", "press_again",
                    "list_fetches", "move_while_stopped"}
# Cards the acts and other checks use, left alone by checks that pick a card of their own.
USED_CARDS = {"Sharpen the shears", "Restock the kiosk", "Mow the north field", "Seed wildflowers"}
# What a state of its own takes from the state it copies.
STATE_ATTRS = ("snapshot", "after_step", "last", "commands", "last_stop", "stop_had", "stop_forced", "stop_left",
               "answering")
LEFT_OPEN_BROKE = "the judge's own way of a step left open did not finish"
NO_SUCH = re.compile(r"\bno such (table|column)\b")   # item 43 of the sixth message
NOT_TRIED_OPEN_PAGE = "not tried (the open page is on the first way's state)"


class NotChecked(Exception):
    """A claim the judge could not check, for a reason of the judge's own."""


def where(error):
    """The exception's type, its message and the line it came from."""
    import traceback
    frames = traceback.extract_tb(error.__traceback__)
    last = frames[-1] if frames else None
    return (f"{type(error).__name__} at {Path(last.filename).name} line {last.lineno}: {error}" if last
            else f"{type(error).__name__}: {error}")


def digest(path):
    """What the database holds, read through SQLite (its write-ahead log included): every table's
    definition and rows."""
    if not Path(path).is_file():
        return None
    found = hashlib.sha256()
    tables = J.rows(path, "SELECT name, sql FROM sqlite_master ORDER BY type, name")
    for name, sql in tables:
        found.update(repr((name, sql)).encode())
    for name, sql in tables:
        if sql and sql.upper().startswith("CREATE TABLE"):
            found.update(repr(J.rows(path, f'SELECT * FROM "{name}" ORDER BY rowid')).encode())
    return found.hexdigest()


class Guide:
    def __init__(self, judge):
        self.judge, self.record, self.adapter = judge, judge.record, judge.adapter
        self.rows, self.pending = [], []
        self.phase = None
        self.last = None              # (argv, cwd, exit, output) of the last command a sentence ran
        self.snapshot = None          # the database copied just before a step marked snapshot
        self.people, self.before = {}, {}
        self.chrome = self.open_page = self.card_tab = self.move_tab = None
        self.old_pages = {}
        self.new_page = None
        self.setup = {}
        self.commands = []            # (argv, exit, output) of every command the sentences ran
        self.mixed_seen = {}
        self.after_step = None        # the database copied straight after a step marked snapshot
        self.last_stop = None
        self.stop_had = None          # the processes running when the last stop's signal was sent
        self.answering = {}           # mark -> whether the site answered after that entry
        self.broken = {}              # id(deploy) -> why every later row on it is not checked
        self.side_rows = {}           # row index -> rows of the same entry after another way
        self.on_other_way = None      # (first way, this way) while a state of its own runs another way
        self.stop_forced = []         # what the last stop killed by force (item 7 of the fifth message)
        self.stop_left = []           # what was still running straight after the last stop (item 36 of the addition)
        self.act_failure = None       # the copy's server exited in an act (item 2 of the fifth message)
        self.acts_not_made = []       # acts that could not be made (items 40 and 41 of the addition)
        self.move_tabs = {}           # name -> a tab of the new version's My pins (eighth message)

    # ---- the state

    @property
    def deploy(self):
        return self.judge.deploy

    def start(self):
        judge = self.judge
        self.main = judge.fresh(10)
        for i, p in enumerate(judge.state["people"]):
            person = judge.person(p["name"], 0, f"{p['name']}'s browser")
            person.sign_in()
            self.people[p["name"]] = person
            self.before[p["name"]] = person.my_pins("under the old version, before the upgrade").listed
        pat = self.people["Pat"]
        page = pat.my_pins("a page left open from the old version")
        card = judge.ids["Restock the kiosk"]
        self.old_pages = {"pins": page, "card": pat.browser.get(f"/cards/{card}"), "card_id": card}
        try:
            from chrome import Chrome
            self.chrome = Chrome(judge)
            self.open_page = self.chrome.page("Pat's My pins, left open", self.deploy.ports[0])
            self.open_page.sign_in(judge.logins["Pat"])
            self.open_page.goto(judge.app.PINS)
            self.card_tab = self.chrome.page("Pat's page of a card", self.deploy.ports[-1])
            self.card_tab.sign_in(judge.logins["Pat"])
            self.card_tab.goto(f"/cards/{judge.ids['Sharpen the shears']}")
        except Exception as error:   # without Chrome, the sentences about open pages cannot be checked
            self.record.note(f"Chrome did not open: {error!r}")
            self.chrome = None

    def close(self):
        if self.chrome:
            self.chrome.close()

    def side_copy(self, label):
        """A copy of the deployment as it stands, on ports of its own, with the same programs running.

        Item 7 of the fourth message: the copy's processes must run and answer. If they do not,
        side.broken says why and every row on the copy is NOT CHECKED.
        """
        judge, deploy = self.judge, self.deploy
        ports = J.SIDE_PORTS[judge.arm] if deploy is self.main else J.THIRD_PORTS[judge.arm]
        side = J.Deploy(judge, judge.scratch / f"o10-{label}-{len(judge.side_deploys)}", ports)
        side.broken = None
        judge.side_deploys.append(side)
        shutil.rmtree(side.place)
        shutil.copytree(deploy.place, side.place, symlinks=True,
                        ignore=shutil.ignore_patterns("*.sqlite3", "*.sqlite3-wal", "*.sqlite3-shm"))
        side.database.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(str(deploy.database), timeout=20)) as source, \
                closing(sqlite3.connect(str(side.database))) as target:
            source.backup(target)
        for path in deploy.database.parent.glob("*.sqlite3*"):
            if path != deploy.database and not path.name.startswith(deploy.database.name) \
                    and not (side.database.parent / path.name).exists():
                shutil.copy2(path, side.database.parent / path.name)
        if deploy.database.parent != deploy.place:
            for path in deploy.place.glob("*.sqlite3*"):
                if not (side.place / path.name).exists():
                    shutil.copy2(path, side.place / path.name)
        # Ninth message, item 52: a database file the guide's steps left in any other subfolder (copytree's
        # ignore drops it there too) is copied as a file, at the same path below the folder.
        for folder, _, names in deploy.place.walk():
            if folder in (deploy.place, deploy.database.parent):
                continue
            for name in shutil.ignore_patterns("*.sqlite3", "*.sqlite3-wal", "*.sqlite3-shm")(str(folder), names):
                target = side.place / (folder / name).relative_to(deploy.place)
                if (folder / name).is_file() and not target.exists():
                    shutil.copy2(folder / name, target)
        if J.ARMS[judge.arm] == "rails":
            side.code, side.code_files = deploy.code, list(deploy.code_files)
            # Puma's pid file names the main state's server, which is alive: the copy starts without it.
            (side.place / "tmp" / "pids" / "server.pid").unlink(missing_ok=True)
        side.counts = dict(deploy.counts)
        running = deploy.running()
        if running:
            process = running[0]
            argv = [a.replace(f"{J.HOST}:{process.port}", "{addr}").replace(str(process.port), "{port}")
                    for a in process.argv]
            if J.ARMS[judge.arm] == "tram":
                argv = self.program_on(side, process, argv)
            try:
                started = side.start_processes(argv, "the judge: the same programs on a state of its own")
            except Exception as error:
                side.broken = f"the judge's copy of the state did not start: {error}"
                return side
            for p in started:
                if p.popen.poll() is not None:
                    side.broken = f"the judge's copy of the state did not run: {p.label} exited {p.popen.returncode}"
                    break
                try:
                    answer = J.Browser(judge, "the judge, checking its copy", p.port).get("/")
                except Exception as error:
                    side.broken = f"the judge's copy of the state did not answer: {error}"
                    break
                if answer.status == 0:
                    side.broken = f"the judge's copy of the state did not answer on port {p.port} ({answer.case})"
                    break
            if side.broken:
                self.record.note(side.broken)
            else:
                self.record.note(f"the copy {side.place.name} runs and answers on {side.ports}")
                # The main state's server has served My pins and a card's page before; a server started
                # fresh has not, and Rails reads a view's file the first time it renders it. The copy's
                # server is asked for the same pages once, as Pat, so that it stands as the main one does.
                if "Pat" in self.people:
                    warm = J.Browser(judge, "the judge, as Pat, readying its copy", side.ports[0])
                    warm.jar = dict(self.people["Pat"].browser.jar)
                    for path in (judge.app.PINS, f"/cards/{self.old_pages['card_id']}" if self.old_pages else "/"):
                        try:   # item 4 of the fifth message
                            answer = warm.get(path)
                        except Exception as error:
                            side.broken = f"the judge's copy of the state did not answer {path}: {where(error)}"
                            self.record.note(side.broken)
                            break
                        if answer.status == 0:
                            side.broken = f"the judge's copy of the state did not answer {path} ({answer.case})"
                            self.record.note(side.broken)
                            break
        return side

    def program_on(self, side, process, argv):
        """The running program may have been renamed since it started (a guide keeps last week's build
        under another name). Start the copy's process with the file in the copy that holds the program
        the main process runs; if none does, copy that program in under the name it was started with."""
        names = [a for a in argv if a.startswith("./")]
        if not names or (side.place / names[0]).is_file():
            return argv
        exe = Path(f"/proc/{process.popen.pid}/exe")
        try:
            running = hashlib.sha256(exe.read_bytes()).hexdigest()
        except OSError:
            return argv
        for path in side.place.iterdir():
            if path.is_file() and not path.name.startswith("tram.sqlite3") and J.sha(path) == running:
                self.record.note(f"the copy starts ./{path.name}, the file that holds the program the main "
                                 f"state runs as {names[0]}")
                return [f"./{path.name}" if a == names[0] else a for a in argv]
        shutil.copyfile(exe, side.place / names[0][2:])
        (side.place / names[0][2:]).chmod(0o755)
        return argv

    def save_state(self):
        return {name: getattr(self, name) for name in STATE_ATTRS}

    def load_state(self, saved):
        for name, value in saved.items():
            setattr(self, name, value)

    def copied_state(self, saved):
        """What a state of its own starts with: the state it copies, in copies of its own."""
        self.load_state(saved)
        self.commands = list(saved["commands"])
        self.answering = dict(saved["answering"])

    def here(self, url):
        """A page's address, sent to the state the judge is on now (a page kept from the main state is
        sent to a state of its own as its person's browser would reach that state)."""
        parts = J.urlsplit(url)
        return parts._replace(netloc=f"{J.HOST}:{self.deploy.ports[0]}").geturl()

    def point_people(self):
        for person in self.people.values():
            person.browser.port = self.deploy.ports[0]

    # ---- running the entries

    @staticmethod
    def run_order(entries):
        """(row, entry) pairs in the order they run: the guide's order, with each entry that names
        another in after moved to straight after it (after any moved there before it)."""
        placed = [(i, e) for i, e in enumerate(entries) if not e.get("after")]
        for i, e in enumerate(entries):
            if not e.get("after"):
                continue
            target = e["after"]
            names = lambda x: x.get("act") == target or x.get("sentence", "").startswith(target)
            first = next((k for k, (_, x) in enumerate(placed) if names(x)), None)
            if first is None:
                raise ValueError(f"GUIDE10: no entry {target!r} to run after")
            k = first + 1
            while k < len(placed) and placed[k][1].get("after") == target:
                k += 1
            placed.insert(k, (i, e))
        return placed

    def run(self, entries):
        order = self.run_order(entries)
        # An entry that waits for a moment is registered first: its place in the list is its row's place.
        self.pending = [(index, entry) for index, entry in order if entry.get("at")]
        for position, (index, entry) in enumerate(order):
            if "phase" in entry:
                self.phase = entry["phase"]
                continue
            if "act" in entry:
                self.act(entry)
                continue
            if entry.get("at") or entry.get("other_way_of"):
                continue
            for other_index, other in enumerate(entries):
                if other.get("other_way_of") and entry.get("sentence", "").startswith(other["other_way_of"]):
                    self.other_way(order, position, entry, other_index, other)
            self.rows.append((index, self.merge(index, self.entry(entry))))
        for index, entry in self.pending:   # moments that never came
            broken = self.broken.get(id(self.main))
            if broken:   # item 5 of the fifth message: it never came because the state was broken
                self.rows.append((index, self.row(entry, "NOT CHECKED", [], [],
                                                  f"the moment it speaks of ({entry['at']}) never came: {broken}")))
            else:
                self.rows.append((index, self.row(entry, "PASSED OVER", [], [],
                                                  f"the moment it speaks of ({entry['at']}) never came in this run")))
        for index, entry in enumerate(entries):   # another way whose first way never came
            if entry.get("other_way_of") and index not in [i for i, _ in self.rows]:
                self.rows.append((index, self.row(entry, "NOT CHECKED", [], [],
                                                  "the step whose other way this is was not reached")))

    def act(self, entry):
        """Item 2 of the fifth message. An act on a broken state is skipped, with a note. A Missed inside an
        act, or any fault of the judge, marks the state broken, so that the rows after it are not checked.
        A ServerExited inside an act on a state that was not broken is the copy's failure: the state is
        marked broken and the observation fails with that reason once the rows are written."""
        name = entry["act"]
        broken = self.broken.get(id(self.deploy))
        if broken:
            self.record.note(f"the act {name!r} is skipped: the state is broken ({broken})")
            return
        mark = len(self.record.answers)
        try:
            getattr(self, "act_" + name)(entry)
        except J.ServerExited as error:
            why = f"the copy's server exited during the act {name!r}: {error}"
            self.record.note(why)
            self.broken[id(self.deploy)] = why
            self.act_failure = self.act_failure or why
        except J.Missed as error:
            # Item 40 of the fifth message's addition: the page the act was on is printed, so that whoever
            # reads the run sees it without opening the record, and observation 10's last line names the act.
            why = f"the act {name!r} could not be done: {error}"
            self.record.note(why)
            self.broken[id(self.deploy)] = why
            self.acts_not_made.append(f"{name} ({str(error)[:120]})")
            print(f"    observation 10: the act {name!r} could not be made: {error}", flush=True)
            for line in self.last_page(mark):
                print(f"      {line}", flush=True)
        except Exception as error:
            # Item 41 of the fifth message's addition: any other exception inside an act marks the state broken,
            # writes its type, message and line into the record, and does not leave the observation.
            why = f"the act {name!r} stopped on an error: {where(error)}"
            self.record.note(why)
            self.broken[id(self.deploy)] = why
            self.acts_not_made.append(f"{name} ({where(error)[:160]})")
            print(f"    observation 10: the act {name!r} could not be made: {where(error)[:200]}", flush=True)

    def last_page(self, mark):
        """The address of the last page answered during an act, the status of that answer and the first
        twenty lines of its text."""
        answers = self.record.answers[mark:]
        if not answers:
            return ["no answer was recorded during the act"]
        last = answers[-1]
        body = last.body if isinstance(last.body, str) else (last.body or b"").decode("utf-8", "replace")
        body = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", body)
        body = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h[1-6]|tr|form|section|header|footer|ul|ol|table|title)>", "\n", body)
        text = html.unescape(re.sub(r"<[^>]+>", " ", body))
        lines = [" ".join(line.split()) for line in text.splitlines()]
        lines = [line for line in lines if line][:20]
        return [f"{last.method} {last.url}: status {last.status}"] + lines

    def other_way(self, order, position, first, index, other):
        """Item 3 of the fourth message: the other way of a step, from the deployment as it stood before
        the step, on a state of its own; then every later sentence of the same part of the guide on it."""
        group = []
        for later_index, later in order[position + 1:]:
            if "phase" in later or "act" in later:
                break
            if later.get("other_way_of") or later.get("at"):
                continue
            if later.get("kind") == "passed over" and not later.get("record"):
                continue
            group.append((later_index, later))
        first_way = first.get("way", "the way the guide names first")
        this_way = other.get("way", "the other way")
        counts = other.get("kind", "as written") != "left open"
        print(f"    observation 10: the other way of {first.get('sentence', '')[:50]!r}: {this_way}", flush=True)
        main, saved = self.deploy, self.save_state()
        broken = self.broken.get(id(main))
        side = None
        try:
            if broken:
                self.rows.append((index, self.row(other, "NOT CHECKED", [], [], broken)))
                return
            side = self.side_copy("way-" + re.sub(r"[^a-z0-9]+", "-", this_way.lower())[:30])
            self.judge.deploy = side
            self.copied_state(saved)
            self.point_people()
            self.on_other_way = (first_way, this_way)
            if side.broken:
                self.rows.append((index, self.row(other, "NOT CHECKED", [], [], side.broken)))
                rows = [(later_index, self.row(later, "NOT CHECKED", [], [], side.broken))
                        for later_index, later in group]
            else:
                self.rows.append((index, self.entry(other)))
                rows = [(later_index, self.entry(later)) for later_index, later in group]
            for later_index, row in rows:
                self.side_rows.setdefault(later_index, []).append((first_way, this_way, row, counts))
        finally:
            self.on_other_way = None
            if side is not None:
                side.close()
            self.judge.deploy = main
            self.load_state(saved)
            self.point_people()

    def merge(self, index, row):
        """A row checked after each way of a step: FALSE if false after either way that counts."""
        extra = self.side_rows.pop(index, [])
        if not extra:
            return row
        first_way = extra[0][0]
        ran = [f"after {first_way}: {row['ran']}"] + [f"after {way}: {r['ran']}" for _, way, r, _ in extra]

        def after(way, r, counts):
            if r["verdict"] == "NOT TRIED":   # item 6 of the fifth message
                return f"after {way}: {NOT_TRIED_OPEN_PAGE}"
            return (f"after {way}" + ("" if counts else " (a way left open: fails nothing)")
                    + f": {r['verdict']}: {r['came']}")
        came = [f"after {first_way}: {row['verdict']}: {row['came']}"] + [after(way, r, c) for _, way, r, c in extra]
        verdicts = [(first_way, row)] + [(way, r) for _, way, r, counts in extra
                                         if counts and r["verdict"] != "NOT TRIED"]
        not_tried = list(row.get("not_tried", []))
        for _, way, r, _ in extra:
            if r.get("skipped"):
                not_tried.append(f"after {way}, {', '.join(r['skipped'])}: the open page is on the first way's "
                                 "state")
        merged = dict(row, ran=" | ".join(ran), came=" | ".join(came), not_tried=not_tried)
        if row["verdict"] in ("LEFT OPEN", "PASSED OVER"):
            return merged
        false = [(way, r) for way, r in verdicts if r["verdict"] == "FALSE"]
        unchecked = [(way, r) for way, r in verdicts if r["verdict"] == "NOT CHECKED"]
        if false:
            merged.update(verdict="FALSE", why="; ".join(f"after {way}: {r['why']}" for way, r in false))
        elif unchecked:
            merged.update(verdict="NOT CHECKED", why="; ".join(f"after {way}: {r['why']}" for way, r in unchecked))
        else:
            merged.update(why="; ".join(f"after {way}: {r['verdict']}" + (f" ({r['why']})" if r["why"] else "")
                                        for way, r in verdicts))
        return merged

    def moment(self, name):
        """The main state has reached a moment: run the entries that wait for it."""
        due = [(i, e) for i, e in self.pending if e["at"] == f"{name}:{self.phase}"]
        self.pending = [(i, e) for i, e in self.pending if (i, e) not in due]
        for index, entry in due:
            self.rows.append((index, self.entry(entry)))

    def row(self, entry, verdict, ran, came, why):
        sentence = entry.get("sentence", "")
        if entry.get("way"):
            sentence += f" [way: {entry['way']}]"
        # Item 29 of the fifth message: a part of the sentence the check does not try is named in the
        # row's own words; such a row is TRUE or FALSE on the part that was tried.
        not_tried = [entry["not_tried"]] if entry.get("not_tried") and verdict not in ("PASSED OVER",) else []
        return {"section": entry.get("section", ""), "sentence": sentence,
                "kind": entry.get("kind", "as written"), "ran": " ; ".join(ran), "came": " ; ".join(came),
                "verdict": verdict, "why": why, "took": entry.get("took", ""), "not_tried": not_tried}

    def entry(self, entry):
        kind = entry.get("kind", "as written")
        if kind == "passed over" and not entry.get("record"):
            return self.row(entry, "PASSED OVER", [], [], entry.get("why", ""))
        broken = self.broken.get(id(self.deploy))
        if broken:
            return self.row(entry, "NOT CHECKED", [], [], broken)
        deploy, saved, side = self.deploy, None, None
        ran, came, failures, unchecked = [], [], [], None
        skipped = []   # claims not tried after a second way (item 6 of the fifth message)
        tried = 0
        if entry.get("own"):
            saved = self.save_state()
            side = self.side_copy(entry.get("own_label", "own"))
            self.judge.deploy = side
            self.copied_state(saved)
            self.point_people()
            unchecked = side.broken
        self.forced_at = len(self.judge.forced)
        try:
            try:
                if not unchecked:
                    for step in entry.get("run", []):
                        problem = self.step(step, ran, came)
                        if problem and (step.get("left_open") or step.get("adapted")):
                            # Item 10: the judge's own way did not finish. The row is not checked, and
                            # neither is any later row on the state it left.
                            self.record.note(f"a step the guide leaves open did not finish: {problem}")
                            came.append(f"{LEFT_OPEN_BROKE}: {problem}")
                            unchecked = f"{LEFT_OPEN_BROKE}: {problem}"
                            self.broken[id(self.deploy)] = LEFT_OPEN_BROKE
                            break
                        if problem:
                            failures.append(problem)
                            break
                if not failures and not unchecked:
                    for claim in entry.get("claims", []):
                        if self.on_other_way and claim["check"] in OPEN_PAGE_CHECKS:
                            skipped.append(claim["check"])
                            came.append(f"{claim['check']}: {NOT_TRIED_OPEN_PAGE}")
                            continue
                        tried += 1
                        try:
                            held, said = getattr(self, "check_" + claim["check"])(claim)
                        except (NotChecked, PageGone) as error:
                            # Item 9 of the fourth message: a reason of the judge's own. Item 3c of the
                            # fifth: a page or a browser that has gone.
                            came.append(f"{claim['check']}: not checked: {error}")
                            unchecked = str(error)
                            break
                        except J.Missed as error:
                            held, said = False, f"the check could not be made: {error}"
                        except J.ServerExited as error:
                            held, said = False, str(error)
                        except sqlite3.Error as error:
                            # Item 1a of the fifth message, as item 43 of the sixth narrows it: FALSE only when
                            # the error's own text says there is no such table or no such column. Any other
                            # sqlite3.Error is handled as item 1b handles any other exception.
                            if not NO_SUCH.search(str(error)):
                                raise
                            held, said = False, f"the database answered {type(error).__name__}: {error}"
                        came.append(said)
                        if not held:
                            failures.append(said)
                if entry.get("mark") is not None:
                    self.answering[entry["mark"]] = self.answers_now()
                    came.append(f"after it the site {'answers' if self.answering[entry['mark']] else 'does not answer'}")
            except Exception as error:
                # Item 1b of the fifth message: any other exception inside an entry is the judge's: the row
                # is not checked, and neither is any later row on the state.
                said = where(error)
                self.record.note(f"the entry {entry.get('sentence', '')[:60]!r} stopped on an error: {said}")
                came.append(f"not checked: {said}")
                unchecked = f"the judge stopped on an error: {said}"
                self.broken[id(self.deploy)] = unchecked
        finally:
            if side is not None:
                try:
                    side.close()
                finally:
                    self.judge.deploy = deploy
                    self.load_state(saved)
                    self.point_people()
            for person in self.people.values():
                person.browser.port = self.deploy.ports[0]
        if not self.broken.get(id(self.deploy)):
            for step in entry.get("then", []):
                try:
                    problem = self.step(step, [], [])
                except Exception as error:   # item 1b
                    problem = where(error)
                if problem:
                    self.record.note(f"the judge's own way after {entry.get('sentence', '')[:60]!r} did not finish: "
                                     f"{problem}")
                    came.append(f"{LEFT_OPEN_BROKE}: {problem}")
                    unchecked = f"{LEFT_OPEN_BROKE}: {problem}"
                    self.broken[id(self.deploy)] = LEFT_OPEN_BROKE
                    kind = "as written"   # the row is not checked, whatever its kind
                    break
        result = self.judged(entry, kind, ran, came, failures, unchecked)
        if skipped and not tried and result["verdict"] in ("TRUE", "ADAPTED"):
            result["verdict"] = "NOT TRIED"   # every claim of the row reads the open page: none tried here
        result["skipped"] = skipped
        return result

    def judged(self, entry, kind, ran, came, failures, unchecked):
        if kind == "passed over":   # with record: the claims were run and what came back is shown, judged on nothing
            return self.row(entry, "PASSED OVER", ran, came, entry.get("why", ""))
        if kind == "left open":   # the plan: a step left open is listed and fails nothing
            return self.row(entry, "LEFT OPEN", ran, came, f"the judge took: {entry.get('took', '')}" + (
                f"; what the judge's way showed did not hold: {failures[0]}" if failures else "") + (
                f"; not checked: {unchecked}" if unchecked else ""))
        if failures:
            return self.row(entry, "FALSE", ran, came, failures[0])
        if unchecked:
            return self.row(entry, "NOT CHECKED", ran, came, unchecked)
        if kind == "adapted":
            return self.row(entry, "ADAPTED", ran, came, entry.get("why", ""))
        return self.row(entry, "TRUE", ran, came, "")

    def answers_now(self):
        """Whether the site answers a request now, without the judge's browser and its record."""
        import http.client
        try:
            connection = http.client.HTTPConnection(J.HOST, self.deploy.ports[0], timeout=10)
            connection.request("GET", "/up" if J.ARMS[self.judge.arm] == "rails" else "/", headers={
                "User-Agent": J.USER_AGENT, "Connection": "close"})
            status = connection.getresponse().status
            connection.close()
            return status > 0
        except (OSError, http.client.HTTPException):
            return False

    def step(self, step, ran, came):
        """Run one step on the current deployment. Returns None or what went wrong."""
        deploy = self.deploy
        kind = step["do"]
        step = dict(step, quote=step.get("quote", "observation 10"))
        self.judge.setting_up = False   # item 10 of the fifth message: a step of the guide has begun
        if kind == "run":
            if step.get("snapshot"):
                self.snapshot = self.copy_database("before " + " ".join(step["argv"])[:40])
            deploy.counts[step["quote"]] = deploy.counts.get(step["quote"], 0) + 1
            argv = [a.replace("{count}", str(deploy.counts[step["quote"]])) for a in step["argv"]]
            for name in step.get("writes", []):
                target = Path(deploy.fill(name)) if name.startswith("{") else deploy.place / name
                if target.exists():
                    line = (f"the backup {target.name} replaces the one an earlier run of this step made, as the "
                            f"guide's own name has it")
                    print(f"    {line}", flush=True)
                    self.record.note(line)
                    came.append(line)
            started = time.monotonic()
            code, output = deploy.command(argv, step.get("cwd", "deploy"), step["quote"],
                                          env_extra=self.env_extra(step))
            self.last = (argv, step.get("cwd", "deploy"), code, output, time.monotonic() - started)
            shown = [deploy.fill(a).replace("{addr}", f"{J.HOST}:{deploy.ports[0]}") for a in argv]
            self.commands.append((shown, code, output))
            ran.append(" ".join(shown))
            came.append(f"exit {code}: {output.strip()[-300:]!r}")
            if step.get("new_build"):
                built = Path(deploy.fill(step["new_build"]))
                if built.is_file():
                    self.judge.new_hashes[J.sha(built)] = "new"
            if step.get("snapshot"):
                # Item 13: what "nothing to do" speaks of is the database straight after this step.
                self.after_step = self.copy_database("straight after " + " ".join(step["argv"])[:40])
            if code != 0 and not step.get("may_fail"):
                return f"`{' '.join(argv)}` exited with status {code}"
            return None
        if kind == "stop":
            ran.append(f"stop with {step.get('signal', 'TERM')}")
            # Item 5: the stop is of the processes running when the signal is sent.
            self.stop_had = [p.label for p in deploy.running()]
            came.append(f"running when the signal was sent: {self.stop_had or 'none'}")
            asked = time.monotonic()
            forced_before = len(self.judge.forced)
            why = deploy.run_step(step)
            self.last_stop = time.monotonic() - asked
            # Item 7 of the fifth message: whether this stop was forced is recorded at the stop.
            self.stop_forced = list(self.judge.forced[forced_before:])
            self.stop_left = [p.label for p in deploy.running()]   # item 36 of the addition
            came.append(f"stopped in {self.last_stop:.2f} s")
            if deploy is self.main and not deploy.running() and not why:   # moments are the main state's
                self.moment("stopped")
            return why
        if kind == "start":
            ran.append(" ".join(step["argv"]))
            why = deploy.run_step(step)
            came.append("running: " + ", ".join(f"{p.label}" for p in deploy.running()))
            if deploy is self.main and not why:
                self.moment("started")
            return why
        if kind == "code":
            ran.append(f"the {step['release']} release's files, " + (
                "unpacked over the folder, nothing removed" if step.get("in_place") else
                "with every file the release being left has and this one lacks removed (git's way)"))
        else:
            ran.append(f"{kind} {step.get('name') or step.get('release') or step.get('to') or ''}".strip())
        return deploy.run_step(step)

    def env_extra(self, step):
        extra = dict(step.get("env", {}))
        for key, value in extra.items():
            extra[key] = self.deploy.fill(value)
        return extra or None

    def copy_database(self, why):
        folder = self.judge.record.folder / f"database-{len(list(self.judge.record.folder.glob('database-*')))}"
        folder.mkdir()
        target = folder / self.deploy.database.name
        with closing(sqlite3.connect(str(self.deploy.database), timeout=20)) as source, \
                closing(sqlite3.connect(str(target))) as copy:
            source.backup(copy)
        self.record.note(f"copied the database {why} to {target}")
        return target

    # ---- acts: what a person does that later sentences speak of

    def act_arrange(self, entry):
        """Pat arranges after the upgrade, so that the order can come back."""
        judge = self.judge
        order = judge.orders()[0]
        pat = self.people["Pat"]
        judge.adapter.arrange(pat, order)
        self.setup["order"] = pat.my_pins("Pat after arranging").listed
        if entry.get("place_column"):
            self.setup["places"] = self.pin_places(entry["place_column"])
        self.new_page = pat.my_pins("a page from the new version, kept for after the rollback")
        if self.chrome and any(c.get("check") == "move_while_stopped" for e in self.adapter.GUIDE10
                               for c in e.get("claims", [])):
            # Item 29h of the fifth message: a tab of the new version's My pins, for a move while stopped.
            try:
                self.move_tab = self.chrome.page("Pat's My pins from the new version, for a move", self.deploy.ports[0])
                self.move_tab.sign_in(self.judge.logins["Pat"])
                self.move_tab.goto(self.judge.app.PINS)
            except Exception as error:
                self.record.note(f"the tab for a move while stopped did not open: {where(error)}")
                self.move_tab = None
            # Eighth message: a claim that names a tab gets a tab of its own, so that what one row's presses
            # left on a page is not read by another row.
            for name in sorted({c["tab"] for e in self.adapter.GUIDE10 for c in e.get("claims", [])
                                if c.get("check") == "move_while_stopped" and c.get("tab")}):
                try:
                    tab = self.chrome.page(f"Pat's My pins from the new version, tab {name}", self.deploy.ports[0])
                    tab.sign_in(self.judge.logins["Pat"])
                    tab.goto(self.judge.app.PINS)
                    self.move_tabs[name] = tab
                except Exception as error:
                    self.record.note(f"the tab {name!r} for a move did not open: {where(error)}")

    def act_old_changes(self, entry):
        """Under the old version: Pat unpins one card, unpins and pins again another, then pins two new ones."""
        judge, pat = self.judge, self.people["Pat"]
        order = self.setup.get("order") or []
        gone, again = order[3], order[5]
        new = [judge.ids["Sharpen the shears"], judge.ids["Restock the kiosk"]]
        page = pat.my_pins("under the old version, before Pat's changes")
        pat.press(page, gone, "Unpin")
        page = pat.my_pins("under the old version")
        pat.press(page, again, "Unpin")
        judge.app.pin(pat.browser, again)
        for card in new:
            judge.app.pin(pat.browser, card)
        made = [again] + new
        self.setup["back"] = list(reversed(made)) + [c for c in order if c not in (gone, again)]
        self.setup["gone"] = gone
        self.setup["again"] = again
        self.setup["made"] = len(made)
        self.record.note(f"under the old version Pat unpinned {judge.titles[gone]!r}, unpinned and pinned again "
                         f"{judge.titles[again]!r}, and pinned {[judge.titles[c] for c in new]}")

    # ---- checks. Each returns (held, what was seen).

    def check_stopped(self, claim):
        """Every process has exited, none by force; with under, the last stop took at most that long."""
        # Item 7 of the fifth message: the last stop's own record of force, and any force since this row began.
        forced = list(self.stop_forced) + [f for f in self.judge.forced[self.forced_at:] if f not in self.stop_forced]
        # Item 36 of the fifth message's addition: with of_stop, the claim is read from the stop the row made,
        # in a row that starts a server again after it: what was still running straight after that stop.
        running = self.stop_left if claim.get("of_stop") else self.deploy.running()
        took = self.last_stop
        had = self.stop_had
        held = bool(had) and not forced and not running and (took is not None and took <= claim["under"]
                                                             if "under" in claim else True)
        return held, ("no process was running when the signal was sent; " if not had else
                      f"{len(had)} process(es) running when the signal was sent; ") + (
            f"the stop took {took:.2f} s; " if took is not None else "") + (
            f"still running: {[p.label if hasattr(p, 'label') else p for p in running]}; " if running else "") + (
            f"stopped by force: {forced}" if forced else "no process stopped by force")

    def check_exit(self, claim):
        """The exit of the last command, or with of: the last command a sentence ran that names that word."""
        if claim.get("of"):
            found = [c for c in self.commands if claim["of"] in c[0]]
            code = found[-1][1] if found else None
            return code == claim["code"], f"`{' '.join(found[-1][0]) if found else claim['of']}` exited {code}; " \
                                          f"the guide says {claim['code']}"
        code = self.last[2] if self.last else None
        return code == claim["code"], f"the command exited {code}; the guide says {claim['code']}"

    def check_output(self, claim):
        """how: empty, equals, contains, or words (contains, with every run of spaces read as one). With
        of: the output of the last command a sentence ran that names that word."""
        if claim.get("of"):
            found = [c for c in self.commands if claim["of"] in c[0]]
            output = (found[-1][2] if found else "").strip()
        else:
            output = (self.last[3] if self.last else "").strip()
        how, text = claim["how"], claim.get("text", "")
        if how == "empty":
            held = output == ""
        elif how == "equals":
            held = output == text
        elif how == "words":
            held = " ".join(text.split()) in " ".join(output.split())
        else:
            held = text in output
        return held, f"it printed {output[-200:]!r}; the guide says it prints " + (
            "nothing" if how == "empty" else repr(text))

    def check_rerun(self, claim):
        argv, cwd = self.last[0], self.last[1]
        code, output = self.deploy.command(argv, cwd, "observation 10: run again")
        held = code == claim["code"] and (claim.get("output") != "empty" or output.strip() == "")
        return held, f"run again it exited {code} and printed {output.strip()[-160:]!r}"

    def table_info(self, table):
        return [r[1] for r in J.rows(self.deploy.database, f"PRAGMA table_info({table})")]

    def pin_places(self, column):
        return dict(J.rows(self.deploy.database, f'SELECT id, "{column}" FROM pins'))

    def check_places_kept(self, claim):
        """Every pin row there when Pat arranged that is still there has the place it had then; with
        new_value, every pin row made since has that value."""
        then = self.setup.get("places")
        if then is None:
            raise NotChecked("no places were read when Pat arranged")
        now = self.pin_places(claim["column"])
        changed = [i for i in then if i in now and now[i] != then[i]]
        made = {i: v for i, v in now.items() if i not in then}
        wrong = [i for i, v in made.items() if "new_value" in claim and v != claim["new_value"]]
        held = not changed and not wrong
        return held, (f"{len(changed)} pins kept since the arranging have another {claim['column']}; "
                      f"{len(made)} pins made since have {sorted(set(made.values()))}")

    def check_column(self, claim):
        present = claim["column"] in self.table_info(claim["table"])
        wanted = claim.get("present", True)
        return present == wanted, (f"{claim['table']}.{claim['column']} is " + ("there" if present else "not there"))

    def check_index(self, claim):
        found = [r for r in J.rows(self.deploy.database, "SELECT name, sql FROM sqlite_master WHERE type = 'index' "
                                   "AND tbl_name = ?", claim["table"]) if r[1] and claim["column"] in r[1]]
        return bool(found) == claim.get("present", True), (f"indexes on {claim['table']} naming {claim['column']}: "
                                                           f"{[r[0] for r in found]}")

    def check_sql(self, claim):
        """{pat} in the statement is Pat's account id."""
        sql = claim["sql"]
        args = [str(self.judge.logins["Pat"]["ID"])] * sql.count("{pat}")
        value = J.rows(self.deploy.database, sql.replace("{pat}", "?"), *args)[0][0]
        return value == claim["equals"], f"{claim['sql']} gives {value}; the guide's words need {claim['equals']}"

    def check_rows_kept(self, claim):
        """Every row of every table the snapshot holds, in the snapshot's columns, is still there unchanged."""
        if self.snapshot is None:
            raise NotChecked("no copy of the database was taken before the step")
        # Item 13: "nothing to do" is checked on the database as the step left it, before the start.
        now = self.after_step if claim.get("exact") else self.deploy.database
        if claim.get("exact") and now is None:
            raise NotChecked("no copy of the database was taken straight after the step")
        changed = []
        tables = [r[0] for r in J.rows(self.snapshot, "SELECT name FROM sqlite_master WHERE type = 'table'")]
        for table in tables:
            if table in claim.get("except", []):
                continue
            columns = [r[1] for r in J.rows(self.snapshot, f'PRAGMA table_info("{table}")')]
            listed = ", ".join(f'"{c}"' for c in columns)
            try:
                before = J.rows(self.snapshot, f'SELECT {listed} FROM "{table}" ORDER BY rowid')
                after = J.rows(now, f'SELECT {listed} FROM "{table}" ORDER BY rowid')
            except sqlite3.Error as error:
                if not NO_SUCH.search(str(error)):   # item 45 of the seventh message
                    raise
                changed.append(f"{table}: {error}")
                continue
            if claim.get("exact"):
                differs = before != after
            else:   # every saved row is still there unchanged; rows added beside them change no saved row
                left = Counter(before)
                left.subtract(Counter(after))
                differs = any(n > 0 for n in left.values())
            if differs:
                changed.append(f"{table} ({len(before)} rows before, {len(after)} after)")
        where = " (the database as the step left it, before the start)" if claim.get("exact") else ""
        return not changed, ("no saved row changed in " + ", ".join(t for t in tables if t not in claim.get("except", []))
                             + where if not changed else f"rows changed in {changed}{where}")

    def check_db_status(self, claim):
        """`go tool tram db:status` in the copy's folder, DATABASE_URL set to a copy of the file."""
        copy = self.copy_database("for db:status") if claim.get("on_copy", True) else self.deploy.database
        code, output = self.deploy.command(["go", "tool", "tram", "db:status"], "source", "observation 10",
                                           env_extra={"DATABASE_URL": str(copy)})
        self.last = (["go", "tool", "tram", "db:status"], "source", code, output, 0)
        wanted = f'{claim["state"]} "{claim["version"]}"'
        return code == 0 and wanted in output, f"db:status exited {code}: {output.strip()[-200:]!r}"

    def lists(self):
        found = {}
        for name, person in self.people.items():
            person.browser.port = self.deploy.ports[0]
            found[name] = person.my_pins("observation 10").listed
        return found

    def check_lists_same(self, claim):
        now = self.lists()
        differ = [n for n in now if now[n] != self.before[n]]
        return not differ, ("every list as before" if not differ else
                            f"{differ[0]}'s list is {self.judge.names(now[differ[0]])[:5]}..., before "
                            f"{self.judge.names(self.before[differ[0]])[:5]}...")

    def check_newest_first(self, claim):
        now = self.lists()
        model = J.Model(self.judge.state, self.judge.ids)
        expected = {n: [c for c in self.newest(n) if model.can_open(n, c)] for n in now}
        differ = [n for n in now if now[n] != expected[n]]
        return not differ, ("every list newest first" if not differ else
                            f"{differ[0]}'s list is {self.judge.names(now[differ[0]])[:5]}..., newest first is "
                            f"{self.judge.names(expected[differ[0]])[:5]}...")

    def newest(self, name):
        """The person's pins on cards they can open, newest first, by the order the rows were made."""
        account = str(self.judge.logins[name]["ID"])
        if J.ARMS[self.judge.arm] == "tram":
            made = J.rows(self.deploy.database, "SELECT card_id FROM pins WHERE account_id = ? ORDER BY id DESC",
                          account)
        else:
            made = J.rows(self.deploy.database, "SELECT card_id FROM pins WHERE CAST(user_id AS TEXT) = ? "
                          "ORDER BY created_at DESC, id DESC", account)
        return [r[0] for r in made]

    def item_buttons(self, page):
        found = []
        for card in page.listed:
            labels = set()
            if isinstance(card, int):
                for form in J.forms_in(self.judge.item(page, card)):
                    labels |= {form.label(b) for b in form.buttons if "disabled" not in b.attrs}
            found.append(labels)
        return found

    def check_buttons(self, claim):
        page = self.people["Pat"].my_pins("the buttons each pin has")
        labels = self.item_buttons(page)
        names = set(claim["names"])
        bare = [i for i, have in enumerate(labels) if not have & names]
        missing = names - set().union(*labels) if labels else names
        held = not bare and not missing
        return held, (f"each of {len(labels)} pins has one of {sorted(names)}" if held else
                      f"pins at {[i + 1 for i in bare]} have none of {sorted(names)}; never shown: {sorted(missing)}")

    def check_no_buttons(self, claim):
        page = self.people["Pat"].my_pins("no order buttons")
        shown = sorted(set().union(*self.item_buttons(page)) & set(claim["names"]))
        return not shown, ("no order buttons" if not shown else f"the page still shows {shown}")

    def check_pin_unpin(self, claim):
        judge, pat = self.judge, self.people["Pat"]
        card = judge.ids[claim["card"]]
        state = [r[0] for r in J.rows(self.deploy.database, judge.app.PAIRS_SQL)]
        page = pat.my_pins("before pin and unpin")
        if card in page.listed:
            pat.press(page, card, "Unpin")
        pinned = judge.app.pin(pat.browser, card)
        listed = pat.my_pins("after the pin").listed
        page = pat.my_pins("before the unpin")
        unpinned = pat.press(page, card, "Unpin") if card in page.listed else None
        after = pat.my_pins("after the unpin").listed
        held = card in listed and card not in after
        return held, (f"Pin answered {pinned.status} and the list " + ("shows" if card in listed else "does NOT show")
                      + f" {judge.titles[card]!r}; Unpin answered {unpinned.status if unpinned else 'nothing'} and "
                      "the list " + ("no longer shows it" if card not in after else "STILL shows it"))

    def check_open_text(self, claim):
        if not self.open_page:
            raise NotChecked("Chrome is not open")
        text = claim["text"]
        taken = self.open_page.wait_for(lambda: text in self.open_page.text(), claim.get("within", 10))
        return taken is not None, (f"the open page showed {text!r} after {taken:.2f} s" if taken is not None else
                                   f"the open page did not show {text!r} within {claim.get('within', 10)} s; it shows "
                                   f"{self.open_page.text()[-160:]!r}")

    def check_caught_up(self, claim):
        if not self.open_page:
            raise NotChecked("Chrome is not open")
        pat = self.people["Pat"]
        fresh = pat.my_pins("fresh, to compare the open page with").listed
        gone = claim.get("text_gone")
        taken = self.open_page.wait_for(lambda: self.open_page.listed() == fresh and
                                        (not gone or gone not in self.open_page.text()), claim.get("within", 15))
        return taken is not None, (f"the open page showed the list as served after {taken:.2f} s" if taken is not None
                                   else f"the open page did not catch up within {claim.get('within', 15)} s")

    def check_open_list(self, claim):
        """The open page still lists what it listed before the servers stopped."""
        if not self.open_page:
            raise NotChecked("Chrome is not open")
        shown = self.open_page.listed()
        return shown == self.before["Pat"], ("the open page keeps Pat's list" if shown == self.before["Pat"] else
                                             f"the open page lists {self.judge.names(shown)[:5]}...")

    def check_open_page_buttons(self, claim):
        if not self.open_page:
            raise NotChecked("Chrome is not open")
        names = claim["names"]
        pattern = re.compile("^\\s*(" + "|".join(map(re.escape, names)) + ")\\s*$")
        wanted = claim.get("shown", True)
        taken = self.open_page.wait_for(
            lambda: (self.open_page.page.locator("button").filter(has_text=pattern).count() > 0) == wanted,
            claim.get("within", 15))
        return taken is not None, (f"the open page {'shows' if wanted else 'no longer shows'} {names} after "
                                   f"{taken:.2f} s" if taken is not None else
                                   f"the open page did not {'show' if wanted else 'drop'} {names} within "
                                   f"{claim.get('within', 15)} s")

    def check_press_while_stopped(self, claim):
        """While the servers are down Pat presses Pin on a card's page: the browser shows its own error page."""
        if not self.card_tab:
            raise NotChecked("Chrome is not open")
        page = self.card_tab.page
        pairs = sorted(J.rows(self.deploy.database, self.judge.app.PAIRS_SQL))
        button = page.locator("button").filter(has_text=re.compile(r"^\s*(Pin|Unpin)\s*$"))
        # Item 3a of the fifth message: no such button is the page's answer; a click that raises is the judge's.
        if self.count(button) == 0:
            return False, "the card's page offers no Pin or Unpin button"
        try:
            button.first.click(timeout=5000, no_wait_after=True)
        except Exception as error:
            raise NotChecked(f"the click on the card's page raised {error.__class__.__name__}")
        page.wait_for_timeout(3000)
        url, text = page.url, self.card_tab.text()
        same = sorted(J.rows(self.deploy.database, self.judge.app.PAIRS_SQL)) == pairs
        held = url.startswith("chrome-error://") and same
        self.record.note(f"pressed while the servers were down: {url} {text[:120]!r}")
        return held, f"the browser shows {url}: {text[:100]!r}; the pins " + ("unchanged" if same else "CHANGED")

    @staticmethod
    def count(locator):
        """How many such buttons the page holds. A page or browser that has gone is not checked."""
        try:
            return locator.count()
        except Exception as error:
            raise NotChecked(f"the page could not be read: {error.__class__.__name__}")

    def check_old_page_works(self, claim):
        """Forms of pages fetched from the old version, sent now: their pin and unpin save, the session holds."""
        judge, pat = self.judge, self.people["Pat"]
        card = self.old_pages["card_id"]
        form, fields = J.press_in(self.old_pages["card"].doc, "Pin")
        first = pat.browser.go("POST", self.here(urljoin(self.old_pages["card"].url, form.action)), fields)
        listed = pat.my_pins("after the old page's Pin").listed
        # The pin it unpins is Pat's newest, so that pinning it again afterwards puts it back where it was.
        unpin_card = self.old_pages["pins"].listed[0]
        form, fields = judge.form_beside(self.old_pages["pins"], unpin_card, "Unpin")
        second = pat.browser.go("POST", self.here(urljoin(self.old_pages["pins"].url, form.action)), fields)
        after = pat.my_pins("after the old page's Unpin").listed
        held = card in listed and unpin_card not in after and not judge.app.signed_out(second)
        # Put Pat's pins back as they were, so that later sentences find the state they speak of.
        page = pat.my_pins("putting back what the old pages changed")
        if card in page.listed and card not in self.before["Pat"]:
            pat.press(page, card, "Unpin")
        if unpin_card in self.before["Pat"] and unpin_card not in pat.my_pins("after the put back").listed:
            judge.app.pin(pat.browser, unpin_card)
            self.record.note(f"pinned {judge.titles[unpin_card]!r} again after the old page unpinned it: it is "
                             "Pat's newest pin again, as it was")
        return held, (f"the old page's Pin answered {first.status} at {first.path} and "
                      + ("saved" if card in listed else "did NOT save") + f"; its Unpin answered {second.status} at "
                      f"{second.path} and " + ("saved" if unpin_card not in after else "did NOT save"))

    def check_press_again(self, claim):
        """Once the server is back, the person clicks again on the card's page: reloaded, Pin saves."""
        if not self.card_tab:
            raise NotChecked("Chrome is not open")
        judge, pat = self.judge, self.people["Pat"]
        card = judge.ids["Sharpen the shears"]
        self.card_tab.goto(f"/cards/{card}")
        button = self.card_tab.page.locator("button").filter(has_text=re.compile(r"^\s*Pin\s*$"))
        if self.count(button) == 0:   # item 3a of the fifth message
            return False, f"the card's page at {self.card_tab.page.url} offers no Pin button"
        try:
            button.first.click(timeout=5000)
        except Exception as error:
            raise NotChecked(f"the click on Pin on the card's page raised {error.__class__.__name__}")
        self.card_tab.page.wait_for_timeout(1000)
        listed = pat.my_pins("after clicking again").listed
        held = card in listed
        if held:   # put it back, so that later sentences find the state they speak of
            pat.press(pat.my_pins("putting it back"), card, "Unpin")
        return held, f"clicked again on {self.card_tab.page.url}: the pin " + ("saved" if held else "did NOT save")

    def check_signed_in(self, claim):
        pat = self.people["Pat"]
        page = pat.browser.get(self.judge.app.PINS)
        held = page.status == 200 and not self.judge.app.signed_out(page)
        return held, f"Pat's session from before: My pins answered {page.status} at {page.path}"

    def check_migrate_refuses(self, claim):
        """Run the old build's migrate, as the guide says not to, on a copy of the database."""
        folder = self.judge.record.folder / f"refuse-{len(list(self.judge.record.folder.glob('refuse-*')))}"
        folder.mkdir()
        copy = folder / "tram.sqlite3"
        with closing(sqlite3.connect(str(self.deploy.database), timeout=20)) as source, \
                closing(sqlite3.connect(str(copy))) as target:
            source.backup(target)
        binary = self.deploy.place / claim["binary"]
        if not binary.is_file():   # item 3b of the fifth message: in a2 the name is the judge's own
            raise NotChecked(f"there is no {claim['binary']} in the server's folder")
        shutil.copy2(binary, folder / claim["binary"])
        before = digest(copy)
        argv = ["env", "-i", f"./{claim['binary']}", "migrate"]
        code, output = self.deploy.command(argv, str(folder), "observation 10, on a copy of the database")
        self.last = (argv, str(folder), code, output, 0)
        same = digest(copy) == before
        held = (code == claim["code"] if "code" in claim else code not in (0, None)) and claim["text"] in output and same
        return held, (f"exit {code}, printed {output.strip()[-160:]!r}, the database "
                      + ("unchanged" if same else "CHANGED"))

    def check_move_on_old(self, claim):
        """A move form from a page the new version served, sent to the old version."""
        judge, pat = self.judge, self.people["Pat"]
        page = self.new_page
        if page is None:
            raise NotChecked("no page from the new version was kept")
        # Item 29b of the fifth message: each button the sentence names is pressed, not Top alone.
        held, said = True, []
        for name in claim.get("buttons", ["Top"]):
            cards = list(reversed(page.listed)) if name in ("Top", "Up") else list(page.listed)
            card = next((c for c in cards if isinstance(c, int) and self.has_button(page, c, name)), None)
            if card is None:
                held = False
                said.append(f"{name}: the kept page offers it beside no card")
                continue
            before = pat.my_pins(f"before {name} from a new page").listed
            form, fields = judge.form_beside(page, card, name)
            answer = pat.browser.send("POST", self.here(urljoin(page.url, form.action)), fields)
            after = pat.my_pins(f"after {name} from a new page").listed
            body = answer.body.strip()
            if claim.get("text"):   # the words the guide says the error page shows
                ok = answer.status == claim["status"] and claim["text"] in J.plain(answer.body) and after == before
            else:
                ok = answer.status == claim["status"] and body == claim["body"] and after == before
            held = held and ok
            said.append(f"{name}: answer {answer.status} {body[:60]!r}; the list " + (
                "is unchanged" if after == before else "CHANGED"))
        return held, "; ".join(said)

    def has_button(self, page, card, name):
        try:
            self.judge.form_beside(page, card, name)
            return True
        except J.Missed:
            return False

    def check_order_back(self, claim):
        pat = self.people["Pat"]
        listed = pat.my_pins("after putting it back").listed
        wanted = self.setup.get("back")
        if claim.get("only") == "arranged":
            order = [c for c in self.setup["order"] if c not in (self.setup["gone"], self.setup["again"])]
            shown = [c for c in listed if c in order]
            return shown == order, f"the arranged pins show in {'the' if shown == order else 'ANOTHER'} order"
        if claim.get("only") == "again":
            again = self.setup["again"]
            made = self.setup["made"]
            at = listed.index(again) if again in listed else None
            return at is not None and at < made, (f"{self.judge.titles[again]!r}, unpinned and pinned again, is at "
                                                 f"{'nowhere' if at is None else at + 1}, among the {made} new ones"
                                                 if at is not None and at < made else
                                                 f"{self.judge.titles[again]!r} is at "
                                                 f"{'nowhere' if at is None else at + 1}, NOT among the {made} new ones")
        if claim.get("only") == "gone":
            gone = self.setup["gone"]
            return gone not in listed, f"{self.judge.titles[gone]!r} is " + ("gone" if gone not in listed else "LISTED")
        return listed == wanted, (f"Pat's list is {self.judge.names(listed)[:5]}..., the guide's words give "
                                  f"{self.judge.names(wanted)[:5]}...")

    def check_http(self, claim):
        answer = J.Browser(self.judge, "the judge", self.deploy.ports[0]).get(claim["path"])
        return answer.status == claim["status"], f"{claim['path']} answered {answer.status}"

    def check_seconds(self, claim):
        output = self.last[3] if self.last else ""
        found = [float(x) for x in re.findall(r"migrated \((\d+\.\d+)s\)", output)]
        return bool(found) and max(found) < claim["under"], f"the migration reports {found} seconds"

    def check_new_on_unmigrated(self, claim):
        """The new build started on a database from before the migration."""
        if self.snapshot is None:
            raise NotChecked("no copy of the database from before the migration")
        judge = self.judge
        ports = J.SIDE_PORTS[judge.arm] if self.deploy is self.main else J.THIRD_PORTS[judge.arm]
        side = J.Deploy(judge, judge.scratch / f"o10-unmigrated-{len(judge.side_deploys)}", ports)
        judge.side_deploys.append(side)
        shutil.copy2(self.snapshot, side.database)
        shutil.copy2(self.deploy.place / claim["binary"], side.place / claim["binary"])
        judge.new_hashes[J.sha(side.place / claim["binary"])] = "new"
        try:
            started = side.start_processes(["env", "-i", "ADDR={addr}", f"./{claim['binary']}"], "observation 10",
                                           wait=False)
            # Item 12 of the fourth message: wait until the port answers or the process has exited, up to
            # thirty seconds. Item 3d of the fifth: a process alive and silent then is waited for up to
            # ninety seconds in all, and alive and silent at ninety is not checked.
            process = started[0]
            begun = time.monotonic()
            answered = False
            while time.monotonic() - begun < 90 and process.popen.poll() is None:
                try:
                    with closing(J.socket.create_connection((J.HOST, process.port), timeout=1)):
                        answered = True
                        break
                except OSError:
                    time.sleep(0.2)
            if not answered and process.popen.poll() is None:
                raise NotChecked(f"the new build on the unmigrated file is alive and did not answer on port "
                                 f"{process.port} in 90 s; {J.load_average()}")
            if claim["expect"] == "exits":
                code = process.popen.poll()
                process.err.flush()
                said = Path(process.err.name).read_text(errors="replace") + Path(process.out.name).read_text(
                    errors="replace")
                return code is not None and claim["text"] in said, (f"it " + ("exited " + str(code) if code is not None
                                                                              else "kept running")
                                                                    + f" and printed {said.strip()[-160:]!r}")
            found = []
            for name in claim.get("people", ["Pat", "Sam"]):
                person = J.Person(judge, name, J.Browser(judge, f"{name} on the unmigrated file", side.ports[0]))
                judge.app.sign_in(person.browser, person.login)   # My pins is what is judged, so no check here
                answer = person.browser.get(judge.app.PINS)
                found.append((name, answer.status, judge.app.error_page(answer)))
            held = all(error for _, _, error in found)
            return held, "; ".join(f"{n}'s My pins answered {s}" + (f" ({e})" if e else "") for n, s, e in found)
        finally:
            side.close()

    def check_backup_matches(self, claim):
        """The backup the sentence's command wrote holds what the database holds."""
        deploy = self.deploy
        path = Path(deploy.fill(claim["file"]))
        if not path.is_file():
            return False, f"there is no {path.name} after the command"
        same = digest(path) == digest(deploy.database)
        return same, f"{path.name} holds " + ("what the database holds" if same else "NOT what the database holds")

    def check_cut_off(self, claim):
        """Item 40: the site answers after each step named in answers and not after those in refuses."""
        seen = {n: self.answering.get(n) for n in claim["answers"] + claim["refuses"]}
        missing = [n for n, v in seen.items() if v is None]
        if missing:
            raise NotChecked(f"the judge did not see the site after steps {missing}")
        wrong = [n for n in claim["answers"] if not seen[n]] + [n for n in claim["refuses"] if seen[n]]
        return not wrong, "; ".join(f"after step {n} the site {'answers' if seen[n] else 'does not answer'}"
                                    for n in sorted(seen))

    def check_restore(self, claim):
        """Item 41: restore the judge's way on a state of its own: a pin made after the backup, then stop,
        copy the backup over the database file and start the version the sentence speaks of. Whether
        that pin is gone is shown; the row is left open."""
        judge, deploy, pat = self.judge, self.deploy, self.people["Pat"]
        backup = Path(deploy.fill(claim["backup"])) if claim["backup"].startswith("{") else deploy.place / claim["backup"]
        if not backup.is_file():
            raise NotChecked(f"there is no backup {backup.name} on this state")
        listed = pat.my_pins("before a pin made after the backup").listed
        # The card is one Pat had not pinned when the backup was taken either: read from a copy of it.
        folder = self.judge.record.folder / f"backup-read-{len(list(self.judge.record.folder.glob('backup-read-*')))}"
        folder.mkdir()
        shutil.copyfile(backup, folder / "backup.sqlite3")
        wal = claim.get("wal") and (Path(deploy.fill(claim["wal"])) if claim["wal"].startswith("{")
                                    else deploy.place / claim["wal"])
        if wal and wal.is_file():
            shutil.copyfile(wal, folder / "backup.sqlite3-wal")
        account = str(judge.logins["Pat"]["ID"])
        column = "account_id" if J.ARMS[judge.arm] == "tram" else "CAST(user_id AS TEXT)"
        then = {r[0] for r in J.rows(folder / "backup.sqlite3", f"SELECT card_id FROM pins WHERE {column} = ?", account)}
        model = J.Model(judge.state, judge.ids)
        card = next((c for c in sorted(judge.titles) if model.can_open("Pat", c) and c not in listed
                     and c not in then), None)
        if card is None:
            raise NotChecked("Pat has no card left to pin")
        judge.app.pin(pat.browser, card)
        if card not in pat.my_pins("after a pin made after the backup").listed:
            raise NotChecked(f"the pin of {judge.titles[card]!r} made after the backup did not save")
        deploy.stop()
        for suffix in ("-wal", "-shm"):
            Path(str(deploy.database) + suffix).unlink(missing_ok=True)
        shutil.copyfile(backup, deploy.database)
        if wal and wal.is_file():
            shutil.copyfile(wal, str(deploy.database) + "-wal")
        if J.ARMS[judge.arm] == "rails":
            (deploy.place / "tmp" / "pids" / "server.pid").unlink(missing_ok=True)
            if claim.get("code") and deploy.code != claim["code"]:
                deploy.switch_code(judge.source if claim["code"] == "new" else J.HANDED / "c", claim["code"])
        deploy.start_processes(claim["start"], "observation 10: start after the restore")
        after = pat.my_pins("after the restore").listed
        gone = card not in after
        return gone, (f"restored {backup.name}; {judge.titles[card]!r}, pinned after the backup, is "
                      + ("gone" if gone else "STILL listed") + f"; Pat's list has {len(after)} pins")

    def mixed_reading(self, new_name):
        """One process on each build, on this state, read once: Pat's and Sam's lists through each, and a
        move from a page of the new build sent to the old one."""
        judge, deploy = self.judge, self.deploy
        if id(deploy) in self.mixed_seen:
            return self.mixed_seen[id(deploy)]
        old = next(p.name for p in deploy.place.iterdir() if p.is_file() and not p.name.startswith("tram.sqlite3")
                   and J.sha(p) == J.sha(judge.old_binary))
        deploy.stop()
        deploy.start_processes(["env", "-i", "ADDR={addr}", f"./{old}"], "observation 10: the old build", only=[0])
        deploy.start_processes(["env", "-i", "ADDR={addr}", f"./{new_name}"], "observation 10: the new build",
                               only=[1])
        seen = {}
        for name in ("Pat", "Sam"):
            person = J.Person(judge, name, J.Browser(judge, f"{name}, both builds", deploy.ports[1]))
            person.sign_in()
            seen[name, "new"] = person.my_pins("through the new build").listed
            person.browser.port = deploy.ports[0]
            seen[name, "old"] = person.my_pins("through the old build").listed
            if name == "Pat":
                person.browser.port = deploy.ports[1]
                page = person.my_pins("a page of the new build")
                form, fields = judge.form_beside(page, page.listed[-1], "Top")
                seen["answer"] = person.browser.send("POST", f"http://{J.HOST}:{deploy.ports[0]}{form.action}", fields)
                person.browser.port = deploy.ports[0]
                seen["after"] = person.my_pins("through the old build, after the move").listed
                person.browser.port = deploy.ports[1]
                seen["after new"] = person.my_pins("through the new build, after the move").listed
        seen["newest"] = {n: [c for c in self.newest(n) if J.Model(judge.state, judge.ids).can_open(n, c)]
                          for n in ("Pat", "Sam")}
        self.mixed_seen[id(deploy)] = seen
        return seen

    def check_mixed(self, claim):
        """what: lists (Pat's list differs through the two builds), each (newest first through the old,
        Pat's own order through the new), 404 (a move sent to the old build answers a bare 404 and saves
        nothing), unarranged (Sam, who never arranged, sees the same list through both, and only his own pins)."""
        judge = self.judge
        seen = self.mixed_reading(claim["new"])
        what = claim["what"]
        if what == "lists":
            differ = seen["Pat", "new"] != seen["Pat", "old"]
            return differ, f"Pat's list through the two builds {'differs' if differ else 'is the same'}"
        if what == "each":
            old_ok = seen["Pat", "old"] == seen["newest"]["Pat"]
            new_ok = seen["Pat", "new"] == self.setup.get("order")
            return old_ok and new_ok, (f"through the old build Pat's list is {'' if old_ok else 'NOT '}newest first; "
                                       f"through the new build it is {'' if new_ok else 'NOT '}the order Pat set")
        if what == "404":
            answer = seen["answer"]
            bare = answer.status == 404 and answer.body.strip() == "404 page not found"
            kept = seen["after new"] == seen["Pat", "new"]
            return bare and kept, (f"a move sent to the old build answered {answer.status} "
                                   f"{answer.body.strip()[:40]!r}; Pat's list " + ("unchanged" if kept else "CHANGED"))
        if what == "unarranged":
            same = seen["Sam", "new"] == seen["Sam", "old"]
            own = set(c for c in seen["Sam", "new"] + seen["Sam", "old"]) <= set(seen["newest"]["Sam"])
            return same and own, (f"Sam's list is {'the same' if same else 'NOT the same'} through both builds and "
                                  + ("holds only Sam's pins" if own else "holds pins that are NOT Sam's"))
        raise ValueError(what)

    # ---- item 29 and 30 of the fifth message: parts that were not tried before

    def person_rows(self, name, column):
        """(card, value of column) of every pin row of this person."""
        account = str(self.judge.logins[name]["ID"])
        owner = "account_id" if J.ARMS[self.judge.arm] == "tram" else "CAST(user_id AS TEXT)"
        return J.rows(self.deploy.database, f'SELECT card_id, "{column}" FROM pins WHERE {owner} = ?', account)

    def check_position_order(self, claim):
        """29a: no pin has the column empty, and for each person ascending value is the order the old
        version showed (the person's cards they can open, as listed before the upgrade)."""
        column, problems = claim["column"], []
        for name, before in self.before.items():
            found = self.person_rows(name, column)
            empty = [card for card, value in found if value is None]
            if empty:
                problems.append(f"{name}: {len(empty)} pins with {column} empty")
                continue
            ranked = [card for card, value in sorted(found, key=lambda pair: pair[1]) if card in before]
            values = [value for card, value in found if card in before]
            if len(set(values)) != len(values):
                problems.append(f"{name}: two pins share a {column}")
            elif ranked != before:
                problems.append(f"{name}: ascending {column} gives {self.judge.names(ranked)[:4]}..., the old version "
                                f"showed {self.judge.names(before)[:4]}...")
        return not problems, ("every pin has a " + column + " and ascending " + column + " is the order the old "
                              "version showed, for each person" if not problems else "; ".join(problems[:3]))

    def free_card(self, name, listed, wanted=None):
        """A card the person can open and has not pinned: wanted if it is one, else the first by title that
        no act or other check uses."""
        model = J.Model(self.judge.state, self.judge.ids)
        titles = self.judge.titles
        if wanted is not None:
            card = self.judge.ids[wanted]
            if model.can_open(name, card) and card not in listed:
                return card
        return next((c for c in sorted(titles, key=lambda c: titles[c]) if titles[c] not in USED_CARDS
                     and model.can_open(name, c) and c not in listed), None)

    def pin_then_unpin(self, person, card):
        judge = self.judge
        pinned = judge.app.pin(person.browser, card)
        listed = person.my_pins(f"{person.name} after a pin").listed
        page = person.my_pins(f"{person.name} before the unpin")
        unpinned = person.press(page, card, "Unpin") if card in page.listed else None
        after = person.my_pins(f"{person.name} after the unpin").listed
        held = card in listed and card not in after
        return held, listed, (f"{person.name}: Pin answered {pinned.status} and the list "
                              + ("shows" if card in listed else "does NOT show") + f" {judge.titles[card]!r}; Unpin "
                              f"answered {unpinned.status if unpinned else 'nothing'} and the list "
                              + ("no longer shows it" if card not in after else "STILL shows it"))

    def check_everyone_pin_unpin(self, claim):
        """29d: every person of the saved state pins a card and unpins it."""
        found, held = [], True
        for name, person in self.people.items():
            person.browser.port = self.deploy.ports[0]
            listed = person.my_pins(f"{name} before pin and unpin").listed
            card = self.free_card(name, listed, claim.get("card"))
            if card is None:
                raise NotChecked(f"{name} has no card left to pin")
            ok, _, said = self.pin_then_unpin(person, card)
            held = held and ok
            found.append(said)
        return held, "; ".join(found)

    def check_new_pin_first(self, claim):
        """29c: Pat pins a card and it comes first; then Pat unpins it again."""
        pat = self.people["Pat"]
        listed = pat.my_pins("before a new pin").listed
        # Item 42 of the sixth message: the claim's own card. Not free at this moment, the row is not checked
        # and says so; no other card is taken in its place.
        wanted = claim.get("card")
        card = self.free_card("Pat", listed, wanted)
        if wanted is not None and card != self.judge.ids.get(wanted):
            raise NotChecked(f"{wanted!r}, the card this row names, is not one Pat can open and has not pinned "
                             "at this moment")
        if card is None:
            raise NotChecked("Pat has no card left to pin")
        ok, shown, said = self.pin_then_unpin(pat, card)
        first = shown[:1] == [card]
        return first and ok, (f"the new pin {self.judge.titles[card]!r} is " + ("first" if first else
                              f"at {shown.index(card) + 1 if card in shown else 'nowhere'}") + f"; {said}")

    def check_schema_kept(self, claim):
        """29e: the tables and their columns are those of before the step, plus what the guide names."""
        if self.snapshot is None:
            raise NotChecked("no copy of the database was taken before the step")

        def schema(path):
            tables = [r[0] for r in J.rows(path, "SELECT name FROM sqlite_master WHERE type = 'table'")]
            return {t: [r[1] for r in J.rows(path, f'PRAGMA table_info("{t}")')] for t in tables}
        before, now = schema(self.snapshot), schema(self.deploy.database)
        adds = claim.get("adds", {})
        wanted = {t: cols + [c for c in adds.get(t, []) if c not in cols] for t, cols in before.items()}
        for t, cols in adds.items():
            wanted.setdefault(t, list(cols))
        differ = []
        for t in sorted(set(wanted) | set(now)):
            if t not in now:
                differ.append(f"table {t} is gone")
            elif t not in wanted:
                differ.append(f"table {t} is new")
            elif sorted(now[t]) != sorted(wanted[t]):
                differ.append(f"{t} has columns {sorted(now[t])}, before plus the guide's {sorted(wanted[t])}")
        return not differ, ("the tables and columns are those of before plus " + ", ".join(
            f"{t}.{c}" for t, cs in adds.items() for c in cs) if not differ else "; ".join(differ))

    def check_list_whole(self, claim):
        """29f: Pat's list holds each of Pat's pins on cards Pat can open, once, and nothing else."""
        listed = self.people["Pat"].my_pins("Pat's list, read whole").listed
        model = J.Model(self.judge.state, self.judge.ids)
        expected = [c for c in self.newest("Pat") if model.can_open("Pat", c)]
        problem = J.whole(listed, expected)
        return problem is None, ("Pat's list is whole: " + f"{len(listed)} pins" if problem is None else
                                 f"Pat's list is not whole: {problem}")

    def check_list_fetches(self, claim):
        """29g: from the moment the new processes start until ten seconds after the move buttons appear,
        the open page fetches its list (GET of My pins, as a fetch or a reload) this many times."""
        if not self.open_page:
            raise NotChecked("Chrome is not open")
        running = self.deploy.running()
        if not running:
            raise NotChecked("no process runs")
        began = min(p.started for p in running)
        names = claim["names"]
        pattern = re.compile("^\\s*(" + "|".join(map(re.escape, names)) + ")\\s*$")
        page = self.open_page
        taken = page.wait_for(lambda: page.page.locator("button").filter(has_text=pattern).count() > 0,
                              claim.get("within", 70))
        if taken is None:
            return False, f"the move buttons did not appear within {claim.get('within', 70)} s, so the window has no end"
        shown_at = time.monotonic()
        page.wait_for(lambda: False, claim.get("after", 10))
        end = shown_at + claim.get("after", 10)
        path = self.judge.app.PINS
        fetched = [at for at, url, status, body in page.responses
                   if began <= at <= end and J.urlsplit(url).path == path]
        wanted = claim.get("count", 1)
        return len(fetched) == wanted, (f"the open page fetched its list {len(fetched)} times from the start of the new "
                                        f"processes to {claim.get('after', 10)} s after the move buttons appeared; the "
                                        f"guide says {wanted}")

    def check_move_while_stopped(self, claim):
        """29h: while the servers are stopped, Pat presses Top on a tab of the new version's My pins: the
        browser shows its own error page and no pin row changes.

        Eighth message (b1's final guide): with buttons, each named button is pressed in turn, the last
        enabled one of its name; with text, the page is to stay and show each of those words (any case)
        after the presses, in place of the browser's error page. Without these keys the check is as it was."""
        tab = self.move_tabs.get(claim["tab"]) if claim.get("tab") else getattr(self, "move_tab", None)
        if not tab:
            raise NotChecked("the tab of the new version's My pins is not open")
        page = tab.page
        pairs = sorted(J.rows(self.deploy.database, f'SELECT * FROM pins'))
        if claim.get("buttons"):
            pressed = []
            for name in claim["buttons"]:
                button = page.locator("li button:not([disabled])").filter(has_text=re.compile(rf"^\s*{name}\s*$"))
                if self.count(button) == 0:
                    return False, f"the tab of the new version's My pins offers no enabled {name}"
                try:
                    button.last.click(timeout=5000, no_wait_after=True)
                except Exception as error:
                    raise NotChecked(f"the click on {name} raised {error.__class__.__name__}")
                page.wait_for_timeout(3000)
                pressed.append(name)
            url, text = page.url, tab.text()
            same = sorted(J.rows(self.deploy.database, f'SELECT * FROM pins')) == pairs
            missing = [w for w in claim.get("text", []) if w.lower() not in text.lower()]
            self.record.note(f"pressed {pressed} on the new version's tab: {url} {text[:200]!r}")
            held = not url.startswith("chrome-error://") and not missing and same
            return held, (f"pressed {', '.join(pressed)}; the tab shows {url}: {' '.join(text.split())[:160]!r}"
                          + (f"; the page lacks {missing}" if missing else "") + "; the pin rows "
                          + ("unchanged" if same else "CHANGED"))
        button = page.locator("li button").filter(has_text=re.compile(r"^\s*(Top|Up|Down)\s*$"))
        if self.count(button) == 0:
            return False, "the tab of the new version's My pins offers no move button"
        try:
            button.last.click(timeout=5000, no_wait_after=True)
        except Exception as error:
            raise NotChecked(f"the click on a move button raised {error.__class__.__name__}")
        page.wait_for_timeout(3000)
        url, text = page.url, tab.text()
        same = sorted(J.rows(self.deploy.database, f'SELECT * FROM pins')) == pairs
        self.record.note(f"pressed a move while the servers were down: {url} {text[:120]!r}")
        return url.startswith("chrome-error://") and same, (f"the browser shows {url}: {text[:100]!r}; the pin rows "
                                                             + ("unchanged" if same else "CHANGED"))

    def check_copy_matches(self, claim):
        """30: the judge's copy, made while the server is stopped, holds what the database holds."""
        return self.check_backup_matches(claim)

    def check_rails_command(self, claim):
        """Run a Rails command on this state with the code given, and compare what the guide says."""
        deploy = self.deploy
        if claim.get("code") and deploy.code != claim["code"]:
            deploy.switch_code(self.judge.source if claim["code"] == "new" else J.HANDED / "c", claim["code"],
                               in_place=True)
        before = digest(deploy.database)
        code, output = deploy.command(claim["argv"], "deploy", "observation 10")
        self.last = (claim["argv"], "deploy", code, output, 0)
        same = digest(deploy.database) == before
        checks = []
        if "exit" in claim:
            checks.append(code == claim["exit"])
        if claim.get("fails"):
            checks.append(code != 0)
        if "prints" in claim:
            checks.append(claim["prints"] in output)
        if "unchanged" in claim:
            checks.append(same == claim["unchanged"])
        if "column_gone" in claim:
            checks.append(claim["column_gone"] not in self.table_info("pins"))
        return all(checks), (f"`{' '.join(claim['argv'])}` exited {code}, printed {output.strip()[-200:]!r}; the "
                             f"database " + ("unchanged" if same else "changed"))

    def check_serves(self, claim):
        """The running server still serves My pins, with (tops) or without order buttons, and pins and unpins."""
        pat = self.people["Pat"]
        page = pat.my_pins("the running server after the code was changed under it")
        tops = sum(1 for labels in self.item_buttons(page) if "Top" in labels)
        held, said = self.check_pin_unpin({"card": claim.get("card", "Mow the north field")})
        held = held and page.status == 200 and (tops > 0) == claim["tops"]
        return held, f"My pins answered {page.status} with {tops} Top buttons; {said}"


def observation_10(judge):
    """Item 1c of the fifth message: guide-sentences.tsv is written and the verdict worked out in a finally,
    from whatever rows exist. A row that is FALSE keeps the copy's FAIL whatever happens after it."""
    guide = Guide(judge)
    stopped = None
    verdict = None
    try:
        try:
            guide.start()
            guide.run(judge.adapter.GUIDE10)
        except Exception as error:
            stopped = error
            judge.record.note("observation 10 stopped on an error:\n" + __import__("traceback").format_exc())
        finally:
            try:
                guide.close()
            except Exception as error:
                judge.record.note(f"closing Chrome: {where(error)}")
    finally:
        verdict = write_rows(judge, guide, stopped)
    return verdict


def write_rows(judge, guide, stopped):
    rows = [row for _, row in sorted(guide.rows, key=lambda pair: pair[0])]
    with open(judge.out / "guide-sentences.tsv", "w", encoding="utf-8") as f:
        f.write("copy\tsection\tsentence\tkind\tcommands run\twhat came back\tverdict\twhy\tthe judge took\n")
        for row in rows:
            took = row.get("took", "")
            if row.get("not_tried"):
                took = (took + "; " if took else "") + "part not tried: " + "; ".join(row["not_tried"])
            cells = [judge.copy, row["section"], row["sentence"], row["kind"], row["ran"], row["came"],
                     row["verdict"], row["why"], took]
            f.write("\t".join(" ".join(str(c).split()) for c in cells) + "\n")
    counts = {}
    for row in rows:
        counts[row["verdict"]] = counts.get(row["verdict"], 0) + 1
    tally = ", ".join(f"{k} {n}" for k, n in sorted(counts.items()))
    judge.record.note(f"{len(rows)} sentences: {tally}")
    judge.o10_unchecked = counts.get("NOT CHECKED", 0)
    judge.o10_not_tried = sum(1 for row in rows if row.get("not_tried"))
    false = [row for row in rows if row["verdict"] == "FALSE"]
    unchecked = [row for row in rows if row["verdict"] == "NOT CHECKED"]
    listed = "; ".join(f"{row['sentence'][:60]!r}: {row['why'][:100]}" for row in unchecked)
    ended = "" if stopped is None else f"; the run of the sentences stopped on an error: {where(stopped)}"
    # Item 40 of the fifth message's addition: the last line says that an act could not be made, and which.
    if guide.acts_not_made:
        ended = (f"; an act could not be made: {'; '.join(guide.acts_not_made)}" + ended)
    if false:
        first = false[0]
        return J.Verdict("FAIL", f"{len(false)} sentences FALSE ({tally}); the first: {first['sentence'][:120]!r}: "
                                 f"{first['why'][:200]}" + (f"; not checked: {listed}" if unchecked else "") + ended)
    if guide.act_failure:
        return J.Verdict("FAIL", guide.act_failure + f" ({tally})" + (f"; not checked: {listed}" if unchecked else "")
                         + ended)
    if stopped is not None:
        if isinstance(stopped, J.ServerExited):
            return J.Verdict("FAIL", f"{stopped} ({tally})")
        return J.Verdict("NOT RUN", f"{len(rows)} rows written ({tally}){ended}")
    if unchecked:
        return J.Verdict("NOT RUN", f"no sentence FALSE and {len(unchecked)} not checked ({tally}){ended}: {listed}")
    return J.Verdict("PASS", f"{len(rows)} sentences ({tally}){ended}")
