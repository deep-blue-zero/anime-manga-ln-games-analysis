---
title: "Ai toka Koi toka, Kudaranai — narration, text and illustration"
series: ai-toka-koi-toka-kudaranai
artifact_id: AKK_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER
artifact_type: text_and_visual_form_ledger
generation: AKK-G1
version: "1.0"
status: canonical
authority_scope: "Focalization, narration, stance and love-vocabulary, ruby/gloss, typography, illustration, title-and-motif, sensitive-framing with owner flag and pattern schemas; zero observations"
source_boundary: "Japanese light-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/ai-toka-koi-toka-kudaranai/AKK_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, text and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode, focalizers and temporal stance verified | NONE | No section inspected; whether chapters alternate narrators is unverified |
| Stance and love-vocabulary records | 0 | Whose stance the title voices is unverified |
| Ruby, emphasis and bracket handling verified in the inspection route | NONE | No gloss pattern observed; package titles carry no ruby |
| Image-rendered text verified or excluded | NONE | Image counts not recorded; unverified |
| Illustrations inventoried / inspected | 0 / 0 | No illustration findings |
| Title and motif records | 0 | Title cues are hypotheses |
| Sensitive-framing records / owner flags raised | 0 / 0 | No findings |
| Adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No adaptation or edition-variant claim |

This ledger preserves narration, focalization, temporal stance and narrated withholding; voiced stances toward love and the vocabulary of love and dismissal; ruby and typography; illustrations and apparatus; title and motif cues; and sensitive-framing records with their owner flags. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `AKK-N-nnnn` | Witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, frame, letter, message, document, other); focalizer and how marked; temporal stance (immediate, retrospective, recollection) and the narrating self's later knowledge where shown; change of narrator or focalizer from the previous segment; what the narration withholds or defers and where it is later disclosed (linked disclosure or claim IDs); the narrator's readings of other people's feelings, linked to edges as the narrator's position; reliability notes per act; confidence; rival account |
| Stance `AKK-ST-nnnn` | Exact locator; holder (person key, narrator, group as identified, or UNATTRIBUTED); channel (speech, thought, narration, message, document); addressee and setting; stance as worded in source form; object (love in general, a particular relationship, a feeling, romance as others practise it); function in the scene as shown (conviction, defence, provocation, joke, concealment, UNRESOLVED); conduct that fits or strains it, with locators; prior stance record and change; evidence label; rival account |
| Love vocabulary `AKK-LV-nnnn` | Exact locator; term in source form with ruby (for example 愛, 恋, 好き, 恋愛, 付き合う, くだらない); speaker or narrator layer; referent; sense as the passage establishes it; contrast the passage draws with another term, if any; quote status; minimal gloss; recurrence links. Dictionary or essayistic senses are CONTEXT and are labeled as such |
| Ruby/gloss `AKK-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, foreign or technical reading over a Japanese term, Japanese reading over a foreign term, substitution of another word, invented word, emphasis, joke); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `AKK-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 『』 or 「」, size or weight change, repeated or broken characters, line or page layout, symbol, blank space, message or document formatting, text inside an illustration, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Illustration `AKK-IL-nnnn` | Witness/spine member/image occurrence; class (cover, colour insert, frontispiece, inline, character page, bonus); placement relative to the scene it depicts and spoiler horizon; literal description at the level the claim needs; agreement or tension with the prose; credit if inspected; never overrides prose; described under the age, consent and sensitive-framing gate |
| Title and motif `AKK-TM-nnnn` | Cue (愛 and 恋, くだらない and its holder, the genre expectation, a volume title or chapter title); exact locator where the text invokes it; what the passage establishes; rival readings; linked premise record in the claim ledger; CONFIRMED/REVISED/RETIRED/OPEN at this horizon |
| Sensitive framing `AKK-SF-nnnn` | Exact locator only (no quotation); category (age and consent framing; adult-minor power asymmetry; sexual content handling and its framing; harassment or coercion; violence, self-harm or distress; OTHER); participants by key with each age as stated or UNVERIFIED; depiction level (depicted, summarized, recalled, reported, implied); framing devices the text uses, named as categories; narrative function; comic, romantic, relational and ethical functions kept apart; linked ETHICS claims; owner flag (RAISED/OWNER_REVIEWED with date and reviewer); prior record |
| Pattern `AKK-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby, OCR of image-rendered text and remembered outside wording are not exact verification. Heightened or comic rendering is described first; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it. Sensitive-framing records carry no quotation, no detailed paraphrase and no elaboration of the material, whatever its category; they name what the text frames and how, at category level, and every record touching age and consent framing, adult-minor power asymmetry or sexual content handling raises an owner flag.

## Channel and update rules

Every claim separates what the text shows, what a narrator, focalizer or speaker asserts and what the analyst infers. A focalized detail is evidence of the focalizer's perception before it is evidence of the world; narrated withholding is a disclosure choice, not an event. A stance is its holder's claim; the text's own position on love is a thesis to argue from recurrence and counter-instances, never a reading of the title. Ruby base and reading are separate layers; neither is silently preferred. Illustrations never override the prose. Patterns start only after recurrence; a familiar light-novel or romance convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. An owner flag changes only by appending an OWNER_REVIEWED state with the owner's review reference; it is never cleared by unit acceptance or by an analyst. A changed witness, render or extraction route invalidates unverified wording, ruby and form claims until mapped. At each checkpoint, test whether outside synopses, translation wording or romance-genre expectation has shaped any narration, stance, gloss or form claim and downgrade what the source does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| AKK-FA-001 | No prose section, illustration or apparatus inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| AKK-FA-002 | Ruby and typography preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, gloss or typography claim |
| AKK-FA-003 | Image-rendered text not expected but unverified | NOT_ASSESSED | Classify spine members; route any image-rendered prose to STILL_IMAGE inspection |
| AKK-FA-004 | Holder and uptake of the title's stance unverified | NOT_ASSESSED | First reading records stance and title-and-motif findings; stance records stay empty if the text does not take the stance up |
| AKK-FA-005 | Ages unknown; sensitive framing possible | GATE_ACTIVE | Every age UNVERIFIED until stated; framing level only; owner flag on every instance |
| AKK-FA-006 | Adaptations, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| AKK-FH-001 | 2027-01-02 | Initialized narration, stance, love-vocabulary, ruby/gloss, typography, illustration, title-and-motif, sensitive-framing and pattern schemas | No narration, stance, text or form finding |
