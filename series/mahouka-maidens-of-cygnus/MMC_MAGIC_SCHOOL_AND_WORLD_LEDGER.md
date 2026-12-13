---
title: "The Irregular at Magic High School: Maidens of Cygnus — magic, school and world"
series: mahouka-maidens-of-cygnus
artifact_id: MMC_MAGIC_SCHOOL_AND_WORLD_LEDGER
artifact_type: longitudinal_ledger
generation: MMC-G1
version: "1.0"
status: canonical
authority_scope: "Magic and technique, institution and rule, contest and examination, lineage and status, chronology, shared-name reference and pattern schemas; zero records"
source_boundary: "Japanese light-novel volumes 01-07 and manga-adaptation volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-maidens-of-cygnus/MMC_MAGIC_SCHOOL_AND_WORLD_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Magic, school and world

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Magic-school setting verified | NONE | Expectation from the title only |
| Magic, technique and device records | 0 | No magic or ability finding |
| Institution and rule records | 0 | No school, rank, examination or institution finding |
| Contest and examination records | 0 | Whether contests occur at all is unknown |
| Lineage and status records | 0 | No family or status finding |
| Chronology anchors | 0 | No story-time finding |
| Shared-name references / unexplained references | 0 / 0 | No reference finding; no bridge accepted |
| Extra-material world content | NOT_ASSESSED | Component-placement gate pending |
| Manga rendering of magic and institutions | NOT_ASSESSED | Adaptation claims only, after correspondence |
| Franchise knowledge, anime and fan-reference rules and timelines | OUT_OF_SCOPE | Never evidence of a rule, event, institution or chronology here |

This ledger preserves the magic, techniques and devices, the school and other institutions, contests and examinations, family lineage and social status, and story time that the text establishes, together with every place where the text names something shared with other Mahouka works or refers to something it does not explain, so that rules, results and references can be checked across volumes. Full reading or study prose owns the explanation of motive and consequence; a row cannot make a rule, a result or a reference true by recording it. Every record carries a lane value (LN or MG) and a component value (MAIN, EXTRA or APPARATUS). If inspection shows that a record type has no use in this work (for example no contests), it stays empty and the decision is recorded in the history table.

## Record schemas

| Record / key | Required fields |
|---|---|
| Magic, technique or device `MMC-MAG-nnnn` | Lane; name in source form with ruby; kind (magic system concept, technique, device, ability, effect, other) as the text classifies it; who uses or possesses it; what the text establishes it does, requires and cannot do; source layer (NARRATOR_PRESENTATION / EXPOSITION_BY_CHARACTER / DEMONSTRATION / ASSUMPTION); status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / DEMONSTRATED_ONCE / BELIEVED / CONTESTED / AMBIGUOUS); disclosure unit; later refinements or contradictions; locators; linked claims |
| Institution and rule `MMC-IN-nnnn` | Lane; institution (school, course, class, year, rank, committee, club, examination body, family organization, polity, military, company, other) in source form with ruby; rule or structure; formal rule versus what characters say it requires, custom and assumption; who enforces or interprets it; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / BELIEVED / CONTESTED / AMBIGUOUS); disclosure unit; REVEALED_NOT_NEW where an account of the past is disclosed later; locators; linked claims |
| Contest or examination `MMC-CT-nnnn` | Lane; event (match, competition, examination, trial, duel, combat, other) and how the text frames it; participants; rules in force and their source layer; stakes for each participant as the text establishes them; what each participant knows and intends; decisions and tactics; result and how presented; who learns what from it; consequences for people and relationships; minimum non-explicit description of injury or danger; locators; linked claims |
| Lineage and status `MMC-LS-nnnn` | Lane; person or family; lineage, household, rank, title or social position as stated; source layer and who states it; obligations or privileges the text attaches to it; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / RUMOUR / CONTESTED / AMBIGUOUS); disclosure unit; locators; linked claims |
| Chronology anchor `MMC-TA-nnnn` | Lane; in-story date, term, school year, age or event used as anchor; source form; how established; units affected; conflicts with other anchors; locators. Franchise timelines are never an anchor |
| Shared-name reference `MMC-SN-nnnn` | Lane; exact locator; the name, term or event in source form with ruby; what this passage and earlier admitted passages establish about it; whether the text explains it (EXPLAINED_IN_TEXT / PARTLY_EXPLAINED / UNEXPLAINED_IN_TEXT); what the passage needs the reader to know; analytical dependence on the unexplained part; bridge status (UNBRIDGED / bridge_ID); linked questions and claims |
| Pattern `MMC-WP-nnnn` | Proposed recurring relation (a rule that holds across scenes, a recurring kind of contest outcome, a habit of explanation); lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's or a technique's wording is load-bearing only when EXACT_VERIFIED, with ruby layers kept. A character's explanation of magic or of a rule is an account until narration presented as authoritative, corroboration or recurring outcome supports it, and it may be simplified for its listener. One demonstration is evidence of that scene. An institutional grade, rank or reputation is the institution's judgment. The analyst's own judgment of whether an outcome is consistent with a rule is EVALUATION and stays labeled as such.

## Channel and update rules

Every claim separates what the text establishes, what a character explains or asserts and what the analyst infers. An explanation given later appends a record and revisions to affected claims at the new horizon and never rewrites what an earlier passage established at its own horizon. Knowledge of the earlier Mahouka works, the anime or fan reference material is CONTEXT and cannot establish a rule, a technique, an institution, a family position, an event or a date here; an unexplained reference is recorded as UNEXPLAINED_IN_TEXT and stays so until this work's own text explains it or an accepted bridge record admits a bounded comparison. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether franchise knowledge, adaptation memory, fan-reference rules or genre expectation has shaped any magic, institution, contest, lineage, chronology or reference record and downgrade what the text does not support. Extra material and manga renderings of magic and institutions stay in their own lanes and components until their gates pass.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MMC-WA-001 | No magic, school, contest or world passage inspected | NOT_INSPECTED | Actual inspected text with ruby preserved |
| MMC-WA-002 | Magic-school setting is an expectation from the title | NOT_ASSESSED | First inspection confirms, revises or retires the expected use of each record type |
| MMC-WA-003 | Extra material, if any, unclassified and unplaced | NOT_ASSESSED | Component classification and component-placement gate |
| MMC-WA-004 | Manga may render magic and institutions differently or cover only part of the novel span | NOT_ASSESSED | Correspondence gate; manga-only world records stay MG-lane and never extend the novel |
| MMC-WA-005 | Related roots share the franchise name; the text may assume knowledge of the earlier works | SOURCE_SCOPE_LIMIT | Shared-name records only; no evidence crosses roots without an accepted bridge record |
| MMC-WA-006 | Anime, other adaptations and fan reference material not supplied | SOURCE_SCOPE_LIMIT | No rule, timeline or terminology from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MMC-WH-001 | 2026-12-11 | Initialized magic and technique, institution and rule, contest and examination, lineage and status, chronology, shared-name reference and pattern schemas | No magic, school, contest, lineage, chronology or reference finding |
