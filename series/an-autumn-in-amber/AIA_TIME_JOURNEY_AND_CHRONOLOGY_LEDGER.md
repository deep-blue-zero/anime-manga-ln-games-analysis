---
title: "An Autumn in Amber, a Zero-Second Journey — time, journey and chronology"
series: an-autumn-in-amber
artifact_id: AIA_TIME_JOURNEY_AND_CHRONOLOGY_LEDGER
artifact_type: longitudinal_ledger
generation: AIA-G1
version: "1.0"
status: canonical
authority_scope: "Chronology-anchor, event-placement, memory-account and conditional suspension, time-state, elapsed-time, temporal-rule, effect and route schemas; zero records"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/an-autumn-in-amber/AIA_TIME_JOURNEY_AND_CHRONOLOGY_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Time, journey and chronology

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Stopping or suspension of time verified | NONE | Title wording and an unchecked general-knowledge expectation only |
| Journey verified | NONE | Title wording only |
| Chronology anchors / event placements | 0 / 0 | No story-time finding |
| Memory accounts | 0 | No recollection or flashback finding |
| Suspensions / time-state observations | 0 / 0 | Conditional; no finding of what moves or is still |
| Elapsed-time records | 0 | Conditional; no lived-duration or clock finding |
| Temporal-rule statements | 0 | Conditional; no rule finding |
| Effects of action | 0 | Conditional; no finding |
| Route legs | 0 | Conditional; no place or route finding |
| Adaptation, translation, summary, map-service and other-work timelines or routes | OUT_OF_SCOPE | Never evidence of an event, a date, an order, a place, a route or a rule |

This ledger preserves where each consequential event stands in discourse order, story chronology and each person's lived order; what is recalled, by whom and how; if the text stops or suspends time, what is still, what moves, how much time is lived against the world's clock, what rules the text establishes and what actions change; and, if the text presents a journey, the order of places and how they are reached. Full reading or study prose owns the explanation of motive and consequence; a row cannot make an event, a date, a memory, a place or a rule true by recording it.

The suspension, time-state, elapsed-time, temporal-rule and effect schemas are conditional on the text stopping or suspending time, and the route schema is conditional on the text presenting a journey. If the first inspection shows that the text presents time as running ordinarily, or presents no journey, the relevant schemas stay empty, the decision is recorded in the history table with its review reference, and the ledger continues with what remains. Chronology anchors, event placements and memory accounts are needed in any case.

Records involving material the method's [age, consent and sensitive-content gate](AIA_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) restricts carry only a neutral category, a locator and the content-flag reference.

## Record schemas

| Record / key | Required fields |
|---|---|
| Chronology anchor `AIA-CT-nnnn` | Date, day, weekday, season, time of day, clock reading, age statement or datable event used as anchor; source form with script, numeral width and ruby; who states it (narrator, character, document, object); measure (world clock / lived time / unclear); how established; events anchored; conflicts with other anchors; locators; status (TEXT_ESTABLISHED / STATED_BY_CHARACTER / INFERRED / CONFLICTING / UNRESOLVED) |
| Event placement `AIA-EP-nnnn` | Event as the text presents it (minimum description); discourse position (chapter/spine/paragraph); story-time position with its anchor IDs; lived-time position for each participating person where it differs; place or route-leg ID; how presented (depicted, narrated summary, memory account, report, document); placement basis and confidence; rival placement; linked claims |
| Memory account `AIA-MEM-nnnn` | Rememberer; event recalled and its placement ID if any; channel (narration, thought, flashback scene, speech, written record); horizon at which it is given; quote status and brief gloss; corroboration status (UNCORROBORATED / CORROBORATED_BY_TEXT / CONTRADICTED / PARTLY_CORROBORATED); whether the event was also depicted at an earlier horizon; later accounts that add to, revise or contradict it; REVEALED_NOT_NEW where it discloses the past for the first time; locators; linked claims |
| Suspension `AIA-TS-nnnn` (conditional) | Onset and, if any, end as the text establishes them, each with its clock and lived-time anchors; extent (everywhere, a place, a set of people or things, unclear) as established; how the text marks onset and end (narration, a clock, light, sound, weather, people or objects seen unmoving, other); how the reader meets it (depicted, summarized, recalled, reported); mechanism or cause as stated, by whom, versus as established; what carries over after any end; linked time-state, elapsed-time, rule, effect and claim IDs; locators; confidence |
| Time-state observation `AIA-TO-nnnn` (conditional) | Suspension ID; locator; what the text shows moving and what it shows still (people by key, creatures, objects, machines, water, air, light, sound, weather), each with its observer; whether each is depicted, stated by a narrator, stated by a character or inferred; anything the text leaves unplaced; change from an earlier observation; linked claims |
| Elapsed-time record `AIA-ET-nnnn` (conditional) | Subject or scope; span as the text presents it in lived terms (days, nights, meals, sleep, fatigue, injury, healing, change of light or season) and in world-clock terms, each with its basis; who states any count or span and on what ground; conflicts between measures; status (TEXT_ESTABLISHED / STATED_BY_CHARACTER / ESTIMATED_BY_CHARACTER / INFERRED / CONFLICTING / UNRESOLVED); locators; linked person-state and claim IDs. A stated count is the stater's account until checked |
| Temporal-rule statement `AIA-TR-nnnn` (conditional) | Scope (cause, onset, extent, who or what is exempt, what can be moved or changed, whether effects persist, bodily needs, limits, how it ends); exact locator; who states it (narrator, character, document, outcome); source-language form, quote status and gloss; status (TEXT_ESTABLISHED by authoritative narration or consistent outcome / STATED_BY_CHARACTER / EXPLAINED_BY_ANOTHER_CHARACTER / BELIEVED / GUESSED / CONTRADICTED / AMBIGUOUS); supporting or contrary evidence; rival reading |
| Effect of action `AIA-EF-nnnn` (conditional) | Actor by key; action in the suspended state, described at the minimum level the argument needs; object, place or person affected, with each affected person's capacity to perceive as established; whether the effect is shown persisting, undone or untested, and when; who else learns of it; agency and consent variables as labels where a person is affected; content-flag reference where the gate applies; locators; linked rule and claim IDs |
| Route leg `AIA-RT-nnnn` (conditional) | Leg ordinal; origin and destination as the text names them, in source form with ruby; literal or figurative, with the passages that make it so; means of travel as stated; travellers by key; stated purpose and who states it; duration in lived and in clock terms as stated; what happens at each place (minimum description, linked event placements); real-world identification only where the text names the place, with external geography labelled CONTEXT; locators; status (TEXT_ESTABLISHED / STATED_BY_CHARACTER / INFERRED / UNRESOLVED) |
| Pattern `AIA-TP-nnnn` | Proposed recurring relation (a disclosure structure, a recurring use of the stilled world, a recurring anchor such as a season, colour or light, a recurring kind of place or encounter); checked scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's, a date's, a count's, a place name's or a recollection's wording is load-bearing only when EXACT_VERIFIED, with ruby layers, numeral width and script forms kept. A character's statement of a temporal rule, a theory of why time stopped, an explanation another character gives, a count of days and a recollection are accounts until narration, corroboration or outcome supports them. The analyst's own judgment of whether a sequence, a duration, a route or a rule is consistent stays labeled EVALUATION.

## Channel and update rules

Every claim separates what the text establishes, what a narrator summarizes, what a character remembers or asserts and what the analyst infers. An event is placed in story time by an accepted placement record, never by where it appears in the volume. Lived time and the world's clock are never merged: a record names the measure it uses. A depicted event is recorded at its own horizon; a later recollection of it appends a memory-account record and never rewrites what the earlier passage established. Something the text does not mention is unplaced, not assumed still or moving. A rule established for one situation is not assumed for another unless the text says so. Season, colour and light words are placed as season, name or figure only from their own passage. Real geography, maps and transport facts are CONTEXT and can frame a question about a route but cannot fix one. Knowledge of time-stop, frozen-world or journey conventions in other works, and of any adaptation, is CONTEXT and cannot establish an event, an order, a rule, a place, a memory or a character's knowledge. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether the title's wording, genre expectation, time-stop or journey conventions, real geography, an outside summary or the author's other works have shaped any placement, memory, suspension, duration, rule, effect or route record, and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| AIA-TJA-001 | No passage inspected for chronology, memory, time or journey | NOT_INSPECTED | Actual inspected text with ruby, numeral width and script forms preserved |
| AIA-TJA-002 | Stopping or suspension of time is an expectation from the title's wording and unchecked general knowledge | NOT_ASSESSED | First inspection confirms, revises or retires the conditional suspension schemas' expected use |
| AIA-TJA-003 | A journey is an expectation from the title's wording only | NOT_ASSESSED | First inspection confirms, revises or retires the route schema's expected use, and records a figurative journey as figurative |
| AIA-TJA-004 | Story-time anchors (dates, seasons, ages, clock readings) unknown | NOT_ASSESSED | Anchors recorded only as stated, with the stating narrator or character and the measure, and checked for conflict |
| AIA-TJA-005 | Adaptations, translations, summaries, map services and other works not supplied | SOURCE_SCOPE_LIMIT | No event, order, date, place, route, rule or name from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| AIA-TJH-001 | 2027-01-02 | Initialized chronology-anchor, event-placement, memory-account, pattern and conditional suspension, time-state, elapsed-time, temporal-rule, effect and route schemas | No chronology, memory, time or journey finding |
