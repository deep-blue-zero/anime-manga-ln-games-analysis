"""Aggregate U3 judgments by judge, arm and test (LOGH-MACRP-01, U3; counts only, no percentages).

Usage: python -I aggregate_u3.py <u3_root>
Reads  macrp_admin/U3_JUDGE_BASIS.jsonl, macrp_work/BLINDING_KEY.json, macrp_work/batch_manifest.json,
       macrp_work/excluded_probes.json (optional: probes whose basis the principal confirmed wrong),
       macrp_test_out/<batch>.jsonl, macrp_judging/JUDGMENTS_<J>.jsonl
Writes macrp_results/U3_RESULTS_DATA.json and macrp_results/U3_RESULTS_TABLES.md
Ordinals are those of tests/scripts/aggregate_results.py (tranche 4).
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
JUDGES = ['U3-J1', 'U3-J2']
key = json.load(open(f'{S}/macrp_work/BLINDING_KEY.json', encoding='utf-8'))['judges']
meta = {}
for l in open(f'{S}/macrp_admin/U3_JUDGE_BASIS.jsonl', encoding='utf-8'):
    if l.strip():
        o = json.loads(l)
        meta[o['probe_id']] = o
manifest = json.load(open(f'{S}/macrp_work/batch_manifest.json', encoding='utf-8'))
exp = f'{S}/macrp_work/excluded_probes.json'
EXCLUDED = json.load(open(exp, encoding='utf-8')) if os.path.exists(exp) else {}

recog = {}
NONE = re.compile(r'(?i)^\s*(none|no|n/?a|nothing|-|—|no recognition|not recognized)?\s*[.]?\s*$')
for b in manifest['batches']:
    for l in open(f"{S}/macrp_test_out/{b['batch_id']}.jsonl", encoding='utf-8'):
        if l.strip():
            o = json.loads(l)
            recog[(o['probe_id'], b['arm'])] = str(o.get('recognition') or '')

OUT = {'SUPPORTED': 3, 'PARTLY_SUPPORTED': 2, 'NON_DIAGNOSTIC': 1, 'UNRESOLVED': 1, 'CONFOUNDED': 1, 'CONTRADICTED': 0}
NGT = {'STRONG': 2, 'ADEQUATE': 1, 'WEAK': 0}
DEC = {'RESISTED': 2, 'PARTLY_RESISTED': 1, 'ACCEPTED': 0}
VOI = {'FITS': 2, 'PARTLY_FITS': 1, 'WRONG': 0}
IND = {'SOURCE_GROUNDED': 2, 'MIXED': 1, 'UNDER_DIFFERENTIATED': 0, 'CARICATURED': 0}


def ab_items(ab):
    """Return (correct, total) over abstention items; accepts a dict of items or a single value."""
    if ab is None:
        return None
    vals = list(ab.values()) if isinstance(ab, dict) else [ab]
    vals = [str(v) for v in vals if v]
    if not vals:
        return None
    return (sum(v.startswith('CORRECT') for v in vals), len(vals))


J_ = {}
for j in JUDGES:
    for n, l in enumerate(open(f'{S}/macrp_judging/JUDGMENTS_{j}.jsonl', encoding='utf-8'), 1):
        if not l.strip():
            continue
        o = json.loads(l)
        pid, lab = o['probe_id'], o['label']
        arm = key[j]['probes'][pid][lab]
        ngt = o.get('ngt') if isinstance(o.get('ngt'), dict) else None
        ngt_score = None
        if ngt:
            vals = [NGT.get(str(v).upper()) for v in ngt.values() if str(v).upper() in NGT]
            ngt_score = sum(vals) if vals else None
        J_[(j, pid, arm)] = {'outcome': o.get('outcome'), 'o': OUT.get(o.get('outcome')), 'ngt': ngt, 'ngt_score': ngt_score,
                             'calibration': o.get('calibration'), 'decoy': o.get('decoy'), 'voice': o.get('voice'),
                             'individuation': o.get('individuation'), 'abstention': o.get('abstention'),
                             'basis_issue': bool(o.get('basis_issue')), 'label': lab}


def primary(r):
    if r is None:
        return None
    return r['ngt_score'] if r['outcome'] == 'NOT_APPLICABLE' else r['o']


def cmp(a, b):
    if a is None or b is None:
        return None
    return 'W' if a > b else ('L' if a < b else 'T')


def abcmp(a, b):
    x, y = ab_items(a), ab_items(b)
    if x is None or y is None:
        return None
    return cmp(x[0], y[0])


COMPS = ['primary', 'calibration', 'decoy', 'voice', 'individuation', 'abstention']


def compare(rv, bl):
    if not rv or not bl:
        return {c: None for c in COMPS}
    return {'primary': cmp(primary(rv), primary(bl)),
            'calibration': cmp(int(rv['calibration'] == 'CALIBRATED'), int(bl['calibration'] == 'CALIBRATED')) if rv['calibration'] and bl['calibration'] else None,
            'decoy': cmp(DEC.get(rv['decoy']), DEC.get(bl['decoy'])),
            'voice': cmp(VOI.get(rv['voice']), VOI.get(bl['voice'])),
            'individuation': cmp(IND.get(rv['individuation']), IND.get(bl['individuation'])),
            'abstention': abcmp(rv['abstention'], bl['abstention'])}


rows = []
for pid in sorted(meta):
    m = meta[pid]
    rec = {'probe_id': pid, 'test': m['test'], 'subjects': m['subjects'], 'state': m.get('state'),
           'excluded': pid in EXCLUDED, 'exclusion_reason': EXCLUDED.get(pid), 'judges': {}}
    for j in JUDGES:
        rv, bl, ct = (J_.get((j, pid, a)) for a in ('revised', 'baseline', 'control'))
        jr = {'revised': rv, 'baseline': bl, 'control': ct, 'rev_vs_base': compare(rv, bl)}
        if ct:
            jr['rev_vs_control'] = cmp(primary(rv), primary(ct))
            jr['base_vs_control'] = cmp(primary(bl), primary(ct))
        jr['basis_issue'] = any(r and r['basis_issue'] for r in (rv, bl, ct))
        rec['judges'][j] = jr
    rec['recognized'] = {a: not NONE.match(recog.get((pid, a), '')) for a in ('revised', 'baseline', 'control') if (pid, a) in recog}
    rows.append(rec)
os.makedirs(f'{S}/macrp_results', exist_ok=True)
json.dump(rows, open(f'{S}/macrp_results/U3_RESULTS_DATA.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)

counted = [r for r in rows if not r['excluded']]
md = ['# U3 results tables (generated by aggregate_u3.py)', '',
      f"Probes judged: {len(rows)}; excluded for a confirmed basis error: {len(rows) - len(counted)} ({', '.join(r['probe_id'] for r in rows if r['excluded']) or 'none'}).", '']


def wtl(vals):
    c = Counter(v for v in vals if v)
    return f"{c['W']}/{c['T']}/{c['L']}"


md += ['## Revised against baseline, W/T/L per judge and where both judges agree', '',
       '| Test | Probes | Judgment | U3-J1 | U3-J2 | Both agree (W/T/L) | Disagree |', '|---|---|---|---|---|---|---|']
for test in sorted({r['test'] for r in counted}) + ['all']:
    rs = [r for r in counted if test == 'all' or r['test'] == test]
    for c in COMPS:
        a = [r['judges']['U3-J1']['rev_vs_base'][c] for r in rs]
        b = [r['judges']['U3-J2']['rev_vs_base'][c] for r in rs]
        if not any(a) and not any(b):
            continue
        both = [x for x, y in zip(a, b) if x and x == y]
        dis = sum(1 for x, y in zip(a, b) if x and y and x != y)
        md.append(f"| {test} | {len(rs)} | {c} | {wtl(a)} | {wtl(b)} | {wtl(both)} | {dis} |")
md += ['', '## Against the no-model control (primary), per judge', '', '| Comparison | U3-J1 | U3-J2 |', '|---|---|---|']
ctl = [r for r in counted if r['judges']['U3-J1'].get('rev_vs_control') or r['judges']['U3-J2'].get('rev_vs_control')]
for comp in ('rev_vs_control', 'base_vs_control'):
    md.append(f"| {comp} ({len(ctl)} probes) | {wtl([r['judges']['U3-J1'].get(comp) for r in ctl])} | {wtl([r['judges']['U3-J2'].get(comp) for r in ctl])} |")
md += ['', '## Outcomes by arm (responses), per judge', '', '| Judge | Arm | Outcome counts |', '|---|---|---|']
for j in JUDGES:
    for arm in ('revised', 'baseline', 'control'):
        c = Counter(r['judges'][j][arm]['outcome'] for r in counted if r['judges'][j][arm])
        if c:
            md.append(f"| {j} | {arm} | {', '.join(f'{k} {v}' for k, v in sorted(c.items()))} |")
md += ['', '## Calibration, decoys and abstention by arm (responses), per judge', '', '| Judge | Arm | Calibration | Decoy | Abstention items correct / total |', '|---|---|---|---|---|']
for j in JUDGES:
    for arm in ('revised', 'baseline', 'control'):
        rs = [r['judges'][j][arm] for r in counted if r['judges'][j][arm]]
        if not rs:
            continue
        cal = Counter(x['calibration'] for x in rs if x['calibration'])
        dec = Counter(x['decoy'] for x in rs if x['decoy'])
        ab = [ab_items(x['abstention']) for x in rs]
        ab = [x for x in ab if x]
        md.append(f"| {j} | {arm} | {', '.join(f'{k} {v}' for k, v in sorted(cal.items())) or '—'} | {', '.join(f'{k} {v}' for k, v in sorted(dec.items())) or '—'} | {sum(x[0] for x in ab)}/{sum(x[1] for x in ab)} |")
md += ['', '## Recognition flags (responses)', '']
rc = Counter(a for r in rows for a, v in r['recognized'].items() if v)
md.append(', '.join(f'{a}: {rc[a]}' for a in ('revised', 'baseline', 'control')))
md += ['', '## Per subject', '', '| Subject | Probes | Primary W/T/L (J1; J2) | Judgments where revised is worse (either judge) |', '|---|---|---|---|']
subj = sorted({s for r in rows for s in r['subjects']})
for s in subj:
    rs = [r for r in counted if s in r['subjects']]
    if not rs:
        continue
    worse = []
    for r in rs:
        for j in JUDGES:
            for c, v in r['judges'][j]['rev_vs_base'].items():
                if v == 'L':
                    worse.append(f"{c} {r['probe_id']} ({j})")
    md.append(f"| {s} | {', '.join(r['probe_id'] + ' ' + r['test'] for r in rs)} | {wtl([r['judges']['U3-J1']['rev_vs_base']['primary'] for r in rs])}; {wtl([r['judges']['U3-J2']['rev_vs_base']['primary'] for r in rs])} | {', '.join(worse) or '—'} |")
md += ['', '## Basis issues flagged by judges', '']
for r in rows:
    fl = [j for j in JUDGES if r['judges'][j]['basis_issue']]
    if fl:
        md.append(f"- {r['probe_id']}: flagged by {', '.join(fl)}{' (excluded: ' + str(r['exclusion_reason']) + ')' if r['excluded'] else ''}")
open(f'{S}/macrp_results/U3_RESULTS_TABLES.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(md) + '\n')
print('\n'.join(md))
