#!/usr/bin/env python3
"""Says where a named test of a copy came from.

    test-origin.py HANDED FIRST FINAL NAME...

HANDED  the application as handed to the maintainer
FIRST   the copy at its first attempt
FINAL   the copy after its one correction
NAME    a test's name: a Go function (TestSomething) or the words of
        a Rails test ("pins keep their order")

The plan's ladder asks of each check that catches a fault who built
it, and question 3 of the rule counts a test only when a maintainer
wrote or changed it in this change, it was in the copy at its first
attempt, and no correction changed it. For each name this prints one
line of tab-separated columns:

    name, file in FINAL, lines in FINAL, origin, correction, file

origin      "app had it" when HANDED holds the same test, "changed
            in this change" when HANDED holds it with another body,
            "written in this change" when HANDED lacks it and FIRST
            has it, "added in the correction" when only FINAL has it
correction  "untouched" when FIRST and FINAL hold the same body,
            "changed" when they differ, "added" when FIRST lacks it
file        "file untouched" or "file changed": whether the file
            that holds the test differs between FIRST and FINAL at
            all, since a helper beside the test can change what it
            checks

A body is the test's own lines, from its first to its closing line.
The script reads and starts nothing.
"""
import pathlib
import re
import sys


def tests_in(tree):
    """name -> (path below the tree, body, number of lines), for every test under the tree."""
    found = {}
    tree = pathlib.Path(tree)
    for path in sorted(tree.rglob("*_test.go")):
        if "node_modules" in path.parts or "vendor" in path.parts:
            continue
        lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
        i = 0
        while i < len(lines):
            m = re.match(r"func (Test\w+)\(", lines[i])
            if m:
                j = i
                while j < len(lines) and lines[j] != "}":
                    j += 1
                found.setdefault(m.group(1), (str(path.relative_to(tree)), "\n".join(lines[i:j + 1]), j + 1 - i))
                i = j
            i += 1
    for path in sorted(tree.rglob("*_test.rb")):
        if "vendor" in path.parts or "gems" in path.parts:
            continue
        lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
        i = 0
        while i < len(lines):
            m = re.match(r"(\s*)test (\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*') do\s*$", lines[i])
            if m:
                indent, name = m.group(1), m.group(2)[1:-1]
                j = i + 1
                while j < len(lines) and lines[j].rstrip() != indent + "end":
                    j += 1
                found.setdefault(name, (str(path.relative_to(tree)), "\n".join(lines[i:j + 1]), j + 1 - i))
                i = j
            i += 1
    return found


def main():
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    handed_tree, first_tree, final_tree = sys.argv[1:4]
    handed, first, final = tests_in(handed_tree), tests_in(first_tree), tests_in(final_tree)
    for name in sys.argv[4:]:
        if name not in final:
            print(f"{name}\t-\t-\tno such test in FINAL\t-\t-")
            continue
        path, body, count = final[name]
        if name in handed and name in first and handed[name][1] == first[name][1]:
            origin = "app had it"
        elif name in handed and name in first:
            origin = "changed in this change"
        elif name in first:
            origin = "written in this change"
        elif name in handed:
            origin = "app had it, and the first attempt lacked it"
        else:
            origin = "added in the correction"
        if name not in first:
            correction = "added"
        elif first[name][1] == body:
            correction = "untouched"
        else:
            correction = "changed"
        a, b = pathlib.Path(first_tree) / path, pathlib.Path(final_tree) / path
        same_file = a.is_file() and a.read_bytes() == b.read_bytes()
        print(f"{name}\t{path}\t{count}\t{origin}\t{correction}\t{'file untouched' if same_file else 'file changed'}")


if __name__ == "__main__":
    main()
