---
title: "The Neverending Winter, the Land of Broken Dreams — people, relationships and expression"
series: the-neverending-winter
artifact_id: TNW_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: TNW-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, knowledge, aims-and-wishes, directed-edge, expression and qualification schemas; zero findings"
source_boundary: "Single Japanese prose-novel EPUB metadata verified; no narrative admission or inspection"
canonical_home: series/the-neverending-winter/TNW_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected units | 0 / 0 |
| Established people / state / knowledge / aims events | 0 / 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Stated ages recorded | 0 (every age UNVERIFIED) |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A narrator's account of another person, a character's account of someone they have not seen, a dreamed or remembered figure, the title's wording, an outside summary or the author's other books cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name(exact attested script) | reading(basis: ruby/official Japanese listing/other §15.2 source; status) | official_spelling_or_project_transliteration(status VERIFIED/PROJECT_TRANSLITERATION/DISPUTED/UNKNOWN/DEFERRED; reference or earliest permitted review point) | preferred_name | descriptive_handle_before_naming | nicknames/forms_of_address/disclosure_points | stated_age_or_UNVERIFIED (with locator) | stated_school_or_life_stage_or_UNVERIFIED | narrator_role(NARRATOR/FOCALIZER/NONE, by section) | frame_of_first_appearance(WAKING/DREAM/MEMORY/IMAGINED/UNDETERMINED) | first_locator | identity_uncertainty | confidence`. Immutable TNW-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A person whose name or identity is withheld keeps one key from first appearance, with the naming recorded as a disclosure point; a later disclosure that two figures are one person, that one figure is two, that someone is not who they seemed, or that a dreamed or remembered figure is or is not a waking person, is a correction with history, not a silent merge or split. A narrator who is a person in the story has a subject key like anyone else. Readings and official spellings are recorded through [handoff §15.2](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#152-knowledge-boundaries-concealment-and-aliases) as the method's [name-evidence rule](TNW_ANALYTICAL_METHOD.md#name-readings-and-official-spellings) states: within the prospective horizon, without spoilers, never from an ordinary kanji reading, the import's transliterations or the English routing label, and never by a reader opening material that could reveal a later name or identity; a spelling that would expose a concealed identity stays DEFERRED. An age or life stage is recorded only as the text states it; presentation, narration's impressions, a role or an illustration leaves it UNVERIFIED, and the method's [age and minor-safety gate](TNW_ANALYTICAL_METHOD.md#age-and-minor-safety-gate) applies while it is a minor's or unverified.

**State:** `event_id | subject | unit/section/horizon | event_time | frame | valid_from/until | prior_event | proposition | disposition/development/temporary_condition/phenomenon_attributed | trigger/stakes/constraints | evidence_layer/confidence | reporting_voice(narrator, self, other) | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, PHENOMENON, REVEALED_NOT_NEW, UNRESOLVED. The reporting voice records whose account establishes the state; a narrator's description of their own or another's feeling is a report. PHENOMENON marks a change the text attributes to an in-world force, kept apart from a person's own development until the attribution is supported. A state shown only in a dream, memory or undetermined frame is recorded with that frame and does not become a waking state without a connection in the text.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/MISINFORMED/UNKNOWN | how_acquired(told, witnessed, dreamed, remembered, inferred, document) | event_time | disclosure_unit | reader_horizon | narrator_time_of_telling_knowledge_if_differs | source_layer/confidence | prior_event | locators/claims`. UNAWARE and MISINFORMED require diagnostic evidence; silence is not proof. A belief about the setting's rules, about time or about what is real links the setting-rule, time/season or reality-frame record it rests on. Where a retrospective narrator knew at the time of telling what they did not know in the scene, both states are recorded. Each person's sense of elapsed time or season is a knowledge state, not a fact about the world.

**Aims and wishes:** `event_id | subject | unit/section/horizon | aim_or_wish_as_stated (source form of any use of 夢 or other wording, with gloss) | sense(ASPIRATION/WISH/SLEEP_DREAM/OTHER, with evidence) | stated_by(self/other/narrator) | pursued_through | obstacle_or_cost | outcome(PURSUED/DEFERRED/ABANDONED/LOST/CHANGED/ACHIEVED/UNRESOLVED) | whose_account | prior_event | locators/claims`. An aim attributed by another person or by the narrator is that voice's account. The sleep sense of 夢 is recorded here only where the text ties a dream to a person's wish; otherwise it belongs in the reality-frame records of the [setting, time and narration ledger](TNW_SETTING_TIME_AND_NARRATION_LEDGER.md). This schema serves the title's possible sense of broken aspirations; if the first-unit review finds aims are not a recurring concern, it stays empty and the decision is recorded below.

**Directed relationship:** `event_id | from | to | unit/section/horizon | frame | bond_type_as_established(family/friendship/school_or_work/guardianship/other/UNVERIFIED) | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | reporting_voice | knowledge/power/age_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A narrator's account of an edge in which the narrator is a party records the narrator's side as self-report and the other side as the narrator's inference unless the other person's conduct or speech supports it. An edge involving a minor or a person of unverified age follows the age and minor-safety gate: any romantic or sexual dimension is recorded only by neutral category name with a content-flag reference, never described.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | frame | situation(ORDINARY/CRISIS/MIXED) | opportunity | behavior/inaction | narration/speech/thought/document/ruby_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature (address, self-reference, politeness, sentence endings, dialect, orthographic choice) | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Narration voice and private thought are not spoken register.

**Qualification:** `subject_key | assessment_boundary | stated_age_or_UNVERIFIED | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted unit. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary and crisis contexts, interlocutor variety, source layers, which narrator's account carries each state, knowledge and frame states at their own horizons, stated ages and age-gate compliance, and contradictory cases.

| History ID | Date | Operation | Result |
|---|---|---|---|
| TNW-PH-001 | 2027-01-02 | Initialized identity (with stated-age field), state, knowledge, aims-and-wishes, directed-edge, expression and qualification schemas | No person, relationship or age finding |
| TNW-PH-002 | 2027-01-02 | Identity schema routes readings and official spellings through handoff §15.2 with a status field, within the prospective horizon | No person or name finding |
