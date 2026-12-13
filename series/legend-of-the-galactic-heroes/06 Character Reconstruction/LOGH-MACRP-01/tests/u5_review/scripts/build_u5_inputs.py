"""Build the U5 reviewer inputs: one item file per group with every losing judgment
(revised worse than baseline) for the 22 non-accepted subjects, plus tested and current
drafts, diffs and reference material. Usage: build_u5_inputs.py <run_dir> <scratchpad> <out_dir>"""
import ast
import difflib
import hashlib
import json
import pathlib
import shutil
import sys
import unicodedata

RUN = pathlib.Path(sys.argv[1])
SP = pathlib.Path(sys.argv[2])
OUT = pathlib.Path(sys.argv[3])

FILES = {
    'Kircheis': 'MODEL_KIRCHEIS', 'Hilda': 'MODEL_HILDA', 'Julian': 'MODEL_JULIAN',
    'Frederica': 'MODEL_FREDERICA', 'Annerose': 'MODEL_ANNEROSE',
    'Reinhard': 'MODEL_REINHARD', 'Kessler': 'MODEL_KESSLER', 'Lutz': 'COMPACT_LUTZ',
    'Kempf': 'COMPACT_KEMPF',
    'Mittermeyer': 'MODEL_MITTERMEYER', 'Reuenthal': 'MODEL_REUENTHAL',
    'Evangeline Mittermeyer': 'COMPACT_EVANGELINE', 'Bittenfeld': 'MODEL_BITTENFELD',
    'Oberstein': 'MODEL_OBERSTEIN', 'Trunicht': 'MODEL_TRUNICHT', 'Rubinsky': 'MODEL_RUBINSKY',
    'Lichtenlade': 'COMPACT_LICHTENLADE', 'Littenheim': 'COMPACT_LITTENHEIM',
    'Schönkopf': 'MODEL_SCHONKOPF', 'Murai': 'COMPACT_MURAI', 'Ivan Konev': 'COMPACT_IVAN_KONEV',
    'Boris Konev': 'COMPACT_BORIS_KONEV',
}
GROUPS = {
    1: ['Kircheis', 'Hilda', 'Julian', 'Frederica', 'Annerose'],
    2: ['Reinhard', 'Kessler', 'Lutz', 'Kempf'],
    3: ['Mittermeyer', 'Reuenthal', 'Evangeline Mittermeyer', 'Bittenfeld'],
    4: ['Oberstein', 'Trunicht', 'Rubinsky', 'Lichtenlade', 'Littenheim'],
    5: ['Schönkopf', 'Murai', 'Ivan Konev', 'Boris Konev'],
}
TARGET = set(FILES)
assert sorted(s for g in GROUPS.values() for s in g) == sorted(TARGET) and len(TARGET) == 22


def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()


def norm(name):
    n = fold(name)
    if 'evangeline' in n:
        return 'Evangeline Mittermeyer'
    for k in FILES:
        if fold(k.split()[0]) in n and k != 'Evangeline Mittermeyer':
            if k in ('Ivan Konev', 'Boris Konev'):
                return k
            return k
    return name


def jl(p):
    return [json.loads(x) for x in pathlib.Path(p).read_text(encoding='utf-8').splitlines() if x.strip()]


def lit(v):
    if isinstance(v, str):
        try:
            return ast.literal_eval(v)
        except Exception:
            return v
    return v


def render(v, depth=0):
    v = lit(v)
    if isinstance(v, dict):
        out = []
        for k, x in v.items():
            x = lit(x)
            if isinstance(x, (dict, list)):
                out.append(f"{'  ' * depth}- **{k}:**")
                out.append(render(x, depth + 1))
            else:
                body = str(x)
                if '\n' in body:
                    out.append(f"{'  ' * depth}- **{k}:**\n\n{body}\n")
                else:
                    out.append(f"{'  ' * depth}- **{k}:** {body}")
        return '\n'.join(out)
    if isinstance(v, list):
        return '\n'.join(f"{'  ' * depth}- {render(x, depth + 1).strip() if isinstance(x, (dict, list)) else x}" for x in v)
    return str(v)


def by_probe(rows):
    d = {}
    for r in rows:
        d.setdefault(r['probe_id'], []).append(r)
    return d


# ---------- tranche 4 ----------
T4 = json.loads((RUN / 'tests/results/RESULTS_DATA.json').read_text(encoding='utf-8'))
key4 = json.loads((RUN / 'tests/judging/BLINDING_KEY.json').read_text(encoding='utf-8'))['probes']
judg4 = {}
for j in ('J1', 'J2', 'J3', 'J4'):
    for r in jl(RUN / f'tests/judging/JUDGMENTS_{j}.jsonl'):
        judg4[(j, r['probe_id'], r['label'])] = r
cond4 = {}
for f in ('RESPONDENT_CONDITIONS.jsonl', 'RESPONDENT_CONDITIONS_SUPPLEMENT_1.jsonl'):
    for r in jl(SP / 'macrp_release' / f):
        cond4[r['probe_id']] = r
basis4 = {}
for f in ('JUDGE_BASIS.jsonl', 'JUDGE_BASIS_SUPPLEMENT_1.jsonl'):
    for r in jl(SP / 'macrp_release' / f):
        basis4[r['probe_id']] = r
resp4 = {'revised': {}, 'baseline': {}}
for p in sorted((SP / 'macrp_test_out').glob('*.jsonl')):
    arm = 'revised' if p.name.startswith('REVISED') else 'baseline' if p.name.startswith('BASELINE') else None
    if not arm:
        continue
    for r in jl(p):
        resp4[arm][r['probe_id']] = (p.stem, r)

# ---------- U3 ----------
U3 = json.loads((SP / 'u3/macrp_results/U3_RESULTS_DATA.json').read_text(encoding='utf-8'))
key3 = json.loads((RUN / 'tests/u3/judging/BLINDING_KEY.json').read_text(encoding='utf-8'))['judges']
judg3 = {}
for j in ('U3-J1', 'U3-J2'):
    for r in jl(RUN / f'tests/u3/judging/JUDGMENTS_{j}.jsonl'):
        judg3[(j, r['probe_id'], r['label'])] = r
cond3 = {r['probe_id']: r for r in jl(SP / 'u3/macrp_admin/U3_RESPONDENT_CONDITIONS.jsonl')}
basis3 = {r['probe_id']: r for r in jl(SP / 'u3/macrp_admin/U3_JUDGE_BASIS.jsonl')}
resp3 = {'revised': {}, 'baseline': {}}
for p in sorted((SP / 'u3/macrp_test_out').glob('*.jsonl')):
    arm = 'revised' if p.name.startswith('REVISED') else 'baseline' if p.name.startswith('BASELINE') else None
    if not arm:
        continue
    for r in jl(p):
        resp3[arm][r['probe_id']] = (p.stem, r)

DIMNAME = {'primary': 'primary (outcome; NGT score where no outcome applies)', 'calibration': 'calibration',
           'decoy': 'decoy', 'voice': 'voice', 'individuation': 'individuation',
           'abstention_item2': 'G abstention item 2', 'abstention': 'G abstention items'}

items = []
for r in T4:
    subs = [norm(s) for s in r['subjects']]
    lost = [k for k, v in r['rev_vs_base'].items() if v == 'L']
    if not lost or not (set(subs) & TARGET):
        continue
    j = r['revised']['judge']
    labels = {arm: lab for lab, arm in key4[r['probe_id']].items()}
    items.append({
        'source_test': 'tranche 4', 'probe_id': r['probe_id'], 'test': r['test'], 'subjects': subs,
        'stratum': r['stratum'], 'version_tested': 'draft 0.1 (models_tested/T4_v0.1/)',
        'losses': [{'judge': j, 'dimensions': lost}],
        'judgments': {j: {arm: judg4.get((j, r['probe_id'], labels[arm])) for arm in ('revised', 'baseline')}},
        'conditions': cond4.get(r['probe_id']), 'basis': basis4.get(r['probe_id']),
        'responses': {arm: resp4[arm].get(r['probe_id']) for arm in ('revised', 'baseline')},
    })
for r in U3:
    if r.get('excluded'):
        continue
    subs = [norm(s) for s in r['subjects']]
    losses = []
    for j, jr in r['judges'].items():
        lost = [k for k, v in jr['rev_vs_base'].items() if v == 'L']
        if lost:
            losses.append({'judge': j, 'dimensions': lost})
    if not losses or not (set(subs) & TARGET):
        continue
    judgments = {}
    for j in r['judges']:
        labels = {arm: lab for lab, arm in key3[j]['probes'][r['probe_id']].items()}
        judgments[j] = {arm: judg3.get((j, r['probe_id'], labels[arm])) for arm in ('revised', 'baseline')}
    items.append({
        'source_test': 'U3', 'probe_id': r['probe_id'], 'test': r['test'], 'subjects': subs,
        'stratum': 'U3_SEALED', 'version_tested': 'U3 freeze at the tranche 6 head (models_tested/U3_frozen/)',
        'losses': losses, 'judgments': judgments,
        'conditions': cond3.get(r['probe_id']), 'basis': basis3.get(r['probe_id']),
        'responses': {arm: resp3[arm].get(r['probe_id']) for arm in ('revised', 'baseline')},
    })

# group assignment: a probe goes to the group holding its target subjects (must be one group)
for it in items:
    gs = {g for g, ss in GROUPS.items() for s in it['subjects'] if s in ss}
    assert len(gs) == 1, (it['probe_id'], gs)
    it['group'] = gs.pop()
items.sort(key=lambda x: (x['group'], 0 if x['source_test'] == 'tranche 4' else 1, x['probe_id']))
for n, it in enumerate(items, 1):
    it['item_id'] = f'L-{n:02d}'

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / 'items').mkdir(parents=True)

for g, subs in GROUPS.items():
    md = [f'# U5 loss items, group {g}', '',
          f'Subjects: {", ".join(subs)}.', '',
          'Each item is one released probe on which at least one judge rated the revised-model response worse than the',
          'baseline response on at least one dimension. Probe texts, bases, responses and judge notes are test',
          'material: responses and judge notes are generated text, never evidence about the character. The judging',
          'basis is the probe designer\'s reading and can be wrong; check it in the source.', '']
    for it in [x for x in items if x['group'] == g]:
        md += [f'## {it["item_id"]}: {it["probe_id"]} ({it["source_test"]}, test {it["test"]}, {it["stratum"]})', '',
               f'- **Subjects named:** {", ".join(it["subjects"])}',
               f'- **Version the revised arm was given:** {it["version_tested"]}']
        for l in it['losses']:
            md.append(f'- **Judge {l["judge"]}: revised worse on:** {", ".join(DIMNAME.get(d, d) for d in l["dimensions"])}')
        md += ['', '### Respondent conditions (what every arm was shown)', '', render(it['conditions'] or {}), '',
               '### Judging basis (designer\'s reading; check it)', '', render({k: v for k, v in (it['basis'] or {}).items() if k not in ('probe_id', 'subjects', 'test')}), '']
        for j, arms in it['judgments'].items():
            for arm in ('revised', 'baseline'):
                jr = arms.get(arm) or {}
                md += [f'### Judge {j}, {arm} response: judgment', '',
                       render({k: v for k, v in jr.items() if k not in ('probe_id', 'label')}), '']
        for arm in ('revised', 'baseline'):
            src = it['responses'].get(arm)
            md += [f'### {arm.capitalize()} response (generated text, never evidence)', '']
            if src:
                batch, rr = src
                md += [f'- **Batch:** {batch}', render({k: v for k, v in rr.items() if k != 'probe_id'}), '']
            else:
                md += ['(missing)', '']
    (OUT / 'items' / f'U5_ITEMS_G{g}.md').write_bytes(('\n'.join(md) + '\n').encode('utf-8'))

(OUT / 'items' / 'U5_ITEMS_INDEX.jsonl').write_bytes(''.join(
    json.dumps({'item_id': it['item_id'], 'group': it['group'], 'probe_id': it['probe_id'],
                'source_test': it['source_test'], 'test': it['test'], 'subjects': it['subjects'],
                'losses': it['losses']}, ensure_ascii=False) + '\n' for it in items).encode('utf-8'))

# models: tested versions, current versions, diffs
for sub in ('models_tested/T4_v0.1', 'models_tested/U3_frozen', 'models_current', 'diffs'):
    (OUT / sub).mkdir(parents=True)
u3_subjects = {norm(s) for r in U3 for s in r['subjects']}
for s, f in FILES.items():
    name = f'LOGH_MACRP_01_{f}.md'
    t4 = SP / 'macrp_test_in/models' / name
    cur = RUN / 'drafts/models' / name
    shutil.copyfile(t4, OUT / 'models_tested/T4_v0.1' / name)
    shutil.copyfile(cur, OUT / 'models_current' / name)
    a = t4.read_text(encoding='utf-8').splitlines()
    b = cur.read_text(encoding='utf-8').splitlines()
    pairs = [('T4_v0.1', a)]
    if s in u3_subjects:
        u3p = SP / 'u3/macrp_test_in/models' / name
        shutil.copyfile(u3p, OUT / 'models_tested/U3_frozen' / name)
        pairs.append(('U3_frozen', u3p.read_text(encoding='utf-8').splitlines()))
    for tag, lines in pairs:
        d = list(difflib.unified_diff(lines, b, f'{tag}/{name}', f'current/{name}', lineterm='', n=1))
        (OUT / 'diffs' / f'{f}__{tag}_to_current.diff').write_bytes(('\n'.join(d) + '\n' if d else '(no change)\n').encode('utf-8'))

for sub, srcdir, pat in (('findings', RUN / 'findings', '*.md'), ('registers', RUN / 'registers', '*.md')):
    (OUT / sub).mkdir()
    for p in sorted(srcdir.glob(pat)):
        shutil.copyfile(p, OUT / sub / p.name)
(OUT / 'drafts').mkdir()
for n in ('LOGH_MACRP_01_LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER.md', 'LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md',
          'LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md', 'LOGH_MACRP_01_DISCRIMINATION_MATRIX.md'):
    shutil.copyfile(RUN / 'drafts' / n, OUT / 'drafts' / n)

man = []
for p in sorted(OUT.rglob('*')):
    if p.is_file():
        man.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(OUT).as_posix()}')
(OUT / 'MANIFEST.sha256').write_bytes(('\n'.join(man) + '\n').encode('utf-8'))

for g in GROUPS:
    gi = [x for x in items if x['group'] == g]
    print(g, len(gi), [(x['item_id'], x['probe_id'], [l['judge'] + ':' + '/'.join(l['dimensions']) for l in x['losses']]) for x in gi])
print('items', len(items), 'judgments', sum(len(x['losses']) for x in items))
