"""Start and stop two builds on one disposable database with the same browser tabs."""

import argparse
import sqlite3
import subprocess
import tempfile
from contextlib import closing
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

from trials.pins.replay import (
    BOARD, HERE as PINS, act, build, launch, require, seed, server, sign_in, submit, visit,
)
from trials.titles.replay import FIRST, NOTICE, Delivery, check_list, rename


def records(directory):
    with closing(sqlite3.connect(directory / "tram.sqlite3")) as database:
        return [database.execute(f"SELECT * FROM {table} ORDER BY id").fetchall()
                for table in ("boards", "memberships", "cards", "pins")]


def exercise(browser, work):
    previous, current = work / "previous", work / "current"
    users = seed(previous, work / "seed", work)
    with server(previous, work) as origin:
        address = urlsplit(origin).netloc
        pages = {}
        for name in ("Jules", "Lee"):
            pages[name] = browser.new_context(base_url=origin).new_page()
            sign_in(pages[name], users[name])
        for title in ("Tide", "Signal"):
            act(pages, "pin", "Jules", title)
        old_tab = pages["Jules"]
        check_list(old_tab, "Tide", "Signal")
        path = old_tab.get_by_role("link", name="Signal", exact=True).get_attribute("href")

    original = records(work)
    for _ in range(2):
        subprocess.run([current, "migrate"], cwd=work, env={}, check=True)
        require(records(work) == original, "migration changed saved records")

    with server(current, work, address):
        new_tab = old_tab.context.new_page()
        visit(new_tab, "/pins")
        check_list(new_tab, "Tide", "Signal")
        rename(pages["Lee"], path, FIRST)
        check_list(new_tab, "Tide", FIRST)
        check_list(old_tab, "Tide", "Signal")
        visit(old_tab, "/pins")
        check_list(old_tab, "Tide", FIRST)
        # Put the next check on the far side of the rollback and the unpin.
        pending = Delivery(new_tab, NOTICE)
        try:
            pending.wait()
        except RuntimeError:
            # A page that waits to be told makes no timed check. Hold the
            # one it makes when this server goes away instead.
            print("no timed check while connected, holding the next one", flush=True)
        print("upgrade: same data, new tab updated, old tab needed a fresh read", flush=True)

    with server(previous, work, address):
        # Keep the schema. Can an old server still read and change the new data?
        visit(old_tab, "/pins")
        check_list(old_tab, "Tide", FIRST)
        submit(old_tab, f"Unpin {FIRST}", "/pins")
        expect(old_tab.locator("h2 a")).to_have_text(["Tide"])
        pending.wait()
        with new_tab.expect_response(lambda r: urlsplit(r.url).path == NOTICE) as result:
            pending.route.continue_()
        require(result.value.status == 404, "old build unexpectedly understood the new check")
        check_list(new_tab, "Tide", None)
        expect(new_tab.locator("[data-pins-version]")).to_have_count(0)
        print("rollback: older server read the rename and both tabs saw its unpin", flush=True)

    with server(current, work, address):
        visit(new_tab, "/pins")
        check_list(new_tab, "Tide", None)
        visit(new_tab, path)
        expect(new_tab.locator("article h1")).to_have_text(FIRST)
        print("restart: the newer server kept both writes", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path, help="clean Board directory at 5a639c1")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        build(args.previous, work / "previous")
        build(BOARD, work / "current")
        build(BOARD, work / "seed", PINS / "seed.go")
        browser = launch(playwright)
        exercise(browser, work)
        browser.close()


if __name__ == "__main__":
    main()
