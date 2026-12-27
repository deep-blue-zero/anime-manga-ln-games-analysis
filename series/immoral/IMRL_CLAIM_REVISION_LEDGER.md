---
title: "Immoral — claims and revisions"
series: immoral
artifact_id: IMRL_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: IMRL-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, norm, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese volumes 01-28 metadata verified; no narrative admission or inspection"
canonical_home: series/immoral/IMRL_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records / norm records | 0 / 0 |
| Admitted source horizon | NONE |
| Adaptation, translation, catalog or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/form_ids/content_flag_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use IMRL-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, RELATIONSHIP, CONSENT, POWER, NORM, ADDRESS, REGISTER, FORM, INSTITUTION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED. Propositions and warrants are written to the method's [content-handling rules](IMRL_ANALYTICAL_METHOD.md#content-handling).

A CONTEXT claim that rests on genre, publishing-category or bibliographic knowledge outside the supplied pages names that external basis and cannot by itself support a CHARACTER, RELATIONSHIP, CONSENT, NORM or ETHICS claim about the story. The title is not a basis for any of them.

Disclosure: `disclosure_id | unit/horizon | fact_disclosed | disclosing_channel (shown/told/discovered/rumour/inferred) | discloser | who_learns_on_page | refers_to_past_or_present | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | locators`. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Norm: `norm_id | unit/horizon | norm_as_presented | source (law/workplace/family/community/relationship_terms/other) | who_states_or_enforces_it | layer (STORY_WORLD/CHARACTER_JUDGMENT/NARRATIVE_FRAMING) | breach_shown_or_alleged | response_or_sanction | locators | related_claims`. The analyst's own evaluation is never a norm record; it is an ETHICS claim labeled EVALUATION with its reasons.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from an outside synopsis or from general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. A forecast drawn from genre convention rather than page evidence says so.

No literary rows exist.

## Safeguards

A form or content inference names the witness and links the form or content-flag records plus the full argument. Heightened rendering is not direct state or consent evidence; keep alternatives. A CONSENT claim rests on the person ledger's at-the-time coding; a later reaction or narrative framing enters as a revision at its own horizon, never as a silent replacement. Outside synopses, catalog descriptions and genre expectations cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, address terms, knowledge, directionality, disclosure horizons, consent coding, norm layers and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
