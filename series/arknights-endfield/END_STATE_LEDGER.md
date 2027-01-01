---
title: "Arknights: Endfield, state ledger"
artifact_id: END_STATE_LEDGER
artifact_type: game_longitudinal_state_ledger
series: arknights-endfield
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "State changes across missions and message threads"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/arknights-endfield/END_STATE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Arknights: Endfield, state ledger

The ledger records what changed, what caused it, where the evidence is and when a player can first know it. **Rows recorded: none.** Nothing has been read.

## What every row carries

`END-Snnn`; kind; subject by identity record, as far as it is known at that point; earlier state; event ID and what was done or said; new state; rival explanation; locator and document; alias and language; block; option path; unlock state; frame or form, `ORDINARY` unless the source shows another; story-world time with its uncertainty; period for which it holds; counterevidence; mission that posted it; successor.

It also carries **`disclosed_at`**: the block in which a player on the ordinary route can first know it.

- A fact shown only on one option also names that option.
- A fact known only from an optional thread is marked `THREAD_ONLY` and names the thread and its unlock condition. A mission's entering state lists it apart, as something a player may not have seen. No causal claim about a mission uses it without an accepted bridge.
- If the thread's trigger is `UNKNOWN`, `disclosed_at` is `UNPLACED`.
- **A row holds nothing learned later.** It has no added note, names no identity the story still hides and cites no character claim. A later explanation or a correction is a new row that points back, and its `disclosed_at` is the latest block it rests on.

How rows reach a reader is settled in [architecture section 6](END_SYNTHESIS_ARCHITECTURE.md#reading-roles).

## Row kinds

| Kind | Additional fields |
|---|---|
| `PERSON` | Habit, momentary stress, role or disguise, lasting change and self-description are kept apart. The occasion on which a different act was possible is stated |
| `ORDINARY_LIFE` | What the person did when little was at stake; whether anyone asked for it; private or public setting; whether the occasion could recur |
| `RELATIONSHIP` | A toward B only. B toward A is another row with its own evidence. Setting: mission, or thread with the people who can read it. Address and distance as worded |
| `KNOWLEDGE` | Knower; proposition; `KNOWS`, `BELIEVES`, `SUSPECTS`, `MISUNDERSTANDS` or `UNKNOWN`; how it was learned. For a shared thread, `COULD_HAVE_READ` and `SHOWN_TO_HAVE_READ` are different. The player's knowledge is separate from the player character's |
| `INSTITUTION` | Name and aliases; authority claimed and its basis; leadership; members and divisions; resources; means of coercion; whose work sustains it and on what terms; legitimacy and who disputes it; public account and who speaks it; directed relations with other bodies; shown, reported or official statement |
| `WORLD_RULE` | The rule as shown or stated; who states it and with what interest; instances; exceptions; cost; conflict with other rows; status |
| `THREAD_OF_ACTION` | Opened, advanced, closed or left open, with event IDs. This is a plot line and unrelated to a message thread |
| `BRANCH` | Common entering state; every option; outcome of each; what all share; whether the paths rejoin; safe for biography: `YES`, `CONDITIONAL`, `SHARED_PART_ONLY` or `NO` |

Fields that do not apply are marked so. A job title or a name alone opens no institution row.

## When rows are added

Rows are posted in the commit that accepts the reading. An accepted study may also post rows, marked with its ID and horizon; they stay out of every packet. Each block closes with a disposition for every kind in the table: rows added, or "no change supported". A blank is not evidence of stability. Text that was never extracted supports no absence.

| Date | Change |
|---|---|
| 2026-12-31 | First version. No rows |
