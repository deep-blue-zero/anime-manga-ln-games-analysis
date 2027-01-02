---
title: "Expelled from Paradise — world, continuity and narration"
series: expelled-from-paradise
artifact_id: EFP_WORLD_CONTINUITY_AND_NARRATION_LEDGER
artifact_type: world_disclosure_and_text_form_ledger
generation: EFP-G1
version: "1.0"
status: canonical
authority_scope: "World-rule, placement, presupposition, cross-lane continuity, disclosure, narration, script/ruby, typography, paratext and pattern schemas; zero observations"
source_boundary: "Japanese prose-novel lanes M0 (mission.0) and R2 (2.0): import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/expelled-from-paradise/EFP_WORLD_CONTINUITY_AND_NARRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# World, continuity and narration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Premise, setting and genre verified | NONE | General-knowledge description and title wording only |
| World-rule records | 0 | No claimed or demonstrated rule recorded |
| Placement records | 0 | No location or chronology finding |
| Presupposition records | 0 | No off-text reference recorded |
| Cross-lane continuity records | 0 | No correspondence or divergence recorded |
| Disclosure records | 0 | No reveal or clue recorded |
| Narrative mode, narrators and focalizers verified | NONE | No section of either lane inspected |
| Script, ruby, dash and exact code-point handling verified in the inspection route | NONE | Unverified |
| Covers, illustrations and image-rendered text inventoried / inspected | 0 / 0 | Presence of illustrations unverified |
| Patterns | 0 | Recurrence unassessed |
| Film, adaptation, translation or summary comparison | OUT_OF_SCOPE | No external rule, event or edition-variant claim |

This ledger keeps linked kinds of evidence retrievable together: what the setting is claimed or shown to do, where and when each novel places its events, what a novel presupposes rather than states, how the two novels correspond or diverge, what the text discloses to whom and when, the narrating voice that carries each disclosure, and the textual form (script, ruby, typography, paratext) in which they appear. Full reading or study prose owns the explanation; a row cannot make a rule, a clue, a correspondence or a pattern true by naming it. Every record carries its lane. If the first-unit review finds no governing setting rules, those schemas stay empty, the decision is recorded in the history table, and the ledger continues as a continuity, disclosure and narration ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| World rule `EFP-W-nnnn` | Lane; proposition about how a place, society, institution, technology, form of existence, artificial mind, travel, communication or combat works; source layer (CLAIMED by named speaker with knowledge and motive / NARRATED with the narrator's knowledge at that point / DEMONSTRATED / INFERRED / LABEL); scope and conditions; supporting locators; demonstrations and apparent exceptions; who in-world believes it; strongest alternative; status (OPEN/SUPPORTED/CONTESTED/CONTRADICTED); related knowledge, embodiment and claim records |
| Placement `EFP-PL-nnnn` | Lane; place as narrated or named, with source form, script and reading; the form of existence in which it is experienced (physical, virtual or other) as stated; time markers, elapsed time and their source layer; present, recollection, log or another time; position relative to other events of the same lane; sequence uncertainty; related world-rule and embodiment records |
| Presupposition `EFP-PS-nnnn` | Lane; exact wording of the reference; what it refers to as far as the text states; what the text itself establishes about it; first locator and horizon; disposition (ESTABLISHED_LATER_IN_LANE with locator / CORRESPONDS_IN_OTHER_LANE with continuity ID / UNRESOLVED_AT_BOUNDARY); never filled from the film, outside summaries or memory |
| Cross-lane continuity `EFP-CL-nnnn` | Item (person, place, term, rule, event, object, institution); M0 locators and statement; R2 locators and statement; relation (CORRESPONDS / DIVERGES / EXTENDS / SILENT_IN_ONE_LANE / UNCERTAIN); basis; relative story time if either text states it; strongest alternative (different referent, different author's usage, in-world change over time); status (PROPOSED/SUPPORTED/CONTESTED/REJECTED); related identity correspondences and claims. No evidence moves between lanes |
| Disclosure `EFP-D-nnnn` | Lane; what is disclosed; to whom (named character, reader only, both); channel (dialogue, narration, document, log or transmission, recollection, demonstration, confession, change of narrator); disclosing voice and their knowledge; first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; affected knowledge, embodiment and claim records |
| Narration segment `EFP-N-nnnn` | Lane; witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, external third, document, log or message, other); narrator and focalizer and how marked, including any artificial or data-based focalizer; time of telling relative to events; what the narration withholds or defers and where it is later disclosed (linked disclosure or claim IDs); reliability notes per act; confidence; rival account |
| Script/ruby `EFP-RB-nnnn` | Lane; exact locator; base text; reading; relation (standard reading, alternative reading, katakana or Latin gloss on a kanji base, substitution of another word, foreign word, technical term, designation, emphasis, invented term or name); narrator or speaker layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `EFP-T-nnnn` | Lane; exact locator; device (Latin letters or numerals, katakana loanword, kanji or kana choice, emphasis marks, bracket type such as 「」 or 『』, dashes or ellipses, line breaks or blank space, formatting that marks machine, log or transmitted speech, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Paratext `EFP-IL-nnnn` | Lane; witness/spine member/image occurrence or span; class (cover, title page, table of contents, epigraph, chapter title page, illustration, afterword, commentary, publisher material, preview); placement and spoiler horizon; literal description at the minimum needed, under the method's framing gate; agreement or tension with the prose; credit if inspected; never overrides prose |
| Pattern `EFP-FP-nnnn` | Proposed relation; lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby, folds full-width or Latin characters, or normalizes dashes, OCR of image-rendered text and remembered film lines are not exact verification. Ruby is recorded with its base text, never in place of it.

## Channel and update rules

Every claim separates what the text depicts, what the narrator, a speaker, a machine or a document asserts and what the analyst infers. A rule stated by one character or by the narrator is that voice's account; it becomes DEMONSTRATED only when a depicted event shows it operating, and general only when demonstrations and checked exceptions support it. LABEL records an in-world name for a place, practice, technology or form of existence without implying a mechanism. A rule of one lane is not a rule of the other until that lane states or demonstrates it; a continuity record may propose the correspondence. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure; otherwise it is RETROSPECTIVE. Narrated withholding is a disclosure choice, not an event. The titles' wording, including the Genesis allusion in 楽園追放, never gives a textual occurrence its meaning. Patterns start only after recurrence; a familiar genre device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted novel transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or extraction route invalidates unverified wording, script, ruby and typography claims until mapped. At each checkpoint, test whether the film, an outside summary, genre expectation, the other lane or the titles' wording has shaped any rule, presupposition disposition, continuity relation, disclosure or narration claim, reread records at their own horizons, and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| EFP-SA-001 | No prose section, paratext or image of either lane inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| EFP-SA-002 | Premise, setting, setting rules and genre unverified | NOT_ASSESSED | First-unit review confirms, revises or retires the world-rule and placement schemas |
| EFP-SA-003 | Narrative mode and narrator of each lane unverified | NOT_ASSESSED | Narration segments recorded from the first admitted unit; each lane described on its own terms |
| EFP-SA-004 | The two novels' narrative relation to each other and to the unsupplied film unverified; publication relation M0 → unsupplied 2014 film → R2 recorded at EFP-SRC-E02 | NOT_ASSESSED | Cross-lane continuity gate before and after the second admission; no gap bridged across the film; presupposition audit at source completion |
| EFP-SA-005 | Script, ruby, dash and exact code-point preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, script, ruby or typography claim |
| EFP-SA-006 | Layout, illustrations and image-rendered text unverified; M0's larger package unexplained | NOT_ASSESSED | Classify spine members and resources before any paratext or image claim |
| EFP-SA-007 | Film, other adaptations, translations and summaries not admitted | SOURCE_SCOPE_LIMIT | No external rule, event or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| EFP-SH-001 | 2027-01-02 | Initialized world-rule, placement, presupposition, cross-lane continuity, disclosure, narration, script/ruby, typography, paratext and pattern schemas | No rule, presupposition, continuity, disclosure, narration or form finding |
| EFP-SH-002 | 2027-01-02 | EFP-SA-004 notes the publication relation from public bibliography (EFP-SRC-E02) | Narrative relation still NOT_ASSESSED; no continuity finding |
