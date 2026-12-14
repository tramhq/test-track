#!/usr/bin/env python3
"""Print the brief one maintainer of the inheritance trial is given.

Usage: kit/brief.py ARM COPY PORTS SHIM

ARM is a, b or c. COPY is the maintainer's folder, PORTS a range such as
"5700 to 5749", SHIM the folder make-desk.sh printed for the logged commands.
The text comes from maintainer-brief.txt, below its heading lines. For arm c
the replacements its heading lists are made here, and nowhere else.
"""
import sys
from pathlib import Path

DEPLOYED = {
    "a": "it runs as two server processes that share one SQLite file.",
    "b": "it runs as one server process on one SQLite file.",
    "c": "it runs as one server process on one SQLite file.",
}

RUBY = [
    ("application called Board.", "application called Pins."),
    ("* The application, in `{COPY}/board`. It is a Git repository with one\n  commit. Its own guides are `README.md` and `PINS.md` in that folder.",
     "* The application, in `{COPY}/pins`. It is a Git repository with one\n  commit. Its own guide is `README.md` in that folder."),
    ("parts. The second is from the person who runs Board.", "parts. The second is from the person who runs Pins."),
    ("* One fact about how Board is deployed:", "* One fact about how Pins is deployed:"),
    ("* You may read the app's pinned dependencies in the Go module cache and\n  their documentation with `go doc`.",
     "* You may read the app's installed gems in `{COPY}/gems` and their\n  documentation with `ri`."),
    ("* Do not open the `tramhq/test-track` repository or any copy of it. It\n  holds notes that would spoil the exercise.",
     "* Do not open any repository on the network that holds a copy of this\n  app or notes about it."),
    ("* The `go` command on this machine keeps a log of how it is called.",
     "* The `ruby` and `bundle` commands on this machine keep a log of how\n  they are called."),
    ("export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false\nexport PATH={SHIM}:$PATH\nunset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL\ncd {COPY}/board",
     "export GEM_HOME={COPY}/gems GEM_PATH={COPY}/gems BUNDLE_PATH={COPY}/gems\nexport PATH={SHIM}:{COPY}/gems/bin:$PATH\nunset DATABASE_URL RAILS_ENV\ncd {COPY}/pins"),
]


def brief(arm, copy, ports, shim):
    text = (Path(__file__).resolve().parent.parent / "maintainer-brief.txt").read_text()
    text = text[text.index("You are a software maintainer"):]
    if arm == "c":
        for old, new in RUBY:
            if text.count(old) != 1:
                raise SystemExit(f"the brief no longer holds: {old[:50]}")
            text = text.replace(old, new)
    for name, value in (("{DEPLOYED}", DEPLOYED[arm]), ("{COPY}", copy), ("{PORTS}", ports), ("{SHIM}", shim)):
        text = text.replace(name, value)
    if "{" in text.replace("${", ""):
        raise SystemExit("a name in braces is left unfilled")
    return text


if __name__ == "__main__":
    print(brief(*sys.argv[1:5]), end="")
