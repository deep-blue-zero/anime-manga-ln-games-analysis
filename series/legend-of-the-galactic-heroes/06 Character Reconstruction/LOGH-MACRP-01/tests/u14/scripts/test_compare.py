"""Regression tests for joint liability and independent comparisons."""
import copy
import unittest
from records import HYP
from test_records import fixtures
from compare import compare, agreement, subjects, by_judge, field_agreement


class Comparisons(unittest.TestCase):
    def arrangements(self, t):
        c, cases, ratings = fixtures(t)
        p = c['probe_id']
        arms = {'R1': 'baseline', 'R2': 'revised'}
        if t in 'AC':
            extra = copy.deepcopy(ratings[:len(c['slots'])])
            for r in extra:
                r['label'] = 'R3'
            ratings.extend(extra)
            cases[0]['responses']['R3'] = []
            arms['R3'] = 'control'
        return {p: (c, {})}, {k: cases for k in ['J1A', 'J1B']}, {
            k: copy.deepcopy(ratings) for k in ['J1A', 'J1B']}, {
            k: {p: arms} for k in ['J1A', 'J1B']}

    def test_joint_and_either(self):
        definitions, packets, ratings, key = self.arrangements('C')
        ratings['J1B'][3]['ngt']['internal_consistency'] = 'ADEQUATE'
        data = compare(packets, ratings, key, set())
        self.assertEqual(len(data), 2 * 2 * 2 * 7)
        result = subjects(definitions, data, ['X', 'Y', 'Z'])
        for s in 'XY':
            self.assertEqual([l['target'] for l in result[s]['losses']], ['Y'])
            self.assertEqual(result[s]['standing'], 'REGRESSION')
        self.assertEqual(result['Z']['standing'], 'UNTESTED')
        self.assertEqual(sum(r['n'] for r in agreement(data) if r['panel_a'] != r['panel_b']), 2)

    def test_comparison_direction_vs_exact_labels(self):
        defs, packs, ratings, keys = self.arrangements('E')
        for i in [0, 1]:
            ratings['J1B'][i]['outcome'] = 'PARTLY_SUPPORTED'
        ratings['J1B'][1]['decoy'] = 'ACCEPTED'
        data = compare(packs, ratings, keys, set())
        bins = {row['field']: row for row in field_agreement(data)}
        self.assertEqual(bins['outcome']['direction'], 1)
        self.assertEqual(bins['outcome']['revised_label'], 0)
        self.assertEqual(bins['outcome']['other_label'], 0)
        self.assertEqual(bins['decoy']['direction'], 0)
        self.assertEqual(bins['decoy']['both_loss'], 0)
        self.assertEqual(bins['decoy']['either_loss'], 1)
        self.assertEqual(len(by_judge(data)), 6)

    def test_abstention_and_positive(self):
        definitions, packets, ratings, key = self.arrangements('G')
        ratings['J1A'][0]['abstention'] = 'WRONG_ABSTENTION'
        ratings['J1A'][3]['abstention'] = 'MISSED_ABSTENTION'
        data = compare(packets, ratings, key, set())
        self.assertEqual(len(data), 10)
        result = subjects(definitions, data, ['X'])
        self.assertEqual(result['X']['comparisons']['A'], {'W': 1, 'T': 3, 'L': 1})
        self.assertEqual(result['X']['losses'][0]['slot'], '2')

    def test_no_credit_for_gap(self):
        definitions, packets, ratings, key = self.arrangements('E')
        data = compare(packets, ratings, key, set())
        self.assertEqual(subjects(definitions, data, ['X'])['X']['standing'], 'PARTIAL')
        data = compare(packets, ratings, key, set(definitions))
        self.assertEqual(subjects(definitions, data, ['X'])['X']['standing'], 'UNTESTED')

    def test_control_is_diagnostic(self):
        definitions, packets, ratings, key = self.arrangements('A')
        for r in ratings.values():
            r[0]['voice'] = r[1]['voice'] = 'WRONG'
        data = compare(packets, ratings, key, set())
        self.assertEqual(sum(r['verdict'] == 'L' for r in data), 2)
        self.assertEqual(subjects(definitions, data, ['X'])['X']['losses'], [])


if __name__ == '__main__':
    unittest.main()
