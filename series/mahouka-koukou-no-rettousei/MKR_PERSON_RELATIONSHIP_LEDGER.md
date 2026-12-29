---
title: "The Irregular at Magic High School — people, relationships and expression"
series: mahouka-koukou-no-rettousei
artifact_id: MKR_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: MKR-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, kinship-as-stated, knowledge and concealment, directed-edge, affiliation, standing, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel volumes 01-32, the SS volume and Appendix volumes 1-2 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-koukou-no-rettousei/MKR_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (LN), 0 / 0 (LN-SS), 0 / 0 (LN-APX) |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Kinship-as-stated / directed edges / affiliation records | 0 / 0 / 0 |
| Standing and assessment links | 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Cross-project identity links | 0; none permitted without an accepted boundary record |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's verdict, another character's assessment, an institutional rating, an illustration or a remembered anime, film or manga scene cannot substitute for person-level evidence. Every record carries a strand value (LN, LN-SS or LN-APX) and a story-time field. SS and Appendix records are not merged with main-strand records until the strand placement gate passes. A person known from the Yoru no Tobari or Maidens of Cygnus roots, or from the sequel series, gets no record or link here from that knowledge; only this root's own admitted text creates a record.

## Typed schemas

**Identity:** `subject_key | strand | story_time | source_name (base text) | ruby_reading | preferred_name | family/given_name_forms | nicknames/titles/code_names/cover_identities/disclosure_points | affiliation_as_stated | age_as_stated_or_NONE | first_locator | confidence`. Immutable MKR-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A code name or cover identity is recorded on the person it belongs to once the text links them; until then it is linked as UNRESOLVED_SAME_PERSON and never treated as a separate person or merged by assumption. A person who appears in another strand or story time keeps one key only once the relevant gate accepts that identity.

**Kinship as stated:** `kinship_id | strand | story_time | subject | related_person | relation_as_stated (source form) | kind (biological/legal/household/adoptive/fosterage/claimed/UNRESOLVED) | who_states_it and channel | who_in_story_knows_it | disclosure_unit | prior_record | REVISED_BY (later kinship_id) | locators/claims`. Kinship is recorded only as the text states it at each horizon. A later disclosure that changes a stated relation appends a new record and marks the earlier one REVISED_BY without deleting it; the earlier record remains true of what its horizon established, and the change is a knowledge event tagged REVEALED_NOT_NEW.

**State:** `event_id | strand | story_time | subject | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints (including orders, institutional rules and family obligations in force) | evidence_layer/confidence | focalizer | narrator_presentation_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, KINSHIP, AFFILIATION, STANDING, ASSESSMENT, ORDER_OR_OBLIGATION, OPERATION_OUTCOME, INJURY_OR_CONDITION_AS_STATED, WORLD, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The narrator-presentation flag marks states known only through the narrator's characterization rather than depicted conduct.

**Knowledge and concealment:** `event_id | strand | story_time | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | about_whom (self/other/institution/world) | how_acquired (witnessed/told/deduced/document/briefing/confession/rumour/inferred) | source_person | event_time | disclosure_unit | reader_horizon | focalizer_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds, and names from whom; MISREPRESENTS requires evidence of a contrary statement made knowingly, including a cover story. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. A hidden ability, rank, affiliation, history or kinship disclosed later is recorded with its event time and its disclosure unit, and the reveal is tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | strand | story_time | from | to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | knowledge/power/status/rank/kinship/age_asymmetry | institutional_or_operational_context | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. Devotion, protection, deference, rivalry, attraction or dependence in one direction does not establish the reverse, and a kinship record does not fill an edge.

**Affiliation:** `affiliation_id | strand | story_time | subject | body (school, class or course, committee, club, family or clan, military or state unit, company, foreign or criminal group) in source form | role_or_rank | public_or_concealed | who_knows | joined_by (enrolment/birth/appointment/order/contract/other) | change_event | change_cause | evidence_layer/confidence | prior_record | locators/claims`. A concealed affiliation records who knows it at each horizon. A change of affiliation or rank appends a record and never rewrites the earlier one.

**Standing link:** `link_id | strand | subject | horizon | assessment_record (from the magic/institution/operation ledger) | reported_capability_records | demonstrated_effect_records | concealed_status_records | divergence_noted (NONE/ASSESSMENT_VS_DEMONSTRATED/REPORTED_VS_DEMONSTRATED/PUBLIC_VS_CONCEALED/UNRESOLVED) | evidence_basis_for_each_layer | claims`. A divergence is recorded only when each layer has its own evidence; a narrator's statement of divergence is one layer, not proof of it.

**Address:** `address_id | strand | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/document/report) | address_or_reference | name/kinship_term/title/rank/honorific/code_name/epithet/UNRESOLVED | setting (public/school/household/military/private) | basis | unit/horizon | change_from_prior | locators`. Kinship terms used as address, ranks and titles are classified from text, not from adaptation dialogue or translations. A change in how one person addresses or refers to another, including across settings or after a disclosure, is a material record.

**Ordinary/expression sample:** `sample_id | strand | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/SCHOOL/HOUSEHOLD/COMPETITION/OPERATION/NEGOTIATION/CEREMONIAL/CONFLICT/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/narration/document_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, military or formal register, self-reference, endings, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW and, where kinship or affiliation changes, a new kinship or affiliation record; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction, kinship, affiliation, strand, story time and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | strand/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school, household, competition, operation and crisis contexts, interlocutor variety, each member of the central pair and of each family the text foregrounds, source layers (narration, exposition, speech, thought, document, report), story-time separation, code-name links, kinship and affiliation horizons, and contradictory cases.
