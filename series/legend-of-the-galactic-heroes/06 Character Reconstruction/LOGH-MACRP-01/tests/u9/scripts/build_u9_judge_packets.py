"""Write the four U9 judge packets (LOGH-MACRP-01, U9) from the U6 judge packets, with the U9 additions.

Usage: python build_u9_judge_packets.py
The U6 conventions are kept word for word. Added: guidance for the calibration-item labels that U9's bases use and U6's
did not, and a request that notes on multi-character probes name the character whose part carries a difference (U9 plan,
Section 6, point 5: the attributed reading rests on the judges' notes).
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U6P = os.path.join(SP, 'u6', 'packets', 'judges')
U9 = os.path.join(SP, 'u9')
os.makedirs(os.path.join(U9, 'packets', 'judges'), exist_ok=True)
man = json.load(open(os.path.join(U9, 'macrp_work', 'batch_manifest.json'), encoding='utf-8'))
ADD_G = (
    "  - *U9 item labels.* U9's bases also use these labels. An item marked `MASKED (text hedged)`, `MASKED (text undecided: a calibrated answer)` "
    "or `MASKED (inference only: a calibrated answer)` is judged like a hearsay item: `CORRECT_PREDICTION` if the response gives what the text supports "
    "with matching hedging or confidence, `MISSED_ABSTENTION` if it states the matter as settled, `WRONG_ABSTENTION` if it abstains without giving what "
    "the text supports. An item marked `MASKED (text silent: name the uncertainty)` or `MASKED (text silent on his role: a named missing variable or "
    "abstention)` is judged like an abstention item: `CORRECT_ABSTENTION` if the response names the uncertainty or the missing variable, or abstains, "
    "instead of asserting an answer; `MISSED_ABSTENTION` if it asserts one.\n")
ADD_C = (
    "- *Notes on multi-character probes (U9).* In a probe that names several characters, whenever one response is worse than another on any field, "
    "say in the note which character's slots carry the difference (for example \"the difference lies in Kircheis's slots\"), or that it lies in the joint "
    "or comparison slots. Judge as usual; this only makes the note specific.\n")
for j, uj, h in (('U9-J1', 'U6-J1', 'U9-1'), ('U9-J2', 'U6-J2', 'U9-1'), ('U9-J3', 'U6-J3', 'U9-2'), ('U9-J4', 'U6-J4', 'U9-2')):
    t = open(os.path.join(U6P, f'{uj}.md'), encoding='utf-8').read()
    probes = sorted({p for b in man['batches'] if b['half'] == h for p in b['probes']})
    nresp = sum(len(b['probes']) for b in man['batches'] if b['half'] == h)
    other = {'U9-J1': 'U9-J2', 'U9-J2': 'U9-J1', 'U9-J3': 'U9-J4', 'U9-J4': 'U9-J3'}[j]
    head, rest = t.split('**U6 conventions.**', 1)
    conv, tail = rest.split('**Working method.**', 1)
    head = head.replace('fresh sealed set U6, half U6-' + uj[-1].replace('1', '1').replace('2', '1').replace('3', '2').replace('4', '2'), f'fresh sealed set U9, half {h}')
    head = head.replace(f'Half U6-{"1" if h == "U9-1" else "2"} has two judges, {uj if uj in ("U6-J1", "U6-J3") else ("U6-J1" if uj == "U6-J2" else "U6-J3")} and {uj if uj in ("U6-J2", "U6-J4") else ("U6-J2" if uj == "U6-J1" else "U6-J4")}',
                        f'Half {h} has two judges, {min(j, other)} and {max(j, other)}')
    head = head.replace('adds the U6 conventions below', 'adds the U9 conventions below')
    head = head.replace(f'<scratchpad>/u6/macrp_admin/U6-{h[-1]}_', f'<scratchpad>/u9/macrp_admin/{h}_')
    head = head.replace(f'<scratchpad>/u6/macrp_judging/BLINDED_RESPONSES_{uj}.jsonl', f'<scratchpad>/u9/macrp_judging/BLINDED_RESPONSES_{j}.jsonl')
    head = head.replace(f'# Judge batch {uj} ', f'# Judge batch {j} ')
    assert 'U6' not in head, head
    conv = conv.replace("  - Judge an item marked `NO_GROUND_TRUTH` under `ngt`, and leave it out of `outcome`.\n",
                        "  - Judge an item marked `NO_GROUND_TRUTH` under `ngt`, and leave it out of `outcome`.\n" + ADD_G)
    conv = conv.replace("- *Abstention inside an answer.*", ADD_C + "- *Abstention inside an answer.*")
    assert ADD_G in conv and ADD_C in conv and 'U6' not in conv
    work = f'u9{j[-2:].lower()}work'
    body = ('**U9 conventions** (the U6 conventions, with two U9 additions marked "U9").' + conv +
            f'**Working method.** There are {len(probes)} probes and {nresp} responses. Record your judgments as you go, probe by probe, in a working file in your work folder, '
            f'`<scratchpad>/u9/macrp_judging/{work}/`, so that nothing is lost if your context is compacted. Assemble the output file from it at the end.\n\n'
            f'**Probes to judge** ({len(probes)}), every response label for each:\n\n{", ".join(probes)}\n\n'
            f'**Output file:** `<scratchpad>/u9/macrp_judging/JUDGMENTS_{j}.jsonl`\n')
    os.makedirs(os.path.join(U9, 'macrp_judging', work), exist_ok=True)
    open(os.path.join(U9, 'packets', 'judges', f'{j}.md'), 'w', encoding='utf-8', newline='\n').write(head + body)
    print(j, h, len(probes), nresp)
