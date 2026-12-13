---
title: "Kaidanto — claims and revisions"
series: kaidanto
artifact_id: KDT_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: KDT-G1
version: "1.0"
status: canonical
authority_scope: "Claim, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese prose-novel volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/kaidanto/KDT_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Volume order verified | NO (Drive labels only) |
| Film, translation or summary claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/section/horizon | narrator_or_source_voice | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use KDT-C0001 onward; domains CHARACTER, KNOWLEDGE, PRESENCE, RELATIONSHIP, NARRATION, REGISTER, FORM, MOTIF, WORLD_RULE, DISCLOSURE, INSTITUTION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A WORLD_RULE claim cites its setting-rule records and states whether it rests on a character's claim, the narrator's statement, a demonstration or the analyst's inference. A NARRATION claim names the narrator and section scope and keeps the narrator's reliability per act, not as a global verdict. A MOTIF claim cites occurrence and pattern records with checked counter-instances; a volume title is never its support. A CONTEXT claim with an external basis (the film, genre history, general knowledge of the series or its setting) names that basis and may frame a question only; it never establishes a rule or an event of the work.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. If the titles' suggestion of absence, deception and something unexplained holds, open questions are expected to be central. A question closed by a later disclosure, or by a later volume's different narrator, keeps its opening answers and their credit; an answer that was never live at the opening horizon is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from the film or outside descriptions is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A rule, disclosure, narration or motif inference names the witness and links the setting-rule, disclosure, narration or occurrence records plus the full argument. A narrator's account is not direct world or mind evidence; keep alternatives. The film, outside summaries, genre expectation, the general-knowledge setting identification and the titles' wording cannot silently enter claims.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, presence, directionality, narrator attribution, setting-rule layers, question dispositions and counterexamples. A changed central premise, or a verified volume order that differs from the Drive labels, triggers review of dependent arguments, while earlier freezes keep their historical scope.
