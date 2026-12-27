"""Principal's grep check of the D4 checker's anchors.

For each anchor: it is an exact substring of the named line of the named chapter file;
its occurrences across the corpus; and its count in the expect_absent_in chapter (must be 0).
Prints one line per anchor and a per-row summary. Reads only the chapter text and the anchor file.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

text_dir = Path(sys.argv[1])
anchors = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines() if l.strip()]
files = {p.name: p.read_text(encoding="utf-8").split("\n") for p in sorted(text_dir.glob("*.txt"))}

rows = defaultdict(lambda: {"n": 0, "line_ok": 0, "absent_ok": 0, "absent_checked": 0, "bad": []})
for a in anchors:
    r = rows[a["id"]]
    r["n"] += 1
    lines = files.get(a["file"])
    ok_line = bool(lines) and 1 <= a["line"] <= len(lines) and a["anchor"] in lines[a["line"] - 1]
    r["line_ok"] += ok_line
    corpus_hits = sum(t.count(a["anchor"]) for ls in files.values() for t in ls)
    absent = a.get("expect_absent_in")
    abs_count = None
    if absent:
        if absent in files:
            abs_count = sum(t.count(a["anchor"]) for t in files[absent])
            r["absent_checked"] += 1
            r["absent_ok"] += abs_count == 0
        else:
            abs_count = "no such file"
    if not ok_line or (isinstance(abs_count, int) and abs_count):
        r["bad"].append((a["file"], a["line"], len(a["anchor"]), ok_line, abs_count))
    print(f'{a["id"]}\t{a["file"]}:{a["line"]}\tline_ok={ok_line}\tcorpus={corpus_hits}\tabsent_in={absent}:{abs_count}\tlen={len(a["anchor"])}')

print()
for k in sorted(rows):
    r = rows[k]
    print(f'{k}: anchors {r["n"]}, on named line {r["line_ok"]}, absent-checks {r["absent_ok"]}/{r["absent_checked"]}, problems {r["bad"]}')
