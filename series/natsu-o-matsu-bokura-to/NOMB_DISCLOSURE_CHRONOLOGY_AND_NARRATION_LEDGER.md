---
title: "Natsu o Matsu Bokura to, Uchuuhikoushi no Hakkotsu Shitai — disclosure, chronology and narration"
series: natsu-o-matsu-bokura-to
artifact_id: NOMB_DISCLOSURE_CHRONOLOGY_AND_NARRATION_LEDGER
artifact_type: disclosure_and_text_form_ledger
generation: NOMB-G1
version: "1.0"
status: canonical
authority_scope: "Disclosure/clue, place/time, world-state, narration, remains-handling, ruby, typography, paratext and pattern schemas; zero observations"
source_boundary: "Japanese single-volume prose novel (V01) metadata verified from the 2026-12-26 Calibre import and Drive propagation manifests; no narrative admission or inspection"
canonical_home: series/natsu-o-matsu-bokura-to/NOMB_DISCLOSURE_CHRONOLOGY_AND_NARRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Disclosure, chronology and narration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Author, label, genre and unit map verified | NONE | Title wording only; no apparatus inspected |
| Disclosure and clue records | 0 | No reveal, clue or investigation recorded |
| Place/time records | 0 | No setting, season or chronology finding |
| World-state records | 0 | Whether anything non-realist occurs is unknown |
| Narrative mode, narrators and focalizers verified | NONE | No section inspected |
| Remains-handling records | 0 | Whether remains appear, and how, is unknown |
| Ruby, emphasis and exact code-point handling verified in the inspection route | NONE | Unverified |
| Cover, illustrations and image-rendered text inventoried / inspected | 0 / 0 | Presence of illustrations unverified |
| Patterns | 0 | Recurrence unassessed |
| Adaptation, translation or summary comparison | OUT_OF_SCOPE | No external event, identity or edition-variant claim |

This ledger keeps linked kinds of evidence retrievable together: what the text discloses to whom and when, where each event sits in story time, the narrating voice that carries each disclosure, any proposition about how the world works, how death and remains are handled, and the textual form (ruby, typography, paratext) in which they appear. Full reading or study prose owns the explanation; a row cannot make a clue, a chronology or a pattern true by naming it. If the first-unit review finds no investigation, no non-realist element or no material remains, those schemas stay empty, the decision is recorded in the history table, and the ledger continues as a disclosure, chronology and narration ledger. The method's [age, consent and sensitive-content gate](NOMB_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) governs every record: material within it is recorded in the claim ledger as an owner flag, and any row here refers to it only by category and flag ID.

## Record schemas

| Record / key | Required fields |
|---|---|
| Disclosure `NOMB-D-nnnn` | What is disclosed; to whom (named character, group, reader only, some combination); channel (dialogue, narration, document, recollection, discovery, demonstration, confession, change of narrator); disclosing voice and their knowledge; first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; linked question IDs; affected knowledge, presence and claim records |
| Place/time `NOMB-PT-nnnn` | Place as narrated or named, with source form and reading; time markers (season, date, age, school term, elapsed interval) in source form and their source layer; present action, recollection, report or another time; anticipated or awaited events and who anticipates them; sequence uncertainty; related presence, disclosure and world-state records |
| World state `NOMB-W-nnnn` | Proposition about how a place, object, phenomenon, practice or institution works; source layer (CLAIMED by named speaker with knowledge and motive / NARRATED with the narrator's knowledge at that point / DEMONSTRATED / INFERRED / LABEL); scope and conditions; supporting locators; demonstrations and apparent exceptions; who in-world believes it; strongest alternative, including a realist one; status (OPEN/SUPPORTED/CONTESTED/CONTRADICTED); related knowledge events and claims |
| Narration segment `NOMB-N-nnnn` | Witness/spine member/paragraph span; narrative mode (first person singular or plural, close third, free indirect, external third, document or letter, other); narrator and focalizer and how marked; for a narrated "we", which members the plural is shown to include; time of telling relative to events; what the narration withholds or defers and where it is later disclosed (linked disclosure or claim IDs); reliability notes per act; confidence; rival account |
| Remains handling `NOMB-RH-nnnn` | Exact locator; what is found or reported, stated minimally; who finds, reports or handles it; established identity and its source layer, or the descriptive handle in use; established time or cause and its source layer, or UNRESOLVED; how the narration frames the discovery (tone, distance, withholding); linked disclosure, presence, question and claim IDs; no graphic reproduction |
| Ruby/lettering `NOMB-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, substitution of another word, foreign word, emphasis, invented term or name); narrator or speaker layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `NOMB-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 「」 or 『』, dashes or ellipses, line breaks or blank space, documents or messages set off typographically, kana or kanji choice such as ぼくら, Latin letters, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Paratext `NOMB-IL-nnnn` | Witness/spine member/image occurrence or span; class (cover, title page, table of contents, epigraph, chapter title page, illustration, afterword, commentary, publisher material, preview); placement and spoiler horizon; literal description; agreement or tension with the prose; credit if inspected; never overrides prose and never establishes an age |
| Pattern `NOMB-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby or normalizes characters and OCR of image-rendered text are not exact verification. Ruby is recorded with its base text, never in place of it.

## Channel and update rules

Every claim separates what the text depicts, what the narrator, a speaker or a document asserts and what the analyst infers. A proposition stated by one character or by the narrator is that voice's account; it becomes DEMONSTRATED only when a depicted event shows it, and general only when demonstrations and checked exceptions support it. LABEL records an in-world name without implying a mechanism. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure; otherwise it is RETROSPECTIVE. Narrated withholding is a disclosure choice, not an event. Story time and order of telling are recorded separately and never inferred from each other. The title's words never give a textual occurrence its meaning. Patterns start only after recurrence; a familiar genre device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or extraction route invalidates unverified wording, ruby and typography claims until mapped. At each checkpoint, test whether an outside summary, an adaptation, genre expectation or the title's wording has shaped any disclosure, chronology, world-state, narration or remains claim, reread those records at their own horizons, and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| NOMB-SA-001 | No prose section, paratext or image inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| NOMB-SA-002 | Printed structure and reading units undefined | NOT_ASSESSED | First inspection maps parts and chapters; owner unit decision before admission |
| NOMB-SA-003 | Genre, investigation structure, world state and the handling of remains unverified | NOT_ASSESSED | First-unit review confirms, revises or retires the disclosure/clue, world-state and remains-handling schemas |
| NOMB-SA-004 | Narrative mode, narrator, any narrated "we" and any change of narrator unverified | NOT_ASSESSED | Narration segments recorded from unit 01; reviewed at each unit that shifts voice |
| NOMB-SA-005 | Story time, season markers and present/past structure unverified | NOT_ASSESSED | Place/time records from unit 01 |
| NOMB-SA-006 | Ruby, emphasis and exact code-point preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, ruby or typography claim |
| NOMB-SA-007 | Layout, illustrations and image-rendered text unverified; package size unexplained | NOT_ASSESSED | Classify spine members and resources before any paratext or image claim |
| NOMB-SA-008 | Adaptations, translations and summaries not admitted; their existence unchecked | SOURCE_SCOPE_LIMIT | No external event, identity or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| NOMB-SH-001 | 2027-01-02 | Initialized disclosure/clue, place/time, world-state, narration, remains-handling, ruby, typography, paratext and pattern schemas | No disclosure, chronology, world-state, narration or form finding |
