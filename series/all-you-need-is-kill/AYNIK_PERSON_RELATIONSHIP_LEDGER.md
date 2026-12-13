---
title: "All You Need Is Kill — people, relationships and expression"
series: all-you-need-is-kill
artifact_id: AYNIK_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: AYNIK-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, iteration-tagged state, knowledge and memory, directed-edge, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese novel (one unnumbered volume) and manga-adaptation volumes 01-02 metadata verified; no narrative admission or inspection"
canonical_home: series/all-you-need-is-kill/AYNIK_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (LN), 0 / 0 (MG) |
| Established people / state / knowledge and memory events | 0 / 0 / 0 |
| Directed edges | 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A self-description, a recollection, a narrator's summary, a narrator's or another character's assessment, stylized rendering, an illustration, a manga panel or a remembered film or adaptation scene cannot substitute for person-level evidence. Every record carries a lane value (LN or MG), a component value (MAIN or APPARATUS) and an iteration field (an accepted iteration ID, an accepted iteration-block ID, BACKSTORY, or UNPLACED). Manga records describe the manga and enter novel-lane synthesis only as ADAPTATION claims under an accepted correspondence record. A state known only through a memory account carries that account's ID and is never recorded as an established state; a state known only from a narrated summary of several iterations carries the block ID and is not assigned to any single iteration.

## Typed schemas

**Identity:** `subject_key | lane | source_name (base text, script as given) | ruby_reading | preferred_name | family/given_name_forms | nicknames/call_signs/ranks/titles/aliases/disclosure_points | unit_or_affiliation_as_stated | nationality_or_origin_as_stated_or_NONE | carries_memory_across_reset (YES/NO/UNKNOWN, with basis) | repeats_or_has_repeated (YES/NO/UNKNOWN, with basis) | gender_as_stated_or_NONE | age_as_stated_or_NONE | first_locator | confidence`. Immutable AYNIK-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. One person keeps one key across iterations. Adaptation casting, film names and translated names never fill identity, gender, nationality or age fields; a name used only in an adaptation is never recorded as an alias.

**State:** `event_id | lane | iteration_or_block | subject | unit/tranche/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/practised_competence/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer | temporal_stance (present iteration/recollection/summary/anticipation/backstory) | memory_account_or_block_ID_if_any | rendering_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, MEMORY, SKILL, RELATIONSHIP, ROLE, RANK, STATUS, WORLD, RESOURCE, INJURY, RESET, DIVERGENCE, REVEALED_NOT_NEW, UNRESOLVED. RESET marks a change that the text ties to a death and reset, including a return to an iteration-start state; DIVERGENCE marks a state that differs from the same person's state at the same point in an earlier iteration, linked to its divergence record. For a person who does not carry memory across a reset, a state from one iteration never becomes that person's starting state in the next unless the text establishes it. For the repeating character, accumulated state is recorded with the iteration in which it was acquired.

**Knowledge and memory:** `event_id | lane | iteration_or_block | subject | proposition | KNOWS/BELIEVES/SUSPECTS/REMEMBERS_FROM_EARLIER_ITERATION/FOREKNOWS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told/deduced/document/report/orders/confession/rumour/carried_across_reset/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. REMEMBERS_FROM_EARLIER_ITERATION requires the text to present the memory; FOREKNOWS records a belief, drawn from an earlier iteration, that something will happen, and is checked against outcome. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds, including concealment of the repetition itself; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. A fact about an earlier iteration or backstory disclosed later is recorded with its event time and disclosure unit, and the disclosure is tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | lane | iteration_or_block | from | to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | knowledge/memory/rank/power/skill/age_asymmetry | carried_history_basis (iterations remembered by the from-person, or NONE) | memory_account_ID_if_any | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. Each iteration has its own edges: the repeating character's edge may carry history from iterations the other person does not remember, and that carried history never fills the other person's edge in any iteration. Military rank and command relations are recorded as such and do not by themselves establish a personal stance.

**Address:** `address_id | lane | iteration_or_block | speaker_or_writer | addressee_or_referent | term (source form, script and ruby) | channel (speech/thought/narration/radio_or_comms/document) | address_or_reference | name/rank/call_sign/title/honorific/kinship_term/epithet/UNRESOLVED | basis | unit/horizon | change_from_prior (including change across iterations) | locators`. Ranks, call signs, honorifics and forms of address are classified from text, not from adaptation dialogue or translations. A change in how one person addresses another, including a difference between iterations, is a material record.

**Ordinary/expression sample:** `sample_id | lane | iteration_or_block | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/BARRACKS/TRAINING/BRIEFING/OFF_DUTY/SOCIAL/ROMANTIC/CONFLICT/BATTLE/MIXED) | opportunity | behavior/inaction | speech/thought/narration/radio/document_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, military address, command or report register, slang, loanword use, self-reference, endings, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit or tranche. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction, lane, iteration and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | lane/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, barracks, training, off-duty, social, romantic, conflict and battle contexts, interlocutor variety, each iteration or block separately, each direction of every major edge, source layers (narration, speech, thought, recollection, summary, radio, document) and contradictory cases.
