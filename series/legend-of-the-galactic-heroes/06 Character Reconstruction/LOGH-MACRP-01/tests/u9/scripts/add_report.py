"""Append a respondent's hand-back to macrp_work/respondent_reports.jsonl. Usage: add_report.py <batch> <sha256> <lines> <note>"""
import json, os, sys, datetime
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
b, d, n, note = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
assert len(d) == 64
p = os.path.join(SP, 'u9', 'macrp_work', 'respondent_reports.jsonl')
seen = [json.loads(l)['batch'] for l in open(p, encoding='utf-8')] if os.path.exists(p) else []
assert b not in seen, b
with open(p, 'a', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps({'batch': b, 'reported': d, 'lines': n, 'note': note,
                        'received_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}, ensure_ascii=False) + '\n')
print('recorded', b)
