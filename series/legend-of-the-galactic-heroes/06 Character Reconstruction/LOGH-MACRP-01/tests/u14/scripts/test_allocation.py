"""Arithmetic for the maximum allocation with placeholders, never a literary experiment."""
from collections import Counter
import unittest
from records import FIVE, pair, validate_blind
from isolation import allocate, design_audit
from blind import capsules
from compare import compare, subjects, field_agreement
from test_records import fixtures


def allocation():
    ids = ['Dummy' + str(i) for i in range(19)]
    groups = {'D1': list(FIVE), 'D2': ids[:10], 'D3': ids[10:]}
    data = {}
    for group, people in groups.items():
        slots = [(t, [s]) for s in people for t in ('AEG' if group == 'D1' else 'EG')]
        if group == 'D1':
            slots.extend([('C', FIVE[:2]), ('C', FIVE[2:4])])
        for number, (kind, names) in enumerate(slots, 1):
            c, (b,), _ = fixtures(kind)
            del b['responses']
            pid = f'U14-{group}-P{number:02}'
            for material in c, b:
                material.update(subjects=names, probe_id=pid)
            if kind != 'G':
                c['slots'] = names[:]
            for n, slot in enumerate(b['items']):
                slot.update(subject=names[n % len(names)], slot=c['slots'][n])
            pair(c, b)
            data[pid] = c, b
    freeze = dict(models={n: {} for n in FIVE + ids}, essays={f'{i:02}.md': 0 for i in range(1, 14)})
    assert not design_audit(data, freeze, groups)
    return data, freeze


def make_test_records(excluded):
    data, freeze = allocation()
    ids = sorted(set(data) - excluded)
    prompts = allocate(data, ids, 'artificial')
    answers = {pid: {} for pid in ids}
    for batch, (pid, arm) in prompts.items():
        answers[pid][arm] = [{'slot': tag, 'answer': 'dummy'} for tag in data[pid][0]['slots']]
    assignment = {f'J{n:02}{panel}': ids[n::6] for panel in 'AB' for n in range(6)}
    packets, keys = capsules(data, answers, assignment, {j: 'seed' + j for j in assignment})
    ratings = {}
    for judge, cases in packets.items():
        values = []
        for c in cases:
            pid = c['probe_id']
            _, _, sample = fixtures(c['test'])
            for label in c['responses']:
                for i, slot in enumerate(c['items']):
                    r = sample[i].copy()
                    r.update(probe_id=pid, label=label, slot=slot['slot'], subject=slot['subject'])
                    values.append(r)
        assert not validate_blind(cases, values)
        ratings[judge] = values
    cells = compare(packets, ratings, keys, set())
    return prompts, ratings, cells, subjects(data, cells, freeze['models'])


class Allocation(unittest.TestCase):
    def test_maximum(self):
        p, j, cells, decisions = make_test_records(set())
        self.assertEqual(Counter(a for _, a in p.values()), dict(baseline=55, revised=55, control=7))
        self.assertEqual(sum(map(len, j.values())), 342)
        self.assertEqual(Counter(c['against'] for c in cells), dict(baseline=470, control=86))
        self.assertEqual(sum(z['n'] for z in field_agreement(cells)), 278)
        self.assertEqual(Counter(c['verdict'] for c in cells), {'T': 556})
        self.assertEqual(Counter(x['standing'] for x in decisions.values()),
                         {'CHECK_REMAINING_CRITERIA': 24})

    def test_joint_loss_of_coverage(self):
        p, j, cells, decisions = make_test_records({'U14-D1-P16'})
        self.assertEqual(len(p), 114)
        self.assertEqual(sum(map(len, j.values())), 330)
        self.assertEqual(len(cells), 500)
        self.assertEqual([s for s, row in decisions.items() if row['standing'] == 'PARTIAL'], FIVE[:2])


if __name__ == '__main__':
    unittest.main()
