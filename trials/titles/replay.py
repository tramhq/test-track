"""Run from the root with python3 -m trials.titles.replay."""

import argparse
import os
import re
import tempfile
from contextlib import ExitStack
from functools import partial
from pathlib import Path
from time import monotonic
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

from trials.pins.replay import (
    BOARD, HERE as PINS, act, build, launch, move, require, seed, server, sign_in, submit, visit,
)

FIRST = "Print at noon"
LATEST = "Print at dusk"
OTHER = {"Lee": "Map", "Jules": "Tide"}


def rename(editor, path, title):
    visit(editor, path)
    editor.get_by_label("Card title", exact=True).fill(title)
    submit(editor, "Rename card", path)
    expect(editor.locator("article h1")).to_have_text(title)


def check_list(page, other, title):
    expected = [title, other] if title else [other]
    expect(page.locator("ul.cards li h2 a")).to_have_text(expected, timeout=12000)
    expect(page.locator("ul.cards li")).to_have_count(len(expected))
    for name in expected:
        expect(page.get_by_role("button", name="Unpin " + name, exact=True)).to_be_visible()


class Delivery:
    """Park one real browser request. Read the server response and release it separately."""

    def __init__(self, page, path):
        self.page = page
        self.route = None
        page.route("**" + path, self.hold, times=1)

    def hold(self, route):
        self.route = route

    def read(self):
        deadline = monotonic() + 10
        while not self.route:
            require(monotonic() < deadline, "no pending delivery from the open page")
            self.page.wait_for_timeout(25)
        self.response = self.route.fetch(max_redirects=0)
        require(self.response.status == 200, f"unexpected status {self.response.status}")
        require(self.response.headers.get("cache-control") == "no-store", "expected no-store")
        return self.response.body()

    def release(self, **options):
        self.route.fulfill(response=self.response, **options)


def delayed(readers, editor, path, mode):
    """Observe both panels first. Only then decide whether the delivered bytes were right."""
    traces = {name: [] for name in readers}
    for name, page in readers.items():
        page.route("**/pins*", partial(record, traces[name]))
    checks = {name: Delivery(page, "/pins?version") for name, page in readers.items()}
    rename(editor, path, FIRST)
    for name, check in checks.items():
        body = check.read()
        require(re.fullmatch(rb"[0-9a-f]{64}", body), "expected a title-free version")
        check_list(readers[name], OTHER[name], "Signal")

    # Faulty sender freezes the title and audience when the notices are ready.
    # The real page treats a changed notice as a reason to re-read in either case.
    frozen = editor.locator("article h1").inner_text().encode()
    rename(editor, path, LATEST)
    if mode != "both":
        act({"Lee": editor}, "revoke", "Lee", "Jules", "Studio")
        probe = readers["Jules"].context.new_page()
        visit(probe, path, 404)
        probe.close()
    for name, check in checks.items():
        check_list(readers[name], OTHER[name], "Signal")
        payload = frozen if mode == "frozen" else check.response.body()
        traces[name].append((check.response.url, payload))
        check.release(body=payload)

    for name, page in readers.items():
        allowed = name == "Lee" or mode == "both"
        check_list(page, OTHER[name], LATEST if allowed else None)
        fresh = page.context.new_page()
        visit(fresh, "/pins")
        check_list(fresh, OTHER[name], LATEST if allowed else None)
        fresh.close()

    # Each reader must actually have received a notice and fetched a list.
    for name, wire in traces.items():
        require(any(urlsplit(url).query == "version" for url, _ in wire), "notice missing")
        lists = [data for url, data in wire if not urlsplit(url).query]
        require(lists, f"{name}: no new list")
        require(all(FIRST.encode() not in data for data in lists), "old list delivered")
        latest = LATEST.encode()
        if name == "Jules" and mode != "both":
            exposed = [urlsplit(url).query for url, data in wire if frozen in data or latest in data]
            if mode == "frozen":
                require(exposed == ["version"], "missed frozen recipient or wrong failure")
                print("Expected rejection: a title in Jules's delayed notice despite two correct lists")
            else:
                require(not exposed, "title delivered after removal")
        else:
            require(any(latest in data for data in lists), f"{name}: current title never delivered")
    print(mode, "open lists agree with fresh pages, unrelated pins intact", flush=True)


def recovery(readers, editor, path):
    """A successful version check does not imply the next request will succeed."""
    page = readers["Jules"]
    button = page.get_by_role("button", name="Unpin Tide", exact=True)
    button.focus()
    page.route("**/pins", lambda route: route.fulfill(
        status=503, content_type="text/plain", body="Temporary maintenance"), times=1)
    with page.expect_response(lambda r: r.status == 503 and urlsplit(r.url).path == "/pins"):
        rename(editor, path, FIRST)
    expect(page.get_by_text("Temporary maintenance", exact=True)).not_to_be_visible()
    expect(page.get_by_role("status")).to_contain_text("Retrying")
    check_list(page, "Tide", "Signal")
    check_list(page, "Tide", FIRST)
    expect(button).to_be_focused()
    expect(page.get_by_role("status")).to_be_empty()
    with page.expect_navigation(wait_until="domcontentloaded"):
        page.keyboard.press("Enter")
    expect(page.locator("h2 a")).to_have_text([FIRST])
    check_list(readers["Lee"], "Map", FIRST)
    print("recovered from one failed list read, kept keyboard focus and unpinned", flush=True)


def canceled(readers, editor, path):
    page = readers["Jules"]
    page.route("**/pins", lambda route: route.abort("aborted"), times=1)
    with page.expect_event("requestfailed", predicate=lambda r: r.method == "POST"):
        page.get_by_role("button", name="Unpin Tide", exact=True).press("Enter")
    rename(editor, path, FIRST)
    check_list(page, "Tide", FIRST)
    print("still watching after a canceled form submission", flush=True)


def after_read(readers, editor, path):
    page = readers["Jules"]
    # Record both in-page changes and full navigations on the first build.
    observer = """new MutationObserver(() => {
        for (const link of document.querySelectorAll('h2 a')) {
            sessionStorage.setItem('seen ' + link.textContent, 'yes')
        }
    }).observe(document, {childList: true, subtree: true})"""
    page.add_init_script(observer)
    page.evaluate(observer)
    delayed_list = Delivery(page, "/pins")
    rename(editor, path, FIRST)
    require(FIRST.encode() in delayed_list.read(), "expected the first edit in the held list")
    # The HTML already left Board while Jules could read it. This case is
    # about display order, separate from who may receive a future update.
    rename(editor, path, LATEST)
    delayed_list.release()
    check_list(page, "Tide", LATEST)
    seen = page.evaluate("Object.keys(sessionStorage).map(key => key.slice(5))")
    require(seen and FIRST not in seen and LATEST in seen, "installed a superseded response")
    print("discarded an old list read before the second edit", flush=True)


def concurrent_edit(readers, editor, path):
    draft = "Afternoon <edition> & prints"
    other = editor.context.new_page()
    visit(other, path)
    other.get_by_label("Card title").fill(draft)
    rename(editor, path, FIRST)
    with other.expect_navigation(wait_until="domcontentloaded") as result:
        other.get_by_role("button", name="Rename card", exact=True).click()
    require(result.value.status == 409, "a concurrent edit should need a decision")
    expect(other.get_by_role("alert")).to_contain_text("changed")
    expect(other.get_by_text(FIRST, exact=True)).to_be_visible()
    expect(other.get_by_label("Card title")).to_have_value(draft)
    check_list(readers["Jules"], "Tide", FIRST)
    submit(other, "Save my title", path)
    expect(other.locator("article h1")).to_have_text(draft)
    check_list(readers["Jules"], "Tide", draft)
    print("reviewed the saved title and recovered the draft before replacing it", flush=True)


def exercise(browser, work, mode):
    database = work / mode
    database.mkdir()
    binary = work / "server"
    users = seed(binary, work / "seed", database)
    with server(binary, database) as origin, ExitStack() as stack:
        readers = {}
        for name in OTHER:
            context = browser.new_context(base_url=origin)
            stack.callback(context.close)
            context.set_default_timeout(12000)
            readers[name] = context.new_page()
            sign_in(readers[name], users[name])
        editor = readers["Lee"].context.new_page()
        path = move(editor, "Signal", "Studio")
        for name, other in OTHER.items():
            act(readers, "pin", name, other)
            act(readers, "pin", name, "Signal")
            check_list(readers[name], other, "Signal")

        if mode == "recovery":
            recovery(readers, editor, path)
        elif mode == "canceled":
            canceled(readers, editor, path)
        elif mode == "edits":
            concurrent_edit(readers, editor, path)
        elif mode == "after-read":
            after_read(readers, editor, path)
        else:
            delayed(readers, editor, path, mode)


def record(trace, route):
    # A full navigation can discard the preceding response before a browser
    # observer can read it. Capture each body immediately before forwarding.
    response = route.fetch(max_redirects=0)
    require(response.status == 200, f"unexpected list status {response.status}")
    trace.append((response.url, response.body()))
    route.fulfill(response=response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cases = ("both", "revoked", "frozen", "recovery", "canceled", "after-read", "edits")
    parser.add_argument("--case", choices=cases)
    parser.add_argument("--engine", choices=("chromium", "firefox", "webkit"), default="chromium")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        build(BOARD, work / "server")
        build(BOARD, work / "seed", PINS / "seed.go")
        if args.engine == "chromium":
            browser = launch(playwright)
        else:
            engine = getattr(playwright, args.engine)
            browser = engine.launch(executable_path=os.environ.get(args.engine.upper()))
            print(args.engine, browser.version, flush=True)
        for mode in [args.case] if args.case else cases:
            exercise(browser, work, mode)
        browser.close()


if __name__ == "__main__":
    main()
