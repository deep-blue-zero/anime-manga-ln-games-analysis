---
title: "Shimoneta — people, relationships and expression"
series: shimoneta
artifact_id: SHN_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: SHN-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, stated-age, knowledge, directed-edge, bond, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel volumes 01-11 (volume 09 in two packages) and the EX volume metadata verified; no narrative admission or inspection"
canonical_home: series/shimoneta/SHN_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (LN), 0 / 0 (LN-EX) |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Stated ages / minor status established | 0 / 0; every age UNVERIFIED |
| Directed edges / bond records | 0 / 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Minor-protection flags | 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's or another character's assessment, an epithet, comic rendering, an illustration or a remembered anime scene cannot substitute for person-level evidence. Every record carries a lane value (LN or LN-EX) and a story-time field. EX records are not merged with numbered-lane records until the EX placement gate passes. The [minor-protection gate](SHN_ANALYTICAL_METHOD.md#minor-protection-gate) governs every field below: where a record touches sexual or romantic material and a minor or a person whose age is UNVERIFIED, it holds only a neutral category, participants by key, function, framing channel, consequence and locator, and sets `minor_protection_flag: RAISED`.

## Typed schemas

**Identity:** `subject_key | lane | story_time | source_name (base text) | ruby_reading | preferred_name | family/given_name_forms | office/role/affiliation_as_stated_with_disclosure_points | nicknames/epithets/aliases/assumed_identities_with_disclosure_points | age_as_stated_or_UNVERIFIED | school_year_as_stated_or_NONE | minor_status (STATED_MINOR/STATED_ADULT/UNVERIFIED) | basis_locator_for_age_or_status | first_locator | confidence`. Immutable SHN-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. An age, school year or minor status is never inferred from a setting, uniform, illustration, title or adaptation; until the text establishes adulthood, minor_status is UNVERIFIED and the minor-protection gate applies. An assumed identity or persona is linked to the person who holds it only at the horizon where the text discloses the link; before that, the persona has its own key marked UNRESOLVED_SAME_PERSON. A person who appears in the EX lane keeps one key only once the EX placement gate accepts that identity.

**State:** `event_id | lane | story_time | subject | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints (including rules, surveillance, office and bonds in force) | evidence_layer/confidence | focalizer | rendering_or_comic_register_flag | change_cause | supporting_locators | counterevidence/alternative | minor_protection_flag | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, ALLIANCE, ROLE, STATUS, RULE_EXPOSURE, ENFORCEMENT, SURVEILLANCE, RESISTANCE, CONCEALED_IDENTITY, INSTITUTION, OBLIGATION_COMPULSION, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The rendering flag marks states shown only through heightened or comic rendering; OBLIGATION_COMPULSION marks conduct compelled by a law, order or institutional duty rather than chosen.

**Knowledge:** `event_id | lane | story_time | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told/deduced/surveillance/document/broadcast/doctrine_or_teaching/confession/rumour/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | minor_protection_flag | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. Knowledge or ignorance shaped by the story's rules is recorded as a knowledge state with its regulation link; where its subject matter is sexual and the person is a minor or of UNVERIFIED age, the proposition names only the category. A disclosed concealed identity is a knowledge event for each person who learns it, tagged REVEALED_NOT_NEW for the reader where the link existed earlier.

**Directed relationship:** `event_id | lane | story_time | from | to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | trust/loyalty/rivalry/dependence/hostility_as_expressed_shown_or_narrated (each separately, or NONE) | affection_or_romance_category (NONE / PRESENT_ADULTS_ONLY with minimal non-explicit description / CATEGORY_ONLY_MINOR_OR_UNVERIFIED_AGE) | how_from_names_the_relationship (source wording, subject to the gate) | knowledge/power/status/office/age/dependence_asymmetry | institutional_context (school, household, public, covert, private) | prior_edge | counterevidence/alternative | minor_protection_flag | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. CATEGORY_ONLY rows carry direction, channel, function and locator and nothing more, and raise the flag. Joint action does not fill either direction of an edge.

**Bond:** `bond_id | lane | story_time | members | kind (kinship/household/friendship/alliance/organization_membership/school_office/mentorship/rivalry/oath_or_pact/UNRESOLVED) | formal_or_personal_or_both | initiated_by | authority_invoked | public_or_covert | each_member's_stated_position_and_consent_as_shown | obligations_and_benefits_as_stated | formation/change/dissolution_event | change_cause | linked_institution_or_resistance_records | evidence_layer/confidence | prior_record | locators/claims`. A bond's formal existence does not establish any member's feelings, and feelings do not establish a formal bond. Covert membership is recorded with who knows of it. Dissolving or changing a bond appends a record and never rewrites the earlier one.

**Address:** `address_id | lane | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/document/broadcast) | setting (school/household/private/public/covert) | address_or_reference | name/title/honorific/office_term/persona_name/epithet/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. Titles and honorifics are classified from text, not from anime dialogue or translations. A change in how one person addresses or refers to another, including use of a persona name, is a material record. No address term is quoted where the minor-protection gate bars the wording.

**Ordinary/expression sample:** `sample_id | lane | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/SCHOOL/ENFORCEMENT/RESISTANCE/COVERT/PUBLIC/CONFLICT/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/narration/document_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed (never a form the gate bars) | register/pragmatic_feature (keigo, plain form, formal or official register, self-reference, endings, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register, and register toward superiors, equals, subordinates and intimates is compared per speaker before any pattern is claimed.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. An age or minor status established later appends an identity record and triggers a recheck of earlier records about that person against the minor-protection gate. Current indexes route latest IDs by subject, direction, bond, lane, story time and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | lane/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, low-stakes, school, enforcement, resistance, covert, public and crisis contexts, interlocutor variety, each direction of every material relationship, persona and person separation, source layers (narration, speech, thought, document, rule text, broadcast), stated ages and contradictory cases, and audit every record against the minor-protection gate.
