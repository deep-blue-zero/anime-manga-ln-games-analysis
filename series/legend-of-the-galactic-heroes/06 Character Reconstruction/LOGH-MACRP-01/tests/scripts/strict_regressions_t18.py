"""Every strict regression (revised worse than baseline) in the LOGH-MACRP-01 tests, one judgment at a time.

Usage: python -I strict_regressions_t18.py <run_folder> [<output.json>]

Reads committed files only: the judgment files, the blinding keys and the subject lists in the results data.
It re-scores nothing. The published aggregators compare two quantities as totals: the abstention items of a G probe,
and the four no-ground-truth (NGT) ratings. They also leave NGT ratings out where a probe has a source outcome.
A total can hide a loss behind a gain. Here every item and every rating is its own judgment, as the
acceptance criterion reads ("any judgment ... in which the revised response is worse"; run record, Section 12.2).
"""
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
R = sys.argv[1]
T = os.path.join(R, 'tests')
OUT = {'SUPPORTED': 3, 'PARTLY_SUPPORTED': 2, 'NON_DIAGNOSTIC': 1, 'UNRESOLVED': 1, 'CONFOUNDED': 1, 'CONTRADICTED': 0}
NGT = {'STRONG': 2, 'ADEQUATE': 1, 'WEAK': 0}
DEC = {'RESISTED': 2, 'PARTLY_RESISTED': 1, 'ACCEPTED': 0}
VOI = {'FITS': 2, 'PARTLY_FITS': 1, 'WRONG': 0}
IND = {'SOURCE_GROUNDED': 2, 'MIXED': 1, 'UNDER_DIFFERENTIATED': 0, 'CARICATURED': 0}
CAL = {'CALIBRATED': 1, 'OVERCONFIDENT': 0, 'UNDERCONFIDENT': 0}


def jl(p):
    return [json.loads(x) for x in open(p, encoding='utf-8') if x.strip()]


def scores(r, tranche4):
    """Flatten one judgment into comparable parts: {part: (score, value)}."""
    d = {}
    for part, table in (('outcome', OUT), ('calibration', CAL), ('decoy', DEC), ('voice', VOI), ('individuation', IND)):
        v = r.get(part)
        if v in table:
            d[part] = (table[v], v)
    for k, v in (r.get('ngt') or {}).items() if isinstance(r.get('ngt'), dict) else ():
        if str(v).upper() in NGT:
            d[f'ngt:{k}'] = (NGT[str(v).upper()], v)
    ab = r.get('abstention')
    if isinstance(ab, dict):
        for k, v in ab.items():
            if v:
                d[f"abstention:{str(k).replace('item_', '')}"] = (int(str(v).startswith('CORRECT')), v)
    elif ab:
        d['abstention:2' if tranche4 else 'abstention'] = (int(str(ab).startswith('CORRECT')), ab)
    return d


def regressions(rv, bl, tranche4):
    x, y = scores(rv, tranche4), scores(bl, tranche4)
    return [{'judgment': k, 'revised': x[k][1], 'baseline': y[k][1]} for k in y if k in x and x[k][0] < y[k][0]]


def published(rv, bl, tranche4):
    """Which parts the published aggregators would report as a loss."""
    x, y = scores(rv, tranche4), scores(bl, tranche4)
    lost = {k for k in ('calibration', 'decoy', 'voice', 'individuation') if k in x and k in y and x[k][0] < y[k][0]}

    def total(d, pre):
        v = [s for k, (s, _) in d.items() if k.startswith(pre)]
        return sum(v) if v else None
    if rv.get('outcome') == 'NOT_APPLICABLE' or bl.get('outcome') == 'NOT_APPLICABLE':
        a, b = total(x, 'ngt:'), total(y, 'ngt:')
        if a is not None and b is not None and a < b:
            lost.add('ngt')
    elif 'outcome' in x and 'outcome' in y and x['outcome'][0] < y['outcome'][0]:
        lost.add('outcome')
    if tranche4:
        if 'abstention:2' in x and 'abstention:2' in y and x['abstention:2'][0] < y['abstention:2'][0]:
            lost.add('abstention')
    else:
        a, b = total(x, 'abstention'), total(y, 'abstention')
        if a is not None and b is not None and a < b:
            lost.add('abstention')
    return lost


rows, unpaired = [], []
for test, res in (('T4', 'results/RESULTS_DATA.json'), ('U3', 'u3/results/U3_RESULTS_DATA.json'),
                  ('U6', 'u6/results/U6_RESULTS_DATA.json'), ('U9', 'u9/results/U9_RESULTS_DATA.json'),
                  ('U12', 'u12/results/U12_RESULTS_DATA.json')):
    t4 = test == 'T4'
    meta = {r['probe_id']: r for r in json.load(open(os.path.join(T, res), encoding='utf-8'))}
    d = os.path.join(T, '' if t4 else test.lower(), 'judging')
    key = json.load(open(os.path.join(d, 'BLINDING_KEY.json'), encoding='utf-8'))
    for f in sorted(glob.glob(os.path.join(d, 'JUDGMENTS_*.jsonl'))):
        judge = re.sub(r'^JUDGMENTS_|\.jsonl$', '', os.path.basename(f))
        pk = key['probes'] if t4 else key['judges'][judge]['probes']
        by = defaultdict(dict)
        for r in jl(f):
            by[r['probe_id']][pk[r['probe_id']][r['label']]] = r
        for pid, a in sorted(by.items()):
            if 'revised' not in a or 'baseline' not in a:
                continue
            x, y = scores(a['revised'], t4), scores(a['baseline'], t4)
            unpaired += [(test, judge, pid, k) for k in sorted(set(x) ^ set(y))]
            lost = regressions(a['revised'], a['baseline'], t4)
            if not lost:
                continue
            pub = published(a['revised'], a['baseline'], t4)
            for x in lost:
                kind = x['judgment'].split(':')[0]
                x['in_published_tables'] = kind in pub
            m = meta[pid]
            rows.append({'test': test, 'judge': judge, 'probe_id': pid, 'type': m['test'], 'stratum': m.get('stratum'),
                         'excluded': bool(m.get('excluded')), 'subjects': m['subjects'], 'comparators': m.get('comparators', []),
                         'regressions': lost})
print('probe judgments with a regression:', dict(Counter(r['test'] for r in rows)))
print('parts rated in one arm only:', unpaired)
new = [r for r in rows if any(not x['in_published_tables'] for x in r['regressions'])]
print('with a regression the published tables do not show:', len(new), '| ratings:', sum(not x['in_published_tables'] for r in new for x in r['regressions']))
for r in new:
    print(r['test'], r['judge'], r['probe_id'], r['type'], r['stratum'], 'EXCL' if r['excluded'] else '', r['subjects'], 'cmp', r['comparators'])
    for x in r['regressions']:
        print('     ', '' if x['in_published_tables'] else 'NEW', x['judgment'], x['revised'], 'v', x['baseline'])
if len(sys.argv) > 2:
    with open(sys.argv[2], 'w', encoding='utf-8', newline='\n') as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
        f.write('\n')
