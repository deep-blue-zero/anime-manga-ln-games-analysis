---
title: "IDOL x IDOL STORY! — claims and revisions"
series: idol-x-idol-story
artifact_id: IXIS_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: IXIS-G1
version: "1.1"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Run IXIS-RUN-20261228-V01-V12: Japanese collected volumes V01-V12; each volume admitted at its own frontier; see the entrypoint for the committed high-water mark"
canonical_home: series/idol-x-idol-story/IXIS_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Adaptation, recording, translation or other-franchise claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/strip/horizon | evidence_label/confidence | warrant_summary | supporting_locators/form_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use IXIS-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, PERSONA, REGISTER, FORM, PERFORMANCE, INSTITUTION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A PERSONA claim states how a person's public role relates to their offstage conduct at a stated horizon, with page evidence for both sides. An INSTITUTION claim states how the story's agencies, units, rankings or idol industry work, from the pages and their idol-work records. A CONTEXT claim that rests on real-world industry, genre or bibliographic knowledge outside the supplied pages names that external basis and cannot by itself support a CHARACTER, RELATIONSHIP, PERSONA, INSTITUTION or ETHICS claim about the story.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from any route is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. A forecast that only restates an idol-genre convention (an audition passed, a debut reached, a rival reconciled) records that basis, since its success says little about this work.

No literary rows exist.

## Safeguards

A form or performance inference names the witness and links the form records plus the full argument. Comic exaggeration and stage presentation are not direct state evidence; keep alternatives. Other idol franchises, real-world industry practice and any adaptation cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and stage names, knowledge, directionality, persona horizons and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
