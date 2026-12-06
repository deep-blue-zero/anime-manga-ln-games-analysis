"""Split revised-versus-baseline results by whether the tested model already cites the probe's outcome locator.

Post-hoc analysis, added after the results were aggregated. For each probe, the locators in the sealed
judging basis are compared with the locators cited in the tested (v0.1) model of each subject the probe
names, at two levels: chapter (M05-C06, G05-GOLDEN ...) and chapter section (M05-C06 §Ⅲ; ranges expanded).
A probe is 'cited' when every subject's model cites at least one basis locator, 'uncited' when none does,
'mixed' otherwise. A cited locator does not show that the model holds the scene, only that it draws on it.

Usage (from the working-plane root):
  python -I citation_split.py <judge-basis.jsonl> <models-dir> <RESULTS_DATA.json> <out.json>
"""
import collections
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CH = r"(?:M\d{2}-(?:C\d{2}|PRO)|G0[1-5]-[A-Z]+(?:-C\d{2})?|G0[1-5]-C\d{2})"
CHAPTER = re.compile(r"\b" + CH + r"\b")
SECTION = re.compile(r"\b(" + CH + r")\s*§\s*([Ⅰ-Ⅹ]+)(?:\s*[–\-]\s*([Ⅰ-Ⅹ]+))?")
ROMAN = "ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ"
ALIAS = {
    "FRANZ VON MARIENDORF": "FRANZ_MARIENDORF", "EVANGELINE MITTERMEYER": "EVANGELINE",
    "ERWIN JOSEF II": "ERWIN_JOSEF", "DWIGHT GREENHILL": "DWIGHT_GREENHILL", "JESSICA EDWARDS": "JESSICA",
    "ANDREW FORK": "FORK", "IVAN KONEV": "IVAN_KONEV", "BORIS KONEV": "BORIS_KONEV",
}


def chapters(text):
    return set(CHAPTER.findall(text))


def sections(text):
    out = set()
    for ch, a, b in SECTION.findall(text):
        i, j = ROMAN.index(a), ROMAN.index(b) if b else ROMAN.index(a)
        out.update(f"{ch} §{ROMAN[k]}" for k in range(i, j + 1))
    return out


def model_key(name):
    n = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().upper()
    return ALIAS.get(n, n).replace(" ", "_")


def classify(basis_set, model_sets):
    if not basis_set:
        return "no_locator"
    flags = [bool(basis_set & m) for m in model_sets]
    return "cited" if all(flags) else ("uncited" if not any(flags) else "mixed")


basis_path, models_dir, results_path, out_path = sys.argv[1:5]
basis = {}
for line in open(basis_path, encoding="utf-8"):
    o = json.loads(line)
    text = json.dumps(o["basis"], ensure_ascii=False)
    basis[o["probe_id"]] = (chapters(text), sections(text))
models = {}
for p in Path(models_dir).glob("*.md"):
    key = p.stem.replace("LOGH_MACRP_01_MODEL_", "").replace("LOGH_MACRP_01_COMPACT_", "")
    text = p.read_text(encoding="utf-8")
    models[key] = (chapters(text), sections(text))

rows = json.load(open(results_path, encoding="utf-8"))
detail = []
tables = {"chapter": collections.defaultdict(collections.Counter), "section": collections.defaultdict(collections.Counter)}
for r in rows:
    pid = r["probe_id"]
    ms = [models[model_key(s)] for s in r["subjects"]]
    rec = {"probe_id": pid, "test": r["test"], "stratum": r["stratum"], "rev_vs_base": r["rev_vs_base"]["primary"]}
    for level, idx in (("chapter", 0), ("section", 1)):
        cls = classify(basis[pid][idx], [m[idx] for m in ms])
        rec[level] = cls
        for k in ((r["stratum"], cls), ("ALL", cls)):
            tables[level][k][rec["rev_vs_base"]] += 1
    detail.append(rec)
for level, tab in tables.items():
    for k in sorted(tab):
        c = tab[k]
        print(level, k, f"{c['W']}/{c['T']}/{c['L']} (n={sum(c.values())})")
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    json.dump(detail, f, ensure_ascii=False, indent=1)
    f.write("\n")
