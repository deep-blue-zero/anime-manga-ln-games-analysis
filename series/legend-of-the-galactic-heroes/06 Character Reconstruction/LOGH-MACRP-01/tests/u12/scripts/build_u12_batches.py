"""Partition the U12 probes into respondent batches and build the inputs and batch packets (LOGH-MACRP-01, U12).

Usage: python -I build_u12_batches.py <repository checkout>
Run once, after freeze_u12.py and before any respondent starts. As build_u9_batches.py (U9), with these changes:
- Exclusion groups are read from each half's "Exclusion groups" convention and cross-checked against the per-probe
  fields (U12-2: `exclusion_groups:`) or notes (U12-1: "Exclusion group Xn").
- Hard constraint: no two members of one group in a batch. Second constraint: no subject twice in a batch; comparators
  are not subjects. With two subjects per half, this keeps every batch to one probe per subject.
- Control arm: every A and C probe (U12 plan, Section 4, as in U9). The U12-1 designer also marked its B probe
  control-eligible ("A, B and C probes are control-eligible"); the plan governs, and that probe has no control arm.
- Every respondent writes in its own work folder, <scratchpad>/u12/macrp_test_out/<batch>/.
- Models are copied from the freeze head and checked against the freeze record; essays are checked against the frozen
  release in Git.
Committed copy: the repository path is an argument; nothing else depends on the machine.
"""
import collections
import hashlib
import json
import os
import random
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U12 = os.path.join(SP, 'u12')
ADM = os.path.join(U12, 'macrp_admin')
REPO = sys.argv[1]
RUNM = "series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01/drafts/models"
SYN = "series/legend-of-the-galactic-heroes/04 Specialist Synthesis"
FREEZE = open(os.path.join(U12, 'macrp_work', 'freeze_and_release.txt'), encoding='utf-8').read().splitlines()
HEAD = FREEZE[1].split()[2]
freeze = {l.split()[2]: l.split()[0] for l in FREEZE if l.strip().endswith('.md') and len(l.split()) == 3}
SEED = 20261208
# one probe per subject per batch: U12-1 pairs seven Reinhard probes with seven Kircheis probes and leaves the two
# joint C probes alone; U12-2 pairs six Oberstein probes with six Hilda probes and leaves one Hilda probe and the two
# joint C probes alone
SIZES = {'U12-1': {'main': [2, 2, 2, 2, 2, 2, 2, 1, 1], 'control': [2, 2, 1, 1, 1]},
         'U12-2': {'main': [2, 2, 2, 2, 2, 2, 1, 1, 1], 'control': [2, 2, 1, 1]}}
DOCS = {'U12-1': ['02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md', '03_YANG_WENLI_CHARACTER_AND_PHILOSOPHY.md',
                  '04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md', '05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md',
                  '13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md'],
        'U12-2': ['02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md', '04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md',
                  '05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md', '13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md']}
MODEL = {'Reinhard von Lohengramm': 'MODEL_REINHARD', 'Siegfried Kircheis': 'MODEL_KIRCHEIS',
         'Hildegard von Mariendorf (Hilda)': 'MODEL_HILDA', 'Paul von Oberstein': 'MODEL_OBERSTEIN',
         'Yang Wen-li (comparator)': 'MODEL_YANG', 'Ulrich Kessler (comparator, outside U12-2)': 'MODEL_KESSLER'}
json.dump(MODEL, open(os.path.join(U12, 'macrp_work', 'model_map.json'), 'w', encoding='utf-8', newline='\n'), indent=1, ensure_ascii=False)


def load(h, kind):
    return {json.loads(l)['probe_id']: json.loads(l) for l in open(os.path.join(ADM, f'{h}_{kind}.jsonl'), encoding='utf-8') if l.strip()}


def exclusion_groups(h):
    t = open(os.path.join(ADM, f'LOGH-MACRP-01_{h}_PROBE_SET.md'), encoding='utf-8').read()
    conv = t.split('## Conventions', 1)[1].split('\n## ', 1)[0]
    block = conv.split('**Exclusion groups.**', 1)[1].split('\n- **', 1)[0]
    summary = {}
    for g, mem in re.findall(r'\b(X\d+): ((?:(?:U12-\d-)?P\d{2}(?:, )?)+)', block):
        summary[f'{h}-{g}'] = sorted(f'{h}-' + p for p in re.findall(r'P\d{2}', mem))
    per = collections.defaultdict(list)
    cur = None
    for ln in t.split('## Probes', 1)[1].splitlines():
        m = re.match(r'### (' + h + r'-P\d{2}) ', ln)
        if m:
            cur = m.group(1)
        m = re.match(r'- \*\*exclusion_groups?:\*\*\s*(.*)$', ln)
        if m and cur:
            for g in re.findall(r'\bX\d+\b', m.group(1)):
                per[f'{h}-{g}'].append(cur)
        m = re.match(r'- \*\*notes:\*\*.*?Exclusion group (X\d+)', ln)
        if m and cur:
            per[f'{h}-{m.group(1)}'].append(cur)
    per = {g: sorted(set(v)) for g, v in per.items()}
    assert summary == per, (h, summary, per)
    return {g: v for g, v in sorted(summary.items())}


def is_subject(s):
    return '(comparator' not in s


def cost(parts, subj, test, excl):
    hard = sum(max(0, len(set(p) & set(m)) - 1) for p in parts for m in excl)
    same = sum(c * (c - 1) // 2 for p in parts for c in collections.Counter(s for q in p for s in subj[q]).values())
    spread = sum(max(collections.Counter(test[q] for q in p).values()) for p in parts)
    return (hard, same, spread)


def solve(probes, sizes, subj, test, excl, iters=6000, restarts=80):
    k = len(sizes)
    assert sum(sizes) == len(probes), (sizes, len(probes))
    rng = random.Random(SEED)
    best = None
    for _ in range(restarts):
        ps = sorted(probes)
        rng.shuffle(ps)
        parts, i = [], 0
        for s in sizes:
            parts.append(ps[i:i + s])
            i += s
        c = cost(parts, subj, test, excl)
        for _ in range(iters):
            a, b = rng.sample(range(k), 2)
            x, y = rng.randrange(len(parts[a])), rng.randrange(len(parts[b]))
            parts[a][x], parts[b][y] = parts[b][y], parts[a][x]
            c2 = cost(parts, subj, test, excl)
            if c2 <= c:
                c = c2
            else:
                parts[a][x], parts[b][y] = parts[b][y], parts[a][x]
        if best is None or c < best[0]:
            best = (c, [sorted(p) for p in parts])
    return best[0], sorted(best[1], key=lambda p: (-len(p), p[0]))


for d in ('macrp_test_in/models', 'macrp_test_in/baseline_docs', 'macrp_test_in/conditions', 'macrp_test_out', 'packets/batches'):
    os.makedirs(os.path.join(U12, d), exist_ok=True)
R = '<scratchpad>/u12'
manifest = {'freeze_head': HEAD, 'partition_seed': SEED, 'exclusion_groups': {}, 'partition_cost': {}, 'control_rule': 'every A and C probe (U12 plan, Section 4)',
            'designer_control_flags_not_used': [], 'batches': []}
used_models, used_docs = set(), set()
for h in ('U12-1', 'U12-2'):
    cond, basis = load(h, 'RESPONDENT_CONDITIONS'), load(h, 'JUDGE_BASIS')
    assert sorted(cond) == sorted(basis), h
    excl = exclusion_groups(h)
    manifest['exclusion_groups'][h] = excl
    for g, mem in excl.items():
        assert mem and all(p in cond for p in mem), (h, g, mem)
    subj = {p: [s for s in c['subjects'] if is_subject(s)] for p, c in cond.items()}
    test = {p: c['test'] for p, c in cond.items()}
    ctl_all = sorted(p for p, c in cond.items() if c['test'] in ('A', 'C'))
    flagged = sorted(p for p, b in basis.items() if b.get('control_eligible'))
    for p in sorted(set(flagged) - set(ctl_all)):
        manifest['designer_control_flags_not_used'].append({'probe_id': p, 'test': test[p], 'reason': 'not an A or C probe; the plan gives the control arm A and C probes only'})
    assert set(ctl_all) <= set(flagged), (h, 'an A or C probe is not flagged control-eligible', sorted(set(ctl_all) - set(flagged)))
    c_main, main = solve(list(cond), SIZES[h]['main'], subj, test, list(excl.values()))
    c_ctl, ctl = solve(ctl_all, SIZES[h]['control'], subj, test, list(excl.values()))
    manifest['partition_cost'][h] = {'main': list(c_main), 'control': list(c_ctl)}
    assert c_main[:2] == (0, 0) and c_ctl[:2] == (0, 0), (h, 'exclusion group or same-subject constraint not met', c_main, c_ctl)
    print(h, 'probes', len(cond), 'groups', excl, 'main cost', c_main, 'control cost', c_ctl)
    for p in cond:
        for s in cond[p]['subjects']:
            assert s in MODEL, (p, s)
            used_models.add(MODEL[s])
    used_docs.update(DOCS[h])
    HDR = ("# Respondent batch {bid} (run LOGH-MACRP-01, fresh sealed set U12, half " + h + ")\n\nRead `RESPONDENT_COMMON.md` "
           "(`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.\n\n")

    def write(bid, arm, ps, body):
        fn = os.path.join(U12, 'macrp_test_in', 'conditions', f'CONDITIONS_{bid}.jsonl')
        with open(fn, 'w', encoding='utf-8', newline='\n') as f:
            for p in ps:
                f.write(json.dumps({k: cond[p][k] for k in ('probe_id', 'state', 'subjects', 'conditions', 'answer_slots')}, ensure_ascii=False) + '\n')
        os.makedirs(os.path.join(U12, 'macrp_test_out', bid), exist_ok=True)
        cf = f'{R}/macrp_test_in/conditions/CONDITIONS_{bid}.jsonl'
        t = HDR.format(bid=bid) + body + (
            f"\n**Probe conditions:** `{cf}`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, "
            f"using the slot names as the keys of `answers`.\n\n**Probes to answer, in this order** ({len(ps)}):\n\n{', '.join(ps)}\n\n"
            f"**Your work folder:** `{R}/macrp_test_out/{bid}/`. It is yours alone. Put any helper script there, and nowhere else.\n\n"
            f"**Output file:** `{R}/macrp_test_out/{bid}/{bid}.jsonl`\n")
        open(os.path.join(U12, 'packets', 'batches', f'{bid}.md'), 'w', encoding='utf-8', newline='\n').write(t)
        manifest['batches'].append({'batch_id': bid, 'half': h, 'arm': arm, 'probes': ps})

    n = h[-1]
    for i, ps in enumerate(main, 1):
        lines = [f'- {p}: ' + '; '.join(f'`{R}/macrp_test_in/models/LOGH_MACRP_01_{MODEL[s]}.md`' for s in cond[p]['subjects']) for p in ps]
        write(f'REVISED-{n}-B{i}', 'revised', ps, "**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model "
              "file or files listed against it below, and read each in full.\n\n**Reference material, per probe** (open nothing else):\n\n" + '\n'.join(lines) + '\n')
        write(f'BASELINE-{n}-B{i}', 'baseline', ps, "**Arm: essay.** Your reference material is a set of analytical essays on the series. For each probe, find what the essays say about the characters it names "
              "(search for their names) and read those passages and the sections around them; you need not read the essays end to end.\n\n**Reference material** (open nothing else):\n\n"
              + '\n'.join(f'- `{R}/macrp_test_in/baseline_docs/{d}`' for d in DOCS[h]) + '\n')
    for i, ps in enumerate(ctl, 1):
        write(f'CONTROL-{n}-C{i}', 'control', ps, "**Arm: none.** You have no reference material. Answer each probe from the character names and the conditions alone.\n")
for m in sorted(used_models):
    fn = f'LOGH_MACRP_01_{m}.md'
    b = subprocess.run(['git', '-C', REPO, 'show', f'{HEAD}:{RUNM}/{fn}'], capture_output=True, check=True).stdout
    assert hashlib.sha256(b).hexdigest() == freeze[fn], fn
    open(os.path.join(U12, 'macrp_test_in', 'models', fn), 'wb').write(b)
for d in sorted(used_docs):
    b = open(os.path.join(SP, 'macrp_test_in', 'baseline_docs', d), 'rb').read()
    g = subprocess.run(['git', '-C', REPO, 'show', f'{HEAD}:{SYN}/{d}'], capture_output=True, check=True).stdout
    assert b == g, d
    open(os.path.join(U12, 'macrp_test_in', 'baseline_docs', d), 'wb').write(b)
json.dump(manifest, open(os.path.join(U12, 'macrp_work', 'batch_manifest.json'), 'w', encoding='utf-8', newline='\n'), indent=1, ensure_ascii=False)
print('models', len(used_models), 'docs', len(used_docs), 'batches', len(manifest['batches']))
print('designer control flags not used:', manifest['designer_control_flags_not_used'])
for b in manifest['batches']:
    print(f"  {b['batch_id']:14s} {b['arm']:8s} {', '.join(b['probes'])}")
