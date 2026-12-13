---
title: "Kaidanto — setting rules, disclosure and narration"
series: kaidanto
artifact_id: KDT_SETTING_DISCLOSURE_AND_NARRATION_LEDGER
artifact_type: disclosure_and_text_form_ledger
generation: KDT-G1
version: "1.0"
status: canonical
authority_scope: "Setting-rule, place/time, disclosure, narration, colour/motif, ruby, typography, paratext and pattern schemas; zero observations"
source_boundary: "Japanese prose-novel volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/kaidanto/KDT_SETTING_DISCLOSURE_AND_NARRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Setting rules, disclosure and narration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Series name, setting identification and genre verified | NONE | General-knowledge identification and title wording only |
| Setting-rule records | 0 | No claimed or demonstrated rule recorded |
| Place/time records | 0 | No location or chronology finding |
| Disclosure records | 0 | No reveal or clue recorded |
| Narrative mode, narrators and focalizers verified | NONE | No section inspected |
| Colour and motif occurrences | 0 | Titles name colours; no textual occurrence recorded |
| Ruby, emphasis and variant-character handling verified in the inspection route | NONE | Unverified |
| Covers, illustrations and image-rendered text inventoried / inspected | 0 / 0 | Presence of illustrations unverified |
| Patterns | 0 | Recurrence unassessed |
| Film, translation or summary comparison | OUT_OF_SCOPE | No external rule, event or edition-variant claim |

This ledger keeps linked kinds of evidence retrievable together: what the setting is claimed or shown to do, what the text discloses to whom and when, the narrating voice that carries each disclosure, colour and recurring imagery, and the textual form (ruby, typography, paratext) in which they appear. Full reading or study prose owns the explanation; a row cannot make a rule, a clue or a pattern true by naming it. If the first-volume review finds no governing setting rules, those schemas stay empty, the decision is recorded in the history table, and the ledger continues as a disclosure and narration ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| Setting rule `KDT-W-nnnn` | Proposition about how a place, phenomenon, authority, institution or practice works; source layer (CLAIMED by named speaker with knowledge and motive / NARRATED with the narrator's knowledge at that point / DEMONSTRATED / INFERRED / LABEL); scope and conditions; supporting locators; demonstrations and apparent exceptions; who in-world believes it; strongest alternative; status (OPEN/SUPPORTED/CONTESTED/CONTRADICTED); related knowledge events and claims |
| Place/time `KDT-PT-nnnn` | Place as narrated or named, with source form and reading; how it is reached or left, as shown or claimed; time markers, elapsed time and their source layer; present, recollection or another time; sequence uncertainty; related presence and setting-rule records |
| Disclosure `KDT-D-nnnn` | What is disclosed; to whom (named character, reader only, both); channel (dialogue, narration, document, recollection, demonstration, confession, change of narrator); disclosing voice and their knowledge; first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; affected knowledge, presence and claim records |
| Narration segment `KDT-N-nnnn` | Witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, external third, document or letter, other); narrator and focalizer and how marked; time of telling relative to events; what the narration withholds or defers and where it is later disclosed (linked disclosure or claim IDs); reliability notes per act; confidence; rival account |
| Colour/motif occurrence `KDT-CM-nnnn` | Exact locator; colour word, colourlessness or other recurring image in source form; narrator, speaker or document; literal context; object or person it attaches to; whether it echoes a volume title (noted, never treated as meaning); linked pattern IDs |
| Ruby/lettering `KDT-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, substitution of another word, foreign word, emphasis, invented term or name); narrator or speaker layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `KDT-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 「」 or 『』, dashes or ellipses, line breaks or blank space, variant character such as 噓, kana or kanji choice, Latin letters, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Paratext `KDT-IL-nnnn` | Witness/spine member/image occurrence or span; class (cover, title page, table of contents, epigraph, chapter title page, illustration, afterword, commentary, publisher material, preview); placement and spoiler horizon; literal description; agreement or tension with the prose; credit if inspected; never overrides prose |
| Pattern `KDT-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby or normalizes characters, OCR of image-rendered text and remembered film lines are not exact verification. Ruby is recorded with its base text, never in place of it.

## Channel and update rules

Every claim separates what the text depicts, what the narrator, a speaker or a document asserts and what the analyst infers. A rule stated by one character or by the narrator is that voice's account; it becomes DEMONSTRATED only when a depicted event shows it operating, and general only when demonstrations and checked exceptions support it. LABEL records an in-world name for a place, practice or phenomenon without implying a mechanism. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure; otherwise it is RETROSPECTIVE. Narrated withholding is a disclosure choice, not an event. A colour in a title never gives a textual colour occurrence its meaning. Patterns start only after recurrence; a familiar genre device or lyrical habit may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or extraction route invalidates unverified wording, ruby and typography claims until mapped. At each checkpoint, test whether the film, an outside summary, the general-knowledge setting identification, genre expectation or the titles' wording has shaped any rule, disclosure, narration or motif claim, reread setting-rule, disclosure and narration records at their own horizons, and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| KDT-SA-001 | No prose section, paratext or image inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| KDT-SA-002 | Series name, setting, setting rules and genre unverified | NOT_ASSESSED | First-volume review confirms, revises or retires the setting-rule and place/time schemas |
| KDT-SA-003 | Narrative mode, narrator and any change of narrator across volumes unverified | NOT_ASSESSED | Narration segments recorded from volume 01; reviewed at each volume that shifts voice |
| KDT-SA-004 | Ruby, emphasis and exact code-point preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, ruby or typography claim |
| KDT-SA-005 | Layout, illustrations and image-rendered text unverified; volume 05's small package unexplained | NOT_ASSESSED | Classify spine members and resources before any paratext or image claim |
| KDT-SA-006 | Film, translations and summaries not admitted | SOURCE_SCOPE_LIMIT | No external rule, event or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| KDT-SH-001 | 2026-12-11 | Initialized setting-rule, place/time, disclosure, narration, colour/motif, ruby, typography, paratext and pattern schemas | No rule, disclosure, narration or form finding |
