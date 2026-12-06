"""Blind and normalize respondent outputs for judging (LOGH-MACRP-01 Stage 4).

Usage: python -I blind.py <scratchpad>
Writes:
  macrp_judging/BLINDED_RESPONSES_<J>.jsonl  per judge batch (no arm information)
  macrp_work/BLINDING_KEY.json               label -> arm per probe (principal only)
  macrp_work/judge_batches.json              probe IDs per judge
  macrp_work/blinding_normalization.jsonl    every arm-term substitution made
  macrp_work/blinding_report.txt             counts, over-length answers, missing answers, residual terms

Normalization: answer text is kept as written except that words naming the kind of
reference material (model, essay, document number), rule and finding identifiers, and
chapter locators are replaced by neutral markers ([ref], [loc]), because they would tell
a judge which arm a response came from. Each substitution is logged.
"""
import json
import os
import random
import re
import secrets
import sys
from collections import Counter

S = sys.argv[1]
m = json.load(open(S + '/macrp_work/batch_manifest.json', encoding='utf-8'))
out = {}
problems = []


def staged(batch, pid):
    lp = f"{S}/macrp_test_out/stage_logs/{batch}__{pid}.jsonl"
    if not os.path.exists(lp):
        return None
    rows = [json.loads(x) for x in open(lp, encoding='utf-8') if x.strip()]
    closing = next((r['closing'] for r in rows if 'closing' in r), None)
    if closing is None:
        return None
    answers = {f"stage_{r['stage']}": r['answer'] for r in rows if 'stage' in r}
    answers['register'] = closing.get('register')
    return {'probe_id': pid, 'answers': answers, 'confidence': closing.get('confidence'),
            'distance': closing.get('distance'), 'abstained': closing.get('abstained'),
            'recognition': closing.get('recognition')}


for b in m['batches']:
    if b['batch_id'].endswith('-D'):
        for pid in b['probes']:
            o = staged(b['batch_id'], pid)
            if o is None:
                problems.append(f"{b['batch_id']}: no finished stage log for {pid}")
            else:
                out.setdefault(pid, {})[b['arm']] = o
        continue
    p = f"{S}/macrp_test_out/{b['batch_id']}.jsonl"
    if not os.path.exists(p):
        problems.append('missing file ' + b['batch_id'])
        continue
    got = {}
    for n, line in enumerate(open(p, encoding='utf-8'), 1):
        line = line.strip()
        if not line:
            continue
        try:
            o = json.loads(line)
        except json.JSONDecodeError as e:
            problems.append(f"{b['batch_id']} line {n}: {e}")
            continue
        got[o['probe_id']] = o
    for pid in b['probes']:
        if pid not in got:
            problems.append(f"{b['batch_id']}: no answer for {pid}")
            continue
        out.setdefault(pid, {})[b['arm']] = got[pid]

NAME = r"[A-Z][A-Za-z\u00e9\u00fc\u00f6\u00e4\u00e3]+"
NORM = [
    (re.compile(r"\bF-S\d+(?:\s*O\d+)?\b|\bS\d{2}-M\d+\b|\b[A-Z]-[A-Z]\d+\b|\b(?!P-\d{3}\b)[A-Z]{1,4}-\d+[a-z]?\b"), '[ref]'),
    (re.compile(r"\b[MG]\d{2}-C\d{2}(?:\s*\u00a7\s*[\u2160-\u2169]+(?:[\u2013-][\u2160-\u2169]+)?)?"), '[ref]'),
    (re.compile(r"(?i)\b(?:docs?|documents?|essays?)\s*0?\d{1,2}(?:\s*(?:and|,|/|&)\s*0?\d{1,2})*\b"), '[ref]'),
    (re.compile(r"(?i:" r"\b(?:the |this |that |his |her |their |both |each ))?(?:\b" + NAME + r"(?:'s)? )?(?i:(?:compact )?(?:draft )?(?:models?|essays?|monographs?|docs))\b"), '[ref]'),
    (re.compile(r"(?i)\bthe document\b"), '[ref]'),
    (re.compile(r"(?i)\breference material\b"), '[ref]'),
]
# P-001's own scenario is about a written report ("no document" / "documents that ..."),
# so the generic document rules are not applied to it.
SCENARIO_WORDS = {'P-001': {r"(?i)\bthe document\b"}}
RESIDUAL = re.compile(r"(?i)\b(models?|essays?|monographs?|documents?|docs?)\b")
norm_log = []


def norm(pid, arm, slot, text):
    if not isinstance(text, str):
        return text
    for rx, rep in NORM:
        if rx.pattern in SCENARIO_WORDS.get(pid, ()):
            continue
        for mt in rx.finditer(text):
            norm_log.append({'probe_id': pid, 'arm': arm, 'slot': slot, 'matched': mt.group(0), 'replacement': rep})
        text = rx.sub(rep, text)
    return text


seed = secrets.randbits(64)
rng = random.Random(seed)
key = {'seed': seed, 'probes': {}}
over = []
residual = []
JB = {
    'J1': 'REVISED-IMP1',
    'J2': 'REVISED-IMP2',
    'J3': 'REVISED-REP1',
    'J4': 'REVISED-REP2',
}
batch_probes = {b['batch_id']: b['probes'] for b in m['batches']}
fx = batch_probes['REVISED-FX']
judge_probes = {j: list(batch_probes[bid]) for j, bid in JB.items()}
judge_probes['J1'] += fx[:6]
judge_probes['J3'] += fx[6:]
judge_probes['J2'] += ['P-030']
judge_probes['J3'] += ['P-032']
judge_probes['J4'] += ['P-031']
os.makedirs(S + '/macrp_judging', exist_ok=True)
for j, pids in judge_probes.items():
    lines = []
    for pid in pids:
        arms = sorted(out.get(pid, {}))
        rng.shuffle(arms)
        key['probes'][pid] = {}
        for i, arm in enumerate(arms, 1):
            o = out[pid][arm]
            label = f'R{i}'
            key['probes'][pid][label] = arm
            words = sum(len(str(v).split()) for v in o.get('answers', {}).values())
            limit = 240 if pid not in ('P-030', 'P-031', 'P-032') else 90 * (len(o['answers']) - 1) + 80
            if words > limit:
                over.append((pid, arm, words))
            answers = {k: norm(pid, arm, k, v) for k, v in o.get('answers', {}).items()}
            for k, v in answers.items():
                if isinstance(v, str):
                    for mt in RESIDUAL.finditer(v):
                        residual.append((pid, arm, k, v[max(0, mt.start() - 50):mt.end() + 30]))
            lines.append(json.dumps({'probe_id': pid, 'label': label, 'answers': answers,
                                     'confidence': o.get('confidence'), 'distance': o.get('distance'),
                                     'abstained': o.get('abstained')}, ensure_ascii=False))
    with open(f'{S}/macrp_judging/BLINDED_RESPONSES_{j}.jsonl', 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
with open(S + '/macrp_work/BLINDING_KEY.json', 'w', encoding='utf-8', newline='\n') as f:
    json.dump(key, f, indent=1)
with open(S + '/macrp_work/judge_batches.json', 'w', encoding='utf-8', newline='\n') as f:
    json.dump(judge_probes, f, indent=1)
with open(S + '/macrp_work/blinding_normalization.jsonl', 'w', encoding='utf-8', newline='\n') as f:
    for r in norm_log:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
nc = Counter(r['arm'] for r in norm_log)
rep = [f'probes with answers: {len(out)}', f'problems: {len(problems)}'] + problems
rep += [f'normalization substitutions by arm: {dict(nc)}']
rep += [f'over length bound: {len(over)}'] + [f'  {p} {a} {w}' for p, a, w in over]
rep += [f'residual reference terms after normalization: {len(residual)}'] + [f'  {p} {a} {k}: {c}' for p, a, k, c in residual]
with open(S + '/macrp_work/blinding_report.txt', 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(rep) + '\n')
print('\n'.join(rep[:60]))
