---
title: ROAD TO THE TOP Scene and Evidence Ledger
artifact_id: UM_RTTT_SCENE_EVIDENCE_LEDGER_GM
artifact_type: scene_evidence_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: gemini
team_namespace: GM
schema_only: true
version: "1.1"
status: draft_noncurrent
scope: Scene chronology and recoverable primary-source observations
source_boundary: "Blu-ray theatrical film only; independent team readings remain noncurrent; zero canonical narrative records"
created: 2026-12-04
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Scene and evidence ledger

This is the team's noncurrent locator and observation home under the [analytical method](../../../00_Method/UM_RTTT_ANALYTICAL_METHOD.md). **Accepted scene records: 0. Accepted observation records: 0.** The schemas below are operational instructions, not findings. The film template carries no scene chronology yet; the four episodic templates are retained historical preparation.


## Team-local initialization

This is the Gemini team's initialized noncurrent working schema, derived from the shared canonical ledger of the same responsibility. **Working observations and analytical records: zero.** No source reading, observation freeze, review result or canonical acceptance is claimed. The shared [canonical schema](../../../03_Ledgers/UM_RTTT_SCENE_EVIDENCE_LEDGER.md) retains its own empty accepted state.

Only this team's integrator writes this ledger. Keep the `GM` namespace on every allocated observation, state, claim, race and refined hypothesis. Use `team_review_state` for internal adopted/qualified/rejected/open findings while `record_state` remains `DRAFT`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`; reserve canonical `ACCEPTED` for the later authorized canonical transaction. A team freeze does not change authority status or advance accepted high-water. The common schemas below retain canonical acceptance criteria for that later stage; they are not permission to promote this counterpart.

When real authorized reading begins, change `schema_only` to false, record the actual literary-evidence role and populate only source-grounded entries with capability and exposure limits. Preserve `draft_noncurrent`, empty supersession lists and `do_not_use_as_current_authority: true` through the independent package freeze and publication. Do not read or mutate the other team's analytical counterparts before the observation and interpretation freezes.

## Film scope and independent-team record envelope

The sole intended primary narrative corpus is the supplied Blu-ray theatrical film, source unit `RTTT_FILM_BD`, witness `UM-RTTT-2024-FILM-BD-W01`. The complete film is one substantive unit. Sequence checkpoints preserve chronological knowledge and resumability; they do not create independently admitted episodes. The original episodic schemas are historical; no episodic witness is presumed available or admitted.

During the independent readings, the shared canonical ledger retains **zero accepted records**. Each team writes only its own counterpart under `07_Pre_Reconciliation/codex/03_Ledgers/` or `07_Pre_Reconciliation/gemini/03_Ledgers/`, relative to the installment root. The [independent-team contract](../../../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) owns the common schema, namespace rules and later reconciliation mappings. Team-internal adoption is not canonical acceptance; no team observation or claim enters this accepted ledger before a separately authorized cross-model reconciliation and acceptance transaction.

Every film record carries this envelope in addition to the responsibility-specific schema below:

```yaml
source_unit: RTTT_FILM_BD
team_owner: gemini
team_namespace: GM
analytical_basis_commit: TEMPLATE_VERIFIED_INTEGRATED_ARCHITECTURE_COMMIT
sequence_checkpoint_ids: []
contributor_and_contribution_ref: TEMPLATE
observation_freeze_ref: TEMPLATE
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: TEMPLATE_VERIFIED_MANIFEST_HASH
selected_streams: {video: TEMPLATE_ABSOLUTE_INDEX, audio: TEMPLATE_ABSOLUTE_INDEX, subtitle: TEMPLATE_ABSOLUTE_INDEX}
japanese_language_witness_ref: TEMPLATE
source_interval_ms: {start: TEMPLATE_INTEGER, end: TEMPLATE_INTEGER}
cue_or_frame_ref: TEMPLATE_OR_NOT_APPLICABLE
source_clock: SOURCE_PRESENTATION_TIME_ZERO
neutral_source_anchor: TEMPLATE_HASH_STREAMS_HALF_OPEN_MS_AND_CUE_OR_FRAME
inspection_coverage_ref: TEMPLATE_ACTUAL_CHANNELS_AND_INTERVALS
epistemic_basis: TEMPLATE_OBSERVATION_EXPLICIT_STATEMENT_INFERRED_STATE_INTERPRETATION_HYPOTHESIS
team_review_state: TEMPLATE_PENDING_ADOPTED_QUALIFIED_REJECTED_OPEN
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
later_reconciliation_mapping_ref: UNASSIGNED
```

Use continuous `HH:MM:SS.mmm` source presentation time and half-open integer-millisecond intervals throughout; retain original PTS/time-base or sample positions for finer measurements. A neutral interval anchor identifies source material, not an agreed scene, observation or interpretation. Team IDs carry `RTTT-BD-CX-` or `RTTT-BD-GM-` before the object kind and monotonic counter. Never erase the team namespace or equate different observations merely because their intervals overlap. The common contract supplies stable later mappings without changing frozen IDs.

## Identity and clocks

Allocate team scenes as `RTTT-BD-CX-SC001` / `RTTT-BD-GM-SC001` and observations as `RTTT-BD-CX-OBS0001` / `RTTT-BD-GM-OBS0001`. IDs are immutable and each team's film counters only increase. The former `RTTT-E01-...` through `RTTT-E04-...` patterns remain reserved for historical episodic provenance, not current allocation. A scene is a coherent dramatic situation; an observation is one recoverable detail or bounded cluster with one locator. Do not equate scenes with shots or make an observation from every sampled frame. Split a record when its channel, source edition or confidence needs a different assessment.

Every locator binds `source_id`, edition and SHA-256 from the [source inventory](../../../01_Sources/UM_RTTT_SOURCE_INVENTORY.md). Use source presentation time `HH:MM:SS.mmm` from the first presentation timestamp under the documented clock mapping. Preserve original stream PTS and any offset when needed. An interval means `[start,end)`; label approximate boundaries. A cropped clip or subtitle time is a derivative clock, never silently the source clock. Cite the clip's source offset and the frame/shot/cue IDs that permit retrieval. Other editions need a distinct source ID and an explicit crosswalk; timestamps do not transfer by assumption.

## Scene schema

Copy this **unallocated template** only after source admission. Replace all `TEMPLATE` values; it does not reserve an ID.

```yaml
scene_id: TEMPLATE_UNALLOCATED
source_unit: RTTT_FILM_BD
sequence_checkpoint_ids: []
source_id: TEMPLATE_MANIFEST_ID
edition: TEMPLATE_EXACT_VERSION
interval: {start: TEMPLATE, end: TEMPLATE, precision: TEMPLATE}
dramatic_time: TEMPLATE_PRESENT_MEMORY_UNCERTAIN
setting_and_subjects: TEMPLATE_OBSERVED_ONLY
entry_situation: TEMPLATE
consequential_actions_and_turn: TEMPLATE
exit_situation: TEMPLATE
observation_ids: []
omissions_or_uncertain_boundaries: []
```

## Observation schema

Observation text describes recoverable image, sound or wording. Put explanations of motive and formal significance in a linked claim, even when the observer finds them convincing.

```yaml
observation_id: TEMPLATE_UNALLOCATED
scene_id: TEMPLATE
installment: road-to-the-top
source_unit: RTTT_FILM_BD
sequence_checkpoint_ids: []
source_id: TEMPLATE_MANIFEST_ID
source_sha256: TEMPLATE
edition_and_language: TEMPLATE
source_interval: {start: TEMPLATE, end: TEMPLATE, precision: TEMPLATE}
derivative_refs: []
clock_mapping_ref: TEMPLATE
speaker_or_subjects: []
scene_description: TEMPLATE_CONCISE_CONTEXT
observation_kind: TEMPLATE_VISUAL_AUDIO_DIALOGUE_MEASUREMENT
inspection_lane: TEMPLATE_TEXT_STILL_IMAGE_BUNDLE_MEDIATED_CONTINUOUS_AV
capability_receipt_ref: TEMPLATE
observed_visual_details: TEMPLATE_OR_NOT_INSPECTED
observed_audio_details: TEMPLATE_OR_NOT_INSPECTED
brief_japanese_anchor: TEMPLATE_OR_NOT_NEEDED
translation: TEMPLATE_OR_NOT_NEEDED
text_witness_and_cue: TEMPLATE_OR_UNAVAILABLE
translation_issue: TEMPLATE_OR_NONE_IDENTIFIED
epistemic_state: PRIMARY_SOURCE_OBSERVATION
evidentiary_strength: TEMPLATE_HIGH_MODERATE_LOW_UNASSESSABLE
limits_and_missing_channels: []
related_character_state_ids: []
related_relationship_state_ids: []
related_claim_ids: []
independent_contribution_ref: TEMPLATE
critical_review_and_reconciliation_ref: TEMPLATE
record_state: DRAFT
```

`derivative_refs` contain portable artifact IDs, hashes, cue/frame/shot identifiers and retrieval references; raw artifacts remain outside Git. Keep quotations brief and limited to what the claim requires. If Japanese wording is unavailable, record `UNAVAILABLE`, leave wording-dependent claims open, and identify whether an English line is a subtitle translation, working translation or unverified gloss. Neither ASR nor an English subtitle is an authenticated Japanese text witness by default.

## Evidence categories and acceptance

| Epistemic state | Appropriate home and threshold |
|---|---|
| `VERIFIED_PRODUCTION_FACT` | Production-metadata record with authoritative reference; not an anime scene observation |
| `PRIMARY_SOURCE_OBSERVATION` | This ledger, directly recoverable in the identified source and inspected channel |
| `GROUNDED_INTERPRETATION` | Claim ledger, supported by observation IDs and material counterevidence |
| `TENTATIVE_HYPOTHESIS` | Research/claim register, with an explicit disconfirmation test |
| `EXTERNAL_CONTEXTUAL_FACT` | Context record, with an external source and no implied anime authority |
| `UNVERIFIED_UNAVAILABLE` | Explicit evidence gap; no positive finding |

`HIGH` means the relevant channel and locator clearly support the bounded observation; `MODERATE` marks a specific ambiguity; `LOW` marks a weak witness or incomplete route; `UNASSESSABLE` marks unavailable evidence. These are evidence-strength judgments, not a vote count. Multiple agents repeating the same claim create no independent corroboration.

Record states are `DRAFT`, `ACCEPTED`, `DISPUTED`, `CORRECTED` and `WITHDRAWN`. An integrator accepts a record only after checking its source identity, channel capability, timestamp, independence and critical-review disposition. Preserve disagreements and their evidence; an independent reviewer does not become independent by paraphrasing the principal's draft. An observation may remain accepted while a linked interpretation is rejected.

Sampled stills support visible endpoints, not the path between them. Shot measurements can support duration, but a single still cannot establish motion, editing rhythm, delivery or image–music synchronization. Audio presence is not proof that a model listened. Unsupported channel claims stay `DRAFT`/`DISPUTED` or are narrowed to the channel actually inspected.

## Record and correction procedure

Append new scene and observation records below after a real authorized reading. Each addition names its author role, source frontier and film transaction record. Do not prefill outcomes from synopses, trailers, historical race results, later uninspected film material, the original episodes or another installment.

Keep the original wording and locator recoverable when correcting a record. Add a dated correction with reason, prior/new values and affected claim/state IDs; use a successor observation ID for a materially different observation and link both. Retain withdrawn IDs as tombstones, never recycle them. A source replacement needs a new source binding and a checked crosswalk, not an overwritten hash. Frozen film records are corrected through attributable errata under the governing method.

## Working records

None. Next permitted work is source-readiness verification; source-grounded records begin only under the canonical entrypoint's applicable gates.
