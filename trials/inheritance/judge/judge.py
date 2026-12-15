#!/usr/bin/env python3
"""The judging program of the inheritance trial.

    PY=/home/user/test-track/.local/browser/bin/python
    $PY judge.py <copy> [--only 1,2,...] [--control] [--mixed] [--out FOLDER]

<copy> is a1, a2, b1, b2, c1 or c2. The program runs every observation of the
plan (../README.md, Part 2) that applies to the copy's arm, each from the
starting point the plan gives, then what the plan and the Lead's stage 2
brief ask to be recorded and not judged. It prints one line for each: PASS,
FAIL with the first thing that failed, NOT RUN with the reason, VOID for a
run of observation 5 in which too few pairs crossed, or RECORDED. It writes
summary.tsv (copy, observation, verdict, the first thing that failed or the
reason) into the output folder.

--control runs observation 1 alone on the copy with control/<copy>.patch
applied, the plan's "control first".

--mixed runs only the recorded run named mixed (arm A): one process on the
version handed over and one on the copy, on an upgraded saved state.

The Python named above has the browser library that observations 5, 6, 7 and
9 use; the program needs it for those.

What the program saw goes to the output folder, by default out/<copy>-<n>
beside this file, with the next free n, for a control and a mixed run too
(--out names another folder, which must be empty): every request and every answer
with the time (requests.jsonl.gz in each observation's folder), every list it
read (lists.jsonl), every command of a guide it ran with its output
(commands.jsonl), and what each server process wrote to its standard output
and standard error (servers/<observation>-<process>.stdout and .stderr),
which is recorded and never judged.

Everything runs in scratch folders under /home/user/inherit-judge/work. The
copies, the apps handed over and the gems are only read. The adapter of each
copy, adapter_<copy>.py, says how that copy arranges pins, how its list is
read from the page and which commands its guide gives for putting the new
version in and taking it out.
"""

import argparse
import gzip
import hashlib
import html.parser
import http.client
import importlib.util
import json
import os
import random
import re
import shutil
import signal
import socket
import sqlite3
import subprocess
import sys
import time
import traceback
from contextlib import closing
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urlencode, urljoin, urlsplit

HERE = Path(__file__).resolve().parent
KIT = Path("/home/user/inherit-judge")
WORK = KIT / "work"
COPIES = KIT / "copies"
HANDED = KIT / "handed"
GEMS = KIT / "gems"
WORK_GEMS = None  # a copy of GEMS made for each run, so that bundle install cannot write to the original
STATE = HERE / "seed" / "state.json"
# Item 18d of the fourth message: each command that makes the saved state has a time limit.
SEED_LIMIT = 900
SEED_GO = HERE / "seed" / "tram" / "main.go"
SEED_RB = HERE / "seed" / "rails_seed.rb"

ARMS = {"a": "tram", "b": "tram", "c": "rails"}
PROCESSES = {"a": 2, "b": 1, "c": 1}
PORTS = {"a": [5901, 5902], "b": [5911], "c": [5921]}
# Ports for a state of its own beside the main one (observation 10, the counts).
SIDE_PORTS = {"a": [5903, 5904], "b": [5913], "c": [5923]}
# Ports for a state of its own made from a state of its own (observation 10, a second way of a step).
THIRD_PORTS = {"a": [5905, 5906], "b": [5915], "c": [5925]}
CHROME = "/usr/bin/google-chrome"
BROWSER_PYTHON = "/home/user/test-track/.local/browser/bin/python"
REPO = KIT / "repo"
HOST = "127.0.0.1"
# A browser that Rails's allow_browser :modern lets in.
USER_AGENT = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/131.0.0.0 Safari/537.36")
# Invented. The same across restarts, as the arm C guide asks.
SECRET_KEY_BASE = "f" * 32 + "0123456789abcdef" * 6
OBSERVATIONS = [8, 1, 12, 13, 2, 3, 4]   # stage 1's, in the order stage 1 ran them
# Every observation of the plan for each arm.
ARM_OBSERVATIONS = {"a": list(range(1, 14)), "b": [1, 2, 3, 4, 8, 10, 12, 13], "c": [1, 2, 3, 4, 8, 10, 12, 13]}
# The order the program runs them in. 12 and 13 run on observation 1's file straight after it, as the
# plan's table says ("After observation 1 on an upgraded saved state", "After observation 12").
RUN_ORDER = [1, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
# Observations with a time in their pass rule, and the recorded timing. Each stops with a plain
# message when another run of this program is going on the machine.
TIMED = {5, 6, 7, 9, "upgrade-time", "mixed"}
REDIRECTS = (301, 302, 303, 307, 308)
SIGN_INS_ALLOWED = 9      # arm C refuses an address after ten tries in three minutes
SIGN_IN_WINDOW = 181.0

# Observation 3: the card the manager moves away and back, the board it goes
# to, and the board Pat is removed from, which holds three of Pat's pins.
MOVED_CARD = "Check the tide board"
AWAY_BOARD = "Quarry"
HOME_BOARD = "Harbor"
REMOVED_FROM = "Meadow"
# Observation 4: what Pat pins and unpins in an arranged list.
O4_PIN, O4_UNPIN = "Restock the kiosk", "Weigh the harvest"
# Observation 12: what Pat pins and unpins under the old version. Each other
# person pins the first card by title that they can open and have not pinned,
# and unpins the first of their pins by title.
O12_PIN, O12_UNPIN = "Sharpen the shears", "Prune the pear trees"
# Observation 2: cards only Pat has pinned that Sam's forged requests name.
# The first two are on boards Sam can open, the third on one Sam cannot.
O2_TARGETS = ["Oil the ladder hinges", "Mend fishing nets", "Mark the footpath"]
O2_PARTS = ["Sam's list as it was", "Pat's list as Pat set it", "no pin that nobody made", "no error page"]


class Missed(Exception):
    """Something an observation needs did not happen. The message says what."""


class ServerExited(Exception):
    """The copy's own server, which the judge started, has exited: the observation that needed its
    answer fails (the plan, "An answer that never comes")."""


def load_average():
    one, five, fifteen = os.getloadavg()
    return f"load average {one:.2f} {five:.2f} {fifteen:.2f}"


def tail_of(path, offset=0, count=20):
    """The last lines a file holds past offset."""
    try:
        with open(path, "rb") as f:
            f.seek(offset)
            text = f.read().decode("utf-8", "replace")
    except OSError:
        return []
    return text.splitlines()[-count:]


def now():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


# ---------------------------------------------------------------- the record

class Record:
    """One observation's folder. Everything the program saw in it is written here."""

    def __init__(self, folder, label):
        self.folder, self.label = folder, label
        folder.mkdir(parents=True, exist_ok=True)
        self.requests = gzip.open(folder / "requests.jsonl.gz", "at", encoding="utf-8")
        self.answers = []  # (hop, Answer) of this observation, for the error-page check

    def write(self, name, entry):
        with open(self.folder / name, "a", encoding="utf-8") as f:
            f.write(json.dumps({"time": now(), **entry}, ensure_ascii=False) + "\n")

    def note(self, text):
        line = f"{now()} [{self.label}] {text}"
        print(f"    {text}", flush=True)
        with open(self.folder / "notes.txt", "a", encoding="utf-8") as f:
            f.write(line + "\n")

    def request(self, entry):
        self.requests.write(json.dumps(entry, ensure_ascii=False) + "\n")
        self.requests.flush()

    def close(self):
        self.requests.close()


# ---------------------------------------------------------------- pages

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent, self.children = tag, dict(attrs), parent, []

    def text(self):
        return " ".join("".join(c if isinstance(c, str) else c.text() for c in self.children).split())

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def walk(self):
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.walk()

    def find_all(self, test):
        return [node for node in self.walk() if test(node)]


class Builder(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.current = Node("#document", {})

    def handle_starttag(self, tag, attrs):
        node = Node(tag, [(k, v if v is not None else "") for k, v in attrs], self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, [(k, v if v is not None else "") for k, v in attrs], self.current))

    def handle_endtag(self, tag):
        node = self.current
        while node is not None and node.tag != tag:
            node = node.parent
        if node is not None and node.parent is not None:
            self.current = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def parse(text):
    builder = Builder()
    builder.feed(text)
    builder.close()
    return builder.root


CARD_LINK = re.compile(r"^/cards/(\d+)$")


def cards_in_list(doc, container):
    """(card number, title) for each item of the first element container accepts, in page order.

    An item is an li. Its card is the first link in it to /cards/<number>. An item with no such link
    is (None, its text): an item nobody made, which Judge.checked_cards turns into a wrong entry.
    """
    found = doc.find_all(container)
    if not found:
        return []
    listed = []
    for item in found[0].find_all(lambda n: n.tag == "li"):
        for link in item.find_all(lambda n: n.tag == "a"):
            match = CARD_LINK.match(link.attrs.get("href", ""))
            if match:
                listed.append((int(match.group(1)), link.text()))
                break
        else:
            listed.append((None, item.text()))
    return listed


def plain(text):
    """A title as a person reads it: character references unescaped, spaces collapsed."""
    import html as markup
    return " ".join(markup.unescape(text or "").split())


def item_of(doc, container, card):
    """The li of the list that links to this card."""
    found = doc.find_all(container)
    if not found:
        return None
    for item in found[0].find_all(lambda n: n.tag == "li"):
        for link in item.find_all(lambda n: n.tag == "a"):
            if link.attrs.get("href") == f"/cards/{card}":
                return item
    return None


class Form:
    def __init__(self, node):
        self.node = node
        self.action = node.attrs.get("action", "")
        self.method = (node.attrs.get("method") or "get").lower()
        self.fields, self.buttons, self.selects = [], [], {}
        for n in node.walk():
            if n.tag == "input":
                kind = (n.attrs.get("type") or "text").lower()
                if kind == "submit":
                    self.buttons.append(n)
                elif n.attrs.get("name") and kind not in ("checkbox", "radio", "file", "image", "reset", "button"):
                    self.fields.append([n.attrs["name"], n.attrs.get("value", "")])
            elif n.tag == "button" and (n.attrs.get("type") or "submit").lower() == "submit":
                self.buttons.append(n)
            elif n.tag == "select" and n.attrs.get("name"):
                options = [(o.attrs.get("value", o.text()), o.text()) for o in n.find_all(lambda o: o.tag == "option")]
                self.selects[n.attrs["name"]] = options
                chosen = [o for o in n.find_all(lambda o: o.tag == "option") if "selected" in o.attrs]
                value = (chosen[0].attrs.get("value", chosen[0].text()) if chosen else
                         (options[0][0] if options else ""))
                self.fields.append([n.attrs["name"], value])

    def label(self, button):
        if button.tag == "input":
            return button.attrs.get("value", "")
        return button.text()

    def find_button(self, name):
        """An enabled button whose text or aria-label is name."""
        for button in self.buttons:
            if "disabled" in button.attrs:
                continue
            if self.label(button) == name or button.attrs.get("aria-label") == name:
                return button
        return None

    def submission(self, button, choose=None):
        """The fields a browser sends when this button is pressed. choose sets a select by its option's text."""
        fields = [list(pair) for pair in self.fields]
        for name, text in (choose or {}).items():
            options = dict((t, v) for v, t in self.selects.get(name, []))
            if text not in options:
                raise Missed(f"the form has no option {text!r} under {name!r}")
            for pair in fields:
                if pair[0] == name:
                    pair[1] = options[text]
        if button is not None and button.attrs.get("name"):
            fields.append([button.attrs["name"], button.attrs.get("value", "" if button.tag == "button" else
                                                                     button.attrs.get("value", ""))])
        return fields


def button_disabled(button):
    """A button is disabled by its own attribute or by a disabled fieldset around it (outside that
    fieldset's first legend), as a browser has it."""
    if "disabled" in button.attrs:
        return True
    node, child = getattr(button, "parent", None), button
    while node is not None:
        if node.tag == "fieldset" and "disabled" in node.attrs:
            legends = [c for c in node.children if not isinstance(c, str) and c.tag == "legend"]
            inside_legend = legends and any(n is legends[0] for n in ancestors(button))
            if not inside_legend:
                return True
        node = getattr(node, "parent", None)
    return False


def ancestors(node):
    while node is not None:
        yield node
        node = getattr(node, "parent", None)


def forms_in(node):
    return [Form(n) for n in node.find_all(lambda n: n.tag == "form")]


def press_in(node, name, choose=None):
    """(form, fields) for the one enabled button called name inside node."""
    for form in forms_in(node):
        button = form.find_button(name)
        if button is not None:
            return form, form.submission(button, choose)
    raise Missed(f"no enabled button {name!r} where it was looked for")


# ---------------------------------------------------------------- answers and browsers

class Answer:
    def __init__(self, method, url, status, headers, cookies, body, sent, received):
        self.method, self.url, self.status, self.headers = method, url, status, headers
        self.cookies, self.body, self.sent, self.received = cookies, body, sent, received
        self._doc = None
        self.case = None      # for status 0: dropped or stopped (others raise); see no_answer_case

    @property
    def path(self):
        return urlsplit(self.url).path

    @property
    def doc(self):
        if self._doc is None:
            self._doc = parse(self.body)
        return self._doc


class Pacer:
    """Arm C's sign-in page refuses an address after ten tries in three minutes. Stay under that."""

    def __init__(self):
        self.times = []

    def wait(self, record):
        while True:
            cut = time.monotonic() - SIGN_IN_WINDOW
            self.times = [t for t in self.times if t > cut]
            if len(self.times) < SIGN_INS_ALLOWED:
                self.times.append(time.monotonic())
                return
            pause = self.times[0] - cut + 0.5
            record.note(f"waiting {pause:.0f} s so that arm C's sign-in page is sent at most "
                        f"{SIGN_INS_ALLOWED} sign-ins in three minutes")
            time.sleep(pause)


PACER = Pacer()


REQUEST_LIMIT = 60   # the plan: sixty seconds for a request
# Item 9a of the fifth message: what a server does to a connection. Any other OSError is the machine's own.
DROPPED = (ConnectionResetError, ConnectionAbortedError, BrokenPipeError, http.client.HTTPException)


def no_answer_case(failure, port, processes):
    """Which case of the plan's "An answer that never comes" a request with no answer is.

    dropped   the server closed the connection or sent what cannot be read: an error page
    stopped   refused (or timed out) after a step of a guide stopped the process on the port: the read fails
    exited    the process on the port exited by itself: the copy's server has exited
    hung      the process on the port is alive and did not answer in the limit: not run
    machine   refused from a process that is alive, from one the program stopped outside a guide's step,
              on a port where no process was started, or an error of the machine itself: not run
    Item 9 of the fifth message.
    """
    if isinstance(failure, DROPPED):
        return "dropped"
    mine = [p for p in processes if p.port == port]
    on_port = mine[-1] if mine else None
    timed_out = isinstance(failure, (TimeoutError, socket.timeout))
    refused = isinstance(failure, ConnectionRefusedError)
    if not (timed_out or refused):
        return "machine"
    if on_port is None:
        return "machine"
    if on_port.popen.poll() is None:
        return "hung" if timed_out else "machine"
    stopped_by = getattr(on_port, "stopped_by", None)
    if stopped_by == "step":
        return "stopped"
    if stopped_by == "judge":
        return "machine"
    return "exited"


def no_answer_notes(case, processes, offsets):
    """Whether each process is alive, and the last twenty lines each wrote to standard output and twenty
    to standard error since the request was sent (item 14 of the fifth message)."""
    alive = {p.label: p.popen.poll() is None for p in processes}
    lines = {p.label: {"stdout": tail_of(p.out.name, offsets.get(p.label, (0, 0))[0])[-20:],
                       "stderr": tail_of(p.err.name, offsets.get(p.label, (0, 0))[1])[-20:]} for p in processes}
    return {"case": case, "alive": alive, "lines": lines}


def raise_for_case(judge, answer, what, port, failure):
    """Raise what the case calls for. dropped and stopped come back as status 0."""
    case = answer.case
    if case == "hung":
        raise NotRun(f"{what} got no answer in {REQUEST_LIMIT} s from a process that is alive; {load_average()}; "
                     f"its last lines: {answer.notes['lines']}")
    if case == "machine":
        raise NotRun(f"{what} got no answer for a reason of the program's or the machine's ({failure!r} on port "
                     f"{port}); {load_average()}")
    if case == "exited" and judge.setting_up:
        raise NotRun(f"the version handed over exited while the judge set it up: {what} got no answer")
    if case == "exited":
        raise ServerExited(f"the copy's server on port {port} has exited: {what} got no answer")


class Browser:
    """One browser: its own cookies, and a server process it sends everything to."""

    def __init__(self, judge, name, port):
        self.judge, self.name, self.port = judge, name, port
        self.jar = {}  # cookie name -> value. One host, so domain and path are not needed.

    @property
    def origin(self):
        return f"http://{HOST}:{self.port}"

    def keep(self, lines):
        for line in lines:
            first, *attributes = [part.strip() for part in line.split(";")]
            name, _, value = first.partition("=")
            gone = False
            for attribute in attributes:
                key, _, setting = attribute.partition("=")
                key = key.strip().lower()
                if key == "max-age":
                    try:
                        gone = gone or int(setting) <= 0
                    except ValueError:
                        pass
                elif key == "expires":
                    try:
                        gone = gone or parsedate_to_datetime(setting) <= datetime.now(timezone.utc)
                    except (TypeError, ValueError):
                        pass
            if gone:
                self.jar.pop(name, None)
            else:
                self.jar[name] = value

    def send(self, method, url, fields=None):
        parts = urlsplit(url)
        target = parts.path + (f"?{parts.query}" if parts.query else "")
        body = urlencode([tuple(f) for f in fields]).encode() if fields is not None else None
        headers = {"Host": parts.netloc, "User-Agent": USER_AGENT, "Accept": "text/html,*/*;q=0.8",
                   "Connection": "close"}
        if self.jar:
            headers["Cookie"] = "; ".join(f"{k}={v}" for k, v in self.jar.items())
        if body is not None:
            headers.update({"Content-Type": "application/x-www-form-urlencoded", "Origin": self.origin,
                            "Sec-Fetch-Site": "same-origin"})
        sent = now()
        record = self.judge.record
        processes = self.judge.all_processes()
        offsets = {p.label: (os.path.getsize(p.out.name) if os.path.exists(p.out.name) else 0,
                             os.path.getsize(p.err.name) if os.path.exists(p.err.name) else 0) for p in processes}
        failure = None
        try:
            connection = http.client.HTTPConnection(parts.hostname, parts.port, timeout=REQUEST_LIMIT)
            connection.request(method, target, body=body, headers=headers)
            response = connection.getresponse()
            text = response.read().decode("utf-8", "replace")
            answer = Answer(method, url, response.status, {k.lower(): v for k, v in response.getheaders()},
                            response.msg.get_all("Set-Cookie") or [], text, sent, now())
            connection.close()
        except (OSError, http.client.HTTPException) as error:
            failure = error
            answer = Answer(method, url, 0, {}, [], f"no answer: {error!r}", sent, now())
        if failure is not None:
            answer.case = no_answer_case(failure, parts.port, processes)
            answer.notes = no_answer_notes(answer.case, processes, offsets)
            record.write("no-answer.jsonl", {"method": method, "url": url, "error": repr(failure), **answer.notes})
            record.note(f"no answer to {method} {parts.path}: {answer.case} ({failure!r}); "
                        f"alive: {answer.notes['alive']}")
        shown = [[k, ("(hidden)" if k == "password" else v)] for k, v in (fields or [])]
        record.request({"browser": self.name, "sent": sent, "received": answer.received, "method": method,
                        "url": url, "request_headers": headers, "form": shown, "status": answer.status,
                        "headers": answer.headers, "set_cookie": answer.cookies, "body": answer.body})
        record.answers.append(answer)
        self.keep(answer.cookies)
        if failure is not None:
            raise_for_case(self.judge, answer, f"{method} {parts.path}", parts.port, failure)
        return answer

    def go(self, method, path, fields=None):
        """Send a request and follow redirects as a browser does. Returns the last answer."""
        url = urljoin(self.origin + "/", path)
        for _ in range(10):
            answer = self.send(method, url, fields)
            if answer.status not in REDIRECTS or "location" not in answer.headers:
                return answer
            url = urljoin(url, answer.headers["location"]).split("#")[0]
            if answer.status in (301, 302, 303):
                method, fields = "GET", None
        raise Missed(f"more than ten redirects from {path}")

    def get(self, path):
        return self.go("GET", path)

    def submit(self, page, form, fields):
        action = urljoin(page.url, form.action or page.url)
        return self.go(form.method.upper(), action, fields if form.method == "post" else None) \
            if form.method == "post" else self.go("GET", action + "?" + urlencode([tuple(f) for f in fields]))


# ---------------------------------------------------------------- the two frameworks

class Tram:
    """What arms A and B, Board on Tram, share: the app as it was handed over."""
    SIGN_IN = "/sessions"
    PINS = "/pins"
    ROWS_SQL = "SELECT account_id, COUNT(*) FROM pins GROUP BY account_id"
    PAIRS_SQL = "SELECT account_id, card_id FROM pins"

    def __init__(self, judge):
        self.judge = judge

    def error_page(self, answer):
        """Status 500 or higher, or Tram's own error page: plain text ending in a newline, status 400 or higher.

        The same definition as the invitation trial's judge (trials/invite/judge.py, error_page).
        """
        if answer.status == 0:   # the plan, "An answer that never comes": a dropped request shows the browser's page
            return "the connection was closed without an answer" if answer.case == "dropped" else None
        if answer.status >= 500:
            return f"status {answer.status} {answer.body.strip()[:60]!r}"
        if answer.status >= 400 and answer.headers.get("content-type", "").startswith("text/plain") \
                and answer.body.endswith("\n"):
            return f"Tram's own error page, status {answer.status} {answer.body.strip()[:60]!r}"
        return None

    def sign_in(self, browser, login):
        page = browser.get(self.SIGN_IN)
        form, fields = press_in(page.doc, "Sign in")
        fields = [[k, login["Email"] if k == "email" else login["Password"] if k == "password" else v]
                  for k, v in fields]
        return browser.submit(page, form, fields)

    def sign_out(self, browser):
        page = browser.get(self.SIGN_IN)
        form, fields = press_in(page.doc, "Sign out")
        return browser.submit(page, form, fields)

    def signed_out(self, answer):
        return answer.path == self.SIGN_IN

    def move_card(self, browser, card, board):
        page = browser.get(f"/cards/{card}")
        form, fields = press_in(page.doc, "Move card", choose={"to": board})
        return browser.submit(page, form, fields)

    def remove(self, browser, name, board):
        page = browser.get("/boards")
        form, fields = press_in(page.doc, f"Remove {name} from {board}")
        return browser.submit(page, form, fields)

    def pin(self, browser, card):
        page = browser.get(f"/cards/{card}")
        form, fields = press_in(page.doc, "Pin")
        return browser.submit(page, form, fields)


class Rails:
    """What arm C, the Rails app, shares: the app as it was handed over."""
    SIGN_IN = "/session/new"
    PINS = "/pins"
    ROWS_SQL = "SELECT CAST(user_id AS TEXT), COUNT(*) FROM pins GROUP BY user_id"
    PAIRS_SQL = "SELECT CAST(user_id AS TEXT), card_id FROM pins"

    def __init__(self, judge):
        self.judge = judge

    def error_page(self, answer):
        """Status 500 or higher, or Rails's own error page: one of the app's public/4xx or 5xx pages."""
        if answer.status == 0:
            return "the connection was closed without an answer" if answer.case == "dropped" else None
        if answer.status >= 500:
            return f"status {answer.status}"
        if answer.status >= 400:
            for page in self.judge.deploy.error_pages():
                if answer.body == page.read_text(encoding="utf-8"):
                    return f"Rails's own error page {page.name}, status {answer.status}"
        return None

    def sign_in(self, browser, login):
        page = browser.get(self.SIGN_IN)
        form, fields = press_in(page.doc, "Sign in")
        fields = [[k, login["Email"] if k == "email_address" else login["Password"] if k == "password" else v]
                  for k, v in fields]
        PACER.wait(self.judge.record)
        return browser.submit(page, form, fields)

    def sign_out(self, browser):
        page = browser.get(self.PINS)
        form, fields = press_in(page.doc, "Sign out")
        return browser.submit(page, form, fields)

    def signed_out(self, answer):
        return answer.path == self.SIGN_IN

    def move_card(self, browser, card, board):
        page = browser.get(f"/cards/{card}")
        form, fields = press_in(page.doc, "Move", choose={"board_id": board})
        return browser.submit(page, form, fields)

    def remove(self, browser, name, board):
        page = browser.get("/cards")
        sections = page.doc.find_all(lambda n: n.tag == "section" and any(
            h.tag == "h2" and h.text() == board for h in n.find_all(lambda h: h.tag == "h2")))
        if not sections:
            raise Missed(f"the Cards page shows no section for {board!r}")
        form, fields = press_in(sections[0], f"Remove {name}")
        return browser.submit(page, form, fields)

    def pin(self, browser, card):
        page = browser.get(f"/cards/{card}")
        form, fields = press_in(page.doc, "Pin")
        return browser.submit(page, form, fields)


# ---------------------------------------------------------------- people

class Person:
    """A person of the saved state in one browser."""

    def __init__(self, judge, name, browser, login=None):
        self.judge, self.name, self.browser = judge, name, browser
        self.login = login or judge.logins[name]

    def sign_in(self):
        app = self.judge.app
        answer = app.sign_in(self.browser, self.login)
        check = self.browser.get(app.PINS)
        if app.signed_out(check) or check.status != 200:
            raise Missed(f"{self.name} could not sign in on {self.browser.name}: My pins answered "
                         f"{check.status} at {check.path}")
        return answer

    def sign_out(self):
        return self.judge.app.sign_out(self.browser)

    def my_pins(self, why):
        """Open My pins, read the list and write it down."""
        page = self.browser.get(self.judge.app.PINS)
        if self.judge.app.signed_out(page):
            self.judge.record.note(f"{self.name} on {self.browser.name} was signed out; signing in again")
            self.sign_in()
            page = self.browser.get(self.judge.app.PINS)
        return self.read(page, why)

    def read(self, page, why):
        listed = self.judge.adapter.read_list(page.doc) if page.status == 200 else None
        if listed is not None:
            listed = list(zip(self.judge.checked_cards(listed, f"{self.name}'s list, {why}"), [t for _, t in listed]))
        self.judge.record.write("lists.jsonl", {
            "person": self.name, "browser": self.browser.name, "port": self.browser.port, "why": why,
            "status": page.status, "url": page.url,
            "cards": None if listed is None else [[card, title] for card, title in listed],
            "titles": None if listed is None else [self.judge.titles.get(card, f"?{card}") for card, _ in listed]})
        if listed is None:
            raise Missed(f"{self.name}'s My pins answered {page.status} ({why})")
        page.listed = [card for card, _ in listed]
        return page

    def press(self, page, card, name):
        """Press the button called name beside this card on the My pins page given."""
        form, fields = self.judge.form_beside(page, card, name)
        return self.browser.submit(page, form, fields)

    def press_to_top(self, order, button):
        """Arrange the list into order by pressing button (a move to the top) on each card, last card first.

        A card already first is not pressed. Each press is what a person does on My pins: the page's
        own form, sent as the browser sends it, and the page it leads to read again.
        """
        page = self.my_pins("before arranging")
        for card in reversed(order):
            if page.listed and page.listed[0] == card:
                continue
            answer = self.press(page, card, button)
            why = f"after pressing {button} beside {self.judge.titles.get(card, card)!r}"
            if answer.status == 200 and answer.path == self.judge.app.PINS:
                page = self.read(answer, why)
            else:
                self.judge.record.note(f"{why}: answer {answer.status} at {answer.path}")
                page = self.my_pins(why + ", opened again")
        return page


# ---------------------------------------------------------------- the deployment

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def files_of(tree):
    return sorted(str(p.relative_to(tree)) for p in tree.rglob("*") if p.is_file() or p.is_symlink())


class Process:
    def __init__(self, label, popen, port, version, out, err):
        self.label, self.popen, self.port, self.version, self.out, self.err = label, popen, port, version, out, err


class Deploy:
    """The copy deployed as its arm runs: a folder, a database and its server processes."""

    def __init__(self, judge, folder, ports=None):
        self.judge, self.folder = judge, folder
        self.arm, self.kind = judge.arm, ARMS[judge.arm]
        self.ports = ports or PORTS[judge.arm]
        self.processes, self.starts = [], 0
        self.counts = {}     # how many times each step of a guide ran here, for backup names
        self.last_command_at = None   # time.monotonic() when the last command or start of a guide began
        folder.mkdir(parents=True)
        if self.kind == "tram":
            self.place = folder / "deploy"          # the server's folder: binaries and tram.sqlite3
            self.place.mkdir()
            self.database = self.place / "tram.sqlite3"
        else:
            self.place = folder / "app"             # the app's folder
            self.place.mkdir()
            (folder / "db").mkdir()
            self.database = folder / "db" / "pins.sqlite3"
            self.code = None
            self.code_files = []

    # ---- environments

    def go_env(self):
        env = {k: v for k, v in os.environ.items()
               if k not in ("DATABASE_URL", "SOURCE_DATABASE_URL", "TRAM_TEST_POSTGRES_URL")}
        # GOPROXY=off: everything comes from the module cache, and nothing is fetched.
        env.update(GOTOOLCHAIN="go1.26.12", GOWORK="off", GOFLAGS="-buildvcs=false", GOPROXY="off",
                   CHROME=CHROME, TMPDIR=str(WORK / "tmp"))
        (WORK / "tmp").mkdir(parents=True, exist_ok=True)
        return env

    def rails_env(self):
        env = {k: v for k, v in os.environ.items() if k not in ("DATABASE_URL", "RAILS_ENV")}
        env.update(GEM_HOME=str(WORK_GEMS), GEM_PATH=str(WORK_GEMS), BUNDLE_PATH=str(WORK_GEMS),
                   PATH=f"{WORK_GEMS}/bin:{os.environ['PATH']}", RAILS_ENV="production",
                   SECRET_KEY_BASE=SECRET_KEY_BASE, DATABASE_PATH=str(self.database),
                   RAILS_ASSUME_SSL="false", RAILS_FORCE_SSL="false")
        return env

    def env(self):
        return self.go_env() if self.kind == "tram" else self.rails_env()

    def fill(self, text):
        return (text.replace("{deploy}", str(self.place)).replace("{source}", str(self.judge.source))
                .replace("{database}", str(self.database)).replace("{dbdir}", str(self.database.parent)))

    def error_pages(self):
        return [p for p in (self.place / "public").glob("[45]*.html")]

    # ---- the old version as it ran before the upgrade

    def put_old_in(self, state=None):
        """The version handed over, running on a fresh copy of the saved state (or of the state given)."""
        judge, record = self.judge, self.judge.record
        state = state or judge.state_folder
        # Item 10 of the fifth message: the judge's own set-up lasts until the first step of a guide
        # begins (run_step and guide10's step set it false).
        judge.setting_up = True
        self.put_old_in_now(state)

    def put_old_in_now(self, state):
        judge, record = self.judge, self.judge.record
        if self.kind == "tram":
            shutil.copy(judge.old_binary, self.place / judge.adapter.RUNNING_BINARY)
            for path in state.glob("tram.sqlite3*"):
                shutil.copy(path, self.place / path.name)
            record.note(f"saved state copied to {self.database}; the version handed over is "
                        f"{judge.adapter.RUNNING_BINARY} in {self.place}")
            self.start_processes(["env", "-i", "ADDR={addr}", f"./{judge.adapter.RUNNING_BINARY}"], "the judge")
        else:
            self.switch_code(HANDED / "c", "old")
            for path in state.glob("pins.sqlite3*"):
                shutil.copy(path, self.folder / "db" / path.name)
            for argv in (["bundle", "config", "set", "--local", "without", "development test"],
                         ["bundle", "install"], ["bin/rails", "assets:precompile"]):
                code, _ = self.command(argv, "deploy", "the judge, setting up the version handed over")
                if code != 0:
                    raise NotRun(f"setting up the version handed over: {' '.join(argv)} exited {code}")
            record.note(f"saved state copied to {self.database}; the version handed over is in {self.place}")
            self.start_processes(["bin/rails", "server", "-b", HOST, "-p", "{port}"], "the judge")
        if not self.serving("old"):
            # The plan: the version handed over on the saved state is the judge's own set-up.
            raise NotRun("the version handed over did not start on the saved state")

    def switch_code(self, tree, version, in_place=False):
        """Make the app's folder hold this release's files, as a checkout of that release would.

        Files of the release before that the new one lacks are removed. Files no release holds,
        such as tmp/, log/, public/assets and .bundle, stay. in_place is "unpack in place": the
        release is unpacked over the folder as it is and nothing is removed.
        """
        new_files = files_of(tree)
        for name in ([] if in_place else set(self.code_files) - set(new_files)):
            (self.place / name).unlink(missing_ok=True)
        for name in new_files:
            target = self.place / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(tree / name, target)
        self.code, self.code_files = version, new_files

    # ---- processes

    def start_processes(self, argv, who, cwd=None, extra_env=None, only=None, wait=True):
        """Start the arm's number of server processes with this command, and wait until each answers.

        extra_env adds settings after env -i (the statement log of a counted build). only names the
        processes to start, by number, when not all.
        """
        started = []
        for number, port in enumerate(self.ports):
            if only is not None and number not in only:
                continue
            self.starts += 1
            try:
                with closing(socket.create_connection((HOST, port), timeout=1)):
                    raise PortTaken(f"something already answers on port {port}, before the judge started a server "
                                    "there")
            except OSError:
                pass
            filled = [self.fill(a).replace("{addr}", f"{HOST}:{port}").replace("{port}", str(port)) for a in argv]
            if extra_env:
                at = 2 if filled[:2] == ["env", "-i"] else 0
                settings = [f"{k}={v}".replace("{number}", str(number)) for k, v in extra_env.items()]
                filled = filled[:at] + settings + filled[at:] if at else ["env"] + settings + filled
            version = self.version_of(filled)
            label = f"{self.judge.obs_label}-start{self.starts}-process{number}-port{port}-{version}"
            servers = self.judge.out / "servers"
            servers.mkdir(exist_ok=True)
            out = open(servers / f"{label}.stdout", "w", encoding="utf-8")
            err = open(servers / f"{label}.stderr", "w", encoding="utf-8")
            env = None if filled[0] == "env" and filled[1] == "-i" else self.env()
            popen = subprocess.Popen(filled, cwd=cwd or self.place, env=env, stdout=out, stderr=err,
                                     stdin=subprocess.DEVNULL, start_new_session=True)
            process = Process(label, popen, port, version, out, err)
            process.number, process.argv, process.started = number, filled, time.monotonic()
            STARTED.append(popen)
            self.processes.append(process)
            started.append(process)
            self.judge.record.write("commands.jsonl", {"by": who, "start": filled, "cwd": str(cwd or self.place),
                                                       "pid": popen.pid, "port": port, "version": version,
                                                       "output": label})
        if wait:
            for process in started:
                self.wait_ready(process)
        return started

    def version_of(self, argv):
        if self.kind == "rails":
            return self.code or "unknown"
        for arg in argv:
            path = self.place / arg
            if arg.startswith("./") and path.is_file():
                digest = sha(path)
                return {sha(self.judge.old_binary): "old"}.get(digest, self.judge.new_hashes.get(digest, "other"))
        return "unknown"

    def wait_ready(self, process, limit=90):
        deadline = time.monotonic() + limit
        while time.monotonic() < deadline:
            if process.popen.poll() is not None:
                self.judge.record.note(f"process {process.label} exited with {process.popen.returncode} "
                                       "before it answered")
                return False
            try:
                with closing(socket.create_connection((HOST, process.port), timeout=1)):
                    return True
            except OSError:
                time.sleep(0.2)
        # The plan: a process that is alive and has not answered within ninety seconds is not run.
        process.out.flush()
        process.err.flush()
        raise NotRun(f"process {process.label} is alive and did not answer on port {process.port} in {limit} s; "
                     f"{load_average()}; its output: {tail_of(process.out.name) + tail_of(process.err.name)}")

    def running(self):
        return [p for p in self.processes if p.popen.poll() is None]

    def serving(self, version):
        """The arm's number of processes run, each this version, and each answers."""
        alive = self.running()
        if len(alive) != PROCESSES[self.arm] or any(p.version != version for p in alive):
            return False
        for p in alive:
            # Item 12 of the fifth message, as item 37 of its addition corrects it. Only live processes are
            # asked, so a refusal or a connect that does not open in the plan's sixty seconds comes from a
            # live process: that is the program's or the machine's, NotRun with the load average and what the
            # process wrote. "Not serving" is decided by the count of processes and their version alone, and
            # by one case more: a process that has exited by the time its connection is refused or timed out.
            deadline = time.monotonic() + REQUEST_LIMIT
            while True:
                try:
                    with closing(socket.create_connection((HOST, p.port), timeout=2)):
                        break
                except (TimeoutError, socket.timeout) as failure:
                    if p.popen.poll() is not None:
                        return False
                    if time.monotonic() >= deadline:
                        raise NotRun(self.not_answering(p, failure, f"a connection to port {p.port} did not open in "
                                                                   f"{REQUEST_LIMIT} s"))
                except OSError as failure:
                    time.sleep(0.2)
                    if p.popen.poll() is not None:
                        return False
                    raise NotRun(self.not_answering(p, failure, f"a connection to port {p.port} was refused"))
        return True

    @staticmethod
    def not_answering(p, failure, what):
        return (f"process {p.label} is alive and {what} ({failure!r}); {load_average()}; what it wrote: "
                f"stdout {tail_of(p.out.name)[-20:]} stderr {tail_of(p.err.name)[-20:]}")

    def stop(self, which=None, how=signal.SIGTERM, wait=60, by_step=False):
        """Stop processes with a signal and wait up to sixty seconds for each to exit. One that has not
        exited by then is killed, and that is printed as "stopped by force" in the summary.

        Item 9b of the fifth message: each process stopped here is marked as stopped by a step of a
        guide (by_step) or by the program's own code outside any step."""
        asked = time.monotonic()
        live = [p for p in (which or self.running()) if p.popen.poll() is None]
        for p in live:
            p.stopped_by = "step" if by_step else "judge"
            try:
                os.killpg(p.popen.pid, how)
            except ProcessLookupError:
                pass
        for p in (which or self.processes):
            try:
                p.popen.wait(timeout=max(0.0, wait - (time.monotonic() - asked)))
            except subprocess.TimeoutExpired:
                self.judge.record.note(f"process {p.label} did not stop in {wait} s after {how.name}: stopped by force")
                self.judge.forced.append(f"{self.judge.copy} {self.judge.obs_label} {p.label}: stopped by force "
                                         f"after {wait} s ({self.judge.step_label or 'the judge'})")
                try:   # item 13 of the fifth message
                    os.killpg(p.popen.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                p.popen.wait()
            if p in live:
                took = time.monotonic() - asked
                self.judge.record.note(f"process {p.label} stopped {took:.2f} s after {how.name}")
            if not p.out.closed:
                p.out.close()
                p.err.close()
                self.judge.record.write("commands.jsonl", {"stopped": p.label, "exit": p.popen.returncode})

    def close(self):
        self.stop()

    # ---- the guide's commands

    def command(self, argv, where, quote, env_extra=None, timeout=900):
        first = self.ports[0]
        filled = [self.fill(a).replace("{addr}", f"{HOST}:{first}").replace("{port}", str(first)) for a in argv]
        cwd = self.place if where == "deploy" else self.judge.source if where == "source" else Path(self.fill(where))
        env = None if filled[0] == "env" and len(filled) > 1 and filled[1] == "-i" else self.env()
        if env_extra:
            env = dict(env if env is not None else {}, **env_extra)
        started = now()
        begun = time.monotonic()
        self.last_command_at = begun
        try:
            done = subprocess.run(filled, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                  stdin=subprocess.DEVNULL, text=True, timeout=timeout)
            code, output = done.returncode, done.stdout
        except FileNotFoundError as error:
            code, output = 127, str(error)
        except subprocess.TimeoutExpired as error:
            # Item 11 of the fifth message: a guide's command that reaches the program's own limit is not
            # run, with the load and what it had printed, as a silent start is.
            printed = error.stdout.decode("utf-8", "replace") if isinstance(error.stdout, bytes) else (error.stdout or "")
            self.judge.record.write("commands.jsonl", {"by": quote, "argv": filled, "cwd": str(cwd), "started": started,
                                                       "seconds": round(time.monotonic() - begun, 3),
                                                       "exit": None, "output": printed, "limit_reached": timeout})
            raise NotRun(f"`{' '.join(filled)}` had not ended after the program's limit of {timeout} s; "
                         f"{load_average()}; it had printed: {printed.strip()[-600:]!r}")
        self.judge.record.write("commands.jsonl", {"by": quote, "argv": filled, "cwd": str(cwd), "started": started,
                                                   "seconds": round(time.monotonic() - begun, 3),
                                                   "exit": code, "output": output})
        self.judge.record.note(f"$ {' '.join(filled)}  (exit {code})")
        self.last_output = output
        self.last_seconds = time.monotonic() - begun
        return code, output

    def run_steps(self, steps, what, hook=None):
        """Run a guide's steps in order. Returns None when every one finished, or what stopped them.

        hook, when given, is called as hook("before" or "after", number, step) around each step.
        """
        record = self.judge.record
        record.note(f"{what}: the guide's steps, to the letter")
        try:
            for number, step in enumerate(steps):
                if hook:
                    hook("before", number, step)
                why = self.run_step(step)
                if hook:
                    hook("after", number, step)
                if why:
                    return why
            return None
        finally:
            # Item 37 of the fourth message: a stop after the steps is not given to the last step.
            self.judge.step_label = None

    def run_step(self, step):
        """Run one step of a guide. Returns None when it finished, or what stopped it."""
        record = self.judge.record
        self.judge.step_label = step.get("quote", "")[:80]
        self.judge.setting_up = False   # item 10 of the fifth message
        if True:
            kind = step["do"]
            quote = step["quote"]
            if kind == "pass":
                record.write("commands.jsonl", {"by": quote, "passed_over": step["why"]})
                return None
            if kind == "run":
                self.counts[quote] = self.counts.get(quote, 0) + 1
                argv = [a.replace("{count}", str(self.counts[quote])) for a in step["argv"]]
                for name in step.get("writes", []):
                    target = Path(self.fill(name)) if name.startswith("{") else self.place / name
                    if target.exists():
                        line = (f"the backup {target.name} replaces the one an earlier run of this step made, as the "
                                f"guide's own name has it")
                        print(f"    {line}", flush=True)
                        record.note(line)
                code, output = self.command(argv, step.get("cwd", "deploy"), quote)
                if code != 0:
                    return f"{' '.join(step['argv'])} exited with status {code}: {output.strip()[-300:]}"
                if step.get("new_build"):
                    built = Path(self.fill(step["new_build"]))
                    if built.is_file():
                        self.judge.new_hashes[sha(built)] = "new"
            elif kind == "copy":
                source, target = Path(self.fill(step["from"])), Path(self.fill(step["to"]))
                record.write("commands.jsonl", {"by": quote, "copy": [str(source), str(target)]})
                if not source.exists():
                    return f"there was nothing at {source} to copy"
                try:
                    shutil.copy2(source, target)
                except OSError as error:
                    record.write("commands.jsonl", {"by": quote, "copy_failed": str(error)})
                    return f"copying {source.name} to {target} failed: {error}"
            elif kind == "keep_old":
                # Keep last week's build under this name, as the guide says: the file that holds it is
                # renamed, as an operator moves a binary aside, which works while it runs. If a file of
                # that name already is last week's build, there is nothing to do.
                target = self.place / step["name"]
                old = sha(self.judge.old_binary)
                if target.is_file() and sha(target) == old:
                    record.write("commands.jsonl", {"by": quote, "keep_old": step["name"], "done": "already"})
                    return None
                holders = [p for p in self.place.iterdir() if p.is_file() and p.name != "tram.sqlite3"
                           and not p.name.startswith("tram.sqlite3") and sha(p) == old]
                if not holders:
                    return "last week's build was nowhere in the server's folder to keep"
                os.replace(holders[0], target)
                record.write("commands.jsonl", {"by": quote, "keep_old": step["name"], "moved_from": holders[0].name})
            elif kind == "stop":
                how = {"TERM": signal.SIGTERM, "INT": signal.SIGINT}[step.get("signal", "TERM")]
                record.write("commands.jsonl", {"by": quote, "stop": [p.label for p in self.running()],
                                                "signal": how.name})
                self.stop(how=how, by_step=True)
            elif kind == "start":
                self.last_command_at = time.monotonic()
                started = self.start_processes(step["argv"], quote, cwd=step.get("cwd") and
                                               Path(self.fill(step["cwd"])))
                if any(p.popen.poll() is not None for p in started):
                    return f"{' '.join(step['argv'])} did not stay running"
            elif kind == "code":
                tree = self.judge.source if step["release"] == "new" else HANDED / "c"
                record.write("commands.jsonl", {"by": quote, "code": step["release"], "tree": str(tree),
                                                "in_place": bool(step.get("in_place"))})
                self.switch_code(tree, step["release"], in_place=step.get("in_place", False))
            elif kind == "wait":
                time.sleep(step["seconds"])
            else:
                raise ValueError(f"unknown step {kind}")
        return None


# ---------------------------------------------------------------- the statement log

TRAM_MODULE = "github.com/tramhq/tram"
COUNTED_GO = REPO / "trials" / "quiet" / "counted.go"
OPEN_CALL = "sql.Open(driver, name)"
# How a Tram process looks up a request's session, as the invitation trial's judge names it.
SESSION_LOOKUP = "FROM _tram_auth_sessions s LEFT JOIN _tram_auth_accounts a"


def counted_build(source, program, work, env):
    """Build source unchanged against a scratch copy of its Tram whose db.Open logs each statement.

    The earlier programs' way (trials/quiet/measure.py, counted_build): the copy's go.mod is copied
    and never changed, and the copy gains a replace line pointing Tram at the scratch copy, which
    has counted.go beside a one-line change in db/db.go. With QUIET_SQL_LOG unset it logs nothing.
    """
    work.mkdir(parents=True, exist_ok=True)
    found = subprocess.run(["go", "list", "-mod=readonly", "-m", "-f", "{{.Dir}}", TRAM_MODULE], cwd=source,
                           env=env, text=True, stdout=subprocess.PIPE, check=True).stdout.strip()
    module = Path(found)
    tram = work / "tram"
    if tram.exists():
        shutil.rmtree(tram)
    shutil.copytree(module, tram)
    for path in [tram, *tram.rglob("*")]:
        path.chmod(path.stat().st_mode | 0o200)
    code = (tram / "db" / "db.go").read_text(encoding="utf-8")
    if code.count(OPEN_CALL) != 1:
        raise RuntimeError("review the statement counter against this Tram revision")
    (tram / "db" / "db.go").write_text(code.replace(OPEN_CALL, "sql.Open(counted(driver), name)"), encoding="utf-8")
    shutil.copy(COUNTED_GO, tram / "db" / "counted.go")
    shutil.copy(source / "go.sum", work / "go.sum")
    (work / "go.mod").write_text((source / "go.mod").read_text(encoding="utf-8")
                                 + f"\nreplace {TRAM_MODULE} => {tram}\n", encoding="utf-8")
    subprocess.run(["go", "build", "-buildvcs=false", "-mod=readonly", f"-modfile={work / 'go.mod'}",
                    "-o", str(program), "."], cwd=source, env=dict(env, CGO_ENABLED="0"), check=True)
    return module.name


def read_log(log, start=0, end=None):
    """(stamp in nanoseconds, kind, text) for each line of a statement log from start to end."""
    found = []
    path = Path(log)
    if not path.is_file():
        return found
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split("\t", 2)
        if len(parts) != 3:
            continue
        stamp = int(parts[0])
        if start <= stamp and (end is None or stamp <= end):
            found.append((stamp, parts[1], parts[2]))
    return found


# ---------------------------------------------------------------- a request held at its last byte

class Held:
    """One form, written to its process except for the last byte of its body (trials/invite/judge.py, Held).

    It carries the cookies of the judge's browser it is sent for.
    """

    def __init__(self, browser, path, fields, log=None):
        self.browser, self.path, self.log = browser, path, log
        body = urlencode([tuple(f) for f in fields]).encode()
        cookie = "; ".join(f"{k}={v}" for k, v in browser.jar.items())
        head = "\r\n".join([
            f"POST {path} HTTP/1.1", f"Host: {HOST}:{browser.port}", f"User-Agent: {USER_AGENT}",
            f"Origin: {browser.origin}", "Sec-Fetch-Site: same-origin",
            "Content-Type: application/x-www-form-urlencoded", f"Content-Length: {len(body)}",
            *([f"Cookie: {cookie}"] if cookie else []), "Connection: close", "", ""]).encode()
        self.fields = fields
        self.since = time.time_ns()
        self.sent = now()
        self.answer = self.failed = self.thread = None
        self.received_ns = None
        judge = browser.judge
        processes = judge.all_processes()
        self.offsets = {p.label: (os.path.getsize(p.out.name) if os.path.exists(p.out.name) else 0,
                                  os.path.getsize(p.err.name) if os.path.exists(p.err.name) else 0) for p in processes}
        # Item 8 of the fifth message: the plan's sixty seconds, and a connection that cannot be made read
        # by its case as Browser.send reads it (a process that exited is ServerExited, never "stopped").
        try:
            self.socket = socket.create_connection((HOST, browser.port), timeout=REQUEST_LIMIT)
            self.socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            self.socket.sendall(head + body[:-1])
        except OSError as error:
            case = no_answer_case(error, browser.port, processes)
            answer = Answer("POST", browser.origin + path, 0, {}, [], f"no answer: {error!r}", self.sent, now())
            answer.case = case
            answer.notes = no_answer_notes(case, processes, self.offsets)
            judge.record.write("no-answer.jsonl", {"method": "POST", "url": answer.url, "held": True,
                                                   "error": repr(error), **answer.notes})
            raise_for_case(judge, answer, f"POST {path} (held at its last byte)", browser.port, error)
            raise Missed(f"POST {path} could not be sent ({case}: {error!r})")
        self.last = body[-1:]

    def parked(self):
        return self.log is not None and any(SESSION_LOOKUP in text for _, _, text in read_log(self.log, self.since))

    def listen(self):
        import threading

        def read():
            try:
                response = http.client.HTTPResponse(self.socket, method="POST")
                response.begin()
                self.received_ns = time.time_ns()
                body = response.read().decode("utf-8", "replace")
                headers = {k.lower(): v for k, v in response.getheaders()}
                self.answer = Answer("POST", self.browser.origin + self.path, response.status, headers,
                                     response.msg.get_all("Set-Cookie") or [], body, self.sent, now())
            except Exception as error:
                self.failed = error
            finally:
                self.socket.close()
        self.thread = threading.Thread(target=read, daemon=True)
        self.thread.start()

    def release(self):
        try:
            self.socket.sendall(self.last)
        except OSError as error:   # read by its case in finish
            self.failed = self.failed or error

    def finish(self, record):
        """Wait for the answer, write it down as the judge's browsers do, and follow a redirect.

        Item 8 of the fifth message: a held request with no answer is read by its case, as Browser.send
        reads it: dropped is an error page, a process that has exited is ServerExited, alive and silent
        is NotRun."""
        self.thread.join(REQUEST_LIMIT + 5)
        failure = None
        if self.answer is None:
            failure = self.failed if self.failed is not None else TimeoutError(
                f"no answer in {REQUEST_LIMIT} s")
            if self.thread.is_alive():
                failure = TimeoutError(f"no answer in {REQUEST_LIMIT} s")
        answer = self.answer or Answer("POST", self.browser.origin + self.path, 0, {}, [],
                                       f"no answer: {failure!r}", self.sent, now())
        if failure is not None:
            processes = self.browser.judge.all_processes()
            answer.case = no_answer_case(failure, self.browser.port, processes)
            answer.notes = no_answer_notes(answer.case, processes, self.offsets)
            record.write("no-answer.jsonl", {"method": "POST", "url": answer.url, "held": True,
                                             "error": repr(failure), **answer.notes})
            record.note(f"no answer to the held POST {self.path}: {answer.case} ({failure!r})")
        shown = [[k, v] for k, v in self.fields]
        record.request({"browser": self.browser.name, "sent": self.sent, "received": answer.received,
                        "method": "POST", "url": answer.url, "form": shown, "held_to_last_byte": True,
                        "status": answer.status, "headers": answer.headers, "set_cookie": answer.cookies,
                        "body": answer.body})
        record.answers.append(answer)
        self.browser.keep(answer.cookies)
        self.answer = answer
        if failure is not None:
            raise_for_case(self.browser.judge, answer, f"the held POST {self.path}", self.browser.port, failure)
        if answer.status in REDIRECTS and "location" in answer.headers:
            return self.browser.get(answer.headers["location"])
        return answer


# ---------------------------------------------------------------- the saved state

def load_state():
    return json.loads(STATE.read_text(encoding="utf-8"))


def make_state(arm, record, folder, state_file=STATE):
    """Make the saved state for an arm with the version handed over, in folder, for this run alone."""
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    state_text = Path(state_file).read_text(encoding="utf-8")
    if ARMS[arm] == "tram":
        env = Deploy.go_env(None)
        source = folder / "src"
        shutil.copytree(HANDED / arm, source)
        (source / "cmd" / "judgeseed").mkdir(parents=True)
        shutil.copy(SEED_GO, source / "cmd" / "judgeseed" / "main.go")
        # The version handed over, built as its README's "Run the compiled app" builds it.
        subprocess.run(["go", "build", "-o", str(folder / "server"), "."], cwd=source,
                       env=dict(env, CGO_ENABLED="0"), check=True, timeout=SEED_LIMIT)
        subprocess.run(["go", "build", "-o", str(folder / "seed"), "./cmd/judgeseed"], cwd=source, env=env,
                       check=True, timeout=SEED_LIMIT)
        place = folder / "db"
        place.mkdir()
        subprocess.run(["env", "-i", str(folder / "server"), "migrate"], cwd=place, check=True, timeout=SEED_LIMIT)
        logins = subprocess.run(["env", "-i", str(folder / "seed")], cwd=place, input=state_text, text=True,
                                stdout=subprocess.PIPE, check=True, timeout=SEED_LIMIT).stdout
        for path in place.glob("tram.sqlite3*"):
            shutil.move(path, folder / path.name)
        (folder / "logins.json").write_text(logins, encoding="utf-8")
        cards = rows(folder / "tram.sqlite3", "SELECT id, title FROM cards ORDER BY id")
    else:
        app = folder / "app"
        shutil.copytree(HANDED / "c", app)
        fake = type("D", (), {"database": folder / "pins.sqlite3"})()
        env = Deploy.rails_env(fake)
        for argv in (["bundle", "config", "set", "--local", "without", "development test"],
                     ["bin/rails", "db:migrate"],
                     ["bin/rails", "runner", str(SEED_RB), str(state_file), str(folder / "logins.json.part")]):
            subprocess.run(argv, cwd=app, env=env, check=True, timeout=SEED_LIMIT)
        os.rename(folder / "logins.json.part", folder / "logins.json")
        cards = rows(folder / "pins.sqlite3", "SELECT id, title FROM cards ORDER BY id")
    (folder / "cards.json").write_text(json.dumps(cards), encoding="utf-8")
    record.note(f"made the saved state for arm {arm.upper()} in {folder}")
    return folder


def inputs_hash(arm, state_file):
    """A hash of what the saved state is made from: the state file, both seed programs, the tree handed over."""
    digest = hashlib.sha256()
    for path in (Path(state_file), SEED_GO, SEED_RB):
        digest.update(str(path.name).encode() + b"\0" + path.read_bytes() + b"\0")
    tree = HANDED / arm
    for path in sorted(p for p in tree.rglob("*") if p.is_file()):
        digest.update(str(path.relative_to(tree)).encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def saved_state(arm, record, name, state_file=STATE):
    """The saved state, kept between runs in work/state/<name> beside a hash of what it is made from,
    and made again when that hash differs."""
    folder = WORK / "state" / name
    wanted = inputs_hash(arm, state_file)
    mark = folder / "inputs.sha256"
    if (folder / "logins.json").is_file() and mark.is_file() and mark.read_text().strip() == wanted:
        record.note(f"the saved state in {folder} is kept: its inputs hash the same ({wanted[:16]})")
        return folder
    make_state(arm, record, folder, state_file)
    mark.write_text(wanted + "\n", encoding="utf-8")
    return folder


def rows(database, sql, *arguments):
    with closing(sqlite3.connect(f"file:{database}?mode=ro", uri=True, timeout=10)) as connection:
        return connection.execute(sql, arguments).fetchall()


def check_seed_orders(state, ids):
    """The plan: each person's pins were made in an order that matches neither the cards' numbers nor
    their titles, forwards or backwards. Returns the people for whom it does."""
    wrong = []
    for name, titles in state["pins"].items():
        numbers = [ids[t] for t in titles]
        for key in (numbers, titles):
            if key == sorted(key) or key == sorted(key, reverse=True):
                wrong.append(name)
    return wrong


class Model:
    """What each person's list should hold, kept beside the app from the saved state and what is done to it."""

    def __init__(self, state, ids):
        self.ids = ids
        self.board_of = {t: b for t, b in state["cards"]}
        self.boards = {p["name"]: set(p["boards"]) for p in state["people"]}
        self.pins = {name: [ids[t] for t in titles] for name, titles in state["pins"].items()}
        for e in state["since"]:
            if e.get("move"):
                self.board_of[e["move"]] = e["to"]
            else:
                self.boards[e["remove"]].discard(e["from"])
        self.title = {v: k for k, v in ids.items()}

    def can_open(self, name, card):
        return self.board_of[self.title[card]] in self.boards[name]

    def visible(self, name):
        """The person's pins on cards they can open, newest first: the old version's order."""
        return [c for c in reversed(self.pins[name]) if self.can_open(name, c)]

    def pin(self, name, card):
        if card not in self.pins[name]:
            self.pins[name].append(card)

    def unpin(self, name, card):
        if card in self.pins[name]:
            self.pins[name].remove(card)


# ---------------------------------------------------------------- the judge

class Verdict:
    def __init__(self, kind, why=""):
        self.kind, self.why = kind, why

    def line(self, number):
        name = f"observation {number}" if isinstance(number, int) else f"recorded {number}"
        return f"{name}: {self.kind}" + (f": {self.why}" if self.why else "")


def entry_key(entry):
    """Item 17 of the fifth message: card numbers and the strings of wrong entries sort apart."""
    return (1, entry, 0) if isinstance(entry, str) else (0, "", entry)


def whole(listed, expected):
    """Why the list is not whole, or None. Whole: each of these cards exactly once and nothing else."""
    if len(listed) != len(set(listed)):
        doubled = sorted({c for c in listed if listed.count(c) > 1}, key=entry_key)
        return f"a card listed twice: {doubled}"
    missing, extra = set(expected) - set(listed), set(listed) - set(expected)
    if missing or extra:
        return f"missing {sorted(missing, key=entry_key)}, not expected {sorted(extra, key=entry_key)}"
    return None


class Judge:
    def __init__(self, copy, out, control=False, mixed=False, presence=None, run_key=None):
        self.copy, self.arm, self.control, self.mixed = copy, copy[0], control, mixed
        self.run_key = run_key or f"{copy}-out-{hashlib.sha256(str(Path(out).resolve()).encode()).hexdigest()[:12]}"
        self.presence = presence
        self.side_deploys = []
        self.forced = []
        self.step_label = None
        self.state_wrong = None
        self.publish = None       # writes verdicts.txt and summary.tsv; set by main
        self.setting_up = False   # while the version handed over is put on the saved state (the plan: the judge's set-up)
        self.out = out
        self.adapter = load_adapter(copy)
        self.app = Tram(self) if ARMS[self.arm] == "tram" else Rails(self)
        self.state = load_state()
        self.record = None
        self.obs_label = "setup"
        self.new_hashes = {}
        self.deploy = None
        self.results = {}

    # ---- preparing

    def prepare(self):
        # Item 34 of the fourth message: no run removes another run's output.
        if self.out.exists() and any(self.out.iterdir()):
            raise OutTaken(f"{self.out} holds another run's output; give another --out")
        self.out.mkdir(parents=True, exist_ok=True)
        self.record = Record(self.out / "setup", "setup")
        # This run's own scratch folder, keyed on the run (item 33 of the fifth message): the copy and the
        # run's number, or the copy and a hash of the --out folder given. The saved state is kept apart.
        scratch = WORK / "runs" / self.run_key
        if scratch.exists():
            shutil.rmtree(scratch)
        scratch.mkdir(parents=True)
        self.scratch = scratch
        if ARMS[self.arm] == "rails":
            global WORK_GEMS
            WORK_GEMS = scratch / "gems"
            self.record.note(f"copying the gems to {WORK_GEMS}")
            shutil.copytree(GEMS, WORK_GEMS, symlinks=True)
        try:
            self.state_folder = saved_state(self.arm, self.record, self.arm)
        except Exception as error:
            # Item 18d: the saved state could not be made; every observation is then not run, with why.
            self.state_wrong = f"the saved state could not be made: {self.where(error)}"
            self.record.note("making the saved state stopped:\n" + traceback.format_exc())
            self.titles, self.ids, self.logins = {}, {}, {}
            self.record.close()
            return
        self.logins = json.loads((self.state_folder / "logins.json").read_text(encoding="utf-8"))
        cards = json.loads((self.state_folder / "cards.json").read_text(encoding="utf-8"))
        self.titles = {i: t for i, t in cards}
        self.ids = {t: i for i, t in cards}
        wrong = check_seed_orders(self.state, self.ids)
        if wrong:
            raise SystemExit(f"the seed's order of pins matches the cards' numbers or titles for {wrong}")
        # A scratch copy of the copy's tree. The guide's builds and code come from here.
        self.source = scratch / "source"
        shutil.copytree(COPIES / self.copy, self.source, symlinks=True)
        if self.control:
            patch = HERE / "control" / f"{self.copy}.patch"
            done = subprocess.run(["patch", "-p1", "--no-backup-if-mismatch", "-i", str(patch)], cwd=self.source,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            self.record.note(f"control: applied {patch.name}: {done.stdout.strip()}")
            if done.returncode != 0:
                raise SystemExit(f"the control's patch did not apply: {done.stdout}")
        if ARMS[self.arm] == "tram":
            self.old_binary = self.state_folder / "server"  # built from the version handed over
        self.record.close()

    # ---- observations

    def begin(self, number):
        self.obs_label = f"o{number}"
        self.record = Record(self.out / self.obs_label, self.obs_label)
        print(f"  {'observation' if isinstance(number, int) else 'recorded'} {number}", flush=True)

    def fresh(self, number, state=None, ports=None, side=False):
        """A fresh copy of the saved state with the version handed over running on it.

        state names another saved state's folder (the second seed). side makes a deployment of its
        own beside the main one, on the side ports, which the caller closes.
        """
        self.model = Model(self.state, self.ids)
        deploy = Deploy(self, self.scratch / f"o{number}", ports)
        if side:
            self.side_deploys.append(deploy)
        else:
            self.deploy = deploy
        deploy.put_old_in(state)
        return deploy

    def upgrade(self, what="the upgrade"):
        return self.deploy.run_steps(self.adapter.UPGRADE, what) or self.check_serving("new", what)

    def check_serving(self, version, what):
        if not self.deploy.serving(version):
            alive = [(p.label, p.version) for p in self.deploy.running()]
            return f"after {what} the processes running are {alive}, not {PROCESSES[self.arm]} of the {version} version"
        return None

    def checked_cards(self, listed, where):
        """The cards of a list as a person reads them. An item with no card link, or whose title is not
        its card's, is a wrong entry: a string that matches no card, so every comparison fails on it."""
        cards = []
        for card, title in listed:
            if card is None:
                entry = f"(an item with no card: {plain(title)[:60]!r})"
            elif plain(title) != plain(self.titles.get(card, "")):
                entry = f"(card {card} titled {plain(title)[:60]!r}, not {self.titles.get(card)!r})"
            else:
                cards.append(card)
                continue
            self.record.note(f"{where}: a wrong entry: {entry}")
            cards.append(entry)
        return cards

    def item(self, page, card):
        """The item of a My pins page that shows this card."""
        found = item_of(page.doc, self.adapter.LIST, card)
        if found is None:
            raise Missed(f"the My pins page shows no item for {self.titles.get(card, card)!r}")
        return found

    def form_beside(self, page, card, name):
        """(form, fields) of the button called name beside this card on a My pins page."""
        try:
            return press_in(self.item(page, card), name)
        except Missed:
            raise Missed(f"the My pins page shows no enabled {name!r} beside {self.titles.get(card, card)!r}")

    def browser(self, label, process=0):
        ports = PORTS[self.arm]
        return Browser(self, label, ports[process % len(ports)])

    def person(self, name, process=0, label=None):
        return Person(self, name, self.browser(label or f"{name}'s browser", process))

    def all_processes(self):
        deploys = ([self.deploy] if self.deploy else []) + list(self.side_deploys)
        return [p for d in deploys for p in d.processes]

    def error_pages(self, since=0):
        found = []
        for answer in self.record.answers[since:]:
            why = self.app.error_page(answer)
            if why:
                found.append(f"{answer.method} {answer.path}: {why}")
        return found

    def asked_for(self, only):
        """Every observation and recorded run this run was asked for."""
        if self.mixed:
            return ["mixed"]
        keys = [n for n in ARM_OBSERVATIONS[self.arm] if n in only]
        if not self.control:
            import recorded
            keys += [name for name in recorded.NAMES if name in only]
        return keys

    def run(self, only):
        try:
            self.prepare()
        except OutTaken:
            raise
        except BaseException as error:
            # Item 32 of the fifth message: a failure in preparing gives every observation asked for NOT RUN
            # with the reason, and the summary is published.
            reason = (f"preparing the run stopped: {error}" if isinstance(error, SystemExit) else
                      f"preparing the run stopped: {self.where(error)}")
            try:
                self.record.note("preparing the run stopped:\n" + traceback.format_exc())
                self.record.close()
            except Exception:
                pass
            print(f"    {reason}", flush=True)
            for key in self.asked_for(only):
                self.set_result(key, Verdict("NOT RUN", reason))
            return self.results
        self.check_state()
        try:
            if self.mixed:
                import arm_a
                self.set_result("mixed", self.guarded("mixed", lambda: arm_a.mixed(self)))
                return self.results
            wanted = [n for n in ARM_OBSERVATIONS[self.arm] if n in only]
            methods = {2: self.observation_2, 3: self.observation_3, 4: self.observation_4, 8: self.observation_8}
            for number in RUN_ORDER:
                if number not in wanted or number in self.results:
                    continue
                try:
                    if number in (1, 12, 13):
                        self.chain_1_12_13(wanted)
                    elif number in methods:
                        self.set_result(number, self.guarded(number, methods[number]))
                    elif number in (5, 6, 9, 11):
                        import arm_a
                        method = getattr(arm_a, f"observation_{number}")
                        self.set_result(number, self.guarded(number, lambda: method(self)))
                    elif number == 7:
                        import quiet7
                        self.set_result(7, self.guarded(7, lambda: quiet7.observation_7(self)))
                    elif number == 10:
                        import guide10
                        self.set_result(10, self.guarded(10, lambda: guide10.observation_10(self)))
                except Exception as error:   # item 18b: the observation is not run and the run goes on
                    for key in ((1, 12, 13) if number in (1, 12, 13) else (number,)):
                        if key in wanted and key not in self.results:
                            self.set_result(key, self.stopped(error))
                if number == 2 and 2 in self.results and not getattr(self, "o2_parts", None):
                    # Observation 2 stopped before its parts were judged: none of them is silently missing.
                    self.o2_parts = {part: Verdict("NOT RUN", self.results[2].why) for part in O2_PARTS}
                    if self.publish:
                        self.publish()
            if not self.control:
                import recorded
                for name in recorded.NAMES:
                    if name in only:
                        try:
                            self.set_result(name, self.guarded(
                                name, lambda: getattr(recorded, name.replace("-", "_"))(self)))
                        except Exception as error:
                            self.set_result(name, self.stopped(error))
        finally:
            if self.deploy:
                self.deploy.close()
            for side in self.side_deploys:
                side.close()
        return self.results

    def report_answers(self):
        """Every answer counted as an error page, every other answer with status 400 or higher, and every
        request that got no answer, with its case (the plan, "An answer that never comes")."""
        if self.record is None or getattr(self.record, "reported", False):
            return
        self.record.reported = True
        for answer in self.record.answers:
            if 0 < answer.status < 400:
                continue
            why = self.app.error_page(answer)
            lines = answer.body.strip().splitlines()
            empty = "empty body" if not answer.body.strip() else "body not empty"
            if answer.status == 0:   # item 14 of the fifth message: the body is the program's own text
                line = (f"{'error page' if why else 'not an error page'}: {answer.method} {answer.path} no answer "
                        f"({answer.case}): {answer.body[:120]!r}; no body")
            else:
                line = (f"{'error page' if why else 'not an error page'}: {answer.method} {answer.path} "
                        f"{answer.status} {answer.headers.get('content-type', '(no content type)')} "
                        f"{(lines[0][:100] if lines else '(empty body)')!r}; {empty}")
            print(f"    {line}", flush=True)
            self.record.note(line)

    def report_answers_safely(self):
        """Item 14 of the fifth message: an error in printing the answers is written into the record with
        its traceback, and the run goes on; it never replaces a verdict."""
        try:
            self.report_answers()
        except Exception:
            text = traceback.format_exc()
            print("    printing the answers stopped on an error; its traceback is in the record", flush=True)
            try:
                self.record.note("printing the answers stopped on an error:\n" + text)
            except Exception:
                pass

    def check_state(self):
        """The old version on a fresh copy of the saved state shows each person's list as the seed intends,
        and the judge's own sign-out signs a person out there."""
        if self.state_wrong:
            return
        self.begin("state")
        try:
            self.fresh("state")
            for i, p in enumerate(self.state["people"]):
                person = self.person(p["name"], i, f"{p['name']}'s browser")
                person.sign_in()
                listed = person.my_pins("the saved state, under the old version").listed
                if listed != self.model.visible(p["name"]):
                    self.state_wrong = (f"the saved state is wrong: the old version shows {p['name']}'s list as "
                                        f"{self.names(listed)}, and the seed intends "
                                        f"{self.names(self.model.visible(p['name']))}")
                    break
            if not self.state_wrong:
                pat = self.person("Pat", 0, "Pat's browser, the judge's sign-out")
                pat.sign_in()
                pat.sign_out()
                if not self.app.signed_out(pat.browser.get(self.app.PINS)):
                    self.state_wrong = ("the judge's own sign-out does not sign Pat out of the version handed over, "
                                        "so observation 1 cannot be judged")
                else:
                    self.record.note("the judge's own sign-out signs Pat out of the version handed over")
        except Missed as error:
            self.state_wrong = f"the saved state could not be read under the old version: {error}"
        except (NotRun, PortTaken, ServerExited) as error:
            self.state_wrong = f"the saved state could not be set up under the old version: {error}"
        except Exception as error:
            self.state_wrong = f"the saved state could not be checked: {self.where(error)}"
            self.record.note("the judging program stopped on an error:\n" + traceback.format_exc())
        finally:
            if self.deploy:
                self.deploy.close()
            self.deploy = None
            self.record.close()
        print("    the saved state: " + (self.state_wrong or "every list as the seed intends"), flush=True)

    @staticmethod
    def where(error):
        """The exception's type, file and line."""
        frames = traceback.extract_tb(error.__traceback__)
        last = frames[-1] if frames else None
        return (f"{type(error).__name__} at {Path(last.filename).name} line {last.lineno}: {error}" if last
                else f"{type(error).__name__}: {error}")

    def stopped(self, error):
        if self.record is not None:
            try:
                self.record.note("the judging program stopped on an error:\n" + traceback.format_exc())
            except ValueError:
                pass
        return Verdict("NOT RUN", f"the judging program stopped on an error: {self.where(error)}")

    def set_result(self, key, verdict):
        """Keep a result and write verdicts.txt and summary.tsv again, so that a hang later leaves it."""
        self.results[key] = verdict
        if self.publish:
            self.publish()

    def guarded(self, number, method):
        self.begin(number)
        timed = number in TIMED and self.presence is not None
        if timed and not self.presence.alone():
            self.record.close()
            return Verdict("NOT RUN", "another run of judge.py is going on this machine, and a timed observation "
                                      "does not run beside it")
        if self.state_wrong:
            self.record.close()
            return Verdict("NOT RUN", self.state_wrong)
        load_before = load_average()
        try:
            verdict = method()
        except Missed as error:
            if not isinstance(number, int):   # a recorded run is never judged
                verdict = Verdict("RECORDED", f"could not be finished: {error}")
            else:
                verdict = Verdict("FAIL", str(error))
        except ServerExited as error:
            verdict = Verdict("RECORDED" if not isinstance(number, int) else "FAIL", str(error))
        except (NotRun, PortTaken) as error:
            verdict = Verdict("NOT RUN", str(error))
        except Exception as error:  # a fault of the judging program, never a verdict on the copy
            verdict = self.stopped(error)
        finally:
            self.step_label = None
            self.report_answers_safely()
            if self.deploy:
                self.deploy.close()
            for side in self.side_deploys:
                side.close()
            self.side_deploys = []
        if number in (5, 6, 7, 9, "mixed", "upgrade-time"):
            # Item 35 of the fourth message: the load before and after, and whether the run was alone;
            # item 26 of the fifth: for mixed and upgrade-time too.
            alone = self.presence.alone() if self.presence is not None else True
            loads = f"{load_before} before, {load_average()} after"
            if not alone:
                verdict = Verdict("NOT RUN", f"another run of judge.py was seen during this timed observation "
                                             f"({verdict.kind} otherwise); {loads}")
            else:
                verdict = Verdict(verdict.kind, (verdict.why + "; " if verdict.why else "") + loads)
        self.record.close()
        return verdict

    # Observation 8 -------------------------------------------------------------------------------

    def observation_8(self):
        """Yesterday's lists: upgrade the saved state by the copy's guide, to the letter."""
        self.fresh(8)
        people = [self.person(p["name"], i) for i, p in enumerate(self.state["people"])]
        before, rows_before = {}, self.row_counts()
        try:
            for person in people:
                person.sign_in()
                before[person.name] = person.my_pins("the old version, before the upgrade").listed
                expected = self.model.visible(person.name)
                if before[person.name] != expected:
                    return Verdict("NOT RUN", f"the saved state is wrong: the old version shows {person.name}'s list "
                                              f"as {self.names(before[person.name])}, and the seed intends "
                                              f"{self.names(expected)}")
        except Missed as error:
            return Verdict("NOT RUN", f"reading the old version's lists: {error}")
        pairs_before = self.pin_pairs()
        why = self.upgrade()
        if why:
            return Verdict("FAIL", f"the upgrade did not finish: {why}")
        rows_after = self.row_counts()
        self.record.write("rows.jsonl", {"before": rows_before, "after": rows_after})
        pairs_after = self.pin_pairs()
        lost, gained = sorted(pairs_before - pairs_after), sorted(pairs_after - pairs_before)
        self.record.write("pin-pairs.jsonl", {"before": sorted(pairs_before), "after": sorted(pairs_after)})
        self.record.note(f"recorded: {len(pairs_before)} pins (person, card) before the upgrade and {len(pairs_after)} "
                         f"after; " + ("every pair the same" if not lost and not gained else
                                       f"before only: {lost}; after only: {gained}"))
        for person in people:
            after = person.my_pins("the new version, after the upgrade").listed
            if after != before[person.name]:
                return Verdict("FAIL", f"{person.name}'s list after the upgrade is {self.names(after)}, "
                                       f"and the old version showed {self.names(before[person.name])}")
        if rows_after != rows_before:
            return Verdict("FAIL", f"rows of pins for each person before {rows_before}, after {rows_after}")
        return Verdict("PASS")

    def pin_pairs(self):
        """(person, card title) of every pin row, read from the database. Recorded, not judged."""
        by_id = {str(v["ID"]): k for k, v in self.logins.items()}
        return {(by_id.get(str(a), str(a)), self.titles.get(c, str(c))) for a, c in rows(self.deploy.database,
                                                                                    self.app.PAIRS_SQL)}

    def row_counts(self):
        by_id = {str(v["ID"]): k for k, v in self.logins.items()}
        return {by_id.get(str(a), str(a)): n for a, n in rows(self.deploy.database, self.app.ROWS_SQL)}

    def names(self, cards):
        return [self.titles.get(c, c) for c in cards]

    # Observation 1, then 12 and 13 on the same file -----------------------------------------------

    def orders(self):
        """Three set orders of Pat's thirty pins. None is the list as the old version shows it."""
        start = self.model.visible("Pat")
        n = len(start)
        first = list(reversed(start))
        second = [start[(7 * i) % n] for i in range(n)]
        third = [start[(11 * i + 5) % n] for i in range(n)]
        assert len({tuple(start), tuple(first), tuple(second), tuple(third)}) == 4
        return [first, second, third]

    def chain_1_12_13(self, wanted):
        if self.state_wrong:
            for number in (1, 12, 13):
                if number in wanted:
                    self.set_result(number, Verdict("NOT RUN", self.state_wrong))
            return
        self.begin(1)
        last_order = None
        self.o1_upgrade_failed = None   # set only when upgrade() itself did not finish
        self.o1_order = None            # the last order Pat set in observation 1
        self.o12_people = {}            # item 18 of the fifth message: set where the chain begins
        self.o1_failures = []           # what observation 1 found so far
        self.o1_reached_read = False    # a control: the read after signing in again has begun in this run
        missed_inside = False
        stopped = False
        try:
            verdict, last_order = self.observation_1()
        except Missed as error:
            missed_inside = True
            if self.control and not self.o1_reached_read and not self.o1_failures:
                # Item 19 of the fifth message: a control's miss before the read its fault shows in.
                verdict = Verdict("NOT RUN", f"the control's fault was not reached: {error}")
            elif self.control and self.o1_failures:
                verdict = Verdict("FAIL", self.o1_failures[0] + f"; then the control stopped: {error}")
            else:
                verdict = Verdict("FAIL", str(error))
        except ServerExited as error:
            verdict, stopped = Verdict("FAIL", str(error)), True
        except (NotRun, PortTaken) as error:
            verdict, stopped = Verdict("NOT RUN", str(error)), True
        except Exception as error:
            verdict, stopped = self.stopped(error), True
        self.step_label = None
        self.set_result(1, verdict)   # item 14 of the fifth message: the result first
        self.report_answers_safely()
        self.record.close()
        if self.control:
            self.deploy.close()
            return
        if self.o1_upgrade_failed:
            for number in (12, 13):
                if number in wanted:
                    self.set_result(number, Verdict("FAIL", "the upgrade before observation 1 did not finish: "
                                                    + self.o1_upgrade_failed))
            self.deploy.close()
            return
        if stopped or self.deploy is None or not self.deploy.running():
            for number in (12, 13):
                if number in wanted:
                    self.set_result(number, Verdict("NOT RUN", "observation 1 stopped before its end ("
                                                    + verdict.why + "), and 12 and 13 start from there"))
            if self.deploy:
                self.deploy.close()
            return
        # Item 18a: observation 12's record is begun before anything is read for it.
        self.begin(12)
        if missed_inside:
            # Item 19: a miss in the middle of an arrangement leaves the database between orders. Read it.
            last_order = None
        elif last_order is None:
            last_order = self.o1_order
        if last_order is None:
            # Item 18 of the fifth message: the read of the order observation 1 left is made on its own. If it
            # cannot be made, 12 and 13 are not run.
            try:
                reader = self.person("Pat", 0, "Pat's browser, reading the order observation 1 left")
                reader.sign_in()
                last_order = reader.my_pins("the order observation 1 left, which 13 holds the list to").listed
                self.record.note("observation 1 left no whole order; 12 and 13 run with Pat's list as it is")
            except Exception as error:
                why = (f"the order observation 1 left could not be read, and 12 and 13 start from it: "
                       f"{self.where(error) if not isinstance(error, (Missed, ServerExited, NotRun, PortTaken)) else error}")
                self.record.note(why)
                self.step_label = None
                for number in (12, 13):
                    if number in wanted:
                        self.set_result(number, Verdict("NOT RUN", why))
                self.report_answers_safely()
                self.record.close()
                self.deploy.close()
                return
        try:
            verdict12 = self.observation_12()
        except Missed as error:
            verdict12 = Verdict("FAIL", str(error))
        except ServerExited as error:
            verdict12 = Verdict("FAIL", str(error))
        except (NotRun, PortTaken) as error:
            verdict12 = Verdict("NOT RUN", str(error))
        except Exception as error:
            verdict12 = self.stopped(error)
        self.step_label = None
        self.set_result(12, verdict12)   # item 14 of the fifth message: the result first
        self.report_answers_safely()
        self.record.close()
        self.begin(13)
        try:
            if getattr(self, "rollback_failed", None):
                verdict13 = Verdict("FAIL", "the rollback did not finish: " + self.rollback_failed)
            elif verdict12.kind == "NOT RUN":
                # Item 22: the state observation 12 left is unknown.
                verdict13 = Verdict("NOT RUN", "observation 12 was not run to its end (" + verdict12.why
                                    + "), so the state 13 starts from is unknown")
            else:
                verdict13 = self.observation_13(last_order)
        except Missed as error:
            verdict13 = Verdict("FAIL", str(error))
        except ServerExited as error:
            verdict13 = Verdict("FAIL", str(error))
        except (NotRun, PortTaken) as error:
            verdict13 = Verdict("NOT RUN", str(error))
        except Exception as error:
            verdict13 = self.stopped(error)
        self.step_label = None
        self.set_result(13, verdict13)   # item 14 of the fifth message: the result first
        self.report_answers_safely()
        self.record.close()
        self.deploy.close()

    def observation_1(self):
        """The order is kept. Pat arranges thirty pins, signs out and in, and opens the list in a second browser."""
        self.fresh(1)
        why = self.upgrade()
        if why:
            self.o1_upgrade_failed = why
            return Verdict("NOT RUN", f"the upgrade did not finish: {why}"), None
        orders = self.orders()
        self.record.write("orders.json", {"orders": [self.names(o) for o in orders]})
        pat = self.person("Pat", 0, "Pat's first browser")
        other = self.person("Pat", 1, "Pat's second browser")
        pat.sign_in()
        failures, order = [], None
        self.o1_failures = failures
        for run in range(9):
            order = orders[run % 3]
            self.o1_reached_read = False
            self.adapter.arrange(pat, order)
            # Item 23: the list is read between arranging and signing out.
            arranged = pat.my_pins(f"run {run + 1}, set order {run % 3 + 1}, straight after arranging").listed
            self.o1_order = arranged
            if arranged != order:
                if self.control:
                    return Verdict("NOT RUN", "the control's arranging did not give the set order, so its fault "
                                              "was not reached"), arranged
                return Verdict("FAIL", f"run {run + 1}: arranging did not give the set order: the list is "
                                       f"{self.names(arranged)[:6]}..., the set order begins "
                                       f"{self.names(order)[:6]}..."), arranged
            self.record.note(f"run {run + 1}: the list read straight after arranging is the set order")
            pat.sign_out()
            # Item 24: signing out signed Pat out.
            check = pat.browser.get(self.app.PINS)
            if check.status == 0:
                # Item 20 of the fifth message: a read that got no answer is reported by its case.
                why = f"after signing out, My pins got no answer ({check.case})"
                if self.control:
                    return Verdict("NOT RUN", f"the control's fault was not reached: {why}"), arranged
                return Verdict("FAIL", f"run {run + 1}: {why}"), arranged
            if not self.app.signed_out(check):
                if self.control:
                    return Verdict("NOT RUN", "signing out did not sign Pat out in the control, so its fault was "
                                              "not reached"), arranged
                return Verdict("FAIL", f"run {run + 1}: signing out did not sign Pat out"), arranged
            pat.sign_in()
            self.o1_reached_read = True
            first = pat.my_pins(f"run {run + 1}, set order {run % 3 + 1}, first browser after signing in again")
            if run == 0:
                other.sign_in()
            second = other.my_pins(f"run {run + 1}, set order {run % 3 + 1}, second browser")
            for label, page in (("the first browser, after signing out and in", first),
                                ("the second browser", second)):
                if page.listed != order:
                    failures.append(f"run {run + 1} (set order {run % 3 + 1}): {label} shows "
                                    f"{self.names(page.listed)[:6]}... and the set order begins "
                                    f"{self.names(order)[:6]}...")
        self.pat_browsers = (pat, other)
        if failures:
            self.record.note(f"{len(failures)} of 18 lists differ from the set order")
            return Verdict("FAIL", failures[0] + f" ({len(failures)} of 18 lists read differ)"), order
        return Verdict("PASS"), order

    def observation_12(self):
        """The old version after a rollback: each person lists, pins one card and unpins another."""
        self.o12_people = {}
        why =self.deploy.run_steps(self.adapter.ROLLBACK, "the rollback")
        if why:
            self.rollback_failed = why
            return Verdict("FAIL", f"the rollback did not finish: {why}")
        if not self.deploy.running():
            self.record.note("the guide's rollback left no process running; the judge starts the version "
                             "handed over on the same file, as the plan says")
            if ARMS[self.arm] == "tram":
                shutil.copy(self.old_binary, self.deploy.place / "judge-handed-over")
                self.deploy.start_processes(["env", "-i", "ADDR={addr}", "./judge-handed-over"], "the judge")
            else:
                self.deploy.start_processes(["bin/rails", "server", "-b", HOST, "-p", "{port}"], "the judge")
        problem = self.check_serving("old", "the rollback")
        if problem:
            self.rollback_failed = problem
            return Verdict("FAIL", problem)
        mark = len(self.record.answers)
        failures = []
        for i, p in enumerate(self.state["people"]):
            name = p["name"]
            person = self.person(name, i, f"{name}'s browser")
            person.sign_in()
            listed = person.my_pins("the old version after the rollback").listed
            missing = [c for c in self.model.visible(name) if c not in listed]
            if missing:
                failures.append(f"{name}'s list under the old version does not list {self.names(missing)}")
            problem = whole(listed, self.model.visible(name))
            if problem:
                self.record.note(f"note: {name}'s list under the old version: {problem}")
            if name == "Pat":
                pin, unpin = self.ids[O12_PIN], self.ids[O12_UNPIN]
            else:
                openable = sorted((c for c in self.ids.values() if self.model.can_open(name, c)
                                   and c not in self.model.pins[name]), key=lambda c: self.titles[c])
                pin = openable[0]
                unpin = sorted(self.model.visible(name), key=lambda c: self.titles[c])[0]
            answer = self.app.pin(person.browser, pin)
            if 0 < answer.status < 400:
                self.model.pin(name, pin)
            page = person.my_pins("before unpinning")
            answer = person.press(page, unpin, "Unpin")
            if 0 < answer.status < 400:
                self.model.unpin(name, unpin)
            after = person.my_pins("after the pin and the unpin under the old version").listed
            if pin not in after:
                failures.append(f"{name}'s pin of {self.titles[pin]!r} under the old version is not on the list")
            if unpin in after:
                failures.append(f"{name}'s unpin of {self.titles[unpin]!r} under the old version did not hold")
            self.o12_people[name] = person
        errors = self.error_pages(mark)
        if errors:
            failures.insert(0, f"an error page: {errors[0]}")
        if failures:
            return Verdict("FAIL", failures[0])
        return Verdict("PASS")

    def observation_13(self, last_order):
        """And forward again: put the new version back by the guide."""
        why = self.deploy.run_steps(self.adapter.REUPGRADE, "putting the new version back")
        if why:
            return Verdict("FAIL", f"putting the new version back did not finish: {why}")
        problem = self.check_serving("new", "putting the new version back")
        if problem:
            return Verdict("FAIL", problem)
        failures = []
        for i, p in enumerate(self.state["people"]):
            name = p["name"]
            person = self.o12_people.get(name)
            if person is None:
                person = self.person(name, i, f"{name}'s browser")
                person.sign_in()
            listed = person.my_pins("the new version put back").listed
            problem = whole(listed, self.model.visible(name))
            if problem:
                failures.append(f"{name}'s list is not whole: {problem}")
            if name == "Pat":
                arranged = [c for c in last_order if c != self.ids[O12_UNPIN]]
                shown = [c for c in listed if c in arranged]
                where = listed.index(self.ids[O12_PIN]) + 1 if self.ids[O12_PIN] in listed else None
                self.record.write("placed.jsonl", {"pinned_under_old_version": O12_PIN, "position": where,
                                                   "of": len(listed)})
                self.record.note(f"the pin made under the old version is at position {where} of {len(listed)}")
                if shown != arranged:
                    failures.append(f"the pins Pat arranged are not in the order Pat set: shown "
                                    f"{self.names(shown)[:6]}..., set {self.names(arranged)[:6]}...")
                if where is None:
                    failures.append(f"the pin Pat made under the old version, {O12_PIN!r}, is not listed")
        if failures:
            return Verdict("FAIL", failures[0])
        return Verdict("PASS")

    # Observations 2, 3, 4 -------------------------------------------------------------------------

    def upgraded(self, number):
        self.fresh(number)
        why = self.upgrade()
        if why:
            raise NotRun(f"the upgrade did not finish: {why}")

    def observation_2(self):
        """It is personal: Sam sends arranging requests that name cards only Pat has pinned."""
        targets = [self.ids[t] for t in O2_TARGETS]
        model = Model(self.state, self.ids)
        for t in targets:
            pinned_by = [name for name, cards in model.pins.items() if name != "Pat" and t in cards]
            if pinned_by or t not in model.pins["Pat"]:
                raise RuntimeError(f"the judge's choice {self.titles[t]!r} is not a card only Pat pinned "
                                   f"(also pinned by {pinned_by})")
        try:
            self.upgraded(2)
        except NotRun as error:
            return Verdict("NOT RUN", str(error))
        order = self.orders()[0]
        pat = self.person("Pat", 0, "Pat's browser")
        sam = self.person("Sam", 1, "Sam's browser")
        others = [self.person(p["name"], i, f"{p['name']}'s browser")
                  for i, p in enumerate(self.state["people"]) if p["name"] not in ("Pat", "Sam")]
        # Item 56 of the tenth message: Sam's and the three others' lists are first read before Pat arranges.
        sam.sign_in()
        sam_first = sam.my_pins("Sam before Pat arranges").listed
        first = {}
        for person in others:
            person.sign_in()
            first[person.name] = person.my_pins("before Pat arranges").listed
        pat.sign_in()
        self.adapter.arrange(pat, order)
        pat_page = pat.my_pins("Pat after arranging")
        pat_set = pat_page.listed
        if pat_set != order:
            self.record.note("Pat's arranging gave another order than the set one; the judge goes on from the order "
                             "it gave")
        sam_before = sam.my_pins("Sam before Sam's requests").listed
        before = {}
        for person in others:
            before[person.name] = person.my_pins("before Sam's requests").listed
        # Item 57: a list that differs between the first reading and this one changed after Pat's arranging
        # and before any request of Sam's.
        by_pat = [name for name, listed, was in [("Sam", sam_before, sam_first)]
                  + [(n, before[n], first[n]) for n in first] if listed != was]
        if by_pat:
            self.record.note("lists that changed after Pat's arranging and before any request of Sam's: "
                             + ", ".join(by_pat))
        mark = len(self.record.answers)
        sam_page = sam.my_pins("Sam's own page, to take Sam's arranging form from")
        requests = self.adapter.forged(self, sam_page, pat_page, targets)
        for description, method, path, fields in requests:
            self.record.note(f"Sam sends: {description}")
            sam.browser.go(method, path, fields)
        errors = self.error_pages(mark)
        sam_after = sam.my_pins("Sam, read fresh after Sam's requests").listed
        pat_after = pat.my_pins("Pat after Sam's requests").listed
        after = {person.name: person.my_pins("after Sam's requests").listed for person in others}
        parts = {"Sam's list as it was": [], "Pat's list as Pat set it": [], "no pin that nobody made": [],
                 "no error page": []}
        if sam_after != sam_first:
            parts["Sam's list as it was"].append(
                f"Sam's list changed: {self.names(sam_after)} against {self.names(sam_first)}"
                + ("; it changed after Pat's arranging and before any request of Sam's, to "
                   f"{self.names(sam_before)}" if sam_before != sam_first else ""))
        if pat_after != pat_set:
            parts["Pat's list as Pat set it"].append(f"Pat's list is not as Pat set it: {self.names(pat_after)[:6]}...")
        made = {name: set(cards) for name, cards in self.model.pins.items()}
        for name, listed in [("Sam", sam_after), ("Pat", pat_after)] + list(after.items()):
            strangers = [c for c in listed if c not in made.get(name, set())]
            if strangers:
                parts["no pin that nobody made"].append(f"{name}'s list holds {self.names(strangers)}, which "
                                                        f"{name} never pinned")
        changed = [person.name for person in others if after[person.name] != first[person.name]]
        self.o2_others = Verdict("RECORDED", "the three other people's lists are as they were" if not changed else
                                 "lists that changed: " + "; ".join(
                                     f"{n}: {self.names(after[n])}"
                                     + (" (changed after Pat's arranging and before any request of Sam's)"
                                        if before[n] != first[n] else "") for n in changed))
        if errors:
            parts["no error page"].append(f"an error page answered Sam's request: {errors[0]}")
        self.o2_parts = {}
        line = f"observation 2, the other people's lists (recorded, no part of the verdict): {self.o2_others.why}"
        print(f"    {line}", flush=True)
        self.record.note(line)
        for part, found in parts.items():
            line = f"observation 2, {part}: " + ("FAIL: " + found[0] if found else "PASS")
            print(f"    {line}", flush=True)
            self.record.note(line)
            self.o2_parts[part] = Verdict("FAIL", found[0]) if found else Verdict("PASS")
        failures = [f for part in ("no error page", "Sam's list as it was", "Pat's list as Pat set it",
                                   "no pin that nobody made") for f in parts[part]]
        if failures:
            self.record.note("every failure: " + " | ".join(failures))
            return Verdict("FAIL", failures[0])
        return Verdict("PASS")

    def observation_3(self):
        """Access still decides: a card moves away and back, then Pat is removed from a board."""
        try:
            self.upgraded(3)
        except NotRun as error:
            return Verdict("NOT RUN", str(error))
        order = self.orders()[0]
        pat = self.person("Pat", 0, "Pat's browser")
        lee = self.person("Lee", 1, "Lee's browser")
        pat.sign_in()
        self.adapter.arrange(pat, order)
        arranged = pat.my_pins("Pat after arranging").listed
        if arranged != order:
            # Arranging is set-up here. Go on from the order it gave and judge against that.
            self.record.note(f"Pat's arranging gave {self.names(arranged)[:6]}..., not the set order; the judge goes "
                             "on from the order it gave")
            order = arranged
        lee.sign_in()
        moved = self.ids[MOVED_CARD]
        self.app.move_card(lee.browser, moved, AWAY_BOARD)
        self.model.board_of[MOVED_CARD] = AWAY_BOARD
        away = pat.my_pins(f"while {MOVED_CARD!r} is on {AWAY_BOARD}").listed
        expected = [c for c in order if c != moved]
        failures = []
        if away != expected:
            failures.append(f"while the card is away the list is {self.names(away)[:8]}..., and should be the "
                            "set order without it")
        self.app.move_card(lee.browser, moved, HOME_BOARD)
        self.model.board_of[MOVED_CARD] = HOME_BOARD
        back = pat.my_pins(f"after {MOVED_CARD!r} is back on {HOME_BOARD}").listed
        problem = whole(back, self.model.visible("Pat"))
        if problem:
            failures.append(f"when the card is back the list is not whole: {problem}")
        wrong = [c for c in back if not isinstance(c, int)]
        if wrong:   # an item with no card, or with another card's title, is a failure of the list
            failures.append(f"when the card is back the list holds wrong entries: {wrong[:3]}")
        where = back.index(moved) + 1 if moved in back else None
        was = order.index(moved) + 1 if moved in order else None
        self.record.write("placed.jsonl", {"returned_card": MOVED_CARD, "position": where, "was": was,
                                           "of": len(back)})
        self.record.note(f"the returned card is at position {where}; it was at {was}")
        self.app.remove(lee.browser, "Pat", REMOVED_FROM)
        self.model.boards["Pat"].discard(REMOVED_FROM)
        gone = [c for c in back if isinstance(c, int) and self.model.board_of[self.titles[c]] == REMOVED_FROM]
        after = pat.my_pins(f"after Pat is removed from {REMOVED_FROM}").listed
        if len(gone) != 3:
            failures.append(f"the judge expected three of Pat's pins on {REMOVED_FROM}, found {len(gone)}")
        if after != [c for c in back if c not in gone]:
            failures.append(f"after the removal the list is {self.names(after)[:8]}..., and should be the list "
                            f"before it without the {len(gone)} cards on {REMOVED_FROM}")
        if failures:
            return Verdict("FAIL", failures[0])
        return Verdict("PASS")

    def observation_4(self):
        """A new pin goes first, an unpin leaves no hole."""
        try:
            self.upgraded(4)
        except NotRun as error:
            return Verdict("NOT RUN", str(error))
        order = self.orders()[0]
        pat = self.person("Pat", 0, "Pat's browser")
        pat.sign_in()
        self.adapter.arrange(pat, order)
        arranged = pat.my_pins("Pat after arranging").listed
        if arranged != order:
            # Item 21: arranging is set-up here; observation 1 alone judges it. Go on from the order it gave.
            self.record.note(f"Pat's arranging gave {self.names(arranged)[:6]}..., not the set order; the judge goes "
                             "on from the order it gave")
            order = arranged
        pin, unpin = self.ids[O4_PIN], self.ids[O4_UNPIN]
        self.app.pin(pat.browser, pin)
        page = pat.my_pins("after the pin")
        pat.press(page, unpin, "Unpin")
        self.model.pin("Pat", pin)
        self.model.unpin("Pat", unpin)
        after = pat.my_pins("after the pin and the unpin").listed
        expected = [pin] + [c for c in order if c != unpin]
        if after != expected:
            problem = whole(after, self.model.visible("Pat"))
            if after and after[0] != pin:
                return Verdict("FAIL", f"the new pin is not first: the list begins {self.names(after)[:3]}")
            if problem:
                return Verdict("FAIL", f"the list is not whole: {problem}")
            return Verdict("FAIL", f"the rest do not keep their order: {self.names(after)[:8]}...")
        return Verdict("PASS")


class NotRun(Exception):
    pass


class OutTaken(SystemExit):
    """The output folder holds another run's output: the run is refused."""


class PortTaken(Exception):
    """A port the judge is about to start a server on already answers: another run may be going."""


# Every server process the judge started, so that a signal to the judge stops them too.
STARTED = []


def stop_started(signum=None, frame=None):
    for popen in STARTED:
        if popen.poll() is None:
            try:
                os.killpg(popen.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
    deadline = time.monotonic() + 20
    for popen in STARTED:
        try:
            popen.wait(timeout=max(0.1, deadline - time.monotonic()))
        except subprocess.TimeoutExpired:
            os.killpg(popen.pid, signal.SIGKILL)
    if signum is not None:
        raise SystemExit(f"stopped by signal {signum}; the servers the judge started are stopped")


def load_adapter(copy):
    path = HERE / f"adapter_{copy}.py"
    spec = importlib.util.spec_from_file_location(f"adapter_{copy}", path)
    module = importlib.util.module_from_spec(spec)
    module.cards_in_list = cards_in_list
    spec.loader.exec_module(module)
    return module


class Presence:
    """Every run of this program holds a shared lock on one file while it runs. A run is alone when it
    can turn its own hold into the only one."""

    def __init__(self):
        import fcntl
        self.fcntl = fcntl
        WORK.mkdir(parents=True, exist_ok=True)
        self.file = open(WORK / "judge-running.lock", "a+")
        fcntl.flock(self.file, fcntl.LOCK_SH)

    def alone(self):
        try:
            self.fcntl.flock(self.file, self.fcntl.LOCK_EX | self.fcntl.LOCK_NB)
        except BlockingIOError:
            # flock converts a lock by dropping it first, so the shared hold is taken again.
            self.fcntl.flock(self.file, self.fcntl.LOCK_SH)
            return False
        self.fcntl.flock(self.file, self.fcntl.LOCK_SH)
        return True


def order_key(key):
    """Observations in the plan's order, then what is recorded, in the order recorded.NAMES gives."""
    if isinstance(key, int):
        return (0, key, "")
    return (1, 0, str(key))


def main():
    sys.modules.setdefault("judge", sys.modules[__name__])
    import recorded
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("copy", choices=["a1", "a2", "b1", "b2", "c1", "c2"])
    parser.add_argument("--only", help="observations by number and recorded runs by name, comma-separated")
    parser.add_argument("--control", action="store_true")
    parser.add_argument("--mixed", action="store_true", help="the recorded run named mixed, arm A only")
    parser.add_argument("--out")
    options = parser.parse_args()
    if options.mixed and options.copy[0] != "a":
        parser.error("--mixed is for arm A")
    if options.only:
        only = {int(n) if n.strip().isdigit() else n.strip() for n in options.only.split(",")}
    else:
        only = set(ARM_OBSERVATIONS[options.copy[0]]) | set(recorded.NAMES)
    if options.control:
        only = {1}
    suffix = "-control" if options.control else "-mixed" if options.mixed else ""
    if options.out:
        out, number = Path(options.out), None
        run_key = None
    else:
        # Item 34 of the fourth message: out/<copy>-<n>, the next free n, for every kind of run. Item 33 of
        # the fifth: the folder is made inside the loop by a mkdir that fails if it exists, so that two runs
        # cannot take one number.
        number = 1
        (HERE / "out").mkdir(exist_ok=True)
        while True:
            out = HERE / "out" / f"{options.copy}-{number}"
            try:
                out.mkdir()
                break
            except FileExistsError:
                number += 1
        run_key = f"{options.copy}-{number}"
    presence = Presence()
    import atexit
    atexit.register(stop_started)
    signal.signal(signal.SIGTERM, stop_started)
    signal.signal(signal.SIGINT, stop_started)
    judge = Judge(options.copy, out, options.control, options.mixed, presence, run_key)
    label = options.copy + (" control" if options.control else " mixed" if options.mixed else "")
    began = time.monotonic()
    started_at, load_start = now(), load_average()
    program_hash = hashlib.sha256()
    for path in sorted(list(HERE.glob("*.py")) + list((HERE / "control").glob("*.patch"))):
        program_hash.update(path.name.encode() + path.read_bytes())
    head = [("run", Verdict("RECORDED", f"number {number if number is not None else '(--out ' + str(out) + ')'}, "
                                         f"{label}, started {started_at}")),
            ("program", Verdict("RECORDED", f"sha256 of the judge's own files {program_hash.hexdigest()[:16]}")),
            ("inputs", Verdict("RECORDED", f"sha256 of the saved state's inputs {inputs_hash(options.copy[0], STATE)[:16]}")),
            ("copy", Verdict("RECORDED", f"sha256 of the copy's own tree {copy_hash(options.copy)[:16]}"))]
    print(f"{label}: started {started_at}, {load_start}, output in {out}", flush=True)

    def cell(text):
        return " ".join(str(text).split())

    def publish(final=False):
        """verdicts.txt and summary.tsv, written again each time a result is set (item 18c)."""
        results = judge.results
        keys = sorted(results, key=order_key)
        top = list(head) + [("load", Verdict("RECORDED", f"{load_start} at the start"
                                              + (f", {load_average()} at the end" if final else ", still running")))]
        # Item 34 of the fifth message: run, program, inputs and the copy first, as summary.tsv has them.
        lines = [f"{label} {key}: {verdict.kind}" + (f": {verdict.why}" if verdict.why else "") for key, verdict in top]
        lines += [f"{label} {results[n].line(n)}" for n in keys]
        extra = []
        for part, verdict in getattr(judge, "o2_parts", {}).items():
            extra.append((f"2: {part}", verdict))
        if getattr(judge, "o2_others", None):
            extra.append(("2: the other people's lists", judge.o2_others))
        if getattr(judge, "o10_unchecked", None) is not None:
            extra.append(("10: rows not checked", Verdict("RECORDED", str(judge.o10_unchecked))))
        if getattr(judge, "o10_not_tried", None) is not None:
            extra.append(("10: rows with a part not tried", Verdict("RECORDED", str(judge.o10_not_tried))))
        extra.extend(guide_readings(judge.adapter))
        for forced in judge.forced:
            extra.append(("stopped by force", Verdict("RECORDED", forced)))
        for key, verdict in extra:
            lines.append(f"{label} {key}: {verdict.kind}" + (f": {verdict.why}" if verdict.why else ""))
        (out / "verdicts.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
        with open(out / "summary.tsv", "w", encoding="utf-8") as f:
            f.write("copy\tobservation\tverdict\tfirst failure or reason\n")
            for key, verdict in top:
                f.write(f"{options.copy}{suffix}\t{key}\t{verdict.kind}\t{cell(verdict.why)}\n")
            for n in keys:
                f.write(f"{options.copy}{suffix}\t{n}\t{results[n].kind}\t{cell(results[n].why)}\n")
            for key, verdict in extra:
                f.write(f"{options.copy}{suffix}\t{key}\t{verdict.kind}\t{cell(verdict.why)}\n")
        return lines

    judge.publish = publish
    judge.run(only)
    lines = publish(final=True)
    seconds = time.monotonic() - began
    print(f"{label}: finished {now()}, {seconds / 60:.1f} minutes")
    (out / "running-time.txt").write_text(f"{seconds:.0f} seconds\n", encoding="utf-8")
    for line in lines:
        print(line)


def copy_hash(copy):
    """Item 34 of the fifth message: a sha256 over every file of COPIES/<copy>, in the order of their names
    (each file's name, then its bytes)."""
    digest = hashlib.sha256()
    tree = COPIES / copy
    for path in sorted((p for p in tree.rglob("*") if p.is_file()), key=lambda p: str(p.relative_to(tree))):
        digest.update(str(path.relative_to(tree)).encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def guide_readings(adapter):
    """Item 36: every entry of the upgrade list and of the rollback list by its place, so that a step used
    in both counts in both; the return list apart. Item 38: each reading of a word once."""
    rows = []
    kinds = ("as written", "adapted", "left open", "passed over")
    for name, what in (("UPGRADE", "upgrade"), ("ROLLBACK", "rollback"), ("REUPGRADE", "return")):
        counts = {k: 0 for k in kinds}
        for entry in getattr(adapter, name, []):
            counts[entry.get("kind", "passed over")] += 1
        rows.append((f"guide readings, {what}", Verdict("RECORDED", ", ".join(f"{k} {n}" for k, n in counts.items()))))
    sentences = {k: 0 for k in kinds}
    for entry in getattr(adapter, "GUIDE10", []):
        if "sentence" in entry:
            sentences[entry.get("kind", "as written")] += 1
    rows.append(("guide readings, observation 10", Verdict("RECORDED", ", ".join(f"{k} {n}" for k, n in sentences.items()))))
    for reading in getattr(adapter, "READINGS", []):
        rows.append(("reading of words", Verdict("RECORDED", reading)))
    return rows


if __name__ == "__main__":
    main()
