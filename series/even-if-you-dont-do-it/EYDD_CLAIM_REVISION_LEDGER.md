---
title: "Even If You Don't Do It — claims and revisions"
series: even-if-you-dont-do-it
artifact_id: EYDD_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: EYDD-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, continuity-placement, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese volumes 01-14 and Another Story volume 15 metadata verified; no narrative admission or inspection"
canonical_home: series/even-if-you-dont-do-it/EYDD_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Continuity-placement records | 0; Another Story placement NOT_ASSESSED |
| Admitted source horizon | NONE (main lane), NONE (Another Story lane) |
| Adaptation, performance, translation or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/form_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use EYDD-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, RELATIONSHIP, UNION, INTIMACY, ADDRESS, REGISTER, VIEWPOINT, FORM, CONTINUITY, INSTITUTION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on social, genre or bibliographic knowledge outside the supplied pages names that external basis and cannot by itself support a CHARACTER, RELATIONSHIP, UNION, INTIMACY, INSTITUTION or ETHICS claim about the story. An INTIMACY or ETHICS claim gives the minimum non-explicit description that supports it and states its strongest alternative.

Disclosure: `disclosure_id | lane | unit/horizon | fact_disclosed | disclosing_channel (shown/told/message_or_object_found/confession/rumour/inferred) | discloser | who_learns_on_page | refers_to_past_or_present | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | locators`. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Continuity placement: `placement_id | date | Another Story evidence (pages, apparatus, headings) | proposed_relation (CONTINUATION/RETELLING/SIDE_STORY/ALTERNATIVE_COURSE/RETROSPECTIVE/MIXED/UNRESOLVED) | component_and_horizon | people_identity_links | supported_cross_lane_links_or_NONE (direction, scope, locators, limits) | main-lane claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Keep original lane labels permanently. ACCEPTED means the placement assessment was accepted, not that the lanes are interchangeable. Only an explicitly supported link in an accepted record may be used across lanes, at the stated horizon. UNRESOLVED and ALTERNATIVE_COURSE permit comparison only, never state transfer. For MIXED, assess each component separately; no transfer from an unclassified component. Preserve prior freezes and append any resulting revision at the new horizon.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | lane | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the adaptation or from general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A form, viewpoint, monologue or message inference names the witness and links the form records plus the full argument. Heightened rendering is not direct state evidence; a monologue or message is its author's account; one partner's account is not the pages' verdict; keep alternatives. Adaptation observations, genre expectations and social stereotypes about marriage, gender or fidelity cannot silently enter claims, and a moral verdict is never a claim's warrant.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, address terms, knowledge, union states, directionality, disclosure horizons, lanes and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
