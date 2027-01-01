---
title: "Honkai: Star Rail — Current entrypoint"
artifact_id: HSR_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: honkai-star-rail
version: "1.2"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Current entrypoint"
authority_scope: source_bounded_initial_design_only
source_boundary: "Historical target-projection metadata, plus an unverified report of a later 4.7.0 extraction; native source lock unbound; no narrative or AV inspection and no admitted units"
canonical_home: series/honkai-star-rail/CURRENT_STATE_AND_CORPUS_MAP.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: HSR_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: HSR_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  source_reconnaissance_scope: "Historical 4.4.0 March 7th form-family and March 7th and Dan Heng relationship projections and source metadata only; the reported 4.7.0 extraction was not inspected"
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - HSR_SOURCE_AND_INTAKE.md
    - HSR_IDENTITY_CROSSWALK.md
    - HSR_STATE_LEDGER.md
    - HSR_CLAIMS_AND_FORM.md
    - HSR_RECONSTRUCTION_CONTRACT.md
  sequential_analysis_lock: closed
  next_permitted_operation: NONE_AWAITING_RUN_AUTHORIZATION
---

# Honkai: Star Rail — current state and corpus map

The independent game project lives at `series/honkai-star-rail/` on continuing branch `series/honkai-star-rail`. HoYoverse is an evidence-library umbrella, not a shared analytical continuity. Genshin Impact and the other games retain independent roots and source horizons. Official game identity is confirmed by [HoYoverse's product listings](https://www.hoyoverse.com/en-us/news/); that reference supports bibliographic identity only.

## Current authority and source limit

This `INITIAL` design governs an unadmitted, source-bounded game project. Available evidence is a **March 7th form-family and a March 7th–Dan Heng relationship projection**, represented by historical normalization, source-audit and readiness metadata. The report uses snapshot date **2026-08-23** and build/version label **4.4.0**. These are historical report labels, not a verified current game version, a live-build assertion, or a whole-game coverage claim. The available target selection is an acquisition fact, not authorization to prioritize a character model over sequential foundation.

A later extraction labelled **4.7.0** has been reported by the source agent: 248,801 dialogue records in 19,300 scenes. These figures are reported and unverified, and they measure the extraction, not the game. Its English text is reported as read from the local client, and its Chinese and Japanese text as supplied by a version-matched mirror, which is a separate witness. It would be a first lock, not an update of the 4.4.0 projections. The [source register](HSR_SOURCE_AND_INTAKE.md#later-reported-extraction-470) gives the report, what is still missing and the terms used here.

Bounded reconnaissance inspected source hierarchy, maps and audit/readiness metadata. It did not read dialogue, play the game, inspect native assets, resolve the build manifest, verify every graph join, listen to voice or watch runtime scenes. Historical `PARTIAL` behavioral-profile readiness is not this project's reconstruction certification. Even reported `COMPLETE_FOR_DECLARED_SCOPE` fields concern that narrow derivative class, not the game or subject as a whole.

**SEQUENTIAL_ANALYSIS_LOCK = CLOSED**. No run or owner run approval is recorded. `NONE_AWAITING_RUN_AUTHORIZATION` remains the next permitted sequential operation, for both missions. The historical target package is a reported boundary, not a verified one; native source binding is **UNRESOLVED**. No source units or targets are admitted for substantive reading or modeling.

## Two missions and their current state

The project has a **story mission** and a **character mission**. Neither waits for the other to cover the title. The [architecture](HSR_SYNTHESIS_ARCHITECTURE.md#two-missions) describes both and sets the order of work, and the [contract](HSR_RECONSTRUCTION_CONTRACT.md) governs character work.

| Field | Present value, whole title | Advances only when |
|---|---|---|
| `source_current` | `EMPTY`. No scope is `ACCEPTED`. Reported only: the 4.4.0 projection and the 4.7.0 extraction | A source reviewer accepts a named scope |
| `story_current` | `EMPTY`. Story blocks accepted: 0 | A reading or checkpoint is accepted |
| `character_current` | `EMPTY`. Studies: 0. Monographs: 0. No person assessed | A study or monograph is accepted at a stated horizon |
| `reconstruction_current` | `EMPTY`. No model | A model is accepted |
| `validation` | `NONE` | A test of a named model version is judged |
| `modality` | Nothing inspected as text, still image, machine audio, listening or runtime viewing | That channel is inspected for a named scope |

One row per scope replaces these title-wide values once a scope exists. No field advances another. `ANALYSIS_CURRENT` in older text means `story_current` and `character_current` together. `SOURCE_CURRENT` in older text named the reported package; `source_current` counts only accepted scopes.

### Story coverage by surface

The list is a planning list. It has not been checked against native records, and the source agent may correct it. Totals wait for the release to be bound.

| Surface | Native total | Reachable | In an accepted scope | In accepted readings | Unresolved |
|---|---|---|---|---|---|
| Main story missions | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Companion missions | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Adventure and daily missions | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Limited events | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Game modes with their own story | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Private messages | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Express visitors | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Readables | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Profile and archive text | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |
| Archive and battle voice text | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 | `NOT_MEASURED` |

The counts of the 4.4.0 projections in the source register concern a form family and one pair. They are not story coverage. Whether main-story dialogue carried by `PlayTimeline` exists in the later extraction is the open question that decides most of this table.

## Canonical routes

| Responsibility | Home | Current state |
|---|---|---|
| Evidence and reading discipline | [HSR_ANALYTICAL_METHOD.md](HSR_ANALYTICAL_METHOD.md) | Governing initial design for both missions |
| Missions, order of work, reconciliation and synthesis gates | [HSR_SYNTHESIS_ARCHITECTURE.md](HSR_SYNTHESIS_ARCHITECTURE.md) | Governing initial design |
| Source lock, terms, tests, source tasks, intake and AV obligations | [HSR_SOURCE_AND_INTAKE.md](HSR_SOURCE_AND_INTAKE.md) | Required; metadata inventory and explicit gaps only |
| Technical identity / source joins | [HSR_IDENTITY_CROSSWALK.md](HSR_IDENTITY_CROSSWALK.md) | Required; no adjudicated people or joins |
| Temporal, character, relationship, knowledge, institution, world-rule and branch state | [HSR_STATE_LEDGER.md](HSR_STATE_LEDGER.md) | Required; zero narrative observations |
| Claims, themes, language/form, counterreadings and reconciliation between missions | [HSR_CLAIMS_AND_FORM.md](HSR_CLAIMS_AND_FORM.md) | Required; zero literary claims |
| Character mission: bounded studies, qualification, monographs, models and tests | [HSR_RECONSTRUCTION_CONTRACT.md](HSR_RECONSTRUCTION_CONTRACT.md) | Required design; no person assessed, no study, model, dossier or capability grade |

These five supporting homes have distinct responsibilities. No empty reading/study/model folders are created. Source shortcomings and exact restart obligations are in the source register.

## Next bootstrap operation and future admission

| Question | Present answer |
|---|---|
| Next permitted operation | `NONE_AWAITING_RUN_AUTHORIZATION`, for both missions. The source work below gives no permission to read |
| Missing for either mission | A verified release identity (`HSR-SRC-01`) |
| Missing for a story block | Dialogue reached through `PlayTimeline`, joined to its missions, and stored links from mission to task to dialogue for one whole block (`HSR-SRC-02`, `HSR-SRC-05`, and `HSR-SRC-03` where a link depends on two forms being one person), and proof that every member was released (`HSR-8`) |
| Missing for a character study | One context set in which each form is separate and each line names its language witness (`HSR-SRC-03`, `HSR-SRC-05`), and proof that every member was released (`HSR-8`). Any subject may be proposed; the March 7th and Dan Heng projections give no priority |
| Next owner | The source agent supplies exports. The source reviewer repeats the tests and accepts a named scope or refuses it. The owner alone admits |
| Diagnostic test | `HSR-0` first: is the release identified? Then `HSR-1` and `HSR-5`: is timeline dialogue present and joined to missions, and is the mirror the same build? For the earliest main-story block follow `HSR-4` (order), `HSR-9` (branches) and `HSR-8` (release). A study needs `HSR-5`, `HSR-6`, `HSR-8` and `HSR-9` for its scenes. `HSR-2` and `HSR-3` decide what may be claimed from wording, and `HSR-7` can wait. Before `HSR-8` the owner says whether official release notices may be looked up. The [source tasks](HSR_SOURCE_AND_INTAKE.md#source-tasks) give each pass criterion |
| First unit | None can be named. No native membership or order for a block is recorded here. The earliest main-story block that passes [is offered first](HSR_ANALYTICAL_METHOD.md#causal-blocks-membership-and-closure) |

A new source can be inventoried without becoming admitted. Before a future run, record exact source lock, whole-unit or context-set membership, disclosure/chronology policy, inspection lanes, execution/review owners, stop boundary, explicit bounded authorization and, for a story block, the `sequential_execution` fields of the [continuation policy](../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md#5-high-water-mark-and-checkpoint-contract). Narrow diagnostic inspection cannot become undeclared character analysis or an undeclared story reading.

**Admission queue.** One queue serves both missions, and it is empty. An entry names the story block or context set, the mission that asked for it, and what each mission will take from it. The owner sets the order, and one block or range is active at a time. In a range, `committed_high_water_mark` and `next_candidate_operation` advance when a block closes, and `unit_type` is `other`, with the kind of unit named in words. A study of material already accepted and admitted needs its own authorization, may run beside a story run and takes no place in the queue. Its authorization is recorded here and in the study's front matter, not in `next_permitted_operation`, which belongs to the story run.

**Opening the lock.** Only the owner opens the lock or authorizes a run under an open one. The change that does so is published as a draft PR, names one operation, and links the acceptance record of the scope and the owner's instruction in its own words. A merge by itself is not that instruction, because the [CI agent](../../governance/policies/NIGHTLY_ANALYTICAL_INTEGRATION.md) merges ordinary series PRs.

An active run holds character evaluation for the whole title ([evaluation holds](../../characters/README.md#evaluation-holds)). The change that admits a run may name subjects with settled evidence as `OPEN`; none qualifies today. When a run closes, `evaluation_readiness` stays `PENDING_ANALYSIS` while any reconciliation row still has a change to a character product to be decided or applied. A row left `OPEN` with both accounts recorded does not count.

Source reconstruction uses `BOUNDED_STANDARD` when joins are deterministic, escalating interpretive identity questions. Future readings and bounded character studies use `SUBSTANTIVE_ANALYSIS`; state/continuity reconciliation, monographs, relationship syntheses and models use `DEEP_SYNTHESIS`. Architecture and integrated release synthesis use `PREMIUM_QUALITY_FIRST`, with independent review of source joins, state leakage and compression as the expected reliability gain. Actual execution surface is resolved under current repository routing, not frozen by a product name here.

Resume from this entrypoint, the full frameworks and current/historical control records. Carry full delivered analyses in later handoffs, never summary-only replacements. A source or publication milestone cannot open the analysis lock.

## Document history

- 2026-12-31, version 1.2: stated both missions, their currentness and the next operation. Narrowed on purpose: "main-story and identity/graph gaps for any proposed first scope" now means the gaps that block the scope proposed, so a main-story gap alone does not stop a character scope; and `SOURCE_CURRENT`, which named the reported package, is replaced by a field that counts only accepted scopes. The lock stays CLOSED.

## Design review

On 2026-12-31 a reviewer who had not written these files examined them twice. The first reading found one critical fault and fourteen major faults that concerned this title. The second found no critical fault left and judged the design ready once the remaining named points were fixed. Those points were then fixed. The coordinating agent checks that last round; no independent reader has. The reviewer saw no game data, so the review covers the design alone. It accepts no source, admits nothing and does not open the lock.
