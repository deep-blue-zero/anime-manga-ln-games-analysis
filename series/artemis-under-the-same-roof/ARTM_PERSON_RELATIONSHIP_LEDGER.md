---
title: "Artemis Under the Same Roof — people, relationships and expression"
series: artemis-under-the-same-roof
artifact_id: ARTM_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: ARTM-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese main-series volume 01 import-audit and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/artemis-under-the-same-roof/ARTM_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Shared living arrangement | UNVERIFIED; title cue only |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A title cue, genre convention, mythological echo or outside synopsis cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | nicknames/aliases/disclosure_points | first_locator | confidence`. Immutable ARTM-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. If "Artemis" proves to be a person's name or nickname, it is recorded here with its first locator, never assumed in advance.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | comic_presentation_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, LIVING_ARRANGEMENT, REVEALED_NOT_NEW, UNRESOLVED. The comic-presentation flag marks states shown only through exaggerated or symbolic rendering. LIVING_ARRANGEMENT is available only once the pages establish an arrangement.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Secrets kept between people who share space are recorded per knower, never as shared knowledge by default.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/age/seniority/household_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Sharing a roof is context for an edge, not an edge.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/SHARED_SPACE/SCHOOL_OR_WORK/PUBLIC/MIXED) | opportunity | behavior/inaction | speech/thought/caption/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. SHARED_SPACE applies only where the pages show a space the participants share; SCHOOL_OR_WORK is provisional and is replaced by the settings the pages actually show. Missing opportunity is GAP. Private thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. An assessment boundary of volume 1 states that limit explicitly.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, shared-space and outside contexts, interlocutor variety, source layers and contradictory cases, and test whether a genre convention has filled a gap the pages left open.
