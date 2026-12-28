---
title: "Style of Hiroshi Nohara's Lunch — claims and revisions"
series: hiroshi-noharas-lunch
artifact_id: HNL_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Intertext claims accepted | 0 |
| Parent-work, adaptation or outside restaurant claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/ledger_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use HNL-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, REGISTER, FORM, FOOD, VENUE, PRINCIPLE, CONTEXT, ETHICS, INTERTEXT. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

An INTERTEXT claim states what a supplied page shows of a person, place, object or event associated with クレヨンしんちゃん (a named appearance, a reference, a visual quotation) and what it does within this work, with its locator. The parent work itself is not evidence: no INTERTEXT claim asserts consistency or divergence with the parent work, and no parent-work fact enters any other claim, unless a parent-work witness lane is admitted under an owner-defined comparison scope.

A FOOD or VENUE claim rests on page evidence alone. It cannot assert how a real dish tastes, whether a real establishment exists or matches the page, or what anything costs outside the depicted situation.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from the parent work, an adaptation or an outside summary is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A form, food or principle inference names the witness and links the ledger records plus the full argument. Comic exaggeration is not direct state or quality evidence, and monologue is self-presentation; keep alternatives. Parent-work, adaptation or outside restaurant knowledge cannot silently enter any claim.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, stated principles against conduct, and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
