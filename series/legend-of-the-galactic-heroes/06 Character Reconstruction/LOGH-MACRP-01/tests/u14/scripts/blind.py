"""Deterministic audit trail for stripping metadata and shuffling U14 responses."""
import re
from isolation import key_for
from records import respondent

MASK = (
    ('locator', re.compile(r'\b[MG]\d\d-(?:C\d\d|PRO|SILVER|DAGON|MORNING|GOLDEN|DISHONOR)'
                           r'(?:\s*§\s*[Ⅰ-Ⅻ]+)?(?:\s+L\d+(?:[-–]\d+)?)?')),
    ('rule', re.compile(r'\b(?:F-S\d+(?:\s+O\d+)?|[A-Z]{2,4}-\d{1,3}|S\d\d-M\d+)\b')),
    ('document', re.compile(r'\b(?:docs?|documents?|essays?)\s*\d{1,2}\b', re.I)),
    ('reference', re.compile(r'\b(?:(?:the |this )?(?:supplied |reference |provided |baseline |revised )'
                             r'(?:materials?|essays?|models?|packets?|drafts?|monographs?|documents?)|'
                             r'(?:the |this )(?:essays?|packets?|monographs?)|'
                             r'(?:the |this )(?:model|draft)(?= (?:says|indicates|states|lists|suggests)))\b', re.I)),
)
RESIDUAL = re.compile(r'\b(?:baselines?|revised|models?|essays?|monographs?|documents?|docs?|'
                      r'controls?|source text|given inputs?|packets?|no material|condition[s]? alone|'
                      r'no reference|supplied|drafts?|arm|T[0-9]{1,2}|MACRP)\b|\b[MG]\d\d\b|§', re.I)


def normalize(data, c):
    respondent(data, c)
    answers, log, residual = [], [], []
    for i in data['items']:
        text = i['answer']
        new = ' '.join(text.split())
        if new != text:
            log.append([i['slot'], 'whitespace'])
        for kind, rule in MASK:
            hits = list(rule.finditer(new))
            if hits:
                log.append([i['slot'], kind, [m.group() for m in hits]])
                new = rule.sub('[reference]', new)
        for m in RESIDUAL.finditer(new):
            residual.append([i['slot'], m.group()])
        answers.append({**i, 'answer': new})
    return answers, log, residual


def capsules(definitions, by_probe, assignments, seeds):
    """Independent permutations per probe and judge. Coinciding permutations are allowed."""
    packets, keys = {}, {}
    assert set(seeds) == set(assignments) and len(set(seeds.values())) == len(seeds)
    seen = {pid: set() for pid in by_probe}
    for judge, ids in assignments.items():
        assert judge[-1] in 'AB' and len(ids) == len(set(ids))
        cases, order = [], {}
        for pid in ids:
            c, b = definitions[pid]
            arms = sorted(by_probe[pid], key=lambda v: key_for(seeds[judge], pid, v))
            assert len(arms) == 2 + b['control']
            labels = {f'R{i}': arm for i, arm in enumerate(arms, 1)}
            answers = {k: by_probe[pid][arm] for k, arm in labels.items()}
            cases.append({**c, 'items': b['items'], 'responses': answers})
            order[pid] = labels
            assert judge[-1] not in seen[pid]
            seen[pid].add(judge[-1])
        keys[judge] = order
        packets[judge] = cases
    assert all(who == set('AB') for who in seen.values())
    return packets, keys
