"""Overfitting-guard aid for U11 draft 0.6: list every locator added in draft 0.6 (present in the
working file, absent from the same file at a base revision) that falls on a released probe's window
for one of the four U11 subjects.

Deterministic retrieval aid, not a judgment: the principal reads every hit and decides whether the
0.6 text writes that probe's scenario or expected answer.

Probe windows are taken from every released probe file (probe-set markdown and judge-basis JSONL):
every 'CH [§S] Lnnn[–nnn]' locator in a probe block, and bare 'Lnnn' references attached to the
last chapter named before them. A probe is kept if its header (or subjects and state) names one of
the four subjects. Locators in the drafts are read the same way, line by line.

Usage: python -I probe_window_overlap.py <run_dir> <base_rev> [slack] [any|all]
With 'any', every released probe is used whatever its subjects, but only its withheld locators.
With 'all', every released probe is used whatever its subjects, with every locator in its block
(withheld, conditions and judging basis). This catches the earlier probe sets (P-nnn), whose
withheld field states outcomes without locators.
Writes TSV to stdout: subject, file, line, locator, probe, probe window, probe file.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", newline="\n")
RUN = Path(sys.argv[1])
BASE = sys.argv[2]
SLACK = int(sys.argv[3]) if len(sys.argv) > 3 else 2
MODE = sys.argv[4] if len(sys.argv) > 4 else ''
ANY = MODE in ('any', 'all')
WITHHELD_ONLY = MODE == 'any'
WITHHELD = re.compile(r'\*\*withheld:\*\*(.*?)(?=\n- \*\*\w)', re.S)
SUBJ = {
    'REINHARD': ['Reinhard'], 'KIRCHEIS': ['Kircheis'], 'HILDA': ['Hilda', 'Hildegard'],
    'OBERSTEIN': ['Oberstein'],
}
FILES = {s: [f'drafts/models/LOGH_MACRP_01_MODEL_{s}.md'] for s in SUBJ}
DM = 'drafts/LOGH_MACRP_01_DISCRIMINATION_MATRIX.md'
CH = r'(?:[GM]\d\d-(?:C\d\d|GOLDEN|SILVER|MORNING|DISHONOR))'
LOC = re.compile(r'(' + CH + r')|(?<![\w-])L(\d+)(?:[–-](?:L)?(\d+))?')


def windows(text):
    cur = None
    for m in LOC.finditer(text):
        if m.group(1):
            cur = m.group(1)
            continue
        if cur is None:
            continue
        lo = int(m.group(2))
        hi = int(m.group(3)) if m.group(3) else lo
        yield cur, lo, max(lo, hi)


def probe_blocks():
    for p in sorted(RUN.glob('probes/**/*.md')):
        if 'INDEX' in p.name or 'CORRECTION' in p.name:
            continue
        for part in re.split(r'(?m)^### ', p.read_text(encoding='utf-8'))[1:]:
            head = part.split('\n', 1)[0]
            if WITHHELD_ONLY:
                w = WITHHELD.search(part)
                part = w.group(1) if w else ''
            yield p.relative_to(RUN).as_posix(), head.split('·')[0].strip(), head, part
    for p in sorted(RUN.glob('tests/**/release/*JUDGE_BASIS*.jsonl')) + sorted(RUN.glob('tests/release/*BASIS*.jsonl')):
        for line in p.read_text(encoding='utf-8').splitlines():
            if line.strip():
                o = json.loads(line)
                yield (p.relative_to(RUN).as_posix(), o.get('probe_id', '?'),
                       ' '.join(o.get('subjects', [])) + ' ' + o.get('state', ''),
                       str(o.get('withheld_material', '')) if WITHHELD_ONLY else
                       ' '.join(str(o.get(k, '')) for k in ('withheld_material', 'basis')))


PW = {}
for f, pid, head, text in probe_blocks():
    for s, names in SUBJ.items():
        if ANY or any(n in head for n in names):
            for w in windows(text):
                PW.setdefault(s, set()).add((pid, f) + w)


def locs(text):
    out = {}
    for i, ln in enumerate(text.splitlines(), 1):
        for w in windows(ln):
            out.setdefault(w, i)
    return out


hits = 0
for s in SUBJ:
    for rel in FILES[s] + [DM]:
        new = (RUN / rel).read_text(encoding='utf-8')
        old = subprocess.run(['git', 'show', f'{BASE}:./{rel}'], cwd=RUN, capture_output=True).stdout.decode('utf-8')
        added = {w: i for w, i in locs(new).items() if w not in locs(old)}
        for (ch, lo, hi), i in sorted(added.items(), key=lambda x: x[1]):
            for pid, f, pch, plo, phi in sorted(PW.get(s, [])):
                if ch == pch and lo <= phi + SLACK and hi >= plo - SLACK:
                    hits += 1
                    print(f'{s}\t{Path(rel).name}\tL{i}\t{ch} L{lo}-{hi}\t{pid}\t{pch} L{plo}-{phi}\t{f}')
print(f'# {hits} overlaps (slack {SLACK})', file=sys.stderr)
