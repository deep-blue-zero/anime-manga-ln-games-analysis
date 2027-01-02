---
title: "Naruse — people, relationships and expression"
series: naruse
artifact_id: NRS_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: NRS-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, state, knowledge, observer-account, directed-edge, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese prose-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/naruse/NRS_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Observer accounts | 0 |
| Directed edges | 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Central figure and narrators | UNVERIFIED; 成瀬 is a title word, and the rotating-narrator structure is a general-knowledge expectation |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A title's wording, an observer's interpretation, a reputation, a self-description, a commentary, a review or publicity text cannot substitute for person-level evidence. Every record carries a witness, a component-story value (or VOLUME or APPARATUS) and the narrator or focalizer through whom the evidence arrives.

## Typed schemas

**Identity:** `subject_key | source_name (base text as given) | ruby_reading | preferred_name | family/given_name_forms | nicknames/aliases/disclosure_points | narrates_or_focalizes (component-story IDs or NONE) | role_relations_as_stated (kin, school, work, neighbourhood) | gender_as_stated_or_NONE | age_or_school_stage_as_stated_or_NONE (with story) | first_locator | confidence`. Immutable NRS-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Whether 成瀬 names one person, and whether it is a family or given name, is recorded from the first locator that establishes it, never assumed from the titles. Ages, school stages and kinship are recorded per story, since the expected structure spans several years.

**State:** `event_id | subject | volume/component_story/scene/horizon | story_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | narrator_or_focalizer | channel (SHOWN_CONDUCT/SELF_REPORT/NARRATED_INTERIORITY/OBSERVER_INTERPRETATION/REPORT/REPUTATION) | comic_presentation_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, UNDERTAKING, ROLE, SCHOOL_OR_WORK_STAGE, PLACE, RESOURCE, HEALTH, ELAPSED_TIME, REVEALED_NOT_NEW, UNRESOLVED. A state whose only channel is OBSERVER_INTERPRETATION or REPUTATION is recorded as that observer's or that community's account, linked to its observer-account record, and cannot by itself support a CHARACTER claim. ELAPSED_TIME marks a difference between stories that may reflect time passing rather than a depicted change; it is a hypothesis with a rival, not an explanation by default.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/UNKNOWN | how_acquired (witnessed/told/deduced/written_or_broadcast_text/rumour/inferred) | source_person | event_time | disclosure_story | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Reader knowledge, narrator knowledge and other characters' knowledge stay in separate fields. A fact about the past disclosed in a later story is recorded with its event time and disclosure story, and the disclosure is tagged REVEALED_NOT_NEW.

**Observer account:** `account_id | observer | observed | volume/component_story/scene/horizon | observer_role (narrator/focalizer/speaking_character/document/crowd_or_community) | what_is_shown (the conduct or speech the account rests on, with locator) | what_the_observer_perceives | what_the_observer_concludes (motive, feeling, value, trait, judgment) | observer_stance (admiring/puzzled/irritated/protective/competitive/indifferent/mixed/other, as the text supports) | basis_stated_by_observer | corroborated_by (conduct, self-report or independent observers, with IDs) / contradicted_by | possible_echo_of_reputation (YES/NO/UNKNOWN, with basis) | change_from_the_same_observer's_prior_account | claims/reading/locators`. This record exists because the expected structure gives the reader the central figure through other people. An account is evidence of the observer first. Two observers agreeing is independent support only where neither could be repeating the other or a shared reputation; that question is recorded, not assumed.

**Directed relationship:** `event_id | from | to | volume/component_story/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | age/school_stage/kin/status_asymmetry | narrator_or_focalizer | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A narrator's account of how another person regards them is that narrator's belief until the other person's conduct or speech supports it. Shared activity is context for an edge, not an edge.

**Address:** `address_id | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/written_or_broadcast_text) | address_or_reference | family_name/given_name/nickname/honorific/kinship_term/role_term/epithet/UNRESOLVED | basis | story/horizon | change_from_prior (including change across stories or years) | locators`. How each narrator names the central figure in narration, and how people address that figure in speech, are separate records. A change in how one person addresses or refers to another is a material record.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | volume/component_story/state/horizon | situation (ORDINARY/FAMILY/SCHOOL/WORK/NEIGHBOURHOOD/PUBLIC_EVENT/ONLINE/UNDERTAKING/CONFLICT/MIXED) | opportunity | behavior/inaction | speech/thought/narration/written_text_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, regional form, self-reference, endings, deadpan, hyperbole, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. The situation classes are provisional and are replaced by the settings the text actually shows; UNDERTAKING marks conduct inside a declared undertaking, linked to its ledger record. Missing opportunity is GAP. Narrated thought is not spoken register. A regional form is recorded as written; its dialect label belongs to the regional-speech record in the narration ledger.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps (including interiority never given, or evidence only through observers) | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume or tranche. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. A later story that retells an event appends its own records beside the earlier story's. Current indexes route latest IDs by subject, direction, story and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | volume/story_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, family, school or work, neighbourhood, public and undertaking contexts, interlocutor variety, each narrator's own states as well as their accounts of others, each direction of every major edge, source channels (conduct, self-report, interiority, observer interpretation, report, reputation) and contradictory cases, and test whether a title's wording, a review or real-world knowledge has filled a gap the text left open.
