---
title: "The Mimosa Confessions — claims and revisions"
series: the-mimosa-confessions
artifact_id: MIMO_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: MIMO-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel volumes 01-05 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-mimosa-confessions/MIMO_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Premise and title-cue expectations confirmed / revised / retired | 0 / 0 / 0 |
| Owner flags linked to claims | 0 |
| Adaptation, translation or synopsis claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use MIMO-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, IDENTITY, DISCLOSURE, SOCIAL, REGISTER, NARRATION, FORM, TITLE, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

An IDENTITY claim states which channel it rests on (the person's self-account, the narrator's perception, others' usage or an institutional record) and never lets one channel stand for another. A DISCLOSURE claim names the disclosure records it rests on and whose choice the text shows. A SOCIAL claim names the conduct of identified people it rests on; a narrator's generalization alone supports only a NARRATION claim about that generalization. A TITLE claim names the located title-and-motif records it rests on and its strongest alternative; no TITLE claim rests on the title alone. An ETHICS claim touching age and consent framing, adult-minor power asymmetry, or sexual content handling and its framing states only what the text frames and how, links the flagged sensitive-framing records, and carries no excerpt or elaboration.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. The general-knowledge premise and the title's two cues may open questions at the first reading; they enter as questions, never as claims.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast reaching past volume 5 stays NO_DIAGNOSTIC_OPPORTUNITY unless a later witness is separately acquired and admitted. A forecast made by an analyst who already knows the outcome from any outside source is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. No forecast speculates about romantic or sexual developments involving a minor or a person whose age is unverified.

No literary rows exist.

## Safeguards

An identity, disclosure, social, narration, form or title inference names the witness and links the ledger records plus the full argument. A narrator's perception, an illustration, a genre convention, the general-knowledge premise, previews and outside synopses cannot silently enter claims. Analytical vocabulary the text does not use is labeled as the analyst's and never attributed to a character.

Append material changes with the accepted volume or tranche, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, self-reference, knowledge, directionality, horizons and counterexamples, and list every claim linked to an owner flag still RAISED. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
