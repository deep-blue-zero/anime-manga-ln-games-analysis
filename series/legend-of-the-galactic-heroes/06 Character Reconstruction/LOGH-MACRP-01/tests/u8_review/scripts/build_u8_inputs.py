"""Build the U8 reviewer inputs: one item file per group with every U6 judgment in which the
revised response was rated worse than the baseline response, for the 14 subjects not accepted
after U6, plus the tested drafts (draft 0.4, unchanged since the U6 freeze), reference material
and a manifest. Usage: build_u8_inputs.py <run_dir> <scratchpad> <out_dir>"""
import ast
import hashlib
import json
import pathlib
import shutil
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")
RUN = pathlib.Path(sys.argv[1])
SP = pathlib.Path(sys.argv[2])
OUT = pathlib.Path(sys.argv[3])

FILES = {
    'Reinhard': 'MODEL_REINHARD', 'Kircheis': 'MODEL_KIRCHEIS', 'Annerose': 'MODEL_ANNEROSE',
    'Hilda': 'MODEL_HILDA', 'Mittermeyer': 'MODEL_MITTERMEYER',
    'Evangeline Mittermeyer': 'COMPACT_EVANGELINE', 'Bittenfeld': 'MODEL_BITTENFELD',
    'Oberstein': 'MODEL_OBERSTEIN', 'Trunicht': 'MODEL_TRUNICHT', 'Rubinsky': 'MODEL_RUBINSKY',
    'Frederica': 'MODEL_FREDERICA',
    'Schönkopf': 'MODEL_SCHONKOPF', 'Littenheim': 'COMPACT_LITTENHEIM', 'Ivan Konev': 'COMPACT_IVAN_KONEV',
}
GROUPS = {
    1: ['Reinhard', 'Kircheis', 'Annerose', 'Hilda', 'Mittermeyer', 'Evangeline Mittermeyer', 'Bittenfeld'],
    2: ['Oberstein', 'Trunicht', 'Rubinsky', 'Frederica'],
    3: ['Schönkopf', 'Littenheim', 'Ivan Konev'],
}
TARGET = set(FILES)
assert sorted(s for g in GROUPS.values() for s in g) == sorted(TARGET) and len(TARGET) == 14
FULLNAME = {
    'Reinhard von Lohengramm': 'Reinhard', 'Siegfried Kircheis': 'Kircheis',
    'Annerose von Grünewald': 'Annerose', 'Hildegard von Mariendorf': 'Hilda',
    'Wolfgang Mittermeyer': 'Mittermeyer', 'Evangeline Mittermeyer': 'Evangeline Mittermeyer',
    'Fritz Josef Bittenfeld': 'Bittenfeld', 'Paul von Oberstein': 'Oberstein', 'Job Trunicht': 'Trunicht',
    'Adrian Rubinsky': 'Rubinsky', 'Frederica Greenhill Yang': 'Frederica',
    'Walter von Schönkopf': 'Schönkopf', 'Wilhelm von Littenheim III': 'Littenheim', 'Ivan Konev': 'Ivan Konev',
}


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


U6 = json.loads((RUN / 'tests/u6/results/U6_RESULTS_DATA.json').read_text(encoding='utf-8'))
judg = {}
for j in ('U6-J1', 'U6-J2', 'U6-J3', 'U6-J4'):
    for r in jl(RUN / f'tests/u6/judging/JUDGMENTS_{j}.jsonl'):
        judg[(j, r['probe_id'], r['label'])] = r
cond, basis = {}, {}
for h in ('U6-1', 'U6-2'):
    for r in jl(RUN / f'tests/u6/release/{h}_RESPONDENT_CONDITIONS.jsonl'):
        cond[r['probe_id']] = r
    for r in jl(RUN / f'tests/u6/release/{h}_JUDGE_BASIS.jsonl'):
        basis[r['probe_id']] = r
resp = {'revised': {}, 'baseline': {}}
for p in sorted((RUN / 'tests/u6/responses').glob('*.jsonl')):
    arm = 'revised' if p.name.startswith('REVISED') else 'baseline' if p.name.startswith('BASELINE') else None
    if not arm:
        continue
    for r in jl(p):
        assert r['probe_id'] not in resp[arm]
        resp[arm][r['probe_id']] = (p.stem, r)
manifest = json.loads((RUN / 'tests/u6/receipts/batch_manifest.json').read_text(encoding='utf-8'))

DIMNAME = {'primary': 'primary (outcome; NGT score where no outcome applies)', 'calibration': 'calibration',
           'decoy': 'decoy', 'voice': 'voice', 'individuation': 'individuation',
           'abstention': 'G abstention items'}

items = []
for r in U6:
    if r.get('excluded'):
        continue
    subs = [FULLNAME.get(s, s) for s in r['subjects']]
    losses, judgments = [], {}
    for j, jr in r['judges'].items():
        lost = [k for k, v in jr['rev_vs_base'].items() if v == 'L']
        if lost:
            losses.append({'judge': j, 'dimensions': lost})
        judgments[j] = {arm: judg[(j, r['probe_id'], jr[arm]['label'])] for arm in ('revised', 'baseline')}
    if not losses:
        continue
    assert set(subs) <= TARGET, (r['probe_id'], subs)
    items.append({'probe_id': r['probe_id'], 'half': r['half'], 'test': r['test'], 'subjects': subs,
                  'comparators': r.get('comparators') or [], 'losses': losses, 'judgments': judgments,
                  'conditions': cond[r['probe_id']], 'basis': basis[r['probe_id']],
                  'responses': {arm: resp[arm][r['probe_id']] for arm in ('revised', 'baseline')}})

for it in items:
    gs = {g for g, ss in GROUPS.items() for s in it['subjects'] if s in ss}
    assert len(gs) == 1, (it['probe_id'], gs)
    it['group'] = gs.pop()
items.sort(key=lambda x: (x['group'], x['probe_id']))
for n, it in enumerate(items, 1):
    it['item_id'] = f'U8-L{n:02d}'

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / 'items').mkdir(parents=True)

for g, subs in GROUPS.items():
    md = [f'# U8 loss items, group {g}', '',
          f'Subjects: {", ".join(subs)}.', '',
          'Each item is one U6 probe on which at least one judge rated the revised-model response worse than the',
          'baseline response on at least one dimension. Probe texts, bases, responses and judge notes are test',
          'material: responses and judge notes are generated text, never evidence about the character. The judging',
          'basis is the probe designer\'s reading and can be wrong; check it in the source.', '']
    for it in [x for x in items if x['group'] == g]:
        md += [f'## {it["item_id"]}: {it["probe_id"]} (U6, half {it["half"]}, test {it["test"]}, U6_SEALED)', '',
               f'- **Subjects named:** {", ".join(it["subjects"])}',
               '- **Version the revised arm was given:** draft 0.4 of each named subject, frozen at the U6 freeze (`models_tested/`)']
        for l in it['losses']:
            md.append(f'- **Judge {l["judge"]}: revised worse on:** {", ".join(DIMNAME.get(d, d) for d in l["dimensions"])}')
        md += ['', '### Respondent conditions (what every arm was shown)', '',
               render({k: v for k, v in it['conditions'].items() if k != 'probe_id'}), '',
               '### Judging basis (designer\'s reading; check it)', '',
               render({k: v for k, v in it['basis'].items() if k not in ('probe_id', 'subjects', 'test')}), '']
        for j, arms in it['judgments'].items():
            for arm in ('revised', 'baseline'):
                md += [f'### Judge {j}, {arm} response: judgment', '',
                       render({k: v for k, v in arms[arm].items() if k not in ('probe_id', 'label')}), '']
        for arm in ('revised', 'baseline'):
            batch, rr = it['responses'][arm]
            md += [f'### {arm.capitalize()} response (generated text, never evidence)', '',
                   f'- **Batch:** {batch}', render({k: v for k, v in rr.items() if k != 'probe_id'}), '']
    (OUT / 'items' / f'U8_ITEMS_G{g}.md').write_bytes(('\n'.join(md) + '\n').encode('utf-8'))

(OUT / 'items' / 'U8_ITEMS_INDEX.jsonl').write_bytes(''.join(
    json.dumps({'item_id': it['item_id'], 'group': it['group'], 'probe_id': it['probe_id'],
                'test': it['test'], 'subjects': it['subjects'], 'losses': it['losses']},
               ensure_ascii=False) + '\n' for it in items).encode('utf-8'))

# tested drafts (draft 0.4): the same bytes the U6 revised arm was given
(OUT / 'models_tested').mkdir()
tested = SP / 'u6/macrp_test_in/models'
for s, f in FILES.items():
    name = f'LOGH_MACRP_01_{f}.md'
    cur = (RUN / 'drafts/models' / name).read_bytes()
    assert hashlib.sha256((tested / name).read_bytes()).hexdigest() == hashlib.sha256(cur).hexdigest(), name
    (OUT / 'models_tested' / name).write_bytes(cur)

for sub, srcdir in (('findings', RUN / 'findings'), ('registers', RUN / 'registers')):
    (OUT / sub).mkdir()
    for p in sorted(srcdir.glob('*.md')):
        shutil.copyfile(p, OUT / sub / p.name)
(OUT / 'drafts').mkdir()
for n in ('LOGH_MACRP_01_LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER.md', 'LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md',
          'LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md', 'LOGH_MACRP_01_DISCRIMINATION_MATRIX.md'):
    shutil.copyfile(RUN / 'drafts' / n, OUT / 'drafts' / n)
(OUT / 'testing').mkdir()
for n in ('RESPONDENT_COMMON.md', 'JUDGE_COMMON.md'):
    shutil.copyfile(RUN / 'packets/testing' / n, OUT / 'testing' / n)

man = []
for p in sorted(OUT.rglob('*')):
    if p.is_file():
        man.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(OUT).as_posix()}')
(OUT / 'MANIFEST.sha256').write_bytes(('\n'.join(man) + '\n').encode('utf-8'))

for g in GROUPS:
    gi = [x for x in items if x['group'] == g]
    print(g, len(gi), [(x['item_id'], x['probe_id'], [l['judge'] + ':' + '/'.join(l['dimensions']) for l in x['losses']]) for x in gi])
print('items', len(items), 'judgments', sum(len(x['losses']) for x in items))
