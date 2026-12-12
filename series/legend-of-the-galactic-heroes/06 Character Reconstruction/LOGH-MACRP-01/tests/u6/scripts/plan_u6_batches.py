"""Search for a U6 batch partition (LOGH-MACRP-01). Hard: no two members of one exclusion group in a batch.
Soft: fewest same-subject pairs, then the most even spread of test types. Seed recorded; output is pasted into build_u6_batches.py."""
import json, sys, random, itertools, collections
sys.stdout.reconfigure(encoding='utf-8')
import os
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'macrp_admin') + '/'  # committed copy: the run used the literal working-plane path; nothing else differs
EXCL = {'U6-1': {'X01': [4, 6], 'X02': [7, 8, 10, 35], 'X03': [11, 16, 17], 'X04': [12, 13, 19, 28, 34], 'X05': [27, 29],
                 'X06': [21, 23], 'X07': [25, 26], 'X08': [2, 20], 'X09': [14, 30]},
        'U6-2': {'X01': [5, 6], 'X02': [7, 10], 'X03': [8, 9], 'X04': [14, 35], 'X05': [19, 20, 21], 'X06': [22, 23],
                 'X07': [28, 29], 'X08': [17, 35]}}
SEED = 20261206
def cost(parts, subj, test, excl):
    hard = sum(max(0, len(set(p) & set(m)) - 1) for p in parts for m in excl)
    same = sum(c * (c - 1) // 2 for p in parts for c in collections.Counter(s for q in p for s in subj[q]).values())
    spread = sum(max(collections.Counter(test[q] for q in p).values()) for p in parts)
    return (hard, same, spread)
def solve(probes, k, sizes, subj, test, excl, iters=4000, restarts=60):
    rng = random.Random(SEED); best = None
    for _ in range(restarts):
        ps = probes[:]; rng.shuffle(ps)
        parts, i = [], 0
        for s in sizes: parts.append(ps[i:i + s]); i += s
        c = cost(parts, subj, test, excl)
        for _ in range(iters):
            a, b = rng.sample(range(k), 2); x, y = rng.randrange(len(parts[a])), rng.randrange(len(parts[b]))
            parts[a][x], parts[b][y] = parts[b][y], parts[a][x]
            c2 = cost(parts, subj, test, excl)
            if c2 <= c: c = c2
            else: parts[a][x], parts[b][y] = parts[b][y], parts[a][x]
        if best is None or c < best[0]: best = (c, [sorted(p) for p in parts])
    return best
for h in ('U6-1', 'U6-2'):
    cond = {json.loads(l)['probe_id']: json.loads(l) for l in open(A + h + '_RESPONDENT_CONDITIONS.jsonl', encoding='utf-8') if l.strip()}
    basis = {json.loads(l)['probe_id']: json.loads(l) for l in open(A + h + '_JUDGE_BASIS.jsonl', encoding='utf-8') if l.strip()}
    subj = {p: c['subjects'] for p, c in cond.items()}; test = {p: c['test'] for p, c in cond.items()}
    excl = [[f'{h}-P{n:02d}' for n in m] for m in EXCL[h].values()]
    allp = sorted(cond)
    c, parts = solve(allp, 5, [7] * 5, subj, test, excl)
    print(h, 'main', c)
    for i, p in enumerate(sorted(parts, key=lambda x: x[0]), 1): print(f'  B{i}', p, [test[q] for q in p])
    ctl = sorted(p for p, b in basis.items() if b['control_eligible'])
    n = len(ctl); sizes = [(n + 1) // 2, n // 2]
    c, parts = solve(ctl, 2, sizes, subj, test, excl)
    print(h, 'control', n, c)
    for i, p in enumerate(sorted(parts, key=lambda x: x[0]), 1): print(f'  C{i}', p)
