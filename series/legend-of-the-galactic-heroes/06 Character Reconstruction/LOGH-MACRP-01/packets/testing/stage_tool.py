"""Staged-probe tool for LOGH-MACRP-01 respondents (extended-interaction probes).

The respondent never reads the conditions file directly. This tool reveals one
stage at a time and logs each stage answer before revealing the next one.
Logged answers cannot be changed.

Usage (run with: python -I stage_tool.py ...):
  start  <batch_id> <probe_id>                   -> prints the probe header and stage 1
  answer <batch_id> <probe_id> <n> <answer_file> -> logs your answer to stage n (text read from
                                                    answer_file, UTF-8), then prints stage n+1
                                                    or the closing instructions
  finish <batch_id> <probe_id> <closing_file>    -> logs the closing JSON object
                                                    ({"register": ..., "confidence": ...,
                                                      "distance": ..., "abstained": ...,
                                                      "recognition": ...})
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.path.dirname(os.path.dirname(HERE))
COND = os.path.join(SCRATCH, 'macrp_admin', 'RESPONDENT_CONDITIONS_ADMIN.jsonl')
LOGDIR = os.path.join(SCRATCH, 'macrp_test_out', 'stage_logs')


def probe(pid):
    for line in open(COND, encoding='utf-8'):
        o = json.loads(line)
        if o['probe_id'] == pid:
            if not isinstance(o.get('conditions'), dict) or o['conditions'].get('format') != 'staged':
                sys.exit(f'{pid} is not a staged probe')
            return o
    sys.exit(f'unknown probe {pid}')


def log_path(batch, pid):
    os.makedirs(LOGDIR, exist_ok=True)
    return os.path.join(LOGDIR, f'{batch}__{pid}.jsonl')


def logged(batch, pid):
    p = log_path(batch, pid)
    if not os.path.exists(p):
        return []
    return [json.loads(x) for x in open(p, encoding='utf-8') if x.strip()]


def append(batch, pid, rec):
    rec['utc'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    with open(log_path(batch, pid), 'a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')


def show(o, n):
    stages = o['conditions']['stages']
    print(f"=== {o['probe_id']} stage {n} of {len(stages)} ===")
    print(stages[n - 1])
    print(f"\nWrite your answer to stage {n} only, then run: answer <batch_id> {o['probe_id']} {n} <answer_file>")


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    cmd, batch, pid = sys.argv[1], sys.argv[2], sys.argv[3]
    o = probe(pid)
    stages = o['conditions']['stages']
    done = logged(batch, pid)
    answered = [r['stage'] for r in done if 'stage' in r]
    if cmd == 'start':
        if answered:
            sys.exit(f'{pid} already started; stages answered: {answered}')
        print(f"Probe {pid} (test D, extended interaction). Subjects: {', '.join(o['subjects'])}. State: {o['state']}.")
        print(f"Answer slots: {o['answer_slots']}")
        print('Stages are revealed one at a time. Each stage answer is final once logged.\n')
        show(o, 1)
    elif cmd == 'answer':
        n = int(sys.argv[4])
        expected = len(answered) + 1
        if n != expected:
            sys.exit(f'expected an answer to stage {expected}, got {n}')
        text = open(sys.argv[5], encoding='utf-8').read().strip()
        if not text:
            sys.exit('empty answer')
        append(batch, pid, {'stage': n, 'answer': text})
        if n < len(stages):
            show(o, n + 1)
        else:
            print('All stages answered. Now write a JSON object with keys register, confidence (high/medium/low), '
                  'distance (near/moderate/far), abstained (true/false) and recognition (string) to a file and run: '
                  f'finish <batch_id> {pid} <closing_file>')
    elif cmd == 'finish':
        if len(answered) != len(stages):
            sys.exit(f'answer all {len(stages)} stages first; answered: {answered}')
        if any('closing' in r for r in done):
            sys.exit('already finished')
        closing = json.load(open(sys.argv[4], encoding='utf-8'))
        append(batch, pid, {'closing': closing})
        print(f'{pid} finished.')
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
