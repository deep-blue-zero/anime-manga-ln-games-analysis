---
title: "The Mimosa Confessions — people, relationships and expression"
series: the-mimosa-confessions
artifact_id: MIMO_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: MIMO-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, address and self-reference, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel volumes 01-05 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-mimosa-confessions/MIMO_PERSON_RELATIONSHIP_LEDGER.md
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
| Address and self-reference records / Japanese or ordinary samples | 0 / 0 |
| Ages | UNVERIFIED for every person; none stated in any inspected text |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A self-description, the narrator's perception, another character's assessment, an illustration, the general-knowledge premise, a title cue or an outside synopsis cannot substitute for person-level evidence. Every record carries a component value (MAIN or APPARATUS). Every record is written under the [age, consent and sensitive-framing gate](MIMO_ANALYTICAL_METHOD.md#age-consent-and-sensitive-framing-gate).

## Typed schemas

**Identity:** `subject_key | source_name (base text, script as given) | ruby_reading | preferred_name_at_horizon | family/given_name_forms | nicknames/aliases/titles/disclosure_points | name_history (form, horizon, who uses it) | self_reference_history (一人称 form, horizon, channel) | self_account_of_identity_as_stated_or_NONE (SELF_REPORT, with locator) | narrator_usage_and_perception | others_usage | institutional_record_as_stated_or_NONE | school/class/year_as_stated_or_NONE | kinship_as_stated_or_NONE | age_as_stated_or_UNVERIFIED | first_locator | confidence`. Immutable MIMO-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. One person keeps one key across name changes. The self-account, the narrator's perception, others' usage and any institutional record are separate fields; none fills another. A school year never fills the age field. Outside synopses, character lists and illustrations never fill identity, name, self-reference or age fields.

**State:** `event_id | subject | unit/tranche/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer | temporal_stance (immediate/retrospective/recollection/anticipation) | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, PRESENTATION, NAME_OR_SELF_REFERENCE, DISCLOSURE, SOCIAL_RESPONSE, INSTITUTIONAL, FAMILY, ROLE, CONTEXT, REVEALED_NOT_NEW, UNRESOLVED. A state known only through the narrator's perception carries that layer and is not recorded as the subject's self-account. Nothing about a person's body, health or inner identity is recorded beyond what the text states or shows.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told_by_subject/told_by_other/rumour/overheard/message_or_document/deduced/institution/inferred) | source_person | consent_of_person_concerned_as_shown (YES/NO/UNCLEAR/NOT_APPLICABLE) | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | linked_disclosure_record | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, narrator knowledge and other characters' knowledge stay in separate fields; a retrospective narrator's later knowledge is not the experiencing self's knowledge at the scene. A fact about the past disclosed later is tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | knowledge/power/age/seniority/family/institutional_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. Childhood friendship, kinship or classmate status is context for an edge, not an edge. Where an edge touches romantic or sexual framing and either person is a minor or of unverified age, the edge records only that such framing is present, its framing devices and its locator, linked to a flagged sensitive-framing record, and nothing more.

**Address and self-reference:** `address_id | speaker_or_writer | addressee_or_referent_or_SELF | term (source form, script and ruby) | channel (speech/thought/narration/message/document) | address/reference/self_reference | name/nickname/honorific/kinship_term/pronoun/epithet/UNRESOLVED | basis | unit/horizon | change_from_prior | speaker_position_on_change_as_shown | locators`. Forms are classified from the text, not from translations or outside discussion. A change in how one person addresses or refers to another, or in a person's self-reference, is a material record with its context and a rival account.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/CLASSROOM/SCHOOL_OTHER/HOME/FAMILY/PUBLIC/ONLINE_OR_MESSAGE/CONFLICT/MIXED) | opportunity | behavior/inaction | speech/thought/narration/message_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, self-reference, gendered or neutral speech style as marked, endings, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. The school, home and family situation classes are provisional and are replaced by the settings the text actually shows. Missing opportunity is GAP. Narrated thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume or tranche. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Name and self-reference histories append; an earlier name or self-reference keeps its horizon and is never silently replaced. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, classroom, home, family, public and conflict contexts, interlocutor variety, each direction of every major edge, source layers (narration, speech, thought, message, rumour) and contradictory cases, and test whether the premise, a title cue or a genre convention has filled a gap the text left open.
