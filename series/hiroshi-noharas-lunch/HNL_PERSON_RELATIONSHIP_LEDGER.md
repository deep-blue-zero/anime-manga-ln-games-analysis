---
title: "Style of Hiroshi Nohara's Lunch — people, relationships and expression"
series: hiroshi-noharas-lunch
artifact_id: HNL_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_PERSON_RELATIONSHIP_LEDGER.md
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
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Comic rendering, a monologue's self-description, a running gag, or anything remembered from クレヨンしんちゃん or an adaptation cannot substitute for person-level evidence. A person known from the parent work is recorded only from the supplied pages, with names, relations and circumstances as those pages establish them.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | nicknames/aliases/forms_of_address/disclosure_points | first_paratext_locator | first_narrative_locator | confidence`. The title names 野原ひろし; that is paratext, and the identity record still needs a narrative locator. Immutable HNL-P0001-style project keys are assigned only after inspection; they are not global discovery IDs.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints (time, money, company, work) | evidence_layer/confidence | comic_presentation_flag | monologue_only_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The comic-presentation flag marks states shown only through exaggerated rendering; the monologue-only flag marks states asserted only in the subject's own monologue.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | setting (WORK/MEAL/DOMESTIC/OTHER) | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/seniority_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A one-chapter encounter with staff or a stranger stays local unless it recurs or changes something.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/WORK/MEAL/DOMESTIC/MIXED) | opportunity | behavior/inaction | speech/thought/monologue/caption/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought and monologue are not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the checkpoint manifest unless the absence itself matters. At checkpoints, check ordinary, work, meal and domestic contexts, interlocutor variety across hierarchy, source layers including monologue against conduct, contradictory cases, and whether any record rests on parent-work memory rather than the pages.
