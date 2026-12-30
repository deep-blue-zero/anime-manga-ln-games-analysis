---
title: "The Eternal Zero — people, relationships and expression"
series: the-eternal-zero
artifact_id: ETZ_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: ETZ-G1
version: "1.1"
status: canonical
authority_scope: "Typed identity and affiliation, state, knowledge, whereabouts and vital-status, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese manga volumes 01-05 metadata verified; no narrative admission or inspection"
canonical_home: series/the-eternal-zero/ETZ_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / affiliation / state / knowledge / whereabouts and vital-status events | 0 / 0 / 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Heightened rendering, a teller's account of someone, a rank or uniform, the novel, the film, outside biography of a real person or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name (printed script) | reading (kana or UNKNOWN) | reading_evidence (RUBY/LISTING_IN_EDITION/NONE + locator) | latin_form (VERIFIED_OFFICIAL/PROJECT_TRANSLITERATION/NONE + basis) | name_conflicts | preferred_name | descriptive_handle_before_naming | nicknames/aliases/disclosure_points | REAL_PERSON_NAMED_ON_PAGE/FICTIONAL_OR_UNMARKED | presence_by_horizon (DIRECT/ACCOUNT_ONLY/BOTH) | time_layers_present | first_locator | identity_uncertainty | confidence`. Immutable ETZ-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A subject whose name or identity is withheld keeps one key from first appearance, with the naming recorded as a disclosure point. REAL_PERSON_NAMED_ON_PAGE records only that the page names a person the analyst recognizes as historical; the record and every claim about that person concern the work's portrayal, and outside biography is an OUTSIDE_CONTEXT note at most. ACCOUNT_ONLY marks a person who, at that horizon, reaches the reader only through others' accounts. A later revelation that two figures are one, or one figure is two, is a correction with history, not a silent merge.

**Affiliation:** `event_id | subject | unit/chapter/horizon | time_layer | event_time | rank/unit/role/posting_as_presented | channel (caption, dialogue, document, uniform or insignia as drawn, apparatus) | prior_event | change (ENLISTMENT, POSTING, TRANSFER, PROMOTION, DEMOTION, DISCHARGE, CIVILIAN_ROLE, OTHER) | locators/claims`. Rank, unit and role are the page's; insignia read from the drawing are recorded with confidence and never resolved from outside knowledge.

**State:** `event_id | subject | unit/chapter/horizon | time_layer | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/circumstance_induced | trigger/stakes/constraints (including orders) | evidence_layer/confidence | heightened_rendering_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, ORDERS, CIRCUMSTANCE, LOSS, AGE, REVEALED_NOT_NEW, UNRESOLVED. ORDERS marks a change the pages attribute to an order or institutional demand, kept apart from the person's own choice until the page shows how the two relate. CIRCUMSTANCE marks injury, exhaustion, hunger or the strain of combat. LOSS marks a change following a death, disappearance or parting, with the vital-status record linked. AGE marks a person shown at different ages across time layers; a person in a later frame and the same person in a recalled scene keep separate state events.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired (witnessed, told, account, letter or document, inferred) | event_time | time_layer | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. A belief formed from an account links the account record.

**Whereabouts and vital status:** `event_id | subject | unit/chapter/horizon | time_layer | event_time | place_as_shown_or_named | PRESENT/ABSENT/MISSING/BELIEVED_MISSING_BY/DEAD_SHOWN/DEAD_REPORTED_BY/SURVIVED_SHOWN/SURVIVED_REPORTED_BY/UNKNOWN | whose_account | evidence_layer/confidence | prior_event | account/action records | locators/claims`. A person reported dead, missing or surviving by one character is DEAD_REPORTED_BY, BELIEVED_MISSING_BY or SURVIVED_REPORTED_BY that character until the pages show it. A person not seen again is UNKNOWN, not dead. The manner of a death, as shown or as reported, is linked to the action or account record, never filled from the novel, the film or history.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | time_layer | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | rank/age/kinship/dependence/knowledge_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Rank, kinship or service in the same unit does not by itself establish respect, loyalty, affection or resentment in either direction. An edge reported only through a third party's account is recorded with that teller.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | time_layer | situation(ORDINARY/COMBAT/DUTY/MIXED) | kind(SPEECH/HABIT/PREFERENCE/SKILL/ORDINARY_ACT/OTHER) | opportunity | behavior/inaction | speech/thought/caption/letter/document/effect/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (rank and address terms, self-reference, honorifics, command or report form, period or regional speech, technical vocabulary) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register. Speech to a superior, a subordinate, a peer, family and a civilian are compared as separate interlocutor classes.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. A portrait of a person known chiefly through accounts states which tellers it rests on.

Event IDs run `ETZ-AF0001` for affiliation, `ETZ-ST0001` for state, `ETZ-K0001` for knowledge, `ETZ-W0001` for whereabouts and vital status, `ETZ-E0001` for directed relationships, `ETZ-S0001` for samples and `ETZ-QL0001` for qualification.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction, time layer and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, duty and combat contexts, interlocutor and rank variety, time layers, source layers, knowledge, affiliation, whereabouts and vital states at their own horizons, people known only through accounts, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| ETZ-PH-001 | 2026-12-11 | Initialized identity, affiliation, state, knowledge, whereabouts and vital-status, directed-edge, expression and qualification schemas | No person, relationship, affiliation, whereabouts or loss finding |
| ETZ-PH-002 | 2026-12-30 | Added name-evidence fields, sample kind and event ID patterns after the independent foundation review | Schema only; no finding |
