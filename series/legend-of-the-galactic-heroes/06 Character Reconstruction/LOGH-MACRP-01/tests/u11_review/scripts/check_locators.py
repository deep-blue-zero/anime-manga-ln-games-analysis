"""Check 'CH §S Lnnn' locators in a file against the section split of the working-plane text.
Usage: python -I check_locators.py <text_dir> <file>"""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
MARK = re.compile(r"^[\u3000 \t]*([Ⅰ-Ⅹ]+)[\u3000 \t]*$")
td, f = Path(sys.argv[1]), sys.argv[2]
secmap = {}
def sec_of(ch, n):
    if ch not in secmap:
        p = td / f"{ch}.txt"
        if not p.exists():
            return None
        cur, out = "-", []
        for line in p.read_text(encoding="utf-8").split("\n"):
            m = MARK.match(line)
            if m:
                cur = m.group(1)
            out.append(cur)
        secmap[ch] = out
    L = secmap[ch]
    return L[n - 1] if 0 < n <= len(L) else "OUT"
txt = open(f, encoding="utf-8").read()
pat = re.compile(r"\b((?:[GM]\d\d)-C\d\d)\s*§\s*([Ⅰ-Ⅹ]+)\s+L(\d+)(?:[–\-](\d+))?")
bad = 0
for m in pat.finditer(txt):
    ch, s, a, b = m.group(1), m.group(2), int(m.group(3)), m.group(4)
    got = {sec_of(ch, a)} | ({sec_of(ch, int(b))} if b else set())
    ok = got == {s}
    bad += not ok
    print(("OK  " if ok else "BAD ") + m.group(0) + ("" if ok else f"  -> {sorted(map(str,got))}"))
print("bad:", bad)
