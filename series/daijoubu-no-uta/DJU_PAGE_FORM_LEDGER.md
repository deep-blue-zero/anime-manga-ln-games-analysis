---
title: "Daijoubu no Uta — format, page form and lettering"
series: daijoubu-no-uta
artifact_id: DJU_PAGE_FORM_LEDGER
artifact_type: visual_form_ledger
generation: DJU-G1
version: "1.0"
status: canonical
authority_scope: "Release-format, page/scroll-form, colour and lettering schemas; zero observations"
source_boundary: "Japanese main-series volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/daijoubu-no-uta/DJU_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Format, page form and lettering

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Release format (page or scroll-derived) verified | NONE | No page-turn, spread or scroll-pacing claim |
| Colour state verified | NONE | No colour claim |
| Inspected form instances | 0 | No formal findings |
| Lettering and verse records | 0 | Whether verse appears is unknown |
| Motif patterns | 0 | Recurrence unassessed |
| Other-edition or adaptation comparison | OUT_OF_SCOPE | The supplied edition certifies no other layout |

This ledger preserves edition-specific visual and lettering evidence across the four inventoried volumes. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Format calibration `DJU-FC-nnnn` | Witness/volume; observed format (PAGE/SCROLL_DERIVED/MIXED/UNRESOLVED) with image examples; colour state (MONOCHROME/COLOUR/MIXED) with where colour appears; reading direction; chapter-label pattern; locator grammar adopted; inspector and independent second inspection; disagreements |
| Page/scroll form `DJU-F-nnnn` | Witness/image/chapter/panels, spread or scroll region; literal description; feature (layout, scale, framing, gaze, gutter or vertical spacing, silent panel, withheld reaction, spread, page turn, colour shift); proposed effect and evidence label; confidence; rival account including routine rendering; related person/edge/claim IDs; full reading anchor |
| Colour `DJU-CL-nnnn` | Exact region and render basis; colour or tone as seen; represented lighting/context; local baseline; editorial-convention test; proposed function or NONE; rival account |
| Lettering/verse `DJU-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, caption, diegetic writing, verse or song text, title, sound or state effect); attribution as supported; minimal excerpt and gloss; channel limits |
| Pattern `DJU-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR is not exact verification. Verse or song text records words and presentation only; no melody, tempo or vocal quality is inferred, and the title's 唄 does not create a verse record. Sound effects can describe manner or state rather than audible events. Symbolic or stylized rendering is described first; any psychological meaning remains inference.

## Channel and update rules

Every claim separates what the image shows, what a participant asserts and what the analyst infers. Page-turn and spread claims require a verified page-based witness; scroll-pacing claims require a verified scroll-derived witness. Colour claims name the witness and render basis. Patterns start only after recurrence; a familiar composition may be routine design rather than meaning.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether an outside description of the story or the title has shaped any form claim and downgrade what the images do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| DJU-FA-001 | No images, panels or lettering inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| DJU-FA-002 | Release format and locator grammar unverified | NOT_ASSESSED | Format calibration record from two separate inspections |
| DJU-FA-003 | Colour state unverified | NOT_ASSESSED | Format calibration record per volume |
| DJU-FA-004 | Other editions and adaptations not supplied | SOURCE_SCOPE_LIMIT | No cross-edition claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| DJU-FH-001 | 2026-12-11 | Initialized format-calibration, form, colour, lettering and pattern schemas | No form, colour or lettering finding |
