---
title: "The Magical Revolution of the Reincarnated Princess and the Genius Young Lady — people, relationships and expression"
series: magical-revolution-reincarnated-princess
artifact_id: MRRP_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: MRRP-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, bond, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese novel volumes 01-13, the Oukyu Hiwa side story and manga-adaptation volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/magical-revolution-reincarnated-princess/MRRP_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (LN), 0 / 0 (LN-OH), 0 / 0 (MG) |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / bond records | 0 / 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's or another character's assessment, an epithet such as 天才 (genius), comic rendering, an illustration, a manga panel or a remembered anime scene cannot substitute for person-level evidence. Every record carries a lane value (LN, LN-OH or MG) and a story-time field. Side-story records are not merged with numbered-volume records until the side-story placement gate passes; manga records describe the manga and enter novel-lane synthesis only as ADAPTATION claims under an accepted correspondence record. A person's remembered earlier life is recorded as that person's account (see the past-life records in the [magic, invention and realm ledger](MRRP_MAGIC_INVENTION_AND_REALM_LEDGER.md)), not as a second person or as present-time state.

## Typed schemas

**Identity:** `subject_key | lane | story_time | source_name (base text) | ruby_reading | preferred_name | family/given_name_forms | house_or_lineage_as_stated | rank/title/office_as_stated_with_disclosure_points | nicknames/epithets/aliases/disclosure_points | earlier_life_identity_as_stated_or_NONE | kind_of_being_as_stated | age_as_stated_or_NONE | first_locator | confidence`. Immutable MRRP-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Titles such as princess, prince or young lady identify position, not the person; once a name is disclosed, records use the key. A person who appears in another strand or lane keeps one key only once the relevant gate accepts that identity; until then each appearance is linked as UNRESOLVED_SAME_PERSON.

**State:** `event_id | lane | story_time | subject | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints (including rank, bonds and obligations in force) | evidence_layer/confidence | focalizer | rendering_or_comic_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, PAST_LIFE_MEMORY, RELATIONSHIP, ROMANCE, BOND, STATUS, SUCCESSION, ROLE, MAGIC_ABILITY, RESEARCH_OR_INVENTION, INSTITUTION, OBLIGATION_COMPULSION, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The rendering flag marks states shown only through heightened or comic rendering; OBLIGATION_COMPULSION marks conduct compelled by an order, vow, contract or institutional duty rather than chosen.

**Knowledge:** `event_id | lane | story_time | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told/deduced/research_or_experiment/demonstration/document/doctrine_or_teaching/past_life_memory/confession/rumour/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. Knowledge marked past_life_memory is the subject's account of what the subject remembers, linked to a past-life record; whether it is accurate or applies in this world is a separate question. Telling another person about an earlier life, a secret or a hidden purpose is a knowledge event for the recipient. A fact or plan revealed later is recorded with its event time and its disclosure unit, and the reveal is tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | lane | story_time | from | to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | affection/attraction/desire/commitment_as_expressed_shown_or_narrated (each separately, or NONE) | how_from_names_the_relationship_or_feeling (source wording) | knowledge/power/status/rank/age/dependence_asymmetry | institutional_context (court, household, research, public, private) | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. Romantic or intimate positions are recorded per direction from what is said, shown and narrated; a declaration, a gesture or a narrated feeling in one direction never fills the other. Identity labels appear only in the source's own wording. The two people of the central pair have edges toward each other like anyone else; joint work does not fill them.

**Bond:** `bond_id | lane | story_time | members | kind (kinship/betrothal/engagement/marriage/service_or_retainer/patronage/mentorship/research_partnership/household/faction/oath_or_contract/UNRESOLVED) | formal_or_personal_or_both | arranged_or_initiated_by | authority_invoked | public_or_private | each_member's_stated_position_and_consent_as_shown | obligations_and_benefits_as_stated | formation/change/dissolution_event | change_cause | linked_institution_or_succession_records | evidence_layer/confidence | prior_record | locators/claims`. A bond's formal existence does not establish any member's feelings, and feelings do not establish a formal bond. Dissolving or changing a bond appends a record and never rewrites the earlier one; who dissolved it, before whom and on what stated grounds are recorded separately from what the parties privately thought.

**Address:** `address_id | lane | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/document) | setting (court/household/private/research/public) | address_or_reference | name/title/honorific/kinship_term/epithet/rank_term/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. Titles, honorifics and kinship terms are classified from text, not from anime dialogue or translations. A change in how one person addresses or refers to another, or in the honorific or register used, is a material record.

**Ordinary/expression sample:** `sample_id | lane | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/RESEARCH/COURT/CEREMONIAL/NEGOTIATION/ROMANTIC/CONFLICT/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/narration/document_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, court or formal register, self-reference, endings, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register, and register toward superiors, equals, retainers and intimates is compared per speaker before any pattern is claimed.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction, bond, lane, story time and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | lane/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, low-stakes, research, court, ceremonial, romantic and crisis contexts, interlocutor variety, each person of the central pair, each direction of every material relationship, source layers (narration, speech, thought, document, doctrine statement), past-life separation and contradictory cases.
