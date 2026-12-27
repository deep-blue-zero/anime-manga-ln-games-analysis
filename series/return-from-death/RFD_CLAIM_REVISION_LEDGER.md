---
title: "Return from Death — claims and revisions"
series: return-from-death
artifact_id: RFD_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: RFD-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, placement, adaptation-correspondence, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese novel volumes 01-03 and manga-adaptation volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/return-from-death/RFD_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Placement records | 0; course placement NOT_ASSESSED; bonus placement for novel volumes 01–03 and manga volume 01 NOT_ASSESSED |
| Adaptation-correspondence records | 0; manga volumes 01–07 correspondence NOT_ASSESSED; manga-only span NOT_ASSESSED |
| Admitted source horizon | NONE (LN), NONE (MG) |
| Other adaptation, translation, fan-reference or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane | component | course | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use RFD-C0001 onward; domains CHARACTER, KNOWLEDGE, MEMORY, DISCLOSURE, RELATIONSHIP, COURSE, RETURN_RULE, DIVERGENCE, WORLD, CHRONOLOGY, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, PAGE_FORM, ADAPTATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

A CONTEXT claim that rests on genre, time-loop or regression conventions, bibliographic or other knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, MEMORY, COURSE, RETURN_RULE, DIVERGENCE, WORLD or ETHICS claim about the story. A RETURN_RULE claim states whether the rule is text-established or a character's statement. A COURSE or MEMORY claim distinguishes depiction from recollection and names any account it relies on. A DIVERGENCE claim links its divergence record and locates the re-lived-course event and its earlier counterpart in the same lane. Cite the earlier depiction by locator or the memory account by ID and locator; cite both separately if both exist. A depiction alone requires no memory account and does not establish recall. A recollection alone supports a difference from that account, not a confirmed change between courses. Without a located counterpart, keep the comparison open. An ETHICS claim, or any claim touching death, violence or sensitive framing, gives the minimum non-explicit description that supports it, records ages only as the text states them, and states its strongest alternative. An ADAPTATION claim is a claim about the manga and never supports a novel-lane claim.

Disclosure: `disclosure_id | lane | unit/horizon | fact_disclosed | course_it_concerns | disclosing_channel (narration/recollection/flashback/participant_explanation/document/outcome/confession/rumour/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_memory_account_IDs | locators`. A disclosure about an earlier course or about the past, including what another person felt or did there, appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon and is never treated as development in the re-lived course.

Placement: `placement_id | date | scope (COURSE for an event or sequence / BONUS for a bonus story or bonus material) | evidence (text, apparatus, headings, markers) | for COURSE: course assigned and whether DEPICTED or MEMORY_ACCOUNT | for BONUS: component_classification (NARRATIVE/AUTHOR_NOTE/ILLUSTRATION/MIXED/UNRESOLVED) and proposed_relation (AFTER_VOLUME_END/WITHIN_VOLUME_SPAN/EARLIER_COURSE/ALTERNATIVE/OUTSIDE_SEQUENCE/MIXED/UNRESOLVED) | people_identity_links (including UNRESOLVED_SAME_PERSON across courses) | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED course record exists, an event does not join course-tagged states. Until an ACCEPTED bonus record exists, bonus claims keep `component: BONUS` and are never cited as support for main-sequence claims, nor main-sequence claims for them.

Adaptation correspondence: `correspondence_id | date | manga_scope (volumes/chapters/images) | novel_scope (volumes/chapters/passages, from accepted readings, or NO_SUPPLIED_NOVEL_COUNTERPART) | mapping_basis (both sources' own text) | variant_types_observed (ADDITION/OMISSION/COMPRESSION/REORDERING/VISUALIZATION/REWORDING/OTHER) | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, manga claims are not compared with novel claims. After acceptance, a divergence is an ADAPTATION claim about the manga, recorded without explaining why. Manga chapters marked NO_SUPPLIED_NOVEL_COUNTERPART remain manga-only claims; they never extend the novel lane's story or stand for unsupplied novel volumes. The manga never supplies, corrects or overrides novel-lane evidence.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An apparent inconsistency in a return rule, a gap between courses, or a conflict between memory accounts opens a question rather than an analyst's repair.

Prediction: `prediction_id | lane | frozen_horizon | forecast (including whether a remembered event will recur, diverge or be disclosed) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A character's foreknowledge is a belief inside the story, recorded in the course ledger; it is never an analyst prediction, and its fulfilment or failure does not score one. A forecast made by an analyst who already knows the outcome, from the manga, another adaptation, fan sources or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, gloss, illustration or page-form inference names the witness and links the form records plus the full argument. A focalized detail or a recollection is its source's account; a character's statement of a return rule is not a world rule; a flashback rendering is not an established earlier-course event; heightened rendering is not direct state evidence; keep alternatives. Adaptation observations, fan-reference summaries, translation terms, English routing labels and genre expectations cannot silently enter claims, and a moral verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, address terms, knowledge and memory, courses, return-rule statuses, divergences, story times, directionality, disclosure horizons, lanes, components and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
