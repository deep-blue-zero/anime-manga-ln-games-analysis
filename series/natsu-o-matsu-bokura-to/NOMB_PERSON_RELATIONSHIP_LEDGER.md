---
title: "Natsu o Matsu Bokura to, Uchuuhikoushi no Hakkotsu Shitai — people, relationships and expression"
series: natsu-o-matsu-bokura-to
artifact_id: NOMB_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: NOMB-G1
version: "1.0"
status: canonical
authority_scope: "Typed person (with age status), knowledge, presence, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese single-volume prose novel (V01) metadata verified from the 2026-12-26 Calibre import and Drive propagation manifests; no narrative admission or inspection"
canonical_home: series/natsu-o-matsu-bokura-to/NOMB_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 (no unit defined) |
| Established people / state / knowledge / presence events | 0 / 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Character ages | UNVERIFIED for every person; no text read |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's account of another person, a narrated "we", a character's account of someone they have not seen, the title's wording, the cover, an adaptation or an outside summary cannot substitute for person-level evidence. The method's [age, consent and sensitive-content gate](NOMB_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) governs every record type below.

## Typed schemas

**Identity:** `subject_key | source_name | reading | preferred_name | descriptive_handle_before_naming | nicknames/forms_of_address/disclosure_points | group_membership_as_stated(by unit) | narrator_role(NARRATOR/FOCALIZER/NONE, by section) | age_or_school_year_as_text_states | age_status(STATED/INFERRED_FROM_TEXT/AGE_UNVERIFIED) | age_locator | first_locator | identity_uncertainty | confidence`. Immutable NOMB-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Every subject starts AGE_UNVERIFIED. STATED requires an explicit statement in the text with its locator; INFERRED_FROM_TEXT requires a cited textual basis (for example a stated school year) and its rival reading, and it never lifts the method's [gate](NOMB_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate), which handles such a person as AGE_UNVERIFIED; a cover, illustration, pronoun, genre convention or the title never sets an age. A person whose name or identity is withheld, including the person whose remains are found if any are, keeps one key from first appearance, with the naming recorded as a disclosure point; a later disclosure that two figures are one person, that one figure is two, or that someone is not who they seemed, is a correction with history, not a silent merge or split. A narrator who is a person in the story has a subject key like anyone else.

**State:** `event_id | subject | unit/section/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | reporting_voice(narrator, narrated_group, self, other) | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, LOSS, REVEALED_NOT_NEW, UNRESOLVED. The reporting voice records whose account establishes the state; a narrator's description of their own or another's feeling is a report, and a state narrated for a group is recorded per member only where the text supports it for that member.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | narrator_time_of_telling_knowledge_if_differs | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. A belief about an unexplained proposition links the world-state record it rests on; a belief about an open question links the question. Where a retrospective narrator knew at the time of telling what they did not know in the scene, both states are recorded.

**Presence:** `event_id | subject | unit/section/horizon | event_time | place_as_narrated_or_claimed | PRESENT/ABSENT/ARRIVED/DEPARTED/MISSING/BELIEVED_MISSING_BY/DEAD/BELIEVED_DEAD_BY/RETURNED/UNKNOWN | whose_account | evidence_layer/confidence | prior_event | place/time_record | locators/claims`. A person reported missing or dead by one character is BELIEVED_MISSING_BY or BELIEVED_DEAD_BY that character until the text shows it. Remains whose identity is not established are linked to a descriptive handle, not to a person, until the text links them.

**Directed relationship:** `event_id | from | to | unit/section/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | reporting_voice | knowledge/power/age_asymmetry (with each party's age status) | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A narrator's account of an edge in which the narrator is a party records the narrator's side as self-report and the other side as the narrator's inference unless the other person's conduct or speech supports it. Where an edge involves a minor or an AGE_UNVERIFIED person and falls within the sensitive-content gate, the row records only the gate category, the framing and the owner-flag ID, never descriptive content.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/GROUP/CRISIS/MIXED) | opportunity | behavior/inaction | narration/speech/thought/document/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address, self-reference such as ぼく or ぼくら, politeness, sentence endings, dialect, orthographic choice) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narration voice and private thought are not spoken register.

**Qualification:** `subject_key | assessment_boundary | age_status_at_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history. An age status changes only by a correction record citing the new locator.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, group and crisis contexts, interlocutor variety, source layers, which narrator's account carries each state, whether a group view has been split into supported member views, knowledge and presence states at their own horizons, every age status against its locator, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| NOMB-PH-001 | 2027-01-02 | Initialized identity (with age status), state, knowledge, presence, directed-edge, expression and qualification schemas | No person, relationship, age or presence finding |
