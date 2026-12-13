"""Apply the source check locked before decoding to the unchanged U14 comparison.

The earlier replay keeps the pretest criteria intact. This additional step uses
the same decision function and changes only the verified source qualification.
It never changes an answer, rating, comparison, test requirement or rule.
"""
from collections import Counter
from records import TEST, RUN, load, rows, sha
from decisions import apply, movement


def final_checks(test=TEST):
    blind = load(test / 'BLIND_CHECK.json')
    fix = blind['source_check']
    assert fix['criteria_sha256'] == sha(test / 'CRITERIA.json')
    assert fix['note_sha256'] == sha(test / 'BLIND_SOURCE_CHECK.md')
    assert fix['subject'] == 'Benemünde' and fix['criterion'] == 'b'
    assert fix['before'] is True and fix['after'] is False
    assert fix['draft_sha256'] == load(test / 'FREEZE.json')['models'][fix['subject']]['sha256']
    checks = load(test / 'CRITERIA.json')
    row = checks[fix['subject']]
    assert row['b'] is True and checks['Cazellnu']['b'] is False
    row.update(b=False, basis=fix['basis'])
    assert {k for k, v in checks.items() if not v['b']} == {'Benemünde', 'Cazellnu'}
    return checks


def terminal(counts, test=TEST, run=RUN):
    base = counts['all_subjects']
    old = {k: {f: r[f] for f in ('kind', 'previous', 'prior_review')} for k, r in base.items()}
    freeze = load(test / 'FREEZE.json')
    inventory = rows(run / 'packets/u13/U13_ITEMS.jsonl')
    sample = counts['by_subject']
    assert base == apply(old, sample, freeze, load(test / 'CRITERIA.json'), inventory)
    final = apply(old, sample, freeze, final_checks(test), inventory)
    assert {s for s in final if final[s] != base[s]} == {'Benemünde'}
    assert final['Benemünde']['sample'] == base['Benemünde']['sample']
    assert final['Benemünde']['reasons'] == ['b'] + base['Benemünde']['reasons']
    return dict(source='BLIND_CHECK.json', movement=movement(final),
                totals=dict(Counter(r['decision'] for r in final.values())), all_subjects=final)


if __name__ == '__main__':
    from replay import analyze

    _, _, comparisons, _ = analyze()
    assert comparisons == load(TEST / 'results/counts.json')
    result = terminal(comparisons)
    assert result == load(TEST / 'results/decisions.json')
    print('Terminal decisions matched', result['totals'])
