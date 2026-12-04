---
title: ROAD TO THE TOP Race and Competition Ledger
artifact_id: UM_RTTT_RACE_COMPETITION_LEDGER_CX
artifact_type: race_competition_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: codex
team_namespace: CX
schema_only: false
version: "1.1"
status: draft_noncurrent
scope: Depicted competition, audiovisual staging and separately sourced historical comparison
source_boundary: "Blu-ray theatrical film only; independent team readings remain noncurrent; zero canonical narrative records"
created: 2026-12-04
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: false
---

# Race and competition ledger

This ledger asks how a competition is staged and experienced, and how it affects particular characters. **Team-local competition depictions: 7. Historical context facts allocated: 0.** Five principal race sequences and two brief memory/media depictions have separate source bindings below. Read alongside the [AV ledger](UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md) and [method](../../../00_Method/UM_RTTT_ANALYTICAL_METHOD.md).


## Team-local initialization

This is the Codex team's populated noncurrent working ledger, derived from the shared canonical ledger of the same responsibility. Working projections are populated below from independently frozen source readings and attributed later reconciliation. No canonical acceptance is claimed. The shared [canonical schema](../../../03_Ledgers/UM_RTTT_RACE_COMPETITION_LEDGER.md) retains its own empty accepted state.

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

## Depicted-race schema

Allocate `RTTT-BD-CX-RACE01` or `RTTT-BD-GM-RACE01` for an actual inspected film depiction; do not allocate an ID from an external race list. A repeated or remembered depiction links the original race ID and retains its own observed source interval. The following is an **unallocated template**.

```yaml
race_id: TEMPLATE_UNALLOCATED
source_unit: RTTT_FILM_BD
sequence_checkpoint_ids: []
source_id: TEMPLATE_MANIFEST_ID
edition: TEMPLATE
source_interval: {start: TEMPLATE, end: TEMPLATE}
diegetic_race_name_and_text_witness: TEMPLATE_OR_UNNAMED
depiction_mode: TEMPLATE_PRESENT_MEMORY_REPORT_MONTAGE_UNCERTAIN
participants_identified_in_source: []
participant_identity_uncertainties: []
pre_race_stakes_by_character: TEMPLATE_WITH_CS_AND_CLM_REFS
scene_and_observation_ids: []
staging_phase_refs: []
depicted_result_and_witness: TEMPLATE_OR_NOT_ESTABLISHED
aftermath_and_character_state_refs: []
historical_context_ids: []
adaptation_claim_ids: []
independent_contribution_and_review_refs: []
record_state: DRAFT
```

## Phase capture

Within each race, add a phase row for analytically consequential changes. Phases follow observed action rather than a predetermined start/middle/finish formula. Source intervals and observation IDs are mandatory; every interpretation uses a claim ID.

| Field | Capture responsibility |
|---|---|
| Spatial staging | Runner positions, depth, lateral relations, visibility and what establishes identity; leave unseen positions unknown |
| Pace and movement | Perceived acceleration/deceleration, gait and camera trajectory only through an adequate continuous route; separate an editorial impression from physical measurement |
| Camera and composition | Angle, framing, scale, objective/subjective viewpoint cues and their uncertainty |
| Shot/edit timing | Shot IDs, boundaries, measured durations, cuts and transitions; distinguish measured time from perceived rhythm |
| Body and expression | Animation, gaze, effort, strain or other visible details; emotional meaning remains an interpretation |
| Audio layers | Breathing/exertion, voice, footsteps/environment, crowd and commentary, with track/channel and inspected-route references |
| Music and silence | Cue entry/exit, development, energy change, relative silence and relation to image or dialogue, with timing evidence |
| Emotional and competitive stakes | Which character's stakes are expressed, inferred or withheld; rivalry/support/disclosure changes linked to CS/RS/CLM IDs |
| Perceptual effect | The argued viewer experience and why, including an alternative explanation and limits |

A finishing position alone does not explain the dramatic construction of a race. Do not infer unseen athletic mechanics from a cut, treat simulated camera movement as physical camera metadata, or treat commentary as omniscient narration without examining its status. A crowd reaction must be observed before its meaning is inferred.

## Historical-context schema

Allocate team-local `RTTT-BD-CX-CTX0001` or `RTTT-BD-GM-CTX0001` only for an externally verified fact. The present film reading does not authorize historical source acquisition; preserve this schema for separately authorized optional context. Prefer JRA records and other authoritative race archives, with original Japanese naming and date. Store history separately from fictional characterization. The template below contains no race result.

```yaml
context_id: TEMPLATE_UNALLOCATED
epistemic_state: EXTERNAL_CONTEXTUAL_FACT
historical_subject_and_date: TEMPLATE
fact: TEMPLATE_PRECISE_BOUNDED
authoritative_reference: TEMPLATE_URL_RECORD_IDENTIFIER
retrieval_date: TEMPLATE
reference_locator: TEMPLATE_TABLE_RACE_OR_SECTION
translation_or_name_variants: []
uncertainty_or_conflicting_records: []
related_depicted_race_ids: []
anime_observation_ids: []
adaptation_claim_ids: []
```

For a later historical-adaptation claim, compare the external fact with separately observed anime evidence: what is preserved, omitted, rearranged, personified or transformed, and what remains uncertain. An apparent parallel does not prove authorial intention. Never backfill an anime winner, participant, date, emotion or relationship from a historical result.

## Revision and acceptance

Keep depicted-race facts, performance observations and adaptation interpretations distinct. A new source edition receives a new source binding; the film account never overwrites historical episodic provenance, and no edition comparison is authorized by this ledger. Correct a misidentified runner or mistaken locator with a dated revision preserving the old record and review affected state and claim links. Record `DRAFT`, `ACCEPTED`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`, with independent reviewer and integrator dispositions in the film transaction record. All accepted race interpretations require the actual inspected channel; no sampled still set certifies motion, performance or musical timing.

## Working race and context records

Seven bounded working competition records follow. Historical context remains unadmitted.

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


# Proposed race and competition records

This NEW contribution proposes seven inspected competitions in encounter order for integrator review. It does not edit or replace the initialized mutable ledger. Proposed IDs are reserved only in this draft pending integrator collision check and adoption. Historical/adaptation records allocated: zero. No external source was used. Full primary observations stay in the immutable CX-V notes; principal additions are explicitly post-exposure. Read the accompanying internal reconciliation addendum for proposed claim definitions and dispositions.

No canonical CS/RS/scene IDs are fabricated. Frozen observation links supply state evidence until the integrator maps them. Empty checkpoint arrays mean that no integrator checkpoint IDs were allocated here, not absent chronological inspection. Each record carries the complete source envelope; phase subrecords inherit its source identity/streams/clock/coverage and carry their own half-open navigation intervals and frozen observation links. All starts/ends are navigation bounds, not measured cuts. Printed race reports and source results are separated from independently unseen motor execution. The AV queue is defined in the proposed AV ledger.

## RTTT-BD-CX-RACE01

```json
{
  "race_id": "RTTT-BD-CX-RACE01",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "sequence_checkpoint_note": "No integrator checkpoint IDs allocated here; CX-V original capture labels and frozen OBS references preserve the actual source horizons.",
  "contributor_and_contribution_ref": "CX-V; UM_RTTT_CX_V_FORM_RACING_CONTRIBUTION.md; post-exposure UM_RTTT_CX_V_INTERNAL_RECONCILIATION_ADDENDUM.md",
  "observation_freeze_ref": "UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze; CX-P 05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json (17 capture bindings)",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "selected_streams_limit": "Audio stream selected as identity metadata only; no audio perception.",
  "japanese_language_witness_ref": "Original Japanese PGS 2, neutral dispatch cue ordinal; checked crops identified below; literal OCR remains MACHINE_OCR_UNVERIFIED otherwise.",
  "source_interval_ms": {
    "start": 58000,
    "end": 148000
  },
  "source_interval": {
    "start": "00:00:58.000",
    "end": "00:02:28.000"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "interval_status": "Half-open navigation envelope, NOT measured shot/race boundary.",
  "cue_or_frame_ref": [
    "PGS14 at 72.906s; PGS31/32 result",
    "RAW-000092/111.737s; RAW-000100/120.370s; RAW-000110/133.759s; RAW-000118/143.518s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams 0/1/2; [58000,148000) ms; PGS14 at 72.906s; PGS31/32 result; RAW-000092/111.737s; RAW-000100/120.370s; RAW-000110/133.759s; RAW-000118/143.518s",
  "inspection_coverage_ref": "CX-V frozen full 170-sheet/3390-tile chronological sampled-picture route, 137 diagnostic JPEG views, 1664 literal OCR cues, 58 original PGS checks; new reconciliation checks separately logged. Not continuous AV. CX-P cited findings are post-freeze corroboration/addition.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_STATEMENT",
    "INTERPRETATION_SEPARATELY_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "contributor_proposed_disposition": "ADOPT_WITH_CHANNEL_AND_EXPOSURE_QUALIFICATIONS",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "edition": "Supplied continuous Blu-ray theatrical feature only",
  "diegetic_race_name_and_text_witness": "Yayoi Sho; original PGS14, checked retrospectively in original CX-V V19.",
  "depiction_mode": "PRESENT_RACE; opening exposition precedes it",
  "participants_identified_in_source": [
    "Narita Top Road",
    "Admire Vega"
  ],
  "participant_identity_uncertainties": [
    "Other field members not catalogued by identity; do not infer Opera O participation from lead status."
  ],
  "pre_race_stakes_by_character": {
    "Narita": {
      "state_description": "Expectation-answering ambition; later original PGS checks and CX-P OBS0003 support wording. Full later support crisis not known at this horizon.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0003-V",
        "RTTT-BD-CX-OBS0004-V",
        "RTTT-BD-CX-OBS0005-V",
        "RTTT-BD-CX-OBS0006-V",
        "RTTT-BD-CX-OBS0083-V",
        "RTTT-BD-CX-OBS0002",
        "RTTT-BD-CX-OBS0003",
        "RTTT-BD-CX-OBS0004",
        "RTTT-BD-CX-OBS0005",
        "RTTT-BD-CX-OBS0006",
        "RTTT-BD-CX-OBS0007",
        "RTTT-BD-CX-OBS0008"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0002",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0005"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0001-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "Vega": {
      "state_description": "For-that-child obligation appears as printed private stake (CX-P OBS0004); referent is not established at first exposure.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0003-V",
        "RTTT-BD-CX-OBS0004-V",
        "RTTT-BD-CX-OBS0005-V",
        "RTTT-BD-CX-OBS0006-V",
        "RTTT-BD-CX-OBS0083-V",
        "RTTT-BD-CX-OBS0002",
        "RTTT-BD-CX-OBS0003",
        "RTTT-BD-CX-OBS0004",
        "RTTT-BD-CX-OBS0005",
        "RTTT-BD-CX-OBS0006",
        "RTTT-BD-CX-OBS0007",
        "RTTT-BD-CX-OBS0008"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0002",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0005"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0002-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    }
  },
  "scene_and_observation_ids": [
    "RTTT-BD-CX-OBS0003-V",
    "RTTT-BD-CX-OBS0004-V",
    "RTTT-BD-CX-OBS0005-V",
    "RTTT-BD-CX-OBS0006-V",
    "RTTT-BD-CX-OBS0083-V",
    "RTTT-BD-CX-OBS0002",
    "RTTT-BD-CX-OBS0003",
    "RTTT-BD-CX-OBS0004",
    "RTTT-BD-CX-OBS0005",
    "RTTT-BD-CX-OBS0006",
    "RTTT-BD-CX-OBS0007",
    "RTTT-BD-CX-OBS0008"
  ],
  "staging_phase_refs": [
    {
      "phase_label": "Institutional field and differentiated bodies",
      "source_interval_ms": {
        "start": 58000,
        "end": 121000
      },
      "source_interval": {
        "start": "00:00:58.000",
        "end": "00:02:01.000"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0003-V",
        "RTTT-BD-CX-OBS0004-V",
        "RTTT-BD-CX-OBS0005-V"
      ],
      "spatial_staging_and_composition": "Turf/rails/stand, isolated lead faces and near-body views; Narita in a forward finish composition at RAW-000100.",
      "body_and_expression": "Effort and posture are pictured; exact athletic mechanics remain open.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "PGS14 names race; PGS31/32 confirms winner.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "A public result begins an account that subsequently makes winning insufficient to settle personal obligation.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0002"
        ],
        "alternative_explanations": [
          "Standard sports opening establishes lead competence; later support argument is retrospective, not available to a first-time character."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    },
    {
      "phase_label": "Winner and rival receive different aftermath space",
      "source_interval_ms": {
        "start": 121000,
        "end": 148000
      },
      "source_interval": {
        "start": "00:02:01.000",
        "end": "00:02:28.000"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0006-V"
      ],
      "spatial_staging_and_composition": "Narita raised-arm/bent hands-on-knees views; Vega separated by a near foreground body at RAW-000118.",
      "body_and_expression": "Postures distinguish recipients of the same public event.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "Narita winner by original PGS31/32.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "Opening success prevents a simple never-won-to-first-win synopsis.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0002"
        ],
        "alternative_explanations": [
          "Conventional victory/defeat coverage also explains the contrast; no emotional state follows from posture alone."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    }
  ],
  "depicted_result_and_witness": {
    "winner": "Narita Top Road",
    "witness": "Original PGS31/32 checked in CX-V original freeze; CX-P corroborates.",
    "other_finishing_positions": "NOT ENTERED; no historical backfill."
  },
  "aftermath_and_character_state_refs": [
    {
      "interval_ms": [
        121000,
        148000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0006-V"
      ],
      "state": "Winner's public address and rival's separated placement; proposed CLM0001-V. No new CS IDs allocated."
    }
  ],
  "historical_context_ids": [],
  "adaptation_claim_ids": [],
  "independent_contribution_and_review_refs": [
    "CX-V original contribution: Public competition and ordinary conduct / race table",
    "CX-P capture0001",
    "New reconciliation addendum D01/D02"
  ],
  "record_state": "DRAFT",
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md"
}
```

## RTTT-BD-CX-RACE02

```json
{
  "race_id": "RTTT-BD-CX-RACE02",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "sequence_checkpoint_note": "No integrator checkpoint IDs allocated here; CX-V original capture labels and frozen OBS references preserve the actual source horizons.",
  "contributor_and_contribution_ref": "CX-V; UM_RTTT_CX_V_FORM_RACING_CONTRIBUTION.md; post-exposure UM_RTTT_CX_V_INTERNAL_RECONCILIATION_ADDENDUM.md",
  "observation_freeze_ref": "UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze; CX-P 05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json (17 capture bindings)",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "selected_streams_limit": "Audio stream selected as identity metadata only; no audio perception.",
  "japanese_language_witness_ref": "Original Japanese PGS 2, neutral dispatch cue ordinal; checked crops identified below; literal OCR remains MACHINE_OCR_UNVERIFIED otherwise.",
  "source_interval_ms": {
    "start": 572906,
    "end": 621247
  },
  "source_interval": {
    "start": "00:09:32.906",
    "end": "00:10:21.247"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "interval_status": "Half-open navigation envelope, NOT measured shot/race boundary.",
  "cue_or_frame_ref": [
    "CX-P OBS0019 primary-text race-memory capture",
    "CX-V sheets018–021; RAW-000478/542.625s; RAW-000538/638.346s contextual memory enclosure"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams 0/1/2; [572906,621247) ms; CX-P OBS0019 primary-text race-memory capture; CX-V sheets018–021; RAW-000478/542.625s; RAW-000538/638.346s contextual memory enclosure",
  "inspection_coverage_ref": "CX-V frozen full 170-sheet/3390-tile chronological sampled-picture route, 137 diagnostic JPEG views, 1664 literal OCR cues, 58 original PGS checks; new reconciliation checks separately logged. Not continuous AV. CX-P cited findings are post-freeze corroboration/addition.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_STATEMENT",
    "INTERPRETATION_SEPARATELY_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "contributor_proposed_disposition": "ADOPT_WITH_CHANNEL_AND_EXPOSURE_QUALIFICATIONS",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "edition": "Same supplied theatrical witness",
  "diegetic_race_name_and_text_witness": "UNNAMED smaller earlier competition; no official event identity entered.",
  "depiction_mode": "MEMORY embedded between present trainer/laptop views",
  "participants_identified_in_source": [
    "Younger Narita Top Road"
  ],
  "participant_identity_uncertainties": [
    "Children/other runners and adult observers not exhaustively identified; no inferred dates or ages."
  ],
  "pre_race_stakes_by_character": {
    "Narita": {
      "state_description": "Local running competence and recruitment/recognition become relevant in surrounding memory, not a later title-result forecast.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0013-V",
        "RTTT-BD-CX-OBS0014-V",
        "RTTT-BD-CX-OBS0018",
        "RTTT-BD-CX-OBS0019",
        "RTTT-BD-CX-OBS0020"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0003",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0015"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0007-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "trainer": {
      "state_description": "Earlier observation of Narita and subsequent recruitment; profession/name only to extent established by source, no historical comparison.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0013-V",
        "RTTT-BD-CX-OBS0014-V",
        "RTTT-BD-CX-OBS0018",
        "RTTT-BD-CX-OBS0019",
        "RTTT-BD-CX-OBS0020"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0003",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0015"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0006-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    }
  },
  "scene_and_observation_ids": [
    "RTTT-BD-CX-OBS0013-V",
    "RTTT-BD-CX-OBS0014-V",
    "RTTT-BD-CX-OBS0018",
    "RTTT-BD-CX-OBS0019",
    "RTTT-BD-CX-OBS0020"
  ],
  "staging_phase_refs": [
    {
      "phase_label": "Local race within trainer-origin recollection",
      "source_interval_ms": {
        "start": 572906,
        "end": 621247
      },
      "source_interval": {
        "start": "00:09:32.906",
        "end": "00:10:21.247"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0014-V",
        "RTTT-BD-CX-OBS0019"
      ],
      "spatial_staging_and_composition": "Smaller dirt facility, children/adults by rail; sampled raised arm after race. The foreground-sole view at 542.625s belongs to the wider memory envelope, not this narrower race phase.",
      "body_and_expression": "Younger Narita's pictured competence/public response; no measured gait or age.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "CX-P OBS0019 reports source-text Narita win, independently after CX-V freeze; CX-V recorded smaller race and raised arm without this precise result verification.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "Support and observation have a local prehistory outside the major stadium.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0003",
          "RTTT-BD-CX-CLM0004",
          "RTTT-BD-CX-CLM0015"
        ],
        "alternative_explanations": [
          "A conventional recruitment origin also explains the sequence; exact causal claims about innate talent are an adult character's assessment."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    }
  ],
  "depicted_result_and_witness": {
    "winner": "Narita Top Road",
    "witness": "POST-EXPOSURE ADOPTION from CX-P OBS0019, capture0003. CX-V original OBS0014 independently establishes pictured memory race and raised arm, not independently checked result text.",
    "other_finishing_positions": "NOT ESTABLISHED"
  },
  "aftermath_and_character_state_refs": [
    {
      "interval_ms": [
        621247,
        714000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0014-V",
        "RTTT-BD-CX-OBS0020"
      ],
      "state": "Recruitment/shoulder contact and return to present laptop; later history not known at memory horizon."
    }
  ],
  "historical_context_ids": [],
  "adaptation_claim_ids": [],
  "independent_contribution_and_review_refs": [
    "CX-V OBS0013/0014; contribution ordinary conduct",
    "CX-P capture0003",
    "New addendum D03"
  ],
  "record_state": "DRAFT",
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md"
}
```

## RTTT-BD-CX-RACE03

```json
{
  "race_id": "RTTT-BD-CX-RACE03",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "sequence_checkpoint_note": "No integrator checkpoint IDs allocated here; CX-V original capture labels and frozen OBS references preserve the actual source horizons.",
  "contributor_and_contribution_ref": "CX-V; UM_RTTT_CX_V_FORM_RACING_CONTRIBUTION.md; post-exposure UM_RTTT_CX_V_INTERNAL_RECONCILIATION_ADDENDUM.md",
  "observation_freeze_ref": "UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze; CX-P 05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json (17 capture bindings)",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "selected_streams_limit": "Audio stream selected as identity metadata only; no audio perception.",
  "japanese_language_witness_ref": "Original Japanese PGS 2, neutral dispatch cue ordinal; checked crops identified below; literal OCR remains MACHINE_OCR_UNVERIFIED otherwise.",
  "source_interval_ms": {
    "start": 709542,
    "end": 743619
  },
  "source_interval": {
    "start": "00:11:49.542",
    "end": "00:12:23.619"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "interval_status": "Half-open navigation envelope, NOT measured shot/race boundary.",
  "cue_or_frame_ref": [
    "Original PGS227/228; CX-V retrospective checked-result list",
    "CX-V sheets021–024; CX-P OBS0021"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams 0/1/2; [709542,743619) ms; Original PGS227/228; CX-V retrospective checked-result list; CX-V sheets021–024; CX-P OBS0021",
  "inspection_coverage_ref": "CX-V frozen full 170-sheet/3390-tile chronological sampled-picture route, 137 diagnostic JPEG views, 1664 literal OCR cues, 58 original PGS checks; new reconciliation checks separately logged. Not continuous AV. CX-P cited findings are post-freeze corroboration/addition.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_STATEMENT",
    "INTERPRETATION_SEPARATELY_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "contributor_proposed_disposition": "ADOPT_WITH_CHANNEL_AND_EXPOSURE_QUALIFICATIONS",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "edition": "Same supplied theatrical witness",
  "diegetic_race_name_and_text_witness": "UNNAMED race circulated in Opera O's public introduction. Do not import a race name.",
  "depiction_mode": "PUBLIC_SCREEN_REPORT / short depicted race-media introduction",
  "participants_identified_in_source": [
    "T.M. Opera O"
  ],
  "participant_identity_uncertainties": [
    "Opponents not bound to names; media coverage is not an exhaustive race record."
  ],
  "pre_race_stakes_by_character": {
    "OperaO": {
      "state_description": "Publicly introduced through successful competition and recognition before private routine, earlier training and ordinary canteen contact.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0015-V",
        "RTTT-BD-CX-OBS0016-V",
        "RTTT-BD-CX-OBS0017-V",
        "RTTT-BD-CX-OBS0021",
        "RTTT-BD-CX-OBS0023",
        "RTTT-BD-CX-OBS0025",
        "RTTT-BD-CX-OBS0026"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0012"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    }
  },
  "scene_and_observation_ids": [
    "RTTT-BD-CX-OBS0015-V",
    "RTTT-BD-CX-OBS0016-V",
    "RTTT-BD-CX-OBS0017-V",
    "RTTT-BD-CX-OBS0021",
    "RTTT-BD-CX-OBS0023",
    "RTTT-BD-CX-OBS0025",
    "RTTT-BD-CX-OBS0026"
  ],
  "staging_phase_refs": [
    {
      "phase_label": "Circulating success rather than full tactical account",
      "source_interval_ms": {
        "start": 709542,
        "end": 743619
      },
      "source_interval": {
        "start": "00:11:49.542",
        "end": "00:12:23.619"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0015-V",
        "RTTT-BD-CX-OBS0021"
      ],
      "spatial_staging_and_composition": "Paper competitor images, public screens, covers, crowded grandstand/booth and orange-haired bib-1 runner.",
      "body_and_expression": "Broad public racing image; later bedroom/marked-prior training belongs outside the race interval.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "PGS227/228: third straight victory / first graded win, source-checked originally; not a three-win result list.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "Public theatrical identity is constructed through circulation and recognition, then complicated by ordinary labor and fatigue.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0012"
        ],
        "alternative_explanations": [
          "Compact introduction efficiently establishes a competitor; it does not itself prove dependence on admiration. Later canteen wording supplies that qualification."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    }
  ],
  "depicted_result_and_witness": {
    "winner": "T.M. Opera O",
    "witness": "Original PGS227/228 checked in CX-V V19; CX-P OBS0021 corroborates.",
    "other_finishing_positions": "NOT ESTABLISHED"
  },
  "aftermath_and_character_state_refs": [
    {
      "interval_ms": [
        743619,
        985000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0015-V",
        "RTTT-BD-CX-OBS0016-V",
        "RTTT-BD-CX-OBS0017-V",
        "RTTT-BD-CX-OBS0025",
        "RTTT-BD-CX-OBS0026"
      ],
      "state": "Private routine / two-month-prior training / companion rest concern / canteen fatigue. Temporal ordering includes marked return, not all immediate chronological aftermath."
    }
  ],
  "historical_context_ids": [],
  "adaptation_claim_ids": [],
  "independent_contribution_and_review_refs": [
    "CX-V original OBS0015–0017 and Opera O account",
    "CX-P captures0003/0004",
    "New addendum D04"
  ],
  "record_state": "DRAFT",
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md"
}
```

## RTTT-BD-CX-RACE04

```json
{
  "race_id": "RTTT-BD-CX-RACE04",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "sequence_checkpoint_note": "No integrator checkpoint IDs allocated here; CX-V original capture labels and frozen OBS references preserve the actual source horizons.",
  "contributor_and_contribution_ref": "CX-V; UM_RTTT_CX_V_FORM_RACING_CONTRIBUTION.md; post-exposure UM_RTTT_CX_V_INTERNAL_RECONCILIATION_ADDENDUM.md",
  "observation_freeze_ref": "UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze; CX-P 05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json (17 capture bindings)",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "selected_streams_limit": "Audio stream selected as identity metadata only; no audio perception.",
  "japanese_language_witness_ref": "Original Japanese PGS 2, neutral dispatch cue ordinal; checked crops identified below; literal OCR remains MACHINE_OCR_UNVERIFIED otherwise.",
  "source_interval_ms": {
    "start": 1233691,
    "end": 1395687
  },
  "source_interval": {
    "start": "00:20:33.691",
    "end": "00:23:15.687"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "interval_status": "Half-open navigation envelope, NOT measured shot/race boundary.",
  "cue_or_frame_ref": [
    "PGS376/377; PGS392; original PGS406–408",
    "RAW-001025/1269.185s; RAW-001125/1362s; RAW-001142/1378s",
    "Later PGS673/675 ranks, CX-P captures0008/0009"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams 0/1/2; [1233691,1395687) ms; PGS376/377; PGS392; original PGS406–408; RAW-001025/1269.185s; RAW-001125/1362s; RAW-001142/1378s; Later PGS673/675 ranks, CX-P captures0008/0009",
  "inspection_coverage_ref": "CX-V frozen full 170-sheet/3390-tile chronological sampled-picture route, 137 diagnostic JPEG views, 1664 literal OCR cues, 58 original PGS checks; new reconciliation checks separately logged. Not continuous AV. CX-P cited findings are post-freeze corroboration/addition.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_STATEMENT",
    "INTERPRETATION_SEPARATELY_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "contributor_proposed_disposition": "ADOPT_WITH_CHANNEL_AND_EXPOSURE_QUALIFICATIONS",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "edition": "Same supplied theatrical witness",
  "diegetic_race_name_and_text_witness": "Satsuki Sho; venue signage and printed race wording.",
  "depiction_mode": "PRESENT_RACE, with earlier preparation images embedded",
  "participants_identified_in_source": [
    "Narita Top Road",
    "Admire Vega",
    "T.M. Opera O"
  ],
  "participant_identity_uncertainties": [
    "Remaining field not exhaustively identified; no full finishing order."
  ],
  "pre_race_stakes_by_character": {
    "Narita": {
      "state_description": "Support/expectation and named rival attention; later own admission of wanting victory must not be reduced to duty alone.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0019-V",
        "RTTT-BD-CX-OBS0020-V",
        "RTTT-BD-CX-OBS0021-V",
        "RTTT-BD-CX-OBS0022-V",
        "RTTT-BD-CX-OBS0023-V",
        "RTTT-BD-CX-OBS0024-V",
        "RTTT-BD-CX-OBS0025-V",
        "RTTT-BD-CX-OBS0026-V",
        "RTTT-BD-CX-OBS0027-V",
        "RTTT-BD-CX-OBS0028-V",
        "RTTT-BD-CX-OBS0030",
        "RTTT-BD-CX-OBS0031",
        "RTTT-BD-CX-OBS0032",
        "RTTT-BD-CX-OBS0033",
        "RTTT-BD-CX-OBS0034",
        "RTTT-BD-CX-OBS0035",
        "RTTT-BD-CX-OBS0036",
        "RTTT-BD-CX-OBS0037"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0018",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0005"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0013-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "Vega": {
      "state_description": "Private absent-other/atonement address; later illness report is a character account, not a visual diagnosis.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0019-V",
        "RTTT-BD-CX-OBS0020-V",
        "RTTT-BD-CX-OBS0021-V",
        "RTTT-BD-CX-OBS0022-V",
        "RTTT-BD-CX-OBS0023-V",
        "RTTT-BD-CX-OBS0024-V",
        "RTTT-BD-CX-OBS0025-V",
        "RTTT-BD-CX-OBS0026-V",
        "RTTT-BD-CX-OBS0027-V",
        "RTTT-BD-CX-OBS0028-V",
        "RTTT-BD-CX-OBS0030",
        "RTTT-BD-CX-OBS0031",
        "RTTT-BD-CX-OBS0032",
        "RTTT-BD-CX-OBS0033",
        "RTTT-BD-CX-OBS0034",
        "RTTT-BD-CX-OBS0035",
        "RTTT-BD-CX-OBS0036",
        "RTTT-BD-CX-OBS0037"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0018",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0005"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0012-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "OperaO": {
      "state_description": "Accumulated preparation and theatrical public claim; fatigue and support are established outside the race.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0019-V",
        "RTTT-BD-CX-OBS0020-V",
        "RTTT-BD-CX-OBS0021-V",
        "RTTT-BD-CX-OBS0022-V",
        "RTTT-BD-CX-OBS0023-V",
        "RTTT-BD-CX-OBS0024-V",
        "RTTT-BD-CX-OBS0025-V",
        "RTTT-BD-CX-OBS0026-V",
        "RTTT-BD-CX-OBS0027-V",
        "RTTT-BD-CX-OBS0028-V",
        "RTTT-BD-CX-OBS0030",
        "RTTT-BD-CX-OBS0031",
        "RTTT-BD-CX-OBS0032",
        "RTTT-BD-CX-OBS0033",
        "RTTT-BD-CX-OBS0034",
        "RTTT-BD-CX-OBS0035",
        "RTTT-BD-CX-OBS0036",
        "RTTT-BD-CX-OBS0037"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0018",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0005"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0009-L",
          "RTTT-BD-CX-CS0011-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    }
  },
  "scene_and_observation_ids": [
    "RTTT-BD-CX-OBS0019-V",
    "RTTT-BD-CX-OBS0020-V",
    "RTTT-BD-CX-OBS0021-V",
    "RTTT-BD-CX-OBS0022-V",
    "RTTT-BD-CX-OBS0023-V",
    "RTTT-BD-CX-OBS0024-V",
    "RTTT-BD-CX-OBS0025-V",
    "RTTT-BD-CX-OBS0026-V",
    "RTTT-BD-CX-OBS0027-V",
    "RTTT-BD-CX-OBS0028-V",
    "RTTT-BD-CX-OBS0030",
    "RTTT-BD-CX-OBS0031",
    "RTTT-BD-CX-OBS0032",
    "RTTT-BD-CX-OBS0033",
    "RTTT-BD-CX-OBS0034",
    "RTTT-BD-CX-OBS0035",
    "RTTT-BD-CX-OBS0036",
    "RTTT-BD-CX-OBS0037"
  ],
  "staging_phase_refs": [
    {
      "phase_label": "Narrow runner space / reported pack problem",
      "source_interval_ms": {
        "start": 1233691,
        "end": 1322533
      },
      "source_interval": {
        "start": "00:20:33.691",
        "end": "00:22:02.533"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0020-V",
        "RTTT-BD-CX-OBS0021-V",
        "RTTT-BD-CX-OBS0031"
      ],
      "spatial_staging_and_composition": "Individualized gate/field/near-body and overhead configurations; isolated Narita face and recalled practice.",
      "body_and_expression": "Droplets/body fragments; no measured compression or movement.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "PGS376/377 rejects forcing pack as using legs; wording is a tactical report, not visually verified mechanics.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "A common institution is experienced as a particular positional problem.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0018"
        ],
        "alternative_explanations": [
          "Standard commentator exposition; no license to infer which attempted motion caused defeat."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    },
    {
      "phase_label": "Reported Vega slowdown and extreme body designs",
      "source_interval_ms": {
        "start": 1322533,
        "end": 1395687
      },
      "source_interval": {
        "start": "00:22:02.533",
        "end": "00:23:15.687"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0022-V",
        "RTTT-BD-CX-OBS0023-V",
        "RTTT-BD-CX-OBS0032",
        "RTTT-BD-CX-OBS0033",
        "RTTT-BD-CX-OBS0034"
      ],
      "spatial_staging_and_composition": "Enlarged eyes/mouths, drops/columns and near-abstract fields interspersed with race geography.",
      "body_and_expression": "Purple fluid design also appears among Narita images; it is not exclusive Vega symbolism.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "PGS392 questions slowdown. Original PGS406–408 names Opera O winner; margin not entered.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "Different strain is presented within one contest; outcome is not a moral diagnosis of the losers.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0018"
        ],
        "alternative_explanations": [
          "Conventional expressive climactic imagery; the exact perceived intensity and rhythm require AV."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    }
  ],
  "depicted_result_and_witness": {
    "winner": "T.M. Opera O",
    "witness": "Original PGS406–408 checked in CX-V original contribution; CX-P OBS0033 corroborates.",
    "later_source_reported_nonwinner_positions": "Narita third (original PGS675 as checked by CX-P OBS0061); Vega sixth (PGS673 checked by CX-P OBS0060). POST-EXPOSURE ADOPTION; not first-view knowledge or a full result board transcription.",
    "unverified": "Exact margin and all other positions; physical cause of Vega's slowdown."
  },
  "aftermath_and_character_state_refs": [
    {
      "interval_ms": [
        1407531,
        1459000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0023-V",
        "RTTT-BD-CX-OBS0024-V",
        "RTTT-BD-CX-OBS0035",
        "RTTT-BD-CX-OBS0036"
      ],
      "state": "Narita cries and states personally wanting victory; care continues after loss."
    },
    {
      "interval_ms": [
        1459000,
        1523000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0024-V",
        "RTTT-BD-CX-OBS0037",
        "RTTT-BD-CX-OBS0039"
      ],
      "state": "Vega reports becoming unwell before race and devalues work; this is her assessment, not objective worthlessness."
    }
  ],
  "historical_context_ids": [],
  "adaptation_claim_ids": [],
  "independent_contribution_and_review_refs": [
    "CX-V Satsuki race table / capability limits",
    "CX-P captures0005/0008/0009",
    "Addendum D05/D06"
  ],
  "record_state": "DRAFT",
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md"
}
```

## RTTT-BD-CX-RACE05

```json
{
  "race_id": "RTTT-BD-CX-RACE05",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "sequence_checkpoint_note": "No integrator checkpoint IDs allocated here; CX-V original capture labels and frozen OBS references preserve the actual source horizons.",
  "contributor_and_contribution_ref": "CX-V; UM_RTTT_CX_V_FORM_RACING_CONTRIBUTION.md; post-exposure UM_RTTT_CX_V_INTERNAL_RECONCILIATION_ADDENDUM.md",
  "observation_freeze_ref": "UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze; CX-P 05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json (17 capture bindings)",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "selected_streams_limit": "Audio stream selected as identity metadata only; no audio perception.",
  "japanese_language_witness_ref": "Original Japanese PGS 2, neutral dispatch cue ordinal; checked crops identified below; literal OCR remains MACHINE_OCR_UNVERIFIED otherwise.",
  "source_interval_ms": {
    "start": 2515000,
    "end": 2774001
  },
  "source_interval": {
    "start": "00:41:55.000",
    "end": "00:46:14.001"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "interval_status": "Half-open navigation envelope, NOT measured shot/race boundary.",
  "cue_or_frame_ref": [
    "Original PGS761–763/765",
    "PGS729/730 rechecked post-exposure at2661.534–2665.454s",
    "RAW-002159/2640s; RAW-002188/2666s; RAW-002299/2750.352s; RAW-002394/2830s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams 0/1/2; [2515000,2774001) ms; Original PGS761–763/765; PGS729/730 rechecked post-exposure at2661.534–2665.454s; RAW-002159/2640s; RAW-002188/2666s; RAW-002299/2750.352s; RAW-002394/2830s",
  "inspection_coverage_ref": "CX-V frozen full 170-sheet/3390-tile chronological sampled-picture route, 137 diagnostic JPEG views, 1664 literal OCR cues, 58 original PGS checks; new reconciliation checks separately logged. Not continuous AV. CX-P cited findings are post-freeze corroboration/addition.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_STATEMENT",
    "INTERPRETATION_SEPARATELY_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "contributor_proposed_disposition": "ADOPT_WITH_CHANNEL_AND_EXPOSURE_QUALIFICATIONS",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "edition": "Same supplied theatrical witness",
  "diegetic_race_name_and_text_witness": "Japanese Derby / Tokyo Yushun; source signs/printed event wording.",
  "depiction_mode": "PRESENT_RACE with earlier failed-race and offered-hands reprises",
  "participants_identified_in_source": [
    "Narita Top Road",
    "Admire Vega",
    "T.M. Opera O"
  ],
  "participant_identity_uncertainties": [
    "Nonwinner full finishing order deliberately withheld; a commentary-instant third place is not final third."
  ],
  "pre_race_stakes_by_character": {
    "Narita": {
      "state_description": "Prepared own racing, community expectations and trainer promise; self-assessed perfect/full effort later does not establish objective flawless execution.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0031-V",
        "RTTT-BD-CX-OBS0032-V",
        "RTTT-BD-CX-OBS0033-V",
        "RTTT-BD-CX-OBS0034-V",
        "RTTT-BD-CX-OBS0035-V",
        "RTTT-BD-CX-OBS0036-V",
        "RTTT-BD-CX-OBS0037-V",
        "RTTT-BD-CX-OBS0057",
        "RTTT-BD-CX-OBS0058",
        "RTTT-BD-CX-OBS0060",
        "RTTT-BD-CX-OBS0061",
        "RTTT-BD-CX-OBS0062",
        "RTTT-BD-CX-OBS0063",
        "RTTT-BD-CX-OBS0064",
        "RTTT-BD-CX-OBS0065",
        "RTTT-BD-CX-OBS0066",
        "RTTT-BD-CX-OBS0067",
        "RTTT-BD-CX-OBS0068",
        "RTTT-BD-CX-OBS0069"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0009",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0013",
        "RTTT-BD-CX-CLM0014"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0019-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "Vega": {
      "state_description": "At first need-to-win address, then explicitly wanting to beat these two BEFORE outcome, PGS729/730. Her pleasure/rival-directed desire is already present.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0031-V",
        "RTTT-BD-CX-OBS0032-V",
        "RTTT-BD-CX-OBS0033-V",
        "RTTT-BD-CX-OBS0034-V",
        "RTTT-BD-CX-OBS0035-V",
        "RTTT-BD-CX-OBS0036-V",
        "RTTT-BD-CX-OBS0037-V",
        "RTTT-BD-CX-OBS0057",
        "RTTT-BD-CX-OBS0058",
        "RTTT-BD-CX-OBS0060",
        "RTTT-BD-CX-OBS0061",
        "RTTT-BD-CX-OBS0062",
        "RTTT-BD-CX-OBS0063",
        "RTTT-BD-CX-OBS0064",
        "RTTT-BD-CX-OBS0065",
        "RTTT-BD-CX-OBS0066",
        "RTTT-BD-CX-OBS0067",
        "RTTT-BD-CX-OBS0068",
        "RTTT-BD-CX-OBS0069"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0009",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0013",
        "RTTT-BD-CX-CLM0014"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0020-L",
          "RTTT-BD-CX-CS0021-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "OperaO": {
      "state_description": "Invites full contest; public openness is compatible with visible strain, not emotional immunity.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0031-V",
        "RTTT-BD-CX-OBS0032-V",
        "RTTT-BD-CX-OBS0033-V",
        "RTTT-BD-CX-OBS0034-V",
        "RTTT-BD-CX-OBS0035-V",
        "RTTT-BD-CX-OBS0036-V",
        "RTTT-BD-CX-OBS0037-V",
        "RTTT-BD-CX-OBS0057",
        "RTTT-BD-CX-OBS0058",
        "RTTT-BD-CX-OBS0060",
        "RTTT-BD-CX-OBS0061",
        "RTTT-BD-CX-OBS0062",
        "RTTT-BD-CX-OBS0063",
        "RTTT-BD-CX-OBS0064",
        "RTTT-BD-CX-OBS0065",
        "RTTT-BD-CX-OBS0066",
        "RTTT-BD-CX-OBS0067",
        "RTTT-BD-CX-OBS0068",
        "RTTT-BD-CX-OBS0069"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0009",
        "RTTT-BD-CX-CLM0004",
        "RTTT-BD-CX-CLM0013",
        "RTTT-BD-CX-CLM0014"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0016-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    }
  },
  "scene_and_observation_ids": [
    "RTTT-BD-CX-OBS0031-V",
    "RTTT-BD-CX-OBS0032-V",
    "RTTT-BD-CX-OBS0033-V",
    "RTTT-BD-CX-OBS0034-V",
    "RTTT-BD-CX-OBS0035-V",
    "RTTT-BD-CX-OBS0036-V",
    "RTTT-BD-CX-OBS0037-V",
    "RTTT-BD-CX-OBS0057",
    "RTTT-BD-CX-OBS0058",
    "RTTT-BD-CX-OBS0060",
    "RTTT-BD-CX-OBS0061",
    "RTTT-BD-CX-OBS0062",
    "RTTT-BD-CX-OBS0063",
    "RTTT-BD-CX-OBS0064",
    "RTTT-BD-CX-OBS0065",
    "RTTT-BD-CX-OBS0066",
    "RTTT-BD-CX-OBS0067",
    "RTTT-BD-CX-OBS0068",
    "RTTT-BD-CX-OBS0069"
  ],
  "staging_phase_refs": [
    {
      "phase_label": "Public geometry contains earlier rival offer",
      "source_interval_ms": {
        "start": 2515000,
        "end": 2679052
      },
      "source_interval": {
        "start": "00:41:55.000",
        "end": "00:44:39.052"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0033-V",
        "RTTT-BD-CX-OBS0034-V",
        "RTTT-BD-CX-OBS0063",
        "RTTT-BD-CX-OBS0064"
      ],
      "spatial_staging_and_composition": "Narita/Opera O lateral pairing; field/rail/grass, isolated faces; reprise of extended hands at RAW-002188.",
      "body_and_expression": "Static relative configurations do not measure Vega's closing distance or passes.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "PGS729: must win; PGS730: want to win against these two. Post-exposure primary crops directly checked by CX-V.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "A refused shared rivalry is already available as Vega's desire before winning; later guilt reacts to pleasure rather than discovering it from zero.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0009"
        ],
        "alternative_explanations": [
          "Narrative focalization may heighten rivalry without a conscious visual memory; no heard interior voice established."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    },
    {
      "phase_label": "Final body abstraction and winner report",
      "source_interval_ms": {
        "start": 2679052,
        "end": 2774001
      },
      "source_interval": {
        "start": "00:44:39.052",
        "end": "00:46:14.001"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0035-V",
        "RTTT-BD-CX-OBS0036-V",
        "RTTT-BD-CX-OBS0065"
      ],
      "spatial_staging_and_composition": "Steep paired faces/hands/drops/white fields alternate in sampled order with venue/finish configurations.",
      "body_and_expression": "Extreme bodily design; no exact motion, subjective temporal expansion or photo-finish timing.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "Original PGS761–763/765 names Vega winner. PGS748's Opera O third is an earlier in-race report only.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "Winning and successful self-execution do not yield the same aftermath for the different leads.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0004",
          "RTTT-BD-CX-CLM0009"
        ],
        "alternative_explanations": [
          "Conventional finish montage explains abstract intensity; the subsequent divided aftermath makes it narratively specific."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    }
  ],
  "depicted_result_and_witness": {
    "winner": "Admire Vega",
    "witness": "Original PGS761–763/765 checked before CX-V freeze.",
    "numeric_board": "RAW-002394/2830s: first2/second11/third14. Numeric display alone is not a complete identity-binding argument.",
    "nonwinner_positions": "Not entered in this proposal; never turn PGS748 in-race position into final result."
  },
  "aftermath_and_character_state_refs": [
    {
      "interval_ms": [
        2777316,
        2856316
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0036-V",
        "RTTT-BD-CX-OBS0066",
        "RTTT-BD-CX-OBS0067",
        "RTTT-BD-CX-OBS0068"
      ],
      "state": "Vega examines hands; Narita bends/cries and self-assesses perfect full effort; coach affirms effort rather than showing disgust."
    },
    {
      "interval_ms": [
        2895000,
        2948000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0037-V",
        "RTTT-BD-CX-OBS0069"
      ],
      "state": "Private sister/enjoyment exchange and self-condemnation; not objectively malicious sister or proof an external spirit speaks."
    }
  ],
  "historical_context_ids": [],
  "adaptation_claim_ids": [],
  "independent_contribution_and_review_refs": [
    "CX-V original Derby account / hands chain",
    "CX-P captures0008–0010",
    "Addendum D07/D08"
  ],
  "record_state": "DRAFT",
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md"
}
```

## RTTT-BD-CX-RACE06

```json
{
  "race_id": "RTTT-BD-CX-RACE06",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "sequence_checkpoint_note": "No integrator checkpoint IDs allocated here; CX-V original capture labels and frozen OBS references preserve the actual source horizons.",
  "contributor_and_contribution_ref": "CX-V; UM_RTTT_CX_V_FORM_RACING_CONTRIBUTION.md; post-exposure UM_RTTT_CX_V_INTERNAL_RECONCILIATION_ADDENDUM.md",
  "observation_freeze_ref": "UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze; CX-P 05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json (17 capture bindings)",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "selected_streams_limit": "Audio stream selected as identity metadata only; no audio perception.",
  "japanese_language_witness_ref": "Original Japanese PGS 2, neutral dispatch cue ordinal; checked crops identified below; literal OCR remains MACHINE_OCR_UNVERIFIED otherwise.",
  "source_interval_ms": {
    "start": 4049000,
    "end": 4099888
  },
  "source_interval": {
    "start": "01:07:29.000",
    "end": "01:08:19.888"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "interval_status": "Half-open navigation envelope, NOT measured shot/race boundary.",
  "cue_or_frame_ref": [
    "Original PGS1119 winner",
    "RAW-003318/4073.440s; RAW-003338 finish-side; RAW-003345/4099.887s",
    "PGS1156/4225.638–4229.809s primary post-exposure GII check"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams 0/1/2; [4049000,4099888) ms; Original PGS1119 winner; RAW-003318/4073.440s; RAW-003338 finish-side; RAW-003345/4099.887s; PGS1156/4225.638–4229.809s primary post-exposure GII check",
  "inspection_coverage_ref": "CX-V frozen full 170-sheet/3390-tile chronological sampled-picture route, 137 diagnostic JPEG views, 1664 literal OCR cues, 58 original PGS checks; new reconciliation checks separately logged. Not continuous AV. CX-P cited findings are post-freeze corroboration/addition.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_STATEMENT",
    "INTERPRETATION_SEPARATELY_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "contributor_proposed_disposition": "ADOPT_WITH_CHANNEL_AND_EXPOSURE_QUALIFICATIONS",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "edition": "Same supplied theatrical witness",
  "diegetic_race_name_and_text_witness": "UNNAMED intervening GII at Kyoto11R. Venue/race-number board and later GII reference only; no historical event-name completion.",
  "depiction_mode": "PRESENT_RACE entered at a late phase without extended entry buildup",
  "participants_identified_in_source": [
    "Narita Top Road, bib8",
    "Admire Vega, bib11"
  ],
  "participant_identity_uncertainties": [
    "Bib4 third numeric display not assigned a name here; no inference that Opera O ran."
  ],
  "pre_race_stakes_by_character": {
    "Narita": {
      "state_description": "Shore disclosure and concrete community care already occurred, so subsequent loss tests a recovery-equals-next-victory account.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0047-V",
        "RTTT-BD-CX-OBS0048-V",
        "RTTT-BD-CX-OBS0049-V",
        "RTTT-BD-CX-OBS0050-V",
        "RTTT-BD-CX-OBS0051-V",
        "RTTT-BD-CX-OBS0052-V",
        "RTTT-BD-CX-OBS0053-V",
        "RTTT-BD-CX-OBS0054-V",
        "RTTT-BD-CX-OBS0055-V",
        "RTTT-BD-CX-OBS0081",
        "RTTT-BD-CX-OBS0082",
        "RTTT-BD-CX-OBS0084",
        "RTTT-BD-CX-OBS0085",
        "RTTT-BD-CX-OBS0086",
        "RTTT-BD-CX-OBS0087"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0006",
        "RTTT-BD-CX-CLM0008",
        "RTTT-BD-CX-CLM0010",
        "RTTT-BD-CX-CLM0011"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0029-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "Vega": {
      "state_description": "Reported pain, self-punishing interpretation and absent-other address precede this event; no diagnosis imported.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0047-V",
        "RTTT-BD-CX-OBS0048-V",
        "RTTT-BD-CX-OBS0049-V",
        "RTTT-BD-CX-OBS0050-V",
        "RTTT-BD-CX-OBS0051-V",
        "RTTT-BD-CX-OBS0052-V",
        "RTTT-BD-CX-OBS0053-V",
        "RTTT-BD-CX-OBS0054-V",
        "RTTT-BD-CX-OBS0055-V",
        "RTTT-BD-CX-OBS0081",
        "RTTT-BD-CX-OBS0082",
        "RTTT-BD-CX-OBS0084",
        "RTTT-BD-CX-OBS0085",
        "RTTT-BD-CX-OBS0086",
        "RTTT-BD-CX-OBS0087"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0006",
        "RTTT-BD-CX-CLM0008",
        "RTTT-BD-CX-CLM0010",
        "RTTT-BD-CX-CLM0011"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0030-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    }
  },
  "scene_and_observation_ids": [
    "RTTT-BD-CX-OBS0047-V",
    "RTTT-BD-CX-OBS0048-V",
    "RTTT-BD-CX-OBS0049-V",
    "RTTT-BD-CX-OBS0050-V",
    "RTTT-BD-CX-OBS0051-V",
    "RTTT-BD-CX-OBS0052-V",
    "RTTT-BD-CX-OBS0053-V",
    "RTTT-BD-CX-OBS0054-V",
    "RTTT-BD-CX-OBS0055-V",
    "RTTT-BD-CX-OBS0081",
    "RTTT-BD-CX-OBS0082",
    "RTTT-BD-CX-OBS0084",
    "RTTT-BD-CX-OBS0085",
    "RTTT-BD-CX-OBS0086",
    "RTTT-BD-CX-OBS0087"
  ],
  "staging_phase_refs": [
    {
      "phase_label": "Late competition entered through field and bodily occlusion",
      "source_interval_ms": {
        "start": 4049000,
        "end": 4099888
      },
      "source_interval": {
        "start": "01:07:29.000",
        "end": "01:08:19.888"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0053-V",
        "RTTT-BD-CX-OBS0086"
      ],
      "spatial_staging_and_composition": "Narita8 and Vega11 lateral/near-foreground relation; grass/rail/booth and isolated dark Narita face/hand; board Kyoto11R.",
      "body_and_expression": "Visible bibs and endpoint positions bind displayed numbers; no measured pass/neck mechanics.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "Original PGS1119 Vega win. Board first11/second8/third4; printed neck margin visible in original OBS0053-V but no physical margin measured. PGS1156 explicitly GII, rechecked now.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "Narrative support and changed self-relation precede another actual defeat; winning is not automatically dispensed by moral progress.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0006"
        ],
        "alternative_explanations": [
          "A rematch can conventionally prolong suspense; the aftermath's altered address provides a separate account of what changed."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    }
  ],
  "depicted_result_and_witness": {
    "winner": "Admire Vega",
    "runner_up": "Narita Top Road",
    "witness": "Original checked PGS1119 + native RAW-003318 bib identity / RAW-003345 board binding. GII qualification is post-freeze primary recheck prompted by CX-P OBS0086.",
    "other_positions": "Third displayed as bib4, identity withheld."
  },
  "aftermath_and_character_state_refs": [
    {
      "interval_ms": [
        4100000,
        4170000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0054-V",
        "RTTT-BD-CX-OBS0055-V",
        "RTTT-BD-CX-OBS0087"
      ],
      "state": "Bent posture followed by positive/challenging address; spectator expects recurrence of crisis. Do not equate bent posture with identical despair; Vega's tunnel refusal persists."
    }
  ],
  "historical_context_ids": [],
  "adaptation_claim_ids": [],
  "independent_contribution_and_review_refs": [
    "CX-V original intermediate race counterexample",
    "CX-P capture0013",
    "Addendum D09/D10"
  ],
  "record_state": "DRAFT",
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md"
}
```

## RTTT-BD-CX-RACE07

```json
{
  "race_id": "RTTT-BD-CX-RACE07",
  "source_unit": "RTTT_FILM_BD",
  "team_owner": "codex",
  "team_namespace": "CX",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "sequence_checkpoint_ids": [],
  "sequence_checkpoint_note": "No integrator checkpoint IDs allocated here; CX-V original capture labels and frozen OBS references preserve the actual source horizons.",
  "contributor_and_contribution_ref": "CX-V; UM_RTTT_CX_V_FORM_RACING_CONTRIBUTION.md; post-exposure UM_RTTT_CX_V_INTERNAL_RECONCILIATION_ADDENDUM.md",
  "observation_freeze_ref": "UM_RTTT_CX_V_CHRONOLOGICAL_NOTES.md terminal freeze; CX-P 05_Run_State/UM_RTTT_CX_P_OBSERVATION_FREEZE.json (17 capture bindings)",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "selected_streams_limit": "Audio stream selected as identity metadata only; no audio perception.",
  "japanese_language_witness_ref": "Original Japanese PGS 2, neutral dispatch cue ordinal; checked crops identified below; literal OCR remains MACHINE_OCR_UNVERIFIED otherwise.",
  "source_interval_ms": {
    "start": 4938767,
    "end": 5366696
  },
  "source_interval": {
    "start": "01:22:18.767",
    "end": "01:29:26.696"
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "interval_status": "Half-open navigation envelope, NOT measured shot/race boundary.",
  "cue_or_frame_ref": [
    "Original PGS1143/1287:3000m; PGS1300/1301/1305/1307 own-running preparation",
    "PGS1392 at5095.799–5098.051s rechecked reported Opera O obstruction",
    "Original PGS1420;1429–1431;1468/1470/1479",
    "RAW-004138/5053.882s; RAW-004201/5095.132s; RAW-004307/5203.740s; RAW-004432/5350s"
  ],
  "neutral_source_anchor": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f; streams 0/1/2; [4938767,5366696) ms; Original PGS1143/1287:3000m; PGS1300/1301/1305/1307 own-running preparation; PGS1392 at5095.799–5098.051s rechecked reported Opera O obstruction; Original PGS1420;1429–1431;1468/1470/1479; RAW-004138/5053.882s; RAW-004201/5095.132s; RAW-004307/5203.740s; RAW-004432/5350s",
  "inspection_coverage_ref": "CX-V frozen full 170-sheet/3390-tile chronological sampled-picture route, 137 diagnostic JPEG views, 1664 literal OCR cues, 58 original PGS checks; new reconciliation checks separately logged. Not continuous AV. CX-P cited findings are post-freeze corroboration/addition.",
  "epistemic_basis": [
    "OBSERVATION",
    "EXPLICIT_STATEMENT",
    "INTERPRETATION_SEPARATELY_LINKED"
  ],
  "team_review_state": "QUALIFIED",
  "contributor_proposed_disposition": "ADOPT_WITH_CHANNEL_AND_EXPOSURE_QUALIFICATIONS",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "edition": "Same supplied theatrical witness",
  "diegetic_race_name_and_text_witness": "Kikuka Sho; source venue/printed names. 3000m original PGS1143/1287, not OCR300m.",
  "depiction_mode": "PRESENT_RACE with prior losses/social support/courtyard reprises and Vega absent-other encounter",
  "participants_identified_in_source": [
    "Narita Top Road",
    "Admire Vega",
    "T.M. Opera O"
  ],
  "participant_identity_uncertainties": [
    "Additional challenger(s) remain actual pictured competitors; no exhaustive identity/final-order claim."
  ],
  "pre_race_stakes_by_character": {
    "Narita": {
      "state_description": "Final classic opportunity as her horizon; wants own running and rival recognition. Does not know Vega's full private sister account.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0056-V",
        "RTTT-BD-CX-OBS0060-V",
        "RTTT-BD-CX-OBS0061-V",
        "RTTT-BD-CX-OBS0062-V",
        "RTTT-BD-CX-OBS0063-V",
        "RTTT-BD-CX-OBS0064-V",
        "RTTT-BD-CX-OBS0065-V",
        "RTTT-BD-CX-OBS0066-V",
        "RTTT-BD-CX-OBS0067-V",
        "RTTT-BD-CX-OBS0068-V",
        "RTTT-BD-CX-OBS0069-V",
        "RTTT-BD-CX-OBS0070-V",
        "RTTT-BD-CX-OBS0071-V",
        "RTTT-BD-CX-OBS0072-V",
        "RTTT-BD-CX-OBS0073-V",
        "RTTT-BD-CX-OBS0074-V",
        "RTTT-BD-CX-OBS0075-V",
        "RTTT-BD-CX-OBS0076-V",
        "RTTT-BD-CX-OBS0088",
        "RTTT-BD-CX-OBS0089",
        "RTTT-BD-CX-OBS0092",
        "RTTT-BD-CX-OBS0093",
        "RTTT-BD-CX-OBS0094",
        "RTTT-BD-CX-OBS0095",
        "RTTT-BD-CX-OBS0097",
        "RTTT-BD-CX-OBS0098",
        "RTTT-BD-CX-OBS0099",
        "RTTT-BD-CX-OBS0100",
        "RTTT-BD-CX-OBS0101",
        "RTTT-BD-CX-OBS0102",
        "RTTT-BD-CX-OBS0103",
        "RTTT-BD-CX-OBS0104",
        "RTTT-BD-CX-OBS0105",
        "RTTT-BD-CX-OBS0106",
        "RTTT-BD-CX-OBS0107"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0007",
        "RTTT-BD-CX-CLM0018",
        "RTTT-BD-CX-CLM0008",
        "RTTT-BD-CX-CLM0010",
        "RTTT-BD-CX-CLM0011",
        "RTTT-BD-CX-CLM0013",
        "RTTT-BD-CX-CLM0014"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0037-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "Vega": {
      "state_description": "Apparent last-run deadline in her private horizon differs from Narita's final-classic horizon; later joy/continuation invitation is not proof of objective medical repair.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0056-V",
        "RTTT-BD-CX-OBS0060-V",
        "RTTT-BD-CX-OBS0061-V",
        "RTTT-BD-CX-OBS0062-V",
        "RTTT-BD-CX-OBS0063-V",
        "RTTT-BD-CX-OBS0064-V",
        "RTTT-BD-CX-OBS0065-V",
        "RTTT-BD-CX-OBS0066-V",
        "RTTT-BD-CX-OBS0067-V",
        "RTTT-BD-CX-OBS0068-V",
        "RTTT-BD-CX-OBS0069-V",
        "RTTT-BD-CX-OBS0070-V",
        "RTTT-BD-CX-OBS0071-V",
        "RTTT-BD-CX-OBS0072-V",
        "RTTT-BD-CX-OBS0073-V",
        "RTTT-BD-CX-OBS0074-V",
        "RTTT-BD-CX-OBS0075-V",
        "RTTT-BD-CX-OBS0076-V",
        "RTTT-BD-CX-OBS0088",
        "RTTT-BD-CX-OBS0089",
        "RTTT-BD-CX-OBS0092",
        "RTTT-BD-CX-OBS0093",
        "RTTT-BD-CX-OBS0094",
        "RTTT-BD-CX-OBS0095",
        "RTTT-BD-CX-OBS0097",
        "RTTT-BD-CX-OBS0098",
        "RTTT-BD-CX-OBS0099",
        "RTTT-BD-CX-OBS0100",
        "RTTT-BD-CX-OBS0101",
        "RTTT-BD-CX-OBS0102",
        "RTTT-BD-CX-OBS0103",
        "RTTT-BD-CX-OBS0104",
        "RTTT-BD-CX-OBS0105",
        "RTTT-BD-CX-OBS0106",
        "RTTT-BD-CX-OBS0107"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0007",
        "RTTT-BD-CX-CLM0018",
        "RTTT-BD-CX-CLM0008",
        "RTTT-BD-CX-CLM0010",
        "RTTT-BD-CX-CLM0011",
        "RTTT-BD-CX-CLM0013",
        "RTTT-BD-CX-CLM0014"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0036-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    },
    "OperaO": {
      "state_description": "Wants worthily shared contest and future own road. Coach's tactic to prevent an opponent's best contest is not in itself injury intent or sabotage.",
      "frozen_observation_refs": [
        "RTTT-BD-CX-OBS0056-V",
        "RTTT-BD-CX-OBS0060-V",
        "RTTT-BD-CX-OBS0061-V",
        "RTTT-BD-CX-OBS0062-V",
        "RTTT-BD-CX-OBS0063-V",
        "RTTT-BD-CX-OBS0064-V",
        "RTTT-BD-CX-OBS0065-V",
        "RTTT-BD-CX-OBS0066-V",
        "RTTT-BD-CX-OBS0067-V",
        "RTTT-BD-CX-OBS0068-V",
        "RTTT-BD-CX-OBS0069-V",
        "RTTT-BD-CX-OBS0070-V",
        "RTTT-BD-CX-OBS0071-V",
        "RTTT-BD-CX-OBS0072-V",
        "RTTT-BD-CX-OBS0073-V",
        "RTTT-BD-CX-OBS0074-V",
        "RTTT-BD-CX-OBS0075-V",
        "RTTT-BD-CX-OBS0076-V",
        "RTTT-BD-CX-OBS0088",
        "RTTT-BD-CX-OBS0089",
        "RTTT-BD-CX-OBS0092",
        "RTTT-BD-CX-OBS0093",
        "RTTT-BD-CX-OBS0094",
        "RTTT-BD-CX-OBS0095",
        "RTTT-BD-CX-OBS0097",
        "RTTT-BD-CX-OBS0098",
        "RTTT-BD-CX-OBS0099",
        "RTTT-BD-CX-OBS0100",
        "RTTT-BD-CX-OBS0101",
        "RTTT-BD-CX-OBS0102",
        "RTTT-BD-CX-OBS0103",
        "RTTT-BD-CX-OBS0104",
        "RTTT-BD-CX-OBS0105",
        "RTTT-BD-CX-OBS0106",
        "RTTT-BD-CX-OBS0107"
      ],
      "proposed_claim_refs": [
        "RTTT-BD-CX-CLM0007",
        "RTTT-BD-CX-CLM0018",
        "RTTT-BD-CX-CLM0008",
        "RTTT-BD-CX-CLM0010",
        "RTTT-BD-CX-CLM0011",
        "RTTT-BD-CX-CLM0013",
        "RTTT-BD-CX-CLM0014"
      ],
      "CS_RS_mapping": {
        "related_team_character_state_ids": [
          "RTTT-BD-CX-CS0034-L"
        ],
        "scope": "Related source/disclosure capsules, not all content known by character before race; RACE03 has no earlier allocated TMO state. See per-state horizon."
      }
    }
  },
  "scene_and_observation_ids": [
    "RTTT-BD-CX-OBS0056-V",
    "RTTT-BD-CX-OBS0060-V",
    "RTTT-BD-CX-OBS0061-V",
    "RTTT-BD-CX-OBS0062-V",
    "RTTT-BD-CX-OBS0063-V",
    "RTTT-BD-CX-OBS0064-V",
    "RTTT-BD-CX-OBS0065-V",
    "RTTT-BD-CX-OBS0066-V",
    "RTTT-BD-CX-OBS0067-V",
    "RTTT-BD-CX-OBS0068-V",
    "RTTT-BD-CX-OBS0069-V",
    "RTTT-BD-CX-OBS0070-V",
    "RTTT-BD-CX-OBS0071-V",
    "RTTT-BD-CX-OBS0072-V",
    "RTTT-BD-CX-OBS0073-V",
    "RTTT-BD-CX-OBS0074-V",
    "RTTT-BD-CX-OBS0075-V",
    "RTTT-BD-CX-OBS0076-V",
    "RTTT-BD-CX-OBS0088",
    "RTTT-BD-CX-OBS0089",
    "RTTT-BD-CX-OBS0092",
    "RTTT-BD-CX-OBS0093",
    "RTTT-BD-CX-OBS0094",
    "RTTT-BD-CX-OBS0095",
    "RTTT-BD-CX-OBS0097",
    "RTTT-BD-CX-OBS0098",
    "RTTT-BD-CX-OBS0099",
    "RTTT-BD-CX-OBS0100",
    "RTTT-BD-CX-OBS0101",
    "RTTT-BD-CX-OBS0102",
    "RTTT-BD-CX-OBS0103",
    "RTTT-BD-CX-OBS0104",
    "RTTT-BD-CX-OBS0105",
    "RTTT-BD-CX-OBS0106",
    "RTTT-BD-CX-OBS0107"
  ],
  "staging_phase_refs": [
    {
      "phase_label": "Common race space / waiting and differential knowledge",
      "source_interval_ms": {
        "start": 4938767,
        "end": 5085000
      },
      "source_interval": {
        "start": "01:22:18.767",
        "end": "01:24:45.000"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0065-V",
        "RTTT-BD-CX-OBS0066-V",
        "RTTT-BD-CX-OBS0067-V",
        "RTTT-BD-CX-OBS0068-V",
        "RTTT-BD-CX-OBS0098"
      ],
      "spatial_staging_and_composition": "Gates individualized; field configurations and occlusion; Narita foreground with rivals smaller behind at RAW-004138. Booth/spectators/trainer occupy distinct viewing positions.",
      "body_and_expression": "Narita waiting is a printed thought/position sequence, not measured stationary time or mechanical restraint.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "PGS1342 中団; later position/expectation text. Spectator impatience is not an omniscient tactical verdict.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "A tactical problem and divergent observer expectations remain real while self-trust is negotiated.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0007",
          "RTTT-BD-CX-CLM0018"
        ],
        "alternative_explanations": [
          "Standard race suspense can explain withholding a move; motive and actual timing require continuous picture and dialogue."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    },
    {
      "phase_label": "Reported Opera O obstruction and Narita support reprises",
      "source_interval_ms": {
        "start": 5085000,
        "end": 5165001
      },
      "source_interval": {
        "start": "01:24:45.000",
        "end": "01:26:05.001"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0069-V",
        "RTTT-BD-CX-OBS0070-V",
        "RTTT-BD-CX-OBS0099",
        "RTTT-BD-CX-OBS0100"
      ],
      "spatial_staging_and_composition": "Opera O occluded among body/green graphic configurations; prior losses, trainer/community/classmates and rival images inserted before turf/boot close view.",
      "body_and_expression": "Static occlusion plus source report; never independent visual verification of obstruction mechanics.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "PGS1392 says Opera O cannot move freely; rechecked original now. PGS1397 moment/own-running text and PGS1410 Narita leading are not final result.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "Socially formed self-trust coexists with actual tactical contingency; losing Opera O is not morally disproven.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0007",
          "RTTT-BD-CX-CLM0018"
        ],
        "alternative_explanations": [
          "The montage may rhetorically motivate a conventional sporting surge; its actual image/sound rhythm remains uninspected."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    },
    {
      "phase_label": "Vega reaching / absent-other permission / rival reprise",
      "source_interval_ms": {
        "start": 5165001,
        "end": 5288000
      },
      "source_interval": {
        "start": "01:26:05.001",
        "end": "01:28:08.000"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0071-V",
        "RTTT-BD-CX-OBS0072-V",
        "RTTT-BD-CX-OBS0073-V",
        "RTTT-BD-CX-OBS0101",
        "RTTT-BD-CX-OBS0102",
        "RTTT-BD-CX-OBS0103",
        "RTTT-BD-CX-OBS0104"
      ],
      "spatial_staging_and_composition": "Red enlarged reaching hand with receding two rivals; reflective paired race/uniform figures and palms; then star course with remembered Narita hands/face.",
      "body_and_expression": "Postures and visible doubled figures only; no literal travel-time, physical acceleration or cured leg.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "Original PGS1420 desire to continue; PGS1429–1431 fate-taking/enjoy-own-races invitation. Earlier PGS1085/1086 already approves pleasure.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "A changed permission to continue makes rival relation available; this is neither first-ever pleasure nor clinical proof.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0008",
          "RTTT-BD-CX-CLM0010",
          "RTTT-BD-CX-CLM0011"
        ],
        "alternative_explanations": [
          "Internal reconciliation, represented spirit encounter or nonliteral narrative visualization remain live alternatives; none licenses supernatural physiology."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    },
    {
      "phase_label": "Remaining contest and winner report",
      "source_interval_ms": {
        "start": 5288000,
        "end": 5366696
      },
      "source_interval": {
        "start": "01:28:08.000",
        "end": "01:29:26.696"
      },
      "observation_ids": [
        "RTTT-BD-CX-OBS0074-V",
        "RTTT-BD-CX-OBS0075-V",
        "RTTT-BD-CX-OBS0105"
      ],
      "spatial_staging_and_composition": "Narita, Opera O and another challenger packed across frame at RAW-004432; street screens/children, trainer face/hand, venue/finish.",
      "body_and_expression": "Strained drawn faces/streaks and endpoint finish arrangement; no photo-finish measurement.",
      "pace_and_movement": "NOT INSPECTED CONTINUOUSLY. No acceleration, gait, pass trajectory, camera travel or physical obstruction inferred from samples.",
      "shot_edit_timing": "NOT MEASURED. Order of sampled configurations and embedded reprises only; no exact cut, duration, frame-rate or tempo claim.",
      "audio_layers": "NOT HEARD. Printed commentary/attribution below is a text witness, not observed delivery, breath, footsteps or crowd sound.",
      "music_and_silence": "UNOBSERVED. Neither presence nor absence, instrumentation, cue identity or synchronized emphasis established.",
      "printed_competitive_report": "Original PGS1468 crossing/winner;1470/1479 finally won. No full final order or exact margin.",
      "emotional_competitive_stakes_and_perceptual_argument": {
        "proposition": "Private resolution does not erase competitive uncertainty; eventual Narita win coexists with other valuable trajectories.",
        "proposed_claim_ids": [
          "RTTT-BD-CX-CLM0007",
          "RTTT-BD-CX-CLM0018"
        ],
        "alternative_explanations": [
          "Conventional final-win closure is strong; intermediate loss and nonwinner resolution qualify an automatic desert argument."
        ]
      },
      "required_followup_refs": [
        "CX-V-REC-AV01",
        "CX-V-REC-AV02",
        "CX-V-REC-AV09"
      ]
    }
  ],
  "depicted_result_and_witness": {
    "winner": "Narita Top Road",
    "witness": "Original PGS1468/1470/1479 checked before original CX-V freeze.",
    "other_finishing_positions": "NOT ENTERED; do not infer from temporary PGS1413 fourth/fifth or earlier screen composition.",
    "medical_or_supernatural_outcome": "NOT ESTABLISHED"
  },
  "aftermath_and_character_state_refs": [
    {
      "interval_ms": [
        5367000,
        5426000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0075-V",
        "RTTT-BD-CX-OBS0106"
      ],
      "state": "Raised fist, covered face, tears/bow: victory and emotional exposure coexist."
    },
    {
      "interval_ms": [
        5430000,
        5567000
      ],
      "observation_ids": [
        "RTTT-BD-CX-OBS0076-V",
        "RTTT-BD-CX-OBS0077-V",
        "RTTT-BD-CX-OBS0078-V",
        "RTTT-BD-CX-OBS0107",
        "RTTT-BD-CX-OBS0108",
        "RTTT-BD-CX-OBS0109"
      ],
      "state": "Nonwinners continue, trio photo/food cutaways and shared backstage fists; later not-losing claims preserved. Stage is a public performance with winner-centred asymmetry, not a fourth race or equal-result fiction."
    }
  ],
  "historical_context_ids": [],
  "adaptation_claim_ids": [],
  "independent_contribution_and_review_refs": [
    "CX-V original final-race / hands / Vega and Opera O sections",
    "CX-P captures0013–0017",
    "Addendum D11–D18"
  ],
  "record_state": "DRAFT",
  "critical_review_and_reconciliation_ref": "../06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; ../06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md"
}
```
