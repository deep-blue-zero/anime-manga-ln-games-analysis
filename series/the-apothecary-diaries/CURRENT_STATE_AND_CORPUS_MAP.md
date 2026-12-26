---
title: "The Apothecary Diaries — Current State and Corpus Map"
artifact_id: AP_CURRENT_STATE
artifact_type: current_state_and_corpus_map
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL foundation (G0/G1 passed), byte-verified local V01–V16 Japanese inventory, and active continuous-sequential run AP-RUN-20261226-V01-V16 (0/16 units closed; next V01)"
source_boundary: "Verified local inventory: Japanese main light novels V01–V16 (AP-WV-0001–0016, 112,908,520 B, authorized unadmitted at G1; 0/16 admitted); separate simplified Chinese V15 (AP-WV-ZH15, 11,003,624 B) verified and strictly NOT_ADMITTED / EXCLUDED"
created: 2026-11-07
last_updated: 2026-12-26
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
  next_permitted_operation: V01
sequential_execution:
  run_id: AP-RUN-20261226-V01-V16
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V16
  committed_high_water_mark: NONE
  next_candidate_operation: V01
  confirmation_between_units: false
  run_state: active
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# The Apothecary Diaries: current entrypoint

This is the single current retrieval surface for **The Apothecary Diaries / 薬屋のひとりごと**, credited in verified EPUB metadata to **日向夏** (“Natsu Hyūga”; illustrator **しのとうこ** “Touko Shino”), publisher **主婦の友社** (“Shufunotomo Co., Ltd.”), rooted at `series/the-apothecary-diaries/`. The INITIAL foundation passed independent G0 semantic review (`AP-GR-0001`) and G1 witness, capability, and run-authorization verification (`AP-GR-0002`) on **2026-12-26**.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Explicit owner authorization governs continuous sequential run **`AP-RUN-20261226-V01-V16`** (`mode: continuous_sequential`, `unit_type: volume`, `authorized_start: V01`, `terminal_boundary: V16`, `confirmation_between_units: false`, `run_state: active`, `committed_high_water_mark: NONE`, `next_permitted_operation: V01`, `next_candidate_operation: V01`). Scope is strictly bounded to the **16 original Japanese main light novels (`AP-JP-V01` / `AP-WV-0001` through `AP-JP-V16` / `AP-WV-0016`)** plus required cross-volume checkpoints (`AP_CP01`–`AP_CP04`). **Exclusions:** `AP-ZH-HANS-V15` (`AP-WV-ZH15`) is strictly `NOT_ADMITTED` and excluded from this run and from any comparison; anime/manga adaptations, web-novel versions, translations, outside summaries, external historical/pharmacological/medical claims, and future-volume previews/advertisements remain excluded. No extension beyond `V16`, no separate monograph/synthesis/model publication run, and no reconstruction readiness or PACTRIH grading are authorized by this run.

## First-read route

1. This entrypoint establishes authority and permitted scope.
2. [Analytical method](AP_ANALYTICAL_METHOD.md) (`v1.3`) governs prose/illustration inspection, evidence discipline, and handoff §15 writing/name standards.
3. [Synthesis architecture](AP_SYNTHESIS_ARCHITECTURE.md) (`v1.3`) assigns accumulation, standing three-specialist plus two-pass critic volume reading, checkpoints, review gates, reconstruction, and handoff responsibilities.
4. [Source witness and coverage map](SOURCE_WITNESS_AND_COVERAGE_MAP.md) (`v1.1`) preserves verified witness SHA-256 bindings, V15 non-conflation, and per-volume component coverage.
5. Use the following initialized state surfaces, then retrieve the full reading and primary witness behind any claim. None is a substitute for those sources.

| Current artifact | Responsibility and current state |
|---|---|
| [Claim/evidence/revision ledger](CLAIM_EVIDENCE_AND_REVISION_LEDGER.md) | Recoverable evidence routes, rival readings, claim transitions and prospective forecasts; G1 V15 non-conflation guardrail verified (`AP-CA-002`); `0` literary claims prior to V01 |
| [Serial causal/knowledge ledger](SERIAL_CAUSAL_AND_KNOWLEDGE_LEDGER.md) | Disclosure, chronology, knowledge, mechanisms and institutions without premature harmonization; `0` narrative rows prior to V01 |
| [Character/relationship/register ledger](CHARACTER_RELATIONSHIP_AND_REGISTER_LEDGER.md) | Distinct subject (§15.2 name evidence), directed relationship, ordinary-life and written-language evidence; `0` subjects prior to V01 |
| [Checkpoint/integration ledger](CHECKPOINT_AND_INTEGRATION_LEDGER.md) | Atomic reading closeout (`AP-TX`), gate reviews (`AP-GR-0001`, `AP-GR-0002`), freezes, role-gap review, dependencies and full-output handoff |

No archived generation or specialist synthesis exists. Future artifacts obtain a current route here only after their scope and authority are reviewed.

## Actual source boundary

Local container verification on **2026-12-26** (`ap-epub-v1.0`) independently verified all **16 original Japanese main light-novel EPUBs (`AP-JP-V01` / `AP-WV-0001` through `AP-JP-V16` / `AP-WV-0016`; `112,908,520` bytes total; `873/873` spine XHTML parsed; `336/336` raster images decoded via Pillow; `0` ZIP CRC errors; OPF `dc:language = ja`; aggregate kana ratios `0.6714–0.7039`)** and the separate **simplified Chinese volume 15 (`AP-ZH-HANS-V15` / `AP-WV-ZH15`; `11,003,624` bytes; `55/55` spine XHTML parsed; `21/21` images decoded; OPF `dc:language = zh-Hans`; kana ratio `0.0003`)**. All 17 SHA-256 digests match the historical 2026-10-24 audit 100%. This inventory range describes the authorized supplied witnesses, not official series completion or full publication extent. No manga, anime, web-novel, or translated edition is admitted.

Both V15 files share embedded OPF UUID `urn:uuid:38b29e0c-035b-4c10-85f2-dda3fd9204ca` despite distinct byte counts, distinct SHA-256 hashes, and different visible prose languages. They remain bound under separate keys (`AP-WV-0015` vs. `AP-WV-ZH15`), and `AP-ZH-HANS-V15` is strictly excluded from `AP-RUN-20261226-V01-V16`. Japanese V12–V16 retain their historical `mimetype`-order provenance note (`item/standard.opf` first in ZIP), while untouched direct Python `zipfile`/XML/Pillow extraction verified `0` errors across all 285 spine items and 117 images; no repackaged derivative is needed. Per-volume chapter headings, component classifications (`AP-COV-nnnn`), and story-illustration inspections remain strictly frontier-bound and execute one volume at a time upon admission.

## Run schedule, checkpoints, and stop conditions

- **Authorized run & cadence:** `AP-RUN-20261226-V01-V16` processes `V01`–`V16` sequentially, one volume per atomic transaction (`readings/AP_JP_Vnn_READING.md` + all five synchronized ledgers + `AP-TX-nnnn`), proceeding without confirmation between ordinary closed units.
- **Cross-volume checkpoints:** Scheduled no more than four completed volumes apart—initially `checkpoints/AP_CP01.md` (`V04`), `checkpoints/AP_CP02.md` (`V08`), `checkpoints/AP_CP03.md` (`V12`), and `checkpoints/AP_CP04.md` (`V16`)—shortened whenever a major causal/disclosure transition, major claim revision, contested identity, or source issue warrants early reconciliation. Numeric tranches are administrative reconciliation intervals, never claims of story-arc divisions.
- **Stop conditions:** Stop immediately at `V16` + `AP_CP04` + synthesis-stage handoff, or earlier upon a missing/unverifiable required volume, unresolvable evidence-lane/capability blocker, unresolved authority/source conflict, concurrent conflicting branch state, owner interruption, or exhausted execution allowance. Never skip or substitute a missing volume, and never substitute `AP-ZH-HANS-V15` for `AP-JP-V15`.
- **Source obligations (`AP-SG-001`–`005`):** Witness binding (`AP-SG-001`), V15 non-conflation guardrail (`AP-SG-002`), and untouched local V12–V16 extraction (`AP-SG-003`) are verified at G1; per-volume prospective spine/chapter maps (`AP-SG-001`/`005`), interior illustration visual QA (`AP-SG-004`), remote Drive checksum metadata limits (`AP-SG-004`), and official publication extent beyond `V16` (`AP-SG-005`) remain transparently tracked in the source map. Narrative state and reconstruction coverage remain **NOT_ASSESSED** prior to `V01`.

## Realized execution profile and durable resumption

- **Orchestrator and standing multi-agent reading topology ([architecture §5.1](AP_SYNTHESIS_ARCHITECTURE.md#51-independent-reading-of-a-japanese-volume)):** Orchestration, deterministic tooling, and single-writer repository integration run under Gemini Orchestrator mode (`Carbon High` planner/orchestrator with `Neon XHigh` isolated native read-only subagents). Each admitted volume uses a fresh `Neon XHigh` Principal Analyst (100% admitted `TEXT` + `STILL_IMAGE` inspection and cross-agent reconciliation), three independent source-first `Neon XHigh` Specialists (Causal/Deductive/Technical Reasoning; Institutions/Social Context; Character/Directed Relationships/Ordinary-Life/Japanese Voice & §15.2 Name Evidence), and a distinct two-pass `Neon XHigh` Independent Critical Reviewer (pre-draft source-first decisive/contrary inspection + post-draft adversarial reading/delta/§15.6 audit), with a fresh `Neon XHigh` adjudicator on contested disputes and fresh `Neon XHigh` Checkpoint Analysts at `AP_CPnn`. Requested model settings are recorded separately from observed runtime telemetry (unexposed internal model IDs remain `UNKNOWN`).
- **Verified capabilities (`2026-12-26`, `AP-GR-0002`):** Owner-controlled Windows workstation; read-only deterministic Python EPUB/XML/Pillow extraction (`ap-epub-v1.0`) with direct untouched-EPUB locator round-trip verification; `TEXT` (English + Japanese UTF-8 with ruby/emphasis preservation) = **`VERIFIED`**; `STILL_IMAGE` (high-resolution illustration inspection tested independently on `AP-JP-V01` non-narrative cover `S00-I01`) = **`VERIFIED`**; `audio_content_inspection` and `continuous_av_inspection` = **`NOT_APPLICABLE`**.
- **Reasoning-class routing:** Foundation/gate review and convergence use `PREMIUM_QUALITY_FIRST`; sequential volume readings and interpretive ledger updates use `SUBSTANTIVE_ANALYSIS`; checkpoints, monographs, specialist integration and reconstruction use `DEEP_SYNTHESIS`; deterministic hashes and container checks use `ROUTINE_FAST`; stable locator crosswalks use `BOUNDED_STANDARD`.
- **Resumption and plane separation:** Resume from this entrypoint and its linked full files, never from a chat summary. Public Git holds analytical prose and sanitized local provenance keys; primary EPUBs, extracted text/images, private receipts, local paths, and Drive IDs stay outside Git. The local [registry descriptor](.repository/series-registry.json) identifies the root; designated housekeeping owns global routing.
