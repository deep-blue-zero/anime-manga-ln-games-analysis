---
title: "An Autumn in Amber, a Zero-Second Journey — narration, voice and illustration"
series: an-autumn-in-amber
artifact_id: AIA_NARRATION_VOICE_AND_ILLUSTRATION_LEDGER
artifact_type: narration_and_illustration_ledger
generation: AIA-G1
version: "1.0"
status: canonical
authority_scope: "Narration-segment, reliability, interiority, wordplay, illustration, paratext, content-flag, owner-flag and pattern schemas; zero observations"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/an-autumn-in-amber/AIA_NARRATION_VOICE_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, voice and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode, temporal stance and chapter structure verified | NONE | Not assumed from genre convention |
| Narration segments / interiority chains | 0 / 0 | No narrator or focalizer identified |
| Wordplay and ruby records | 0 | No source wording inspected |
| Illustration / paratext records | 0 / 0 | Image count not recorded by the import; layout unverified |
| Content flags / open owner flags | 0 / 0 | No content observed; gate in force |
| Patterns | 0 | Recurrence unassessed |
| Adaptation, translation or other-work comparison | OUT_OF_SCOPE | No comparison claim |

This ledger preserves who narrates, from what point in time, and through whose perception each section is filtered; how represented thought is granted; where source-language wording carries meaning; how illustrations and paratext sit beside the prose; and where material under the method's [age, consent and sensitive-content gate](AIA_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) lies, so later work can route to it without repeating it. Full reading or study prose owns the explanation; a row cannot make a reading true or a pattern real by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `AIA-N-nnnn` | Witness/volume/chapter/spine/paragraph range; narrative mode (FIRST_PERSON/CLOSE_THIRD/FREE_INDIRECT/OMNISCIENT/ALTERNATING/EMBEDDED_DOCUMENT/AMBIGUOUS); narrator and focalizer (person key or UNKNOWN); temporal stance (simultaneous, retrospective, unclear) and the narrating moment's position in story time and in the narrator's lived time where the text establishes them, with time-ledger IDs; reader address present; access the narrator demonstrably has; known limits; evidence label and confidence; full reading anchor |
| Reliability act `AIA-RA-nnnn` | Segment ID; exact assertion; kind (event report, time placement, count of days or span, place identification, motive attribution, self-assessment, judgment of another); textual evidence that agrees or diverges; what the narrator may want to be true, as inference; status (CORROBORATED/UNCORROBORATED/CONTRADICTED_BY_TEXT/OPEN) |
| Interiority chain `AIA-IC-nnnn` | Subject; locator range; links (circumstance, perceived evidence, appraisal, affect, options, choice, consequence, revision) each marked EXPLICIT/INFERRED/NOT_SHOWN; access route (own narration, focalized third, reported, inferred from conduct); related state/edge/time-ledger/claim IDs |
| Wordplay/ruby `AIA-W-nnnn` | Exact locator; base text and reading as printed, with numeral width and script form; class (pun, double reading, deliberate gloss, title word, time, number, colour or season word, place name, name, address play, dialect, other); senses available with the passage's own disambiguating context; quote status; minimal excerpt and labeled gloss; competing sense |
| Illustration `AIA-I-nnnn` | Witness/image occurrence; class (cover, colour insert, frontispiece, interior, map, character introduction, image-rendered text, other); placement relative to the depicted scene (before, within, after, unplaced); literal description, or category and locator only where the gate restricts it; persons identified only where the prose or a caption supports it; agreement or divergence with the prose; spoiler horizon; content-flag reference or NONE; evidence label |
| Paratext `AIA-PX-nnnn` | Locator; class (table of contents, afterword, author note, bonus story, preview, advertisement, colophon); speaker status (creator statement, in-world, publisher); admitted to narrative projection YES/NO with reason; bibliographic facts it establishes (creator roles, label, date, title form) for the source inventory; spoiler horizon |
| Content flag `AIA-CF-nnnn` | Locator range; neutral category (for example age and consent framing; adult-minor power asymmetry; sexual content handling and its framing; romantic framing involving a minor or a person of unknown age; agency and consent of a person who cannot perceive or respond; coercion; violence; self-harm; other); participants by person key with each one's age status from the person ledger; narrational channel (narration, dialogue, thought, illustration, paratext); framing function the text gives it (presented, implied, reported, recalled, rendered comically, condemned in-text, unresolved); description level allowed (NONE where any participant is a minor or of unknown age; minimum needed for the claim where all are established adults); consent, knowledge, power and age variables as labels only; related claim IDs; owner flag ID or NOT_REQUIRED with reason |
| Owner flag `AIA-OF-nnnn` | Content-flag ID; date raised; tranche or volume transaction that lists it; status (RAISED / ACKNOWLEDGED_BY_OWNER with reference); note in neutral category terms only |
| Pattern `AIA-NP-nnnn` | Proposed relation across segments, chains, wordplay or images; checked scope; occurrence IDs; counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Search hits and extracted text are not exact verification, and wording remembered from a translation or summary is not source text. An illustration is described literally first, except where the gate restricts it; any psychological or relational meaning remains inference and never overrides the prose. Content flags route to locators instead of repeating content. A content flag involving a minor or a person of unknown age always raises an owner flag; no field of either record describes, paraphrases or quotes the flagged material.

## Channel and update rules

Every claim separates what the narration asserts, what the focal character perceives, what another person reports, what the text as a whole establishes and what the analyst infers. A retrospective narrator's knowledge of later events is recorded as access, not assumed to be shared with the focal character at the scene's horizon. Patterns start only after recurrence; a familiar narrative habit may be routine style rather than characterization.

Append consequential records within the accepted unit transaction. When a later chapter recasts an earlier account, append a reliability act and the revised status; the earlier records and the earlier tranche's freeze remain. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness invalidates unverified locators and wording claims until mapped. A later change in a person's age status re-evaluates the flags that depend on it by appended revision, never by deletion. At each checkpoint, test whether the title's wording, genre expectation, the author's other works or an outside summary has shaped any narration, wordplay or illustration record, and downgrade what the admitted text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| AIA-NA-001 | No prose, ruby or illustrations inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| AIA-NA-002 | Narrative mode, temporal stance, chapter structure and layout unverified | NOT_ASSESSED | First inspection confirms or revises unit definition and locator grammar |
| AIA-NA-003 | Ages of people in the story unknown; content unassessed | GATE_IN_FORCE | Content and owner flags per the method gate from the first inspected passage |
| AIA-NA-004 | Adaptations, translations and other works not supplied | SOURCE_SCOPE_LIMIT | No comparison claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| AIA-NH-001 | 2027-01-02 | Initialized narration, reliability, interiority, wordplay, illustration, paratext, content-flag, owner-flag and pattern schemas | No narration, voice or illustration finding |
