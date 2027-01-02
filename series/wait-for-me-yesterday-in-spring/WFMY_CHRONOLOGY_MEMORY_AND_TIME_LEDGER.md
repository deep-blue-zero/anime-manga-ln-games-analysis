---
title: "Wait For Me Yesterday in Spring — chronology, memory and time"
series: wait-for-me-yesterday-in-spring
artifact_id: WFMY_CHRONOLOGY_MEMORY_AND_TIME_LEDGER
artifact_type: longitudinal_ledger
generation: WFMY-G1
version: "1.0"
status: canonical
authority_scope: "Chronology-anchor, event-placement, memory-account and conditional displacement, experiential-order, knowledge-use, temporal-rule and alteration schemas; zero records"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/wait-for-me-yesterday-in-spring/WFMY_CHRONOLOGY_MEMORY_AND_TIME_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Chronology, memory and time

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Non-linear treatment of time verified | NONE | Title wording and an unchecked general-knowledge expectation only |
| Chronology anchors / event placements | 0 / 0 | No story-time finding |
| Memory accounts | 0 | No recollection or flashback finding |
| Displacements / experiential-order positions | 0 / 0 | Conditional; no displacement finding |
| Knowledge uses out of order | 0 | Conditional; no finding |
| Temporal-rule statements | 0 | Conditional; no rule finding |
| Alterations | 0 | Conditional; no finding |
| Adaptation, translation, summary and other-work timelines | OUT_OF_SCOPE | Never evidence of an event, a date, an order or a rule |

This ledger preserves where each consequential event stands in discourse order, story chronology and each person's experiential order; what is recalled, by whom and how; and, if the text displaces anyone in time, what moves, what carries across, who knows, what rules the text establishes and what changes. Full reading or study prose owns the explanation of motive and consequence; a row cannot make an event, a date, a memory or a rule true by recording it.

The displacement, experiential-order, knowledge-use, temporal-rule and alteration schemas are conditional. If the first inspection shows that the text presents time as linear, they stay empty, the decision is recorded in the history table with its review reference, and the ledger continues as a chronology and memory ledger. Chronology anchors, event placements and memory accounts are needed in any case.

Records involving material the method's [age, consent and sensitive-content gate](WFMY_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) restricts carry only a neutral category, a locator and the content-flag reference.

## Record schemas

| Record / key | Required fields |
|---|---|
| Chronology anchor `WFMY-CT-nnnn` | Date, day, weekday, season, time of day, age statement or datable event used as anchor; source form with script and ruby; who states it (narrator, character, document, object); how established; events anchored; conflicts with other anchors; locators; status (TEXT_ESTABLISHED / STATED_BY_CHARACTER / INFERRED / CONFLICTING / UNRESOLVED) |
| Event placement `WFMY-EP-nnnn` | Event as the text presents it (minimum description); discourse position (chapter/spine/paragraph); story-time position with its anchor IDs; experiential position for each participating person where it differs; how presented (depicted, narrated summary, memory account, report, document); placement basis and confidence; rival placement; linked claims |
| Memory account `WFMY-MEM-nnnn` | Rememberer; event recalled and its placement ID if any; channel (narration, thought, flashback scene, speech, written record); horizon at which it is given; quote status and brief gloss; corroboration status (UNCORROBORATED / CORROBORATED_BY_TEXT / CONTRADICTED / PARTLY_CORROBORATED); whether the event was also depicted at an earlier horizon; later accounts that add to, revise or contradict it; REVEALED_NOT_NEW where it discloses the past for the first time; locators; linked claims |
| Displacement `WFMY-TD-nnnn` (conditional) | Subject; from-point and to-point in story time as the text establishes them; how the text marks it (heading, date, season, waking, arrival, narration, other); how the reader meets it (depicted, summarized, recalled, reported); what the subject reports or believes was kept (memories, knowledge, objects, bodily condition, feelings) versus what the text establishes was kept; mechanism or cause as stated, by whom, versus as established; others' awareness; linked rule, knowledge-use and claim IDs; locators; confidence |
| Experiential-order position `WFMY-PT-nnnn` (conditional) | Subject; the subject's own ordinal sequence of lived spans as the text establishes it; each span's story-time range with anchor IDs; transitions (displacement IDs); gaps and unplaced spans; basis; rival ordering; linked claims |
| Knowledge use `WFMY-KU-nnnn` (conditional) | Subject; knowledge carried from the subject's past about events in the world's future, with its basis (depicted experience, memory account); when and how it is used (warning, avoidance, preparation, concealment, persuasion, inaction, other); action taken; whether the expected event then occurs, is averted, changes or cannot be tested; who else learns of it; locators; linked person-ledger knowledge, alteration and claim IDs |
| Temporal-rule statement `WFMY-TR-nnnn` (conditional) | Scope (cause, trigger, direction, span, what carries over, who is affected, who remembers, limits, how it ends); exact locator; who states it (narrator, character, document, outcome); source-language form, quote status and gloss; status (TEXT_ESTABLISHED by authoritative narration or consistent outcome / STATED_BY_CHARACTER / EXPLAINED_BY_ANOTHER_CHARACTER / BELIEVED / GUESSED / CONTRADICTED / AMBIGUOUS); supporting or contrary evidence; rival reading |
| Alteration `WFMY-ALT-nnnn` (conditional) | Later-horizon event with locator; earlier depicted or recalled counterpart with its ID; difference as observed; proposed cause (DISPLACED_PERSON_INTERVENTION / OTHER_AGENT_CHOICE / KNOWLEDGE_CHANGE / CHANCE / UNEXPLAINED / ACCOUNT_ERROR / UNRESOLVED) with the evidence for it; who notices and how; consequence for people and relationships; rival account; linked claims |
| Pattern `WFMY-TP-nnnn` | Proposed recurring relation (a disclosure structure, a recurring use of carried knowledge, a recurring season or date anchor, a recurring kind of alteration); checked scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's, a date's or a recollection's wording is load-bearing only when EXACT_VERIFIED, with ruby layers and script forms kept. A character's statement of a temporal rule, a theory of why displacement happens, an explanation another character gives and a recollection are accounts until narration, corroboration or outcome supports them. The analyst's own judgment of whether a sequence or rule is consistent stays labeled EVALUATION.

## Channel and update rules

Every claim separates what the text establishes, what a narrator summarizes, what a character remembers or asserts and what the analyst infers. An event is placed in story time by an accepted placement record, never by where it appears in the volume. A depicted event is recorded at its own horizon; a later recollection of it appends a memory-account record and never rewrites what the earlier passage established. An alteration needs both a located later event and a located earlier counterpart, depicted or recalled; the absence of a recollection is not evidence that nothing differed. A rule established for one displacement is not assumed for another unless the text says so. Season words are placed as season, name or figure only from their own passage. Knowledge of time-travel conventions in other works, and of any adaptation, is CONTEXT and cannot establish an event, an order, a rule, a memory or a character's knowledge. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether the title's wording, genre expectation, time-travel conventions, an outside summary or the author's other works have shaped any placement, memory, displacement or rule record, and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| WFMY-CTA-001 | No passage inspected for chronology, memory or time | NOT_INSPECTED | Actual inspected text with ruby and script forms preserved |
| WFMY-CTA-002 | Non-linear treatment of time is an expectation from the title's wording and unchecked general knowledge | NOT_ASSESSED | First inspection confirms, revises or retires the conditional schemas' expected use |
| WFMY-CTA-003 | Story-time anchors (dates, seasons, ages) unknown | NOT_ASSESSED | Anchors recorded only as stated, with the stating narrator or character, and checked for conflict |
| WFMY-CTA-004 | Adaptations, translations, summaries and other works not supplied | SOURCE_SCOPE_LIMIT | No event, order, date, rule or name from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| WFMY-CTH-001 | 2027-01-02 | Initialized chronology-anchor, event-placement, memory-account, pattern and conditional displacement, experiential-order, knowledge-use, temporal-rule and alteration schemas | No chronology, memory or time finding |
