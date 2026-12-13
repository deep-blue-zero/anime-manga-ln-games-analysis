"""Read the prior table and apply the fixed U14 decision to the authorized 24 only."""
from collections import Counter
from records import FIVE


def incoming(record):
    header = '| Subject | Kind | Probes (stratum) | Outcome W/T/L |'
    assert record.count(header) == 1
    table = record.split(header, 1)[1].split('\n\n', 1)[0].splitlines()[2:]
    data = {}
    for row in table:
        values = [v.strip() for v in row.strip('|').split('|')]
        assert len(values) == 9
        subject, kind = values[:2]
        status = values[-1].split()[0]
        assert status in ('ACCEPTED', 'NOT_ACCEPTED') and subject not in data
        data[subject] = dict(kind=kind, previous=status, prior_review=values[5])
    assert Counter(r['previous'] for r in data.values()) == {'ACCEPTED': 42, 'NOT_ACCEPTED': 10}
    return data


def apply(old, results, freeze, checks, inventory):
    """Preserve all diagnostic reasons, even if a regression has already decided the result."""
    here = set(freeze['models'])
    assert len(here) == 24 and set(FIVE) <= here <= set(old)
    assert set(results) == here == set(checks)
    assert {s for s in here if old[s]['previous'] == 'NOT_ACCEPTED'} == set(FIVE)
    assert {s for s in set(old) - here if old[s]['previous'] == 'NOT_ACCEPTED'} == {
        'Reinhard', 'Kircheis', 'Hilda', 'Oberstein', 'Littenheim'}
    assert len(inventory) == 12 and {r['target'] for r in inventory} == set(FIVE)
    assert len({(x['probe'], x['judge'], x['dimension']) for x in inventory}) == 10
    assert len({x['probe'] for x in inventory}) == 6
    final = {}
    for name, prior in old.items():
        if name not in here:
            final[name] = dict(**prior, scope='carry', decision=prior['previous'])
            continue
        active = results[name]
        status = active['standing']
        assert status in {'REGRESSION', 'PARTIAL', 'UNTESTED', 'CHECK_REMAINING_CRITERIA'}
        assert (status == 'REGRESSION') == bool(active['losses'])
        row = freeze['models'][name]
        assert row['kind'] == prior['kind']
        assert (row['incoming'] != row['sha256']) == (name in FIVE)
        assert prior['prior_review'] not in ('', '—')
        rev = checks[name]
        assert set(rev) == {'a', 'b', 'c', 'e', 'basis'}
        assert all(type(rev[k]) is bool for k in 'abce')
        assert isinstance(rev['basis'], str) and rev['basis'].strip()
        if name == 'Cazellnu':
            assert rev['b'] is False and 'A-17' in rev['basis']
        earlier = [x for x in inventory if x['target'] == name]
        issue = [k for k in 'abce' if not rev[k]]
        if status == 'REGRESSION':
            issue.append('d')
        missing = [v for v in active['missing'] if not (v == 'A' and active['compact_a_waiver'])]
        if missing:
            issue.append('coverage')
        assert (status == 'CHECK_REMAINING_CRITERIA') == (not (missing or active['losses']))
        decision = 'NOT_ACCEPTED' if issue else 'ACCEPTED'
        final[name] = dict(**prior, scope='review' if name in FIVE else 'supplement',
                           version=row['version'], prior_entries=len(earlier),
                           checks=rev, sample=active, reasons=issue, decision=decision)
    return final


def movement(final):
    """Sort names within a cell to make the reporting independent of dictionary order."""
    cells = {}
    for name, result in final.items():
        key = (result['scope'], result['previous'], result['decision'])
        cells.setdefault(key, []).append(name)
    return [dict(scope=k[0], previous=k[1], decision=k[2], n=len(v), subjects=sorted(v))
            for k, v in sorted(cells.items())]
