---
title: "After the Rain — people, relationships and expression"
series: after-the-rain
artifact_id: ATR_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: ATR-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese main-series volumes 01-10 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/after-the-rain/ATR_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 of 10 supplied |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / declared-feeling events / Japanese or ordinary samples | 0 / 0 / 0 |
| Romantic feeling | UNVERIFIED; title cue only |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A title cue, genre convention, remembered adaptation or outside synopsis cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | nicknames/address_forms/disclosure_points | first_locator | confidence`. Immutable ATR-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Names and ages are recorded only as the pages state them, with the locator; no name, age or role is imported from an adaptation or translation.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | comic_presentation_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, ASPIRATION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. ASPIRATION marks a change in what a person is shown to want or pursue. The comic-presentation flag marks states shown only through exaggerated or symbolic rendering.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Whether a person knows of another's feeling is recorded per knower, at the horizon where the pages show it, never as shared knowledge by default.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | feeling_or_position_as_shown | channel(DECLARED/SHOWN/THOUGHT/REPORTED_BY_OTHER/INFERRED) | shown_conduct | recipient_response(ACCEPTS/DECLINES/DEFERS/DEFLECTS/SILENT/UNAWARE/UNRESOLVED) | inferred_state/confidence | age/role/authority/knowledge_asymmetry_as_established | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A declaration opens an edge from the declarer only; the recipient's response is recorded on the declarer's edge, and the recipient's own feeling, if any, is a separate edge with its own evidence. An asymmetry field records what the pages establish and carries no judgment.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/PRIVATE/PUBLIC/CHARGED/MIXED, plus the settings the pages actually show) | opportunity | behavior/inaction | speech/thought/caption/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. CHARGED marks an encounter the pages frame as consequential for a relationship; it is assigned from the pages, not from genre expectation. Missing opportunity is GAP. Private thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. An assessment boundary short of the supplied ten volumes states that limit explicitly.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, private, public and charged contexts, interlocutor variety, source layers and contradictory cases, check that each declared feeling and each response stays on its own edge, and test whether romance convention or adaptation memory has filled a gap the pages left open.
