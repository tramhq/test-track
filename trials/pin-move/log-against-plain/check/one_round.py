"""One round (one run of each of the six ways) with compare.py's own functions. Nothing else."""
import sys, os
from pathlib import Path
from time import sleep
clone = Path(sys.argv[1]); scratch = Path(sys.argv[2]); out = Path(sys.argv[3])
sys.path.insert(0, str(clone / "trials/pin-move/log-against-plain"))
import compare as c
from compare import judge
scratch.mkdir(parents=True); (out / "runs").mkdir(parents=True)
print(judge.versions(), flush=True)
copy_b = c.export_copy_b(scratch); control = c.control_of(copy_b, scratch)
print("trees", judge.tree_hash(copy_b), judge.tree_hash(control), flush=True)
logged = c.scratch_tram(copy_b, scratch / "tram-logged", judge.COUNTED)
bins = {}
(scratch / "bin").mkdir()
for build, src in (("copy-b", copy_b), ("control", control)):
    b = scratch / "bin"
    bins[(build, "plain")] = (c.build_plain(src, b / f"{build}-plain"), c.build_plain(src, b / f"{build}-plain-seed", judge.HERE / "seed.go"))
    bins[(build, "logged")] = (judge.build(src, b / f"{build}-logged", logged), judge.build(src, b / f"{build}-logged-seed", logged, judge.HERE / "seed.go"))
with open(out / "built-against.txt", "w") as f:
    for (build, kind), (binary, _) in bins.items():
        f.write(f"{binary.name}\n{c.built_against(binary)}\n")
table = open(out / "results.tsv", "w"); table.write("\t".join(c.FIELDS) + "\n")
pairs = open(out / "pairs.tsv", "w"); pairs.write("\t".join(c.PAIR_FIELDS) + "\n")
while c.load() >= 1.0:
    print(f"load {c.load():.2f}, waiting", flush=True); sleep(15)
print(f"load {c.load():.2f} before the first run", flush=True)
from playwright.sync_api import sync_playwright
n = 100
for build in c.BUILDS:
    for way in c.WAYS:
        n += 1
        binary, seeder = bins[(build, "plain" if way == "plain" else "logged")]
        with sync_playwright() as p:
            browser = c.launch(p)
            try:
                c.one_run(browser, n, "checker round 4", build, way, binary, seeder, scratch, out / "runs", pairs, table)
            finally:
                browser.close()
table.close(); pairs.close()
