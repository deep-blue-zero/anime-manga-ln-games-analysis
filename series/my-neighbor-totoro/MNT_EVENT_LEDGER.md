---
title: "My Neighbor Totoro — F01 event ledger and coverage index"
series: my-neighbor-totoro
artifact_id: MNT_EVENT_LEDGER
artifact_type: evidence_ledger
scope: "F01 event ledger and coverage index"
generation: MNT-G1
version: "1.0"
status: canonical
source_boundary: "F01 Japanese feature (1988) proposed only. No witness admitted or inspected at initialization."
canonical_home: series/my-neighbor-totoro/MNT_EVENT_LEDGER.md
created: 2026-12-14
last_updated: 2026-12-14
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# F01 event ledger and coverage index

## Coverage frontier · E0

| Stream | Required extent | Current inspection | Gap and remedy |
|---|---|---|---|
| A principal | Entire F01 picture and Japanese sound together | UNAVAILABLE, zero intervals | Identify witness and verify continuous perception |
| B independent specialist | Entire F01, including acoustic and visual contrast pass | UNAVAILABLE, zero intervals | Separate context and verified media route |
| Japanese text | Wording, voice attribution and material visible signs | UNAVAILABLE, zero cues | Obtain or verify aligned Japanese layer |
| C critical review | Diagnostic evidence and counterexamples | PENDING, zero tests | Select after independent logs exist |

The end time is unknown. Coverage cannot be computed from a catalog runtime. No sequence, shot or event IDs are issued. Readers keep isolated copies of the structure until freeze. The integrator appends concordances and accepted evidence here.

## Coverage rows

Append one row per continuous inspected span per participant and pass. Carry the original segment IDs forward even if an alternate segmentation wins. Give a reason for each seam. Split where a stream drops. Keep non-narrative spans in the accounting.

| Span ID | Participant and pass | Witness and clock | Half-open interval | Sequence / scene IDs and boundary reason | Channels, route and effective sampling | Gaps, overlap and recheck | Freeze reference |
|---|---|---|---|---|---|---|---|

At reconciliation sort intervals per witness, reader and channel. Start at the first presentation. Each next start must be at or before the furthest covered end. Extend to the greater end, report uncovered spans and count overlaps once. Check both last picture and last sound against their own ends. List unmatched openings, credits, lead-ins and join failures explicitly. A complete union of A and B cannot certify either reader.

## Event rows

Use immutable IDs of the form `F01-A-E0001` (reader and local ordinal). A stable locator includes witness key and stream, source presentation interval [in, out), start-inclusive and end-exclusive, and nearest cue, frame PTS or verified audio anchor. Display hh:mm:ss.mmm with actual precision separately. Preserve raw ticks and time base. Use frame numbers only with an established mapping.

| Event ID | Span, locator and precision | Channel and route | Observation or measurement | Attribution and confidence | Replayed, corroboration and status | Related IDs |
|---|---|---|---|---|---|---|

Append linked details keyed by event. A crossing sound has its own interval and can link to several shots. Do not force it into a shot row.

| Event ID | Image field and viewpoint | Blocking, movement and environmental layer | Cut or transition and duration basis | Previous / next contrast |
|---|---|---|---|---|

| Event ID | Sound layer and possible source | Onset, persistence, change, exit | Vocal or musical features | Lead, bridge, masking or alignment with image | Recurrence candidate |
|---|---|---|---|---|---|

| Event ID | Japanese cue and heard interval | Speaker → addressee and basis | Minimal anchor, gloss and register | Divergence, alternative and resolution |
|---|---|---|---|---|

For shot duration subtract verified boundary times, retaining uncertainty for dissolves or partial visibility. Distinguish a cut from a change of pose within a held composition. For sound against picture compute signed sound onset minus picture event only with adequate timing evidence. A negative difference suggests a lead only if the uncertainty interval excludes zero. Keep perceptual estimates separate from measurements. Route meaning to claims and recurrence to patterns.
