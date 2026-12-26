"""Link each response slot to its prior source screening and its raw recognition declaration."""
from records import load, unique


def screen(defs, ids, evidence):
    """Input overlap is manually assessed on the actual texts, independently for each arm."""
    sample = unique(((r['probe_id'], r['slot']), r) for r in evidence)
    assert set(sample) == {(pid, i['slot']) for pid in ids for i in defs[pid][1]['items']}
    for k, r in sample.items():
        assert set(r) == {'probe_id', 'slot', 'baseline', 'revised', 'note'}
        assert all(r[arm] in ('DIRECT', 'PARTIAL', 'NO_DIRECT', 'HYPOTHETICAL')
                   for arm in ('baseline', 'revised'))
        is_c = defs[k[0]][0]['test'] == 'C'
        assert all((r[arm] == 'HYPOTHETICAL') == is_c for arm in ('baseline', 'revised'))
        assert r['note'].strip()
    return sample


def exposures(defs, manifest, test, evidence, removed):
    batches = manifest['batches']
    ids = {v['probe_id'] for v in batches.values()}
    screen_rows = screen(defs, ids, evidence)
    entries = []
    for tag in sorted(batches):
        batch = batches[tag]
        pid = batch['probe_id']
        arm = batch['arm']
        source = load(test / 'responses' / (tag + '.json'))
        for item in defs[pid][1]['items']:
            check = screen_rows[pid, item['slot']]
            seen = check[arm] if arm != 'control' else 'NO_INPUT'
            if item['kind'] == 'HYPOTHETICAL':
                outcome = 'NO_GROUND_TRUTH'
            elif seen in {'DIRECT', 'PARTIAL'}:
                outcome = 'SOURCE_KNOWN_RETROSPECTIVE'
            else:
                outcome = 'MASKED'
            entries.append(dict(probe_id=pid, slot=item['slot'], target=item['subject'],
                                batch=tag, arm=arm, item_kind=item['kind'],
                                included=pid not in removed, outcome_exposure=outcome,
                                input_overlap=seen, latent_knowledge=source['recognition'],
                                probe_exposure='SEALED_FROM_REVISERS'))
    return entries
