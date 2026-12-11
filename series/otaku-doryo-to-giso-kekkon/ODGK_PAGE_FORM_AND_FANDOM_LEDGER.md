---
title: "Otaku Doryo to Giso Kekkon — page form and fandom references"
series: otaku-doryo-to-giso-kekkon
artifact_id: ODGK_PAGE_FORM_AND_FANDOM_LEDGER
artifact_type: visual_form_ledger
generation: ODGK-G1
version: "1.0"
status: canonical
authority_scope: "Page-form, lettering, in-world media reference and pattern schemas; zero observations"
source_boundary: "Japanese main-series volumes 01-04 import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/otaku-doryo-to-giso-kekkon/ODGK_PAGE_FORM_AND_FANDOM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Page form and fandom references

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Page/panel and chapter structure verified | NONE | Fixed-layout comic suggested by image counts only |
| Colour pages located | NONE | Colour inserts unverified |
| Inspected form instances | 0 | No formal findings |
| Fandom or in-world media references | 0 | "Otaku" is a title cue, not an observation |
| Gag or motif patterns | 0 | Recurrence unassessed |
| Prose-original or alternate-edition comparison | OUT_OF_SCOPE | No comparison witness |

This ledger preserves edition-specific page evidence, lettering, and every located reference to a hobby work, product, character, event or fan practice. Full reading or study prose owns the explanation of effect; a row cannot make a pattern or a reference's meaning true by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Page form `ODGK-F-nnnn` | Witness/image/panels or spread; chapter and horizon; literal description; formal feature (panel scale, spacing, framing, gaze and distance, reaction panel, silent panel, split or contrast panel such as public face against private thought or office against home, background effect, repeated composition, chapter title page, colour page, rendering register); proposed effect and evidence label; confidence; rival account; related person/edge/arrangement/claim IDs; full reading anchor |
| Lettering `ODGK-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, narration caption, handwritten aside, diegetic writing such as a message, chat screen, document or merchandise text, sound or state effect, ruby); attribution as supported; minimal excerpt and gloss; channel limits |
| Fandom reference `ODGK-FR-nnnn` | Exact locator; the referenced work, product, character, event, venue or practice exactly as named or drawn, including parody or altered forms; class (IN_WORLD_FICTIONAL, REAL_WORLD_NAMED, PARODY_OR_ALTERED, GENERIC_PRACTICE, UNRESOLVED); who engages and how (speech, possession, purchase, activity, display); proposed function in the scene; outside knowledge used for identification and its limit; related person/edge/claim IDs |
| Pattern `ODGK-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR is retrieval, not exact verification. Sound effects can describe manner or state rather than audible events. Exaggerated, chibi or symbolic rendering is described first; any psychological meaning remains inference. A cover or title page belongs to apparatus unless the pages integrate it into the narrative.

## Channel and update rules

A fandom reference needs an on-page name or drawing. Outside knowledge may identify a real-world or parodied referent, labeled as outside identification; the referent's plot, characters or reputation cannot supply a person's traits, tastes or meaning that the pages do not show. A resemblance noticed only by the analyst is HYPOTHESIS with an unreferenced rival. Patterns start only after recurrence; a familiar composition or gag may be routine design rather than meaning.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether genre convention, outside fandom knowledge or memory of the prose original has shaped any form or reference claim and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ODGK-FA-001 | No pages, panels or lettering inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| ODGK-FA-002 | Chapter structure, colour and layout of the supplied edition unverified | NOT_ASSESSED | First inspection maps chapters, locates colour pages and spreads, and confirms or revises the locator grammar |
| ODGK-FA-003 | Hobby and fandom references not located in the pages | NOT_ASSESSED | First reading records each reference or states that none was found in the pages inspected |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ODGK-FH-001 | 2026-12-11 | Initialized page-form, lettering, fandom-reference and pattern schemas | No form or reference finding |
