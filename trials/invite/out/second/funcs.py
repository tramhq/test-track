"""List top-level functions of copy A's test files that a new copy changed, removed or added."""
import re, sys
from pathlib import Path

def funcs(path):
    out, name, start = {}, None, 0
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"func (?:\([^)]*\) )?(\w+)", line)
        if m:
            name, start = m.group(1), i
        if name and line == "}":
            out[name] = (start + 1, "\n".join(lines[start:i + 1]))
            name = None
    return out

a, n = Path("/home/user/judge/copies/a/board"), Path(sys.argv[1])
files = sorted({p.relative_to(a) for p in a.rglob("*_test.go")} | {p.relative_to(n) for p in n.rglob("*_test.go")})
for rel in files:
    fa = funcs(a / rel) if (a / rel).exists() else {}
    fn = funcs(n / rel) if (n / rel).exists() else {}
    for name in sorted(set(fa) | set(fn)):
        if name not in fn:
            print(f"REMOVED {rel}:{fa[name][0]} {name}")
        elif name not in fa:
            print(f"ADDED   {rel}:{fn[name][0]} {name}")
        elif fa[name][1] != fn[name][1]:
            print(f"CHANGED {rel}: A line {fa[name][0]}, new line {fn[name][0]} {name}")
