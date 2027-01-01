---
title: "Silver Palace, state ledger"
artifact_id: SVP_STATE_LEDGER
artifact_type: game_longitudinal_state_ledger
series: silver-palace
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "State changes inside accepted scopes"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only, with partial text; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/silver-palace/SVP_STATE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Silver Palace, state ledger

The ledger records changes that accepted scopes show, with their causes and conditions. It is a set of separate records and not a continuous history of the game. **Rows recorded: none.**

## 1. Fields on every row

| Group | Fields |
|---|---|
| Identity of the row | `SVP-Snnn`; kind; status; predecessor and successor; the mission and document that posted it |
| Place | Alias; **scope ID**; block or context set; locator; language; option path; unlock condition where known; frame or form, `ORDINARY` unless the source shows another |
| Change | Subject by identity row, as far as it is known at that point; earlier state; event ID and what was done or said; new state; period for which it holds |
| Reliability | **Speaker status** for every line used; **gap exposure**: gap IDs, and what they could overturn, or `NONE`; order basis of the link between earlier and new state |
| Meaning | Rival explanation; counterevidence; story-world time with its uncertainty |
| Disclosure | **`disclosed_at`**: the first point in accepted scopes at which a player can know it, or `UNKNOWN`. A fact known only from an optional block is marked `OPTIONAL_ONLY` |

**A row holds nothing learned later.** It has no added note, names no identity the story still hides and cites no character claim. A correction, or an earlier disclosure found in a scope accepted later, is a new row that points back. A correction's `disclosed_at` is the latest block it rests on.

A block's entering state lists `OPTIONAL_ONLY` facts apart, because a player may not have seen them. No causal claim about a main-story block rests on one without a demonstrated link.

Three conditions apply before a row may be posted:

1. **A change needs two states and an order.** If the earlier state is not shown in an accepted scope, the field says `NOT_SHOWN` and the row records a state, not a change. If the order between two scenes is `UNKNOWN`, both states are recorded and no change is.
2. **A person needs a resolved speaker.** Otherwise the row's subject is the slot, the role or the unknown speaker.
3. **Stability needs evidence.** The absence of a row, or a stretch of missing text, does not show that nothing changed.

## 2. Row kinds

| Kind | Additional fields |
|---|---|
| `PERSON` | Which it is: settled habit within the scope, momentary stress, role or disguise, lasting change, or self-description. The occasion on which another act was possible |
| `ORDINARY_LIFE` | What was done without pressure or instruction, in what company, and whether the occasion could recur |
| `RELATIONSHIP` | One direction only, A toward B. Address and distance as worded. If B's lines are unresolved or missing, B toward A is `NOT_SHOWN` |
| `KNOWLEDGE` | Knower; proposition; `KNOWS`, `BELIEVES`, `SUSPECTS`, `MISUNDERSTANDS` or `UNKNOWN`; how it was learned. "Does not know" needs a scene that shows it |
| `INSTITUTION` | Name and aliases; authority claimed and its basis; leadership; members and divisions; resources; means of coercion; whose work sustains it; legitimacy and who disputes it; public account and speaker; directed relations with other bodies; shown, reported or official statement |
| `WORLD_RULE` | Rule as shown or stated; who states it and with what interest; instances; exceptions; cost; conflicts; `scope of the rule`, which starts as "this scope" |
| `THREAD` | A line of action opened, advanced, closed or left open, with event IDs. If its end is not in an accepted scope it is `END_NOT_SHOWN`, which is different from left open by the story |
| `BRANCH` | Common entry; every option; outcomes; what all share; rejoin; safe for biography: `YES`, `CONDITIONAL`, `SHARED_PART_ONLY` or `NO`. No row without a closed choice structure |

Fields that do not apply are marked. A name or title alone opens no institution row.

## 3. Use across scopes, and updating

Rows from different scopes are chained only where the relation between the scopes is recorded with its basis. If a scope's acceptance is withdrawn, its rows become `SUSPENDED` and are not used until it is restored.

Rows are posted in the commit that accepts the reading. A character study may post rows, marked with its ID and horizon; they stay out of every packet. Each accepted block closes with a disposition for every kind: rows added, `NO_CHANGE_SUPPORTED`, or `NOT_DECIDABLE` because of a named gap.

| Date | Change |
|---|---|
| 2026-12-31 | First version. No rows |
