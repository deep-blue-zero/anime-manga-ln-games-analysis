---
title: "RE:BEL ROBOTICA — claims and revisions"
series: rebel-robotica
artifact_id: RBR_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: RBR-G1
version: "1.0"
status: canonical
authority_scope: "Claim, continuity, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel main volume and zero volume (RE:BEL ROBOTICA, RE:BEL ROBOTICA 0) metadata verified; no narrative admission or inspection"
canonical_home: series/rebel-robotica/RBR_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon (main / ZR) | NONE / NONE |
| Lane reading order | NOT_RECORDED; owner decision before first admission |
| Cross-lane continuity claims accepted | 0 |
| Adaptation, companion-work, translation or other-work claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane/witness | unit/chapter/horizon | evidence_label/confidence | source_layer | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use RBR-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, NARRATION, SETTING, PERSONHOOD, REGISTER, ILLUSTRATION, CONTEXT, ETHICS, CONTINUITY. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A SETTING claim cites setting-rule records and keeps their source layers; a claimed rule cannot be stated as demonstrated. A PERSONHOOD claim states what the text asserts, by whom, and shows about a made being's status at a stated horizon, citing entity-status records; it never records the analyst's own verdict on machine minds. A NARRATION claim about reliability cites reliability acts and states the strongest reading that takes the narrator at their word. An ILLUSTRATION claim names the image occurrence and its placement and cannot stand without prose support.

A CONTINUITY claim states how a specific element of RE:BEL ROBOTICA 0 relates to the main volume (story order, the identity of a person or machine, a shared rule or event) as consistent, divergent, unplaced or unresolved, with evidence from both lanes. Only an accepted CONTINUITY claim lets evidence from one lane enter the other lane's synthesis. A shared title, a "0" numeral, a shared illustrator credit, a similar illustration or a shared name does not establish continuity by itself.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | lane | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure (including the other lane) | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from the other lane, a summary, a translation or an adaptation is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, setting or illustration inference names the witness and lane and links the ledger records plus the full argument. A narrator's assertion is not direct state evidence for another being; keep alternatives. Outside knowledge, robot-fiction convention, the title's wording and the other lane cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, entity status, knowledge, directionality, setting rules, narrational limits, lane limits and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
