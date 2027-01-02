---
title: "Shitto Tantei no Hebiya-san — people, relationships and expression"
series: shitto-tantei-no-hebiya-san
artifact_id: STH_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: STH-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, age-status, knowledge, directed-edge, appraisal, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel volumes 01-03 import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/shitto-tantei-no-hebiya-san/STH_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Ages and school or work status | UNVERIFIED; no person identified |
| Directed edges / appraisal records | 0 / 0 |
| Japanese or ordinary samples | 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Narration about a person, an illustration of them, the title's wording or an outside summary cannot substitute for person-level evidence. The title names a person called 蛇谷 with さん; that person's role, gender, age and relation to anyone else are recorded only once the text establishes them.

## Typed schemas

**Identity:** `subject_key | source_name | reading_if_given | preferred_name | nicknames/address_forms/disclosure_points | age_or_status_as_text_gives_it | age_status(STATED/IMPLIED_BY_SETTING/UNKNOWN) | age_basis_locator | first_locator | first_illustration_locator_or_NONE | confidence`. Immutable STH-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A name's reading is recorded only where ruby or the text supplies it. Age status defaults to UNKNOWN; an illustration, a genre convention or an outside source never sets it. Only STATED can establish an adult. Every IMPLIED_BY_SETTING status is handled as UNKNOWN, and a school setting is recorded as IMPLIED_BY_SETTING and treated as a possible minor, under the method's [sensitive-content and age gate](STH_ANALYTICAL_METHOD.md#sensitive-content-age-and-consent).

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer_or_narrator | narration_only_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The narration-only flag marks states known only through a narrator's or focal character's account, with no independent conduct or speech.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired(witnessed/told/deduced/found/other) | event_time | disclosure_chapter | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Reader knowledge and each person's knowledge are recorded separately; a deduction is recorded as BELIEVES or SUSPECTS until the text confirms it, and links to the inference record in the [narration, investigation and illustration ledger](STH_NARRATION_INVESTIGATION_AND_ILLUSTRATION_LEDGER.md) where one exists.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | recipient_response | narrated_account_and_focalizer | inferred_state/confidence | knowledge/power/status/age_asymmetry | appraisal_ref_or_NONE | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. An age asymmetry is recorded only from established age status; where either party's age is unknown the field says so.

**Appraisal (attributed jealousy or envy):** `appraisal_id | subject | attributed_by(SELF/NARRATOR/OTHER:<key>/ANALYST_INFERENCE) | unit/chapter/horizon | valued_relation_or_object | perceived_rival_or_threat | Japanese_term_as_printed_or_NONE | expressed_conduct | each_party's_uptake_with_evidence | subject's_own_account_or_NONE | evidence_label/confidence | prior_appraisal | counterevidence/alternative | locators/claims`. An attribution by one person is that person's account at one horizon; it is not the subject's state until conduct or the subject's own account supports it, and a later attribution appends rather than overwrites. The Japanese term is recorded as printed and glossed from its passage, never mapped from the title. This schema is conditional: if the first role-gap review finds no recurring attributions, it closes as NOT_APPLICABLE with that review's reference.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/SCHOOL/WORK/LEISURE/INVESTIGATION/HEIGHTENED/MIXED) | opportunity | behavior/inaction | layer(NARRATION/DIALOGUE/THOUGHT/FREE_INDIRECT/WRITTEN_MESSAGE) | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. SCHOOL, WORK and INVESTIGATION are provisional and are replaced by the settings the text actually shows. Missing opportunity is GAP. Private thought is not spoken register, and narration register belongs to the narrator, not automatically to the focal character's speech.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history. A correction that changes a person's age status triggers review of every content flag and claim that depended on it.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school or work, leisure, investigative and heightened contexts, interlocutor variety, narration-only states, attributed appraisals without independent support, source layers and contradictory cases, and test whether a genre convention or the title has filled a gap the text left open.
