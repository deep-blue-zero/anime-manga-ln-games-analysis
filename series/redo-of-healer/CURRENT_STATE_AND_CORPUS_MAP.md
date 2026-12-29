---
series: redo-of-healer
artifact_id: RH3_MAP
artifact_type: current_state_and_corpus_map
version: "1.3"
authority_generation: V3
scope: "Series navigation and V3 run state only"
source_boundary: "Japanese light novels V01–V10, V10 promotional sample excluded"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: V3/METHOD.md
  synthesis_architecture: V3/ARCHITECTURE.md
  method_status: canonical
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - V3/FOUNDATION.md
    - V3/source/LOCK.md
    - V3/source/WITNESSES.tsv
    - V3/source/SPINE.tsv
    - V3/source/ROUTES.tsv
    - V3/ledger/REGISTER.md
    - V3/audit/ORIGINS.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: V04
sequential_execution:
  run_id: RH3-JP-V01-V10
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V10
  committed_high_water_mark: V03
  next_candidate_operation: V04
  confirmation_between_units: false
  run_state: active
---

# Redo of Healer · Japanese light novels

**Current literary authority remains the [frozen V2 release guide](V2%20Analysis/05%20Final%20Synthesis%20and%20Release/00_README.md).** The guide covers V01–V10 and the earlier claim and specialist record. Use the [publication inventory](V3/audit/ORIGINS.md) to distinguish archived texts, the Git copies and the [chronological evidence ledger](V2%20Analysis/04%20Evidence%20and%20Indexes/10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md). V1 is historical. This map governs retrieval and operations only.

## V3 sequential reread and audit

The owner authorized one continuous, ordered reread of the same ten Japanese volumes. The new readings and their corrections are candidates for owner review. Internal acceptance in this sequence does not promote them over V2, authorize a new volume or assess reconstruction capability.

Read the [method](V3/METHOD.md), [architecture](V3/ARCHITECTURE.md), [source lock](V3/source/LOCK.md), [register](V3/ledger/REGISTER.md) and [foundation](V3/FOUNDATION.md). Use the last accepted transaction and its full dependencies before continuing. Keep comparisons outside the source-first reading packets.

`SEQUENTIAL_ANALYSIS_LOCK = OPEN`

The verified reading frontier in this commit is V03. The next permitted operation is V04.

## Accepted transactions

The numerical sequence below is the recovery route. Each record binds the reading, observations, state, forecast, critical review, audit and any checkpoint for its horizon.

| Unit | Full argument | Evidence | Reconciliation |
|---|---|---|---|
| [V01](V3/transactions/V01.md) | [Reading](V3/readings/RH_V01_DEEP_READING.md) | [Occurrences](V3/ledger/V01.tsv) · [State](V3/ledger/V01.md) | [Audit](V3/audit/V01.md) · [Checkpoint](V3/checkpoints/V01.md) |
| [V02](V3/transactions/V02.md) | [Reading](V3/readings/RH_V02_DEEP_READING.md) | [Occurrences](V3/ledger/V02.tsv) · [State](V3/ledger/V02.md) | [Audit](V3/audit/V02.md) · [Checkpoint](V3/checkpoints/V02.md) |
| [V03](V3/transactions/V03.md) | [Reading](V3/readings/RH_V03_DEEP_READING.md) | [Occurrences](V3/ledger/V03.tsv) · [State](V3/ledger/V03.md) | [Audit](V3/audit/V03.md) · [Checkpoint](V3/checkpoints/V03.md) |
