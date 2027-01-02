---
title: "Gamers! — people, relationships and expression"
series: gamers
artifact_id: GAMR_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: GAMR-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, age-status, knowledge, directed-edge, bond, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese main-series volumes 01-12 and DLC volumes 01-03 metadata verified from the 2026-12-26 import and propagation manifests and live folder listings; no narrative admission or inspection"
canonical_home: series/gamers/GAMR_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (LN), 0 / 0 (DLC) |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Age status recorded | 0; every age and school year UNVERIFIED |
| Directed edges / bond records | 0 / 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Minor-protective owner flags | 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's or another character's assessment, an epithet such as ぼっち (loner), a gamer label, comic rendering, an illustration, an online persona or a remembered anime scene cannot substitute for person-level evidence. Every record carries a lane value (LN or DLC), a story-time field and the age status of each person it concerns. DLC records are not merged with numbered-volume records until the DLC placement gate passes. The five personal names in the package subtitles are paratext; no identity record exists until the text is inspected.

The [minor-protective recording gate](GAMR_ANALYTICAL_METHOD.md#minor-protective-recording-gate) governs every schema below. Where a record concerns romantic, physical or sexual material and any party's age status is STATED_MINOR or UNVERIFIED, it holds only the framed category, the framing channel, the locator and `owner_flag: MINOR_PROTECTIVE`; every descriptive field is `GATED` and no description, quotation, speculation or elaboration is written.

## Typed schemas

**Identity:** `subject_key | lane | story_time | source_name (base text) | ruby_reading | preferred_name | family/given_name_forms | nicknames/epithets/aliases/disclosure_points | online_handles_linked_by_text_or_NONE (with link locator) | school/class/year_as_stated_or_UNVERIFIED | age_as_stated_or_UNVERIFIED | age_status (STATED_ADULT/STATED_MINOR/UNVERIFIED) | age_basis_locator_or_NONE | kinship_as_stated_or_NONE | first_locator | confidence`. Immutable GAMR-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A shared family name is not kinship until the text states it. Role labels identify position, not the person; once a name is disclosed, records use the key. A person who appears in the other lane keeps one key only once the placement gate accepts that identity; until then each appearance is linked as UNRESOLVED_SAME_PERSON. An online handle is linked to a person only where the text links it, and the link's disclosure point is recorded.

**State:** `event_id | lane | story_time | subject | age_status | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints (including group memberships and obligations in force) | current_misbeliefs_linked | evidence_layer/confidence | focalizer | rendering_or_comic_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, MISBELIEF_FORMED, MISBELIEF_CORRECTED, RELATIONSHIP, RELATIONSHIP_FRAMING, BOND, GROUP_MEMBERSHIP, PLAY, GAMER_STANCE, ONLINE_IDENTITY, FAMILY, SCHOOL, OBLIGATION_COMPULSION, REVEALED_NOT_NEW, UNRESOLVED. The rendering flag marks states shown only through heightened or comic rendering.

**Knowledge:** `event_id | lane | story_time | subject | proposition | KNOWS/BELIEVES/MISBELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | text_established_state_of_the_proposition (TRUE_IN_TEXT/FALSE_IN_TEXT/OPEN_IN_TEXT) | how_acquired (witnessed/partial_observation/overheard/misheard/told/third_party_report/message_or_chat/online_persona/deduced/assumed/game_context_read_as_life/confession/rumour/inferred) | source_person_or_channel | event_time | disclosure_unit | reader_horizon | focalizer_knowledge | source_layer/confidence | prior_event | linked_misunderstanding_chain | locators/claims`. MISBELIEVES requires that the text establish the proposition as false; a belief whose truth the text leaves open is BELIEVES with OPEN_IN_TEXT. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. A correction is a new knowledge event for each person it reaches, never a rewrite of the earlier misbelief. Learning which person stands behind an online identity is a knowledge event. A fact revealed later is recorded with its event time and its disclosure unit, and the reveal is tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | lane | story_time | from | to | age_status_from / age_status_to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | relational_framing_category (FRIENDSHIP/RIVALRY/ADMIRATION/GAMING_PARTNERSHIP/MENTORSHIP/FAMILY/HOSTILITY/ROMANTIC_FRAMING/UNRESOLVED) | framing_channel (narration/participant_statement/other_character_assumption/misunderstanding/illustration) | how_from_names_the_relationship (source wording, or GATED) | knowledge/status/age/dependence_asymmetry | setting (classroom, club, home, shop, online, public, private) | owner_flag_or_NONE | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. ROMANTIC_FRAMING is a category label only; where either party is STATED_MINOR or UNVERIFIED, the descriptive fields read GATED, the record carries `owner_flag: MINOR_PROTECTIVE`, and only category, channel, framer and locator are written. A relationship believed by a third party through misunderstanding is that third party's knowledge event, not an edge between the two people.

**Bond:** `bond_id | lane | story_time | members | age_status_of_each_member | kind (kinship/club_membership/friend_group/team_or_party/gaming_partnership/online_group/declared_relationship_status/UNRESOLVED) | formal_or_informal | initiated_by | public_or_private | each_member's_stated_position_as_shown | obligations_and_benefits_as_stated | formation/change/dissolution_event | change_cause | linked_club_or_group_records | evidence_layer/confidence | owner_flag_or_NONE | prior_record`. A formal membership does not establish any member's feelings, and feelings do not establish a formal bond. `declared_relationship_status` records only that the text states a status and who states it, under the gate where it applies. Changing or ending a bond appends a record and never rewrites the earlier one.

**Address:** `address_id | lane | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/message_or_chat/online_handle_use) | setting (classroom/club/home/shop/online/public/private) | address_or_reference | name/family_name/given_name/nickname/honorific/senpai_kouhai/kinship_term/handle/epithet/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. Honorifics and name forms are classified from text, not from anime dialogue or translations. A change in how one person addresses or refers to another, including a switch between family name, given name, nickname or handle, is a material record.

**Ordinary/expression sample:** `sample_id | lane | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/PLAY/CLUB/CLASSROOM/SHOP/ONLINE/CONFLICT/MIXED) | opportunity | behavior/inaction | speech/thought/narration/message_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (polite or plain form, self-reference, endings, game slang, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought and online text are not spoken register, and register toward peers, seniors, juniors, family and strangers is compared per speaker before any pattern is claimed. Samples never quote material under the minor-protective gate.

**Qualification:** `subject_key | age_status | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. An age status changes from UNVERIFIED only on a located statement in the text, appended as a correction record. Current indexes route latest IDs by subject, direction, bond, lane, story time and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | lane/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, low-stakes, play, club, classroom, online and conflict contexts, interlocutor variety, each ensemble member, each direction of every material relationship, source layers (narration, speech, thought, message), misbelief states still in force, age-status coverage, minor-protective compliance and contradictory cases.
