"""Print the time between the socket attempts of Tram's <tram-stream> behind a relay that drops each one.

A scratch variant of trials/quiet/flap.py that also keeps the moment of each attempt.
Run from the clone's root:
PYTHONPATH=. python <scratch>/probe/gaps.py --app <copy that streams on /pin-version> --after 0.3 --watch 60
"""

import argparse
import tempfile
from pathlib import Path
from time import monotonic

from playwright.sync_api import sync_playwright

from trials.pins.replay import HERE as PINS, build, launch, require, seed, server, sign_in, visit
from trials.quiet.flap import Flapping


class Timed(Flapping):
    def __init__(self, upstream, after):
        super().__init__(upstream, after)
        self.attempts = []

    def requests(self, source, sink):
        before = self.sockets
        try:
            return super().requests(source, sink)
        finally:
            # One upgrade request per connection. Its arrival was at most the socket's life ago.
            if self.sockets > before:
                self.attempts.append(monotonic() - (self.after or 0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", type=Path, required=True)
    parser.add_argument("--after", type=float, default=0.3)
    parser.add_argument("--watch", type=float, default=60)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        app = args.app.resolve()
        build(app, work / "server")
        build(app, work / "seed", PINS / "seed.go")
        users = seed(work / "server", work / "seed", work)
        browser = launch(playwright)
        with server(work / "server", work) as origin:
            link = Timed(origin, args.after)
            page = browser.new_page(base_url=link.origin)
            sign_in(page, users["Jules"])
            visit(page, "/cards")
            page.evaluate("""async () => {
                await import('/_tram/streams.js')
                const stream = document.createElement('tram-stream')
                stream.setAttribute('src', '/pin-version')
                document.body.append(stream)
            }""")
            page.wait_for_timeout(1000 * args.watch)
            require(link.sockets > 0, "the element never tried to open a socket")
            starts = sorted(link.attempts)
            gaps = [later - earlier for earlier, later in zip(starts, starts[1:])]
            waits = [gap - args.after for gap in gaps]
            how = f"dropped after {args.after} s" if args.after else "refused"
            print(f"each socket {how}, {args.watch:.0f} s: {link.sockets} sockets. "
                  f"Seconds from one socket ending to the next attempt: "
                  + ", ".join(f"{wait:.2f}" for wait in waits), flush=True)
            link.close()
        browser.close()


if __name__ == "__main__":
    main()
