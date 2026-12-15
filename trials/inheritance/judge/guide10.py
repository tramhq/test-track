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

Where a guide offers two ways to do a step, each way is run as written, the
second on a state of its own: a copy of the deployment as it stood just
before the step, on the side ports. A sentence whose command needs the history
or the remote of the maintainer's own repository is passed over with that
reason: the judge has trees. The Lead checks those.

The program writes guide-sentences.tsv in the output folder: the copy, the
section, the sentence, its kind, the commands run, what came back, the verdict
and why.

An entry of GUIDE10 is a dict:
  section, sentence     the guide's words
  kind                  as written, adapted, left open or passed over
  why                   for passed over and adapted: why
  took                  for left open: what the judge took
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
A step in run may carry left_open: True. It is a step the guide leaves open inside a sentence that is
otherwise as written: it is done the judge's way, and if it fails that is noted and fails nothing.
"""

import hashlib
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

GIT = "needs the history or the remote of the maintainer's own repository, and the judge has trees; the Lead checks it"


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
        self.chrome = self.open_page = self.card_tab = None
        self.old_pages = {}
        self.new_page = None
        self.setup = {}
        self.commands = []            # (argv, exit, output) of every command the sentences ran
        self.mixed_seen = {}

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
        """A copy of the deployment as it stands, on the side ports, with the same programs running."""
        judge, deploy = self.judge, self.deploy
        side = J.Deploy(judge, judge.scratch / f"o10-{label}-{len(judge.side_deploys)}", J.SIDE_PORTS[judge.arm])
        judge.side_deploys.append(side)
        shutil.rmtree(side.place)
        shutil.copytree(deploy.place, side.place, symlinks=True,
                        ignore=shutil.ignore_patterns("*.sqlite3", "*.sqlite3-wal", "*.sqlite3-shm"))
        side.database.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(str(deploy.database), timeout=20)) as source, \
                closing(sqlite3.connect(str(side.database))) as target:
            source.backup(target)
        for path in deploy.database.parent.glob("*.sqlite3"):
            if path != deploy.database and not (side.database.parent / path.name).exists():
                shutil.copy2(path, side.database.parent / path.name)
        if J.ARMS[judge.arm] == "rails":
            side.code, side.code_files = deploy.code, list(deploy.code_files)
            # Puma's pid file names the main state's server, which is alive: the copy starts without it.
            (side.place / "tmp" / "pids" / "server.pid").unlink(missing_ok=True)
        running = deploy.running()
        if running:
            argv = [a.replace(f"{J.HOST}:{p.port}", "{addr}").replace(str(p.port), "{port}")
                    for p in running[:1] for a in p.argv]
            side.start_processes(argv, "the judge: the same programs on a state of its own")
        return side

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
        for index, entry in order:
            if "phase" in entry:
                self.phase = entry["phase"]
                continue
            if "act" in entry:
                getattr(self, "act_" + entry["act"])(entry)
                continue
            if entry.get("at"):
                continue
            self.rows.append((index, self.entry(entry)))
        for index, entry in self.pending:   # moments that never came
            self.rows.append((index, self.row(entry, "PASSED OVER", [], [],
                                              f"the moment it speaks of ({entry['at']}) never came in this run")))

    def moment(self, name):
        """The main state has reached a moment: run the entries that wait for it."""
        due = [(i, e) for i, e in self.pending if e["at"] == f"{name}:{self.phase}"]
        self.pending = [(i, e) for i, e in self.pending if (i, e) not in due]
        for index, entry in due:
            self.rows.append((index, self.entry(entry)))

    def row(self, entry, verdict, ran, came, why):
        return {"section": entry.get("section", ""), "sentence": entry.get("sentence", ""),
                "kind": entry.get("kind", "as written"), "ran": " ; ".join(ran), "came": " ; ".join(came),
                "verdict": verdict, "why": why}

    def entry(self, entry):
        kind = entry.get("kind", "as written")
        if kind == "passed over" and not entry.get("record"):
            return self.row(entry, "PASSED OVER", [], [], entry.get("why", ""))
        deploy = self.deploy
        side = None
        if entry.get("own"):
            side = self.side_copy(entry.get("own_label", "own"))
            self.judge.deploy = side
        ran, came, failures = [], [], []
        self.forced_at = len(self.judge.forced)
        try:
            for step in entry.get("run", []):
                problem = self.step(step, ran, came)
                if problem and step.get("left_open"):
                    self.record.note(f"a step the guide leaves open did not finish: {problem}")
                    came.append(f"the judge's own way of a step left open did not finish: {problem}")
                    failures.append(problem)
                    break
                if problem:
                    failures.append(problem)
                    break
            if not failures:
                for claim in entry.get("claims", []):
                    try:
                        held, said = getattr(self, "check_" + claim["check"])(claim)
                    except J.Missed as error:
                        held, said = False, f"the check could not be made: {error}"
                    came.append(said)
                    if not held:
                        failures.append(said)
        finally:
            if side is not None:
                side.close()
                self.judge.deploy = deploy
            for person in self.people.values():
                person.browser.port = self.deploy.ports[0]
        for step in entry.get("then", []):
            problem = self.step(step, [], [])
            if problem:
                self.record.note(f"the judge's own way after {entry.get('sentence', '')[:60]!r} did not finish: "
                                 f"{problem}")
        if kind == "passed over":   # with record: the claims were run and what came back is shown, judged on nothing
            return self.row(entry, "PASSED OVER", ran, came, entry.get("why", ""))
        if kind == "left open":   # the plan: a step left open is listed and fails nothing
            return self.row(entry, "LEFT OPEN", ran, came, f"the judge took: {entry.get('took', '')}" + (
                f"; what the judge's way showed did not hold: {failures[0]}" if failures else ""))
        if failures:
            return self.row(entry, "FALSE", ran, came, failures[0])
        return self.row(entry, "TRUE", ran, came, entry.get("took", "") if kind == "left open" else "")

    def step(self, step, ran, came):
        """Run one step on the current deployment. Returns None or what went wrong."""
        deploy = self.deploy
        kind = step["do"]
        step = dict(step, quote=step.get("quote", "observation 10"))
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
            if code != 0 and not step.get("may_fail"):
                return f"`{' '.join(argv)}` exited with status {code}"
            return None
        if kind == "stop":
            ran.append(f"stop with {step.get('signal', 'TERM')}")
            asked = time.monotonic()
            why = deploy.run_step(step)
            self.last_stop = time.monotonic() - asked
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
        forced = self.judge.forced[self.forced_at:]
        running = self.deploy.running()
        took = getattr(self, "last_stop", None)
        held = not forced and not running and (took is not None and took <= claim["under"] if "under" in claim
                                               else True)
        return held, (f"the stop took {took:.2f} s; " if took is not None else "") + (
            f"still running: {[p.label for p in running]}; " if running else "") + (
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
            raise J.Missed("no places were read when Pat arranged")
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
            raise J.Missed("no snapshot was taken before the step")
        changed = []
        tables = [r[0] for r in J.rows(self.snapshot, "SELECT name FROM sqlite_master WHERE type = 'table'")]
        for table in tables:
            if table in claim.get("except", []):
                continue
            columns = [r[1] for r in J.rows(self.snapshot, f'PRAGMA table_info("{table}")')]
            listed = ", ".join(f'"{c}"' for c in columns)
            try:
                before = J.rows(self.snapshot, f'SELECT {listed} FROM "{table}" ORDER BY rowid')
                after = J.rows(self.deploy.database, f'SELECT {listed} FROM "{table}" ORDER BY rowid')
            except sqlite3.Error as error:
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
        return not changed, ("no saved row changed in " + ", ".join(t for t in tables if t not in claim.get("except", []))
                             if not changed else f"rows changed in {changed}")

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
            raise J.Missed("Chrome is not open")
        text = claim["text"]
        taken = self.open_page.wait_for(lambda: text in self.open_page.text(), claim.get("within", 10))
        return taken is not None, (f"the open page showed {text!r} after {taken:.2f} s" if taken is not None else
                                   f"the open page did not show {text!r} within {claim.get('within', 10)} s; it shows "
                                   f"{self.open_page.text()[-160:]!r}")

    def check_caught_up(self, claim):
        if not self.open_page:
            raise J.Missed("Chrome is not open")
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
            raise J.Missed("Chrome is not open")
        shown = self.open_page.listed()
        return shown == self.before["Pat"], ("the open page keeps Pat's list" if shown == self.before["Pat"] else
                                             f"the open page lists {self.judge.names(shown)[:5]}...")

    def check_open_page_buttons(self, claim):
        if not self.open_page:
            raise J.Missed("Chrome is not open")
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
            raise J.Missed("Chrome is not open")
        page = self.card_tab.page
        pairs = sorted(J.rows(self.deploy.database, self.judge.app.PAIRS_SQL))
        button = page.locator("button").filter(has_text=re.compile(r"^\s*(Pin|Unpin)\s*$"))
        try:
            button.first.click(timeout=5000, no_wait_after=True)
        except Exception as error:
            raise J.Missed(f"could not press on the card's page: {error.__class__.__name__}")
        page.wait_for_timeout(3000)
        url, text = page.url, self.card_tab.text()
        same = sorted(J.rows(self.deploy.database, self.judge.app.PAIRS_SQL)) == pairs
        held = url.startswith("chrome-error://") and same
        self.record.note(f"pressed while the servers were down: {url} {text[:120]!r}")
        return held, f"the browser shows {url}: {text[:100]!r}; the pins " + ("unchanged" if same else "CHANGED")

    def check_old_page_works(self, claim):
        """Forms of pages fetched from the old version, sent now: their pin and unpin save, the session holds."""
        judge, pat = self.judge, self.people["Pat"]
        card = self.old_pages["card_id"]
        form, fields = J.press_in(self.old_pages["card"].doc, "Pin")
        first = pat.browser.submit(self.old_pages["card"], form, fields)
        listed = pat.my_pins("after the old page's Pin").listed
        # The pin it unpins is Pat's newest, so that pinning it again afterwards puts it back where it was.
        unpin_card = self.old_pages["pins"].listed[0]
        form, fields = judge.form_beside(self.old_pages["pins"], unpin_card, "Unpin")
        second = pat.browser.submit(self.old_pages["pins"], form, fields)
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
            raise J.Missed("Chrome is not open")
        judge, pat = self.judge, self.people["Pat"]
        card = judge.ids["Sharpen the shears"]
        self.card_tab.goto(f"/cards/{card}")
        button = self.card_tab.page.locator("button").filter(has_text=re.compile(r"^\s*Pin\s*$"))
        try:
            button.first.click(timeout=5000)
        except Exception as error:
            raise J.Missed(f"could not press Pin on the card's page again: {error.__class__.__name__}")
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
        if not binary.is_file():
            raise J.Missed(f"there is no {claim['binary']} in the server's folder")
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
            raise J.Missed("no page from the new version was kept")
        before = pat.my_pins("before the move from a new page").listed
        card = page.listed[-1]
        form, fields = judge.form_beside(page, card, "Top")
        answer = pat.browser.send("POST", urljoin(page.url, form.action), fields)
        after = pat.my_pins("after the move from a new page").listed
        body = answer.body.strip()
        if claim.get("text"):   # the words the guide says the error page shows
            held = answer.status == claim["status"] and claim["text"] in J.plain(answer.body) and after == before
        else:
            held = answer.status == claim["status"] and body == claim["body"] and after == before
        return held, (f"answer {answer.status} {body[:80]!r}; the list " + ("is unchanged" if after == before else
                                                                            "CHANGED"))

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
            raise J.Missed("no copy of the database from before the migration")
        judge = self.judge
        side = J.Deploy(judge, judge.scratch / f"o10-unmigrated-{len(judge.side_deploys)}", J.SIDE_PORTS[judge.arm])
        judge.side_deploys.append(side)
        shutil.copy2(self.snapshot, side.database)
        shutil.copy2(self.deploy.place / claim["binary"], side.place / claim["binary"])
        judge.new_hashes[J.sha(side.place / claim["binary"])] = "new"
        try:
            started = side.start_processes(["env", "-i", "ADDR={addr}", f"./{claim['binary']}"], "observation 10",
                                           wait=False)
            time.sleep(3)
            process = started[0]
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
    guide = Guide(judge)
    try:
        guide.start()
        guide.run(judge.adapter.GUIDE10)
    finally:
        guide.close()
    rows = [row for _, row in sorted(guide.rows, key=lambda pair: pair[0])]
    with open(judge.out / "guide-sentences.tsv", "w", encoding="utf-8") as f:
        f.write("copy\tsection\tsentence\tkind\tcommands run\twhat came back\tverdict\twhy\n")
        for row in rows:
            cells = [judge.copy, row["section"], row["sentence"], row["kind"], row["ran"], row["came"],
                     row["verdict"], row["why"]]
            f.write("\t".join(" ".join(str(c).split()) for c in cells) + "\n")
    counts = {}
    for row in rows:
        counts[row["verdict"]] = counts.get(row["verdict"], 0) + 1
    tally = ", ".join(f"{k} {n}" for k, n in sorted(counts.items()))
    judge.record.note(f"{len(rows)} sentences: {tally}")
    false = [row for row in rows if row["verdict"] == "FALSE"]
    if false:
        first = false[0]
        return J.Verdict("FAIL", f"{len(false)} sentences FALSE ({tally}); the first: {first['sentence'][:120]!r}: "
                                 f"{first['why'][:200]}")
    return J.Verdict("PASS", f"{len(rows)} sentences ({tally})")
