---
title: "The Tunnel to Summer, the Exit of Goodbyes — tunnel, time and chronology"
series: the-tunnel-to-summer
artifact_id: TTS_TUNNEL_TIME_AND_CHRONOLOGY_LEDGER
artifact_type: longitudinal_ledger
generation: TTS-G1
version: "1.0"
status: canonical
authority_scope: "Chronology-anchor, event-placement, memory-account, place and pattern schemas and conditional rule-statement, elapsed-time, seeking/recovery and lived-time divergence schemas; zero records"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-tunnel-to-summer/TTS_TUNNEL_TIME_AND_CHRONOLOGY_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Tunnel, time and chronology

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Tunnel's existence, nature and role verified | NONE | Title wording and an unchecked general-knowledge expectation only |
| Chronology anchors / event placements | 0 / 0 | No story-time finding |
| Memory accounts | 0 | No recollection or flashback finding |
| Place records | 0 | No place finding |
| Rule statements (rumour / claim / test / established) | 0 | Conditional; no rule finding |
| Elapsed-time measurements | 0 | Conditional; no duration finding |
| Seeking/recovery records | 0 | Conditional; no finding |
| Lived-time divergences | 0 | Conditional; no finding |
| Film, manga, translation, summary, folklore and other-work accounts | OUT_OF_SCOPE | Never evidence of an event, a date, a duration, a place feature or a rule |

This ledger preserves where each consequential event stands in discourse order, story chronology and each person's lived time; what is recalled, by whom and how; how the tunnel and other recurring places are described; and, if the text gives the tunnel an anomalous role, what is rumoured, claimed, tested and established about it, how much time is measured to pass for whom, what is sought and found, and where people's lived time diverges. Full reading or study prose owns the explanation of motive and consequence; a row cannot make an event, a date, a duration, a memory or a rule true by recording it.

The rule-statement, elapsed-time, seeking/recovery and lived-time divergence schemas are conditional. If the first inspection shows that the text gives the tunnel no anomalous role, they stay empty, the decision is recorded in the history table with its review reference, and the ledger continues as a chronology, place and memory ledger. Chronology anchors, event placements, memory accounts and place records are needed in any case.

Records involving material the method's [age, consent and sensitive-content gate](TTS_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) restricts carry only a neutral category, a locator and the content-flag reference.

## Record schemas

| Record / key | Required fields |
|---|---|
| Chronology anchor `TTS-CT-nnnn` | Date, day, weekday, season, weather, time of day, school term, age statement or datable event used as anchor; source form with script and ruby; who states it (narrator, character, document, device, object); how established; events anchored; conflicts with other anchors; locators; status (TEXT_ESTABLISHED / STATED_BY_CHARACTER / INFERRED / CONFLICTING / UNRESOLVED) |
| Event placement `TTS-EP-nnnn` | Event as the text presents it (minimum description); discourse position (chapter/spine/paragraph); story-time position with its anchor IDs; lived-time position for each participating person where it differs; how presented (depicted, narrated summary, memory account, report, rumour, document); placement basis and confidence; rival placement; linked claims |
| Memory account `TTS-MEM-nnnn` | Rememberer; event recalled and its placement ID if any; channel (narration, thought, flashback scene, speech, written record, object); horizon at which it is given; quote status and brief gloss; corroboration status (UNCORROBORATED / CORROBORATED_BY_TEXT / CONTRADICTED / PARTLY_CORROBORATED); whether the event was also depicted at an earlier horizon; later accounts that add to, revise or contradict it; REVEALED_NOT_NEW where it discloses the past for the first time; household-bond IDs where relevant; locators; linked claims |
| Place `TTS-PL-nnnn` | Place as named or described in the text; features the text gives, each with locator; how it is found or reached; who knows of it and from what source; recurring use; illustration occurrences and their agreement or divergence with the prose; features supplied only by film design, illustration or analyst picture excluded; linked rule and claim IDs |
| Rule statement `TTS-TR-nnnn` (conditional) | Scope (what the place is said to do: time, what it gives back or takes, conditions of entry and exit, who is affected, limits, risk, cost); exact locator; who states it and from what source (hearsay, legend, own test, narration, outcome); source-language form, quote status and gloss; status (RUMOUR / STATED_BY_CHARACTER / THEORIZED / TESTED_BY_CHARACTER with method and result / TEXT_ESTABLISHED by authoritative narration or consistent outcome / CONTRADICTED / AMBIGUOUS); supporting or contrary evidence; rival reading; linked knowledge and claim IDs |
| Elapsed-time measurement `TTS-ET-nnnn` (conditional) | Subject or party; span (entry to exit, or other bounded span); where measured (inside, outside, both); instrument (clock, phone, message or call log, calendar, season, body, narration, other) and who reads it; measured duration as stated, with quote status; any stated rate or ratio and who states it; whether the text's own outcomes corroborate it; computed values kept as EVALUATION with basis, never as stated duration; conflicts with other measurements; locators; linked rule, divergence and claim IDs |
| Seeking/recovery `TTS-SR-nnnn` (conditional) | Person; what the person says they seek, with locator; what others believe they seek; what is found, brought out, lost or left behind as the text establishes it; cost as stated and as shown; who knows; status of the underlying rule (rule-statement ID); household-bond IDs where relevant; consequence for the person and for relationships; rival account; linked claims |
| Lived-time divergence `TTS-PD-nnnn` (conditional) | Parties; each party's lived time across the span as the text establishes it, with elapsed-time IDs; each party's story-time position at the start and end; effect on knowledge, relationships and circumstances as the text shows it; each party's age-status record IDs at each horizon (no age computed from elapsed time); basis; rival account; linked claims |
| Pattern `TTS-TP-nnnn` | Proposed recurring relation (a disclosure structure, a recurring season or weather anchor, a recurring use of the tunnel, a recurring kind of rumour or test, a recurring measurement conflict); checked scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's, a date's, a duration's or a recollection's wording is load-bearing only when EXACT_VERIFIED, with ruby layers and script forms kept. A rumour, a character's theory of what the tunnel does, a test with one result, an explanation another character gives and a recollection are accounts until narration, corroboration or outcome supports them. The analyst's own judgment of whether a sequence, duration or rule is consistent stays labeled EVALUATION.

## Channel and update rules

Every claim separates what the text establishes, what a narrator summarizes, what a character remembers, reports, theorizes or tests and what the analyst infers. An event is placed in story time by an accepted placement record, never by where it appears in the volume. A depicted event is recorded at its own horizon; a later recollection of it appends a memory-account record and never rewrites what the earlier passage established. A duration is recorded as measured, with its instrument and reader; an inside span and an outside span are separate records, and a ratio between them is a claim until the text's outcomes corroborate it. A rule established for one entry is not assumed for another unless the text says so. Season words are placed as season, name or figure only from their own passage. Knowledge of the film, the manga, folklore about places where time runs differently, or other works is CONTEXT and cannot establish an event, an order, a duration, a place feature, a rule, a memory or a character's knowledge. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record; a rule whose status changes (for example from RUMOUR to TEXT_ESTABLISHED or CONTRADICTED) appends a revision and keeps the earlier status at its horizon. At each checkpoint, test whether the title's wording, the film, genre expectation, folklore, an outside summary or the author's other works have shaped any placement, place, rule, duration or memory record, and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| TTS-TTA-001 | No passage inspected for chronology, place, memory or time | NOT_INSPECTED | Actual inspected text with ruby and script forms preserved |
| TTS-TTA-002 | The tunnel's anomalous role is an expectation from the title's wording and unchecked general knowledge | NOT_ASSESSED | First inspection confirms, revises or retires the conditional schemas' expected use |
| TTS-TTA-003 | Story-time anchors (dates, seasons, terms, ages) unknown | NOT_ASSESSED | Anchors recorded only as stated, with the stating narrator or character, and checked for conflict |
| TTS-TTA-004 | Film, manga, translations, summaries, folklore and other works not supplied | SOURCE_SCOPE_LIMIT | No event, order, date, duration, place feature, rule or name from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| TTS-TTH-001 | 2027-01-02 | Initialized chronology-anchor, event-placement, memory-account, place, pattern and conditional rule-statement, elapsed-time, seeking/recovery and lived-time divergence schemas | No chronology, place, memory or time finding |
