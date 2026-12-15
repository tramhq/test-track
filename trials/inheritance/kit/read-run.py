"""The Lead's reading aid for a run of record. It changes nothing.

    python3 read-run.py OUT_FOLDER [OUT_FOLDER ...]

For each run folder it prints, observation by observation:
  * from requests.jsonl.gz, every entry with status 0, every entry with a
    status of 400 or more, and every request Chrome says failed, grouped by
    method, path, status and the body's first line, with a count;
  * from notes.txt, every line the program wrote that begins "error page:" or
    "not an error page:", grouped the same way, so that the two can be held
    against each other;
  * every line of notes.txt that speaks of a process that exited, of lists the
    two processes show differently, of a traceback, of something not checked
    or not run.
"""
import collections
import gzip
import json
import pathlib
import re
import sys
from urllib.parse import urlsplit

WATCH = re.compile(r"has exited|exited with|differently|Traceback|stopped on an error|NOT RUN|NOT CHECKED|"
                   r"not checked|was killed|did not stop|time limit|no answer|not made|void", re.I)


def first_line(body):
    lines = (body or "").strip().splitlines()
    return lines[0][:70] if lines else "(empty body)"


def order(name):
    match = re.fullmatch(r"o(\d+)", name)
    return (0, int(match.group(1)), name) if match else (1, 0, name)


for folder in sys.argv[1:]:
    folder = pathlib.Path(folder)
    print(f"==== {folder.name}  ({(folder / 'running-time.txt').read_text().strip()})")
    for part in sorted((p for p in folder.iterdir() if p.is_dir()), key=lambda p: order(p.name)):
        raw = collections.Counter()
        total = 0
        gz = part / "requests.jsonl.gz"
        if gz.exists():
            with gzip.open(gz, "rt", encoding="utf-8") as lines:
                for line in lines:
                    if not line.strip():
                        continue
                    entry = json.loads(line)
                    if "failed" in entry:
                        raw[("Chrome says failed", entry.get("method"), urlsplit(entry.get("url", "")).path,
                             str(entry.get("failed")))] += 1
                        continue
                    if "status" not in entry:
                        continue
                    total += 1
                    status = entry["status"]
                    if status == 0 or status >= 400:
                        who = "Chrome" if str(entry.get("browser", "")).startswith("Chrome") else "program"
                        raw[(who, entry.get("method"), urlsplit(entry.get("url", "")).path, status,
                             first_line(entry.get("body")))] += 1
        printed = collections.Counter()
        watched = []
        notes = part / "notes.txt"
        if notes.exists():
            for line in notes.read_text(encoding="utf-8", errors="replace").splitlines():
                text = line.split("] ", 1)[1] if "] " in line else line
                if text.startswith(("error page:", "not an error page:")):
                    printed[text[:150]] += 1
                elif WATCH.search(text):
                    watched.append(text[:300])
        if not raw and not printed and not watched:
            print(f"  {part.name}: {total} answers, none 0 or 400 and over")
            continue
        print(f"  {part.name}: {total} answers")
        for key, count in sorted(raw.items(), key=str):
            print(f"      raw     {count:3d} x {key}")
        for key, count in sorted(printed.items()):
            print(f"      printed {count:3d} x {key}")
        for text in watched:
            print(f"      note    {text}")
