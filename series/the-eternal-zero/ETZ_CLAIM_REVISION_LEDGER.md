---
title: "The Eternal Zero — claims and revisions"
series: the-eternal-zero
artifact_id: ETZ_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: ETZ-G1
version: "1.2"
status: canonical
authority_scope: "Claim, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese manga volumes 01-05 metadata verified; no narrative admission or inspection"
canonical_home: series/the-eternal-zero/ETZ_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 1 / 3 |
| Admitted source horizon | NONE |
| Referent of 0 | OPEN_QUESTION; opened as ETZ-Q0001 before the first page |
| Historical accuracy claims | OUT_OF_SCOPE |
| Novel, film, reception, adaptation or summary claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness/edition | unit/chapter/horizon | time_layer | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use ETZ-C0001 onward; domains CHARACTER, KNOWLEDGE, AFFILIATION, VITAL_STATUS, RELATIONSHIP, REGISTER, FORM, TIME_LAYER, ACCOUNT, DEPICTED_HISTORY, ACTION, FRAMING, DISCLOSURE, INSTITUTION, CONTEXT, ETHICS, EDITION. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A DEPICTED_HISTORY claim states what the work depicts and through which channel; it never states or implies historical accuracy or inaccuracy. An ACCOUNT claim names the teller and keeps the account apart from what the page shows. An ACTION claim keeps what is shown apart from what is reported, and treats technical or tactical detail as depiction. A FRAMING claim names whose view it concerns (a character, the narration or a candidate work-level pattern), gives the strongest rival reading, and for a work-level stance cites a pattern across channels with counterexamples. An ETHICS claim describes depicted moral reasoning and its framing; any analyst EVALUATION is labelled and kept out of the proposition. A CONTEXT claim with an external basis (general history, the title's outside association, reception, the author's public positions) names that basis and may frame a question only; it never establishes an event, motive, outcome, context, correction or the work's stance.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | outside_context_notes_used | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. The referent of 0 is the first question; every other question is opened from an inspected page. None is opened before the first authorized reading. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon, or that an analyst knew from the novel or the film, is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled from the novel or from history.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure (novel, film, outside descriptions) | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from the novel, the film or outside descriptions is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

Record IDs run `ETZ-C0001` for claims, `ETZ-CR0001` for revisions, `ETZ-Q0001` for questions and `ETZ-PR0001` for predictions.

## Questions

| question_id | opened_horizon | issue | competing answers at opening | diagnostic requirement | affected claims | disposition | closing horizon |
|---|---|---|---|---|---|---|---|
| ETZ-Q0001 | Before V01 i0001 | What 0 names in the work, and what is called eternal (永遠) | An aircraft; a person or nickname; a number, rank, count or date; a state; several of these; nothing the pages explain | Wording or a clear image-and-text link on an inspected page | none | none | OPEN |

## Predictions

The full wording, confidence, falsifier and exposure limits are in the [volume 01 entering freeze](checkpoints/ETZ_V01_ENTERING_FREEZE.md#forecasts).

| prediction_id | frozen_horizon | forecast | prospective credit available | adjudication |
|---|---|---|---|---|
| ETZ-PR0001 | Before V01 i0001 | An account of the past is told to a named listener, and the return from it is marked by a visible device | Device only | pending |
| ETZ-PR0002 | Before V01 i0001 | Volume 01 holds both undrawn and drawn accounts of the past | Limited | pending |
| ETZ-PR0003 | Before V01 i0001 | The referent of 0 is not stated in the first chapter | None | pending |

No claim or revision rows exist.

## Safeguards

A depicted-history, account, action, framing, disclosure or form inference names the witness and links the relevant ledger records plus the full argument. Heightened rendering and detailed mechanical drawing are not direct state, accuracy or stance evidence; keep alternatives. The novel, the film, general history, reception and outside summaries cannot silently enter claims, and no claim judges historical accuracy.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, affiliations, knowledge, whereabouts and vital status, time layers, accounts and their conflicts, directionality, framing attributions, question dispositions and counterexamples. A changed central premise, such as the setting or the time-layer structure, triggers review of dependent arguments, while earlier freezes keep their historical scope.
