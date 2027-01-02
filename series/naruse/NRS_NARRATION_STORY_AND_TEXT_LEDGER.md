---
title: "Naruse — narration, stories and text form"
series: naruse
artifact_id: NRS_NARRATION_STORY_AND_TEXT_LEDGER
artifact_type: text_and_visual_form_ledger
generation: NRS-G1
version: "1.0"
status: canonical
authority_scope: "Component-story, narration and focalization, regional-speech, ruby, typography, embedded-text, paratext, sensitive-framing and pattern schemas; zero observations"
source_boundary: "Japanese prose-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/naruse/NRS_NARRATION_STORY_AND_TEXT_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, stories and text form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Component stories mapped | 0 | Linked-story structure is a general-knowledge expectation only |
| Narrative mode, narrators and focalizers verified | NONE | No section inspected |
| Ruby, emphasis, kana/kanji choices and exact code points preserved in the inspection route | NONE | Extraction route unverified |
| Regional-speech forms recorded | 0 | Whether the text uses regional speech is unverified |
| Image-rendered text verified or excluded | NONE | No image or spine counts in the import manifest |
| Covers and illustrations inventoried / inspected | 0 / 0 | No illustration findings; no illustrator in metadata |
| Edition-specific paratext classified | NONE | Volumes 01–02 carry a paperback label suffix; volume 03 does not |
| Inspected form instances | 0 | No formal findings |
| Sensitive-framing records | 0 | No findings |
| Adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No comparison witness |

This ledger preserves the component stories of each volume and how they connect, each story's narration and focalization, regional speech as written, ruby, typography and embedded texts, and paratext. Full reading or study prose owns the explanation of effect; a row cannot make a structure, a voice or a pattern true by naming it. Every record carries a witness and a component-story value (or VOLUME or APPARATUS).

## Record schemas

| Record / key | Required fields |
|---|---|
| Component story `NRS-S-nnnn` | Witness; volume; printed title (source form) and position in the table of contents and spine; component class (NARRATIVE / PROLOGUE_OR_EPILOGUE / EDITION_SPECIFIC_PIECE / APPARATUS); narrator and focalizer (linked person keys) and how each is marked; narrative mode; story time and place as the story gives them (linked chronology and place IDs); people present; relation to earlier stories as the text establishes it (CONTINUES / OVERLAPS / RETELLS_FROM_ANOTHER_POSITION / PRECEDES / STANDS_APART / UNRESOLVED), with the linked story IDs; placement record ID once accepted; locators; confidence |
| Narration segment `NRS-N-nnnn` | Witness/spine member/paragraph span; component story; narrative mode (first person, close third, free indirect, external third, document, letter, message or post, other); narrator and focalizer and how each is marked; tense and temporal stance (scene present, retrospect, summary, anticipation); distance from the central figure (participant, companion, onlooker, report only); what the narration withholds or defers and where it is later disclosed; reliability notes per act; whether another story narrates the same events from another person; confidence; rival account |
| Regional speech `NRS-RS-nnnn` | Exact locator; speaker or narrator layer; form as written (source form, kana/kanji choice, elongation, sentence-final particle, copula, verb or negative ending, vocabulary); quote status; minimal labeled gloss; standard-form counterpart only as the analyst's gloss; the analyst's dialect label and its basis, or UNLABELED; whether the text itself names a dialect, and in whose words; the same speaker's contrasting standard usage if observed; interlocutor and setting; recurrence links |
| Script/ruby/gloss `NRS-RB-nnnn` | Exact locator; base text and script; reading; relation (standard reading, unusual reading, gloss of a place or personal name, emphasis, joke, regional reading); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `NRS-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 「」, 『』 or （）, dashes and ellipses, size or weight change, repeated or elongated characters, line break or blank space, story or scene break, list or schedule layout, numerals set apart, text inside an image, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Embedded text `NRS-ET-nnnn` | Exact locator; kind (sign, notice, letter, note, message, social-media post, broadcast or announcement, flyer, form, score or record, other); author or source as the text gives it; source form and quote status; who reads it in the story and what they take from it; whether it is presented as authoritative; linked person, place and claim IDs |
| Paratext `NRS-PX-nnnn` | Witness/spine member; class (cover, title page, table of contents, story title page, illustration, afterword, author's note, commentary (解説) by another writer, publisher material, preview); edition class of the witness; whether it is specific to this edition as far as the package shows; spoiler horizon; literal description; credit if inspected; relation to the prose (corroborates, frames, anticipates, none); never overrides prose |
| Sensitive framing `NRS-SF-nnnn` | Exact locator; component story; participants with ages only as the text states them; kind (illness, ageing, death or bereavement, family conflict, public exposure or embarrassment, bullying or exclusion, privacy, other); depiction level (depicted, summarized, recalled, reported); minimal description; comic, relational and ethical functions kept apart; evidence label; linked ETHICS claims |
| Pattern `NRS-FP-nnnn` | Proposed relation (a narrator scheme, a recurring way of introducing the central figure, a recurring register or form, a recurring structural device); witness and story scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby, normalizes kana or kanji, collapses elongations or normalizes width, OCR of image-rendered text, and remembered wording from reviews, publicity, any adaptation or translation are not exact verification. A dialect label is the analyst's classification and stays labeled as such; a standard-Japanese gloss is a gloss, not the text. A story's printed title and a volume's title are paratext and establish nothing about the story by themselves.

## Channel and update rules

Every claim separates what the text shows, what a narrator, focalizer or speaker asserts and what the analyst infers. A focalized detail is evidence of the focalizer's perception before it is evidence of the world; narrated withholding is a disclosure choice, not an event. Where two stories narrate the same event, each keeps its own narration records; neither is corrected by the other. A component story's relation to earlier stories is recorded from the text, not from its position in the volume. Ruby base and reading are separate layers; neither is silently preferred. Covers and illustrations never override the prose. A commentary by another writer is reception, not testimony about the story. Patterns start only after recurrence; a familiar convention of linked-story collections, comic fiction or regional fiction may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness, edition or extraction route invalidates unverified wording, ruby, regional-speech and form claims until mapped. At each checkpoint, test whether reviews, publicity, any adaptation, general expectation about linked stories or the analyst's own ear for dialect has shaped any story, narration, regional-speech or form claim and downgrade what the source does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| NRS-FA-001 | No prose section, paratext or image inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| NRS-FA-002 | Linked-story structure and rotating narrators are general-knowledge expectations | NOT_ASSESSED | First-volume review confirms, revises or retires the component-story and narrator schemas' expected use |
| NRS-FA-003 | Ruby, emphasis, kana/kanji choices, elongations and exact code points in the inspection route unverified | NOT_ASSESSED | Verify before any wording, gloss, regional-speech or typography claim |
| NRS-FA-004 | Image content and possible image-rendered text unknown; volume 03's package markedly smaller | NOT_ASSESSED | Classify spine members; route any image-rendered prose and illustrations to STILL_IMAGE inspection |
| NRS-FA-005 | Edition-specific paratext (commentary, afterword, added piece) unclassified | NOT_ASSESSED | Classify each piece with its witness's edition class before reading it as part of the volume |
| NRS-FA-006 | Adaptations, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| NRS-FH-001 | 2027-01-02 | Initialized component-story, narration, regional-speech, script/ruby, typography, embedded-text, paratext, sensitive-framing and pattern schemas | No story, narration or text finding |
