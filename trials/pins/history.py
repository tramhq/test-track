"""Check Back separately. A restored document can skip the server entirely."""

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from replay import BOARD, HERE, SCENARIO, act, build, contains_detail, launch, require, seed, server, sign_in, visit


# Sample before the page's own pageshow handler can request a reload. Save
# only a boolean per tab. A time origin also identifies a surviving document
# when page scripts are disabled.
OBSERVER = r"""
addEventListener("pageshow", event => {
  if (event.persisted) {
    const text = document.title + document.body.innerHTML;
    sessionStorage.setItem("restored", /\b(Signal|Studio)\b/.test(text));
  }
}, {capture: true});
"""


def leave(page, path, other):
    response = visit(page, path)
    require(response.headers.get("cache-control") == "no-store", "expected no-store")
    require(contains_detail(response.text(), "Studio" if path == "/boards" else "Signal"), "no detail to restore")
    origin = page.evaluate("performance.timeOrigin")
    visit(page, other)
    return origin


def back(page, path, status, origin):
    responses = []

    def record(response):
        if response.request.is_navigation_request() and urlsplit(response.url).path == path:
            responses.append(response.status)

    page.on("response", record)
    page.go_back(wait_until="commit")
    page.wait_for_url("**" + path, wait_until="commit")
    # The restored page may be replaced between commit and our first read.
    page.wait_for_function("document.readyState === 'complete' && !document.querySelector('main[aria-busy=true]')")
    restored, current = page.evaluate("[sessionStorage.getItem('restored'), performance.timeOrigin]")
    page.remove_listener("response", record)
    if restored == "true" or (current == origin and not responses):
        # Check the same user's actual access even in a failing run.
        visit(page, path, status)
        return "stale restored document"
    require(responses == [status], f"{path}: expected one fresh {status}, got {responses}")
    return "restored and refreshed" if restored == "false" else "fresh navigation"


def check_current(page, target, who, still_allowed):
    if not still_allowed:
        require(not any(contains_detail(page.content(), name) for name in ("Signal", "Studio")),
                f"{target}: stale detail")
    if target == "/pins":
        rows = page.locator("ul.cards > li")
        actual = [(row.locator("h2 a").text_content(), row.locator(".board-name").text_content())
                  for row in rows.all()]
        expected = [("Map" if who == "Mira" else "Tide", "Commons")]
        if still_allowed:
            expected.append(("Signal", "Studio"))
        require(sorted(actual) == sorted(expected), f"{who}: unexpected pins or board names {actual}")


def exercise(browser, origin, users, scripts):
    pages = {}
    for name, login in users.items():
        context = browser.new_context(base_url=origin, java_script_enabled=scripts)
        if scripts:
            context.add_init_script(OBSERVER)
        context.set_default_timeout(8000)
        page = pages[name] = context.new_page()
        sign_in(page, login)

    steps = json.loads(SCENARIO)["steps"]
    for action in steps[0]["actions"]:
        act(pages, *action)
    cases = []
    for step in steps[1:]:
        moved = step["observe"] == "moved"
        away = []
        for person in (("Mira", "Jules") if moved else ("Jules",)):
            pins = pages[person]
            visit(pins, "/pins")
            path = pins.get_by_role("link", name="Signal", exact=True).get_attribute("href")
            other = "Map" if person == "Mira" else "Tide"
            other_path = pins.get_by_role("link", name=other, exact=True).get_attribute("href")
            # Jules still has Signal after the move, but the board name must change.
            allowed = moved and person == "Jules"
            targets = ["/pins"] if allowed else ["/pins", path, "/cards"]
            if not moved:
                targets.append("/boards")
            for target in targets:
                tab = pins.context.new_page()
                previous = leave(tab, target, other_path)
                away.append((person, tab, target, previous, 404 if target == path else 200, allowed))

        for action in step["actions"]:
            act(pages, *action)
        for person, tab, target, previous, status, allowed in away:
            state = back(tab, target, status, previous)
            check_current(tab, target, person, allowed)
            print(step["observe"], person, target, state, flush=True)
            cases.append(state)
            tab.close()

    if "stale restored document" in cases:
        raise SystemExit("FAIL Back restored old details despite the correct fresh response")
    if "restored and refreshed" not in cases:
        print("Inconclusive: no back/forward cache restoration observed", file=sys.stderr)
        raise SystemExit(2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", choices=("chromium", "firefox", "webkit"), default="chromium")
    parser.add_argument("--no-javascript", action="store_true", help="probe the limit of the page script")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as playwright:
        work = Path(tmp)
        build(BOARD, work / "server")
        build(BOARD, work / "seed", HERE / "seed.go")
        credentials = seed(work / "server", work / "seed", work)
        if args.engine == "chromium":
            browser = launch(playwright, history=True)
        else:
            engine = getattr(playwright, args.engine)
            browser = engine.launch(executable_path=os.environ.get(args.engine.upper()))
            print(args.engine, browser.version, flush=True)
        with server(work / "server", work) as origin:
            exercise(browser, origin, credentials, not args.no_javascript)
        browser.close()


if __name__ == "__main__":
    main()
