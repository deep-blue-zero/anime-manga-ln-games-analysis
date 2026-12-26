"""Compare cited_sections_u12.py's section pattern with one that also reads continuation sections
('M09-C04 §Ⅰ, §Ⅲ'; '§Ⅳ and §Ⅴ'). Usage: python -I cited_gap_check.py <models_dir>"""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROMAN = "ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ"
CH = r"(?:M\d{2}-(?:C\d{2}|PRO)|G0[1-5]-[A-Z]+(?:-C\d{2})?|G0[1-5]-C\d{2})"
SEC = r"§\s*([Ⅰ-Ⅹ]+)(?:\s*[–\-]\s*([Ⅰ-Ⅹ]+))?"
OLD = re.compile(r"\b(" + CH + r")\s*" + SEC)
RUN = re.compile(r"\b(" + CH + r")((?:\s*(?:,|、|and|;)?\s*§\s*[Ⅰ-Ⅹ]+(?:\s*[–\-]\s*[Ⅰ-Ⅹ]+)?)+)")
def expand(ch, a, b, out):
    i, j = ROMAN.index(a), ROMAN.index(b) if b else ROMAN.index(a)
    out.update((ch, ROMAN[k]) for k in range(i, j + 1))
for key in sys.argv[2:]:
    t = (Path(sys.argv[1]) / f"LOGH_MACRP_01_MODEL_{key}.md").read_text(encoding="utf-8")
    old, new = set(), set()
    for ch, a, b in OLD.findall(t): expand(ch, a, b, old)
    for ch, tail in RUN.findall(t):
        for a, b in re.findall(SEC, tail): expand(ch, a, b, new)
    miss = sorted(new - old)
    print(key, len(old), len(new), "missed:", ", ".join(f"{c} §{s}" for c, s in miss))
