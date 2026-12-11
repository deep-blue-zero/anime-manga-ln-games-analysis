---
title: "Misumisou — claims and revisions"
series: misumisou
artifact_id: MSMS_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: MSMS-G1
version: "1.0"
status: canonical
authority_scope: "Claim, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese complete-edition (完全版) volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/misumisou/MSMS_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Complete-edition additions in scope | NOT_ASSESSED |
| Earlier edition, adaptation, summary or real-case claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness/edition | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use MSMS-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, GROUP, HARM, RESPONSIBILITY, INSTITUTION, REGISTER, FORM, DISCLOSURE, CONTEXT, ETHICS, EDITION. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A HARM claim cites its harm records and is phrased under the method's [content-handling rules](MSMS_ANALYTICAL_METHOD.md#content-handling-harm-involving-minors). A RESPONSIBILITY claim states whose judgment it reports (a named character, the narrative framing or the analyst) and cites the attribution records; the analyst's own moral judgment is labeled EVALUATION and is never the warrant for another claim. A GROUP claim names the participants it rests on or states why they cannot yet be named. An EDITION claim rests on material the complete edition labels as added or revised and states that limit. A CONTEXT claim with an external basis (social history, real cases, genre history) names that basis and may frame a question only; it never establishes an event, a motive or a judgment in the work.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from outside descriptions or an adaptation is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. Forecasts are framed at the level of decisions, relationships and disclosures, never as descriptions of harm.

No literary rows exist.

## Safeguards

A harm, responsibility or form inference names the witness and links the harm, response, causal-link, attribution or form records plus the full argument. Heightened rendering is not direct state evidence; keep alternatives. A character's justification or accusation does not become a supported claim by repetition. Outside summaries, adaptations, genre expectation and real cases cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, group handles, directionality, causal-link bases, attributions, question dispositions and counterexamples, and audit every claim against the content-handling rules. A changed central reading triggers review of dependent arguments, while earlier freezes keep their historical scope.
