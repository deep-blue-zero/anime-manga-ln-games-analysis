---
title: "The Neverending Winter, the Land of Broken Dreams — claims and revisions"
series: the-neverending-winter
artifact_id: TNW_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: TNW-G1
version: "1.0"
status: canonical
authority_scope: "Claim, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Single Japanese prose-novel EPUB metadata verified; no narrative admission or inspection"
canonical_home: series/the-neverending-winter/TNW_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Units defined | NO (awaiting owner definition from the mapped section structure) |
| Author and edition identity verified | NO for the held copy (manifests carry a transliterated author string only); the published work's bibliography and LIGHT_NOVEL media recorded from the publisher's catalog (TNW-SRC-E02) |
| Translation, adaptation or summary claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/section/horizon | frame | narrator_or_source_voice | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use TNW-C0001 onward; domains CHARACTER, KNOWLEDGE, AIM, RELATIONSHIP, NARRATION, REGISTER, FORM, MOTIF, WORLD_RULE, TIME, FRAME, DISCLOSURE, INSTITUTION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A WORLD_RULE claim cites its setting-rule records and states whether it rests on a character's claim, the narrator's statement, a demonstration or the analyst's inference. A TIME claim cites time/season and placement records and keeps story time apart from the order of telling; a claim that time or the season behaves abnormally is also a WORLD_RULE claim and needs its demonstrations. A FRAME claim cites reality-frame records and states how the text marks the frame; an undetermined frame is not resolved by the claim. A NARRATION claim names the narrator and section scope and keeps the narrator's reliability per act, not as a global verdict. An AIM claim cites aims-and-wishes records and states which sense of 夢 or other wording it rests on. A MOTIF claim cites occurrence and pattern records with checked counter-instances; the title is never its support. A CONTEXT claim with an external basis (genre history, publisher bibliography, catalog copy or grouping, general knowledge of the author or the author's other books) names that basis and may frame a question only; it never establishes a rule, an event, shared fictional continuity or the held copy's authorship. An ETHICS claim touching material under the age and minor-safety gate cites its content-flag record and stays at the framing level that gate allows.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. If the title's suggestion of an unending winter and a land of broken dreams holds, open questions about time, place and what is real are expected to be central. A question closed by a later disclosure, or by a later section's different narrator, keeps its opening answers and their credit; an answer that was never live at the opening horizon is not credited as prospective. A question the supplied volume leaves unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from outside descriptions is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success; a forecast grounded only in the author's other books or in genre convention is recorded with that basis and earns no credit as a reading of this text.

No literary rows exist.

## Safeguards

A rule, time, frame, disclosure, narration or motif inference names the witness and links the setting-rule, time/season, reality-frame, disclosure, narration or occurrence records plus the full argument. A narrator's account, a dream or a memory is not direct world or mind evidence; keep alternatives. Outside summaries, the author's other books, genre expectation, publisher catalog copy or grouping and the title's wording cannot silently enter claims.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, aims, directionality, narrator attribution, frames, placements, setting-rule layers, question dispositions, stated ages and counterexamples. A changed central premise, a reframing of scenes previously read as waking, or verified author or edition identity that differs from the bootstrap record triggers review of dependent arguments, while earlier freezes keep their historical scope.
