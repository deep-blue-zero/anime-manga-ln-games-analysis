---
title: "The Irregular at Magic High School — claims and revisions"
series: mahouka-koukou-no-rettousei
artifact_id: MKR_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: MKR-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, placement, cross-project boundary, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel volumes 01-32, the SS volume and Appendix volumes 1-2 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-koukou-no-rettousei/MKR_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Placement records | 0; story-time placement of volume 8 and of every component NOT_ASSESSED; SS and Appendix placement NOT_ASSESSED |
| Cross-project boundary records | 0; Yoru no Tobari and Maidens of Cygnus crossings NOT_AUTHORIZED |
| Admitted source horizon | NONE (LN), NONE (LN-SS), NONE (LN-APX) |
| Anime, film, manga, game, translation, web, sequel, fan-reference or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | strand | story_time | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use MKR-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, ASSESSMENT, RELATIONSHIP, KINSHIP, AFFILIATION, MAGIC, INSTITUTION, OPERATION, WORLD, CHRONOLOGY, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on scientific, technical, historical, geopolitical, genre or bibliographic knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, ASSESSMENT, MAGIC, INSTITUTION, OPERATION, WORLD or ETHICS claim about the story. A MAGIC claim states whether the rule is text-established, a character's statement or an unresolved mechanism. An ASSESSMENT claim names separate evidence for the institutional rating, any reported capability and the demonstrated effect. A KINSHIP claim states the horizon at which the relation is stated. An ETHICS claim, or any claim touching sensitive framing or group portrayal, gives the minimum non-explicit description that supports it, records ages and kinship only as the text states them, attributes portrayals to speaker or narrator, and states its strongest alternative.

Disclosure: `disclosure_id | strand | unit/horizon | fact_disclosed (ability, rank, affiliation, history, kinship, plan, identity behind a code name, other) | disclosing_channel (narration/exposition/participant_explanation/document/report/outcome/confession/rumour/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_knowledge_and_kinship_IDs | locators`. A disclosure about the past or about a hidden status appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Placement: `placement_id | date | scope (STORY_TIME for a numbered volume or component / SS / APPENDIX) | evidence (text, apparatus, headings) | component_classification (for SS and Appendix: NARRATIVE/SETTING_OR_REFERENCE/ILLUSTRATION/MIXED/UNRESOLVED) | proposed_relation (SAME_TIME_CONTINUATION/EARLIER_TIME/LATER_TIME/PARALLEL/INTERSTITIAL/SIDE_STORY/ALTERNATIVE_COURSE/RETROSPECTIVE_FRAME/MIXED/UNRESOLVED) | people_identity_links | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, other-time events do not join present-time states, and SS or Appendix claims keep `strand: LN-SS` or `strand: LN-APX` and are never cited as support for main-strand claims, nor main-strand claims for them.

Cross-project boundary: `boundary_id | date | related_root (series/mahouka-yoru-no-tobari, series/mahouka-maidens-of-cygnus or another named root) | direction (INTO_THIS_ROOT/OUT_OF_THIS_ROOT) | related_artifact_path_and_commit (an accepted artifact of that root) | proposition_or_identity_link | this_root_support (own admitted text and locators) | related_root_support (as that root's accepted record states it) | purpose | limits | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, nothing crosses in either direction: no evidence, claim, identity link, chronology, state or term. A shared family name, institution or term is not an identity link. An accepted record covers only its stated proposition and direction; it does not make the related root's sources witnesses here, and what the related root does with this root's material is governed by that root.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | strand | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. A gap in a magic explanation, an apparent rule inconsistency, or a divergence between an institution's verdict and a person's demonstrated ability that the text leaves open opens a question rather than an analyst's repair.

Prediction: `prediction_id | strand | frozen_horizon | forecast (including a disclosure of status or kinship, an operation's outcome or a person's decision) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the anime, the film, a manga, the spin-off or sequel series, fan sources or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, exposition, term or illustration inference names the witness and links the form records plus the full argument. A focalized detail, a narrator's verdict, an institution's rating or a character's lecture is its source's account; a character's statement of a rule is not a world rule; keep alternatives. Adaptation observations, fan-reference summaries, translation terms, sequel or related-root knowledge and genre expectations cannot silently enter claims, and a moral or real-world political verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, readings and code names, address terms, knowledge, concealment, kinship and affiliation horizons, assessment layers, rule statuses, story times, directionality, disclosure horizons, strands and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
