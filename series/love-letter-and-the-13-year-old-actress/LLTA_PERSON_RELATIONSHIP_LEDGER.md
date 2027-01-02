---
title: "Love Letter and the 13-Year-Old Actress — people, relationships and expression"
series: love-letter-and-the-13-year-old-actress
artifact_id: LLTA_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: LLTA-G1
version: "1.0"
status: canonical
authority_scope: "Typed person, age-status, knowledge, directed-edge, expression, framing-flag and qualification schemas; zero findings"
source_boundary: "Japanese main-series volumes 01-09 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/love-letter-and-the-13-year-old-actress/LLTA_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 0 / 0 |
| Established people / state / knowledge events | 0 / 0 / 0 |
| Directed edges / Japanese or ordinary samples | 0 / 0 |
| Character ages | All UNVERIFIED; the title's age is a title cue only |
| Owner-flagged framing records | 0 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. A title cue, genre convention or outside synopsis cannot substitute for person-level evidence.

## Typed schemas

**Identity:** `subject_key | source_name | preferred_name | nicknames/stage_names/aliases/disclosure_points | first_locator | confidence`. Immutable LLTA-P0001-style project keys are assigned only after inspection; they are not global discovery IDs. Whether the title's "actress" is a person in the story, and who, is recorded here with its first locator, never assumed in advance.

**Age status:** `age_event_id | subject | stated_or_shown_age | age_status(UNVERIFIED/STATED_IN_TEXT/SHOWN_BY_CONTEXT/UNRESOLVED) | source_layer | valid_at(unit/chapter/horizon) | locator | prior_age_event | confidence`. Every subject starts UNVERIFIED. The title never sets an age status. An age stated at one point in the story is bound to that point; a time skip or flashback needs its own event. A subject whose age is not STATED_IN_TEXT or SHOWN_BY_CONTEXT is handled under the [age-sensitive material gate](LLTA_ANALYTICAL_METHOD.md#age-sensitive-material-gate) as a minor.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | disposition/development/temporary_condition | trigger/stakes/constraints | evidence_layer/confidence | comic_presentation_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, CAREER, REVEALED_NOT_NEW, UNRESOLVED. The comic-presentation flag marks states shown only through exaggerated or symbolic rendering. CAREER is available only once the pages establish a profession or work setting.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired(SEEN/TOLD/READ_IN_DOCUMENT/INFERRED/OTHER) | document_record | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. Knowledge acquired from a letter or other document links its record in the [form, letter and performance ledger](LLTA_PAGE_FORM_LETTER_AND_PERFORMANCE_LEDGER.md) and is recorded per reader.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/age/professional/guardianship_asymmetry | prior_edge | framing_flag_ref | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. Working together, writing to someone or appearing in the same production is context for an edge, not an edge. Where either party is a minor or of unestablished age, the edge records no romantic, intimate or sexual content; any such material is entered only as a framing-flag record and referenced by key.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation(ORDINARY/SCHOOL/WORK_OR_PERFORMANCE/PUBLIC/WRITTEN/MIXED) | opportunity | behavior/inaction | speech/thought/caption/writing/effect_layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. SCHOOL and WORK_OR_PERFORMANCE are provisional and are replaced by the settings the pages actually show. WRITTEN marks expression in a letter or other document. Missing opportunity is GAP. Private thought is not spoken register, and a line spoken in a role is not the performer's own register.

**Framing flag:** `flag_id | category(AGE_AND_CONSENT_FRAMING/ADULT_MINOR_POWER_ASYMMETRY/SEXUAL_CONTENT_HANDLING_AND_FRAMING/OTHER_NEUTRAL) | participants(subject_keys) | age_status_refs | locator | presentation_channel | framing_the_pages_apply | owner_flag(PENDING_OWNER_REVIEW/OWNER_REVIEWED) | owner_review_ref | reading_anchor`. The record holds a neutral category, keys, a locator and the framing only; it never holds a description, quotation, paraphrase or elaboration of the material. It is created under the age-sensitive material gate and blocks use in any study, monograph, model, synthesis or publication until OWNER_REVIEWED. Owner review changes its permitted use, never its content limit.

**Qualification:** `subject_key | age_status_ref | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists.

All analytical tables contain zero rows.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the reading manifest unless the absence itself matters. At checkpoints, check ordinary, school, work and written contexts, interlocutor variety, source layers and contradictory cases; test whether a genre convention or title cue has filled a gap the pages left open; and confirm that every age status is located or UNVERIFIED and every qualifying record carries its framing flag.
