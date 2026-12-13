---
title: "Return from Death — people, relationships and expression"
series: return-from-death
artifact_id: RFD_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: RFD-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, course-tagged state, knowledge and memory, directed-edge, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese novel volumes 01-03 and manga-adaptation volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/return-from-death/RFD_PERSON_RELATIONSHIP_LEDGER.md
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

Each record links full causal prose and exact witness support. A self-description, a recollection, a narrator's or another character's assessment, comic rendering, an illustration, a manga panel or a remembered adaptation scene cannot substitute for person-level evidence. Every record carries a lane value (LN or MG), a component value (MAIN, BONUS or APPARATUS) and a course field (an accepted course ID, or UNPLACED). Bonus-story records are not merged with main-sequence records until the bonus-placement gate passes; manga records describe the manga and enter novel-lane synthesis only as ADAPTATION claims under an accepted correspondence record. A state known only through a memory account carries that account's ID and is never recorded as an established state.

## Typed schemas

**Identity:** `subject_key | lane | source_name (base text) | ruby_reading | preferred_name | family/given_name_forms | nicknames/titles/aliases/disclosure_points | courses_in_which_present | kind_status_house_or_school_affiliation_as_stated | gender_as_stated_or_NONE | age_as_stated_or_NONE (per course) | first_locator | confidence`. Immutable RFD-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. One person keeps one key across courses once the text links the earlier-course and re-lived-course appearances; until a course-placement record accepts that identity, the appearances are linked as UNRESOLVED_SAME_PERSON. An English routing label never fills the gender field.

**State:** `event_id | lane | course | subject | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer | temporal_stance (present/recollection/anticipation/flashback) | memory_account_ID_if_any | rendering_or_comic_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, MEMORY, RELATIONSHIP, ROLE, STATUS, WORLD, RESOURCE, RETURN, DIVERGENCE, REVEALED_NOT_NEW, UNRESOLVED. RETURN marks a change that the text ties to a death and return; DIVERGENCE links a re-lived-course state to its divergence record. Keep a difference from a depicted state distinct from a difference against a memory account alone. An earlier-course state never becomes the starting state of the same person in the re-lived course unless the text establishes that the person carries it.

**Knowledge and memory:** `event_id | lane | course | subject | proposition | KNOWS/BELIEVES/SUSPECTS/REMEMBERS_FROM_EARLIER_COURSE/FOREKNOWS/UNAWARE/CONCEALS/MISREPRESENTS/UNKNOWN | how_acquired (witnessed/told/deduced/document/confession/rumour/carried_across_return/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. REMEMBERS_FROM_EARLIER_COURSE requires the text to present the memory; FOREKNOWS records a belief, drawn from an earlier course, that something will happen, and is checked against outcome. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds, including concealment of the return itself; MISREPRESENTS requires evidence of a contrary statement made knowingly. Reader knowledge, focalizer knowledge and other characters' knowledge stay in separate fields. A fact about an earlier course disclosed later is recorded with its event time and disclosure unit, and the disclosure is tagged REVEALED_NOT_NEW.

**Directed relationship:** `event_id | lane | course | from | to | unit/scene/horizon | expressed_position | shown_conduct | narrated_or_private_position | recipient_response | inferred_state/confidence | knowledge/memory/power/status/age_asymmetry | evidence_layer | memory_account_ID_if_recalled | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, narrated and private positions are recorded separately. Each course has its own edges: neither directly depicted conduct nor a memory account of an earlier edge fills the same pair's re-lived-course edge. Link the account only for recalled evidence. Record inferred feelings separately from observed conduct; only independently supported carry-over belongs to the rememberer's edge, not automatically to the other person's. The 好感度 of the title is paratext and never a value in this table.

**Address:** `address_id | lane | course | speaker_or_writer | addressee_or_referent | term (source form and ruby) | channel (speech/thought/narration/document) | address_or_reference | name/title/honorific/kinship_term/epithet/UNRESOLVED | basis | unit/horizon | change_from_prior (including change from an earlier-course form) | locators`. Titles, honorifics and forms of address are classified from text, not from adaptation dialogue or translations. A change in how one person addresses another, a difference between courses, or a slip into an earlier-course form of address is a material record.

**Ordinary/expression sample:** `sample_id | lane | course | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/LOW_STAKES/SCHOOL/LESSON_OR_EXAM/SOCIAL/ROMANTIC/CONFLICT/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/narration/document_layer | attribution_confidence | brief_Japanese_form_with_ruby/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, formal or class-marked register, self-reference, endings, verbal tic, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narrated thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction, lane, course and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | lane/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, low-stakes, school, social, romantic, conflict and crisis contexts, interlocutor variety, each course separately, each direction of every major edge, source layers (narration, speech, thought, recollection, document) and contradictory cases.
