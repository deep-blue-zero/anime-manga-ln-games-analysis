---
title: "The Irregular at Magic High School: Maidens of Cygnus — people, relationships and expression"
series: mahouka-maidens-of-cygnus
artifact_id: MMC_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: MMC-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, state, knowledge, directed-edge, membership, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel volumes 01-07 and manga-adaptation volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-maidens-of-cygnus/MMC_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (LN), 0 / 0 (MG) |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / membership records | 0 / 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Shared-name links to other roots | 0; no bridge accepted |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A self-description, a narrator's or another character's assessment, an institutional grade or rank, comic rendering, an illustration, a manga panel, a remembered adaptation scene or knowledge of the earlier Mahouka works cannot substitute for person-level evidence. Every record carries a lane value (LN or MG) and a component value (MAIN, EXTRA or APPARATUS). Extra-material records are not merged with main-sequence records until the component-placement gate passes; manga records describe the manga and enter novel-lane synthesis only as ADAPTATION claims under an accepted correspondence record. No record in this ledger draws on another project root.

## Typed schemas

**Identity:** `subject_key | lane | source_name (base text) | ruby_reading | preferred_name | family/given_name_forms | nicknames/titles/aliases/disclosure_points | school_year_class_course_club_or_team_as_stated | family_lineage_or_status_as_stated | gender_as_stated_or_NONE | age_as_stated_or_NONE | shared_name_with_other_root (NONE / UNBRIDGED / bridge_ID) | first_locator | confidence`. Immutable MMC-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A name that matches a character in another root is recorded as UNBRIDGED; the subject is this work's person only, and nothing about that person is filled from the other root. Neither the English catalog label nor the subtitle's 乙女たち fills the gender field.

**State:** `event_id | lane | subject | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer | section_mode (scene/exposition/recollection/summary) | rendering_or_comic_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, ROLE, STATUS, ABILITY, INSTITUTION, CONTEST_RESULT, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. ABILITY records a change in what the text establishes the person can do; an institutional grade or a single demonstration is not an ability change by itself. A state reported only by another character is that character's account.

**Knowledge:** `event_id | lane | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told/deduced/document/demonstration/confession/rumour/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds, including concealment of an ability, a family connection or a past; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. A fact about the past disclosed later is recorded with its event time and disclosure unit, and the disclosure is tagged REVEALED_NOT_NEW. What a reader of the earlier works may know is never recorded as any character's knowledge.

**Directed relationship:** `event_id | lane | from | to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | knowledge/power/status/lineage/seniority/ability_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. Rivalry, partnership, mentorship, family duty and friendship are recorded per direction and may coexist.

**Membership:** `membership_id | lane | subject | group (team, club, committee, class, family, organization or the subtitle's group once the text identifies it) | role_in_group | how_established | valid_from/until | basis | locators`. Membership is a fact about belonging, not a relationship; shared membership never fills a directed edge.

**Address:** `address_id | lane | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/document) | address_or_reference | name/title/honorific/kinship_term/seniority_term/epithet/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. Titles, honorifics and forms of address are classified from text, not from adaptation dialogue, translations or the earlier works. A change in how one person addresses another is a material record.

**Ordinary/expression sample:** `sample_id | lane | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/SCHOOL/LESSON_OR_EXAM/PRACTICE/CONTEST/SOCIAL/FAMILY/ROMANTIC/CONFLICT/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/narration/document_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, senior/junior forms, household or formal register, self-reference, endings, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction, lane and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | lane/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, low-stakes, school, practice, contest, family, social, romantic, conflict and crisis contexts, interlocutor variety, each direction of every major edge, each member of every central group separately, source layers (narration, exposition, speech, thought, document) and contradictory cases, and test whether knowledge of the earlier works has shaped any identity, state or edge.
