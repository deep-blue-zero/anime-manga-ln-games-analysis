---
title: "Ai toka Koi toka, Kudaranai — claims and revisions"
series: ai-toka-koi-toka-kudaranai
artifact_id: AKK_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: AKK-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, premise, placement, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/ai-toka-koi-toka-kudaranai/AKK_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Premise records | 0; every title cue OPEN |
| Placement records | 0; bonus and other-time placement NOT_ASSESSED |
| Admitted source horizon | NONE |
| Adaptation, translation, outside-synopsis or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | story_time | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use AKK-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, RELATIONSHIP, ROMANCE, STANCE, PREMISE, CHRONOLOGY, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on lexical, genre or bibliographic knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, RELATIONSHIP, ROMANCE, STANCE or ETHICS claim about the story. A STANCE claim names the stance's holder and keeps the stated stance apart from conduct; a claim about the text's own position on love rests on recurrence and checked counter-instances, never on the title alone. A ROMANCE claim names its direction and uses identity labels only in the source's own wording. An ETHICS claim, or any claim touching sensitive framing, stays at framing level as the method's age, consent and sensitive-framing gate requires, records ages only as the text states them or as UNVERIFIED, links its sensitive-framing record and owner flag, and states its strongest alternative.

Disclosure: `disclosure_id | unit/horizon | fact_feeling_or_plan_disclosed | disclosing_channel (narration/participant_statement/confession/message_or_document/overheard/rumour/recollection/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_record_IDs | locators`. A disclosure about the past, including an earlier feeling, a hidden motive or a shared history, appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Premise: `premise_id | cue (LOVE_TERMS_愛_恋 / KUDARANAI_STANCE_AND_HOLDER / GENRE_EXPECTATION / VOLUME_OR_CHAPTER_TITLE / OTHER) | expectation as frozen before the unit | unit/horizon | evidence (linked title-and-motif, stance and claim IDs) | CONFIRMED/REVISED/RETIRED/OPEN | strongest_alternative | prior_record`. Each volume's exit appends a record for every open cue. A cue becomes evidence only from the locator that settles it; a RETIRED cue keeps its earlier records.

Placement: `placement_id | date | scope (BONUS_PIECE / OTHER_TIME_SECTION) | evidence (text, apparatus, headings) | proposed_relation (BEFORE_MAIN/INTERSTITIAL/AFTER_MAIN/PARALLEL/ALTERNATIVE/RETROSPECTIVE/UNRESOLVED) | people_identity_links | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, bonus and other-time material does not join main-sequence states.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An unexplained change of stance, an apparent inconsistency in a person's account or an unexplained act opens a question rather than an analyst's repair.

Prediction: `prediction_id | frozen_horizon | forecast (including a decision, a relationship's direction, a stance's fate or a disclosure) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from an outside source is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. A forecast that merely restates the romance-genre arc is recorded as such and earns no prospective credit for its genre component.

No literary rows exist.

## Safeguards

A narration, stance, gloss or illustration inference names the witness and links the form records plus the full argument. A focalized detail is its focalizer's perception, a narrator's reading of another person's feelings is the narrator's, a stated stance is its holder's, and heightened rendering is not direct state evidence; keep alternatives. Outside synopses, translation terms and genre expectations cannot silently enter claims, and a moral verdict is never a claim's warrant. No claim quotes or elaborates material under the age, consent and sensitive-framing gate.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, address terms and self-reference, ages as stated, knowledge, stances, story times, directionality, disclosure horizons, premise records, owner flags and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
