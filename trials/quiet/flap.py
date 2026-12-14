"""Count how often Tram's own <tram-stream> reconnects when every socket drops soon after it opens.

Run from the root with python3 -m trials.quiet.flap --app <a copy of Board that streams on /pin-version>.
The saved attempts under attempts/ are such copies. So is Board from c32db1f on.
The page under test is /cards with Tram's element added by the test. No app script is involved.
"""

import argparse
import tempfile
import threading
from pathlib import Path
from time import monotonic

from playwright.sync_api import sync_playwright

from trials.pins.replay import HERE as PINS, build, launch, require, seed, server, sign_in, visit
from trials.quiet.measure import Link


class Flapping(Link):
    """Let each WebSocket open and carry its first message, then drop it."""

    def __init__(self, upstream, after):
        super().__init__(upstream)
        self.after = after
        self.sockets = 0

    def pump(self, source, sink, keep):
        if not keep:
            return self.requests(source, sink)
        return super().pump(source, sink, keep)

    def requests(self, source, sink):
        try:
            while data := source.recv(65536):
                if b"Upgrade: websocket" in data:
                    self.sockets += 1
                    if not self.after:
                        break  # The control. This socket never opens.
                    threading.Timer(self.after, self.drop, args=(source, sink)).start()
                sink.sendall(data)
        except OSError:
            pass
        self.drop(source, sink)

    @staticmethod
    def drop(*ends):
        for end in ends:
            try:
                end.shutdown(2)
            except OSError:
                pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", type=Path, required=True)
    parser.add_argument("--after", type=float, default=0.3,
                        help="seconds each socket lives, or 0 to refuse every socket as a control")
    parser.add_argument("--watch", type=float, default=20, help="seconds to count")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        app = args.app.resolve()
        build(app, work / "server")
        build(app, work / "seed", PINS / "seed.go")
        users = seed(work / "server", work / "seed", work)
        browser = launch(playwright)
        with server(work / "server", work) as origin:
            link = Flapping(origin, args.after)
            page = browser.new_page(base_url=link.origin)
            frames = []
            page.on("websocket", lambda ws: ws.on("framereceived", lambda payload: frames.append(monotonic())))
            sign_in(page, users["Jules"])
            visit(page, "/cards")
            page.evaluate("""async () => {
                await import('/_tram/streams.js')
                const stream = document.createElement('tram-stream')
                stream.setAttribute('src', '/pin-version')
                document.body.append(stream)
            }""")
            started = monotonic()
            page.wait_for_timeout(1000 * args.watch)
            took = monotonic() - started
            require(link.sockets > 0, "the element never tried to open a socket")
            how = f"dropped after {args.after} s" if args.after else "refused"
            print(f"each socket {how}: Tram's element tried {link.sockets} sockets "
                  f"and received {len(frames)} snapshots in {took:.0f} s", flush=True)
            link.close()
        browser.close()


if __name__ == "__main__":
    main()
