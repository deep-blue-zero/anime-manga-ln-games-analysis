---
title: "The Eternal Zero — current state"
series: the-eternal-zero
artifact_id: CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
generation: ETZ-G1
version: "1.4"
status: canonical
authority_scope: "Single one-lane manga route and run state; findings stand in the linked records"
source_boundary: "Japanese manga volume 01 read and accepted; volumes 02-05 bound and edition-checked, not admitted"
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
  next_permitted_operation: V02
sequential_execution:
  run_id: ETZ-RUN-20261230-V01-V05
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V05
  committed_high_water_mark: V01
  next_candidate_operation: V02
  confirmation_between_units: false
  run_state: active
character_evaluation:
  state: HOLD
  reason: 'Two independent Japanese readings of volumes 01-05, their comparison and the final authorship are planned or in progress on branches that this file on main does not show'
  release_when: 'Both readings are complete and frozen, their differences are reconciled, and the final analytical products and dependent character evidence are accepted and integrated into main; the end of the first reading alone does not release this hold'
---

# The Eternal Zero — current state

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `ETZ-RUN-20261230-V01-V05`, authorized by the owner on 2026-12-30 ([run authorization](ETZ_SOURCE_INVENTORY.md#run-authorization)), is active: `continuous_sequential`, V01 to V05, one volume per unit. The committed high-water mark is V01. The mandatory [first-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) is accepted, and volume 02 is the next unit. The evaluation hold is effective on `main` and outlasts this run. When this run completes, both next fields become `NONE_SEQUENTIAL_RUN_COMPLETE` and `evaluation_readiness` records the pending state that is true then; ACCEPTED is recorded only at the accepted closeout of both readings.

Canonical root `series/the-eternal-zero/`; identity The Eternal Zero / 永遠の0, credited 原作 (“original work”) 百田尚樹 and 作画 (“art”) 須本壮一, publisher 双葉社, import medium `manga`. One source lane exists. ETZ-G1 is procedural authority only. An [independent foundation review](audits/ETZ_FOUNDATION_REVIEW_20261230.md) accepted it with repairs, which are applied; the [first-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) confirmed its homes and prepared them for further tellers. Canonical metadata is not owner approval or literary analysis.

Five Japanese EPUBs (volumes 01–05) are bound to immutable packages and edition-checked; volume 01 is admitted and read. It sets a present-day search by a brother and sister beside a former pilot's testimony about naval aviation in the war, with two scenes that have no teller. What 0 names in the work is open. The edition presents the serialization as finished in volume 05.

| Home | Responsibility |
|---|---|
| [Method](ETZ_ANALYTICAL_METHOD.md) | Prospective manga reading, the historical-context boundary, time layers and accounts of the past, depicted war action, framing kept neutral, Japanese military and period register, page form |
| [Architecture](ETZ_SYNTHESIS_ARCHITECTURE.md) | Sixteen duties, one lane, distinct gates, specialist coverage, reconstruction §7 and ownership; version 1.2 after the first-volume review |
| [Source inventory](ETZ_SOURCE_INVENTORY.md) | Five witness rows, edition and exclusion controls, gaps |
| [People/relationships](ETZ_PERSON_RELATIONSHIP_LEDGER.md) | Typed identity and affiliation, state, knowledge, whereabouts and vital-status, directed-edge, expression and qualification schemas; current index of people and contested events; records through volume 01 |
| [Depicted history, accounts and page form](ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_LEDGER.md) | Depicted-history, outside-context, time-layer, account, contested-event, action, framing, disclosure, page-form, rendering, lettering and term schemas; records through volume 01 |
| [Claims/revisions](ETZ_CLAIM_REVISION_LEDGER.md) | History, open-question and prediction schemas; 34 claims and 17 open questions through volume 01 |
| [Volume 01 reading](readings/ETZ_V01_DEEP_READING.md) | First crew's complete reading of volume 01; [entering freeze](checkpoints/ETZ_V01_ENTERING_FREEZE.md) and [transaction record](checkpoints/ETZ_V01_CHECKPOINT.md) |
| [Producer review](ETZ_BOOTSTRAP_REVIEW.md) | Transfer and receiving obligations |
| [Foundation review](audits/ETZ_FOUNDATION_REVIEW_20261230.md) | Independent receiving review, dispositions and limits |
| [First-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) | Decisions on every setting-dependent home, the coverage rule, corrections to volume 01 |

Real history, real military units, real places, real equipment and real people named on the page are page evidence of what the work depicts. They are never checked or corrected against the historical record inside the analysis, and historical accuracy is out of scope. General historical knowledge is labelled OUTSIDE_CONTEXT and may frame a question only. The method takes no side on the war, the state, the military or the work's politics and reception; it records how the work frames them, by which channel, with rival readings.

The prose novel and the film of the same title are not supplied and are excluded; they are the main contamination risks, with general historical knowledge, reception and controversy about the work and its author, and outside summaries. Each is disclosed and tested at every unit and checkpoint. One reading exists. No dossiers, models, syntheses or simulations exist; reconstruction is NOT_READY.

Next work is volume 02. Two [independent readings](ETZ_SYNTHESIS_ARCHITECTURE.md#two-independent-readings) are planned; this run is the first.

For future authorized readings, the [standing configuration](ETZ_SYNTHESIS_ARCHITECTURE.md#independent-history-and-page-reading) assigns independent specialist work, critical review and reconciliation within one transaction record.

Resume through the method and architecture pair, source controls, the relevant ledgers and live governance. Future inspection requires verified STILL_IMAGE plus Japanese TEXT; bootstrap used metadata only, and the edition check opened covers, title pages and end matter. Reasoning classes and execution ownership are in the architecture.
