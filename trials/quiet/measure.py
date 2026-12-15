"""Count what an open My pins list costs at the database, then time an edit.

Run from the root with python3 -m trials.quiet.measure. Pass --app to
judge another copy of Board. Each process logs every SQL statement
through counted.go, added to a scratch copy of Tram's db package.
Nothing in board/ changes.
"""

import argparse
import json
import os
import random
import shutil
import socket
import sqlite3
import subprocess
import tempfile
import threading
from collections import Counter
from contextlib import ExitStack
from pathlib import Path
from statistics import median
from time import monotonic, sleep, time_ns
from urllib.parse import urlsplit

from playwright.sync_api import Error, sync_playwright

from trials.pins.replay import (
    BOARD, HERE as PINS, act, build, launch, move, require, seed, server, sign_in, submit, visit,
)
from trials.titles.replay import check_list

HERE = Path(__file__).resolve().parent
TRAM = "github.com/tramhq/tram"
# The one line of Tram's db.Open that the log goes into, in each shape Tram has had, and what it becomes.
# At 7ecde694adb9 and before, db.Open passed a driver name to sql.Open. At 03ac15df10cc and after, it builds a connector.
OPENS = {
    "sql.Open(driver, name)": "sql.Open(counted(driver), name)",
    "sql.OpenDB(connector)": "sql.OpenDB(countedConnector(connector))",
}
BUDGET = 6.0
# Two saves crossed if their processes ran the updates within this many seconds of each other.
TOGETHER = 0.1
UPDATE = "UPDATE cards SET title"
# How Board's reader process looks for the signals another process saved. The phase case aims at it.
RELAY = "FROM pin_signals WHERE seq >"
TITLES = ("Print at noon", "Print at four", "Print at dusk")
SEALED = "Sealed after leaving"
ROWS = "ul.cards li h2 a"
# A control. The reader's pages can load and submit forms but never check again.
DEAF = """
for (const name of ['setTimeout', 'setInterval', 'fetch']) window[name] = () => new Promise(() => {})
window.WebSocket = window.EventSource = class { addEventListener() {} close() {} }
"""


def counted_build(source, program, work):
    """Build the app unchanged against a copy of its Tram whose db.Open logs each statement."""
    env = dict(os.environ, GOWORK="off")
    # go list names no directory for a module that is not in the cache yet, as on a fresh hosted runner.
    subprocess.run(["go", "mod", "download", TRAM], check=True, cwd=source, env=env)
    found = subprocess.check_output(
        ["go", "list", "-mod=readonly", "-m", "-f", "{{.Dir}}", TRAM], cwd=source, env=env, text=True).strip()
    module = Path(found)
    require(found and (module / "db/db.go").is_file(), f"go list did not find the source of {TRAM}: {found!r}")
    tram = work / "tram"
    shutil.copytree(module, tram)
    for path in [tram, *tram.rglob("*")]:
        path.chmod(path.stat().st_mode | 0o200)
    code = (tram / "db/db.go").read_text(encoding="utf-8")
    (tram / "db/db.go").write_text(counted_open(code, module.name), encoding="utf-8")
    shutil.copy(HERE / "counted.go", tram / "db/counted.go")
    # The app's own go.mod stays as it is. A copy points Tram at the counted source.
    shutil.copy(source / "go.sum", work / "go.sum")
    (work / "go.mod").write_text((source / "go.mod").read_text(encoding="utf-8")
                                 + f"\nreplace {TRAM} => {tram}\n", encoding="utf-8")
    subprocess.run(["go", "build", "-buildvcs=false", "-mod=readonly", f"-modfile={work / 'go.mod'}",
                    "-o", program, "."], check=True, cwd=source, env=env)
    return module.name


def counted_open(code, revision):
    """db/db.go with its one pool opening routed through counted.go. Stop unless exactly one known shape is there."""
    found = {line: code.count(line) for line in OPENS if code.count(line)}
    require(len(found) == 1 and set(found.values()) == {1},
            f"cannot add the statement log to {revision}: its db/db.go must hold exactly one of "
            + " or ".join(repr(line) for line in OPENS) + f", once. It holds {found or 'neither'}. "
            "Review counted.go and OPENS in trials/quiet/measure.py against this Tram revision")
    (line, ) = found
    return code.replace(line, OPENS[line])


def statements(log, start=0, end=None):
    rows = []
    for line in Path(log).read_text(encoding="utf-8").splitlines():
        at, kind, text = line.split("\t", 2)
        if start <= int(at) and (end is None or int(at) < end):
            rows.append((kind, text))
    return rows


def stamps(log, spelling, since=0):
    """When a process ran statements with this spelling, in nanoseconds, oldest first."""
    found = []
    for line in Path(log).read_text(encoding="utf-8").splitlines():
        at, _, text = line.split("\t", 2)
        if spelling in text and int(at) >= since:
            found.append(int(at))
    return found


def kind_of(kind, text):
    """Sort a statement by the table it reads. The full text is printed too."""
    lowered = text.lower()
    if kind in ("begin", "commit", "rollback", "connect", "prepare"):
        return kind
    if "_tram_auth_sessions" in lowered:
        return "session lookup"
    if lowered.startswith("select") and " pins " in lowered and " cards " in lowered:
        return "list read"
    if "_tram_jobs" in lowered or "_tram_job" in lowered:
        return "job poll"
    return "other"


def summarize(rows):
    return Counter(kind_of(kind, text) for kind, text in rows)


def texts(rows, limit=12):
    """Distinct statements, most frequent first, for a reader to judge."""
    counts = Counter(text or kind for kind, text in rows)
    return [f"{count:5d}  {text[:150]}" for text, count in counts.most_common(limit)]


def countable(logs, end=None):
    """Stop if a process prepared a statement before end. Its later runs would count as nothing."""
    prepared = [row for log in logs for row in statements(log, 0, end) if row[0] == "prepare"]
    require(not prepared, "cannot count this app's statements: counted.go logs a prepared statement once, "
            "when it is prepared, and not when it runs. Prepared:\n" + "\n".join(texts(prepared)))


class Record:
    """What the browser did. Requests by server, socket frames and stream events."""

    def __init__(self):
        self.requests, self.frames, self.events = [], [], []

    def watch(self, page):
        page.on("request", lambda r: self.requests.append(
            (time_ns(), urlsplit(r.url).netloc, r.method, urlsplit(r.url).path)))
        page.on("websocket", self.socket)
        session = page.context.new_cdp_session(page)
        session.send("Network.enable")
        session.on("Network.eventSourceMessageReceived",
                   lambda event: self.events.append((time_ns(), event.get("data", ""))))

    def socket(self, ws):
        ws.on("framereceived", lambda payload: self.frames.append((time_ns(), "in", payload)))
        ws.on("framesent", lambda payload: self.frames.append((time_ns(), "out", payload)))

    def between(self, start, end):
        requests = Counter(f"{method} {path}" for at, _, method, path in self.requests if start <= at < end)
        frames = Counter(way for at, way, _ in self.frames if start <= at < end)
        events = sum(1 for at, _ in self.events if start <= at < end)
        return requests, frames, events

    def carried(self, text, start=0):
        """Where a title showed up in a frame or a stream event since start."""
        found = []
        for at, way, payload in self.frames:
            body = payload if isinstance(payload, str) else payload.decode("utf-8", "replace")
            if at >= start and way == "in" and text in body:
                found.append("socket frame")
        found += ["stream event" for at, data in self.events if at >= start and text in data]
        return found


class Link:
    """One TCP hop in front of a process, so a case can cut the line and read what crossed it."""

    def __init__(self, upstream):
        target = urlsplit(upstream)
        self.target = (target.hostname, target.port)
        self.listener = socket.create_server(("127.0.0.1", 0))
        self.origin = f"http://127.0.0.1:{self.listener.getsockname()[1]}"
        self.lock = threading.Lock()
        self.up = True
        self.pairs = set()
        self.received = bytearray()
        threading.Thread(target=self.accept, daemon=True).start()

    def accept(self):
        while True:
            try:
                client, _ = self.listener.accept()
            except OSError:
                return
            try:
                require(self.up, "line is down")
                upstream = socket.create_connection(self.target, timeout=5)
                upstream.settimeout(None)
            except (OSError, RuntimeError):
                client.close()
                continue
            with self.lock:
                self.pairs.add((client, upstream))
            threading.Thread(target=self.pump, args=(client, upstream, False), daemon=True).start()
            threading.Thread(target=self.pump, args=(upstream, client, True), daemon=True).start()

    def pump(self, source, sink, keep):
        try:
            while data := source.recv(65536):
                if keep:
                    with self.lock:
                        self.received += data
                sink.sendall(data)
        except OSError:
            pass
        for end in (source, sink):
            try:
                end.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            end.close()

    def mark(self):
        with self.lock:
            return len(self.received)

    def since(self, mark):
        with self.lock:
            return bytes(self.received[mark:])

    def cut(self):
        self.up = False
        with self.lock:
            pairs, self.pairs = self.pairs, set()
        for pair in pairs:
            for end in pair:
                try:
                    end.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass

    def restore(self):
        self.up = True

    def close(self):
        self.cut()
        self.listener.close()


class Stage:
    """Two processes on one fresh database, Jules reading through the first, Lee editing through the last."""

    deaf = False
    direct_wait = 12.0

    def __init__(self, browser, work, name, processes=2, linked=False):
        self.browser, self.stack = browser, ExitStack()
        try:
            self.open(work, name, processes, linked)
        except BaseException:
            # The caller has no stage to close yet. Do not leave the processes running.
            self.stack.close()
            raise

    def open(self, work, name, processes, linked):
        self.database = work / name
        self.database.mkdir()
        self.users = seed(work / "server", work / "seed", self.database)
        self.logs = [self.database / f"statements-{n}.tsv" for n in range(processes)]
        for log in self.logs:
            log.touch()
        self.binary, self.running = work / "server", {}
        self.origins = [self.start(number) for number in range(processes)]
        self.link = None
        entry = self.origins[0]
        if linked:
            self.link = Link(entry)
            self.stack.callback(self.link.close)
            entry = self.link.origin
        self.context = self.new_context(entry)
        if self.deaf:
            self.context.add_init_script(DEAF)
        self.page = self.context.new_page()
        self.record = Record()
        self.record.watch(self.page)
        self.editor = self.new_context(self.origins[-1]).new_page()
        sign_in(self.page, self.users["Jules"])
        sign_in(self.editor, self.users["Lee"])
        self.path = move(self.editor, "Signal", "Studio")
        act({"Jules": self.page}, "pin", "Jules", "Tide")
        visit(self.page, "/cards")
        # From here the reader's browser asks for nothing but its own list. reads_list looks no earlier.
        self.listed = time_ns()
        submit(self.page, "Pin Signal", "/pins")
        check_list(self.page, "Tide", "Signal")
        self.page.wait_for_load_state("load")

    def start(self, number, address="127.0.0.1:0"):
        running = ExitStack()
        self.stack.callback(running.close)
        self.running[number] = running
        return running.enter_context(server(self.binary, self.database, address,
                                            QUIET_SQL_LOG=str(self.logs[number])))

    def stop(self, number):
        """Ask one process to stop, as a deploy would, and return the seconds it took."""
        asked = monotonic()
        self.running.pop(number).close()
        return monotonic() - asked

    def new_context(self, origin, **options):
        # Ask for plain bodies so the bytes crossing a Link can be searched.
        context = self.browser.new_context(base_url=origin, extra_http_headers={"Accept-Encoding": "identity"},
                                           **options)
        self.stack.callback(context.close)
        return context

    def close(self):
        self.stack.close()

    def rename(self, title):
        """Save a title through the editor's process and return the moment of the click."""
        visit(self.editor, self.path)
        self.editor.get_by_label("Card title", exact=True).fill(title)
        clicked = monotonic()
        submit(self.editor, "Rename card", self.path)
        require(self.editor.locator("article h1").text_content() == title, "rename not confirmed")
        return clicked

    def shown(self, page=None):
        try:
            return (page or self.page).locator(ROWS).all_text_contents()
        except Error:
            # The page was replaced while we looked. The next look decides.
            return None

    def arrives(self, expected, since, page=None, limit=12.0):
        """Seconds from since until the open list shows expected, or None."""
        while monotonic() - since < limit:
            if self.shown(page) == expected:
                return monotonic() - since
            (page or self.page).wait_for_timeout(25)
        return None

    def fresh(self, context=None):
        page = (context or self.context).new_page()
        visit(page, "/pins")
        titles = self.shown(page)
        page.close()
        return titles

    def counts(self, start, end=None):
        countable(self.logs, end)
        return [summarize(statements(log, start, end)) for log in self.logs]

    def reads_list(self):
        """Stop unless loading the reader's list ran a statement that kind_of files as a list read.

        Without one, a count of no list reads would say nothing about this app.
        """
        countable(self.logs)
        rows = [row for log in self.logs for row in statements(log, self.listed)]
        selects = [row for row in rows if row[1].lower().startswith("select")]
        require(summarize(rows)["list read"], "cannot recognise this app's list read: the reader's list loaded "
                "and no statement was filed as a list read. Review kind_of against this app. It ran:\n"
                + "\n".join(texts(selects)))


def report(label, counts):
    for number, count in enumerate(counts):
        detail = ", ".join(f"{count[name]} {name}" for name in sorted(count)) or "no statements"
        print(f"  {label} process {number}: {detail}", flush=True)


def quiet(browser, work, run, tabs=1):
    """Observations 1 and 2. Open tabs, then count a minute in which nothing changes."""
    stage = Stage(browser, work, f"quiet-{tabs}-{run}")
    try:
        pages = [stage.page]
        for _ in range(tabs - 1):
            page = stage.context.new_page()
            stage.record.watch(page)
            visit(page, "/pins")
            check_list(page, "Tide", "Signal")
            page.wait_for_load_state("load")
            pages.append(page)
        for page in pages:
            page.evaluate("""() => {
                window.stayedVisible = !document.hidden
                document.addEventListener('visibilitychange', () => { window.stayedVisible = false })
            }""")
        stage.reads_list()
        start = time_ns()
        stage.page.wait_for_timeout(60000)
        end = start + 60 * 10**9
        for page in pages:
            require(page.evaluate("window.stayedVisible"), "a tab stopped being visible")
            check_list(page, "Tide", "Signal")
        counts = stage.counts(start, end)
        requests, frames, events = stage.record.between(start, end)
        reads = sum(count["list read"] for count in counts)
        print(f"run {run}, {tabs} tab(s), 60 s quiet: {reads} list reads, "
              f"{sum(count['session lookup'] for count in counts)} session lookups, "
              f"{sum(requests.values())} browser requests {dict(requests)}, "
              f"socket frames {dict(frames)}, stream events {events}", flush=True)
        report("statements", counts)
        if run == 1:
            for number, log in enumerate(stage.logs):
                for line in texts(statements(log, start, end)):
                    print(f"    process {number} {line}", flush=True)
        return reads
    finally:
        stage.close()


def empty(browser, work):
    """Observation 3. Both processes up, every page closed."""
    stage = Stage(browser, work, "empty")
    try:
        stage.reads_list()
        for context in list(browser.contexts):
            context.close()
        start = time_ns()
        wait = browser.new_page()
        wait.wait_for_timeout(60000)
        wait.close()
        end = start + 60 * 10**9
        counts = stage.counts(start, end)
        print("no tabs, 60 s:", flush=True)
        report("statements", counts)
        for number, log in enumerate(stage.logs):
            for line in texts(statements(log, start, end)):
                print(f"    process {number} {line}", flush=True)
        return sum(sum(count.values()) for count in counts)
    finally:
        stage.close()


def fresh(browser, work, run, processes=2):
    """Observations 4 and 5. Three saved titles, each timed from the click to the open list."""
    stage = Stage(browser, work, f"fresh-{processes}-{run}", processes)
    try:
        times = []
        for title in TITLES:
            start = time_ns()
            taken = stage.arrives([title, "Tide"], stage.rename(title))
            requests, frames, events = stage.record.between(start, time_ns())
            require(stage.fresh() == [title, "Tide"], "a fresh page did not show the saved title")
            times.append(taken)
            print(f"run {run}, {processes} process(es): {title!r} "
                  + (f"shown after {taken:.2f} s" if taken is not None else "NOT shown within 12 s")
                  + f", reader requests {dict(requests)}, frames {dict(frames)}, events {events}", flush=True)
        return times
    finally:
        stage.close()


def direct(browser, work):
    """Observation 6. A title saved by SQL on the same file, with no request to any process."""
    stage = Stage(browser, work, "direct")
    try:
        files = [path for path in stage.database.rglob("*.sqlite3")]
        require(len(files) == 1, f"expected one database file, found {files}")
        with sqlite3.connect(files[0], timeout=5) as connection:
            changed = connection.execute("UPDATE cards SET title = ? WHERE title = ?", (TITLES[0], "Signal")).rowcount
        require(changed == 1, "the direct update did not change one card")
        taken = stage.arrives([TITLES[0], "Tide"], monotonic(), limit=Stage.direct_wait)
        require(stage.fresh() == [TITLES[0], "Tide"], "a fresh page did not show the direct update")
        print("direct SQL update: " + (f"shown after {taken:.2f} s" if taken is not None
                                       else f"NOT shown within {Stage.direct_wait:.0f} s, a fresh page shows it"),
              flush=True)
        return taken
    finally:
        stage.close()


def leaked(stage, text, mark, since):
    """Every place a title reached Jules' browser after a moment. Empty means none."""
    found = stage.record.carried(text, since)
    if text.encode() in stage.link.since(mark):
        found.append("bytes on the line")
    if text in stage.page.content():
        found.append("page")
    return found


def away(browser, work):
    """Observation 7. Lose the line, miss two titles and a removal, come back."""
    stage = Stage(browser, work, "away", linked=True)
    try:
        other = stage.new_context(stage.origins[0]).new_page()
        sign_in(other, stage.users["Lee"])
        for title in ("Map", "Signal"):
            act({"Lee": other}, "pin", "Lee", title)
        check_list(other, "Map", "Signal")
        stage.context.set_offline(True)
        stage.link.cut()
        stage.rename(TITLES[0])
        stage.rename(TITLES[1])
        act({"Lee": stage.editor}, "revoke", "Lee", "Jules", "Studio")
        saved = stage.rename(SEALED)
        seen = stage.arrives([SEALED, "Map"], saved, other)
        require(stage.shown() == ["Signal", "Tide"], "the offline list changed while the line was down")
        mark, since = stage.link.mark(), time_ns()
        stage.link.restore()
        stage.context.set_offline(False)
        back = monotonic()
        taken = stage.arrives(["Tide"], back)
        stage.page.wait_for_timeout(4000)
        again = stage.rename("Print at dawn")
        stage.arrives(["Print at dawn", "Map"], again, other)
        stage.page.wait_for_timeout(8000)
        final = stage.shown()
        expected = stage.fresh()
        registered = leaked(stage, SEALED, mark, since) + leaked(stage, "Print at dawn", mark, since)
        earlier = [title for title in TITLES[:2] if leaked(stage, title, mark, since)]
        print("away and back: the other reader "
              + (f"saw the latest title after {seen:.2f} s" if seen is not None else "did NOT see the latest title")
              + ", the returning list "
              + (f"matched after {taken:.2f} s" if taken is not None else "did NOT match within 12 s")
              + f", ended as {final} against a fresh {expected}", flush=True)
        print(f"  titles saved after the removal reached the removed reader: {registered or 'nowhere'}", flush=True)
        print(f"  titles saved before the removal, delivered after it: {earlier or 'none'}", flush=True)
        return (seen is not None and seen <= BUDGET and taken is not None and taken <= BUDGET
                and final == expected == ["Tide"] and not registered)
    finally:
        stage.close()


def signed_out(browser, work, through):
    """Observation 8. Sign out in a second tab, then save a title the first tab must not receive."""
    stage = Stage(browser, work, f"signed-out-{through}", linked=True)
    try:
        second = stage.context.new_page()
        origin = stage.origins[-1] if through == "other" else stage.link.origin
        response = second.goto(origin + "/sessions", wait_until="domcontentloaded")
        require(response.status == 200, "the second tab could not open the account page")
        with second.expect_navigation(wait_until="domcontentloaded"):
            second.get_by_role("button", name="Sign out", exact=True).click()
        left = monotonic()
        gone = None
        while monotonic() - left < BUDGET:
            if gone is None and stage.shown() == []:
                gone = monotonic() - left
            stage.page.wait_for_timeout(25)
        mark, since = stage.link.mark(), time_ns()
        stage.rename(SEALED)
        stage.page.wait_for_timeout(8000)
        found = leaked(stage, SEALED, mark, since)
        where = urlsplit(stage.page.url).path
        print(f"signed out through the {through} process: the first tab "
              + (f"dropped the list after {gone:.2f} s" if gone is not None else "still shows the list after 6 s")
              + f", ended on {where}, later title reached it: {found or 'nowhere'}", flush=True)
        return not found and gone is not None
    finally:
        stage.close()


def deploy(browser, work, tabs=8):
    """Not in the plan. Restart the reader's process under open tabs and save a title meanwhile."""
    stage = Stage(browser, work, "deploy")
    try:
        pages = [stage.page]
        for _ in range(tabs - 1):
            page = stage.context.new_page()
            visit(page, "/pins")
            check_list(page, "Tide", "Signal")
            page.wait_for_load_state("load")
            pages.append(page)
        stage.reads_list()
        stage.page.wait_for_timeout(2000)
        address = urlsplit(stage.origins[0]).netloc
        took = stage.stop(0)
        stage.rename(TITLES[0])
        stage.page.wait_for_timeout(5000)
        started = time_ns()
        stage.start(0, address)
        back = monotonic()
        times = [stage.arrives([TITLES[0], "Tide"], back, page) for page in pages]
        stage.page.wait_for_timeout(3000)
        count = stage.counts(started)[0]
        late = [taken for taken in times if taken is None]
        print(f"deploy with {tabs} tabs open: the process stopped in {took:.2f} s, "
              + (f"{len(late)} tab(s) did NOT catch up within 12 s" if late
                 else f"every tab showed the title saved meanwhile within {max(times):.2f} s")
              + f", statements on the new process since its start: {dict(count)}", flush=True)
        return not late and max(times) <= BUDGET
    finally:
        stage.close()


def handover(browser, work):
    """Not in the plan. Close the tab that opened first, then every tab, and save through the other process."""
    stage = Stage(browser, work, "handover")
    try:
        second = stage.context.new_page()
        visit(second, "/pins")
        check_list(second, "Tide", "Signal")
        second.wait_for_timeout(3000)
        stage.page.close()
        second.wait_for_timeout(3000)
        first = stage.arrives([TITLES[0], "Tide"], stage.rename(TITLES[0]), second)
        second.close()
        stage.editor.wait_for_timeout(5000)
        third = stage.context.new_page()
        visit(third, "/pins")
        check_list(third, "Tide", TITLES[0])
        third.wait_for_timeout(3000)
        later = stage.arrives([TITLES[1], "Tide"], stage.rename(TITLES[1]), third)
        said = [f"{taken:.2f} s" if taken is not None else "NOT within 12 s" for taken in (first, later)]
        print(f"handover: after the first tab closed the next tab showed an edit in {said[0]}, "
              f"and a tab opened after every tab had closed showed one in {said[1]}", flush=True)
        return all(taken is not None and taken <= BUDGET for taken in (first, later))
    finally:
        stage.close()


def crossed(browser, work, rounds=8):
    """Not in the plan. Two cards on one reader's list saved at the same moment, one through each process."""
    stage = Stage(browser, work, "crossed")
    try:
        visit(stage.editor, "/cards")
        tide = stage.editor.get_by_role("link", name="Tide", exact=True).get_attribute("href")
        # Lee again, saving through the reader's process. In a context of its own: a click on a page
        # that is not the front tab of its context returns a second or two late, and the saves do not cross.
        near = stage.new_context(stage.origins[0], storage_state=stage.editor.context.storage_state()).new_page()
        readers = {"process 0": stage.page, "process 1": stage.context.new_page()}
        readers["process 1"].goto(stage.origins[1] + "/pins", wait_until="domcontentloaded")
        require(sorted(stage.shown(readers["process 1"])) == ["Signal", "Tide"], "second reader did not load")
        readers["process 1"].wait_for_timeout(3000)
        waits, slowest, late, gaps, together = random.Random(7), {name: 0.0 for name in readers}, [], [], 0
        for number in range(rounds):
            titles = {stage.path: f"Signal {number}", tide: f"Tide {number}"}
            forms = [(stage.editor, stage.origins[1], stage.path), (near, stage.origins[0], tide)]
            for page, origin, path in forms:
                page.goto(origin + path, wait_until="domcontentloaded")
                page.get_by_label("Card title", exact=True).fill(titles[path])
            clicked, clicked_ns = monotonic(), time_ns()
            clicks = []
            for page, _, _ in forms[::1 if number % 2 else -1]:
                page.get_by_role("button", name="Rename card", exact=True).click(no_wait_after=True)
                clicks.append(monotonic() - clicked)
            expected, taken, saved = sorted(titles.values()), {}, {}
            while monotonic() - clicked < 12.0 and len(taken) + len(saved) < len(readers) + len(forms):
                for page, origin, path in forms:
                    try:
                        if origin not in saved and page.locator("article h1").text_content(timeout=50) == titles[path]:
                            saved[origin] = monotonic() - clicked
                    except Error:
                        pass  # still on its way to the confirmation page
                for name, page in readers.items():
                    if name not in taken and sorted(stage.shown(page) or []) == expected:
                        taken[name] = monotonic() - clicked
                readers["process 1"].wait_for_timeout(25)
            require(len(saved) == len(forms), f"round {number}: a save was not confirmed within 12 s")
            # Each process ran one of the two updates. The pair crossed if they ran within TOGETHER seconds.
            ran = [stamps(log, UPDATE, clicked_ns) for log in stage.logs]
            gap = abs(ran[0][0] - ran[1][0]) / 1e9 if all(ran) else None
            crossing = gap is not None and gap < TOGETHER
            together += crossing
            if gap is not None:
                gaps.append(gap)
            if crossing:
                # Only a pair that crossed says anything about crossed saves. Judge the readers on those.
                for name in readers:
                    if name not in taken or taken[name] > BUDGET:
                        late.append(f"round {number} on {name}")
                    slowest[name] = max(slowest[name], taken.get(name, 12.0))
            after = [(stamp - clicked_ns) / 1e9 for process in ran for stamp in process]
            if os.environ.get("QUIET_TIMELINE") and (not crossing or any(at > 0.5 for at in after)):
                for process, log in enumerate(stage.logs):
                    for line in log.read_text().splitlines():
                        stamp, kind, sql = line.split("\t", 2)
                        if clicked_ns - 200_000_000 <= int(stamp) <= clicked_ns + 3_000_000_000:
                            print(f"      process {process} {(int(stamp) - clicked_ns) / 1e9:+.3f} s {kind:8} {sql[:60]}")
            print(f"  pair {number}: the clicks returned after " + " and ".join(f"{t:.2f} s" for t in clicks)
                  + (", the servers ran the updates after " + " and ".join(f"{at:.2f} s" for at in after)
                     if after else "")
                  + (", an update was NOT found in the statements" if gap is None else f", {gap * 1000:.0f} ms apart")
                  + (", crossed" if crossing else ", NOT crossed and not judged")
                  + ", saves confirmed after " + " and ".join(f"{t:.2f} s" for t in saved.values())
                  + ", readers current after "
                  + " and ".join(f"{taken[name]:.2f} s" if name in taken else "NOT in 12 s" for name in readers),
                  flush=True)
            stage.editor.wait_for_timeout(int(waits.uniform(0, 2000)))
        require(sorted(stage.fresh()) == expected, "a fresh page did not show the last two titles")
        print(f"crossed: {together} of {rounds} pairs crossed (updates within {TOGETHER * 1000:.0f} ms)"
              + (f", largest gap in any pair {max(gaps) * 1000:.0f} ms" if gaps else "")
              + (", slowest among crossed pairs "
                 + ", ".join(f"{taken:.2f} s on {name}" for name, taken in slowest.items()) if together else "")
              + (f", LATE: {late}" if late else ", every reader current each time" if together else ""), flush=True)
        if 4 * together < 3 * rounds:
            print("crossed: the program could NOT cross the saves. Fewer than three quarters of the pairs crossed, "
                  "so this run says nothing about crossed saves", flush=True)
            return False
        return not late
    finally:
        stage.close()


def phase(browser, work, must=True, offsets=(-40, -30, -20, -10, 0, 10), rounds=3):
    """Not in the plan. Save each title just after the reader's process looked for the other's signals.

    That is the slowest moment for it to hear of one. Each click is aimed a few milliseconds either
    side of the next look, so the update runs just after it. The case knows the relay read by its
    spelling. Board itself must show one. Another copy with no relay has no such moment and is not judged.
    """
    stage = Stage(browser, work, "phase")
    try:
        waited = monotonic()
        while len(stamps(stage.logs[0], RELAY)) < 4:
            if monotonic() - waited >= 12:
                require(not must, "cannot recognise this app's relay read, so cannot aim a save just after one: "
                        f"in 12 s the reader's process ran fewer than four statements with {RELAY!r}")
                print(f"phase: NOT RUN. In 12 s the reader's process ran fewer than four statements with {RELAY!r}, "
                      "so this copy has no relay read to aim at", flush=True)
                return True
            stage.page.wait_for_timeout(250)
        times = []
        for number, offset in enumerate(offsets * rounds):
            title = f"Phase {number}"
            visit(stage.editor, stage.path)
            stage.editor.get_by_label("Card title", exact=True).fill(title)
            looks = stamps(stage.logs[0], RELAY)[-6:]
            period = max(1, int(median(later - sooner for sooner, later in zip(looks, looks[1:]))))
            target = looks[-1] + period + offset * 10**6
            while target - time_ns() < 150_000_000:
                target += period
            while time_ns() < target:
                sleep(0.0005)
            clicked, clicked_ns = monotonic(), time_ns()
            submit(stage.editor, "Rename card", stage.path)
            taken = stage.arrives([title, "Tide"], clicked)
            times.append(taken)
            update = stamps(stage.logs[-1], UPDATE, clicked_ns)
            looks = stamps(stage.logs[0], RELAY, clicked_ns - period)
            landed = "an update was NOT found in the statements"
            if update and looks:
                nearest = min(looks, key=lambda look: abs(look - update[0]))
                landed = (f"the server ran the update {(update[0] - clicked_ns) / 1e6:.0f} ms after the click and "
                          f"{(update[0] - nearest) / 1e6:+.0f} ms from the nearest relay read")
            print(f"  click {offset:+d} ms from a relay read: {landed}, shown after "
                  + (f"{taken:.2f} s" if taken is not None else "NOT within 12 s"), flush=True)
        shown = [taken for taken in times if taken is not None]
        late = [taken for taken in times if taken is None or taken > BUDGET]
        print(f"phase: {len(shown)} of {len(times)} shown"
              + (f", slowest {max(shown):.2f} s, {sum(1 for taken in shown if taken > 2.0)} above 2.00 s"
                 if shown else "")
              + f", {len(times) - len(late)} of {len(times)} within {BUDGET:.0f} s", flush=True)
        return not late
    finally:
        stage.close()


CASES = ("quiet", "tabs", "empty", "fresh", "single", "direct", "away", "signed-out", "deploy", "handover",
         "crossed", "phase")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", type=Path, default=BOARD, help="a copy of board/ to judge")
    parser.add_argument("--only", choices=CASES, action="append")
    parser.add_argument("--control", choices=("deaf",), help="break the reader on purpose, expect failures")
    parser.add_argument("--direct-wait", type=float, default=12.0,
                        help="seconds to wait for a direct SQL write, long enough to time an app's slow check")
    args = parser.parse_args()
    Stage.deaf = args.control == "deaf"
    Stage.direct_wait = args.direct_wait
    chosen = args.only or CASES
    failures = []
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        app = args.app.resolve()
        print("Counting", app, "over", counted_build(app, work / "server", work), flush=True)
        build(app, work / "seed", PINS / "seed.go")
        browser = launch(playwright)
        if "quiet" in chosen:
            reads = [quiet(browser, work, run) for run in (1, 2, 3)]
            print(f"observation 1: median {median(reads)} list reads in a quiet minute, budget 2", flush=True)
            if median(reads) > 2:
                failures.append("1")
        if "tabs" in chosen:
            print(f"observation 2: {quiet(browser, work, 1, tabs=8)} list reads with eight tabs", flush=True)
        if "empty" in chosen:
            print(f"observation 3: {empty(browser, work)} statements with no tabs", flush=True)
        for name, number, processes in (("fresh", "4", 2), ("single", "5", 1)):
            if name in chosen:
                times = [taken for run in (1, 2, 3) for taken in fresh(browser, work, run, processes)]
                late = [taken for taken in times if taken is None or taken > BUDGET]
                shown = [taken for taken in times if taken is not None]
                print(f"observation {number}: {len(times) - len(late)} of {len(times)} within {BUDGET:.0f} s"
                      + (f", slowest shown {max(shown):.2f} s" if shown else ""), flush=True)
                if late:
                    failures.append(number)
        if "direct" in chosen:
            direct(browser, work)
        if "away" in chosen and not away(browser, work):
            failures.append("7")
        if "signed-out" in chosen:
            results = [signed_out(browser, work, through) for through in ("same", "other")]
            if not all(results):
                failures.append("8")
        if "deploy" in chosen and not deploy(browser, work):
            failures.append("deploy")
        if "handover" in chosen and not handover(browser, work):
            failures.append("handover")
        if "crossed" in chosen and not crossed(browser, work):
            failures.append("crossed")
        # Board must show its relay read. So must any copy when the case is asked for by name.
        if "phase" in chosen and not phase(browser, work, must=app == BOARD.resolve() or "phase" in (args.only or ())):
            failures.append("phase")
        browser.close()
    print("Outside the budgets: observation " + ", ".join(failures) if failures else "Inside every budget run",
          flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
