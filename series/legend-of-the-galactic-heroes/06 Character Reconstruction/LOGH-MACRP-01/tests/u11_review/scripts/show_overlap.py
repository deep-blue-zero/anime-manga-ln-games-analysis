"""For one subject, print each draft line flagged by probe_window_overlap.py (its 0.6 tag texts only)
and, once per probe, that probe's withheld field and judging basis.
Usage: python -I show_overlap.py <run_dir> <overlap_tsv> <SUBJECT> [basis_chars] [tag_chars]"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RUN, TSV, SUBJ = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
BMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 1200
TMAX = int(sys.argv[5]) if len(sys.argv) > 5 else 900
rows = [l.split('\t') for l in TSV.read_text(encoding='utf-8').splitlines() if l.startswith(SUBJ + '\t')]
TAG = re.compile(r'\[0\.6 \(U11 [^)]*\)[^\]]*\]')
probes = {}
for p in RUN.glob('probes/**/*.md'):
    if 'INDEX' in p.name:
        continue
    for part in re.split(r'(?m)^### ', p.read_text(encoding='utf-8'))[1:]:
        pid = part.split('\n', 1)[0].split('·')[0].strip()
        w = re.search(r'\*\*withheld:\*\*(.*?)(?=\n- \*\*\w)', part, re.S)
        b = re.search(r'\*\*judging_basis:\*\*(.*)', part, re.S)
        probes[pid] = ((w.group(1).strip() if w else '?'), (b.group(1).strip() if b else '?'))
for p in RUN.glob('tests/**/release/*JUDGE_BASIS*.jsonl'):
    for line in p.read_text(encoding='utf-8').splitlines():
        if line.strip():
            o = json.loads(line)
            probes.setdefault(o['probe_id'], (o.get('withheld_material', '?'), o.get('basis', '?')))
by_line = {}
for r in rows:
    _, fname, line, loc, pid, pwin, f = r
    by_line.setdefault((fname, int(line[1:])), set()).add((pid, pwin, loc))
shown = set()
for (fname, n), ps in sorted(by_line.items()):
    src = (RUN / 'drafts' / ('models' if 'MODEL' in fname else '') / fname).read_text(encoding='utf-8').splitlines()[n - 1]
    tags = ' || '.join(t[:TMAX] for t in TAG.findall(src)) or src[:TMAX]
    print(f'=== {fname} L{n}\n{tags}')
    for pid, pwin, loc in sorted(ps):
        print(f'  -> {loc} on {pid} ({pwin})')
    for pid in sorted({p[0] for p in ps}):
        if pid in shown:
            continue
        shown.add(pid)
        w, b = probes.get(pid, ('?', '?'))
        print(f'  [{pid}] WITHHELD: {w[:500]}\n  [{pid}] BASIS: {b[:BMAX]}')
    print()
