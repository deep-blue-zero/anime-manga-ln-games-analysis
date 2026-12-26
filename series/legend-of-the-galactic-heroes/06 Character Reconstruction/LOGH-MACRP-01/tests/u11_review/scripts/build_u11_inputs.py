"""Build the U11 reviewer inputs: per reviewer, (A) every U9 judgment in which the revised response was
rated worse than the baseline response for its subject, and (B) its coverage list of source sections the
tested draft does not cite; plus the tested drafts (the U9 freeze: draft 0.5), reference material and a
manifest. Adapted from tests/u8_review/scripts/build_u8_inputs.py.

Usage: build_u11_inputs.py <run_dir> <scratchpad> <coverage_dir> <out_dir>
<coverage_dir> holds cov_3/ and cov_6/ from coverage_index_u11.py (minimum name counts 3 and 6).
"""
import ast
import hashlib
import json
import pathlib
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8")
RUN, SP, COV, OUT = (pathlib.Path(a) for a in sys.argv[1:5])

FILES = {'Reinhard': 'MODEL_REINHARD', 'Kircheis': 'MODEL_KIRCHEIS', 'Hilda': 'MODEL_HILDA',
         'Oberstein': 'MODEL_OBERSTEIN'}
FULLNAME = {'Reinhard von Lohengramm': 'Reinhard', 'Siegfried Kircheis': 'Kircheis',
            'Hildegard von Mariendorf': 'Hilda', 'Paul von Oberstein': 'Oberstein'}
EARLY = ['G01', 'G02', 'G03', 'G04', 'G05', 'M01', 'M02', 'M03', 'M04']
LATE = ['M05', 'M06', 'M07', 'M08', 'M09', 'M10']
# reviewer: (subject, loss items included, coverage rule)
REVIEWERS = {
    1: ('Reinhard', True, ('REINHARD', 6, EARLY, 3)),
    2: ('Reinhard', False, ('REINHARD', 6, LATE, 4)),
    3: ('Kircheis', True, ('KIRCHEIS', 6, None, None)),
    4: ('Hilda', True, ('HILDA', 3, None, None)),
    5: ('Oberstein', True, ('OBERSTEIN', 3, None, None)),
}
RANGE = {1: 'gaiden G01–G05 and main volumes M01–M04', 2: 'main volumes M05–M10', 3: 'the whole text',
         4: 'the whole text', 5: 'the whole text'}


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


U9 = json.loads((RUN / 'tests/u9/results/U9_RESULTS_DATA.json').read_text(encoding='utf-8'))
judg = {}
for j in ('U9-J1', 'U9-J2', 'U9-J3', 'U9-J4'):
    for r in jl(RUN / f'tests/u9/judging/JUDGMENTS_{j}.jsonl'):
        judg[(j, r['probe_id'], r['label'])] = r
cond, basis = {}, {}
for h in ('U9-1', 'U9-2'):
    for r in jl(RUN / f'tests/u9/release/{h}_RESPONDENT_CONDITIONS.jsonl'):
        cond[r['probe_id']] = r
    for r in jl(RUN / f'tests/u9/release/{h}_JUDGE_BASIS.jsonl'):
        basis[r['probe_id']] = r
resp = {'revised': {}, 'baseline': {}}
for p in sorted((RUN / 'tests/u9/responses').glob('*.jsonl')):
    arm = 'revised' if p.name.startswith('REVISED') else 'baseline' if p.name.startswith('BASELINE') else None
    if not arm:
        continue
    for r in jl(p):
        assert r['probe_id'] not in resp[arm]
        resp[arm][r['probe_id']] = (p.stem, r)

DIMNAME = {'primary': 'primary (outcome; NGT score where no outcome applies)', 'calibration': 'calibration',
           'decoy': 'decoy', 'voice': 'voice', 'individuation': 'individuation',
           'abstention': 'G abstention items'}

items = []
for r in U9:
    if r.get('excluded'):
        continue
    losses, judgments = [], {}
    for j, jr in r['judges'].items():
        lost = [k for k, v in jr['rev_vs_base'].items() if v == 'L']
        if lost:
            losses.append({'judge': j, 'dimensions': lost})
        judgments[j] = {arm: judg[(j, r['probe_id'], jr[arm]['label'])] for arm in ('revised', 'baseline')}
    if not losses:
        continue
    subs = [FULLNAME.get(s, s) for s in r['subjects']]
    assert len(subs) == 1 and subs[0] in FILES, (r['probe_id'], subs)
    items.append({'probe_id': r['probe_id'], 'half': r['half'], 'test': r['test'], 'subjects': subs,
                  'losses': losses, 'judgments': judgments, 'conditions': cond[r['probe_id']],
                  'basis': basis[r['probe_id']],
                  'responses': {arm: resp[arm][r['probe_id']] for arm in ('revised', 'baseline')}})
for it in items:
    rv = [n for n, (s, inc, _) in REVIEWERS.items() if inc and s == it['subjects'][0]]
    assert len(rv) == 1
    it['reviewer'] = rv[0]
items.sort(key=lambda x: (x['reviewer'], x['probe_id']))
for n, it in enumerate(items, 1):
    it['item_id'] = f'U11-L{n:02d}'

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / 'items').mkdir(parents=True)
(OUT / 'coverage').mkdir()


def coverage_rows(key, k):
    rows = []
    for line in (COV / f'cov_{k}' / f'U11_COVERAGE_{key}.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        sec, lines, cnt, cc, sc = line.split('\t')
        if sc == 'yes':
            continue
        rows.append({'section': sec, 'lines': lines, 'count': int(cnt), 'chapter_cited': cc, 'vol': sec[:3]})
    return rows


summary = {}
for n, (subj, inc, (key, k, vols, top)) in REVIEWERS.items():
    rows = coverage_rows(key, k)
    if vols:
        sel = []
        for v in vols:
            sel += [r for r in rows if r['vol'] == v][:top]
        rule = (f'the {top} uncited sections with the most occurrences of the subject\'s name in each volume of '
                f'{RANGE[n]}, among sections with at least {k}')
    else:
        sel = rows
        rule = f'every uncited section with at least {k} occurrences of the subject\'s name'
    md = [f'# U11 coverage list, reviewer {n}: {subj} ({RANGE[n]})', '',
          f'Selection rule (by script, `coverage_index_u11.py` and `build_u11_inputs.py`): {rule}. "Uncited" means the',
          'tested draft cites no locator in that chapter section (ranges expanded). A name count is a retrieval proxy',
          'only: a section can name the subject without the subject on stage, and the subject can be on stage',
          'unnamed (for example as 皇帝). Gaiden-5 stories without section markers count as one section (`§-`).', '',
          '| # | Section | Lines | Name count | Chapter cited elsewhere in the draft |', '|---|---|---|---|---|']
    for i, r in enumerate(sel, 1):
        md.append(f"| {i} | {r['section']} | {r['lines']} | {r['count']} | {r['chapter_cited']} |")
    (OUT / 'coverage' / f'U11_COVERAGE_R{n}.md').write_bytes(('\n'.join(md) + '\n').encode('utf-8'))
    summary[n] = (subj, len(sel))

for n, (subj, inc, _) in REVIEWERS.items():
    mine = [x for x in items if x['reviewer'] == n]
    if not mine:
        continue
    md = [f'# U11 loss items, reviewer {n} ({subj})', '',
          'Each item is one U9 probe on which at least one judge rated the revised-model response worse than the',
          'baseline response on at least one dimension. Probe texts, bases, responses and judge notes are test',
          'material: responses and judge notes are generated text, never evidence about the character. The judging',
          'basis is the probe designer\'s reading and can be wrong; check it in the source.', '']
    for it in mine:
        md += [f'## {it["item_id"]}: {it["probe_id"]} (U9, half {it["half"]}, test {it["test"]}, U9_SEALED)', '',
               f'- **Subjects named:** {", ".join(it["subjects"])}',
               '- **Version the revised arm was given:** the draft frozen at the U9 freeze (`models_tested/`)']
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
    (OUT / 'items' / f'U11_ITEMS_R{n}.md').write_bytes(('\n'.join(md) + '\n').encode('utf-8'))

(OUT / 'items' / 'U11_ITEMS_INDEX.jsonl').write_bytes(''.join(
    json.dumps({'item_id': it['item_id'], 'reviewer': it['reviewer'], 'probe_id': it['probe_id'],
                'test': it['test'], 'subjects': it['subjects'], 'losses': it['losses']},
               ensure_ascii=False) + '\n' for it in items).encode('utf-8'))

# tested drafts: the same bytes the U9 revised arm was given, unchanged since
(OUT / 'models_tested').mkdir()
tested = SP / 'u9/macrp_test_in/models'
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

for n, (subj, cnt) in summary.items():
    mine = [x for x in items if x['reviewer'] == n]
    print(n, subj, 'coverage sections', cnt, 'items',
          [(x['item_id'], x['probe_id'], [l['judge'] + ':' + '/'.join(l['dimensions']) for l in x['losses']]) for x in mine])
print('items', len(items), 'judgments', sum(len(x['losses']) for x in items))
