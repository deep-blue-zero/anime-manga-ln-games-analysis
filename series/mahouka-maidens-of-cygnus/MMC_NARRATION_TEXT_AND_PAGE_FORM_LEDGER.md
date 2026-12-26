---
title: "The Irregular at Magic High School: Maidens of Cygnus — narration, text and page form"
series: mahouka-maidens-of-cygnus
artifact_id: MMC_NARRATION_TEXT_AND_PAGE_FORM_LEDGER
artifact_type: text_and_visual_form_ledger
generation: MMC-G1
version: "1.0"
status: canonical
authority_scope: "Focalization, narration and exposition, ruby/gloss, typography, invented-term, illustration, manga page-form, lettering and sensitive-framing schemas; zero observations"
source_boundary: "Japanese light-novel volumes 01-07 and manga-adaptation volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-maidens-of-cygnus/MMC_NARRATION_TEXT_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, text and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode, focalizers and exposition verified | NONE | No section inspected |
| Ruby, emphasis and bracket handling verified in the inspection route | NONE | Invented terms expected to carry readings; text unverified |
| Image-rendered text and diagrams verified or excluded | NONE | Novel spine images (17–24 per volume) unclassified |
| Illustrations inventoried / inspected | 0 / 0 | No illustration findings |
| Manga layout, reading order, colour and effect rendering verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Sensitive-framing records | 0 | No findings |
| Adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No adaptation-performance or edition-variant claim |

This ledger preserves narration, focalization, exposition and narrated withholding; ruby, typography and invented terms; illustrations, diagrams and apparatus in the novel lane; and page form and lettering in the manga lane. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. Every record carries a lane value (LN or MG) and a component value (MAIN, EXTRA or APPARATUS).

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `MMC-N-nnnn` | Lane; witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, expository narrator, frame, letter, document or broadcast, other); focalizer and how marked; section mode (scene, exposition, recollection, summary) and how shifts are marked; what the narration withholds or defers and where it is later disclosed (linked claim IDs); whether exposition is presented as authoritative narration or given through a character; reliability notes per act; confidence; rival account |
| Ruby/gloss `MMC-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, substitution of another word, foreign or invented word, technique or device name, emphasis, joke); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `MMC-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 『』, 「」 or 《》, size or weight change, repeated or broken characters, line or page layout, scene-break marker, symbol such as the title's middle dot, diagram or table, blank space, text inside an illustration, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Invented term/name `MMC-TERM-nnnn` | Source form with ruby; first locator and disclosure point; who uses it; what the text establishes it denotes; whether it is shared with other Mahouka works (shared-name record link; never resolved from them); variant forms; translation, adaptation and fan terms explicitly excluded; linked magic, institution or contest IDs |
| Illustration `MMC-IL-nnnn` | Lane; witness/spine member/image occurrence; class (cover, colour insert, frontispiece, inline, character page, diagram, extra); placement relative to the scene it depicts and spoiler horizon; literal description; agreement or tension with the prose; credit if inspected; never overrides prose |
| Manga page/sequence form `MMC-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, borderless or bleeding panel, effect or technique rendering, speed lines, reaction close-up, silent panel, explanatory caption or diagram panel, page turn, colour page); proposed effect and evidence label; confidence; rival account; correspondence record if compared with the novel; related claim IDs |
| Rendering register `MMC-R-nnnn` | Exact locator (manga or illustration); register (ordinary, heightened, simplified comic, abstract, effect-heavy, flashback); literal description first; proposed framing effect; no literal-event, rule or diagnostic inference by default |
| Lettering `MMC-L-nnnn` | Manga exact region; source-language form, ruby and quote status; class (speech, thought, narration caption, explanatory caption, diegetic writing, sound or state effect, technique-name callout); attribution as supported; minimal excerpt and gloss; channel limits |
| Sensitive framing `MMC-SF-nnnn` | Lane; exact locator; participants with ages only as the text states them; kind (combat or injury, danger, coercion, romantic or sexual framing, fan-service framing); depiction level (depicted, recalled, reported); minimal non-explicit description; comic, romantic, erotic, relational and ethical functions kept apart; evidence label; linked ETHICS claims |
| Pattern `MMC-FP-nnnn` | Proposed relation; lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby, OCR of image-rendered text, diagrams or small lettering, and remembered adaptation lines are not exact verification. Sound and state effects can describe manner or atmosphere rather than audible events. Heightened or comic rendering is described first; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it. A drawn magical effect is a visualization, not evidence of how a rule works. Sensitive material is described at the minimum non-explicit level the claim needs, and explicit images and excerpts stay in the evidence plane.

## Channel and update rules

Every claim separates what the text or page shows, what a narrator, focalizer, explainer or speaker asserts and what the analyst infers. A focalized detail is evidence of the focalizer's perception before it is evidence of the world; an explanation given by a character is that character's account before it is a rule; narrated withholding is a disclosure choice, not an event. Ruby base and reading are separate layers; neither is silently preferred. Illustrations and manga designs are separate visual witnesses and never override the prose. A manga form record describes the manga; a comparison with the novel requires an accepted correspondence record. Patterns start only after recurrence; a familiar light-novel or comic convention, or a habit a reader associates with the earlier Mahouka works, may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness, render or extraction route invalidates unverified wording, ruby and form claims until mapped. At each checkpoint, test whether adaptation memory, translation wording, franchise familiarity or general genre expectation has shaped any narration, gloss or form claim and downgrade what the source does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MMC-FA-001 | No prose section, illustration, page or lettering inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| MMC-FA-002 | Ruby and typography preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, gloss or typography claim |
| MMC-FA-003 | Possible image-rendered text or diagrams in novel packages | NOT_ASSESSED | Classify spine members; route any image-rendered prose or diagram to STILL_IMAGE inspection |
| MMC-FA-004 | Manga layout, facing pages, colour and effect rendering unverified | NOT_ASSESSED | Verify before any spread, page-turn, colour or effect claim |
| MMC-FA-005 | Extra-material and manga form relationship to the novel main text unassessed | NOT_ASSESSED | Compared only after the component-placement and adaptation-correspondence gates |
| MMC-FA-006 | Anime, other adaptations, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MMC-FH-001 | 2026-12-11 | Initialized narration and exposition, ruby/gloss, typography, invented-term, illustration, manga page-form, rendering, lettering, sensitive-framing and pattern schemas | No narration, text or form finding |
