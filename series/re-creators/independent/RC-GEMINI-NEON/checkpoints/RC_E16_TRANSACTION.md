---
title: "Re:Creators — E16 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E16_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E16
source_id: RC-BD-ENC01-E16
derivative_id: RC-AVMIRROR-E16
admitted_horizon: E16
version: "1.0-RC-GEMINI-NEON"
status: draft_noncurrent
authority_generation: RC-GEMINI-NEON
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
transaction_state: ACCEPTED_PROVISIONAL_PRIVATE_RUN
created: 2026-12-10
---

# Re:Creators — E16 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E15` (`RC_E15_TRANSACTION.md`, `validate_episode_closeout.py 15` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E16` (`sha256: 442208e787b2105325ac5b58a2042187c48011703c4dd26b7701400d60808c7c`, `484,019,691` B, `1422.012s`, **`5` chapters** [`Ch01` cold open `0.000–136.011s`, `Ch02` OP2 `136.011–226.017s`, `Ch03` A-part `226.017–936.978s`, `Ch04` B-part `936.978–1330.996s`, `Ch05` ED2 `1330.996–1422.012s` — verified ZERO post-ED coda/preview], `837` clean 1080p frames, `42` contact sheets) -> `RC-AVMIRROR-E16` (`RC_E16_av_mirror.mp4`, `76.27 MB` / `79,977,669` B, `1422.005s`, `sha256: 353abd2da1fc1d0cfbd099521524a5e7be27e7177fa75cf9a6d63a79e313c2fa`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `43.16s` encode; clock residual `0.0000s`, `r = 0.99918–0.99985`; canonical 48 kHz lossless FLAC `sha256: e85b2afa8e82a083ffd5fe1f36f745aee40878d3b45b11506544d90ce8a20ade`).
- **Text-layer audit (`RC-GAP-0001`):** `0/339` `Supplied_Japanese`, `339/339` `Whisper_ASR` audited directly on lossless FLAC + `0.50x`–`0.65x` slowed clips. Corroborated `raw_segment_index 257` (`961.85–962.05s`) = pure BGM (`0` speech); solved `unmatched_chinese_dialogue #112` (`440.81–443.02s`) as submerged `メテオラ` uttering `[AO: だいじょうぶ、しんじて]`; refuted `asr_corrections/ep16.json`'s retained `くそっ!` in `C233–234` (`[AO: ざぁーッ！ モーマンタイ！ オール・アッケーイ！]`); resolved `C014` (`[AO: まんぜんと]`), `C132` (`しかないねん`), `C202` (`[AO: ひとおしすれば]`), `C294` (`[AO: きどうしてん]`), `C305–306` (`[AO: ほろぷしこんの くびきよ]` / `[AO: きょぼく]`), `C332` (`[AO: あいなった]`), unindexed `731–739s` `菊地原` rant, `C334–339` (`0` speech), and `6` major CN divergences (`C035`, `C068`, `C138`, `C184`, `C287`, `C310`). Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` upheld with **`0` quarantine leaks across all 6 canonical closeout outputs** (firewalling frozen Role B L107/L110 `CN`-column locked kanji, stripping unprinted homophones & lyric-bleed tokens, neutralizing `RC-FC-0083` to remove ungrounded `セレジア`–`0029` pairing, keeping `RC-CHAR-0029` identity/origin 100% quarantined, and excluding `Ch02` OP2 / `Ch05` ED2 artwork & lyrics). Newly certified `E16` `FRM`/`TXT` nomenclature: `#16 すばらしい日々 / “This is the actual beginning, isn’t it?”`, `SELESIA UPITIRIA` (`平成 9年 8月 18日生`, `東京都千代田区長田 3-1-1`, issued `平成 29年 06月 02日`, `普通`, `日本交通委員会`), `新宿 101 さ 202-45`, `東京お台場 大江戸温泉物語`, `SAPPARI 生` (`契約栽培の安全素材100%`), `メディアトーク社`/`講学社`/`報育出版`, `code・Babylon 外伝版` (`6/9`), `USER: METEORA ÖSTERREICH`, `MICHIBIKI`/`TOKYO-23`/`LIVE - GINZA AREA`, `WARNING / ▲ MAGNETIC ANOMALIES ▲ / 磁界変動を検出しました` (`N35 E139` `晴海中央通り交差点`), `小松未可子 as セレジア・ユピティリア`, `雨宮 天 as 鹿屋 瑠偉`, `佐藤清光`, `古谷好二`, `軍事資料協力 白土晴一`. Zero post-`E16` access.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 12,291 | `cdfd89f7629e939952d1c4cc23b92358cbb44a9fafc2a0bd886c5a13928e65b0` | `2026-12-10T06:40:32Z` | `N/A` (pre-exposure) |
| Role A — Principal AV Analyst | `664ab750-9077-480a-bee9-23704ae513a8` | `01_principal_observation_log.md` | 50,320 | `ff33bdf5ec4efdbd73b61b316188cf8bfdf5463a36e72c11bf132e69f55e6d52` | `2026-12-10T07:08:54Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `664ab750-9077-480a-bee9-23704ae513a8` | `01_principal_draft_reading.md` | 14,981 | `7f05786303a830a97cbd95e6795bdff38ec7d38d0c37b739424694e7d3e9b883` | `2026-12-10T07:08:54Z` | `N/A` (principal) |
| Role A — Neutral Packet | `664ab750-9077-480a-bee9-23704ae513a8` | `01_neutral_observation_packet.md` | 12,958 | `f0ad04da7bf1295c5390319de9ef9a54a1810f0970fa77f2e9a84af4c9fc633c` | `2026-12-10T07:08:54Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `664ab750-9077-480a-bee9-23704ae513a8` | `01_withheld_adjudication_packet.md` | 43,945 | `e70b55da8f1fb015ee4d6ff0f84ded5ed98a09665f7dc4d6ffdce0e82b29e3dd` | `2026-12-10T07:08:54Z` | `withheld_until_stage2` |
| Role B — Source-Language & Causal | `866397ee-45b7-4389-b29d-1e7e1f710ed8` | `02_specialist_lang_causal_frozen.md` | 73,451 | `9496b9e07a3040b518f0404ecc5cb99a5a9c491a3b4bca593168ccd3488a2f03` | `2026-12-10T07:08:54Z` | **`true`** |
| Role C — AV & Character | `c07238fb-34ac-4d13-bb27-c6417ff1040c` | `03_specialist_av_character_frozen.md` | 54,092 | `ebd1db14b1d8bcbb8cb7653b544d2a2b1cd6ff3bb2d5c93c83aff2d6d769e787` | `2026-12-10T07:08:54Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `5da12924-ac93-4938-ab9b-26fdd29649b9` | `04_reviewer_stage1_blind_frozen.md` | 70,139 | `28dd0161c626e32c7e36f1c70e49f5ff58e044e9f1a77e510dd944b77e7552b1` | `2026-12-10T07:46:09Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `5da12924-ac93-4938-ab9b-26fdd29649b9` | `04_reviewer_stage2_adjudication.md` | 39,959 | `d81081629ddd36044da2b59e0a2d17f959720413de73e700edc2f25599a3a0e4` | `2026-12-10T07:56:40Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications & `PRC-E16-01`..`06` Mandatory Repairs Summary

- **Transition distribution (`Q-E16-01..14`):** **`PRESERVE: 2`** (`Q-E16-08`, `13`), **`STRENGTHEN: 3`** (`Q-E16-11`, `12`, `14`), **`REVISE: 9`** (`Q-E16-01`–`07`, `09`, `10`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **Entering & carried forecasts (`42/42` strictly canonical vocabulary, `PRC-E16-05`):** Primary `RC-FC-0075` **`REVISE`** (`OPEN`, calibrated from `STRENGTHEN`), `0076` **`REVISE`** (`OPEN`), `0077` **`REVISE`** (`OPEN`), `0078` **`OPEN`** (`PRESERVE`), `0079` **`REVISE`** (`OPEN`); carried `OPEN` (`37` items): `13` **`STRENGTHEN`** (`0028`/`0029`/`0031`/`0037` [untested immunity caveat]/`0048`/`0050`/`0060`/`0061`/`0062` [`セレジア` `C152`]/`0066`/`0068`/`0072`/`0073`), `15` **`REVISE`** (`0026`/`0034`/`0039`/`0040` [`RC-KNOW-0066` retained]/`0044`/`0049`/`0052`/`0053`/`0057`/`0058`/`0063`/`0067`/`0070`/`0071`/`0074`), `9` **`PRESERVE`** (`0036`/`0042`/`0046`/`0051`/`0054`/`0055`/`0059`/`0064`/`0069`). New prospective forecasts **`RC-FC-0080`..`0084`** (`0083` neutralized) frozen for `post-E16`.
- **Stage 2 verdict (`CONDITIONAL PASS` — ALL `6` mandatory repairs `PRC-E16-01`..`06` executed prior to commit):**
  1. **`PRC-E16-01` (12 Speaker Fixes):** Corrected `C043–044` (`鹿屋`), `C045a`/`b–046`/`047` (`セレジア`/`弥勒寺`/`鹿屋`), `C074–075` (`中乃鐘`), `C078` (`松原`), `C088` (`大西`), `C103–104` (`セレジア`), `C112–113` (`まりね`), `C118`/`119` (`セレジア`/`メテオラ`), `C151–153` (`セレジア`, + `C139–140` `まりね`), `C176` (`大西`), `C196–197` (`松原`) + `C198` (`高良田`) over `731–739s` `菊地原` rant, `921–929s` huddle rescue (`弥勒寺`), `C273–277` (`まりね`/`中乃鐘`/`松原`/`中乃鐘`), `C279` (MC 2 `雨宮天` likeness), `C285–288` & `C305–306` (`メテオラ`).
  2. **`PRC-E16-02` (`AO`/`FRM` Precision):** Locked `C014` `[AO: まんぜんと]`, `C132` `そうするしかないねん`, `C202` `[AO: ひとおしすれば]`, `C233–234` `[AO: ざぁーッ！ モーマンタイ！ オール・アッケーイ！]`, `C294` `[AO: きどうしてん]`, `C305` `[AO: ほろぷしこんの くびきよ]`, `625s` `契約栽培の安全素材100%`, `新宿 101 さ 202-45`, `古谷好二`, `軍事資料協力 白土晴一`, `USER: METEORA ÖSTERREICH`, `LIVE - GINZA AREA`, `WARNING` fine print.
  3. **`PRC-E16-03` (Quarantine Firewall):** Firewalled frozen Role B L107/L110 `CN`-column locked kanji & witness homophones, scrubbed unprinted homophones & lyric-bleed strings -> `0` leaks in all canonical outputs.
  4. **`PRC-E16-04` (§15.6 Schema & Epistemic Repairs):** Updated `RC-STATE-0145`/`0146`/`0150`/`0153`; tightened `RC-REL-0182` & added `RC-REL-0186` (`0010 -> 0017`); appended `C325` `REPORTED` constraint to `RC-WORLD-0082`; repaired `RC-KNOW-0105`/`0106`/`0107`/`0111`/`0112` (bounded named-subject lists only).
  5. **`PRC-E16-05` (Forecast Calibration & `0083` Neutralization):** Calibrated `RC-FC-0075` -> `REVISE`; updated `0062` & `0037`; neutralized `RC-FC-0083` (`"Harumi vanguard or アリステリア"`).
  6. **`PRC-E16-06` (Specialist Preservation):** Preserved `TROYCA` `5`-AD/`18`-KA economy control, monotonic ASL tightening, `M0`/silence architecture (`117s`/`45.5s`/`18.5s`/`21.5s`/`3.499s`), `108` vs. `103` clipping math, `2015` scouting-photo marquee artifact, `599–605s` flat towel, micro-staging (`103–107s`, `226–234s`, `914–916s`, `1269.6s`, `1317.5s`, `1321–1325s`), and Role B `CN`/pragmatic findings.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§3), and Ledgers (§4): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across all 6 canonical closeout outputs; immutable `RC-CHAR-0001..0034` preserved with **`0` new `RC-CHAR-0035+`** minted (`士官` `斎藤寛仁` & uncredited meta-VA cameos excluded); all `15` new `RC-STATE-0142..0156` rows strictly single-subject; all `13` new `RC-REL-0174..0186` rows strictly single-direction `A -> B`; bounded named-subject lists strictly enforced across `RC-KNOW-0105..0112` (zero unbounded group labels); canonical adjudication vocabulary strictly enforced across all `42` forecasts.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0/339` `Supplied_Japanese`, `339/339` audited `Whisper_ASR`, `raw 257` + `unmatched CN #112` + `C233–234` + `C334–339` resolved, `6` major CN inversions documented; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.15-RC-GEMINI-NEON`): `0` new `RC-CHAR-0035+`, `0029` silent armored appearance updated + `E16` `16`-role/`16`-VA cast note; `RC-STATE-0142..0156`; `RC-REL-0174..0186`; `RC-WORLD-0076..0084`; `RC-KNOW-0105..0112` (next qualification reassessment Tranche 3 **`E18`**).
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.15-RC-GEMINI-NEON`): `RC-EV-0165..0178`; `RC-CL-0152..0165`; canonical adjudications of `RC-FC-0075..0079` + all `37` carried `OPEN` forecasts; `RC-FC-0080..0084` frozen for **`E17`**.
  - `RC_SOURCE_REGISTER.md` (`v1.15-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E16` & verified Japanese audio language across `Ch01`/`Ch03`/`Ch04` + masked `Ch05` credits.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.15-RC-GEMINI-NEON`): high-water mark advanced to **`E16`**; next authorized sequential operation **`E17`**.
