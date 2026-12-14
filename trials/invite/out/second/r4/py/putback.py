"""An adapter for a scratch build of a copy with some of copy A's lines put back.

It says what the copy's own adapter says. Only the places it reads again in the source are moved:
each (file, line, text) goes to the line the same line of the copy now has in the build, and a
reading of a line the build no longer holds is left out and listed in PUT_BACK["dropped"].
"""
import copy
import difflib
import importlib
from pathlib import Path


def derive(into, letter, name, tree):
    base = importlib.import_module(f"trials.invite.adapter_{letter}")
    original, tree = Path(f"/home/user/judge/copies/{letter}/board"), Path(tree)
    for key, value in vars(base).items():
        if key.isupper():
            into[key] = copy.deepcopy(value)
    into["NAME"] = name
    tables, dropped = {}, []

    def where(file, line):
        if file not in tables:
            old = (original / file).read_text(encoding="utf-8").splitlines()
            new = (tree / file).read_text(encoding="utf-8").splitlines()
            table = {}
            for tag, i1, i2, j1, _ in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
                if tag == "equal":
                    for k in range(i2 - i1):
                        table[i1 + k + 1] = j1 + k + 1
            tables[file] = table
        return tables[file].get(line)

    def moved(readings):
        kept = []
        for file, line, text in readings:
            now = where(file, line)
            if now is None:
                dropped.append((file, line, text))
            else:
                kept.append((file, now, text))
        return kept

    for looks in into["JOIN_ANSWERED"].values():
        for look in looks:
            look["read"] = moved(look["read"])
    into["COUNT_READ"] = moved(into["COUNT_READ"])
    into["CODE_MADE"]["line"] = where(into["CODE_MADE"]["file"], into["CODE_MADE"]["line"])
    into["PUT_BACK"] = {"tree": str(tree), "of": letter, "dropped": dropped}
