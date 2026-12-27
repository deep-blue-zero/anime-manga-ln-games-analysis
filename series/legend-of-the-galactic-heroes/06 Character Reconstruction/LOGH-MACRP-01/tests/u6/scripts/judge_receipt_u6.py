"""Verify one U6 judge output against its blinded input and append a receipt (LOGH-MACRP-01, U6).

Usage: python -I judge_receipt_u6.py <u6_root> <judge> <agent_id> <reported_sha256> <note>
As judge_receipt.py of U3, with this docstring and UTF-8 console output added.
"""
import hashlib, json, os, sys, time
sys.stdout.reconfigure(encoding="utf-8")
S, j, agent, reported, note = sys.argv[1:6]
p = os.path.join(S, 'macrp_judging', f'JUDGMENTS_{j}.jsonl')
b = open(p, 'rb').read()
rows = [json.loads(x) for x in b.decode('utf-8').splitlines() if x.strip()]
exp = set()
for l in open(os.path.join(S, 'macrp_judging', f'BLINDED_RESPONSES_{j}.jsonl'), encoding='utf-8'):
    o = json.loads(l); exp.add((o['probe_id'], o['label']))
got = [(r.get('probe_id'), r.get('label')) for r in rows]
rec = {'judge': j, 'agent_id': agent, 'utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'note': note,
       'sha256': hashlib.sha256(b).hexdigest(), 'reported': reported, 'match': hashlib.sha256(b).hexdigest() == reported,
       'lines': len(rows), 'crlf': b'\r\n' in b, 'missing': sorted(exp - set(got)), 'extra': sorted(set(got) - exp),
       'duplicates': len(got) - len(set(got)), 'basis_issue_true': [r['probe_id'] for r in rows if r.get('basis_issue') is True]}
with open(os.path.join(S, 'macrp_work', 'judge_receipts.jsonl'), 'a', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps(rec, ensure_ascii=False) + '\n')
print(json.dumps(rec, ensure_ascii=False))
