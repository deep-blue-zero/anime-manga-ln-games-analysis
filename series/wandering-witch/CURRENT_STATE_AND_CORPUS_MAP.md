---
title: "Wandering Witch — Current State and Corpus Map"
artifact_id: WW_CURRENT_STATE
artifact_type: current_state_and_corpus_map
version: "1.16"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Current routing, lock and run state for the INITIAL architecture; literary findings live in the readings and registers, not here"
source_boundary: "Japanese main volumes 01–25 byte-verified and structurally mapped; run WW-RUN-20261211-A active with committed high-water mark WW-MAIN-V08; 2014 Upper and Lower editions unadmitted"
created: 2026-11-07
last_updated: 2026-12-23
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: WW_ANALYTICAL_METHOD.md
  synthesis_architecture: WW_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - SOURCE_AND_EDITION_REGISTER.md
    - STORY_DISCLOSURE_AND_RECURRENCE_ATLAS.md
    - PERSONA_RELATIONSHIP_AND_VOICE_LEDGER.md
    - EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md
    - READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: WW-MAIN-V09
sequential_execution:
  run_id: WW-RUN-20261211-A
  mode: continuous_sequential
  unit_type: volume
  authorized_start: WW-MAIN-V01
  terminal_boundary: WW-MAIN-V25
  committed_high_water_mark: WW-MAIN-V08
  next_candidate_operation: WW-MAIN-V09
  confirmation_between_units: false
  run_state: active
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
do_not_use_as_literary_evidence: true
---

# Wandering Witch: current entrypoint

The canonical project is **Wandering Witch: The Journey of Elaina / 魔女の旅々**, also routed from the evidence-library alias **Elaina**, at `series/wandering-witch/`. The manifest attributes the work to **白石 定規 / Jougi Shiraishi**. The architecture lifecycle is INITIAL. Findings about the story and its characters live in the readings and registers routed below, never in this entrypoint.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V08**. The full checkpoint after `WW-MAIN-V05`, `WW-CP-01`, is committed as a [frozen document](checkpoints/WW_CP_01_CHECKPOINT.md), and its changes stand in the registers, with later corrections in `WW-R-9059` and the rows after it. Rules it led to are in gate decision `WW-GR-0005` of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions) and govern from `WW-MAIN-V06` on. From `WW-MAIN-V07` the analysis is written in English with translated quotations (`WW-GR-0006`); what was accepted before stands in Japanese. The checkpoint qualified twenty-five subjects for a character monograph. All twenty-five are written, reviewed and committed under `studies/subjects/`; the table `Monograph qualification` in the [persona ledger](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER.md) links each one, and the [acceptance record](checkpoints/WW_CP_01_PORTRAIT_ACCEPTANCE.md) states how it was reviewed. The next permitted operation is **WW-MAIN-V09**. The next full checkpoint follows `WW-MAIN-V10`. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

## Current authority and corpus route

Begin here, then read the [analytical method](WW_ANALYTICAL_METHOD.md) and [synthesis architecture](WW_SYNTHESIS_ARCHITECTURE.md) in full. The design preserves local narrative units, disclosure and possible recurrence before making cross-volume claims. Whether the supplied chapters form self-contained encounters, linked movements or another pattern must be established from admitted sources.

| Initialized artifact | Responsibility |
|---|---|
| [Source and edition register](SOURCE_AND_EDITION_REGISTER.md) | Verified receipts for twenty-seven primary witnesses and five archived copies; retained audit-history contradiction; main/original/archived-copy partition; locator grammar |
| [Story, disclosure and recurrence atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS.md) and its [part 02](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md), which holds the recurrence edges from WW-MAIN-V05 on, and [part 03](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_03.md), which holds those of WW-MAIN-V01 to V04 | Local narrative boundaries, chronology, knowledge, local rule systems and cautiously evidenced recurrence |
| [Persona, relationship and voice ledger](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER.md) and its [part 02](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER_PART_02.md), which holds the state routes and the tie index | Named subjects as discovered, self-presentation, directed ties, Japanese expression and ordinary-life controls |
| [Evidence, argument and revision register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md) and its [part 02](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER_PART_02.md), which holds the revisions | Deterministic evidence, competing local/cross-series arguments, revision and forecast history |
| [Reading boundary and synthesis register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md) | Unit transactions, freezes, role gaps, convergence, independent evaluation and full-output handoff |

Each completed volume adds three further artifacts under the homes that [architecture section 5.2](WW_SYNTHESIS_ARCHITECTURE.md#52-standing-reading-configuration-and-physical-layout) defines: the full reading at `readings/WW_MAIN_Vnn_READING.md`, the volume register annex at `registers/WW_MAIN_Vnn_REGISTER_ANNEX.md`, and the transaction dossier at `transactions/WW-TX-00nn/`. The five registers above stay the cumulative current views: they route to every annex row, hold in full every record that rests on more than one unit, and own all revisions.

Committed volume readings: `WW-MAIN-V01` ([reading](readings/WW_MAIN_V01_READING.md), [its local-unit readings](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V01_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md)); `WW-MAIN-V02` ([reading](readings/WW_MAIN_V02_READING.md), [its local-unit readings](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V02_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md)); `WW-MAIN-V03` ([reading](readings/WW_MAIN_V03_READING.md), [its local-unit readings](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V03_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md)); `WW-MAIN-V04` ([reading](readings/WW_MAIN_V04_READING.md), [its local-unit readings](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V04_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md)); `WW-MAIN-V05` ([reading](readings/WW_MAIN_V05_READING.md), [its local-unit readings](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V05_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md)); `WW-MAIN-V06` ([reading](readings/WW_MAIN_V06_READING.md), [its local-unit readings](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V06_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0006/WW_TX_0006_TRANSACTION_RECORD.md)); `WW-MAIN-V07` ([reading](readings/WW_MAIN_V07_READING.md), [its local-unit readings](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0007/WW_TX_0007_TRANSACTION_RECORD.md)); `WW-MAIN-V08` ([reading](readings/WW_MAIN_V08_READING.md), [its local-unit readings](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0008/WW_TX_0008_TRANSACTION_RECORD.md)). Twenty-five character portraits at the boundary of `WW-MAIN-V05` stand under `studies/subjects/`, listed in the persona ledger's table `Monograph qualification`. There are no specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## Run authorization and scope

On 2026-12-11 the owner authorized run `WW-RUN-20261211-A` under the [continuation policy](../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md). The instruction is recoverable from this section and from gate decision `WW-GR-0002` in the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions).

| Term | Authorized value |
|---|---|
| Mode | `continuous_sequential`, no confirmation between units |
| Unit | One numbered Japanese main volume per atomic transaction |
| Permitted units | `WW-MAIN-V01` through `WW-MAIN-V25`, in verified numeric order |
| Excluded | The 2014 Upper and Lower editions, the five archived copies, adaptations and every external source. Their comparison needs separate authorization |
| After the terminal boundary | The completion, role-gap, stabilization, specialist, convergence and synthesis stages the architecture defines, on the admitted main boundary only |
| Repository writes | Local commits on `series/wandering-witch`, each made only after author preflight passes on the staged index, with the single exception stated below for the terminal commit. No push, pull request, merge or remote change without later owner authorization |
| Stop | Terminal boundary reached, owner interruption, exhausted inference allowance, or a genuine blocker under continuation section 9 |

The authorization was conditional on source admission, foundation verification and the initiation gate. It is not acceptance of future findings, not reconstruction readiness and not promotion of the architecture to STABILIZED. The owner's words are quoted in `WW-GR-0002`, which also marks the terms that are the coordinator's own readings. A later change of runtime and model, with no change of scope, is recorded in `WW-GR-0003`.

The row on repository writes above is the instruction of 2026-12-11 and is kept as it was given. The owner's later authorizations for publication, of `WW-MAIN-V01` on 2026-12-13 and of `WW-MAIN-V02` to `V08` on 2026-12-23, are quoted with their extent in `WW-GR-0007` of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions). A draft or open pull request, an audit or a passing check is not itself an authorization.

This entrypoint describes the run as published, to the end of `WW-MAIN-V08`. `WW-MAIN-V09` has since been read locally in `WW-TX-0009`, which is not part of this publication.

Checkpoint cadence, set before reading under [architecture section 5](WW_SYNTHESIS_ARCHITECTURE.md#5-sequential-accumulation-local-volume-checkpoint): a method and architecture review after `WW-MAIN-V02`; full checkpoints after `WW-MAIN-V05`, `V10`, `V15`, `V20` and `V25`; and an immediate checkpoint on a major recurrence, a narrator reclassification or a source identity problem. Each is a condition of the next admission: `WW-MAIN-V03`, `V06`, `V11`, `V16` and `V21` are not admitted until the review or checkpoint before them is committed. The review after V02 is made by the coordinating session with an independent reviewer and is recorded as a gate decision. A full checkpoint is written by a separately commissioned analyst, tested by an independent evaluator, and recorded as a `WW-CP` row and a frozen document; it assesses monograph qualification and reviews the method and architecture.

At the terminal boundary, the closeout of `WW-MAIN-V25` records `run_state: completed`, both next-operation fields `NONE` and the high-water mark `WW-MAIN-V25`, and leaves the lock OPEN. How that state passes validation depends on publication. If the owner authorizes publication before V25 closes, the run is published while still active and then closes by the ordinary route. Otherwise the run exists only on a local branch, and the commit that first records `completed` is the one commit of the run expected to fail author preflight, on the single message that a completed run cannot admit a reading; the next commit adds the portable completion proof that the initiation policy describes, and preflight must then pass in full. The stages after the terminal boundary admit no source.

## Source state

A fresh bounded verification on 2026-12-11 found all twenty-seven primary EPUB witnesses and all five archived copies present, intact and identical in bytes to the digests the 2026-08-31 manifest lists. The twenty-five main witnesses carry Japanese-language metadata, an unnumbered embedded title for V01 and titles numbered 2 through 25 for V02 to V25, and non-decreasing publication dates where a date is present. Each was mapped to spine members, navigation entries, text blocks and image members without extraction error. The [source register](SOURCE_AND_EDITION_REGISTER.md#fresh-bounded-verification-2026-12-11) holds the receipts, the locator grammar and what remains unverified.

The manifest's stale `audit_notes` (nineteen files, missing volumes, missing original Upper) are retained as a historical contradiction. The fresh verification supersedes them operationally and does not rewrite them. Publication completeness beyond the supplied range is not claimed.

The 2014 Upper and Lower parts are separate edition witnesses and remain unadmitted. Original Lower is not main GA Novel V01. They are neither substitute main volumes nor extra V26/V27, and no prose equivalence, narrative ordering relation or shared continuity has been established.

Byte identity and structure are verified for all twenty-five main witnesses, whose spine members were walked by script to count blocks without displaying text. Narrative admission happens one volume at a time: a witness is ADMITTED only when its own transaction opens, and a readable working text reaches analysts only then. The few displays made before admission, during capability and rendering checks, are listed by spine member and block in the source register.

## Multi-agent reading configuration

Every volume reading follows [architecture section 5.1](WW_SYNTHESIS_ARCHITECTURE.md#51-reading-the-local-story-before-comparing-it) and the standing configuration in [section 5.2](WW_SYNTHESIS_ARCHITECTURE.md#52-standing-reading-configuration-and-physical-layout): an accountable principal analyst who is also the analytical integrator, independent source-aware specialists, and a distinct independent critical reviewer, each in a separately initialized context. The `WW-TX` record and the transaction dossier preserve every contribution and its reconciliation. No full volume is eligible for the reduced configuration. The run's coordinating session is not an analytical participant: it admits, assigns, verifies mechanically, validates, commits and advances this entrypoint.

## Execution profile

| Field | Recorded state |
|---|---|
| Arrangement | `LOCAL_ONLY`: owner-controlled workstation, with independent agent sessions for specialists and review |
| Inspection lanes | `TEXT` and `STILL_IMAGE`, both tested on the real source on 2026-12-11 |
| How TEXT was tested | Japanese text with ruby read from `WW-MAIN-V01` by script and by the file-reading tool, in the coordinating context and in two independent contexts |
| How STILL_IMAGE was tested | Two image members of `WW-MAIN-V01` opened with the file-reading tool and described, including their lettering: one in the coordinating context, one in each of two independent contexts. No audio or continuous-video lane is needed or tested |
| Filesystem read and write | Source directory read-only use verified; working directory write verified |
| Source transport | Local files, read-only; deterministic extraction to an untracked cache |
| Git write | Approved identity configured; the gate commit is the first local commit; remote publication only as authorized in `WW-GR-0007` |
| Reasoning classes | Readings and interpretive register updates `SUBSTANTIVE_ANALYSIS`; checkpoints, monographs and specialist studies `DEEP_SYNTHESIS`; architecture review and continuous synthesis `PREMIUM_QUALITY_FIRST`; locator mapping `BOUNDED_STANDARD`; hashing and extraction `ROUTINE_FAST` by script |
| Model and effort | Recorded per participant in each transaction record, only as observed |

Written voice is not vocal performance. Resume from the complete linked corpus and register state, never a summary alone. Git holds analysis and sanitized routing; private evidence identifiers, primary EPUBs and extraction caches stay in their governed planes. The [local registry descriptor](.repository/series-registry.json) supplies routing identity; housekeeping owns global indexes.
