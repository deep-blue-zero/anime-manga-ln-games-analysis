---
title: "Even If You Don't Do It — viewpoint, monologue and page form"
series: even-if-you-dont-do-it
artifact_id: EYDD_VIEWPOINT_AND_PAGE_FORM_LEDGER
artifact_type: visual_form_ledger
generation: EYDD-G1
version: "1.0"
status: canonical
authority_scope: "Viewpoint, monologue, diegetic-message, page-form and rendering-register schemas; zero observations"
source_boundary: "Japanese volumes 01-14 and Another Story volume 15 metadata verified; no narrative admission or inspection"
canonical_home: series/even-if-you-dont-do-it/EYDD_VIEWPOINT_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Viewpoint, monologue and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Addressed or alternating-viewpoint frame verified | NONE | Expectation from the title only |
| Page layout, reading order and colour verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Viewpoint, monologue and message records | 0 | No viewpoint, monologue or message findings |
| Motif or imagery patterns | 0 | Recurrence unassessed |
| Another Story form comparison | NOT_ASSESSED | Lane-separated until the continuity-placement gate |
| Adaptation or other-edition comparison | OUT_OF_SCOPE | No adaptation or edition-variant claim |

This ledger preserves viewpoint, interior monologue, diegetic messages, page composition and rendering-register evidence. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. If inspection shows no addressed or alternating frame, the viewpoint schema records single or unmarked viewpoint and the decision is recorded in the history table. Every record carries a lane field (MAIN or AS).

## Record schemas

| Record / key | Required fields |
|---|---|
| Viewpoint segment `EYDD-VP-nnnn` | Lane; witness/image range; whose viewpoint and how marked (monologue caption, point-of-view framing, chapter heading, other, UNMARKED); whether the same event is shown elsewhere from another person's side and the linked segment; what the viewpoint withholds; confidence; rival account; related person/edge/knowledge/claim IDs |
| Monologue/caption `EYDD-M-nnnn` | Exact region; attribution and confidence; placement (inside balloon, floating, boxed, over image); interior thought versus narration versus addressed monologue; addressee if any; relation to shown action and to the same person's spoken position; rival attribution |
| Diegetic message `EYDD-MSG-nnnn` | Exact region; channel (phone message, call screen, letter, note, other); writer and addressee as supported; shown status (drafted, sent, unsent, delivered, read, deleted, UNKNOWN); who on the page sees it, including a finder who is not the addressee; what the text asserts versus what the pages show; quote status; minimal excerpt and gloss; related knowledge events and claims |
| Page/sequence form `EYDD-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, borderless or bleeding panel, reaction close-up, silent panel, averted gaze, empty space, repeated composition, parallel scene, page turn, colour page); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Rendering register `EYDD-R-nnnn` | Exact locator; register (ordinary, heightened, darkened ground, tears or sweat effects, simplified comic, abstract); literal description first; proposed framing effect; whether the register breaks the page's own convention; no literal-event or diagnostic inference by default |
| Lettering `EYDD-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, message, caption, title, diegetic writing, sound or state effect); attribution as supported; minimal excerpt and gloss; channel limits |
| Pattern `EYDD-FP-nnnn` | Proposed relation; lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, small on-screen text read with low confidence, and remembered adaptation lines are not exact verification. Sound and state effects can describe manner or atmosphere rather than audible events. Heightened rendering is described first; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it. Intimate scenes are described at the minimum non-explicit level the form claim needs.

## Channel and update rules

Every claim separates what the page shows, what a monologue, message or speaker asserts and what the analyst infers. A monologue is its thinker's account and a message is its writer's account; neither is omniscient narration, and a message does not establish its addressee's knowledge unless the pages show it read. When the pages show one event from two people's sides, both segments are kept and compared; neither becomes the pages' verdict. Patterns start only after recurrence; a familiar drama convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether adaptation memory or general genre expectation has shaped any form, viewpoint, monologue or message claim and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| EYDD-FA-001 | No pages, panels, lettering or messages inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| EYDD-FA-002 | Presence and marking of an addressed or alternating-viewpoint frame unverified | NOT_ASSESSED | First inspection confirms, revises or retires the viewpoint schema's expected use |
| EYDD-FA-003 | Layout, facing pages and colour of the digital edition unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim |
| EYDD-FA-004 | Another Story form relationship to the main lane unassessed | NOT_ASSESSED | Compared only after the continuity-placement gate |
| EYDD-FA-005 | Adaptation and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| EYDD-FH-001 | 2026-12-11 | Initialized viewpoint, monologue, diegetic-message, page-form, rendering-register, lettering and pattern schemas | No form, viewpoint, monologue or message finding |
