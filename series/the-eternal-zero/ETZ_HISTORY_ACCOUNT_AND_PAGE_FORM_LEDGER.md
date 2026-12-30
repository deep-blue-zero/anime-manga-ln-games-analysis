---
title: "The Eternal Zero — depicted history, accounts and page form"
series: the-eternal-zero
artifact_id: ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_LEDGER
artifact_type: historical_context_and_visual_form_ledger
generation: ETZ-G1
version: "1.1"
status: canonical
authority_scope: "Depicted-history, outside-context, time-layer, account, action, framing, disclosure, page-form, rendering-register, lettering and pattern schemas; zero observations"
source_boundary: "Japanese manga volumes 01-05 metadata verified; no narrative admission or inspection"
canonical_home: series/the-eternal-zero/ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Depicted history, accounts and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Pacific War setting, naval aviation and time-layer structure verified | NONE | Expectation from outside knowledge only |
| Referent of 0 established | NONE | Open question; the outside association with the Type 0 carrier fighter is not evidence |
| Depicted-history records | 0 | No war, campaign, date, place, unit, equipment or real person recorded |
| Outside-context notes | 0 | No outside historical knowledge used |
| Time-layer records | 0 | No layer, frame or date finding |
| Account records | 0 | No account of the past recorded |
| Action records | 0 | No combat, flight, training or operation recorded |
| Framing records | 0 | No finding about how the work presents war, death, duty, the state or memory |
| Disclosure records | 0 | No reveal or clue recorded |
| Page layout, reading order and colour verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Motif or imagery patterns | 0 | Recurrence unassessed |
| Historical accuracy | OUT_OF_SCOPE | No accuracy finding is ever made |
| Novel, film, reception or summary comparison | OUT_OF_SCOPE | No external event, line, motive, outcome or stance claim |

This ledger keeps linked kinds of evidence retrievable together: what history the pages name and show and through which channel; which time layer a scene belongs to and who tells it; what accounts of the past characters give and how they agree or differ; what combat, flight and operations the pages show; how the work frames war, death, duty, the state and memory; and the page devices that carry each depiction and disclosure. Full reading or study prose owns the explanation; a row cannot make an event, an account, a stance or a pattern true by naming it. If the first-volume review finds a single time layer or no account structure, those schemas stay sparse, the decision is recorded in the history table, and the ledger continues with the rest.

## Historical-context boundary

Named history is page evidence of what the work depicts. A depicted-history record states what the page names or shows and the channel that carries it; it never states whether the depiction is historically accurate, and no field exists for that. General historical knowledge an analyst used to frame a question is recorded as an outside-context note, linked to the question it framed, and is never cited as support for a claim. A real person named on the page is recorded as the work's figure. Where the pages themselves dispute an official or received account, that dispute is an in-world account conflict, recorded as such.

## Record schemas

| Record / key | Required fields |
|---|---|
| Depicted history `ETZ-H-nnnn` | What the page names or shows (war, campaign, battle, date, place, unit, ship, aircraft or other equipment, institution, policy, real person); channel (caption, dialogue, account, letter or document, map or diagram, apparatus, image only); time layer; first locator and horizon; who in-world asserts it and with what knowledge; LABEL_ONLY where a name is applied without the page establishing what it refers to; related account, action, framing and claim records. No accuracy field |
| Outside context `ETZ-OC-nnnn` | The general historical or other outside knowledge used; why it was used; the question it framed (question ID); the analyst who supplied it; statement that it supports no claim. Never cited as evidence |
| Time layer `ETZ-TL-nnnn` | Exact locator range; depicted time and its markers with source layer (caption date, dialogue, document, inferred); telling time or frame where one exists; teller if recalled; device that marks the shift (caption, border, tone, gutter, page turn); ambiguity; related account records |
| Account `ETZ-A-nnnn` | Teller; recipient; time layer of the telling and of the events told; what is recounted; teller's basis (WITNESSED, HEARD, DOCUMENT, INFERRED, UNSTATED); stated and possible motives; what the page shows of the events (SHOWN_AS_TOLD, SHOWN_DIFFERENTLY, REPORTED_ONLY); omissions marked by the page; agreement or conflict with other accounts (IDs), preserved unharmonized; locators; related person, knowledge, vital-status and claim records |
| Action `ETZ-X-nnnn` | Who, in which unit, aircraft or vessel as named; orders and who gave them, as shown or told; what the page shows of manoeuvre, risk, injury and outcome; outcome SHOWN or REPORTED_BY; technical or tactical claims with their speaker, as depiction only; time layer; locators; related person, vital-status, page-form and framing records |
| Framing `ETZ-FR-nnnn` | Exact locators, time layer and horizon; actor or group as the page names it (person, unit, institution, civilians, family, opposing force); the act, claim or subject framed (a death, an order, a refusal, survival, duty, the state, the military, opposing forces, memory, or another in the page's own term); channel (character speech or thought with the holder named, narration or caption, apparatus, page form); consequence shown or reported and who bears it, including civilians, families and people on any side; the proposed framing, stated descriptively; rival readings; contrary evidence and counterexamples, with anything the inspected pages leave unshown stated only as an absence in those pages; confidence or UNRESOLVED; whether the record concerns a character's view, the narration's presentation or a candidate work-level pattern; related person, action, account, vital-status and claim records; analyst EVALUATION, if any, in its own field and never merged with description |
| Disclosure `ETZ-D-nnnn` | What is disclosed; to whom (named character, reader only, both); channel (dialogue, account, letter or document, flashback, demonstration, page turn, caption, apparatus); first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; affected knowledge, vital-status, account and claim records |
| Page/sequence form `ETZ-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, page turn, spread, establishing panel, aircraft or cockpit framing, motion rendering, figure scale against machines and sky, empty or silent panel, cut-away, reaction close-up, in-panel document or photograph, time-layer marker, colour page); proposed effect and evidence label; confidence; rival account; related disclosure/person/action/framing/claim IDs; full reading anchor |
| Rendering register `ETZ-R-nnnn` | Exact locator; register (ordinary, detailed mechanical, heightened, symbolic or dreamlike, simplified); literal description first; proposed framing effect; whether the register breaks the work's own convention; no literal-event, accuracy, endorsement or diagnostic inference by default |
| Lettering `ETZ-L-nnnn` | Exact region; source-language form, script, ruby and quote status; class (speech, thought, caption, letter, diary, order, report, sign, printed matter, title, sound or state effect); attribution as supported; date or place stated in the lettering; minimal excerpt and gloss; channel limits |
| Pattern `ETZ-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting, remembered lines from the novel or the film and remembered outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. Military and period terms are recorded in source form with a labelled, descriptive gloss; an evaluative English label does not replace the work's word. Sound effects can describe manner or atmosphere rather than audible events. Heightened rendering and detailed mechanical drawing are described first; any psychological, symbolic, technical or political meaning remains inference until recurrence or clear dramatic alignment supports it.

## Channel and update rules

Every claim separates what the page shows, what a speaker, teller, document or caption asserts and what the analyst infers. An account of the past is its teller's; it becomes SHOWN only where the page shows the events independently of the telling, and a scene drawn inside a telling remains the teller's version unless the page marks it otherwise. Conflicting accounts stay side by side with their tellers and horizons. A framing record states whose view it is; a work-level stance claim needs a pattern across channels, its counterexamples and its strongest rival. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure and without outside knowledge of the outcome; otherwise it is RETROSPECTIVE. Patterns start only after recurrence; a familiar war-story device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness invalidates unverified form claims until mapped. At each checkpoint, test whether the novel, the film, general history, reception or an outside summary has shaped any depicted-history, account, action, framing, disclosure or form claim; confirm that no accuracy judgment has entered and that outside-context notes remain labelled and non-evidential; reread time-layer, account and disclosure records at their own horizons; and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ETZ-HA-001 | No pages, panels, lettering, script or ruby inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| ETZ-HA-002 | Setting, time layers, account structure and depicted operations unverified | NOT_ASSESSED | First-volume review confirms, revises or simplifies the time-layer, account and action schemas |
| ETZ-HA-003 | Referent of 0 unknown | OPEN_QUESTION | Established from inspected pages only, or recorded UNRESOLVED_AT_BOUNDARY |
| ETZ-HA-004 | Layout, facing pages and colour of the digital edition unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim |
| ETZ-HA-005 | Historical accuracy | OUT_OF_SCOPE | Never assessed inside the project |
| ETZ-HA-006 | Novel, film, general history, reception and summaries not admitted | SOURCE_SCOPE_LIMIT | No external event, line, motive, outcome, stance or correction; a novel lane would be separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ETZ-HH-001 | 2026-12-11 | Initialized depicted-history, outside-context, time-layer, account, action, framing, disclosure, page-form, rendering-register, lettering and pattern schemas | No history, account, action, framing, disclosure or form finding |
| ETZ-HH-002 | 2026-12-30 | Extended the framing schema with locators, horizon, actor, consequence, bearer, contrary evidence and confidence after the independent foundation review | Schema only; no finding |
