---
title: "All You Need Is Kill — loops, battles and world"
series: all-you-need-is-kill
artifact_id: AYNIK_LOOP_BATTLE_AND_WORLD_LEDGER
artifact_type: longitudinal_ledger
generation: AYNIK-G1
version: "1.1"
status: canonical
authority_scope: "Iteration, iteration-block, death-and-reset, memory-account, divergence, foreknowledge-and-practice, repetition-rule, battle, chronology and war/military-institution schemas; zero records"
source_boundary: "Japanese novel (one unnumbered volume) and manga-adaptation volumes 01-02 metadata verified; no narrative admission or inspection"
canonical_home: series/all-you-need-is-kill/AYNIK_LOOP_BATTLE_AND_WORLD_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Loops, battles and world

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Repetition-through-death premise verified | NONE | General-knowledge expectation only; the title and package metadata say nothing about the story |
| Iterations / iteration blocks / deaths and resets identified | 0 / 0 / 0 | No iteration structure finding |
| Stated iteration counts | 0 | No count finding; any count is the narrator's or a character's statement until checked |
| Memory accounts / divergences / foreknowledge or practice uses | 0 / 0 / 0 | No memory, divergence or skill finding |
| Repetition-rule statements | 0 | No rule finding |
| Battle records | 0 | No battle finding |
| Chronology anchors | 0 | No story-time finding |
| War and military-institution records | 0 | No war, enemy, unit, rank or equipment finding |
| Manga rendering of iterations and battles | NOT_ASSESSED | Adaptation claims only, after correspondence |
| Film, other adaptation and fan-reference premise summaries, loop counts and timelines | OUT_OF_SCOPE | Never evidence of an iteration, rule, battle or event |

This ledger preserves the structure of any repeating span of time, the deaths and resets that divide it, what is carried across a reset and by whom, how later iterations diverge, the battles fought in each iteration, and the war and military institutions the text establishes, so that memory, foreknowledge, practised skill and disclosure can be checked across the novel and the manga. Full reading or study prose owns the explanation of motive and consequence; a row cannot make an event, a memory, a count or a rule true by recording it. Every record carries a lane value (LN or MG), a component value (MAIN or APPARATUS) and an iteration field. If inspection shows that the premise works otherwise (no repetition, or no iteration the text presents), the unused record types stay empty, the decision is recorded in the history table and the ledger continues as a chronology, battle and world ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| Iteration `AYNIK-IT-nnnn` | Lane; analyst's ordinal and any number the text gives (with who gives it); how the text marks the iteration (heading, narration, counter, reset scene, other); start point and how it is established; end point (death, other ending, ongoing); people present as established; who is shown to remember it in a later iteration; whether the reader meets it as depicted events, narrated summary or memory account; locators; status (ESTABLISHED / SUMMARY_ONLY / ACCOUNT_ONLY / PROPOSED / UNRESOLVED) |
| Iteration block `AYNIK-ITB-nnnn` | Lane; range as the text presents it (stated count, stated span, or indefinite); narrator or speaker presenting it; what the summary says happened across the block, with brief gloss and quote status; what it says was learned or changed; whether any iteration inside the block is later depicted; locators; status (NARRATED_SUMMARY / STATED_COUNT / INFERRED / UNRESOLVED). A block is the narrator's presentation and is never expanded into individual depicted iterations |
| Death and reset `AYNIK-RST-nnnn` | Lane; iteration ended and iteration begun; subject; how the ending is presented (depicted, summarized, recalled, reported), with the minimum non-explicit description the argument needs; reset point in story time and how the text marks it; what the subject reports or believes was kept (memories, learned skill, knowledge, injuries, bodily condition, objects, feelings) versus what the text establishes was kept; mechanism or cause as stated, by whom, versus as established; others' awareness of the reset; linked rule-statement, memory-account and claim IDs; locators; confidence |
| Memory account `AYNIK-MEM-nnnn` | Lane; rememberer; earlier iteration or backstory event recalled; channel (narration, thought, flashback scene, speech, report or document); unit and horizon at which it is given; quote status and brief gloss; corroboration status (UNCORROBORATED / CORROBORATED_BY_TEXT / CONTRADICTED / PARTLY_CORROBORATED); whether the event was also depicted at an earlier horizon, with its iteration ID; later accounts that add to, revise or contradict it; REVEALED_NOT_NEW where it discloses the past for the first time; locators; linked claims |
| Divergence `AYNIK-DIV-nnnn` | Lane; later-iteration event with locator; earlier-iteration counterpart, depicted or recalled, with its ID; difference as observed; proposed cause (REPEATER_INTERVENTION / OTHER_AGENT_CHOICE / KNOWLEDGE_CHANGE / SKILL_CHANGE / CHANCE / UNEXPLAINED / ACCOUNT_ERROR / UNRESOLVED) with the evidence for it; who notices the divergence and how; consequence for people, relationships, battles and later foreknowledge; rival account; linked claims |
| Foreknowledge or practice use `AYNIK-FK-nnnn` | Lane; subject; kind (FOREKNOWLEDGE of events / PRACTISED_SKILL / BOTH); the earlier-iteration basis and its IDs; when and how it is used (warning, avoidance, preparation, tactical choice, persuasion, concealment, training another, other); action taken; whether the expected event then occurs, is averted, changes or cannot be tested, and whether the skill holds; who else learns of it; locators; linked divergence, battle and claim IDs |
| Repetition-rule statement `AYNIK-LR-nnnn` | Scope (cause, trigger, reset point, what carries over, who remembers, who else can repeat, repeatability, limits, how repetition ends); exact locator; who states it (narrator, character, document, outcome); source-language form, quote status and gloss; status (TEXT_ESTABLISHED by authoritative narration or consistent outcome / STATED_BY_CHARACTER / EXPLAINED_BY_ANOTHER_CHARACTER / BELIEVED / GUESSED / CONTRADICTED / AMBIGUOUS); supporting or contrary evidence; rival reading |
| Battle `AYNIK-BT-nnnn` | Lane; iteration or block; engagement as the text identifies it (place, time, operation name in source form); participants and units as established; objective and orders as stated; equipment and weapons as stated, in source form; course of the engagement summarized at the minimum level the argument needs; decisions by named people; outcome and casualties as established, described non-explicitly; counterpart engagements in other iterations and what changed; linked divergence, foreknowledge and claim IDs; locators |
| Chronology anchor `AYNIK-CT-nnnn` | Lane; iteration, block or backstory; in-story date, day, hour, age, deployment date or event used as anchor; source form; how established; units affected; conflicts with other anchors; locators |
| War and military institution `AYNIK-W-nnnn` | Lane; iteration or ALL_ESTABLISHED; subject (the enemy as the text names it, nation, armed force, unit, rank, chain of command, training, base, equipment, weapon, armour, technology, media, public account of the war) in source form with script and ruby; formal rule versus orders, what characters say it requires, rumour, custom and assumption; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / OFFICIAL_ACCOUNT / BELIEVED / RUMOUR / CONTESTED / AMBIGUOUS); difference between iterations, linked to a divergence record; disclosure unit; REVEALED_NOT_NEW where an account of the past is disclosed later; locators; linked claims |
| Pattern `AYNIK-LP-nnnn` | Proposed recurring relation (a habit of using foreknowledge, a recurring kind of divergence, a training or rehearsal pattern, a recurring battle structure, a disclosure structure); lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's, a count's or a recollection's wording is load-bearing only when EXACT_VERIFIED, with ruby layers and script forms kept. A character's statement of a repetition rule, a theory of why the repetition happens, an explanation another character gives, a stated count and a recollection of an earlier iteration are accounts until narration, corroboration or outcome supports them. The analyst's own judgment of whether a divergence follows from an intervention, or whether a rule is consistent, is EVALUATION and stays labeled as such.

## Channel and update rules

Every claim separates what the text establishes, what a narrator summarizes or counts, what a character remembers or asserts and what the analyst infers. A depicted earlier iteration is recorded at its own horizon; a later recollection of it appends a memory-account record and never rewrites what the earlier passage established. A divergence needs both a located later-iteration event and a located earlier counterpart, depicted or recalled; the absence of a recollection is not evidence that nothing differed. A rule established for one reset is not assumed for another unless the text says so, and military facts disclosed in one iteration are not assumed for another without evidence. Genre conventions can suggest questions only. Exclude film and other adaptation knowledge even as CONTEXT for story claims; disclose prior exposure as a contamination risk. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether the film, another adaptation, fan-reference premise summaries or loop counts, or genre expectation has shaped any iteration, reset, battle, memory or world record and downgrade what the text does not support. Manga renderings of iterations, resets and battles stay in their own lane until the correspondence gate passes.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| AYNIK-LBA-001 | No iteration, reset, battle, memory or world passage inspected | NOT_INSPECTED | Actual inspected text with ruby and script forms preserved |
| AYNIK-LBA-002 | Repetition-through-death premise is a general-knowledge expectation, widely repeated by excluded adaptations and fan sources | NOT_ASSESSED | First inspection confirms, revises or retires the iteration and reset schemas' expected use |
| AYNIK-LBA-003 | Any iteration count is unknown | NOT_ASSESSED | Counts recorded only as stated, with the stating narrator or character, and checked where possible |
| AYNIK-LBA-004 | Manga coverage of the novel's iterations and battles unknown | NOT_ASSESSED | Correspondence gate; manga-only iteration, battle or world records stay MG-lane and never supply the novel |
| AYNIK-LBA-005 | Live-action film, other adaptations and fan reference material not supplied | SOURCE_SCOPE_LIMIT | No iteration, rule, battle, timeline, name or terminology from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| AYNIK-LBH-001 | 2026-12-11 | Initialized iteration, iteration-block, death-and-reset, memory-account, divergence, foreknowledge-and-practice, repetition-rule, battle, chronology, war/military-institution and pattern schemas | No iteration, reset, battle, memory or world finding |
| AYNIK-LBH-002 | 2026-12-21 | REVISE channel rule to match the claim ledger's adaptation exclusion | Foundation review only; no claims affected |
