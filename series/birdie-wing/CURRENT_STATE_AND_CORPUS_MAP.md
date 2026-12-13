---
title: "Birdie Wing — Current State and Corpus Map"
artifact_id: BW_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: birdie-wing
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Canonical project routing, initiation state and admitted-source boundary"
source_boundary: "BW-E01–BW-E25 (S01E01–S02E12) admitted"
created: 2026-12-11
last_updated: 2026-12-13
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — Current State and Corpus Map

**Scope.** The 25 numbered episodes of the original Japanese television anime, in release order across two seasons. The [source register](BW_SOURCE_REGISTER.md) identifies the local candidates and their provenance limits. Git holds the analytical foundation. The extraction workspace holds the witnesses, derivatives and historical E01 review.

```yaml
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: BW_ANALYTICAL_METHOD.md
  synthesis_architecture: BW_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  source_reconnaissance_complete: true
  required_ledgers_initialized: true
  sequential_analysis_lock: open
  next_permitted_operation: NONE
sequential_execution:
  mode: continuous_sequential
  unit_type: episode
  authorized_start: BW-E01
  terminal_boundary: BW-E25
  committed_high_water_mark: BW-E25
  next_candidate_operation: NONE
  confirmation_between_units: false
  run_state: completed
```

**SEQUENTIAL_ANALYSIS_LOCK = OPEN (Run Completed at Terminal Boundary `BW-E25`).** The authorized `continuous_sequential` run across all `25` numbered episodes of *BIRDIE WING -Golf Girls' Story-* (`BW-E01` / `S01E01` through `BW-E25` / `S02E12`, with `confirmation_between_units: false` and the Season 1 Architecture Review Checkpoint completed at `BW-E13` `v1.1`) is **COMPLETE** (`committed_high_water_mark: BW-E25`, `run_state: completed`, `next_permitted_operation: NONE`, `next_candidate_operation: NONE`). All `25/25` episodes are completely admitted and reconciled across all three independent roles (`Principal & Integrator`, `Independent Specialist`, and two-stage blind-first `Critical Reviewer`), with `100%` native RTX 3080 Ti NVDEC HEVC 10-bit decoding across Season 2 (`BW-E14`–`BW-E25`), `BW-E23`'s audio-first verification & residual independent-text `OPEN` boundary preserved explicitly in `BW-CL-0075`, and full-series Initiation §5.5.1 per-subject monograph qualification decisions recorded in [BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md](BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md) (`40` individually assessed subjects: `27` `QUALIFIED_PENDING` outstanding production obligations and `13` individually assessed `DEFERRED_EVIDENCE`, with minor single-scene/incidental figures explicitly left unassessed). Remote publication and the separate post-sequential synthesis/monograph phase require separate owner authorization. The existing private E01 analysis remains historical and unreferenced outside this generation's admitted evidence.

## Shared execution profile

- **Principal analyst and analytical integrator:** Gemini 4 Neon with Extra High reasoning (observed via Antigravity session setting `Gemini 4 Neon (XHigh)`), running on the local owner Windows workstation.
- **Independent multi-agent configuration (topology §4.1):** Per episode, two freshly spawned subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`) inheriting the parent model (`Model: inherit`; per-subagent reasoning control not separately exposed by runtime), operating read-only on the Git worktree with direct witness inspection and two-stage blind-first critical review.
- **Media processing and inspection:** Preview encoding runs on NVIDIA GeForce RTX 3080 Ti GPU (`h264_nvenc`). Hardware decode (`-hwaccel cuda`) is attempted first on every video decode; Season 1 IrizaRaws H.264 `High 10` (`yuv420p10le`, 10-bit) witnesses exceed NVDEC H.264 8-bit capability and explicitly fall back to CPU decode (logged per episode), while HEVC 10-bit / H.264 8-bit witnesses decode on NVDEC. Standing lane is `BUNDLE_MEDIATED`, with direct multimodal frame, Japanese audio, and targeted continuous clip/high-fps burst inspection verified per episode.

## Start here

| Artifact | Responsibility |
| --- | --- |
| [Analytical method](BW_ANALYTICAL_METHOD.md) | Episode procedure, source horizons, golf and character lenses, evidence and audiovisual review |
| [Synthesis architecture](BW_SYNTHESIS_ARCHITECTURE.md) | Cumulative responsibilities, independent reading roles, synthesis dependencies and completion gates |
| [Source register](BW_SOURCE_REGISTER.md) | Candidate episode identities, numbering and derivative limitations |
| [Competitive state](BW_COMPETITIVE_STATE_LEDGER.md) | Match state, techniques and access to competition |
| [Character and relationship state](BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md) | Directed relationships, knowledge and conduct |
| [Evidence and claims](BW_EVIDENCE_AND_CLAIM_LEDGER.md) | Stable locators, prospective adjudication, claim revisions and AV evidence obligations |

Source and locator administration uses `BOUNDED_STANDARD`. Episode reading, specialist examination and critical review use `SUBSTANTIVE_ANALYSIS`. Cross-season convergence and substantial monographs use `DEEP_SYNTHESIS`.

## Admitted episodes

| Episode | Season alias | Entering freeze | Deep reading | Checkpoint |
| --- | --- | --- | --- | --- |
| `BW-E01` | `S01E01` | [Entering freeze](episodes/e01/BW_E01_ENTERING_FREEZE.md) | [Deep reading](episodes/e01/BW_E01_DEEP_READING.md) | [Checkpoint](episodes/e01/BW_E01_CHECKPOINT.md) |
| `BW-E02` | `S01E02` | [Entering freeze](episodes/e02/BW_E02_ENTERING_FREEZE.md) | [Deep reading](episodes/e02/BW_E02_DEEP_READING.md) | [Checkpoint](episodes/e02/BW_E02_CHECKPOINT.md) |
| `BW-E03` | `S01E03` | [Entering freeze](episodes/e03/BW_E03_ENTERING_FREEZE.md) | [Deep reading](episodes/e03/BW_E03_DEEP_READING.md) | [Checkpoint](episodes/e03/BW_E03_CHECKPOINT.md) |
| `BW-E04` | `S01E04` | [Entering freeze](episodes/e04/BW_E04_ENTERING_FREEZE.md) | [Deep reading](episodes/e04/BW_E04_DEEP_READING.md) | [Checkpoint](episodes/e04/BW_E04_CHECKPOINT.md) |
| `BW-E05` | `S01E05` | [Entering freeze](episodes/e05/BW_E05_ENTERING_FREEZE.md) | [Deep reading](episodes/e05/BW_E05_DEEP_READING.md) | [Checkpoint](episodes/e05/BW_E05_CHECKPOINT.md) |
| `BW-E06` | `S01E06` | [Entering freeze](episodes/e06/BW_E06_ENTERING_FREEZE.md) | [Deep reading](episodes/e06/BW_E06_DEEP_READING.md) | [Checkpoint](episodes/e06/BW_E06_CHECKPOINT.md) |
| `BW-E07` | `S01E07` | [Entering freeze](episodes/e07/BW_E07_ENTERING_FREEZE.md) | [Deep reading](episodes/e07/BW_E07_DEEP_READING.md) | [Checkpoint](episodes/e07/BW_E07_CHECKPOINT.md) |
| `BW-E08` | `S01E08` | [Entering freeze](episodes/e08/BW_E08_ENTERING_FREEZE.md) | [Deep reading](episodes/e08/BW_E08_DEEP_READING.md) | [Checkpoint](episodes/e08/BW_E08_CHECKPOINT.md) |
| `BW-E09` | `S01E09` | [Entering freeze](episodes/e09/BW_E09_ENTERING_FREEZE.md) | [Deep reading](episodes/e09/BW_E09_DEEP_READING.md) | [Checkpoint](episodes/e09/BW_E09_CHECKPOINT.md) |
| `BW-E10` | `S01E10` | [Entering freeze](episodes/e10/BW_E10_ENTERING_FREEZE.md) | [Deep reading](episodes/e10/BW_E10_DEEP_READING.md) | [Checkpoint](episodes/e10/BW_E10_CHECKPOINT.md) |
| `BW-E11` | `S01E11` | [Entering freeze](episodes/e11/BW_E11_ENTERING_FREEZE.md) | [Deep reading](episodes/e11/BW_E11_DEEP_READING.md) | [Checkpoint](episodes/e11/BW_E11_CHECKPOINT.md) |
| `BW-E12` | `S01E12` | [Entering freeze](episodes/e12/BW_E12_ENTERING_FREEZE.md) | [Deep reading](episodes/e12/BW_E12_DEEP_READING.md) | [Checkpoint](episodes/e12/BW_E12_CHECKPOINT.md) |
| `BW-E13` | `S01E13` | [Entering freeze](episodes/e13/BW_E13_ENTERING_FREEZE.md) | [Deep reading](episodes/e13/BW_E13_DEEP_READING.md) | [Checkpoint](episodes/e13/BW_E13_CHECKPOINT.md) |
| `BW-E14` | `S02E01` | [Entering freeze](episodes/e14/BW_E14_ENTERING_FREEZE.md) | [Deep reading](episodes/e14/BW_E14_DEEP_READING.md) | [Checkpoint](episodes/e14/BW_E14_CHECKPOINT.md) |
| `BW-E15` | `S02E02` | [Entering freeze](episodes/e15/BW_E15_ENTERING_FREEZE.md) | [Deep reading](episodes/e15/BW_E15_DEEP_READING.md) | [Checkpoint](episodes/e15/BW_E15_CHECKPOINT.md) |
| `BW-E16` | `S02E03` | [Entering freeze](episodes/e16/BW_E16_ENTERING_FREEZE.md) | [Deep reading](episodes/e16/BW_E16_DEEP_READING.md) | [Checkpoint](episodes/e16/BW_E16_CHECKPOINT.md) |
| `BW-E17` | `S02E04` | [Entering freeze](episodes/e17/BW_E17_ENTERING_FREEZE.md) | [Deep reading](episodes/e17/BW_E17_DEEP_READING.md) | [Checkpoint](episodes/e17/BW_E17_CHECKPOINT.md) |
| `BW-E18` | `S02E05` | [Entering freeze](episodes/e18/BW_E18_ENTERING_FREEZE.md) | [Deep reading](episodes/e18/BW_E18_DEEP_READING.md) | [Checkpoint](episodes/e18/BW_E18_CHECKPOINT.md) |
| `BW-E19` | `S02E06` | [Entering freeze](episodes/e19/BW_E19_ENTERING_FREEZE.md) | [Deep reading](episodes/e19/BW_E19_DEEP_READING.md) | [Checkpoint](episodes/e19/BW_E19_CHECKPOINT.md) |
| `BW-E20` | `S02E07` | [Entering freeze](episodes/e20/BW_E20_ENTERING_FREEZE.md) | [Deep reading](episodes/e20/BW_E20_DEEP_READING.md) | [Checkpoint](episodes/e20/BW_E20_CHECKPOINT.md) |
| `BW-E21` | `S02E08` | [Entering freeze](episodes/e21/BW_E21_ENTERING_FREEZE.md) | [Deep reading](episodes/e21/BW_E21_DEEP_READING.md) | [Checkpoint](episodes/e21/BW_E21_CHECKPOINT.md) |
| `BW-E22` | `S02E09` | [Entering freeze](episodes/e22/BW_E22_ENTERING_FREEZE.md) | [Deep reading](episodes/e22/BW_E22_DEEP_READING.md) | [Checkpoint](episodes/e22/BW_E22_CHECKPOINT.md) |
| `BW-E23` | `S02E10` | [Entering freeze](episodes/e23/BW_E23_ENTERING_FREEZE.md) | [Deep reading](episodes/e23/BW_E23_DEEP_READING.md) | [Checkpoint](episodes/e23/BW_E23_CHECKPOINT.md) |
| `BW-E24` | `S02E11` | [Entering freeze](episodes/e24/BW_E24_ENTERING_FREEZE.md) | [Deep reading](episodes/e24/BW_E24_DEEP_READING.md) | [Checkpoint](episodes/e24/BW_E24_CHECKPOINT.md) |
| `BW-E25` | `S02E12` | [Entering freeze](episodes/e25/BW_E25_ENTERING_FREEZE.md) | [Deep reading](episodes/e25/BW_E25_DEEP_READING.md) | [Checkpoint](episodes/e25/BW_E25_CHECKPOINT.md) |

## Active candidate operation

**NONE — Sequential Run Completed at `BW-E25` (`S02E12`).** All `25/25` numbered episodes (`BW-E01`–`BW-E25`, Season 1 + Season 1 Architecture Review Checkpoint `v1.1` + Season 2) are admitted, reconciled across three independent roles, and recorded at `committed_high_water_mark: BW-E25` with `run_state: completed`, `next_permitted_operation: NONE`, and `next_candidate_operation: NONE`. All sequential prerequisites for specialist readiness ahead of the separate post-sequential synthesis and character-monograph phase (`BW_SYNTHESIS_ARCHITECTURE.md`) are satisfied, including `40` itemized per-subject Initiation §5.5.1 monograph qualification decisions in [BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md](BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md) (`27` individual `QUALIFIED_PENDING` outstanding production obligations, `13` individually assessed `DEFERRED_EVIDENCE`, `0` grouped `BW-E25` rows, and minor single-scene/incidental figures explicitly left unassessed). Under Initiation §5.5.1, the character-monograph layer remains pending production and acceptance of all `27` `QUALIFIED_PENDING` monographs in the separate synthesis phase. No further source admission or remote push is permitted without separate owner authorization.
