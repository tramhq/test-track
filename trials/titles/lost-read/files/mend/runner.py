"""Repeat the replay's three delayed cases. Run with the clone's root as the working directory.

Imports trials.titles.replay from the working directory unchanged. Builds once, then each round
launches a browser and runs "both", "revoked", "frozen" in the hosted order, each in a new work
folder. Beside the replay, a separate CDP session and a driver listener on each reader page count
/pins responses; neither changes what the replay does or requires.
"""

import argparse
import json
import os
import sys
import time
import traceback
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, os.getcwd())
from playwright.sync_api import sync_playwright  # noqa: E402

import trials.titles.replay as replay  # noqa: E402

RECORD = {}
original_delayed = replay.delayed


def counting_delayed(readers, editor, path, mode):
    for name, page in readers.items():
        counts = RECORD.setdefault(name, {"cdp_pins_200": 0, "cdp_pins_sent": 0, "driver_pins": 0})
        cdp = page.context.new_cdp_session(page)

        def sent(event, counts=counts):
            if urlsplit(event["request"]["url"]).path == "/pins":
                counts["cdp_pins_sent"] += 1

        def received(event, counts=counts):
            if urlsplit(event["response"]["url"]).path == "/pins" and event["response"]["status"] == 200:
                counts["cdp_pins_200"] += 1

        cdp.on("Network.requestWillBeSent", sent)
        cdp.on("Network.responseReceived", received)
        cdp.send("Network.enable")
        page.on("response", lambda r, counts=counts: urlsplit(r.url).path == "/pins"
                and counts.__setitem__("driver_pins", counts["driver_pins"] + 1))
    return original_delayed(readers, editor, path, mode)


replay.delayed = counting_delayed


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rounds", type=int, required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    base = out / "work"
    base.mkdir(exist_ok=True)
    replay.build(replay.BOARD, base / "server")
    replay.build(replay.BOARD, base / "seed", replay.PINS / "seed.go")
    results = (out / "results.jsonl").open("a")
    with sync_playwright() as playwright:
        for round_ in range(1, args.rounds + 1):
            browser = replay.launch(playwright)
            for mode in ("both", "revoked", "frozen"):
                work = base / f"{round_}-{mode}"
                work.mkdir()
                (work / "server").symlink_to(base / "server")
                (work / "seed").symlink_to(base / "seed")
                RECORD.clear()
                start = time.monotonic()
                error = None
                try:
                    replay.exercise(browser, work, mode)
                except Exception as exc:  # record and go on
                    error = f"{type(exc).__name__}: {exc}".splitlines()[0]
                    (out / f"stop-{round_}-{mode}.txt").write_text(traceback.format_exc())
                results.write(json.dumps(dict(round=round_, mode=mode, seconds=round(time.monotonic() - start, 3),
                                              error=error, record=RECORD)) + "\n")
                results.flush()
                for item in sorted(work.rglob("*"), reverse=True):
                    item.unlink() if not item.is_dir() or item.is_symlink() else item.rmdir()
                work.rmdir()
            browser.close()


if __name__ == "__main__":
    main()
