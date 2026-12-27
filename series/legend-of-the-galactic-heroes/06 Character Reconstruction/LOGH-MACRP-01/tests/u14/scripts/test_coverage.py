"""Ensure boundary and citation checks do not borrow a neighboring item's evidence."""
import unittest
from coverage import citations, item_overlap, resolve


class Coverage(unittest.TestCase):
    def setUp(self):
        self.index = {
            'M01-PRO': dict(heads=[], lines=60),
            'M02-C03': dict(heads=[[7, 'Ⅰ'], [40, 'Ⅱ'], [70, 'Ⅲ']], lines=120),
            'G05-GOLDEN': dict(heads=[], lines=100),
        }

    def test_ranges_and_prologue(self):
        self.assertEqual(citations('M01-C00 and M02-C03 §Ⅰ, §Ⅱ–Ⅲ', self.index)[1],
                         {'M01-PRO', 'M02-C03 §Ⅰ', 'M02-C03 §Ⅱ', 'M02-C03 §Ⅲ'})
        self.assertEqual(citations('M02-C03 L66 and G05-GOLDEN', self.index)[1],
                         {'M02-C03 §Ⅱ', 'G05-GOLDEN'})
        self.assertEqual(resolve('M02-C03 §Ⅰ L37-43', self.index)[1], {'M02-C03 §Ⅰ', 'M02-C03 §Ⅱ'})

    def test_reject_bad_locator(self):
        for loc in ('M02-C03 §Ⅱ L9', 'M02-C03 L40-1', 'M02-C03 L999', 'M01-PRO §Ⅱ L50'):
            with self.assertRaises(AssertionError):
                resolve(loc, self.index)

    def test_per_item(self):
        rows = [dict(subject='X', slot='1', kind='OBSERVED', locators=['M02-C03 §Ⅰ L20']),
                dict(subject='X', slot='2', kind='UNKNOWN', locators=['M02-C03 §Ⅱ L45'])]
        defs = {'p': ({}, {'items': rows, 'background': 'M02-C03 §Ⅰ'})}
        overlap = item_overlap(defs, {'X': 'M02-C03 §Ⅱ'}, self.index, {})
        self.assertEqual([r['section']['count'] for r in overlap], ['none', 'all'])
        self.assertEqual([r['chapter']['count'] for r in overlap], ['all', 'all'])

    def test_per_target(self):
        rows = [dict(subject=s, slot=s, kind='HYPOTHETICAL', locators=['M02-C03 §Ⅰ L20']) for s in 'XY']
        defs = {'p': ({}, {'items': rows})}
        overlap = item_overlap(defs, {'X': 'M02-C03 §Ⅱ', 'Y': 'M02-C03 §Ⅰ'}, self.index, {})
        self.assertEqual([r['section']['count'] for r in overlap], ['none', 'all'])


if __name__ == '__main__':
    unittest.main()
