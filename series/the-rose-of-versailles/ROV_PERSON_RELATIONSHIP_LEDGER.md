---
title: "The Rose of Versailles — people, relationships and expression"
series: the-rose-of-versailles
artifact_id: ROV_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: ROV-G1
version: "1.5"
status: canonical
authority_scope: "Typed identity, position, state, knowledge, whereabouts, presentation, directed-edge, address, expression and qualification schemas, controls, corrections, history and current index through volumes 01-02; the records are in ledgers/"
source_boundary: "Japanese volumes 01-02 accepted; nothing later admitted"
canonical_home: series/the-rose-of-versailles/ROV_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 2 / 2 |
| Established people / position / state / knowledge / whereabouts and vital-status events | 53 / 43 / 62 / 57 / 22 |
| Presentation records / directed edges / address records / Japanese or ordinary samples | 24 / 109 / 27 / 114 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Decorative rendering, a rumour, a letter's claim, a title or uniform, an adaptation's version of a person, outside biography of a real person or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Record IDs:** people `ROV-Pnnnn`; position `ROV-PO-nnnn`; state `ROV-S-nnnn`; knowledge `ROV-K-nnnn`; whereabouts and vital status `ROV-V-nnnn`; presentation `ROV-PR-nnnn`; directed edges `ROV-E-nnnn`; address `ROV-AD-nnnn`; ordinary and expression samples `ROV-O-nnnn`; qualification `ROV-QL-nnnn`. IDs are never reused.

**Identity:** `subject_key | source_name (with ruby) | kana_reading and its basis | latin_form (PRINTED/PROJECT_FORM) | name_status (VERIFIED/UNRESOLVED) | preferred_name | descriptive_handle_before_naming | titles/epithets/aliases/disclosure_points | outside_recognition (ANALYST_RECOGNIZES_NAME (OUTSIDE_CONTEXT)/FICTIONAL_OR_UNMARKED) | presence_by_horizon (DIRECT/ACCOUNT_ONLY/BOTH) | ages_shown | first_locator | identity_uncertainty | confidence`. Immutable ROV-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. ANALYST_RECOGNIZES_NAME (OUTSIDE_CONTEXT) records only that the analyst recognizes a printed name as that of a historical person. It is outside knowledge (ROV-OC-0001), supports nothing, and says nothing of what the page shows; FICTIONAL_OR_UNMARKED means only that no such recognition was made. The record and every claim about the person concern the work's portrayal, and outside biography is an OUTSIDE_CONTEXT note at most. A person without a printed name who matters to a record still gets a key, and a proposed identity with a named person stays an inference until the page settles it. ACCOUNT_ONLY marks a person who, at that horizon, reaches the reader only through others' accounts. A later revelation that two figures are one, or one figure is two, is a correction with history, not a silent merge. A person who also appears in `series/dear-brother/` would still be a separate subject here; no identity is shared across the two projects.

**Position:** `event_id | subject | unit/chapter/horizon | event_time | title/office/rank/unit/estate/household/origin_as_presented | channel (caption, dialogue, document, uniform or insignia as drawn, apparatus) | prior_event | change (BIRTH_OR_INHERITANCE, APPOINTMENT, PROMOTION, MARRIAGE, ENNOBLEMENT, DISMISSAL, LOSS_OF_POSITION, ROLE_CHOSEN, ROLE_IMPOSED, STANDING_DISCLOSED, RECOGNITION, FALSE_OR_UNPROVED_CLAIM, OTHER) | change_note | locators/claims`. The change cell holds one value; commentary goes in the change note. STANDING_DISCLOSED marks a standing that existed before the page tells it, and its note carries REVEALED_NOT_NEW. RECOGNITION marks another person's act of granting or denying a standing. FALSE_OR_UNPROVED_CLAIM marks a position held on a claim that the pages show to be false or leave unproved. Titles, offices and ranks are the page's, in source form with a descriptive gloss; insignia or costume read from the drawing are recorded with confidence and never resolved from outside knowledge.

**State:** `event_id | subject | unit/chapter/horizon | event_time | age_shown | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/circumstance_induced | trigger/stakes/constraints (including etiquette, family or orders) | evidence_layer/confidence | rendering_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor (as “V01 reading, section 12”)`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, OBLIGATION, CIRCUMSTANCE, LOSS, AGE, REVEALED_NOT_NEW, UNRESOLVED. OBLIGATION marks a change the pages attribute to court, family, office or orders, kept apart from the person's own choice until the page shows how the two relate. CIRCUMSTANCE marks illness, injury, imprisonment or hardship. LOSS links the vital-status or position record. The rendering-register flag marks states shown only through decorative or heightened rendering.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/CONCEALS/UNKNOWN | how_acquired (witnessed, told, letter or document, rumour, inferred) | source_person_or_account | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds. Reader knowledge, knowledge supplied by historical narration and character knowledge stay in separate fields.

**Whereabouts and vital status:** `event_id | subject | unit/chapter/horizon | event_time | place_as_shown_or_named | PRESENT/ABSENT/IMPRISONED/EXILED/MISSING/DEAD_SHOWN/DEAD_REPORTED_BY/SURVIVED_SHOWN/SURVIVED_REPORTED_BY/UNCONFIRMED/UNKNOWN | whose_account | evidence_layer/confidence | prior_event | account/action records | locators/claims`. A death, imprisonment or survival reported by a character, a rumour or historical narration is recorded with that source until the pages show it. UNCONFIRMED marks an outcome that a page suggests and nobody states. A person not seen again is UNKNOWN, not dead. The fate of a real person is never filled from general history.

**Presentation:** `presentation_id | subject | unit/chapter/horizon | age_shown | dress/uniform/appearance_as_drawn | role_or_office_as_presented | self_reference_and_speech_forms (with audience) | address_and_description_by_others (who, term) | others' recognition/misrecognition | subject's own account (SELF_REPORT, audience) | assigned/chosen/imposed | channel | locators/claims`. Recorded in the pages' own terms. No modern identity category is assigned, and identity, desire or self-understanding is not inferred from dress, speech style or another person's remark alone. A change of dress, role or address is a dated record, not a revision of earlier ones.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | written_position (letter/diary) | recipient_response | inferred_state/confidence | rank/estate/age/kinship/marriage/service/knowledge_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Rank, kinship, marriage, service or courtly form does not by itself establish love, loyalty, respect or resentment in either direction. Spoken, written and reported positions are recorded separately.

**Address:** `address_id | speaker_or_writer | addressee | term (source form with ruby) | channel (speech/letter/thought) | title/rank/name/kinship/honorific/endearment/UNRESOLVED | politeness_level | basis | unit/horizon | change_from_prior | locators`. A change in how one person addresses another is a candidate relationship or status event, recorded with its context, not assumed to mark feeling.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | interlocutor_class (ROYALTY/SUPERIOR/PEER/SUBORDINATE/SERVANT/FAMILY/COMMONER/STRANGER/NONE) | unit/state/horizon | situation (ORDINARY/FAMILY/COURT/DUTY/PUBLIC/CRISIS/MIXED) | kind (CONDUCT/PREFERENCE/HABIT/SKILL/SPEECH/THOUGHT) | opportunity | behavior/inaction | speech/thought/letter/caption/effect/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (honorific and humble forms, title address, self-reference, sentence-final forms, command form, katakana or foreign terms) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought and letter voice are not spoken register. Speech is compared by the class of the listener. ROYALTY is a member of the reigning house. SUPERIOR, PEER and SUBORDINATE follow rank or office as the pages present it, seen from the speaker. SERVANT is a person in household service, COMMONER a person without rank addressed by one who has it, and STRANGER a person the speaker does not know. NONE is for thought without a listener. Two values are allowed where rank and kinship meet or where one row has two listeners.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. A portrait of a real person named on the page states that it is the work's portrayal.

**Horizon, prior and lead row:** a horizon is written `VNN/iNNNN` and names the image by which the page has shown what the row states; a later end of validity or a later counterexample keeps its own image number. A row that continues an earlier edge, state or position gives that row's ID as its prior; where none exists the cell says “none recorded”, followed by any prose. From volume 02 one lead row describes an event, and every other row gives the lead row's ID and only what its own schema adds; volume 01 is not rewritten for this. A material fact that stands in a ledger and not in the reading is marked “ledger only”.

Record counts stand in the control table above. Records stand in one file per volume, listed under [Partitions](#partitions), in the order of these schemas; each row keeps the horizon at which it was written.

## Current index at V02/i0190

Rebuilt from the rows with each volume; IDs only, and no source for a claim. Position, state, whereabouts and presentation give the row with the latest horizon. Knowledge gives every row that no later row continues. Edges give the latest row for each counterpart; earlier ones are reached through its prior. Claims and open questions are those that name the person or are cited by one of the person's rows, so an empty cell means only that no such row was found.

| Person | Position | State | Knowledge | Whereabouts | Presentation | Edges out | Edges in | Samples | Claims | Open questions |
|---|---|---|---|---|---|---|---|---|---|---|
| Marie Antoinette (ROV-P0001) | ROV-PO-0043 | ROV-S-0045 | ROV-K-0001, ROV-K-0002, ROV-K-0004, ROV-K-0008, ROV-K-0009, ROV-K-0011, ROV-K-0027, ROV-K-0033, ROV-K-0036, ROV-K-0041, ROV-K-0052 | ROV-V-0001 | ROV-PR-0024 | ROV-E-0015, ROV-E-0028, ROV-E-0029, ROV-E-0035, ROV-E-0044, ROV-E-0053, ROV-E-0055, ROV-E-0071, ROV-E-0073, ROV-E-0081, ROV-E-0084, ROV-E-0085, ROV-E-0103, ROV-E-0108, ROV-E-0109 | ROV-E-0016, ROV-E-0027, ROV-E-0034, ROV-E-0045, ROV-E-0052, ROV-E-0054, ROV-E-0057, ROV-E-0068, ROV-E-0070, ROV-E-0072, ROV-E-0082, ROV-E-0083, ROV-E-0086 | ROV-O-0001, ROV-O-0002, ROV-O-0003, ROV-O-0004, ROV-O-0013, ROV-O-0020, ROV-O-0026, ROV-O-0027, ROV-O-0028, ROV-O-0029, ROV-O-0030, ROV-O-0049, ROV-O-0050, ROV-O-0051, ROV-O-0052, ROV-O-0053, ROV-O-0054, ROV-O-0080, ROV-O-0081, ROV-O-0082, ROV-O-0083, ROV-O-0084, ROV-O-0085, ROV-O-0086, ROV-O-0087, ROV-O-0088 | ROV-C0002, ROV-C0003, ROV-C0005, ROV-C0006, ROV-C0007, ROV-C0009, ROV-C0010, ROV-C0012, ROV-C0013, ROV-C0014, ROV-C0015, ROV-C0016, ROV-C0018, ROV-C0019, ROV-C0020, ROV-C0022, ROV-C0025, ROV-C0027, ROV-C0028, ROV-C0029, ROV-C0030, ROV-C0031, ROV-C0034, ROV-C0036, ROV-C0037, ROV-C0038, ROV-C0039, ROV-C0040, ROV-C0041, ROV-C0047, ROV-C0050 | ROV-Q-0001, ROV-Q-0002, ROV-Q-0004, ROV-Q-0007, ROV-Q-0009, ROV-Q-0010, ROV-Q-0014, ROV-Q-0015, ROV-Q-0017, ROV-Q-0018, ROV-Q-0022, ROV-Q-0024, ROV-Q-0028 |
| Oscar (ROV-P0002) | ROV-PO-0027 | ROV-S-0051 | ROV-K-0003, ROV-K-0005, ROV-K-0014, ROV-K-0015, ROV-K-0021, ROV-K-0035, ROV-K-0049, ROV-K-0054, ROV-K-0057 | ROV-V-0018 | ROV-PR-0020 | ROV-E-0032, ROV-E-0043, ROV-E-0066, ROV-E-0070, ROV-E-0074, ROV-E-0076, ROV-E-0078, ROV-E-0080, ROV-E-0089, ROV-E-0097 | ROV-E-0033, ROV-E-0042, ROV-E-0071, ROV-E-0075, ROV-E-0077, ROV-E-0079, ROV-E-0088, ROV-E-0090, ROV-E-0096, ROV-E-0102, ROV-E-0105, ROV-E-0106 | ROV-O-0005, ROV-O-0006, ROV-O-0007, ROV-O-0008, ROV-O-0015, ROV-O-0016, ROV-O-0017, ROV-O-0018, ROV-O-0019, ROV-O-0031, ROV-O-0032, ROV-O-0033, ROV-O-0040, ROV-O-0041, ROV-O-0042, ROV-O-0043, ROV-O-0044, ROV-O-0045, ROV-O-0046, ROV-O-0047, ROV-O-0048, ROV-O-0069, ROV-O-0070, ROV-O-0071, ROV-O-0072, ROV-O-0073, ROV-O-0074, ROV-O-0075, ROV-O-0076, ROV-O-0077, ROV-O-0078, ROV-O-0079 | ROV-C0001, ROV-C0002, ROV-C0006, ROV-C0007, ROV-C0008, ROV-C0015, ROV-C0016, ROV-C0017, ROV-C0018, ROV-C0026, ROV-C0029, ROV-C0030, ROV-C0032, ROV-C0033, ROV-C0035, ROV-C0042, ROV-C0043, ROV-C0044, ROV-C0045, ROV-C0046, ROV-C0047 | ROV-Q-0002, ROV-Q-0004, ROV-Q-0010, ROV-Q-0016, ROV-Q-0017, ROV-Q-0018, ROV-Q-0020, ROV-Q-0021, ROV-Q-0028 |
| Fersen (ROV-P0003) | ROV-PO-0018 | ROV-S-0033 | ROV-K-0017, ROV-K-0018, ROV-K-0032 | ROV-V-0009 | — | ROV-E-0042, ROV-E-0045 | ROV-E-0043, ROV-E-0044 | ROV-O-0055, ROV-O-0056, ROV-O-0057 | ROV-C0010, ROV-C0022, ROV-C0024, ROV-C0026, ROV-C0028, ROV-C0030, ROV-C0032 | ROV-Q-0002, ROV-Q-0004, ROV-Q-0017 |
| André (ROV-P0004) | — | ROV-S-0052 | ROV-K-0044 | — | — | ROV-E-0079 | ROV-E-0080 | ROV-O-0009, ROV-O-0058, ROV-O-0059, ROV-O-0090, ROV-O-0091 | ROV-C0031, ROV-C0035, ROV-C0045, ROV-C0047 | ROV-Q-0016 |
| Maria Theresa (ROV-P0005) | — | ROV-S-0036 | — | — | — | ROV-E-0054 | ROV-E-0055 | ROV-O-0034, ROV-O-0035, ROV-O-0066 | ROV-C0004, ROV-C0013, ROV-C0029, ROV-C0047 | ROV-Q-0001, ROV-Q-0007, ROV-Q-0009, ROV-Q-0014, ROV-Q-0015 |
| Louis (the Dauphin; King from V02/i0048) (ROV-P0006) | ROV-PO-0020 | ROV-S-0053 | ROV-K-0043 | — | — | ROV-E-0082 | ROV-E-0081 | ROV-O-0014, ROV-O-0021, ROV-O-0060, ROV-O-0061, ROV-O-0089 | ROV-C0018, ROV-C0019, ROV-C0039, ROV-C0040 | ROV-Q-0001, ROV-Q-0022, ROV-Q-0025 |
| Louis XV (ROV-P0007) | — | ROV-S-0023 | — | ROV-V-0007 | — | ROV-E-0031, ROV-E-0052 | ROV-E-0030, ROV-E-0053 | ROV-O-0037 | ROV-C0012, ROV-C0017, ROV-C0023, ROV-C0027, ROV-C0031 | — |
| Madame du Barry (ROV-P0008) | ROV-PO-0019 | ROV-S-0035 | — | ROV-V-0008 | — | ROV-E-0016, ROV-E-0030, ROV-E-0033 | ROV-E-0015, ROV-E-0031, ROV-E-0032 | ROV-O-0010, ROV-O-0022, ROV-O-0023, ROV-O-0067 | ROV-C0006, ROV-C0007, ROV-C0009, ROV-C0011, ROV-C0012, ROV-C0017 | ROV-Q-0001, ROV-Q-0006, ROV-Q-0010 |
| General Jarjayes (ROV-P0009) | — | — | ROV-K-0048 | — | — | ROV-E-0077 | ROV-E-0078 | ROV-O-0038, ROV-O-0092, ROV-O-0093 | ROV-C0001 | ROV-Q-0004 |
| Oscar's mother (ROV-P0010) | ROV-PO-0013 | — | ROV-K-0055 | ROV-V-0021 | — | ROV-E-0090, ROV-E-0101 | ROV-E-0089, ROV-E-0108 | ROV-O-0113 | — | — |
| The Jarjayes nurse (ROV-P0011) | — | — | — | — | — | ROV-E-0102 | — | ROV-O-0068, ROV-O-0114 | — | — |
| Mercy (ROV-P0012) | ROV-PO-0010 | — | ROV-K-0010, ROV-K-0053 | — | — | ROV-E-0083 | ROV-E-0084 | ROV-O-0036, ROV-O-0094, ROV-O-0095 | ROV-C0013, ROV-C0018, ROV-C0023, ROV-C0029, ROV-C0036 | ROV-Q-0006, ROV-Q-0009, ROV-Q-0022 |
| Noailles (ROV-P0013) | — | — | — | — | — | ROV-E-0057 | — | — | ROV-C0030 | — |
| Kaunitz (ROV-P0014) | ROV-PO-0016 | — | — | — | — | — | — | — | ROV-C0013 | ROV-Q-0009 |
| The King's daughters (ROV-P0015) | — | — | — | — | — | ROV-E-0034 | ROV-E-0035 | — | ROV-C0006, ROV-C0009, ROV-C0011, ROV-C0014 | ROV-Q-0006 |
| Rosalie (ROV-P0016) | ROV-PO-0041 | ROV-S-0058 | ROV-K-0023, ROV-K-0039, ROV-K-0040, ROV-K-0050, ROV-K-0056 | ROV-V-0016 | ROV-PR-0021 | ROV-E-0025, ROV-E-0094, ROV-E-0096, ROV-E-0098 | ROV-E-0024, ROV-E-0095, ROV-E-0097, ROV-E-0099, ROV-E-0100, ROV-E-0101 | ROV-O-0012, ROV-O-0024, ROV-O-0064, ROV-O-0065, ROV-O-0096, ROV-O-0097, ROV-O-0098, ROV-O-0099, ROV-O-0100 | ROV-C0021, ROV-C0022, ROV-C0033, ROV-C0042, ROV-C0043, ROV-C0044, ROV-C0048, ROV-C0051 | ROV-Q-0002, ROV-Q-0004, ROV-Q-0011, ROV-Q-0019, ROV-Q-0020, ROV-Q-0021 |
| Jeanne (ROV-P0017) | ROV-PO-0035 | ROV-S-0059 | ROV-K-0042, ROV-K-0051 | ROV-V-0004 | ROV-PR-0023 | ROV-E-0024, ROV-E-0038, ROV-E-0062, ROV-E-0087, ROV-E-0092 | ROV-E-0025, ROV-E-0039, ROV-E-0063, ROV-E-0066, ROV-E-0091, ROV-E-0093, ROV-E-0107 | ROV-O-0011, ROV-O-0039, ROV-O-0062, ROV-O-0063, ROV-O-0101, ROV-O-0102, ROV-O-0103, ROV-O-0104 | ROV-C0007, ROV-C0020, ROV-C0021, ROV-C0022, ROV-C0033, ROV-C0048, ROV-C0049 | ROV-Q-0001, ROV-Q-0002, ROV-Q-0004, ROV-Q-0011, ROV-Q-0023 |
| The mother of Rosalie and Jeanne (ROV-P0018) | — | — | ROV-K-0024, ROV-K-0025 | ROV-V-0015 | — | ROV-E-0039, ROV-E-0095 | ROV-E-0038, ROV-E-0094 | — | — | — |
| The Marquise de Boulainvilliers (ROV-P0019) | ROV-PO-0012 | — | ROV-K-0006 | ROV-V-0011 | — | ROV-E-0063 | ROV-E-0062 | — | ROV-C0033 | ROV-Q-0011 |
| Nicolas de La Motte (ROV-P0020) | ROV-PO-0036 | ROV-S-0062 | ROV-K-0012 | — | — | ROV-E-0088, ROV-E-0091 | ROV-E-0087 | ROV-O-0025, ROV-O-0105, ROV-O-0106 | ROV-C0021 | ROV-Q-0002, ROV-Q-0004, ROV-Q-0011 |
| The candle girl (ROV-P0021) | — | — | — | ROV-V-0005 | — | — | — | — | ROV-C0017 | ROV-Q-0010 |
| The elderly attendant of i0154 (ROV-P0022) | — | — | — | — | — | — | — | — | — | — |
| The Vienna governess (ROV-P0023) | — | — | — | — | — | — | — | — | — | — |
| Choiseul (ROV-P0024) | — | — | — | — | — | — | — | — | — | — |
| Countess Jules (ROV-P0025) | — | — | — | — | — | — | — | — | — | — |
| Pierre (ROV-P0026) | — | — | — | ROV-V-0022 | — | — | — | — | — | — |
| The late Queen (ROV-P0027) | — | — | — | ROV-V-0002 | — | — | — | — | — | — |
| The father of Jeanne and Rosalie (ROV-P0028) | — | — | — | ROV-V-0003 | — | — | — | — | — | — |
| The unmasked man (ROV-P0029) | — | — | ROV-K-0013 | — | — | ROV-E-0027 | ROV-E-0028 | — | ROV-C0024, ROV-C0026 | — |
| Rétaux (ROV-P0030) | ROV-PO-0037 | — | — | — | — | ROV-E-0107 | — | — | — | ROV-Q-0011 |
| Robespierre (ROV-P0031) | ROV-PO-0032 | — | — | ROV-V-0020 | — | ROV-E-0105 | — | ROV-O-0112 | ROV-C0035, ROV-C0047 | — |
| Mirabeau (ROV-P0032) | — | — | — | — | — | — | — | — | — | — |
| The Duke de Guéméné (ROV-P0033) | — | — | — | — | — | ROV-E-0075 | ROV-E-0076 | — | — | — |
| Pierre’s mother (ROV-P0034) | — | — | — | — | — | — | — | — | — | — |
| Archbishop Rohan (ROV-P0035) | ROV-PO-0033 | — | ROV-K-0046, ROV-K-0047 | — | — | ROV-E-0086, ROV-E-0093 | ROV-E-0085, ROV-E-0092 | ROV-O-0110 | — | — |
| Bertin (ROV-P0036) | ROV-PO-0026 | — | — | — | — | ROV-E-0068 | — | — | — | ROV-Q-0001 |
| The Count of Artois (ROV-P0037) | — | — | — | — | — | — | — | — | — | — |
| The Count of Provence (ROV-P0038) | — | — | — | — | — | — | — | — | — | — |
| Princess Elisabeth (ROV-P0039) | — | — | — | — | — | — | — | — | — | — |
| The attendant of the candle (i0039–i0040) (ROV-P0040) | — | — | — | — | — | — | — | — | — | — |
| The young chief lady-in-waiting (ROV-P0041) | — | — | — | — | — | — | — | — | — | — |
| The Countess de Polignac (ROV-P0042) | ROV-PO-0030 | ROV-S-0061 | ROV-K-0037, ROV-K-0038 | ROV-V-0019 | ROV-PR-0022 | ROV-E-0072, ROV-E-0099, ROV-E-0104 | ROV-E-0073, ROV-E-0074, ROV-E-0098 | ROV-O-0107, ROV-O-0108, ROV-O-0109 | ROV-C0051 | ROV-Q-0001, ROV-Q-0002, ROV-Q-0024 |
| Count de Polignac (ROV-P0043) | ROV-PO-0029 | — | — | — | — | — | — | — | — | — |
| Charlotte (ROV-P0044) | — | — | — | — | — | — | ROV-E-0104 | — | — | ROV-Q-0024 |
| The innkeeper at Arras (ROV-P0045) | — | — | — | — | — | ROV-E-0106 | — | — | — | — |
| Necker (ROV-P0046) | ROV-PO-0042 | — | — | — | — | — | — | — | — | — |
| Martine Gabrielle (ROV-P0047) | — | — | — | — | — | — | — | — | — | ROV-Q-0019 |
| Bernard Châtelet (ROV-P0048) | — | — | — | — | — | ROV-E-0100 | — | ROV-O-0111 | — | — |
| Vigée-Lebrun (ROV-P0049) | — | — | — | — | — | — | ROV-E-0103 | — | ROV-C0040 | — |
| The Countess de Polignac’s younger brother (ROV-P0050) | ROV-PO-0031 | — | — | — | — | — | — | — | — | — |
| The neighbour in the cap (i0141) (ROV-P0051) | — | — | — | — | — | — | — | — | — | — |
| Madame Elisabeth of the ball (ROV-P0052) | — | — | — | — | — | — | — | — | — | — |
| The Minister of Finance (i0176–i0177) (ROV-P0053) | — | — | — | — | — | — | — | — | — | — |

## Partitions

The records stand in one file per volume. A row stays in the file of the volume that wrote it, under its first ID and horizon; a later volume adds a row of its own that names the earlier one as its prior. Counts and ID ranges are generated from the rows.

| Volume | Rows | Rows by table, first and last ID |
|---|---|---|
| [V01](ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V01.md) | 190 | identity 29 (ROV-P0001 to ROV-P0029); position 17 (ROV-PO-0001 to ROV-PO-0017); state 23 (ROV-S-0001 to ROV-S-0023); knowledge 16 (ROV-K-0001 to ROV-K-0016); whereabouts and vital status 6 (ROV-V-0001 to ROV-V-0006); presentation 10 (ROV-PR-0001 to ROV-PR-0010); directed relationship 41 (ROV-E-0001 to ROV-E-0041); address 9 (ROV-AD-0001 to ROV-AD-0009); ordinary and expression sample 39 (ROV-O-0001 to ROV-O-0039) |
| [V02](ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V02.md) | 321 | identity 24 (ROV-P0030 to ROV-P0053); position 26 (ROV-PO-0018 to ROV-PO-0043); state 39 (ROV-S-0024 to ROV-S-0062); knowledge 41 (ROV-K-0017 to ROV-K-0057); whereabouts and vital status 16 (ROV-V-0007 to ROV-V-0022); presentation 14 (ROV-PR-0011 to ROV-PR-0024); directed relationship 68 (ROV-E-0042 to ROV-E-0109); address 18 (ROV-AD-0010 to ROV-AD-0027); ordinary and expression sample 75 (ROV-O-0040 to ROV-O-0114) |

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. The current index above gives the latest IDs for each person; it is rebuilt from the rows with each volume, holds IDs only and replaces no history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`, with IDs `ROV-PC-nnn`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, family, court, duty and crisis contexts, interlocutor and rank variety, ages shown, source layers (speech, thought, letter, rumour, narration), knowledge, position, presentation and vital states at their own horizons, people known only through accounts, and contradictory cases.

| Correction ID | Prior record | Date | Old / new | Source basis | Affected claims |
|---|---|---|---|---|---|
| ROV-PC-001 | ROV-E-0012, ROV-E-0013, ROV-E-0015, ROV-E-0016, ROV-E-0019 to ROV-E-0023 | 2026-12-28 | Prior edge in prose only; now the ID of the same direction's earlier edge, prose kept | Architecture review, finding 2; the paired rows | None |
| ROV-PC-002 | ROV-S-0008, ROV-S-0016, ROV-S-0021, ROV-PO-0011, ROV-PO-0014, ROV-PO-0015 | 2026-12-28 | Prior empty or in prose; now the ID of the earlier record | Architecture review, finding 2; the paired rows | None |
| ROV-PC-003 | ROV-S-0020, ROV-S-0022, ROV-S-0023, ROV-E-0017, ROV-E-0024 to ROV-E-0026, ROV-E-0029, ROV-PO-0010, ROV-PO-0012, ROV-PO-0013, ROV-PO-0016, ROV-PO-0017 | 2026-12-28 | Prior in prose; now “none recorded” before the prose | No earlier row exists | None |
| ROV-PC-004 | 74 rows in eight tables whose horizon was “V01” | 2026-12-28 | “V01”; now the image by which the page has shown the content, as V01/iNNNN | Locators in each row | None |
| ROV-PC-005 | ROV-S-0008 to ROV-S-0023 | 2026-12-28 | No section of the reading; now cited. ROV-S-0008 validity “To i0113”; now i0114–i0115, its own locators | Section headings of the V01 reading; page notes i0114–i0115 | None |
| ROV-PC-006 | ROV-V-0002, ROV-V-0003, ROV-K-0013, ROV-E-0027, ROV-E-0028, ROV-AD-0009 | 2026-12-28 | Subjects without a key; now ROV-P0027, ROV-P0028 and ROV-P0029 | Architecture review, finding 2; i0057, i0065, i0190–i0193 | ROV-C0024 |
| ROV-PC-007 | ROV-P0001, ROV-P0004, ROV-P0006, ROV-P0007, ROV-P0009, ROV-P0014, ROV-P0025, ROV-E-0004 | 2026-12-28 | Statements true only to i0097; now true at V01/i0193 or dated | Page notes i0092, i0095, i0107, i0119, i0126, i0153, i0161, i0169, i0174, i0192 | None |
| ROV-PC-008 | ROV-S-0009, ROV-K-0008 | 2026-12-28 | “First half of 1771” as fact; now by position, before July 1771 | ROV-T-0006; the July date on i0140 | None |
| ROV-PC-009 | ROV-PO-0001 to ROV-PO-0017 | 2026-12-28 | Change cell mixed value and comment; now one value and a change note. OTHER to STANDING_DISCLOSED: 0007, 0008, 0012, 0014, 0016. OTHER to RECOGNITION: 0015. ROLE_CHOSEN to FALSE_OR_UNPROVED_CLAIM: 0009, 0011. ROV-PO-0010 gains the printed word 使い (“messenger”) | Architecture review, finding 4; i0080–i0083, i0099, i0103–i0104 | ROV-C0012 |
| ROV-PC-010 | ROV-O-0001 to ROV-O-0025 | 2026-12-28 | No class of listener; now given for every row. ROV-O-0008 gains a missing translation | Architecture review, finding 7; ranks as the pages give them | None |
| ROV-PC-011 | Fourteen identity rows | 2026-12-28 | Flag “real person named on page”; now ANALYST_RECOGNIZES_NAME (OUTSIDE_CONTEXT) | Architecture review, finding 14; ROV-OC-0001 | None |
| ROV-PC-012 | ROV-E-0012, ROV-E-0014 | 2026-12-28 | ROV-E-0014 “manipulative”; now “adds threats the King did not make”. ROV-E-0012 gains the locators of the response it states | i0107, i0127, i0136–i0138 | ROV-C0013, ROV-C0023 |
| ROV-PC-013 | ROV-S-0018, ROV-V-0001 | 2026-12-28 | Checked against the page notes and confirmed: sword point at du Barry's breast (i0161); Kehl and Strasbourg (i0043). ROV-V-0001 “between” the towns; now “on the border at”. Marked ledger only: ROV-S-0018, ROV-V-0001 | Architecture review, finding 17; page notes | ROV-C0017 |
| ROV-PC-014 | New rows ROV-P0027 to ROV-P0029, ROV-K-0014 to ROV-K-0016, ROV-PR-0010, ROV-E-0030 to ROV-E-0041, ROV-O-0026 to ROV-O-0039 | 2026-12-28 | Absent; now recorded | Architecture review, findings 2, 6, 7 and 13; page notes | ROV-C0017 |
| ROV-PC-015 | ROV-S-0001 | 2026-12-28 | “On getting no answer decides”; now two answers, an invitation to play and her rule, with the maid's advice as the first alternative | Supplementary review, V01 (A2, A3); i0025, i0032 | ROV-C0003 |
| ROV-PC-016 | ROV-P0016, ROV-V-0003 | 2026-12-28 | Valois descent “by the mother’s account”; now by the story that Jeanne tells. ROV-V-0003 place “Paris”; now not stated, since no page note gives a place | Supplementary review, V01 (A8); i0057–i0058 | ROV-C0007 |
| ROV-PC-017 | ROV-PO-0005, ROV-PO-0008, ROV-PO-0012, ROV-S-0021 | 2026-12-28 | Noailles as speaker of the title on i0046; now open. Du Barry's own use of 地位 (“position”) for what she holds added from i0089. The Marquise's house without access to court; now “not yet” (i0105) | Supplementary review, V01 (A9, A12, B12); page notes | ROV-C0012, ROV-C0020 |
| ROV-PC-018 | ROV-S-0008 | 2026-12-28 | “By custom before crowds”; now etiquette named as what binds her | Supplementary review, V01 (B10); i0114 | ROV-C0014 |
| ROV-PC-019 | ROV-E-0009, ROV-O-0004 | 2026-12-28 | Aunts beside Antoinette on i0089 added; “repeats the tactics” of childhood now graded INFERENCE, MODERATE | Supplementary review, V01 (A19, A20); i0089, i0094–i0095 | ROV-C0009 |
| ROV-PC-020 | ROV-E-0024, ROV-E-0029 | 2026-12-28 | Purpose of the embrace now INFERENCE, MODERATE, with a first impulse as the rival; the crowd's hope now given to one voice | Supplementary review, V01 (B3 to B5); i0177, i0181–i0183 | ROV-C0022 |
| ROV-PC-021 | ROV-P0026 | 2026-12-28 | “Crying on a step”; now “rubbing his eyes”, as the reading has it. The page note has a step, the reviewer a bench; the seat is not settled | Closing confirmation, V01 (8); page note i0171 | None |
| ROV-PC-022 | ROV-P0001, ROV-P0002, ROV-P0003, ROV-P0004, ROV-P0006, ROV-P0007, ROV-P0009, ROV-P0010, ROV-P0012, ROV-P0016, ROV-P0017, ROV-P0018, ROV-P0019, ROV-P0020, ROV-P0025, ROV-P0029 | 2026-12-28 | Continued with V02: ROV-P0001 Ages shown, Titles, epithets, disclosure; ROV-P0002 Ages shown, Titles, epithets, disclosure; ROV-P0003 Ages shown, Titles, epithets, disclosure; ROV-P0004 Source name, Titles, epithets, disclosure; ROV-P0006 Ages shown, Titles, epithets, disclosure, Preferred name “Louis, the Dauphin”, now “Louis (the Dauphin; King from V02/i0048)”; ROV-P0007 Titles, epithets, disclosure; ROV-P0009 Titles, epithets, disclosure; ROV-P0010 Titles, epithets, disclosure; ROV-P0012 Titles, epithets, disclosure; ROV-P0016 Titles, epithets, disclosure; ROV-P0017 Titles, epithets, disclosure; ROV-P0018 Titles, epithets, disclosure; ROV-P0019 Titles, epithets, disclosure; ROV-P0020 Titles, epithets, disclosure; ROV-P0025 Identity uncertainty; ROV-P0029 Identity uncertainty | ROV-P0001: i0011; i0051; i0049–i0051; i0072; i0116; i0124; i0151; ROV-P0002: i0069; i0068; i0104; i0106; i0127; i0161; ROV-P0003: i0011; i0007; ROV-P0004: i0004, introduction of the characters; i0004; ROV-P0006: i0046; i0051; i0048; ROV-P0007: i0046; ROV-P0009: i0106; i0117; i0127; ROV-P0010: i0156–i0157; i0162–i0163; ROV-P0012: i0135; ROV-P0016: ROV-A-0035; ROV-PO-0039; ROV-PO-0041; ROV-P0017: i0089; i0132; ROV-PO-0035; ROV-P0018: i0145–i0147; ROV-P0019: i0084; i0088; ROV-P0020: i0132; i0161; ROV-PO-0034; ROV-PO-0036; ROV-P0025: i0111–i0112; ROV-P0029: i0007; ROV-RV-0008 | ROV-C0024 |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ROV-PH-001 | 2026-12-11 | Initialized identity, position, state, knowledge, whereabouts and vital-status, presentation, directed-edge, address, expression and qualification schemas | No person, relationship, position, presentation or loss finding |
| ROV-PH-002 | 2026-12-28 | V01 records | Records appended through volume 01; totals in the control table |
| ROV-PH-003 | 2026-12-28 | Architecture review repairs | Halves of V01 joined; position, whereabouts, identity and sample schemas revised; 33 rows added; current index built; rows aligned with the supplementary review. Corrections ROV-PC-001 to ROV-PC-021 |
| ROV-PH-004 | 2026-12-28 | V02 records | Records appended through volumes 01–02; totals in the control table |
| ROV-PH-005 | 2026-12-28 | Division by volume | Rows of volumes 01–02 moved unchanged into `ledgers/`, one file per volume; IDs, wording and horizons as before. Schemas, controls, corrections, history and current state stay here |
