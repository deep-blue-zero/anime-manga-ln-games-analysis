---
title: "Gamers! — claims and revisions"
series: gamers
artifact_id: GAMR_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: GAMR-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, DLC placement, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese main-series volumes 01-12 and DLC volumes 01-03 metadata verified from the 2026-12-26 import and propagation manifests and live folder listings; no narrative admission or inspection"
canonical_home: series/gamers/GAMR_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Placement records | 0; DLC volumes D01–D03 placement NOT_ASSESSED |
| Minor-protective owner flags on claims | 0 |
| Admitted source horizon | NONE (LN), NONE (DLC) |
| Anime, manga-adaptation, translation, fan-reference or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane | story_time | witness | unit/scene/horizon | age_status_of_persons_concerned | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | owner_flag_or_NONE | status | latest_revision`. Use GAMR-C0001 onward; domains CHARACTER, KNOWLEDGE, MISUNDERSTANDING, DISCLOSURE, RELATIONSHIP, RELATIONSHIP_FRAMING, GROUP, GAMES, PLAY, GAMER_IDENTITY, ONLINE_IDENTITY, CHRONOLOGY, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on real-world game, industry, genre or bibliographic knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, GAMES, PLAY, GAMER_IDENTITY or ETHICS claim about the story. A KNOWLEDGE or MISUNDERSTANDING claim states whether the text establishes the proposition as true, false or open, and keeps each party's belief apart from it. A GAMER_IDENTITY claim treats a stance, a label or a skill assessment as a report. An ONLINE_IDENTITY claim links a handle to a person only where the text does. A RELATIONSHIP_FRAMING claim names its direction and framing channel; where any person concerned is STATED_MINOR or UNVERIFIED, its proposition states only the framed category and how the text frames it, with no description, quotation, speculation or inference beyond that category, and it carries `owner_flag: MINOR_PROTECTIVE`. An ETHICS claim, or any claim touching sensitive framing, gives the minimum non-explicit description that supports it (none under the gate), records ages only as the text states them, and states its strongest alternative.

Disclosure: `disclosure_id | lane | unit/horizon | fact_or_identity_disclosed (GATED where the minor-protective gate applies) | disclosing_channel (narration/participant_statement/message_or_chat/online_persona/document/confession/rumour/public_act/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | misbeliefs_corrected_or_created | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_record_IDs | locators`. A disclosure about the past, including who stands behind an online identity or what really happened in a misunderstood scene, appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Placement: `placement_id | date | scope (DLC volume and piece) | evidence (text, apparatus, headings) | component_classification (SHORT_STORY_COLLECTION/SINGLE_NARRATIVE/COMPANION_OR_BONUS/MIXED/UNRESOLVED, with each piece listed) | proposed_relation (BEFORE_MAIN/INTERSTITIAL/AFTER_MAIN/PARALLEL/ALTERNATIVE_COURSE/OUTSIDE_CONTINUITY/RETROSPECTIVE/MIXED/UNRESOLVED) | people_identity_links | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, DLC claims keep `lane: DLC` and are never cited as support for numbered-volume claims, nor numbered-volume claims for them. A piece classified ALTERNATIVE_COURSE or OUTSIDE_CONTINUITY never merges into main-lane states.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An apparent inconsistency in who knows what, an unexplained change of heart or an unresolved misunderstanding opens a question rather than an analyst's repair.

Prediction: `prediction_id | lane | frozen_horizon | forecast (including how a misunderstanding resolves, a club or group decision, a play outcome or a relationship's direction at category level) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Forecasts concerning a STATED_MINOR or UNVERIFIED person's relationship framing are stated only at category level. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the anime, translations, fan sources or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, gloss, illustration or form inference names the witness and links the form records plus the full argument. A focalized detail, a misbelief, a stance, a skill assessment and an online persona's self-presentation are their source's account; heightened rendering is not direct state evidence; keep alternatives. Adaptation observations, fan-reference summaries and pairings, translation terms and genre expectations cannot silently enter claims, and a moral verdict is never a claim's warrant. No claim, revision, question or prediction reproduces, describes or elaborates material under the minor-protective gate.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, handles and their links, address terms, knowledge and misbelief states, bonds and group memberships, story times, directionality, disclosure horizons, lanes, age statuses and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
