---
title: "No Game No Life — claims and revisions"
series: no-game-no-life
artifact_id: NGNL_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: NGNL-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, placement, adaptation-correspondence, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese novel volumes 01-13, the Practical War Game side story and manga volume 02 metadata verified; no narrative admission or inspection"
canonical_home: series/no-game-no-life/NGNL_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Placement records | 0; story-time placement of every volume NOT_ASSESSED; side-story placement NOT_ASSESSED |
| Adaptation-correspondence records | 0; manga volume 02 correspondence NOT_ASSESSED |
| Admitted source horizon | NONE (LN), NONE (LN-PWG), NONE (MG) |
| Anime, film, translation, fan-reference or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane | story_time | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use NGNL-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, RELATIONSHIP, SIDE, GAME, RULE, WORLD, CHRONOLOGY, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, PAGE_FORM, ADAPTATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on mathematical, game-theoretic, historical, genre or bibliographic knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, GAME, RULE, WORLD or ETHICS claim about the story. A RULE claim states whether the rule is text-established or a character's statement. An ETHICS claim, or any claim touching sensitive framing, gives the minimum non-explicit description that supports it, records ages only as the text states them, and states its strongest alternative. An ADAPTATION claim is a claim about the manga and never supports a novel-lane claim.

Disclosure: `disclosure_id | lane | unit/horizon | fact_or_plan_disclosed | disclosing_channel (narration/participant_explanation/document/outcome/confession/rumour/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_game_disclosure_IDs | locators`. A disclosure about the past, including a strategy formed earlier, appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Placement: `placement_id | date | scope (STORY_TIME for a numbered volume / SIDE_STORY) | evidence (text, apparatus, headings) | component_classification (for the side story: NARRATIVE/GAME_BOOK/RULES_OR_COMPANION/MIXED/UNRESOLVED) | proposed_relation (SAME_TIME_CONTINUATION/EARLIER_ERA/LATER_ERA/PARALLEL/SIDE_STORY/ALTERNATIVE_COURSE/RETROSPECTIVE/MIXED/UNRESOLVED) | people_identity_links | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, other-time events do not join present-time states, and side-story claims keep `lane: LN-PWG` and are never cited as support for numbered-volume claims, nor numbered-volume claims for them.

Adaptation correspondence: `correspondence_id | date | manga_scope (chapters/images) | novel_scope (volumes/chapters/passages, from accepted readings) | mapping_basis (both sources' own text) | variant_types_observed (ADDITION/OMISSION/COMPRESSION/REORDERING/VISUALIZATION/REWORDING/OTHER) | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, manga claims are not compared with novel claims. After acceptance, a divergence is an ADAPTATION claim about the manga, recorded without explaining why; the manga never supplies, corrects or overrides novel-lane evidence, and the missing manga volume 1 is a gap that the novel does not fill.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. A gap in a narrated game solution, or an apparent rule inconsistency, opens a question rather than an analyst's repair.

Prediction: `prediction_id | lane | frozen_horizon | forecast (including a game's outcome or the method of a not-yet-revealed plan) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the anime, the film, fan sources or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, gloss, illustration or page-form inference names the witness and links the form records plus the full argument. A focalized detail, a boast or a winner's explanation is its source's account; a character's statement of a rule is not a world rule; heightened rendering is not direct state evidence; keep alternatives. Adaptation observations, fan-reference summaries, translation terms and genre expectations cannot silently enter claims, and a moral verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, address terms, knowledge, sides, rule statuses, story times, directionality, disclosure horizons, lanes and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
