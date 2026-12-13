---
title: "Shoegazer no Kanojo — people, relationships and expression"
series: shoegazer-no-kanojo
artifact_id: SGNK_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: SGNK-G1
version: "1.1"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge and relationship-frame, expression and qualification schemas; zero findings"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/shoegazer-no-kanojo/SGNK_PERSON_RELATIONSHIP_LEDGER.md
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
| Relationship frames verified | NONE; romance is a title expectation only |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Rendered presentation, the title's wording, a genre convention, real-world music knowledge or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | descriptive_handle_before_naming | nicknames/aliases/disclosure_points | first_locator | identity_uncertainty | confidence`. Immutable SGNK-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. The title's 彼女 is a pronoun or relational word, not a name: a descriptive handle is used only until the pages name the person, and the naming is recorded as a disclosure point. Which person, if any, the title's シューゲイザー or 彼女 designates is a claim with evidence, not an identity field filled from the title.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | rendered_presentation_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The rendered-presentation flag marks states shown only through exaggerated, abstract or textured imagery, including imagery that accompanies music.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. Knowledge of another person's feelings is recorded like any other knowledge: a feeling the reader learns from one character's thought is not known to anyone else until the pages show it reaching them.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | frame_as_named (by whom) | frame_as_shown | romantic_or_intimate_signal (NONE/STATED/SHOWN/UNRESOLVED) | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/age/seniority_asymmetry | shared_music_or_taste_link | prior_edge | counterevidence/alternative | claims/reading/locators`. Frame values include FRIENDSHIP, ROMANTIC, BANDMATE, CLASSMATE_OR_COLLEAGUE, FAMILY, RIVAL, MENTOR, FAN and UNRESOLVED, and may combine. A frame named by one participant or by onlookers is that person's account. Record a signal only as stated (identify the speaker) or shown (describe the conduct). If its status is unclear, use UNRESOLVED. An inferred relationship frame belongs in a linked RELATIONSHIP claim with its warrant and strongest rival, not in the signal field. Neither the title nor a genre convention establishes a romantic frame. Where either person is a minor, intimate signals record only what the source depicts. Reverse edges need independent support; no reciprocal state is filled automatically.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/SCHOOL_OR_WORK/LISTENING/PRACTICE/PERFORMANCE/MIXED) | opportunity | behavior/inaction | speech/thought/caption/message/lyric/effect/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address, self-reference, politeness, sentence endings, loanwords and music terms, stammering, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register. A lyric a character writes or sings is recorded with its layer and is not by itself evidence of that character's own feeling.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school or work, listening, practice and performance contexts, interlocutor variety, source layers, knowledge and relationship-frame states at their own horizons, and contradictory cases. Use NONE only when the inspected scope supports absence of a signal, not merely because a romantic frame is unconfirmed. Record the scope at the first-volume review. Assess later evidence at its own horizon without overwriting earlier records.

| History ID | Date | Operation | Result |
|---|---|---|---|
| SGNK-PH-001 | 2026-12-11 | Initialized identity, state, knowledge, directed-edge and relationship-frame, expression and qualification schemas | No person or relationship finding |
| SGNK-PH-002 | 2026-12-12 | Separated stated or shown signals from inferred relationship frames; bounded absence to the inspected horizon | Schema only; no evidence or finding added |
