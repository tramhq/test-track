"""Does Playwright lose the events of a request that starts just as a one-time route is fulfilled?

A page fetches /held. The test parks that request with page.route(times=1), then fulfills it.
The page fetches /next as soon as /held answers. Count the rounds in which the page got /next
but Playwright reported no response for it. With --keep, one more route stays registered, so
interception is not turned off at the moment of the fulfill.
"""
import argparse
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from time import monotonic

from playwright.sync_api import sync_playwright

PAGE = b"""<!doctype html><title>t</title><p id=out>waiting</p><script>
addEventListener("go", async () => {
  await (await fetch("/held", {cache: "no-store"})).text()
  const body = await (await fetch("/next", {cache: "no-store"})).text()
  document.getElementById("out").textContent = "got " + body
})
</script>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGE if self.path == "/" else self.path.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html" if self.path == "/" else "text/plain")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rounds", type=int, default=300)
    parser.add_argument("--keep", action="store_true")
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    origin = f"http://127.0.0.1:{server.server_port}"
    lost = 0
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.environ.get("CHROME"))
        context = browser.new_context(base_url=origin)
        page = context.new_page()
        if args.keep:
            page.route("**/never-requested", lambda route: route.continue_())
        seen = []
        page.on("response", lambda response: seen.append(response.url))
        for round_ in range(args.rounds):
            page.goto("/")
            seen.clear()
            held = []
            page.route("**/held", lambda route: held.append(route), times=1)
            page.evaluate("dispatchEvent(new Event('go'))")
            deadline = monotonic() + 10
            while not held:
                assert monotonic() < deadline
                page.wait_for_timeout(5)
            response = held[0].fetch()
            held[0].fulfill(response=response)
            page.locator("#out").get_by_text("got /next").wait_for()
            page.wait_for_timeout(50)
            if not any(url.endswith("/next") for url in seen):
                lost += 1
        browser.close()
    print(f"{'with' if args.keep else 'without'} a route kept: the page received /next in {args.rounds} of {args.rounds} rounds, "
          f"Playwright reported no response for it in {lost}")


if __name__ == "__main__":
    main()
