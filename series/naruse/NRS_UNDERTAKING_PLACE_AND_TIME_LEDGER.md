---
title: "Naruse — undertakings, place and time"
series: naruse
artifact_id: NRS_UNDERTAKING_PLACE_AND_TIME_LEDGER
artifact_type: longitudinal_ledger
generation: NRS-G1
version: "1.0"
status: canonical
authority_scope: "Undertaking, undertaking-step, place, local-institution, chronology-anchor and pattern schemas; zero records"
source_boundary: "Japanese prose-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/naruse/NRS_UNDERTAKING_PLACE_AND_TIME_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Undertakings, place and time

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Undertakings / steps identified | 0 / 0 | Each title frames 成瀬 as going after something; that is paratext, not a finding |
| Places / local institutions recorded | 0 / 0 | Setting in and around 大津 on 琵琶湖 is a general-knowledge expectation only |
| Chronology anchors | 0 | No story-time finding; whether stories are tied to named real events is unverified |
| Move to a capital | NOT_ASSESSED | 都 in the third title is a title word; no place finding |
| Real-world context notes | 0 | The analyst's knowledge of real places and events is CONTEXT only |
| Reviews, publicity and tourism material | OUT_OF_SCOPE | Never evidence of an aim, place, date or event |

This ledger preserves declared aims and how they are pursued, the places and local institutions the stories name and describe, and the anchors that fix each story's time, so that undertakings, movement and elapsed time can be checked across stories and volumes. Full reading or study prose owns the explanation of motive and consequence; a row cannot make an aim, a place description or a date true by recording it. Every record carries a witness, a component-story value and the narrator or focalizer through whom it arrives. If inspection shows no recurring undertakings, the undertaking schemas stay empty, the decision is recorded in the history table and the ledger continues as a place and chronology ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| Undertaking `NRS-U-nnnn` | Declarer (person key); addressees and audience; declaration as worded (source form, quote status and gloss); register (earnest, deadpan, hyperbolic, joking, ambiguous), with competing readings where the text leaves it open; stated reason, or NONE_STATED; stated scale and time frame; means chosen; people recruited, affected or opposed; first locator and component story; narrator or focalizer; how observers respond (linked observer-account IDs); outcome as the text establishes it (ACHIEVED / REVISED / ABANDONED / FAILED / ONGOING / UNRESOLVED), with the actions, constraints and other people that produced it; later mentions in other stories; linked claims |
| Undertaking step `NRS-UP-nnnn` | Undertaking ID; locator and component story; step (preparation, attempt, recruitment, setback, revision, public act, completion, abandonment, restatement); who acts; what happens; who witnesses it; obstacles and help; change in the aim, if any; evidence layer (depicted, narrated summary, report, self-report); linked person, place and claim IDs |
| Place `NRS-PL-nnnn` | Name as the text gives it (source form with ruby); kind (region, city, district, lake or landscape feature, street, home, school, shop, station, venue, public facility, other); what the text establishes about it (description, use, history, opening, closing, change), each with locator; who frequents or is tied to it; first locator and disclosure story; status (TEXT_ESTABLISHED / MENTIONED / ACCOUNT_BY_CHARACTER); whether it is named as a real place; the analyst's real-world knowledge of it, if used, labeled CONTEXT with its basis and never merged into the text-established fields; linked claims |
| Local institution and event `NRS-LE-nnnn` | Subject as the text names it (school, club, shop or business, company, festival, competition, broadcast or media outlet, neighbourhood or civic body, public figure, custom, other); what the text establishes it is and does; people involved; dates or timing as the text gives them; formal rule versus what characters say, custom, rumour and assumption; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / PUBLIC_REPORT_IN_TEXT / RUMOUR / AMBIGUOUS); real-world counterpart noted only as CONTEXT; where the text names a real entity, the record describes the text's depiction, not the entity; linked claims |
| Chronology anchor `NRS-CT-nnnn` | Component story; anchor (calendar date, year, season, day, time of day, age, school year or stage, elapsed interval, named public event); source form; how established (narration, dialogue, embedded text, inference); scope (scene, story, volume); the real-world date of a named event, if noted, labeled CONTEXT beside the text's anchor; conflicts with other anchors; locators |
| Pattern `NRS-PP-nnnn` | Proposed recurring relation (a habit of declaring aims, a recurring kind of undertaking, a recurring place or route, a recurring rhythm of time between stories); witness and story scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A declaration's wording is load-bearing only when EXACT_VERIFIED. Whether a declaration was meant seriously, whether an undertaking was wise, and whether an outcome was deserved are EVALUATION and stay labeled as such; success and failure are tied to causes, not read as verdicts on the person.

## Channel and update rules

Every record separates what the text establishes, what a narrator or character asserts and what the analyst infers or knows from outside. An undertaking known only through a report or a reputation is recorded with that channel and is not treated as depicted pursuit. A place described by one narrator is that narrator's description; a change to a place is recorded at the story and horizon where the text shows or states it. Story time comes from the text's anchors; a story's position in its volume is not an anchor, and a named real-world event fixes story time only as the text names it. Knowledge of the real places, businesses, institutions, public figures and dated events the text may name, and of reviews, publicity or tourism material, is CONTEXT and cannot establish an aim, a place fact, a date or an event. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether the titles' wording, real-world knowledge of the setting, reviews or publicity have shaped any undertaking, place or chronology record and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| NRS-UPA-001 | No undertaking, place or time passage inspected | NOT_INSPECTED | Actual inspected text with ruby preserved |
| NRS-UPA-002 | Undertakings are a title-derived expectation | NOT_ASSESSED | First-volume review confirms, narrows or retires the undertaking schemas' expected use |
| NRS-UPA-003 | Setting and real named places are general-knowledge expectations | NOT_ASSESSED | Place records only from inspected text; real-world knowledge labeled CONTEXT |
| NRS-UPA-004 | Story time, ages and elapsed time across stories and volumes unknown | NOT_ASSESSED | Chronology anchors per story; conflicts open questions rather than repairs |
| NRS-UPA-005 | The third title's 都 may suggest a change of place | NOT_ASSESSED | A move is recorded only from the text of volume 03; no place is inferred from the title |

| History ID | Date | Operation | Result |
|---|---|---|---|
| NRS-UPH-001 | 2027-01-02 | Initialized undertaking, undertaking-step, place, local-institution-and-event, chronology-anchor and pattern schemas | No undertaking, place or chronology finding |
