---
title: "Kaidanto — people, relationships and expression"
series: kaidanto
artifact_id: KDT_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: KDT-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, presence, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese prose-novel volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/kaidanto/KDT_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge / presence events | 0 / 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's account of another person, a character's account of someone they have not seen, a title's wording, the film or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | reading | preferred_name | descriptive_handle_before_naming | nicknames/forms_of_address/disclosure_points | narrator_role(NARRATOR/FOCALIZER/NONE, by volume and section) | first_locator | identity_uncertainty | confidence`. Immutable KDT-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A person whose name or identity is withheld keeps one key from first appearance, with the naming recorded as a disclosure point; a later disclosure that two figures are one person, that one figure is two, or that someone is not who they seemed, is a correction with history, not a silent merge or split. A narrator who is a person in the story has a subject key like anyone else.

**State:** `event_id | subject | unit/section/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/phenomenon_attributed | trigger/stakes/constraints | evidence_layer/confidence | reporting_voice(narrator, self, other) | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, PHENOMENON, REVEALED_NOT_NEW, UNRESOLVED. The reporting voice records whose account establishes the state; a narrator's description of their own or another's feeling is a report. PHENOMENON marks a change the text attributes to an in-world force, kept apart from a person's own development until the attribution is supported.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | narrator_time_of_telling_knowledge_if_differs | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. A belief about the setting's rules links the setting-rule record it rests on. Where a retrospective narrator knew at the time of telling what they did not know in the scene, both states are recorded.

**Presence:** `event_id | subject | unit/section/horizon | event_time | place_as_narrated_or_claimed | PRESENT/ABSENT/ARRIVED/DEPARTED/MISSING/BELIEVED_MISSING_BY/RETURNED/UNKNOWN | whose_account | evidence_layer/confidence | prior_event | place/time_record | locators/claims`. A person reported absent or missing by one character is BELIEVED_MISSING_BY that character until the text shows the absence. An unexplained arrival or absence is not by itself evidence of an unexplained cause. This schema serves the first title's suggestion of absence; if the first-volume review finds presence is not a recurring question, it stays empty and the decision is recorded below.

**Directed relationship:** `event_id | from | to | unit/section/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | reporting_voice | knowledge/power/age_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A narrator's account of an edge in which the narrator is a party records the narrator's side as self-report and the other side as the narrator's inference unless the other person's conduct or speech supports it.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/CRISIS/MIXED) | opportunity | behavior/inaction | narration/speech/thought/document/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address, self-reference, politeness, sentence endings, dialect, orthographic choice) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narration voice and private thought are not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary and crisis contexts, interlocutor variety, source layers, which narrator's account carries each state, knowledge and presence states at their own horizons, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| KDT-PH-001 | 2026-12-11 | Initialized identity, state, knowledge, presence, directed-edge, expression and qualification schemas | No person, relationship or presence finding |
