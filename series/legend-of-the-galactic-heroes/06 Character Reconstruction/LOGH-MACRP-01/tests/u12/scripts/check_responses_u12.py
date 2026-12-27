"""Check U12 respondent outputs against their reports and batch lists (LOGH-MACRP-01, U12)."""
import json, os, sys, hashlib, collections
sys.stdout.reconfigure(encoding='utf-8')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U12 = os.path.join(SP, 'u12')
man = {b['batch_id']: b for b in json.load(open(os.path.join(U12, 'macrp_work', 'batch_manifest.json'), encoding='utf-8'))['batches']}
RP = os.path.join(U12, 'macrp_work', 'respondent_reports.jsonl')
rep = {json.loads(l)['batch']: json.loads(l) for l in open(RP, encoding='utf-8') if l.strip()} if os.path.exists(RP) else {}
slots = {}
for h in ('U12-1', 'U12-2'):
    for l in open(os.path.join(U12, 'macrp_admin', f'{h}_RESPONDENT_CONDITIONS.jsonl'), encoding='utf-8'):
        if l.strip(): o = json.loads(l); slots[o['probe_id']] = o['answer_slots']
KEYS = {'probe_id', 'answers', 'confidence', 'distance', 'abstained', 'recognition'}
texts = collections.defaultdict(list)
for bid, b in man.items():
    fn = os.path.join(U12, 'macrp_test_out', bid, f'{bid}.jsonl')
    if not os.path.exists(fn): print(f'{bid:14s} MISSING'); continue
    raw = open(fn, 'rb').read(); d = hashlib.sha256(raw).hexdigest()
    rows = [json.loads(l) for l in raw.decode('utf-8').splitlines() if l.strip()]
    ids = [r['probe_id'] for r in rows]
    probs = []
    if bid in rep and rep[bid]['reported'] != d: probs.append('HASH_MISMATCH')
    if bid not in rep: probs.append('no report yet')
    if b'\r' in raw: probs.append('CR')
    if ids != b['probes']: probs.append(f'ORDER/IDS {ids}')
    for r in rows:
        if set(r) != KEYS: probs.append(f"{r['probe_id']} keys {sorted(set(r) ^ KEYS)}")
        miss = [s for s in slots[r['probe_id']] if s not in r.get('answers', {})]
        extra = [s for s in r.get('answers', {}) if s not in slots[r['probe_id']]]
        if miss or extra: probs.append(f"{r['probe_id']} slots missing {len(miss)} extra {len(extra)}")
        wc = sum(len(str(v).split()) for v in r.get('answers', {}).values())
        if wc > 240: probs.append(f"{r['probe_id']} {wc}w")
        if r.get('confidence') not in ('high', 'medium', 'low'): probs.append(f"{r['probe_id']} conf={r.get('confidence')!r}")
        if r.get('distance') not in ('near', 'moderate', 'far'): probs.append(f"{r['probe_id']} dist={r.get('distance')!r}")
        texts[json.dumps(r.get('answers'), ensure_ascii=False, sort_keys=True)].append((bid, r['probe_id']))
    extra = sorted(set(os.listdir(os.path.join(U12, 'macrp_test_out', bid))) - {f'{bid}.jsonl'})
    if extra: probs.append(f'other files in work folder {extra}')
    print(f'{bid:14s} {d[:12]} lines={len(rows)}', '; '.join(probs) if probs else 'OK')
dups = [v for v in texts.values() if len(v) > 1]
print('identical answer sets across files:', dups or 'none')
