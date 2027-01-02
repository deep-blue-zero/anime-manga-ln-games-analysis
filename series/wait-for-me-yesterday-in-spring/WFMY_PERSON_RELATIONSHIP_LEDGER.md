---
title: "Wait For Me Yesterday in Spring — people, relationships and expression"
series: wait-for-me-yesterday-in-spring
artifact_id: WFMY_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: WFMY-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, name-evidence, age-status, knowledge, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/wait-for-me-yesterday-in-spring/WFMY_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| People with an established age or school stage | 0 (every age UNVERIFIED) |
| Directed edges | 0 |
| Japanese or ordinary samples | 0 |
| Official-spelling checks | 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Narration about a person, an illustration of them, the title's wording or an outside summary cannot substitute for person-level evidence. Every record is bound by the method's [age, consent and sensitive-content gate](WFMY_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate): a state, edge or sample that touches material the gate restricts carries only a neutral category, a locator and the content-flag reference, never a description.

## Typed schemas

**Identity:** `subject_key | written_form_as_attested | kana_reading | reading_evidence (RUBY/OFFICIAL_LISTING/SPOKEN_IDENTIFICATION/UNVERIFIED) | latin_form | latin_form_status (OFFICIAL_VERIFIED/PROJECT_TRANSLITERATION/DISPUTED/UNKNOWN) | spelling_check_ref_or_PENDING | nicknames/address_forms/disclosure_points | first_locator | first_illustration_locator_or_NONE | age_status | confidence`. Immutable WFMY-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A reading is recorded only from ruby, an attributable official listing or an unambiguous spoken identification, never from an ordinary kanji reading or inference. An official Latin-script form is recorded only with the references checked and their scope; an unsuccessful search establishes only what those sources showed.

**Age status:** `STATED (age or birth date, with locator) | SCHOOL_STAGE_STATED (year or stage, with locator) | ADULT_ESTABLISHED (basis and locator) | UNVERIFIED`. The default is UNVERIFIED. An illustration, a school setting, a role label or genre convention does not change it. If the text displaces time, record the age status at each horizon where it is established; an age at one point in story time is not projected to another. A person whose status is UNVERIFIED is treated under the gate as of unknown age.

**State:** `event_id | subject | unit/chapter/horizon | story_time_position | experiential_position_if_different | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer_or_narrator | narration_only_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, TEMPORAL_DISPLACEMENT, REVEALED_NOT_NEW, UNRESOLVED. TEMPORAL_DISPLACEMENT applies only where the chronology ledger records a displacement the text establishes. The narration-only flag marks states known only through a narrator's or focal character's account, with no independent conduct or speech.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | story_time_position | experiential_position_if_different | disclosure_chapter | reader_horizon | source_layer/confidence | prior_event | chronology_record_ref_or_NONE | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Reader knowledge and each person's knowledge are recorded separately. Knowledge of events in the world's future that a person carries from their own past is recorded as BELIEVES until the outcome is established, linked to a knowledge-use record in the chronology ledger.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | from_party_experiential_position | to_party_experiential_position | expressed_position | shown_conduct | recipient_response | narrated_account_and_focalizer | inferred_state/confidence | knowledge/power/status/age_asymmetry | content_flag_ref_or_NONE | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Where two parties stand at different experiential points, each edge records its own party's history; shared history is not assumed. No edge is typed romantic before the text establishes it, and an edge touching gate-restricted material carries only its category and flag reference.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/SCHOOL/WORK/FAMILY/LEISURE/HEIGHTENED/MIXED) | opportunity | behavior/inaction | layer(NARRATION/DIALOGUE/THOUGHT/FREE_INDIRECT/WRITTEN_MESSAGE) | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register, and narration register belongs to the narrator, not automatically to the focal character's speech. No sample quotes gate-restricted material.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | spelling_check_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted tranche or volume reading. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history. A spelling or reading correction that changes identity or attribution uses the substantive correction route, not an editorial substitution.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school or work, family, leisure and heightened contexts, interlocutor variety, narration-only states, story-time versus experiential placement, age statuses, source layers and contradictory cases.
