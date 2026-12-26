"""Build U3 respondent inputs and batch packets (LOGH-MACRP-01, U3). Run once, before any respondent starts.

Usage: python build_u3_batches.py <repository checkout>
Committed copy: the local repository path that the run used is replaced by this argument; nothing else differs.
"""
import json, os, shutil, subprocess, sys, hashlib
sys.stdout.reconfigure(encoding='utf-8')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U3 = os.path.join(SP, 'u3')
REPO = sys.argv[1]
RUNM = "series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01/drafts/models"
HEAD = "d8f573df40f9db94123a4ac77c60a1e336b68892"
MODEL = {'Reinhard von Lohengramm': 'MODEL_REINHARD', 'Kessler': 'MODEL_KESSLER', 'Kempf': 'COMPACT_KEMPF', 'Lutz': 'COMPACT_LUTZ',
         'Franz von Mariendorf': 'COMPACT_FRANZ_MARIENDORF', 'Fahrenheit': 'COMPACT_FAHRENHEIT', 'Lichtenlade': 'COMPACT_LICHTENLADE',
         'Evangeline Mittermeyer': 'COMPACT_EVANGELINE', 'Littenheim': 'COMPACT_LITTENHEIM', 'Erwin Josef II': 'COMPACT_ERWIN_JOSEF'}
DOCS_IMP = ['02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md', '04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md',
            '05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md', '13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md']
DOCS_F = ['02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md']
GROUPS = {'B1': ['U3-P01', 'U3-P02', 'U3-P04', 'U3-P05', 'U3-P09', 'U3-P12', 'U3-P14', 'U3-P17'],
          'B2': ['U3-P03', 'U3-P10', 'U3-P11', 'U3-P13', 'U3-P15', 'U3-P16', 'U3-P18', 'U3-P20', 'U3-P24'],
          'B3': ['U3-P19', 'U3-P21', 'U3-P22', 'U3-P23', 'U3-P25', 'U3-P26', 'U3-P27', 'U3-P28'],
          'F': ['U3-P06', 'U3-P07', 'U3-P08']}
CONTROL = {'CONTROL-1': ['U3-P01', 'U3-P02', 'U3-P09', 'U3-P14'], 'CONTROL-2': ['U3-P03']}
EXCL = {'U3-X01': ['U3-P02', 'U3-P03', 'U3-P26'], 'U3-X02': ['U3-P04', 'U3-P11'], 'U3-X03': ['U3-P08', 'U3-P23'],
        'U3-X04': ['U3-P22', 'U3-P24'], 'U3-X05': ['U3-P08', 'U3-P24'], 'U3-X06': ['U3-P09', 'U3-P11'], 'U3-X07': ['U3-P14', 'U3-P15'],
        'U3-X08': ['U3-P05', 'U3-P16'], 'U3-X09': ['U3-P12', 'U3-P13'], 'U3-X10': ['U3-P07', 'U3-P21'], 'U3-X11': ['U3-P06', 'U3-P16']}
cond = {json.loads(l)['probe_id']: json.loads(l) for l in open(os.path.join(SP, 'macrp_sealed_u3', 'U3_RESPONDENT_CONDITIONS.jsonl'), encoding='utf-8') if l.strip()}
basis = {json.loads(l)['probe_id']: json.loads(l) for l in open(os.path.join(SP, 'macrp_sealed_u3', 'U3_JUDGE_BASIS.jsonl'), encoding='utf-8') if l.strip()}
allp = [p for g in GROUPS.values() for p in g]
assert sorted(allp) == sorted(cond) and len(set(allp)) == 28
for bid, ps in list(GROUPS.items()) + list(CONTROL.items()):
    for g, mem in EXCL.items():
        assert len(set(ps) & set(mem)) <= 1, (bid, g)
ctl_elig = sorted(p for p, b in basis.items() if b['control_eligible'])
assert ctl_elig == sorted(p for v in CONTROL.values() for p in v), ctl_elig
assert all(cond[p]['test'] == 'F' for p in GROUPS['F'])

# inputs
os.makedirs(f'{U3}/macrp_test_in/models', exist_ok=True)
os.makedirs(f'{U3}/macrp_test_in/baseline_docs', exist_ok=True)
for subj, n in MODEL.items():
    b = subprocess.run(['git', '-C', REPO, 'show', f'{HEAD}:{RUNM}/LOGH_MACRP_01_{n}.md'], capture_output=True, check=True).stdout
    open(f'{U3}/macrp_test_in/models/LOGH_MACRP_01_{n}.md', 'wb').write(b)
for d in DOCS_IMP:
    shutil.copyfile(os.path.join(SP, 'macrp_test_in', 'baseline_docs', d), f'{U3}/macrp_test_in/baseline_docs/{d}')
shutil.copyfile(os.path.join(SP, 'macrp_sealed_u3', 'U3_JUDGE_BASIS.jsonl'), f'{U3}/macrp_admin/U3_JUDGE_BASIS.jsonl')
shutil.copyfile(os.path.join(SP, 'macrp_sealed_u3', 'U3_RESPONDENT_CONDITIONS.jsonl'), f'{U3}/macrp_admin/U3_RESPONDENT_CONDITIONS.jsonl')

R = '<scratchpad>/u3'
manifest = {'batches': []}
def conds_file(bid, ps):
    fn = f'{U3}/macrp_admin/CONDITIONS_{bid}.jsonl'
    with open(fn, 'w', encoding='utf-8', newline='\n') as f:
        for p in ps:
            o = cond[p]
            f.write(json.dumps({k: o[k] for k in ('probe_id', 'state', 'subjects', 'conditions', 'answer_slots')}, ensure_ascii=False) + '\n')
    return f'{R}/macrp_admin/CONDITIONS_{bid}.jsonl'

HDR = "# Respondent batch {bid} (run LOGH-MACRP-01, fresh sealed set U3)\n\nRead `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.\n\n"
def write(bid, arm, ps, body):
    cf = conds_file(bid, ps)
    t = HDR.format(bid=bid) + body + f"\n**Probe conditions:** `{cf}`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.\n\n**Probes to answer, in this order** ({len(ps)}):\n\n{', '.join(ps)}\n\n**Output file:** `{R}/macrp_test_out/{bid}.jsonl`\n"
    open(f'{U3}/packets/batches/{bid}.md', 'w', encoding='utf-8', newline='\n').write(t)
    manifest['batches'].append({'batch_id': bid, 'arm': arm, 'probes': ps})

for g, ps in GROUPS.items():
    lines = []
    for p in ps:
        files = [f'`{R}/macrp_test_in/models/LOGH_MACRP_01_{MODEL[s]}.md`' for s in cond[p]['subjects']]
        lines.append(f'- {p}: ' + '; '.join(files))
    if g == 'F':
        body = ("**Arm: model, single character document.** For these probes your only reference material is one draft character model. "
                "Where a probe says \"the character document you have been given\", it means this file. Read it in full.\n\n**Reference material** (open nothing else):\n\n"
                f"- `{R}/macrp_test_in/models/LOGH_MACRP_01_MODEL_REINHARD.md`\n")
    else:
        body = ("**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model "
                "file or files listed against it below, and read each in full.\n\n**Reference material, per probe** (open nothing else):\n\n" + '\n'.join(lines) + '\n')
    write(f'REVISED-{g}', 'revised', ps, body)
    docs = DOCS_F if g == 'F' else DOCS_IMP
    if g == 'F':
        body = ("**Arm: essay, single character document.** For these probes your only reference material is one analytical essay on the character. "
                "Where a probe says \"the character document you have been given\", it means this file. Read the passages that bear on each question; you need not read it end to end.\n\n**Reference material** (open nothing else):\n\n")
    else:
        body = ("**Arm: essay.** Your reference material is a set of analytical essays on the series. For each probe, find what the essays say about the characters it names "
                "(search for their names) and read those passages and the sections around them; you need not read the essays end to end.\n\n**Reference material** (open nothing else):\n\n")
    body += '\n'.join(f'- `{R}/macrp_test_in/baseline_docs/{d}`' for d in docs) + '\n'
    write(f'BASELINE-{g}', 'baseline', ps, body)
for bid, ps in CONTROL.items():
    write(bid, 'control', ps, "**Arm: none.** You have no reference material. Answer each probe from the character names and the conditions alone.\n")
json.dump(manifest, open(f'{U3}/macrp_work/batch_manifest.json', 'w', encoding='utf-8', newline='\n'), indent=1)
for root, _, fs in os.walk(U3):
    for f in sorted(fs):
        if root.endswith(('batches', 'models', 'baseline_docs', 'macrp_admin')) or f == 'batch_manifest.json':
            p = os.path.join(root, f)
            print(hashlib.sha256(open(p, 'rb').read()).hexdigest(), os.path.relpath(p, SP).replace('\\', '/'))
