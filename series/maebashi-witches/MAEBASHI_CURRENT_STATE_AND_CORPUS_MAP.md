---
title: Maebashi Witches Current State and Corpus Map
series: MAEBASHI
artifact_type: current_state_corpus_map
scope: Maebashi Witches project routing, retained V1 analysis, and V2 audiovisual foundation
generation: V2
status: canonical
source_boundary: "Existing V1 analysis of TV Episodes 1–12; V2 verified WebRip TV E01–E12 technical inventory locked on 2026-12-05; independent AV run MAEBASHI-V2-IND-AV-01 E01–E12 + Independent Retrospective FROZEN on 2026-12-05T22:21:32Z (`draft_noncurrent`, zero V1 exposure), advancing to MAEBASHI-V2-V1-REC-01"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: V2 Analysis/00 Frameworks/MAEBASHI_ANALYTICAL_METHOD_V2.md
  method_status: canonical
  synthesis_architecture: V2 Analysis/00 Frameworks/MAEBASHI_SYNTHESIS_ARCHITECTURE_V2.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - V2 Analysis/01 Source Lock and Inventory/MAEBASHI_V2_SOURCE_MANIFEST.md
    - V2 Analysis/01 Source Lock and Inventory/MAEBASHI_SOURCE_ANOMALY_LEDGER.md
    - V2 Analysis/03 Longitudinal Ledgers/MAEBASHI_CHARACTER_STATE_LEDGER.md
    - V2 Analysis/03 Longitudinal Ledgers/MAEBASHI_CHARACTER_BEHAVIOR_AND_DECISION_LEDGER.md
    - V2 Analysis/03 Longitudinal Ledgers/MAEBASHI_JAPANESE_VOICE_AND_REGISTER_LEDGER.md
    - V2 Analysis/03 Longitudinal Ledgers/MAEBASHI_DIRECTED_RELATIONSHIP_MATRIX.md
    - V2 Analysis/03 Longitudinal Ledgers/MAEBASHI_MUSICAL_DRAMATURGY_LEDGER.md
    - V2 Analysis/03 Longitudinal Ledgers/MAEBASHI_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md
    - V2 Analysis/04 Character and Specialist Analysis/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS.md
    - V2 Analysis/07 Audits and Manifests/MAEBASHI_AV_COVERAGE_AND_RECONCILIATION_INDEX.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: MAEBASHI-V2-V1-REC-01
sequential_execution:
  mode: continuous_sequential
  unit_type: episode
  authorized_start: MAEBASHI-E01
  terminal_boundary: MAEBASHI-E12
  committed_high_water_mark: MAEBASHI-E12
  next_candidate_operation: MAEBASHI-V2-V1-REC-01
  confirmation_between_units: false
  run_state: active
---

# Maebashi Witches — current state and corpus map

## Current authority and work state

This is the project's single current entrypoint under `series/maebashi-witches/`. The **V2 procedural foundation is established, E01–E12 technical sources are locked, and `MAEBASHI-V2-IND-AV-01` has COMPLETED AND FROZEN all 12 independent episodes plus the E12 Completion/Architecture Audit and Independent Full-Series Retrospective (`12/12`, `draft_noncurrent`, `freeze_utc: 2026-12-05T22:21:32Z`, zero V1 exposure), advancing under continuous owner authorization into `MAEBASHI-V2-V1-REC-01` (V1 corpus claim reconciliation and canonical V2 ledger population)**.

The [V1 corpus map](V1%20Analysis/00_README_AND_CORPUS_MAP.md) remains the generation-local route to the existing analytical corpus. V1's twelve readings and existing specialist/comparative pieces retain their established analytical authority within their declared boundaries until an evidence-supported successor is accepted. Later explicit corrections already present within a V1 reading govern over its earlier formulation. No V1 artifact is superseded merely by opening or executing the independent V2 run.

| Dimension | Present state |
|---|---|
| V2 independent run | `MAEBASHI-V2-IND-AV-01`: **FROZEN (`2026-12-05T22:21:32Z`)** (`continuous_sequential`, `MAEBASHI-E01` through `MAEBASHI-E12`), **12/12 episodes accepted within run** + E12 completion/role-gap audit & [MAEBASHI_V2_INDEPENDENT_RETROSPECTIVE.md](V2%20Analysis/06%20Synthesis/Independent%20AV/MAEBASHI_V2_INDEPENDENT_RETROSPECTIVE.md) frozen (`draft_noncurrent`; final run-local state at [MAEBASHI_V2_INDEPENDENT_STATE.md](V2%20Analysis/03%20Longitudinal%20Ledgers/Independent%20AV/MAEBASHI_V2_INDEPENDENT_STATE.md)) |
| V1 reconciliation run | `MAEBASHI-V2-V1-REC-01`: authorized now that the full independent E01–E12 + retrospective baseline is frozen, **READY_TO_RELEASE_V1**, 0/12 episode audits accepted |
| Current V2 findings | Zero promoted to canonical current authority; all 26 frozen independent E01–E12 deliverables remain `draft_noncurrent` (`do_not_use_as_current_authority: true`) until post-freeze reconciliation acceptance |
| Source reconnaissance | Complete; WebRip 1080p HEVC-10bit + Japanese AAC + JP-only ASS derivative + partial screenshot derivatives verified for E01–E12 |
| Source delivery and lock | **VERIFIED** for E01–E12 technical inventory in [source manifest](V2%20Analysis/01%20Source%20Lock%20and%20Inventory/MAEBASHI_V2_SOURCE_MANIFEST.md) (4 technical provenance notes in anomaly ledger); **12/12 episodes inspected** (E01–E11 previews quarantined; E12 full finale with no preview) |
| Required perception | **VERIFIED** across 60 fresh independent E01–E12 workers (5/episode + 2 fresh blind retrospective contexts; `gemini-4-neon-xhigh` observed runtime, `1.0 fps` video + continuous Japanese audio + targeted 1080p stills/subsecond bursts/WAV measurements) |
| Execution authority | Owner continuous-sequential authorization (2026-12-05): TV E01–E12 independent AV analysis, independent retrospective, and V1 reconciliation with canonical ledger updates; stop before monographs, specialist syntheses, final synthesis, supplemental materials, or reconstruction evaluations |
| Sequential analysis lock | **OPEN** |
| Permitted preparatory work | Pin V1 baseline commit receipt and execute `MAEBASHI-V2-V1-REC-01` claim-level audits, targeted neutral AV reinspections, and canonical V2 ledger population |
| Next narrative operation | `MAEBASHI-V2-V1-REC-01` (V1 reconciliation & canonical ledger write-through) |

Active run state is recorded in the YAML front matter (`sequential_execution` block) and mirrored in [AV coverage and reconciliation index](V2%20Analysis/07%20Audits%20and%20Manifests/MAEBASHI_AV_COVERAGE_AND_RECONCILIATION_INDEX.md). All independent E01–E12 observations, readings, transactions, run-local state, and retrospective remain `draft_noncurrent` with a true current-authority veto until post-freeze reconciliation acceptance.

## Governing foundation

| Responsibility | Current artifact |
|---|---|
| Source reading and series-specific analytical questions | [Analytical method](V2%20Analysis/00%20Frameworks/MAEBASHI_ANALYTICAL_METHOD_V2.md) |
| Cumulative knowledge, synthesis dependencies, and authority | [Synthesis architecture](V2%20Analysis/00%20Frameworks/MAEBASHI_SYNTHESIS_ARCHITECTURE_V2.md) |
| Continuous audiovisual evidence and claim limits | [AV companion](V2%20Analysis/00%20Frameworks/MAEBASHI_CONTINUOUS_AV_COMPANION_METHOD_V2.md) |
| Independent run and V1 claim reconciliation | [Reconciliation profile](V2%20Analysis/00%20Frameworks/MAEBASHI_AV_RECONCILIATION_PROFILE_V2.md) |
| Roles, pilot, sequence, recovery, and stops | [Execution plan](V2%20Analysis/07%20Audits%20and%20Manifests/MAEBASHI_V2_EXECUTION_PLAN.md) |
| Neutral procedural dispatch to fresh source readers | [Blind worker packet](V2%20Analysis/07%20Audits%20and%20Manifests/MAEBASHI_V2_BLIND_WORKER_PACKET.md) |
| Foundation basis, decisions, and review record | [Bootstrap manifest](V2%20Analysis/07%20Audits%20and%20Manifests/MAEBASHI_V2_BOOTSTRAP_MANIFEST.md) |

## Evidence and cumulative homes

| Home | Responsibility |
|---|---|
| [Source manifest](V2%20Analysis/01%20Source%20Lock%20and%20Inventory/MAEBASHI_V2_SOURCE_MANIFEST.md) | Expected units; verified editions, identities, derivatives, and alignment when supplied |
| [Source anomaly ledger](V2%20Analysis/01%20Source%20Lock%20and%20Inventory/MAEBASHI_SOURCE_ANOMALY_LEDGER.md) | Acquisition, integrity, alignment, and inspection defects with affected claims and resolution |
| [Character state](V2%20Analysis/03%20Longitudinal%20Ledgers/MAEBASHI_CHARACTER_STATE_LEDGER.md) | Time-bounded knowledge, goals, capacities, changes, and uncertainties |
| [Behavior and decisions](V2%20Analysis/03%20Longitudinal%20Ledgers/MAEBASHI_CHARACTER_BEHAVIOR_AND_DECISION_LEDGER.md) | Ordinary conduct, choices, habits, preferences, constraints, and counterexamples |
| [Japanese, voice, and register](V2%20Analysis/03%20Longitudinal%20Ledgers/MAEBASHI_JAPANESE_VOICE_AND_REGISTER_LEDGER.md) | Verified wording, attribution, translation, delivery, and interlocutor-sensitive speech |
| [Directed relationships](V2%20Analysis/03%20Longitudinal%20Ledgers/MAEBASHI_DIRECTED_RELATIONSHIP_MATRIX.md) | A toward B separately from B toward A, with situation and knowledge boundary |
| [Musical dramaturgy](V2%20Analysis/03%20Longitudinal%20Ledgers/MAEBASHI_MUSICAL_DRAMATURGY_LEDGER.md) | Song and cue structure, voice, staging, listener access, recurrence, and causal interpretation |
| [Primary-source locators and claim revisions](V2%20Analysis/03%20Longitudinal%20Ledgers/MAEBASHI_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md) | Shared evidence identities, claims, prospective questions, dependencies, and attributable corrections |
| [Magic, customer encounters, and institutional ethics](V2%20Analysis/04%20Character%20and%20Specialist%20Analysis/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS.md) | Cumulative rules and encounter evidence; separate description, causal inference, and ethical appraisal |
| [AV coverage and reconciliation index](V2%20Analysis/07%20Audits%20and%20Manifests/MAEBASHI_AV_COVERAGE_AND_RECONCILIATION_INDEX.md) | Per-participant coverage/exposure; visual and non-song sound retrieval; required evidence obligations and acceptance |

These homes are initialized with contracts and zero accepted analytical records. Independent observations and cumulative state will first live in the isolated run-local homes defined by the architecture. They do not acquire current authority through location, a successful unit review, or a completed independent pass.

## Source and disclosure boundary

The intended new primary corpus is **Maebashi Witches TV E01–E12 in Japanese**, in a verified edition to be selected at source lock. In-episode opening/ending material, credits, quiet scenes, and post-credit narrative belong to whole-unit coverage; next-episode previews are separately classified and excluded from prospective narrative evidence. A mismatched edition or omitted segment is a source issue to resolve, not an invisible equivalence assumption.

V1 interpretations, external character profiles, reviews, later-unit material, cross-series comparisons, and retrospective commentary are withheld from independent workers. The repository-aware coordinator can use V1 to prepare a sealed audit baseline. It releases that baseline only after the independent E01–E12 readings, run-local state, review records, and independent retrospective are frozen. The neutral packet is the worker's procedural entry surface; this map is for coordinators and repository operators.

No supplemental narrative, production commentary, external comparison corpus, character simulation, or capability grading is admitted by this foundation. The architecture defines future synthesis responsibilities without claiming that those deliverables have been produced or separately dispatched.

## Retrieval and next transition

For an existing analytical question, start with the V1 map and its corrected readings. For V2 planning or execution, read this map, the method family, the source manifest, and the execution plan. For a disputed claim after reconciliation begins, retrieve its claim revision, acceptance record, source locator, and actual witness before relying on the newer wording.

The next coordinator transition is to bind verified source objects and genuine independent participants to a bounded owner-authorized run. Keep the lock closed if media access, required perception, independence, or the authorized scope remains unresolved. Once the whole run is authorized and prerequisites pass, ordinary episode closeouts and continuation follow that scope without repeated per-episode permission requests.
