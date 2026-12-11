---
title: "Bocchi the Rock! — people, relationships and expression"
series: bocchi-the-rock
artifact_id: BTR_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: BTR-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese main-series volumes 01-08 and spin-off Kikuri Hiroi diary volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/bocchi-the-rock/BTR_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes (main / spin-off) | 0 / 0 and 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Comic rendering, a running gag or a remembered anime scene cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | lane(s) | source_name | preferred_name | nicknames/aliases/disclosure_points | first_locator | confidence`. Immutable BTR-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A person appearing in both lanes keeps one key with lane-specific first locators.

**State:** `event_id | subject | lane | unit/strip/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | comic_presentation_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The comic-presentation flag marks states shown only through exaggerated rendering.

**Knowledge:** `event_id | subject | lane | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof.

**Directed relationship:** `event_id | from | to | lane | unit/strip/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/seniority_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | lane | unit/state/horizon | situation(ORDINARY/WORK/PRACTICE/PERFORMANCE/MIXED) | opportunity | behavior/inaction | speech/thought/caption/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction, lane and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, work, practice and performance contexts, interlocutor variety, source layers and contradictory cases.
