"""Count for decision C1 after the second blind review of pull request 3. Not part of the application.

A My pins tab has a live socket. The tab is hidden. From then on the line refuses every new socket,
as a proxy that stopped carrying WebSockets would. Another account saves a title. The tab is shown.
This program prints how long the new title takes to reach the list. It goes on counting sockets and
version reads for some seconds after the return, with sockets still refused.

Run with PYTHONPATH=<root of the tree whose trials/ to use> and --app <the board folder to build>.
"""

import argparse
import tempfile
from pathlib import Path
from time import monotonic
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from trials.pins.replay import HERE as PINS, act, build, launch, move, require, seed, server, sign_in, submit, visit
from trials.quiet.flap import Flapping
from trials.quiet.measure import Link
from trials.titles.replay import check_list

HIDE = """(hidden) => {
  Object.defineProperty(document, 'hidden', {configurable: true, get: () => hidden})
  Object.defineProperty(document, 'visibilityState', {configurable: true, get: () => hidden ? 'hidden' : 'visible'})
  document.dispatchEvent(new Event('visibilitychange'))
}"""


class Turning(Flapping):
    """Carry every socket until refusing is set. A connection made after that never opens a socket.

    The choice is made once for each connection. The run checks that it held: no socket the tab
    made while the line refused may receive a message.
    """

    def __init__(self, upstream):
        super().__init__(upstream, 0)
        self.refusing = False

    def pump(self, source, sink, keep):
        if self.refusing:
            return super().pump(source, sink, keep)
        return Link.pump(self, source, sink, keep)


class Seen:
    """Requests and sockets a page started, with the moment of each and what each socket received."""

    def __init__(self, page):
        self.requests, self.sockets = [], []
        page.on("request", lambda r: self.requests.append((monotonic(), r.method, urlsplit(r.url).path)))
        page.on("websocket", self.socket)

    def socket(self, ws):
        entry = {"at": monotonic(), "frames": 0, "closed": None}
        self.sockets.append(entry)
        ws.on("framereceived", lambda payload: entry.update(frames=entry["frames"] + 1))
        ws.on("close", lambda closed: entry.update(closed=monotonic()))

    def live(self):
        return bool(self.sockets) and self.sockets[-1]["frames"] > 0 and self.sockets[-1]["closed"] is None

    def versions(self, since, until):
        return [at for at, method, path in self.requests
                if since <= at <= until and method == "GET" and path == "/pin-version"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", type=Path, required=True)
    parser.add_argument("--rounds", type=int, default=5)
    parser.add_argument("--watch", type=float, default=10.0,
                        help="seconds after the return to go on counting, with sockets still refused")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        app = args.app.resolve()
        build(app, work / "server")
        build(app, work / "seed", PINS / "seed.go")
        users = seed(work / "server", work / "seed", work)
        browser = launch(playwright)
        print("refused-after-live on", app, flush=True)
        with server(work / "server", work) as origin:
            link = Turning(origin)
            editor = browser.new_context(base_url=origin).new_page()
            sign_in(editor, users["Lee"])
            path = move(editor, "Signal", "Studio")
            page = browser.new_context(base_url=link.origin).new_page()
            seen = Seen(page)
            sign_in(page, users["Jules"])
            act({"Jules": page}, "pin", "Jules", "Tide")
            act({"Jules": page}, "pin", "Jules", "Signal")
            check_list(page, "Tide", "Signal")
            page.wait_for_load_state("load")
            taken = []
            for number in range(args.rounds):
                title = f"Back {number}"
                # The tab has a live socket: open, with at least its first message received.
                link.refusing = False
                deadline = monotonic() + 40
                while not seen.live():
                    require(monotonic() < deadline, "the tab has no live socket")
                    page.wait_for_timeout(100)
                page.wait_for_timeout(2000)
                require(seen.live(), "the live socket did not stay")
                before = len(seen.sockets)
                page.evaluate(HIDE, True)
                deadline = monotonic() + 5
                while seen.sockets[-1]["closed"] is None:
                    require(monotonic() < deadline, "the hidden tab kept its socket")
                    page.wait_for_timeout(50)
                page.wait_for_timeout(500)
                link.sockets = 0
                link.refusing = True
                page.wait_for_timeout(500)
                visit(editor, path)
                editor.get_by_label("Card title", exact=True).fill(title)
                submit(editor, "Rename card", path)
                page.wait_for_timeout(500)
                require(len(seen.sockets) == before, "the hidden tab opened a socket")
                back = monotonic()
                page.evaluate(HIDE, False)
                shown = None
                while monotonic() - back < 12:
                    if page.locator("ul.cards li h2 a").all_text_contents() == [title, "Tide"]:
                        shown = monotonic()
                        break
                    page.wait_for_timeout(25)
                require(shown is not None, f"round {number}: the new title did not reach the list in 12 s")
                page.wait_for_timeout(max(200, int(1000 * (back + args.watch - monotonic()))))
                end = monotonic()
                made = seen.sockets[before:]
                require(made, "the tab made no socket on its return")
                require(all(each["frames"] == 0 for each in made), "a socket opened while the line refused")
                require(link.sockets >= 1, "no socket reached the line while it refused")
                reads = [round(at - back, 2) for at in seen.versions(back, shown)]
                taken.append(round(shown - back, 2))
                print(f"round {number}: live socket, tab hidden, line refuses sockets, title saved, tab shown: new "
                      f"title after {shown - back:.2f} s. Until then the tab made "
                      f"{len([each for each in made if each['at'] <= shown])} sockets, none opened, and "
                      f"{len(reads)} GET /pin-version at {reads} s", flush=True)
                # A retry socket that closes without opening must not start a check of its own.
                attempts = [round(each["at"] - back, 2) for each in made]
                later = [round(at - back, 2) for at in seen.versions(back, end)]
                print(f"  in {end - back:.0f} s after the return: sockets at {attempts} s, none opened, "
                      f"GET /pin-version at {later} s", flush=True)
            print("a tab that had a live socket, hidden, sockets then refused, title saved, tab shown again: "
                  f"new title on the list after {taken} s", flush=True)
            link.close()
        browser.close()


if __name__ == "__main__":
    main()
