import sys, glob, statistics, csv
d = sys.argv[1]
F = "run build way pair first_process apart_us joined error_page slower_ms p0_person p0_status p0_location p0_page p0_read p0_ms p1_person p1_status p1_location p1_page p1_read p1_ms error_reasons".split()
table = {r["run"]: r for r in csv.DictReader(open(f"{d}/results.tsv"), delimiter="\t")}
bad = 0
for path in sorted(glob.glob(f"{d}/runs/*.txt")):
    rows = []
    for line in open(path):
        if line.startswith("PAIR\t"):
            rows.append(dict(zip(F, line.rstrip("\n").split("\t")[1:])))
    run = rows[0]["run"]
    # recompute joined from the read fields, not the joined column
    j = [(r["p0_read"] == "accepted") + (r["p1_read"] == "accepted") for r in rows]
    assert all(int(r["joined"]) == x for r, x in zip(rows, j)), path
    sl = [max(float(r["p0_ms"]), float(r["p1_ms"])) for r in rows]
    assert all(abs(float(r["slower_ms"]) - s) < 0.0015 for r, s in zip(rows, sl)), path
    mine = dict(pairs=str(len(rows)), one_joined=str(j.count(1)), both_joined=str(j.count(2)),
                neither_joined=str(j.count(0)), error_pairs=str(sum(r["error_page"] == "yes" for r in rows)),
                median_slower_ms=f"{statistics.median(sl):.3f}",
                neither_answers=str(sum((r["p0_read"] == "neither") + (r["p1_read"] == "neither") for r in rows)))
    t = table[run]
    diff = {k: (v, t[k]) for k, v in mine.items() if v != t[k]}
    reads = sorted(set(r["p0_read"] for r in rows) | set(r["p1_read"] for r in rows))
    print(run, t["build"], t["way"], mine["both_joined"], mine["one_joined"], mine["neither_joined"], mine["error_pairs"], mine["median_slower_ms"], reads, "MISMATCH " + str(diff) if diff else "ok")
    bad += bool(diff)
print("mismatching runs:", bad)
