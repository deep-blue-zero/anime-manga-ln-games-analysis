---
title: "All You Need Is Kill — narration, text and page form"
series: all-you-need-is-kill
artifact_id: AYNIK_NARRATION_TEXT_AND_PAGE_FORM_LEDGER
artifact_type: text_and_visual_form_ledger
generation: AYNIK-G1
version: "1.2"
status: canonical
authority_scope: "Focalization, temporal stance, narration, Latin-script/loanword/ruby, typography, military-term, illustration, manga page-form, battle-choreography, lettering and sensitive-framing schemas; zero observations"
source_boundary: "LN and MG mapping and delivery probes only. No narrative findings."
canonical_home: series/all-you-need-is-kill/AYNIK_NARRATION_TEXT_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, text and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode, narrators, focalizers and temporal stance verified | NONE | No section inspected |
| Ruby, Latin-script, full-width/half-width and emphasis handling verified in the inspection route | LN setup: base and reading cross-checked, span classes retained | Confirm wording and visual effect against markup and style in context |
| Image-rendered text verified or excluded | Two inline glyphs located, I7 probed separately | Inspect both in context and check all image lettering at LN-T15 |
| Illustrations inventoried / inspected | Six JPEG occurrences mapped / zero reviewed | Actual visual classes and credits pending |
| Manga layout, reading order, colour, reset marking and battle choreography verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Sensitive-framing records | 0 | No findings |
| Film, other adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No adaptation-performance or edition-variant claim |

This ledger preserves narration, focalization, temporal stance, stated counts and narrated withholding; Latin script, loanwords, military terms, ruby and typography; illustrations and apparatus in the novel lane; and page form, battle choreography and lettering in the manga lane. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. Every record carries a lane value (LN or MG) and a component value (MAIN or APPARATUS).

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `AYNIK-N-nnnn` | Lane; witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, frame, report, log or document, other); narrator and focalizer and how each is marked; temporal stance (present iteration, recollection of an earlier iteration, summary of several iterations, anticipation from foreknowledge, backstory) and how the shift is marked; any count or tally the narration states; what the narration withholds or defers and where it is later disclosed (linked memory-account or claim IDs); reliability notes per act; whether another section narrates the same events from another person; confidence; rival account |
| Script/ruby/gloss `AYNIK-RB-nnnn` | Exact locator; base text and its script (kanji, kana, Latin, numerals, mixed); reading; relation (standard reading, kanji glossed with a katakana loanword, Latin-script word glossed in kana, abbreviation, foreign or invented word, emphasis, joke); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `AYNIK-T-nnnn` | Exact locator; device (Latin-script word or phrase, katakana loanword run, full-width or half-width form, numeral or counter set apart, emphasis marks, bracket type such as 『』, 「」 or 〈〉, size or weight change, repeated or broken characters, line or page layout, scene-break or reset marker, symbol, blank space, text inside an illustration, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Military term/name `AYNIK-TERM-nnnn` | Source form with script and ruby; first locator and disclosure point; who uses it; class (rank, unit, operation, equipment, weapon, armour, enemy designation, call sign, slang, other); what the text establishes it denotes; variant forms; adaptation, film and translation terms explicitly excluded; linked war/military-institution IDs |
| Illustration `AYNIK-IL-nnnn` | Lane; witness/spine member/image occurrence; class (cover, colour insert, frontispiece, inline, character page, diagram); placement relative to the scene it depicts and spoiler horizon; iteration depicted if determinable; literal description; agreement or tension with the prose; credit if inspected; never overrides prose |
| Manga page/sequence form `AYNIK-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, borderless or bleeding panel, reset or repetition marking such as repeated composition, caption, counter, border or tone, flashback marking, reaction close-up, silent panel, page turn, colour page); proposed effect and evidence label; confidence; rival account; correspondence record if compared with the novel; related claim IDs |
| Battle choreography `AYNIK-BC-nnnn` | Manga witness/image/panels or spread; linked battle ID; literal description of the action sequence (motion lines, impact frames, sequential action across panels, scale, viewpoint, treatment of injury described non-explicitly); proposed effect on clarity, tempo or stakes; rival account; correspondence record if compared with the novel |
| Rendering register `AYNIK-R-nnnn` | Exact locator (manga or illustration); register (ordinary, heightened, stylized, abstract, effect-heavy, flashback, gore-reduced or gore-emphasized); literal description first; proposed framing effect; no literal-event, earlier-iteration or diagnostic inference by default |
| Lettering `AYNIK-L-nnnn` | Manga exact region; source-language form, script, ruby and quote status; class (speech, thought, narration caption, recollection caption, radio or comms, display or readout, diegetic writing, sound or state effect, counter); attribution as supported; minimal excerpt and gloss; channel limits |
| Sensitive framing `AYNIK-SF-nnnn` | Lane; exact locator; participants with ages only as the text states them; kind (death or dying, repeated death of the same person, killing in battle, injury, bodily harm, romantic framing, fan-service framing, coercion); iteration; depiction level (depicted, summarized, recalled, reported); minimal non-explicit description; combat, comic, romantic, relational and ethical functions kept apart; evidence label; linked ETHICS claims |
| Pattern `AYNIK-FP-nnnn` | Proposed relation; lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby or normalizes script width, OCR of image-rendered text or small lettering, and remembered film, adaptation or translation lines are not exact verification. Sound and state effects can describe manner or atmosphere rather than audible events. Heightened or stylized rendering is described first; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it. A repeated composition or a flashback rendering is a device for presenting repetition or memory and is not evidence that the novel's iterations happened as drawn. Latin-script and katakana forms are recorded as written and are never back-translated into an English term remembered from an adaptation. Sensitive material is described at the minimum non-explicit level the claim needs, and explicit images and excerpts stay in the evidence plane.

## Channel and update rules

Every claim separates what the text or page shows, what a narrator, focalizer, rememberer or speaker asserts and what the analyst infers. A focalized detail is evidence of the focalizer's perception before it is evidence of the world; a recollection is evidence of the rememberer's account before it is evidence of the earlier iteration; a narrated summary or count is the narrator's presentation; narrated withholding is a disclosure choice, not an event. Ruby base and reading are separate layers; neither is silently preferred. Illustrations, manga designs and adaptation designs are separate visual witnesses and never override the prose. A manga form record describes the manga; a comparison with the novel requires an accepted correspondence record. Patterns start only after recurrence; a familiar light-novel, military-fiction or comic convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness, render or extraction route invalidates unverified wording, ruby, script and form claims until mapped. At each checkpoint, test whether film or adaptation memory, translation wording or general genre expectation has shaped any narration, gloss, term or form claim and downgrade what the source does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| AYNIK-FA-001 | No prose section, illustration, page or lettering inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| AYNIK-FA-002 | Ruby, Latin-script, width and emphasis preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, gloss, script or typography claim |
| AYNIK-FA-003 | Novel image content and possible image-rendered text unknown | NOT_ASSESSED | Classify spine members; route any image-rendered prose to STILL_IMAGE inspection |
| AYNIK-FA-004 | Manga layout, facing pages, colour, reset marking and battle choreography unverified | NOT_ASSESSED | Verify before any spread, page-turn, colour, repetition or choreography claim |
| AYNIK-FA-005 | Manga form relationship to the novel text unassessed | NOT_ASSESSED | Compared only after the adaptation-correspondence gate |
| AYNIK-FA-006 | Live-action film, other adaptations, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| AYNIK-FH-001 | 2026-12-11 | Initialized narration and temporal-stance, script/ruby/gloss, typography, military-term, illustration, manga page-form, battle-choreography, rendering, lettering, sensitive-framing and pattern schemas | No narration, text or form finding |
| AYNIK-FH-002 | 2026-12-21 | AYNIK-FA-001–003: LN route unprobed → [setup checks only](AYNIK_SOURCE_INVENTORY.md#novel-map-aynik-ln-map-1) | S03 and isolated I7 inspected; contextual checks and participant access pending. MG unchanged |
| AYNIK-FH-003 | 2026-12-22 | AYNIK-FA-004: MG page order, page sides and colour unprobed → [setup checks only](AYNIK_SOURCE_INVENTORY.md#manga-map-aynik-mg-map-1) | Package data, title, notice and colophon leaves only; layout, reset marking and choreography remain unassessed for canonical use |
