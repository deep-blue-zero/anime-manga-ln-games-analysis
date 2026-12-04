---
title: ROAD TO THE TOP Audiovisual Motif and Performance Ledger
artifact_id: UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER_CX
artifact_type: audiovisual_motif_performance_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: codex
team_namespace: CX
schema_only: false
version: "1.1"
status: draft_noncurrent
scope: Recurring visual, musical and performed details with explicit inspection capabilities
source_boundary: "Blu-ray theatrical film only; independent team readings remain noncurrent; zero canonical narrative records"
created: 2026-12-04
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: false
---

# Audiovisual motif and performance ledger

This is a cumulative view over [observation IDs](UM_RTTT_SCENE_EVIDENCE_LEDGER.md), not a second copy of the primary evidence. It preserves recurrence and change in composition, lighting, imagery, animation, voice, music and silence. **Accepted AV entries: 0. Established motifs: 0.** Opening-sequence and vocal-music placement are research priorities; no placement, performer or thematic function has been inferred at bootstrap.


## Team-local initialization

This is the Codex team's populated noncurrent working ledger, derived from the shared canonical ledger of the same responsibility. Working projections are populated below from independently frozen source readings and attributed later reconciliation. No canonical acceptance is claimed. The shared [canonical schema](../../../03_Ledgers/UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md) retains its own empty accepted state.

Only this team's integrator writes this ledger. Keep the `CX` namespace on every allocated observation, state, claim, race and refined hypothesis. Use `team_review_state` for internal adopted/qualified/rejected/open findings while `record_state` remains `DRAFT`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`; reserve canonical `ACCEPTED` for the later authorized canonical transaction. A team freeze does not change authority status or advance accepted high-water. The common schemas below retain canonical acceptance criteria for that later stage; they are not permission to promote this counterpart.

When real authorized reading begins, change `schema_only` to false, record the actual literary-evidence role and populate only source-grounded entries with capability and exposure limits. Preserve `draft_noncurrent`, empty supersession lists and `do_not_use_as_current_authority: true` through the independent package freeze and publication. Do not read or mutate the other team's analytical counterparts before the observation and interpretation freezes.

## Film scope and independent-team record envelope

The sole intended primary narrative corpus is the supplied Blu-ray theatrical film, source unit `RTTT_FILM_BD`, witness `UM-RTTT-2024-FILM-BD-W01`. The complete film is one substantive unit. Sequence checkpoints preserve chronological knowledge and resumability; they do not create independently admitted episodes. The original episodic schemas are historical; no episodic witness is presumed available or admitted.

During the independent readings, the shared canonical ledger retains **zero accepted records**. Each team writes only its own counterpart under `07_Pre_Reconciliation/codex/03_Ledgers/` or `07_Pre_Reconciliation/gemini/03_Ledgers/`, relative to the installment root. The [independent-team contract](../../../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) owns the common schema, namespace rules and later reconciliation mappings. Team-internal adoption is not canonical acceptance; no team observation or claim enters this accepted ledger before a separately authorized cross-model reconciliation and acceptance transaction.

Every film record carries this envelope in addition to the responsibility-specific schema below:

```yaml
source_unit: RTTT_FILM_BD
team_owner: codex
team_namespace: CX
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

## Entry schema

Use an existing observation ID as the entry key. A new recurrence receives a new observation ID and links its predecessors; it does not reuse their source intervals. Allocate no separate competing observation namespace. Copy this **unallocated template** only after admission.

```yaml
observation_id: TEMPLATE_UNALLOCATED_IN_SCENE_LEDGER
source_unit: RTTT_FILM_BD
source_id: UM-RTTT-2024-FILM-BD-W01
sequence_checkpoint_ids: []
source_interval: {start: TEMPLATE, end: TEMPLATE}
channel_tags: []
motif_group_label: TEMPLATE_WORKING_DESCRIPTOR_OR_NONE
prior_observation_ids: []
visible_or_audible_recurrence: TEMPLATE_OR_FIRST_INSTANCE
material_difference_from_prior_instance: TEMPLATE_OR_NOT_COMPARABLE
shot_frame_cue_audio_refs: []
inspection_lane_and_capability_receipt: TEMPLATE
effective_visual_sampling_rate: TEMPLATE_KNOWN_OR_UNKNOWN
timing_measurement_and_uncertainty: TEMPLATE_OR_NOT_MEASURED
text_witness_for_wording_or_lyrics: TEMPLATE_OR_UNAVAILABLE
speaker_singer_attribution_basis: TEMPLATE_OR_UNRESOLVED
observed_detail: TEMPLATE
claim_ids_for_function_or_meaning: []
alternative_formal_or_narrative_explanations: []
channel_gaps_and_required_followup: []
critical_review_and_reconciliation_ref: TEMPLATE
record_state: DRAFT
```

Suggested tags are `COMPOSITION`, `LIGHT_COLOR`, `IMAGERY`, `ANIMATION_GESTURE`, `CAMERA`, `EDITING`, `VOICE_EXERTION`, `ENVIRONMENT`, `CROWD_COMMENTARY`, `MUSIC_CUE`, `VOCAL_MUSIC`, `RELATIVE_SILENCE`, `OPENING` and `AFTERMATH`. Tags route retrieval; they do not establish a motif or interpretation. A first instance may be worth preserving without claiming recurrence. Use a plain descriptive working label and revise through the claim ledger if its significance changes.

## Channel contract

| Proposed statement | Minimum supporting route and necessary limit |
|---|---|
| Static composition, isolated expression, lighting or visible imagery | Inspected clean frame with source clock and frame ID; no inferred movement between samples |
| Repeated or changed composition | Inspected comparable frames with differences in framing/edition retained; significance is a linked interpretation |
| Shot boundary and duration | Reproducible shot index or measured interval with uncertainty; a contact sheet alone is insufficient |
| Motion, gaze path, camera movement or animation microperformance | Verified continuous AV inspection, bounded by effective visual sampling; targeted higher-rate inspection/measurement for shorter events |
| Breath, exertion, vocal texture or prosodic shape | Verified audio-content inspection or continuous AV; retain track, interval and uncertainty; ASR text alone cannot support delivery |
| Music cue against a cut, gesture or spoken line | Synchronized inspected AV; exact timing remains measurement-backed and clock-calibrated |
| Quiet, silence or sound bridge | Differentiate low measured energy, perceived quiet and literal absence; sound source/bridge claims need adequate listening or AV inspection |
| Japanese dialogue or lyrics | Primary-language text witness with cue/reference; flag transcript/OCR/ASR derivatives and translation issues |
| Speaker or singer identity | Corroborated source evidence; camera focus or voice-actor recognition alone is insufficient |
| Motive, memory, grief, intimacy or competitive philosophy | Grounded interpretation with observation support, alternatives and counterevidence; no lane directly perceives an inner state |

Extraction success is not perceptual inspection. Continuous AV capability does not guarantee frame-complete vision; report the effective visual sample rate or `UNKNOWN`. A claim about a shorter event remains bounded or requires an appropriate targeted check. A screen capture cannot certify synchronized listening.

## Comparative capture responsibilities

For a recurrence, name what is actually comparable: subject, scale, angle, palette, direction, sound layer, cue material or position in the dramatic sequence. Record confounds such as different locations, editorial ellipsis or edition changes. Distinguish repeated music from a presumed identical recording, and a heard cue from an authenticated soundtrack title. Do not infer soundtrack credit or singer identity from resemblance.

Track the temporal relation between restraint, anticipation, release and aftermath only when observed. For opening, ending and other vocal sequences, preserve film-specific placement and timing, any within-film recurrence, image/lyric alignment and the inspected checkpoint boundary before interpreting relation to character trajectories. Study the complete feature's dramatic and musical organization rather than assuming episodic openings or recaps. Brief Japanese anchors can resolve a relevant wording issue; full lyrics and subtitle dumps remain outside Git.

## Reconciliation and revision

Continuous AV is the preferred principal lane only where actual synchronized perception is verified; bundle-mediated, still-image, Japanese text, verified audio-only and deterministic findings retain their own inspection route. Authorized OpenAI audio-model observations carry model/request and source-interval provenance plus capability limitations; audio-only output does not establish synchronized visual perception. Preserve independent specialist notes before exposing the principal's interpretations. Record any cross-lane dispute in the film transaction record, with the exact source interval, the channel each observer could inspect, and the integrator's evidence-based disposition. Queue unsupported claims for the appropriate route; do not settle them by confidence or majority vote.

Append new instances chronologically. Keep observation IDs and original evidence records recoverable; update a motif grouping only through an attributable revision naming affected observations and claims. Use `DRAFT`, `ACCEPTED`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`. A later interpretation can explain an earlier instance without rewriting the earlier analyst's prospective knowledge.

## Working AV entries

Thirty-one supported static/text motif projections and twelve REQUIRED unresolved temporal/audio/synchronization queues are populated below. Performed and temporal claims remain unestablished.

## Integrator adoption and claim mapping

Root adopted these supported-route working projections after reading the full material contributions and reconciliation addenda. This adoption remains subject to the distinct critical review and final disposition record. Original proposals and freezes remain byte-identical. Canonical acceptance stays pending; record_state remains DRAFT.

| Original V proposal | Adopted root claim(s) |
|---|---|
| RTTT-BD-CX-CLM0001-V | RTTT-BD-CX-CLM0002 |
| RTTT-BD-CX-CLM0002-V | RTTT-BD-CX-CLM0003, RTTT-BD-CX-CLM0004, RTTT-BD-CX-CLM0015 |
| RTTT-BD-CX-CLM0003-V | RTTT-BD-CX-CLM0012 |
| RTTT-BD-CX-CLM0004-V | RTTT-BD-CX-CLM0018 |
| RTTT-BD-CX-CLM0005-V | RTTT-BD-CX-CLM0009 |
| RTTT-BD-CX-CLM0006-V | RTTT-BD-CX-CLM0004, RTTT-BD-CX-CLM0009 |
| RTTT-BD-CX-CLM0007-V | RTTT-BD-CX-CLM0006 |
| RTTT-BD-CX-CLM0008-V | RTTT-BD-CX-CLM0007, RTTT-BD-CX-CLM0018 |
| RTTT-BD-CX-CLM0009-V | RTTT-BD-CX-CLM0008, RTTT-BD-CX-CLM0010, RTTT-BD-CX-CLM0011 |
| RTTT-BD-CX-CLM0010-V | RTTT-BD-CX-CLM0017 |
| RTTT-BD-CX-CLM0011-V | RTTT-BD-CX-CLM0013, RTTT-BD-CX-CLM0014 |
| RTTT-BD-CX-CLM0012-V | RTTT-BD-CX-CLM0004, RTTT-BD-CX-CLM0005 |

These are explicit interpretive mappings, not claims that observations became identical. The copied records below retain original proposal references for audit; use this table to reach the adopted claim ledger. Unallocated canonical state/scene fields remain unallocated; the team-local state index below supplies applicable actual links.

## Adopted specialist projection

The following is the preserved producer projection adopted with channel/exposure qualifications. Its “proposed” and pending phrases retain original provenance; the root adoption and final critical disposition govern team review status. No canonical acceptance follows.


# Proposed cumulative view over frozen observations

This NEW draft offers 31 chronological motif/form projections over existing immutable CX-V observation IDs. It allocates no new observation namespace and edits no mutable ledger. The projection selects consequential recurrence and negative cases; the full83 original observations and all low-salience coverage remain in the frozen notes. Principal corroboration/additions are post-exposure, not independent CX-V foresight. Linked CLM IDs are proposed in the new reconciliation addendum pending integrator mapping.

Every entry carries a complete film source envelope. Navigation intervals are half-open and may surround the particular diagnostic point; they are not measured shot boundaries. No ANIMATION, CAMERA, EDITING, MUSIC, VOICE or SILENCE observation tag is used to imply an unavailable channel. The audiovisual responsibility therefore includes concrete REQUIRED questions rather than false completed auditory findings. Empty checkpoint arrays signify IDs not allocated by this contributor, not absent chronological captures. No new audio API call, source extraction, tooling change or publication occurred.

## RTTT-BD-CX-OBS0007-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0007-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 169960,
    "end": 244001
  },
  "source_interval": {
    "start": "00:02:49.960",
    "end": "00:04:04.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-000163/181.932s",
    "RAW-000188/200.158s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [169960,244001) ms; RAW-000163/181.932s; RAW-000188/200.158s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY",
    "OPENING"
  ],
  "motif_group_label": "Shared and differentiated credit imagery",
  "prior_observation_ids": [],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Three red-clad runners share a star-backed pose; Vega is separately enlarged before the others under a warm sky; crown/mirror/theatrical and dark water imagery also occur.",
  "material_difference_from_prior_instance": "First entry in this projection; montage is not literal chronology.",
  "shot_frame_cue_audio_refs": [
    "RAW-000163/181.932s",
    "RAW-000188/200.158s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Three red-clad runners share a star-backed pose; Vega is separately enlarged before the others under a warm sky; crown/mirror/theatrical and dark water imagery also occur.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0017"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Promotional opening montage and conventional character iconography can explain these images without a unified later motif."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV07",
    "CX-V-REC-AV08"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0009"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0012-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0012-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 395000,
    "end": 490001
  },
  "source_interval": {
    "start": "00:06:35.000",
    "end": "00:08:10.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-000373/398.773s",
    "RAW-000427/481.586s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [395000,490001) ms; RAW-000373/398.773s; RAW-000427/481.586s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Hands and practical care",
  "prior_observation_ids": [],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Vega kneels to dress Narita's knee in a mostly empty bright-windowed corridor; later hands are separated before a sampled clasp.",
  "material_difference_from_prior_instance": "Care and a rival-directed offer coexist; empty architecture holds two people together.",
  "shot_frame_cue_audio_refs": [
    "RAW-000373/398.773s",
    "RAW-000427/481.586s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Vega kneels to dress Narita's knee in a mostly empty bright-windowed corridor; later hands are separated before a sampled clasp.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Practical care/politeness need not establish intimate acceptance or future shared aims."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04",
    "CX-V-REC-AV10"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0014",
    "RTTT-BD-CX-OBS0016"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0014-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0014-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 532000,
    "end": 687001
  },
  "source_interval": {
    "start": "00:08:52.000",
    "end": "00:11:27.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-000478/542.625s",
    "RAW-000538/638.346s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [532000,687001) ms; RAW-000478/542.625s; RAW-000538/638.346s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Local competence and adult observation",
  "prior_observation_ids": [],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Younger Narita at a smaller dirt facility is watched by children and two adults; a large foreground sole and later shoulder-level adult contact establish different scales.",
  "material_difference_from_prior_instance": "Local memory reverses later when Narita becomes a teacher; no inferred age or years.",
  "shot_frame_cue_audio_refs": [
    "RAW-000478/542.625s",
    "RAW-000538/638.346s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Younger Narita at a smaller dirt facility is watched by children and two adults; a large foreground sole and later shoulder-level adult contact establish different scales.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015"
  ],
  "alternative_formal_or_narrative_explanations": [
    "A recruitment origin is also a conventional competence narrative; the adult's talent judgment is not independent measurement."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV01",
    "CX-V-REC-AV04"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0018",
    "RTTT-BD-CX-OBS0019",
    "RTTT-BD-CX-OBS0020"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0017-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0017-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 898000,
    "end": 985001
  },
  "source_interval": {
    "start": "00:14:58.000",
    "end": "00:16:25.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-000733/911.744s",
    "PGS277/289/291/297 as verified in CX-P OBS0026"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [898000,985001) ms; RAW-000733/911.744s; PGS277/289/291/297 as verified in CX-P OBS0026",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Food and ordinary dependence",
  "prior_observation_ids": [],
  "visible_or_audible_recurrence": "VISIBLE ONLY. An enormous food pile dwarfs Oguri at a populated canteen table; Opera O carries a modest tray and sits opposite. Vega and other diners remain in the social space.",
  "material_difference_from_prior_instance": "Mundane co-presence qualifies a wholly self-sufficient Opera O; her exhaustion/recognition wording is a post-exposure addition from principal verified PGS.",
  "shot_frame_cue_audio_refs": [
    "RAW-000733/911.744s",
    "PGS277/289/291/297 as verified in CX-P OBS0026"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS277/289/291/297 as verified in CX-P OBS0026"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "An enormous food pile dwarfs Oguri at a populated canteen table; Opera O carries a modest tray and sits opposite. Vega and other diners remain in the social space.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0012"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Appetite-scale comedy can function independently of care; do not infer consumed calories, diet or eating speed."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV05"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0026"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0022-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0022-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 1342000,
    "end": 1388001
  },
  "source_interval": {
    "start": "00:22:22.000",
    "end": "00:23:08.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-001125/1362s",
    "RAW-001142/1378s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [1342000,1388001) ms; RAW-001125/1362s; RAW-001142/1378s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Drops and extreme body imagery",
  "prior_observation_ids": [],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Purple-lit droplet column/circular water surface appears among Narita mouth/face images and public race space; huge mouth, eyes and fluid streaks are visible.",
  "material_difference_from_prior_instance": "A negative case against reserving dark fluid imagery for Vega; no identification of a drop as tear or sweat.",
  "shot_frame_cue_audio_refs": [
    "RAW-001125/1362s",
    "RAW-001142/1378s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Purple-lit droplet column/circular water surface appears among Narita mouth/face images and public race space; huge mouth, eyes and fluid streaks are visible.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0017"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Generic expressive bodily emphasis can explain the image without a fixed psychological code."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV02",
    "CX-V-REC-AV07"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0034"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0027-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0027-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 1766000,
    "end": 1795001
  },
  "source_interval": {
    "start": "00:29:26.000",
    "end": "00:29:55.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-001438/1776.900s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [1766000,1795001) ms; RAW-001438/1776.900s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Stars on ordinary objects",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0007-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Vega's room note has a star/constellation border and explicitly permitted outing logistics.",
  "material_difference_from_prior_instance": "Stars belong to mundane paper as well as sky or nonliteral space; a constellation name is not entered.",
  "shot_frame_cue_audio_refs": [
    "RAW-001438/1776.900s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Vega's room note has a star/constellation border and explicitly permitted outing logistics.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0017"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Stationery decoration may be incidental; the negative case limits totalizing symbolism without proving intended linkage."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV07"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0044"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0028-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0028-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 1798000,
    "end": 2072001
  },
  "source_interval": {
    "start": "00:29:58.000",
    "end": "00:34:32.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-001490/1829.077s",
    "RAW-001569/1926.716s",
    "RAW-001615/2001.791s",
    "RAW-001632/2018s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [1798000,2072001) ms; RAW-001490/1829.077s; RAW-001569/1926.716s; RAW-001615/2001.791s; RAW-001632/2018s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Paired cups and absent-other space",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0007-V",
    "RTTT-BD-CX-OBS0027-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Tent/cookware/stars enclose childhood and reflected/bright-track doubles; two metal cups each bear a star; sleep/wake framing surrounds the similar figure.",
  "material_difference_from_prior_instance": "Pairing is material; a second current campsite occupant is not established. Printed remembered-family account and represented figure are different evidentiary forms.",
  "shot_frame_cue_audio_refs": [
    "RAW-001490/1829.077s",
    "RAW-001569/1926.716s",
    "RAW-001615/2001.791s",
    "RAW-001632/2018s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Tent/cookware/stars enclose childhood and reflected/bright-track doubles; two metal cups each bear a star; sleep/wake framing surrounds the similar figure.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0008",
    "RTTT-BD-CX-CLM0010",
    "RTTT-BD-CX-CLM0011",
    "RTTT-BD-CX-CLM0017"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Dream, internal absent-other experience or represented spirit encounter remain alternatives; doubled images are not proof of literal prenatal choice."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV03",
    "CX-V-REC-AV07"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0045",
    "RTTT-BD-CX-OBS0046",
    "RTTT-BD-CX-OBS0047",
    "RTTT-BD-CX-OBS0048",
    "RTTT-BD-CX-OBS0049",
    "RTTT-BD-CX-OBS0050"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0029-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0029-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 2073000,
    "end": 2167001
  },
  "source_interval": {
    "start": "00:34:33.000",
    "end": "00:36:07.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-001713/2110.480s",
    "RAW-001734/2151.024s",
    "Original PGS597"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [2073000,2167001) ms; RAW-001713/2110.480s; RAW-001734/2151.024s; Original PGS597",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Portable support and food attention",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0017-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Town adults and child greet Narita; a mostly empty dish retains carrot; peers bring varied injury-protection and victory charms.",
  "material_difference_from_prior_instance": "Practical reassurance and result wishes coexist. A remaining carrot is not a wholly uneaten meal or clinical appetite measure.",
  "shot_frame_cue_audio_refs": [
    "RAW-001713/2110.480s",
    "RAW-001734/2151.024s",
    "Original PGS597"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS597"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Town adults and child greet Narita; a mostly empty dish retains carrot; peers bring varied injury-protection and victory charms.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015",
    "RTTT-BD-CX-CLM0005"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Ordinary lunch/preoccupation and customary gifts may suffice; coercive intent in supporters is not shown."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0051",
    "RTTT-BD-CX-OBS0052",
    "RTTT-BD-CX-OBS0053"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0031-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0031-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 2223000,
    "end": 2358001
  },
  "source_interval": {
    "start": "00:37:03.000",
    "end": "00:39:18.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-001819/2236s",
    "RAW-001880/2334s",
    "PGS628/644/655/657; CX-P checked"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [2223000,2358001) ms; RAW-001819/2236s; RAW-001880/2334s; PGS628/644/655/657; CX-P checked",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Accepted bottle, refused shared rivalry",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0012-V",
    "RTTT-BD-CX-OBS0028-V",
    "RTTT-BD-CX-OBS0029-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Narita offers bent Vega water; both later hold bottles. Narita and Opera O extend open palms while Vega remains separate with bottle lowered.",
  "material_difference_from_prior_instance": "Practical care can be received while a shared framework for rivalry is refused; no global refusal of all care.",
  "shot_frame_cue_audio_refs": [
    "RAW-001819/2236s",
    "RAW-001880/2334s",
    "PGS628/644/655/657; CX-P checked"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS628/644/655/657; CX-P checked"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Narita offers bent Vega water; both later hold bottles. Narita and Opera O extend open palms while Vega remains separate with bottle lowered.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Courtesy can explain accepting water. Hands and smiles alone do not certify the same proposal was accepted."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04",
    "CX-V-REC-AV10"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0055",
    "RTTT-BD-CX-OBS0056",
    "RTTT-BD-CX-OBS0057",
    "RTTT-BD-CX-OBS0058"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0034-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0034-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 2515000,
    "end": 2679052
  },
  "source_interval": {
    "start": "00:41:55.000",
    "end": "00:44:39.052"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-002159/2640s",
    "RAW-002188/2666s",
    "PGS729/730 checked post-exposure"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [2515000,2679052) ms; RAW-002159/2640s; RAW-002188/2666s; PGS729/730 checked post-exposure",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Race reprise of suspended offer",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0031-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Lateral Narita/Opera O and field configurations surround a reprise of extended hands; Vega appears at different relative depths in successive samples.",
  "material_difference_from_prior_instance": "The offer enters the racing image sequence. New verified text establishes Vega's wanting to beat the two before the finish.",
  "shot_frame_cue_audio_refs": [
    "RAW-002159/2640s",
    "RAW-002188/2666s",
    "PGS729/730 checked post-exposure"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS729/730 checked post-exposure"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Lateral Narita/Opera O and field configurations surround a reprise of extended hands; Vega appears at different relative depths in successive samples.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0009",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Reprise need not be a literal conscious memory; relative sample positions do not establish a measured pass or acceleration."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV01",
    "CX-V-REC-AV02",
    "CX-V-REC-AV06"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0063",
    "RTTT-BD-CX-OBS0064"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0036-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0036-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 2777316,
    "end": 2856316
  },
  "source_interval": {
    "start": "00:46:17.316",
    "end": "00:47:36.316"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-002339/2777.316s",
    "RAW-002365/2804.840s",
    "RAW-002394/2830s",
    "RAW-002416/2856.315s",
    "Original PGS761–763/765"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [2777316,2856316) ms; RAW-002339/2777.316s; RAW-002365/2804.840s; RAW-002394/2830s; RAW-002416/2856.315s; Original PGS761–763/765",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Winner's hands and divided aftermath",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0012-V",
    "RTTT-BD-CX-OBS0031-V",
    "RTTT-BD-CX-OBS0034-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Vega examines hands against a vast stand after winning; Opera O stands separately; Narita bends/cries and a numeric result board appears.",
  "material_difference_from_prior_instance": "Winner status and a settled private relation diverge. Hand contemplation remains interpretation, not directly visible thought.",
  "shot_frame_cue_audio_refs": [
    "RAW-002339/2777.316s",
    "RAW-002365/2804.840s",
    "RAW-002394/2830s",
    "RAW-002416/2856.315s",
    "Original PGS761–763/765"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS761–763/765"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Vega examines hands against a vast stand after winning; Opera O stands separately; Narita bends/cries and a numeric result board appears.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0009",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Conventional post-race recovery and athlete self-inspection can explain isolated hand/body views."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV03",
    "CX-V-REC-AV04"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0066",
    "RTTT-BD-CX-OBS0067",
    "RTTT-BD-CX-OBS0068",
    "RTTT-BD-CX-OBS0069"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0039-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0039-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 3053000,
    "end": 3117000
  },
  "source_interval": {
    "start": "00:50:53.000",
    "end": "00:51:57.000"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-002576/3082.370s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [3053000,3117000) ms; RAW-002576/3082.370s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Offered photograph and failed contact",
  "prior_observation_ids": [],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Karen uses a phone toward the shore sunset; Vega is enlarged with lowered/occluded eyes while Karen remains behind; later phone and footwear are separated.",
  "material_difference_from_prior_instance": "A recreational invitation fails to secure participation while practical shared facilities continue.",
  "shot_frame_cue_audio_refs": [
    "RAW-002576/3082.370s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Karen uses a phone toward the shore sunset; Vega is enlarged with lowered/occluded eyes while Karen remains behind; later phone and footwear are separated.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "A still cannot show intentional phone striking, force, trajectory, exact reply timing or settled diagnosis."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0071",
    "RTTT-BD-CX-OBS0074"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0044-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0044-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 3386000,
    "end": 3459582
  },
  "source_interval": {
    "start": "00:56:26.000",
    "end": "00:57:39.582"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-002829/3425.255s",
    "RAW-002836/3434.810s",
    "RAW-002852/3459.581s",
    "Original PGS918/928"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [3386000,3459582) ms; RAW-002829/3425.255s; RAW-002836/3434.810s; RAW-002852/3459.581s; Original PGS918/928",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Planner, calls and comic ordinary companionship",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0017-V",
    "RTTT-BD-CX-OBS0029-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Trainer consults a planner with professional/youth-club tasks and phone; Opera O and Doto share shelter, binoculars and drinks; a liquid fountain covers Opera O's face.",
  "material_difference_from_prior_instance": "The work of care remains logistical; theatrical rival presence includes comic dependence. No heard comic beat is claimed.",
  "shot_frame_cue_audio_refs": [
    "RAW-002829/3425.255s",
    "RAW-002836/3434.810s",
    "RAW-002852/3459.581s",
    "Original PGS918/928"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS918/928"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Trainer consults a planner with professional/youth-club tasks and phone; Opera O and Doto share shelter, binoculars and drinks; a liquid fountain covers Opera O's face.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015",
    "RTTT-BD-CX-CLM0012"
  ],
  "alternative_formal_or_narrative_explanations": [
    "A practical transition/comedy scene need not be a symbolic therapy narrative; binoculars do not grant private omniscience."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV05",
    "CX-V-REC-AV09"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0076",
    "RTTT-BD-CX-OBS0077"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0046-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0046-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 3504000,
    "end": 3607001
  },
  "source_interval": {
    "start": "00:58:24.000",
    "end": "01:00:07.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-002909/3533.820s",
    "RAW-002944/3568s",
    "PGS943–968; principal checked960/964"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [3504000,3607001) ms; RAW-002909/3533.820s; RAW-002944/3568s; PGS943–968; principal checked960/964",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Competence transmitted through teaching",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0014-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Individually differentiated children watch Narita on a cone/rail practice field; demonstration-like postures lead to shared grouping/lunch under a tree.",
  "material_difference_from_prior_instance": "The former observed child now teaches. Learners ask and imitate; a future title is not their precondition for present attention.",
  "shot_frame_cue_audio_refs": [
    "RAW-002909/3533.820s",
    "RAW-002944/3568s",
    "PGS943–968; principal checked960/964"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS943–968; principal checked960/964"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Individually differentiated children watch Narita on a cone/rail practice field; demonstration-like postures lead to shared grouping/lunch under a tree.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Conventional mentor role can broaden likeability without proving a cure; teaching effectiveness and running dynamics are unmeasured."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04",
    "CX-V-REC-AV09"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0078"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0048-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0048-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 3679000,
    "end": 3800001
  },
  "source_interval": {
    "start": "01:01:19.000",
    "end": "01:03:20.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-003056/3743.110s",
    "RAW-003088/3796.459s",
    "Original PGS989/991/1020–1022"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [3679000,3800001) ms; RAW-003056/3743.110s; RAW-003088/3796.459s; Original PGS989/991/1020–1022",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Supportive hands and permitted distress",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0012-V",
    "RTTT-BD-CX-OBS0031-V",
    "RTTT-BD-CX-OBS0036-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Trainer faces Narita with hands on shoulders and near cheeks/eyes; her head is bent, he remains facing her.",
  "material_difference_from_prior_instance": "His text permits worry and supports Narita who keeps fighting. Next-race victory is not the stated condition; unrestricted endorsement of every future choice is not established.",
  "shot_frame_cue_audio_refs": [
    "RAW-003056/3743.110s",
    "RAW-003088/3796.459s",
    "Original PGS989/991/1020–1022"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS989/991/1020–1022"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Trainer faces Narita with hands on shoulders and near cheeks/eyes; her head is bent, he remains facing her.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014",
    "RTTT-BD-CX-CLM0005"
  ],
  "alternative_formal_or_narrative_explanations": [
    "A coach still values persistence and athletic effort; do not turn this into evidence about a hypothetical decision to quit."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04",
    "CX-V-REC-AV10"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0079",
    "RTTT-BD-CX-OBS0080",
    "RTTT-BD-CX-OBS0081"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0049-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0049-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 3810000,
    "end": 3832001
  },
  "source_interval": {
    "start": "01:03:30.000",
    "end": "01:03:52.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-003098/3812.309s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [3810000,3832001) ms; RAW-003098/3812.309s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Companion reflections",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0022-V",
    "RTTT-BD-CX-OBS0028-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Both people's feet/reflected forms appear by foam at the shore, then ordinary lit housing/stairs and a doorway follow in sampled order.",
  "material_difference_from_prior_instance": "Water/reflection accommodates co-presence and permitted distress, resisting an exclusive Vega/death code.",
  "shot_frame_cue_audio_refs": [
    "RAW-003098/3812.309s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Both people's feet/reflected forms appear by foam at the shore, then ordinary lit housing/stairs and a doorway follow in sampled order.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0017"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Realistic shore geography can account for reflection; no exact match cut, dissolve, sound bridge or lasting recovery follows."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV02",
    "CX-V-REC-AV07"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0079"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0050-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0050-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 3833000,
    "end": 3945001
  },
  "source_interval": {
    "start": "01:03:53.000",
    "end": "01:05:45.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-003134/3846s",
    "RAW-003191/3906.945s",
    "PGS1041–1046 OCR; primary PGS1066/1067 from principal"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [3833000,3945001) ms; RAW-003134/3846s; RAW-003191/3906.945s; PGS1041–1046 OCR; primary PGS1066/1067 from principal",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Care as setup, travel and feeding",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0017-V",
    "RTTT-BD-CX-OBS0029-V",
    "RTTT-BD-CX-OBS0044-V",
    "RTTT-BD-CX-OBS0046-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Food stalls, vans, folding tables, adult vendors and classmates occupy a courtyard; people bring dishes; carrot/chopstick/mouth detail is enlarged.",
  "material_difference_from_prior_instance": "The gathering is materially staged, unlike an imagined supporter tableau. Result hopes persist beside gratitude and affection.",
  "shot_frame_cue_audio_refs": [
    "RAW-003134/3846s",
    "RAW-003191/3906.945s",
    "PGS1041–1046 OCR; primary PGS1066/1067 from principal"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS1041–1046 OCR; primary PGS1066/1067 from principal"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Food stalls, vans, folding tables, adult vendors and classmates occupy a courtyard; people bring dishes; carrot/chopstick/mouth detail is enlarged.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015",
    "RTTT-BD-CX-CLM0005"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Social celebration and appetite comedy remain functions; no flavor, heard gaiety or permanent psychological effect is perceived."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04",
    "CX-V-REC-AV09"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0082"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0051-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0051-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 3950000,
    "end": 3970001
  },
  "source_interval": {
    "start": "01:05:50.000",
    "end": "01:06:10.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-003225/3952.574s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [3950000,3970001) ms; RAW-003225/3952.574s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Mixed support under stars",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0007-V",
    "RTTT-BD-CX-OBS0027-V",
    "RTTT-BD-CX-OBS0028-V",
    "RTTT-BD-CX-OBS0029-V",
    "RTTT-BD-CX-OBS0050-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. A many-handed board contains victory wishes, thanks, affection, repeat attempts and eating/laughter advice; Narita and a star sky follow.",
  "material_difference_from_prior_instance": "Stars now accompany received support, and the object joins goals to care; no named astronomical pattern is inferred.",
  "shot_frame_cue_audio_refs": [
    "RAW-003225/3952.574s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "A many-handed board contains victory wishes, thanks, affection, repeat attempts and eating/laughter advice; Narita and a star sky follow.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0017",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0005"
  ],
  "alternative_formal_or_narrative_explanations": [
    "A conventional encouragement board can carry mixed aims without a coherent authorial star system."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV07",
    "CX-V-REC-AV08"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0083"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0052-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0052-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 3972000,
    "end": 4044001
  },
  "source_interval": {
    "start": "01:06:12.000",
    "end": "01:07:24.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-003259/3984s",
    "RAW-003298/4039.911s",
    "Original PGS1091/1093/1094/1097/1100",
    "PGS1085/1086 rechecked post-exposure"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [3972000,4044001) ms; RAW-003259/3984s; RAW-003298/4039.911s; Original PGS1091/1093/1094/1097/1100; PGS1085/1086 rechecked post-exposure",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Misted double and ordinary body care",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0028-V",
    "RTTT-BD-CX-OBS0049-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Vega prone beside similar standing uniformed figure in pale mist/eyelid-like borders; night campsite includes leg clothing/care and cookware.",
  "material_difference_from_prior_instance": "Pain and self-punishment are explicit reports. Newly checked earlier sister text says not to apologize and that enjoyment was good, before the leg deadline.",
  "shot_frame_cue_audio_refs": [
    "RAW-003259/3984s",
    "RAW-003298/4039.911s",
    "Original PGS1091/1093/1094/1097/1100",
    "PGS1085/1086 rechecked post-exposure"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS1091/1093/1094/1097/1100",
    "PGS1085/1086 rechecked post-exposure"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Vega prone beside similar standing uniformed figure in pale mist/eyelid-like borders; night campsite includes leg clothing/care and cookware.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0008",
    "RTTT-BD-CX-CLM0010",
    "RTTT-BD-CX-CLM0011"
  ],
  "alternative_formal_or_narrative_explanations": [
    "A represented inner encounter or spirit scene remains possible; neither a reported normal hospital exam nor later racing proves absence/cure of injury."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV03",
    "CX-V-REC-AV07"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0084",
    "RTTT-BD-CX-OBS0085"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0058-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0058-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 4320000,
    "end": 4448001
  },
  "source_interval": {
    "start": "01:12:00.000",
    "end": "01:14:08.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-003538/4352.348s",
    "RAW-003573/4396.285s",
    "RAW-003594/4431.380s",
    "PGS1208–1218 checked by principal"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [4320000,4448001) ms; RAW-003538/4352.348s; RAW-003573/4396.285s; RAW-003594/4431.380s; PGS1208–1218 checked by principal",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Rival drink and ordinary public space",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0017-V",
    "RTTT-BD-CX-OBS0029-V",
    "RTTT-BD-CX-OBS0031-V",
    "RTTT-BD-CX-OBS0044-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Opera O brings a can, sits with Narita by bench/vending machine and gestures with foreground palm; passing students, arches and different held cans remain visible.",
  "material_difference_from_prior_instance": "Theatrical claim and practical availability coexist; subsequent path account does not establish lifelong emotional immunity.",
  "shot_frame_cue_audio_refs": [
    "RAW-003538/4352.348s",
    "RAW-003573/4396.285s",
    "RAW-003594/4431.380s",
    "PGS1208–1218 checked by principal"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS1208–1218 checked by principal"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Opera O brings a can, sits with Narita by bench/vending machine and gestures with foreground palm; passing students, arches and different held cans remain visible.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0012",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "A conventional rival pep talk/comic brand of self-display can explain the exchange; no hidden weakness is invented."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV05",
    "CX-V-REC-AV06"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0090",
    "RTTT-BD-CX-OBS0091"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0061-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0061-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 4635000,
    "end": 4730001
  },
  "source_interval": {
    "start": "01:17:15.000",
    "end": "01:18:50.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-003768/4650.479s",
    "RAW-003785/4678.173s",
    "Original PGS1267/1281/1282/1283",
    "PGS1263 boundary checked by principal"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [4635000,4730001) ms; RAW-003768/4650.479s; RAW-003785/4678.173s; Original PGS1267/1281/1282/1283; PGS1263 boundary checked by principal",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Joined hands with explicit nonacceptance",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0012-V",
    "RTTT-BD-CX-OBS0031-V",
    "RTTT-BD-CX-OBS0034-V",
    "RTTT-BD-CX-OBS0036-V",
    "RTTT-BD-CX-OBS0048-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Hands remain joined alongside school bags and carrot charm; later separation leaves Vega by the statue and Narita departing toward stairs.",
  "material_difference_from_prior_instance": "Contact does not establish accepted reciprocity. Principal verified leave-me-alone boundary qualifies Narita's continued proposal; eventual benefit cannot erase that boundary.",
  "shot_frame_cue_audio_refs": [
    "RAW-003768/4650.479s",
    "RAW-003785/4678.173s",
    "Original PGS1267/1281/1282/1283",
    "PGS1263 boundary checked by principal"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS1267/1281/1282/1283",
    "PGS1263 boundary checked by principal"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Hands remain joined alongside school bags and carrot charm; later separation leaves Vega by the statue and Narita departing toward stairs.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "The film may favor persistence; it still depicts nonacceptance. No exact consent/hesitation timing follows from a clasp still."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04",
    "CX-V-REC-AV10"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0093",
    "RTTT-BD-CX-OBS0094",
    "RTTT-BD-CX-OBS0096"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0069-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0069-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5085000,
    "end": 5100001
  },
  "source_interval": {
    "start": "01:24:45.000",
    "end": "01:25:00.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-004201/5095.132s",
    "PGS1392/5095.799–5098.051s rechecked post-exposure"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5085000,5100001) ms; RAW-004201/5095.132s; PGS1392/5095.799–5098.051s rechecked post-exposure",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Body occlusion and reported race obstruction",
  "prior_observation_ids": [],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Opera O is visually occluded among race/body graphic configurations; PGS1392 reports that she cannot move freely.",
  "material_difference_from_prior_instance": "Use static occlusion plus printed report. Original prose saying visibly suffers competitive obstruction needs this qualification.",
  "shot_frame_cue_audio_refs": [
    "RAW-004201/5095.132s",
    "PGS1392/5095.799–5098.051s rechecked post-exposure"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS1392/5095.799–5098.051s rechecked post-exposure"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Opera O is visually occluded among race/body graphic configurations; PGS1392 reports that she cannot move freely.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0007",
    "RTTT-BD-CX-CLM0018"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Graphic occlusion alone could dramatize strain; the report supports fictional contingency but not an independently reconstructed physical blocking mechanism."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV01",
    "CX-V-REC-AV02"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0099"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0070-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0070-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5100000,
    "end": 5165001
  },
  "source_interval": {
    "start": "01:25:00.000",
    "end": "01:26:05.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-004221/5110.981s",
    "RAW-004248/5136s",
    "RAW-004268/5149.227s",
    "PGS1397/1410 checked by principal"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5100000,5165001) ms; RAW-004221/5110.981s; RAW-004248/5136s; RAW-004268/5149.227s; PGS1397/1410 checked by principal",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Everyday conduct inside race imagery",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0014-V",
    "RTTT-BD-CX-OBS0029-V",
    "RTTT-BD-CX-OBS0044-V",
    "RTTT-BD-CX-OBS0046-V",
    "RTTT-BD-CX-OBS0048-V",
    "RTTT-BD-CX-OBS0050-V",
    "RTTT-BD-CX-OBS0061-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Earlier losing faces, coach/community/classmates and rival-courtyard images occur among present race pictures; boot/grass/bright white field follow.",
  "material_difference_from_prior_instance": "The reprise makes own racing relationally formed. Lead commentary at one instant is not the final victory.",
  "shot_frame_cue_audio_refs": [
    "RAW-004221/5110.981s",
    "RAW-004248/5136s",
    "RAW-004268/5149.227s",
    "PGS1397/1410 checked by principal"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS1397/1410 checked by principal"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Earlier losing faces, coach/community/classmates and rival-courtyard images occur among present race pictures; boot/grass/bright white field follow.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015",
    "RTTT-BD-CX-CLM0007",
    "RTTT-BD-CX-CLM0018"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Motivational recap is a standard sports device; the actual cut/music relation and surge mechanism remain unobserved."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV01",
    "CX-V-REC-AV02",
    "CX-V-REC-AV07"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0100"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0072-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0072-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5174000,
    "end": 5266001
  },
  "source_interval": {
    "start": "01:26:14.000",
    "end": "01:27:46.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-004307/5203.740s",
    "RAW-004321/5228.098s",
    "Original PGS1420/1429–1431"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5174000,5266001) ms; RAW-004307/5203.740s; RAW-004321/5228.098s; Original PGS1420/1429–1431",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Reflective pair and permission",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0028-V",
    "RTTT-BD-CX-OBS0048-V",
    "RTTT-BD-CX-OBS0049-V",
    "RTTT-BD-CX-OBS0052-V",
    "RTTT-BD-CX-OBS0061-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. A broad reflective blue/gold rendered track holds race-costumed and school-uniform Vega figures; palms meet after the red enlarged reach sequence.",
  "material_difference_from_prior_instance": "The final invitation intensifies/extends earlier sister approval into future own-race continuation. It is not first-ever pleasure and not objective transfer of injury.",
  "shot_frame_cue_audio_refs": [
    "RAW-004307/5203.740s",
    "RAW-004321/5228.098s",
    "Original PGS1420/1429–1431"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS1420/1429–1431"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "A broad reflective blue/gold rendered track holds race-costumed and school-uniform Vega figures; palms meet after the red enlarged reach sequence.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0008",
    "RTTT-BD-CX-CLM0010",
    "RTTT-BD-CX-CLM0011",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Internal reconciliation, represented spirit encounter and nonliteral narration stay live; rendered hue is not authenticated colorimetry."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV02",
    "CX-V-REC-AV03",
    "CX-V-REC-AV07",
    "CX-V-REC-AV10"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0101",
    "RTTT-BD-CX-OBS0102",
    "RTTT-BD-CX-OBS0103"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0073-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0073-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5266000,
    "end": 5288001
  },
  "source_interval": {
    "start": "01:27:46.000",
    "end": "01:28:08.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-004359/5269.639s",
    "RAW-004373/5281.485s",
    "PGS1437–1440 OCR; principal capture0016"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5266000,5288001) ms; RAW-004359/5269.639s; RAW-004373/5281.485s; PGS1437–1440 OCR; principal capture0016",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Stars with remembered living rival",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0007-V",
    "RTTT-BD-CX-OBS0027-V",
    "RTTT-BD-CX-OBS0028-V",
    "RTTT-BD-CX-OBS0051-V",
    "RTTT-BD-CX-OBS0061-V",
    "RTTT-BD-CX-OBS0072-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Vega alone on star-reflective course is joined in the image sequence by Narita's recalled face/hands; racing posture appears against the stars.",
  "material_difference_from_prior_instance": "Earlier language that Narita's dazzle hides stars can be reinterpreted relationally; no external present voice or literal alteration of sky is established.",
  "shot_frame_cue_audio_refs": [
    "RAW-004359/5269.639s",
    "RAW-004373/5281.485s",
    "PGS1437–1440 OCR; principal capture0016"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS1437–1440 OCR; principal capture0016"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Vega alone on star-reflective course is joined in the image sequence by Narita's recalled face/hands; racing posture appears against the stars.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0008",
    "RTTT-BD-CX-CLM0010",
    "RTTT-BD-CX-CLM0011",
    "RTTT-BD-CX-CLM0017",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Recap/encouragement imagery may be narrational rather than a consciously heard memory."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV03",
    "CX-V-REC-AV07",
    "CX-V-REC-AV10"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0104"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0075-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0075-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5367000,
    "end": 5426001
  },
  "source_interval": {
    "start": "01:29:27.000",
    "end": "01:30:26.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-004474/5384.337s",
    "Original PGS1468/1470/1479"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5367000,5426001) ms; RAW-004474/5384.337s; Original PGS1468/1470/1479",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Winner fist and exposed emotion",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0006-V",
    "RTTT-BD-CX-OBS0023-V",
    "RTTT-BD-CX-OBS0036-V",
    "RTTT-BD-CX-OBS0048-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Narita raises a fist in sky/confetti, then covers face and bows toward the stand in later samples.",
  "material_difference_from_prior_instance": "Opening victory address returns after losses and ordinary care; crying coexists with winning. No owed-win mechanism is claimed.",
  "shot_frame_cue_audio_refs": [
    "RAW-004474/5384.337s",
    "Original PGS1468/1470/1479"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS1468/1470/1479"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Narita raises a fist in sky/confetti, then covers face and bows toward the stand in later samples.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0002",
    "RTTT-BD-CX-CLM0006",
    "RTTT-BD-CX-CLM0007",
    "RTTT-BD-CX-CLM0018"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Conventional cathartic final victory remains a strong explanation; performance timing is uninspected."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV02",
    "CX-V-REC-AV04",
    "CX-V-REC-AV09"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0105",
    "RTTT-BD-CX-OBS0106"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0077-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0077-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5460000,
    "end": 5485001
  },
  "source_interval": {
    "start": "01:31:00.000",
    "end": "01:31:25.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "Sheet155; CX-V frozen OBS0077-V",
    "PGS1494 food referent /1498/1500/1503 verified by principal"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5460000,5485001) ms; Sheet155; CX-V frozen OBS0077-V; PGS1494 food referent /1498/1500/1503 verified by principal",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Public photograph and eating spectators",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0017-V",
    "RTTT-BD-CX-OBS0039-V",
    "RTTT-BD-CX-OBS0050-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Doto/two eating spectators and Karen's finger frame precede three leads grouped with Narita between them.",
  "material_difference_from_prior_instance": "Failed earlier photo invitation has a public image-making continuation, not necessarily a completed private repair. PGS1494's still-this-much refers to food cutaway, not future wins/calendar.",
  "shot_frame_cue_audio_refs": [
    "Sheet155; CX-V frozen OBS0077-V",
    "PGS1494 food referent /1498/1500/1503 verified by principal"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "PGS1494 food referent /1498/1500/1503 verified by principal"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Doto/two eating spectators and Karen's finger frame precede three leads grouped with Narita between them.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0012",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Photo grouping can be publicity and friendly documentation without certifying universal reconciliation."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV04",
    "CX-V-REC-AV05"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0107"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0078-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0078-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5495000,
    "end": 5567001
  },
  "source_interval": {
    "start": "01:31:35.000",
    "end": "01:32:47.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-004543/5499.869s",
    "RAW-004545/5502s",
    "RAW-004605/5558s",
    "RAW-004610/5564s",
    "Original PGS1510/1517/1518"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5495000,5567001) ms; RAW-004543/5499.869s; RAW-004545/5502s; RAW-004605/5558s; RAW-004610/5564s; Original PGS1510/1517/1518",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Individual support objects and shared fists",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0012-V",
    "RTTT-BD-CX-OBS0029-V",
    "RTTT-BD-CX-OBS0031-V",
    "RTTT-BD-CX-OBS0034-V",
    "RTTT-BD-CX-OBS0036-V",
    "RTTT-BD-CX-OBS0048-V",
    "RTTT-BD-CX-OBS0061-V",
    "RTTT-BD-CX-OBS0072-V",
    "RTTT-BD-CX-OBS0075-V",
    "RTTT-BD-CX-OBS0077-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Named backstage baskets retain banner/charms, towel/cocoa/energy bottle and water; Opera O extends a fist and trio fists join at centre in sampled overhead/close views.",
  "material_difference_from_prior_instance": "Shared contact now accompanies beginning/future not-losing claims; individual support networks remain. It does not dissolve competitive difference.",
  "shot_frame_cue_audio_refs": [
    "RAW-004543/5499.869s",
    "RAW-004545/5502s",
    "RAW-004605/5558s",
    "RAW-004610/5564s",
    "Original PGS1510/1517/1518"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Original PGS1510/1517/1518"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Named backstage baskets retain banner/charms, towel/cocoa/energy bottle and water; Opera O extends a fist and trio fists join at centre in sampled overhead/close views.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Conventional team-up sendoff partly explains fists; exact rhythmic payoff, who initiates at which instant, and audio remain unverified."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV05",
    "CX-V-REC-AV08",
    "CX-V-REC-AV10"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0108",
    "RTTT-BD-CX-OBS0109"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0080-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0080-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5571000,
    "end": 5636001
  },
  "source_interval": {
    "start": "01:32:51.000",
    "end": "01:33:56.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "CX-V frozen OBS0080-V; sheet158 onward",
    "Music-marked PGS1524 onward is printed text only"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5571000,5636001) ms; CX-V frozen OBS0080-V; sheet158 onward; Music-marked PGS1524 onward is printed text only",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Curtain and public threshold",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0020-V",
    "RTTT-BD-CX-OBS0025-V",
    "RTTT-BD-CX-OBS0032-V",
    "RTTT-BD-CX-OBS0055-V",
    "RTTT-BD-CX-OBS0064-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Bright curtain/opening gives way in sampled order to dark foreground bodies and lit stage/crowd; hands/shoes recur.",
  "material_difference_from_prior_instance": "A threshold pattern extends outside racing; no camera travel or sound bridge is established.",
  "shot_frame_cue_audio_refs": [
    "CX-V frozen OBS0080-V; sheet158 onward",
    "Music-marked PGS1524 onward is printed text only"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Music-marked PGS1524 onward is printed text only"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Bright curtain/opening gives way in sampled order to dark foreground bodies and lit stage/crowd; hands/shoes recur.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0017"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Ordinary stage access/lighting and promotional performance grammar can explain the arrangement."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV08",
    "CX-V-REC-AV09",
    "CX-V-REC-AV12"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0109",
    "RTTT-BD-CX-OBS0110",
    "RTTT-BD-CX-OBS0111"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0081-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0081-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5636000,
    "end": 5685431
  },
  "source_interval": {
    "start": "01:33:56.000",
    "end": "01:34:45.431"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-004728/5648.745s",
    "RAW-004740/5660.530s",
    "RAW-004762/5685.430s",
    "Principal checked lyric PGS1527/1530/1531/1533/1539; no line-singer binding"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5636000,5685431) ms; RAW-004728/5648.745s; RAW-004740/5660.530s; RAW-004762/5685.430s; Principal checked lyric PGS1527/1530/1531/1533/1539; no line-singer binding",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Manufactured stars and differentiated public performers",
  "prior_observation_ids": [
    "RTTT-BD-CX-OBS0007-V",
    "RTTT-BD-CX-OBS0027-V",
    "RTTT-BD-CX-OBS0028-V",
    "RTTT-BD-CX-OBS0051-V",
    "RTTT-BD-CX-OBS0073-V",
    "RTTT-BD-CX-OBS0078-V",
    "RTTT-BD-CX-OBS0080-V"
  ],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Three distinctive costumes/faces/hand poses occupy an aligned full-body star-field stage and broad audience. Principal notes winner-centred spatial emphasis; image equality is not claimed.",
  "material_difference_from_prior_instance": "Stars broaden into manufactured public imagery. Joint performance retains individual and winner-centred asymmetry; not a fourth race or a declaration of equal results.",
  "shot_frame_cue_audio_refs": [
    "RAW-004728/5648.745s",
    "RAW-004740/5660.530s",
    "RAW-004762/5685.430s",
    "Principal checked lyric PGS1527/1530/1531/1533/1539; no line-singer binding"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [
    "Principal checked lyric PGS1527/1530/1531/1533/1539; no line-singer binding"
  ],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Three distinctive costumes/faces/hand poses occupy an aligned full-body star-field stage and broad audience. Principal notes winner-centred spatial emphasis; image equality is not claimed.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0017",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "alternative_formal_or_narrative_explanations": [
    "Promotional idol-stage address and stylized bodily presentation are substantial rival/formal explanations; these require continuous AV to assess fully."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV08",
    "CX-V-REC-AV09",
    "CX-V-REC-AV12"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0109",
    "RTTT-BD-CX-OBS0110",
    "RTTT-BD-CX-OBS0111"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

## RTTT-BD-CX-OBS0082-V

```json
{
  "observation_id": "RTTT-BD-CX-OBS0082-V",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "contributor_and_contribution_ref": "CX-V immutable notes/contribution; new internal reconciliation addendum",
  "observation_freeze_ref": "CX-V UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze (83); CX-P ../05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json SHA25685235fc1dd4cc20e4b6173589124810a594f4a858ee63d8dd768167580ea45e9 binds17 captures",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "japanese_language_witness_ref": "Original PGS dispatch ordinal; checked status per cited frozen record or explicit post-exposure check. Other OCR MACHINE_OCR_UNVERIFIED.",
  "source_interval_ms": {
    "start": 5690000,
    "end": 5942431
  },
  "source_interval": {
    "start": "01:34:50.000",
    "end": "01:39:02.431"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "cue_or_frame_ref": [
    "RAW-004791/5739.675s",
    "RAW-004859/5864.650s",
    "RAW-004891/5936.345s",
    "RAW-004893/5942.430s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams0/1/2; [5690000,5942431) ms; RAW-004791/5739.675s; RAW-004859/5864.650s; RAW-004891/5936.345s; RAW-004893/5942.430s",
  "inspection_coverage_ref": "CX-V full chronological170-sheet/3390-tile route; diagnostic native frames as referenced; no continuous AV/audio. Entry intervals are navigation envelopes, not exact cuts.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_TEXT_IF_CHECKED",
    "INTERPRETATION_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "channel_tags": [
    "COMPOSITION",
    "IMAGERY"
  ],
  "motif_group_label": "Credit typography and sampled closure",
  "prior_observation_ids": [],
  "visible_or_audible_recurrence": "VISIBLE ONLY. Credits on black continue to Cygames and copyright/rating mark in retained stills; no sampled everyday tableau is present.",
  "material_difference_from_prior_instance": "Original CX-V coverage stops at5942.430s; four new post-exposure tail PNG checks are in the addendum, not retroactively in this frozen observation.",
  "shot_frame_cue_audio_refs": [
    "RAW-004791/5739.675s",
    "RAW-004859/5864.650s",
    "RAW-004891/5936.345s",
    "RAW-004893/5942.430s"
  ],
  "inspection_lane_and_capability_receipt": "STILL_PICTURE_PLUS_JAPANESE_TEXT; see immutable CX-V contribution coverage. Audio:UNOBSERVED; sync:UNOBSERVED. Source stream selected is not perception.",
  "effective_visual_sampling_rate": "Irregular retained requested coordinates; max selected gap8.258s;171 gaps>5s,none>10s; no continuous rate certified. Diagnostic JPEG at native1920x1080.",
  "timing_measurement_and_uncertainty": "No shot duration/cut/gesture/gait measured. Retained timestamps are requested/CFR nominal; additive original-PTS map ordinal provenance only, approx±21ms declared; no JPEG pixel equivalence.",
  "text_witness_for_wording_or_lyrics": [],
  "speaker_singer_attribution_basis": "Printed attribution only when original PGS checked; no heard voice/singer identity. Camera focus/open mouth cannot bind singer.",
  "observed_detail": "Credits on black continue to Cygames and copyright/rating mark in retained stills; no sampled everyday tableau is present.",
  "claim_ids_for_function_or_meaning": [
    "RTTT-BD-CX-CLM0017"
  ],
  "alternative_formal_or_narrative_explanations": [
    "A conventional credit roll is sufficient; song-marked caption continuation does not establish audible continuity or final silence."
  ],
  "channel_gaps_and_required_followup": [
    "CX-V-REC-AV08",
    "CX-V-REC-AV11"
  ],
  "post_exposure_principal_links": [
    "RTTT-BD-CX-OBS0112"
  ],
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "record_state": "DRAFT"
}
```

# Required temporal, audio, music and synchronized checks

These twelve queue records remain unresolved. They consolidate and sharpen the original eleven required queues; tail pictures improve discrete coverage only. Questions do not presuppose any particular answer.

```json
[
  {
    "queue_id": "CX-V-REC-AV01",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:00:58.000",
        "00:02:28.000"
      ],
      [
        "00:20:33.691",
        "00:23:15.687"
      ],
      [
        "00:41:55.000",
        "00:46:14.001"
      ],
      [
        "01:07:29.000",
        "01:09:59.888"
      ],
      [
        "01:22:18.767",
        "01:29:26.696"
      ]
    ],
    "channel": "MOTION / RACING",
    "resolution_question": "Inspect continuous race geography and runner identity before asserting passes, actual obstruction, gait/speed, acceleration, route or final margins. Compare PGS tactical/position reports with visible execution; preserve commentary uncertainty and all other runners.",
    "closure_condition": "Verified continuous source-bound visual route with effective frame rate and uncertainties; targeted higher-rate inspection where needed.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV02",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:21:20.000",
        "00:23:16.000"
      ],
      [
        "00:44:40.000",
        "00:46:14.000"
      ],
      [
        "01:25:00.000",
        "01:29:26.000"
      ]
    ],
    "channel": "SHOT / TEMPORAL FORM",
    "resolution_question": "Measure cuts, reprise placement, frame/animation treatment and durations of faces/hands/drops/near-white fields. Test subjective expansion against ordinary climax editing; never equate sampled change with camera motion.",
    "closure_condition": "Measured source clock shot boundaries with uncertainty, exact source binding and adequate visual rate.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV03",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:30:10.000",
        "00:34:32.000"
      ],
      [
        "00:45:30.000",
        "00:49:08.000"
      ],
      [
        "01:06:12.000",
        "01:07:24.000"
      ],
      [
        "01:26:14.000",
        "01:28:08.000"
      ]
    ],
    "channel": "VOICE / FOCALIZATION",
    "resolution_question": "Determine what voices are actually heard in absent-other encounters/reprises, reuse vs new performance and spatial treatment. Printed sister label does not establish audible identity or objective spirit status.",
    "closure_condition": "Qualified source-audio listening plus synchronized AV for image attachment; no actor recognition alone.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV04",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:50:53.000",
        "00:56:20.000"
      ],
      [
        "00:58:24.000",
        "01:03:33.000"
      ],
      [
        "01:15:00.000",
        "01:18:50.000"
      ]
    ],
    "channel": "VOICE / SOCIAL EXCHANGE",
    "resolution_question": "Inspect pause/overlap/breath/delivery at leisure refusal, phone/photograph, banner, shore disclosure and courtyard boundary. Does delivery complicate offered care or persistence? No calm/harsh/trembling voice inferred from mouth designs.",
    "closure_condition": "Qualified audio perception; synchronized video for interaction timing, exact intervals and uncertainty.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV05",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:13:33.000",
        "00:16:25.000"
      ],
      [
        "00:28:16.000",
        "00:29:37.000"
      ],
      [
        "00:57:08.000",
        "00:58:20.000"
      ],
      [
        "01:12:00.000",
        "01:14:56.000"
      ],
      [
        "01:20:29.000",
        "01:21:43.000"
      ],
      [
        "01:31:00.000",
        "01:32:47.000"
      ]
    ],
    "channel": "VOICE / COMIC PERFORMANCE",
    "resolution_question": "Test Opera O theatrical pose, fatigue/rest concern, canteen affirmation, soda mishap, serious rival advice and fists. Specify timing/sound of shifts; do not invent a sound bridge, comic beat or unconfessed fragility.",
    "closure_condition": "Source-bound qualified listening and synchronized continuous picture.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV06",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:25:25.000",
        "00:27:42.000"
      ],
      [
        "01:09:37.000",
        "01:11:15.000"
      ],
      [
        "01:14:37.000",
        "01:14:56.000"
      ],
      [
        "01:19:43.000",
        "01:20:25.000"
      ]
    ],
    "channel": "TACTIC / DISCLOSURE ORDER",
    "resolution_question": "Verify primary wording of late-speed vs long-spurt proposal and precise office ellipsis/later return. A tactic preventing rival strengths does not automatically imply injury intent.",
    "closure_condition": "Original PGS plus synchronized continuous picture/dialogue for disclosure timing; no ASR-only delivery claim.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV07",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:02:28.000",
        "00:04:04.000"
      ],
      [
        "00:30:10.000",
        "00:34:32.000"
      ],
      [
        "00:39:28.000",
        "00:39:47.000"
      ],
      [
        "01:03:30.000",
        "01:06:10.000"
      ],
      [
        "01:15:00.000",
        "01:18:50.000"
      ],
      [
        "01:26:14.000",
        "01:28:08.000"
      ]
    ],
    "channel": "MUSIC / RECURRENCE",
    "resolution_question": "Test whether any actual musical material recurs/transforms across night/stars/reflection, support and final encounter. Record audible features/onsets/offsets and negative cases. No remembered cue, instrument, silence or title supplied.",
    "closure_condition": "Qualified audio with interval provenance; synchronized AV for relation to images; identical motif/recording claims require comparison.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV08",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:02:28.000",
        "00:04:04.000"
      ],
      [
        "01:05:50.000",
        "01:06:10.000"
      ],
      [
        "01:31:35.000",
        "01:39:08.485"
      ]
    ],
    "channel": "MUSIC / VOCAL / CREDITS",
    "resolution_question": "Establish what is heard through backstage, stage and credits; solo/alternation/unison/harmony, actual line singers, repetition or change and entry/exit. Printed lyrics, furigana, credits and open mouths are insufficient.",
    "closure_condition": "Qualified listening plus source-synchronized picture and corroboration for singer identity. No audio API call authorized here.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV09",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:17:50.000",
        "00:20:40.000"
      ],
      [
        "00:39:47.000",
        "00:41:55.000"
      ],
      [
        "01:18:55.000",
        "01:22:19.000"
      ],
      [
        "01:32:51.000",
        "01:34:45.431"
      ]
    ],
    "channel": "ENVIRONMENT / COMMENTARY / SYNC",
    "resolution_question": "Inspect distribution of crowd, announcer, breath/footsteps, environment and music across public/private thresholds. Test any actual bridge or quiet; distinguish low energy, perceived quiet and literal absence.",
    "closure_condition": "Verified source audio and synchronized continuous AV; energy measurements alone do not identify sources.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV10",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "00:07:50.000",
        "00:08:10.000"
      ],
      [
        "00:38:30.000",
        "00:38:57.000"
      ],
      [
        "01:16:30.000",
        "01:18:45.000"
      ],
      [
        "01:26:40.000",
        "01:28:08.000"
      ],
      [
        "01:31:35.000",
        "01:32:47.000"
      ]
    ],
    "channel": "GESTURE / SYNC",
    "resolution_question": "Measure contact/release/withholding at original clasp, three-way offer, courtyard hands, sister palms and fists. Test whether picture/sound produces a repeated rhythmic payoff; determine practical gesture sequence without inferring consent from contact.",
    "closure_condition": "Source-synchronized AV and targeted adequate-rate gesture inspection; measured event times with uncertainty.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV11",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "01:39:02.430",
        "01:39:08.485"
      ]
    ],
    "channel": "TAIL / CONTINUITY",
    "resolution_question": "Four post-exposure tail PNGs show legal card at5943.020/5945.022, dimmer legal card5947.024, black-looking final5948.442. Inspect intervals between them and actual sound before claiming continuous absence of further image/sound.",
    "closure_condition": "Continuous source-bound visual/audio route. Technical extent quantization is not precise perceived fade/silence duration.",
    "observed_result": "NONE; task is a question, not a positive finding."
  },
  {
    "queue_id": "CX-V-REC-AV12",
    "status": "REQUIRED_UNRESOLVED",
    "intervals_source_time": [
      [
        "01:32:51.000",
        "01:34:45.431"
      ]
    ],
    "channel": "PERFORMANCE / ADDRESS / COLOR",
    "resolution_question": "Assess performer/crowd address, winner-centred staging, bodily emphasis and actual animation/music synchronization. Test promotional stage grammar alongside relational closure. Any decisive color argument needs verified transform/direct-source confirmation.",
    "closure_condition": "Adequate continuous AV with qualified listening; bounded image transform and display assumptions. No exact hue/color-grade claim from original JPEGs.",
    "observed_result": "NONE; task is a question, not a positive finding."
  }
]
```
