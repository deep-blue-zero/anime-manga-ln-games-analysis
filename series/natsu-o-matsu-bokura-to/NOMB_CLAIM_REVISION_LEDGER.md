---
title: "Natsu o Matsu Bokura to, Uchuuhikoushi no Hakkotsu Shitai — claims and revisions"
series: natsu-o-matsu-bokura-to
artifact_id: NOMB_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: NOMB-G1
version: "1.0"
status: canonical
authority_scope: "Claim, open-question, forecast and owner-flag history schemas and controls; no literary conclusion"
source_boundary: "Japanese single-volume prose novel (V01) metadata verified from the 2026-12-26 Calibre import and Drive propagation manifests; no narrative admission or inspection"
canonical_home: series/natsu-o-matsu-bokura-to/NOMB_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Owner flags (sensitive-content gate) | 0 |
| Admitted source horizon | NONE |
| Reading units defined | NO (owner decision pending after first inspection) |
| Adaptation, translation or summary claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/section/horizon | narrator_or_source_voice | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use NOMB-C0001 onward; domains CHARACTER, KNOWLEDGE, PRESENCE, RELATIONSHIP, NARRATION, DISCLOSURE, CHRONOLOGY, REGISTER, FORM, MOTIF, WORLD_RULE, INSTITUTION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A NARRATION claim names the narrator and section scope, keeps the narrator's reliability per act, not as a global verdict, and states which members a narrated "we" is shown to include. A CHRONOLOGY claim cites its place/time records and states whether it concerns story time, time of telling or disclosure order. A WORLD_RULE claim cites its world-state records and states whether it rests on a character's claim, the narrator's statement, a demonstration or the analyst's inference. A MOTIF claim cites occurrence and pattern records with checked counter-instances; the title is never its support. A CONTEXT claim with an external basis (genre history, general knowledge of the work) names that basis and may frame a question only; it never establishes an event, an identity or a person's age. An ETHICS claim about material within the sensitive-content gate states only the category and the text's framing and cites the owner flag.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. If the title's suggestion of a discovery connected with a death holds, open questions are expected to be central. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon is not credited as prospective. A question the volume leaves unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from outside descriptions or an adaptation is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. No prediction concerns romantic or sexual content involving a minor or an age-unverified person.

Owner flag: `flag_id | unit/section/horizon | locator | gate_category (age and consent framing / adult-minor power asymmetry / sexual content handling and its framing / romantic framing of a minor or age-unverified person / coercion, exploitation or abuse / violence against a child) | participants' subject keys and age status | framing_summary (who presents it, how the narration positions it, what consequence the text gives it), stated at category level | analytical_relevance | raised_by | reported_to_owner_in (transaction reference) | owner_disposition_or_PENDING`. Use NOMB-F0001 onward. A flag never quotes, reproduces, paraphrases in detail or elaborates the material. It is raised before the unit is accepted and stays append-preserving; a reclassification appends a revision.

No literary rows exist.

## Safeguards

A disclosure, chronology, narration or world-state inference names the witness and links the disclosure, place/time, narration or world-state records plus the full argument. A narrator's account is not direct world or mind evidence; keep alternatives. Outside summaries, adaptations, genre expectation and the title's wording cannot silently enter claims. No claim sets or assumes a person's age beyond what the text states.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, presence, directionality, narrator attribution, group membership, chronology layers, world-state layers, question dispositions, owner flags and counterexamples. A changed central premise, or a unit map that changes after admission, triggers review of dependent arguments, while earlier freezes keep their historical scope.
