---
title: "Playful Relationships — narration, voice and illustration"
series: playful-relationships
artifact_id: PLRL_NARRATION_VOICE_AND_ILLUSTRATION_LEDGER
artifact_type: narration_and_illustration_ledger
generation: PLRL-G1
version: "1.0"
status: canonical
authority_scope: "Narration-segment, interiority, wordplay, illustration, paratext, content-flag and pattern schemas; zero observations"
source_boundary: "Japanese light-novel volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/playful-relationships/PLRL_NARRATION_VOICE_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, voice and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode and chapter structure verified | NONE | Not assumed from genre convention |
| Narration segments / interiority chains | 0 / 0 | No narrator or focalizer identified |
| Wordplay and ruby records | 0 | No source wording inspected |
| Illustration / paratext records | 0 / 0 | 16–18 images per package reported, all unclassified |
| Content flags | 0 | No content observed |
| Patterns | 0 | Recurrence unassessed |
| Adaptation, translation or other-work comparison | OUT_OF_SCOPE | No comparison claim |

This ledger preserves who narrates and through whose perception each section is filtered, how represented thought is granted, where source-language wording carries meaning, and how illustrations and paratext sit beside the prose. Full reading or study prose owns the explanation; a row cannot make a reading true or a pattern real by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `PLRL-N-nnnn` | Witness/volume/chapter/spine/paragraph range; narrative mode (FIRST_PERSON/CLOSE_THIRD/FREE_INDIRECT/OMNISCIENT/ALTERNATING/EMBEDDED_DOCUMENT/AMBIGUOUS); narrator and focalizer (person key or UNKNOWN); temporal stance (simultaneous, retrospective, unclear); reader address or comic aside present; access the narrator demonstrably has; known limits; evidence label and confidence; full reading anchor |
| Reliability act `PLRL-RA-nnnn` | Segment ID; exact assertion; kind (event report, motive attribution, self-assessment, judgment of another); textual evidence that agrees or diverges; what the narrator may want to be true, as inference; status (CORROBORATED/UNCORROBORATED/CONTRADICTED_BY_TEXT/OPEN) |
| Interiority chain `PLRL-IC-nnnn` | Subject; locator range; links (circumstance, perceived evidence, appraisal, affect, options, choice, consequence, revision) each marked EXPLICIT/INFERRED/NOT_SHOWN; access route (own narration, focalized third, reported, inferred from conduct); related state/edge/claim IDs |
| Wordplay/ruby `PLRL-W-nnnn` | Exact locator; base text and reading as printed; class (pun, double reading, deliberate gloss, title word, address play, dialect, other); senses available with the passage's own disambiguating context; quote status; minimal excerpt and labeled gloss; competing sense |
| Illustration `PLRL-I-nnnn` | Witness/image occurrence; class (cover, colour insert, frontispiece, interior, character introduction, other); placement relative to the depicted scene (before, within, after, unplaced); literal description; persons identified only where the prose or a caption supports it; agreement or divergence with the prose; spoiler horizon; evidence label |
| Paratext `PLRL-PX-nnnn` | Locator; class (table of contents, afterword, author note, bonus story, preview, advertisement, colophon); speaker status (creator statement, in-world, publisher); admitted to narrative projection YES/NO with reason; spoiler horizon |
| Content flag `PLRL-CF-nnnn` | Locator range; category (romantic, sexual, coercive, violent, self-harm, other); description level allowed (minimum needed for the claim); consent, knowledge and power variables where relevant; comic/romantic/ethical function kept separate; related claim IDs |
| Pattern `PLRL-NP-nnnn` | Proposed relation across segments, chains, wordplay or images; checked scope; occurrence IDs; counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Search hits and extracted text are not exact verification, and wording remembered from a translation or summary is not source text. An illustration is described literally first; any psychological or relational meaning remains inference and never overrides the prose. Content flags route to locators instead of repeating content.

## Channel and update rules

Every claim separates what the narration asserts, what the focal character perceives, what another person reports, what the text as a whole establishes and what the analyst infers. A narrator's comic exaggeration or self-deprecation is framing with its own evidence label. Patterns start only after recurrence; a familiar narrative habit may be routine style rather than characterization.

Append consequential records within the accepted volume transaction. When a later chapter recasts an earlier account, append a reliability act and the revised status; the earlier records and the earlier chapter's freeze remain. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness invalidates unverified locators and wording claims until mapped. At each checkpoint, test whether the title's wording, genre expectation, the creators' other works or an outside summary has shaped any narration, frame or illustration record, and downgrade what the admitted text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| PLRL-NA-001 | No prose, ruby or illustrations inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| PLRL-NA-002 | Narrative mode, chapter structure and layout unverified | NOT_ASSESSED | First inspection confirms or revises unit definition and locator grammar |
| PLRL-NA-003 | Adaptations, translations and other works not supplied | SOURCE_SCOPE_LIMIT | No comparison claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| PLRL-NH-001 | 2026-12-11 | Initialized narration, reliability, interiority, wordplay, illustration, paratext, content-flag and pattern schemas | No narration, voice or illustration finding |
