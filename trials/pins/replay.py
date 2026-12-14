"""Exercise the compiled Board app through its HTML, including a negative control."""

import json
import os
import re
import select
import shutil
import subprocess
import sys
import tempfile
from contextlib import ExitStack, contextmanager
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# BOARD_APP points every replay at another copy of the app. The cases stay the same.
BOARD = Path(os.environ.get("BOARD_APP") or ROOT / "board").resolve()
SCENARIO = (HERE / "scenario.json").read_text(encoding="utf-8")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def build(source, program, package="."):
    subprocess.run(["go", "build", "-buildvcs=false", "-mod=readonly", "-o", program, package],
                   check=True, cwd=source, env=dict(os.environ, GOWORK="off"))


def launch(playwright, *, history=False):
    executable = os.environ.get("CHROME") or shutil.which("chromium") or shutil.which("google-chrome")
    # Playwright's default headless shell and flags can mask history restores.
    browser = playwright.chromium.launch(
        executable_path=executable, channel=None if executable else "chromium",
        ignore_default_args=["--disable-back-forward-cache"] if history else None,
    )
    print("Chromium", browser.version, flush=True)
    return browser


def seed(binary, seeder, database):
    subprocess.run([binary, "migrate"], cwd=database, env={}, check=True)
    credentials = json.loads(subprocess.check_output(
        [seeder], input=SCENARIO, cwd=database, env={}, text=True))
    require(set(credentials) == {"Mira", "Jules", "Lee"}, "incorrect fixture")
    return credentials


def build_controls(work):
    """Keep the real move. Break the list query, then the markup, separately."""
    copy = work / "fault"
    shutil.copytree(BOARD, copy, ignore=shutil.ignore_patterns(
        "*.sqlite3*", ".env*", ".git", "var", "board", "board.exe"))
    model = copy / "app/models/visible_cards.go"
    code = model.read_text(encoding="utf-8")
    original = "query = summaryFields + cardsWithPins + ` WHERE p.id IS NOT NULL ORDER BY p.id DESC`"
    require(code.count(original) == 1, "review the fault injection against this revision")
    model.write_text(code.replace(original, """query = `SELECT c.id, c.board_id, c.title, b.name, TRUE
            FROM pins p JOIN cards c ON c.id = p.card_id JOIN boards b ON b.id = c.board_id
            WHERE p.account_id = $1 ORDER BY p.id DESC`"""), encoding="utf-8")
    build(copy, work / "faulty")
    model.write_text(code, encoding="utf-8")
    view = copy / "app/views/pages/index.html"
    template = view.read_text(encoding="utf-8")
    heading = "<h1>{{ title }}</h1>"
    require(template.count(heading) == 1, "review the hidden detail control")
    hidden = '{{ if pinsVersion != "" }}\n  <span hidden>Notes for Signal</span>\n{{ end }}'
    view.write_text(template.replace(heading, heading + "\n" + hidden), encoding="utf-8")
    subprocess.run(["go", "tool", "tram", "generate"], cwd=copy, check=True,
                   env=dict(os.environ, GOWORK="off"))
    build(copy, work / "hidden")


@contextmanager
def server(binary, database, address="127.0.0.1:0", **settings):
    with subprocess.Popen([binary], cwd=database, env={"ADDR": address, **settings},
                          stdout=subprocess.PIPE, text=True) as child:
        try:
            require(select.select([child.stdout], [], [], 15)[0], "server startup timed out")
            line = child.stdout.readline().strip()
            match = re.fullmatch(r"Listening on (http://127\.0\.0\.1:\d+)", line)
            require(match, f"unexpected startup: {line}")
            yield match[1]
        finally:
            child.terminate()
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
                raise
        require(child.returncode == 0, f"server stopped with {child.returncode}")


def visit(page, path, status=200):
    response = page.goto(path, wait_until="domcontentloaded")
    require(response and response.status == status and urlsplit(response.url).path == path,
            f"GET {path} expected {status}, got {response}")
    return response


def submit(page, button, destination):
    with page.expect_navigation(wait_until="domcontentloaded") as navigation:
        page.get_by_role("button", name=button, exact=True).click()
    result = navigation.value
    require(result and result.status == 200 and urlsplit(result.url).path == destination,
            f"{button} did not reach {destination}: {result}")


def sign_in(page, login):
    visit(page, "/sessions")
    page.get_by_label("Email", exact=True).fill(login["Email"])
    page.get_by_label("Password", exact=True).fill(login["Password"])
    submit(page, "Sign in", "/cards")
    require(login["Email"] in page.locator("nav").inner_text(), "wrong signed-in account")


def move(page, title, destination):
    visit(page, "/cards")
    path = page.get_by_role("link", name=title, exact=True).get_attribute("href")
    visit(page, path)
    page.get_by_label("Move to another board").select_option(label=destination)
    submit(page, "Move card", path)
    require(page.locator("article .board-name").text_content() == destination, "move not confirmed")
    return path


def act(pages, action, actor, item, destination=None):
    page = pages[actor]
    if action == "pin":
        visit(page, "/cards")
        submit(page, f"Pin {item}", "/pins")
    elif action == "move":
        return move(page, item, destination)
    elif action == "revoke":
        visit(page, "/boards")
        button = f"Remove {item} from {destination}"
        submit(page, button, "/boards")
        section = page.locator("section").filter(has=page.get_by_role("heading", name=destination, exact=True))
        require("Only managers have access." in section.inner_text(), "removal not confirmed")
    else:
        raise ValueError(action)


def snapshot(pages):
    titles, bodies = {}, {}
    for name, page in pages.items():
        response = visit(page, "/pins")
        require(response.headers.get("cache-control") == "no-store", f"{name}: cacheable pin page")
        require(f"{name.lower()}@example.test" in page.locator("nav").inner_text(), f"wrong user for {name}")
        require(page.locator("h1").inner_text() == "My pins", f"{name}: not a pin list")
        rows = page.locator("ul.cards > li")
        titles[name] = sorted(rows.locator("h2 a").all_text_contents())
        require(len(titles[name]) == rows.count(), f"{name}: unreadable pin row")
        if not titles[name]:
            require("No pins to show." in page.locator("main").inner_text(), f"{name}: ambiguous empty list")
        bodies[name] = response.text()
    return titles, bodies


def save(output, name, data):
    path = output / (name + ".json")
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path


def compare(path, faulty):
    checked = subprocess.run([sys.executable, HERE / "check.py", path], capture_output=True, text=True)
    if faulty:
        require(checked.returncode == 1 and "FAIL moved for Mira" in checked.stderr
                and "Signal" in checked.stderr, f"fault missed or wrong failure: {checked.stderr}")
        print("Expected rejection:", checked.stderr.strip())
    else:
        require(checked.returncode == 0, checked.stderr)
        print(path.name, checked.stdout.strip())


def contains_detail(body, detail):
    # These are single-word fixture names. "AbortSignal" in a script did
    # not name a card. Keep checking attributes, hidden text and scripts.
    if detail in ("Signal", "Studio"):
        return re.search(rf"\b{detail}\b", unescape(body)) is not None
    return detail in body


def check_access(pages, bodies, path, denied, board):
    stale = []
    for name, page in pages.items():
        if name in denied:
            responses = {"/pins": bodies[name], "/cards": visit(page, "/cards").text(),
                         "/boards": visit(page, "/boards").text(), path: visit(page, path, 404).text()}
            for url, body in responses.items():
                for detail in ("Studio", "Signal", path, f'name="card_id" value="{path.split("/")[-1]}"'):
                    if contains_detail(body, detail):
                        stale.append((name, url, detail))
        else:
            visit(page, path)
            require(page.locator("article .board-name").text_content() == board, "wrong current board")
            require(page.locator("article h1").text_content() == "Signal", "wrong card")
    return stale


def run(browser, work, output, mode):
    faulty = mode == "faulty"
    binary = work / (mode if mode in ("faulty", "hidden") else "server")
    database = work / ("db-" + mode)
    database.mkdir()
    credentials = seed(binary, work / "seed", database)

    with ExitStack() as clients, ExitStack() as servers:
        origin = servers.enter_context(server(binary, database))
        pages = {}
        for name, login in credentials.items():
            context = browser.new_context(base_url=origin)
            clients.callback(context.close)
            page = pages[name] = context.new_page()
            page.set_default_timeout(8000)
            sign_in(page, login)
        require(not any(snapshot(pages)[0].values()), "fixture already has pins")

        observations, stale = {}, []
        for step in json.loads(SCENARIO)["steps"]:
            phase = step["observe"]
            for action in step["actions"]:
                result = act(pages, *action)
                if action[0] == "move":
                    path = result
            observations[phase], bodies = snapshot(pages)
            if mode == "restart":
                servers.close()
                address = urlsplit(origin).netloc
                require(servers.enter_context(server(binary, database, address)) == origin, "origin changed")
                require(snapshot(pages)[0] == observations[phase], f"restart changed {phase} lists")
            if not faulty and phase in ("moved", "revoked"):
                denied = ["Mira"] if phase == "moved" else ["Mira", "Jules"]
                for issue in check_access(pages, bodies, path, denied, "Studio"):
                    stale.append((phase, *issue))

        compare(save(output, mode, observations), faulty)
        if faulty:
            visit(pages["Mira"], path, 404)
            return
        if mode == "hidden":
            expected = [(phase, name, "/pins", "Signal") for phase, name in
                        (("moved", "Mira"), ("revoked", "Mira"), ("revoked", "Jules"))]
            require(sorted(stale) == sorted(expected), f"hidden detail check failed: {stale}")
            print("Expected rejection: hidden Signal in three responses despite matching titles")
            return
        require(not stale, f"stale response details: {stale}")
        require(move(pages["Lee"], "Signal", "Commons") == path, "different card on return")
        returned, _ = snapshot(pages)
        check_access(pages, {}, path, [], "Commons")
        save(output, mode + "-returned", returned)
        require(returned == observations["pinned"], "the return changed saved pins")

        mira = pages["Mira"]
        visit(mira, "/sessions")
        submit(mira, "Sign out", "/sessions")
        sign_in(mira, credentials["Mira"])
        require(snapshot(pages)[0] == returned, "sign-in changed the saved lists")
        submit(mira, "Unpin Signal", "/pins")
        after, _ = snapshot(pages)
        save(output, mode + "-unpin", after)
        require(after == {**returned, "Mira": ["Map"]}, "unpin crossed a user or card boundary")
        print(mode, "return, sign-in, direct reads and personal unpin passed")


def main():
    from playwright.sync_api import sync_playwright

    local = ROOT / ".local"
    local.mkdir(exist_ok=True)
    output = Path(tempfile.mkdtemp(dir=local, prefix="tram."))
    print("Board captures in", output, flush=True)
    with tempfile.TemporaryDirectory() as directory, sync_playwright() as playwright:
        work = Path(directory)
        build(BOARD, work / "server")
        build(BOARD, work / "seed", HERE / "seed.go")
        build_controls(work)
        browser = launch(playwright)
        for mode in ("live", "restart", "faulty", "hidden"):
            run(browser, work, output, mode)
        browser.close()


if __name__ == "__main__":
    main()
