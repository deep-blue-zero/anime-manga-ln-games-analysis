---
title: "Chainsaw Man — Current State and Corpus Map"
artifact_id: CM_CURRENT_STATE
artifact_type: current_state_and_corpus_map
version: "2.6"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "Accepted INITIAL foundation, byte-verified V01–V24 inventory, active CM-RUN-20261226-V01-V24 sequential corpus through closed V10 (immediate early CM_CP04 triggered unanimously at V10), baseline CM_CP01 (V01–V04), completed early longitudinal checkpoint CM_CP02 (V05–V06, quarter-corpus V01–V06 reconciliation), and completed early longitudinal checkpoint CM_CP03 (V07–V09, cumulative V01–V09 reconciliation, with CP03 errata author checks resolved)"
source_boundary: "Japanese main manga V01–V10 admitted and closed (CM-JP-V01 / CM-WV-0001 through CM-JP-V10 / CM-WV-0010; 413,443,055 B; 1,982/1,982 admitted occurrences inspected across 2,008 spine occurrences, 1,755 main-narrative occurrences / 1,754 story pages; 66 true spreads; V01–V04 reconciled at CM_CP01; V05–V06 & quarter-corpus V01–V06 reconciled at early CM_CP02; V07–V09 & cumulative V01–V09 reconciled at early CM_CP03; 26 publisher ads excluded: i0192–i0193 in V01–V04, i0200–i0201 in V05, i0192–i0194 in V06, i0200–i0202 in V07, i0192–i0194 in V08–V09, i0192–i0195 in V10); V11–V24 byte-verified, authorized, unadmitted"
created: 2026-11-07
last_updated: 2026-12-26
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: CM_ANALYTICAL_METHOD.md
  synthesis_architecture: CM_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - SOURCE_AND_PAGE_REGISTER.md
    - STATE_KNOWLEDGE_AND_RELATIONSHIP_LEDGER.md
    - VISUAL_LANGUAGE_AND_RECURRENCE_REGISTER.md
    - EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md
    - CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: V11
sequential_execution:
  run_id: CM-RUN-20261226-V01-V24
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V24
  committed_high_water_mark: V10
  next_candidate_operation: V11
  confirmation_between_units: false
  run_state: active
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# Chainsaw Man current entrypoint

**Chainsaw Man / チェンソーマン**, credited in verified EPUB metadata to **藤本タツキ**, has the canonical root `series/chainsaw-man/`. This is the single current authority router. The INITIAL foundation passed C0 review (`CM-GR-0001`) and C1 witness, capability, and run-authorization verification (`CM-GR-0002`), and Volumes 01–10 (`CM-JP-V01` / `CM-WV-0001` through `CM-JP-V10` / `CM-WV-0010`) are canonically closed (`CM-TX-0001`–`0010`).

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Owner-authorized run `CM-RUN-20261226-V01-V24` (`continuous_sequential`, `V01`–`V24`, `confirmation_between_units: false`) is **active** with `committed_high_water_mark: V10` (`10/24` volumes closed, Ch. 1–88, `413,443,055` B, `1,982/1,982` admitted occurrences across `2,008` full-spine occurrences, `26/26` excluded ads, `1,755` main-narrative occurrences / `1,754` story pages, `66` true spreads, `CM-V-0014.v8` `66/77` [`85.7%`] in-narrative / `73/85` [`85.9%`] or `73/86` [`84.9%`] total, `CM-V-0002.v8`, `CM-R-0001`–`0110`, `10` monographs `QUALIFIED_PENDING` [`NOT_YET_AUTHORED`], `CM-MC-0001`–`0013` with `C10 = NOT_ASSESSED`). Baseline checkpoint `CM_CP01` (`V01`–`V04`), early quarter-corpus checkpoint `CM_CP02` (`V05`–`V06` / `V01`–`V06`), and immediate early longitudinal checkpoint **`CM_CP03` (`V07`–`V09`, reconciling cumulative `V01`–`V09`, with all four `OPEN` CP03 errata author checks resolved)** are completed and reconciled (`CLOSED`). Unanimous cross-lane `CM_CP03` §9.2 trigger review (`TRIGGER_EARLY_CM_CP04_AT_V10`, `4/4` criteria tripped) requires executing immediate early longitudinal checkpoint **`CM_CP04` (`V10` tranche, reconciling cumulative `V01`–`V10`)** before staging or opening next permitted volume operation **`V11`** (`CM-JP-V11` / `CM-WV-0011`).

## Sources and actual reconnaissance

Fresh container reconnaissance on 2026-12-26 independently verified all **24 Japanese main-manga EPUBs (`CM-WV-0001`–`CM-WV-0024`, V01–V24)**, creator `藤本タツキ`, publisher `集英社`, language `ja`, `page-progression-direction: rtl`, totaling `1,549,479,064` bytes and `4,714` spine image occurrences (`0` non-spine manifest images; `100%` clean ZIP CRC; deterministic `v1.0` spine-to-image maps). Single-page pixel geometry is `764x1200` for `V01`–`V12` and `1304x2048` for `V13`–`V24`, with standalone cover `i0001` and RTL facing pairs `(i_even = page-spread-right, i_odd = page-spread-left)`. No anime, film, serialization variant, translation, spin-off, or other Fujimoto work is admitted. The V01–V24 inventory boundary carries no implication of story-part division, arc structure, or official series termination.

`CM-SG-001` (byte and spine-map binding) is resolved at C1 (`SOURCE_AND_PAGE_REGISTER.md`). Per-volume chapter boundaries, true visual double-page spreads, in-volume bonus/omake classification, and page-by-page readability (`CM-SG-002`) remain strictly frontier-bound and are verified visually one volume at a time as each unit is admitted. Pre-lock visual inspection was confined exclusively to `CM-WV-0001` non-narrative bibliographic apparatus (`i0001`, `i0194`–`i0196`, `i0198`–`i0199`).

## First-read route and existing corpus

Read the [method](CM_ANALYTICAL_METHOD.md) and [architecture](CM_SYNTHESIS_ARCHITECTURE.md) fully before using the state surfaces:

| Initialized surface | Responsibility |
|---|---|
| [Source/page register](SOURCE_AND_PAGE_REGISTER.md) | Exact witness and image-order coverage, component exclusions and source gaps |
| [State/knowledge/relationship ledger](STATE_KNOWLEDGE_AND_RELATIONSHIP_LEDGER.md) | Time-indexed subject states, causal decisions, information and directed ties |
| [Visual/language/recurrence register](VISUAL_LANGUAGE_AND_RECURRENCE_REGISTER.md) | Page grammar, Japanese/graphic voice and cautiously supported formal recurrence |
| [Evidence/claim/counterreading ledger](EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md) | Retrievable evidence, serious competing interpretations and preserved revisions |
| [Checkpoint/model-coverage register](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md) | Atomic closeout, role gaps, frozen boundaries, model coverage, independent tests and handoff |

There are no existing future studies or historical generations. The architecture protects uncertain identity/knowledge and state changes if encountered, ordinary-life evidence and full causal/visual arguments; it asserts no unread plot feature.

## Accepted sequential readings and checkpoints

| Unit | Witness | Chapters and admitted occurrences | Canonical reading | Transaction / Checkpoint | Excluded occurrences |
|---|---|---|---|---|---|
| `V01` | `CM-WV-0001` | Ch. 1–7 (`犬とチェンソー` – `ニャーコの行方`; `197/197` admitted occurrences inspected, incl. post-freeze `i0191` omake & `i0197` jacket flaps) | [V01 deep reading](readings/CM_JP_V01_READING.md) | `CM-TX-0001` (checkpoint `CM_CP01` scheduled at or before `V04`) | `i0192`–`i0193` (unrelated March 2019 Jump Comics ads) |
| `V02` | `CM-WV-0002` | Ch. 8–16 (`チェンソー VS コウモリ` – `はじめての味(あじ)`; `197/197` admitted occurrences inspected, incl. post-freeze `i0188`–`i0191` bonus & `i0197` jacket flaps) | [V02 deep reading](readings/CM_JP_V02_READING.md) | `CM-TX-0002` (checkpoint `CM_CP01` stays on schedule at `V04`) | `i0192`–`i0193` (unrelated May 2019 Jump Comics ads) |
| `V03` | `CM-WV-0003` | Ch. 17–25 (「デンジを殺(ころ)せ」 (“Kill Denji”) – 「ゴースト・ヘビ・チェンソー」 (“Ghost, Snake, Chainsaw”); `197/197` admitted occurrences inspected, incl. post-freeze `i0186`–`i0191` bonus & `i0197` jacket flaps) | [V03 deep reading](readings/CM_JP_V03_READING.md) | `CM-TX-0003` (checkpoint `CM_CP01` stays on schedule at `V04`; Himeno death & Division 4 ambush flagged) | `i0192`–`i0193` (unrelated August 2019 Jump Comics ads) |
| `V04` | `CM-WV-0004` | Ch. 26–34 (「銃(じゅう)は強(つよ)し」 (“The Gun Is Mightier”) – 「全(ぜん)員(いん)集(しゅう)合(ごう)」 (“All Together”); `197/197` admitted occurrences inspected, incl. post-freeze `i0190`–`i0191` bonus & `i0197` jacket flaps) | [V04 deep reading](readings/CM_JP_V04_READING.md) | `CM-TX-0004` (reconciled in `CM_CP01` below) | `i0192`–`i0193` (unrelated October 2019 Jump Comics ads) |
| `CM_CP01` (`V01`–`V04`) | `CM-WV-0001`–`0004` | Ch. 1–34 (`788/788` admitted occurrences inspected; `697` main-narrative occurrences / `696` story pages; `18`-page direct `STILL_IMAGE` audit) | [CP01 longitudinal checkpoint (`V01`–`V04`)](checkpoints/CM_CP01.md) | `CM-CP-01` / `CM-INT-H009` (`CM-DEP-0001`–`0010`, `CM-RG-0001`–`0018`, `CM-MC-0001`–`0007`; `C3`/`C4`/`C5` → `IN_PROGRESS`; next `V05`, next scheduled checkpoint `CM_CP02` at or before `V08`) | `i0192`–`i0193` across `V01`–`V04` (`8/8` Jump Comics ads) |
| `V05` | `CM-WV-0005` | Ch. 35–43 (「未(み)成(せい)年(ねん)」 (“Minor”) – 「ジェーンは教(きょう)会(かい)で眠(ねむ)った」 (“Jane Slept in the Church”); `205/205` admitted occurrences inspected, incl. post-freeze `i0196`–`i0199` & `i0205` jacket flaps; `180` story pp.) | [V05 deep reading](readings/CM_JP_V05_READING.md) | `CM-TX-0005` (`CM-V-0002.v5`, `CM-V-0014.v3`, `877`/`876` cumulative denominators; `CM_CP02` `STAY_ON_SCHEDULE` at `V08` with mandatory `EARLY_TRIGGER_WATCH` at `V06`) | `i0200`–`i0201` (unrelated January 2020 Jump Comics ads) |
| `V06` | `CM-WV-0006` | Ch. 44–52 (「バン バン バン」 (“Bang Bang Bang”) – 「失(しつ)恋(れん)・花(はな)・チェンソー」 (“Heartbreak, Flowers, Chainsaw”); `196/196` admitted occurrences inspected, incl. post-freeze `i0190` & `i0197` jacket flaps; `175` story pp.) | [V06 deep reading](readings/CM_JP_V06_READING.md) | `CM-TX-0006` (`CM-V-0002.v6`, `CM-V-0014.v4`, `1,052`/`1,051` cumulative denominators; reconciled in `CM_CP02` below) | `i0192`–`i0194` (unrelated March 2020 Jump Comics catalog & WSJ/Jump+ ads) |
| `CM_CP02` (`V05`–`V06`, `V01`–`V06` Quarter-Corpus) | `CM-WV-0005`–`0006` (reconciling `CM-WV-0001`–`0006`) | Ch. 35–52 / cumulative Ch. 1–52 (`1,189/1,189` admitted occ.; `1,052` main-narrative occ. / `1,051` story pp.; `33`-page direct `STILL_IMAGE` audit + `3` `2x` crops) | [CP02 longitudinal checkpoint (`V05`–`V06` / `V01`–`V06`)](checkpoints/CM_CP02.md) | `CM-CP-02` / `CM-INT-H012` (`CM-R-0060`, `CM-DEP-0001`–`0016`, `CM-RG-0001`–`0022` [`6` monographs `QUALIFIED_PENDING`], `CM-MC-0001`–`0010`; next **`V07`**, next scheduled checkpoint `CM_CP03` at or before `V10`) | `13/13` ads across `V01`–`V06` (`i0192`–`i0193` `V01`–`V04`, `i0200`–`i0201` `V05`, `i0192`–`i0194` `V06`) |
| `V07` | `CM-WV-0007` | Ch. 53–61 (「夢(ゆめ)の中(なか)」 (“In a Dream”) – 「クァンシと魔(ま)人(じん)達(たち)四(よん)十(じゅう)九(きゅう)人(にん)斬(ぎ)り」 (“Quanxi and the Fiends' 49-Person Slaying”) / 「ニュースリポーター」 (“News Reporter”); `204/204` admitted occurrences inspected, incl. post-freeze `i0196`–`i0199` & `i0205` jacket flaps; `180` story pp.) | [V07 deep reading](readings/CM_JP_V07_READING.md) | `CM-TX-0007` (`CM-V-0002.v6` + paratextual rider, `CM-V-0014.v5` `49/51` / `55/57`, `1,232`/`1,231` cumulative denominators; `CM_CP03` `STAY_ON_SCHEDULE` `<= V10` with active `EARLY_TRIGGER_WATCH` on `V08`–`V09`) | `i0200`–`i0202` (unrelated June 2020 *Mashle 1*, Jump Comics catalog & WSJ/Jump+ ads) |
| `V08` | `CM-WV-0008` | Ch. 62–70 (「ちょうめちゃくちゃ」 (“Super Messy”) – 「摘(つ)む」 (“Pluck / Pick”); `196/196` admitted occurrences inspected, incl. post-freeze `i0188`–`i0191` & `i0197` jacket flaps; `173` story pp.) | [V08 deep reading](readings/CM_JP_V08_READING.md) | `CM-TX-0008` (`CM-V-0002.v7` confirming panel-band refinement, `CM-V-0014.v6` `57/59` / `64/66`, `1,405`/`1,404` cumulative denominators; `CM_CP03` `STAY_ON_SCHEDULE` `<= V10` with `EARLY_TRIGGER_WATCH` escalated to `HIGH_ALERT` on `V09`) | `i0192`–`i0194` (unrelated August 2020 Jump Comics catalog & WSJ/Jump+ ads) |
| `V09` | `CM-WV-0009` | Ch. 71–79 (「お風(ふ)呂(ろ)」 (“Bath”) – 「キャッチボール」 (“Catch”); `196/196` admitted occurrences inspected [out of `199` spine occurrences], incl. post-freeze `i0197` jacket flaps; `176` story pp.; `14` true spreads) | [V09 deep reading](readings/CM_JP_V09_READING.md) | `CM-TX-0009` (`CM-R-0084` overturning `CM-R-0061` via `1997年` (“1997”), `CM-V-0002.v7` confirmed `8/8` + Ch. 77–79 white-margin proof, `CM-V-0014.v7` `65/68` / `72/75`, `1,581`/`1,580` cumulative denominators; reconciled in `CM_CP03` below) | `i0192`–`i0194` (unrelated November 2020 Jump Comics catalog & WSJ/Jump+ ads) |
| `CM_CP03` (`V07`–`V09`, Cumulative `V01`–`V09`) | `CM-WV-0007`–`0009` (reconciling `CM-WV-0001`–`0009`) | Ch. 53–79 / cumulative Ch. 1–79 (`371,059,973` B; `1,785/1,785` admitted occ. across `1,807` spine occ.; `1,581` main-narrative occ. / `1,580` story pp.; `52` true spreads; `75`-page direct `STILL_IMAGE` audit + `9` `2×` crops) | [CP03 longitudinal checkpoint (`V07`–`V09` / `V01`–`V09`)](checkpoints/CM_CP03.md) | `CM-CP-03` / `CM-INT-H017` (`CM-R-0095` [`CM-V-0002.v8`], `CM-R-0096` [`~1984` calibration & Makima `V02`/`V07` suppression audit], `CM-ST-H015`, `CM-SD-0042`, `CM-DEP-0001`–`0022`, `CM-RG-0001`–`0025` [`10` monographs `QUALIFIED_PENDING`, `NOT_YET_AUTHORED`], `CM-MC-0001`–`0013` [`C10 = NOT_ASSESSED`]; next **`V10`**, next scheduled checkpoint `CM_CP04` at or before `V13` with §9.2 `EARLY_TRIGGER_WATCH` on `V10`–`V12`) | `22/22` ads across `V01`–`V09` (`0` literary reads) |
| `V10` | `CM-WV-0010` | Ch. 80–88 (`犬(いぬ)の気(き)持(も)ち` (“A Dog's Feelings”) – `スターチェンソー` (“Star Chainsaw”); `197/197` admitted occurrences inspected [out of `201` spine occurrences], incl. post-freeze `i0190, i0191, i0199` [`0` omake strips]; `174` story pp.; `14` true spreads) | [V10 deep reading](readings/CM_JP_V10_READING.md) | `CM-TX-0010` (`CM-R-0097`–`0110` [preserving `CM-C-0044.v1` unbumped], `CM-V-0002.v8` confirmed `0/174`, `CM-V-0014.v8` rupture `66/77` / `73/85` or `73/86`, `1,755`/`1,754` cumulative denominators; unanimous **`TRIGGER_EARLY_CM_CP04_AT_V10`** [`4/4` §9.2 criteria] prior to `V11`) | `i0192`–`i0195` (unrelated January 2021 Jump Comics catalog & subscription ads) |

Read V01 with its [receipt errata](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md#errata-to-the-c0c1-gates-and-cm-tx-0001-2026-12-26) and [claim revisions](EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md#claim-revisions-cm-r-0001cm-r-0003-2026-12-26). The reading keeps its original wording. Read V02–V04 and `CM_CP01` with the [CP01 errata](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md#errata-to-cm-cp-01-and-the-v02v04-records-2026-12-26). Those texts are also unchanged. Read V05–V06 and `CM_CP02` (plus carried-forward references in V07–V08) with the [CP02 errata](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md#errata-to-cm-cp-02-and-the-v05v06-records-2026-12-26) and with claim revisions [`CM-R-0060`](EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md#longitudinal-checkpoint-cm_cp02-v05v06-quarter-corpus-v01v06-direct-audit-reconciliation-cm-r-0060) and [`CM-R-0061`](EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md#post-merge-cp01-errata-resolution-cm-r-0061--cm-c-0030v3-2026-12-26). They keep their original wording. `CM-R-0084` and `CM-R-0096` later replaced the dating in `CM-R-0061`. Read V07–V09 and `CM_CP03` with the [CP03 errata](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md#errata-to-cm-cp-03-and-the-v07v09-records-2026-12-26). The CP02 errata also qualify the freeze timing and contamination receipts of V07–V08. For black outer margins, use [`CM-R-0095`](EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md#longitudinal-checkpoint-cm_cp03-v07v09-cumulative-v01v09-direct-audit-reconciliations-cm-r-0095cm-r-0096) in place of V09 reading §8.1.

The [standing source-reading configuration](CM_SYNTHESIS_ARCHITECTURE.md#independent-source-reading) applies at the first separately authorized unit. The `CM-TX` transaction retains the contribution evidence and its disposition.

## Realized execution profile and multi-agent configuration

- **Runtime and inspection lanes:** Owner-controlled Windows workstation (`NVIDIA GeForce RTX 3080 Ti`, `ffmpeg -hwaccel cuda` verified; bit-exact ZIP stream extraction for single pages, chroma-4:4:4 RGB RTL facing-spread composites, and `2x` Lanczos lossless PNG diagnostic crops linked to original `(x0, y0, x1, y1)` page coordinates for dense `764x1200` lettering and furigana in `V01`–`V12`). `STILL_IMAGE` visual inspection and Japanese `TEXT` legibility are `VERIFIED` across four isolated read-only subagent contexts (`cm_source_custodian`, `cm_principal_reader`, `cm_specialist_analyst`, `cm_critical_reviewer`) requested at `Gemini Neon (XHigh)` (`EFFORT LEVEL: 1.00` observed in subagent runtime preamble; internal model ID not exposed to subagent contexts).
- **Standing orchestrator and reading topology ([topology §4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)):** Orchestration and serialized repository integration run under Gemini Orchestrator mode (`Carbon High` planner/orchestrator with `Neon XHigh` isolated native subagents). Every volume uses a fresh `Neon XHigh` Principal Reader (100% admitted-page visual inspection and cross-agent reconciliation), 2–3 independent `Neon XHigh` source-facing Specialists (Character/State/Ordinary-Life/Relationships; Visual Form/Page Grammar/Spreads/Rendering; Japanese Language/Graphic Voice & Institutional/Ethical Mechanics), and a distinct 2-turn `Neon XHigh` Independent Critical Reviewer (pre-draft diagnostic/out-of-list page inspection plus adversarial challenge). Longitudinal reconciliation checkpoints (`checkpoints/CM_CPnn.md`) run at most every 4 completed volumes (shortened on material disclosure, contested identity, or claim-revision triggers) in a fresh `Neon XHigh` Checkpoint/Reconciliation Analyst context.
- **Active boundaries and prose standard:** Apply handoff contract §15 (English exposition, impersonal third-person academic voice, verified Japanese quotations followed immediately by parenthetical English translations, and source-verified §15.2 Japanese name script, kana reading, and labeled transliteration/attested spelling). No adaptation acting, motion, or sound enters this lane. Resume always from complete committed files and the last accepted `CM-TX` transaction. Primary pages and private receipts remain in the evidence/working plane; Git holds analytical prose and public-safe routes. The [local descriptor](.repository/series-registry.json) identifies the root; housekeeping owns global routing.
