---
title: "The Magical Revolution of the Reincarnated Princess and the Genius Young Lady — narration, text and page form"
series: magical-revolution-reincarnated-princess
artifact_id: MRRP_NARRATION_TEXT_AND_PAGE_FORM_LEDGER
artifact_type: text_and_visual_form_ledger
generation: MRRP-G1
version: "1.0"
status: canonical
authority_scope: "Focalization, narration, ruby/gloss, typography, invented-term, illustration, manga page-form, lettering and sensitive-framing schemas; zero observations"
source_boundary: "Japanese novel volumes 01-13, the Oukyu Hiwa side story and manga-adaptation volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/magical-revolution-reincarnated-princess/MRRP_NARRATION_TEXT_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, text and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode and focalizers verified | NONE | No section inspected; whether sections alternate focalizers is unverified |
| Ruby, emphasis and bracket handling verified in the inspection route | NONE | No gloss pattern observed; package titles carry no ruby |
| Image-rendered text verified or excluded | NONE | Novel image counts are modest; unverified |
| Illustrations inventoried / inspected | 0 / 0 | No illustration findings |
| Manga layout, reading order and colour verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Sensitive-framing records | 0 | No findings |
| Adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No adaptation-performance or edition-variant claim |

This ledger preserves narration, focalization and narrated withholding; ruby, typography, technical vocabulary and invented terms; illustrations and apparatus in the novel lane; and page form and lettering in the manga lane. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. Every record carries a lane value (LN, LN-OH or MG).

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `MRRP-N-nnnn` | Lane; witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, frame, document, letter, other); focalizer and how marked; change of focalizer from the previous segment; what the narration withholds or defers and where it is later disclosed (linked disclosure or claim IDs); past-life recollection embedded in narration, linked to past-life records; reliability notes per act; confidence; rival account |
| Ruby/gloss `MRRP-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, technical or foreign reading over a Japanese term, Japanese reading over a foreign or technical term, substitution of another word, invented word, emphasis, joke); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `MRRP-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 『』 or 「」, size or weight change, repeated or broken characters, line or page layout, symbol, blank space, text inside an illustration, image-rendered text, document or letter formatting); literal description; proposed effect and evidence label; rival account |
| Invented or technical term `MRRP-TERM-nnnn` | Source form with ruby; first locator and disclosure point; who uses it and who coins it, if shown; what the text establishes it denotes; variant forms; whether it belongs to doctrine, research or ordinary use; translation or anime terms explicitly excluded; linked magic, invention or institution IDs |
| Illustration `MRRP-IL-nnnn` | Lane; witness/spine member/image occurrence; class (cover, colour insert, frontispiece, inline, map, diagram, character page, bonus); placement relative to the scene it depicts and spoiler horizon; literal description; agreement or tension with the prose; credit if inspected; never overrides prose |
| Manga page/sequence form `MRRP-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, borderless or bleeding panel, reaction close-up, silent panel, magic or spirit effect rendering, diagram, research notes or written text on page, monologue, page turn, colour page); proposed effect and evidence label; confidence; rival account; correspondence record if compared with the novel; related claim IDs |
| Rendering register `MRRP-RR-nnnn` | Exact locator (manga or illustration); register (ordinary, heightened, simplified comic, abstract, effect-heavy); literal description first; proposed framing effect; no literal-event or diagnostic inference by default |
| Lettering `MRRP-L-nnnn` | Manga exact region; source-language form, ruby and quote status; class (speech, thought, narration caption, diegetic writing, technical or research text, sound or state effect); attribution as supported; minimal excerpt and gloss; channel limits |
| Sensitive framing `MRRP-SF-nnnn` | Lane; exact locator; participants with ages only as the text states them; kind (romantic or sexual framing, physical intimacy, violence, war, death, coercion or abuse of authority, bodily harm); depiction level; minimal non-explicit description; comic, romantic, erotic, relational and ethical functions kept apart; evidence label; linked ETHICS or ROMANCE claims |
| Pattern `MRRP-FP-nnnn` | Proposed relation; lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby, OCR of image-rendered text or small lettering, and remembered anime lines are not exact verification. Sound and state effects can describe manner or atmosphere rather than audible events. Heightened or comic rendering is described first; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it. Sensitive material is described at the minimum non-explicit level the claim needs, and explicit images and excerpts stay in the evidence plane.

## Channel and update rules

Every claim separates what the text or page shows, what a narrator, focalizer or speaker asserts and what the analyst infers. A focalized detail is evidence of the focalizer's perception before it is evidence of the world; narrated withholding is a disclosure choice, not an event. Ruby base and reading are separate layers; neither is silently preferred. Illustrations and manga designs are separate visual witnesses and never override the prose. A manga form record describes the manga; a comparison with the novel requires an accepted correspondence record. Patterns start only after recurrence; a familiar light-novel or comic convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness, render or extraction route invalidates unverified wording, ruby and form claims until mapped. At each checkpoint, test whether anime memory, translation wording or general genre expectation has shaped any narration, gloss or form claim and downgrade what the source does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MRRP-FA-001 | No prose section, illustration, page or lettering inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| MRRP-FA-002 | Ruby and typography preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, gloss or typography claim |
| MRRP-FA-003 | Image-rendered text in novel packages not expected but unverified | NOT_ASSESSED | Classify spine members; route any image-rendered prose to STILL_IMAGE inspection |
| MRRP-FA-004 | Manga layout, facing pages and colour unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim |
| MRRP-FA-005 | Side-story and manga form relationship to the numbered volumes unassessed | NOT_ASSESSED | Compared only after the placement and adaptation-correspondence gates |
| MRRP-FA-006 | Anime, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MRRP-FH-001 | 2026-12-11 | Initialized narration, ruby/gloss, typography, invented/technical-term, illustration, manga page-form, rendering, lettering, sensitive-framing and pattern schemas | No narration, text or form finding |
