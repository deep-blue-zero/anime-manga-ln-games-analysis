---
title: "Ai toka Koi toka, Kudaranai — people, relationships and expression"
series: ai-toka-koi-toka-kudaranai
artifact_id: AKK_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: AKK-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/ai-toka-koi-toka-kudaranai/AKK_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges | 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Ages stated in the text | 0; every age UNVERIFIED |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's or another character's reading of a person, an epithet, a stated stance toward love, comic rendering, an illustration or an outside synopsis cannot substitute for person-level evidence. Every record carries a story-time field. Records touching the method's [age, consent and sensitive-framing gate](AKK_ANALYTICAL_METHOD.md#age-consent-and-sensitive-framing-gate) stay at framing level and link the sensitive-framing record and owner flag in the [narration, text and illustration ledger](AKK_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md).

## Typed schemas

**Identity:** `subject_key | story_time | source_name (base text) | ruby_reading | preferred_name | family/given_name_forms | nicknames/epithets/aliases/disclosure_points | self_reference_as_stated | role/school_year/occupation_as_stated_with_disclosure_points | age_as_stated_or_UNVERIFIED | age_locator_or_NONE | first_locator | confidence`. Immutable AKK-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Role labels such as the narrator, a childhood friend, a classmate or a senior identify position, not the person; once a name is disclosed, records use the key. The age field reads UNVERIFIED until the text states an age; a school year, a job or an appearance is recorded in its own field and never converted into an age, and a person whose age is UNVERIFIED is handled under the gate exactly as a minor.

**State:** `event_id | story_time | subject | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer | rendering_or_comic_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, STANCE, RELATIONSHIP, AFFECTION, CONTEXT, ROLE, OBLIGATION_OR_PRESSURE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The rendering flag marks states shown only through heightened or comic rendering. STANCE marks a change in a person's stated view of love or relationships, linked to its stance record.

**Knowledge:** `event_id | story_time | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told/deduced/overheard/message_or_document/confession/rumour/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. Knowing or suspecting another person's feelings is a knowledge event about that person, not a fact about the feelings. A fact revealed later is recorded with its event time and its disclosure unit, and the reveal is tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | story_time | from | to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | affection/attraction/desire/commitment/rejection_as_expressed_shown_or_narrated (each separately, or NONE) | how_from_names_the_relationship_or_feeling (source wording) | stance_records_invoked | knowledge/power/status/age/dependence_asymmetry | setting (school, work, home, public, private) | prior_edge | counterevidence/alternative | sensitive_framing_record_or_NONE | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately, and a narrator's reading of the other person's feelings is recorded as the narrator's position, never as the other person's. Affection, attraction and rejection are recorded per direction from what is said, shown and narrated; a declaration, a gesture or a narrated feeling in one direction never fills the other. Identity labels appear only in the source's own wording. An edge that touches the age, consent and sensitive-framing gate records only the category and framing and links its sensitive-framing record.

**Address:** `address_id | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/message/document) | setting | address_or_reference | name/nickname/honorific/kinship_term/epithet/pronoun/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. Address and self-reference are classified from text, not from translations or outside sources. A change in how one person addresses or refers to another, in the honorific used, or in a person's self-reference, is a material record.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/SCHOOL/WORK/HOME/ROMANTIC/CONFLICT/MIXED) | opportunity | behavior/inaction | speech/thought/narration/message_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, self-reference, endings, teasing, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register, and register toward different interlocutors is compared per speaker before any pattern is claimed. Samples never quote material under the age, consent and sensitive-framing gate.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. An age stated later appends an identity correction with its locator; earlier records keep their UNVERIFIED value at their own horizon and stay under the gate. Current indexes route latest IDs by subject, direction, story time and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, low-stakes, school or work, home, romantic and conflict contexts, interlocutor variety, each direction of every material relationship, stated stance against conduct, source layers (narration, speech, thought, message, document), age fields and contradictory cases.
