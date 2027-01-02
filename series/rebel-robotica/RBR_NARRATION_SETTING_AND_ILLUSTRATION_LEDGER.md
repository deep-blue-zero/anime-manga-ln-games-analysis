---
title: "RE:BEL ROBOTICA — narration, setting and illustration"
series: rebel-robotica
artifact_id: RBR_NARRATION_SETTING_AND_ILLUSTRATION_LEDGER
artifact_type: narration_and_illustration_ledger
generation: RBR-G1
version: "1.0"
status: canonical
authority_scope: "Narration-segment, reliability, interiority, setting-rule, disclosure, wordplay, illustration, paratext, content-flag and pattern schemas; zero observations"
source_boundary: "Japanese light-novel main volume and zero volume (RE:BEL ROBOTICA, RE:BEL ROBOTICA 0) metadata verified; no narrative admission or inspection"
canonical_home: series/rebel-robotica/RBR_NARRATION_SETTING_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, setting and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode and chapter structure verified (main / ZR) | NONE / NONE | Not assumed from genre convention or shared across lanes |
| Narration segments / interiority chains | 0 / 0 | No narrator or focalizer identified |
| Setting-rule records | 0 | No claimed or demonstrated rule; machines and robotics are a title expectation only |
| Disclosure records | 0 | No reveal recorded |
| Wordplay and ruby records | 0 | No source wording inspected; the RE:BEL/レベル title reading is noted as a question only |
| Illustration / paratext records | 0 / 0 | Image counts not reported by the manifests; all unclassified |
| Content flags | 0 | No content observed |
| Patterns | 0 | Recurrence unassessed |
| Adaptation, companion-work, translation or other-work comparison | OUT_OF_SCOPE | No comparison claim |

This ledger preserves who narrates and through whose perception each section is filtered, how represented thought is granted, what the setting is claimed or shown to do, what the text discloses to whom and when, where source-language wording carries meaning, and how illustrations and paratext sit beside the prose, for both lanes with their lane recorded. Full reading or study prose owns the explanation; a row cannot make a reading true, a rule real or a pattern meaningful by naming it. If the first review in a lane finds no governing setting rules, the setting-rule schema stays empty for that lane, the decision is recorded in the history table, and the ledger continues as a narration, disclosure and illustration ledger there.

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `RBR-N-nnnn` | Lane/witness/volume/chapter/spine/paragraph range; narrative mode (FIRST_PERSON/CLOSE_THIRD/FREE_INDIRECT/OMNISCIENT/ALTERNATING/EMBEDDED_DOCUMENT/LOG_OR_SYSTEM_TEXT/AMBIGUOUS); narrator and focalizer (person key or UNKNOWN); temporal stance (simultaneous, retrospective, unclear); reader address present; access the narrator demonstrably has; what the narration withholds and where it is later disclosed; known limits; evidence label and confidence; full reading anchor |
| Reliability act `RBR-RA-nnnn` | Segment ID; exact assertion; kind (event report, motive attribution, self-assessment, judgment of another, claim about how the setting works, reported sensor or stored data); textual evidence that agrees or diverges; what the narrator may want to be true, as inference; status (CORROBORATED/UNCORROBORATED/CONTRADICTED_BY_TEXT/OPEN) |
| Interiority chain `RBR-IC-nnnn` | Subject; lane; locator range; links (circumstance, perceived evidence, appraisal, affect, options, choice, consequence, revision) each marked EXPLICIT/INFERRED/NOT_SHOWN; access route (own narration, focalized third, reported, displayed output, inferred from conduct); related state/edge/claim IDs |
| Setting rule `RBR-W-nnnn` | Lane; proposition about how a technology, machine, institution, law, company, faction, place or practice works; source layer (CLAIMED by named speaker with knowledge and motive / NARRATED with the narrator's knowledge at that point / DEMONSTRATED / INFERRED / LABEL); scope and conditions; supporting locators; demonstrations and apparent exceptions; who in-world believes it; strongest alternative; status (OPEN/SUPPORTED/CONTESTED/CONTRADICTED); related entity-status, knowledge and claim records |
| Disclosure `RBR-D-nnnn` | Lane; what is disclosed; to whom (named character, reader only, both); channel (dialogue, narration, document, log, recollection, demonstration, confession, change of narrator); disclosing voice and their knowledge; first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; whether the other lane is needed to understand it (then linked to a CONTINUITY question, never silently filled) |
| Wordplay/ruby `RBR-WP-nnnn` | Exact locator; base text and reading as printed; class (pun, double reading, deliberate gloss, title word, Latin-letter term, katakana loanword, in-world coinage, designation or model name, address play, other); senses available with the passage's own disambiguating context; quote status; minimal excerpt and labeled gloss; competing sense |
| Illustration `RBR-I-nnnn` | Lane/witness/image occurrence; class (cover, colour insert, frontispiece, interior, character or mechanism introduction, other); placement relative to the depicted scene (before, within, after, unplaced); literal description; persons or machines identified only where the prose or a caption supports it; agreement or divergence with the prose; spoiler horizon; evidence label |
| Paratext `RBR-PX-nnnn` | Locator; class (table of contents, glossary, setting introduction, afterword, author note, commentary, preview, advertisement, colophon); speaker status (creator statement, in-world document, publisher); admitted to narrative projection YES/NO with reason; setting claims it makes, kept at the PARATEXT layer until the prose bears them out; spoiler horizon |
| Content flag `RBR-CF-nnnn` | Locator range; category (violence, coercion, destruction or disabling of a being, romantic, sexual, self-harm, other); description level allowed (minimum needed for the claim); consent, knowledge, power and control variables where relevant; dramatic/relational/ethical function kept separate; related claim IDs |
| Pattern `RBR-NP-nnnn` | Proposed relation across segments, chains, rules, disclosures, wordplay or images; lane scope; checked scope; occurrence IDs; counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Search hits and extracted text that drops ruby or normalizes characters are not exact verification, and wording remembered from a translation, an adaptation or a summary is not source text. An illustration is described literally first; any psychological, relational or mechanical meaning remains inference and never overrides the prose. Content flags route to locators instead of repeating content.

## Channel and update rules

Every claim separates what the narration asserts, what the focal character perceives, what another person reports, what the text as a whole establishes and what the analyst infers. A rule stated by one character, a document or the narrator is that voice's account; it becomes DEMONSTRATED only when a depicted event shows it operating, and general only when demonstrations and checked exceptions support it. LABEL records an in-world name for a technology, practice or phenomenon without implying a mechanism. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure; otherwise it is RETROSPECTIVE. Patterns start only after recurrence; a familiar robot-fiction device may be routine genre design rather than meaning specific to this work. Rules, disclosures and patterns stay within their lane until an accepted CONTINUITY claim joins them.

Append consequential records within the accepted volume transaction. When a later chapter recasts an earlier account, append a reliability act and the revised status; the earlier records and the earlier chapter's freeze remain. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or extraction route invalidates unverified locators, wording, ruby and Latin-letter claims until mapped. At each checkpoint, test whether the title's wording, robot-fiction convention, the other lane, the creators' other works or an outside summary has shaped any narration, setting, disclosure or illustration record, reread records at their own horizons, and downgrade what the admitted text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| RBR-NA-001 | No prose, ruby, Latin-letter text or illustrations inspected in either lane | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| RBR-NA-002 | Narrative mode, chapter structure and layout unverified in both lanes | NOT_ASSESSED | First inspection in each lane confirms or revises unit definition and locator grammar |
| RBR-NA-003 | Setting rules, machines and entity status unverified; title expectation only | NOT_ASSESSED | First review in each lane confirms, revises or closes the setting-rule and entity-status schemas |
| RBR-NA-004 | Story relationship between the lanes unassessed | NOT_ASSESSED | CONTINUITY claims from the second lane's first reading onward |
| RBR-NA-005 | Adaptations, companion works, translations and other works not supplied | SOURCE_SCOPE_LIMIT | No comparison claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| RBR-NH-001 | 2027-01-02 | Initialized narration, reliability, interiority, setting-rule, disclosure, wordplay, illustration, paratext, content-flag and pattern schemas for two lanes | No narration, setting, voice or illustration finding |
