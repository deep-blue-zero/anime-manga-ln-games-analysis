---
title: "Dear Brother — claims and revisions"
series: dear-brother
artifact_id: DRBR_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: DRBR-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/dear-brother/DRBR_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Admitted source horizon | NONE |
| Anime, audio, translation or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/form_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use DRBR-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, RELATIONSHIP, ADDRESS, REGISTER, FORM, LETTER, INSTITUTION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on period, genre or bibliographic knowledge outside the supplied pages names that external basis and cannot by itself support a CHARACTER, RELATIONSHIP, INSTITUTION or ETHICS claim about the story.

Disclosure: `disclosure_id | unit/horizon | fact_disclosed | disclosing_channel (shown/told/letter/rumour/inferred) | discloser | who_learns_on_page | refers_to_past_or_present | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | locators`. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the anime or from general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A form, letter or monologue inference names the witness and links the form records plus the full argument. Decorative rendering is not direct state evidence; a letter is its writer's account; keep alternatives. Anime observations and genre expectations cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, address terms, knowledge, directionality, disclosure horizons and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
