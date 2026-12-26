---
title: "Kamikakushi no Eden — people, relationships and expression"
series: kamikakushi-no-eden
artifact_id: KKSE_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: KKSE-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, whereabouts, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese volumes 01-10 (volume 02 a digital-bonus edition) metadata verified; no narrative admission or inspection"
canonical_home: series/kamikakushi-no-eden/KKSE_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge / whereabouts events | 0 / 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Heightened rendering, a character's account of someone they have not seen, folklore or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | descriptive_handle_before_naming | nicknames/aliases/disclosure_points | first_locator | identity_uncertainty | confidence`. Immutable KKSE-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A person whose name or identity is withheld keeps one key from first appearance, with the naming recorded as a disclosure point; a later revelation that two figures are one person, or one figure is two, is a correction with history, not a silent merge.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/phenomenon_induced | trigger/stakes/constraints | evidence_layer/confidence | heightened_rendering_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, PHENOMENON, REVEALED_NOT_NEW, UNRESOLVED. The heightened-rendering flag marks states shown only through distorted, abstract or dread imagery. PHENOMENON marks a change the pages attribute to an in-world force, kept apart from a person's own development until the attribution is supported.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. A belief about the setting's rules links the setting-rule record it rests on.

**Whereabouts:** `event_id | subject | unit/chapter/horizon | event_time | place_as_shown_or_claimed | PRESENT/ABSENT/MISSING/BELIEVED_MISSING_BY/RETURNED/UNKNOWN | whose_account | evidence_layer/confidence | prior_event | place/time_record | locators/claims`. A person reported missing by one character is BELIEVED_MISSING_BY that character until the pages show the absence. An unexplained absence is not by itself evidence of a supernatural cause. This schema serves the title's disappearance premise; if the first-volume review finds whereabouts are not a recurring question, it stays empty and the decision is recorded below.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/age_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/CRISIS/RITUAL/MIXED) | opportunity | behavior/inaction | speech/thought/caption/document/effect/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address, self-reference, politeness, dialect, archaic or ritual language) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary and crisis contexts, interlocutor variety, source layers, knowledge and whereabouts states at their own horizons, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| KKSE-PH-001 | 2026-12-11 | Initialized identity, state, knowledge, whereabouts, directed-edge, expression and qualification schemas | No person, relationship or whereabouts finding |
