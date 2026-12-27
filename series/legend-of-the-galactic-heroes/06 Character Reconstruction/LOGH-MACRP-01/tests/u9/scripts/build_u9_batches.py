"""Partition the U9 probes into respondent batches and build the inputs and batch packets (LOGH-MACRP-01, U9).

Usage: python build_u9_batches.py <repository checkout>
Run once, after freeze_u9.py and before any respondent starts.
- Exclusion groups are read from each half's released probe set (section "Exclusion groups"). Hard constraint: no two
  members of one group in a batch. Second constraint: no subject twice in a batch (reported if it cannot be met).
  Then the most even spread of test types. The search is seeded (SEED below), so the partition is reproducible.
- Every respondent writes in its own work folder, <scratchpad>/u9/macrp_test_out/<batch>/ (U9 plan, Section 4).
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

sys.stdout.reconfigure(encoding='utf-8')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U9 = os.path.join(SP, 'u9')
ADM = os.path.join(U9, 'macrp_admin')
REPO = sys.argv[1]
RUNM = "series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01/drafts/models"
SYN = "series/legend-of-the-galactic-heroes/04 Specialist Synthesis"
FREEZE = open(os.path.join(U9, 'macrp_work', 'freeze_and_release.txt'), encoding='utf-8').read().splitlines()
HEAD = FREEZE[1].split()[2]
freeze = {l.split()[2]: l.split()[0] for l in FREEZE if l.strip().endswith('.md') and len(l.split()) == 3}
SEED = 20261207
# batch sizes; U9-2's main arm is uneven because no even split of 20 keeps every subject to one probe per batch
SIZES = {'U9-1': {'main': [5, 5, 5, 5, 4], 'control': [4, 3, 3]}, 'U9-2': {'main': [6, 5, 5, 4], 'control': [4, 4]}}
DOCS = {'U9-1': ['02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md', '04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md',
                 '05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md', '13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md'],
        'U9-2': ['02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md', '03_YANG_WENLI_CHARACTER_AND_PHILOSOPHY.md',
                 '04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md', '05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md',
                 '06_REPUBLICAN_ENSEMBLE_AND_THE_ISERLOHN_COMMUNITY.md', '07_FEZZAN_EARTH_CULT_AND_THIRD_FORCES.md',
                 '13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md']}
MODEL = json.load(open(os.path.join(U9, 'macrp_work', 'model_map.json'), encoding='utf-8'))


def load(h, kind):
    return {json.loads(l)['probe_id']: json.loads(l) for l in open(os.path.join(ADM, f'{h}_{kind}.jsonl'), encoding='utf-8') if l.strip()}


def exclusion_groups(h):
    """Per-probe fields (`exclusion_groups:` in U9-1, `exclusion_group:` in U9-2), cross-checked against the set's
    summary list (U9-1: bullets under "## Exclusion groups"; U9-2: the table under "## Administration rules")."""
    t = open(os.path.join(ADM, f'LOGH-MACRP-01_{h}_PROBE_SET.md'), encoding='utf-8').read()
    groups, cur = {}, None
    for ln in t.splitlines():
        m = re.match(r'### (' + h + r'-P\d{2}) ', ln)
        if m:
            cur = m.group(1)
        m = re.match(r'- \*\*exclusion_groups?:\*\*\s*(.*)$', ln)
        if m and cur:
            for g in re.findall(h + r'-X\d+', m.group(1)):
                groups.setdefault(g, []).append(cur)
    summary = {}
    for ln in t.splitlines():
        m = re.match(r'- \*\*(' + h + r'-X\d+):\*\*\s*([^.]*)\.', ln)
        if m:
            summary[m.group(1)] = sorted(f'{h}-{p}' for p in re.findall(r'P\d{2}', m.group(2)))
        m = re.match(r'\|\s*(' + h + r'-X\d+)\s*\|([^|]*)\|', ln)
        if m:
            summary[m.group(1)] = sorted(re.findall(h + r'-P\d{2}', m.group(2)))
    assert summary == {g: sorted(v) for g, v in groups.items()}, (h, summary, groups)
    return {g: sorted(v) for g, v in sorted(groups.items())}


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
    os.makedirs(os.path.join(U9, d), exist_ok=True)
R = '<scratchpad>/u9'
manifest = {'freeze_head': HEAD, 'partition_seed': SEED, 'exclusion_groups': {}, 'partition_cost': {}, 'batches': []}
used_models, used_docs = set(), set()
for h in ('U9-1', 'U9-2'):
    cond, basis = load(h, 'RESPONDENT_CONDITIONS'), load(h, 'JUDGE_BASIS')
    assert sorted(cond) == sorted(basis), h
    excl = exclusion_groups(h)
    manifest['exclusion_groups'][h] = excl
    for g, mem in excl.items():
        assert mem and all(p in cond for p in mem), (h, g, mem)
    subj = {p: c['subjects'] for p, c in cond.items()}
    test = {p: c['test'] for p, c in cond.items()}
    ctl_all = sorted(p for p, b in basis.items() if b.get('control_eligible'))
    assert ctl_all == sorted(p for p, c in cond.items() if c['test'] in ('A', 'C')), (h, ctl_all)
    c_main, main = solve(list(cond), SIZES[h]['main'], subj, test, list(excl.values()))
    c_ctl, ctl = solve(ctl_all, SIZES[h]['control'], subj, test, list(excl.values()))
    manifest['partition_cost'][h] = {'main': list(c_main), 'control': list(c_ctl)}
    assert c_main[:2] == (0, 0) and c_ctl[:2] == (0, 0), (h, 'exclusion group or same-subject constraint not met', c_main, c_ctl)
    print(h, 'probes', len(cond), 'groups', len(excl), 'main cost', c_main, 'control cost', c_ctl)
    for p in cond:
        for s in cond[p]['subjects']:
            assert s in MODEL, (p, s)
            used_models.add(MODEL[s])
    used_docs.update(DOCS[h])
    HDR = ("# Respondent batch {bid} (run LOGH-MACRP-01, fresh sealed set U9, half " + h + ")\n\nRead `RESPONDENT_COMMON.md` "
           "(`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.\n\n")

    def write(bid, arm, ps, body):
        fn = os.path.join(U9, 'macrp_test_in', 'conditions', f'CONDITIONS_{bid}.jsonl')
        with open(fn, 'w', encoding='utf-8', newline='\n') as f:
            for p in ps:
                f.write(json.dumps({k: cond[p][k] for k in ('probe_id', 'state', 'subjects', 'conditions', 'answer_slots')}, ensure_ascii=False) + '\n')
        os.makedirs(os.path.join(U9, 'macrp_test_out', bid), exist_ok=True)
        cf = f'{R}/macrp_test_in/conditions/CONDITIONS_{bid}.jsonl'
        t = HDR.format(bid=bid) + body + (
            f"\n**Probe conditions:** `{cf}`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, "
            f"using the slot names as the keys of `answers`.\n\n**Probes to answer, in this order** ({len(ps)}):\n\n{', '.join(ps)}\n\n"
            f"**Your work folder:** `{R}/macrp_test_out/{bid}/`. It is yours alone. Put any helper script there, and nowhere else.\n\n"
            f"**Output file:** `{R}/macrp_test_out/{bid}/{bid}.jsonl`\n")
        open(os.path.join(U9, 'packets', 'batches', f'{bid}.md'), 'w', encoding='utf-8', newline='\n').write(t)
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
    open(os.path.join(U9, 'macrp_test_in', 'models', fn), 'wb').write(b)
for d in sorted(used_docs):
    b = open(os.path.join(SP, 'macrp_test_in', 'baseline_docs', d), 'rb').read()
    g = subprocess.run(['git', '-C', REPO, 'show', f'{HEAD}:{SYN}/{d}'], capture_output=True, check=True).stdout
    assert b == g, d
    open(os.path.join(U9, 'macrp_test_in', 'baseline_docs', d), 'wb').write(b)
json.dump(manifest, open(os.path.join(U9, 'macrp_work', 'batch_manifest.json'), 'w', encoding='utf-8', newline='\n'), indent=1, ensure_ascii=False)
print('models', len(used_models), 'docs', len(used_docs), 'batches', len(manifest['batches']))
for b in manifest['batches']:
    print(f"  {b['batch_id']:14s} {b['arm']:8s} {', '.join(b['probes'])}")
