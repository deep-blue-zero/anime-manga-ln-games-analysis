---
title: "Bocchi the Rock! — strip form and depicted music"
series: bocchi-the-rock
artifact_id: BTR_STRIP_FORM_AND_MUSIC_LEDGER
artifact_type: visual_form_ledger
generation: BTR-G1
version: "1.0"
status: canonical
authority_scope: "Strip-form, page-form and depicted-performance schemas; zero observations"
source_boundary: "Japanese main-series volumes 01-08 and spin-off Kikuri Hiroi diary volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/bocchi-the-rock/BTR_STRIP_FORM_AND_MUSIC_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Strip form and depicted music

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Strip/panel structure verified | NONE | Yonkoma format is an unverified expectation |
| Inspected form instances | 0 | No formal findings |
| Depicted performance records | 0 | No performance findings |
| Running-gag or motif patterns | 0 | Recurrence unassessed |
| Audio or anime comparison | OUT_OF_SCOPE | No heard-sound or adaptation claim |

This ledger preserves strip-level form and page-based performance evidence across both lanes. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Strip/page form `BTR-F-nnnn` | Lane/witness/image/strip/panels or spread; literal description; structural feature (setup, turn, payoff, reaction panel, silent panel, grid break, caption strip, colour page); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Depicted action `BTR-DA-nnnn` | Exact locator; visible body, instrument, gear or object as source-established; action endpoints; omitted motion; uncertainty; no inferred continuous technique |
| Lettering/lyric `BTR-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, lyric, title, sound effect, notation); attribution as supported; minimal excerpt and gloss; channel limits |
| Performance assertion `BTR-PA-nnnn` | Speaker or narrator; exact claim about sound or skill; knowledge and reliability; distinction from direct hearing; corroborating or contrary page evidence |
| Audience response `BTR-AR-nnnn` | Observer and subject; visible or reported response; rival causes; no automatic quality conclusion |
| Pattern `BTR-FP-nnnn` | Proposed relation; lane/witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR and remembered lyrics are not exact verification, and anime soundtrack lyrics are not on-page evidence. Sound effects can describe manner or state rather than audible events. Exaggerated or abstract rendering is described first; any psychological meaning remains inference.

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify pitch, timbre, tempo, tuning, vocal delivery or instrumental execution from absent audio. Patterns start only after recurrence; a familiar gag may be routine design rather than development.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether anime memory has shaped any form or performance claim and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| BTR-FA-001 | No pages, strips, lettering or instruments inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| BTR-FA-002 | Strip grammar of each lane unverified | NOT_ASSESSED | First inspection confirms or revises the locator grammar |
| BTR-FA-003 | Audio and anime not supplied | SOURCE_SCOPE_LIMIT | No heard-performance claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| BTR-FH-001 | 2026-12-11 | Initialized form, action, lettering, assertion, audience and pattern schemas | No form or musical-quality finding |
