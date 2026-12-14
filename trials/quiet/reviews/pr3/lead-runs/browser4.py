"""Reviewer scratch: count the page's requests for (a) a return to the tab with no change and
(b) the page's own Unpin, on this build and on the previous build. Usage: python browser4.py BINARY"""
import os, re, signal, socket, subprocess, sys, time, urllib.parse
from playwright.sync_api import sync_playwright
S = "$S/f6"
BINARY = sys.argv[1]
DB = S + "/run/four-" + BINARY
PORT = 3873 if BINARY == "board-before" else 3874
P = f"http://127.0.0.1:{PORT}"
LEO = ("leo@example.test", "leo-review-password-12")
T0 = time.monotonic()
now = lambda: round(time.monotonic() - T0, 2)
log = open(f"{S}/run/four-{BINARY}.log", "wb")
child = subprocess.Popen([f"{S}/bin/{BINARY}"], cwd=DB, env={"ADDR": f"127.0.0.1:{PORT}", "PATH": os.environ["PATH"]}, stdout=log, stderr=log)
try:
    for _ in range(100):
        try:
            socket.create_connection(("127.0.0.1", PORT), timeout=0.2).close(); break
        except OSError:
            time.sleep(0.05)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), headless=True)
        page = browser.new_context().new_page()
        page.goto(P + "/sessions")
        page.fill("input[name=email]", LEO[0]); page.fill("input[name=password]", LEO[1])
        page.click("form[action='/sessions'] button"); page.wait_for_url(re.compile(r"/cards$"))
        for card in (1, 2):
            page.goto(P + f"/cards/{card}")
            if page.locator("form.pin button[value=true]").count():
                page.click("form.pin button[value=true]"); page.wait_for_load_state("load")
        page.goto(P + "/pins")
        page.wait_for_timeout(1200)
        rows = []
        page.on("request", lambda r: rows.append((now(), r.method, urllib.parse.urlsplit(r.url).path, r.resource_type)))
        page.on("websocket", lambda ws: rows.append((now(), "WS-new", "", "")))
        mark = now()
        page.evaluate("""() => { Object.defineProperty(document, 'hidden', {configurable: true, get: () => true}); document.dispatchEvent(new Event('visibilitychange')) }""")
        page.wait_for_timeout(500)
        page.evaluate("""() => { delete document.hidden; document.dispatchEvent(new Event('visibilitychange')) }""")
        page.wait_for_timeout(1500)
        print(f"[{BINARY}] hide, then return 0.5s later with nothing changed; requests in the next 1.5s:")
        for r in rows:
            if r[0] >= mark: print("    +%5.2f" % (r[0] - mark), *r[1:])
        rows.clear()
        mark = now()
        page.click("#unpin-2")
        page.wait_for_load_state("load")
        page.wait_for_timeout(1500)
        print(f"[{BINARY}] the page's own Unpin; requests in the next 1.5s:")
        for r in rows:
            print("    +%5.2f" % (r[0] - mark), *r[1:])
        browser.close()
finally:
    child.send_signal(signal.SIGTERM)
    try:
        child.wait(timeout=10)
    except subprocess.TimeoutExpired:
        child.kill()
