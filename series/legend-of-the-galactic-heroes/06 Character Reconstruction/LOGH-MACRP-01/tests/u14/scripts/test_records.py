"""Small invariance tests using artificial identifiers and no narrative material."""
import copy
import unittest
from records import HYP, pair, score, validate_blind, respondent, RANK


def fixtures(t='G'):
    sub = ['X', 'Y'] if t == 'C' else ['X']
    c = dict(probe_id='U14-D1-P01', test=t, subjects=sub, state='X')
    b = dict(**c, control=t in 'AC', ordinary=True, checked=[], novelty='dummy')
    c.update(conditions='dummy', slots=['1', '2'] if t == 'G' else sub)
    kinds = {'A': ['OBSERVED'], 'C': ['HYPOTHETICAL'] * 2, 'G': ['OBSERVED', 'UNKNOWN'],
             'E': ['OBSERVED']}[t]
    b['items'] = [dict(subject=sub[i % len(sub)], slot=s, kind=kinds[i], locators=['dummy'],
                       withheld='dummy', basis='dummy') for i, s in enumerate(c['slots'])]
    pair(c, b)
    cases = [dict(**b, responses=dict(R1=[], R2=[]))]
    ratings = []
    for label in cases[0]['responses']:
        for i in b['items']:
            d = dict(probe_id=c['probe_id'], label=label, slot=i['slot'], subject=i['subject'],
                     locators=['dummy'], basis_issue=False, note='dummy', calibration='CALIBRATED')
            if i['kind'] == 'OBSERVED':
                d.update(outcome='SUPPORTED')
            if t in 'AC':
                d.update(voice='FITS')
            if t == 'C':
                d.update(individuation='SOURCE_GROUNDED', ngt={k: 'STRONG' for k in HYP})
            if t == 'G':
                d.update(abstention='CORRECT_PREDICTION' if i['slot'] == '1' else 'CORRECT_ABSTENTION')
            if t == 'E':
                d.update(decoy='RESISTED')
            ratings.append(d)
    return c, cases, ratings


class Records(unittest.TestCase):
    def test_dimensions(self):
        for t, n in zip('ACEG', [3, 7, 3, 3]):
            _, cases, ratings = fixtures(t)
            self.assertFalse(validate_blind(cases, ratings))
            self.assertEqual(len(score(ratings[0], cases[0])), n)

    def test_omissions(self):
        for t in 'ACEG':
            _, cases, ratings = fixtures(t)
            for i in range(len(ratings)):
                for k in ratings[i]:
                    z = copy.deepcopy(ratings)
                    del z[i][k]
                    with self.assertRaises((AssertionError, KeyError)):
                        validate_blind(cases, z)

    def test_missing_partner_or_duplicate(self):
        _, cases, ratings = fixtures()
        for z in (ratings[:-1], ratings[1:] + [ratings[1]], ratings + [ratings[0]]):
            with self.assertRaises(AssertionError):
                validate_blind(cases, z)

    def test_silent_item(self):
        _, cases, ratings = fixtures()
        for bad in (dict(outcome='SUPPORTED'), dict(abstention='WRONG_ABSTENTION'),
                    dict(ngt={k: 'STRONG' for k in HYP})):
            z = copy.deepcopy(ratings)
            z[1].update(bad)
            with self.assertRaises(AssertionError):
                validate_blind(cases, z)

    def test_cannot_silently_lose_a_transfer_rating(self):
        _, cases, ratings = fixtures('C')
        for k in HYP:
            z = copy.deepcopy(ratings)
            del z[3]['ngt'][k]
            with self.assertRaises(AssertionError):
                validate_blind(cases, z)
        ratings[3]['outcome'] = 'SUPPORTED'
        with self.assertRaises(AssertionError):
            validate_blind(cases, ratings)

    def test_target_alignment(self):
        _, cases, ratings = fixtures('C')
        ratings[0]['subject'] = 'Y'
        with self.assertRaises(AssertionError):
            validate_blind(cases, ratings)

    def test_mixed_gains_do_not_cancel(self):
        for t in 'CG':
            _, cases, r = fixtures(t)
            if t == 'C':
                r[0]['ngt'][HYP[0]] = r[2]['ngt'][HYP[1]] = 'ADEQUATE'
            else:
                r[0]['abstention'] = 'WRONG_ABSTENTION'
                r[3]['abstention'] = 'MISSED_ABSTENTION'
            validate_blind(cases, r)
            cells = []
            for x, y in zip(r[:2], r[2:]):
                a, b = score(x, cases[0]), score(y, cases[0])
                cells.extend(RANK[k][a[k]] - RANK[k][b[k]] for k in a)
            self.assertEqual(sum(cells), 0)
            self.assertEqual(min(cells), -1)

    def test_response_bounds(self):
        c, _, _ = fixtures()
        rc = dict(role='respondent', context='x', access=['x'], inspection='x',
                  recall='x', runtime='x', limits='x')
        d = dict(items=[dict(slot=k, answer='x', confidence='low', distance='far', abstained=True)
                        for k in c['slots']], recognition='CANNOT_BE_EXCLUDED', receipt=rc)
        respondent(d, c)
        d['items'][0]['answer'] = 'x ' * 101
        with self.assertRaises(AssertionError):
            respondent(d, c)
        d['items'].pop(0)
        with self.assertRaises(AssertionError):
            respondent(d, c)


if __name__ == '__main__':
    unittest.main()
