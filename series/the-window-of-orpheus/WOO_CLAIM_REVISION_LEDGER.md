---
title: "The Window of Orpheus — claims and revisions"
series: the-window-of-orpheus
artifact_id: WOO_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: WOO-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, open-question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese volumes 01-18 metadata verified; no narrative admission or inspection"
canonical_home: series/the-window-of-orpheus/WOO_CLAIM_REVISION_LEDGER.md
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
| Referents of the window and of Orpheus | OPEN_QUESTION; to be opened as the first question records at the first authorized reading |
| Historical and musical accuracy claims | OUT_OF_SCOPE |
| Heard-sound claims | OUT_OF_SCOPE; no audio supplied |
| Adaptation, other-edition, outside-summary, reception or same-creator claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness/edition | unit/part/chapter/horizon | place/depicted_time | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use WOO-C0001 onward; domains CHARACTER, KNOWLEDGE, IDENTITY, DISCLOSURE, POSITION, VITAL_STATUS, RELATIONSHIP, ADDRESS, REGISTER, FORM, MONOLOGUE, SETTING, ACCOUNT, TALE, MUSIC, DEPICTED_HISTORY, FRAMING, INSTITUTION, CONTEXT, ETHICS, EDITION. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A DEPICTED_HISTORY claim states what the work depicts and through which channel; it never states or implies historical accuracy or inaccuracy. A MUSIC claim keeps what the page shows apart from what participants assert, never certifies sound or quality, and treats a named composer or work as the page names it. An ACCOUNT claim names the teller and keeps the account apart from what the page shows. A TALE claim names the teller and the believers and never treats resemblance between events and a tale or the Orpheus myth as a connection the work makes. An IDENTITY claim separates what each audience is shown from what is disclosed, with horizons. A REGISTER claim treats Japanese register as the work's rendering and never as evidence of wording in a depicted European language. A FRAMING claim names whose view it concerns (a character, the narration or a candidate work-level pattern), gives the strongest rival reading, and for a work-level stance cites a pattern across channels with counterexamples. An ETHICS claim describes depicted moral reasoning and its framing; any analyst EVALUATION is labelled and kept out of the proposition. A CONTEXT claim with an external basis (general history, music history, the myth, reception, the creator's other works or public statements) names that basis and may frame a question only; it never establishes an event, motive, identity, outcome, sound, context, correction or the work's stance.

Disclosure: `disclosure_id | unit/horizon | fact_disclosed | disclosing_channel (shown/told/letter/document/tale/rumour/inferred) | discloser | who_learns_on_page | refers_to_past_or_present | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | locators`. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | outside_context_notes_used | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. Questions about what the window and Orpheus name, about concealed identities or parentage, about what happened to people told of only through accounts, and about why accounts differ can be expected; none is opened before the first authorized reading. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon, or that an analyst knew from outside knowledge of the story, is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled from outside knowledge, history or the myth.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure (outline knowledge of the story, summaries, history, the myth, the creator's other works) | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A depicted-history, setting, account, tale, music, framing, disclosure, monologue or form inference names the witness and links the relevant ledger records plus the full argument. Decorative rendering is not direct state, symbol or stance evidence; a letter or monologue is its author's account; a participant's verdict on music is that participant's; keep alternatives. Outside knowledge of the story, outside summaries, general history, music history, the myth, reception and the creator's other works cannot silently enter claims, and no claim judges historical or musical accuracy or certifies sound.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. At each checkpoint and before synthesis, reconcile names and name forms, address terms, knowledge, presented identities, positions, whereabouts and vital status, settings and time jumps, accounts and their conflicts, tales, directionality, framing attributions, question dispositions and counterexamples. A changed central premise, such as the setting, the depicted languages or a disclosed identity, triggers review of dependent arguments, while earlier freezes keep their historical scope.
