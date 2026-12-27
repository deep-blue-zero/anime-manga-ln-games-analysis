---
title: "Overlord — Current state and corpus map"
artifact_id: OVL_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: overlord
version: "1.19"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: OVL-INITIAL
authority_scope: "Accepted INITIAL foundation, C1-verified V01–V16 witness inventory, and active continuous_sequential run OVL-RUN-20261226-V01-V16 (V01, CP01, V02, V03, CP02, V04, V05, V06, CP03, V07, V08, V09, CP04, and V10 closed; V11 authorized next)"
source_boundary: "Japanese KADOKAWA Overlord collected prose V01–V16 (OVL-JP-V01-W01 through OVL-JP-V16-W01) C1 byte-verified; 10/16 volumes closed (V01 + CP01, V02, V03 + CP02, V04, V05, V06 + CP03, V07, V08, V09 + CP04, V10); V11 authorized next"
canonical_home: series/overlord/CURRENT_STATE_AND_CORPUS_MAP.md
created: 2026-11-15
last_updated: 2026-12-27
do_not_use_as_literary_evidence: true
recommended_reasoning_class: BOUNDED_STANDARD
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: OVL_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: OVL_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - OVL_SOURCE_REGISTER.md
    - OVL_COMMAND_AND_WORLD_LEDGER.md
    - OVL_DISCLOSURE_AND_CLAIM_LEDGER.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: V11
sequential_execution:
  run_id: OVL-RUN-20261226-V01-V16
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V16
  committed_high_water_mark: V10
  next_candidate_operation: V11
  confirmation_between_units: false
  run_state: active
supplemental_execution:
  current_state: CLOSED_AWAITING_COMPONENT_ADMISSION
  other_narrative_admission: NOT_AUTHORIZED
execution_profile:
  product_surface: "Antigravity Orchestrator with isolated native subagents"
  tool_runtime_location: "Owner-controlled Windows workstation"
  observation_date: 2026-12-26
  inspection_lanes: [TEXT, STILL_IMAGE]
  filesystem_read: VERIFIED
  image_inspection: VERIFIED
  role_configuration_status: VERIFIED_ACTIVE
---

# Overlord — Current state and corpus map

Canonical root and continuing branch: `series/overlord`. **オーバーロード** is the Japanese collected light-novel series by 丸山くがね, with illustrations by so-bin. This route covers sixteen C1-verified Japanese KADOKAWA collected prose witnesses (`OVL-JP-V01-W01` through `OVL-JP-V16-W01`). The original web novel, translations/alternate editions, anime, manga, games, audio dramas, side novels, supplemental fiction not separately admitted, marketing, fan lore and external power-scaling are explicitly excluded.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Prior to activation, the sequential analysis lock remained closed until independent C0 foundation review (`OVL-GR-0001`) and C1 witness, component, locator and lane-capability verification (`OVL-GR-0002`) completed on 2026-12-26. Owner-authorized run **`OVL-RUN-20261226-V01-V16`** (`mode: continuous_sequential`, `unit_type: volume`, `authorized_start: V01`, `terminal_boundary: V16`, `confirmation_between_units: false`) is **active** with `committed_high_water_mark: V10` (`10/16` volumes closed, `42,482` cumulative narrative `<p>`: `V01` + `OVL_CP01` & `OVL-REV-0003`, `V02` under `OVL-TX-0002`, `V03` under `OVL-TX-0003`, `OVL_CP02` with `OVL-REV-0006` & `OVL-REV-0007`, `V04` under `OVL-TX-0004` with `OVL-REV-0008`, `V05` under `OVL-TX-0005` with `OVL-REV-0009`, `V06` under `OVL-TX-0006` with `OVL-REV-0010`, `OVL_CP03` with `OVL-REV-0011` & post-`CP03` integration errata `OVL-REV-0012`, `V07` under `OVL-TX-0007` with `OVL-REV-0013` [pre-merge `0012` in frozen headers], `V08` under `OVL-TX-0008` with `OVL-REV-0014` [pre-merge `0013` in frozen headers] & witness-verification errata `OVL-REV-0015`, `V09` under `OVL-TX-0009` with `OVL-REV-0016` plus `OVL_CP04` with `OVL-REV-0017` and `2026-12-27` `V07`–`V09` integration-review errata, and `V10` under `OVL-TX-0010` with `OVL-REV-0018`; `18` open cross-volume prospective tests `OVL-F025`, `F038`–`F039`, `F044`–`F046`, `F050`–`F053`, `F057`–`F060`, `F064`–`F067` after closing `OVL-F024`/`F037`/`F043` [`PARTIAL_CORRESPONDENCE`] at final horizon and `OVL-F061`–`F062` [`TEXT_CORRESPONDENCE_STRONG`] & `OVL-F063` [`PARTIAL_CORRESPONDENCE`] within `V10` [`49 / 67` closed; prior `OVL-F036` and `OVL-F018` read `PARTIAL_CORRESPONDENCE` per `2026-12-27` errata]; `24` cumulative §5.5.1 `QUALIFIED_PENDING`, `0` monographs authored), and `next_permitted_operation` / `next_candidate_operation`: **`V11`** (`OVL-JP-V11-W01`, unlocked upon `V10` / `OVL-REV-0018` closeout under retained `OVL-INITIAL`). Supplemental narrative admission remains closed (`CLOSED_AWAITING_COMPONENT_ADMISSION`; `other_narrative_admission: NOT_AUTHORIZED`). No extension beyond `V16`, no character monograph authorship, no full-series synthesis, no global capability grade and no PACTRIH score are authorized under this run. Owner authorization provenance: direct owner session assignment ("Gemini Orchestrator assignment — Overlord (オーバーロード)", section "Mission and owner authorization", delivered 2026-12-26 at session initiation outside repository-tracked files), explicitly authorizing independent foundation/gate verification, opening `SEQUENTIAL_ANALYSIS_LOCK` upon gate satisfaction, and `continuous_sequential` execution of Japanese collected light novels `V01`–`V16` without inter-unit confirmation.

The opening publisher premise gives the design one question: which expectations carried out of a game still explain what happens once Momonga is in an unfamiliar world? Across the supplied length, keep an account of orders, decisions and effects beside the knowledge available to the people interpreting them. Upper/lower pairs (`V05`/`V06`, `V12`/`V13`, `V15`/`V16`) are preserved as separate atomic volume witnesses with independent entering/exit freezes and closeout; no lower-part reading opens before its upper part closes.

## Governing route and longitudinal stores

Read the [governing method](OVL_ANALYTICAL_METHOD.md) and [synthesis architecture](OVL_SYNTHESIS_ARCHITECTURE.md) in full before changing project state.

| Current document | Responsibility |
| --- | --- |
| [Governing method](OVL_ANALYTICAL_METHOD.md) | Source-facing inspection, §15 writing/quotation/voice/name evidence, qualitative ethical evidence and evidence judgment |
| [Synthesis architecture](OVL_SYNTHESIS_ARCHITECTURE.md) | Cumulative retrieval, canonical paths, 5-agent reading topology, reconciliation cadence, §5.5.1 monograph qualification and acceptance |
| [Source register](OVL_SOURCE_REGISTER.md) | C1-verified exact-byte witness bindings (`V01`–`V16`), deterministic locator contract, component classifications and exclusions |
| [Command and world ledger](OVL_COMMAND_AND_WORLD_LEDGER.md) | Carry forward who can order, act or refuse; track rules/capacities (`OVL-RC-`), delegated chains (`OVL-CMD-`), institutions (`OVL-INST-`), characters/name evidence/ethical conduct (`OVL-CHR-`), directed ties (`OVL-REL-`) and §5.5.1 qualification (`OVL-MQ-`) |
| [Disclosure and claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) | Track viewpoint-specific knowledge (`OVL-DK-`), material claims (`OVL-CLM-`), prospective tests (`OVL-F`) and dated claim revisions (`OVL-REV-`) |

## Activation receipts, checkpoint cadence, roles and stop conditions

- **Independent C0 Foundation Review (`OVL-GR-0001`, 2026-12-26):** Audited the governing pair, day-one ledgers, `.repository/series-registry.json` and Initiation Policy §15 / Topology §4.1 / Handoff Contract §15 (`v1.6`) compliance in an independent read-only context (`CONDITIONAL_PASS_WITH_TARGETED_AMENDMENTS`); all five targeted amendments were integrated before opening the lock.
- **C1 Witness and Capability Verification (`OVL-GR-0002`, 2026-12-26):** Freshly recomputed exact bytes, SHA-256 digests, ZIP CRC integrity (`16/16`), OPF metadata and KADOKAWA colophons across `OVL-JP-V01-W01`–`OVL-JP-V16-W01`; mapped all `38` spine members and round-trip verified all `3,999` paragraphs of `OVL-JP-V01-W01`; screened quarantined back matter (`S35` cleared as V01 closing endpiece illustration; `S38` excluded as retailer watermark); and verified `TEXT` (`S37`, `S05`, `S34`) and `STILL_IMAGE` (`S04`, `S06`, `S35`, `S38`) inspection across two independent read-only subagent contexts.
- **Standing orchestrator and multi-agent configuration ([topology §4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)):** Gemini Orchestrator mode (`Carbon High` planner/orchestrator with isolated native `Gemini Neon (XHigh)` subagents; `EFFORT LEVEL: 1.00` observed in subagent runtime preambles; unexposed backend model IDs not inferred). Every volume uses a full-volume `Neon XHigh` Principal Analyst/Integrator, **three genuinely independent `Neon XHigh` Specialists** (1: testable world mechanics & confounders; 2: institutional change, command transmission & affected perspectives; 3: Japanese focalization, character, directed relationships & written voice), and a **distinct `Neon XHigh` Independent Critical Reviewer** (pre-draft source inspection plus adversarial review). No unit type qualifies for the reduced topology. The orchestrator maintains a single authoritative write stream to shared registers and canonical files.
- **Longitudinal checkpoint cadence:** A fresh `Neon XHigh` Checkpoint Analyst performs full longitudinal reconciliation (`checkpoints/OVL_CPnn_<SCOPE>_RECONCILIATION.md`) **after `V01`** (`OVL_CP01`), at the first evidenced major institutional or rules shift, after each source-earned completed multi-volume arc (including upper/lower pair closures `V06`, `V13`, `V16`), at a **hard maximum interval of four accepted volumes**, and at the terminal `V01`–`V16` synthesis-stage handoff.
- **Stop conditions ([continuation §9.2](../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md#92-continuous_sequential-stops-when)):** Stop at `V16` terminal closeout and synthesis-stage handoff, upon owner interruption, exhausted execution allowance, missing/corrupt/unverifiable witness or failed required `TEXT`/`STILL_IMAGE` lane, unavailable independent `Neon XHigh` subagent contexts, unresolved authority/source-boundary conflict, or concurrent conflicting branch writes. Never skip or substitute a volume.

## Accepted sequential readings and checkpoints

| Unit | Witness | Coverage & canonical reading | Transaction / Checkpoint |
| --- | --- | --- | --- |
| `V01` | `OVL-JP-V01-W01` (`オーバーロード1 不死者の王`) | `3,910 / 3,910` prose paragraphs (`S09`–`S27`), `12 / 12` in-narrative plates, inline gaiji, segregated post-freeze paratext (`S01`–`S04`, `S06`, `S28`–`S33`, `S35`); [V01 deep reading](readings/OVL_V01_DEEP_READING.md) | `OVL-TX-0001` closed; [V01 entering state](checkpoints/OVL_V01_ENTERING_STATE.md), [V01 unit checkpoint](checkpoints/OVL_V01_CHECKPOINT.md) (`ACCEPT`, `6/6` §15.6 `PASS`); read with errata `OVL-REV-0003` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) |
| `CP01` | Post-`V01` longitudinal reconciliation (`V01` baseline) | Cross-artifact key integrity, five-order baseline entering `V02`, `OVL-INITIAL` suitability audit (retained), §5.5.1 qualification review, and additive ledger hygiene (`OVL-REV-0002`); [CP01 reconciliation](checkpoints/OVL_CP01_V01_RECONCILIATION.md) | Frozen (`OVL-CP01-V01-RECONCILIATION`); `V02` (`OVL-TX-0002`) completed next |
| `V02` | `OVL-JP-V02-W01` (`オーバーロード2 漆黒の戦士`) | `3,802 / 3,802` prose paragraphs (`S09`–`S26`), `11 / 11` in-narrative plates, segregated post-freeze paratext (`S01`–`S04`, `S06`, `S27`–`S34`, `S32`); [V02 deep reading](readings/OVL_V02_DEEP_READING.md) | `OVL-TX-0002` closed; [V02 entering state](checkpoints/OVL_V02_ENTERING_STATE.md), [V02 unit checkpoint](checkpoints/OVL_V02_CHECKPOINT.md) (`ACCEPT`, `6/6` §15.6 `PASS`); read with errata `OVL-REV-0007` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) |
| `V03` | `OVL-JP-V03-W01` (`オーバーロード3 鮮血の戦乙女`) | `4,293 / 4,293` prose paragraphs (`S11`–`S26`), `11 / 11` in-narrative plates, `2` inline gaiji (`あ゙`, `500`), segregated post-freeze paratext (`S01`–`S08`, `S27`–`S34`, `S32`); [V03 deep reading](readings/OVL_V03_DEEP_READING.md) | `OVL-TX-0003` closed; [V03 entering state](checkpoints/OVL_V03_ENTERING_STATE.md), [V03 unit checkpoint](checkpoints/OVL_V03_CHECKPOINT.md) (`ACCEPT`, `11/11` CR closed, `6/6` §15.6 `PASS`); read with errata `OVL-REV-0007` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) |
| `CP02` | Post-`V03` longitudinal reconciliation (`V01`–`V03` opening movement & first regime shift) | Cumulative `12,005` narrative `<p>` & cross-artifact key/errata integrity audit (`CP02-AUD-01`–`06`), rules/institutional regime shift, reconciled five-order baseline entering `V04`, disappearing-voice audit, `OVL-INITIAL` retention under ledger byte-budget discipline, §5.5.1 qualification review (`5` `QUALIFIED_PENDING`, `21` `DEFERRED_EVIDENCE`, `0` authored), and non-retroactive ledger hygiene (`OVL-REV-0006`); [CP02 reconciliation](checkpoints/OVL_CP02_V01_V03_RECONCILIATION.md) | Frozen (`OVL-CP02-V01-V03-RECONCILIATION`); read with errata `OVL-REV-0007` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md); `V04` (`OVL-TX-0004`) completed next |
| `V04` | `OVL-JP-V04-W01` (`オーバーロード4 蜥蜴人の勇者たち`) | `4,589 / 4,589` prose paragraphs (`S09`–`S27`), `12 / 12` in-narrative plates, `8` inline gaiji (`5×` `あ゙`, `3×` `!!!`), segregated post-freeze paratext (`S01`–`S06`, `S28`–`S35`, `S33`); [V04 deep reading](readings/OVL_V04_DEEP_READING.md) | `OVL-TX-0004` closed; [V04 entering state](checkpoints/OVL_V04_ENTERING_STATE.md), [V04 unit checkpoint](checkpoints/OVL_V04_CHECKPOINT.md) (`ACCEPT`, `14/14` CR closed, `6/6` §15.6 `PASS`); read with errata `OVL-REV-0012` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) |
| `V05` | `OVL-JP-V05-W01` (`オーバーロード5 王国の漢たち ［上］`) | `3,826 / 3,826` prose paragraphs (`S07`–`S23`), `11 / 11` in-narrative plates, `9` inline decimal gaiji in `S13` (`0.2`, `0.3`, `0.8`, `1.2`, `1.3`), segregated post-freeze paratext (`S01`, `S02`, `S04`, `S24`–`S30`, `S32`, `S34`, `S31`); [V05 deep reading](readings/OVL_V05_DEEP_READING.md) | `OVL-TX-0005` closed; [V05 entering state](checkpoints/OVL_V05_ENTERING_STATE.md), [V05 unit checkpoint](checkpoints/OVL_V05_CHECKPOINT.md) (`ACCEPT`, `10/10` CR closed, `6/6` §15.6 `PASS`); read with errata `OVL-REV-0012` and `OVL-REV-0015` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) |
| `V06` | `OVL-JP-V06-W01` (`オーバーロード6 王国の漢たち ［下］`) | `4,372 / 4,372` prose paragraphs (`S12`–`S30`), `13 / 13` in-narrative plates, `4` `[em-dot:...]` spans, `7` inline gaiji (`!!!`), segregated post-freeze paratext (`S01`–`S06`, `S08`, `S31`–`S37`, `S39`–`S40`, `S38`); [V06 deep reading](readings/OVL_V06_DEEP_READING.md) | `OVL-TX-0006` closed; [V06 entering state](checkpoints/OVL_V06_ENTERING_STATE.md), [V06 unit checkpoint](checkpoints/OVL_V06_CHECKPOINT.md) (`ACCEPT`, `8/8` CR closed, `6/6` §15.6 `PASS`); read with errata `OVL-REV-0012` and `OVL-REV-0015` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) |
| `CP03` | Post-`V06` longitudinal reconciliation (`V01`–`V06` & closed *Men in the Kingdom* arc) | Cumulative `24,792` narrative `<p>` & cross-artifact key/ID/§15.2 audit (`CP03-AUD-01`–`06`), `V04`–`V06` institutional/rules regime shift, reconciled five-order baseline entering `V07`, master `OVL-F001`–`F039` audit (`29` closed, `10` open), disappearing-voice audit, `OVL-INITIAL` byte-scalability projection through `V16` (retained under `<= 46 KB` / `<= 26.5 KB` caps), §5.5.1 audit (`14` `QUALIFIED_PENDING`, `34` `DEFERRED_EVIDENCE`, `0` authored), and non-retroactive ledger hygiene & `V03 S24 P0695` verification (`OVL-REV-0011`); [CP03 reconciliation](checkpoints/OVL_CP03_V01_V06_RECONCILIATION.md) | Frozen (`OVL-CP03-V01-V06-RECONCILIATION`); read with `OVL-REV-0011` (`V04`–`CP03` revision-ID mapping & hygiene) and errata `OVL-REV-0012` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md); `V07` (`OVL-TX-0007`) completed next |
| `V07` | `OVL-JP-V07-W01` (`オーバーロード7 大墳墓の侵入者`) | `3,896 / 3,896` prose paragraphs (`S09`–`S26`), `11 / 11` in-narrative plates, `2` `[em-dot:...]` spans, `2` inline gaiji (`2.0`, `!!!`), segregated post-freeze paratext (`S01`–`S04`, `S06`, `S27`–`S33`, `S35`–`S36`, `S34`); [V07 deep reading](readings/OVL_V07_DEEP_READING.md) | `OVL-TX-0007` closed; [V07 entering state](checkpoints/OVL_V07_ENTERING_STATE.md), [V07 unit checkpoint](checkpoints/OVL_V07_CHECKPOINT.md) (`ACCEPT`, `12/12` CR closed, `6/6` §15.6 `PASS`); read with `OVL-REV-0013` and `OVL-REV-0015` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) and the [V07–V09 integration errata](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md#integration-review-errata-to-v07v09-and-cp04-2026-12-27) |
| `V08` | `OVL-JP-V08-W01` (`オーバーロード8 二人の指導者`) | `4,391 / 4,391` prose paragraphs (`S10`–`S29`), `8 / 8` in-narrative plates, `1` `[em-dot:...]` span, `2` inline gaiji (`!!!`), segregated post-freeze paratext (`S01`–`S04`, `S06`, `S30`–`S37`, `S39`–`S40`, `S38`); [V08 deep reading](readings/OVL_V08_DEEP_READING.md) | `OVL-TX-0008` closed; [V08 entering state](checkpoints/OVL_V08_ENTERING_STATE.md), [V08 unit checkpoint](checkpoints/OVL_V08_CHECKPOINT.md) (`ACCEPT`, `7/7` CR closed, `6/6` §15.6 `PASS`); read with `OVL-REV-0014` and `OVL-REV-0015` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) and the [V07–V09 integration errata](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md#integration-review-errata-to-v07v09-and-cp04-2026-12-27) |
| `V09` | `OVL-JP-V09-W01` (`オーバーロード9 破軍の魔法詠唱者`) | `4,607 / 4,607` prose paragraphs (`S09`–`S28`), `12 / 12` in-narrative plates, `4` `[em-dot:...]` spans, `2` inline gaiji (`!!!`), segregated post-freeze paratext (`S01`–`S04`, `S06`, `S29`–`S35`, `S37`–`S38`, `S36`); [V09 deep reading](readings/OVL_V09_DEEP_READING.md) | `OVL-TX-0009` closed; [V09 entering state](checkpoints/OVL_V09_ENTERING_STATE.md), [V09 unit checkpoint](checkpoints/OVL_V09_CHECKPOINT.md) (`ACCEPT`, `12/12` CR closed, `6/6` §15.6 `PASS`); read with `OVL-REV-0016` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) and the [V07–V09 integration errata](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md#integration-review-errata-to-v07v09-and-cp04-2026-12-27); `OVL_CP04` completed next |
| `CP04` | Post-`V09` longitudinal reconciliation (`V01`–`V09` & third three-volume movement `V07`–`V09`) | Cumulative `37,686` narrative `<p>` & cross-artifact key/ID/errata audit (`CP04-AUD-01`–`06`), master chronology lock (`V01`–`V04` → `V08` → `V05`–`V06` → `V07` → `V09`), sovereign-founding & world-rules regime shift, reconciled five-order baseline entering `V10`, master `OVL-F001`–`F060` audit (`43` closed, `17` open), disappearing-voice protection audit, `OVL-INITIAL` byte-scalability projection through `V16` (retained: `~849 KB` CMD / `~446 KB` DISC), §5.5.1 audit (`22` `QUALIFIED_PENDING`, `48` `DEFERRED_EVIDENCE`, `0` authored), and non-retroactive ledger hygiene (`OVL-REV-0017`); [CP04 reconciliation](checkpoints/OVL_CP04_V01_V09_RECONCILIATION.md) | Frozen (`OVL-CP04-V01-V09-RECONCILIATION`); read with `OVL-REV-0017` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md) and the [V07–V09 integration errata](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md#integration-review-errata-to-v07v09-and-cp04-2026-12-27); `V10` (`OVL-TX-0010`) completed next |
| `V10` | `OVL-JP-V10-W01` (`オーバーロード10 謀略の統治者`) | `4,796 / 4,796` prose paragraphs (`S09`–`S24`), `9 / 9` in-narrative plates, `0` `[em-dot:...]` spans, `4` inline gaiji (`3×` `!!!`, `1×` `!!!!`), segregated post-freeze paratext (`S01`–`S04`, `S06`, `S25`–`S32`, `S34`–`S35`, `S33`); [V10 deep reading](readings/OVL_V10_DEEP_READING.md) | `OVL-TX-0010` closed; [V10 entering state](checkpoints/OVL_V10_ENTERING_STATE.md), [V10 unit checkpoint](checkpoints/OVL_V10_CHECKPOINT.md) (`ACCEPT`, `12/12` CR closed, `6/6` §15.6 `PASS`); read with `OVL-REV-0018` in the [claim ledger](OVL_DISCLOSURE_AND_CLAIM_LEDGER.md); `V11` (`OVL-TX-0011`) authorized next |

Future plot-bearing readings open with a clearly labeled **Current-unit story synopsis** near the front, finalized after prospective captures freeze. Resume from this entrypoint, the governing pair and live ledgers. The [local routing descriptor](.repository/series-registry.json) supplies catalog inputs; repository housekeeping owns global catalogs.
