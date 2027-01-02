---
title: "JK Haru Is a Sex Worker in Another World — claims and revisions"
series: jk-haru-is-a-sex-worker-in-another-world
artifact_id: JKH_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: JKH-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, placement, edition, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese complete-edition novel volumes (unmarked, summer, autumn) metadata verified; no narrative admission or inspection"
canonical_home: series/jk-haru-is-a-sex-worker-in-another-world/JKH_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Placement records | 0; origin-world placement NOT_ASSESSED; summer and autumn strand placement NOT_ASSESSED |
| Edition records | 0; complete-edition status known from the label only |
| Admitted source horizon | NONE (MAIN), NONE (SUM), NONE (AUT) |
| Adaptation, other-edition, translation or synopsis claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | strand | story_time | witness | unit/section/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | content_flag_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use JKH-C0001 onward; domains CHARACTER, KNOWLEDGE, ORIGIN_WORLD, DISCLOSURE, RELATIONSHIP, BOUNDARY_POWER, AGE_FRAMING, WORK_ECONOMY, INSTITUTION, WORLD, HARM, NORM, CHRONOLOGY, PLACEMENT, EDITION, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

Every claim obeys the method's [content gate](JKH_ANALYTICAL_METHOD.md#content-gate). An AGE_FRAMING claim states how the text frames age, school status, consent and adult-minor power asymmetry at a named locator range, with its content-flag IDs; it never reproduces or elaborates gated material, and it never resolves an age concern. A BOUNDARY_POWER or ETHICS claim codes variables at the time of action, gives the minimum non-explicit description that supports it (framing level only where an age-concern subject is involved) and states its strongest alternative. A WORK_ECONOMY or INSTITUTION claim states whether its rule is text-established, an institutional claim, a character's account or rumour, and describes terms and consequences, never sexual conduct. A NORM claim distinguishes story-world norm, character judgment, narrative framing and analyst evaluation. An ORIGIN_WORLD claim treats the recollection as the rememberer's account unless the text corroborates it. A CONTEXT claim that rests on historical, legal, genre or bibliographic knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, WORLD, INSTITUTION, WORK_ECONOMY, NORM or ETHICS claim about the story.

Disclosure: `disclosure_id | strand | unit/horizon | fact_plan_or_memory_disclosed (at a permitted level) | disclosing_channel (narration/participant_statement/origin_world_recollection/document/confession/rumour/public_act/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_record_IDs | locators`. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Placement: `placement_id | date | scope (ORIGIN_WORLD / SEASON_STRAND_SUM / SEASON_STRAND_AUT) | evidence (text, apparatus, headings) | component_classification (for a season volume: SINGLE_NARRATIVE/SHORT_PIECE_COLLECTION/MIXED/UNRESOLVED, with each piece listed) | proposed_relation (ORIGIN_WORLD_MEMORY/BEFORE_MAIN/AFTER_MAIN/PARALLEL/OTHER_PRINCIPALS_SAME_WORLD/UNRELATED_SETTING/MIXED/UNRESOLVED) | people_identity_links | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, origin-world material does not join present-time states, and season-strand claims keep their strand value and are never cited as support for main-strand claims, nor main-strand claims for them.

Edition: `edition_id | date | witness | apparatus_locator | what the supplied apparatus states about the complete edition (revision, addition, restoration, other) | quote status | limits (no other edition inspected) | affected claims | status`. No EDITION claim asserts another edition's wording or content.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | strand | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An unexplained rule, an unstated age, an unclear relation between strands or an apparent inconsistency opens a question rather than an analyst's repair; an age question is answered only by text the owner accepts.

Prediction: `prediction_id | strand | frozen_horizon | forecast (a decision, a work or institutional outcome, a relationship's direction, a disclosure) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. No forecast concerns sexual or romantic conduct involving an age-concern subject. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from another edition, an adaptation, a synopsis or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, gloss or illustration inference names the witness and links the form records plus the full argument. A focalized detail, a narrator's tone, an institution's rule statement or a character's account of work terms is its source's account; an origin-world recollection is the rememberer's account; keep alternatives. Other editions, adaptations, synopses, translation terms and genre expectations cannot silently enter claims, the title establishes no plot, age or verdict, and a moral verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, address terms, age fields and their sources, knowledge, origin-world accounts, work and institution states, rule statuses, story times, directionality, disclosure horizons, strands, content flags and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
