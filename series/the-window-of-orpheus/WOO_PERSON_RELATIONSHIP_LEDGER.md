---
title: "The Window of Orpheus — people, relationships and expression"
series: the-window-of-orpheus
artifact_id: WOO_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: WOO-G1
version: "1.0"
status: canonical
authority_scope: "Typed identity and presented-identity, position, state, knowledge, whereabouts and vital-status, directed-edge, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese volumes 01-18 metadata verified; no narrative admission or inspection"
canonical_home: series/the-window-of-orpheus/WOO_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / presented-identity / position / state / knowledge / whereabouts and vital-status events | 0 / 0 / 0 / 0 / 0 / 0 |
| Directed edges / address records / Japanese or ordinary samples | 0 / 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Decorative rendering, a teller's account of someone, a letter's claim, a rumour, a participant's verdict on someone's music, outside knowledge of the story, outside biography of a real person or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name (katakana or other source form) | preferred_name | descriptive_handle_before_naming | nicknames/titles/forms_of_name/aliases/disclosure_points | REAL_PERSON_NAMED_ON_PAGE/FICTIONAL_OR_UNMARKED | presence_by_horizon (DIRECT/ACCOUNT_ONLY/BOTH) | first_locator | identity_uncertainty | confidence`. Immutable WOO-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A subject whose name or identity is withheld keeps one key from first appearance, with the naming recorded as a disclosure point. A romanized name is a working label; variant katakana spellings are one identity only where the pages establish it. REAL_PERSON_NAMED_ON_PAGE records only that the page names a person the analyst recognizes as historical; every record and claim about that person concerns the work's portrayal, and outside biography is an OUTSIDE_CONTEXT note at most. A later revelation that two figures are one, or one figure is two, is a correction with history, not a silent merge.

**Presented identity:** `event_id | subject | unit/part/chapter/horizon | audience (named person, group, public, reader) | presented_as (name, family or parentage, social role, nationality, gender presentation or other attribute as shown to that audience) | disclosed_otherwise_as | who_knows_otherwise | basis (shown, told, document, inferred) | concealment_evidence | prior_event | disclosure_record | locators/claims`. Concealment requires evidence that the subject knows and withholds; a mistaken belief held by the subject is a knowledge record, not concealment. The reader's horizon and each character's horizon stay in separate fields. A later disclosure appends a record tagged REVEALED_NOT_NEW; it never rewrites what an earlier horizon showed.

**Position:** `event_id | subject | unit/part/chapter/horizon | event_time | place | class/family_standing/institution/role/allegiance_as_presented | channel (caption, dialogue, document, dress or insignia as drawn, apparatus) | prior_event | change (ENROLMENT, DEPARTURE, EMPLOYMENT, PATRONAGE, MARRIAGE, INHERITANCE, DISINHERITANCE, MEMBERSHIP, ALLEGIANCE_CHANGE, ARREST, RELEASE, EXILE, OTHER) | locators/claims`. Class, institution and allegiance are the page's; dress or insignia read from the drawing are recorded with confidence and never resolved from outside knowledge.

**State:** `event_id | subject | unit/part/chapter/horizon | place/event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/circumstance_induced | trigger/stakes/constraints | evidence_layer/confidence | rendering_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, POLITICAL_EVENT, CIRCUMSTANCE, HEALTH, LOSS, AGE, ART, REVEALED_NOT_NEW, UNRESOLVED. POLITICAL_EVENT marks a change the pages attribute to a public event, kept apart from the person's own choice until the page shows how the two relate. CIRCUMSTANCE marks poverty, imprisonment, injury or displacement. LOSS marks a change following a death, disappearance or parting, with the vital-status record linked. ART marks a change the pages tie to music or another art (a performance, a failure, a lesson, a verdict). AGE marks a person shown at different ages; widely separated horizons keep separate state events. The rendering-register flag marks states shown only through decorative or heightened rendering.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/CONCEALS/UNKNOWN | how_acquired (witnessed, told, account, letter or document, rumour, tale, inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds. A belief formed from an account or tale links that record. Reader knowledge and character knowledge stay in separate fields.

**Whereabouts and vital status:** `event_id | subject | unit/part/chapter/horizon | event_time | place_as_shown_or_named | PRESENT/ABSENT/MISSING/BELIEVED_MISSING_BY/IMPRISONED_SHOWN/IMPRISONED_REPORTED_BY/DEAD_SHOWN/DEAD_REPORTED_BY/SURVIVED_SHOWN/SURVIVED_REPORTED_BY/UNKNOWN | whose_account | evidence_layer/confidence | prior_event | account records | locators/claims`. A person reported dead, missing, imprisoned or surviving by one character is recorded as reported by that character until the pages show it. A person not seen again is UNKNOWN, not dead. The manner of a death, as shown or as reported, is linked to the account or depicted-history record, never filled from outside knowledge of the story or from history.

**Directed relationship:** `event_id | from | to | unit/part/chapter/horizon | expressed_position | shown_conduct | written_position (letter/diary) | musical_interaction (shown or asserted, if any) | recipient_response | inferred_state/confidence | knowledge/power/class/age/kinship/dependence/allegiance_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Written and spoken positions are recorded separately. Kinship, class, a shared teacher or instrument, or a shared cause does not by itself establish affection, rivalry, loyalty or resentment in either direction. An edge reported only through a third party's account is recorded with that teller.

**Address:** `address_id | speaker_or_writer | addressee | term (source form) | channel (speech/letter/thought) | depicted_language_if_marked | kinship/honorific/title/name/nickname/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. Kinship terms such as おにいさま or おねえさま can name a kinship relation or serve as honorific address for an older person who is not kin; which one a term marks, and toward whom, is established from page evidence. Japanese honorifics and titles render address among people the pages may present as Europeans; they are recorded as the work's rendering, not as evidence of an in-world European form of address unless the pages give one.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | place | situation(ORDINARY/SCHOOL/FAMILY/PRACTICE/PERFORMANCE/SOCIAL_EVENT/POLITICAL/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/letter/caption/effect/ruby/European_script_layer | depicted_language_if_marked | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address terms, self-reference, honorifics, sentence endings, class- or gender-marked forms, role language, dialect) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought and letter voice are not spoken register. Speech to family, teachers, peers, superiors, servants, strangers and political associates are compared as separate interlocutor classes.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. A portrait of a person known chiefly through accounts states which tellers it rests on.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction, place and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At each checkpoint, check ordinary, school, family, practice, performance, political and crisis contexts, interlocutor and class variety, places and time jumps, source layers (speech, thought, letter, account, rumour), knowledge, presented identity, position, whereabouts and vital states at their own horizons, people known only through accounts, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| WOO-PH-001 | 2026-12-11 | Initialized identity, presented-identity, position, state, knowledge, whereabouts and vital-status, directed-edge, address, expression and qualification schemas | No person, relationship, identity, position, whereabouts or loss finding |
