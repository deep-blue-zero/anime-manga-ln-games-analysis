---
title: "Daijoubu no Uta — claims and revisions"
series: daijoubu-no-uta
artifact_id: DJU_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: DJU-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese main-series volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/daijoubu-no-uta/DJU_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Title reading and sense | Source-inventory control DJU-SRC-05; not yet a claim |
| Outside descriptions, translations or adaptation claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/form_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use DJU-C0001 onward; domains CHARACTER, KNOWLEDGE, CHRONOLOGY, RELATIONSHIP, REGISTER, FORM, CONTEXT, ETHICS, THEME. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED. The first-volume review may add domains the work's genre requires, recording the reason.

A THEME claim about the title's meaning in the work needs page evidence for the reading and for the use; the title alone supports no thematic claim.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from an outside description is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A form, colour or lettering inference names the witness and its verified format and links the page-form records plus the full argument. Rendering is not direct state evidence; keep alternatives. Outside descriptions cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, story time and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
