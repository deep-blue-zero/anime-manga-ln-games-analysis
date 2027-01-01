---
title: "Arknights: Endfield, identity crosswalk"
artifact_id: END_IDENTITY_CROSSWALK
artifact_type: identity_and_join_crosswalk
series: arknights-endfield
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Speakers, accounts, records, people, duplicates and outside references"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/arknights-endfield/END_IDENTITY_CROSSWALK.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Arknights: Endfield, identity crosswalk

This file records decisions about who is who. It is not a cast list. **Decisions recorded: none.**

## What type of speaker is this?

| Type | Meaning | Rule |
|---|---|---|
| `OPERATOR` | The key is a record in the operator index, or a join row links it to one | The record is one source about the person. It does not show that the person is playable, released or important |
| `NPC` | A person in the fiction without an operator record | Studied, portrayed and modelled on the same terms as an operator |
| `SYSTEM_SPEAKER` | A terminal, notice, interface voice or other source with no established person behind it | Its text is evidence about the system or the institution that issues it. It has no motives until the story gives it some |
| `PLAYER_CHARACTER` | A figure whose words or acts the player selects, if the game has one | [Player-character rule](END_ANALYTICAL_METHOD.md#the-player-character) |
| `UNTYPED` | Not yet decided | Default for every key |

A type belongs to the person once the key is resolved. The types never merge. If the story shows that a system speaker is a person, or an operator record later appears for a non-player character, the rows are linked with the evidence and the point of disclosure, and the earlier row keeps its type for the period before.

A search for people starts from the speakers in accepted scenes and threads, never from the 35 indexed operators.

## How well is the identity established?

| Status | Use it when |
|---|---|
| `RESOLVED` | Stored evidence identifies the speaker, and the row names it. A matching display name is not enough |
| `AMBIGUOUS` | There are candidates and no decision |
| `UNBOUND` | There is no candidate |
| `COMPOUND`, `GENERIC`, `HIDDEN` | The game itself presents several people as one, a role without a name, or a concealed speaker. These are valid results, on evidence that the game does so |

If keys filled by a template appear, a further status is added with its rule.

## Accounts in messages

A sender account is a technical key, and the person behind it is a separate decision. An account may be shared, renamed or automated. If group threads exist, a group's name is not a speaker, and membership is recorded with the state in which it holds, because someone added later has not necessarily seen earlier messages.

## Rows

**Identity row (`END-Innn`).** Alias; stored key and field; displayed label by language; type; status; candidates; evidence for and against; where it holds (scene, mission, thread, branch, build); frame or form, if the source shows one (dream, simulation, performance, alternate form), otherwise `ORDINARY`; the point at which a player can know it; name forms with their source; reviewer; earlier decision; successor.

**Join row (`END-Jnnn`).** The two keys and their tables; the rule; candidates it gives; the independent check used; condition; result or `UNRESOLVED`; states and claims that depend on it. This covers sender to account, account to person, and speaker key to operator record.

**Duplicate row (`END-Dnnn`).** One stored text and every place that shows it: mission, thread, archive, recap or branch. It is counted once.

Identity is decided one occurrence or one proven key at a time, and never spread to every line with the same label. When a decisive identity is unresolved, the block may still be read with a typed unknown, and no claim may name the person.

A revealed identity has two rows: what could be known before the disclosure, and what is known after it. Readers at the earlier point receive only the first, and that row does not say that a second exists.

<a id="outside-references"></a>

## Outside references

A name or term that also occurs in another Arknights work gets an **outside-reference row (`END-Onnn`)**: the term as this game writes it; the locator in this game; the note "also used in another Arknights work"; and `UNEXPLAINED_HERE` or `EXPLAINED_HERE`, the second only with a locator in this game. The row carries no biography, history or definition from outside. It never makes two people the same person.

Current rows: none.

## Updating

A row is added when an accepted source supports, limits or contradicts an identity, or when a new build changes a key. Corrections are appended, and dependent states and claims are marked for retest. Open obligation: END-4 in the [source register](END_SOURCE_AND_INTAKE.md).

| Date | Change |
|---|---|
| 2026-12-31 | First version. No rows |
