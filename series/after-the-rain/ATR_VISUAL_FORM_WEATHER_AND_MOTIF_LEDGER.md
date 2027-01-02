---
title: "After the Rain — visual form, weather and motif"
series: after-the-rain
artifact_id: ATR_VISUAL_FORM_WEATHER_AND_MOTIF_LEDGER
artifact_type: visual_form_ledger
generation: ATR-G1
version: "1.0"
status: canonical
authority_scope: "Page-form, drawn weather and season, lettering, title-phrase and motif schemas; zero observations"
source_boundary: "Japanese main-series volumes 01-10 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/after-the-rain/ATR_VISUAL_FORM_WEATHER_AND_MOTIF_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Visual form, weather and motif

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Page/panel structure verified | NONE | Image-based comic suggested by package size only |
| Colour pages located | NONE | Colour inserts unverified |
| Inspected form instances | 0 | No formal findings |
| Drawn weather or season instances | 0 | "After the rain" is a title cue, not an observation |
| Title-phrase invocations | 0 | 恋 and 雨上がりのように are title cues, not observations |
| Motif patterns | 0 | Recurrence unassessed |
| Adaptation or alternate-edition comparison | OUT_OF_SCOPE | No comparison witness |

This ledger preserves edition-specific page evidence, drawn weather, light and season, lettering, and every located invocation of the title's words or simile. Full reading or study prose owns the explanation of effect; a row cannot make a pattern, a mood or a symbol true by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Page form `ATR-F-nnnn` | Witness/image/panels or spread; chapter and horizon; literal description; formal feature (panel scale, spacing, framing, gaze, grouping or isolation, background, gutter, repeated composition, withheld reaction, colour page, rendering register); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Weather and season `ATR-W-nnnn` | Exact locator; the condition as drawn or lettered (rain, drizzle, downpour, clearing, wet ground, puddles, umbrellas, cloud, sun after rain, season markers, time of day); whether it is background, scene-setting or acted on by a person; which people are present and what is happening; any link the pages themselves make to a feeling or event; proposed function or NONE; strongest non-symbolic reading |
| Lettering `ATR-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, caption, handwritten aside, diegetic writing, sound or state effect including rain sounds, ruby); attribution as supported; minimal excerpt and gloss; channel limits |
| Title phrase `ATR-T-nnnn` | Exact locator; the invoking text or image (恋, 雨上がり, the full simile, a chapter title or a caption as actually shown); speaker or source layer; what it is attached to (a person, a feeling, a scene, a chapter frame or unresolved); proposed function; strongest non-allusive reading; outside knowledge used and its limit |
| Pattern `ATR-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances (including the same weather with no charged event); variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR is retrieval, not exact verification. Sound effects can describe manner or state rather than audible events. Exaggerated, chibi or symbolic rendering is described first; any psychological meaning remains inference. A cover or title page belongs to apparatus unless the pages integrate it into the narrative.

## Channel and update rules

A weather record describes what is drawn before what it might mean. Rain is setting until the pages tie it to a person, feeling or event, and a proposed mood or symbolic function keeps a non-symbolic rival, such as ordinary seasonal weather or scene transition. A weather pattern needs recurrence and checked counter-instances, including scenes where the same weather carries no charged event. A title-phrase record needs an in-text invocation; the title alone cannot create one, and a resemblance noticed only by the analyst is HYPOTHESIS. Patterns start only after recurrence; a familiar composition may be routine design rather than meaning.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether the title's simile, romance convention or adaptation memory has shaped any form, weather or title claim and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ATR-FA-001 | No pages, panels, lettering or weather inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| ATR-FA-002 | Title cues not located in the pages | NOT_ASSESSED | First reading records each invocation or states that none was found in the pages inspected |
| ATR-FA-003 | Colour and layout of the supplied edition unverified | NOT_ASSESSED | First inspection locates colour pages and spreads |
| ATR-FA-004 | Frequency and placement of drawn weather unknown | NOT_ASSESSED | Weather records accumulate per accepted volume; a pattern waits for recurrence and counter-instances |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ATR-FH-001 | 2027-01-02 | Initialized page-form, weather and season, lettering, title-phrase and pattern schemas | No form, weather or title finding |
