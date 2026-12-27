---
title: "Kamikakushi no Eden — claims and revisions"
series: kamikakushi-no-eden
artifact_id: KKSE_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: KKSE-G1
version: "1.0"
status: canonical
authority_scope: "Claim, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese volumes 01-10 (volume 02 a digital-bonus edition) metadata verified; no narrative admission or inspection"
canonical_home: series/kamikakushi-no-eden/KKSE_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Volume 2 bonus material in scope | NOT_ASSESSED |
| Folklore, adaptation or summary claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness/edition | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use KKSE-C0001 onward; domains CHARACTER, KNOWLEDGE, WHEREABOUTS, RELATIONSHIP, REGISTER, FORM, WORLD_RULE, DISCLOSURE, INSTITUTION, CONTEXT, ETHICS, EDITION. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A WORLD_RULE claim cites its setting-rule records and states whether it rests on a character's claim, a demonstration or the analyst's inference. For an EDITION claim based on volume 2's bonus, cite the material verified in the supplied edition and mark other editions NOT_COMPARED. Do not infer exclusivity or absence elsewhere from the bonus label. A CONTEXT claim with an external basis (folklore, religion, genre history) names that basis and may frame a question only; it never establishes a rule or an event of the work.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. If the title's disappearance premise holds, open questions are expected to be central. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from outside descriptions is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A rule, disclosure or form inference names the witness and links the setting-rule, disclosure or form records plus the full argument. Heightened rendering is not direct state or rule evidence; keep alternatives. Folklore, genre expectation and outside summaries cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, whereabouts, directionality, setting-rule layers, question dispositions and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
