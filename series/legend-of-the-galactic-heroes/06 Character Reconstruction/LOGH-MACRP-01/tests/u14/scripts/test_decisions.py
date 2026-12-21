"""Artificial checks for independence of source, coverage and regression failures."""
import unittest
from decisions import apply, movement
from records import FIVE


class Decisions(unittest.TestCase):
    def setUp(self):
        active = FIVE + ['Cazellnu'] + ['S' + str(i) for i in range(18)]
        closed = ['Reinhard', 'Kircheis', 'Hilda', 'Oberstein', 'Littenheim']
        others = ['Outside' + str(i) for i in range(23)]
        self.old = {s: dict(kind='full', prior_review='A', previous=(
            'NOT_ACCEPTED' if s in FIVE + closed else 'ACCEPTED')) for s in active + closed + others}
        self.freeze = dict(models={s: dict(version='x', kind='full', incoming='a',
                                          sha256='b' if s in FIVE else 'a') for s in active})
        self.results = {s: dict(standing='CHECK_REMAINING_CRITERIA', missing=[], losses=[],
                                compact_a_waiver=False) for s in active}
        self.checks = {s: dict(a=True, b=s != 'Cazellnu', c=True, e=True, basis='A-17') for s in active}
        self.entries = [dict(probe=i % 6, judge=i // 6, target=FIVE[i % 5], dimension=i) for i in range(10)]
        self.entries.extend([{**self.entries[0], 'target': s} for s in FIVE[2:4]])

    def final(self):
        return apply(self.old, self.results, self.freeze, self.checks, self.entries)

    def test_clean_comparisons_do_not_cancel_source_issue(self):
        r = self.final()
        self.assertEqual(r['Cazellnu']['reasons'], ['b'])
        self.assertEqual(r['Cazellnu']['decision'], 'NOT_ACCEPTED')
        self.assertEqual(r['Yang']['decision'], 'ACCEPTED')
        self.assertEqual(r['Oberstein']['decision'], 'NOT_ACCEPTED')
        self.assertEqual(sum(c['n'] for c in movement(r)), 52)
        self.assertEqual(sum(c['n'] for c in movement(r) if c['decision'] == 'ACCEPTED'), 46)

    def test_both_loss_and_gap(self):
        self.results['S1'].update(standing='PARTIAL', missing=['G'])
        self.results['S2'].update(standing='REGRESSION', missing=['G'], losses=['probe'])
        self.results['Cazellnu'].update(standing='REGRESSION', losses=['other'])
        r = self.final()
        self.assertEqual(r['S1']['reasons'], ['coverage'])
        self.assertEqual(r['S2']['reasons'], ['d', 'coverage'])
        self.assertEqual(r['Cazellnu']['reasons'], ['b', 'd'])

    def test_unchanged_supplement(self):
        self.freeze['models']['S1']['sha256'] = 'new'
        with self.assertRaises(AssertionError):
            self.final()

    def test_no_silent_deletion(self):
        self.entries.pop()
        with self.assertRaises(AssertionError):
            self.final()


if __name__ == '__main__':
    unittest.main()
