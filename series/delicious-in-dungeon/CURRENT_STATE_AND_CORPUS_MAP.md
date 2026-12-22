---
title: "Delicious in Dungeon — Current State and Corpus Map"
artifact_id: DUNGEON_MESHI_CURRENT_STATE
artifact_type: current_state_and_corpus_map
series: delicious-in-dungeon
version: "1.17"
status: canonical
authority_generation: DUNGEON_MESHI-INITIAL
authority_scope: "Canonical foundation navigation, verified witness gate, and completed V01–V14 sequential reading run state with synthesis-stage handoff"
source_boundary: "V01–V14 main narratives admitted and closed (DM-JP-V01-W01 through DM-JP-V14-W01; all fourteen in-volume bonuses excluded)"
created: 2026-11-15
last_updated: 2026-12-21
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: DUNGEON_MESHI_ANALYTICAL_METHOD.md
  synthesis_architecture: DUNGEON_MESHI_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_ledgers_initialized: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - DUNGEON_MESHI_SOURCE_REGISTER.md
    - DUNGEON_MESHI_STATE_AND_EVIDENCE_LEDGER.md
    - DUNGEON_MESHI_CLAIM_AND_FORECAST_LEDGER.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: NONE
sequential_execution:
  run_id: DM-RUN-20261220-V01-V14
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V14
  committed_high_water_mark: V14
  next_candidate_operation: NONE
  confirmation_between_units: false
  run_state: completed
source_admission: V01_V14_MAIN_NARRATIVE_ADMITTED
run_authorization: OWNER_AUTHORIZED_CONTINUOUS_SEQUENTIAL_V01_V14_MAIN_NARRATIVE
supplemental_execution:
  current_state: CLOSED_AWAITING_COMPONENT_ADMISSION
  other_narrative_admission: NOT_AUTHORIZED
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# Delicious in Dungeon — Current State and Corpus Map

The canonical destination is `series/delicious-in-dungeon/`. This project follows Ryoko Kui’s manga **ダンジョン飯**, also called **Dungeon Meshi**, in Japanese. The collected manga is the governing narrative lane.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** The owner-authorized run `DM-RUN-20261220-V01-V14` (`continuous_sequential`, Japanese main-narrative volumes `V01`–`V14`, `confirmation_between_units: false`) is **completed** at `committed_high_water_mark: V14` (`terminal_boundary: V14`). Both `next_permitted_operation` and `next_candidate_operation` are **`NONE`** pending a separate owner-authorized synthesis or supplemental-component stage; the canonical transfer record is [V01–V14 Synthesis-Stage Handoff](audits/DUNGEON_MESHI_V01_V14_SYNTHESIS_STAGE_HANDOFF.md) (a transfer package, not a second entrypoint). Every volume was admitted strictly at its own sequential frontier (`2,874` admitted occurrences inspected across `14/14` volumes), while all fourteen independently scoped in-volume bonus narratives (`おまけ`, `72` occurrences) remain physically segregated and unadmitted under `CLOSED_AWAITING_COMPONENT_ADMISSION`.

## Start here

| Governing document | Responsibility |
| --- | --- |
| [Analytical method](DUNGEON_MESHI_ANALYTICAL_METHOD.md) | Japanese page inspection, sequential disclosure, material causality and visual narration |
| [Synthesis architecture](DUNGEON_MESHI_SYNTHESIS_ARCHITECTURE.md) | Cumulative state, independent source work, interpretation and acceptance |
| [Source register](DUNGEON_MESHI_SOURCE_REGISTER.md) | Byte-verified V01–V14 witness locks, spine maps, component segregation and capability verification |
| [State and evidence ledger](DUNGEON_MESHI_STATE_AND_EVIDENCE_LEDGER.md) | Ordered party, material and disclosure state with visual and Japanese evidence |
| [Claim and forecast ledger](DUNGEON_MESHI_CLAIM_AND_FORECAST_LEDGER.md) | Testable hypotheses, horizon-bound forecast adjudication and durable interpretation history |
| [V01–V14 synthesis-stage handoff](audits/DUNGEON_MESHI_V01_V14_SYNTHESIS_STAGE_HANDOFF.md) | Canonical stage-transfer record closing `DM-RUN-20261220-V01-V14` (`2,874` admitted occurrences, `25` claims, `38/38` forecasts closed) for future synthesis authorization |

## Second analytical run: Claude page audit

On 2026-12-21 Claude (Anthropic, Opus 5.6) checked all fourteen readings against every main-narrative page, as a second analytical run independent of `DM-RUN-20261220-V01-V14`. For V02–V14, two specialist passes per volume (ecology and material causality; character and Japanese expression) were checked on the page by a coordinating auditor. V01 is the exception: one auditor did that work, and no second auditor reviewed it (see the [V01 erratum](audits/DUNGEON_MESHI_V01_PAGE_AUDIT_ERRATUM.md)). Two further independent Claude reviewers then tested all 256 numbered findings against the pages, and the 37 that needed it were amended. All reviewers belong to the same model family, so this is not a cross-family review. The original readings and checkpoints are frozen and unchanged. Corrections are in one page-audit erratum per volume, linked beside each reading below, and are carried into both ledgers; claim changes are `DM-T199`–`DM-T218` in the [claim ledger](DUNGEON_MESHI_CLAIM_AND_FORECAST_LEDGER.md).

**Cite each volume's reading together with its erratum.** Events, names and recipes are mostly reliable. The parts that most often needed correction are values read from nutrition charts, the identity of figures drawn from behind, and the motives that characters state for their own actions.

## Accepted sequential readings and checkpoints

| Unit | Witness | Chapters and admitted occurrences | Canonical reading | Frozen checkpoint | Excluded in-volume bonus |
| --- | --- | --- | --- | --- | --- |
| `V01` | `DM-JP-V01-W01` | Chapters 1–7 (`第1話 水炊き` – `第7話 動く鎧 -2-`; `i0001`–`i0187`, `i0198`–`i0199`) | [V01 deep reading](readings/DUNGEON_MESHI_V01_DEEP_READING.md) ([supplementary audit & erratum](audits/DUNGEON_MESHI_V01_SUPPLEMENTARY_AUDIT.md); [page-audit erratum](audits/DUNGEON_MESHI_V01_PAGE_AUDIT_ERRATUM.md)) | [V01 checkpoint](checkpoints/DUNGEON_MESHI_V01_CHECKPOINT.md) | `i0188`–`i0197` (`おまけ モンスターよもやま話 -1-`) |
| `V02` | `DM-JP-V02-W01` | Chapters 8–14 (`第8話 キャベツ煮` – `第14話 水棲馬`; `i0001`–`i0185`, `i0194`–`i0199`) | [V02 deep reading](readings/DUNGEON_MESHI_V02_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V02_PAGE_AUDIT_ERRATUM.md)) | [V02 checkpoint](checkpoints/DUNGEON_MESHI_V02_CHECKPOINT.md) | `i0186`–`i0193` (`おまけ モンスターよもやま話 -2-`) |
| `V03` | `DM-JP-V03-W01` | Chapters 15–21 (`第15話 雑炊` – `第21話 大ガエル`; `i0001`–`i0191`, `i0194`–`i0199`) | [V03 deep reading](readings/DUNGEON_MESHI_V03_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V03_PAGE_AUDIT_ERRATUM.md)) | [V03 checkpoint](checkpoints/DUNGEON_MESHI_V03_CHECKPOINT.md) | `i0192`–`i0193` (`おまけ モンスターよもやま話 -3-`) |
| `V04` | `DM-JP-V04-W01` | Chapters 22–28 (`第22話 地上にて` – `第28話 炎竜 6`; `i0001`–`i0185`, `i0194`–`i0199`) | [V04 deep reading](readings/DUNGEON_MESHI_V04_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V04_PAGE_AUDIT_ERRATUM.md)) | [V04 checkpoint](checkpoints/DUNGEON_MESHI_V04_CHECKPOINT.md) | `i0186`–`i0193` (`おまけ モンスターよもやま話 -4-`) |
| `V05` | `DM-JP-V05-W01` | Chapters 29–35 (`第29話 炎竜《レッドドラゴン》7` – `第35話 掃除屋`; `i0001`–`i0197`, `i0202`–`i0207`) | [V05 deep reading](readings/DUNGEON_MESHI_V05_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V05_PAGE_AUDIT_ERRATUM.md)) | [V05 checkpoint](checkpoints/DUNGEON_MESHI_V05_CHECKPOINT.md) | `i0198`–`i0201` (`おまけ モンスターよもやま話 -5-`) |
| `V06` | `DM-JP-V06-W01` | Chapters 36–42 (`第36話 みりん干し` – `第42話 夢魔（ナイトメア）`; `i0001`–`i0203`, `i0210`–`i0215`) | [V06 deep reading](readings/DUNGEON_MESHI_V06_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V06_PAGE_AUDIT_ERRATUM.md)) | [V06 checkpoint](checkpoints/DUNGEON_MESHI_V06_CHECKPOINT.md) | `i0204`–`i0209` (`おまけ モンスターよもやま話 -6-`) |
| `V07` | `DM-JP-V07-W01` | Chapters 43–49 (`第43話 アイスゴーレム` – `第49話 グリフィンのスープ`; `i0001`–`i0213`, `i0218`–`i0223`) | [V07 deep reading](readings/DUNGEON_MESHI_V07_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V07_PAGE_AUDIT_ERRATUM.md)) | [V07 checkpoint](checkpoints/DUNGEON_MESHI_V07_CHECKPOINT.md) | `i0214`–`i0217` (`おまけ モンスターよもやま話 -7-`) |
| `V08` | `DM-JP-V08-W01` | Chapters 50–56 (`第50話 ダンプリング -1-` – `第56話 バイコーン`; `i0001`–`i0197`, `i0202`–`i0207`) | [V08 deep reading](readings/DUNGEON_MESHI_V08_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V08_PAGE_AUDIT_ERRATUM.md)) | [V08 checkpoint](checkpoints/DUNGEON_MESHI_V08_CHECKPOINT.md) | `i0198`–`i0201` (`おまけ モンスターよもやま話 -8-`) |
| `V09` | `DM-JP-V09-W01` | Chapters 57–62 (`第57話 兜煮` – `第62話 6日間`; `i0001`–`i0205`, `i0210`–`i0215`) | [V09 deep reading](readings/DUNGEON_MESHI_V09_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V09_PAGE_AUDIT_ERRATUM.md)) | [V09 checkpoint](checkpoints/DUNGEON_MESHI_V09_CHECKPOINT.md) | `i0206`–`i0209` (`おまけ モンスターよもやま話 -9-`) |
| `V10` | `DM-JP-V10-W01` | Chapters 63–69 (`第63話 コンフィ` – `第69話 シスル -2-`; `i0001`–`i0223`, `i0226`–`i0231`) | [V10 deep reading](readings/DUNGEON_MESHI_V10_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V10_PAGE_AUDIT_ERRATUM.md)) | [V10 checkpoint](checkpoints/DUNGEON_MESHI_V10_CHECKPOINT.md) | `i0224`–`i0225` (`おまけ モンスターよもやま話 -10-`) |
| `V11` | `DM-JP-V11-W01` | Chapters 70–76 (`第70話 シスル -3-` – `第76話 迷宮の主(あるじ) -2-`; `i0001`–`i0213`, `i0218`–`i0223`) | [V11 deep reading](readings/DUNGEON_MESHI_V11_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V11_PAGE_AUDIT_ERRATUM.md)) | [V11 checkpoint](checkpoints/DUNGEON_MESHI_V11_CHECKPOINT.md) | `i0214`–`i0217` (`おまけ モンスターよもやま話 -11-`) |
| `V12` | `DM-JP-V12-W01` | Chapters 77–85 (`第77話 迷宮 -1-` – `第85話 マルシル -4-`; `i0001`–`i0237`, `i0242`–`i0247`) | [V12 deep reading](readings/DUNGEON_MESHI_V12_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V12_PAGE_AUDIT_ERRATUM.md)) | [V12 checkpoint](checkpoints/DUNGEON_MESHI_V12_CHECKPOINT.md) | `i0238`–`i0241` (`おまけ モンスターよもやま話 -12-`) |
| `V13` | `DM-JP-V13-W01` | Chapters 86–91 (`第86話 翼獅子 -1-` – `第91話 翼獅子 -6-`; `i0001`–`i0175`, `i0178`–`i0183`) | [V13 deep reading](readings/DUNGEON_MESHI_V13_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V13_PAGE_AUDIT_ERRATUM.md)) | [V13 checkpoint](checkpoints/DUNGEON_MESHI_V13_CHECKPOINT.md) | `i0176`–`i0177` (`おまけ モンスターよもやま話 -13-`) |
| `V14` | `DM-JP-V14-W01` | Chapters 92–97 (`第92話 島` – `最終話 ダンジョン飯`; `i0001`–`i0181`, `i0192`–`i0199`) | [V14 deep reading](readings/DUNGEON_MESHI_V14_DEEP_READING.md) ([page-audit erratum](audits/DUNGEON_MESHI_V14_PAGE_AUDIT_ERRATUM.md)) | [V14 checkpoint](checkpoints/DUNGEON_MESHI_V14_CHECKPOINT.md) | `i0182`–`i0191` (`おまけ モンスターよもやま話 -14-`) |

All fourteen Japanese KADOKAWA Harta Comix EPUB witnesses (`DM-JP-V01-W01` through `DM-JP-V14-W01`, 2,946 spine image occurrences at `1440x2048` right-to-left layout) passed fresh SHA-256, ZIP CRC, container and deterministic spine-mapping checks before gate opening, without exposing future narrative pages or later-volume tables of contents to analytical contexts. Independent foundation review verified all sixteen initiation duties across the existing method, architecture, source register and paired ledgers; no structural rebuild or extra ledger was needed.

## Realized execution profile and multi-agent configuration

- **Runtime and inspection lanes:** Google Antigravity on an owner-controlled Windows workstation (`NVIDIA GeForce RTX 3080 Ti` verified via `nvidia-smi` and `ffmpeg -hwaccel cuda`). `STILL_IMAGE` and Japanese `TEXT` reading are `VERIFIED` directly on native `1440x2048` single pages and full-height `2880x2048` right-to-left spread composites, including fine colophon print and furigana (`めし`). Single pages use bit-exact raw ZIP stream extraction (zero generation loss); right-to-left facing spreads use in-process chroma-4:4:4 (`subsampling=0`, `q=95`) RGB stitching after empirical probe comparison against `ffmpeg` CUDA `hstack` to preserve furigana crispness and eliminate per-pair process overhead.
- **Standing multi-agent roles and verified cross-family model allocation from `V02` onward ([topology §4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)):** Every volume uses genuinely separate, read-only native subagent execution contexts restricted by technically enforced frontier staging (only the current volume’s admitted pages exist in the active staged frontier; unadmitted in-volume bonus ranges are quarantined outside the narrative directories, and subagents hold no shell or write tools). Rationale: principal and independent critical reviewer run on different model families so analytical and perceptual errors are less correlated; Gemini Carbon is assigned to review and perception-heavy Japanese/visual work for its verification behavior. Every subagent contribution records its verbatim self-reported runtime `<system>` identity sentence and `EFFORT LEVEL` alongside host transcript verification.
  1. **Principal analyst and integrator (`Gemini Neon, Extra High` — fixed across the run):** inspects 100% of required admitted pages in occurrence order at full resolution, freezes prospective state before resolving pages, integrates all independent findings, and owns the atomic unit transaction.
  2. **Ecology and material-causality specialist (`Gemini Neon, High`; `Gemini Neon, Extra High` on 4-context evidence-dense volumes):** independently inspects represented dungeon ecology, harvesting and cooking mechanics, resource/route constraints, party labor, diagrams, and character claim-versus-demonstration gaps.
  3. **Character, party and Japanese-expression specialist (`Gemini Carbon, High`):** added on character- and dialogue-dense volumes to recover directed relationships, group decision-making, low-salience everyday habits/preferences, secondary characters, Japanese pronouns/address/register, ruby and graphic SFX.
  4. **Independent critical reviewer (`Gemini Carbon, High`):** directly inspects diagnostic pages (including pre-draft and independently chosen out-of-list pages), challenges causal steps, locators, Japanese glosses, speaker attribution, knowledge horizons and lost character evidence, and checks named-subject referential clarity.
  5. **Non-narrative technical work only (`Gemini Helium, High`) and chapter/unit boundary judgment (`Gemini Neon, High`):** Helium is confined strictly to deterministic non-narrative technical utilities (hashing, integrity checks, spine maps, OCR indexing, validator/git preflight) and is never used for analytical or review roles; chapter/unit boundary resolution uses `Gemini Neon (High)`. If usage limits occur, only the ecology specialist lowers first to `Gemini Neon (High)`; principal and reviewer are never downgraded without owner approval.

The analysis traces how a group’s supply, route and care decisions interact with the rules it observes in the dungeon under the [initiation gate](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md) and [continuation policy](../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md). Anime, translations, guidebooks, artbooks, spin-offs and in-volume bonus narrative require separate scope decisions.

Resume from this map and its governing documents. The project-local [series descriptor](.repository/series-registry.json) supplies routing metadata for repository housekeeping. Admitted source files and evidence derivatives stay in the source or working plane.
