---
title: "All You Need Is Kill — claims and revisions"
series: all-you-need-is-kill
artifact_id: AYNIK_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: AYNIK-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, iteration-placement, adaptation-correspondence, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese novel (one unnumbered volume) and manga-adaptation volumes 01-02 metadata verified; no narrative admission or inspection"
canonical_home: series/all-you-need-is-kill/AYNIK_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Iteration-placement records | 0; iteration placement NOT_ASSESSED |
| Adaptation-correspondence records | 0; manga volumes 01–02 correspondence NOT_ASSESSED; manga-only material NOT_ASSESSED |
| Admitted source horizon | NONE (LN), NONE (MG) |
| Film, other adaptation, translation, fan-reference or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane | component | iteration_or_block | witness | unit/tranche/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use AYNIK-C0001 onward; domains CHARACTER, KNOWLEDGE, MEMORY, SKILL, DISCLOSURE, RELATIONSHIP, ITERATION, LOOP_RULE, DIVERGENCE, BATTLE, WORLD, CHRONOLOGY, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, PAGE_FORM, ADAPTATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on genre, time-loop or military science-fiction conventions, bibliographic or other knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, MEMORY, SKILL, ITERATION, LOOP_RULE, DIVERGENCE, BATTLE, WORLD or ETHICS claim about the story. Knowledge of the live-action film or any other adaptation is never even CONTEXT for a story claim. A LOOP_RULE claim states whether the rule is text-established or a character's statement or explanation. An ITERATION or MEMORY claim states whether the event is depicted, presented in a narrated summary or stated count, or known only through a memory account, and names the record. A DIVERGENCE claim names both the later-iteration event and the earlier counterpart it is measured against. A SKILL claim states which iteration the competence was acquired in and keeps competence apart from disposition. An ETHICS claim, or any claim touching death, violence or sensitive framing, gives the minimum non-explicit description that supports it, records ages only as the text states them, and states its strongest alternative. An ADAPTATION claim is a claim about the manga and never supports a novel-lane claim.

Disclosure: `disclosure_id | lane | unit/horizon | fact_disclosed | iteration_or_backstory_it_concerns | disclosing_channel (narration/recollection/summary/flashback/participant_explanation/report_or_document/outcome/confession/rumour/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_memory_account_IDs | locators`. A disclosure about an earlier iteration, about backstory or about the repetition itself, including what another person knew or did, appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit or tranche established at its own horizon and is never treated as development in the present iteration.

Iteration placement: `placement_id | date | scope (event or sequence) | evidence (text, headings, markers, counts, reset scenes) | iteration or block assigned, or BACKSTORY | presentation (DEPICTED/NARRATED_SUMMARY/STATED_COUNT/MEMORY_ACCOUNT) | people_identity_links and memory carry-over per person (CARRIES/RESETS/UNKNOWN) | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, an event does not join iteration-tagged states.

Adaptation correspondence: `correspondence_id | date | manga_scope (volumes/chapters/images) | novel_scope (chapters/passages, from accepted readings, or NO_NOVEL_COUNTERPART) | mapping_basis (both sources' own text) | variant_types_observed (ADDITION/OMISSION/COMPRESSION/EXPANSION/REORDERING/VISUALIZATION/REWORDING/ITERATION_RESTRUCTURING/OTHER) | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, manga claims are not compared with novel claims. After acceptance, a divergence is an ADAPTATION claim about the manga, recorded without explaining why. Manga chapters marked NO_NOVEL_COUNTERPART remain manga-only claims and never supply novel events. The manga never supplies, corrects or overrides novel-lane evidence.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An apparent inconsistency in a repetition rule, a stated count that does not fit the depicted iterations, a gap between iterations, or a conflict between accounts opens a question rather than an analyst's repair.

Prediction: `prediction_id | lane | frozen_horizon | forecast (including whether an event will recur, diverge or be disclosed, or how repetition will end) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A character's foreknowledge is a belief inside the story, recorded in the loop ledger; it is never an analyst prediction, and its fulfilment or failure does not score one. A forecast made by an analyst who already knows the outcome, from the manga, the film, another adaptation, fan sources or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. Because the film and the work's premise are widely known, the prior-exposure field is mandatory and is checked before any prediction is credited as prospective.

No literary rows exist.

## Safeguards

A narration, gloss, illustration or page-form inference names the witness and links the form records plus the full argument. A focalized detail or a recollection is its source's account; a narrated summary or count is the narrator's presentation; a character's statement or explanation of a repetition rule is not a world rule; a repeated composition or flashback rendering is not an established earlier-iteration event; heightened rendering is not direct state evidence; keep alternatives. Film and adaptation observations, fan-reference summaries and loop counts, translation terms and genre expectations cannot silently enter claims, and a moral verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, ranks and address terms, knowledge, memory and skill, iterations and blocks, stated counts, repetition-rule statuses, divergences, battles, story times, directionality, disclosure horizons, lanes, components and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
