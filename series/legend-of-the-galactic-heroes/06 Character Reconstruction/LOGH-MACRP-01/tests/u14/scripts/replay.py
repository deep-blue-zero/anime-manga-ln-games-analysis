"""Rebuild U14 comparisons and validate custody from the published records.

Use python -B replay.py in a full clone. Reads published records and Git objects
only. The source inspections and packet access boundaries remain human or
participant attestations. A replay does not independently verify literary claims.
"""
from pathlib import Path
import json
import subprocess
from collections import Counter, defaultdict
from records import (RUN, PACK, TEST, SEALED, load, rows, read, sha, unique, encode,
                     sealed, respondent, receipt, validate_blind)
from isolation import preflight, design_audit
from blind import capsules, normalize
from coverage import item_overlap
from compare import agreement, by_field, by_judge, field_agreement, compare, subjects
from decisions import apply, incoming, movement
from exposures import exposures


def verify_files(run, test, pack, seals):
    freeze = load(test / 'FREEZE.json')
    info = load(test / 'RELEASE.json')
    project = run.parents[1]
    repo = project.parents[1]

    def origin(path, at):
        return subprocess.check_output(['git', 'show', at + ':' + path.relative_to(repo).as_posix()],
                                       cwd=repo)

    seal_commit = freeze['seal_head']
    declaration = origin(run / 'LOGH_MACRP_01_RUN_RECORD.md', seal_commit).decode()
    assert len(info['hashes']) == 9
    for name, h in info['hashes'].items():
        f = seals / name
        assert sha(f) == h
        cell = chr(96) + name + chr(96) + ' | ' + str(f.stat().st_size) + ' | ' + chr(96) + h + chr(96)
        assert cell in declaration, name
    assert sha(origin(run / 'tests/u14/FREEZE.json', info['head'])) == sha(test / 'FREEZE.json')
    for a, b in [(seal_commit, freeze['frozen_drafts']), (freeze['frozen_drafts'], info['head'])]:
        subprocess.run(['git', 'merge-base', '--is-ancestor', a, b], cwd=repo, check=True)
        assert a != b
    for line in read(run / 'packets/u13/U13_U14_PRELAUNCH.sha256').splitlines():
        h, f = line.split('  ')
        assert sha(origin(run / f, seal_commit)) == sha(run / f) == h
    roster = unique((r['subject'], r) for r in rows(run / 'packets/u13/U13_ROSTER.jsonl'))
    assert set(roster) == set(freeze['models'])
    assert len(roster) == 24
    assert len(freeze['essays']) == 13
    assert sum(x['scope'] == 'E and G only' for x in roster.values()) == 19
    drafts = {}
    for s, r in freeze['models'].items():
        f = run / 'drafts/models' / r['file']
        assert r['file'] == roster[s]['draft']
        before = origin(f, seal_commit)
        assert sha(before) == r['incoming'] == roster[s]['sha256']
        b = origin(f, freeze['frozen_drafts'])
        assert sha(b) == r['sha256'] == sha(origin(f, info['head']))
        if roster[s]['scope'] == 'E and G only':
            assert before == b
        drafts[s] = b.decode('utf-8-sig')
    for f, h in freeze['essays'].items():
        assert sha(origin(project / '04 Specialist Synthesis' / f, freeze['baseline'])) == h
    assert set(info['hashes']) == {dn + '_' + suffix for dn in ('D1', 'D2', 'D3')
                                   for suffix in ('CONDITIONS.jsonl', 'BASIS.jsonl', 'RECEIPT.md')}
    return freeze, drafts, incoming(declaration)


def blind_checks(test, pack, administered):
    """This part requires no blinding key and must complete before decoding."""
    assignment = load(test / 'judging/assignment.json')
    received = unique((x['tag'], x) for x in rows(test / 'receipts/judges.jsonl'))
    inputs = unique((x['tag'], x) for x in rows(test / 'receipts/judge_inputs.jsonl'))
    assert set(assignment) == set(received) == set(inputs)
    flags, packets, ratings = set(), {}, {}
    for panel in 'AB':
        assert Counter(p for k, seq in assignment.items() if k.endswith(panel) for p in seq) == Counter(administered)
    for judge, ids in assignment.items():
        rd = test / 'judging'
        q = rd / (judge + '_cases.jsonl')
        marks = rd / (judge + '_ratings.jsonl')
        rc = rd / (judge + '_receipt.json')
        entry = received[judge]
        assert sha(q) == inputs[judge]['cases_sha256']
        assert sha(pack / 'U14_JUDGE.md') == inputs[judge]['packet_sha256']
        assert sha(rc) == entry['receipt_sha256'] and sha(marks) == entry['ratings_sha256']
        assert received[judge]['context'] == 'u14_' + judge.lower()
        receipt(load(rc), 'judge')
        cases = rows(q)
        assert ids == [c['probe_id'] for c in cases]
        z = rows(marks)
        assert len(z) == entry['rows'] == inputs[judge]['rows']
        issues = validate_blind(cases, z)
        assert issues == entry['flags']
        packets[judge], ratings[judge] = cases, z
        flags.update(issues)
    review = load(test / 'BLIND_CHECK.json')
    assert review['flags'] == sorted(flags)
    assert review['digests'] == sha(test / 'receipts/judges.jsonl')
    assert set(review['dispositions']) >= flags
    assert set(review['excluded']) <= set(administered)
    return packets, ratings, review


def normalized(test, definitions, manifest):
    registry = unique((r['id'], r) for r in rows(test / 'receipts/respondents.jsonl'))
    assert set(registry) == set(manifest['batches'])
    results, logs, residual = defaultdict(dict), {}, {}
    contexts = set()
    for batch, r in manifest['batches'].items():
        f = test / 'responses' / (batch + '.json')
        rc = registry[batch]
        assert sha(f) == rc['sha256'] and f.stat().st_size == rc['bytes']
        assert rc['context'] == 'u14_' + batch.lower()
        assert rc['context'] not in contexts
        contexts.add(rc['context'])
        pid = r['probe_id']
        data = load(f)
        respondent(data, definitions[pid][0])
        opened = set(data['receipt']['access'])
        assert {'question.json', 'PACKET.md'} <= opened <= set(r['inputs'])
        ans, log, extra = normalize(data, definitions[pid][0])
        results[pid][r['arm']] = ans
        if log:
            logs[batch] = log
        if extra:
            residual[batch] = extra
    assert load(test / 'normalization.json') == dict(events=logs, residual=residual)
    return results, contexts


def analyze(run=RUN, test=TEST, pack=PACK, seals=SEALED):
    freeze, drafts, old = verify_files(run, test, pack, seals)
    defs = sealed()
    screen = load(test / 'PRECHECK.json')
    ids = sorted(set(defs) - set(screen['excluded']))
    assert set(screen['excluded']) <= set(defs)
    gaps = design_audit(defs, freeze, screen['groups'])
    assert gaps == [tuple(x) for x in screen['design_omissions']]
    waiver = screen['compact_a_waiver']
    assert isinstance(waiver, bool) and (not waiver or ('Poplin', 'A') in gaps)
    overlap = item_overlap(defs, drafts, load(test / 'source_bounds.json'), screen['locator_corrections'])
    manifest = load(test / 'ADMINISTRATION.json')
    preflight(defs, freeze, ids, manifest, pack / 'U14_RESPONDENT.md')
    packets, marks, review = blind_checks(test, pack, ids)
    raw, contexts = normalized(test, defs, manifest)
    judges = [r['context'] for r in rows(test / 'receipts/judges.jsonl')]
    assert not contexts.intersection(judges) and len(judges) == len(set(judges))
    blind = load(test / 'KEYS.json')
    rebuilt, keys = capsules(defs, raw, load(test / 'judging/assignment.json'), blind['seeds'])
    assert keys == blind['keys'] and rebuilt == packets
    cells = compare(packets, marks, keys, set(review['excluded']))
    split = unique(((o['probe_id'], o['slot']), o['section']['count']) for o in overlap)
    for c in cells:
        c['section_match'] = split[c['probe_id'], c['slot']]
    counts = {
        'fields': by_field(cells),
        'agreement': agreement(cells),
        'judge_fields': by_judge(cells),
        'field_agreement': field_agreement(cells),
        'overlap': {k: by_field([r for r in cells if r['section_match'] == k])
                    for k in ('all', 'some', 'none')},
        'by_subject': subjects(defs, cells, freeze['models'], waiver),
    }
    final = apply(old, counts['by_subject'], freeze, load(test / 'CRITERIA.json'),
                  rows(run / 'packets/u13/U13_ITEMS.jsonl'))
    counts['movement'] = movement(final)
    counts['all_subjects'] = final
    exp = exposures(defs, manifest, test, rows(test / 'INPUT_OVERLAP.jsonl'), review['excluded'])
    return overlap, cells, counts, exp


if __name__ == '__main__':
    overlap, cells, counts, exp = analyze()
    assert rows(TEST / 'results/exposure.jsonl') == exp
    assert rows(TEST / 'results/overlap.jsonl') == overlap
    assert rows(TEST / 'results/comparisons.jsonl') == cells
    assert load(TEST / 'results/counts.json') == counts
    print('U14 replay matched', len(overlap), 'slot records,', len(cells), 'comparisons and',
          len(counts['by_subject']), 'subject records.')
