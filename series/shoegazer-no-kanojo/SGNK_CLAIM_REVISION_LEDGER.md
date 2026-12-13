---
title: "Shoegazer no Kanojo — claims and revisions"
series: shoegazer-no-kanojo
artifact_id: SGNK_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: SGNK-G1
version: "1.0"
status: canonical
authority_scope: "Claim, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/shoegazer-no-kanojo/SGNK_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Layout (page or scroll) | NOT_ASSESSED |
| Real-recording, adaptation or summary claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use SGNK-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, REGISTER, FORM, PERFORMANCE, MUSIC_REFERENCE, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A RELATIONSHIP claim about a frame, romantic or otherwise, states its direction, whether the frame is named, shown or inferred, and by whom. A PERFORMANCE claim cites its form and music records and keeps what the page shows apart from what a participant asserts; it never states how the music sounded. A MUSIC_REFERENCE claim states what the page names and what the reference does in the scene. A CONTEXT claim with an external basis (real recordings, music history, genre convention) names that basis and may frame a question only; it never establishes a sound, a meaning or an event of the work.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_details_with_freeze_refs | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. If the title's suggestions hold, questions about who the title names, how the central relationship is framed by each side, and what music means to its participants are expected to recur; that expectation creates no question until the pages open one. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from outside descriptions is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success; a forecast resting only on genre convention is labeled as such.

No literary rows exist.

## Safeguards

A form, performance or reference inference names the witness and links the form and music records plus the full argument. Rendered presentation is not direct state or sound evidence; keep alternatives. Real recordings, other works in this corpus, genre expectation and outside summaries cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, relationship frames, question dispositions and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
