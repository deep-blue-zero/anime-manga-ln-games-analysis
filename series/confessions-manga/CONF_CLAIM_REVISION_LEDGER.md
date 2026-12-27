---
title: "Confessions (manga) — claims and revisions"
series: confessions-manga
artifact_id: CONF_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: CONF-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese standalone manga adaptation 告白, one EPUB, metadata verified; no narrative admission or inspection"
canonical_home: series/confessions-manga/CONF_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Contested-event claims open | 0 |
| Novel, film, translation or adaptation claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | chapter/horizon | account_basis/frame | evidence_label/confidence | warrant_summary | supporting_locators/ledger_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use CONF-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, REGISTER, NARRATION, EVENT, RESPONSIBILITY, FORM, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

An EVENT claim states what the admitted pages establish about a story-time event and on whose account, linking the narration ledger's event record. A NARRATION claim concerns an account itself: its teller, audience, purpose, access, omissions or reliability. A RESPONSIBILITY claim separates causal contribution, intention, knowledge and the blame a teller assigns from the analyst's EVALUATION. A claim that rests only on one account says so in its account basis.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective chapter freezes remain intact; a later account that recasts an earlier one produces a revision, not an edit of the earlier claim.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from the novel or the film is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

An event, narration or form inference names the witness, the account and the frame, and links the narration ledger records plus the full argument. A teller's claim is not promoted to fact by repetition, confidence or dramatic placement; keep alternatives. Novel or film knowledge cannot silently enter claims.

Append material changes with the accepted chapter, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, concealment, directionality, account bases and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
