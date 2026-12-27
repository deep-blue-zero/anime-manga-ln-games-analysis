---
title: "The Magical Revolution of the Reincarnated Princess and the Genius Young Lady — claims and revisions"
series: magical-revolution-reincarnated-princess
artifact_id: MRRP_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: MRRP-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, placement, adaptation-correspondence, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese novel volumes 01-13, the Oukyu Hiwa side story and manga-adaptation volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/magical-revolution-reincarnated-princess/MRRP_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Placement records | 0; past-life and other-time placement NOT_ASSESSED; side-story placement NOT_ASSESSED |
| Adaptation-correspondence records | 0; manga volumes 01–09 correspondence NOT_ASSESSED |
| Admitted source horizon | NONE (LN), NONE (LN-OH), NONE (MG) |
| Anime, translation, fan-reference or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane | story_time | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use MRRP-C0001 onward; domains CHARACTER, KNOWLEDGE, PAST_LIFE, DISCLOSURE, RELATIONSHIP, ROMANCE, BOND, MAGIC, DOCTRINE, INVENTION, INSTITUTION, SUCCESSION, CHRONOLOGY, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, PAGE_FORM, ADAPTATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on scientific, engineering, historical, genre or bibliographic knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, PAST_LIFE, MAGIC, INVENTION, INSTITUTION, SUCCESSION or ETHICS claim about the story. A MAGIC or INSTITUTION claim states whether its rule is text-established, doctrine, a research claim or a character's account. A PAST_LIFE claim treats the memory as the rememberer's account unless the text corroborates it. A ROMANCE claim names its direction and uses identity labels only in the source's own wording. An ETHICS claim, or any claim touching sensitive framing, gives the minimum non-explicit description that supports it, records ages only as the text states them, and states its strongest alternative. An ADAPTATION claim is a claim about the manga and never supports a novel-lane claim.

Disclosure: `disclosure_id | lane | unit/horizon | fact_plan_or_memory_disclosed | disclosing_channel (narration/participant_statement/past_life_recollection/document/demonstration/confession/rumour/public_act/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_record_IDs | locators`. A disclosure about the past, including an earlier life, a secret purpose or an institution's history, appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Placement: `placement_id | date | scope (PAST_LIFE_OR_OTHER_TIME / SIDE_STORY) | evidence (text, apparatus, headings) | component_classification (for the side story: SHORT_STORY_COLLECTION/SINGLE_NARRATIVE/COMPANION_OR_SETTING/MIXED/UNRESOLVED, with each piece listed) | proposed_relation (EARLIER_LIFE_MEMORY/BEFORE_MAIN/INTERSTITIAL/AFTER_MAIN/PARALLEL/ALTERNATIVE_COURSE/RETROSPECTIVE/MIXED/UNRESOLVED) | people_identity_links | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, earlier-life and other-time material does not join present-time states, and side-story claims keep `lane: LN-OH` and are never cited as support for numbered-volume claims, nor numbered-volume claims for them.

Adaptation correspondence: `correspondence_id | date | manga_scope (volume/chapters/images) | novel_scope (volumes/chapters/passages, from accepted readings) | mapping_basis (both sources' own text) | variant_types_observed (ADDITION/OMISSION/COMPRESSION/REORDERING/VISUALIZATION/REWORDING/OTHER) | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, manga claims are not compared with novel claims. After acceptance, a divergence is an ADAPTATION claim about the manga, recorded without explaining why; the manga never supplies, corrects or overrides novel-lane evidence, and any gap in the manga's coverage is a gap that the novel does not fill.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. A gap in how an invention or a magical effect is explained, an apparent inconsistency in a rule or doctrine, or an unexplained institutional act opens a question rather than an analyst's repair.

Prediction: `prediction_id | lane | frozen_horizon | forecast (including a decision, an invention's reception, a relationship's direction or an institutional outcome) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the anime, translations, fan sources or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, gloss, illustration or page-form inference names the witness and links the form records plus the full argument. A focalized detail, a doctrine, an inventor's explanation or a claimant's legitimacy argument is its source's account; a remembered earlier life is the rememberer's account; heightened rendering is not direct state evidence; keep alternatives. Adaptation observations, fan-reference summaries, translation terms and genre expectations cannot silently enter claims, and a moral verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, titles and address terms, knowledge, bonds, past-life accounts, rule and doctrine statuses, institutional states, story times, directionality, disclosure horizons, lanes and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
