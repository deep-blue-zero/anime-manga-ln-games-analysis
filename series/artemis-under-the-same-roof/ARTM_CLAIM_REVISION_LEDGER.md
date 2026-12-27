---
title: "Artemis Under the Same Roof — claims and revisions"
series: artemis-under-the-same-roof
artifact_id: ARTM_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: ARTM-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese main-series volume 01 import-audit and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/artemis-under-the-same-roof/ARTM_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Title-cue expectations confirmed / revised | 0 / 0 |
| Adaptation, translation or synopsis claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/form_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use ARTM-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, REGISTER, FORM, SPACE, ALLUSION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A SPACE claim states what the pages establish about a shared living arrangement or space, with each contributing locator. An ALLUSION claim names the located invocation records it rests on and its strongest non-allusive alternative; no ALLUSION claim rests on the title alone.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. The title's two cues may open questions at the first reading; they enter as questions, never as claims.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast reaching past volume 1 stays NO_DIAGNOSTIC_OPPORTUNITY until a later witness is separately acquired and admitted. A forecast made by an analyst who already knows the outcome from any outside source is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A form, space or allusion inference names the witness and links the ledger records plus the full argument. Comic or symbolic rendering is not direct state evidence; keep alternatives. Genre convention, mythology, previews and outside synopses cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, horizon limits and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
