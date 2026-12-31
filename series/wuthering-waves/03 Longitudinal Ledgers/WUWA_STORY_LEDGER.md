---
series: WUWA
artifact_type: story_ledger
scope: SEQUENTIAL_STORY_BLOCKS
source_boundary: "Pinned Wuthering Waves 3.6.0; holds only rows derived from accepted story blocks"
generation: V0.1
status: active_provisional
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA story ledger

**Story blocks accepted: 0.** No row has been written. This file defines what each kind of row must contain, so that the first accepted block has a place to record its results.

## What belongs here

The ledger holds results of the story mission: what an accepted [story block](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#story-unit-the-causal-block) established about events, states, knowledge, relationships, institutions, world rules and themes. Under the [topology policy, section 4.1.6](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#416-acceptance), it is the cumulative state that every accepted block must update. Later readers receive its rows, so a row never holds knowledge from beyond its own point in the story. Four rules follow.

1. **Every row states `disclosed_at`**: the block in which a player following the ordinary route can first know what the row says. When a later block explains an earlier event, add a new row that points back to the earlier one.
2. **Rows are selected, not handed over up to a line.** They are appended in order of entry. For a reader the integrator selects the rows whose `disclosed_at` is a block that comes earlier by its `Position`. Rows from an optional block are included only if the reader's block names that block as a prerequisite. A row with `disclosed_at: UNKNOWN` is left out.
3. **Nothing comes from outside an accepted block.** Findings from the character packets, the Chapter II audiovisual reconciliation, the five title ledgers or any later release are not entered here, and no row names a character claim ID. Comparison with that material is recorded in the [claim-evidence index](../07%20Evidence%20and%20Indexes/WUWA_CLAIM_EVIDENCE_INDEX.md#reconciliation-between-story-and-character-findings), which the reading team does not open.
4. **A correction is a new row.** It names the row it corrects, and its `disclosed_at` is the latest block it rests on. Nothing is added to or beside the earlier row, and an ID is never reused.

The five title ledgers (character-state crosswalk, relationship network, world and faction, chronology, open questions) keep their content and remain current for what they already record. They have no disclosure field and contain later material, so they stay [closed to the reading team](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#withheld-material-and-exposure). For story results they are a derived view: at a [story checkpoint](../00%20Frameworks%20and%20Methods/WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#story-checkpoints) they take over the rows that change a standing entry or that a synthesis will cite. Until then this ledger holds the later record. If the two disagree, return to the passage.

The principal drafts the rows, and the integrator posts them in the commit that accepts the reading.

## Coverage by surface

`NOT_MEASURED` means that nobody has counted the surface for story reading. It does not mean zero.

| Surface | Native total | Reachable in the lock | In closed blocks | In accepted blocks | Unresolved |
|---|---|---|---:|---:|---|
| Main story | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Companion stories | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Regional and side quests | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Limited events | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Message threads | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Archive, profile, item and environment text | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |

The recorded title-wide counts of flow-state rows and TalkItems in the [source boundary](../01%20Source%20Lock%20and%20Inventory/WUWA_SOURCE_BOUNDARY.md) are inventory counts. They do not divide the material by surface and are not coverage.

## Row contracts

Locators use the native keys: quest, flow row with its state key, action, TalkItem and option. A field with no supported value says `NONE_FOUND` or `UNKNOWN`; it is not left blank.

### Blocks

ID: `WUWA-<CLASS>-<PLACE>-B<nn>`. The class, place and number rules are in the [narrative protocol](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#identifiers).

| Field | Content |
|---|---|
| Scope | Source lock, release, entry node, exit node, languages |
| Position | The preceding block in the player's order, with its basis; `OPENING` for the first unit of the story; or `UNRESOLVED_PLACEMENT`. This field, not the block number, decides what a packet may contain |
| Members | Counts of flow rows, TalkItems and options. The manifest is recorded in the [block register](../01%20Source%20Lock%20and%20Inventory/WUWA_STORY_BLOCK_REGISTER.md), which the reading team does not open |
| Closure | `CLOSED` or `CLOSED_WITH_PERIPHERAL_GAPS`, with the number of gaps |
| Prerequisites | Earlier blocks or optional stories the block assumes, and whether they have been read |
| Reading | Path, acceptance date and commit; prospective or retrospective label; read in order or out of order. Exposure of the participants is in the attached record |
| Handoff | What is now true that was not true at entry; open threads; "no supported change" where that is the result |

### State and knowledge changes

ID: `WUWA-ST-<nnnn>`. One row per change.

| Field | Content |
|---|---|
| Subject | Person, group, place or object, by the name disclosed at this point. An identity the story still hides is recorded in the block register, not here |
| Prior state; new state | As established by the text on each side of the event |
| Event | `<block>-E<nnn>` |
| Route | Option, condition or variant under which the change holds; `ALL_ROUTES` only when every option was followed |
| Told as | Direct, reported, remembered, recorded or reenacted; place in story time, or `UNKNOWN` |
| Frame or form | Dream, simulation, performance or alternate form, where the source shows one |
| Knowledge | For a knowledge change: who learned, assumed or misunderstood what, and how |
| Known from | `MAIN_STORY`, or `OPTIONAL_ONLY` when a player may not have seen it |
| Rival reading; locator; `disclosed_at` | |

### Directed relationships

ID: `WUWA-RL-<nnnn>`. Each row describes A's conduct toward B. B toward A is a separate row, or is marked `NOT_ASSESSED`.

| Field | Content |
|---|---|
| Direction | A toward B |
| Prior state; event; new state | |
| Asymmetry | What the other direction shows, or `NOT_ASSESSED` |
| Scope | Route, setting and unlock condition |
| Locator; `disclosed_at` | |

### Institutions and factions

ID: `WUWA-IN-<nnn>`.

| Field | Content |
|---|---|
| Name and aliases | As disclosed by `disclosed_at` |
| Authority | What it claims and on what basis; leadership; membership and internal divisions |
| Means | Resources; coercive capacity |
| Legitimacy | Who accepts it, who disputes it; its public account and who speaks it |
| Relations and change | Directed relations with other bodies; state change |
| Evidence type | Shown, reported by a named speaker, or official statement |
| Rival reading; locators; `disclosed_at` | |

### World rules

ID: `WUWA-WR-<nnn>`.

| Field | Content |
|---|---|
| Rule | As shown or stated |
| Source of the statement | Who states it and with what interest, or `SHOWN` |
| Instances and exceptions | With locators |
| Cost | What the rule requires or takes |
| Conflicts | Other rows it contradicts |
| Status; locators; `disclosed_at` | |

### Themes and motifs

ID: `WUWA-TH-<nnn>`. The entry is a proposition, not a noun. A motif seen in one block stays in that block's reading.

| Field | Content |
|---|---|
| Proposition | One sentence that could be wrong |
| Instances | Locators, and what each instance changes |
| Counter-instance | Required, or a statement of where one was looked for |
| Formal means | Sequence, choice, message, interface, framing or other form that carries it |
| Strongest rival; status; `disclosed_at` | |

### Story claims

ID: `WUWA-SC-<nnn>`.

| Field | Content |
|---|---|
| Proposition and scope | Blocks, routes and horizon it covers |
| Support; counterevidence | Locators |
| Strongest rival; deciding passage | The passage or observation that would decide between them |
| `depends_on_character` | `YES` if the claim rests on a character finding, `NONE`, or `UNASSESSED` with the motive it assumes. The claim ID stands in the reconciliation row |
| Status and predecessor | `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN`, with the earlier row |
| `disclosed_at` | |

### Story questions

ID: `WUWA-SQ-<nnn>`. The title ledger of open questions is closed to readers, so questions that a block raises stand here.

| Field | Content |
|---|---|
| Question | As it can be asked at this point |
| Raised by; would be settled by | Locator; the kind of evidence, without a hint of where the story gives it |
| Status; `disclosed_at` | `OPEN`, `PARTIALLY_RESOLVED`, `RESOLVED` or `RETIRED` |

### Forecasts

ID: `WUWA-SF-<nnn>`. The text of a forecast is frozen in the block's attached record. The ledger row is added when the reading is accepted; a later outcome is a new row.

| Field | Content |
|---|---|
| Forecast | Link to the frozen record and its commit; one-line proposition |
| Exposure | Class of the person who made it |
| Outcome | `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED` or `UNRESOLVED` |
| Decided by; `disclosed_at` | Locator, or `NONE` while the forecast is open |

### Optional and supplemental surfaces

One row per surface and release boundary. The rules for screening are in the [narrative protocol](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#optional-and-supplemental-surfaces).

| Field | Content |
|---|---|
| Surface | Native key and class, or a neutral alias if the key reveals the story |
| Disposition | One value, with its reason and, for `DEFERRED`, its trigger |
| Opened by | Who screened it, when, and under which instruction |
| Claims affected | Rows that could change when it is read |

| Disposition | Meaning |
|---|---|
| `READ_IN_BLOCK` | Read as a member of a block |
| `OWN_BLOCK` | Large or independent enough to be its own block |
| `ROUTED_TO_CHARACTER_MISSION` | The character mission owns the reading. This does not say that the material is unimportant |
| `SCREENED_NO_STORY_FUNCTION` | Opened and found to change nothing in the story |
| `DEFERRED` | Not yet read, with the trigger that will bring it back |
| `UNRESOLVED_PLACEMENT` | Its place in the story is unknown |
| `UNREACHABLE_OR_UNRELEASED` | Not reachable, or not shown to be released |
| `OUT_OF_LOCK` | Belongs to another source boundary |

## Maintenance

This file keeps the contracts, the coverage table and the rows of the first chapter that is read. Each later chapter gets its own ledger file with the same contracts, because a chapter boundary is a clean reading horizon. Record each new file in the corpus map.

## Revision history

- 2026-12-31: V0.1. Row contracts defined. No blocks, rows or forecasts exist.
