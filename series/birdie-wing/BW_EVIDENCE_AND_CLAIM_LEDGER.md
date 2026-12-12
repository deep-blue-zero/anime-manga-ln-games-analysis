---
title: "Birdie Wing — Evidence and Claim Ledger"
artifact_id: BW_EVIDENCE_AND_CLAIM_LEDGER
artifact_type: evidence_and_claim_ledger
series: birdie-wing
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Stable evidence locators, claim lineage and audiovisual obligations"
source_boundary: "No episodes admitted"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — Evidence and Claim Ledger

Stable evidence IDs join claims, readings and longitudinal state. Store the primary locator, then link the detailed observation in its local reading or checkpoint. Coverage starts at the first admitted episode. No evidence or claims are recorded at initialization.

## Evidence index

Use `BW-ENN-EV-NNN` for a retrievable observation. Record `BW-ENN`, exact witness and derivative IDs, source-clock interval, and the relevant frame, cue, audio interval or clip ID. Record the clock transform in the witness receipt. Identify what channel was actually inspected and distinguish depicted event, attributed speech, observed performance, measurement and derived material. In an episode reading, give a material Japanese wording note with its linked cue or audio basis and a brief gloss where needed.

| Evidence ID | Witness / derivative and episode | Source-clock interval and local anchor | Channel / observed event or statement | Reading or checkpoint | Limits |
| --- | --- | --- | --- | --- | --- |

## Claims and revisions

Assign `BW-CL-NNNN` to material claims requiring longitudinal tracking. Maintain a current statement with its knowledge boundary. Append dated transition entries keyed by claim ID under the [architecture](BW_SYNTHESIS_ARCHITECTURE.md). Preserve the previous formulation, competing explanations, the concrete trigger for revision and the affected dependents. Keep the full pre-exposure forecast in the immutable entering freeze. The claim revision records its adjudication and links the earlier record.

| Claim ID | Current formulation and claim class | Current horizon | Support / counterevidence | Uncertainty / dependency |
| --- | --- | --- | --- | --- |

| Claim ID / revision | Episode and new horizon | Transition | Prior formulation and scope | New evidence / rationale | Affected records |
| --- | --- | --- | --- | --- | --- |

## Audiovisual obligations

Record a targeted or full-episode escalation when material evidence requires it. Separate the channel needed, the observed limits and the impact on completion. Mark the disposition and the inspector's evidence reference after reconciliation. Keep an open obligation if a decisive required channel is unavailable.

| Episode / claim | Question and diagnostic interval | Escalation state / required channels | Witness, clocks and capability | Finding and evidence | Disposition / dependent scope |
| --- | --- | --- | --- | --- | --- |
