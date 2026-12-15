"""Compare two statement logs line by line with times and literal values left out."""
import difflib, re, sys
from pathlib import Path

def norm(line):
    at, kind, text = line.split("\t", 2)
    text = re.sub(r"'(?:[^']|'')*'", "'?'", text)
    text = re.sub(r"(?<![$\w])\d+(?:\.\d+)?\b", "N", text)
    return f"{kind}\t{text}"

old, new = (Path(p).read_text().splitlines() for p in sys.argv[1:3])
a, b = [norm(l) for l in old], [norm(l) for l in new]
print(f"old: {len(a)} lines, new: {len(b)} lines")
for i, line in enumerate(a, 1):
    print(f"old {i:2d}  {line}")
for i, line in enumerate(b, 1):
    print(f"new {i:2d}  {line}")
print("--- unified diff (old -> new), normalized ---")
diff = list(difflib.unified_diff(a, b, "old-pin", "new-pin", lineterm="", n=1))
print("\n".join(diff) if diff else "identical")
