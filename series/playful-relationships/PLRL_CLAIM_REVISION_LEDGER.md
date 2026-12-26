---
title: "Playful Relationships — claims and revisions"
series: playful-relationships
artifact_id: PLRL_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: PLRL-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/playful-relationships/PLRL_CLAIM_REVISION_LEDGER.md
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

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | source_layer | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use PLRL-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, FRAME, NARRATION, REGISTER, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A FRAME claim states how a declared frame (play, game, joke, pretence, arrangement or other) relates to conduct and to each party's understanding at a stated horizon, citing the frame records. A NARRATION claim about reliability cites reliability acts and states the strongest reading that takes the narrator at their word. An ILLUSTRATION claim names the image occurrence and its placement and cannot stand without prose support.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from a summary, translation or adaptation is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration or illustration inference names the witness and links the ledger records plus the full argument. A narrator's assertion is not direct state evidence for another person; keep alternatives. Outside knowledge, genre expectation and the title's wording cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, frames, narrational limits and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
