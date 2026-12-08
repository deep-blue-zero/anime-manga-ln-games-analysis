"""Blind and normalize U12 respondent outputs for four independent judges (LOGH-MACRP-01, U12).

Usage: python -I blind_u12.py <u12_root>
Reads  macrp_work/batch_manifest.json, macrp_test_out/<batch_id>/<batch_id>.jsonl, macrp_admin/U12-*_RESPONDENT_CONDITIONS.jsonl
Writes macrp_judging/BLINDED_RESPONSES_<J>.jsonl (U12-J1, U12-J2 for half U12-1; U12-J3, U12-J4 for half U12-2; no arm
       information; each judge gets its own shuffle), macrp_work/BLINDING_KEY.json, macrp_work/blinding_normalization.jsonl,
       macrp_work/blinding_report.txt.
Normalization: the tranche 4 rules (tests/scripts/blind.py, as in blind_u3.py), unchanged, plus the four U6 additions (U9 plan, Section 4), each
logged like the others: (a) two romanizations found only in the essay arm are replaced by the spelling the conditions use
(Poplan -> Poplin, Cazellnu -> Cazerne); (b) bare volume identifiers (M01-M10, G01-G05) and (c) hyphenless rule or row
identifiers (two to four capitals and digits, e.g. KE1) become [ref], as chapter locators and hyphenated identifiers already do;
(d) the word 'modelled' (or 'modeled'), which the tranche 4 rules miss, becomes [ref]. One U9 addition (U12 plan, Section 4):
(e) gaiden story locators (G05-MORNING, G05-GOLDEN and the like, with any section mark) become [ref], as chapter locators do.
Answer keys that differ from the probe's answer slots are mapped to the slot names by position and logged.
A response that omits a slot is passed as written, in slot order, and logged.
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
HALVES = {'U12-1': ['U12-J1', 'U12-J2'], 'U12-2': ['U12-J3', 'U12-J4']}
slots = {}
for h in HALVES:
    for l in open(f'{S}/macrp_admin/{h}_RESPONDENT_CONDITIONS.jsonl', encoding='utf-8'):
        if l.strip():
            o = json.loads(l)
            slots[o['probe_id']] = o['answer_slots']
out, problems = {}, []
for b in m['batches']:
    p = f"{S}/macrp_test_out/{b['batch_id']}/{b['batch_id']}.jsonl"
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
    (re.compile(r"\bF-S\d+(?:\s*O\d+)?\b|\bS\d{2}-M\d+\b|\b[A-Z]-[A-Z]\d+\b|\b(?!P-\d{3}\b)(?!U\d{1,2}-\d-P\d{2}\b)[A-Z]{1,4}-\d+[a-z]?\b"), '[ref]'),
    (re.compile(r"\b[MG]\d{2}-C\d{2}(?:\s*\u00a7\s*[\u2160-\u2169]+(?:[\u2013-][\u2160-\u2169]+)?)?"), '[ref]'),
    (re.compile(r"(?i)\b(?:docs?|documents?|essays?)\s*0?\d{1,2}(?:\s*(?:and|,|/|&)\s*0?\d{1,2})*\b"), '[ref]'),
    (re.compile(r"(?i:" r"\b(?:the |this |that |his |her |their |both |each ))?(?:\b" + NAME + r"(?:'s)? )?(?i:(?:compact )?(?:draft )?(?:models?|essays?|monographs?|docs))\b"), '[ref]'),
    (re.compile(r"(?i)\bthe document\b"), '[ref]'),
    (re.compile(r"(?i)\breference material\b"), '[ref]'),
    # the four U6 additions
    (re.compile(r"\bPoplan\b"), 'Poplin'),
    (re.compile(r"\bCazellnu\b"), 'Cazerne'),
    (re.compile(r"\b(?:M(?:0[1-9]|10)|G0[1-5])\b(?!-)"), '[ref]'),
    (re.compile(r"\b(?!U\d\b)[A-Z]{2,4}\d{1,3}\b"), '[ref]'),
    (re.compile(r"(?i)\bmodell?ed\b"), '[ref]'),
    # the U9 addition
    (re.compile(r"\bG\d{2}-[A-Z]{3,}\b(?:\s*\u00a7\s*[\u2160-\u2169]+(?:[\u2013-][\u2160-\u2169]+)?)?"), '[ref]'),
]
RESIDUAL = re.compile(r"(?i)\b(models?|essays?|monographs?|documents?|docs?)\b")
norm_log = []
SCENARIO_WORDS = {}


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


key = {'judges': {}, 'key_remaps': [], 'missing_slots': []}
os.makedirs(S + '/macrp_judging', exist_ok=True)
over, residual, counts = [], [], {}
for h, judges in HALVES.items():
    probes = [pid for b in m['batches'] if b['arm'] == 'revised' and b['half'] == h for pid in b['probes']]
    probes.sort()
    normalized = {}
    for pid in probes:
        for arm, o in out.get(pid, {}).items():
            ans = o.get('answers', {})
            if list(ans) != slots[pid]:
                if set(ans) != set(slots[pid]) and len(ans) == len(slots[pid]):
                    key['key_remaps'].append({'probe_id': pid, 'arm': arm, 'from': [k for k in ans if k not in slots[pid]],
                                              'to': [s for s in slots[pid] if s not in ans]})
                    ans = dict(zip(slots[pid], ans.values()))
                elif set(ans) == set(slots[pid]):
                    ans = {s: ans[s] for s in slots[pid]}
                elif set(ans) < set(slots[pid]):
                    key['missing_slots'].append({'probe_id': pid, 'arm': arm, 'missing': [s for s in slots[pid] if s not in ans]})
                    ans = {s: ans[s] for s in slots[pid] if s in ans}
                else:
                    problems.append(f'{pid} {arm}: answer keys do not match slots')
            words = sum(len(str(v).split()) for v in ans.values())
            if words > 240:
                over.append((pid, arm, words))
            answers = {k: norm(pid, arm, k, v) for k, v in ans.items()}
            for k, v in answers.items():
                if isinstance(v, str):
                    for mt in RESIDUAL.finditer(v):
                        residual.append((pid, arm, k, v[max(0, mt.start() - 50):mt.end() + 30]))
            normalized[(pid, arm)] = {'answers': answers, 'confidence': o.get('confidence'),
                                      'distance': o.get('distance'), 'abstained': o.get('abstained')}
    counts[h] = {'probes': len(probes), 'responses': len(normalized)}
    for j in judges:
        seed = secrets.randbits(64)
        rng = random.Random(seed)
        key['judges'][j] = {'half': h, 'seed': seed, 'probes': {}}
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
nr = Counter((r['arm'], r['replacement'] if r['replacement'] != '[ref]' else '[ref]') for r in norm_log)
rep = [f'halves: {counts}', f'probes with answers: {len(out)}', f'problems: {len(problems)}'] + problems
rep += [f'answer-key remaps by position: {len(key["key_remaps"])}'] + [f'  {r}' for r in key['key_remaps']]
rep += [f'responses missing a slot (passed as written, slot absent): {len(key["missing_slots"])}'] + [f'  {r}' for r in key['missing_slots']]
rep += [f'normalization substitutions by arm: {dict(nc)}', f'by arm and replacement: {dict(nr)}']
rep += [f'over length bound (240 words): {len(over)}'] + [f'  {p} {a} {w}' for p, a, w in over]
rep += [f'residual reference terms after normalization: {len(residual)}'] + [f'  {p} {a} {k}: {c}' for p, a, k, c in residual]
with open(S + '/macrp_work/blinding_report.txt', 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(rep) + '\n')
print('\n'.join(rep[:120]))
