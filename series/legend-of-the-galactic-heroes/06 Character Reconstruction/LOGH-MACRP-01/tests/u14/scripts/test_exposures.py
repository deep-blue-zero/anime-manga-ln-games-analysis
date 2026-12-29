"""A directly supplied item must not change its neighbor, other arm or prior recognition."""
from tempfile import TemporaryDirectory
from pathlib import Path
import unittest
from exposures import exposures, screen
from records import encode
from test_records import fixtures


class Exposure(unittest.TestCase):
    def setUp(self):
        c, (case,), _ = fixtures('G')
        self.pid = c['probe_id']
        self.defs = {self.pid: (c, case)}
        self.inputs = [dict(probe_id=self.pid, slot=str(k), baseline='NO_DIRECT',
                            revised='DIRECT' if k == 1 else 'NO_DIRECT', note='Example.')
                       for k in (1, 2)]

    def test_per_slot_and_arm(self):
        with TemporaryDirectory() as d:
            folder = Path(d) / 'responses'
            folder.mkdir()
            batches = {}
            for n, arm in enumerate(('baseline', 'revised')):
                tag = f'R{n}'
                batches[tag] = dict(probe_id=self.pid, arm=arm)
                (folder / (tag + '.json')).write_bytes(encode(dict(recognition='RECOGNIZED')))
            records = exposures(self.defs, dict(batches=batches), Path(d), self.inputs, set())
            self.assertEqual([x['outcome_exposure'] for x in records],
                             ['MASKED', 'MASKED', 'SOURCE_KNOWN_RETROSPECTIVE', 'MASKED'])
            self.assertTrue(all(v['latent_knowledge'] == 'RECOGNIZED' for v in records))

    def test_missing_or_duplicate(self):
        for values in (self.inputs[:1], self.inputs + self.inputs[:1]):
            with self.assertRaises(AssertionError):
                screen(self.defs, [self.pid], values)

    def test_unsupported_hypothetical_label(self):
        self.inputs[1]['baseline'] = 'HYPOTHETICAL'
        with self.assertRaises(AssertionError):
            screen(self.defs, [self.pid], self.inputs)


if __name__ == '__main__':
    unittest.main()
