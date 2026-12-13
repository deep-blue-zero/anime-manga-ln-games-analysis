---
title: "No Game No Life — people, relationships and expression"
series: no-game-no-life
artifact_id: NGNL_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: NGNL-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, side/alliance, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese novel volumes 01-13, the Practical War Game side story and manga volume 02 metadata verified; no narrative admission or inspection"
canonical_home: series/no-game-no-life/NGNL_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (LN), 0 / 0 (LN-PWG), 0 / 0 (MG) |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / side and alliance records | 0 / 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A boast, a narrator's or another character's assessment, comic rendering, an illustration, a manga panel or a remembered anime or film scene cannot substitute for person-level evidence. Every record carries a lane value (LN, LN-PWG or MG) and a story-time field. Side-story records are not merged with numbered-volume records until the side-story placement gate passes; manga records describe the manga and enter novel-lane synthesis only as ADAPTATION claims under an accepted correspondence record.

## Typed schemas

**Identity:** `subject_key | lane | story_time | source_name (base text) | ruby_reading | preferred_name | family/given_name_forms | nicknames/titles/shared_or_assumed_names/aliases/disclosure_points | kind_or_race_and_polity_as_stated | age_as_stated_or_NONE | first_locator | confidence`. Immutable NGNL-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Where two people act under one shared name, each keeps an individual key and the shared name is recorded on a side record. A person who appears in another strand, lane or story time keeps one key only once the relevant gate accepts that identity; until then each appearance is linked as UNRESOLVED_SAME_PERSON.

**State:** `event_id | lane | story_time | subject | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints (including game terms in force) | evidence_layer/confidence | focalizer | rendering_or_comic_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, SIDE, GAME_OUTCOME, WAGER_COMPULSION, ROLE, STATUS, WORLD, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The rendering flag marks states shown only through heightened or comic rendering; WAGER_COMPULSION marks conduct compelled by a game's terms rather than chosen.

**Knowledge:** `event_id | lane | story_time | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told/deduced_in_play/document/confession/rumour/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. A plan revealed later is recorded with its event time and its disclosure unit, and the reveal is tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | lane | story_time | from | to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | knowledge/power/status/kind/age_asymmetry | game_or_wager_context | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. The two members of a jointly acting pair have edges toward each other like anyone else; the pair's joint identity does not fill them.

**Side/alliance:** `side_id | lane | story_time | members | kind (joint_identity/team/coalition/polity_side/temporary_alliance/opponents/UNRESOLVED) | shared_name_if_any | formed_by (agreement/wager/allegiance/kinship/other) | game_or_conflict_scope | each_member's_contribution_and_stated_position | internal_disagreement | knowledge_shared_or_withheld_within_side | change_event | change_cause | evidence_layer/confidence | prior_record | locators/claims`. Winning together does not establish alliance, and alliance does not establish any member's feelings. A change of side appends a record and never rewrites the earlier one.

**Address:** `address_id | lane | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/document) | address_or_reference | name/shared_name/title/honorific/kinship_term/epithet/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. Kinship terms, epithets and titles are classified from text, not from adaptation dialogue or translations. A change in how one person addresses or refers to another is a material record.

**Ordinary/expression sample:** `sample_id | lane | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/GAME/NEGOTIATION/CEREMONIAL/CONFLICT/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/narration/document_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, archaic or stylized register, self-reference, endings, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register, and a register attributed to a kind of being is recorded per speaker before any pattern is claimed.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction, side, lane, story time and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | lane/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, low-stakes, game, negotiation, ceremonial and crisis contexts, interlocutor variety, each member of every jointly acting pair, source layers (narration, speech, thought, document, rule statement), story-time separation and contradictory cases.
