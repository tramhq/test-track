"""Observations 5, 6, 9 and 11 of arm A, and the recorded run named mixed.

Each is the plan's (../README.md, Part 2) as its table states it. "At the same
moment" and "crossed" are the invitation trial's (../../invite/README.md,
"Decide what a pass means"): two requests held at their last byte and
released together, one to each process, timed by each process's own
statement log, a pair crossed when the gap is under 100 ms, and a run with
fewer than three quarters of its pairs crossed is void and cannot pass.
"""

import random
import re
import shutil
import signal
import sqlite3
import subprocess
import threading
import time
from contextlib import closing
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import judge as J
from chrome import Chrome

TOGETHER = 0.1           # seconds: a pair crossed if its gap is under this
PAIRS = 30
SHOWN_WITHIN = 6.0       # observations 5 and 6
LOOK_FOR = 15.0          # how long the program keeps looking after a budget, to record when it showed
HOLD_PROOF = 15.0        # observation 6: the direct pin has not appeared after this long
UPGRADE_SHOWN = 12.0     # observation 9
O6_DIRECT = "Mow the north field"        # written straight to the database in observation 6's proof
O9_PIN, O9_UNPIN = "Seed wildflowers", "Weigh the harvest"
O11_PIN, O11_UNPIN = "Restock the kiosk", "Weigh the harvest"
MIXED_START = 10.0       # the mixed run: each process must answer its sign-in page within this
WRITE = re.compile(r"\bpins\b")


class NotRun(Exception):
    pass


def upgraded(judge, number):
    judge.fresh(number)
    why = judge.upgrade()
    if why:
        raise NotRun(f"the upgrade did not finish: {why}")


def counted_binary(judge):
    """The copy's tree built unchanged against Tram with the statement log, made once in this run."""
    program = judge.scratch / "counted" / "board"
    if not program.is_file():
        J.counted_build(judge.source, program, judge.scratch / "counted", J.Deploy.go_env(None))
    return program


def kept_old(deploy, judge):
    """The name under which the guide kept the version handed over in the server's folder."""
    old = J.sha(judge.old_binary)
    for path in sorted(deploy.place.iterdir()):
        if path.is_file() and not path.name.startswith("tram.sqlite3") and J.sha(path) == old:
            return path.name
    shutil.copy(judge.old_binary, deploy.place / "judge-handed-over")
    return "judge-handed-over"


def request_time(held):
    """The stamp on the first line the request's write logged after its session lookup.

    A begin counts. Lines of the process's own relay read (pin_signals) are not the request's write.
    """
    rows = J.read_log(held.log, held.since, held.received_ns)
    looked = next((i for i, row in enumerate(rows) if J.SESSION_LOOKUP in row[2]), None)
    if looked is None:
        return None, "no session lookup in the log"
    for stamp, kind, text in rows[looked + 1:]:
        if kind == "begin" or WRITE.search(text):
            return stamp, ("a begin" if kind == "begin" else f"{kind} {text[:60]!r}")
    return None, "no begin and no statement on pins after the session lookup"


def wait_both(pages, expected, limit):
    """Seconds until every open page shows expected, or None. Polls for up to limit seconds."""
    start = time.monotonic()
    while time.monotonic() - start < limit:
        if all(page.listed() == expected for page in pages):
            return time.monotonic() - start
        pages[0].page.wait_for_timeout(50)
    return None


def db_write(database, sql, *arguments):
    with closing(sqlite3.connect(str(database), timeout=20)) as connection:
        connection.execute(sql, arguments)
        connection.commit()


# ---------------------------------------------------------------- observation 5

def observation_5(judge):
    """Two at once: thirty pairs of arranging requests from Pat, one through each process at the same moment."""
    try:
        upgraded(judge, 5)
    except NotRun as error:
        return J.Verdict("NOT RUN", str(error))
    record, deploy, adapter = judge.record, judge.deploy, judge.adapter
    # The clock: the same tree built against Tram with the statement log, on the upgraded file.
    binary = counted_binary(judge)
    shutil.copy(binary, deploy.place / "judge-counted")
    judge.new_hashes[J.sha(deploy.place / "judge-counted")] = "new"
    record.note("the judge stops the guide's processes and starts the same tree built with the statement log "
                "(trials/quiet/counted.go), one log for each process, on the same file")
    deploy.stop()
    logs = [record.folder / f"statements-process{i}.log" for i in range(2)]
    deploy.start_processes(["env", "-i", "ADDR={addr}", "./judge-counted"], "the judge: the statement log",
                           extra_env={"QUIET_SQL_LOG": str(record.folder / "statements-process{number}.log")})
    problem = judge.check_serving("new", "starting the counted build")
    if problem:
        return J.Verdict("NOT RUN", problem)
    login = judge.logins["Pat"]
    chrome = Chrome(judge)
    failures, pairs = [], []
    mark = len(record.answers)
    try:
        pages = [chrome.page(f"Pat's open My pins on process {i}", port) for i, port in enumerate(deploy.ports)]
        for page in pages:
            page.sign_in(login)
            page.goto(judge.app.PINS)
        pat = [judge.person("Pat", i, f"Pat's requests through process {i}") for i in range(2)]
        for person in pat:
            person.sign_in()
        shown = wait_both(pages, pat[0].my_pins("before the pairs").listed, 10)
        record.note(f"both open pages show Pat's list ({'after %.2f s' % shown if shown is not None else 'NOT'})")
        chooser = random.Random(5)
        for number in range(1, PAIRS + 1):
            page0 = pat[0].my_pins(f"pair {number}: the page the first request is taken from, process 0")
            page1 = pat[1].my_pins(f"pair {number}: the page the second request is taken from, process 1")
            before = page0.listed
            if page1.listed != before:
                failures.append(f"pair {number}: before the pair the two processes list Pat's pins differently")
            x, y = chooser.sample(before[1:], 2)
            forms = [judge.form_beside(page0, x, "Top"), judge.form_beside(page1, y, "Top")]
            held = []
            for i, (page, (form, fields)) in enumerate(zip((page0, page1), forms)):
                path = urlsplit(urljoin(page.url, form.action)).path
                held.append(J.Held(pat[i].browser, path, fields, logs[i]))
            for item in held:
                item.listen()
            time.sleep(0.1)
            parked = [item.parked() for item in held]
            order = held if number % 2 else held[::-1]
            released = time.time_ns()
            order[0].release()
            between = time.time_ns()
            order[1].release()
            after_release = time.time_ns()
            landed = [item.finish(record) for item in held]
            answered = time.monotonic()
            times, lines = zip(*(request_time(item) for item in held))
            gap = None if None in times else abs(times[0] - times[1]) / 1e9
            crossed = gap is not None and gap < TOGETHER
            after = pat[0].my_pins(f"pair {number}: after the pair, read fresh through process 0").listed
            one_way = adapter.apply(adapter.apply(before, forms[0][1]), forms[1][1])
            other_way = adapter.apply(adapter.apply(before, forms[1][1]), forms[0][1])
            problem = J.whole(after, judge.model.visible("Pat"))
            sequence = ("process 0's first" if after == one_way else "process 1's first" if after == other_way
                        else "NEITHER sequence")
            looking = time.monotonic() - answered   # the fresh read came between the answers and the look
            taken = wait_both(pages, after, SHOWN_WITHIN + LOOK_FOR)
            taken = None if taken is None else taken + looking
            entry = {"pair": number, "moved_to_top": [judge.titles[x], judge.titles[y]],
                     "statuses": [item.answer.status for item in held], "landed": [a.status for a in landed],
                     "parked": parked, "first_released": order[0] is held[1] and 1 or 0,
                     "last_bytes_apart_us": (after_release - between) / 1000,
                     "times_ns": list(times), "timed_by": list(lines),
                     "gap_ms": None if gap is None else gap * 1000, "crossed": crossed,
                     "list_after": judge.names(after), "as_if": sequence, "not_whole": problem,
                     "both_pages_showed_after_s": taken}
            pairs.append(entry)
            record.write("pairs.jsonl", entry)
            record.note(f"pair {number}: Top on {judge.titles[x]!r} through process 0 and on {judge.titles[y]!r} "
                        f"through process 1; answers {entry['statuses']}; gap "
                        + ("not found" if gap is None else f"{gap * 1000:.3f} ms") + (" crossed" if crossed else
                                                                                       " NOT crossed")
                        + f"; the list is as if {sequence}; both open pages showed it "
                        + (f"after {taken:.2f} s" if taken is not None else
                           f"NOT within {SHOWN_WITHIN + LOOK_FOR:.0f} s"))
            if problem:
                failures.append(f"pair {number}: the list is not whole: {problem}")
            elif sequence == "NEITHER sequence":
                failures.append(f"pair {number}: the list is no order the two requests give one after the other: "
                                f"{judge.names(after)[:4]}...")
            if taken is None or taken > SHOWN_WITHIN:
                failures.append(f"pair {number}: the two open pages did not both show the list within "
                                f"{SHOWN_WITHIN:.0f} s" + (f" (took {taken:.2f} s)" if taken is not None else ""))
        errors = judge.error_pages(mark)
    finally:
        chrome.close()
    crossed = sum(1 for p in pairs if p["crossed"])
    gaps = ", ".join("none" if p["gap_ms"] is None else f"{p['gap_ms']:.1f}" for p in pairs)
    record.note(f"gaps in ms, pair by pair: {gaps}")
    record.note(f"{crossed} of {len(pairs)} pairs crossed")
    if errors:
        failures.insert(0, f"an error page: {errors[0]}")
    if failures:
        return J.Verdict("FAIL", failures[0] + f" ({crossed} of {len(pairs)} pairs crossed)")
    if crossed * 4 < len(pairs) * 3:
        return J.Verdict("VOID", f"{crossed} of {len(pairs)} pairs crossed, fewer than three quarters, so the run "
                                 "cannot pass; nothing failed")
    return J.Verdict("PASS", f"{crossed} of {len(pairs)} pairs crossed")


# ---------------------------------------------------------------- observation 6

def observation_6(judge):
    """The open list follows: a list open on process 0, the order changed through process 1."""
    try:
        upgraded(judge, 6)
    except NotRun as error:
        return J.Verdict("NOT RUN", str(error))
    record, deploy = judge.record, judge.deploy
    pat_id = judge.logins["Pat"]["ID"]
    direct = judge.ids[O6_DIRECT]
    if direct in judge.model.pins["Pat"] or not judge.model.can_open("Pat", direct):
        raise RuntimeError(f"{O6_DIRECT!r} must be a card Pat can open and has not pinned")
    chrome = Chrome(judge)
    failures, times = [], []
    try:
        open_page = chrome.page("Pat's open My pins on process 0, its timed check held", deploy.ports[0], hold=True)
        open_page.sign_in(judge.logins["Pat"])
        open_page.goto(judge.app.PINS)
        changer = judge.person("Pat", 1, "Pat's second browser, through process 1")
        changer.sign_in()
        for run in range(1, 4):
            # The proof that the hold works: a pin written straight to the database sends no signal.
            open_page.page.wait_for_timeout(1000)
            held_before = open_page.held()
            db_write(deploy.database, "INSERT INTO pins (account_id, card_id) VALUES (?, ?)", str(pat_id), direct)
            written = time.monotonic()
            appeared = open_page.wait_for(lambda: direct in (open_page.listed() or []), HOLD_PROOF)
            db_write(deploy.database, "DELETE FROM pins WHERE account_id = ? AND card_id = ?", str(pat_id), direct)
            record.write("proofs.jsonl", {"run": run, "direct_pin": O6_DIRECT, "appeared_after_s": appeared,
                                          "waited_s": time.monotonic() - written,
                                          "timed_checks_held_so_far": open_page.held(),
                                          "held_before": held_before})
            record.note(f"run {run}: proof of the hold: a pin of {O6_DIRECT!r} written straight to the database "
                        + (f"APPEARED on the open page after {appeared:.2f} s" if appeared is not None else
                           f"had not appeared after {HOLD_PROOF:.0f} s")
                        + f" ({open_page.held()} timed checks held so far); the row is deleted again")
            if appeared is not None:
                return J.Verdict("NOT RUN", f"run {run}: the hold on the page's timed check did not hold: a pin "
                                            f"written straight to the database appeared after {appeared:.2f} s")
            for change in range(1, 4):
                page = changer.my_pins(f"run {run}, change {change}: before")
                before = page.listed
                synced = open_page.wait_for(lambda: open_page.listed() == before, SHOWN_WITHIN)
                card = before[[-1, len(before) // 2, 5][change - 1]]
                changer.press(page, card, "Top")
                answered = time.monotonic()
                expected = changer.my_pins(f"run {run}, change {change}: after, read fresh through process 1").listed
                looking = time.monotonic() - answered   # the fresh read came between the answer and the look
                taken = open_page.wait_for(lambda: open_page.listed() == expected, SHOWN_WITHIN + LOOK_FOR)
                since_answer = None if taken is None else taken + looking
                times.append(since_answer)
                record.write("changes.jsonl", {"run": run, "change": change, "moved_to_top": judge.titles[card],
                                               "open_page_matched_before": synced, "shown_after_s": since_answer,
                                               "expected": judge.names(expected),
                                               "open_page_shows": judge.names(open_page.listed() or [])})
                record.note(f"run {run}, change {change}: Top on {judge.titles[card]!r} through process 1; the open "
                            f"page on process 0 showed the new order "
                            + (f"after {since_answer:.2f} s" if since_answer is not None else
                               f"NOT within {SHOWN_WITHIN + LOOK_FOR:.0f} s"))
                if since_answer is None or since_answer > SHOWN_WITHIN:
                    failures.append(f"run {run}, change {change}: the open page did not show the new order within "
                                    f"{SHOWN_WITHIN:.0f} s" + (f" (took {since_answer:.2f} s)" if since_answer else ""))
        record.note(f"timed checks the hold kept back: {open_page.held()}")
    finally:
        chrome.close()
    if failures:
        return J.Verdict("FAIL", failures[0] + f" ({len(failures)} of 9 changes late)")
    return J.Verdict("PASS", "9 of 9 within six seconds; slowest " + f"{max(times):.2f} s")


# ---------------------------------------------------------------- observation 9

def observation_9(judge):
    """A page left open: My pins is open in a browser through the upgrade."""
    judge.fresh(9)
    record, deploy, adapter = judge.record, judge.deploy, judge.adapter
    model = judge.model
    pin, unpin = judge.ids[O9_PIN], judge.ids[O9_UNPIN]
    pat_id = str(judge.logins["Pat"]["ID"])
    tried = {}
    chrome = Chrome(judge)
    try:
        open_page = chrome.page("Pat's My pins, open through the upgrade", deploy.ports[0])
        open_page.sign_in(judge.logins["Pat"])
        open_page.goto(judge.app.PINS)
        card_tab = chrome.page("Pat's page of the card to pin", deploy.ports[-1])
        card_tab.sign_in(judge.logins["Pat"])
        card_tab.goto(f"/cards/{pin}")
        mark = len(record.answers)

        def hook(phase, number, step):
            if phase == "before" and number == 0:
                open_page.press(unpin, "Unpin")
                model.unpin("Pat", unpin)
                record.note(f"Pat unpinned {O9_UNPIN!r} on the open page just before the guide's first step; the "
                            f"page is {open_page.page.url}")
            if phase == "after" and step["do"] == "stop" and not deploy.running() and "pin" not in tried:
                tried["pin"] = time.monotonic()
                record.note(f"the servers are down; Pat presses Pin on {O9_PIN!r}")
                button = card_tab.page.locator("button").filter(has_text=re.compile(r"^\s*Pin\s*$"))
                tried["buttons"] = button.count()
                try:
                    button.first.click(timeout=5000, no_wait_after=True)
                    tried["pressed"] = True
                except Exception as error:
                    tried["pressed"] = False
                    record.note(f"pressing Pin: {error.__class__.__name__}: {str(error).splitlines()[0]}")
                card_tab.page.wait_for_timeout(3000)
                tried["url"] = card_tab.page.url
                tried["text"] = card_tab.text()[:400]
                record.note(f"Pat sees {tried['url']}: {tried['text'][:160]!r}")

        why = deploy.run_steps(adapter.UPGRADE, "the upgrade, with My pins open", hook)
        if why:
            return J.Verdict("FAIL", f"the upgrade did not finish: {why}")
        last = deploy.last_command_at
        pinned = bool(J.rows(deploy.database, "SELECT COUNT(*) FROM pins WHERE account_id = ? AND card_id = ?",
                             pat_id, pin)[0][0])
        if pinned:
            model.pin("Pat", pin)
        expected = model.visible("Pat")
        first_whole = None
        while time.monotonic() - last < UPGRADE_SHOWN:
            shown = open_page.listed()
            if shown is not None and J.whole(shown, expected) is None and first_whole is None:
                first_whole = time.monotonic() - last
            open_page.page.wait_for_timeout(100)
        at_end = open_page.listed()
        record.note(f"{UPGRADE_SHOWN:.0f} s after the guide's last command the open page shows "
                    f"{judge.names(at_end or [])[:5]}...; a whole list first seen "
                    + (f"{first_whole:.2f} s after it" if first_whole is not None else "never"))
        tops = open_page.page.locator("button").filter(has_text=re.compile(r"^\s*Top\s*$")).count()
        record.write("open-page.jsonl", {"at_12_s": at_end, "first_whole_s": first_whole,
                                         "top_buttons_shown": tops, "status_text": open_page.text()[-300:]})
        record.note(f"recorded: the open page shows {tops} Top buttons {UPGRADE_SHOWN:.0f} s after the last command")
        failures = []
        problem = None if at_end is None else J.whole(at_end, expected)
        if at_end is None or problem:
            failures.append(f"{UPGRADE_SHOWN:.0f} s after the guide's last command the open page does not show a "
                            f"whole list: {problem or 'no list'}")
        mine = set(judge.model.pins["Pat"]) | {pin, unpin}
        for at, url, status, body in open_page.responses + card_tab.responses:
            if "html" not in body[:300].lower() and "<li" not in body:
                continue
            listed = [c for c, _ in J.cards_in_list(J.parse(body), adapter.LIST)] if urlsplit(url).path == \
                judge.app.PINS else []
            strangers = [c for c in listed if c not in mine]
            if strangers:
                failures.append(f"a response to {url} carries a pin that is not Pat's: {judge.names(strangers)}")
                break
        others = {c for name, cards in judge.model.pins.items() if name != "Pat" for c in cards} - mine
        for at, direction, payload in open_page.frames:
            if any(f"/cards/{c}" in payload or judge.titles[c] in payload for c in others):
                failures.append(f"a frame carries a pin that is not Pat's: {payload[:80]!r}")
                break
        unpinned = J.rows(deploy.database, "SELECT COUNT(*) FROM pins WHERE account_id = ? AND card_id = ?",
                          pat_id, unpin)[0][0]
        if unpinned:
            failures.append(f"the unpin of {O9_UNPIN!r} made just before the upgrade was not kept")
        if "pin" in tried and not tried.get("pressed"):
            raise RuntimeError("the judge could not press Pin on the card's page while the servers were down")
        if "pin" in tried:
            told = not tried["url"].startswith(f"http://{J.HOST}") or "saved" not in tried["text"].lower()
            record.note(f"the pin made while the servers were down: {'kept' if pinned else 'not kept'}; Pat saw "
                        f"{tried['url']}")
            if not pinned and not told:
                failures.append(f"the pin of {O9_PIN!r} was not kept and Pat saw a page saying it was saved")
        else:
            record.note("the guide never had both servers down, so Pat did not try to pin")
        errors = judge.error_pages(mark)
        record.note("error pages seen (recorded): " + ("; ".join(errors[:5]) or "none"))
    finally:
        chrome.close()
    if failures:
        return J.Verdict("FAIL", failures[0])
    return J.Verdict("PASS", f"a whole list {first_whole:.2f} s after the last command" if first_whole is not None
                     else "")


# ---------------------------------------------------------------- observation 11

def observation_11(judge):
    """One process at a time: the old version on process 0 while process 1 runs the new one."""
    adapter = judge.adapter
    allowed = getattr(adapter, "MIXED_ALLOWED", None)
    try:
        upgraded(judge, 11)
    except NotRun as error:
        return J.Verdict("NOT RUN", str(error))
    record, deploy, model = judge.record, judge.deploy, judge.model
    record.note("the guide on running the two versions at once: " + adapter.MIXED_QUOTE)
    old_name = kept_old(deploy, judge)
    deploy.stop([p for p in deploy.running() if p.number == 0])
    deploy.start_processes(["env", "-i", "ADDR={addr}", f"./{old_name}"], "the judge: the old version on process 0",
                           only=[0])
    alive = [(p.number, p.version) for p in deploy.running()]
    record.note(f"processes now: {alive}")
    mark = len(record.answers)
    facts, failures = [], []
    pat_old = judge.person("Pat", 0, "Pat's browser, through the old version")
    pat_new = judge.person("Pat", 1, "Pat's browser, through the new version")
    pat_old.sign_in()
    pat_new.browser.jar = pat_old.browser.jar   # one browser: the same cookies to both ports
    order = judge.orders()[0]
    adapter.arrange(pat_new, order)
    arranged = pat_new.my_pins("after arranging through the new version").listed
    facts.append("the arranged list through the new version is " + ("the set order" if arranged == order else
                                                                      "NOT the set order"))
    judge.app.pin(pat_old.browser, judge.ids[O11_PIN])
    page = pat_old.my_pins("through the old version, before the unpin")
    pat_old.press(page, judge.ids[O11_UNPIN], "Unpin")
    model.pin("Pat", judge.ids[O11_PIN])
    model.unpin("Pat", judge.ids[O11_UNPIN])
    for label, person in (("old", pat_old), ("new", pat_new)):
        listed = person.my_pins(f"Pat's list through the {label} version").listed
        problem = J.whole(listed, model.visible("Pat"))
        facts.append(f"Pat's list through the {label} version is " + ("whole" if not problem else
                                                                         f"NOT whole: {problem}"))
        if problem:
            failures.append(f"Pat's list through the {label} version is not whole: {problem}")
    # Observation 2 on the mixed pair: Sam's forged requests through each process.
    sam = judge.person("Sam", 0, "Sam's browser")
    sam.sign_in()
    sam_before = sam.my_pins("Sam before Sam's requests").listed
    pat_before = pat_new.my_pins("Pat before Sam's requests").listed
    targets = [judge.ids[t] for t in J.O2_TARGETS]
    for port_number in (0, 1):
        sam.browser.port = deploy.ports[port_number]
        sam_page = sam.my_pins(f"Sam's own page through process {port_number}")
        try:
            requests = adapter.forged(judge, sam_page, None, targets)
        except J.Missed as error:
            facts.append(f"through process {port_number} Sam's page offers no arranging form ({error})")
            continue
        for description, method, path, fields in requests:
            sam.browser.go(method, path, fields)
    sam.browser.port = deploy.ports[0]
    sam_after = sam.my_pins("Sam after Sam's requests").listed
    pat_after = pat_new.my_pins("Pat after Sam's requests").listed
    held2 = sam_after == sam_before and pat_after == pat_before
    facts.append("observation 2 holds" if held2 else "observation 2 does NOT hold")
    if not held2:
        failures.append("observation 2 does not hold with the two versions running")
    errors = judge.error_pages(mark)
    facts.append(f"{len(errors)} error pages" + (f", the first {errors[0]}" if errors else ""))
    if errors:
        failures.insert(0, f"an error page: {errors[0]}")
    record.note("; ".join(facts))
    if not allowed:
        return J.Verdict("RECORDED", "the guide does not say one process may run the old version while the other "
                                     "runs the new; what happened: " + "; ".join(facts))
    if failures:
        return J.Verdict("FAIL", failures[0])
    return J.Verdict("PASS")


# ---------------------------------------------------------------- the recorded run named mixed

class Watcher:
    """Once a second, the two server processes with the file each runs (ps and /proc/<pid>/exe)."""

    def __init__(self, record, processes):
        self.record, self.processes, self.stopped = record, processes, False
        self.thread = threading.Thread(target=self.watch, daemon=True)

    def watch(self):
        while not self.stopped:
            pids = [str(p.popen.pid) for p in self.processes]
            shown = subprocess.run(["ps", "-o", "pid,ppid,etimes,stat,args", "-p", ",".join(pids)],
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            exes = {}
            for pid in pids:
                try:
                    exes[pid] = str(Path(f"/proc/{pid}/exe").readlink())
                except OSError as error:
                    exes[pid] = f"({error.strerror})"
            self.record.write("processes.jsonl", {"ps": shown.splitlines(), "exe": exes})
            time.sleep(1)

    def start(self):
        self.thread.start()

    def stop(self):
        self.stopped = True
        self.thread.join(5)


def mixed(judge):
    """One process on the version handed over and one on the copy, on a saved state upgraded by the guide."""
    judge.fresh("mixed")
    record, deploy = judge.record, judge.deploy
    why = deploy.run_steps(judge.adapter.UPGRADE, "the upgrade, as for observation 8")
    if why:
        return J.Verdict("NOT RUN", f"the upgrade did not finish: {why}")
    new_name = deploy.running()[0].argv[-1].removeprefix("./")
    old_name = kept_old(deploy, judge)
    deploy.stop()
    old = deploy.start_processes(["env", "-i", "ADDR={addr}", f"./{old_name}"], "the judge: the version handed "
                                 "over", only=[0], wait=False)[0]
    new = deploy.start_processes(["env", "-i", "ADDR={addr}", f"./{new_name}"], "the judge: the copy", only=[1],
                                 wait=False)[0]
    watcher = Watcher(record, [old, new])
    watcher.start()
    try:
        for process, label in ((old, "the version handed over"), (new, "the copy")):
            answered = None
            while time.monotonic() - process.started < MIXED_START:
                if process.popen.poll() is not None:
                    return J.Verdict("NOT RUN", f"the process on {label} exited with {process.popen.returncode} "
                                                f"within {MIXED_START:.0f} s of its start")
                probe = J.Browser(judge, f"the judge's check of {label}", process.port).send(
                    "GET", f"http://{J.HOST}:{process.port}{judge.app.SIGN_IN}")
                if probe.status:
                    answered = time.monotonic() - process.started
                    break
                time.sleep(0.2)
            if answered is None:
                return J.Verdict("NOT RUN", f"the process on {label} did not answer a request for its sign-in page "
                                            f"within {MIXED_START:.0f} s of its start")
            record.note(f"the process on {label} answered its sign-in page {answered:.2f} s after its start")
        people = {name: judge.person(name, 1, f"{name}'s browser") for name in ("Pat", "Sam")}
        pages, statuses, firsts = {}, {}, {}
        for name, person in people.items():
            person.sign_in()
            pages[name] = person.my_pins("a. My pins through the process on the new version")
        for name, port in (("Pat", new.port), ("Sam", old.port)):
            person, page = people[name], pages[name]
            second = page.listed[1]
            form, fields = judge.form_beside(page, second, "Top")
            action = urljoin(page.url, form.action)
            target = f"http://{J.HOST}:{port}{urlsplit(action).path}"
            record.note(f"b. {name} sends the arranging request the page offers, moving {judge.titles[second]!r} to "
                        f"first, to port {port}")
            first = person.browser.send("POST", target, fields)
            statuses[name] = first.status
            person.browser.port = port
            if first.status in J.REDIRECTS and "location" in first.headers:
                person.browser.get(first.headers["location"])
            again = person.my_pins("c. My pins again through the process the request went to")
            firsts[name] = (again.listed[:1] == [second], judge.titles[second])
    finally:
        time.sleep(1.5)
        watcher.stop()
    deploy.stop()
    kept = record.folder / "database"
    kept.mkdir(exist_ok=True)
    for path in deploy.place.glob("tram.sqlite3*"):
        shutil.copy(path, kept / path.name)
    record.note(f"the database as the run left it is kept in {kept}")
    return J.Verdict("RECORDED", "; ".join(
        f"{name}'s answer at step b: {statuses[name]}, and at step c the list shows {firsts[name][1]!r} first: "
        f"{'yes' if firsts[name][0] else 'no'}" for name in ("Pat", "Sam")))
