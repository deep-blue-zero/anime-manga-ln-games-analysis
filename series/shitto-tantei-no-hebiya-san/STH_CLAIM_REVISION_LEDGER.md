---
title: "Shitto Tantei no Hebiya-san — claims and revisions"
series: shitto-tantei-no-hebiya-san
artifact_id: STH_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: STH-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel volumes 01-03 import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/shitto-tantei-no-hebiya-san/STH_CLAIM_REVISION_LEDGER.md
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

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | source_layer | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use STH-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, APPRAISAL, INVESTIGATION, NARRATION, REGISTER, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

An APPRAISAL claim states who attributes jealousy, envy or a related feeling to whom, over what and at what horizon, cites the appraisal records, and says whether the subject's own account or conduct supports the attribution. An INVESTIGATION claim names the case, clue and inference records, states whether each clue it relies on was available to the reader before the solution, and distinguishes an investigator's conclusion from what the text confirms. A NARRATION claim about reliability cites reliability acts and states the strongest reading that takes the narrator at their word. An ILLUSTRATION claim names the image occurrence and its placement and cannot stand without prose support. An ETHICS claim touching material under the method's sensitive-content and age gate cites the content flag and uses its neutral category only.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An open case in the story is recorded as a question with its competing answers as the text allows them.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Solution forecasts are frozen at the last clue before disclosure. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from a summary, translation or adaptation is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, investigation or illustration inference names the witness and links the ledger records plus the full argument. A narrator's or investigator's assertion is not direct state evidence for another person; keep alternatives. Outside knowledge, genre expectation and the title's wording cannot silently enter claims, and no claim sets or relies on a person's age beyond the age status the identity record holds.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, age status, knowledge, directionality, appraisals, case outcomes, narrational limits and counterexamples. A changed central premise, an overturned solution or a changed age status triggers review of dependent arguments, while earlier freezes keep their historical scope.
