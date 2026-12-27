---
title: "Dear Brother — letters, monologue and page form"
series: dear-brother
artifact_id: DRBR_LETTER_AND_PAGE_FORM_LEDGER
artifact_type: visual_form_ledger
generation: DRBR-G1
version: "1.0"
status: canonical
authority_scope: "Addressed-text, monologue, page-form and rendering-register schemas; zero observations"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/dear-brother/DRBR_LETTER_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Letters, monologue and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Addressed or letter frame verified | NONE | Expectation from the title only |
| Page layout, reading order and colour verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Addressed-text and monologue records | 0 | No letter or monologue findings |
| Motif or decorative-imagery patterns | 0 | Recurrence unassessed |
| Anime or other-edition comparison | OUT_OF_SCOPE | No adaptation or edition-variant claim |

This ledger preserves addressed narration, floating monologue, page composition and rendering-register evidence. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. If inspection shows no addressed frame, the addressed-text schema stays empty and the decision is recorded in the history table.

## Record schemas

| Record / key | Required fields |
|---|---|
| Page/sequence form `DRBR-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, borderless or bleeding panel, figure inset, montage, reaction close-up, silent panel, repeated composition, page turn, colour page); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Addressed text `DRBR-LT-nnnn` | Exact region; channel (letter, diary, addressed monologue, card, note); writer and addressee as supported; shown status (written, sent, unsent, received, read, UNKNOWN); who on the page knows the content; what the text asserts versus what the pages show; quote status; minimal excerpt and gloss; related knowledge events and claims |
| Monologue/caption `DRBR-M-nnnn` | Exact region; attribution and confidence; placement (inside balloon, floating, boxed, over image); interior thought versus narration versus letter voice; addressee if any; relation to shown action; rival attribution |
| Rendering register `DRBR-R-nnnn` | Exact locator; register (ordinary, heightened, decorative background, floral or sparkle field, darkened ground, simplified comic, abstract); literal description first; proposed framing effect; whether the register breaks the page's own convention; no literal-event or diagnostic inference by default |
| Lettering `DRBR-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, letter, caption, title, diegetic writing, sound or state effect); attribution as supported; minimal excerpt and gloss; channel limits |
| Pattern `DRBR-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, handwritten text read with low confidence, and remembered anime lines are not exact verification. Sound and state effects can describe manner or atmosphere rather than audible events. Decorative or heightened rendering is described first; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it.

## Channel and update rules

Every claim separates what the page shows, what a letter, monologue or speaker asserts and what the analyst infers. A letter is its writer's account, addressed to a particular reader; it is not omniscient narration and does not establish the addressee's knowledge unless the pages show the letter received and read. Patterns start only after recurrence; a familiar shōjo convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether anime memory or general genre expectation has shaped any form, letter or monologue claim and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| DRBR-FA-001 | No pages, panels, lettering or letters inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| DRBR-FA-002 | Presence and marking of an addressed frame unverified | NOT_ASSESSED | First inspection confirms, revises or retires the addressed-text schema |
| DRBR-FA-003 | Layout, facing pages and colour of the digital edition unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim |
| DRBR-FA-004 | Anime and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| DRBR-FH-001 | 2026-12-11 | Initialized page-form, addressed-text, monologue, rendering-register, lettering and pattern schemas | No form, letter or monologue finding |
