---
title: "Otaku Doryo to Giso Kekkon — people, relationships and expression"
series: otaku-doryo-to-giso-kekkon
artifact_id: ODGK_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: ODGK-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese main-series volumes 01-04 import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/otaku-doryo-to-giso-kekkon/ODGK_PERSON_RELATIONSHIP_LEDGER.md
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

Each record links full causal prose and exact witness support. Comic rendering, a running gag, a performance staged for others, the title's premise or remembered prose-original material cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | nicknames/handles/aliases/disclosure_points | workplace_role_as_source_established | first_locator | confidence`. Immutable ODGK-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A surname change, married name or name used only inside a performance is recorded as an alias with its frame and disclosure point, not as a new person or as proof of a legal change.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | frame(PRIVATE/STAGED_FOR_AUDIENCE/MIXED/UNRESOLVED) | evidence_layer/confidence | comic_presentation_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, ARRANGEMENT, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The comic-presentation flag marks states shown only through exaggerated rendering.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Knowledge about the marriage's pretense or about a hobby identity is recorded in the [arrangement and disclosure ledger](ODGK_ARRANGEMENT_AND_DISCLOSURE_LEDGER.md) and cross-referenced here rather than duplicated.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | frame(PRIVATE/STAGED_FOR_AUDIENCE/MIXED/UNRESOLVED) | audience_present | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/seniority_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. An edge recorded in a staged frame says what was performed; an inferred felt state from a staged frame needs an argued slippage reading with its rival.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/WORK/HOUSEHOLD/HOBBY/STAGED_PUBLIC/MIXED) | opportunity | behavior/inaction | speech/thought/caption/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address term, self-reference, politeness level, slang or jargon) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register, and speech inside a performance is not a private speech habit.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction, frame and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, workplace, household, hobby and staged-public contexts, interlocutor variety, source layers and contradictory cases.
