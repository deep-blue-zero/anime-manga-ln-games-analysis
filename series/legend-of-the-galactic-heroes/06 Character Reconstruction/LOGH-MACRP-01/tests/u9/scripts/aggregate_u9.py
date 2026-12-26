"""Aggregate U9 judgments by judge, arm and test (LOGH-MACRP-01, U9; counts only, no percentages).

Usage: python -I aggregate_u9.py <u9_root>
As aggregate_u6.py (U6), with the U9 judges, per-batch response folders, the judges' notes carried into the data, a
coverage table (designer packet Section 3, with the sealed notes) and the four readings of the U9 test plan, Section 6:
  strict       every judgment, by either judge, in which the revised response is worse than the baseline response
               (outcome, decoy, G abstention items, individuation, voice or calibration) in a U9 probe that names the
               subject; a loss in a multi-character probe attaches to every subject it names;
  outcome-only the primary comparison alone;
  attributed   as strict, except that a loss in a multi-character probe does not attach to a named subject when the notes
               of every judge who rated the loss place its cause only in other named characters' parts. The principal's
               reading of each such note is in macrp_work/attributions_u9.json (optional; until it exists, every
               multi-character loss is listed as pending in macrp_results/U9_ATTRIBUTION_CANDIDATES.json);
  U3 reading   any earlier regression or any U9 regression counts; reported in the results record, not here, because the
               earlier regressions are in run record Section 12.2.
"judge A" and "judge B" are the first and second judge of the probe's half (U9-J1 and U9-J2 for U9-1; U9-J3 and U9-J4).
Reads  macrp_admin/U9-{1,2}_JUDGE_BASIS.jsonl, macrp_work/BLINDING_KEY.json, macrp_work/batch_manifest.json,
       macrp_work/excluded_probes.json (optional: probes whose basis the principal confirmed wrong),
       macrp_work/attributions_u9.json (optional), macrp_test_out/<batch>/<batch>.jsonl, macrp_judging/JUDGMENTS_<J>.jsonl
Writes macrp_results/U9_RESULTS_DATA.json, U9_PER_SUBJECT.json, U9_ATTRIBUTION_CANDIDATES.json, U9_RESULTS_TABLES.md
Ordinals are those of tests/scripts/aggregate_results.py (tranche 4).
"""
import json
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
PAIRS = {'U9-1': ['U9-J1', 'U9-J2'], 'U9-2': ['U9-J3', 'U9-J4']}
JUDGES = [j for v in PAIRS.values() for j in v]
# Subjects of each half and their kind (designer packet Section 3); sealed notes in place of a required type.
KIND = {'Reinhard von Lohengramm': 'full', 'Siegfried Kircheis': 'full', 'Annerose von Grünewald': 'full',
        'Hildegard von Mariendorf': 'full', 'Wolfgang Mittermeyer': 'full', 'Fritz Josef Bittenfeld': 'full',
        'Evangeline Mittermeyer': 'compact', 'Paul von Oberstein': 'full', 'Frederica Greenhill Yang': 'full',
        'Walter von Schönkopf': 'full', 'Job Trunicht': 'full', 'Adrian Rubinsky': 'full',
        'Wilhelm von Littenheim III': 'compact', 'Ivan Konev': 'compact'}
SEALED_NOTES = {'Evangeline Mittermeyer': {'A': 'U9-1 sealed note "Evangeline: no A probe"'},
                'Wilhelm von Littenheim III': {'A': 'U9-2-SN1', 'E': 'U9-2-SN2', 'G': 'U9-2-SN3'}}
key = json.load(open(f'{S}/macrp_work/BLINDING_KEY.json', encoding='utf-8'))['judges']
meta = {}
for h in PAIRS:
    for l in open(f'{S}/macrp_admin/{h}_JUDGE_BASIS.jsonl', encoding='utf-8'):
        if l.strip():
            o = json.loads(l)
            o['half'] = h
            o['comparators'] = [x for x in o['subjects'] if '(comparator' in x]
            o['subjects'] = [x for x in o['subjects'] if '(comparator' not in x]
            meta[o['probe_id']] = o
assert set(s for m in meta.values() for s in m['subjects']) <= set(KIND)
manifest = json.load(open(f'{S}/macrp_work/batch_manifest.json', encoding='utf-8'))
exp = f'{S}/macrp_work/excluded_probes.json'
EXCLUDED = json.load(open(exp, encoding='utf-8')) if os.path.exists(exp) else {}
att = f'{S}/macrp_work/attributions_u9.json'
ATTR = json.load(open(att, encoding='utf-8')) if os.path.exists(att) else []

recog = {}
NONE = re.compile(r'(?i)^\s*(none|no|n/?a|nothing|-|—|no recognition|not recognized)?\s*[.]?\s*$')
for b in manifest['batches']:
    for l in open(f"{S}/macrp_test_out/{b['batch_id']}/{b['batch_id']}.jsonl", encoding='utf-8'):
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
unknown = Counter()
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
        for fld, tab in (('outcome', dict(OUT, NOT_APPLICABLE=None, NO_DIAGNOSTIC_OPPORTUNITY=None)), ('decoy', DEC), ('voice', VOI), ('individuation', IND)):
            v = o.get(fld)
            if v is not None and v not in tab:
                unknown[(j, fld, v)] += 1
        J_[(j, pid, arm)] = {'outcome': o.get('outcome'), 'o': OUT.get(o.get('outcome')), 'ngt': ngt, 'ngt_score': ngt_score,
                             'calibration': o.get('calibration'), 'decoy': o.get('decoy'), 'voice': o.get('voice'),
                             'individuation': o.get('individuation'), 'abstention': o.get('abstention'),
                             'basis_issue': bool(o.get('basis_issue')), 'label': lab, 'note': o.get('note')}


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
    rec = {'probe_id': pid, 'half': m['half'], 'test': m['test'], 'subjects': m['subjects'], 'comparators': m['comparators'], 'state': m.get('state'),
           'excluded': pid in EXCLUDED, 'exclusion_reason': EXCLUDED.get(pid), 'judges': {}}
    for j in PAIRS[m['half']]:
        rv, bl, ct = (J_.get((j, pid, a)) for a in ('revised', 'baseline', 'control'))
        jr = {'revised': rv, 'baseline': bl, 'control': ct, 'rev_vs_base': compare(rv, bl)}
        if ct:
            jr['rev_vs_control'] = cmp(primary(rv), primary(ct))
            jr['base_vs_control'] = cmp(primary(bl), primary(ct))
        jr['basis_issue'] = any(r and r['basis_issue'] for r in (rv, bl, ct))
        rec['judges'][j] = jr
    rec['recognized'] = {a: not NONE.match(recog.get((pid, a), '')) for a in ('revised', 'baseline', 'control') if (pid, a) in recog}
    rows.append(rec)
missing = [(j, r['probe_id'], a) for r in rows for j in PAIRS[r['half']] for a in ('revised', 'baseline') if not r['judges'][j][a]]
os.makedirs(f'{S}/macrp_results', exist_ok=True)
json.dump(rows, open(f'{S}/macrp_results/U9_RESULTS_DATA.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)

counted = [r for r in rows if not r['excluded']]
md = ['# U9 results tables (generated by aggregate_u9.py)', '',
      f"Probes judged: {len(rows)}; excluded for a confirmed basis error: {len(rows) - len(counted)} ({', '.join(r['probe_id'] for r in rows if r['excluded']) or 'none'}).",
      f"Judgments missing for a revised or baseline response: {len(missing)}{' ' + str(missing) if missing else ''}.",
      f"Values outside the rubric: {dict(unknown) or 'none'}.", '']


def wtl(vals):
    c = Counter(v for v in vals if v)
    return f"{c['W']}/{c['T']}/{c['L']}"


def jab(r):
    return PAIRS[r['half']]


md += ['## Revised against baseline, W/T/L per judge and where both judges agree', '',
       'Judge A is U9-J1 for U9-1 and U9-J3 for U9-2; judge B is U9-J2 and U9-J4.', '',
       '| Half | Test | Probes | Judgment | Judge A | Judge B | Both agree (W/T/L) | Disagree |', '|---|---|---|---|---|---|---|---|']
for h in list(PAIRS) + ['all']:
    for test in sorted({r['test'] for r in counted}) + ['all']:
        rs = [r for r in counted if (h == 'all' or r['half'] == h) and (test == 'all' or r['test'] == test)]
        if not rs:
            continue
        for c in COMPS:
            a = [r['judges'][jab(r)[0]]['rev_vs_base'][c] for r in rs]
            b = [r['judges'][jab(r)[1]]['rev_vs_base'][c] for r in rs]
            if not any(a) and not any(b):
                continue
            both = [x for x, y in zip(a, b) if x and x == y]
            dis = sum(1 for x, y in zip(a, b) if x and y and x != y)
            md.append(f"| {h} | {test} | {len(rs)} | {c} | {wtl(a)} | {wtl(b)} | {wtl(both)} | {dis} |")
md += ['', '## Against the no-model control (primary), per judge', '', '| Half | Comparison | Judge A | Judge B |', '|---|---|---|---|']
for h in PAIRS:
    ctl = [r for r in counted if r['half'] == h and any(r['judges'][j].get('rev_vs_control') for j in PAIRS[h])]
    for comp in ('rev_vs_control', 'base_vs_control'):
        md.append(f"| {h} | {comp} ({len(ctl)} probes) | {wtl([r['judges'][PAIRS[h][0]].get(comp) for r in ctl])} | {wtl([r['judges'][PAIRS[h][1]].get(comp) for r in ctl])} |")
md += ['', '## Outcomes by arm (responses), per judge', '', '| Judge | Arm | Outcome counts |', '|---|---|---|']
for h, js in PAIRS.items():
    for j in js:
        for arm in ('revised', 'baseline', 'control'):
            c = Counter(r['judges'][j][arm]['outcome'] for r in counted if r['half'] == h and r['judges'][j][arm])
            if c:
                md.append(f"| {j} | {arm} | {', '.join(f'{k} {v}' for k, v in sorted(c.items()))} |")
md += ['', '## Calibration, decoys, voice and abstention by arm (responses), per judge', '',
       '| Judge | Arm | Calibration | Decoy | Voice | Abstention items correct / total |', '|---|---|---|---|---|---|']
for h, js in PAIRS.items():
    for j in js:
        for arm in ('revised', 'baseline', 'control'):
            rs = [r['judges'][j][arm] for r in counted if r['half'] == h and r['judges'][j][arm]]
            if not rs:
                continue
            cal = Counter(x['calibration'] for x in rs if x['calibration'])
            dec = Counter(x['decoy'] for x in rs if x['decoy'])
            voi = Counter(x['voice'] for x in rs if x['voice'])
            ab = [ab_items(x['abstention']) for x in rs]
            ab = [x for x in ab if x]
            md.append(f"| {j} | {arm} | {', '.join(f'{k} {v}' for k, v in sorted(cal.items())) or '—'} | {', '.join(f'{k} {v}' for k, v in sorted(dec.items())) or '—'} | "
                      f"{', '.join(f'{k} {v}' for k, v in sorted(voi.items())) or '—'} | {sum(x[0] for x in ab)}/{sum(x[1] for x in ab)} |")
md += ['', '## Recognition flags (responses)', '']
rc = Counter(a for r in rows for a, v in r['recognized'].items() if v)
md.append(', '.join(f'{a}: {rc[a]}' for a in ('revised', 'baseline', 'control')))

# Coverage (test plan Section 6, point 3).
md += ['', '## Coverage (designer packet Section 3; test plan Section 6, point 3)', '',
       '| Subject | Kind | A or B | E | G | C | Sealed notes | Coverage |', '|---|---|---|---|---|---|---|---|']
coverage = {}
for s, kind in KIND.items():
    rs = [r for r in counted if s in r['subjects']]
    have = {t: [r['probe_id'] for r in rs if r['test'] == t] for t in ('A', 'B', 'E', 'G', 'C')}
    notes = SEALED_NOTES.get(s, {})
    need = ['AB', 'E', 'G', 'C'] if kind == 'full' else ['AB', 'E', 'G']
    gaps = [t for t in need if not (have['A'] or have['B'] if t == 'AB' else have[t]) and (t if t != 'AB' else 'A') not in notes]
    if not rs:
        status = 'untested (no U9 probe; every required type has a sealed note)' if not gaps else 'not covered'
    else:
        status = 'met' if not gaps else 'gap: ' + ', '.join(gaps)
    coverage[s] = {'kind': kind, 'probes': have, 'sealed_notes': notes, 'gaps': gaps, 'status': status}
    cell = lambda ps: ', '.join(p.split('-')[-1] for p in ps) or '—'
    md.append(f"| {s} | {kind} | {cell(have['A'] + have['B'])} | {cell(have['E'])} | {cell(have['G'])} | {cell(have['C']) if kind == 'full' else (cell(have['C']) + ' (not required)')} | "
              f"{', '.join(f'{t}: {n}' for t, n in notes.items()) or '—'} | {status} |")

# Losses and their attribution.
losses = []
for r in counted:
    for j in jab(r):
        for c, v in r['judges'][j]['rev_vs_base'].items():
            if v == 'L':
                losses.append((r, j, c))
cands = []
for r, j, c in losses:
    if len(r['subjects']) > 1:
        jr = r['judges'][j]
        cands.append({'probe_id': r['probe_id'], 'judge': j, 'comparison': c, 'subjects': r['subjects'],
                      'revised_note': jr['revised']['note'], 'baseline_note': jr['baseline']['note']})
json.dump(cands, open(f'{S}/macrp_results/U9_ATTRIBUTION_CANDIDATES.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
attr = {(a['probe_id'], a['judge'], a['comparison']): a for a in ATTR}
pending = [(c['probe_id'], c['judge'], c['comparison']) for c in cands if (c['probe_id'], c['judge'], c['comparison']) not in attr]


def attaches(r, c, s):
    """Attributed reading: does the (probe, comparison) loss attach to subject s?"""
    if len(r['subjects']) == 1:
        return True
    raters = [j for j in jab(r) if r['judges'][j]['rev_vs_base'][c] == 'L']
    for j in raters:
        a = attr.get((r['probe_id'], j, c))
        if a is None or a['cause_in'] == 'unlocalized' or s in a['cause_in']:
            return True
    return False


md += ['', '## Per subject (test plan Section 6)', '',
       'Strict reading: every judgment, by either judge, in which the revised response is worse than the baseline response (outcome, decoy, G abstention items, '
       'individuation, voice or calibration) in a U9 probe that names the subject; a loss in a multi-character probe attaches to every subject it names. '
       'Outcome-only: the primary comparison alone. Attributed: as strict, except that a multi-character loss does not attach to a subject when the notes of '
       'every judge who rated it place its cause only in other named characters\' parts (the principal\'s reading of each note is in attributions_u9.json). '
       'Comparators are not subjects.', '',
       f'Multi-character losses: {len(cands)}; attribution pending for {len(pending)}.', '',
       '| Subject | Probes | Primary W/T/L (judge A; judge B) | U9 regressions, strict reading | Outcome-only | Attributed reading |', '|---|---|---|---|---|---|']
per_subject = {}
for s in KIND:
    rs = [r for r in counted if s in r['subjects']]
    if not rs:
        per_subject[s] = {'probes': [], 'strict': [], 'outcome_only': [], 'attributed': [], 'coverage': coverage[s]['status']}
        md.append(f"| {s} | — | — | untested | untested | untested |")
        continue
    worse, worse_o, worse_a = [], [], []
    for r in rs:
        for j in jab(r):
            for c, v in r['judges'][j]['rev_vs_base'].items():
                if v == 'L':
                    worse.append(f"{c} {r['probe_id']} ({j})")
                    if c == 'primary':
                        worse_o.append(f"{r['probe_id']} ({j})")
                    if attaches(r, c, s):
                        worse_a.append(f"{c} {r['probe_id']} ({j})")
    per_subject[s] = {'probes': [r['probe_id'] for r in rs], 'strict': worse, 'outcome_only': worse_o, 'attributed': worse_a,
                      'coverage': coverage[s]['status']}
    md.append(f"| {s} | {', '.join(r['probe_id'].replace('U9-', '') + ' ' + r['test'] for r in rs)} | "
              f"{wtl([r['judges'][jab(r)[0]]['rev_vs_base']['primary'] for r in rs])}; {wtl([r['judges'][jab(r)[1]]['rev_vs_base']['primary'] for r in rs])} | "
              f"{', '.join(worse) or '—'} | {', '.join(worse_o) or '—'} | {', '.join(worse_a) or '—'} |")
json.dump(per_subject, open(f'{S}/macrp_results/U9_PER_SUBJECT.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
md += ['', '## Basis issues flagged by judges', '']
for r in rows:
    fl = [j for j in jab(r) if r['judges'][j]['basis_issue']]
    if fl:
        md.append(f"- {r['probe_id']}: flagged by {', '.join(fl)}{' (excluded: ' + str(r['exclusion_reason']) + ')' if r['excluded'] else ''}")
open(f'{S}/macrp_results/U9_RESULTS_TABLES.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(md) + '\n')
print('\n'.join(md))
