---
title: "The Rose of Versailles — current state"
series: the-rose-of-versailles
artifact_id: CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
generation: ROV-G1
version: "1.2"
status: canonical
authority_scope: "Single INITIAL one-lane manga route and state of the authorized V01-V09 run"
source_boundary: "Japanese volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/the-rose-of-versailles/CURRENT_STATE_AND_CORPUS_MAP.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: ROV_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: ROV_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - ROV_SOURCE_INVENTORY.md
    - ROV_PERSON_RELATIONSHIP_LEDGER.md
    - ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md
    - ROV_CLAIM_REVISION_LEDGER.md
  sequential_analysis_lock: open
  next_permitted_operation: V01
sequential_execution:
  run_id: ROV-RUN-20261228-V01-V09
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V09
  committed_high_water_mark: NONE
  next_candidate_operation: V01
  confirmation_between_units: false
  run_state: active
---

# The Rose of Versailles — current state

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Owner-authorized run `ROV-RUN-20261228-V01-V09` is active in `continuous_sequential` mode from V01 to V09, with no confirmation between ordinary units. No volume is closed yet; the next operation is V01. The [run authorization](ROV_SOURCE_INVENTORY.md#run-authorization) records the owner's scope.

Canonical root `series/the-rose-of-versailles/`; identity The Rose of Versailles / ベルサイユのばら, creator metadata 池田理代子, publisher metadata フェアベル, import medium `manga`. One source lane exists. ROV-G1 is an INITIAL foundation. An [independent foundation review](audits/ROV_FOUNDATION_REVIEW_20261228.md) accepted it with repairs before the lock opened. Canonical metadata is not owner approval or literary analysis.

Nine Japanese EPUBs (volumes 01–09) are bound to immutable packages. None is admitted yet. They fall into two packaging groups (volumes 01, 02 and 09 against 03–08) by embedded-title form and byte size, but their colophons number them as one publisher edition (`ROV-ED-01`). Continuity across the volume breaks is checked as each volume is admitted. That the work is set at the French royal court before and during the Revolution, portrays real and fictional people together, uses historical narration and is centrally concerned with gender role is outside knowledge, recorded as expectations for the pages to confirm. What ばら names in the work, the chapter structure, any side stories inside the set, colour pages, reading order and why volume 06 holds fewer images are unverified. Chapter mapping and apparatus classification follow each volume's entering freeze. Nine supplied volumes are not by themselves a claim that the work is complete.

| Home | Responsibility |
|---|---|
| [Method](ROV_ANALYTICAL_METHOD.md) | Prospective historical shōjo-manga reading, the historical-context boundary, neutral framing, gender role and presentation, chronology and historical narration, accounts, Japanese court and period register with katakana and ruby, shōjo page form |
| [Architecture](ROV_SYNTHESIS_ARCHITECTURE.md) | Sixteen duties, one lane, edition-continuity checks, a side-story gate, a mandatory first-volume review, distinct gates, reconstruction §7 and ownership |
| [Source inventory](ROV_SOURCE_INVENTORY.md) | Nine witness rows, packaging groups, edition and exclusion controls, gaps |
| [People/relationships](ROV_PERSON_RELATIONSHIP_LEDGER.md) | Typed identity and position, state, knowledge, whereabouts and vital-status, presentation, directed-edge, address, expression and qualification schemas; zero findings |
| [Depicted history, framing and page form](ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md) | Depicted-history, outside-context, chronology, historical-narration, account, action, framing, disclosure, page-form, monologue, rendering and lettering schemas; zero observations |
| [Claims/revisions](ROV_CLAIM_REVISION_LEDGER.md) | History, open-question and prediction schemas; zero claims |
| [Producer review](ROV_BOOTSTRAP_REVIEW.md) | Transfer and receiving obligations |

Real history, institutions, places, events and people named on the page are page evidence of what the work depicts. They are never checked or corrected against the historical record inside the analysis, and historical accuracy is out of scope. A real person is analyzed only as the work's portrayal. General historical knowledge is labelled OUTSIDE_CONTEXT and may frame a question only. The method takes no side on the monarchy, the aristocracy, the revolution, any real person's moral standing or the work's politics and reception; it records how the work frames them, by which channel, with rival readings. Gender role and presentation are described in the pages' own terms, without imposed identity categories.

The television anime, the films, the stage productions, translations, separately published side-story collections and other editions are not supplied and are excluded; the widely known adaptations are the main contamination risk, with general history, popular anecdotes about real people, reception and outside summaries. Each is disclosed and tested at every unit and checkpoint. `series/dear-brother/` is a related project with the same creator metadata; no evidence crosses between the two roots. No readings, dossiers, models, syntheses or simulations exist; reconstruction is NOT_READY.

## Execution profile

The run is local and multi-agent. The principal reads every page of each volume and integrates; a specialist and a critical reviewer work in separate contexts with their own access to the pages, under the [standing configuration](ROV_SYNTHESIS_ARCHITECTURE.md#independent-history-and-page-reading). Further specialists join when a volume needs them. Page images are inspected directly by a vision-capable model; OCR is not evidence. The execution host limits one context to about fifteen page images, so every participant reads in successive contexts. The principal reads each volume in disclosure order through contexts that each start from the principal's full working state and earlier page notes and that write durable page notes before closing. These contexts are one role: they are never counted as independent participation, and each transaction record lists the pages each context opened. Every participant is a Claude model with prior general knowledge of this work, its adaptations and the period, so no forecast in this run earns prospective credit for an outcome the model could have known. Each transaction record states what its participants opened and disclosed.

Resume through the method and architecture pair, source controls, the relevant ledgers and live governance. Reasoning classes and execution ownership are in the architecture.
