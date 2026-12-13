---
title: "The Color of the End — world state, mission and page form"
series: the-color-of-the-end
artifact_id: TCOE_WORLD_MISSION_AND_PAGE_FORM_LEDGER
artifact_type: world_state_and_visual_form_ledger
generation: TCOE-G1
version: "1.0"
status: canonical
authority_scope: "World-state, undertaking, place/route, disclosure, page-form, tone, rendering-register, lettering and pattern schemas; zero observations"
source_boundary: "Japanese volumes 01-05 metadata verified; no narrative admission or inspection"
canonical_home: series/the-color-of-the-end/TCOE_WORLD_MISSION_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# World state, mission and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Post-apocalyptic premise, mission and genre verified | NONE | Expectation from the titles only |
| Referent of ウスズミ established | NONE | Open question; the ordinary word 薄墨 is not evidence |
| World-state records | 0 | No claimed or demonstrated condition recorded |
| Undertaking records | 0 | No task, mission or journey recorded |
| Place/route records | 0 | No location, route or chronology finding |
| Disclosure records | 0 | No reveal or clue recorded |
| Page layout, reading order, colour and tonal render verified | NONE | Edition- and render-specific; unverified |
| Inspected form or tone instances | 0 | No formal findings |
| Motif or imagery patterns | 0 | Recurrence unassessed |
| Genre, English edition, adaptation or summary comparison | OUT_OF_SCOPE | No external history, rule, event or edition-variant claim |

This ledger keeps four linked kinds of evidence retrievable together: what the world is claimed or shown to be and how it came to be so, what undertaking the people pursue and how it changes, where they are and how they move, and the page devices (including landscape composition, figure scale and tone) that carry each disclosure. Full reading or study prose owns the explanation; a row cannot make a condition, an undertaking, a clue or a pattern true by naming it. If the first-volume review finds no world-altering condition or no undertaking, those schemas stay empty, the decision is recorded in the history table, and the ledger continues as a disclosure, place and page-form ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| World state `TCOE-W-nnnn` | Proposition about the world's condition, its history, a phenomenon, technology, ecology, hazard or practice; source layer (CLAIMED by named speaker or document with knowledge and motive / DEMONSTRATED / INFERRED / LABEL_ONLY); scope (this place / region / world-wide as claimed or shown) and conditions; supporting locators; demonstrations and apparent exceptions; who in-world believes it; strongest alternative; status (OPEN/SUPPORTED/CONTESTED/CONTRADICTED); related knowledge events and claims |
| Undertaking `TCOE-M-nnnn` | Objective as stated; who assigns it and who undertakes it; stated purpose and claimed authority, each with source layer; what the undertaker knows and does not know about it; conditions, constraints and resources; progress events with locators; revisions of purpose or understanding, refusal, abandonment or completion; strongest alternative account of what it is for; related person, knowledge, place/route and claim records |
| Place/route `TCOE-PT-nnnn` | Place as shown or named; how it is reached or left and by what means, as shown or claimed; distance, time markers and elapsed time with their source layer; material conditions bearing on choices (shelter, supplies, damage, hazard); flashback or present; sequence uncertainty; related whereabouts, world-state and undertaking records |
| Disclosure `TCOE-D-nnnn` | What is disclosed; to whom (named character, reader only, both); channel (dialogue, document or record, flashback, demonstration, landscape reveal, page turn, withheld then shown figure, caption, apparatus); first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; affected knowledge, whereabouts, world-state, undertaking and claim records |
| Page/sequence form `TCOE-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, page turn, spread, establishing or landscape panel, figure scale against surroundings, empty or silent panel, withheld or partly shown figure, cut-away, reaction close-up, repeated composition, colour page); proposed effect and evidence label; confidence; rival account; related disclosure/person/world/claim IDs; full reading anchor |
| Tone `TCOE-T-nnnn` | Exact locator; tonal treatment (ink density, screentone, wash, black fill, white space, grey range); render verification state for the image used; literal description first; proposed effect; whether the treatment breaks the work's own convention; any page-supported link to ウスズミ or the world's condition, or NONE; rival account |
| Rendering register `TCOE-R-nnnn` | Exact locator; register (ordinary, heightened, distorted, abstract or symbolic, simplified comic); literal description first; proposed framing effect; whether the register breaks the work's own convention; no literal-event, world-state or diagnostic inference by default |
| Lettering `TCOE-L-nnnn` | Exact region; source-language form, script choice where marked, ruby and quote status; class (speech, thought, caption, document or record, sign, title, sound or state effect); attribution as supported; distinctive script or balloon for a speaker; minimal excerpt and gloss; channel limits |
| Pattern `TCOE-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting and remembered outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it; a katakana spelling where kanji would be ordinary is recorded as a script choice before any meaning is proposed. Sound and state effects can describe manner or atmosphere rather than audible events. Heightened rendering and tone are described first; any psychological, symbolic or world-state meaning remains inference until recurrence or clear dramatic alignment supports it.

## Channel and update rules

Every claim separates what the page shows, what a speaker, document or caption asserts and what the analyst infers. An account of the world's past given by one character or one record is that source's account; it becomes DEMONSTRATED only where the pages show it, and general only when demonstrations and checked exceptions support it. A ruin, an empty place or a hazard shown in one location supports a claim about that location; a world-wide condition needs its own support. LABEL_ONLY records an in-world word for the end, the world's condition or ウスズミ without implying any referent or mechanism. An undertaking's stated purpose stays the assigner's or undertaker's account until the pages support it. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure; otherwise it is RETROSPECTIVE. Patterns start only after recurrence; a familiar genre device, such as the lone traveller in a ruined landscape, may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form and tone claims until mapped. At each checkpoint, test whether genre convention, the titles' connotations or an outside summary has shaped any world-state, undertaking, disclosure, form or tone claim, reread world-state, undertaking and disclosure records at their own horizons, and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| TCOE-WA-001 | No pages, panels, tone, lettering, script or ruby inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| TCOE-WA-002 | Post-apocalyptic premise, any mission, world-state rules and genre unverified | NOT_ASSESSED | First-volume review confirms, revises or retires the world-state, undertaking and place/route schemas |
| TCOE-WA-003 | Referent of ウスズミ unknown | OPEN_QUESTION | Established from inspected pages only, or recorded UNRESOLVED_AT_BOUNDARY |
| TCOE-WA-004 | Layout, facing pages, colour and grey-value render of the digital edition unverified | NOT_ASSESSED | Verify before any spread, page-turn, colour or tone claim |
| TCOE-WA-005 | Genre convention, English edition, adaptations and summaries not admitted | SOURCE_SCOPE_LIMIT | No external history, rule, event or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| TCOE-WH-001 | 2026-12-11 | Initialized world-state, undertaking, place/route, disclosure, page-form, tone, rendering-register, lettering and pattern schemas | No world, undertaking, disclosure, form or tone finding |
