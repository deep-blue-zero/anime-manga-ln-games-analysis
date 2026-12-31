---
title: "Silver Palace, current state and corpus map"
artifact_id: SVP_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: silver-palace
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Current entrypoint"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only, with partial text; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/silver-palace/CURRENT_STATE_AND_CORPUS_MAP.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: SVP_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: SVP_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: false
  source_reconnaissance_scope: "Reported metadata only, enough to design under a closed lock. Native structure, source classes, languages and release status still to be inspected before the lock can open"
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - SVP_SOURCE_AND_INTAKE.md
    - SVP_IDENTITY_CROSSWALK.md
    - SVP_STATE_LEDGER.md
    - SVP_CLAIMS_AND_FORM.md
    - SVP_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md
  sequential_analysis_lock: closed
  next_permitted_operation: NONE_AWAITING_SOURCE_ACCEPTANCE
---

# Silver Palace, current state and corpus map

Start here. This project studies the game *Silver Palace* from an extraction that is known to be incomplete. It therefore works in **scopes**, named parts of the game whose text, order, speakers and release status have each been tested. Full literary work is possible on blocks inside an accepted scope that pass their own test. Everywhere else the project abstains.

The [official site](https://silverpalace.elementagames.com/) supports the English title only. The Chinese title, 白银之城, is given for retrieval and is to be confirmed from the release header. The project lives in `series/silver-palace/` on the continuing branch `series/silver-palace`. The repository held no earlier root for this title.

## Current state

**SEQUENTIAL_ANALYSIS_LOCK = CLOSED.** No run is authorized, no source is accepted, and nothing in the game has been read, heard or watched for this project.

A source agent has reported one extraction, labelled snapshot 1.0.1.6. In every language it reports, part of the dialogue has no text attached. The figures stand in one place, the [source register](SVP_SOURCE_AND_INTAKE.md#reported-figures), so that they can be withdrawn there if they fail their first test.

| Field | Value | Moves when, and only for the scope named |
|---|---|---|
| `source_current` | `EMPTY` | A scope is `ACCEPTED` |
| `story_current` | `EMPTY` | A block has passed the reading gate |
| `character_current` | `EMPTY` | A study is accepted |
| `reconstruction_current` | `EMPTY` | A model version is accepted |
| `validation` | `NONE` | A test class is recorded for a model version |
| `modality` | nothing inspected | A participant has inspected that channel |

Scopes accepted: 0. Story blocks accepted: 0. People assessed: 0. No field advances another.

## What the project may do

Two missions share the evidence. Each has its own question and gate and can produce accepted results without the other.

| Mission | Question | Works on | Ends in |
|---|---|---|---|
| Story | What does this part of the work do and argue? | One causal block inside an accepted scope | Reading, scope checkpoint, story synthesis of named scopes |
| Character | Who is this person within these scenes, how do they judge, act, speak and treat others, and what may be expected of them there? | One person's context set inside accepted scopes | Study, monograph if the person qualifies, operational model, independent test |

## What may not be concluded

These limits hold until the evidence named beside them exists, however fluent the available text reads.

| Not permitted | Because | What would change it |
|---|---|---|
| Any statement about the whole story, world, cast or theme of the game | Accepted scopes are parts. A title average says nothing about one scene, and one scene says nothing about the title | The conditions for a [title-level synthesis](SVP_SYNTHESIS_ARCHITECTURE.md#title-level-synthesis) |
| "The game never shows this" or "this person never says that" | The line may exist without text | An accepted block, with no gap at that point, in which the occasion was present and read. The statement then covers that block only |
| "This scene has no choice" | Missing text can hide an option, or a whole branch | A count of choices in the stored records that matches the count resolved |
| How often something occurs | Some kinds of line are more likely to have text than others | A measured source class with its misses described |
| The order of two scenes | Order is known only where it is stored or tested | A stored link, a derived one that has passed SVP-7, or recorded play for that path |
| Who is speaking, from a template slot or a provisional label | A slot is a role that different people may fill | A decision for that occurrence |
| That someone is playable, released, important or alive in the story | A roster row or data record proves storage | Release evidence, or the story's own text |
| That a scene is part of the released game | Presence in the data does not show release | Recorded play, or a notice that opens it |
| A contrast between languages in tone or address | The two versions may not both have text for the line | Both versions matched for that line |

## Files

| File | What it settles |
|---|---|
| [Analytical method](SVP_ANALYTICAL_METHOD.md) | How to read when text is missing |
| [Synthesis architecture](SVP_SYNTHESIS_ARCHITECTURE.md) | Homes, order of work, roles, gates, and the sixteen initiation duties |
| [Source and intake register](SVP_SOURCE_AND_INTAKE.md) | Reported figures, scopes, admission test, tasks SVP-0 to SVP-9, later releases |
| [Identity crosswalk](SVP_IDENTITY_CROSSWALK.md) | Template slots, provisional speakers and the evidence that resolves them |
| [State ledger](SVP_STATE_LEDGER.md) | What changed, with speaker status and gap exposure on every row |
| [Claims and form](SVP_CLAIMS_AND_FORM.md) | Claims with their scope and gap exposure, wording, forecasts, reconciliation |
| [Character and reconstruction contract](SVP_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md) | How people are studied, portrayed, modelled and tested inside scopes |

The last five hold rules and empty registers. Other folders appear with their first document.

## What happens next

The next permitted operation is `NONE_AWAITING_SOURCE_ACCEPTANCE`. The table ranks work and authorizes none of it, preparation included. An analysis agent that finds a source request here does not open the text itself.

| Step | Missing evidence | Next owner | Diagnostic test |
|---|---|---|---|
| 1. Which release this is | A release header with hashes (SVP-0) | Source agent, then source reviewer | The recomputed hashes agree, and 1.0.1.6 maps to one client version, region and channel |
| 2. Whether complete scenes exist | What was counted (SVP-1), fully matched scenes by class and language (SVP-2), misses by language (SVP-3) and Chinese-only lines (SVP-4) | Same | Eligible and excluded records add up to the reported total, and the distribution of misses is given |
| 3. One candidate scope | The scope's joins, slots, order, release status and branches (SVP-5 to SVP-9) | Same; identity reviewer for slots | From the entry of one block, a second person can follow every option to an exit using the returned keys alone, every line on the way has text or is a named peripheral gap, and every stop is explained |

No first scope is named, because no structure has been supplied. If step 2 shows that complete scenes are rare and scattered, the correct result is that no block can be offered yet, and the project waits for better text.

### Admitting the first scope

1. The source reviewer repeats the tests from the evidence files and records `ACCEPTED` for one release and scope, with its open gaps.
2. A gate review completes the reconnaissance against the actual structure and confirms this design. It fixes participants, languages, channels and the stopping boundary.
3. The owner instructs one operation on a block or context set in that scope that has passed its own test.
4. **Only the owner opens the lock.** The change is published as a draft pull request. It names the one operation, links the acceptance record and quotes the owner's instruction. If the operation is a story block, it also fills in the `sequential_execution` fields of the [continuation policy](../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md), with `unit_type: other` and the kind of block named in words. It considers whether any person's evaluation should stay open ([evaluation holds](../../characters/README.md#evaluation-holds)). A merge is not the instruction, because the repository's CI agent merges ordinary series changes.

A later run under an OPEN lock needs the same instruction and the same record. Work stops after the authorized unit or range. In a range, the high-water mark and the next-operation fields advance when a block closes. An interrupted block restarts from its last committed record under the continuation policy. When a run closes, `evaluation_readiness` is `PENDING_ANALYSIS` while any reconciliation row, from this run or an earlier one, still has a change to a character product to be decided or applied. It is `ACCEPTED` once none has and the other closeout conditions of the [evaluation rules](../../characters/README.md#evaluation-holds) are met. A row whose outcome is `OPEN`, with both accounts recorded, does not keep it pending.

## Working on this project

Read this page, the [source register](SVP_SOURCE_AND_INTAKE.md) and the method before proposing work. The register comes second because the state of a scope decides what kind of statement is possible. Anyone on a reading team works instead from a packet, and the integrator reads the repository for them ([reading roles](SVP_SYNTHESIS_ARCHITECTURE.md#reading-roles)).

Reasoning classes follow the [routing policy](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md): `BOUNDED_STANDARD` for counts and deterministic joins; `SUBSTANTIVE_ANALYSIS` for readings and studies; `DEEP_SYNTHESIS` for the weight of gaps, disputed identity, reconciliation, monographs and models; `PREMIUM_QUALITY_FIRST` for changes to this design and any claim that crosses scopes.

## Design review

A reviewer who had not written these files examined them on 2026-12-31. The first reading found 11 major faults and none that was critical. A second reading by the same reviewer confirmed that all of them had been corrected. It judged the character design ready, and the story design and the source register ready with conditions. The author then met those conditions. The coordinating agent of this work checked the result against the review, but no independent reader has examined that last round.

The reviewer saw no game data. The review therefore covers the design alone. It accepts no source, admits nothing and does not open the lock.
