"""Count for decision C4 after the second blind review of pull request 3. Not part of the application.

A submission from the My pins page that is cancelled leaves the page open. The page script stops
listening and opens a socket again three seconds later. This program cancels two submissions two
seconds apart and prints when the page next opens a socket.

Run with PYTHONPATH=<root of the tree whose trials/ to use> and --app <the board folder to build>.
"""

import argparse
import tempfile
from pathlib import Path
from time import monotonic
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from trials.pins.replay import HERE as PINS, act, build, launch, require, seed, server, sign_in
from trials.titles.replay import check_list

# Note the moment of each socket the page script opens from now on, on the page's own clock.
WATCH = """() => {
  const Real = WebSocket
  window.opened = []
  window.WebSocket = class extends Real {
    constructor(...parts) {
      super(...parts)
      window.opened.push(performance.now())
    }
  }
}"""

# A real submission of the first Unpin form, cancelled before the browser sends it. Then a second
# one after the gap. The page script hears both on the window.
CANCEL_TWICE = """async (gap) => {
  const cancel = () => {
    const form = document.querySelector('ul.cards form')
    form.addEventListener('submit', event => event.preventDefault(), {once: true})
    const at = performance.now()
    form.requestSubmit()
    return at
  }
  window.opened.length = 0
  const first = cancel()
  await new Promise(done => setTimeout(done, gap))
  return [first, cancel()]
}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", type=Path, required=True)
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--gap", type=float, default=2.0, help="seconds between the two submissions")
    parser.add_argument("--watch", type=float, default=7.0, help="seconds to count after the second one")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        app = args.app.resolve()
        build(app, work / "server")
        build(app, work / "seed", PINS / "seed.go")
        users = seed(work / "server", work / "seed", work)
        browser = launch(playwright)
        print("resubmit on", app, flush=True)
        with server(work / "server", work) as origin:
            page = browser.new_context(base_url=origin).new_page()
            requests, sockets = [], []
            page.on("request", lambda r: requests.append((monotonic(), r.method, urlsplit(r.url).path)))
            page.on("websocket", lambda ws: sockets.append(monotonic()))
            sign_in(page, users["Jules"])
            act({"Jules": page}, "pin", "Jules", "Tide")
            act({"Jules": page}, "pin", "Jules", "Signal")
            check_list(page, "Tide", "Signal")
            page.wait_for_load_state("load")
            page.wait_for_timeout(2500)
            require(sockets, "the page opened no socket before the first round")
            page.evaluate(WATCH)
            earliest = []
            for number in range(args.rounds):
                mark = monotonic()
                first, second = page.evaluate(CANCEL_TWICE, 1000 * args.gap)
                page.wait_for_timeout(int(1000 * args.watch))
                opened = page.evaluate("window.opened")
                require(page.url == origin + "/pins", "the page left My pins")
                check_list(page, "Tide", "Signal")
                after_first = [round((at - first) / 1000, 3) for at in opened]
                after_second = [round((at - second) / 1000, 3) for at in opened]
                versions = [round(at - mark, 2) for at, method, path in requests
                            if at >= mark and method == "GET" and path == "/pin-version"]
                posts = [path for at, method, path in requests if at >= mark and method == "POST"]
                require(not posts, f"a cancelled submission was sent: {posts}")
                print(f"round {number}: second submission {(second - first) / 1000:.3f} s after the first. "
                      f"Sockets opened at {after_first} s after the first, which is {after_second} s after the "
                      f"second. The browser reported {len([at for at in sockets if at >= mark])} sockets. "
                      f"GET /pin-version at about {versions} s after the first", flush=True)
                require(opened, "the page opened no socket again")
                earliest.append(after_second[0])
            print(f"two cancelled submissions {args.gap:g} s apart, {args.rounds} rounds: the page next opened a "
                  f"socket {earliest} s after the second one. Decision C4 asks for 3 s or more", flush=True)
        browser.close()


if __name__ == "__main__":
    main()
