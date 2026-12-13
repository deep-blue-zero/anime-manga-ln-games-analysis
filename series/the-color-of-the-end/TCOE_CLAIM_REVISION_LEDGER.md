---
title: "The Color of the End — claims and revisions"
series: the-color-of-the-end
artifact_id: TCOE_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: TCOE-G1
version: "1.0"
status: canonical
authority_scope: "Claim, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese volumes 01-05 metadata verified; no narrative admission or inspection"
canonical_home: series/the-color-of-the-end/TCOE_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Referent of ウスズミ | OPEN_QUESTION; to be opened as the first question record at the first authorized reading |
| Genre, English-edition, adaptation or summary claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness/edition | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use TCOE-C0001 onward; domains CHARACTER, KNOWLEDGE, WHEREABOUTS, RELATIONSHIP, REGISTER, FORM, TONE, WORLD_STATE, UNDERTAKING, PLACE, DISCLOSURE, INSTITUTION, CONTEXT, ETHICS, EDITION. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A WORLD_STATE claim cites its world-state records, states whether it rests on a character's or document's claim, a demonstration or the analyst's inference, and states its scope (a place, a region or the world) as supported. An UNDERTAKING claim cites its undertaking records and keeps the stated purpose apart from what the pages show the undertaking doing. A TONE claim states the render verification of the images it rests on. A CONTEXT claim with an external basis (genre history, the ordinary sense of 薄墨, the English label) names that basis and may frame a question only; it never establishes the world's history, a rule, an undertaking or an event of the work.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. If the titles' premise holds, questions about how the world came to its state, what ウスズミ is and what any undertaking is for are expected to be central. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from outside descriptions is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A world-state, undertaking, disclosure, form or tone inference names the witness and links the relevant ledger records plus the full argument. Heightened rendering and tone are not direct state or world evidence; keep alternatives. Genre convention, the titles' connotations and outside summaries cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, kinds, knowledge, whereabouts and vital status, directionality, world-state layers and scopes, undertaking purposes, question dispositions and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
