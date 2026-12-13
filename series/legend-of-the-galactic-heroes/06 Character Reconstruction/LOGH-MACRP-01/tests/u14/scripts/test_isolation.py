"""Artificial input fixtures. No test prompts from the literary run are needed."""
from pathlib import Path
from tempfile import TemporaryDirectory
import copy
import unittest
from blind import capsules, normalize
from isolation import allocate, create, preflight
from records import sha
from test_records import fixtures


class Isolation(unittest.TestCase):
    def setUp(self):
        self.t = TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.root = Path(self.t.name)
        self.packet = self.root / 'packet'
        self.packet.write_bytes(b'instructions')
        self.f = {'models': {}, 'essays': {}}
        for s in 'XY':
            f = self.root / (s + '.md')
            f.write_text(s, encoding='utf-8')
            self.f['models'][s] = {'file': f.name, 'sha256': sha(f)}
        f = self.root / 'essay.md'
        f.write_bytes(b'essay')
        self.f['essays'][f.name] = sha(f)
        self.d = {}
        for i, t in enumerate('ACEG', 1):
            c, (case,), _ = fixtures(t)
            case.pop('responses')
            pid = c['probe_id'] = case['probe_id'] = f'U14-D1-P{i:02}'
            self.d[pid] = c, case
        self.m = {'seed': 'fixed', 'batches': {}}
        self.assignments = allocate(self.d, self.d, self.m['seed'])
        for name, (pid, arm) in self.assignments.items():
            all_files = create(self.root / name, self.d[pid][0], arm, self.packet,
                               self.f, self.root, self.root)
            self.m['batches'][name] = dict(probe_id=pid, arm=arm, inputs=all_files,
                                           probe_count=1, exclusion_group='all')

    def check(self):
        return preflight(self.d, self.f, list(self.d), self.m, self.packet, self.root)

    def test_arms(self):
        self.assertEqual(self.check(), dict(revised=4, baseline=4, control=2))

    def test_extra_files_in_any_arm(self):
        for name in self.assignments:
            extra = self.root / name / 'extra.json'
            extra.write_bytes(b'{}')
            with self.assertRaises(AssertionError):
                self.check()
            extra.unlink()

    def test_changed_prompt(self):
        name = next(iter(self.assignments))
        (self.root / name / 'question.json').write_bytes(b'{}')
        with self.assertRaises(AssertionError):
            self.check()

    def test_exclusion_group(self):
        for row in self.m['batches'].values():
            row['probe_count'] = 2
            with self.assertRaises(AssertionError):
                self.check()
            row['probe_count'] = 1

    def test_shuffle_and_separation(self):
        answers = {p: {} for p in self.d}
        for name, (p, a) in self.assignments.items():
            answers[p][a] = name
        ids = {'J1A': list(answers), 'J1B': list(answers)}
        seeds = {j: 'seed' + j for j in ids}
        packets, keys = capsules(self.d, answers, ids, seeds)
        for j, cases in packets.items():
            for c in cases:
                p = c['probe_id']
                for label, content in c['responses'].items():
                    self.assertEqual(answers[p][keys[j][p][label]], content)
        ids['J1B'].pop()
        with self.assertRaises(AssertionError):
            capsules(self.d, answers, ids, seeds)

    def test_metadata(self):
        c = self.d['U14-D1-P01'][0]
        rc = dict(role='respondent', context='x', access=['x'], inspection='x',
                  recall='x', runtime='x', limits='x')
        d = dict(items=[dict(slot='X', answer='The essay   says so.', confidence='low',
                             distance='far', abstained=False)], recognition='RECOGNIZED', receipt=rc)
        self.assertEqual(normalize(d, c)[0][0]['answer'], '[reference] says so.')
        self.assertEqual(d['items'][0]['answer'], 'The essay   says so.')
        self.assertNotIn('recognition', normalize(d, c)[0][0])


if __name__ == '__main__':
    unittest.main()
