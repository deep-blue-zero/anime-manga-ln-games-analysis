---
title: "Misumisou — people, relationships and expression"
series: misumisou
artifact_id: MSMS_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: MSMS-G1
version: "1.0"
status: canonical
authority_scope: "Typed identity, state, knowledge, group-affiliation, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese complete-edition (完全版) volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/misumisou/MSMS_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge / affiliation events | 0 / 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Heightened rendering, a character's account of someone's motive, an outside summary, an adaptation or a real case cannot substitute for person-level evidence. Every record follows the method's [content-handling rules](MSMS_ANALYTICAL_METHOD.md#content-handling-harm-involving-minors): harm a person does or suffers is recorded by category and locator, in the [harm, response and page-form ledger](MSMS_HARM_RESPONSE_AND_PAGE_FORM_LEDGER.md), and linked here rather than described.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | descriptive_handle_before_naming | nicknames/aliases/disclosure_points | stated_age_or_school_year_and_locator | minor_status (STATED_MINOR/STATED_ADULT/UNSTATED) | first_locator | identity_uncertainty | confidence`. Immutable MSMS-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Age and minor status are recorded only as the source states or plainly shows them; otherwise UNSTATED, never estimated from appearance. A person whose name or identity is withheld keeps one key from first appearance, with the naming recorded as a disclosure point; a later revelation that two figures are one person, or one figure is two, is a correction with history, not a silent merge.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | heightened_rendering_flag | change_cause | supporting_locators | counterevidence/alternative | harm_or_response_record_links | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, HARM_EXPERIENCED, HARM_COMMITTED, REVEALED_NOT_NEW, UNRESOLVED. The heightened-rendering flag marks states shown only through distorted, abstract or dread imagery. HARM_EXPERIENCED and HARM_COMMITTED mark changes the pages tie to a recorded harm event; the tie is a claim with its basis, and the state is described through behavior, speech, thought and framing, without diagnosis.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. Knowledge of a harm event (who learns of it, when and how) links that event's record, because whether a response or an inaction is meaningful depends on it.

**Group affiliation:** `affiliation_id | subject | group (class, peer circle, family, school, institution, community or other as shown) | position_or_role_in_group_as_shown | unit/chapter/horizon | how_shown | valid_from/until | evidence_layer/confidence | prior_record | locators/claims`. Affiliation states membership and standing, not conduct; conduct within a group is recorded per event in the harm and response records. A group handle never stands in for its named members once they are known. This schema serves the commissioning content note; if the first-volume review finds group dynamics are not a recurring question, it stays empty and the decision is recorded below.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/age/group_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Fear, loyalty, dependence, resentment or care in one direction says nothing by itself about the other.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/caption/document/effect/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address, self-reference, politeness, dialect, insult) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register. Abusive speech is sampled briefly and only where register is the point, with a gloss.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary and crisis contexts, interlocutor variety, source layers, knowledge states at their own horizons, group affiliation against named conduct, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| MSMS-PH-001 | 2026-12-11 | Initialized identity, state, knowledge, group-affiliation, directed-edge, expression and qualification schemas | No person, relationship or affiliation finding |
