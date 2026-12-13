---
title: "Shoegazer no Kanojo — page form and depicted music"
series: shoegazer-no-kanojo
artifact_id: SGNK_PAGE_FORM_AND_MUSIC_LEDGER
artifact_type: visual_form_ledger
generation: SGNK-G1
version: "1.0"
status: canonical
authority_scope: "Page or scroll form, rendering-register, lettering, depicted-performance, music-reference and pattern schemas; zero observations"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/shoegazer-no-kanojo/SGNK_PAGE_FORM_AND_MUSIC_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Page form and depicted music

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Layout (conventional pages or vertical scroll) verified | NONE | Image-based packages; layout and reading order unverified |
| Music subject and genre verified | NONE | Expectation from the title only |
| Inspected form instances | 0 | No formal findings |
| Rendering-register records | 0 | No rendered-sound or mood finding |
| Depicted performance and listening records | 0 | No performance findings |
| Music-reference records | 0 | No named band, record, song or gear recorded |
| Motif, gaze or other patterns | 0 | Recurrence unassessed |
| Audio, real-recording or adaptation comparison | OUT_OF_SCOPE | No heard-sound, recording or adaptation claim |

This ledger keeps page-level form and page-based music evidence retrievable together: how panels, pages or scroll spacing are arranged, how sound and feeling are rendered, what is shown being played or heard, what participants say about it, and what music the pages name. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. If the first-volume review finds no depicted music, the action, assertion, response and music-reference schemas stay empty, the decision is recorded in the history table, and the ledger continues as a page-form ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| Page/sequence form `SGNK-F-nnnn` | Witness/image/panels, spread or scroll span; layout basis; literal description; structural feature (panel shape and count, page turn, spread, scroll spacing or reveal, silent panel, reaction close-up, eye-line or gaze, repeated composition, textured or abstract ground, border break, colour page); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Rendering register `SGNK-R-nnnn` | Exact locator; register (ordinary, heightened, blurred, washed-out or layered, abstract, simplified comic); literal description first; what it accompanies (music, listening, emotion, none evident); proposed framing effect; whether it breaks the work's own convention; no heard-sound, literal-event or diagnostic inference by default |
| Depicted action `SGNK-DA-nnnn` | Exact locator; visible body, instrument, effect pedal, amplifier or other gear as source-established; action endpoints; omitted motion; uncertainty; no inferred continuous technique or sound |
| Lettering/lyric `SGNK-L-nnnn` | Exact region; source-language form and script (kana, kanji, Latin letters), ruby and quote status; class (speech, thought, caption, message, lyric, title, sound or state effect, notation); attribution as supported; minimal excerpt and gloss; channel limits |
| Performance/sound assertion `SGNK-PA-nnnn` | Speaker or narrator; exact claim about sound, genre or skill; knowledge and reliability; distinction from direct hearing; corroborating or contrary page evidence |
| Listener/audience response `SGNK-AR-nnnn` | Observer and subject; visible or reported response; rival causes; no automatic quality conclusion |
| Music reference `SGNK-MR-nnnn` | Exact text or image naming a genre, band, record, song, instrument or gear; who names or shows it, and to whom; in-world function (taste, identity, bond, dispute, gift, recommendation, setting); referent status (FICTIONAL/REAL_NAMED/GENERIC/UNRESOLVED); any external context used, labeled as context and never as evidence of sound or meaning |
| Pattern `SGNK-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting, remembered lyrics and remembered recordings are not exact verification. Ruby is recorded with its base text, never in place of it. Sound effects can describe manner or state rather than audible events. Rendered sound or mood is described first; any psychological or musical meaning remains inference until recurrence or clear dramatic alignment supports it.

## Channel and update rules

Every claim separates what the page shows, what a participant or caption asserts and what the analyst infers. No record can certify pitch, timbre, tempo, volume, distortion, tuning, vocal delivery or instrumental execution from absent audio. A REAL_NAMED reference establishes only that the page names it and what it does in the scene; what the real recording sounds like is outside the source. A participant's description of a sound is that participant's account. Patterns start only after recurrence; a lowered gaze is not thematic because the title names one, and a familiar genre device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness, render or layout determination invalidates unverified form claims until mapped. At each checkpoint, test whether real recordings, other band works in this corpus, genre expectation or an outside summary has shaped any form, performance or reference claim, and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| SGNK-FA-001 | No pages, panels, lettering or gear inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| SGNK-FA-002 | Layout (page or scroll), facing pages and reading order unverified | NOT_ASSESSED | First inspection records the layout; the first-volume review fixes the locator grammar and the applicable form devices |
| SGNK-FA-003 | Music subject unverified | NOT_ASSESSED | First-volume review confirms, revises or retires the action, assertion, response and music-reference schemas |
| SGNK-FA-004 | Audio, real recordings and adaptations not supplied | SOURCE_SCOPE_LIMIT | No heard-performance or recording claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| SGNK-FH-001 | 2026-12-11 | Initialized form, rendering-register, action, lettering, assertion, response, music-reference and pattern schemas | No form, performance or reference finding |
