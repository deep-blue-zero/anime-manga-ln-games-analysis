"""Build U6 respondent inputs and batch packets (LOGH-MACRP-01, U6). Run once, before any respondent starts.

Usage: python build_u6_batches.py <repository checkout>
The partition below was found by plan_u6_batches.py (seed 20261206): no two members of one exclusion group share a batch,
and no batch holds two probes on the same subject. Conditions files go to macrp_test_in/conditions/, apart from the sealed files.
Committed copy: the local repository path that the run used is replaced by this argument; nothing else differs.
"""
import json, os, shutil, subprocess, sys, hashlib
sys.stdout.reconfigure(encoding='utf-8')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U6 = os.path.join(SP, 'u6')
REPO = sys.argv[1]
RUNM = "series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01/drafts/models"
SYN = "series/legend-of-the-galactic-heroes/04 Specialist Synthesis"
HEAD = "ff958298f8c46cdca568b37c68bb48fb6c5bb044"
MODEL = {'Reinhard von Lohengramm': 'MODEL_REINHARD', 'Siegfried Kircheis': 'MODEL_KIRCHEIS', 'Annerose von Grünewald': 'MODEL_ANNEROSE',
         'Hildegard von Mariendorf': 'MODEL_HILDA', 'Wolfgang Mittermeyer': 'MODEL_MITTERMEYER', 'Oskar von Reuenthal': 'MODEL_REUENTHAL',
         'Fritz Josef Bittenfeld': 'MODEL_BITTENFELD', 'Ulrich Kessler': 'MODEL_KESSLER', 'Karl Gustav Kempf': 'COMPACT_KEMPF',
         'Cornelius Lutz': 'COMPACT_LUTZ', 'Evangeline Mittermeyer': 'COMPACT_EVANGELINE',
         'Paul von Oberstein': 'MODEL_OBERSTEIN', 'Julian Mintz': 'MODEL_JULIAN', 'Frederica Greenhill Yang': 'MODEL_FREDERICA',
         'Walter von Schönkopf': 'MODEL_SCHONKOPF', 'Job Trunicht': 'MODEL_TRUNICHT', 'Adrian Rubinsky': 'MODEL_RUBINSKY',
         'Klaus von Lichtenlade': 'COMPACT_LICHTENLADE', 'Wilhelm von Littenheim III': 'COMPACT_LITTENHEIM', 'Murai': 'COMPACT_MURAI',
         'Ivan Konev': 'COMPACT_IVAN_KONEV', 'Boris Konev': 'COMPACT_BORIS_KONEV',
         'Olivier Poplin (comparator)': 'COMPACT_POPLIN', 'Patrichev (comparator)': 'COMPACT_PATRICHEV'}
DOCS = {'U6-1': ['02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md', '04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md',
                 '05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md', '13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md'],
        'U6-2': ['02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md', '03_YANG_WENLI_CHARACTER_AND_PHILOSOPHY.md',
                 '04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md', '05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md',
                 '06_REPUBLICAN_ENSEMBLE_AND_THE_ISERLOHN_COMMUNITY.md', '07_FEZZAN_EARTH_CULT_AND_THIRD_FORCES.md',
                 '13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md']}
P = lambda h, ns: [f'{h}-P{n:02d}' for n in ns]
GROUPS = {'U6-1': {'B1': P('U6-1', [1, 10, 12, 17, 18, 22, 25]), 'B2': P('U6-1', [2, 6, 11, 21, 28, 30, 33]),
                   'B3': P('U6-1', [3, 4, 13, 16, 20, 24, 35]), 'B4': P('U6-1', [5, 7, 9, 26, 29, 31, 34]),
                   'B5': P('U6-1', [8, 14, 15, 19, 23, 27, 32])},
          'U6-2': {'B1': P('U6-2', [1, 6, 8, 15, 16, 31, 34]), 'B2': P('U6-2', [2, 10, 13, 18, 20, 32, 33]),
                   'B3': P('U6-2', [3, 4, 7, 12, 14, 25, 28]), 'B4': P('U6-2', [5, 9, 19, 22, 24, 29, 35]),
                   'B5': P('U6-2', [11, 17, 21, 23, 26, 27, 30])}}
CONTROL = {'U6-1': {'C1': P('U6-1', [1, 4, 12, 15, 18, 21, 35]), 'C2': P('U6-1', [7, 9, 24, 27, 30, 32, 33, 34])},
           'U6-2': {'C1': P('U6-2', [1, 10, 13, 16, 24, 30, 33]), 'C2': P('U6-2', [4, 7, 19, 27, 34, 35])}}
EXCL = {'U6-1': {'X01': [4, 6], 'X02': [7, 8, 10, 35], 'X03': [11, 16, 17], 'X04': [12, 13, 19, 28, 34], 'X05': [27, 29],
                 'X06': [21, 23], 'X07': [25, 26], 'X08': [2, 20], 'X09': [14, 30]},
        'U6-2': {'X01': [5, 6], 'X02': [7, 10], 'X03': [8, 9], 'X04': [14, 35], 'X05': [19, 20, 21], 'X06': [22, 23],
                 'X07': [28, 29], 'X08': [17, 35]}}
ADM = os.path.join(U6, 'macrp_admin')
freeze = {l.split()[2]: l.split()[0] for l in open(os.path.join(U6, 'macrp_work', 'freeze_and_release.txt'), encoding='utf-8') if l.strip().endswith('.md') and len(l.split()) == 3}
for d in ('macrp_test_in/models', 'macrp_test_in/baseline_docs', 'macrp_test_in/conditions', 'macrp_test_out', 'packets/batches'):
    os.makedirs(os.path.join(U6, d), exist_ok=True)
R = '<scratchpad>/u6'
manifest = {'freeze_head': HEAD, 'partition_seed': 20261206, 'batches': []}
used_models, used_docs = set(), set()
for h in ('U6-1', 'U6-2'):
    cond = {json.loads(l)['probe_id']: json.loads(l) for l in open(os.path.join(ADM, f'{h}_RESPONDENT_CONDITIONS.jsonl'), encoding='utf-8') if l.strip()}
    basis = {json.loads(l)['probe_id']: json.loads(l) for l in open(os.path.join(ADM, f'{h}_JUDGE_BASIS.jsonl'), encoding='utf-8') if l.strip()}
    allp = [p for g in GROUPS[h].values() for p in g]
    assert sorted(allp) == sorted(cond) == sorted(basis) and len(set(allp)) == 35, h
    ctl = sorted(p for v in CONTROL[h].values() for p in v)
    assert ctl == sorted(p for p, b in basis.items() if b['control_eligible']) == sorted(p for p, c in cond.items() if c['test'] in ('A', 'C')), (h, ctl)
    for bid, ps in list(GROUPS[h].items()) + list(CONTROL[h].items()):
        for g, mem in EXCL[h].items():
            assert len(set(ps) & set(P(h, mem))) <= 1, (h, bid, g)
        subs = [s for p in ps for s in cond[p]['subjects']]
        assert len(subs) == len(set(subs)), (h, bid, 'same subject twice')
    for p in cond: used_models.update(MODEL[s] for s in cond[p]['subjects'])
    used_docs.update(DOCS[h])
    HDR = ("# Respondent batch {bid} (run LOGH-MACRP-01, fresh sealed set U6, half " + h + ")\n\nRead `RESPONDENT_COMMON.md` "
           "(`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.\n\n")
    def write(bid, arm, ps, body):
        fn = os.path.join(U6, 'macrp_test_in', 'conditions', f'CONDITIONS_{bid}.jsonl')
        with open(fn, 'w', encoding='utf-8', newline='\n') as f:
            for p in ps:
                f.write(json.dumps({k: cond[p][k] for k in ('probe_id', 'state', 'subjects', 'conditions', 'answer_slots')}, ensure_ascii=False) + '\n')
        cf = f'{R}/macrp_test_in/conditions/CONDITIONS_{bid}.jsonl'
        t = HDR.format(bid=bid) + body + (f"\n**Probe conditions:** `{cf}`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, "
             f"using the slot names as the keys of `answers`.\n\n**Probes to answer, in this order** ({len(ps)}):\n\n{', '.join(ps)}\n\n**Output file:** `{R}/macrp_test_out/{bid}.jsonl`\n")
        open(os.path.join(U6, 'packets', 'batches', f'{bid}.md'), 'w', encoding='utf-8', newline='\n').write(t)
        manifest['batches'].append({'batch_id': bid, 'half': h, 'arm': arm, 'probes': ps})
    n = h[-1]
    for g, ps in GROUPS[h].items():
        lines = [f'- {p}: ' + '; '.join(f'`{R}/macrp_test_in/models/LOGH_MACRP_01_{MODEL[s]}.md`' for s in cond[p]['subjects']) for p in ps]
        write(f'REVISED-{n}-{g}', 'revised', ps, "**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model "
              "file or files listed against it below, and read each in full.\n\n**Reference material, per probe** (open nothing else):\n\n" + '\n'.join(lines) + '\n')
        write(f'BASELINE-{n}-{g}', 'baseline', ps, "**Arm: essay.** Your reference material is a set of analytical essays on the series. For each probe, find what the essays say about the characters it names "
              "(search for their names) and read those passages and the sections around them; you need not read the essays end to end.\n\n**Reference material** (open nothing else):\n\n"
              + '\n'.join(f'- `{R}/macrp_test_in/baseline_docs/{d}`' for d in DOCS[h]) + '\n')
    for g, ps in CONTROL[h].items():
        write(f'CONTROL-{n}-{g}', 'control', ps, "**Arm: none.** You have no reference material. Answer each probe from the character names and the conditions alone.\n")
# inputs: models from the freeze head, checked against the freeze record; essays checked against the frozen release in Git
for m in sorted(used_models):
    fn = f'LOGH_MACRP_01_{m}.md'
    b = subprocess.run(['git', '-C', REPO, 'show', f'{HEAD}:{RUNM}/{fn}'], capture_output=True, check=True).stdout
    assert hashlib.sha256(b).hexdigest() == freeze[fn], fn
    open(os.path.join(U6, 'macrp_test_in', 'models', fn), 'wb').write(b)
for d in sorted(used_docs):
    b = open(os.path.join(SP, 'macrp_test_in', 'baseline_docs', d), 'rb').read()
    g = subprocess.run(['git', '-C', REPO, 'show', f'{HEAD}:{SYN}/{d}'], capture_output=True, check=True).stdout
    assert b == g, d
    open(os.path.join(U6, 'macrp_test_in', 'baseline_docs', d), 'wb').write(b)
json.dump(manifest, open(os.path.join(U6, 'macrp_work', 'batch_manifest.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
print('models', len(used_models), 'docs', len(used_docs), 'batches', len(manifest['batches']))
for root, _, fs in os.walk(U6):
    for f in sorted(fs):
        if root.replace('\\', '/').endswith(('packets/batches', 'macrp_test_in/models', 'macrp_test_in/baseline_docs', 'macrp_test_in/conditions')) or f == 'batch_manifest.json':
            p = os.path.join(root, f)
            print(hashlib.sha256(open(p, 'rb').read()).hexdigest(), os.path.relpath(p, SP).replace('\\', '/'))
