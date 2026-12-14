"""Observe an idle tab and an edit through a second process with no routing hooks."""

import tempfile
from pathlib import Path
from time import monotonic
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from trials.pins.replay import (
    BOARD, HERE as PINS, act, build, launch, move, require, seed, server, sign_in, visit,
)
from trials.titles.replay import FIRST, NOTICE, check_list, rename


def measure(browser, work, run):
    binary = work / "server"
    database = work / str(run)
    database.mkdir()
    users = seed(binary, work / "seed", database)
    with server(binary, database) as reader, server(binary, database) as writer:
        context = browser.new_context(base_url=reader)
        page = context.new_page()
        editor = browser.new_page(base_url=writer)
        sign_in(page, users["Jules"])
        sign_in(editor, users["Lee"])
        path = move(editor, "Signal", "Studio")
        for title in ("Tide", "Signal"):
            act({"Jules": page}, "pin", "Jules", title)
        check_list(page, "Tide", "Signal")
        page.wait_for_load_state("load")
        page.evaluate("""() => {
            window.stayedVisible = !document.hidden
            document.addEventListener('visibilitychange', () => { window.stayedVisible = false })
        }""")
        requests = []
        page.on("request", lambda r: requests.append((monotonic(), urlsplit(r.url).path)))
        start = monotonic()
        page.wait_for_timeout(60000)
        quiet = [url for at, url in requests if at < start + 60]
        require(page.evaluate("window.stayedVisible"), "lost the original visible tab")
        print(f"run {run}: {len(quiet)} requests in 60 s, {quiet.count(NOTICE)} checks, "
              f"{quiet.count('/pins')} list pages", flush=True)
        check_list(page, "Tide", "Signal")

        before = len(requests)
        rename(editor, path, FIRST)
        check_list(page, "Tide", FIRST)
        changed = [url for _, url in requests[before:]]
        fresh = context.new_page()
        visit(fresh, "/pins")
        check_list(fresh, "Tide", FIRST)
        print("edit through second process matched fresh, reader requests:", changed, flush=True)
        context.close()
        editor.close()


def main():
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        build(BOARD, work / "server")
        build(BOARD, work / "seed", PINS / "seed.go")
        browser = launch(playwright)
        for run in range(1, 4):
            measure(browser, work, run)
        browser.close()


if __name__ == "__main__":
    main()
