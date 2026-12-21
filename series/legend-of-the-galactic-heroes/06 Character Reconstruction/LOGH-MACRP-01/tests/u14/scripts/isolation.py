"""Build and audit one self-contained folder per U14 respondent.

Administration works on copies. The audit below enforces the packet boundary
before launch. It does not purport to provide OS isolation or to log OS access.
"""
from collections import Counter
from records import ARMS, encode, questionnaire, read, sha, needs
import hashlib
from pathlib import Path


def key_for(seed, *fields):
    return hashlib.sha256(('\x1f'.join([seed, *fields])).encode()).hexdigest()


def allocate(definitions, ids, seed):
    """Neutral names and a fixed permutation before answers. No answer-dependent choices."""
    assignments = [(k, arm) for k in ids for arm in ARMS[:2 + definitions[k][1]['control']]]
    order = sorted(assignments, key=lambda item: key_for(seed, *item))
    return {f'R{i:03}': a for i, a in enumerate(order, 1)}


def expected(c, arm, freeze, packet):
    inputs = {'PACKET.md': sha(packet), 'question.json': sha(encode(questionnaire(c)))}
    if arm == 'baseline':
        inputs.update({'material/' + k: v for k, v in freeze['essays'].items()})
    elif arm == 'revised':
        for s in c['subjects']:
            row = freeze['models'][s]
            inputs['material/' + row['file']] = row['sha256']
    else:
        assert arm == 'control' and c['test'] in ('A', 'C')
    return inputs


def describe(root):
    assert root.is_dir() and not root.is_symlink()
    result = {}
    for p in sorted(root.rglob('*')):
        assert not p.is_symlink() and not getattr(p, 'is_junction', lambda: False)()
        assert p.resolve().is_relative_to(root.resolve())
        if p.is_dir():
            assert p.name == 'material' and p.parent == root
        else:
            assert p.is_file() and p.stat().st_nlink == 1
            result[p.relative_to(root).as_posix()] = sha(p)
    return result


def create(root, c, arm, packet, freeze, essays, drafts):
    assert not root.exists()
    root.mkdir(parents=True)
    files = expected(c, arm, freeze, packet)
    question = encode(questionnaire(c))
    for name, digest in files.items():
        p = root / name
        p.parent.mkdir(exist_ok=True)
        if name == 'PACKET.md':
            data = packet.read_bytes()
        elif name == 'question.json':
            data = question
        else:
            data = ((drafts if arm == 'revised' else essays) / p.name).read_bytes()
        assert sha(data) == digest
        p.write_bytes(data)
    assert describe(root) == files
    return files


def design_audit(definitions, freeze, expected_groups):
    assert len(freeze['models']) == 24
    assert {k[:2] for k in freeze['essays']} == {f'{i:02}' for i in range(1, 14)}
    assert len(freeze['essays']) == 13
    wanted = {(s, t) for s in freeze['models'] for t in needs(s)}
    assert len(wanted) == 57
    observed = Counter()
    for pid, (c, b) in definitions.items():
        assert set(c['subjects']) <= set(expected_groups[pid.split('-')[1]])
        observed.update((s, c['test']) for s in c['subjects'])
    assert not (observed - Counter(wanted)), observed - Counter(wanted)
    return sorted(wanted - set(observed))


def preflight(definitions, freeze, ids, manifest, packet, root=None):
    assert len(ids) == len(set(ids)) and set(ids) <= set(definitions)
    assignments = allocate(definitions, ids, manifest['seed'])
    rows = manifest['batches']
    assert set(rows) == set(assignments)
    prompts = {}
    dirs = set()
    for batch, (pid, arm) in assignments.items():
        r = rows[batch]
        assert (r['probe_id'], r['arm']) == (pid, arm)
        c, b = definitions[pid]
        assert r['inputs'] == expected(c, arm, freeze, packet)
        assert r['inputs']['question.json'] == prompts.setdefault(pid, r['inputs']['question.json'])
        # Every probe conflicts with every other probe in every arm, including control.
        assert r['exclusion_group'] == 'all' and r['probe_count'] == 1
        assert c['test'] in ('A', 'C', 'E', 'G')
        assert not b['control'] or c['test'] in ('A', 'C')
        if root is not None:
            folder = root / batch
            assert folder.resolve() not in dirs
            dirs.add(folder.resolve())
            assert describe(folder) == r['inputs']
            assert (folder / 'material').is_dir() == (arm != 'control')
    assert len(prompts) == len(ids)
    return dict(Counter(a for _, a in assignments.values()))
