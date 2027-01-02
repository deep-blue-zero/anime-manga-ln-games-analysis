---
title: "Shimoneta — claims and revisions"
series: shimoneta
artifact_id: SHN_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: SHN-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, placement, witness-comparison, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese light-novel volumes 01-11 (volume 09 in two packages) and the EX volume metadata verified; no narrative admission or inspection"
canonical_home: series/shimoneta/SHN_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Placement records | 0; other-time placement NOT_ASSESSED; EX placement NOT_ASSESSED |
| Witness-comparison records | 0; volume 09 W01/W02 comparison NOT_ASSESSED |
| Minor-protection flags | 0 |
| Admitted source horizon | NONE (LN), NONE (LN-EX) |
| Anime, adaptation, translation, fan-reference or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | lane | story_time | witness | unit/scene/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | minor_protection_flag | status | latest_revision`. Use SHN-C0001 onward; domains CHARACTER, KNOWLEDGE, IDENTITY, DISCLOSURE, RELATIONSHIP, AFFECTION, ALLIANCE, LAW, DOCTRINE, ENFORCEMENT, SURVEILLANCE, RESISTANCE, INSTITUTION, INFORMATION_CONTROL, COMEDY, SATIRE, CHRONOLOGY, PLACEMENT, WITNESS, ADDRESS, REGISTER, NARRATION, TEXT_FORM, ILLUSTRATION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

Every proposition obeys the [minor-protection gate](SHN_ANALYTICAL_METHOD.md#minor-protection-gate). Where a claim touches sexual or romantic material and a minor or a person whose age is UNVERIFIED, its proposition, warrant summary, counterevidence and alternative name only neutral categories, participants by key, function, framing channel and consequence, and the flag is raised. An AFFECTION claim names its direction; for a pair including a minor or a person of UNVERIFIED age it is category-only. An ETHICS claim, or any claim touching sensitive framing, gives the minimum non-explicit description the gate allows, records ages only as the text states them, and states its strongest alternative.

A CONTEXT claim that rests on legal, political, historical, genre or bibliographic knowledge outside the supplied text names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, LAW, ENFORCEMENT, RESISTANCE, INSTITUTION or ETHICS claim about the story. A LAW, DOCTRINE or INSTITUTION claim states whether its rule is text-established, doctrine, institutional practice or a character's account. A SATIRE claim names its target and rests on recurrence with checked counter-instances. An IDENTITY claim keeps a person and an assumed identity distinct until the text discloses the link. A WITNESS claim concerns a package, not the story.

Disclosure: `disclosure_id | lane | unit/horizon | fact_plan_or_identity_disclosed | disclosing_channel (narration/participant_statement/document/broadcast/confession/unmasking/rumour/public_act/inferred) | discloser | who_learns_in_story | event_time_of_what_is_disclosed | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | linked_record_IDs | locators`. A disclosure about the past, including a concealed identity, a secret purpose or an institution's history, appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Placement: `placement_id | date | scope (OTHER_TIME / EX) | evidence (text, apparatus, headings) | component_classification (for the EX volume: SINGLE_NARRATIVE/SHORT_STORY_COLLECTION/COMPANION_OR_SETTING/MIXED/UNRESOLVED, with each piece listed) | proposed_relation (BEFORE_MAIN/INTERSTITIAL/AFTER_MAIN/PARALLEL/ALTERNATIVE_COURSE/RETROSPECTIVE/MIXED/UNRESOLVED) | people_identity_links | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, other-time material does not join present-time states, and EX claims keep `lane: LN-EX` and are never cited as support for numbered-lane claims, nor numbered-lane claims for them.

Witness comparison: `comparison_id | date | unit | witnesses (SHN-JP-V09-W01, SHN-JP-V09-W02) | basis (package structure, spine, apparatus, images, markup, text digests) | differences_observed | working_witness | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. A difference between packages is a WITNESS claim about the packages and never a story fact. Until an ACCEPTED record exists, volume 09 may not be admitted.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact, except that wording breaching the minor-protection gate is redacted by targeted revision with history and flagged to the owner.

Question: `question_id | lane | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An apparent inconsistency in a rule or its enforcement, an unexplained institutional act or an unresolved identity opens a question rather than an analyst's repair.

Prediction: `prediction_id | lane | frozen_horizon | forecast (a decision, an enforcement outcome, a disclosure, an alliance's direction or an institutional change) | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. No forecast concerns sexual or romantic developments involving a minor or a person whose age is UNVERIFIED; such a forecast is not frozen or recorded. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome, from the anime, translations, fan sources or general knowledge of the work, is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

No literary rows exist.

## Safeguards

A narration, gloss, masking, illustration or comic-register inference names the witness and links the form records plus the full argument. A focalized detail, a doctrine, an enforcer's justification or a resister's manifesto is its source's account; heightened or comic rendering is not direct state evidence; keep alternatives. Adaptation observations, fan-reference summaries, translation terms and genre expectations cannot silently enter claims, and a moral or political verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, personas and persons, titles and address terms, stated ages, knowledge, bonds, rule and doctrine statuses, enforcement and resistance records, institutional states, story times, directionality, disclosure horizons, lanes and counterexamples, and audit every claim against the minor-protection gate. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
