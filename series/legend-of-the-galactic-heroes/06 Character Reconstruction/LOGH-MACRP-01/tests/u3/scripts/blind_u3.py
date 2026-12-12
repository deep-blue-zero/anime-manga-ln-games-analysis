"""Blind and normalize U3 respondent outputs for two independent judges (LOGH-MACRP-01, U3).

Usage: python -I blind_u3.py <u3_root>
Reads  macrp_work/batch_manifest.json and macrp_test_out/<batch_id>.jsonl
Writes macrp_judging/BLINDED_RESPONSES_<J>.jsonl for J in U3-J1, U3-J2 (no arm information; each
       judge gets its own shuffle), macrp_work/BLINDING_KEY.json (per judge: label -> arm per probe),
       macrp_work/blinding_normalization.jsonl, macrp_work/blinding_report.txt.
The normalization rules are those of tests/scripts/blind.py (tranche 4), unchanged.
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
JUDGES = ['U3-J1', 'U3-J2']
out, problems = {}, []
for b in m['batches']:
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
    extra = set(got) - set(b['probes'])
    if extra:
        problems.append(f"{b['batch_id']}: unexpected probes {sorted(extra)}")

NAME = r"[A-Z][A-Za-z\u00e9\u00fc\u00f6\u00e4\u00e3]+"
NORM = [
    (re.compile(r"\bF-S\d+(?:\s*O\d+)?\b|\bS\d{2}-M\d+\b|\b[A-Z]-[A-Z]\d+\b|\b(?!P-\d{3}\b)(?!U3-P\d{2}\b)[A-Z]{1,4}-\d+[a-z]?\b"), '[ref]'),
    (re.compile(r"\b[MG]\d{2}-C\d{2}(?:\s*\u00a7\s*[\u2160-\u2169]+(?:[\u2013-][\u2160-\u2169]+)?)?"), '[ref]'),
    (re.compile(r"(?i)\b(?:docs?|documents?|essays?)\s*0?\d{1,2}(?:\s*(?:and|,|/|&)\s*0?\d{1,2})*\b"), '[ref]'),
    (re.compile(r"(?i:" r"\b(?:the |this |that |his |her |their |both |each ))?(?:\b" + NAME + r"(?:'s)? )?(?i:(?:compact )?(?:draft )?(?:models?|essays?|monographs?|docs))\b"), '[ref]'),
    (re.compile(r"(?i)\bthe document\b"), '[ref]'),
    (re.compile(r"(?i)\breference material\b"), '[ref]'),
]
RESIDUAL = re.compile(r"(?i)\b(models?|essays?|monographs?|documents?|docs?)\b")
norm_log = []
SCENARIO_WORDS = json.load(open(S + '/macrp_work/scenario_words.json', encoding='utf-8')) if os.path.exists(S + '/macrp_work/scenario_words.json') else {}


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


probes = [pid for b in m['batches'] if b['arm'] == 'revised' for pid in b['probes']]
normalized, over, residual = {}, [], []
for pid in probes:
    for arm, o in out.get(pid, {}).items():
        words = sum(len(str(v).split()) for v in o.get('answers', {}).values())
        if words > 240:
            over.append((pid, arm, words))
        answers = {k: norm(pid, arm, k, v) for k, v in o.get('answers', {}).items()}
        for k, v in answers.items():
            if isinstance(v, str):
                for mt in RESIDUAL.finditer(v):
                    residual.append((pid, arm, k, v[max(0, mt.start() - 50):mt.end() + 30]))
        normalized[(pid, arm)] = {'answers': answers, 'confidence': o.get('confidence'),
                                  'distance': o.get('distance'), 'abstained': o.get('abstained')}
key = {'judges': {}}
os.makedirs(S + '/macrp_judging', exist_ok=True)
for j in JUDGES:
    seed = secrets.randbits(64)
    rng = random.Random(seed)
    key['judges'][j] = {'seed': seed, 'probes': {}}
    lines = []
    for pid in probes:
        arms = sorted(out.get(pid, {}))
        rng.shuffle(arms)
        key['judges'][j]['probes'][pid] = {}
        for i, arm in enumerate(arms, 1):
            label = f'R{i}'
            key['judges'][j]['probes'][pid][label] = arm
            lines.append(json.dumps(dict({'probe_id': pid, 'label': label}, **normalized[(pid, arm)]), ensure_ascii=False))
    with open(f'{S}/macrp_judging/BLINDED_RESPONSES_{j}.jsonl', 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
with open(S + '/macrp_work/BLINDING_KEY.json', 'w', encoding='utf-8', newline='\n') as f:
    json.dump(key, f, indent=1)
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
print('\n'.join(rep[:80]))
