---
title: "The Color of the End — people, relationships and expression"
series: the-color-of-the-end
artifact_id: TCOE_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: TCOE-G1
version: "1.0"
status: canonical
authority_scope: "Typed identity, state, knowledge, whereabouts and vital-status, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese volumes 01-05 metadata verified; no narrative admission or inspection"
canonical_home: series/the-color-of-the-end/TCOE_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge / whereabouts and vital-status events | 0 / 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Heightened rendering, a character's account of someone they have not seen, a figure's appearance, genre convention or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | descriptive_handle_before_naming | nicknames/aliases/disclosure_points | subject_kind_as_presented (HUMAN/NON_HUMAN_AGENT/COLLECTIVE/UNCERTAIN) | kind_disclosure_point | first_locator | identity_uncertainty | confidence`. Immutable TCOE-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A subject whose name, identity or kind is withheld keeps one key from first appearance, with the naming or the disclosure of its kind recorded as a disclosure point. Kind is recorded only as the pages present it; appearance or genre does not establish it. A later revelation that two figures are one, or one figure is two, is a correction with history, not a silent merge.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/world_condition_induced | trigger/stakes/constraints | evidence_layer/confidence | heightened_rendering_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, UNDERTAKING, WORLD_CONDITION, LOSS, REVEALED_NOT_NEW, UNRESOLVED. WORLD_CONDITION marks a change the pages attribute to injury, exposure, deprivation or an in-world phenomenon, kept apart from a person's own development until the attribution is supported. LOSS marks a change following a death, disappearance or parting, with the loss record linked. The heightened-rendering flag marks states shown only through distorted, abstract or symbolic imagery.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired (witnessed, told, record or document, inferred) | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. A belief about the world's condition or history links the world-state record it rests on; a belief about an undertaking's purpose links the undertaking record.

**Whereabouts and vital status:** `event_id | subject | unit/chapter/horizon | event_time | place_as_shown_or_claimed | PRESENT/ABSENT/MISSING/BELIEVED_MISSING_BY/DEAD_SHOWN/DEAD_REPORTED_BY/RETURNED/UNKNOWN | whose_account | evidence_layer/confidence | prior_event | place/route_record | locators/claims`. A person reported missing or dead by one character is BELIEVED_MISSING_BY or DEAD_REPORTED_BY that character until the pages show the absence or death. A person not seen again is UNKNOWN, not dead. This schema serves the titles' suggestion of a depleted world; if the first-volume review finds whereabouts and loss are not a recurring question, it stays empty and the decision is recorded below.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/age/dependence_asymmetry | shared_undertaking_role | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A shared undertaking does not by itself establish trust, loyalty or agreement in either direction.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/CRISIS/TRAVEL/MIXED) | opportunity | behavior/inaction | speech/thought/caption/document/effect/ruby_layer | script_choice_if_marked | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address, self-reference, politeness, dialect, technical or archaic vocabulary) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register. A distinctive script or lettering for a speaker is recorded as a lettering feature before any inference about the speaker's kind.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, travel and crisis contexts, interlocutor variety, source layers, knowledge, whereabouts and vital states at their own horizons, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| TCOE-PH-001 | 2026-12-11 | Initialized identity, state, knowledge, whereabouts and vital-status, directed-edge, expression and qualification schemas | No person, relationship, whereabouts or loss finding |
