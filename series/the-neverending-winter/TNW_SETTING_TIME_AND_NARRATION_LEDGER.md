---
title: "The Neverending Winter, the Land of Broken Dreams — setting, time and narration"
series: the-neverending-winter
artifact_id: TNW_SETTING_TIME_AND_NARRATION_LEDGER
artifact_type: setting_time_and_text_form_ledger
generation: TNW-G1
version: "1.0"
status: canonical
authority_scope: "Setting-rule, time/season, reality-frame, place, disclosure, narration, imagery, ruby, typography, paratext, content-flag and pattern schemas; zero observations"
source_boundary: "Single Japanese prose-novel EPUB metadata verified; no narrative admission or inspection"
canonical_home: series/the-neverending-winter/TNW_SETTING_TIME_AND_NARRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Setting, time and narration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Author, edition, genre and standalone status verified | NONE for the held copy | Transliterated author string in the manifests; the published work's bibliography and LIGHT_NOVEL media from the publisher's catalog (source inventory TNW-SRC-E02); genre and standalone status unchecked |
| Setting-rule records | 0 | No claimed or demonstrated rule recorded |
| Time/season records | 0 | No story time, season or chronology finding; the title's unending winter is paratext only |
| Reality-frame records | 0 | No scene classified as waking, dream, memory or other |
| Place records | 0 | No location finding; the title's 国 is paratext only |
| Disclosure records | 0 | No reveal or clue recorded |
| Narrative mode, narrators and focalizers verified | NONE | No section inspected |
| Imagery occurrences | 0 | No textual occurrence recorded |
| Ruby, emphasis and code-point handling verified in the inspection route | NONE | Unverified |
| Cover, illustrations and image-rendered text inventoried / inspected | 0 / 0 | Presence of illustrations unverified; package size unexplained |
| Content flags (age and minor-safety gate) | 0 | No content inspected; every age UNVERIFIED |
| Patterns | 0 | Recurrence unassessed |
| Translation, adaptation or summary comparison | OUT_OF_SCOPE | No external rule, event or edition-variant claim |

This ledger keeps linked kinds of evidence retrievable together: what the setting is claimed or shown to do, how time and season behave, whether a scene is waking, dreamed, remembered or undetermined, what the text discloses to whom and when, the narrating voice that carries each disclosure, recurring imagery, and the textual form (ruby, typography, paratext) in which they appear. It also holds the content flags the method's [age and minor-safety gate](TNW_ANALYTICAL_METHOD.md#age-and-minor-safety-gate) requires. Full reading or study prose owns the explanation; a row cannot make a rule, a frame, a clue or a pattern true by naming it. If the first-unit review finds no governing setting rules, no abnormal time or no dream frames, those schemas stay empty, the decision is recorded in the history table, and the ledger continues as a disclosure and narration ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| Setting rule `TNW-W-nnnn` | Proposition about how a place, phenomenon, season, authority, institution or practice works; source layer (CLAIMED by named speaker with knowledge and motive / NARRATED with the narrator's knowledge at that point / DEMONSTRATED / INFERRED / LABEL); scope and conditions; frame in which it is stated or shown; supporting locators; demonstrations and apparent exceptions; who in-world believes it; strongest alternative; status (OPEN/SUPPORTED/CONTESTED/CONTRADICTED); related knowledge events and claims |
| Time/season `TNW-TS-nnnn` | Exact locator; time markers in source form (date, day, season, weather, light, clock or calendar, elapsed time, age or school year); who supplies them and their source layer; story-time position and order-of-telling position; whether the passage claims or shows time stopped, repeating, reversed, at another rate or a season not ending (linked setting-rule ID); sequence uncertainty; competing placements; related placement and frame records |
| Reality frame `TNW-RF-nnnn` | Witness/spine member/paragraph span; frame (WAKING / DREAM / MEMORY / IMAGINED_OR_HYPOTHETICAL / STORY_WITHIN_STORY / UNDETERMINED); how marked (narration, speech, transition, tense, typography, illustration) and by whom; whose dream, memory or imagining; competing frames live at this horizon; later reframing (linked disclosure ID, marked REVEALED_NOT_NEW where it concerns the past); whether any event in it is connected by the text to waking events, with evidence |
| Place `TNW-PL-nnnn` | Place as narrated or named, with source form and reading; frame in which it appears; how it is reached or left, as shown or claimed; who can reach it, as shown or claimed; related setting-rule, time/season and frame records |
| Placement `TNW-PC-nnnn` | Passage or scene; proposed story-time position; basis from the text's own marks; alternatives; whether its events may join waking, present-time states; reviewer; status (PROPOSED/ACCEPTED/CONTESTED/REVISED) |
| Disclosure `TNW-D-nnnn` | What is disclosed; to whom (named character, reader only, both); channel (dialogue, narration, document, recollection, dream, demonstration, confession, change of narrator); disclosing voice and their knowledge; first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; affected knowledge, frame, time and claim records |
| Narration segment `TNW-N-nnnn` | Witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, external third, document or letter, other); narrator and focalizer and how marked; frame of the narrating voice; time of telling relative to events; what the narration withholds or defers and where it is later disclosed (linked disclosure or claim IDs); reliability notes per act; confidence; rival account |
| Imagery occurrence `TNW-IM-nnnn` | Exact locator; image in source form (winter, cold, snow, ice, sleep, waking, dreams, breaking, ruins or other recurring image); narrator, speaker or document; literal context and frame; object or person it attaches to; whether it echoes the title (noted, never treated as meaning); linked pattern IDs |
| Ruby/lettering `TNW-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, substitution of another word, foreign word, emphasis, invented term or name); narrator or speaker layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `TNW-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 「」 or 『』, dashes or ellipses, line breaks or blank space, change of typeface or size, kana or kanji choice, Latin letters, image-rendered text); literal description; whether it marks a frame shift; proposed effect and evidence label; rival account |
| Paratext `TNW-IL-nnnn` | Witness/spine member/image occurrence or span; class (cover, title page, table of contents, epigraph, section title page, illustration, afterword, commentary, publisher material, preview); placement and spoiler horizon; literal description; agreement or tension with the prose; credit if inspected; never overrides prose; never establishes an age |
| Content flag `TNW-CF-nnnn` | Exact locator; neutral category ("age and consent framing", "adult-minor power asymmetry", "sexual content handling and its framing", or another neutral harm category); persons involved by subject key; stated ages or UNVERIFIED and the basis for the age concern; description level permitted (FRAMING_ONLY); owner notification reference; owner disposition or PENDING; related claims. No description, quotation or elaboration of the material itself |
| Pattern `TNW-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby or normalizes characters, and OCR of image-rendered text, are not exact verification. Ruby is recorded with its base text, never in place of it.

## Channel and update rules

Every claim separates what the text depicts, what the narrator, a speaker or a document asserts and what the analyst infers. A rule stated by one character or by the narrator is that voice's account; it becomes DEMONSTRATED only when a depicted event shows it operating, and general only when demonstrations and checked exceptions support it. LABEL records an in-world name for a place, practice, season or phenomenon without implying a mechanism. A statement that time is stopped or repeating, or that winter does not end, is a setting-rule proposition like any other. A scene's frame is recorded as the text marks it; an undetermined frame stays UNDETERMINED until the text settles it, and events inside a dream, memory or imagined scene join waking states only through an accepted placement or an explicit connection in the text. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure; otherwise it is RETROSPECTIVE. Narrated withholding is a disclosure choice, not an event. The title never gives a textual occurrence its meaning. Patterns start only after recurrence; a familiar genre device or lyrical habit may be routine design rather than meaning specific to this work.

A content flag records that material exists and how the text frames it, nothing more. Raising one stops work on that sequence until the owner directs otherwise; the flag's disposition is appended, never overwritten. An owner disposition is permissible disposition only under [topology §9.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#91-explicit-refusals-and-orchestration): it settles whether and within what permissible scope the sequence is handled, and is never a waiver of the method's [age and minor-safety gate](TNW_ANALYTICAL_METHOD.md#age-and-minor-safety-gate) or its FRAMING_ONLY level, nor of a runtime, platform or model safety refusal, which stops the affected operation under that section and is recorded as a hold, not lifted by the disposition.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or extraction route invalidates unverified wording, ruby and typography claims until mapped. At each checkpoint, test whether an outside summary, the author's other books, publisher catalog copy or grouping, genre expectation or the title's wording has shaped any rule, time, frame, disclosure, narration or imagery claim, reread setting-rule, time/season, frame, disclosure and narration records at their own horizons, confirm age-gate compliance, and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| TNW-SA-001 | No prose section, paratext or image inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| TNW-SA-002 | Setting, setting rules, time behaviour, frames and genre unverified | NOT_ASSESSED | First-unit review confirms, revises or retires the setting-rule, time/season, reality-frame and place schemas |
| TNW-SA-003 | Narrative mode, narrator and any change of narrator unverified | NOT_ASSESSED | Narration segments recorded from the first unit; reviewed at each unit that shifts voice or frame |
| TNW-SA-004 | Ruby, emphasis and exact code-point preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, ruby or typography claim |
| TNW-SA-005 | Layout, illustrations and image-rendered text unverified; large package size unexplained | NOT_ASSESSED | Classify spine members and resources before any paratext or image claim |
| TNW-SA-006 | Cast and ages unknown | AGE_GATE_ACTIVE | Ages recorded only as stated; content flags raised and owner-dispositioned under the gate, within topology §9.1 permissible scope only |
| TNW-SA-007 | Translations, adaptations, summaries and the author's other works not admitted | SOURCE_SCOPE_LIMIT | No external rule, event or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| TNW-SH-001 | 2027-01-02 | Initialized setting-rule, time/season, reality-frame, place, placement, disclosure, narration, imagery, ruby, typography, paratext, content-flag and pattern schemas | No rule, time, frame, disclosure, narration, form or content finding |
| TNW-SH-002 | 2027-01-02 | Owner disposition of content flags bounded to topology §9.1 permissible scope; checkpoint contamination test names publisher catalog copy | No rule, time, frame, disclosure, narration, form or content finding |
