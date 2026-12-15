"""Holds each tree that kit/rebuild.sh made against the hash a saved run prints.

    python3 trials/inheritance/kit/check-trees.py REPO OUT

REPO is a checkout of this repository and OUT the folder rebuild.sh
made. copy_hash below repeats the function of that name in
judge/judge.py: a sha256 over every file of a tree, in the order of
their names, each as its name, a zero byte, its bytes and a zero byte.
The judging program prints the first sixteen characters in the line
"copy:" of every verdicts.txt. For the three apps handed over no run
printed one, and kit/handed-hashes.txt holds theirs.
"""
import hashlib, sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
record = repo / "trials" / "inheritance" / "record"


def copy_hash(tree):
    digest = hashlib.sha256()
    for path in sorted((p for p in tree.rglob("*") if p.is_file()), key=lambda p: str(p.relative_to(tree))):
        digest.update(str(path.relative_to(tree)).encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def saved(run):
    for line in (record / run / "verdicts.txt").read_text(encoding="utf-8").splitlines():
        if " copy: " in line:
            return line.split()[-1], f"record/{run}/verdicts.txt"


handed = repo / "trials" / "inheritance" / "kit" / "handed-hashes.txt"
trees = []
for line in handed.read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        tree, sixteen = line.split()
        trees.append((tree, (sixteen, "kit/handed-hashes.txt")))
for copy, run in (("a1", "a1-2"), ("a2", "a2-1"), ("b1", "b1-2"), ("b2", "b2-1"), ("c1", "c1-2"), ("c2", "c2-1")):
    trees.append((f"copies-first/{copy}", saved(run)))
for copy in ("a1", "a2", "b1", "b2", "c1", "c2"):
    trees.append((f"copies/{copy}", saved(f"final/{copy}-1")))
for run in ("a1-2-F5", "a1-3-F3", "a1-4-F2", "a1-5-F4", "a1-6-F1", "b2-2-F5", "b2-3-F3", "b2-4-F2",
            "c1-2-F5", "c1-3-F3", "c1-4-F2"):
    copy, fault = run.split("-")[0], run.split("-")[-1]
    trees.append((f"faults/{copy}-{fault}", saved(f"final/{run}")))
differ = 0
for tree, (expected, where) in trees:
    mine = copy_hash(out / tree)[:16]
    same = "same" if mine == expected else "DIFFERS"
    differ += mine != expected
    print(f"{tree:20} {mine} {expected} {same} ({where})")
print(f"{differ} of {len(trees)} trees differ")
sys.exit(1 if differ else 0)
