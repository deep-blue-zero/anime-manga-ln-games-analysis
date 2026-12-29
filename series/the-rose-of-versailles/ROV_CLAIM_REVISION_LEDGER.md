---
title: "The Rose of Versailles — claims and revisions"
series: the-rose-of-versailles
artifact_id: ROV_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: ROV-G1
version: "1.1"
status: canonical
authority_scope: "Claim, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/the-rose-of-versailles/ROV_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Referent of ばら | OPEN_QUESTION; to be opened as the first question record at the first authorized reading |
| Historical accuracy claims | OUT_OF_SCOPE |
| Anime, film, stage, reception, side-story-collection or summary claims | OUT_OF_SCOPE |
| Claims from `series/dear-brother/` | NOT_ADMISSIBLE; related project only |

## Schemas

**Record IDs:** claims `ROV-Cnnnn`; revisions `ROV-RV-nnnn`; questions `ROV-Q-nnnn`; predictions `ROV-FC-nnnn`. IDs are never reused.

Claim: `claim_id | proposition | domain | witness/packaging_group | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use ROV-C0001 onward; domains CHARACTER, KNOWLEDGE, POSITION, VITAL_STATUS, PRESENTATION, RELATIONSHIP, ADDRESS, REGISTER, FORM, CHRONOLOGY, HISTORICAL_NARRATION, ACCOUNT, DEPICTED_HISTORY, ACTION, FRAMING, DISCLOSURE, INSTITUTION, CONTEXT, ETHICS, EDITION. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A DEPICTED_HISTORY or HISTORICAL_NARRATION claim states what the work depicts or how its narration presents history, and through which channel; it never states or implies historical accuracy or inaccuracy. An ACCOUNT claim names its source and keeps the account apart from what the page shows. A PRESENTATION claim describes dress, role, address and self-report in the pages' terms and assigns no modern identity category. A FRAMING claim names whose view it concerns (a character, the narration or a candidate work-level pattern), gives the strongest rival reading, and for a work-level stance cites a pattern across channels with counterexamples. An ETHICS claim describes depicted moral reasoning and its framing; any analyst EVALUATION is labelled and kept out of the proposition. A CONTEXT claim with an external basis (general history, popular anecdote, the title's outside associations, an adaptation, reception or critical readings) names that basis and may frame a question only; it never establishes an event, motive, outcome, context, correction or the work's stance. An EDITION claim concerns the supplied witnesses, such as a discontinuity between packaging groups, and is not a narrative claim.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | outside_context_notes_used | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. A question about what ばら names can be expected; none is opened before the first authorized reading. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon, or that an analyst knew from an adaptation, a side story or general history, is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled from outside sources.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure (adaptations, side stories, general history, outside descriptions) | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from an adaptation, outside descriptions or the historical fate of a real person is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. A forecast grounded in the work's own historical narration is credited to that narration's horizon, not to the analyst.

No literary rows exist.

## Safeguards

A depicted-history, narration, account, action, framing, presentation, disclosure or form inference names the witness and links the relevant ledger records plus the full argument. Decorative rendering, rose imagery and detailed costume drawing are not direct state, symbol, accuracy or stance evidence; keep alternatives. Adaptations, general history, reception, outside summaries and the related project cannot silently enter claims, and no claim judges historical accuracy.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, titles, positions, knowledge, whereabouts and vital status, presentation records, chronology and ages, accounts and their conflicts, directionality, framing attributions, question dispositions and counterexamples. A changed central premise, such as the setting or an edition discontinuity between packaging groups, triggers review of dependent arguments, while earlier freezes keep their historical scope.
