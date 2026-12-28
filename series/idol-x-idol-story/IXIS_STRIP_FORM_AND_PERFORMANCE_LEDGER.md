---
title: "IDOL x IDOL STORY! — strip form, depicted performance and idol work"
series: idol-x-idol-story
artifact_id: IXIS_STRIP_FORM_AND_PERFORMANCE_LEDGER
artifact_type: visual_form_ledger
generation: IXIS-G1
version: "1.1"
status: canonical
authority_scope: "Strip-form, page-form, depicted-performance and idol-work schemas; zero observations"
source_boundary: "Run IXIS-RUN-20261228-V01-V12: Japanese collected volumes V01-V12; each volume admitted at its own frontier; see the entrypoint for the committed high-water mark"
canonical_home: series/idol-x-idol-story/IXIS_STRIP_FORM_AND_PERFORMANCE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Strip form, depicted performance and idol work

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Strip/panel structure verified | NONE | Four-panel format is an unverified expectation |
| Page layout, reading order and colour verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Depicted performance records | 0 | No performance findings |
| Idol-work event records | 0 | No institutional findings |
| Running-gag or motif patterns | 0 | Recurrence unassessed |
| Audio, adaptation or other-franchise comparison | OUT_OF_SCOPE | No heard-sound, adaptation or cross-franchise claim |

This ledger preserves strip-level and page-level form, page-based performance evidence and depicted idol-work events. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. If inspection shows no strip format, the strip fields stay empty and the decision is recorded in the history table.

## Record schemas

| Record / key | Required fields |
|---|---|
| Strip/page form `IXIS-F-nnnn` | Witness/image/strip/panels or spread; literal description; structural feature (setup, turn, payoff, reaction panel, silent panel, grid break, caption strip, full-page or spread, colour page); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Depicted performance `IXIS-DP-nnnn` | Exact locator; performers and setting as source-established (stage, lesson room, street, broadcast, event); visible bodies, poses, costumes, props and rendered lighting; action endpoints shown; omitted motion; uncertainty; no inferred continuous choreography or vocal technique |
| Lettering/lyric `IXIS-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, lyric, song title, call or chant, sign or screen text, sound effect, notation); attribution as supported; minimal excerpt and gloss; channel limits |
| Performance assertion `IXIS-PA-nnnn` | Speaker or narrator; exact claim about voice, dance, skill or appeal; knowledge and reliability; distinction from direct hearing or seeing; corroborating or contrary page evidence |
| Audience response `IXIS-AR-nnnn` | Observer and subject; visible or reported response (cheers, lights, votes, rankings, reviews, sales); rival causes; no automatic quality conclusion |
| Idol-work event `IXIS-W-nnnn` | Exact locator; event class (lesson, rehearsal, audition, job, unit formation or change, ranking, contract, schedule, fan event, media appearance, other); participants and institution as named on the page; stated rules or decisions and who states them; consequence shown; related person/edge/claim IDs |
| Pattern `IXIS-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR and remembered lyrics are not exact verification, and lyrics from any recording are not on-page evidence. Sound effects can describe manner or state rather than audible events. Exaggerated or abstract rendering is described first; any psychological meaning remains inference. An idol-work event records what the pages show of the story's institutions; real-world industry practice and other franchises' rules are not evidence of them.

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify pitch, timbre, tempo, vocal delivery, choreography as continuous motion or technical execution from still pages and absent audio. A ranking, vote or audience response is the depicted verdict of a depicted institution or crowd, not the analyst's judgment of quality. Patterns start only after recurrence; a familiar gag or a genre convention may be routine design rather than development.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether another idol franchise, real-world industry knowledge or any adaptation has shaped a form, performance or idol-work claim and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| IXIS-FA-001 | No pages, strips, lettering, performances or idol-work events inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| IXIS-FA-002 | Strip grammar and use of full-page performance sequences unverified | NOT_ASSESSED | First inspection confirms or revises the locator grammar |
| IXIS-FA-003 | Layout, facing pages and colour of the digital edition unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim |
| IXIS-FA-004 | Audio, adaptations and other idol works not supplied | SOURCE_SCOPE_LIMIT | No heard-performance, adaptation or cross-franchise claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| IXIS-FH-001 | 2026-12-11 | Initialized form, performance, lettering, assertion, audience, idol-work and pattern schemas | No form, performance-quality or institutional finding |
