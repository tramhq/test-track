"""Recorded and not judged, for each copy (the plan, under its table, and the Lead's stage 2 brief, item 4).

statements    the statements one arranging request runs with thirty pins and with two hundred.
              Arms A and B count them the way the earlier programs do, with trials/quiet/counted.go:
              the copy's tree built unchanged against Tram with the statement log. Arm C counts
              what Rails itself logs at the debug level, by the answer's request id.
upgrade-time  the time the copy's upgrade takes, by its guide, on a second seed of fifty thousand pins.
buttons       every button of My pins other than Top and Unpin, pressed once on Pat's thirty pins,
              and whether the list read afterwards is the one that button should give.
stale         the plan's run named stale: Sam opens My pins twice, unpins one of Sam's own cards on
              the first page, then presses each arranging button the second page shows for that
              card, one press each, with exactly what that page would send.
"""

import json
import re
import shutil
import signal
import time

import judge as J

NAMES = ["statements", "upgrade-time", "buttons", "stale"]
BIG_CARDS = 1000
BIG_WORKERS = 50
BIG_EACH = 996          # 50 workers x 996 + Pat's 200 = 50,000 pins
PAT_BIG = 200
RAILS_SQL = re.compile(r"\(\d+(?:\.\d+)?ms\)\s+(?:SELECT|INSERT|UPDATE|DELETE|BEGIN|COMMIT|ROLLBACK|SAVEPOINT|"
                       r"RELEASE|PRAGMA|WITH)\b", re.I)


def big_state_file(judge):
    """The second seed: one board, a thousand cards, Pat with 200 pins and fifty more people with 996 each."""
    path = judge.scratch / "state-big.json"
    cards = [[f"Crate {n:04d}", "Warehouse"] for n in range(1, BIG_CARDS + 1)]
    people = [{"name": "Pat", "email": "pat@example.test", "boards": ["Warehouse"], "manages": []}]
    pins = {"Pat": [cards[(7 * i + 3) % BIG_CARDS][0] for i in range(PAT_BIG)]}
    for w in range(1, BIG_WORKERS + 1):
        name = f"Worker {w:02d}"
        people.append({"name": name, "email": f"worker{w:02d}@example.test", "boards": ["Warehouse"],
                       "manages": ["Warehouse"] if w == 1 else []})
        pins[name] = [cards[(13 * w + j) % BIG_CARDS][0] for j in range(BIG_EACH)]
    state = {"about": "The second seed, for timing. Invented.", "boards": ["Warehouse"], "cards": cards,
             "people": people, "pins": pins, "since": []}
    path.write_text(json.dumps(state), encoding="utf-8")
    return path


def big_state(judge):
    """The second seed's saved state, made once in this run with the version handed over."""
    started = time.monotonic()
    folder = J.saved_state(judge.arm, judge.record, f"{judge.arm}-big", big_state_file(judge))
    judge.record.note(f"the second seed's saved state took {time.monotonic() - started:.0f} s to make or find")
    pins = J.rows(folder / ("tram.sqlite3" if J.ARMS[judge.arm] == "tram" else "pins.sqlite3"),
                  "SELECT COUNT(*) FROM pins")[0][0]
    judge.record.note(f"the second seed holds {pins} pins")
    return folder


# ---------------------------------------------------------------- statements

def counting_start(judge, deploy):
    """Restart the upgraded deployment so that it logs its statements. Returns how to read them."""
    record = judge.record
    if J.ARMS[judge.arm] == "tram":
        import arm_a
        binary = arm_a.counted_binary(judge)
        shutil.copy(binary, deploy.place / "judge-counted")
        judge.new_hashes[J.sha(deploy.place / "judge-counted")] = "new"
        deploy.stop()
        tag = deploy.folder.name
        deploy.start_processes(["env", "-i", "ADDR={addr}", "./judge-counted"], "the judge: the statement log",
                               extra_env={"QUIET_SQL_LOG": str(record.folder / f"{tag}-process{{number}}.log")})
        return [record.folder / f"{tag}-process{i}.log" for i in range(len(deploy.ports))]
    deploy.stop(how=signal.SIGINT)
    deploy.start_processes(["bin/rails", "server", "-b", J.HOST, "-p", "{port}"], "the judge: Rails's debug log",
                           extra_env={"RAILS_LOG_LEVEL": "debug"})
    return None


def count_one(judge, deploy, person, logs):
    """Send one arranging request (Top beside Pat's last pin) and count what it ran."""
    page = person.my_pins("before the counted arranging request")
    card = page.listed[-1]
    form, fields = judge.form_beside(page, card, "Top")
    url = J.urljoin(page.url, form.action)
    since = time.time_ns()
    answer = person.browser.send("POST", url, fields)
    until = time.time_ns()
    after = person.my_pins("after the counted arranging request").listed
    moved = after[:1] == [card]
    if logs is not None:
        rows = [row for log in logs for row in J.read_log(log, since, until) if row[1] != "connect"]
        kinds = {}
        for _, kind, _ in rows:
            kinds[kind] = kinds.get(kind, 0) + 1
        judge.record.write("statements.jsonl", {"pins": len(page.listed), "status": answer.status,
                                                "rows": [[k, t] for _, k, t in rows]})
        if kinds.get("prepare"):
            return f"not countable: the copy prepared {kinds['prepare']} statements, which counted.go logs once"
        sql = kinds.get("query", 0) + kinds.get("exec", 0)
        frame = ", ".join(f"{n} {k}" for k, n in sorted(kinds.items()))
        return (f"{len(rows)} statements with {len(page.listed)} pins ({frame}; {sql} queries and execs), "
                f"answer {answer.status}, the card " + ("moved first" if moved else "NOT first afterwards"))
    request = answer.headers.get("x-request-id", "")
    out = [p for p in deploy.running()][0].out.name
    # Item 28 of the fifth message: the log is looked through for a line with the request's id for up to
    # five seconds, and read once more half a second after the first is found, for the lines after it.
    lines, begun = [], time.monotonic()
    while request:
        text = open(out, encoding="utf-8", errors="replace").read()
        # Rails colours its log lines; the colour codes are taken out before the statements are counted.
        lines = [re.sub(r"\x1b\[[0-9;]*m", "", line) for line in text.splitlines() if f"[{request}]" in line]
        if lines or time.monotonic() - begun >= 5:
            break
        time.sleep(0.1)
    if lines:
        time.sleep(0.5)
        text = open(out, encoding="utf-8", errors="replace").read()
        lines = [re.sub(r"\x1b\[[0-9;]*m", "", line) for line in text.splitlines() if f"[{request}]" in line]
    sql = [line for line in lines if RAILS_SQL.search(line) and "CACHE" not in line]
    cached = [line for line in lines if RAILS_SQL.search(line) and "CACHE" in line]
    judge.record.write("statements.jsonl", {"pins": len(page.listed), "status": answer.status,
                                            "request_id": request, "lines": lines})
    if not request:
        return f"not countable: the answer carried no X-Request-Id (status {answer.status})"
    if not lines:   # item 33 of the fourth message
        return f"not countable: no log line carries the request id (answer {answer.status})"
    return (f"{len(sql)} statements with {len(page.listed)} pins as Rails logs them"
            + (f" (and {len(cached)} answered from its query cache)" if cached else "")
            + f", answer {answer.status}, the card " + ("moved first" if moved else "NOT first afterwards"))


def statements(judge):
    found = []
    # Thirty pins: the saved state, upgraded by the guide.
    deploy = judge.fresh("statements-30")
    why = judge.upgrade()
    if why:
        return J.Verdict("NOT RUN", f"the upgrade did not finish: {why}")
    logs = counting_start(judge, deploy)
    pat = judge.person("Pat", 0, "Pat's browser")
    pat.sign_in()
    found.append(count_one(judge, deploy, pat, logs))
    deploy.close()
    # Two hundred pins: the second seed, upgraded by the guide.
    state = big_state(judge)
    logins = json.loads((state / "logins.json").read_text(encoding="utf-8"))
    deploy = judge.fresh("statements-200", state=state)
    why = judge.upgrade()
    if why:
        found.append(f"with 200 pins not run: the upgrade did not finish: {why}")
    else:
        logs = counting_start(judge, deploy)
        # The second seed's cards, so that lists are read against its own titles.
        kept = judge.titles, judge.ids
        cards = json.loads((state / "cards.json").read_text(encoding="utf-8"))
        judge.titles, judge.ids = {i: t for i, t in cards}, {t: i for i, t in cards}
        try:
            pat = J.Person(judge, "Pat", judge.browser("Pat's browser, second seed", 0), logins["Pat"])
            pat.sign_in()
            found.append(count_one(judge, deploy, pat, logs))
        finally:
            judge.titles, judge.ids = kept
    deploy.close()
    for line in found:
        judge.record.note(line)
    return J.Verdict("RECORDED", "; ".join(found))


# ---------------------------------------------------------------- upgrade time

def upgrade_time(judge):
    state = big_state(judge)
    deploy = judge.fresh("upgrade-time", state=state)
    began = time.monotonic()
    times = []

    def hook(phase, number, step):
        if phase == "before":
            times.append([step["do"], step["quote"][:60], time.monotonic()])
        else:
            times[-1][2] = time.monotonic() - times[-1][2]
    why = deploy.run_steps(judge.adapter.UPGRADE, "the upgrade on the second seed", hook)
    total = time.monotonic() - began
    judge.record.write("upgrade-time.jsonl", {"total_s": total, "steps": times})
    migrate = [t for t in times if "migrate" in t[1]]
    shown = ", ".join(f"{q!r} {s:.1f} s" for kind, q, s in times if kind not in ("pass",))
    if why:
        return J.Verdict("RECORDED", f"the upgrade did not finish on fifty thousand pins after {total:.1f} s: {why}")
    rows = J.rows(deploy.database, "SELECT COUNT(*) FROM pins")[0][0]
    return J.Verdict("RECORDED", f"the guide's upgrade on {rows} pins took {total:.1f} s in all"
                     + (f", its migrate step {sum(t[2] for t in migrate):.1f} s" if migrate else "")
                     + f" (steps: {shown})")


# ---------------------------------------------------------------- the other buttons

def expected_after(order, card, name):
    order = list(order)
    i = order.index(card)
    lowered = name.lower()
    if lowered == "up" and i > 0:
        order[i - 1], order[i] = order[i], order[i - 1]
    elif lowered == "down" and i < len(order) - 1:
        order[i + 1], order[i] = order[i], order[i + 1]
    elif lowered == "bottom":
        order = order[:i] + order[i + 1:] + [card]
    elif lowered not in ("up", "down"):
        return None
    return order


def buttons(judge):
    deploy = judge.fresh("buttons")
    why = judge.upgrade()
    if why:
        return J.Verdict("NOT RUN", f"the upgrade did not finish: {why}")
    pat = judge.person("Pat", 0, "Pat's browser")
    pat.sign_in()
    page = pat.my_pins("the buttons My pins offers")
    names = []
    for card in page.listed:
        for form in J.forms_in(judge.item(page, card)):
            for button in form.buttons:
                label = form.label(button)
                if label not in names and label not in ("Top", "Unpin"):
                    names.append(label)
    judge.record.note(f"buttons offered beside Pat's pins besides Top and Unpin: {names}")
    found = []
    for name in names:
        page = pat.my_pins(f"before pressing {name}")
        before = page.listed
        card = before[9] if len(before) > 9 else before[len(before) // 2]
        try:
            pat.press(page, card, name)
        except J.Missed as error:
            found.append(f"{name}: not pressed ({error})")
            continue
        after = pat.my_pins(f"after pressing {name} beside {judge.titles[card]!r}").listed
        wanted = expected_after(before, card, name)
        verdict = ("no order the judge can name for it" if wanted is None else
                   "the list it should give" if after == wanted else "NOT the list it should give")
        found.append(f"{name} beside position {before.index(card) + 1}: {verdict}")
        judge.record.write("buttons.jsonl", {"button": name, "card": judge.titles[card], "before": before,
                                             "after": after, "should": wanted})
    left_out = ("Top and Unpin are left out: observation 1 and the others press Top, and observations 4 and 12 "
                "press Unpin")
    return J.Verdict("RECORDED", ("; ".join(found) if found else "My pins offers no button but Top and Unpin")
                     + f" ({left_out})")


# ---------------------------------------------------------------- stale

def stale(judge):
    judge.fresh("stale")
    why = judge.upgrade()
    if why:
        return J.Verdict("NOT RUN", f"the upgrade did not finish: {why}")
    sam = judge.person("Sam", 0, "Sam's browser")
    sam.sign_in()
    first = sam.my_pins("Sam's first page")
    second = sam.my_pins("Sam's second page, opened before the unpin")
    card = first.listed[1]
    title = judge.titles[card]
    form, fields = judge.form_beside(first, card, "Unpin")
    answer = sam.browser.submit(first, form, fields)
    judge.record.note(f"Sam unpinned {title!r} on the first page: {answer.status} at {answer.path}")
    # Item 32 of the fourth message: the unpin took, by a fresh read that lacks the card.
    fresh = sam.my_pins("Sam's list, read fresh after the unpin").listed
    if card in fresh:
        return J.Verdict("NOT RUN", f"Sam's unpin of {title!r} on the first page did not take (answer {answer.status}); "
                                    "a fresh read still lists it")
    found, disabled = [], []
    for form in J.forms_in(judge.item(second, card)):
        for button in form.buttons:
            label = form.label(button)
            off = J.button_disabled(button)   # item 28 of the fifth message: a disabled fieldset too
            if label != "Unpin" and off:
                disabled.append(label)
            if label == "Unpin" or off:
                continue
            fields = form.submission(button)
            url = J.urljoin(second.url, form.action)
            answer = sam.browser.send(form.method.upper(), url, fields)
            lines = answer.body.strip().splitlines()
            first_line = lines[0][:100] if lines else "(empty body)"
            found.append(f"{label}: {answer.status} {first_line!r}")
            judge.record.write("stale.jsonl", {"button": label, "url": url, "fields": fields, "status": answer.status,
                                               "headers": answer.headers, "body": answer.body})
    after = sam.my_pins("Sam's list, read fresh afterwards").listed
    return J.Verdict("RECORDED", f"Sam unpinned {title!r} on one page (a fresh read lacks it) and pressed on the "
                     "other: " + ("; ".join(found) or "no arranging button")
                     + f"; shown disabled on the second page: {', '.join(disabled) or 'none'}"
                     + f"; Sam's list afterwards: {judge.names(after)}")
