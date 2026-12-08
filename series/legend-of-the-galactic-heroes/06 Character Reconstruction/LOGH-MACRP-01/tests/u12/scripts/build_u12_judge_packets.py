"""Write the four U12 judge packets (LOGH-MACRP-01, U12) from the U9 judge packets.

Usage: python -I build_u12_judge_packets.py
The U9 conventions are kept word for word (U12 plan, Section 4: judges as in U9). Only the names of the set, the half,
the judges and the input and output files change, with the probe list and counts of each half.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U9P = os.path.join(SP, 'u9', 'packets', 'judges')
U12 = os.path.join(SP, 'u12')
os.makedirs(os.path.join(U12, 'packets', 'judges'), exist_ok=True)
man = json.load(open(os.path.join(U12, 'macrp_work', 'batch_manifest.json'), encoding='utf-8'))
PAIR = (('U12-J1', 'U9-J1', 'U12-1'), ('U12-J2', 'U9-J2', 'U12-1'), ('U12-J3', 'U9-J3', 'U12-2'), ('U12-J4', 'U9-J4', 'U12-2'))
for j, uj, h in PAIR:
    t = open(os.path.join(U9P, f'{uj}.md'), encoding='utf-8').read().replace('\r\n', '\n')
    h9 = 'U9-' + h[-1]
    other = {'U12-J1': 'U12-J2', 'U12-J2': 'U12-J1', 'U12-J3': 'U12-J4', 'U12-J4': 'U12-J3'}[j]
    head, rest = t.split('**U9 conventions**', 1)
    conv, _ = rest.split('**Working method.**', 1)
    pairs = [
        (f'# Judge batch {uj} (run LOGH-MACRP-01, fresh sealed set U9, half {h9})',
         f'# Judge batch {j} (run LOGH-MACRP-01, fresh sealed set U12, half {h})'),
        ('adds the U9 conventions below', 'adds the U12 conventions below'),
        (f'Half {h9} has two judges, {min(uj, "U9-J" + str(int(uj[-1]) + (1 if uj[-1] in "13" else -1)))} and '
         f'{max(uj, "U9-J" + str(int(uj[-1]) + (1 if uj[-1] in "13" else -1)))}',
         f'Half {h} has two judges, {min(j, other)} and {max(j, other)}'),
        (f'<scratchpad>/u9/macrp_admin/{h9}_', f'<scratchpad>/u12/macrp_admin/{h}_'),
        (f'<scratchpad>/u9/macrp_judging/BLINDED_RESPONSES_{uj}.jsonl', f'<scratchpad>/u12/macrp_judging/BLINDED_RESPONSES_{j}.jsonl'),
    ]
    for a, b in pairs:
        assert a in head, (j, a)
        head = head.replace(a, b)
    assert 'U9' not in head and 'u9' not in head, (j, [ln for ln in head.splitlines() if 'U9' in ln or 'u9' in ln])
    probes = sorted({p for b in man['batches'] if b['half'] == h for p in b['probes']})
    nresp = sum(len(b['probes']) for b in man['batches'] if b['half'] == h)
    work = f'u12{j[-2:].lower()}work'
    lead = ' (the U6 conventions, with two U9 additions marked "U9").'
    assert conv.startswith(lead), conv[:120]
    conv = conv[len(lead):]
    body = ('**U12 conventions** (the U9 conventions, unchanged: the U6 conventions with two additions marked "U9", which were made for U9 and apply here as written).'
            + conv +
            f'**Working method.** There are {len(probes)} probes and {nresp} responses. Record your judgments as you go, probe by probe, in a working file in your work folder, '
            f'`<scratchpad>/u12/macrp_judging/{work}/`, so that nothing is lost if your context is compacted. Assemble the output file from it at the end.\n\n'
            f'**Probes to judge** ({len(probes)}), every response label for each:\n\n{", ".join(probes)}\n\n'
            f'**Output file:** `<scratchpad>/u12/macrp_judging/JUDGMENTS_{j}.jsonl`\n')
    os.makedirs(os.path.join(U12, 'macrp_judging', work), exist_ok=True)
    open(os.path.join(U12, 'packets', 'judges', f'{j}.md'), 'w', encoding='utf-8', newline='\n').write(head + body)
    print(j, h, len(probes), nresp)
