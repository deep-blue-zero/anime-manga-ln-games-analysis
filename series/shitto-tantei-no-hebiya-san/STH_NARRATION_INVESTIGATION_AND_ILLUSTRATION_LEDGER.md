---
title: "Shitto Tantei no Hebiya-san — narration, investigation and illustration"
series: shitto-tantei-no-hebiya-san
artifact_id: STH_NARRATION_INVESTIGATION_AND_ILLUSTRATION_LEDGER
artifact_type: narration_investigation_and_illustration_ledger
generation: STH-G1
version: "1.0"
status: canonical
authority_scope: "Narration-segment, reliability, interiority, case, clue, inference, wordplay, illustration, paratext, content-flag and pattern schemas; zero observations"
source_boundary: "Japanese light-novel volumes 01-03 import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/shitto-tantei-no-hebiya-san/STH_NARRATION_INVESTIGATION_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, investigation and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode and chapter structure verified | NONE | Not assumed from genre convention |
| Narration segments / reliability acts / interiority chains | 0 / 0 / 0 | No narrator or focalizer identified |
| Cases / clues / inference chains | 0 / 0 / 0 | Whether the text contains investigation is unverified; conditional dimension |
| Wordplay and ruby records | 0 | No source wording inspected |
| Illustration / paratext records | 0 / 0 | Image content suggested by package size only; none classified |
| Content flags / owner flags | 0 / 0 | No content observed |
| Patterns | 0 | Recurrence unassessed |
| Adaptation, translation or other-work comparison | OUT_OF_SCOPE | No comparison claim |

This ledger preserves who narrates and through whose perception each section is filtered, how represented thought is granted, what the reader is told about any inquiry and when, where source-language wording carries meaning, and how illustrations and paratext sit beside the prose. Full reading or study prose owns the explanation; a row cannot make a reading true, a solution correct or a pattern real by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `STH-N-nnnn` | Witness/volume/chapter/spine/paragraph range; narrative mode (FIRST_PERSON/CLOSE_THIRD/FREE_INDIRECT/OMNISCIENT/ALTERNATING/EMBEDDED_DOCUMENT/AMBIGUOUS); narrator and focalizer (person key or UNKNOWN); temporal stance (simultaneous, retrospective, unclear); reader address or comic aside present; access the narrator demonstrably has; known limits; evidence label and confidence; full reading anchor |
| Reliability act `STH-RA-nnnn` | Segment ID; exact assertion; kind (event report, motive attribution, emotion attribution, self-assessment, judgment of another, deduction); textual evidence that agrees or diverges; what the narrator may want to be true, as inference; status (CORROBORATED/UNCORROBORATED/CONTRADICTED_BY_TEXT/OPEN) |
| Interiority chain `STH-IC-nnnn` | Subject; locator range; links (circumstance, perceived evidence, appraisal, affect, options, choice, consequence, revision) each marked EXPLICIT/INFERRED/NOT_SHOWN; access route (own narration, focalized third, reported, inferred from conduct); related state/edge/appraisal/claim IDs |
| Case `STH-K-nnnn` | Opening locator; who poses the question and to whom; the question as the text frames it (brief Japanese, labeled gloss); investigator(s) by person key; stakes for named people; status (OPEN/SOLVED_IN_TEXT/ABANDONED/UNRESOLVED); solution locator; who states the solution; confirmation beyond that statement (NONE or its locator and kind); related clue, inference and claim IDs |
| Clue `STH-CL-nnnn` | Case ID; locator where the reader is shown it; what is shown, described literally; who in the scene perceives it; presentation (plain, in passing, withheld by the narration, illustration only); disclosure status (DISCLOSED_BEFORE_SOLUTION/WITHHELD_UNTIL_SOLUTION/INTRODUCED_AT_SOLUTION/UNCLEAR); later-significance locator; evidence label |
| Inference chain `STH-D-nnnn` | Case ID; reasoner by person key; premises with locators and clue IDs; stated conclusion; gaps or leaps; alternatives the text raises or leaves open; confirmation source (NONE, confession, independent evidence, later events) with locator; status (CONFIRMED_BY_TEXT/UNCONFIRMED/CONTRADICTED_BY_TEXT/OPEN) |
| Wordplay/ruby `STH-W-nnnn` | Exact locator; base text and reading as printed; class (pun, double reading, deliberate gloss, title word, name play, address play, dialect, other); senses available with the passage's own disambiguating context; quote status; minimal excerpt and labeled gloss; competing sense |
| Illustration `STH-I-nnnn` | Witness/image occurrence; class (cover, colour insert, frontispiece, interior, character introduction, other); placement relative to the depicted scene (before, within, after, unplaced); literal description, or class and content-flag reference only where the sensitive-content gate applies; persons identified only where the prose or a caption supports it; agreement or divergence with the prose; spoiler horizon (including any case solution it discloses); evidence label |
| Paratext `STH-PX-nnnn` | Locator; class (table of contents, afterword, author note, bonus story, preview, advertisement, colophon); speaker status (creator statement, in-world, publisher); admitted to narrative projection YES/NO with reason; spoiler horizon |
| Content flag `STH-CF-nnnn` | Locator range; neutral category (age and consent framing, adult-minor power asymmetry, sexual content handling and its framing, romantic framing, coercion, surveillance and privacy intrusion framing, violence, self-harm, other); participants by person key with their age status from the identity record; minor_or_unknown_age_involved (YES/NO/UNKNOWN; NO only where the text states that every participant is an adult); description level allowed (framing-only where YES or UNKNOWN; otherwise the minimum needed for the claim); how the text frames the material (narrative stance, comic or serious treatment, consequence), in neutral terms; consent, knowledge and power variables where relevant; owner_flag (RAISED/NOT_REQUIRED) with date and the owner's direction once given; related claim IDs |
| Pattern `STH-NP-nnnn` | Proposed relation across segments, chains, cases, wordplay or images; checked scope; occurrence IDs; counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Search hits and extracted text are not exact verification, and wording remembered from a translation or summary is not source text. An illustration is described literally first; any psychological or relational meaning remains inference and never overrides the prose or establishes anyone's age. Content flags route to locators instead of repeating content. A flag with minor_or_unknown_age_involved YES or UNKNOWN never carries a description, quotation or paraphrase of the material, only its neutral category, locator, framing and owner flag.

## Channel and update rules

Every claim separates what the narration asserts, what the focal character perceives, what another person reports, what an investigator concludes, what the text as a whole establishes and what the analyst infers. A narrator's comic exaggeration or self-deprecation is framing with its own evidence label. A solution stated within the story is an inference record with its confirmation status, not a fact about the story-world until the text confirms it. Patterns start only after recurrence; a familiar narrative habit may be routine style rather than characterization.

Append consequential records within the accepted volume transaction. When a later chapter recasts an earlier account or overturns a solution, append a reliability act or inference record and the revised status; the earlier records and the earlier chapter's freeze remain. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness invalidates unverified locators and wording claims until mapped. A change in any participant's age status triggers review of every content flag naming that person. At each checkpoint, test whether the title's wording, genre expectation, the creators' other works or an outside summary has shaped any narration, case, appraisal or illustration record, and downgrade what the admitted text does not support. If the first role-gap review finds no recurring investigation, the case, clue and inference schemas close as NOT_APPLICABLE with that review's reference.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| STH-NA-001 | No prose, ruby or illustrations inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| STH-NA-002 | Narrative mode, chapter structure, layout and image content unverified | NOT_ASSESSED | First inspection confirms or revises unit definition and locator grammar |
| STH-NA-003 | Presence of investigation unverified | CONDITIONAL | First role-gap review keeps the case schemas or closes them NOT_APPLICABLE |
| STH-NA-004 | Ages of all persons unknown | AGE_GATE_ACTIVE | Sensitive-content and age gate applies until the text establishes each person's age status |
| STH-NA-005 | Adaptations, translations and other works not supplied | SOURCE_SCOPE_LIMIT | No comparison claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| STH-NH-001 | 2027-01-02 | Initialized narration, reliability, interiority, case, clue, inference, wordplay, illustration, paratext, content-flag and pattern schemas | No narration, investigation, voice or illustration finding |
