---
title: "Misumisou — harm, response and page form"
series: misumisou
artifact_id: MSMS_HARM_RESPONSE_AND_PAGE_FORM_LEDGER
artifact_type: harm_response_and_visual_form_ledger
generation: MSMS-G1
version: "1.0"
status: canonical
authority_scope: "Harm, response, causal-link, attribution, place/time, page-form, rendering-register, lettering and pattern schemas; zero observations"
source_boundary: "Japanese complete-edition (完全版) volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/misumisou/MSMS_HARM_RESPONSE_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Harm, response and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Content note and genre verified | NONE | Commissioning expectation only |
| Harm records | 0 | No act of harm recorded |
| Response records | 0 | No peer, family or institutional response recorded |
| Causal-link records | 0 | No escalation, retaliation or concealment link recorded |
| Attribution records | 0 | No blame or justification recorded |
| Place/time records | 0 | No location or chronology finding |
| Page layout, reading order and colour verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Motif or imagery patterns | 0 | Recurrence unassessed |
| Earlier edition, adaptation, summary or real-case comparison | OUT_OF_SCOPE | No external event, judgment or edition-variant claim |

This ledger keeps linked kinds of evidence retrievable together: what harm people do to one another, how others respond, what links participants and the pages draw between events, who is held responsible by whom, where and when it happens, and the page devices that show or withhold it. Full reading or study prose owns the explanation; a row cannot make a cause, a culpability or a pattern true by naming it. If the first-volume review finds that harm and its responses are not a recurring dimension, those schemas hold only what actually occurs, the decision is recorded in the history table, and the ledger continues as a place/time and page-form ledger.

**Content rule for every row.** A harm record carries a category and at most one non-graphic sentence of description; the locator carries the rest. No row describes injuries, bodily detail, methods or the mechanics of violence, reproduces abusive dialogue beyond a brief glossed excerpt, or uses sexualized terms. Ages and minor status come from the person ledger's identity records, as the source states them. Raw page images never enter Git. These rules come from the method's [content-handling section](MSMS_ANALYTICAL_METHOD.md#content-handling-harm-involving-minors) and are audited at every unit.

## Record schemas

| Record / key | Required fields |
|---|---|
| Harm event `MSMS-H-nnnn` | Category (verbal abuse, exclusion, damage to property, threat, physical assault, coercion, sexual violence, killing, self-harm, other); one non-graphic sentence; actors, targets and others present as named people or handles with stated membership; minor status of participants as stated; witness/image locator and horizon; depiction mode (SHOWN/PARTLY_SHOWN/ELIDED/AFTERMATH_ONLY/REPORTED/HEIGHTENED) with form record link; stated motive and by whom; shown consequence; who later learns of it, when and how (knowledge record links); evidence label and confidence; related response, causal-link, attribution and claim IDs |
| Response `MSMS-RS-nnnn` | Responder (peer, family member, teacher, school, police, other community member) as named person or handle; the harm or situation responded to; responder's knowledge basis and opportunity as shown; action or inaction; reason given and by whom; consequence; evidence label and confidence; locators; related claims. Inaction is recorded only where knowledge and opportunity are shown |
| Causal link `MSMS-CC-nnnn` | Linked harm, response, decision or disclosure records in order; proposed relation (provocation, retaliation, escalation, concealment, cover-up, deterrence, other); basis (STATED by named participant with knowledge and motive / SHOWN / INFERRED by analyst); strongest rival account; status (OPEN/SUPPORTED/CONTESTED/CONTRADICTED); related claims |
| Attribution `MSMS-RA-nnnn` | Who holds whom responsible, guilty, justified or forgiven, for which recorded act; channel (speech, thought, document, caption, narration); horizon; whether the pages' own framing supports, complicates or leaves it open, with locators; analyst EVALUATION kept in a separate labeled field, never merged with a character's judgment |
| Place/time `MSMS-PT-nnnn` | Place as shown or named; who is present; time markers, season, elapsed time and their source layer; flashback or present; sequence uncertainty; related harm, response and person records |
| Page/sequence form `MSMS-F-nnnn` | Witness/image/panels or spread; literal description at the minimal level the content rules allow; structural feature (panel shape and count, page turn, spread, cut-away, silent panel, reaction close-up, repeated composition, landscape or establishing panel, darkened or abstract ground, colour page); depiction mode where harm is involved; proposed effect and evidence label; confidence; rival account; related harm/person/claim IDs; full reading anchor |
| Rendering register `MSMS-R-nnnn` | Exact locator; register (ordinary, heightened, distorted, dread or abstract, simplified comic); literal description first, non-graphic; proposed framing effect; whether the register breaks the work's own convention; no literal-event or diagnostic inference by default |
| Lettering `MSMS-L-nnnn` | Exact region; source-language form, ruby and quote status; class (speech, thought, caption, document, note, sign, title, sound or state effect); attribution as supported; minimal excerpt and gloss; channel limits |
| Pattern `MSMS-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting and remembered outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. Sound and state effects can describe manner or atmosphere rather than audible events. Heightened or dread rendering is described first; any psychological, symbolic or moral meaning remains inference until recurrence or clear dramatic alignment supports it.

## Channel and update rules

Every claim separates what the page shows, what a speaker, document or caption asserts and what the analyst infers. A participant's account of a motive or a cause is that participant's claim; it becomes SHOWN only when the pages show it. Victim and perpetrator are relations to particular recorded acts; no person is typed by either role for the whole work. A group handle is resolved into named participants as soon as the pages allow, keeping the handle as a disclosure history. Patterns start only after recurrence; a familiar genre device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether an outside summary, an adaptation, genre expectation or a real case has shaped any harm, causal-link, attribution or form claim; reread knowledge, harm, response and attribution records at their own horizons; audit every row against the content rule; and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MSMS-HA-001 | No pages, panels, lettering or ruby inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| MSMS-HA-002 | Content note, genre and recurrence of harm unverified | NOT_ASSESSED | First-volume review confirms, revises or retires the harm, response, causal-link and attribution schemas |
| MSMS-HA-003 | Layout, facing pages and colour of the digital edition unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim |
| MSMS-HA-004 | Complete-edition additions unclassified | NOT_ASSESSED | Classify and horizon-place before any record rests on them |
| MSMS-HA-005 | Earlier editions, adaptations, summaries and real cases not admitted | SOURCE_SCOPE_LIMIT | No external event, judgment or edition-variant claim; any expansion separately governed |
| MSMS-HA-006 | Content-handling rules apply to every row | STANDING | Audited at each unit, checkpoint and release; tightened, never loosened, without an owner-approved amendment |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MSMS-HH-001 | 2026-12-11 | Initialized harm, response, causal-link, attribution, place/time, page-form, rendering-register, lettering and pattern schemas | No harm, response or form finding |
