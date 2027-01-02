---
title: "RE:BEL ROBOTICA — people, relationships and expression"
series: rebel-robotica
artifact_id: RBR_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: RBR-G1
version: "1.0"
status: canonical
authority_scope: "Typed person (including entity status), knowledge, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese light-novel main volume and zero volume (RE:BEL ROBOTICA, RE:BEL ROBOTICA 0) metadata verified; no narrative admission or inspection"
canonical_home: series/rebel-robotica/RBR_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes (main / ZR) | 0 / 0 and 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Entity-status assertions | 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Narration about a person, an illustration of them, the title's wording, robot-fiction convention or an outside summary cannot substitute for person-level evidence. "Person" here covers any being the text gives conduct, speech or represented thought, human or made; recording a made being in this ledger takes no position on whether the text treats it as a person.

## Typed schemas

**Identity:** `subject_key | lane(s) | source_name | reading_if_given | preferred_name | nicknames/designations/address_forms/disclosure_points | entity_class_as_established (HUMAN/ARTIFICIAL/OTHER/UNDETERMINED) with source layer | first_locator | first_illustration_locator_or_NONE | confidence`. Immutable RBR-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A name's reading is recorded only where ruby or the text supplies it. A being appearing under the same name in both lanes receives one key only after an accepted CONTINUITY claim identifies them; until then each lane's figure keeps its own key. Entity class starts UNDETERMINED and changes only with located evidence.

**Entity status:** `event_id | subject | lane | unit/chapter/horizon | asserted_status (PERSON/TOOL/PROPERTY/WEAPON/CITIZEN/OTHER/CONTESTED, in source wording) | asserting_party (speaker, institution, narrator, the subject itself) | source_layer (CLAIMED/NARRATED/DEMONSTRATED/INFERRED/LABEL) | treatment_shown | the subject's own conduct or response | prior_event | counterevidence/alternative | locators/claims`. An asserted status is one party's position at one horizon; a later assertion appends rather than overwrites. The ledger records what the text claims and shows and never supplies an analyst verdict on machine consciousness or rights. This schema is conditional: if no artificial or made agent appears in a lane, it closes as NOT_APPLICABLE for that lane with the first review's reference.

**State:** `event_id | subject | lane | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | focalizer_or_narrator | narration_only_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, MODIFICATION, REVEALED_NOT_NEW, UNRESOLVED. MODIFICATION covers a change the text attributes to repair, reprogramming, upgrade, injury or other alteration of a being's body or system, with its source layer; it is not assumed wherever a made being changes. The narration-only flag marks states known only through a narrator's or focal character's account, with no independent conduct or speech.

**Knowledge:** `event_id | subject | lane | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired (including stored data or memory as the text presents it) | event_time | disclosure_chapter | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Reader knowledge, each lane's horizon and each person's knowledge are recorded separately. A claim that a being has stored, erased or altered memories is a claim with a source layer, not a knowledge event by itself.

**Directed relationship:** `event_id | from | to | lane | unit/chapter/horizon | expressed_position | shown_conduct | recipient_response | narrated_account_and_focalizer | inferred_state/confidence | knowledge/power/status/control_asymmetry (maker, owner, operator, commander, dependant, as shown) | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A control relation (one party made, owns, operates or can disable the other) is recorded as an asymmetry with its source layer; it does not by itself establish obedience, loyalty or affection in either direction.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | lane | unit/state/horizon | situation(ORDINARY/SCHOOL/WORK/LEISURE/HEIGHTENED/MIXED) | opportunity | behavior/inaction | layer(NARRATION/DIALOGUE/THOUGHT/FREE_INDIRECT/WRITTEN_MESSAGE/SYSTEM_OUTPUT) | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register, narration register belongs to the narrator, not automatically to the focal character's speech, and a displayed or logged machine output is a separate layer from the same being's speech.

**Qualification:** `subject_key | lane(s) | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction, lane and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school or work, leisure and heightened contexts, interlocutor variety, narration-only states, entity-status assertions by party, source layers, lane limits and contradictory cases.
