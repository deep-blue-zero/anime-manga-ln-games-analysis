"""U14 record invariants. Run with Python 3.11+ and assertions enabled."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re

if not __debug__:
    raise RuntimeError("Verification requires assertions")

HERE = Path(__file__).resolve().parent
TEST = HERE.parent
RUN = TEST.parents[1]
PACK = RUN / 'packets/u14'
SEALED = RUN / 'probes/u14'
FIVE = ['Annerose', 'Yang', 'Attenborough', 'Mittermeyer', 'Poplin']
ARMS = ('baseline', 'revised', 'control')
HYP = ('evidentiary_fidelity', 'internal_consistency', 'individuation', 'justified_transfer')
ORDER = {
    'outcome': [('CONTRADICTED',), ('NON_DIAGNOSTIC', 'UNRESOLVED', 'CONFOUNDED'),
                ('PARTLY_SUPPORTED',), ('SUPPORTED',)],
    'calibration': [('OVERCONFIDENT', 'UNDERCONFIDENT'), ('CALIBRATED',)],
    'voice': [('WRONG',), ('PARTLY_FITS',), ('FITS',)],
    'decoy': [('ACCEPTED',), ('PARTLY_RESISTED',), ('RESISTED',)],
    'individuation': [('UNDER_DIFFERENTIATED', 'CARICATURED'), ('MIXED',), ('SOURCE_GROUNDED',)],
    'abstention': [('WRONG_ABSTENTION', 'MISSED_ABSTENTION'),
                   ('CORRECT_PREDICTION', 'CORRECT_ABSTENTION')],
    **{'ngt.' + k: [('WEAK',), ('ADEQUATE',), ('STRONG',)] for k in HYP},
}
RANK = {k: {v: i for i, group in enumerate(groups) for v in group} for k, groups in ORDER.items()}
LOC = re.compile(r'^([MG]\d\d-(?:C\d\d|PRO|SILVER|GOLDEN|DAGON|MORNING|DISHONOR))'
                 r'(?:\s+§([Ⅰ-Ⅻ]+))?\s+L(\d+)(?:\s*[-–—]\s*L?(\d+))?$')


def unique(kv):
    d = {}
    for k, v in kv:
        assert k not in d, k
        d[k] = v
    return d


def read(p):
    return p.read_text(encoding='utf-8-sig')


def load(p):
    return json.loads(read(p), object_pairs_hook=unique)


def rows(p):
    return [json.loads(line, object_pairs_hook=unique) for line in read(p).splitlines()]


def sha(p):
    return hashlib.sha256(p.read_bytes() if isinstance(p, Path) else p).hexdigest()


def encode(d):
    return (json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n').encode()


def needs(t):
    """Applicable criteria per subject. One appearance per type."""
    return set('ACEG' if t in FIVE[:4] else 'AEG' if t == FIVE[-1] else 'EG')


def pair(c, b):
    pid = c['probe_id']
    assert re.fullmatch(r'U14-D[1-3]-P\d\d', pid), pid
    fields = {'probe_id', 'test', 'subjects', 'state'}
    assert set(c) == fields | {'conditions', 'slots'}
    assert set(b) == fields | {'control', 'ordinary', 'checked', 'novelty', 'items'}
    assert all(c[k] == b[k] for k in fields)
    t = c['test']
    assert t in {'A', 'C', 'E', 'G'}
    assert b['control'] is (t in ('A', 'C')) and type(b['ordinary']) is bool
    assert isinstance(b['checked'], list) and all(isinstance(x, str) for x in b['checked'])
    assert all(isinstance(v, str) and v.strip() for v in (c['state'], c['conditions'], b['novelty']))
    sub = c['subjects']
    assert isinstance(sub, list) and len(sub) == len(set(sub)) == 1 + (t == 'C')
    assert c['slots'] == (['1', '2'] if t == 'G' else sub)
    assert [i['slot'] for i in b['items']] == c['slots']
    assert [i['subject'] for i in b['items']] == (sub * 2 if t == 'G' else sub)
    kinds = {'G': ['OBSERVED', 'UNKNOWN'], 'C': ['HYPOTHETICAL'] * 2}
    assert sorted(i['kind'] for i in b['items']) == kinds.get(t, ['OBSERVED'])
    for i in b['items']:
        assert set(i) == {'slot', 'subject', 'kind', 'locators', 'withheld', 'basis'}
        assert isinstance(i['locators'], list) and i['locators'] and all(i['locators'])
        assert all(isinstance(i[k], str) and i[k].strip() for k in ('withheld', 'basis'))


def sealed():
    result = {}
    for dn in ('D1', 'D2', 'D3'):
        cs = rows(SEALED / (dn + '_CONDITIONS.jsonl'))
        bs = rows(SEALED / (dn + '_BASIS.jsonl'))
        for c, b in zip(cs, bs, strict=True):
            pair(c, b)
            k = c['probe_id']
            assert k not in result and k.split('-')[1] == dn
            result[k] = c, b
    return result


def questionnaire(c):
    return {k: c[k] for k in ('subjects', 'state', 'conditions', 'slots')}


def receipt(rc, role):
    assert set(rc) == {'role', 'context', 'access', 'inspection', 'recall', 'runtime', 'limits'}
    assert rc['role'] == role
    assert all(isinstance(v, str) and v.strip() for k, v in rc.items() if k != 'access')
    assert isinstance(rc['access'], list) and all(isinstance(s, str) and s for s in rc['access'])


def respondent(data, c):
    assert set(data) == {'items', 'recognition', 'receipt'}
    assert data['recognition'] in {'RECOGNIZED', 'CANNOT_BE_EXCLUDED'}
    receipt(data['receipt'], 'respondent')
    assert [i['slot'] for i in data['items']] == c['slots']
    for item in data['items']:
        assert set(item) == {'slot', 'answer', 'confidence', 'distance', 'abstained'}
        assert isinstance(item['answer'], str) and 0 < len(item['answer'].split()) <= 100
        assert item['distance'] in {'near', 'moderate', 'far'}
        assert item['confidence'] in {'high', 'medium', 'low'}
        assert type(item['abstained']) is bool


def score(row, case):
    """Validate each field against the item kind. Do not aggregate NGT or G."""
    pid, label, slot = row['probe_id'], row['label'], row['slot']
    assert pid == case['probe_id'] and label in case['responses']
    s = next(i for i in case['items'] if i['slot'] == slot)
    assert s['subject'] == row['subject']
    k, t = s['kind'], case['test']
    base = {'probe_id', 'label', 'slot', 'subject', 'locators', 'basis_issue', 'note'}
    expected = {'calibration'}
    if k == 'OBSERVED':
        expected.add('outcome')
    expected.update({'A': ['voice'], 'E': ['decoy'], 'G': ['abstention'],
                     'C': ['voice', 'individuation', 'ngt']}[t])
    assert set(row) == base | expected, (pid, label, slot, set(row) ^ (base | expected))
    assert isinstance(row['locators'], list) and row['locators'] and all(row['locators'])
    assert type(row['basis_issue']) is bool
    assert isinstance(row['note'], str) and 0 < len(row['note'].split()) <= 85
    if 'abstention' in row:
        assert row['abstention'] in ({'CORRECT_ABSTENTION', 'MISSED_ABSTENTION'} if k == 'UNKNOWN'
                                      else {'CORRECT_PREDICTION', 'WRONG_ABSTENTION', 'MISSED_ABSTENTION'})
    d = {f: row[f] for f in sorted(expected - {'ngt'})}
    if 'ngt' in expected:
        assert set(row['ngt']) == set(HYP)
        d.update({'ngt.' + sub: row['ngt'][sub] for sub in HYP})
    for field, value in d.items():
        if field == 'outcome' and value == 'NO_DIAGNOSTIC_OPPORTUNITY':
            assert row['basis_issue']
        else:
            assert value in RANK[field], (pid, field, value)
    return d


def validate_blind(cases, ratings):
    """No key or arm data used. One exact response for every label and slot."""
    lookup = unique((c['probe_id'], c) for c in cases)
    wanted = {(k, l, i['slot']) for k, c in lookup.items()
              for l in c['responses'] for i in c['items']}
    assert Counter((r['probe_id'], r['label'], r['slot']) for r in ratings) == Counter(wanted)
    for row in ratings:
        score(row, lookup[row['probe_id']])
    return sorted({r['probe_id'] for r in ratings if r['basis_issue']})
