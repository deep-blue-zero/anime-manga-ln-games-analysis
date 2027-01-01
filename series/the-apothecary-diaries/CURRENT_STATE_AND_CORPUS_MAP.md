---
title: "The Apothecary Diaries — Current State and Corpus Map"
artifact_id: AP_CURRENT_STATE
artifact_type: current_state_and_corpus_map
version: "3.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL foundation (G0/G1 passed), verified local V01–V16 Japanese inventory, and completed continuous-sequential run AP-RUN-20261226-V01-V16 (16/16 volumes V01–V16 ACCEPTED_AT_BOUNDARY + 4/4 longitudinal checkpoints AP_CP01–AP_CP04 ACCEPTED_AT_BOUNDARY under Handoff Contract v1.8; next_permitted_operation: NONE; evaluation_readiness: PENDING_ANALYSIS)"
source_boundary: "Admitted: Japanese V01–V16 (AP-WV-0001–0016, 112,908,520 B, 873/873 spines, 65,951/65,951 blocks, 336/336 unique / 401 spine-referenced illustrations — 100% of authorized run range); separate simplified Chinese V15 (AP-WV-ZH15, 11,003,624 B) strictly NOT_ADMITTED / EXCLUDED"
created: 2026-11-07
last_updated: 2026-12-30
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: AP_ANALYTICAL_METHOD.md
  synthesis_architecture: AP_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - SOURCE_WITNESS_AND_COVERAGE_MAP.md
    - CLAIM_EVIDENCE_AND_REVISION_LEDGER.md
    - SERIAL_CAUSAL_AND_KNOWLEDGE_LEDGER.md
    - CHARACTER_RELATIONSHIP_AND_REGISTER_LEDGER.md
    - CHECKPOINT_AND_INTEGRATION_LEDGER.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: NONE
sequential_execution:
  run_id: AP-RUN-20261226-V01-V16
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V16
  committed_high_water_mark: V16
  next_candidate_operation: NONE
  confirmation_between_units: false
  run_state: completed
  evaluation_readiness: PENDING_ANALYSIS
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# The Apothecary Diaries: current entrypoint

This is the single current retrieval surface for **The Apothecary Diaries / 薬屋のひとりごと**, credited in verified EPUB metadata to **日向夏** (“Natsu Hyūga”; illustrator **しのとうこ** “Touko Shino”), publisher **主婦の友社** (“Shufunotomo Co., Ltd.”), rooted at `series/the-apothecary-diaries/`. The INITIAL foundation passed independent G0 semantic review (`AP-GR-0001`) and G1 witness, capability, and run-authorization verification (`AP-GR-0002`) on **2026-12-26**.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Explicit owner authorization (2026-12-26 direct orchestration assignment, governed receipt archived in the private evidence plane) governed continuous sequential run **`AP-RUN-20261226-V01-V16`** (`mode: continuous_sequential`, `unit_type: volume`, `authorized_start: V01`, `terminal_boundary: V16`, `confirmation_between_units: false`, **`run_state: completed`**, `committed_high_water_mark: V16`, **`next_permitted_operation: NONE`**, **`next_candidate_operation: NONE`**, **`evaluation_readiness: PENDING_ANALYSIS`**; `sequential_analysis_lock` remains `OPEN` pending an owner-authored terminal closure record in `governance/`). Scope is strictly bounded to the **16 original Japanese main light novels (`AP-JP-V01` / `AP-WV-0001` through `AP-JP-V16` / `AP-WV-0016`)** plus all four required cross-volume checkpoints (`AP_CP01`, `AP_CP02`, `AP_CP03`, and terminal **`AP_CP04`** [`V01`–`V16`], all **`ACCEPTED_AT_BOUNDARY`**). **Exclusions:** `AP-ZH-HANS-V15` (`AP-WV-ZH15`) is strictly `NOT_ADMITTED` and excluded from this run and from any comparison; anime/manga adaptations, web-novel versions, translations, outside summaries, external historical/pharmacological/medical claims, and future-volume previews/advertisements remain excluded. No extension beyond `V16`, no separate monograph/synthesis/model publication run, and no reconstruction readiness or PACTRIH grading are authorized by this run.

## First-read route

1. This entrypoint establishes authority and permitted scope.
2. [Analytical method](AP_ANALYTICAL_METHOD.md) (`v1.3`) governs prose/illustration inspection, evidence discipline, and handoff §15 writing/name standards (prospectively adopting **Handoff Contract `v1.8`** §15.8 translation-sensitive quotation commentary and §15.6 step 4 editorial sampling from `V15` onward).
3. [Synthesis architecture](AP_SYNTHESIS_ARCHITECTURE.md) (`v1.3`) assigns accumulation, standing three-specialist plus two-pass critic volume reading, checkpoints, review gates, reconstruction, and handoff responsibilities.
4. [Source witness and coverage map](SOURCE_WITNESS_AND_COVERAGE_MAP.md) (`v3.1`) preserves verified witness SHA-256 bindings, V15 non-conflation (`AP-SG-002` + `AP-RG-0008` [d] hard pre-`V15` SHA-256 gate **PASSED**), and terminal `16/16` per-volume component coverage (`V01`–`V16` mapped `100%` through `AP-TX-0016` & `AP_CP04` [`CP04-A01`]: `AP-COV-0001`–`0128`, all `AP-WV-0001`–`0016` `ACCEPTED_AT_BOUNDARY`).
5. Use the following synchronized state surfaces, then retrieve the full reading and primary witness behind any claim. None is a substitute for those sources.

| Current artifact | Responsibility and current state |
|---|---|
| [Claim/evidence/revision ledger](CLAIM_EVIDENCE_AND_REVISION_LEDGER.md) (`v3.1`; zero-loss `V01`–`V12` routes shard: [CLAIM_EVIDENCE_ROUTES_V01_V12.md](CLAIM_EVIDENCE_ROUTES_V01_V12.md)) | Recoverable evidence routes, rival readings, claim transitions and prospective forecasts; `V01`–`V16` & `AP_CP04` synchronized (`540` evidence routes `AP-E-0001`–`0540` [`400` shard + `140` main], `385` revisions `AP-R-0001`–`0384` and `0128a`, `102` active claims stabilized [`45` `HIGH_STABLE`, `43` `ACTIVE_EVOLVING`, `14` `BOUNDED_OPEN_DISPUTE`; `.vN` sum `487 = 102 + 385`], **`89/89` forecasts CLOSED** [`21` confirmed + `56` partial + `12` falsified `AP-P-0029`/`0033`/`0041`/`0046`/`0062`/`0070`/`0074`/`0080`/`0081`/`0082`/`0086`/`0089`; `0` open; `0` new sealed; `AP-RG-0008` (a) verbatim prior-grounds & `AP-INT-H017a` intact], `74` disputes `AP-D-0001`–`0074` [`6` closed, `68` open; `CP04-A04`/`A05` reconciled]); V15 non-conflation gate (`AP-CA-002`) passed |
| [Serial causal/knowledge ledger](SERIAL_CAUSAL_AND_KNOWLEDGE_LEDGER.md) (`v3.0`) | Disclosure, chronology, knowledge, mechanisms and institutions without premature harmonization; `V01`–`V16` & `AP_CP04` synchronized (`244` timeline nodes, `244` knowledge rows, `167` causal models, `142` institutional rules, `117` unsmoothed serial disputes; `CP04-A02` cross-reference repairs applied; `AP-SA-003` **`TERMINAL_HANDOFF_READY_AT_AP_CP04`**, `NOT_ASSESSED`) |
| [Character/relationship/register ledger](CHARACTER_RELATIONSHIP_AND_REGISTER_LEDGER.md) (`v3.1`; zero-loss `V01`–`V12` states/relations shard: [CHARACTER_STATES_AND_RELATIONS_V01_V12.md](CHARACTER_STATES_AND_RELATIONS_V01_V12.md)) | Distinct subject (§15.2 name evidence), directed relationship, ordinary-life and written-language evidence; `V01`–`V16` & `AP_CP04` synchronized (`135` §15.2 `AP-SUB` rows [`115` distinct named human/legendary individuals] + unnamed roster, `290` states [`203` shard + `87` main], `603` relationships + `34` historical `.ab`/`.ba` sub-bindings [`400+34` shard + `203` main; `56` cumulative T2–T4 lifts; complete deceased archival tags], `211` register rows [`11,856` strict / `11,863` w/ `V13 S28` / `11,867` coda-inclusive non-Maomao body blocks + `77` oral, `CP04-A08`], `197` ordinary-life/negative-opportunity controls, `113/113` `AP-RC` debts `RECONCILED_AP_CP04` & `NOT_ASSESSED`; **`CP04-A03`/`A06` applied; 4th append-only `77`-subject §5.5.1 table [`19` `QUALIFIED_PENDING`, `58` `DEFERRED_EVIDENCE`, all `NOT_ASSESSED`] appended strictly below `100%` byte-identical `25` + `41` + `57` prior tables**) |
| [Checkpoint/integration ledger](CHECKPOINT_AND_INTEGRATION_LEDGER.md) (`v3.2`) | Atomic reading closeout (`AP-TX-0001`–`0016` `ACCEPTED_AT_BOUNDARY` [`V15`–`V16` under Handoff Contract `v1.8`]), longitudinal checkpoints (`AP-CP-01`–`04`, all **`ACCEPTED_AT_BOUNDARY`**), gate reviews (`AP-GR-0001`, `AP-GR-0002`; `G2`–`G4` complete for run, `G5` reassessed, `G6`–`G9` `NOT_STARTED`, `G10`–`G12` `NOT_ASSESSED`), role-gap audit (`AP-RG-0001`–`0008`), terminal `65/65` dependencies (`AP-DEP-A001`–`A004`, `0001`–`0061`), and synthesis-stage handoff |

## Accepted sequential readings (`16/16`, `V01`–`V16` `ACCEPTED_AT_BOUNDARY`)

| Unit | Witness & version | Transaction | Coverage | Canonical reading |
|---|---|---|---|---|
| `V01` | `AP-JP-V01` (`AP-WV-0001`) | `AP-TX-0001` (`2026-12-26`) | `62/62` spines (`3,767` blocks), `17/17` high-res `STILL_IMAGE`, `0` excluded | [AP-JP-V01 deep reading](readings/AP_JP_V01_READING.md) |
| `V02` | `AP-JP-V02` (`AP-WV-0002`) | `AP-TX-0002` (`2026-12-26`) | `55/55` spines (`3,961` blocks), `20` unique / `22` high-res `STILL_IMAGE` refs, `0` excluded | [AP-JP-V02 deep reading](readings/AP_JP_V02_READING.md) |
| `V03` | `AP-JP-V03` (`AP-WV-0003`) | `AP-TX-0003` (`2026-12-26`) | `53/53` spines (`4,188` blocks), `18` unique / `18` high-res `STILL_IMAGE` refs, `0` excluded | [AP-JP-V03 deep reading](readings/AP_JP_V03_READING.md) |
| `V04` | `AP-JP-V04` (`AP-WV-0004`) | `AP-TX-0004` (`2026-12-29`) | `52/52` spines (`4,332` blocks), `16` unique / `16` high-res `STILL_IMAGE` refs, `0` excluded | [AP-JP-V04 deep reading](readings/AP_JP_V04_READING.md) |
| `V05` | `AP-JP-V05` (`AP-WV-0005`) | `AP-TX-0005` (`2026-12-29`) | `52/52` spines (`3,922` blocks), `22` unique / `26` high-res `STILL_IMAGE` refs (incl. `3` unique gaiji across `7` refs), `0` excluded | [AP-JP-V05 deep reading](readings/AP_JP_V05_READING.md) |
| `V06` | `AP-JP-V06` (`AP-WV-0006`) | `AP-TX-0006` (`2026-12-29`) | `42/42` spines (`4,026` blocks), `18` unique / `18` high-res `STILL_IMAGE` refs (incl. `4` unique PNG gaiji across `4` refs), `0` excluded | [AP-JP-V06 deep reading](readings/AP_JP_V06_READING.md) |
| `V07` | `AP-JP-V07` (`AP-WV-0007`) | `AP-TX-0007` (`2026-12-29`) | `52/52` spines (`3,511` blocks), `22` unique / `30` high-res `STILL_IMAGE` refs (incl. `6` unique JPEG gaiji across `14` refs), `0` excluded | [AP-JP-V07 deep reading](readings/AP_JP_V07_READING.md) |
| `V08` | `AP-JP-V08` (`AP-WV-0008`) | `AP-TX-0008` (`2026-12-29`) | `53/53` spines (`4,338` blocks), `17` unique / `17` high-res `STILL_IMAGE` refs (`0` inline gaiji), `0` excluded | [AP-JP-V08 deep reading](readings/AP_JP_V08_READING.md) |
| `V09` | `AP-JP-V09` (`AP-WV-0009`) | `AP-TX-0009` (`2026-12-29`) | `53/53` spines (`4,959` blocks), `23` unique / `32` high-res `STILL_IMAGE` refs (incl. `6` unique gaiji across `15` refs) + `7` zoomed crops, `0` excluded | [AP-JP-V09 deep reading](readings/AP_JP_V09_READING.md) |
| `V10` | `AP-JP-V10` (`AP-WV-0010`) | `AP-TX-0010` (`2026-12-29`) | `56/56` spines (`4,431` blocks), `25` unique / `28` high-res `STILL_IMAGE` refs (incl. `4` unique PNG gaiji across `7` refs) + `9` zoomed crops, `0` excluded | [AP-JP-V10 deep reading](readings/AP_JP_V10_READING.md) |
| `V11` | `AP-JP-V11` (`AP-WV-0011`) | `AP-TX-0011` (`2026-12-29`) | `58/58` spines (`4,634` blocks), `21` unique / `21` high-res `STILL_IMAGE` refs (incl. `1` colophon `©` glyph, `0` narrative gaiji) + `8` zoomed crops, `0` excluded | [AP-JP-V11 deep reading](readings/AP_JP_V11_READING.md) |
| `V12` | `AP-JP-V12` (`AP-WV-0012`) | `AP-TX-0012` (`2026-12-30`) | `69/69` spines (`5,005` blocks), `32` unique / `71` high-res `STILL_IMAGE` refs (incl. `10` unique PNG gaiji across `49` refs) + `16` zoomed crops, `0` excluded | [AP-JP-V12 deep reading](readings/AP_JP_V12_READING.md) |
| `V13` | `AP-JP-V13` (`AP-WV-0013`) | `AP-TX-0013` (`2026-12-30`) | `48/48` spines (`2,734` blocks), `22` unique / `22` high-res `STILL_IMAGE` refs (incl. `2` unique PNG gaiji `垫`/`©` across `2` refs) + `9` zoomed crops, `0` excluded | [AP-JP-V13 deep reading](readings/AP_JP_V13_READING.md) |
| `V14` | `AP-JP-V14` (`AP-WV-0014`) | `AP-TX-0014` (`2026-12-30`, `ACCEPTED_AT_BOUNDARY`) | `58/58` spines (`4,947` blocks), `23` unique / `23` high-res `STILL_IMAGE` refs (incl. `2` unique PNG gaiji `裤`/`©` across `2` refs) + `12` zoomed crops, `0` excluded | [AP-JP-V14 deep reading](readings/AP_JP_V14_READING.md) |
| `V15` | `AP-JP-V15` (`AP-WV-0015`) | `AP-TX-0015` (`2026-12-30`, `ACCEPTED_AT_BOUNDARY`, Handoff `v1.8`) | `55/55` spines (`3,380` blocks), `21` unique / `21` high-res `STILL_IMAGE` refs (incl. `1` colophon PNG `©`, `0` narrative gaiji) + `12` zoomed crops, `0` excluded | [AP-JP-V15 deep reading](readings/AP_JP_V15_READING.md) |
| `V16` | `AP-JP-V16` (`AP-WV-0016`) | `AP-TX-0016` (`2026-12-30`, `ACCEPTED_AT_BOUNDARY`, Handoff `v1.8`) | `55/55` spines (`3,816` blocks), `19` unique / `19` high-res `STILL_IMAGE` refs (incl. `1` colophon PNG `©`, `0` narrative gaiji) + `18` zoomed crops, `0` excluded | [AP-JP-V16 deep reading](readings/AP_JP_V16_READING.md) |

## Accepted longitudinal checkpoints (`4/4` — `AP_CP01`–`AP_CP04`, All `ACCEPTED_AT_BOUNDARY`)

| Checkpoint | Boundary | Record & date | Scope & evidence firewall | Canonical checkpoint |
|---|---|---|---|---|
| `AP_CP01` | `V01`–`V04` | `AP-CP-01` (`2026-12-29`) | Five-clock chronology, contradiction audit, claim/forecast calibration, `34` `.ab`/`.ba` directional sub-bindings, `25`-subject §5.5.1 monograph qualification (`6` `QUALIFIED_PENDING` / `19` `DEFERRED_EVIDENCE`, all `NOT_ASSESSED`), `AP-RG-0001`–`0006`, & `AP-DEP` clearance (`do_not_use_as_literary_evidence: true`) | [AP_CP01 longitudinal checkpoint](checkpoints/AP_CP01.md) |
| `AP_CP02` | `V01`–`V08` | `AP-CP-02` (`2026-12-29`) | Halfway arithmetic/Pass B crosswalk, Year-1→Year-3 chronology & unsmoothed contradiction audit (`AP-SD-0028` [A], `V06 S19 P0078` married-`Baryou`, `V06`→`V07` summer rollback), `16`-actor epistemic matrix, `54`-claim stabilization (`22`/`24`/`8`) & `47`-forecast calibration (`AP-P-0029` falsified), `8` channel lifts & `4` remaining composites, append-only `41`-subject §5.5.1 reassessment (`10` `QUALIFIED_PENDING` / `31` `DEFERRED_EVIDENCE`, all `NOT_ASSESSED`), `AP-RG-0001`–`0007`, `AP-SA-003` deferral, & `33`-row `AP-DEP` clearance (`do_not_use_as_literary_evidence: true`) | [AP_CP02 longitudinal checkpoint](checkpoints/AP_CP02.md) |
| `AP_CP03` | `V01`–`V12` | `AP-CP-03` (`2026-12-30`, `ACCEPTED_AT_BOUNDARY`) | Three-quarter arithmetic/Pass B/errata crosswalk (`AP-INT-H012a`/`H013a`/`H015a`/`H016a`, `CP03-A01`–`A10`), Year-1→Year-5 chronology & unsmoothed contradiction audit (`AP-SD-0062`/`0070`/`0081`/`0082`/`0083`, `Lishu` overdue clock), `28`-actor (+ `Reader`) epistemic matrix, `78`-claim stabilization (`31`/`34`/`13`) & `71`-forecast calibration (`4` falsified; interim grounds restored), `27` cumulative T2–T3 channel lifts & mortal-termination/composite sync, third append-only `57`-subject §5.5.1 reassessment (`13` `QUALIFIED_PENDING` / `44` `DEFERRED_EVIDENCE`, all `NOT_ASSESSED`), `AP-RG-0001`–`0008` (incl. hard pre-`V15` SHA-256 lock), `AP-SA-003` deferral to `AP_CP04`, & `49`-row `AP-DEP` clearance (`do_not_use_as_literary_evidence: true`) | [AP_CP03 longitudinal checkpoint](checkpoints/AP_CP03.md) |
| `AP_CP04` | `V01`–`V16` *(Terminal)* | `AP-CP-04` (`2026-12-30`, **`ACCEPTED_AT_BOUNDARY`**, Handoff `v1.8`) | Terminal full-run arithmetic/Pass B/errata crosswalk (`AP-INT-H017a`, `CP04-A01`–`A10`, zero-loss `V01`–`V12` shard parity, strict-vs.-coda non-Maomao split `11,856`/`11,863`/`11,867`), Year-1→Year-5 Deep Winter/Year-End Cusp chronology & `117`-row unsmoothed `AP-SD` audit, `44`-actor (+ `Reader`) `12`-secret epistemic matrix, `102`-claim stabilization (`45`/`43`/`14`) & terminal `89/89` closed-forecast calibration (`21`/`56`/`12`), `56` cumulative T2–T4 lifts & `94`-crop visual trajectory, fourth append-only `77`-subject §5.5.1 reassessment (`19` `QUALIFIED_PENDING`, `58` `DEFERRED_EVIDENCE`, all `NOT_ASSESSED`; `25`+`41`+`57` prior tables byte-identical), `AP-RG-0001`–`0008` audit, `AP-SA-003` terminal `G3`–`G6` handoff architecture, & `65/65` `AP-DEP` clearance (`do_not_use_as_literary_evidence: true`) | [AP_CP04 terminal checkpoint](checkpoints/AP_CP04.md) |

No archived generation, character monograph, or standalone specialist synthesis exists yet; all **`16/16` authorized Japanese volumes (`V01`–`V16`, `ACCEPTED_AT_BOUNDARY`)** and all **`4/4` scheduled longitudinal checkpoints (`AP_CP01`–`AP_CP04`, all `ACCEPTED_AT_BOUNDARY`)** complete bounded run **`AP-RUN-20261226-V01-V16`** (`run_state: completed`, `next_permitted_operation: NONE`, `evaluation_readiness: PENDING_ANALYSIS`; `AP-ZH-HANS-V15` permanently excluded with `0` bytes read), handing off to future owner-authorized `G3`–`G6` synthesis. Future artifacts obtain a current route here only after their scope and authority are reviewed.

## Actual source boundary

Local container verification on **2026-12-26** (`ap-epub-v1.0`) independently verified all **16 original Japanese main light-novel EPUBs (`AP-JP-V01` / `AP-WV-0001` through `AP-JP-V16` / `AP-WV-0016`; `112,908,520` bytes total; `873/873` spine XHTML parsed; `336/336` raster images decoded via Pillow; `0` ZIP CRC errors; OPF `dc:language = ja`; aggregate kana ratios `0.6714–0.7039`)** and the separate **simplified Chinese volume 15 (`AP-ZH-HANS-V15` / `AP-WV-ZH15`; `11,003,624` bytes; `55/55` spine XHTML parsed; `21/21` images decoded; OPF `dc:language = zh-Hans`; kana ratio `0.0003`)**. All 17 SHA-256 digests match the historical 2026-10-24 audit 100%. This inventory range describes the authorized supplied witnesses, not official series completion or full publication extent. No manga, anime, web-novel, or translated edition is admitted.

Both V15 files share embedded OPF UUID `urn:uuid:38b29e0c-035b-4c10-85f2-dda3fd9204ca` despite distinct byte counts, distinct SHA-256 hashes, and different visible prose languages. They remain bound under separate keys (`AP-WV-0015` vs. `AP-WV-ZH15`), and `AP-ZH-HANS-V15` is strictly excluded from `AP-RUN-20261226-V01-V16`. Japanese V12–V16 retain their historical `mimetype`-order provenance note (`item/standard.opf` first in ZIP), while untouched direct Python `zipfile`/XML/Pillow extraction verified `0` errors across all 285 spine items and 117 images; no repackaged derivative is needed. Per-volume chapter headings, component classifications (`AP-COV-nnnn`), and story-illustration inspections remain strictly frontier-bound and execute one volume at a time upon admission.

## Run schedule, checkpoints, and stop conditions

- **Authorized run & cadence:** `AP-RUN-20261226-V01-V16` processes `V01`–`V16` sequentially, one volume per atomic transaction (`readings/AP_JP_Vnn_READING.md` + all five synchronized ledgers + `AP-TX-nnnn`), proceeding without confirmation between ordinary closed units.
- **Cross-volume checkpoints:** Scheduled no more than four completed volumes apart—initially `checkpoints/AP_CP01.md` (`V04`), `checkpoints/AP_CP02.md` (`V08`), `checkpoints/AP_CP03.md` (`V12`), and `checkpoints/AP_CP04.md` (`V16`)—shortened whenever a major causal/disclosure transition, major claim revision, contested identity, or source issue warrants early reconciliation. Numeric tranches are administrative reconciliation intervals, never claims of story-arc divisions.
- **Stop conditions:** Stop immediately at `V16` + `AP_CP04` + synthesis-stage handoff, or earlier upon a missing/unverifiable required volume, unresolvable evidence-lane/capability blocker, unresolved authority/source conflict, concurrent conflicting branch state, owner interruption, or exhausted execution allowance. Never skip or substitute a missing volume, and never substitute `AP-ZH-HANS-V15` for `AP-JP-V15`.
- **Source obligations (`AP-SG-001`–`005`):** Witness binding (`AP-SG-001`), V15 non-conflation guardrail (`AP-SG-002` + `AP-RG-0008` [d] hard pre-`V15` SHA-256 gate **PASSED**), and untouched local V12–V16 extraction (`AP-SG-003`) are verified; `V01`–`V16` component mapping (`AP-COV-0001`–`0128`) and `100%` (`336/336` unique / `401` spine-referenced) image-asset visual QA (including interior narrative inserts, `94` zoomed Pillow crops under `AP-RG-0007`, and `42` manifest-distinct unique inline gaiji/glyph assets across `107` refs) are logged under `AP-TX-0001`–`0016`; remote Drive checksum metadata limits (`AP-SG-004`) and official publication extent beyond `V16` (`AP-SG-005`) remain transparently tracked in the source map. Reconstruction readiness remains **`NOT_ASSESSED`** across all admitted subjects.

## Realized execution profile and durable resumption

- **Orchestrator and standing multi-agent reading topology ([architecture §5.1](AP_SYNTHESIS_ARCHITECTURE.md#51-independent-reading-of-a-japanese-volume)):** Orchestration, deterministic tooling, and single-writer repository integration run under Gemini Orchestrator mode (`Carbon High` planner/orchestrator with `Neon XHigh` isolated native read-only subagents). Each admitted volume uses a fresh `Neon XHigh` Principal Analyst (100% admitted `TEXT` + `STILL_IMAGE` inspection and cross-agent reconciliation), three independent source-first `Neon XHigh` Specialists (Causal/Deductive/Technical Reasoning; Institutions/Social Context; Character/Directed Relationships/Ordinary-Life/Japanese Voice & §15.2 Name Evidence), and a distinct two-pass `Neon XHigh` Independent Critical Reviewer (pre-draft source-first decisive/contrary inspection + post-draft adversarial reading/delta/§15.6 audit), with a fresh `Neon XHigh` adjudicator on contested disputes and fresh `Neon XHigh` Checkpoint Analysts at `AP_CPnn`. Requested model settings are recorded separately from observed runtime telemetry (unexposed internal model IDs remain `UNKNOWN`).
- **Verified capabilities (`2026-12-26`, `AP-GR-0002`):** Owner-controlled Windows workstation; read-only deterministic Python EPUB/XML/Pillow extraction (`ap-epub-v1.0`) with direct untouched-EPUB locator round-trip verification; `TEXT` (English + Japanese UTF-8 with ruby/emphasis preservation) = **`VERIFIED`**; `STILL_IMAGE` (high-resolution illustration inspection tested independently on `AP-JP-V01` non-narrative cover `S00-I01`) = **`VERIFIED`**; `audio_content_inspection` and `continuous_av_inspection` = **`NOT_APPLICABLE`**.
- **Reasoning-class routing:** Foundation/gate review and convergence use `PREMIUM_QUALITY_FIRST`; sequential volume readings and interpretive ledger updates use `SUBSTANTIVE_ANALYSIS`; checkpoints, monographs, specialist integration and reconstruction use `DEEP_SYNTHESIS`; deterministic hashes and container checks use `ROUTINE_FAST`; stable locator crosswalks use `BOUNDED_STANDARD`.
- **Resumption and plane separation:** Resume from this entrypoint and its linked full files, never from a chat summary. Public Git holds analytical prose and sanitized local provenance keys; primary EPUBs, extracted text/images, private receipts, local paths, and Drive IDs stay outside Git. The local [registry descriptor](.repository/series-registry.json) identifies the root; designated housekeeping owns global routing.
