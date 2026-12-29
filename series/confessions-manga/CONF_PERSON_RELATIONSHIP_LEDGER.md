---
title: "Confessions (manga) — people, relationships and expression"
series: confessions-manga
artifact_id: CONF_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: CONF-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, concealment, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Japanese standalone manga adaptation 告白, one EPUB, metadata verified; no narrative admission or inspection"
canonical_home: series/confessions-manga/CONF_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected chapters | 0 / 0 |
| Established people / state / knowledge / concealment events | 0 / 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support, and names whose account and which frame the evidence comes from. A teller's account of another person, a visualized account or a remembered scene from the novel or film cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | nicknames/aliases/anonymizations/disclosure_points | first_locator | confidence`. Immutable CONF-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A person known first only by role or anonymously keeps one key when later named, with the naming point recorded.

**State:** `event_id | subject | chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | account_source(OWN_ACCOUNT/OTHER_ACCOUNT:<teller>/UNFRAMED/DOCUMENT) | frame | evidence_layer/confidence | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/MISINFORMED/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_chapter | reader_horizon | account_source/frame | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. A teller's statement about what someone else knew is that teller's claim.

**Concealment:** `event_id | subject | concealed_or_misrepresented_proposition | from_whom | method(SILENCE/DENIAL/FALSE_ACCOUNT/PARTIAL_ACCOUNT/UNKNOWN) | when_established | when_disclosed_to_reader | account_source/frame | evidence_layer/confidence | counterevidence/alternative | claims/locators`. A deception is recorded only when the pages establish both the concealed matter and the subject's knowledge of it; otherwise record a hypothesis in the claim ledger.

**Directed relationship:** `event_id | from | to | chapter/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/age/institutional_asymmetry | account_source/frame | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically, and one person's account of a relationship does not fill the other direction.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | chapter/state/horizon | situation(ORDINARY/DOMESTIC/INSTITUTIONAL/CONFRONTATION/NARRATING/MIXED) | opportunity | behavior/inaction | speech/thought/caption/document/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. NARRATING marks a person's voice while giving an account, kept apart from their in-scene speech. Missing opportunity is GAP. Private thought is not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. A person seen mostly through others' accounts can still qualify; the rationale states how far their interiority is labeled inference.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted chapter. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction, account source and horizon without replacing history. When a later account revises an earlier one, append a new record pointing to the prior record; do not overwrite the earlier state. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, domestic, institutional, confrontation and narrating contexts, interlocutor variety, own-account versus other-account balance, source layers and contradictory cases.
