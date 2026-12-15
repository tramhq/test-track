import re, shutil, subprocess, sys, os
from pathlib import Path
SRC = Path("/home/user/titles-fix/refute/test-track/board")
OUT = Path("/home/user/titles-fix/refute/faults")
def copy(name):
    d = OUT / name
    if d.exists(): shutil.rmtree(d)
    shutil.copytree(SRC, d, ignore=shutil.ignore_patterns("*.sqlite3*", ".env*", ".git", "var", "board", "board.exe"))
    return d
def edit(path, old, new, count=1):
    t = path.read_text(); assert t.count(old) == count, (path, old, t.count(old)); path.write_text(t.replace(old, new))
def page(d, old, new):
    edit(d / "app/views/pages/watch_pins.html", old, new)
def server(d, mode):
    (d / "fault.go").write_text((OUT / "fault.go.in").read_text().replace('"MODE"', f'"{mode}"'))
    edit(d / "main.go", "router.New(database))", "fault(router.New(database)))")
def gen(d):
    subprocess.run(["go", "tool", "tram", "generate"], cwd=d, check=True)
    subprocess.run(["go", "vet", "."], cwd=d, check=True)

POPUP = '''const fresh = open(location.pathname, "_blank")
      while (!(fresh.document && fresh.location.pathname === location.pathname &&
               fresh.document.readyState === "complete")) await new Promise(r => setTimeout(r, 20))
      const html = fresh.document.documentElement.outerHTML
      fresh.close()
      setTimeout(() => read(location.pathname).catch(() => {}), DELAY)
      const page = new DOMParser().parseFromString(html, "text/html")
      const next'''

which = sys.argv[1:]
for name in which:
    d = copy(name)
    if name == "never":
        page(d, "settled = version === current.pinsVersion || await refresh()", "settled = true")
    elif name.startswith("late"):
        page(d, "const html = await read(location.pathname)\n      const page = new DOMParser().parseFromString(html, \"text/html\")\n      const next", POPUP.replace("DELAY", name.split("-")[1]))
    elif name in ("always-old", "one-behind"):
        server(d, name)
    elif name == "cache":
        server(d, "cache")
        page(d, 'async function read(url) {\n      const response = await fetch(url, {\n        cache: "no-store",',
                'async function read(url, cache = "no-store") {\n      const response = await fetch(url, {\n        cache,')
        page(d, "const html = await read(location.pathname)\n      const page = new DOMParser()", 'const html = await read(location.pathname, "force-cache")\n      const page = new DOMParser()')
    gen(d)
    print(name, "ready")
