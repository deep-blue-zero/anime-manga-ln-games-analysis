"""U14 cell-level comparisons after blinded validation. No NGT or abstention totals."""
from collections import Counter, defaultdict
from records import FIVE, RANK, needs, unique, validate_blind, score


def compare(packets, ratings, key, rejected):
    rows = []
    assert set(packets) == set(ratings) == set(key)
    for judge in sorted(packets):
        cases = packets[judge]
        validate_blind(cases, ratings[judge])
        marks = unique(((r['probe_id'], r['slot'], r['label']), r) for r in ratings[judge])
        for c in cases:
            pid = c['probe_id']
            if pid in rejected:
                continue
            labels = unique((arm, lab) for lab, arm in key[judge][pid].items())
            assert set(labels) == ({'baseline', 'revised', 'control'} if c['test'] in 'AC'
                                   else {'baseline', 'revised'})
            for i in c['items']:
                slot = i['slot']
                scores = {a: score(marks[pid, slot, lab], c) for a, lab in labels.items()}
                for other in ('baseline', 'control'):
                    if other not in scores:
                        continue
                    assert set(scores[other]) == set(scores['revised'])
                    for d, left in scores['revised'].items():
                        right = scores[other][d]
                        l, r = RANK[d][left], RANK[d][right]
                        rows.append(dict(probe_id=pid, test=c['test'], judge=judge, panel=judge[-1],
                                         slot=slot, target=i['subject'], kind=i['kind'], field=d,
                                         against=other, revised=left, comparator=right,
                                         verdict='W' if l > r else 'L' if l < r else 'T'))
    return rows


def agreement(rows):
    pairs = defaultdict(dict)
    for r in rows:
        k = (r['probe_id'], r['target'], r['slot'], r['field'], r['against'])
        assert r['panel'] not in pairs[k]
        pairs[k][r['panel']] = r['verdict']
    counts = Counter()
    for (pid, s, slot, field, arm), p in pairs.items():
        assert set(p) == {'A', 'B'}
        counts[arm, p['A'], p['B']] += 1
    return [{'against': a, 'panel_a': x, 'panel_b': y, 'n': n}
            for (a, x, y), n in sorted(counts.items())]


def subjects(definitions, rows, roster, compact_a_waiver=False):
    """Classification on the new evidence only. No automatic acceptance."""
    valid = {r['probe_id'] for r in rows if r['against'] == 'baseline'}
    table = {}
    for s in roster:
        tested = sorted(pid for pid in valid if s in definitions[pid][0]['subjects'])
        kinds = {definitions[pid][0]['test'] for pid in tested}
        need = needs(s)
        missing = need - kinds
        waiver = s == FIVE[-1] and 'A' in missing and compact_a_waiver
        required_missing = missing - ({'A'} if waiver else set())
        data = [r for r in rows if r['probe_id'] in tested and r['against'] == 'baseline']
        losses = [dict(probe_id=r['probe_id'], target=r['target'], slot=r['slot'],
                       field=r['field'], judge=r['judge']) for r in data if r['verdict'] == 'L']
        # Include all comparisons in the joint probe. Do not attribute only to row target.
        summary = {p: dict(Counter(r['verdict'] for r in data if r['panel'] == p)) for p in 'AB'}
        if losses:
            status = 'REGRESSION'
        elif required_missing:
            status = 'PARTIAL' if tested else 'UNTESTED'
        else:
            status = 'CHECK_REMAINING_CRITERIA'
        table[s] = dict(tested=tested, missing=sorted(missing), compact_a_waiver=waiver,
                        standing=status, losses=losses, comparisons=summary)
    return table


def by_field(rows):
    bins = defaultdict(Counter)
    for r in rows:
        bins[r['against'], r['test'], r['kind'], r['field'], r['panel']][r['verdict']] += 1
    return [dict(against=a, test=t, kind=k, field=f, panel=p, W=n['W'], T=n['T'], L=n['L'])
            for (a, t, k, f, p), n in sorted(bins.items())]



def field_agreement(rows):
    """Agreement on the direction of comparison, separate from agreement on exact grades."""
    grouped = defaultdict(dict)
    for r in rows:
        item = (r['against'], r['test'], r['kind'], r['field'], r['probe_id'],
                r['target'], r['slot'])
        assert r['panel'] not in grouped[item]
        grouped[item][r['panel']] = r
    bins = defaultdict(Counter)
    for key, panels in grouped.items():
        assert set(panels) == {'A', 'B'}
        x, y = panels['A'], panels['B']
        totals = bins[key[:4]]
        totals['n'] += 1
        totals['direction'] += x['verdict'] == y['verdict']
        totals['revised_label'] += x['revised'] == y['revised']
        totals['other_label'] += x['comparator'] == y['comparator']
        totals['either_loss'] += 'L' in (x['verdict'], y['verdict'])
        totals['both_loss'] += x['verdict'] == y['verdict'] == 'L'
    return [dict(against=k[0], test=k[1], kind=k[2], field=k[3], **v)
            for k, v in sorted(bins.items())]


def by_judge(rows):
    groups = defaultdict(Counter)
    for r in rows:
        groups[(r['judge'], r['against'], r['test'], r['kind'], r['field'])][r['verdict']] += 1
    return [dict(judge=k[0], against=k[1], test=k[2], kind=k[3], field=k[4],
                 W=v['W'], T=v['T'], L=v['L']) for k, v in sorted(groups.items())]
