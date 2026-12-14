"""Verifier's count for the four changes after the second blind review of pull request 3. Not part of the application.

Cases the reviewer's pagecount.py cannot do:
  dropped   every socket opens (the 101 reaches the browser) and the line drops it at once
  network   the window's offline and online events, dispatched, with sockets carried and then refused
  twice     two returns to the tab 50 ms apart, sockets carried and then refused
  inflight  a return to the tab while a version check is in flight (GET /pin-version held 1.5 s)

Visibility is simulated as pagecount.py does it. Run with PYTHONPATH=<root of the tree whose trials/ to use>.
"""

import argparse
import socket
import tempfile
from pathlib import Path
from time import monotonic, sleep
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from trials.pins.replay import HERE as PINS, act, build, launch, move, seed, server, sign_in, submit, visit
from trials.quiet.measure import Link
from trials.titles.replay import check_list

HIDE = """(hidden) => {
  Object.defineProperty(document, 'hidden', {configurable: true, get: () => hidden})
  Object.defineProperty(document, 'visibilityState', {configurable: true, get: () => hidden ? 'hidden' : 'visible'})
  document.dispatchEvent(new Event('visibilitychange'))
}"""


class Line(Link):
    """Carry, refuse or drop-at-open each WebSocket, by the mode at the moment it is asked for.
    Optionally hold each plain GET /pin-version for `delay` seconds before passing it on."""

    def __init__(self, upstream):
        super().__init__(upstream)
        self.mode = "carry"
        self.delay = 0.0
        self.sockets = 0
        self.dropped = 0

    @staticmethod
    def drop(*ends):
        for end in ends:
            try:
                end.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

    def pump(self, source, sink, keep):
        try:
            while data := source.recv(65536):
                if not keep:
                    if b"Upgrade: websocket" in data:
                        self.sockets += 1
                        if self.mode == "refuse":
                            break
                    elif self.delay and data.startswith(b"GET /pin-version"):
                        sleep(self.delay)
                    sink.sendall(data)
                else:
                    sink.sendall(data)
                    if self.mode == "drop" and data.startswith(b"HTTP/1.1 101"):
                        self.dropped += 1
                        break
        except OSError:
            pass
        self.drop(source, sink)
        for end in (source, sink):
            end.close()


class Seen:
    def __init__(self, page):
        self.requests, self.sockets = [], []
        page.on("request", lambda r: self.requests.append((monotonic(), r.method, urlsplit(r.url).path)))
        page.on("websocket", self.socket)

    def socket(self, ws):
        entry = {"at": monotonic(), "frames": 0}
        self.sockets.append(entry)
        ws.on("framereceived", lambda payload: entry.update(frames=entry["frames"] + 1))

    def versions(self, since, until=1e18):
        return [round(at - since, 2) for at, m, p in self.requests if since <= at <= until and m == "GET" and p == "/pin-version"]

    def lists(self, since, until=1e18):
        return [round(at - since, 2) for at, m, p in self.requests if since <= at <= until and m == "GET" and p == "/pins"]

    def socks(self, since, until=1e18):
        return [round(s["at"] - since, 2) for s in self.sockets if since <= s["at"] <= until]


class Rig:
    def __init__(self, browser, origin, users):
        self.line = Line(origin)
        self.editor = browser.new_context(base_url=origin).new_page()
        sign_in(self.editor, users["Lee"])
        self.path = move(self.editor, "Signal", "Studio")
        context = browser.new_context(base_url=self.line.origin)
        self.page = context.new_page()
        self.seen = Seen(self.page)
        sign_in(self.page, users["Jules"])
        act({"Jules": self.page}, "pin", "Jules", "Tide")
        act({"Jules": self.page}, "pin", "Jules", "Signal")
        self.page.wait_for_load_state("load")
        self.number = 0

    def rename(self):
        self.number += 1
        title = f"Verify {self.number}"
        visit(self.editor, self.path)
        self.editor.get_by_label("Card title", exact=True).fill(title)
        submit(self.editor, "Rename card", self.path)
        return title

    def until_shown(self, title, since, limit=12):
        while monotonic() - since < limit:
            if self.page.locator("ul.cards li h2 a").all_text_contents() == [title, "Tide"]:
                return round(monotonic() - since, 2)
            self.page.wait_for_timeout(25)
        return None

    def report(self, label, mark, shown, watch):
        end = mark + watch
        print(f"  {label}: title shown after {shown} s; in {watch:g} s: GET /pin-version at {self.seen.versions(mark, end)}, "
              f"GET /pins at {self.seen.lists(mark, end)}, sockets at {self.seen.socks(mark, end)}", flush=True)

    def settle(self, seconds):
        self.page.wait_for_timeout(int(1000 * seconds))


def dropped(rig, watch=20):
    rig.line.mode = "drop"
    mark = monotonic()
    visit(rig.page, "/pins")
    rig.settle(watch)
    s = rig.seen.socks(mark)
    v = rig.seen.versions(mark)
    print(f"dropped at open, page loaded and visible {watch} s: {rig.line.sockets} upgrade requests reached the line, "
          f"{rig.line.dropped} dropped right after the 101", flush=True)
    print(f"  sockets at {s}\n  waits {[round(b - a, 2) for a, b in zip(s, s[1:])]}", flush=True)
    print(f"  GET /pin-version {len(v)} at {v}\n  gaps {[round(b - a, 2) for a, b in zip(v, v[1:])]}", flush=True)
    print(f"  GET /pins {len(rig.seen.lists(mark))}", flush=True)
    for number in range(3):
        rig.page.evaluate(HIDE, True)
        rig.settle(1)
        title = rig.rename()
        mark = monotonic()
        rig.page.evaluate(HIDE, False)
        shown = rig.until_shown(title, mark)
        rig.settle(max(0, 6 - (monotonic() - mark)))
        rig.report(f"dropped at open, return {number}", mark, shown, 6)


def network(rig):
    for mode in ("carry", "refuse"):
        rig.line.mode = mode
        visit(rig.page, "/pins")
        rig.settle(4)
        for number in range(3):
            off = monotonic()
            rig.page.evaluate("dispatchEvent(new Event('offline'))")
            rig.settle(2)
            title = rig.rename()
            mark = monotonic()
            rig.page.evaluate("dispatchEvent(new Event('online'))")
            shown = rig.until_shown(title, mark)
            rig.settle(max(0, 6 - (monotonic() - mark)))
            print(f"  sockets {mode}, offline event: GET /pin-version at {rig.seen.versions(off, mark)} after it", flush=True)
            rig.report(f"sockets {mode}, online event {number}", mark, shown, 6)


def twice(rig):
    for mode in ("carry", "refuse"):
        rig.line.mode = mode
        visit(rig.page, "/pins")
        rig.settle(4)
        for number in range(3):
            rig.page.evaluate(HIDE, True)
            rig.settle(1)
            title = rig.rename()
            mark = monotonic()
            rig.page.evaluate(HIDE, False)
            rig.settle(0.05)
            rig.page.evaluate(HIDE, True)
            rig.settle(0.05)
            rig.page.evaluate(HIDE, False)
            shown = rig.until_shown(title, mark)
            rig.settle(max(0, 7 - (monotonic() - mark)))
            rig.report(f"sockets {mode}, two returns 50 ms apart, round {number}", mark, shown, 7)


def inflight(rig):
    rig.line.delay = 1.5
    for mode in ("carry", "refuse"):
        rig.line.mode = mode
        visit(rig.page, "/pins")
        rig.settle(5)
        for number in range(3):
            rig.page.evaluate(HIDE, True)
            rig.settle(1)
            title = rig.rename()
            mark = monotonic()
            rig.page.evaluate(HIDE, False)
            rig.settle(0.5)  # the check that answers this return is held at the line
            again = monotonic()
            rig.page.evaluate(HIDE, True)
            rig.page.evaluate(HIDE, False)
            shown = rig.until_shown(title, mark)
            rig.settle(max(0, 9 - (monotonic() - mark)))
            rig.report(f"sockets {mode}, GET /pin-version held 1.5 s, second return {round(again - mark, 2)} s after the "
                       f"first, round {number}", mark, shown, 9)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("dropped", "network", "twice", "inflight"))
    parser.add_argument("--app", type=Path, required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        app = args.app.resolve()
        build(app, work / "server")
        build(app, work / "seed", PINS / "seed.go")
        users = seed(work / "server", work / "seed", work)
        browser = launch(playwright)
        print(args.case, "on", app, flush=True)
        with server(work / "server", work) as origin:
            rig = Rig(browser, origin, users)
            {"dropped": dropped, "network": network, "twice": twice, "inflight": inflight}[args.case](rig)
            rig.line.close()
        browser.close()


if __name__ == "__main__":
    main()
