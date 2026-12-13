---
title: "Return from Death — courses, returns and world"
series: return-from-death
artifact_id: RFD_COURSE_RETURN_AND_WORLD_LEDGER
artifact_type: longitudinal_ledger
generation: RFD-G1
version: "1.0"
status: canonical
authority_scope: "Course, death-and-return, memory-account, divergence, foreknowledge-use, return-rule, chronology and world/institution schemas; zero records"
source_boundary: "Japanese novel volumes 01-03 and manga-adaptation volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/return-from-death/RFD_COURSE_RETURN_AND_WORLD_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Courses, returns and world

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Death-and-return premise verified | NONE | Expectation from the title and the manga's routing label only |
| Courses / deaths and returns identified | 0 / 0 | No course structure finding |
| Memory accounts / divergences / foreknowledge uses | 0 / 0 / 0 | No memory or divergence finding |
| Return-rule statements | 0 | No rule finding |
| Chronology anchors | 0 | No story-time finding |
| World and institution records | 0 | No magic, school or world finding |
| Bonus-story course placement | NOT_ASSESSED | Bonus-placement gate pending |
| Manga rendering of courses and memories | NOT_ASSESSED | Adaptation claims only, after correspondence |
| Fan-reference premise summaries and timelines | OUT_OF_SCOPE | Never evidence of a course, rule or event |

This ledger preserves the structure of the courses of events, the deaths and returns that divide them, what is remembered across them, how the re-lived course diverges, and the world and institutional rules the text establishes, so that memory, foreknowledge and disclosure can be checked across volumes. Full reading or study prose owns the explanation of motive and consequence; a row cannot make an event, a memory or a rule true by recording it. Every record carries a lane value (LN or MG), a component value (MAIN, BONUS or APPARATUS) and a course field. If inspection shows that the premise works otherwise (no return, or no earlier course the text presents), the unused record types stay empty, the decision is recorded in the history table and the ledger continues as a chronology and world ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| Course `RFD-CRS-nn` | Lane; how the text marks the course (heading, narration, recollection only, flashback, other); start point and how it is established; end point (death, other ending, ongoing); people present as established; who is shown to remember it in a later course; whether the reader meets it as depicted events or only through memory accounts; locators; status (ESTABLISHED / ACCOUNT_ONLY / PROPOSED / UNRESOLVED) |
| Death and return `RFD-RET-nnnn` | Lane; course ended and course begun; subject; how the ending is presented (depicted, recalled, reported), with the minimum non-explicit description the argument needs; return point in story time and how the text marks it; what the subject reports or believes was kept (memories, skills, knowledge, injuries, objects, feelings) versus what the text establishes was kept; mechanism or cause as stated, by whom, versus as established; others' awareness of the return; linked rule-statement, memory-account and claim IDs; locators; confidence |
| Memory account `RFD-MEM-nnnn` | Lane; rememberer; earlier course and event recalled; channel (narration, thought, flashback scene, speech, document); unit and horizon at which it is given; quote status and brief gloss; corroboration status (UNCORROBORATED / CORROBORATED_BY_TEXT / CONTRADICTED / PARTLY_CORROBORATED); later accounts that add to, revise or contradict it; REVEALED_NOT_NEW where it discloses the past for the first time; locators; linked claims |
| Divergence `RFD-DIV-nnnn` | Lane; re-lived-course event with locator; earlier-course counterpart with course-placement ID and basis (DEPICTED with locator or MEMORY_ACCOUNT with account ID and locator; cite both separately if both exist); difference as observed; proposed cause (RETURNER_INTERVENTION / OTHER_AGENT_CHOICE / KNOWLEDGE_CHANGE / CHANCE / UNEXPLAINED / MEMORY_ACCOUNT_ERROR / UNRESOLVED) with the evidence for it; who notices the divergence and how; consequence for people, relationships and later foreknowledge; rival account; linked claims |
| Foreknowledge use `RFD-FK-nnnn` | Lane; subject; the earlier-course knowledge relied on and its memory-account ID; when and how it is used (warning, avoidance, preparation, persuasion, concealment, courtship, other); action taken; whether the expected event then occurs, is averted, changes or cannot be tested; who else learns of the foreknowledge; locators; linked divergence and claim IDs |
| Return-rule statement `RFD-RR-nnnn` | Scope (cause, trigger, return point, what carries over, who remembers, repeatability, limits); exact locator; who states it (narrator, character, document, outcome); source-language form, quote status and gloss; status (TEXT_ESTABLISHED by authoritative narration or consistent outcome / STATED_BY_CHARACTER / BELIEVED / GUESSED / CONTRADICTED / AMBIGUOUS); supporting or contrary evidence; rival reading |
| Chronology anchor `RFD-CT-nnnn` | Lane; course; in-story date, term, school year, age or event used as anchor; source form; how established; units affected; conflicts with other anchors; locators |
| World and institution `RFD-W-nnnn` | Lane; course; magic, ability, spell, school, class, year, rank, examination, dormitory, family or social status, polity or other institution in source form with ruby; formal rule versus what characters say it requires, custom and assumption; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / BELIEVED / CONTESTED / AMBIGUOUS); difference from another course, linked to a divergence record; disclosure unit; REVEALED_NOT_NEW where an account of the past is disclosed later; locators; linked claims |
| Pattern `RFD-CP-nnnn` | Proposed recurring relation (a habit of using foreknowledge, a recurring kind of divergence, a disclosure structure); lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's or a recollection's wording is load-bearing only when EXACT_VERIFIED, with ruby layers kept. A character's statement of a return rule, a theory of why the return happened and a recollection of the earlier course are accounts until narration, corroboration or outcome supports them. The analyst's own judgment of whether a divergence follows from an intervention, or whether a rule is consistent, is EVALUATION and stays labeled as such.

## Channel and update rules

Every claim separates what the text establishes, what a character remembers or asserts and what the analyst infers. The earlier course is recorded through memory-account records unless the text depicts it otherwise; a later account appends a record and revisions to affected claims at the new horizon and never rewrites what an earlier passage established at its own horizon. A divergence needs a located re-lived-course event and a located earlier-course counterpart in the same lane. A direct depiction needs no memory account and does not establish that anyone remembers it. If the only comparator is a memory account, record a difference from that account, not an established change between courses. Without a located counterpart, keep the comparison open; silence is not evidence of sameness. A rule established for one return is not assumed for another unless the text says so, and world rules disclosed in one course are not assumed for another without evidence. Knowledge of time-loop or regression conventions in other works is CONTEXT and cannot establish a course, a rule, a memory or a character's knowledge. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether adaptation memory, fan-reference premise summaries or genre expectation has shaped any course, return, memory or world record and downgrade what the text does not support. Bonus-story material and manga renderings of courses and memories stay in their own lanes and components until their gates pass.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| RFD-CRA-001 | No course, return, memory or world passage inspected | NOT_INSPECTED | Actual inspected text with ruby preserved |
| RFD-CRA-002 | Death-and-return premise is an expectation from the title and a routing label | NOT_ASSESSED | First inspection confirms, revises or retires the course and return schemas' expected use |
| RFD-CRA-003 | Bonus stories unclassified and unplaced | NOT_ASSESSED | Component classification and bonus-placement gate |
| RFD-CRA-004 | Manga possibly covers story beyond the supplied novel volumes | NOT_ASSESSED | Correspondence gate; manga-only course or world records stay MG-lane and never extend the novel |
| RFD-CRA-005 | Other adaptations and fan reference material not supplied | SOURCE_SCOPE_LIMIT | No course, rule, timeline or terminology from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| RFD-CRH-001 | 2026-12-11 | Initialized course, death-and-return, memory-account, divergence, foreknowledge-use, return-rule, chronology, world/institution and pattern schemas | No course, return, memory or world finding |
| RFD-CRH-002 | 2026-12-12 | Distinguished depicted and recalled earlier-course comparators for divergence | Schema only; no sources admitted or findings added |
