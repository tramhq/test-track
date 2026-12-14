"""Reviewer scratch program for pull request 3. Counts what Board's own My pins page asks for.

Run with PYTHONPATH=<scratch clone root> and one case name. Not part of the pull request.
"""

import argparse
import tempfile
import threading
from pathlib import Path
from time import monotonic, sleep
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


class Seen:
    """Requests and sockets a page started, with the moment of each."""

    def __init__(self, page):
        self.requests, self.sockets = [], []
        page.on("request", lambda r: self.requests.append((monotonic(), r.method, urlsplit(r.url).path)))
        page.on("websocket", lambda ws: self.sockets.append(monotonic()))

    def versions(self, since=0.0):
        return [at for at, method, path in self.requests if at >= since and method == "GET" and path == "/pin-version"]

    def lists(self, since=0.0):
        return [at for at, method, path in self.requests if at >= since and method == "GET" and path == "/pins"]


def reader(browser, origin, users):
    context = browser.new_context(base_url=origin)
    page = context.new_page()
    seen = Seen(page)
    sign_in(page, users["Jules"])
    act({"Jules": page}, "pin", "Jules", "Tide")
    act({"Jules": page}, "pin", "Jules", "Signal")
    check_list(page, "Tide", "Signal")
    page.wait_for_load_state("load")
    return context, page, seen


def f6(browser, origin, users, rounds):
    """Version reads when the tab comes back and for the page's own Unpin."""
    _, page, seen = reader(browser, origin, users)
    page.wait_for_timeout(2500)
    back, unpin = [], []
    for number in range(rounds):
        page.evaluate(HIDE, True)
        page.wait_for_timeout(500)
        quiet = (len(seen.versions()), len(seen.sockets))
        page.wait_for_timeout(3500)
        require((len(seen.versions()), len(seen.sockets)) == quiet, "the hidden tab asked for something")
        mark = monotonic()
        page.evaluate(HIDE, False)
        page.wait_for_timeout(5000)
        back.append((len(seen.versions(mark)), len(seen.lists(mark)), len([s for s in seen.sockets if s >= mark])))
    print("return to the tab, per round (GET /pin-version, GET /pins, sockets opened) in 5 s:", back, flush=True)
    for number in range(rounds):
        visit(page, "/pins")
        check_list(page, "Tide", "Signal")
        page.wait_for_timeout(2500)
        mark = monotonic()
        submit(page, "Unpin Signal", "/pins")
        page.wait_for_timeout(5000)
        unpin.append((len(seen.versions(mark)), len(seen.lists(mark)), len([s for s in seen.sockets if s >= mark])))
        act({"Jules": page}, "pin", "Jules", "Signal")
    print("the page's own Unpin, per round (GET /pin-version, GET /pins, sockets opened) in 5 s:", unpin, flush=True)


def f9(browser, origin, users, after, watch):
    """Board's own page behind a line that drops each socket soon after it opens."""
    link = Flapping(origin, after)
    _, page, seen = reader(browser, link.origin, users)
    visit(page, "/cards")
    page.wait_for_timeout(1000)
    link.sockets = 0
    mark = monotonic()
    visit(page, "/pins")
    page.wait_for_timeout(int(1000 * watch))
    attempts = [round(at - mark, 2) for at in seen.sockets if at >= mark]
    how = f"dropped after {after} s" if after else "refused"
    print(f"Board's page, each socket {how}: {link.sockets} sockets reached the line and the page made "
          f"{len(attempts)} in {watch:.0f} s, {len(seen.versions(mark))} GET /pin-version, "
          f"{len(seen.lists(mark))} GET /pins", flush=True)
    print("  socket attempts at", attempts, flush=True)
    print("  waits between attempts", [round(b - a, 2) for a, b in zip(attempts, attempts[1:])], flush=True)
    reads = [round(at - mark, 2) for at in seen.versions(mark)]
    print("  GET /pin-version at", reads, "gaps", [round(b - a, 2) for a, b in zip(reads, reads[1:])], flush=True)
    link.close()


def storm(browser, origin, users, tabs, outage):
    """Cut the line under many tabs, as a restart does, and time what each asks for."""
    link = Link(origin)
    context, page, seen = reader(browser, link.origin, users)
    pages, watched = [page], [seen]
    for _ in range(tabs - 1):
        other = context.new_page()
        watched.append(Seen(other))
        visit(other, "/pins")
        check_list(other, "Tide", "Signal")
        pages.append(other)
    page.wait_for_timeout(10000)  # every socket has lasted eight seconds
    cut = monotonic()
    link.cut()
    if outage:
        page.wait_for_timeout(int(1000 * outage))
    link.restore()
    restored = monotonic() - cut
    page.wait_for_timeout(12000)
    firsts, backs, reads = [], [], []
    for number, each in enumerate(watched):
        attempts = [round(at - cut, 3) for at in each.sockets if at >= cut]
        firsts.append(attempts[0] if attempts else None)
        after = [at for at in attempts if at >= restored]
        backs.append(after[0] if after else None)
        reads += [at - cut for at in each.versions(cut)]
        if number < 3:
            print(f"  tab {number}: socket attempts at {attempts}, GET /pin-version at "
                  f"{[round(at - cut, 3) for at in each.versions(cut)]}", flush=True)
    reads.sort()
    busiest = max((sum(1 for other in reads if at <= other < at + 0.1) for at in reads), default=0)
    print(f"{tabs} tabs, line down for {restored:.2f} s: first socket attempt of each tab {min(firsts):.3f} to "
          f"{max(firsts):.3f} s after the cut (spread {max(firsts) - min(firsts):.3f} s), first attempt after the "
          f"line came back {min(backs):.3f} to {max(backs):.3f} s (spread {max(backs) - min(backs):.3f} s). "
          f"{len(reads)} GET /pin-version in 12 s, at most {busiest} starting within 100 ms of each other", flush=True)
    link.close()


def blocked(browser, origin, users, rounds):
    """Every socket refused, as behind a proxy without WebSockets. Hide the tab, save a title, come back."""
    link = Flapping(origin, 0)
    editor = browser.new_context(base_url=origin).new_page()
    sign_in(editor, users["Lee"])
    path = move(editor, "Signal", "Studio")
    _, page, seen = reader(browser, link.origin, users)
    page.wait_for_timeout(4000)
    taken = []
    for number in range(rounds):
        title = f"Back {number}"
        page.evaluate(HIDE, True)
        page.wait_for_timeout(1000 + 700 * number)
        visit(editor, path)
        editor.get_by_label("Card title", exact=True).fill(title)
        submit(editor, "Rename card", path)
        page.wait_for_timeout(500)
        back = monotonic()
        page.evaluate(HIDE, False)
        shown = None
        while monotonic() - back < 12:
            if page.locator("ul.cards li h2 a").all_text_contents() == [title, "Tide"]:
                shown = monotonic() - back
                break
            page.wait_for_timeout(25)
        taken.append(round(shown, 2) if shown is not None else None)
    print(f"sockets refused, tab hidden, title saved, tab shown again: new title on the list after {taken} s",
          flush=True)
    link.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("f6", "f9", "storm", "blocked"))
    parser.add_argument("--app", type=Path, required=True)
    parser.add_argument("--rounds", type=int, default=6)
    parser.add_argument("--after", type=float, default=0.3)
    parser.add_argument("--watch", type=float, default=20)
    parser.add_argument("--tabs", type=int, default=12)
    parser.add_argument("--outage", type=float, default=1.5)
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
            if args.case == "f6":
                f6(browser, origin, users, args.rounds)
            elif args.case == "f9":
                f9(browser, origin, users, args.after, args.watch)
            elif args.case == "storm":
                storm(browser, origin, users, args.tabs, args.outage)
            else:
                blocked(browser, origin, users, args.rounds)
        browser.close()


if __name__ == "__main__":
    main()
