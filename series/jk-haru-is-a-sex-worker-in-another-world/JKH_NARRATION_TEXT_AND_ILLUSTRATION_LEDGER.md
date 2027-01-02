---
title: "JK Haru Is a Sex Worker in Another World — narration, text and illustration"
series: jk-haru-is-a-sex-worker-in-another-world
artifact_id: JKH_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER
artifact_type: narration_and_illustration_ledger
generation: JKH-G1
version: "1.0"
status: canonical
authority_scope: "Focalization, reliability, ruby/gloss, typography, term, illustration and paratext schemas; zero observations"
source_boundary: "Japanese complete-edition novel volumes (unmarked, summer, autumn) metadata verified; no narrative admission or inspection"
canonical_home: series/jk-haru-is-a-sex-worker-in-another-world/JKH_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, text and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode, narrators and focalizers verified | NONE | Not assumed from genre convention; whether the season strands share a narrator is unverified |
| Narration segments / reliability acts | 0 / 0 | No narrator or focalizer identified |
| Ruby, emphasis and bracket handling verified in the inspection route | NONE | Package titles carry no ruby |
| Ruby/gloss, typography and term records | 0 / 0 / 0 | No source wording inspected |
| Image-rendered text verified or excluded | NONE | Spine image counts not recorded |
| Illustration / paratext records | 0 / 0 | Illustration extent and credit unknown |
| Patterns | 0 | Recurrence unassessed |
| Adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No comparison claim |

This ledger preserves who narrates and through whose perception each section is filtered, how a narrator's tone frames events, where source-language wording and ruby carry meaning, and how illustrations and paratext sit beside the prose. Full reading or study prose owns the explanation; a row cannot make a reading true or a pattern real by naming it. Every record carries a strand value (MAIN, SUM or AUT) and follows the method's [content gate](JKH_ANALYTICAL_METHOD.md#content-gate); sensitive material routes to its content flag in the [world, work and content-handling ledger](JKH_WORLD_WORK_AND_CONTENT_HANDLING_LEDGER.md) rather than being described here.

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `JKH-N-nnnn` | Strand; witness/spine member/paragraph span; narrative mode (FIRST_PERSON/CLOSE_THIRD/FREE_INDIRECT/OMNISCIENT/ALTERNATING/EMBEDDED_DOCUMENT/AMBIGUOUS); narrator and focalizer (person key or UNKNOWN); change of focalizer from the previous segment; temporal stance (simultaneous, retrospective, unclear); narrator tone as a framing choice (flat, ironic, comic, detached, other) with evidence label; reader address present; what the narration withholds or defers and where it is later disclosed; access the narrator demonstrably has; confidence; content-flag ID if the segment holds gated material; full reading anchor |
| Reliability act `JKH-RA-nnnn` | Segment ID; exact assertion at a permitted level; kind (event report, motive attribution, self-assessment, judgment of another, account of work terms, origin-world recollection); textual evidence that agrees or diverges; status (CORROBORATED/UNCORROBORATED/CONTRADICTED_BY_TEXT/OPEN) |
| Ruby/gloss `JKH-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, foreign or other-world reading over a Japanese term, Japanese reading over a foreign or other-world term, substitution of another word, invented word, emphasis, joke); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `JKH-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 『』 or 「」, size or weight change, repeated or broken characters, line or page layout, blank space, symbol, document or letter formatting, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Term `JKH-TERM-nnnn` | Source form with ruby; first locator and disclosure point; who uses it and who coins it, if shown; what the text establishes it denotes; variant forms; register (institutional, occupational, other-world, origin-world, slang); translation and adaptation terms explicitly excluded; linked world, institution or work IDs |
| Illustration `JKH-IL-nnnn` | Strand; witness/spine member/image occurrence; class (cover, colour insert, frontispiece, inline, character page, bonus); placement relative to the scene it depicts and spoiler horizon; literal description, or class and locator only where the content gate covers it; persons identified only where prose or caption supports it; agreement or tension with the prose; credit if inspected; never evidence of age; never overrides prose; content-flag ID if any |
| Paratext `JKH-PX-nnnn` | Locator; class (table of contents, afterword, author note, edition note, bonus piece, preview, advertisement, colophon); speaker status (creator statement, in-world, publisher); what it says about the complete edition, if anything, linked to EDITION claims; admitted to narrative projection YES/NO with reason; spoiler horizon |
| Pattern `JKH-NP-nnnn` | Proposed relation across segments, glosses, terms or images; checked scope; occurrence IDs; counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE/EXPLICIT_NOT_TRANSCRIBED. Text extraction that drops ruby, OCR of image-rendered text and wording remembered from a translation, another edition or a synopsis are not exact verification. An illustration is described literally first, unless the content gate limits it to class and locator; any psychological or relational meaning remains inference and never overrides the prose.

## Channel and update rules

Every claim separates what the narration asserts, what the focal character perceives, what another person reports, what the text as a whole establishes and what the analyst infers. A narrator's tone is framing with its own evidence label; it is neither the work's verdict nor a measure of harm. Ruby base and reading are separate layers; neither is silently preferred. Patterns start only after recurrence; a familiar light-novel convention may be routine style rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. When a later section recasts an earlier account, append a reliability act and the revised status; the earlier records and the earlier section's freeze remain. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or extraction route invalidates unverified wording, ruby and illustration claims until mapped. At each checkpoint, test whether the title's wording, genre expectation, another edition, an adaptation or an outside summary has shaped any narration, gloss or illustration record, whether any record exceeds the level the content gate allows, and downgrade what the admitted text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| JKH-NA-001 | No prose, ruby, illustration or apparatus inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| JKH-NA-002 | Ruby and typography preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, gloss or typography claim |
| JKH-NA-003 | Narrative mode, chapter structure and layout of each strand unverified | NOT_ASSESSED | First inspection of each volume confirms or revises unit definition and locator grammar |
| JKH-NA-004 | Image-rendered text and illustration extent unknown | NOT_ASSESSED | Classify spine members; route images to STILL_IMAGE inspection under the content gate |
| JKH-NA-005 | Adaptations, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No comparison claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| JKH-NH-001 | 2027-01-02 | Initialized narration, reliability, ruby/gloss, typography, term, illustration, paratext and pattern schemas | No narration, text or illustration finding |
