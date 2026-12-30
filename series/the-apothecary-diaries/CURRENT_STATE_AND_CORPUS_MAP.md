---
title: "The Apothecary Diaries — Current State and Corpus Map"
artifact_id: AP_CURRENT_STATE
artifact_type: current_state_and_corpus_map
version: "2.9"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL foundation (G0/G1 passed), verified local V01–V16 Japanese inventory, and active continuous-sequential run AP-RUN-20261226-V01-V16 (14/16 units: V01–V14 closed through AP-TX-0014 + AP_CP01–AP_CP03 [ACCEPTED_AT_BOUNDARY]; next permitted operation V15 JP ONLY)"
source_boundary: "Admitted: Japanese V01–V14 (AP-WV-0001–0014, 763/763 spines, 58,755/58,755 blocks, 296 unique / 361 spine-referenced illustrations); authorized unadmitted: Japanese V15–V16 (AP-WV-0015–0016); separate simplified Chinese V15 (AP-WV-ZH15, 11,003,624 B) strictly NOT_ADMITTED / EXCLUDED"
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
  next_permitted_operation: V15
sequential_execution:
  run_id: AP-RUN-20261226-V01-V16
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V16
  committed_high_water_mark: V14
  next_candidate_operation: V15
  confirmation_between_units: false
  run_state: active
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# The Apothecary Diaries: current entrypoint

This is the single current retrieval surface for **The Apothecary Diaries / 薬屋のひとりごと**, credited in verified EPUB metadata to **日向夏** (“Natsu Hyūga”; illustrator **しのとうこ** “Touko Shino”), publisher **主婦の友社** (“Shufunotomo Co., Ltd.”), rooted at `series/the-apothecary-diaries/`. The INITIAL foundation passed independent G0 semantic review (`AP-GR-0001`) and G1 witness, capability, and run-authorization verification (`AP-GR-0002`) on **2026-12-26**.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Explicit owner authorization (2026-12-26 direct orchestration assignment, governed receipt archived in the private evidence plane) governs continuous sequential run **`AP-RUN-20261226-V01-V16`** (`mode: continuous_sequential`, `unit_type: volume`, `authorized_start: V01`, `terminal_boundary: V16`, `confirmation_between_units: false`, `run_state: active`, `committed_high_water_mark: V14`, `next_permitted_operation: V15`, `next_candidate_operation: V15`). Scope is strictly bounded to the **16 original Japanese main light novels (`AP-JP-V01` / `AP-WV-0001` through `AP-JP-V16` / `AP-WV-0016`)** plus required cross-volume checkpoints (`AP_CP01`, `AP_CP02`, and `AP_CP03` [`ACCEPTED_AT_BOUNDARY`] closed across `V01`–`V12`; `AP_CP04` scheduled at `V16`). **Exclusions:** `AP-ZH-HANS-V15` (`AP-WV-ZH15`) is strictly `NOT_ADMITTED` and excluded from this run and from any comparison; anime/manga adaptations, web-novel versions, translations, outside summaries, external historical/pharmacological/medical claims, and future-volume previews/advertisements remain excluded. No extension beyond `V16`, no separate monograph/synthesis/model publication run, and no reconstruction readiness or PACTRIH grading are authorized by this run.

## First-read route

1. This entrypoint establishes authority and permitted scope.
2. [Analytical method](AP_ANALYTICAL_METHOD.md) (`v1.3`) governs prose/illustration inspection, evidence discipline, and handoff §15 writing/name standards.
3. [Synthesis architecture](AP_SYNTHESIS_ARCHITECTURE.md) (`v1.3`) assigns accumulation, standing three-specialist plus two-pass critic volume reading, checkpoints, review gates, reconstruction, and handoff responsibilities.
4. [Source witness and coverage map](SOURCE_WITNESS_AND_COVERAGE_MAP.md) (`v2.8`) preserves verified witness SHA-256 bindings, V15 non-conflation (`AP-SG-002` re-verified `AP_CP03` + `AP-RG-0008` hard pre-`V15` SHA-256 gate), and per-volume component coverage (`V01`–`V14` mapped through `AP-TX-0014` [`ACCEPTED_AT_BOUNDARY`]: `AP-COV-0001`–`0112`).
5. Use the following synchronized state surfaces, then retrieve the full reading and primary witness behind any claim. None is a substitute for those sources.

| Current artifact | Responsibility and current state |
|---|---|
| [Claim/evidence/revision ledger](CLAIM_EVIDENCE_AND_REVISION_LEDGER.md) (`v2.8`) | Recoverable evidence routes, rival readings, claim transitions and prospective forecasts; V01–V14 synchronized (`470` evidence routes `AP-E-0001`–`0470`, `313` revisions `AP-R-0001`–`0312` and `0128a`, `90` active claims [`.vN`: `8` `.v14`, `1` `.v13`, `1` `.v12`, `2` `.v11`, `2` `.v10`, `3` `.v9`, `3` `.v8`, `4` `.v7`, `1` `.v6`, `5` `.v5`, `5` `.v4`, `11` `.v3`, `17` `.v2`, `27` `.v1`], `83` forecasts [`71` closed {`19` confirmed + `46` partial + `6` falsified `AP-P-0029`/`0033`/`0041`/`0046`/`0062`/`0070`} + `6` active {`5` partial + `1` open `0074`} + `6` sealed pre-V15 `0078`–`0083`; `AP-RG-0008` (a) verbatim prior-grounds preserved], `66` disputes `AP-D-0001`–`0066` [`6` closed, `60` open]); V15 guardrail active (`AP-CA-002`) |
| [Serial causal/knowledge ledger](SERIAL_CAUSAL_AND_KNOWLEDGE_LEDGER.md) (`v2.7`) | Disclosure, chronology, knowledge, mechanisms and institutions without premature harmonization; V01–V14 synchronized (`212` timeline nodes, `213` knowledge rows, `147` causal models, `126` institutional rules, `105` serial disputes; `AP-SA-003` deferred to `AP_CP04`/G5) |
| [Character/relationship/register ledger](CHARACTER_RELATIONSHIP_AND_REGISTER_LEDGER.md) (`v2.8`) | Distinct subject (§15.2 name evidence), directed relationship, ordinary-life and written-language evidence; V01–V14 synchronized (`124` §15.2 `AP-SUB` rows [`104` distinct named human/legendary individuals; `AP-SUB-075` upgraded in place to `Grand General Lu` & `AP-SUB-116`–`124` added] + unnamed roster, `245` states, `500` relationships + `34` historical `.ab`/`.ba` sub-bindings [`45` cumulative T2–T4 lifts; `0` new V14 lifts/deaths/splits], `183` register rows, `168` ordinary-life/negative-opportunity controls + V14 Tranche 4 `18`-subject watchlist [`8` hits / `10` misses], `98` coverage debts `NOT_ASSESSED`; all three frozen §5.5.1 qualification tables [`25` + `41` + `57` rows] preserved `100%` byte-identical, all `NOT_ASSESSED`) |
| [Checkpoint/integration ledger](CHECKPOINT_AND_INTEGRATION_LEDGER.md) (`v2.9`) | Atomic reading closeout (`AP-TX-0001`–`0014` accepted [`ACCEPTED_AT_BOUNDARY`]), longitudinal checkpoints (`AP-CP-01`–`03` closed across `V01`–`V12`; next permitted operation **`V15` JP ONLY**), gate reviews (`AP-GR-0001`, `AP-GR-0002`), role-gap review (`AP-RG-0001`–`0008`), dependencies (`AP-DEP-A001`–`A004`, `0001`–`0053`), and full-output handoff |

## Accepted sequential readings (`14/16`, `V01`–`V14` `ACCEPTED_AT_BOUNDARY`)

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

## Accepted longitudinal checkpoints (`3/4`)

| Checkpoint | Boundary | Record & date | Scope & evidence firewall | Canonical checkpoint |
|---|---|---|---|---|
| `AP_CP01` | `V01`–`V04` | `AP-CP-01` (`2026-12-29`) | Five-clock chronology, contradiction audit, claim/forecast calibration, `34` `.ab`/`.ba` directional sub-bindings, `25`-subject §5.5.1 monograph qualification (`6` `QUALIFIED_PENDING` / `19` `DEFERRED_EVIDENCE`, all `NOT_ASSESSED`), `AP-RG-0001`–`0006`, & `AP-DEP` clearance (`do_not_use_as_literary_evidence: true`) | [AP_CP01 longitudinal checkpoint](checkpoints/AP_CP01.md) |
| `AP_CP02` | `V01`–`V08` | `AP-CP-02` (`2026-12-29`) | Halfway arithmetic/Pass B crosswalk, Year-1→Year-3 chronology & unsmoothed contradiction audit (`AP-SD-0028` [A], `V06 S19 P0078` married-`Baryou`, `V06`→`V07` summer rollback), `16`-actor epistemic matrix, `54`-claim stabilization (`22`/`24`/`8`) & `47`-forecast calibration (`AP-P-0029` falsified), `8` channel lifts & `4` remaining composites, append-only `41`-subject §5.5.1 reassessment (`10` `QUALIFIED_PENDING` / `31` `DEFERRED_EVIDENCE`, all `NOT_ASSESSED`), `AP-RG-0001`–`0007`, `AP-SA-003` deferral, & `33`-row `AP-DEP` clearance (`do_not_use_as_literary_evidence: true`) | [AP_CP02 longitudinal checkpoint](checkpoints/AP_CP02.md) |
| `AP_CP03` | `V01`–`V12` | `AP-CP-03` (`2026-12-30`, `ACCEPTED_AT_BOUNDARY`) | Three-quarter arithmetic/Pass B/errata crosswalk (`AP-INT-H012a`/`H013a`/`H015a`/`H016a`, `CP03-A01`–`A10`), Year-1→Year-5 chronology & unsmoothed contradiction audit (`AP-SD-0062`/`0070`/`0081`/`0082`/`0083`, `Lishu` overdue clock), `28`-actor (+ `Reader`) epistemic matrix, `78`-claim stabilization (`31`/`34`/`13`) & `71`-forecast calibration (`4` falsified; interim grounds restored), `27` cumulative T2–T3 channel lifts & mortal-termination/composite sync, third append-only `57`-subject §5.5.1 reassessment (`13` `QUALIFIED_PENDING` / `44` `DEFERRED_EVIDENCE`, all `NOT_ASSESSED`), `AP-RG-0001`–`0008` (incl. hard pre-`V15` SHA-256 lock), `AP-SA-003` deferral to `AP_CP04`, & `49`-row `AP-DEP` clearance (`do_not_use_as_literary_evidence: true`) | [AP_CP03 longitudinal checkpoint](checkpoints/AP_CP03.md) |

No archived generation, character monograph, or standalone specialist synthesis exists yet; Tranche 4 sequential admission stands at **`V14` (`AP-JP-V14` / `AP-WV-0014`, `ACCEPTED_AT_BOUNDARY`)**, with **`V15`** (strictly Japanese `AP-JP-V15` under `AP-SG-002` / `AP-RG-0008` [d]), **`V16`**, and terminal checkpoint **`AP_CP04`** ahead. Future artifacts obtain a current route here only after their scope and authority are reviewed.

## Actual source boundary

Local container verification on **2026-12-26** (`ap-epub-v1.0`) independently verified all **16 original Japanese main light-novel EPUBs (`AP-JP-V01` / `AP-WV-0001` through `AP-JP-V16` / `AP-WV-0016`; `112,908,520` bytes total; `873/873` spine XHTML parsed; `336/336` raster images decoded via Pillow; `0` ZIP CRC errors; OPF `dc:language = ja`; aggregate kana ratios `0.6714–0.7039`)** and the separate **simplified Chinese volume 15 (`AP-ZH-HANS-V15` / `AP-WV-ZH15`; `11,003,624` bytes; `55/55` spine XHTML parsed; `21/21` images decoded; OPF `dc:language = zh-Hans`; kana ratio `0.0003`)**. All 17 SHA-256 digests match the historical 2026-10-24 audit 100%. This inventory range describes the authorized supplied witnesses, not official series completion or full publication extent. No manga, anime, web-novel, or translated edition is admitted.

Both V15 files share embedded OPF UUID `urn:uuid:38b29e0c-035b-4c10-85f2-dda3fd9204ca` despite distinct byte counts, distinct SHA-256 hashes, and different visible prose languages. They remain bound under separate keys (`AP-WV-0015` vs. `AP-WV-ZH15`), and `AP-ZH-HANS-V15` is strictly excluded from `AP-RUN-20261226-V01-V16`. Japanese V12–V16 retain their historical `mimetype`-order provenance note (`item/standard.opf` first in ZIP), while untouched direct Python `zipfile`/XML/Pillow extraction verified `0` errors across all 285 spine items and 117 images; no repackaged derivative is needed. Per-volume chapter headings, component classifications (`AP-COV-nnnn`), and story-illustration inspections remain strictly frontier-bound and execute one volume at a time upon admission.

## Run schedule, checkpoints, and stop conditions

- **Authorized run & cadence:** `AP-RUN-20261226-V01-V16` processes `V01`–`V16` sequentially, one volume per atomic transaction (`readings/AP_JP_Vnn_READING.md` + all five synchronized ledgers + `AP-TX-nnnn`), proceeding without confirmation between ordinary closed units.
- **Cross-volume checkpoints:** Scheduled no more than four completed volumes apart—initially `checkpoints/AP_CP01.md` (`V04`), `checkpoints/AP_CP02.md` (`V08`), `checkpoints/AP_CP03.md` (`V12`), and `checkpoints/AP_CP04.md` (`V16`)—shortened whenever a major causal/disclosure transition, major claim revision, contested identity, or source issue warrants early reconciliation. Numeric tranches are administrative reconciliation intervals, never claims of story-arc divisions.
- **Stop conditions:** Stop immediately at `V16` + `AP_CP04` + synthesis-stage handoff, or earlier upon a missing/unverifiable required volume, unresolvable evidence-lane/capability blocker, unresolved authority/source conflict, concurrent conflicting branch state, owner interruption, or exhausted execution allowance. Never skip or substitute a missing volume, and never substitute `AP-ZH-HANS-V15` for `AP-JP-V15`.
- **Source obligations (`AP-SG-001`–`005`):** Witness binding (`AP-SG-001`), V15 non-conflation guardrail (`AP-SG-002` + `AP-RG-0008` hard pre-`V15` SHA-256 gate), and untouched local V12–V16 extraction (`AP-SG-003`) are verified at G1; `V01`–`V14` component mapping (`AP-COV-0001`–`0112`) and `296` unique / `361` spine-referenced image-asset visual QA (including interior narrative inserts, `64` zoomed Pillow crops under `AP-RG-0007`, and `40` unique inline gaiji/glyph assets across `105` refs) are logged under `AP-TX-0001`–`0014`; `V15`–`V16` prospective spine/chapter maps and visual QA (`40` remaining unique JP images), remote Drive checksum metadata limits (`AP-SG-004`), and official publication extent beyond `V16` (`AP-SG-005`) remain transparently tracked in the source map. Reconstruction readiness remains **`NOT_ASSESSED`** across all admitted subjects.

## Realized execution profile and durable resumption

- **Orchestrator and standing multi-agent reading topology ([architecture §5.1](AP_SYNTHESIS_ARCHITECTURE.md#51-independent-reading-of-a-japanese-volume)):** Orchestration, deterministic tooling, and single-writer repository integration run under Gemini Orchestrator mode (`Carbon High` planner/orchestrator with `Neon XHigh` isolated native read-only subagents). Each admitted volume uses a fresh `Neon XHigh` Principal Analyst (100% admitted `TEXT` + `STILL_IMAGE` inspection and cross-agent reconciliation), three independent source-first `Neon XHigh` Specialists (Causal/Deductive/Technical Reasoning; Institutions/Social Context; Character/Directed Relationships/Ordinary-Life/Japanese Voice & §15.2 Name Evidence), and a distinct two-pass `Neon XHigh` Independent Critical Reviewer (pre-draft source-first decisive/contrary inspection + post-draft adversarial reading/delta/§15.6 audit), with a fresh `Neon XHigh` adjudicator on contested disputes and fresh `Neon XHigh` Checkpoint Analysts at `AP_CPnn`. Requested model settings are recorded separately from observed runtime telemetry (unexposed internal model IDs remain `UNKNOWN`).
- **Verified capabilities (`2026-12-26`, `AP-GR-0002`):** Owner-controlled Windows workstation; read-only deterministic Python EPUB/XML/Pillow extraction (`ap-epub-v1.0`) with direct untouched-EPUB locator round-trip verification; `TEXT` (English + Japanese UTF-8 with ruby/emphasis preservation) = **`VERIFIED`**; `STILL_IMAGE` (high-resolution illustration inspection tested independently on `AP-JP-V01` non-narrative cover `S00-I01`) = **`VERIFIED`**; `audio_content_inspection` and `continuous_av_inspection` = **`NOT_APPLICABLE`**.
- **Reasoning-class routing:** Foundation/gate review and convergence use `PREMIUM_QUALITY_FIRST`; sequential volume readings and interpretive ledger updates use `SUBSTANTIVE_ANALYSIS`; checkpoints, monographs, specialist integration and reconstruction use `DEEP_SYNTHESIS`; deterministic hashes and container checks use `ROUTINE_FAST`; stable locator crosswalks use `BOUNDED_STANDARD`.
- **Resumption and plane separation:** Resume from this entrypoint and its linked full files, never from a chat summary. Public Git holds analytical prose and sanitized local provenance keys; primary EPUBs, extracted text/images, private receipts, local paths, and Drive IDs stay outside Git. The local [registry descriptor](.repository/series-registry.json) identifies the root; designated housekeeping owns global routing.
