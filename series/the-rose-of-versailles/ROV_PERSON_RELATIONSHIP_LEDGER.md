---
title: "The Rose of Versailles — people, relationships and expression"
series: the-rose-of-versailles
artifact_id: ROV_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: ROV-G1
version: "1.1"
status: canonical
authority_scope: "Typed identity and position, state, knowledge, whereabouts and vital-status, presentation, directed-edge, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/the-rose-of-versailles/ROV_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / position / state / knowledge / whereabouts and vital-status events | 0 / 0 / 0 / 0 / 0 |
| Presentation records / directed edges / address records / Japanese or ordinary samples | 0 / 0 / 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Decorative rendering, a rumour, a letter's claim, a title or uniform, an adaptation's version of a person, outside biography of a real person or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Record IDs:** people `ROV-Pnnnn`; position `ROV-PO-nnnn`; state `ROV-S-nnnn`; knowledge `ROV-K-nnnn`; whereabouts and vital status `ROV-V-nnnn`; presentation `ROV-PR-nnnn`; directed edges `ROV-E-nnnn`; address `ROV-AD-nnnn`; ordinary and expression samples `ROV-O-nnnn`; qualification `ROV-QL-nnnn`. IDs are never reused.

**Identity:** `subject_key | source_name (with ruby) | kana_reading and its basis | latin_form (PRINTED/PROJECT_FORM) | name_status (VERIFIED/UNRESOLVED) | preferred_name | descriptive_handle_before_naming | titles/epithets/aliases/disclosure_points | REAL_PERSON_NAMED_ON_PAGE/FICTIONAL_OR_UNMARKED | presence_by_horizon (DIRECT/ACCOUNT_ONLY/BOTH) | ages_shown | first_locator | identity_uncertainty | confidence`. Immutable ROV-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. REAL_PERSON_NAMED_ON_PAGE records only that the page names a person the analyst recognizes as historical; the record and every claim about that person concern the work's portrayal, and outside biography is an OUTSIDE_CONTEXT note at most. ACCOUNT_ONLY marks a person who, at that horizon, reaches the reader only through others' accounts. A later revelation that two figures are one, or one figure is two, is a correction with history, not a silent merge. A person who also appears in `series/dear-brother/` would still be a separate subject here; no identity is shared across the two projects.

**Position:** `event_id | subject | unit/chapter/horizon | event_time | title/office/rank/unit/estate/household/origin_as_presented | channel (caption, dialogue, document, uniform or insignia as drawn, apparatus) | prior_event | change (BIRTH_OR_INHERITANCE, APPOINTMENT, PROMOTION, MARRIAGE, ENNOBLEMENT, DISMISSAL, LOSS_OF_POSITION, ROLE_CHOSEN, ROLE_IMPOSED, OTHER) | locators/claims`. Titles, offices and ranks are the page's, in source form with a descriptive gloss; insignia or costume read from the drawing are recorded with confidence and never resolved from outside knowledge.

**State:** `event_id | subject | unit/chapter/horizon | event_time | age_shown | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/circumstance_induced | trigger/stakes/constraints (including etiquette, family or orders) | evidence_layer/confidence | rendering_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, OBLIGATION, CIRCUMSTANCE, LOSS, AGE, REVEALED_NOT_NEW, UNRESOLVED. OBLIGATION marks a change the pages attribute to court, family, office or orders, kept apart from the person's own choice until the page shows how the two relate. CIRCUMSTANCE marks illness, injury, imprisonment or hardship. LOSS links the vital-status or position record. The rendering-register flag marks states shown only through decorative or heightened rendering.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/CONCEALS/UNKNOWN | how_acquired (witnessed, told, letter or document, rumour, inferred) | source_person_or_account | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds. Reader knowledge, knowledge supplied by historical narration and character knowledge stay in separate fields.

**Whereabouts and vital status:** `event_id | subject | unit/chapter/horizon | event_time | place_as_shown_or_named | PRESENT/ABSENT/IMPRISONED/EXILED/MISSING/DEAD_SHOWN/DEAD_REPORTED_BY/SURVIVED_SHOWN/SURVIVED_REPORTED_BY/UNKNOWN | whose_account | evidence_layer/confidence | prior_event | account/action records | locators/claims`. A death, imprisonment or survival reported by a character, a rumour or historical narration is recorded with that source until the pages show it. A person not seen again is UNKNOWN, not dead. The fate of a real person is never filled from general history.

**Presentation:** `presentation_id | subject | unit/chapter/horizon | age_shown | dress/uniform/appearance_as_drawn | role_or_office_as_presented | self_reference_and_speech_forms (with audience) | address_and_description_by_others (who, term) | others' recognition/misrecognition | subject's own account (SELF_REPORT, audience) | assigned/chosen/imposed | channel | locators/claims`. Recorded in the pages' own terms. No modern identity category is assigned, and identity, desire or self-understanding is not inferred from dress, speech style or another person's remark alone. A change of dress, role or address is a dated record, not a revision of earlier ones.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | written_position (letter/diary) | recipient_response | inferred_state/confidence | rank/estate/age/kinship/marriage/service/knowledge_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Rank, kinship, marriage, service or courtly form does not by itself establish love, loyalty, respect or resentment in either direction. Spoken, written and reported positions are recorded separately.

**Address:** `address_id | speaker_or_writer | addressee | term (source form with ruby) | channel (speech/letter/thought) | title/rank/name/kinship/honorific/endearment/UNRESOLVED | politeness_level | basis | unit/horizon | change_from_prior | locators`. A change in how one person addresses another is a candidate relationship or status event, recorded with its context, not assumed to mark feeling.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/FAMILY/COURT/DUTY/PUBLIC/CRISIS/MIXED) | kind (CONDUCT/PREFERENCE/HABIT/SKILL/SPEECH) | opportunity | behavior/inaction | speech/thought/letter/caption/effect/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (honorific and humble forms, title address, self-reference, sentence-final forms, command form, katakana or foreign terms) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought and letter voice are not spoken register. Speech to royalty, a superior, a peer, a subordinate, a servant, family and a commoner are compared as separate interlocutor classes.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. A portrait of a real person named on the page states that it is the work's portrayal.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction, age and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, family, court, duty and crisis contexts, interlocutor and rank variety, ages shown, source layers (speech, thought, letter, rumour, narration), knowledge, position, presentation and vital states at their own horizons, people known only through accounts, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| ROV-PH-001 | 2026-12-11 | Initialized identity, position, state, knowledge, whereabouts and vital-status, presentation, directed-edge, address, expression and qualification schemas | No person, relationship, position, presentation or loss finding |
