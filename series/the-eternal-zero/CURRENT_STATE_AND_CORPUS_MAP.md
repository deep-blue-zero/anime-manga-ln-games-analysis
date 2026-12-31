---
title: "The Eternal Zero — current state"
series: the-eternal-zero
artifact_id: CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
generation: ETZ-G1
version: "1.13"
status: canonical
authority_scope: "Single one-lane manga route and run state; findings stand in the linked records"
source_boundary: "Japanese manga volumes 01-05 read and accepted; no unread volume is supplied"
canonical_home: series/the-eternal-zero/CURRENT_STATE_AND_CORPUS_MAP.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: EVOLVING
  governing_method: ETZ_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: ETZ_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - ETZ_SOURCE_INVENTORY.md
    - ETZ_PERSON_RELATIONSHIP_LEDGER.md
    - ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_LEDGER.md
    - ETZ_CLAIM_REVISION_LEDGER.md
  sequential_analysis_lock: open
  next_permitted_operation: NONE_SEQUENTIAL_RUN_COMPLETE
sequential_execution:
  run_id: ETZ-RUN-20261230-V01-V05
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V05
  committed_high_water_mark: V05
  next_candidate_operation: NONE_SEQUENTIAL_RUN_COMPLETE
  confirmation_between_units: false
  run_state: complete
  evaluation_readiness: PENDING_AUDIT
character_evaluation:
  state: HOLD
  reason: 'Two independent Japanese readings of volumes 01-05, their comparison and the final authorship are planned or in progress on branches that this file on main does not show'
  release_when: 'Both readings are complete and frozen, their differences are reconciled, and the final analytical products and dependent character evidence are accepted and integrated into main; the end of the first reading alone does not release this hold'
---

# The Eternal Zero — current state

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `ETZ-RUN-20261230-V01-V05`, authorized by the owner on 2026-12-30 ([run authorization](ETZ_SOURCE_INVENTORY.md#run-authorization)), is complete: `continuous_sequential`, V01 to V05, one volume per unit, the first of two independent readings. The committed high-water mark is V05, the terminal boundary. No source unit is authorized next; the open lock is a state and no permission. The mandatory [first-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) and the [semantic checkpoint after volume 03](checkpoints/ETZ_V03_SEMANTIC_CHECKPOINT.md) are accepted. Every supplied volume is read. The [semantic checkpoint after volume 05](checkpoints/ETZ_V05_SEMANTIC_CHECKPOINT.md) compares the accounts of the five volumes, and the [closeout audit of the first reading](audits/ETZ_FIRST_CREW_CLOSEOUT_AUDIT.md) closes the first reading for its declared scope. `evaluation_readiness` is `PENDING_AUDIT`: the first reading is accepted by its own crew and is not the final integrated authority. The evaluation hold is effective on `main` and outlasts this run. ACCEPTED is recorded only at the accepted closeout of both readings.

Canonical root `series/the-eternal-zero/`; identity The Eternal Zero / 永遠の0, credited 原作 (“original work”) 百田尚樹 and 作画 (“art”) 須本壮一, publisher 双葉社, import medium `manga`. One source lane exists. ETZ-G1 is procedural authority only. An [independent foundation review](audits/ETZ_FOUNDATION_REVIEW_20261230.md) accepted it with repairs, which are applied; the [first-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) confirmed its homes and prepared them for further tellers, and the checkpoint after volume 03 changed how tellers, framing and claims are recorded. The checkpoint after volume 05 and the closeout audit reviewed the design once more. Canonical metadata is not owner approval or literary analysis.

Five Japanese EPUBs (volumes 01–05) are bound to immutable packages and edition-checked; volumes 01 to 05 are admitted and read. Volume 01 sets a present-day search by a brother and sister beside a former pilot's testimony about naval aviation in the war, with two scenes that have no teller. In volume 02 the second witness, Ito Kanji (伊藤寛次), tells of a carrier and of the Miyabe he knew there. In volume 03 the third witness, Izaki Genjiro (井崎源次郎), tells of an island base and of the Miyabe who led him in the air. In volume 04 Izaki finishes, and three more old servicemen are heard: 永井清孝, a maintenance man; 武田貴則, once designated for the special attack; and Kageura Kaizan (景浦介山), who hated Miyabe. In volume 05 Kageura finishes; Onishi Yasuhiko (大西保彦), a former radio operator, is heard; and the grandfather of the two searchers, 大石賢一郎, tells what he had kept back, with the telling of his late wife 松乃 inside his. A last flight and its end are shown without a teller. No page explains what 0 names in the title. The edition presents the serialization as finished in volume 05.

| Home | Responsibility |
|---|---|
| [Method](ETZ_ANALYTICAL_METHOD.md) | Prospective manga reading, the historical-context boundary, time layers and accounts of the past, depicted war action, framing kept neutral, Japanese military and period register, page form |
| [Architecture](ETZ_SYNTHESIS_ARCHITECTURE.md) | Sixteen duties, one lane, distinct gates, specialist coverage, reconstruction §7 and ownership; version 1.4 after the closeout of the first reading |
| [Source inventory](ETZ_SOURCE_INVENTORY.md) | Five witness rows, edition and exclusion controls, gaps |
| [People/relationships](ETZ_PERSON_RELATIONSHIP_LEDGER.md) | Typed identity and affiliation, state, knowledge, whereabouts and vital-status, directed-edge, expression and qualification schemas; current index of people and contested events; records through volume 05 |
| [Depicted history, accounts and page form](ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_LEDGER.md) | Depicted-history, outside-context, time-layer, account, contested-event, action, framing, disclosure, page-form, rendering, lettering and term schemas; records of volumes 01 to 03 |
| [Volume 04 history records](ledgers/ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_V04.md) | Depicted history, time layers, accounts, contested events, actions, framing, disclosures, terms and page form of volume 04 |
| [Volume 05 history records](ledgers/ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_V05.md) | The same kinds of record for volume 05 |
| [Claims/revisions](ETZ_CLAIM_REVISION_LEDGER.md) | History, open-question and prediction schemas; current table of claims and questions; 199 claims and 68 questions through volume 05 |
| [Volume 01 reading](readings/ETZ_V01_DEEP_READING.md) | First crew's complete reading of volume 01; [entering freeze](checkpoints/ETZ_V01_ENTERING_FREEZE.md) and [transaction record](checkpoints/ETZ_V01_CHECKPOINT.md) |
| [Volume 02 reading](readings/ETZ_V02_DEEP_READING.md) | First crew's complete reading of volume 02; [entering freeze](checkpoints/ETZ_V02_ENTERING_FREEZE.md) and [transaction record](checkpoints/ETZ_V02_CHECKPOINT.md) |
| [Volume 03 reading](readings/ETZ_V03_DEEP_READING.md) | First crew's complete reading of volume 03; [entering freeze](checkpoints/ETZ_V03_ENTERING_FREEZE.md) and [transaction record](checkpoints/ETZ_V03_CHECKPOINT.md) |
| [Semantic checkpoint after volume 03](checkpoints/ETZ_V03_SEMANTIC_CHECKPOINT.md) | Comparison of the accounts of volumes 01 to 03, second review of the design, forecasts and confidence; the [entering freeze of volume 04](checkpoints/ETZ_V04_ENTERING_FREEZE.md) follows from it |
| [Volume 04 reading](readings/ETZ_V04_DEEP_READING.md) | First crew's complete reading of volume 04; [entering freeze](checkpoints/ETZ_V04_ENTERING_FREEZE.md) and [transaction record](checkpoints/ETZ_V04_CHECKPOINT.md) |
| [Volume 05 reading](readings/ETZ_V05_DEEP_READING.md) | First crew's complete reading of volume 05; [entering freeze](checkpoints/ETZ_V05_ENTERING_FREEZE.md) and [transaction record](checkpoints/ETZ_V05_CHECKPOINT.md) |
| [Semantic checkpoint after volume 05](checkpoints/ETZ_V05_SEMANTIC_CHECKPOINT.md) | Comparison of the accounts of all five volumes, third review of the design, forecasts and confidence |
| [Closeout audit](audits/ETZ_FIRST_CREW_CLOSEOUT_AUDIT.md) | Source completion, knowledge at the end, boundary audit, role gaps, register of open questions and evidence for later character work; for the first reading only |
| [Evidence manifest of the first reading](audits/ETZ_FIRST_CREW_EVIDENCE_MANIFEST.md) | Digests of the five source files and of every project file at the frozen commit; not for the second crew before its own reading is frozen |
| [Handoff of the first reading](audits/ETZ_FIRST_CREW_HANDOFF.md) | Frozen commit, both packets, standing and weaknesses of the reading, remaining obligations; not for the second crew before its own reading is frozen |
| [Producer review](ETZ_BOOTSTRAP_REVIEW.md) | Transfer and receiving obligations |
| [Foundation review](audits/ETZ_FOUNDATION_REVIEW_20261230.md) | Independent receiving review, dispositions and limits |
| [First-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) | Decisions on every setting-dependent home, the coverage rule, corrections to volume 01 |

Real history, real military units, real places, real equipment and real people named on the page are page evidence of what the work depicts. They are never checked or corrected against the historical record inside the analysis, and historical accuracy is out of scope. General historical knowledge is labelled OUTSIDE_CONTEXT and may frame a question only. The method takes no side on the war, the state, the military or the work's politics and reception; it records how the work frames them, by which channel, with rival readings.

The prose novel and the film of the same title are not supplied and are excluded; they are the main contamination risks, with general historical knowledge, reception and controversy about the work and its author, and outside summaries. Each is disclosed and tested at every unit and checkpoint. Five readings exist. No dossiers, models, syntheses or simulations exist; reconstruction is NOT_READY.

Next comes the second independent reading, which the owner assigns; the evaluation hold stays until both are compared and accepted. Two [independent readings](ETZ_SYNTHESIS_ARCHITECTURE.md#two-independent-readings) are planned; the first is complete. Its records are not for the second crew before that crew has frozen its own reading.

For future authorized readings, the [standing configuration](ETZ_SYNTHESIS_ARCHITECTURE.md#independent-history-and-page-reading) assigns independent specialist work, critical review and reconciliation within one transaction record.

Resume through the method and architecture pair, source controls, the relevant ledgers and live governance. Future inspection requires verified STILL_IMAGE plus Japanese TEXT; bootstrap used metadata only, and the edition check opened covers, title pages and end matter. Reasoning classes and execution ownership are in the architecture.
