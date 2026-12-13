"""Tranche 4 results of LOGH-MACRP-01 with co-administered probes in a stratum of their own.

Usage: python -I coadministration_t18.py <run_folder> [<output.json>]

Both probe sets forbid giving two members of an exclusion group to one respondent context (sealed set, judging note 5;
Supplement 1, note 5). The tranche 4 batches did not apply that rule. This script reads the groups from the committed
probe sets and the batches from the committed manifest, moves every probe whose revised or baseline context held a
group partner into the stratum CO_ADMINISTERED, and recomputes the published tables. It re-scores nothing.
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
R = sys.argv[1]
T = os.path.join(R, 'tests')
NGT = {'STRONG': 2, 'ADEQUATE': 1, 'WEAK': 0}


def load(p):
    return json.load(open(os.path.join(T, p), encoding='utf-8'))


groups = defaultdict(set)
for f in ('LOGH_MACRP_01_PROBE_SET.md', 'LOGH_MACRP_01_PROBE_SET_SUPPLEMENT_1.md'):
    for line in open(os.path.join(R, 'probes', f), encoding='utf-8'):
        m = re.match(r'\s*\|\s*([XS]-\d+)\s*\|([^|]*)\|', line)
        if m:
            groups[m.group(1)] |= set(re.findall(r'P-\d{3}', m.group(2)))

breaches, held = [], defaultdict(set)
for b in load('receipts/batch_manifest.json')['batches']:
    for g, members in sorted(groups.items()):
        hit = sorted(set(b['probes']) & members)
        if len(hit) > 1:
            breaches.append({'batch': b['batch_id'], 'arm': b['arm'], 'group': g, 'probes': hit})
            held[b['arm']] |= set(hit)
assert held['revised'] == held['baseline']
co, co_control = held['revised'], held['control']

rows = load('results/RESULTS_DATA.json')
split = {r['probe_id']: r for r in load('results/CITATION_SPLIT.json')}
key = load('judging/BLINDING_KEY.json')['probes']
ngt = defaultdict(dict)
for j in ('J1', 'J2', 'J3', 'J4'):
    for line in open(os.path.join(T, 'judging', f'JUDGMENTS_{j}.jsonl'), encoding='utf-8'):
        o = json.loads(line)
        if isinstance(o.get('ngt'), dict):
            ngt[o['probe_id']][key[o['probe_id']][o['label']]] = {k: NGT[str(v).upper()] for k, v in o['ngt'].items() if str(v).upper() in NGT}
for r in rows:
    r['published_stratum'] = r['stratum']
    if r['probe_id'] in co:
        r['stratum'] = 'CO_ADMINISTERED'
    a, b = ngt[r['probe_id']].get('revised', {}), ngt[r['probe_id']].get('baseline', {})
    for d in ('evidentiary_fidelity', 'internal_consistency', 'individuation', 'justified_transfer'):
        r['rev_vs_base'][f'ngt_{d}'] = None if d not in a or d not in b else 'W' if a[d] > b[d] else 'L' if a[d] < b[d] else 'T'

STRATA = ['SEALED_MASKED', 'POST_INDEX', 'RETROSPECTIVE', 'PARTLY_LEAKED', 'CO_ADMINISTERED']


def wtl(values):
    c = Counter(v for v in values if v)
    n = sum(c.values())
    return f"{c['W']}/{c['T']}/{c['L']} (n={n})" if n else '—'


out = {'breaches': breaches, 'co_administered': {p['probe_id']: p['published_stratum'] for p in rows if p['probe_id'] in co},
       'co_administered_control_context': sorted(co_control), 'tables': {}}
print('groups', len(groups), '| co-administered', len(co), dict(Counter(out['co_administered'].values())), '| control contexts', len(co_control))


def table(name, data):
    out['tables'][name] = data
    print('\n' + name)
    for k, v in data.items():
        print('  ', k, v)


table('T3 primary, by test and stratum', {t: {s: wtl(r['rev_vs_base']['primary'] for r in rows if r['stratum'] == s and t in (r['test'], 'All')) for s in STRATA}
                                          for t in ('A', 'B', 'C', 'D', 'E', 'F', 'G', 'All')})
table('Co-administered probes, primary, by published stratum', {s: wtl(r['rev_vs_base']['primary'] for r in rows if r['probe_id'] in co and r['published_stratum'] == s) for s in STRATA[:4]})
DIMS = ['calibration', 'decoy', 'voice', 'individuation', 'abstention_item2', 'ngt_evidentiary_fidelity', 'ngt_internal_consistency', 'ngt_individuation', 'ngt_justified_transfer']
table('T4 secondary', {d: {'SEALED_MASKED': wtl(r['rev_vs_base'][d] for r in rows if r['stratum'] == 'SEALED_MASKED'),
                           'CO_ADMINISTERED': wtl(r['rev_vs_base'][d] for r in rows if r['stratum'] == 'CO_ADMINISTERED'),
                           'all': wtl(r['rev_vs_base'][d] for r in rows)} for d in DIMS})
ctl = [r for r in rows if 'control' in r]
clean = [r for r in ctl if r['probe_id'] not in co | co_control]
table('T5 against control, no arm co-administered', {t: {'revised': wtl(r['rev_vs_control'] for r in clean if r['test'] == t), 'baseline': wtl(r['base_vs_control'] for r in clean if r['test'] == t),
                                                         'strata': dict(Counter(r['stratum'] for r in clean if r['test'] == t))} for t in 'ABCD'})
table('T7 recognition', {a: {s: f"{sum(r[a]['recognized'] for r in rows if a in r and r['stratum'] == s)} of {sum(a in r and r['stratum'] == s for r in rows)}" for s in STRATA}
                         for a in ('revised', 'baseline', 'control')})
sm = [r for r in rows if r['stratum'] == 'SEALED_MASKED']
for lv in ('chapter', 'section'):
    table(f'Citation split, {lv}, SEALED_MASKED', {c: wtl(r['rev_vs_base']['primary'] for r in sm if split[r['probe_id']][lv] == c) for c in ('cited', 'mixed', 'uncited', 'no_locator')})
table('Uncited sections by test', {t: wtl(r['rev_vs_base']['primary'] for r in sm if r['test'] == t and split[r['probe_id']]['section'] == 'uncited') for t in 'ACDEFG'})
table('Recognition split, SEALED_MASKED', {n: wtl(r['rev_vs_base']['primary'] for r in sm if (r['revised']['recognized'], r['baseline']['recognized']) == k)
                                           for n, k in (('neither', (False, False)), ('revised only', (True, False)), ('baseline only', (False, True)), ('both', (True, True)))})
table('Losses, SEALED_MASKED', {d: [r['probe_id'] for r in sm if r['rev_vs_base'][d] == 'L'] for d in ['primary'] + DIMS})
g2 = {a: Counter(str(r[a]['ab2']) for r in rows if r['test'] == 'G' and r['stratum'] == 'SEALED_MASKED') for a in ('revised', 'baseline')}
table('G item 2 labels, SEALED_MASKED', {a: dict(c) for a, c in g2.items()})
subjects = defaultdict(lambda: defaultdict(list))
for r in rows:
    for s in r['subjects']:
        subjects[s][r['test']].append(r['probe_id'])
table('Subjects whose tranche 4 E or G probe is co-administered', {s: [f'{t} {p}' for t in 'EG' for p in v.get(t, []) if p in co] for s, v in sorted(subjects.items()) if any(p in co for t in 'EG' for p in v.get(t, []))})
out['rows'] = [{'probe_id': r['probe_id'], 'test': r['test'], 'subjects': r['subjects'], 'published_stratum': r['published_stratum'], 'stratum': r['stratum'], 'rev_vs_base': r['rev_vs_base']} for r in rows]
if len(sys.argv) > 2:
    with open(sys.argv[2], 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write('\n')
