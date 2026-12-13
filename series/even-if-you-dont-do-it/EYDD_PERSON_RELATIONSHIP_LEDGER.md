---
title: "Even If You Don't Do It — people, relationships and expression"
series: even-if-you-dont-do-it
artifact_id: EYDD_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: EYDD-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, union, intimacy, address, expression and qualification schemas; zero findings"
source_boundary: "Japanese volumes 01-14 and Another Story volume 15 metadata verified; no narrative admission or inspection"
canonical_home: series/even-if-you-dont-do-it/EYDD_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 (main lane), 0 / 0 (Another Story lane) |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / union records / intimacy records | 0 / 0 / 0 |
| Address records / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Heightened rendering, a monologue's claim, an accusation, a message or a remembered adaptation scene cannot substitute for person-level evidence. Every record carries a lane field (MAIN or AS); preserve both lanes and use only those cross-lane links supported by the [placement record](EYDD_CLAIM_REVISION_LEDGER.md) at the stated horizon.

## Typed schemas

**Identity:** `subject_key | lane | source_name | preferred_name | family/given_name_forms | nicknames/titles/aliases/disclosure_points | first_locator | confidence`. Immutable EYDD-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A person who appears in both lanes keeps one key once the gate accepts that identity; until then each lane's appearance is linked as UNRESOLVED_SAME_PERSON.

**State:** `event_id | lane | subject | unit/scene/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | rendering_register_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, UNION, CONTEXT, ROLE, WORK, HEALTH, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The rendering-register flag marks states shown only through heightened rendering.

**Knowledge:** `event_id | lane | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/UNKNOWN | how_acquired (witnessed/told/message_or_object_found/confession/rumour/inferred) | source_person | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds. SUSPECTS records what the pages show prompting the suspicion. Reader knowledge and character knowledge stay in separate fields.

**Directed relationship:** `event_id | lane | from | to | unit/scene/horizon | expressed_position | shown_conduct | private_position (monologue/message) | recipient_response | inferred_state/confidence | knowledge/power/seniority/work/status_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Spoken, private and messaged positions are recorded separately.

**Union/household:** `union_id | lane | members | union_type (marriage/engagement/cohabitation/other/UNRESOLVED) | status (intact/strained/separated/divorced/ended/UNKNOWN) | household_arrangements_shown (residence, money, work, family, children) | change_event | change_cause | each_member's_stated_position | knowledge_of_third_parties | evidence_layer/confidence | prior_record | locators/claims`. A legal or household status is a fact shown or reported on the page; it does not establish any member's feelings. A status change appends a record and never rewrites the earlier one.

**Intimacy/consent:** `event_id | lane | participants | initiator/addressee | kind (request/offer/refusal/avoidance/act_shown/act_implied/act_reported/off_page/discussion) | depiction_level (implied/off_page/partial/explicit) | consent_and_pressure_evidence | power/seniority/union_context | each_participant's_stated_and_shown_response | third_party_knowledge | consequences | minimal_non_explicit_description | evidence_layer/confidence | locators/claims`. Describe only what the argument needs. Consent is recorded from what the pages show and say, not assumed from a union, earlier affection or later regret; pressure, refusal and ambivalence are kept as shown. Explicit images and excerpts stay in the evidence plane.

**Address:** `address_id | lane | speaker_or_writer | addressee_or_referent | term (source form) | channel (speech/message/thought/caption) | address_or_reference | spousal/name/title/honorific/generic_second_person/addressed_frame/UNRESOLVED | basis | unit/horizon | change_from_prior | locators`. Uses of あなた and spousal reference terms such as 夫, 妻, 旦那 or 嫁 are classified from page evidence; the title alone is not evidence. A change in how one partner addresses or refers to the other is a material record.

**Ordinary/expression sample:** `sample_id | lane | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/DOMESTIC/WORK/SOCIAL/FAMILY/INTIMATE/CRISIS/MIXED) | opportunity | behavior/inaction | speech/thought/message/caption/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (keigo, plain form, endings, hesitation, silence) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought and message voice are not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction, lane and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | lane/unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, domestic, work, social, family, intimate and crisis contexts, interlocutor variety, both sides of each union, source layers (speech, thought, message, accusation, confession) and contradictory cases.
