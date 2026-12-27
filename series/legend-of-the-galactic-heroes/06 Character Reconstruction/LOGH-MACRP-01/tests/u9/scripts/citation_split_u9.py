"""U9 version: split revised-versus-baseline results by whether the frozen draft already cites the probe's outcome locator.

Post-hoc analysis, as in tranche 4, U3 and U6 (tests/u6/scripts/citation_split_u6.py); only the inputs differ (the U9 basis
files, one per half; the U9 judge pairs; the alias table needs no new subject). For each probe, the locators in the sealed
judging basis are compared with the locators cited in the frozen (tested) draft of each subject the probe
names, at two levels: chapter (M05-C06, G05-GOLDEN ...) and chapter section (M05-C06 §Ⅲ; ranges expanded).
A probe is 'cited' when every subject's model cites at least one basis locator, 'uncited' when none does,
'mixed' otherwise. A cited locator does not show that the model holds the scene, only that it draws on it.
Comparators are left out, as in the aggregation.

Usage (from the working-plane root):
  python -I citation_split_u9.py <U9-1_JUDGE_BASIS.jsonl>,<U9-2_JUDGE_BASIS.jsonl> <models-dir> <U9_RESULTS_DATA.json> <out.json>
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
    "SIEGFRIED KIRCHEIS": "KIRCHEIS", "ANNEROSE VON GRUNEWALD": "ANNEROSE", "HILDEGARD VON MARIENDORF": "HILDA",
    "WOLFGANG MITTERMEYER": "MITTERMEYER", "OSKAR VON REUENTHAL": "REUENTHAL", "FRITZ JOSEF BITTENFELD": "BITTENFELD",
    "ULRICH KESSLER": "KESSLER", "KARL GUSTAV KEMPF": "KEMPF", "CORNELIUS LUTZ": "LUTZ", "PAUL VON OBERSTEIN": "OBERSTEIN",
    "JULIAN MINTZ": "JULIAN", "FREDERICA GREENHILL YANG": "FREDERICA", "WALTER VON SCHONKOPF": "SCHONKOPF",
    "JOB TRUNICHT": "TRUNICHT", "ADRIAN RUBINSKY": "RUBINSKY", "KLAUS VON LICHTENLADE": "LICHTENLADE",
    "WILHELM VON LITTENHEIM III": "LITTENHEIM",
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
for bp in basis_path.split(","):
    for line in open(bp, encoding="utf-8"):
        o = json.loads(line)
        text = json.dumps(o["basis"], ensure_ascii=False)
        basis[o["probe_id"]] = (chapters(text), sections(text))
models = {}
for p in Path(models_dir).glob("*.md"):
    key = p.stem.replace("LOGH_MACRP_01_MODEL_", "").replace("LOGH_MACRP_01_COMPACT_", "")
    text = p.read_text(encoding="utf-8")
    models[key] = (chapters(text), sections(text))
ALIAS.update({"REINHARD VON LOHENGRAMM": "REINHARD"})
rows = json.load(open(results_path, encoding="utf-8"))
detail = []
tables = {"chapter": collections.defaultdict(collections.Counter), "section": collections.defaultdict(collections.Counter)}
for r in rows:
    pid = r["probe_id"]
    ms = [models[model_key(s)] for s in r["subjects"]]
    rec = {"probe_id": pid, "test": r["test"], "excluded": r["excluded"],
           "rev_vs_base": {j: r["judges"][j]["rev_vs_base"]["primary"] for j in sorted(r["judges"])}}
    for level, idx in (("chapter", 0), ("section", 1)):
        cls = classify(basis[pid][idx], [m[idx] for m in ms])
        rec[level] = cls
        if not r["excluded"]:
            for j, v in rec["rev_vs_base"].items():
                tables[level][(j, cls)][v] += 1
    detail.append(rec)
for level, tab in tables.items():
    for k in sorted(tab):
        c = tab[k]
        print(level, k, f"{c['W']}/{c['T']}/{c['L']} (n={sum(c.values())})")
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    json.dump(detail, f, ensure_ascii=False, indent=1)
    f.write("\n")
