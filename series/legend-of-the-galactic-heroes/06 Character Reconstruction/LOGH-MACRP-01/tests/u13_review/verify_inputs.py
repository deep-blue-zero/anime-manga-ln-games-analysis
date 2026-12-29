"""Reconstruct the six U13 case packets and verify incoming and tested file identities.

Read-only. Use a full clone with the LOGH project present. No novel text required.
"""
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import re
import subprocess


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def packets(run, inputs):
    repo = run.parents[3]
    landed = 'a9b0e2898970247eff3a6f18a02f211b5ab6eb5c'
    folder = run.relative_to(repo).as_posix()
    inventory = load(inputs / 'U13_REVIEW_INPUTS.json')
    items = [json.loads(line) for line in (inputs / 'U13_ITEMS.jsonl').read_text(encoding='utf-8').splitlines()]

    @lru_cache(None)
    def raw(name, at=landed):
        return subprocess.check_output(['git', 'show', at + ':' + folder + '/' + name], cwd=repo)

    def txt(name):
        return raw(name).decode('utf-8-sig').replace('\r\n', '\n')

    def rows(name):
        return [json.loads(l) for l in txt(name).splitlines() if l.strip()]

    def files(prefix):
        root = folder + '/' + prefix + '/'
        names = subprocess.check_output(['git', 'ls-tree', '--name-only', '-z', landed, '--', root],
                                        cwd=repo).decode().strip('\0').split('\0')
        return sorted(n[len(folder) + 1:] for n in names if n.endswith('.jsonl'))

    assert len(inventory) == 37
    for name, row in inventory.items():
        if not name.startswith('cases/'):
            assert digest(raw(row['source'], row['commit'])) == row['sha256'], name
    roster = [json.loads(line) for line in (inputs / 'U13_ROSTER.jsonl').read_text(encoding='utf-8').splitlines()]
    assert len(roster) == len({r['subject'] for r in roster}) == 24
    for r in roster:
        assert digest(raw('drafts/models/' + r['draft'])) == r['sha256']
    assert len(items) == 12 and len({(r['probe'], r['judge'], r['dimension']) for r in items}) == 10
    for pid in dict.fromkeys(r['probe'] for r in items):
        u9 = pid.startswith('U9')
        path = 'tests/u9/' if u9 else 'tests/'
        jd = path + 'judging/'
        keys = json.loads(txt(jd + 'BLINDING_KEY.json'))
        idx = 'U9-1_RESPONDENT_CONDITIONS.jsonl' if u9 else 'RESPONDENT_CONDITIONS_ADMIN.jsonl'
        case = dict(probe_id=pid, items=[r for r in items if r['probe'] == pid])
        case['conditions'], = [r for r in rows(path + 'release/' + idx) if r['probe_id'] == pid]
        setfile = ('probes/u9/LOGH-MACRP-01_U9-1_PROBE_SET.md' if u9
                   else 'probes/LOGH_MACRP_01_PROBE_SET.md')
        parts = re.split(r'(?m)(?=^### (?:U\d+(?:-\d)?-)?P-?\d+)', txt(setfile))
        case['definition'], = [v.split('\n## ')[0].strip() + '\n' for v in parts if v.startswith('### ' + pid + ' ')]
        case['responses'] = {}
        for arm in ['revised', 'baseline']:
            if pid == 'P-032':
                f = path + 'responses/stage_logs/' + arm.upper() + '-D__P-032.jsonl'
                case['responses'][arm] = dict(path=f, raw_stages=rows(f))
            else:
                (f, d), = [(f, d) for f in files(path + 'responses')
                           if f.split('/')[-1].startswith(arm.upper() + '-')
                           for d in rows(f) if d['probe_id'] == pid]
                case['responses'][arm] = dict(path=f, raw=d)
        case['judging'] = {}
        for f in files(jd.rstrip('/')):
            if not f.startswith(jd + 'JUDGMENTS_'):
                continue
            judge = Path(f).stem.split('_')[1]
            group = [x for x in rows(f) if x['probe_id'] == pid]
            if not group:
                continue
            lookup = (keys['judges'][judge] if u9 else keys)['probes'][pid]
            blind = {r['label']: r for r in rows(jd + 'BLINDED_RESPONSES_' + judge + '.jsonl')
                     if r['probe_id'] == pid}
            case['judging'][judge] = {lookup[r['label']]: dict(blinded=blind[r['label']], judgment=r)
                                      for r in group if lookup[r['label']] in ['baseline', 'revised']}
        for item in case['items']:
            dim, field = item['dimension'].split(':')
            for arm in ['baseline', 'revised']:
                mark = case['judging'][item['judge']][arm]['judgment']
                assert mark[dim][field] == item[arm]
        data = (json.dumps(case, ensure_ascii=False, indent=2) + '\n').encode()
        assert digest(data) == inventory['cases/' + pid + '.json']['sha256'], pid
    return len(items)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    directory = Path(__file__).resolve().parents[2]
    print('U13 target entries verified', packets(directory, directory / 'packets/u13'))
