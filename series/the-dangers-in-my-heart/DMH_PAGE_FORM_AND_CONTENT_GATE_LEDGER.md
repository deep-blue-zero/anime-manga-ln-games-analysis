---
title: "The Dangers in My Heart — page form, viewpoint and content gate"
series: the-dangers-in-my-heart
artifact_id: DMH_PAGE_FORM_AND_CONTENT_GATE_LEDGER
artifact_type: visual_form_ledger
generation: DMH-G1
version: "1.0"
status: canonical
authority_scope: "Page-form, viewpoint, rendering-register, lettering, title-invocation, content-gate flag, part-boundary and pattern schemas; zero observations"
source_boundary: "Japanese main-series volumes 01-14 Calibre import and Drive propagation metadata verified (V01 and V12 whole EPUBs; twelve volumes as two-part CBZ page-image derivatives); no narrative admission or inspection"
canonical_home: series/the-dangers-in-my-heart/DMH_PAGE_FORM_AND_CONTENT_GATE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Page form, viewpoint and content gate

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Page layout, reading order and colour verified | NONE | Edition- and form-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Viewpoint or interior-channel records | 0 | A focal voice is a title cue, not an observation |
| Title invocations | 0 | 僕 and 心のヤバイやつ are title cues, not observations |
| Content-gate flags / owner notifications | 0 / 0 | No content observed; the gate is a precaution from the routing instruction |
| Part-boundary records | 0 of 12 split volumes | Part ranges known from the propagation manifest only |
| Witness-form comparison (EPUB volumes 01 and 12 against CBZ neighbours) | NOT_ASSESSED | Render basis unverified |
| Motif or imagery patterns | 0 | Recurrence unassessed |
| Adaptation or other-edition comparison | OUT_OF_SCOPE | No comparison witness |

This ledger preserves page composition, viewpoint and interior-channel presentation, rendering register and lettering evidence, records every located invocation of the title's words, routes covered material without repeating it, and holds part-boundary and witness-form records for the split volumes. Full reading or study prose owns the explanation of effect; a row cannot make a pattern, a viewpoint or an allusion true by naming it. Every row follows the method's [minor-protection content gate](DMH_ANALYTICAL_METHOD.md#content-gate).

## Record schemas

| Record / key | Required fields |
|---|---|
| Page/sequence form `DMH-F-nnnn` | Witness/image/panels or spread (with part, for split volumes); chapter and horizon; literal description, framing level only if covered; structural feature (panel shape and count, borderless or bleeding panel, inset, montage, reaction close-up, silent panel, repeated composition, page turn, colour page); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; content-gate flag ID if any; full reading anchor |
| Viewpoint `DMH-V-nnnn` | Exact locator; channel (thought caption, narration caption, monologue balloon, speech); attributed thinker or narrator and attribution confidence; what the channel asserts (framing level only if covered); what the page shows at the same point; divergence or agreement; whether any other character could know it; rival account; related claims |
| Rendering register `DMH-R-nnnn` | Exact locator; register (ordinary, chibi or simplified, comic distortion, darkened or decorative ground, sweat/tears/blush conventions, speed lines, abstract); literal description first; proposed framing effect; whether the register breaks the page's own convention; no literal-event, inner-state or consent inference by default |
| Lettering `DMH-L-nnnn` | Exact region; source-language form and quote status, or COVERED_NOT_TRANSCRIBED; class (speech, thought, narration caption, handwritten aside, title, diegetic writing such as messages, screens, notes or signs, sound or state effect, ruby); attribution as supported; minimal excerpt and gloss from uncovered material only; channel limits |
| Title invocation `DMH-T-nnnn` | Exact locator; the invoking text or image (僕, 心, ヤバイ, やつ, the full phrase or a chapter title echoing it) as actually shown; speaker or source layer; what it names (person, impulse, self-description, object, unresolved); proposed function; strongest alternative reading; outside knowledge used and its limit |
| Content-gate flag `DMH-CG-nnnn` | Witness/image range (with part); category (ATTRACTION_AND_ATTACHMENT_FRAMING, AGE_AND_CONSENT_FRAMING, ADULT_MINOR_POWER_ASYMMETRY, SEXUAL_CONTENT_HANDLING_AND_FRAMING, NUDITY_OR_BODY_FOCUSED_RENDERING, VIOLENCE_OR_HARM, SELF_HARM, OTHER_COVERED); participants by project key with age status and its basis; framing layer (NARRATIVE_FRAMING, CHARACTER_STATED_VIEW, COMIC_PRESENTATION, OTHER_CHARACTER_OR_ADULT_RESPONSE); summary-level consequence; description level (FRAMING_ONLY); owner-notification reference; work state (ROUTED or HELD_PENDING_OWNER_DIRECTION for sexual or sexualized material); related edges, states and claims; reading anchor |
| Part boundary `DMH-PB-nnnn` | Volume and alias; part 1 last image and part 2 first image as recorded and as verified; continuity result (CONTIGUOUS, GAP, OVERLAP, UNVERIFIED); whether a chapter, scene or facing-page pair straddles the boundary, with locators; effect on locators; verifier role |
| Witness form `DMH-WF-nnnn` | Volumes compared (an EPUB volume and a CBZ neighbour); forms and bindings; render basis (image dimensions, compression, colour handling) with representative locators; observed difference or NO_MATERIAL_DIFFERENCE; consequence for cross-volume form claims |
| Pattern `DMH-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE/COVERED_NOT_TRANSCRIBED. OCR and handwritten text read with low confidence are not exact verification. Sound and state effects can describe manner or state rather than audible events. Comic distortion and symbolic rendering are described first; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it. A cover, title page or character introduction belongs to apparatus unless the pages integrate it into the narrative.

## Channel and update rules

Every claim separates what the page shows, what a speaker, thought or caption asserts and what the analyst infers. A thought caption is evidence of presented interiority, not of fact and not of anyone else's knowledge. A title-invocation record needs an in-text invocation; a resemblance noticed only by the analyst is HYPOTHESIS with an alternative. A content-gate flag is the only record that may refer to a covered sequence; other records cite its ID and hold nothing further about it. A flag for sexual or sexualized material stops work on that sequence until the owner has been told and has given direction. Patterns start only after recurrence; a familiar convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness, form or render invalidates unverified form claims until mapped. At each checkpoint, test whether genre expectation, the title, the routing instruction or remembered adaptation staging has shaped any form, viewpoint or content claim, whether any record exceeds framing level for covered material, and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| DMH-FA-001 | No pages, panels or lettering inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| DMH-FA-002 | Presence of a focal voice or interior channel unverified | NOT_ASSESSED | First reading records viewpoint channels or states that none was found in the pages inspected |
| DMH-FA-003 | Title cues not located in the pages | NOT_ASSESSED | First reading records each invocation or states that none was found in the pages inspected |
| DMH-FA-004 | Presence and extent of covered material unverified | NOT_ASSESSED | Each reading raises content-gate flags or records none, with pages checked |
| DMH-FA-005 | Twelve part boundaries known from the manifest only | NOT_VERIFIED | Part-boundary record per split volume at binding |
| DMH-FA-006 | Layout, facing pages, colour and EPUB-against-CBZ render basis unverified | NOT_ASSESSED | Witness-form records at volumes 01 and 12; verify before any spread, page-turn or colour claim |
| DMH-FA-007 | Adaptation and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| DMH-FH-001 | 2027-01-02 | Initialized page-form, viewpoint, rendering-register, lettering, title-invocation, content-gate flag, part-boundary, witness-form and pattern schemas | No form, viewpoint or content finding |
