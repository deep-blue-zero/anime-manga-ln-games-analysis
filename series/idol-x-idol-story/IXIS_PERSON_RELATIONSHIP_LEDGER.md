---
title: "IDOL x IDOL STORY! — people, relationships and expression"
series: idol-x-idol-story
artifact_id: IXIS_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: IXIS-G1
version: "1.1"
status: canonical
authority_scope: "Typed person, knowledge, directed-edge, persona, expression and qualification schemas; zero findings"
source_boundary: "Run IXIS-RUN-20261228-V01-V12: Japanese collected volumes V01-V12; each volume admitted at its own frontier; see the entrypoint for the committed high-water mark"
canonical_home: series/idol-x-idol-story/IXIS_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / persona records / Japanese or ordinary samples | 0 / 0 / 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Comic rendering, a running gag, a stage persona, a profile page, another idol franchise or a remembered adaptation cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name (original script) | kana_reading + basis (page furigana, official listing, unverified) | Latin form + basis (official, project transliteration, unknown) | nicknames/stage_names/unit_names/aliases/disclosure_points | first_locator | confidence`. Immutable IXIS-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. A stage name and a private name of the same person share one key.

**State:** `event_id | subject | unit/strip/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | comic_presentation_flag | stage_or_offstage | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, CAREER, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. The comic-presentation flag marks states shown only through exaggerated rendering; stage_or_offstage records whether the state was shown in a public role.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/CONCEALS/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. CONCEALS requires evidence that the subject knows and withholds. Reader knowledge and character knowledge stay in separate fields.

**Directed relationship:** `event_id | from | to | unit/strip/horizon | context (unit/group, rivalry, mentorship, staff, fan, school, family, other) | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/seniority/career_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. A fan's attachment to an idol and the idol's response are separate edges.

**Persona:** `persona_id | subject | public_name_or_role | channel (stage, broadcast, event, online, interview, other) | presented_traits_and_speech | audience | offstage_comparison | who_on_page_knows_the_difference | maintained/changed/dropped | unit/horizon | locators/claims`. A persona is a presented role, not direct evidence of private disposition; offstage conduct does not falsify it as a performance. No gap is recorded without page evidence for both sides.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/SCHOOL/HOME/LESSON/REHEARSAL/WORK/PERFORMANCE/FAN_FACING/MIXED) | opportunity | behavior/inaction | speech/thought/caption/lyric/effect_layer | attribution_confidence | brief_Japanese_form with immediate English translation | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Missing opportunity is GAP. Private thought is not spoken register, and stage speech is not offstage register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. A later disclosure appends a knowledge event tagged REVEALED_NOT_NEW; it does not rewrite the earlier state. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school, home, lesson, work, performance and fan-facing contexts, interlocutor variety, source layers and contradictory cases.
