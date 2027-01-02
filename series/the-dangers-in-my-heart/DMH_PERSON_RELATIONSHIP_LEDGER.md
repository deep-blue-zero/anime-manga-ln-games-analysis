---
title: "The Dangers in My Heart — people, relationships and expression"
series: the-dangers-in-my-heart
artifact_id: DMH_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: DMH-G1
version: "1.0"
status: canonical
authority_scope: "Typed identity and age-status, state, knowledge, directed-edge, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese main-series volumes 01-14 Calibre import and Drive propagation metadata verified (V01 and V12 whole EPUBs; twelve volumes as two-part CBZ page-image derivatives); no narrative admission or inspection"
canonical_home: series/the-dangers-in-my-heart/DMH_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / address records | 0 / 0 |
| Japanese or ordinary samples | 0 |
| Age status recorded from the pages | NONE; every person UNVERIFIED |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A thought caption, comic rendering, a rumour, the title, the routing instruction, the adaptation or an outside synopsis cannot substitute for person-level evidence. Every record follows the method's [minor-protection content gate](DMH_ANALYTICAL_METHOD.md#content-gate): fields about covered material hold neutral category names, flag IDs and locators only, never description.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | nicknames/aliases/disclosure_points | first_locator | age_status (STATED_MINOR/STATED_ADULT/UNVERIFIED) | stated_age_or_school_year_with_locator_or_NONE | confidence`. Immutable DMH-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Age status is recorded only as the pages state it; a school setting, uniform, drawing style or outside statement does not set it, and UNVERIFIED is never resolved by assumption. The content gate treats STATED_MINOR and UNVERIFIED alike. If the title's first-person voice proves to belong to a person, that is recorded here with its first locator, never assumed in advance.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | interior_channel_flag | comic_presentation_flag | change_cause | content_gate_flag_id_or_NONE | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, INSTITUTION, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The interior-channel flag marks states known only from the subject's own thought or narration; the comic-presentation flag marks states shown only through exaggerated or symbolic rendering. A state that touches a covered category carries only its flag ID and a framing-level proposition.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/UNKNOWN | how_acquired (witnessed/told/discovered/rumour/inferred) | source_person | concealed_from | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds, and names from whom. What a focal character thinks is that character's belief, not shared knowledge, and reader knowledge and character knowledge stay in separate fields.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | relation_category (TRUST/DEPENDENCE/CARE/IRRITATION/CONFLICT/AVOIDANCE/RIVALRY/AUTHORITY/ATTRACTION_AND_ATTACHMENT_FRAMING/OTHER) | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/age/school_year/authority_asymmetry | content_gate_flag_id_or_NONE | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. ATTRACTION_AND_ATTACHMENT_FRAMING, and any edge between an adult and a STATED_MINOR or UNVERIFIED person that the gate covers, is recorded at framing level only: the category, who frames it (narrative, the subject's stated view, another character, comic presentation), the flag ID and the summary-level consequence. Its expressed-position, shown-conduct and response fields stay empty.

**Address:** `address_id | speaker | addressee | term (source form) | channel (speech/thought/written) | surname/given_name/nickname/title/kinship/honorific/UNRESOLVED | setting (class/school/family/public/private) | basis | unit/horizon | change_from_prior | locators`. A change in address between people is recorded with its setting; it is not by itself evidence of relational change. Address terms from a covered sequence follow the content gate.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/SCHOOL/FAMILY/PUBLIC/PRIVATE/MIXED) | opportunity | behavior/inaction | speech/thought/caption/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. SCHOOL and FAMILY are provisional and are replaced by the settings the pages actually show. Missing opportunity is GAP. Private thought is not spoken register. Lettering from a covered sequence is marked present and not transcribed.

**Qualification:** `subject_key | age_status | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. A monograph of a STATED_MINOR or UNVERIFIED subject follows the content gate throughout.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. A later statement of age or school year appends an identity correction at its own horizon and triggers review of every record for that subject against the content gate. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school, family and public contexts, interlocutor variety, source layers (speech, thought, narration, rumour, diegetic writing), contradictory cases, that no age status has been assumed, and that no covered edge holds more than framing-level content.
