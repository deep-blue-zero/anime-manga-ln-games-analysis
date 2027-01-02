---
title: "The Dangers in My Heart — claims and revisions"
series: the-dangers-in-my-heart
artifact_id: DMH_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: DMH-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese main-series volumes 01-14 Calibre import and Drive propagation metadata verified (V01 and V12 whole EPUBs; twelve volumes as two-part CBZ page-image derivatives); no narrative admission or inspection"
canonical_home: series/the-dangers-in-my-heart/DMH_CLAIM_REVISION_LEDGER.md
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
| Title-cue and routing-instruction expectations confirmed / revised | 0 / 0 |
| Adaptation, translation, catalog or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/form_ids/content_gate_flag_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use DMH-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, VIEWPOINT, RELATIONSHIP, FRAMING, INSTITUTION, ADDRESS, REGISTER, FORM, TITLE, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED. Propositions and warrants are written to the method's [minor-protection content gate](DMH_ANALYTICAL_METHOD.md#content-gate).

A FRAMING claim states only how the text frames covered material (its neutral category, who frames it, and the summary-level consequence) and rests on content-gate flag IDs; it never describes, reproduces or elaborates the material. A VIEWPOINT claim names the viewpoint records it rests on and keeps what an interior channel asserts apart from what the page shows. A TITLE claim names the located invocation records it rests on and its strongest alternative; no TITLE claim rests on the title alone.

A CONTEXT claim that rests on genre, publishing-category, adaptation or bibliographic knowledge outside the supplied pages, or on the routing instruction's statement about the characters' school status, names that external basis and cannot by itself support a CHARACTER, RELATIONSHIP, FRAMING or ETHICS claim about the story, or set any person's age status.

Disclosure: `disclosure_id | unit/horizon | fact_disclosed (framing level if covered) | disclosing_channel (shown/told/thought/discovered/rumour/inferred) | discloser | who_learns_on_page | refers_to_past_or_present | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | locators`. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. The title's cues and the routing instruction's statement may open questions at the first reading; they enter as questions, never as claims.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the adaptation, an outside synopsis or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. No forecast is made about covered material.

No literary rows exist.

## Safeguards

A form, viewpoint or content inference names the witness and links the ledger records plus the full argument. Comic or symbolic rendering is not direct state evidence; keep alternatives. A thought caption is presented interiority, not fact. The adaptation, previews, outside synopses, catalog descriptions, the title and genre expectations cannot silently enter claims. A claim touching covered material holds framing-level content only and cites the flag.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, address terms, age status, knowledge, directionality, viewpoint records, disclosure horizons and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
