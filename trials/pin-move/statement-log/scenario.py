"""One fixed scenario for comparing the statement log at two Tram pins. No browser.

Run from the test-track root: python -m ... is not needed, run it as a file with that root on sys.path:
    PYTHONPATH=. "$PY" /home/user/pinmove/s1/log/out/scenario.py <app folder> <work folder> <log out>

It builds the app with the log (counted_build from trials/quiet/measure.py), seeds a fresh SQLite
database with trials/pins/scenario.json, starts one server process with QUIET_SQL_LOG set, and as
Jules: GET /sessions, POST /sessions, GET /pins, GET /cards, POST the "Pin Tide" form, GET /pins.
Then it stops the server and copies the log out.
"""

import html
import re
import shutil
import sys
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path

from trials.pins.replay import HERE as PINS, build, require, seed, server
from trials.quiet.measure import counted_build


def form_for(page, button):
    """The action and fields of the form whose submit button reads button."""
    for match in re.finditer(r"<form\b(.*?)>(.*?)</form>", page, re.S):
        attrs, body = match.groups()
        for tag, text in re.findall(r"(<button[^>]*>)\s*(.*?)\s*</button>", body, re.S):
            label = re.search(r'aria-label="([^"]*)"', tag)
            if (html.unescape(label[1]) if label else text) != button:
                continue
            action = html.unescape(re.search(r'action="([^"]*)"', attrs)[1])
            fields = {html.unescape(name): html.unescape(value) for name, value in
                      re.findall(r'<input[^>]*name="([^"]*)"[^>]*value="([^"]*)"', body)}
            pressed = re.search(r'name="([^"]*)"[^>]*value="([^"]*)"', tag)
            if pressed:
                fields[html.unescape(pressed[1])] = html.unescape(pressed[2])
            return action, fields
    raise RuntimeError(f"no form with a {button!r} button")


def main():
    app, work, out = (Path(arg).resolve() for arg in sys.argv[1:4])
    work.mkdir(parents=True)
    print("Built over", counted_build(app, work / "server", work), flush=True)
    build(app, work / "seed", PINS / "seed.go")
    database = work / "db"
    database.mkdir()
    users = seed(work / "server", work / "seed", database)
    log = work / "statements.tsv"
    log.touch()
    jar = CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))

    def get(origin, path):
        with opener.open(origin + path, timeout=10) as reply:
            require(reply.status == 200, f"GET {path}: {reply.status}")
            print(f"GET {path} -> {reply.status} {reply.url[len(origin):]}", flush=True)
            return reply.read().decode()

    def post(origin, path, fields):
        data = urllib.parse.urlencode(fields).encode()
        with opener.open(urllib.request.Request(origin + path, data=data, method="POST"), timeout=10) as reply:
            require(reply.status == 200, f"POST {path}: {reply.status}")
            print(f"POST {path} -> {reply.status} {reply.url[len(origin):]}", flush=True)
            return reply.read().decode()

    with server(work / "server", database, QUIET_SQL_LOG=str(log)) as origin:
        page = get(origin, "/sessions")
        action, fields = form_for(page, "Sign in")
        fields.update(email=users["Jules"]["Email"], password=users["Jules"]["Password"])
        page = post(origin, action, fields)
        require(users["Jules"]["Email"] in page, "not signed in")
        get(origin, "/pins")
        page = get(origin, "/cards")
        action, fields = form_for(page, "Pin Tide")
        post(origin, action, fields)
        page = get(origin, "/pins")
        require(">Tide<" in page, "Tide is not on the list")
    shutil.copy(log, out)
    print("lines in log:", len(log.read_text().splitlines()), flush=True)


if __name__ == "__main__":
    main()
