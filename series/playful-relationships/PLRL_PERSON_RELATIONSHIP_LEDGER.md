---
title: "Playful Relationships — people, relationships and expression"
series: playful-relationships
artifact_id: PLRL_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: PLRL-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, declared-frame, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/playful-relationships/PLRL_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / declared-frame events | 0 / 0 |
| Japanese or ordinary samples | 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Narration about a person, an illustration of them, the title's wording or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | reading_if_given | preferred_name | nicknames/address_forms/disclosure_points | first_locator | first_illustration_locator_or_NONE | confidence`. Immutable PLRL-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A name's reading is recorded only where ruby or the text supplies it.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer_or_narrator | narration_only_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The narration-only flag marks states known only through a narrator's or focal character's account, with no independent conduct or speech.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_chapter | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Reader knowledge and each person's knowledge are recorded separately.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | recipient_response | narrated_account_and_focalizer | inferred_state/confidence | knowledge/power/status_asymmetry | declared_frame_ref_or_NONE | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically.

**Declared frame:** `frame_id | declaring_party | addressee(s) | unit/chapter/horizon | frame (PLAY/GAME/JOKE/TEASING/PRETENCE/TRIAL/ARRANGEMENT/EARNEST/OTHER) | wording (brief Japanese, labeled gloss) | stated_terms_or_rules | conduct_inside_frame | each_party's_uptake_with_evidence | narration_or_consequence_bearing_on_sincerity | revision_of_prior_frame | evidence_label/confidence | locators/claims`. A declared frame is one party's speech act at one horizon. It settles neither sincerity nor the other party's understanding, and a later frame appends rather than overwrites. This schema is conditional: if the first role-gap review finds no recurring frames, it closes as NOT_APPLICABLE with that review's reference.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/SCHOOL/WORK/LEISURE/HEIGHTENED/MIXED) | opportunity | behavior/inaction | layer(NARRATION/DIALOGUE/THOUGHT/FREE_INDIRECT/WRITTEN_MESSAGE) | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register, and narration register belongs to the narrator, not automatically to the focal character's speech.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school or work, leisure and heightened contexts, interlocutor variety, narration-only states, source layers and contradictory cases.
