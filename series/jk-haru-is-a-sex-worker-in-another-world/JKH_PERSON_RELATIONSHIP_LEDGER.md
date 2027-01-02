---
title: "JK Haru Is a Sex Worker in Another World — people, relationships and expression"
series: jk-haru-is-a-sex-worker-in-another-world
artifact_id: JKH_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: JKH-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, age-status, knowledge, directed-edge, boundary-and-power, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese complete-edition novel volumes (unmarked, summer, autumn) metadata verified; no narrative admission or inspection"
canonical_home: series/jk-haru-is-a-sex-worker-in-another-world/JKH_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (MAIN), 0 / 0 (SUM), 0 / 0 (AUT) |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Age statuses recorded / age-concern subjects | 0 / 0; every age UNVERIFIED |
| Directed edges / boundary-and-power events | 0 / 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's or another character's assessment, an occupation label, an illustration, the title or an outside synopsis cannot substitute for person-level evidence. Every record carries a strand value (MAIN, SUM or AUT) and a story-time field, and obeys the method's [content gate](JKH_ANALYTICAL_METHOD.md#content-gate). Season-strand records are not merged with main-strand records until that strand's placement gate passes. A person's origin-world recollection is recorded as that person's account (see the origin-world records in the [world, work and content-handling ledger](JKH_WORLD_WORK_AND_CONTENT_HANDLING_LEDGER.md)), not as present-time state.

## Typed schemas

**Identity:** `subject_key | strand | story_time | source_name (base text) | ruby_reading | preferred_name | name_kind (given/family/nickname/working_name/title/UNRESOLVED) | aliases/disclosure_points | origin (this world/another world/UNVERIFIED, as stated) | occupation/position_as_stated | age_as_stated_with_locator_or_UNVERIFIED | school_or_life_stage_status_as_stated_with_locator_or_UNVERIFIED | age_concern (UNASSESSED/AGE_CONCERN/OWNER_CLEARED_WITH_DECISION_REF) | first_locator | confidence`. Immutable JKH-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Age, school status and life stage are recorded only as the text states them; UNVERIFIED is never resolved by appearance, illustration, occupation, speech or outside sources. AGE_CONCERN applies under the content gate's conditions, and the character the title's ＪＫ names starts as AGE_CONCERN; only an owner decision, referenced by its owner-notification record, changes the field. A person who appears in another strand keeps one key only once the placement gate accepts the identity; until then each appearance is linked as UNRESOLVED_SAME_PERSON.

**State:** `event_id | strand | story_time | subject | unit/section/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints (including work terms, debts and obligations in force) | evidence_layer/confidence | focalizer | narrator_framing_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, ORIGIN_WORLD_MEMORY, RELATIONSHIP, WORK_POSITION, ECONOMIC, INSTITUTION, OBLIGATION_COMPULSION, HARM, RESOURCE, ROLE, REVEALED_NOT_NEW, UNRESOLVED. The narrator-framing flag marks states shown only through a narrator's tone or assertion; OBLIGATION_COMPULSION marks conduct compelled by debt, contract, force or institutional duty rather than chosen.

**Knowledge:** `event_id | strand | story_time | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told/deduced/document/origin_world_memory/confession/rumour/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader, focalizer and other characters' knowledge stay in separate fields. Telling someone about an origin elsewhere is a knowledge event for the recipient; a fact revealed later is recorded with its event time and its disclosure unit and tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | strand | story_time | from | to | unit/section/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | care/trust/dependence/hostility_as_expressed_shown_or_narrated (each separately, or NONE) | how_from_names_the_relationship (source wording) | age/money/debt/institutional/knowledge/language/origin/physical_asymmetry | adult_minor_asymmetry (YES/NO/UNVERIFIED) | work_or_institutional_context | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. Where either party is an age-concern subject, romantic or sexual positions are not recorded beyond a link to the content flag and the framing-level note it carries.

**Boundary and power:** `event_id | participants (project keys) | strand | unit/section/horizon | content_flag_id_or_NONE | age_concern_involved (YES/NO/UNVERIFIED) | initiation | communicated_consent / acquiescence / refusal / hesitation / withdrawal / non_response (each with locator or NOT_SHOWN) | pressure/leverage/deception/economic_compulsion | power_asymmetry (including adult-minor asymmetry) | alternatives_available | narrator_framing | later_interpretation (by whom, at which horizon) | evidence_layer/confidence | rival_account | claims/reading`. Variables are coded independently; payment, a contract or an institutional obligation is not coded as consent. Later interpretation is appended at its own horizon and never rewrites the at-the-time assessment. Where `age_concern_involved` is YES or UNVERIFIED and the event involves material the content gate covers, only the participants, the content-flag ID, the asymmetry fields, the narrator-framing field and the locator range are filled; every other field reads FRAMING_LEVEL_ONLY.

**Address:** `address_id | strand | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/document) | setting (work/household/public/private) | address_or_reference | name/working_name/title/honorific/kinship_term/epithet/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. A change in how one person addresses or refers to another, or in the honorific or register used, is a material record. Address terms are classified from text, not from translations or adaptations.

**Ordinary/expression sample:** `sample_id | strand | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/WORK/HOUSEHOLD/FRIENDSHIP/NEGOTIATION/CONFLICT/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/narration/document_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, slang or youth speech, origin-world vocabulary, self-reference, endings, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register. Samples never quote material the content gate excludes, and register is never used to infer age.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | content_gate_scope (for an age-concern subject: intimate domain at framing level only) | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. An age statement found later appends an identity record with its locator; it never retroactively relaxes how earlier records were made. Current indexes route latest IDs by subject, direction, strand, story time and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | strand/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, work, household, friendship and crisis contexts, interlocutor variety, each direction of every material relationship, source layers (narration, speech, thought, document), origin-world separation, that every age field is sourced or UNVERIFIED, that no at-the-time boundary coding has drifted toward later framing, and that no record exceeds the level the content gate allows.
