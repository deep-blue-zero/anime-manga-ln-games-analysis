"""U11: per-subject coverage index of source sections the tested draft does not cite.

Deterministic retrieval aid, not evidence. For each subject, counts surface-name occurrences in every
chapter section of the working-plane Japanese text (section markers are full-width-indented Roman
numerals on their own line; text before the first marker is section '-'), and compares the sections
with the locators the draft model cites (chapter sections, ranges expanded, as in citation_split_u9.py).
A name count is only a proxy for presence on stage: Reinhard is often 皇帝 or 金髪の孺子 without his
name, and a section can name a character who is absent.

Usage: python -I coverage_index_u11.py <text_dir> <models_dir> <out_dir> <min_count>
Writes <out_dir>/U11_COVERAGE_<SUBJECT>.tsv (section, count, chapter_cited, section_cited) and prints a summary.
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROMAN = "ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ"
MARK = re.compile(r"^[\u3000 \t]*([Ⅰ-Ⅹ]+)[\u3000 \t]*$")
CH = r"(?:M\d{2}-(?:C\d{2}|PRO)|G0[1-5]-[A-Z]+(?:-C\d{2})?|G0[1-5]-C\d{2})"
CHAPTER = re.compile(r"\b" + CH + r"\b")
SECTION = re.compile(r"\b(" + CH + r")\s*§\s*([Ⅰ-Ⅹ]+)(?:\s*[–\-]\s*([Ⅰ-Ⅹ]+))?")
SUBJECTS = {
    "REINHARD": ["ラインハルト", "ローエングラム"],
    "KIRCHEIS": ["キルヒアイス"],
    "HILDA": ["ヒルダ", "ヒルデガルド"],
    "OBERSTEIN": ["オーベルシュタイン"],
}

text_dir, models_dir, out_dir, min_count = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4])
out_dir.mkdir(parents=True, exist_ok=True)
secs = {}
for p in sorted(Path(text_dir).glob("*.txt")):
    ch = p.stem
    if ch.endswith("-CAST") or ch == "G05-INTERVIEW":
        continue
    cur, buf, start = "-", [], 1
    lines = p.read_text(encoding="utf-8").split("\n")
    for i, l in enumerate(lines, 1):
        m = MARK.match(l)
        if m:
            secs[(ch, cur)] = ("\n".join(buf), start, i - 1)
            cur, buf, start = m.group(1), [], i
        else:
            buf.append(l)
    secs[(ch, cur)] = ("\n".join(buf), start, len(lines))

for subj, names in SUBJECTS.items():
    mt = (models_dir / f"LOGH_MACRP_01_MODEL_{subj}.md").read_text(encoding="utf-8")
    cited_ch = set(CHAPTER.findall(mt))
    cited_sec = set()
    for ch, a, b in SECTION.findall(mt):
        i, j = ROMAN.index(a), ROMAN.index(b) if b else ROMAN.index(a)
        cited_sec.update((ch, ROMAN[k]) for k in range(i, j + 1))
    rows = []
    for (ch, s), (t, a, b) in secs.items():
        n = sum(t.count(x) for x in names)
        if n >= min_count:
            rows.append((ch, s, n, a, b, ch in cited_ch, (ch, s) in cited_sec))
    rows.sort(key=lambda r: (-r[2], r[0], r[1]))
    with open(out_dir / f"U11_COVERAGE_{subj}.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("section\tlines\tname_count\tchapter_cited\tsection_cited\n")
        for ch, s, n, a, b, cc, sc in rows:
            f.write(f"{ch} §{s}\tL{a}-L{b}\t{n}\t{'yes' if cc else 'no'}\t{'yes' if sc else 'no'}\n")
    unc = [r for r in rows if not r[6]]
    print(subj, "sections>=min:", len(rows), "cited:", len(rows) - len(unc), "uncited:", len(unc),
          "uncited in uncited chapters:", sum(1 for r in unc if not r[5]),
          "uncited lines:", sum(r[4] - r[3] + 1 for r in unc), "| top uncited:",
          ", ".join(f"{r[0]}§{r[1]}({r[2]})" for r in unc[:6]))
