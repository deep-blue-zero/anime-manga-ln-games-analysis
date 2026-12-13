---
title: "The Irregular at Magic High School: Maidens of Cygnus — claims and revisions"
series: mahouka-maidens-of-cygnus
artifact_id: MMC_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: MMC-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, placement, adaptation-correspondence, cross-project bridge, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel volumes 01-07 and manga-adaptation volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-maidens-of-cygnus/MMC_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Component-placement records | 0; extra material, if any, NOT_ASSESSED |
| Adaptation-correspondence records | 0; manga volumes 01–06 correspondence NOT_ASSESSED; covered novel span and manga-only material NOT_ASSESSED |
| Cross-project bridge records | 0; `series/mahouka-yoru-no-tobari/` and `series/mahouka-koukou-no-rettousei/` UNBRIDGED |
| Admitted source horizon | NONE (LN), NONE (MG) |
| Anime, other adaptation, translation, fan-reference or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane | component | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use MMC-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, RELATIONSHIP, GROUP, MAGIC, INSTITUTION, CONTEST, LINEAGE, CHRONOLOGY, REFERENCE, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, PAGE_FORM, ADAPTATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on genre, the earlier Mahouka works, bibliographic or other knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, RELATIONSHIP, MAGIC, INSTITUTION, CONTEST, LINEAGE, CHRONOLOGY or ETHICS claim about this work. A MAGIC or INSTITUTION claim states whether the rule is text-established, explained by a character, or seen in one demonstration. A REFERENCE claim states what this text establishes about a shared or unexplained name and whether the text explains it. An ETHICS claim, or any claim touching combat, injury or sensitive framing, gives the minimum non-explicit description that supports it, records ages only as the text states them, and states its strongest alternative. An ADAPTATION claim is a claim about the manga and never supports a novel-lane claim.

Disclosure: `disclosure_id | lane | unit/horizon | fact_disclosed | disclosing_channel (narration/exposition/recollection/participant_explanation/document/demonstration/outcome/confession/rumour/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | locators`. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon and is never treated as development.

Component placement: `placement_id | date | scope (extra story, afterword, preview, character page or other extra) | evidence (text, apparatus, headings, markers) | component_classification (NARRATIVE/AUTHOR_NOTE/ILLUSTRATION/PUBLISHER/MIXED/UNRESOLVED) | proposed_relation (AFTER_VOLUME_END/WITHIN_VOLUME_SPAN/EARLIER/ALTERNATIVE/OUTSIDE_SEQUENCE/MIXED/UNRESOLVED) | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, extra-material claims keep `component: EXTRA` and are never cited as support for main-sequence claims, nor main-sequence claims for them.

Adaptation correspondence: `correspondence_id | date | manga_scope (volumes/chapters/images) | novel_scope (volumes/chapters/passages, from accepted readings, or NO_SUPPLIED_NOVEL_COUNTERPART) | mapping_basis (both sources' own text) | variant_types_observed (ADDITION/OMISSION/COMPRESSION/REORDERING/VISUALIZATION/REWORDING/OTHER) | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, manga claims are not compared with novel claims. After acceptance, a divergence is an ADAPTATION claim about the manga, recorded without explaining why. Manga chapters marked NO_SUPPLIED_NOVEL_COUNTERPART remain manga-only claims; they never extend the novel lane's story or stand for unsupplied novel volumes. The manga never supplies, corrects or overrides novel-lane evidence.

Cross-project bridge: `bridge_id | date | counterpart_root | counterpart_witness_and_admitted_horizon | own_witness_and_admitted_horizon | own_claim_or_record | exact_counterpart_evidence_reference | relation_type (SAME_PERSON/SAME_EVENT/SAME_INSTITUTION_OR_TERM/POSSIBLE_COUNTERPART/RETELLING/CONTRADICTION/UNRESOLVED) | both disclosure and depicted-time boundaries | owner_authority_for_comparison | restrictions (what may and may not cross, in which direction) | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. A bridge needs admitted evidence in both roots and owner authority for the comparison; a shared or similar name, franchise membership or a reader's memory is never a bridge. An ACCEPTED bridge supports a labeled comparison, not a merged state: this root's records keep describing this work, and nothing is written in the counterpart root. Until an ACCEPTED bridge exists, any reference to another root's material is a REFERENCE or CONTEXT claim and cannot support a claim about this work's people, rules or events.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An apparent inconsistency in a rule, a conflict between explanations, a reference the text does not explain, or a conflict with what a reader knows of the earlier works opens a question rather than an analyst's repair.

Prediction: `prediction_id | lane | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the manga, the anime, the earlier works, fan sources or general knowledge of the franchise, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, gloss, illustration or page-form inference names the witness and links the form records plus the full argument. A focalized detail is its source's account; a character's explanation of a rule is not a world rule; one demonstration is not a rule; an institutional grade is not a measurement; heightened rendering is not direct state evidence; keep alternatives. Adaptation observations, franchise knowledge, other roots' claims, fan-reference summaries, translation terms, the English catalog label and genre expectations cannot silently enter claims, and a moral verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, address terms, knowledge, rule statuses, contest results, story times, directionality, disclosure horizons, lanes, components, unexplained references and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
