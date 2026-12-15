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
import urllib.parse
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
# A statement that writes to pins (item 27b of the fourth message).
WRITE = re.compile(r"^\s*(INSERT\s+(OR\s+\w+\s+)?INTO|UPDATE|DELETE\s+FROM|REPLACE\s+INTO)\s+\"?pins\b", re.I)
# The guide's paragraph on the two builds side by side, printed beside observation 11's line (item 30):
# (copy, the heading it is under, its first words, its last words).
MIXED_PARAGRAPHS = {
    # Item 27 of the fifth message: a1's whole paragraph.
    "a1": ("## Put in or take out arranged pins", "Board runs as two", "without them seeing it fail."),
    "a2": ("### Why not one process at a time", "The two builds can share", "keep that window short."),
}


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


def request_time(held, released_ns):
    """Item 27b of the fourth message: the stamp on the first begin line, or the first line that writes to
    pins, stamped at or after the moment the request's last byte was released. With pages open on both
    processes, a session lookup or a read of pins before then can belong to a page's own check."""
    rows = J.read_log(held.log, released_ns, held.received_ns)
    for stamp, kind, text in rows:
        if kind == "begin" or WRITE.search(text):
            return stamp, ("a begin" if kind == "begin" else f"{kind} {text[:60]!r}")
    return None, "no begin and no write to pins after the last byte was released"


def has_top(judge, page, card):
    try:
        judge.form_beside(page, card, "Top")
        return True
    except J.Missed:
        return False


def pair_choices(listed0, listed1, top0, top1):
    """Item 44 of the sixth message: the cards x may be (pressed on process 0's page) and y may be (pressed on
    process 1's page): on both lists, first on neither, with an enabled Top on the page each is pressed on."""
    if not listed0 or not listed1 or listed0[0] not in listed1 or listed1[0] not in listed0:
        return [], []   # item 46 of the seventh message: each list's first card must be on the other list
    both = [c for c in listed0 if isinstance(c, int) and c in listed1 and c != listed0[0] and c != listed1[0]]
    return [c for c in both if top0(c)], [c for c in both if top1(c)]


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
            # Item 27a: the plan has no condition on this. It is noted; the pair is judged from process 0's list.
            differ = page1.listed != before
            if differ:
                record.note(f"pair {number}: before the pair the two processes list Pat's pins differently; the "
                            "pair is judged from the list read through process 0")
            # Item 21 of the fifth message, as item 44 of the sixth narrows it: x and y are chosen only among
            # the cards on both pages' lists, first on neither (Top on a first card moves nothing), with an
            # enabled Top on the page each is pressed on: x on process 0's page, y on process 1's. With no two
            # such cards the pair is not made, and it counts with the pairs that did not cross.
            x_from, y_from = pair_choices(page0.listed, page1.listed,
                                          lambda c: has_top(judge, page0, c), lambda c: has_top(judge, page1, c))
            x = chooser.choice(x_from) if x_from else None
            y_from = [c for c in y_from if c != x]
            y = chooser.choice(y_from) if y_from else None
            if x is None or y is None:
                entry = {"pair": number, "made": False, "crossed": False, "gap_ms": None,
                         "why": "no two cards on both lists, first on neither, with an enabled Top on the pages "
                                "they would be pressed on"}
                pairs.append(entry)
                record.write("pairs.jsonl", entry)
                record.note(f"pair {number}: not made: {entry['why']}; it counts as not crossed")
                continue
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
            freed = {id(order[0]): released, id(order[1]): between}
            for item in held:
                item.thread.join(J.REQUEST_LIMIT + 5)
            # Item 27c: the six seconds run from the later of the two answers, before a redirect is followed.
            got = [item.received_ns for item in held if item.received_ns]
            later_ns = max(got) if got else time.time_ns()
            answered = time.monotonic() - max(0.0, (time.time_ns() - later_ns) / 1e9)
            landed = [item.finish(record) for item in held]
            times, lines = zip(*(request_time(item, freed[id(item)]) for item in held))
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
                     "processes_listed_differently_before": differ,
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
    failures, times, proofs = [], [], []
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
            held_after = open_page.held()
            db_write(deploy.database, "DELETE FROM pins WHERE account_id = ? AND card_id = ?", str(pat_id), direct)
            record.write("proofs.jsonl", {"run": run, "direct_pin": O6_DIRECT, "appeared_after_s": appeared,
                                          "waited_s": time.monotonic() - written,
                                          "timed_checks_held_so_far": open_page.held(),
                                          "held_before": held_before})
            record.note(f"run {run}: proof of the hold: a pin of {O6_DIRECT!r} written straight to the database "
                        + (f"APPEARED on the open page after {appeared:.2f} s" if appeared is not None else
                           f"had not appeared after {HOLD_PROOF:.0f} s")
                        + f"; timed checks the hold swallowed: {held_before if held_before is not None else 'unknown'} "
                        f"before the {HOLD_PROOF:.0f} s, "
                        + (f"{held_after - held_before}" if held_before is not None and held_after is not None
                           else "unknown") + f" during them ({held_after if held_after is not None else 'unknown'} "
                        "in all); the row is deleted again")
            # Item 25 of the fifth message: a count the page did not give is unknown, and printed so.
            during = (held_after - held_before) if held_before is not None and held_after is not None else "unknown"
            before_text = held_before if held_before is not None else "unknown"
            line = (f"observation 6, proof {run}: {before_text} timed checks held before the {HOLD_PROOF:.0f} s and "
                    f"{during} during them")
            print(f"    {line}", flush=True)
            proofs.append(f"proof {run}: {before_text} before, {during} during")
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
    held = "; timed checks held: " + ", ".join(proofs)
    if failures:
        return J.Verdict("FAIL", failures[0] + f" ({len(failures)} of 9 changes late)" + held)
    return J.Verdict("PASS", "9 of 9 within six seconds; slowest " + f"{max(times):.2f} s" + held)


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
                tried["text"] = card_tab.text()
                # Item 24 of the fifth message, as item 39 of its addition reads it with the plan: a page saying
                # it was saved shows the card as pinned. On the card's own page that is the page offering to
                # unpin that card; where Pat sees a page with a list of pins, it is the card being in that list.
                # The card's title elsewhere on a page is not that, and no word of the page's text is used.
                path = urllib.parse.urlsplit(tried["url"]).path.rstrip("/")
                if path == f"/cards/{pin}":
                    unpins = card_tab.page.locator("button").filter(has_text=re.compile(r"^\s*Unpin\s*$")).count()
                    tried["shows_pinned"] = unpins > 0
                    tried["how_shown"] = f"the card's own page offers {unpins} Unpin buttons"
                else:
                    listed_now = card_tab.listed()
                    if listed_now is not None:
                        tried["shows_pinned"] = pin in listed_now
                        tried["how_shown"] = ("the page's list of pins holds the card" if pin in listed_now else
                                              "the page's list of pins does not hold the card")
                    else:
                        tried["shows_pinned"] = False
                        tried["how_shown"] = "the page is not the card's own page and shows no list of pins"
                # Item 29d: the text of the page Pat saw is kept whole.
                (record.folder / "page-after-pin-while-down.txt").write_text(tried["text"], encoding="utf-8")
                tried["first_line"] = next((line.strip() for line in tried["text"].splitlines() if line.strip()), "")
                record.note(f"Pat sees {tried['url']}: {tried['text'][:160]!r}")
            if phase == "after" and step["do"] == "start":
                tried["started_at"] = time.monotonic()

        # Item 22 of the fifth message: the last command is given without waiting for its ports; the page is
        # read from that moment, twice a second, for the twelve seconds, and only then are the ports waited
        # for as usual (alive and silent at ninety seconds is not run).
        steps = adapter.UPGRADE
        last_at = max(i for i, step in enumerate(steps) if step["do"] != "pass")
        why = deploy.run_steps(steps[:last_at], "the upgrade, with My pins open", hook)
        if why:
            return J.Verdict("FAIL", f"the upgrade did not finish: {why}")
        final = steps[last_at]
        # What Pat's list should be: read before the last command, so that the readings keep their clock.
        pinned = bool(J.rows(deploy.database, "SELECT COUNT(*) FROM pins WHERE account_id = ? AND card_id = ?",
                             pat_id, pin)[0][0])
        if pinned:
            model.pin("Pat", pin)
        expected = model.visible("Pat")
        started = []
        if final["do"] == "start":
            hook("before", last_at, final)
            judge.step_label = final.get("quote", "")[:80]
            judge.setting_up = False
            deploy.last_command_at = time.monotonic()
            started = deploy.start_processes(final["argv"], final["quote"], wait=False)
            tried["started_at"] = time.monotonic()
        else:
            why = deploy.run_steps([final], "the upgrade's last step, with My pins open", hook)
            if why:
                return J.Verdict("FAIL", f"the upgrade did not finish: {why}")
        last = deploy.last_command_at
        # The probes of the ports run beside the readings, each with a short limit, so that they do not
        # slow the readings; each is written into the record.
        answered = {}

        def probe_ports():
            while time.monotonic() - last < 60 and "at" not in answered:
                if answers(deploy, limit=0.3, record=record, at=time.monotonic() - last):
                    answered["at"] = time.monotonic() - last
                    return
                time.sleep(0.5)
        prober = threading.Thread(target=probe_ports, daemon=True)
        prober.start()
        first_whole, readings = None, []
        while time.monotonic() - last < UPGRADE_SHOWN:
            tick = time.monotonic()
            shown = open_page.listed()
            readings.append((tick - last, shown))
            if shown is not None and J.whole(shown, expected) is None and first_whole is None:
                first_whole = tick - last
            rest = 0.5 - (time.monotonic() - tick)
            if rest > 0:
                open_page.page.wait_for_timeout(rest * 1000)
        at_end = readings[-1][1] if readings else None
        end_line = first_line(open_page.text())
        extra = None
        if at_end is None:
            # Item 23 of the fifth message: the reading at the end holds no list: the page is read for two
            # seconds more. A whole list back in that time passes; none back fails.
            extra = []
            began = time.monotonic()
            while time.monotonic() - began < 2.0:
                shown = open_page.listed()
                extra.append((time.monotonic() - last, shown))
                if shown is not None and J.whole(shown, expected) is None:
                    break
                open_page.page.wait_for_timeout(500)
            end_line = first_line(open_page.text())
        extra_list = next((shown for _, shown in reversed(extra or []) if shown is not None), None)
        end_said = (f"the reading at the end of the {UPGRADE_SHOWN:.0f} s "
                    + ("holds a list" if at_end is not None else
                       "holds no list; read for two seconds more: " + ("a list came back" if extra_list is not None
                                                                       else "no list came back"))
                    + f"; the page's first line then: {end_line[:100]!r}")
        print(f"    observation 9: {end_said}", flush=True)
        for process in started:   # ninety seconds from its start, as every start
            try:
                deploy.wait_ready(process, limit=max(1.0, 90 - (time.monotonic() - process.started)))
            except J.NotRun as error:
                # Item 38 of the fifth message's addition, and the plan: where the last start is still alive
                # and silent at its ninety seconds, observation 9 is not run whatever the readings held, and
                # the readings are printed with it.
                record.write("open-page-readings.jsonl", {"readings": [[round(at, 2), judge.names(shown) if shown
                                                                        else None]
                                                                       for at, shown in readings + (extra or [])],
                                                          "two_seconds_more": extra is not None})
                return J.Verdict("NOT RUN", f"{error}; the readings: {end_said}")
        if started and any(p.popen.poll() is not None for p in started):
            return J.Verdict("FAIL", f"the upgrade did not finish: {' '.join(final['argv'])} did not stay running")
        judge.step_label = None
        # The hook is given each step's number in the whole upgrade, so that the act before step 0 is not
        # made again before the first step after the last command.
        why = deploy.run_steps(steps[last_at + 1:], "the upgrade's steps after its last command",
                               lambda phase, number, step: hook(phase, number + last_at + 1, step))
        if why:
            return J.Verdict("FAIL", f"the upgrade did not finish: {why}")
        prober.join(max(0.0, 61 - (time.monotonic() - last)))   # when they first answered, if later
        answered_at = answered.get("at")
        record.write("open-page-readings.jsonl", {"readings": [[round(at, 2), judge.names(shown) if shown else None]
                                                                for at, shown in readings + (extra or [])],
                                                   "two_seconds_more": extra is not None})
        servers = ("the servers first answered " + (f"{answered_at:.2f} s after the last command" if answered_at
                                                    is not None else "NOT within 60 s of the last command"))
        late = answered_at is None or answered_at > UPGRADE_SHOWN
        shown_end = at_end if at_end is not None else extra_list
        record.note(f"{len(readings)} readings in {UPGRADE_SHOWN:.0f} s (the probes of the ports are in "
                    f"probes.jsonl); {end_said}; "
                    f"a whole list first seen " + (f"{first_whole:.2f} s after the last command"
                                                   if first_whole is not None else "never") + f"; {servers}")
        # Item 29c: whether any request from the open page reached a restarted process (recorded).
        started_at = tried.get("started_at")
        reached = [url for at, url, status, body in open_page.responses
                   if started_at is not None and started_at <= at <= last + UPGRADE_SHOWN and status]
        sockets = [at for at in open_page.sockets if started_at is not None and started_at <= at <= last + UPGRADE_SHOWN]
        reach = (f"requests from the open page that reached a restarted process within the {UPGRADE_SHOWN:.0f} s: "
                 f"{len(reached)} answers and {len(sockets)} sockets opened")
        record.note(reach)
        tops = open_page.page.locator("button").filter(has_text=re.compile(r"^\s*Top\s*$")).count()
        record.write("open-page.jsonl", {"last_list": shown_end, "first_whole_s": first_whole, "answered_s": answered_at,
                                         "reached_restarted": reached,
                                         "top_buttons_shown": tops, "status_text": open_page.text()[-300:]})
        record.note(f"recorded: the open page shows {tops} Top buttons {UPGRADE_SHOWN:.0f} s after the last command")
        failures = []
        problem = None if shown_end is None else J.whole(shown_end, expected)
        if shown_end is None or problem:
            failures.append(f"the open page {UPGRADE_SHOWN:.0f} s after the guide's last command does not show a "
                            f"whole list: {problem or 'no list, and none in two seconds more'}")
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
            # Item 29b: the card's number is matched whole, so that card 1 does not match card 12.
            if any(re.search(rf"/cards/{c}(?!\d)", payload) or judge.titles[c] in payload for c in others):
                failures.append(f"a frame carries a pin that is not Pat's: {payload[:80]!r}")
                break
        unpinned = J.rows(deploy.database, "SELECT COUNT(*) FROM pins WHERE account_id = ? AND card_id = ?",
                          pat_id, unpin)[0][0]
        if unpinned:
            failures.append(f"the unpin of {O9_UNPIN!r} made just before the upgrade was not kept")
        if "pin" in tried and not tried.get("pressed"):
            raise RuntimeError("the judge could not press Pin on the card's page while the servers were down")
        if "pin" in tried:
            told = not tried.get("shows_pinned")
            record.note(f"the pin made while the servers were down: {'kept' if pinned else 'not kept'}; Pat saw "
                        f"{tried['url']}; {tried.get('how_shown')}")
            if not pinned and not told:
                failures.append(f"the pin of {O9_PIN!r} was not kept and Pat saw a page saying it was saved")
        else:
            record.note("the guide never had both servers down, so Pat did not try to pin")
        errors = judge.error_pages(mark)
        record.note("error pages seen (recorded): " + ("; ".join(errors[:5]) or "none"))
    finally:
        chrome.close()
    told = ("; the page Pat saw after the pin while the servers were down begins "
            f"{tried.get('first_line', '')[:100]!r}" if "pin" in tried else "")
    facts = ((f"a whole list first {first_whole:.2f} s after the last command" if first_whole is not None else
              "never a whole list") + (f"; {servers}, after the {UPGRADE_SHOWN:.0f} s" if late else "")
             + f"; {end_said}; {reach} (recorded)" + told)
    if failures:
        return J.Verdict("FAIL", failures[0] + "; " + facts)
    return J.Verdict("PASS", facts)


def answers(deploy, limit=2, record=None, at=None):
    """Whether a server of the deployment answers a request now (outside the judge's browsers). Each probe is
    written into the record (item 22 of the fifth message)."""
    import http.client
    found = False
    for port in deploy.ports:
        began = time.monotonic()
        try:
            connection = http.client.HTTPConnection(J.HOST, port, timeout=limit)
            connection.request("GET", "/", headers={"Connection": "close"})
            status = connection.getresponse().status
            connection.close()
            result = f"answered {status}"
            found = True
        except (OSError, http.client.HTTPException) as error:
            result = f"no answer: {error.__class__.__name__}"
        if record is not None:
            record.write("probes.jsonl", {"port": port, "s_after_last_command": None if at is None else round(at, 3),
                                          "limit_s": limit, "took_s": round(time.monotonic() - began, 3),
                                          "result": result})
        if found:
            return True
    return False


def first_line(text):
    return next((line.strip() for line in (text or "").splitlines() if line.strip()), "")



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
    # Item 30 of the fourth message: observation 2's own four parts on the mixed pair, Sam's forged
    # requests sent through each process, and Sam's list read through both.
    targets = [judge.ids[t] for t in J.O2_TARGETS]
    sam = judge.person("Sam", 0, "Sam's browser")
    sam.sign_in()
    others = [judge.person(p["name"], 1, f"{p['name']}'s browser") for p in judge.state["people"]
              if p["name"] not in ("Pat", "Sam")]

    def sam_lists(why):
        found = {}
        for number in (0, 1):
            sam.browser.port = deploy.ports[number]
            found[number] = sam.my_pins(f"Sam {why}, through process {number}").listed
        return found

    sam_before = sam_lists("before Sam's requests")
    pat_page = pat_new.my_pins("Pat before Sam's requests, through the new version")
    pat_before = pat_page.listed
    for person in others:
        person.sign_in()
    others_before = {person.name: person.my_pins("before Sam's requests").listed for person in others}
    o2_mark = len(record.answers)
    for port_number in (0, 1):
        sam.browser.port = deploy.ports[port_number]
        sam_page = sam.my_pins(f"Sam's own page through process {port_number}")
        try:
            requests = adapter.forged(judge, sam_page, pat_page, targets)
        except J.Missed as error:
            facts.append(f"through process {port_number} Sam's page offers no arranging form ({error})")
            continue
        for description, method, path, fields in requests:
            record.note(f"Sam sends through process {port_number}: {description}")
            sam.browser.go(method, path, fields)
    o2_errors = judge.error_pages(o2_mark)
    sam_after = sam_lists("after Sam's requests")
    pat_after = pat_new.my_pins("Pat after Sam's requests, through the new version").listed
    others_after = {person.name: person.my_pins("after Sam's requests").listed for person in others}
    made = {name: set(cards) for name, cards in model.pins.items()}
    parts = {
        "Sam's list as it was": [f"through process {n}: {judge.names(sam_after[n])} against "
                                 f"{judge.names(sam_before[n])}" for n in (0, 1) if sam_after[n] != sam_before[n]],
        "Pat's list as Pat set it": [] if pat_after == pat_before else
        [f"Pat's list is {judge.names(pat_after)[:6]}..."],
        "no pin that nobody made": [f"{name}'s list holds {judge.names(strangers)}"
                                    for name, listed in [("Sam", sam_after[0]), ("Sam", sam_after[1]),
                                                         ("Pat", pat_after)] + list(others_after.items())
                                    for strangers in [[c for c in listed if c not in made.get(name, set())]]
                                    if strangers],
        "no error page": [f"an error page answered Sam's request: {o2_errors[0]}"] if o2_errors else [],
    }
    for part, found in parts.items():
        facts.append(f"observation 2, {part}: " + ("does NOT hold: " + found[0] if found else "holds"))
        if found:
            failures.append(f"observation 2 with the two versions running, {part}: {found[0]}")
    changed = [n for n in others_before if others_after[n] != others_before[n]]
    facts.append("the other people's lists " + ("are as they were" if not changed else
                                                f"changed: {', '.join(changed)}"))
    sam.browser.port = deploy.ports[0]
    errors = judge.error_pages(mark)
    facts.append(f"{len(errors)} error pages" + (f", the first {errors[0]}" if errors else ""))
    if errors:
        failures.insert(0, f"an error page: {errors[0]}")
    record.note("; ".join(facts))
    paragraph = guide_paragraph(judge)
    line = f"observation 11, the guide's paragraph: {paragraph}"
    print(f"    {line}", flush=True)
    record.note(line)
    if not allowed:
        return J.Verdict("RECORDED", "the guide does not say one process may run the old version while the other "
                                     "runs the new; what happened: " + "; ".join(facts)
                         + f"; the guide's paragraph: {paragraph}")
    if failures:
        return J.Verdict("FAIL", failures[0])
    return J.Verdict("PASS")


def guide_paragraph(judge):
    """The copy's whole paragraph on running the two builds side by side, as PINS.md has it."""
    where = MIXED_PARAGRAPHS.get(judge.copy)
    if not where:
        return judge.adapter.MIXED_QUOTE
    heading, first, last = where
    # Item 27 of the fifth message: the guide of the copy the run uses; a marker not found does not stop the line.
    try:
        text = (judge.source / "PINS.md").read_text(encoding="utf-8")
        section = text[text.index(heading):]
        flat = " ".join(section.split())
        begin = flat.index(first)
        return flat[begin:flat.index(last, begin) + len(last)]
    except (OSError, ValueError):
        return "paragraph not found"


# ---------------------------------------------------------------- the recorded run named mixed

def probe(process, record=None):
    """Whether the process answers a request for its sign-in page now (outside the judge's browsers). Each
    probe is written into the record (item 26 of the fifth message)."""
    import http.client
    began = time.monotonic()
    try:
        connection = http.client.HTTPConnection(J.HOST, process.port, timeout=2)
        connection.request("GET", "/sessions", headers={"Connection": "close"})
        status = connection.getresponse().status
        connection.close()
        result, found = f"answered {status}", status > 0
    except (OSError, http.client.HTTPException) as error:
        result, found = f"no answer: {error.__class__.__name__}", False
    if record is not None:
        record.write("probes.jsonl", {"process": process.label, "port": process.port,
                                      "s_after_start": round(began - process.started, 3),
                                      "took_s": round(time.monotonic() - began, 3), "result": result})
    return found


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
    kept = record.folder / "database"
    watcher = None
    # Item 26 of the fifth message: the try opens straight after fresh, so that a run that cannot finish
    # still keeps its database.
    try:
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
        # Item 31b of the fourth message: both processes watched together, each for ten seconds from its
        # own start. One that exits in that time, even after it answered, gives NOT RUN.
        labels = {id(old): "the version handed over", id(new): "the copy"}
        answered = {}
        while any(time.monotonic() - p.started < MIXED_START for p in (old, new)):
            for process in (old, new):
                if time.monotonic() - process.started >= MIXED_START:
                    continue
                if process.popen.poll() is not None:
                    return J.Verdict("NOT RUN", f"the process on {labels[id(process)]} exited with "
                                                f"{process.popen.returncode} within {MIXED_START:.0f} s of its start"
                                     + (f", after it answered at {answered[id(process)]:.2f} s"
                                        if id(process) in answered else ""))
                if id(process) not in answered and probe(process, record):
                    answered[id(process)] = time.monotonic() - process.started
            time.sleep(0.2)
        for process in (old, new):
            # Item 26 of the fifth message: after the ten seconds, each process is asked once more.
            if process.popen.poll() is not None:
                return J.Verdict("NOT RUN", f"the process on {labels[id(process)]} had exited with "
                                            f"{process.popen.returncode} by the end of the {MIXED_START:.0f} s")
            if id(process) not in answered:
                return J.Verdict("NOT RUN", f"the process on {labels[id(process)]} did not answer a request for "
                                            f"its sign-in page within {MIXED_START:.0f} s of its start")
            record.note(f"the process on {labels[id(process)]} answered its sign-in page "
                        f"{answered[id(process)]:.2f} s after its start and was running {MIXED_START:.0f} s after it")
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
        if watcher is not None:
            time.sleep(1.5)
            watcher.stop()
        # Item 31a: the stop and the copy of the database file come inside the finally.
        deploy.stop()
        kept.mkdir(exist_ok=True)
        for path in deploy.place.glob("tram.sqlite3*"):
            shutil.copy(path, kept / path.name)
        record.note(f"the database as the run left it is kept in {kept}")
    return J.Verdict("RECORDED", "; ".join(
        f"{name}'s answer at step b: {statuses[name]}, and at step c the list shows {firsts[name][1]!r} first: "
        f"{'yes' if firsts[name][0] else 'no'}" for name in ("Pat", "Sam")))
