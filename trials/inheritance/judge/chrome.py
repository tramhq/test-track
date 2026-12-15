"""Chrome for the judging program: open pages that run their own script.

Observations 5, 6 and 9 and some sentences of observation 10 need a page
that runs the app's own script. This drives Chrome at judge.CHROME through
the browser library of the Python the program runs under. Every response a
page receives, every WebSocket frame and every failed request is written to
the observation's requests.jsonl.gz with the time, beside what the judge's
own browsers send.
"""

import json
import time
from urllib.parse import urlsplit

import judge as J

# The hold on the page's own timed check, for observation 6. The page (watch_pins.html in arm A)
# schedules its routine check as setTimeout(check, quick or slow, true): the only timers it gives
# the argument true. Those timers never start; the judge counts them. Every other timer runs: the
# socket's reconnects, the wait after a form is sent, and the check a signal starts, which is not
# a timer at all.
HOLD = """
(() => {
  const original = window.setTimeout
  window.__judgeHeld = []
  window.setTimeout = function (callback, delay, ...rest) {
    if (rest.length > 0 && rest[0] === true) {
      window.__judgeHeld.push([Date.now(), delay])
      return 0
    }
    return original.call(this, callback, delay, ...rest)
  }
})()
"""

LIST_JS = """
(selector) => {
  const list = document.querySelector(selector)
  if (!list) return null
  const cards = []
  for (const item of list.querySelectorAll('li')) {
    let found = null
    for (const link of item.querySelectorAll('a')) {
      const match = /^\\/cards\\/(\\d+)$/.exec(link.getAttribute('href') || '')
      if (match) { found = [Number(match[1]), link.textContent]; break }
    }
    cards.push(found || [null, item.textContent])
  }
  return cards
}
"""


class PageGone(J.NotRun):
    """Item 3c of the fifth message: the page was closed or the browser has gone. In observation 10 the row
    is not checked; in observations 5, 6 and 9 the observation is not run."""


CLOSED = ("has been closed", "Target closed", "Browser closed", "Connection closed", "browser has disconnected")


class Chrome:
    def __init__(self, judge):
        from playwright.sync_api import sync_playwright
        self.judge = judge
        self.manager = sync_playwright().start()
        self.browser = self.manager.chromium.launch(executable_path=J.CHROME, headless=True)
        self.contexts = []

    def page(self, name, port, hold=False):
        context = self.browser.new_context(base_url=f"http://{J.HOST}:{port}", user_agent=J.USER_AGENT)
        if hold:
            context.add_init_script(HOLD)
        self.contexts.append(context)
        page = context.new_page()
        page.set_default_timeout(20000)
        return Open(self, name, port, page)

    def close(self):
        for context in self.contexts:
            try:
                context.close()
            except Exception:
                pass
        try:
            self.browser.close()
        finally:
            self.manager.stop()


class Loading(Exception):
    """An error from a page in the middle of loading: the reading holds no list."""


class Open:
    """One Chrome page and everything it hears."""

    def __init__(self, chrome, name, port, page):
        self.chrome, self.name, self.port, self.page = chrome, name, port, page
        self.judge = chrome.judge
        self.frames, self.responses, self.sockets = [], [], []
        page.on("response", self.heard)
        page.on("requestfailed", self.failed)
        page.on("websocket", self.socket)

    @property
    def record(self):
        return self.judge.record

    def heard(self, response):
        try:
            body = response.text()
        except Exception as error:  # a redirect or a body Chrome no longer holds
            body = f"(no body: {error.__class__.__name__})"
        entry = {"browser": f"Chrome: {self.name}", "received": J.now(), "method": response.request.method,
                 "url": response.url, "status": response.status, "headers": dict(response.headers),
                 "body": body}
        self.responses.append((time.monotonic(), response.url, response.status, body))
        self.record.request(entry)
        answer = J.Answer(response.request.method, response.url, response.status,
                          {k.lower(): v for k, v in response.headers.items()}, [], body, entry["received"],
                          entry["received"])
        self.record.answers.append(answer)

    def failed(self, request):
        self.record.request({"browser": f"Chrome: {self.name}", "received": J.now(), "method": request.method,
                             "url": request.url, "failed": request.failure})

    def socket(self, socket):
        self.sockets.append(time.monotonic())
        self.record.request({"browser": f"Chrome: {self.name}", "received": J.now(), "websocket": socket.url})

        def frame(payload, direction):
            text = payload if isinstance(payload, str) else repr(payload)
            self.frames.append((time.monotonic(), direction, text))
            self.record.request({"browser": f"Chrome: {self.name}", "received": J.now(), "websocket": socket.url,
                                 "frame": direction, "payload": text})
        socket.on("framereceived", lambda payload: frame(payload, "received"))
        socket.on("framesent", lambda payload: frame(payload, "sent"))
        socket.on("close", lambda _: self.record.request({"browser": f"Chrome: {self.name}", "received": J.now(),
                                                           "websocket": socket.url, "closed": True}))

    # ---- what a person does

    def sign_in(self, login):
        app = self.judge.app
        self.page.goto(app.SIGN_IN, wait_until="domcontentloaded")
        email = "email" if isinstance(app, J.Tram) else "email_address"
        self.page.fill(f"input[name={email}]", login["Email"])
        self.page.fill("input[name=password]", login["Password"])
        with self.page.expect_navigation(wait_until="domcontentloaded"):
            self.page.get_by_role("button", name="Sign in", exact=True).click()

    def goto(self, path):
        return self.page.goto(path, wait_until="domcontentloaded")

    def gone(self, error=None):
        """Whether the page is closed or the browser has gone (as against a page in the middle of loading)."""
        try:
            if self.page.is_closed() or not self.chrome.browser.is_connected():
                return True
        except Exception:
            return True
        return error is not None and any(text in str(error) for text in CLOSED)

    def evaluate(self, script, *arguments):
        """The script's value. A page or browser that has gone raises PageGone; an error while the page is
        loading raises Loading."""
        if self.gone():
            raise PageGone(f"{self.name}: the page is closed or the browser has gone")
        try:
            return self.page.evaluate(script, *arguments)
        except Exception as error:
            if self.gone(error):
                raise PageGone(f"{self.name}: the page is closed or the browser has gone "
                               f"({error.__class__.__name__})") from error
            raise Loading(str(error)) from error

    def listed(self):
        """The cards the open list shows now, in order, or None when the page shows no list (or is loading)."""
        try:
            pairs = self.evaluate(LIST_JS, self.judge.adapter.LIST_SELECTOR)
        except Loading:
            return None
        if pairs is None:
            return None
        return self.judge.checked_cards([(card, title) for card, title in pairs], f"{self.name}, the open list")

    def text(self):
        try:
            return self.evaluate("document.body ? document.body.innerText : ''")
        except Loading:
            return ""

    def held(self):
        """How many timed checks the hold swallowed, or None when unknown."""
        try:
            return self.evaluate("window.__judgeHeld ? window.__judgeHeld.length : null")
        except Loading:
            return None

    def press(self, card, name):
        """Press the button called name in the list item of this card, and wait for the page it leads to."""
        item = self.page.locator(f'{self.judge.adapter.LIST_SELECTOR} li:has(a[href="/cards/{card}"])')
        button = item.get_by_role("button", name=name, exact=True)
        if button.count() == 0:
            button = item.locator("button", has_text=name)
        with self.page.expect_navigation(wait_until="domcontentloaded"):
            button.first.click()

    def wait_for(self, test, limit, step=0.05):
        """Poll test() until it is true or limit seconds pass. Returns the seconds taken, or None."""
        start = time.monotonic()
        while time.monotonic() - start < limit:
            if test():
                return time.monotonic() - start
            try:
                self.page.wait_for_timeout(step * 1000)
            except Exception as error:
                if self.gone(error):
                    raise PageGone(f"{self.name}: the page is closed or the browser has gone") from error
                raise
        return None

    def note(self):
        return json.dumps({"url": self.page.url, "frames": len(self.frames), "responses": len(self.responses)})
