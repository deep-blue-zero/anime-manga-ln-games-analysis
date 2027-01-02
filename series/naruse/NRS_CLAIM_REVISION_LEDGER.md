---
title: "Naruse — claims and revisions"
series: naruse
artifact_id: NRS_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: NRS-G1
version: "1.0"
status: canonical
authority_scope: "Claim, disclosure, story-placement, question and forecast history schemas and controls; no literary conclusion"
source_boundary: "Japanese prose-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/naruse/NRS_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 0 / 0 / 0 |
| Disclosure records | 0 |
| Story-placement records | 0; component-story placement NOT_ASSESSED |
| Admitted source horizon | NONE |
| Title-derived expectations confirmed / revised | 0 / 0 |
| Adaptation, translation, review, publicity or other-edition claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | volume/component_story/scene/horizon | narrator_or_focalizer | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use NRS-C0001 onward; domains CHARACTER, KNOWLEDGE, DISCLOSURE, RELATIONSHIP, OBSERVER, UNDERTAKING, PLACE, COMMUNITY, CHRONOLOGY, PLACEMENT, ADDRESS, REGISTER, NARRATION, TEXT_FORM, PARATEXT, EDITION, CONTEXT, ETHICS. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED.

An OBSERVER claim states how a named observer perceives or interprets another person, and names the observer-account records it rests on; it is a claim about the observer's account, not about the person observed. A CHARACTER claim about someone seen mainly through others cites shown conduct or self-report, or independent observer accounts whose independence has been checked; an observer's interpretation alone cannot support it. An UNDERTAKING claim names its undertaking and step records and keeps the declaration's register with its competing readings. A PLACE, COMMUNITY or CHRONOLOGY claim rests on text-established records; a CONTEXT claim that rests on knowledge of real places, businesses, public figures or dated events, on reviews or publicity, or on conventions of linked stories or comic fiction names that external basis and cannot by itself support a CHARACTER, KNOWLEDGE, RELATIONSHIP, UNDERTAKING, PLACE, COMMUNITY, CHRONOLOGY or ETHICS claim about the story. An EDITION claim names the witness and its edition class. An ETHICS claim, or any claim touching illness, death, family conflict or privacy, gives the minimum description that supports it, records ages only as the text states them, and states its strongest alternative. No claim rests on a title's wording alone; a title may open a question.

Disclosure: `disclosure_id | volume/component_story/horizon | fact_disclosed | event_time_it_concerns | disclosing_channel (narration/retrospect/dialogue/self_report/report/written_or_broadcast_text/rumour/inferred) | discloser | who_learns_in_story | earlier_claims_affected | REVEALED_NOT_NEW or NEW_EVENT | locators`. A disclosure about the past, including a later story's account of an event an earlier story told, appends revisions to affected claims at the new horizon; it never rewrites what an earlier story established at its own horizon and is never treated as development.

Story placement: `placement_id | date | component_story | evidence (printed order, story-time anchors, narration, references to earlier stories) | position_in_story_chronology | narrator_and_focalizer | place | relation_to_earlier_stories (CONTINUES/OVERLAPS/RETELLS_FROM_ANOTHER_POSITION/PRECEDES/STANDS_APART/UNRESOLVED) | claims that may be affected | strongest_alternative | reviewer | status (PROPOSED/ACCEPTED/REJECTED/OPEN) | prior_record`. Until an ACCEPTED record exists, a component story's events do not join cumulative chronology and person states beyond its own horizon.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. The titles' wording (who 成瀬 is, what 天下, a believed-in path or 都 refers to), conflicting chronology anchors, and accounts of the same event that differ open questions rather than an analyst's repair.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A character's declared aim is a belief or intention inside the story, recorded in the undertaking ledger; it is never an analyst prediction, and its fulfilment or failure does not score one. A forecast reaching past volume 03 stays NO_DIAGNOSTIC_OPPORTUNITY until a later witness is separately acquired and admitted. A forecast made by an analyst who already knows the outcome from reviews, publicity, any adaptation or general knowledge of the books is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. Because the books are widely reviewed, the prior-exposure field is mandatory and is checked before any prediction is credited as prospective.

No literary rows exist.

## Safeguards

A narration, regional-speech or paratext inference names the witness and links the form records plus the full argument. A focalized detail is its focalizer's perception; an observer's interpretation is the observer's account; a reputation is a community's account; a declaration is not an outcome; comic presentation is not a verdict; keep alternatives. Reviews, publicity, any adaptation, tourism material, the titles' wording and real-world knowledge of the setting cannot silently enter claims, and a moral verdict is never a claim's warrant.

Append material changes with the accepted unit, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names and readings, address terms, knowledge, observer accounts, undertakings, places, chronology anchors, story placements, directionality, disclosure horizons and counterexamples. A changed central premise, such as a narrator scheme or story chronology that differs from the expectation, triggers review of dependent arguments, while earlier freezes keep their historical scope.
