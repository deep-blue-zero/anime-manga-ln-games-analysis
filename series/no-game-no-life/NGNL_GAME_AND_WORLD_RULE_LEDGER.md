---
title: "No Game No Life — games, wagers and world rules"
series: no-game-no-life
artifact_id: NGNL_GAME_AND_WORLD_RULE_LEDGER
artifact_type: longitudinal_ledger
generation: NGNL-G1
version: "1.0"
status: canonical
authority_scope: "Game, rule-statement, stake, information-state, move, strategy-disclosure, adjudication and world-rule schemas; zero records"
source_boundary: "Japanese novel volumes 01-13, the Practical War Game side story and manga volume 02 metadata verified; no narrative admission or inspection"
canonical_home: series/no-game-no-life/NGNL_GAME_AND_WORLD_RULE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Games, wagers and world rules

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Game-centred premise verified | NONE | Expectation from the titles and general knowledge only |
| Inspected games / rule statements / moves | 0 / 0 / 0 | No game findings |
| Strategy-disclosure records | 0 | No reveal or withholding findings |
| World-rule, kind and polity records | 0 | No world findings |
| Side-story rules or setting text | NOT_ASSESSED | Placement and component classification pending |
| Manga rendering of games | NOT_ASSESSED | Adaptation claims only, after correspondence |
| Anime, film or fan-reference rule summaries | OUT_OF_SCOPE | Never evidence of a rule |

This ledger preserves the structure of games and contests and the world rules the text establishes, so that rules, information and disclosure can be checked across volumes. Full reading or study prose owns the explanation of strategy, motive and consequence; a row cannot make a rule true by recording it. Every record carries a lane value (LN, LN-PWG or MG) and a story-time field. If inspection shows that games are not recurrent, game records stay empty, the decision is recorded in the history table and the ledger continues as a world-rule ledger.

## Record schemas

| Record / key | Required fields |
|---|---|
| Game `NGNL-G-nnnn` | Lane; story time; unit and locator span; game name or description in source form with ruby; participants and sides; proposer and acceptor; pressure or circumstance of acceptance; adjudicator or binding mechanism as presented; linked rule, stake, information, move, disclosure and adjudication IDs; full reading anchor |
| Rule statement `NGNL-GR-nnnn` | Game or world scope; exact locator; who states it (narrator, participant, adjudicator, document); source-language form, quote status and gloss; status (TEXT_ESTABLISHED by authoritative narration or consistent outcome / STATED_BY_CHARACTER / BELIEVED / MISSTATED / DISPUTED / AMBIGUOUS); supporting or contrary evidence; rival reading |
| Stake `NGNL-GS-nnnn` | Game; each side's wager in source form; what the outcome transfers or compels; binding as presented; whether the wager compels conduct, and the minimal non-explicit description where it touches the body or intimacy; consequence record once known |
| Information state `NGNL-GI-nnnn` | Game; horizon (start or move); each participant's knowledge, beliefs, concealments and misrepresentations, linked to person-ledger knowledge events; what the reader has been told at that point; what the focalizer knows |
| Move `NGNL-GM-nnnn` | Game; event-order position; disclosure-order position; actor; action as narrated; stated intent versus revealed intent; whether it is a bluff, misdirection, exploit, cheat or plain play as the text establishes; response; locator |
| Strategy disclosure `NGNL-GD-nnnn` | Game; plan or fact disclosed; when it was formed or done (event time) and when the reader learns it (disclosure unit/locator); discloser and channel (narration, explanation by a participant, document, reveal by outcome); earlier passages it reframes; REVEALED_NOT_NEW tag; whether earlier text gave fair indication, as EVALUATION with basis; linked claims |
| Adjudication `NGNL-GA-nnnn` | Game; outcome; who or what decides; ruling on any disputed rule, exploit or cheat; consequence for people, sides and world state; linked person, side and world records |
| World rule `NGNL-W-nnnn` | Lane; story time; rule, institution, kind of being, polity, territory or hierarchy in source form with ruby; formal rule versus what characters say it requires, custom and assumption; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / BELIEVED / CONTESTED / AMBIGUOUS); source of any historical or cosmological account; disclosure unit; REVEALED_NOT_NEW where an account of the past is disclosed later; locators; linked claims |
| Pattern `NGNL-GP-nnnn` | Proposed recurring relation (strategic habit, rule-exploitation type, disclosure structure); lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's wording is load-bearing only when EXACT_VERIFIED, with ruby layers kept. A character's statement of a rule, a winner's explanation and a loser's complaint are accounts until narration, outcome or other evidence supports them. The analyst's own judgment of whether a strategy works, whether a rule was broken or whether a solution was fairly signalled is EVALUATION and stays labeled as such.

## Channel and update rules

Every claim separates what the text establishes, what a participant asserts and what the analyst infers. Moves are kept in both event order and disclosure order; a later reveal appends a disclosure record and revisions to affected claims at the new horizon and never rewrites what an earlier passage established at its own horizon. A rule established in one game is not assumed to hold in another unless the text says so. World rules disclosed in one story time are not assumed for another without evidence. Mathematical, game-theoretic or historical knowledge from outside the text is CONTEXT and cannot establish a rule, a move or a character's knowledge. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether anime or film memory, fan-reference rule summaries or remembered outcomes have shaped any game, rule or world record and downgrade what the text does not support. Side-story rules or setting text, and manga renderings of games, stay in their own lanes until their gates pass.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| NGNL-GWA-001 | No game, rule or world passage inspected | NOT_INSPECTED | Actual inspected text with ruby preserved |
| NGNL-GWA-002 | Game-centred premise is an expectation from titles and general knowledge | NOT_ASSESSED | First inspection confirms, revises or retires the game schemas' expected use |
| NGNL-GWA-003 | Side-story form and any rules or setting text unclassified | NOT_ASSESSED | Component classification and placement gate |
| NGNL-GWA-004 | Anime, film and fan reference material not supplied | SOURCE_SCOPE_LIMIT | No rule, outcome or terminology from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| NGNL-GWH-001 | 2026-12-11 | Initialized game, rule-statement, stake, information, move, strategy-disclosure, adjudication, world-rule and pattern schemas | No game, rule or world finding |
