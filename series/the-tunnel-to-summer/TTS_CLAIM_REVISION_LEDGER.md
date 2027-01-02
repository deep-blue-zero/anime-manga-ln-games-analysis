---
title: "The Tunnel to Summer, the Exit of Goodbyes — claims and revisions"
series: the-tunnel-to-summer
artifact_id: TTS_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: TTS-G1
version: "1.0"
status: canonical
authority_scope: "Claim, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-tunnel-to-summer/TTS_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Admitted source horizon | NONE |
| Film, manga, translation or other-work claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | story_time_or_lived_time_scope | evidence_label/confidence | source_layer | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | content_flag_refs_or_NONE | status | latest_revision`. Use TTS-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, FAMILY, TIME, PLACE, NARRATION, REGISTER, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A TIME claim states where events stand in discourse order, story chronology or a person's lived time, or what duration passes for whom, at a stated horizon, citing tunnel-ledger records; it distinguishes a measured duration from a computed one and states the strongest alternative ordering. A PLACE claim states what the tunnel or another place is or does, citing place and rule-statement records; it distinguishes a rule the text establishes from a rumour, a character's theory or a single test, and names the strongest rival reading. A FAMILY claim cites household-bond and memory-account records and separates a person's account from corroboration. A NARRATION claim about reliability cites reliability acts and states the strongest reading that takes the narrator at their word. An ILLUSTRATION claim names the image occurrence and its placement and cannot stand without prose support. An ETHICS claim about material under the method's [age, consent and sensitive-content gate](TTS_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) is stated only in neutral framing terms (what the text frames and how), cites the content and owner flags, and never describes, paraphrases or quotes romantic or sexual material involving a minor or a person of unknown age.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from the film, a summary, a translation or another adaptation is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. No prediction concerns material the gate restricts.

No literary rows exist.

## Safeguards

A narration, chronology, place or illustration inference names the witness and links the ledger records plus the full argument. A narrator's assertion is not direct state evidence for another person; keep alternatives. An event's position in the volume is not its position in story time, a rumour about the tunnel is not its rule, and a computed duration is not a stated one. The film, outside knowledge, genre expectation, folklore and the title's wording cannot silently enter claims.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, household bonds, temporal placements, rule statuses, narrational limits, age statuses and counterexamples. A changed central premise, including a revised account of what the tunnel does or of how much time passes for whom, triggers review of dependent arguments, while earlier freezes keep their historical scope.
