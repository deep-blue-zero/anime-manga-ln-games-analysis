---
series: WUWA
artifact_type: source_lock
scope: SOURCE_3_6_0
source_boundary: "Wuthering Waves 3.6.0 / Arikatsu resource 3.6.6 semantic view at commit 353f2eaed119bc9f680eab92807d20ac75a79b40; official four-language text witnesses; installed-client voice evidence"
generation: V0.1
status: canonical
release_state: frozen_source_boundary
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA source boundary

## Current pinned boundary

- Game/source scope: **Wuthering Waves 3.6.0**.
- Normalized semantic source: `arikatsu-3.6.0-353f2eae-expanded-v0.3.0-ko`.
- Resolved source commit: `353f2eaed119bc9f680eab92807d20ac75a79b40`.
- Primary semantic anchor: `zh-Hans`.
- Official localization witnesses: `ja`, `ko`, `en`.
- Installed-client evidence role: observed raw audio bytes, package membership, event/bank/media relations, runtime render objects, hashes, and decoded PCM.
- Audiovisual boundary: selected bounded witnesses only; not title-wide cinematic coverage.

## Completeness qualification

The retained normalized generation is source-wide for major text indexes and roster. Its `dialogue.jsonl`, `story_nodes.jsonl`, and `story_edges.jsonl` are selected-quest views, not an exhaustive normalized graph of all source dialogue.

Full pinned `flowState` remains the escalation source for broad story traversal. The current Drive inventory reports 20,198 flow-state rows, 107,591 TalkItems, and 40,701 source-voiced occurrences in the separate story voice inventory.

Absence from a selected normalized projection is never sufficient evidence of absence from the game.

## Frozen and provisional dimensions

- Source generation: frozen/identifiable.
- Drive base evidence release: closed with explicit limitations.
- Character bridge packages: may be active provisional and additive.
- Git analysis: independently canonical or active provisional by artifact.
- Human performance interpretation: incomplete unless explicitly reviewed.

## Future versions

A future patch requires a new source boundary or explicit delta. Do not silently mutate `SOURCE_3_6_0` artifacts to include later material while preserving the old scope label.

---

The sections below were appended on 2026-12-31. They describe the lock and the terms for scopes taken from it. They do not change its scope, identifiers or counts, so the generation stays V0.1.

## Known qualifications

- **Conflicting freeze metadata.** The documents of thirteen packets (Augusta, Brant, Cantarella, Changli, Iuno, Jinhsi, Luuk Herssen, Phoebe, Qiuyuan, Shorekeeper, Sigrika, Yinlin, Zani) record `source_freeze_metadata: conflicting_collection_and_embedded_lock_fields`. The lock on this page is unaffected, but no ruling says which metadata field governs. The packets keep their qualification until one does (`WUWA-OQ-017`).
- **Absent flow states.** Quest `145000005` refers to four flow states that are not in the frozen source: suffixes `_4_11`, `_5_30`, `_10_1` and `_11_27` (`WUWA-OQ-003`). A block that contains this quest must weigh these gaps before it can be closed.
- **Two version labels.** The game is labelled 3.6.0 and the resource view 3.6.6. How the two numbers relate is not recorded (`WUWA-OQ-018`).

## Terms used for story scopes

These terms describe a scope that is proposed for reading, whether a story block or the scenes of one person for a character study. This page may adopt the shared Game Source Intake Contract once that contract is on `main`; until then the terms on this page govern. The [narrative protocol](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#acceptance-test-for-a-proposed-block) holds the acceptance test that uses them. Requests to the source agent and their results are kept in the [story block register](WUWA_STORY_BLOCK_REGISTER.md).

**Standing of a source scope.** From `PRODUCER_TESTED` on, each term is written with its release, its scope and its open gaps.

| Term | Set by | Meaning |
|---|---|---|
| `REPORTED` | Producer | A statement. For planning only |
| `BOUND` | Producer | The release is identified by complete version data and hashes |
| `PRODUCER_TESTED` | Producer | The producer ran the tests for a named scope. This is not independent verification |
| `ACCEPTED` | A reviewer named by the project who did not produce the extraction and will not read the scope prospectively | The reviewer repeated the tests from the evidence files, and the scope passed. Acceptance can be withdrawn; the readings and claims that used the scope are then listed |
| `ADMITTED` | The owner | The owner's instruction to use that scope. Neither an accepted source nor an open lock is that instruction |

Only `ACCEPTED` moves `source_current`, and only for its scope. The 3.6.0 lock was adopted before these terms existed. It remains the source of the existing packets and is not relabelled. No scope is `ACCEPTED`, for a story block or for a character study.

**Order.** Recorded for each link between two members. An order basis supports a statement about the order of play. It says nothing about the order of events in the story world and does not permit reading.

| Basis | Meaning | Supports |
|---|---|---|
| `EXPLICIT_GRAPH` | Stored pointers to the next unit | Order of play |
| `EXPLICIT_SEQUENCE` | A stored number or list position inside one container, shown to control play because it matches stored pointers or recorded play in a named sample of the same source class | Order of play inside that container |
| `DERIVED_GRAPH` | Links computed from stored fields and tested against stored pointers or recorded play in the same source class | Order of play where tested |
| `RUNTIME_OBSERVED` | Seen in recorded play | That one path |
| `STORAGE_ORDER` | Any other row, file, rank, package, index or list position | Retrieval only |
| `UNKNOWN` | No basis | Nothing |

For `EXPLICIT_SEQUENCE` and `DERIVED_GRAPH` the return gives the number tested and every disagreement.

**Provenance**, recorded for each layer (structure, text by language, text join, speaker, order, release).

| Provenance | Meaning |
|---|---|
| `NATIVE` | Read from the client's own files |
| `DERIVED` | Computed by a stated rule from a named source, and never stronger than that source |
| `MIRROR_PINNED` | Taken from an upstream repository at a fixed revision |
| `HYBRID` | Native on one side and mirror on the other |
| `INFERRED` | Guessed from names, proximity or a model; for retrieval only |
| `NONE` | Not available |

In the present lock, story structure and text are `MIRROR_PINNED`, a block graph computed from them is `DERIVED`, and the installed-client audio is `NATIVE`. `MIRROR_PINNED` is not a demotion; it is named so that a claim about wording can say what it rests on. A claim takes the weakest provenance among the layers it uses.

**Release status**, always with its basis.

| Status | Meaning |
|---|---|
| `OBSERVED_REACHABLE` | Recorded play in this region and version shows the member itself, or shows its option on offer or its group being entered, and stored links lead from that point to the member with no disabled, test or later-release mark on the way |
| `RELEASED_BY_NOTICE` | An official notice opens the quest, chapter, event, thread or character in the lock's region by the observation date. It covers only what it opens, and only rows and options that stored links tie to it |
| `UNRELEASED`, `TEST`, `CUT_OR_UNUSED` | Shown to be so |
| `UNRESOLVED` | Everything else. Presence in the data gives this value. So does a state label that suggests a test or an earlier version, until the label is explained |

Only the first two can be part of an accepted scope; the others are withheld and counted. Official material outside the client supports titles, dates and notices only.

**Speaker identity.** `RESOLVED`, `AMBIGUOUS`, `COMPOUND`, `GENERIC`, `HIDDEN`, `TEMPLATE_SLOT` or `UNBOUND`. `RESOLVED` names its evidence; a matching display name is not enough.

## Revision history

- 2026-12-31: Appended known qualifications and terms for story scopes. Requests to the source agent stand in the story block register. The lock is unchanged.
