---
title: "Wait For Me Yesterday in Spring — claims and revisions"
series: wait-for-me-yesterday-in-spring
artifact_id: WFMY_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: WFMY-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/wait-for-me-yesterday-in-spring/WFMY_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Adaptation, translation or other-work claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | story_time_or_experiential_scope | evidence_label/confidence | source_layer | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | content_flag_refs_or_NONE | status | latest_revision`. Use WFMY-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, TIME, NARRATION, REGISTER, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A TIME claim states where events stand in discourse order, story chronology or a person's experiential order, or what a temporal rule is, at a stated horizon, citing chronology-ledger records. It distinguishes a rule the text establishes from one a character states or believes, and states the strongest alternative ordering. A NARRATION claim about reliability cites reliability acts and states the strongest reading that takes the narrator at their word. An ILLUSTRATION claim names the image occurrence and its placement and cannot stand without prose support. An ETHICS claim about material under the method's [age, consent and sensitive-content gate](WFMY_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) is stated only in neutral framing terms (what the text frames and how), cites the content and owner flags, and never describes, paraphrases or quotes the material.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from a summary, translation or adaptation is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. No prediction concerns material the gate restricts.

No literary rows exist.

## Safeguards

A narration, chronology or illustration inference names the witness and links the ledger records plus the full argument. A narrator's assertion is not direct state evidence for another person; keep alternatives. An event's position in the volume is not its position in story time. Outside knowledge, genre expectation, time-travel conventions and the title's wording cannot silently enter claims.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, temporal placements, narrational limits, age statuses and counterexamples. A changed central premise, including a revised account of how time runs in the text, triggers review of dependent arguments, while earlier freezes keep their historical scope.
