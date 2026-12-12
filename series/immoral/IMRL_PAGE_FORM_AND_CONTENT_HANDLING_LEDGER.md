---
title: "Immoral — page form and content handling"
series: immoral
artifact_id: IMRL_PAGE_FORM_AND_CONTENT_HANDLING_LEDGER
artifact_type: visual_form_ledger
generation: IMRL-G1
version: "1.0"
status: canonical
authority_scope: "Page-form, rendering-register, lettering, content-flag, credit-boundary and pattern schemas; zero observations"
source_boundary: "Japanese volumes 01-28 metadata verified; no narrative admission or inspection"
canonical_home: series/immoral/IMRL_PAGE_FORM_AND_CONTENT_HANDLING_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Page form and content handling

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Page layout, reading order and colour verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Content flags | 0 | No content observed; possible sexual content is an expectation only |
| Credit-boundary comparison (volume 20 against 21) | NOT_ASSESSED | Credit change known from metadata only |
| Motif or imagery patterns | 0 | Recurrence unassessed |
| Adaptation or other-edition comparison | OUT_OF_SCOPE | No adaptation or edition-variant claim |

This ledger preserves page composition, rendering-register and lettering evidence, routes sensitive content without repeating it, and holds the volume 21 credit-boundary comparison. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. Every row follows the method's [content-handling rules](IMRL_ANALYTICAL_METHOD.md#content-handling).

## Record schemas

| Record / key | Required fields |
|---|---|
| Page/sequence form `IMRL-F-nnnn` | Witness/image/panels or spread; literal non-explicit description; structural feature (panel shape and count, borderless or bleeding panel, inset, montage, reaction close-up, silent panel, repeated composition, page turn, colour page); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; content-flag ID if any; full reading anchor |
| Rendering register `IMRL-R-nnnn` | Exact locator; register (ordinary, heightened, decorative or soft-focus field, darkened ground, simplified comic, censoring bar or mosaic, abstract); literal description first; proposed framing effect; whether the register breaks the page's own convention; no literal-event, consent or diagnostic inference by default |
| Lettering `IMRL-L-nnnn` | Exact region; source-language form and quote status, or EXPLICIT_NOT_TRANSCRIBED; class (speech, thought, caption, title, diegetic writing such as messages or screens, sound or state effect); attribution as supported; minimal non-explicit excerpt and gloss; channel limits |
| Content flag `IMRL-CF-nnnn` | Witness/image range; category (SEXUAL_EXPLICIT, SEXUAL_NON_EXPLICIT, NUDITY, SEXUAL_VIOLENCE_OR_COERCION, OTHER_VIOLENCE, SELF_HARM, ABUSE, AGE_CONCERN, OTHER); participants by project key; allowed description level (CODED_VARIABLES_ONLY, SUMMARY, ORDINARY); age-concern basis if any; owner-notification reference if AGE_CONCERN; related boundary-and-consent event and claims; reading anchor |
| Credit boundary `IMRL-CB-nnnn` | Volumes compared; credits as printed in each, with locators; form features compared (panel habits, figure drawing conventions, lettering, toning) with representative locators; observed difference or NO_MATERIAL_DIFFERENCE; rival explanations; explicit statement that no story claim follows from credits |
| Pattern `IMRL-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE/EXPLICIT_NOT_TRANSCRIBED. OCR and handwritten text read with low confidence are not exact verification. Sound and state effects can describe manner or atmosphere rather than audible events. Heightened rendering and censoring are described first; any psychological, symbolic or consent meaning remains inference until recurrence or clear dramatic alignment, plus the person-ledger coding, supports it.

## Channel and update rules

Every claim separates what the page shows, what a speaker or caption asserts and what the analyst infers. An AGE_CONCERN flag stops further work on its sequence until the owner has been told and has given direction; no other record may describe that sequence. Patterns start only after recurrence; a familiar convention may be routine design rather than meaning specific to this work. Graphic degree is a rendering fact, not a measure of feeling or moral meaning.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether genre expectation or an outside synopsis has shaped any form or content claim, whether any description has exceeded its allowed level, and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| IMRL-FA-001 | No pages, panels or lettering inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| IMRL-FA-002 | Presence and extent of sexual content unverified | NOT_ASSESSED | First inspection raises content flags or records none, with pages checked |
| IMRL-FA-003 | Layout, facing pages, colour and the larger volumes 08–09 unverified | NOT_ASSESSED | Verify before any spread, page-turn, colour or resolution claim |
| IMRL-FA-004 | Third creator name from volume 21 known from metadata only | NOT_ASSESSED | Credit-boundary record at volume 21 against volume 20 |
| IMRL-FA-005 | Adaptations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| IMRL-FH-001 | 2026-12-11 | Initialized page-form, rendering-register, lettering, content-flag, credit-boundary and pattern schemas | No form or content finding |
