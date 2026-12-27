---
title: "Bocchi the Rock! — claims and revisions"
series: bocchi-the-rock
artifact_id: BTR_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: BTR-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese main-series volumes 01-08 and spin-off Kikuri Hiroi diary volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/bocchi-the-rock/BTR_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon (main / spin-off) | NONE / NONE |
| Cross-lane continuity claims accepted | 0 |
| Anime, audio or translation claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane/witness | unit/strip/horizon | evidence_label/confidence | warrant_summary | supporting_locators/form_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use BTR-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, REGISTER, FORM, PERFORMANCE, CONTEXT, ETHICS, CONTINUITY. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTINUITY claim states how a specific spin-off element relates to the main series (consistent, divergent, unplaced or unresolved) with evidence from both lanes. Only an accepted CONTINUITY claim lets spin-off evidence enter main-series synthesis.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | lane | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from the anime is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A form or performance inference names the witness and links the form records plus the full argument. Comic exaggeration is not direct state evidence; keep alternatives. Anime or spin-off observations cannot silently enter main-series claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, lane limits and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
