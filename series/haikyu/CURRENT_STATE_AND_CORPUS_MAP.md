---
title: "Haikyu!! — Current State and Corpus Map"
artifact_id: HQ_CURRENT_STATE
artifact_type: current_state_and_corpus_map
version: "1.66"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: HQ-INITIAL
authority_scope: "Accepted INITIAL foundation, byte-verified source inventory, completed run HQ-RUN-20261226-COL-V01-V45 and accepted readings of V01–V45 with checkpoints 01 to 09"
source_boundary: "Japanese colour-edition main V01–V45 admitted and closed; 10th Chronicle and Final Guidebook byte-verified, held for a separate later admission"
created: 2026-11-07
last_updated: 2027-01-02
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: HQ_ANALYTICAL_METHOD.md
  synthesis_architecture: HQ_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - SOURCE_AND_PARATEXT_REGISTER.md
    - COLLECTIVE_ACTION_AND_STATE_LEDGER.md
    - CHARACTER_RELATIONSHIP_AND_LANGUAGE_LEDGER.md
    - VISUAL_FORM_AND_COLOUR_REGISTER.md
    - CLAIM_EVIDENCE_AND_REVISION_LEDGER.md
    - CHECKPOINT_AND_HANDOFF_REGISTER.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: NONE
sequential_execution:
  run_id: HQ-RUN-20261226-COL-V01-V45
  mode: continuous_sequential
  unit_type: volume
  authorized_start: HQ-COL-V01
  terminal_boundary: HQ-COL-V45
  committed_high_water_mark: HQ-COL-V45
  next_candidate_operation: NONE
  confirmation_between_units: false
  run_state: completed
  evaluation_readiness: PENDING_ANALYSIS
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# Haikyu!! current entrypoint

**Haikyu!! / ハイキュー!!**, credited in source metadata to **古舘春一**, has the canonical root `series/haikyu/`. This is its single current retrieval surface. The INITIAL foundation passed independent review (`HQ-GR-0001`), and the source, capability and authorization checks passed (`HQ-GR-0002`). Accepted readings run from V01 to V45.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** The owner authorized run `HQ-RUN-20261226-COL-V01-V45`: `continuous_sequential`, HQ-COL-V01 to HQ-COL-V45, no confirmation between volumes, a checkpoint at least every five volumes. Volumes closed: 45 of 45. The run is completed at its boundary, HQ-COL-V45, with the acceptance of checkpoint 09 (`HQ-CP-09`), which freezes the state of the main volumes. No operation of this run is left, and the lock stays open only as the record of this authorization: the companion publications need an admission of their own. The authorization and its limits are recorded in the [checkpoint register](CHECKPOINT_AND_HANDOFF_REGISTER.md#run-authorization-and-gate-reviews).

## Source scope and uncertainty

The 2026-11-04 import manifest and 2026-11-07 campaign metadata reconciliation identify **Japanese colour-edition main V01–45**, **ハイキュー!! 10thクロニクル**, and **ハイキュー!! ファイナルガイドブック 排球極！**: 47 EPUBs. The publisher metadata is 集英社. This is a reported supplied range, not proof that all official material is present or that narrative/edition completeness has been verified.

The colour edition is the current supplied main witness. Its correspondence to original monochrome form, colouring responsibility and edition revisions are unverified. The Chronicle and Final Guidebook are separate publications whose individual components require classification; their presence does not grant early readers later facts.

On 2026-12-26 all 47 EPUBs were checked against the import manifest: SHA-256, byte count, archive CRC, right-to-left reading direction, spine order and declared page side. The 45 main volumes contain 8,975 images. Chapter boundaries, component types, true two-page compositions and legibility are verified by eye when each volume is admitted.

`source_reconnaissance_complete: true` means the source inventory shape and material risks are sufficient for architectural design. It does not mean source lock, visual inspection, analysis completion or readiness. Open source obligations are in the [source register](SOURCE_AND_PARATEXT_REGISTER.md).

## Current routes

Read the [analytical method](HQ_ANALYTICAL_METHOD.md) and [synthesis architecture](HQ_SYNTHESIS_ARCHITECTURE.md) in full. They protect collective-action causality, distinct subject knowledge, ordinary-life relations, written Japanese and visual construction across a long corpus. These are intended responsibilities, not assertions about unexamined scenes.

| Initialized surface | Responsibility |
|---|---|
| [Source/paratext register](SOURCE_AND_PARATEXT_REGISTER.md) | Witness identity, page-component coverage and companion-publication boundaries |
| [Collective action/state ledger](COLLECTIVE_ACTION_AND_STATE_LEDGER.md) | Depicted action order, simultaneity, decisions, group roles and institutional constraints when source-established |
| [Character/relationship/language ledger](CHARACTER_RELATIONSHIP_AND_LANGUAGE_LEDGER.md) | Individual states, directed ties, ordinary contexts and written register |
| [Visual form/colour register](VISUAL_FORM_AND_COLOUR_REGISTER.md) | Page/spread grammar, rendering, colour-witness limits and recurring visual arguments |
| [Claim/evidence/revision ledger](CLAIM_EVIDENCE_AND_REVISION_LEDGER.md) | Deterministic retrieval, full argument routes, rivals and historical transitions |
| [Checkpoint/handoff register](CHECKPOINT_AND_HANDOFF_REGISTER.md) | Atomic closeout, tranche freezes, role gaps, convergence, evaluation and full-output transfer |

## Accepted readings and checkpoints

| Unit | Chapters | Images | Reading | Record |
|---|---|---:|---|---|
| HQ-COL-V01 | 1–7 | 193/193 | [reading](readings/HQ_COL_V01_READING.md) | [HQ-TX-0001](ledgers/HQ_TRANSACTIONS_V01_V05.md) |
| HQ-COL-V02 | 8–16 | 203/203 | [reading](readings/HQ_COL_V02_READING.md) | [HQ-TX-0002](ledgers/HQ_TRANSACTIONS_V01_V05.md) |
| HQ-COL-V03 | 17–25 | 203/203 | [reading](readings/HQ_COL_V03_READING.md) | [HQ-TX-0003](ledgers/HQ_TRANSACTIONS_V01_V05.md) |
| HQ-COL-V04 | 26–34 | 201/201 | [reading](readings/HQ_COL_V04_READING.md) | [HQ-TX-0004](ledgers/HQ_TRANSACTIONS_V01_V05.md) |
| HQ-COL-V05 | 35–44 | 211/211 | [reading](readings/HQ_COL_V05_READING.md) | [HQ-TX-0005](ledgers/HQ_TRANSACTIONS_V01_V05.md) |
| HQ-CP-01 | V01–V05 | all of the block | [checkpoint 01](checkpoints/HQ_CP01.md) | [HQ-CP-01](ledgers/HQ_TRANSACTIONS_V01_V05.md) |
| HQ-COL-V06 | 45–53 | 195/195 | [reading](readings/HQ_COL_V06_READING.md) | [HQ-TX-0006](ledgers/HQ_TRANSACTIONS_V06_V10.md) |
| HQ-COL-V07 | 54–62 | 193/193 | [reading](readings/HQ_COL_V07_READING.md) | [HQ-TX-0007](ledgers/HQ_TRANSACTIONS_V06_V10.md) |
| HQ-COL-V08 | 63–71 | 193/193 | [reading](readings/HQ_COL_V08_READING.md) | [HQ-TX-0008](ledgers/HQ_TRANSACTIONS_V06_V10.md) |
| HQ-COL-V09 | 72–80 | 195/195 | [reading](readings/HQ_COL_V09_READING.md) | [HQ-TX-0009](ledgers/HQ_TRANSACTIONS_V06_V10.md) |
| HQ-COL-V10 | 81–89 | 193/193 | [reading](readings/HQ_COL_V10_READING.md) | [HQ-TX-0010](ledgers/HQ_TRANSACTIONS_V06_V10.md) |
| HQ-CP-02 | V06–V10 | all of the block | [checkpoint 02](checkpoints/HQ_CP02.md) | [HQ-CP-02](ledgers/HQ_TRANSACTIONS_V06_V10.md) |
| HQ-COL-V11 | 90–98 | 193/193 | [reading](readings/HQ_COL_V11_READING.md) | [HQ-TX-0011](ledgers/HQ_TRANSACTIONS_V11_V15.md) |
| HQ-COL-V12 | 99–107 | 211/211 | [reading](readings/HQ_COL_V12_READING.md) | [HQ-TX-0012](ledgers/HQ_TRANSACTIONS_V11_V15.md) |
| HQ-COL-V13 | 108–117 | 219/219 | [reading](readings/HQ_COL_V13_READING.md) | [HQ-TX-0013](ledgers/HQ_TRANSACTIONS_V11_V15.md) |
| HQ-COL-V14 | 118–125 | 193/193 | [reading](readings/HQ_COL_V14_READING.md) | [HQ-TX-0014](ledgers/HQ_TRANSACTIONS_V11_V15.md) |
| HQ-COL-V15 | 126–135 | 221/221 | [reading](readings/HQ_COL_V15_READING.md) | [HQ-TX-0015](ledgers/HQ_TRANSACTIONS_V11_V15.md) |
| HQ-CP-03 | V11–V15 | all of the block | [checkpoint 03](checkpoints/HQ_CP03.md) | [HQ-CP-03](ledgers/HQ_TRANSACTIONS_V11_V15.md) |
| HQ-COL-V16 | 136–144 | 197/197 | [reading](readings/HQ_COL_V16_READING.md) | [HQ-TX-0016](ledgers/HQ_TRANSACTIONS_V16_V20.md) |
| HQ-COL-V17 | 145–153 | 205/205 | [reading](readings/HQ_COL_V17_READING.md) | [HQ-TX-0017](ledgers/HQ_TRANSACTIONS_V16_V20.md) |
| HQ-COL-V18 | 154–162 | 197/197 | [reading](readings/HQ_COL_V18_READING.md) | [HQ-TX-0018](ledgers/HQ_TRANSACTIONS_V16_V20.md) |
| HQ-COL-V19 | 163–171 | 205/205 | [reading](readings/HQ_COL_V19_READING.md) | [HQ-TX-0019](ledgers/HQ_TRANSACTIONS_V16_V20.md) |
| HQ-COL-V20 | 172–180 | 197/197 | [reading](readings/HQ_COL_V20_READING.md) | [HQ-TX-0020](ledgers/HQ_TRANSACTIONS_V16_V20.md) |
| HQ-CP-04 | V16–V20 | all of the block | [checkpoint 04](checkpoints/HQ_CP04.md) | [HQ-CP-04](ledgers/HQ_TRANSACTIONS_V16_V20.md) |
| HQ-COL-V21 | 181–190 | 221/221 | [reading](readings/HQ_COL_V21_READING.md) | [HQ-TX-0021](ledgers/HQ_TRANSACTIONS_V21_V25.md) |
| HQ-COL-V22 | 191–199 | 197/197 | [reading](readings/HQ_COL_V22_READING.md) | [HQ-TX-0022](ledgers/HQ_TRANSACTIONS_V21_V25.md) |
| HQ-COL-V23 | 200–207 | 189/189 | [reading](readings/HQ_COL_V23_READING.md) | [HQ-TX-0023](ledgers/HQ_TRANSACTIONS_V21_V25.md) |
| HQ-COL-V24 | 208–216 | 197/197 | [reading](readings/HQ_COL_V24_READING.md) | [HQ-TX-0024](ledgers/HQ_TRANSACTIONS_V21_V25.md) |
| HQ-COL-V25 | 217–224 | 187/187 | [reading](readings/HQ_COL_V25_READING.md) | [HQ-TX-0025](ledgers/HQ_TRANSACTIONS_V21_V25.md) |
| HQ-CP-05 | V21–V25 | all of the block | [checkpoint 05](checkpoints/HQ_CP05.md) | [HQ-CP-05](ledgers/HQ_TRANSACTIONS_V21_V25.md) |
| HQ-COL-V26 | 225–233 | 195/195 | [reading](readings/HQ_COL_V26_READING.md) | [HQ-TX-0026](ledgers/HQ_TRANSACTIONS_V26_V30.md) |
| HQ-COL-V27 | 234–242 | 195/195 | [reading](readings/HQ_COL_V27_READING.md) | [HQ-TX-0027](ledgers/HQ_TRANSACTIONS_V26_V30.md) |
| HQ-COL-V28 | 243–251 | 197/197 | [reading](readings/HQ_COL_V28_READING.md) | [HQ-TX-0028](ledgers/HQ_TRANSACTIONS_V26_V30.md) |
| HQ-COL-V29 | 252–260 | 197/197 | [reading](readings/HQ_COL_V29_READING.md) | [HQ-TX-0029](ledgers/HQ_TRANSACTIONS_V26_V30.md) |
| HQ-COL-V30 | 261–269 | 197/197 | [reading](readings/HQ_COL_V30_READING.md) | [HQ-TX-0030](ledgers/HQ_TRANSACTIONS_V26_V30.md) |
| HQ-CP-06 | V26–V30 | all of the block | [checkpoint 06](checkpoints/HQ_CP06.md) | [HQ-CP-06](ledgers/HQ_TRANSACTIONS_V26_V30.md) |
| HQ-COL-V31 | 270–278 | 195/195 | [reading](readings/HQ_COL_V31_READING.md) | [HQ-TX-0031](ledgers/HQ_TRANSACTIONS_V31_V35.md) |
| HQ-COL-V32 | 279–287 | 197/197 | [reading](readings/HQ_COL_V32_READING.md) | [HQ-TX-0032](ledgers/HQ_TRANSACTIONS_V31_V35.md) |
| HQ-COL-V33 | 288–296 | 195/195 | [reading](readings/HQ_COL_V33_READING.md) | [HQ-TX-0033](ledgers/HQ_TRANSACTIONS_V31_V35.md) |
| HQ-COL-V34 | 297–305 | 203/203 | [reading](readings/HQ_COL_V34_READING.md) | [HQ-TX-0034](ledgers/HQ_TRANSACTIONS_V31_V35.md) |
| HQ-COL-V35 | 306–314 | 195/195 | [reading](readings/HQ_COL_V35_READING.md) | [HQ-TX-0035](ledgers/HQ_TRANSACTIONS_V31_V35.md) |
| HQ-CP-07 | V31–V35 | all of the block | [checkpoint 07](checkpoints/HQ_CP07.md) | [HQ-CP-07](ledgers/HQ_TRANSACTIONS_V31_V35.md) |
| HQ-COL-V36 | 315–322 | 189/189 | [reading](readings/HQ_COL_V36_READING.md) | [HQ-TX-0036](ledgers/HQ_TRANSACTIONS_V36_V40.md) |
| HQ-COL-V37 | 323–331 | 195/195 | [reading](readings/HQ_COL_V37_READING.md) | [HQ-TX-0037](ledgers/HQ_TRANSACTIONS_V36_V40.md) |
| HQ-COL-V38 | 332–340 | 197/197 | [reading](readings/HQ_COL_V38_READING.md) | [HQ-TX-0038](ledgers/HQ_TRANSACTIONS_V36_V40.md) |
| HQ-COL-V39 | 341–349 | 203/203 | [reading](readings/HQ_COL_V39_READING.md) | [HQ-TX-0039](ledgers/HQ_TRANSACTIONS_V36_V40.md) |
| HQ-COL-V40 | 350–357 | 187/187 | [reading](readings/HQ_COL_V40_READING.md) | [HQ-TX-0040](ledgers/HQ_TRANSACTIONS_V36_V40.md) |
| HQ-CP-08 | V36–V40 | all of the block | [checkpoint 08](checkpoints/HQ_CP08.md) | [HQ-CP-08](ledgers/HQ_TRANSACTIONS_V36_V40.md) |
| HQ-COL-V41 | 358–365 | 189/189 | [reading](readings/HQ_COL_V41_READING.md) | [HQ-TX-0041](ledgers/HQ_TRANSACTIONS_V41_V45.md) |
| HQ-COL-V42 | 366–374 | 205/205 | [reading](readings/HQ_COL_V42_READING.md) | [HQ-TX-0042](ledgers/HQ_TRANSACTIONS_V41_V45.md) |
| HQ-COL-V43 | 375–384 | 211/211 | [reading](readings/HQ_COL_V43_READING.md) | [HQ-TX-0043](ledgers/HQ_TRANSACTIONS_V41_V45.md) |
| HQ-COL-V44 | 385–393 | 195/195 | [reading](readings/HQ_COL_V44_READING.md) | [HQ-TX-0044](ledgers/HQ_TRANSACTIONS_V41_V45.md) |
| HQ-COL-V45 | 394–401 and the last chapter | 229/229 | [reading](readings/HQ_COL_V45_READING.md) | [HQ-TX-0045](ledgers/HQ_TRANSACTIONS_V41_V45.md) |
| HQ-CP-09 | V41–V45 | all of the block | [checkpoint 09](checkpoints/HQ_CP09.md) | [HQ-CP-09](ledgers/HQ_TRANSACTIONS_V41_V45.md) |

No monograph, specialist study or synthesis exists.

The [standing source-reading configuration](HQ_SYNTHESIS_ARCHITECTURE.md#independent-source-reading) was applied to every volume. The `HQ-TX` transaction retains the contribution evidence and its disposition.

## Next operation and resumption

The sequential run has no next operation. Its evaluation readiness is `PENDING_ANALYSIS`, because the portraits, the studies and the synthesis are still to be written. [Checkpoint 09](checkpoints/HQ_CP09.md) is the frozen main-only state of all 45 volumes. The work that remains is listed in its section 9: the comparison of older rows and sentences with their pages (`HQ-DEP-0016`, `HQ-DEP-0034`), the check of official spellings, two specialist studies, the portraits found due in the census, and the continuous synthesis. Of these, `HQ-DEP-0016` is resolved, as the note at the end of this section says; `HQ-DEP-0034` stays open and binds whoever cites a place that it names; the others are not begun. The Chronicle and the Final Guidebook are not admitted; the separate phase that the owner has authorized for them needs its own admission record and run state before any of their content is opened.

Architecture and full-series integration use PREMIUM_QUALITY_FIRST to reduce high-cost propagation of false action order, ensemble-state loss and edition conflation. Sequential interpretation uses SUBSTANTIVE_ANALYSIS; checkpoints, monographs, retrospective specialist studies and reconstruction use DEEP_SYNTHESIS; stable indexing uses BOUNDED_STANDARD; hashes use ROUTINE_FAST. Actual model settings are not invented.

The preferred execution is source-capable local readings/ledgers, fresh fully supplied synthesis sessions, independent assessment and designated integration. Direct STILL_IMAGE inspection of rendered Japanese pages is verified for separate agent contexts (`HQ-GR-0002`). Manga requires STILL_IMAGE inspection; TEXT/OCR is a retrieval aid. No animation, sound or performed-voice inference is licensed. Resume from the full linked corpus and last actual accepted register state, not a compressed handoff. Git holds analysis; primary pages, private receipts and source identifiers stay outside it. [Local descriptor](.repository/series-registry.json) routes this root; housekeeping owns global registry updates.

### Comparison of the older volumes (HQ-DEP-0016)

State of 2027-01-02. Older rows and sentences were compared with their opened pages for V01 to V32: 12,181 sentences and 3,349 rows, and the 128 rows of checkpoints 01 to 04, with 1213 corrections, 51 more from the sample tests and 227 from second comparisons. By the result of the sample tests V11, V17, V18, V19 and V20 were compared a second time as a whole. The replaced wording, the page and the reason of each correction stand in the errata files for [V01 to V05](ledgers/HQ_ERRATA_V01_V05.md), [V06 to V10](ledgers/HQ_ERRATA_V06_V10.md), [V11 to V15](ledgers/HQ_ERRATA_V11_V15.md), [V16 to V20](ledgers/HQ_ERRATA_V16_V20.md), [V21 to V25](ledgers/HQ_ERRATA_V21_V25.md), [V26 to V30](ledgers/HQ_ERRATA_V26_V30.md), [V31 to V32](ledgers/HQ_ERRATA_V31_V32.md), [checkpoints 01 to 04](ledgers/HQ_ERRATA_CP01_CP04.md). The [worklist](ledgers/HQ_TRANSACTIONS_V36_V40.md#worklist-for-hq-dep-0016) gives the state of each volume and the closing of this debt. Checkpoint 09 and the hashes that it lists describe the state before this comparison. No claim has changed its statement, test or confidence by it; where a case in the list of a live claim was wrong, the errata say so. Portraits and studies wait until the names that they use have been checked against the official spellings.
