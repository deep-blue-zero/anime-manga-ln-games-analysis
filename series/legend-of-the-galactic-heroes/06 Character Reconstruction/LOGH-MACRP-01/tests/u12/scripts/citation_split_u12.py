"""U12 version: split revised-versus-baseline results by whether the frozen draft already cites the probe's basis locators.

As citation_split_u9.py (U9), with three changes:
- sections are read with the corrected pattern that also reads comma-joined sections ("M09-C04 §Ⅰ, §Ⅲ"; recorded in
  tranche 14, run record Section 10);
- subject names carry the U12 forms ("Hildegard von Mariendorf (Hilda)"); comparators are left out, as in the aggregation;
- each probe is classified twice: against the frozen (tested) draft 0.6, and against the draft before U11 (draft 0.5,
  the version whose cited sections the designers were given). A probe that is uncited or mixed before U11 and cited at
  0.6 had its passage brought into the draft by the U11 coverage review, which was made without sight of any U12 probe.
For each probe, the locators in the sealed judging basis are compared with the locators cited in each named subject's
draft, at two levels: chapter (M05-C06, G05-GOLDEN ...) and chapter section (M05-C06 §Ⅲ; ranges expanded). A probe is
'cited' when every subject's draft cites at least one basis locator, 'uncited' when none does, 'mixed' otherwise. A cited
locator does not show that the draft holds the scene, only that it draws on it.

Usage:
  python -I citation_split_u12.py <U12-1_JUDGE_BASIS.jsonl>,<U12-2_JUDGE_BASIS.jsonl> <models-dir 0.6> <models-dir before U11>
         <U12_RESULTS_DATA.json> <out.json>
"""
import collections
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", newline="\n")
CH = r"(?:M\d{2}-(?:C\d{2}|PRO)|G0[1-5]-[A-Z]+(?:-C\d{2})?|G0[1-5]-C\d{2})"
CHAPTER = re.compile(r"\b" + CH + r"\b")
RUN = re.compile(r"\b(" + CH + r")((?:\s*(?:,|、|and|;)?\s*§\s*[Ⅰ-Ⅹ]+(?:\s*[–\-]\s*[Ⅰ-Ⅹ]+)?)+)")
SEC1 = re.compile(r"§\s*([Ⅰ-Ⅹ]+)(?:\s*[–\-]\s*([Ⅰ-Ⅹ]+))?")
ROMAN = "ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ"
KEY = {"Reinhard von Lohengramm": "REINHARD", "Siegfried Kircheis": "KIRCHEIS",
       "Hildegard von Mariendorf (Hilda)": "HILDA", "Paul von Oberstein": "OBERSTEIN"}


def chapters(text):
    return set(CHAPTER.findall(text))


def sections(text):
    out = set()
    for ch, tail in RUN.findall(text):
        for a, b in SEC1.findall(tail):
            i, j = ROMAN.index(a), ROMAN.index(b) if b else ROMAN.index(a)
            out.update(f"{ch} §{ROMAN[k]}" for k in range(i, j + 1))
    return out


def classify(basis_set, model_sets):
    if not basis_set:
        return "no_locator"
    flags = [bool(basis_set & m) for m in model_sets]
    return "cited" if all(flags) else ("uncited" if not any(flags) else "mixed")


def load_models(d):
    out = {}
    for p in Path(d).glob("LOGH_MACRP_01_MODEL_*.md"):
        text = p.read_text(encoding="utf-8")
        out[p.stem.replace("LOGH_MACRP_01_MODEL_", "")] = (chapters(text), sections(text))
    return out


basis_path, m06_dir, m05_dir, results_path, out_path = sys.argv[1:6]
basis = {}
for bp in basis_path.split(","):
    for line in open(bp, encoding="utf-8"):
        if line.strip():
            o = json.loads(line)
            text = json.dumps(o["basis"], ensure_ascii=False)
            basis[o["probe_id"]] = (chapters(text), sections(text))
M = {"0.6": load_models(m06_dir), "before_U11": load_models(m05_dir)}
rows = json.load(open(results_path, encoding="utf-8"))
detail = []
tables = collections.defaultdict(collections.Counter)
for r in rows:
    pid = r["probe_id"]
    subj = [s for s in r["subjects"] if s in KEY]
    rec = {"probe_id": pid, "test": r["test"], "subjects": subj, "excluded": r["excluded"],
           "rev_vs_base": {j: r["judges"][j]["rev_vs_base"]["primary"] for j in sorted(r["judges"])}}
    for ver, models in M.items():
        for level, idx in (("chapter", 0), ("section", 1)):
            cls = classify(basis[pid][idx], [models[KEY[s]][idx] for s in subj])
            rec[f"{level}_{ver}"] = cls
            if not r["excluded"]:
                for j, v in rec["rev_vs_base"].items():
                    tables[(ver, level, j, cls)][v] += 1
    rec["section_cited_through_U11"] = rec["section_before_U11"] != "cited" and rec["section_0.6"] == "cited"
    detail.append(rec)
for k in sorted(tables):
    c = tables[k]
    print(*k, f"{c['W']}/{c['T']}/{c['L']} (n={sum(c.values())})")
print("section-level cited through U11:", [d["probe_id"] for d in detail if d["section_cited_through_U11"]])
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    json.dump(detail, f, ensure_ascii=False, indent=1)
    f.write("\n")
