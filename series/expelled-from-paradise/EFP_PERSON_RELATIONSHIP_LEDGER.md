---
title: "Expelled from Paradise — people, relationships and expression"
series: expelled-from-paradise
artifact_id: EFP_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: EFP-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, embodiment, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese prose-novel lanes M0 (mission.0) and R2 (2.0): import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/expelled-from-paradise/EFP_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected novels | 0 / 0 |
| Established people / state / knowledge / embodiment events | 0 / 0 / 0 / 0 |
| Cross-lane identity correspondences | 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Stated ages | None recorded; every age UNVERIFIED |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's account of another person, a character's account of someone they have not met, a title's wording, the other novel, the film or an outside summary cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | lane(M0/R2) | source_name_as_attested(script preserved) | reading | reading_basis(RUBY/OFFICIAL_JP_LISTING/SPOKEN_WITNESS/UNVERIFIED, with locator) | official_latin_or_english_spelling | spelling_status(VERIFIED/PROJECT_TRANSLITERATION/CONFLICTING/UNKNOWN) | spelling_check(reference and scope, or UNSUCCESSFUL/BLOCKED/DEFERRED with earliest permitted review point) | preferred_name | code_names/designations | descriptive_handle_before_naming | nicknames/forms_of_address/disclosure_points | narrator_role(NARRATOR/FOCALIZER/NONE, by section) | stated_age_or_UNVERIFIED | age_source_layer/locator | first_locator | identity_uncertainty | confidence`. Immutable EFP-P0001-style project keys are assigned only after inspection, per lane; they are not global discovery IDs. A person whose name or identity is withheld keeps one key from first appearance, with the naming recorded as a disclosure point. A later disclosure that two figures are one person, that one figure is two or more (a copy, backup or other instance), or that someone is not who or what they seemed, is a correction with history, not a silent merge or split. A narrator who is a person in the story, and an artificial mind the text treats as a person, has a subject key like anyone else. An age is recorded only as the text states it; a body's appearance, an illustration, a role or a manner of speech never fills the field. The name fields follow [handoff contract §15.2](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) and the method's name-evidence rules: written form, reading and spelling are separate facts; a reading needs ruby, an attributable official Japanese listing or an attributable spoken identification; a spelling attested only in film material is attributed to the film and leaves the lane's spelling unverified; one lane's form does not fill the other lane's record before a SUPPORTED correspondence; and a check deferred for a prospective horizon records its earliest permitted review point without revealing restricted details.

**Cross-lane identity correspondence:** `correspondence_id | M0_subject_key | R2_subject_key | basis (same name, same designation, explicit reference, shared history, other) | supporting_locators_in_each_lane | divergences | status (PROPOSED/SUPPORTED/CONTESTED/REJECTED) | gate_reference`. A shared name alone is PROPOSED. Each lane keeps its own key, states and edges; a SUPPORTED correspondence links them and never merges their evidence.

**State:** `event_id | subject | lane/section/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/form_attributed/institution_imposed | trigger/stakes/constraints | evidence_layer/confidence | reporting_voice(narrator, self, other, machine) | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, EMBODIMENT, INSTITUTION, REVEALED_NOT_NEW, UNRESOLVED. The reporting voice records whose account establishes the state; a narrator's description of their own or another's feeling is a report. EMBODIMENT marks a change the text attributes to a change of form or body, kept apart from a person's own development until the attribution is supported.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired (experience, report, data transfer, memory copy, other) | event_time | disclosure_unit | reader_horizon | narrator_time_of_telling_knowledge_if_differs | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. A belief about the setting's rules links the world-rule record it rests on. Where a retrospective narrator knew at the time of telling what they did not know in the scene, both states are recorded. Knowledge the text says was transferred, copied or erased is recorded as the text states it, with its source layer.

**Embodiment:** `event_id | subject | lane/section/horizon | event_time | form_as_stated (DATA_OR_VIRTUAL, MANUFACTURED_BODY, BIOLOGICAL_BODY, MACHINE, ARTIFICIAL_MIND, OTHER, UNKNOWN) | transition (none, entry, exit, transfer, copy, restoration, ending, other) | stated_age_or_origin_of_form_or_UNVERIFIED | whose_account | evidence_layer/confidence | prior_event | related_world_rule_records | locators/claims`. A form is recorded only as the text states or shows it; a general-knowledge description of the franchise never fills it. Whether an entity remains the same person across a transition is recorded as the text claims, narrates or demonstrates it, with the strongest alternative. This schema serves the general-knowledge premise; if the first-unit review finds embodiment is not a recurring question, it stays empty and the decision is recorded below.

**Directed relationship:** `event_id | from | to | lane/section/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | reporting_voice | knowledge/power/rank/form/age_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A narrator's account of an edge in which the narrator is a party records the narrator's side as self-report and the other side as the narrator's inference unless the other person's conduct or speech supports it. Edges never cross lanes; a relationship shown in both novels is two lane-specific edge histories linked by a SUPPORTED identity correspondence. Any edge involving a minor, or a person whose age is unverified, is recorded under the method's framing gate: conduct and framing in neutral categories only, with an owner flag where the gate requires one.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | lane/state/horizon | situation(ORDINARY/CRISIS/MIXED) | opportunity | behavior/inaction | narration/speech/thought/document/log/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address, self-reference, politeness, sentence endings, jargon, script choice) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narration voice and private thought are not spoken register.

**Qualification:** `subject_key | lane(s) | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted novel. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, lane, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary and crisis contexts, interlocutor variety, source layers, which narrator's account carries each state, knowledge and embodiment states at their own horizons, cross-lane correspondences and their support, stated ages and their source layers, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| EFP-PH-001 | 2027-01-02 | Initialized identity, cross-lane correspondence, state, knowledge, embodiment, directed-edge, expression and qualification schemas | No person, relationship, age or embodiment finding |
| EFP-PH-002 | 2027-01-02 | Identity schema routes written form, reading and official spelling through handoff §15.2, with prospective-horizon deferral | No person or name finding |
