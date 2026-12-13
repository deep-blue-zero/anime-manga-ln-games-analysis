"""Recheck the label-blind evidence ledger without reading any answers by arm or keys.

Validates ranges, overlaps, declared source availability and file identities.
The Japanese prose is outside Git. Nonblank text and attribution were checked
at the working plane and cannot be recovered from endpoint counts alone.
"""
from collections import Counter
from coverage import resolve
from records import LOC, PACK, TEST, load, rows, sealed, sha
from replay import blind_checks


def interval(locator, index):
    chapter, _ = resolve(locator, index)
    _, _, a, b = LOC.fullmatch(locator).groups()
    return chapter, int(a), int(b or a)


def check(test=TEST, pack=PACK):
    definitions = sealed()
    probes = sorted(set(definitions) - set(load(test / 'PRECHECK.json')['excluded']))
    cases, marks, review = blind_checks(test, pack, probes)
    assert not review['bad'] and not review['flags'] and not review['excluded']
    assert review['judge_inputs_sha256'] == sha(test / 'receipts/judge_inputs.jsonl')
    assert review['submissions_sha256'] == sha(test / 'receipts/submissions.jsonl')
    assert review['preflight']['sha256'] == sha(test / 'ADMINISTRATION.json')
    assert review['preflight']['counts'] == dict(Counter(
        r['arm'] for r in load(test / 'ADMINISTRATION.json')['batches'].values()))
    bounds = load(test / 'source_bounds.json')
    permitted = {'evidence/' + k + '.txt' for k in bounds}
    seen = set()
    notes, cites, panel = [], [], Counter()
    for judge, records in cases.items():
        receipt = load(test / 'judging' / (judge + '_receipt.json'))
        opened = set(receipt['access'])
        assert {'PACKET.md', 'cases.jsonl'} <= opened
        assert opened <= permitted | {'PACKET.md', 'cases.jsonl', 'receipt.json', 'ratings.jsonl'}
        windows = {}
        for c in records:
            pid = c['probe_id']
            assert c['items'] == definitions[pid][1]['items']
            for person in c['subjects']:
                assert (judge, person) not in seen
                seen.add((judge, person))
            for item in c['items']:
                refs = [interval(loc, bounds) for loc in item['locators']]
                assert all('evidence/' + ch + '.txt' in opened for ch, _, _ in refs)
                windows[pid, item['slot']] = refs
        for row in marks[judge]:
            panel[judge[-1]] += 1
            notes.append(row['note'])
            refs = [interval(loc, bounds) for loc in row['locators']]
            cites.extend(refs)
            assert all('evidence/' + ch + '.txt' in opened for ch, _, _ in refs)
            basis = windows[row['probe_id'], row['slot']]
            assert any(ch == other and max(a, start) <= min(b, end)
                       for ch, a, b in refs for other, start, end in basis)
    assert panel == {'A': 171, 'B': 171}
    stats = dict(judges=len(cases), rows=len(notes), distinct_notes=len(set(notes)),
                 citations=len(cites), distinct_ranges=len(set(cites)))
    assert all(review['validation'][k] == v for k, v in stats.items())
    print('Blind checks matched', stats)


if __name__ == '__main__':
    check()
