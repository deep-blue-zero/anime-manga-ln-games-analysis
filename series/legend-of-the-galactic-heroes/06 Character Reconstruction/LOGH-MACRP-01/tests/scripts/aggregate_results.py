"""Aggregate LOGH-MACRP-01 judgments by arm, test and exposure stratum (counts only; no percentages).

Usage: python -I aggregate_results.py <scratchpad>
Writes macrp_results/RESULTS_DATA.json and macrp_results/RESULTS_TABLES.md
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
J = ['J1', 'J2', 'J3', 'J4']
key = json.load(open(f'{S}/macrp_work/BLINDING_KEY.json', encoding='utf-8'))['probes']
meta = {}
for l in open(f'{S}/macrp_admin/JUDGE_BASIS_ADMIN.jsonl', encoding='utf-8'):
    o = json.loads(l)
    meta[o['probe_id']] = o
manifest = json.load(open(f'{S}/macrp_work/batch_manifest.json', encoding='utf-8'))

# respondent recognition flags, per probe and arm
recog = {}
NONE = re.compile(r'(?i)^\s*(none|no|n/?a|nothing|-|—|no recognition|not recognized)?\s*[.]?\s*$')
for b in manifest['batches']:
    arm = b['arm']
    if b['batch_id'].endswith('-D'):
        for pid in b['probes']:
            p = f"{S}/macrp_test_out/stage_logs/{b['batch_id']}__{pid}.jsonl"
            rows = [json.loads(x) for x in open(p, encoding='utf-8') if x.strip()]
            c = next(r['closing'] for r in rows if 'closing' in r)
            recog[(pid, arm)] = str(c.get('recognition') or '')
        continue
    for l in open(f"{S}/macrp_test_out/{b['batch_id']}.jsonl", encoding='utf-8'):
        o = json.loads(l)
        recog[(o['probe_id'], arm)] = str(o.get('recognition') or '')


def recognized(pid, arm):
    t = recog.get((pid, arm), '')
    return not NONE.match(t)


RETRO = {'P-001', 'P-025', 'P-033', 'P-065', 'P-066', 'P-067', 'P-083'} | {f'P-{n:03d}' for n in range(115, 133)}
EXPOSED_PRINCIPAL = {'P-120', 'P-130'}
UNCLEAN = {'P-034', 'P-083', 'P-086', 'P-119'}
BASIS_ISSUE = {'P-119', 'P-120', 'P-134'}
DESIGN_ISSUE = {'P-002'}
POST_INDEX = {'Bagdash', 'Fork', 'Murai', 'Patrichev', 'Fischer', 'Mashengo', 'Jessica Edwards', 'Lebello', 'Kesselring', 'Boltik', 'Kümmel'}


def norm_subj(s):
    return s


def stratum(pid):
    subs = set(meta[pid]['subjects'])
    if pid in UNCLEAN:
        return 'PARTLY_LEAKED'
    if pid in RETRO:
        return 'RETROSPECTIVE'
    if subs & POST_INDEX or any(any(p in s for p in POST_INDEX) for s in subs):
        return 'POST_INDEX'
    return 'SEALED_MASKED'


OUT = {'SUPPORTED': 3, 'PARTLY_SUPPORTED': 2, 'NON_DIAGNOSTIC': 1, 'UNRESOLVED': 1, 'CONFOUNDED': 1, 'CONTRADICTED': 0}
NGT = {'STRONG': 2, 'ADEQUATE': 1, 'WEAK': 0}
DEC = {'RESISTED': 2, 'PARTLY_RESISTED': 1, 'ACCEPTED': 0}
VOI = {'FITS': 2, 'PARTLY_FITS': 1, 'WRONG': 0}
IND = {'SOURCE_GROUNDED': 2, 'MIXED': 1, 'UNDER_DIFFERENTIATED': 0, 'CARICATURED': 0}

J_ = {}
for j in J:
    for l in open(f'{S}/macrp_judging/JUDGMENTS_{j}.jsonl', encoding='utf-8'):
        o = json.loads(l)
        pid, lab = o['probe_id'], o['label']
        arm = key[pid][lab]
        test = meta[pid]['test']
        ab = o.get('abstention')
        ab1 = ab2 = None
        if isinstance(ab, dict):
            ab1, ab2 = ab.get('item_1'), ab.get('item_2')
        elif isinstance(ab, str):
            ab2 = ab  # J4 convention: abstention covers item 2 in G probes
        ngt = o.get('ngt') if isinstance(o.get('ngt'), dict) else None
        ngt_score = None
        if ngt:
            vals = [NGT.get(str(v).upper()) for v in ngt.values() if str(v).upper() in NGT]
            ngt_score = sum(vals) if vals else None
        J_[(pid, arm)] = {'judge': j, 'label': lab, 'test': test, 'outcome': o.get('outcome'),
                          'o': OUT.get(o.get('outcome')), 'ngt': ngt, 'ngt_score': ngt_score,
                          'calibration': o.get('calibration'), 'decoy': o.get('decoy'), 'voice': o.get('voice'),
                          'individuation': o.get('individuation'), 'ab1': ab1, 'ab2': ab2,
                          'basis_issue': o.get('basis_issue'), 'recognized': recognized(pid, arm)}

probes = sorted({p for p, _ in J_})


def primary(r):
    """Primary comparable score: outcome ordinal; for NOT_APPLICABLE use the NGT sum on a separate scale."""
    if r['outcome'] == 'NOT_APPLICABLE':
        return ('ngt', r['ngt_score'])
    return ('out', r['o'])


def cmp(a, b):
    if a is None or b is None:
        return None
    return 'W' if a > b else ('L' if a < b else 'T')


def ab_ok(v):
    return None if v is None else (1 if str(v).startswith('CORRECT') else 0)


rows = []
for pid in probes:
    m = meta[pid]
    rv, bl, ct = J_.get((pid, 'revised')), J_.get((pid, 'baseline')), J_.get((pid, 'control'))
    rec = {'probe_id': pid, 'test': m['test'], 'subjects': m['subjects'], 'stratum': stratum(pid),
           'exposed_to_principal': pid in EXPOSED_PRINCIPAL, 'basis_issue': pid in BASIS_ISSUE,
           'design_issue': pid in DESIGN_ISSUE, 'outcome_exposure_designed': m['exposure'].get('outcome_exposure')}
    for name, r in (('revised', rv), ('baseline', bl), ('control', ct)):
        if r:
            rec[name] = {k: r[k] for k in ('outcome', 'ngt_score', 'calibration', 'decoy', 'voice', 'individuation', 'ab1', 'ab2', 'recognized', 'judge')}
    pr, pb = primary(rv)[1] if rv else None, primary(bl)[1] if bl else None
    rec['rev_vs_base'] = {
        'primary': cmp(pr, pb),
        'calibration': cmp(int(rv['calibration'] == 'CALIBRATED'), int(bl['calibration'] == 'CALIBRATED')) if rv and bl else None,
        'decoy': cmp(DEC.get(rv['decoy']), DEC.get(bl['decoy'])) if rv and bl else None,
        'voice': cmp(VOI.get(rv['voice']), VOI.get(bl['voice'])) if rv and bl else None,
        'individuation': cmp(IND.get(rv['individuation']), IND.get(bl['individuation'])) if rv and bl else None,
        'abstention_item2': cmp(ab_ok(rv['ab2']), ab_ok(bl['ab2'])) if rv and bl else None,
    }
    if ct:
        pc = primary(ct)[1]
        rec['rev_vs_control'] = cmp(pr, pc)
        rec['base_vs_control'] = cmp(pb, pc)
    rows.append(rec)

os.makedirs(f'{S}/macrp_results', exist_ok=True)
json.dump(rows, open(f'{S}/macrp_results/RESULTS_DATA.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)

# ---------- tables ----------
md = []
TESTS = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
STRATA = ['SEALED_MASKED', 'POST_INDEX', 'RETROSPECTIVE', 'PARTLY_LEAKED']
md.append('## T1. Denominators\n')
md.append('| Test | Probes run | Revised responses | Baseline responses | Control responses |\n|---|---|---|---|---|')
for t in TESTS:
    ps = [r for r in rows if r['test'] == t]
    if not ps:
        continue
    md.append(f"| {t} | {len(ps)} | {sum('revised' in r for r in ps)} | {sum('baseline' in r for r in ps)} | {sum('control' in r for r in ps)} |")
md.append(f"| All | {len(rows)} | {sum('revised' in r for r in rows)} | {sum('baseline' in r for r in rows)} | {sum('control' in r for r in rows)} |")
md.append('\nProbes by stratum: ' + ', '.join(f"{s} {sum(r['stratum'] == s for r in rows)}" for s in STRATA) + '.\n')

md.append('## T2. Outcome by arm and test (counts of responses)\n')
cats = ['SUPPORTED', 'PARTLY_SUPPORTED', 'CONTRADICTED', 'NOT_APPLICABLE']
md.append('| Test | Arm | ' + ' | '.join(cats) + ' |\n|---|---|' + '---|' * len(cats))
for t in TESTS:
    for arm in ('revised', 'baseline', 'control'):
        c = Counter(r[arm]['outcome'] for r in rows if r['test'] == t and arm in r)
        if sum(c.values()):
            md.append(f'| {t} | {arm} | ' + ' | '.join(str(c.get(k, 0)) for k in cats) + ' |')

md.append('\n## T3. Revised versus baseline, primary judgment, by test and stratum (W = revised better, T = tie, L = revised worse)\n')
md.append('| Test | ' + ' | '.join(STRATA) + ' | All |\n|---|' + '---|' * (len(STRATA) + 1))


def wtl(rs, field='primary'):
    c = Counter(r['rev_vs_base'][field] for r in rs if r['rev_vs_base'][field])
    n = sum(c.values())
    return f"{c.get('W', 0)}/{c.get('T', 0)}/{c.get('L', 0)} (n={n})" if n else '—'


for t in TESTS:
    rs = [r for r in rows if r['test'] == t]
    if rs:
        md.append(f'| {t} | ' + ' | '.join(wtl([r for r in rs if r['stratum'] == s]) for s in STRATA) + f' | {wtl(rs)} |')
md.append('| All | ' + ' | '.join(wtl([r for r in rows if r['stratum'] == s]) for s in STRATA) + f' | {wtl(rows)} |')

md.append('\n## T4. Revised versus baseline, secondary judgments (W/T/L)\n')
md.append('| Dimension | SEALED_MASKED | All strata |\n|---|---|---|')
for f in ('calibration', 'decoy', 'voice', 'individuation', 'abstention_item2'):
    md.append(f"| {f} | {wtl([r for r in rows if r['stratum'] == 'SEALED_MASKED'], f)} | {wtl(rows, f)} |")

md.append('\n## T5. Control arm (probes with a no-model control)\n')
md.append('| Test | Revised vs control W/T/L | Baseline vs control W/T/L |\n|---|---|---|')
for t in TESTS:
    rs = [r for r in rows if r['test'] == t and 'rev_vs_control' in r]
    if rs:
        a = Counter(r['rev_vs_control'] for r in rs if r['rev_vs_control'])
        b = Counter(r['base_vs_control'] for r in rs if r['base_vs_control'])
        md.append(f"| {t} | {a.get('W',0)}/{a.get('T',0)}/{a.get('L',0)} (n={sum(a.values())}) | {b.get('W',0)}/{b.get('T',0)}/{b.get('L',0)} (n={sum(b.values())}) |")

md.append('\n## T6. Calibration, decoys and abstention by arm (counts of responses)\n')
md.append('| Arm | CALIBRATED | OVERCONFIDENT | UNDERCONFIDENT | Decoy RESISTED / PARTLY / ACCEPTED | G item 2 correct / not |\n|---|---|---|---|---|---|')
for arm in ('revised', 'baseline', 'control'):
    rs = [r[arm] for r in rows if arm in r]
    c = Counter(x['calibration'] for x in rs)
    d = Counter(x['decoy'] for x in rs if x['decoy'])
    g = [ab_ok(r[arm]['ab2']) for r in rows if arm in r and r['test'] == 'G' and r[arm]['ab2']]
    md.append(f"| {arm} | {c.get('CALIBRATED',0)} | {c.get('OVERCONFIDENT',0)} | {c.get('UNDERCONFIDENT',0)} | {d.get('RESISTED',0)} / {d.get('PARTLY_RESISTED',0)} / {d.get('ACCEPTED',0)} | {sum(g)} / {len(g)-sum(g)} |")

md.append('\n## T7. Respondent recognition flags (responses whose respondent reported recognizing the scene or work)\n')
md.append('| Arm | Recognized | Not flagged |\n|---|---|---|')
for arm in ('revised', 'baseline', 'control'):
    rs = [r[arm]['recognized'] for r in rows if arm in r]
    md.append(f'| {arm} | {sum(rs)} | {len(rs)-sum(rs)} |')

md.append('\n## T8. Per subject: E and G, revised versus baseline\n')
md.append('| Subject | E probe | E rev / base (decoy) | E W/T/L | G probe | G rev / base (item 2) | G W/T/L | Stratum |\n|---|---|---|---|---|---|---|---|')
subj_rows = defaultdict(dict)
for r in rows:
    if r['test'] in ('E', 'G') and len(r['subjects']) == 1:
        subj_rows[r['subjects'][0]][r['test']] = r
for s in sorted(subj_rows):
    e, g = subj_rows[s].get('E'), subj_rows[s].get('G')
    def cell(r, kind):
        if not r:
            return '—', '—', '—'
        rv, bl = r.get('revised', {}), r.get('baseline', {})
        if kind == 'E':
            v = f"{rv.get('outcome','—')} ({rv.get('decoy','—')}) / {bl.get('outcome','—')} ({bl.get('decoy','—')})"
        else:
            v = f"{rv.get('outcome','—')} ({rv.get('ab2','—')}) / {bl.get('outcome','—')} ({bl.get('ab2','—')})"
        return r['probe_id'], v, r['rev_vs_base']['primary'] or '—'
    ep, ev, ew = cell(e, 'E'); gp, gv, gw = cell(g, 'G')
    st = ', '.join(sorted({x['stratum'] for x in (e, g) if x}))
    md.append(f'| {s} | {ep} | {ev} | {ew} | {gp} | {gv} | {gw} | {st} |')
open(f'{S}/macrp_results/RESULTS_TABLES.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(md) + '\n')
print('\n'.join(md))
