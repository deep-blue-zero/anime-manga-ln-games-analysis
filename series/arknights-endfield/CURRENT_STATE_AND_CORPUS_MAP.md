---
title: "Arknights: Endfield, current state and corpus map"
artifact_id: END_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: arknights-endfield
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Current entrypoint"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/arknights-endfield/CURRENT_STATE_AND_CORPUS_MAP.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: END_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: END_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: false
  source_reconnaissance_scope: "Reported metadata only, enough to design under a closed lock. Native structure, source classes, languages and release status still to be inspected before the lock can open"
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - END_SOURCE_AND_INTAKE.md
    - END_IDENTITY_CROSSWALK.md
    - END_STATE_LEDGER.md
    - END_CLAIMS_AND_FORM.md
    - END_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md
  sequential_analysis_lock: closed
  next_permitted_operation: NONE_AWAITING_SOURCE_ACCEPTANCE
---

# Arknights: Endfield, current state and corpus map

Start here. This project studies the game *Arknights: Endfield*. Its Chinese and Japanese titles (明日方舟：终末地; アークナイツ：エンドフィールド) are given for retrieval and are to be confirmed from the release header. The [official site](https://endfield.gryphline.com/en-us) supports the English title and nothing else in these files. The project lives in `series/arknights-endfield/` on the continuing branch `series/arknights-endfield`. The repository held no earlier root for this title.

## What the project is for

Two missions share one evidence base. Each has its own question, unit, products and acceptance gate, and neither waits for the other to finish the title.

| | Story mission | Character mission |
|---|---|---|
| Question | What does this work do and argue? | Who are these people, how do they judge, act, speak and treat one another, and what bounded expectations follow? |
| Unit | A mission block or a message-thread block | A context set for one person, at one stated horizon |
| Ends in | Readings, checkpoints, specialist studies, a release-bounded story synthesis | Studies, monographs, operational models, independent tests |

## Current state

**SEQUENTIAL_ANALYSIS_LOCK = CLOSED.** No run is authorized. No story, message or character material has been read for this project, and no source has been accepted.

What exists is a source agent's report of one extraction, with a snapshot dated 2026-12-22 and labelled VFS 26781849. The [source register](END_SOURCE_AND_INTAKE.md) lists the reported figures and the tests they still have to pass. None was verified here, and none is a census of the game.

| Field | Value | Moves when |
|---|---|---|
| `source_current` | `EMPTY` | A scope is `ACCEPTED`, for that scope only |
| `story_current` | `EMPTY` for missions and for threads | A block has passed the block gate |
| `character_current` | `EMPTY` | A study is accepted, for that person and horizon |
| `reconstruction_current` | `EMPTY` | A model version is accepted |
| `validation` | `NONE` | A test class is recorded for a model version |
| `modality` | nothing inspected | A participant has inspected that channel |

No field advances another. Mission blocks accepted: 0. Thread blocks accepted: 0. Bridges accepted: 0. People assessed: 0. How many missions and threads the game has is `NOT_MEASURED`. The 35 operators in the reported index are not a cast list.

## Files

| File | What it settles |
|---|---|
| [Analytical method](END_ANALYTICAL_METHOD.md) | How a mission, a thread and their branches are read, and what counts as evidence |
| [Synthesis architecture](END_SYNTHESIS_ARCHITECTURE.md) | Where results accumulate, roles, gates, and the sixteen initiation duties |
| [Source and intake register](END_SOURCE_AND_INTAKE.md) | Reported source, tasks END-1 to END-7, completeness tests, coverage, later releases |
| [Identity crosswalk](END_IDENTITY_CROSSWALK.md) | Which technical speaker, account or record is which person |
| [State ledger](END_STATE_LEDGER.md) | What changed, for whom, and when a player can know it |
| [Claims and form](END_CLAIMS_AND_FORM.md) | Claims, forecasts, wording and form, reconciliation between the missions |
| [Character and reconstruction contract](END_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md) | How people are studied, portrayed, modelled and tested |

The last five hold rules and empty registers. Other folders appear with their first document.

## What happens next

The next permitted operation is `NONE_AWAITING_SOURCE_ACCEPTANCE`. The table ranks work and authorizes none of it, preparation included. An analysis agent that finds a source request here does not open the text itself.

| | Mission lane | Message lane | Character lane |
|---|---|---|---|
| Missing evidence | A bound release (END-1); joins (END-2); mission order and branches (END-3); release status (END-7) | END-1, END-2 and END-7 for threads; thread types, options, targets and unlock conditions (END-5) | END-1, END-2 and END-7; speaker keys with status (END-4) |
| Next owner | Source agent, then source reviewer | Same | Source agent, then identity reviewer |
| Diagnostic test | From the entry of the earliest main-story sequence, a second person follows every option to an exit using the returned keys alone, and every stop is explained | In one proposed thread, every option resolves to a reply or a stated end, and the trigger is a stored condition or a named gap | Every speaker key in one proposed scope has a status, and each `RESOLVED` row names its evidence |

END-1 comes first, then END-2 and END-3. They decide whether a mission block can be offered at all. A thread or a person may pass its own tests earlier. No first unit is named, because the records needed to name one have not been supplied.

### Admitting the first scope

1. The source agent tests one named scope and offers it as `PRODUCER_TESTED`. The source reviewer repeats the tests from the evidence files and records `ACCEPTED` for that release and scope, with its open gaps.
2. A gate review completes the reconnaissance against the native structure and confirms the design. It fixes participants, languages, channels, reading order and the stopping boundary.
3. The owner instructs one operation on that scope: a first story block or a first character study.
4. **Only the owner opens the lock.** The change is published as a draft pull request. It names the one operation, links the acceptance record and quotes the owner's instruction. If the operation is a story block, it also fills in the `sequential_execution` fields of the [continuation policy](../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md), with `unit_type: other` and the kind of block named in words. It considers whether any person's evaluation should stay open ([evaluation holds](../../characters/README.md#evaluation-holds)). A merge is not the instruction, because the repository's CI agent merges ordinary series changes.

A later run under an OPEN lock needs the same instruction and the same record. Work stops after the authorized unit or range. In a range, the high-water mark and the next-operation fields advance when a block closes. An interrupted block restarts from its last committed record under the continuation policy. When a run closes, `evaluation_readiness` is `PENDING_ANALYSIS` while any reconciliation row, from this run or an earlier one, still has a change to a character product to be decided or applied. It is `ACCEPTED` once none has and the other closeout conditions of the [evaluation rules](../../characters/README.md#evaluation-holds) are met. A row whose outcome is `OPEN`, with both accounts recorded, does not keep it pending.

## Working on this project

Read this page, the method and the architecture before proposing work, then the register that the work would change. Anyone on a reading team works instead from a packet, and the integrator reads the repository for them ([reading roles](END_SYNTHESIS_ARCHITECTURE.md#reading-roles)).

Reasoning classes follow the [routing policy](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md): `BOUNDED_STANDARD` for deterministic source checks, `SUBSTANTIVE_ANALYSIS` for readings and studies, `DEEP_SYNTHESIS` for identity conflicts, reconciliation, monographs and models, and `PREMIUM_QUALITY_FIRST` for changes to the design and for release synthesis.

## Design review

A reviewer who had not written these files examined them on 2026-12-31. The first reading found 8 major faults and none that was critical. A second reading by the same reviewer confirmed that all of them had been corrected. It judged the character design ready, and the story design and the source register ready with conditions. The author then met those conditions. The coordinating agent of this work checked the result against the review, but no independent reader has examined that last round.

The reviewer saw no game data. The review therefore covers the design alone. It accepts no source, admits nothing and does not open the lock.
