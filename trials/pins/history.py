"""Check Back separately: a restored document can skip the server entirely."""

import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from replay import BOARD, HERE, SCENARIO, act, build, require, server, sign_in, visit


# Observe before page code responds to pageshow. Store only booleans for the
# test in this tab, including whether this was a real history restoration.
OBSERVER = """
addEventListener("pageshow", event => {
  if (event.persisted) {
    const text = document.title + document.body.innerHTML;
    sessionStorage.setItem("restored", JSON.stringify({
      stale: text.includes("Signal") || text.includes("Studio")
    }));
  }
}, {capture: true});
"""


def leave(page, path, other):
    response = visit(page, path)
    require(response.headers.get("cache-control") == "no-store", "expected no-store")
    require("Signal" in response.text() or "Studio" in response.text(), "no detail to restore")
    page.evaluate("sessionStorage.removeItem('restored')")
    visit(page, other)


def back(page, path, status):
    responses = []

    def record(response):
        if response.request.is_navigation_request() and urlsplit(response.url).path == path:
            responses.append(response.status)

    page.on("response", record)
    page.go_back(wait_until="commit")
    page.wait_for_url("**" + path, wait_until="commit")
    # The restored page may be replaced between commit and our first read.
    page.wait_for_function("document.readyState === 'complete' && !document.querySelector('main[aria-busy=true]')")
    restored = page.evaluate("JSON.parse(sessionStorage.getItem('restored'))")
    if restored and restored["stale"]:
        return "stale restored document"
    # A page cleared on the way out must obtain a fresh decision on return.
    require(responses == [status], f"{path}: expected one fresh {status}, got {responses}")
    require("Signal" not in page.content() and "Studio" not in page.content(), f"{path}: stale detail")
    return "restored and refreshed" if restored else "fresh navigation"


def exercise(browser, origin, users):
    pages = {}
    for name, login in users.items():
        context = browser.new_context(base_url=origin)
        context.add_init_script(OBSERVER)
        context.set_default_timeout(8000)
        page = pages[name] = context.new_page()
        sign_in(page, login)

    steps = json.loads(SCENARIO)["steps"]
    for action in steps[0]["actions"]:
        act(pages, *action)
    cases = []
    for step, person, other in zip(steps[1:], ("Mira", "Jules"), ("Map", "Tide"), strict=True):
        pins = pages[person]
        visit(pins, "/pins")
        path = pins.get_by_role("link", name="Signal", exact=True).get_attribute("href")
        other_path = pins.get_by_role("link", name=other, exact=True).get_attribute("href")
        tabs = {"/pins": pins, path: pins.context.new_page(), "/cards": pins.context.new_page()}
        if person == "Jules":
            tabs["/boards"] = pins.context.new_page()
        for target, tab in tabs.items():
            leave(tab, target, other_path)
        for action in step["actions"]:
            act(pages, *action)
        for target, tab in tabs.items():
            state = back(tab, target, 404 if target == path else 200)
            print(person, target, state, flush=True)
            cases.append(state)
            if target == "/pins" and state != "stale restored document":
                require(tab.locator("h2 a").all_text_contents() == [other], "unrelated pin lost")
            tab.close()

    require("stale restored document" not in cases, "Back restored details after loss of access")
    require("restored and refreshed" in cases, "inconclusive: no back/forward cache restoration observed")


def main():
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as playwright:
        work = Path(tmp)
        build(BOARD, work / "server")
        build(BOARD, work / "seed", HERE / "seed.go")
        subprocess.run([work / "server", "migrate"], cwd=work, env={}, check=True)
        credentials = json.loads(subprocess.check_output(
            [work / "seed"], input=SCENARIO, cwd=work, env={}, text=True))
        executable = os.environ.get("CHROME") or shutil.which("chromium") or shutil.which("google-chrome")
        browser = playwright.chromium.launch(executable_path=executable,
            ignore_default_args=["--disable-back-forward-cache"])
        print("Chromium", browser.version)
        with server(work / "server", work) as origin:
            exercise(browser, origin, credentials)
        browser.close()


if __name__ == "__main__":
    main()
