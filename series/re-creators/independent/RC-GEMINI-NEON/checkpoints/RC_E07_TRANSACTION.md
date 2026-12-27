---
title: "Re:Creators — E07 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E07_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E07
source_id: RC-BD-ENC01-E07
derivative_id: RC-AVMIRROR-E07
admitted_horizon: E07
version: "1.0-RC-GEMINI-NEON"
status: draft_noncurrent
authority_generation: RC-GEMINI-NEON
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
transaction_state: ACCEPTED_PROVISIONAL_PRIVATE_RUN
created: 2026-12-09
---

# Re:Creators — E07 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E06` (`RC_E06_TRANSACTION.md`, `validate_episode_closeout.py 6` `PASSED`, Tranche 1 complete + formal qualification executed).
- **Source & derivative lock:** `RC-BD-ENC01-E07` (`sha256: 830bb7544fc4fce5fd6622443d60ad14df7b2be8acafedacae72b1337252144f`, `363,093,318` B, `1422.012s`, `779` clean 1080p frames, `303` raw shot changes, zero post-ED coda) -> `RC-AVMIRROR-E07` (`RC_E07_av_mirror.mp4`, `68.17 MB` / `71,484,432` B, `1422.005s`, `sha256: baa6d98bfa3ee86fb05f013782dd6d55bc6febf850ee6ca8f32764e5d5955221`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `43.23s` encode; clock residual `0.0000s`, `r = 0.99568–0.99995`).
- **Text-layer audit (`RC-GAP-0001`):** `0/331` `Supplied_Japanese`, `331/331` `Whisper_ASR` (1 bounded normalization `C171`/930s, `3` phantom `ご視聴ありがとうございました` boilerplates excised at `C131`/`C175`/`C277`, flagged overlap `C055` `304.27–306.79s` resolved as Mamika + Mirokuji, all `4` reverse-coverage CN flags `#86`/`#255`/`#262`/`#278` resolved on canonical 48 kHz lossless FLAC). Zero promotion of `AO` or `ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` strictly enforced across all 4 isolated contexts and Integrator closeout. Newly certified E07 unlocks: `[AO: ちくじょういん まがね]` (`C097`), **`『言葉無限欺』`** (`[AO: ことのは むげんの あざむき]`, `C101`/`000652`/`000674`), **`夜窓鬼録 5 真実の残響`** (`000672`/`000674`), **`鞍隈天球` / `KURAKUMA TENKYU`** (`C103`/`000672`), **`駿河駿馬` / `SHUNMA SURUGA`** (`C183`/`000776`), spoken **`アルタイル`** (`C320`/`C329`), and **`取材協力 ufotable Cafe TOKYO`** (`001189`). Still strictly quarantined at `E07` exit: unuttered readings (`亜希`, `友則`, `瀬戸卓哉`, `西口外延`, `逆神那烏也`), unprinted Japanese kanji (`シマザキセツナ` / `[AO: しまざきさん]`, `[AO: はんがく]`, `[AO: おおさわ たけし]`, `[AO: たからだ なおや]`, `[AO: やとうじ りょう]`, `[AO: ぎがすまきな]`), external OST/composer labels, and `Ch02` OP / `Ch05` ED visuals & lyrics. Zero access to `E08`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 10,760 | `b1944e13023c64711dbba2f890bc32ab3a3d744d1867dec07a3e0cb720b0bba6` | `2026-12-09T08:42:10Z` | `N/A` (pre-exposure) |
| Role B — Source-Language & Causal | `39f09369-67c3-466d-a576-ffd7cf952618` | `02_specialist_lang_causal_frozen.md` | 76,256 | `ad87a11c906d30f5e531a633b17b93091427aa4b265a1b64fc7326b70bf3fc16` | `2026-12-09T08:59:30Z` | **`true`** |
| Role A — Principal AV Analyst | `7805d9dd-587b-4cf4-a7dd-34eaa60c5e64` | `01_principal_observation_log.md` | 64,231 | `ee797932b585937d78e36d301a15034d348a0be83ed3eee5d2b9e287cfd6e4a0` | `2026-12-09T09:10:07Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `7805d9dd-587b-4cf4-a7dd-34eaa60c5e64` | `01_principal_draft_reading.md` | 68,113 | `88fe662782a8b5bd97159a857cc9e2080d824603f3c1f31f215b9b10bb22266d` | `2026-12-09T09:10:07Z` | `N/A` (principal) |
| Role A — Neutral Packet | `7805d9dd-587b-4cf4-a7dd-34eaa60c5e64` | `01_neutral_observation_packet.md` | 13,969 | `16e9e16154b644d5d0508d81348fa866b0da2a0bb3e14d656831a72e355fc08a` | `2026-12-09T09:10:07Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `7805d9dd-587b-4cf4-a7dd-34eaa60c5e64` | `01_withheld_adjudication_packet.md` | 27,098 | `8cb1070a2c780b408c85c634d76a8224914a96f4e2c31d9d1b03e62032f27745` | `2026-12-09T09:10:07Z` | `withheld_until_stage2` |
| Role C — AV & Character | `b605c8fd-3834-4ba0-9977-d61d905e7c63` | `03_specialist_av_character_frozen.md` | 93,961 | `21e5c9be5f7ccef3c750f0b4763fbecea1a026628bd7671254f1c7bfbd779594` | `2026-12-09T09:11:39Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `42526bc2-d637-4430-a88c-e7a91a1395d9` | `04_reviewer_stage1_blind_frozen.md` | 74,955 | `f2b6c83c8b7ac0b4665b72f386dc80f7e52a0bd3d2ae40b14cc7eb36df9906ad` | `2026-12-09T09:37:23Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `42526bc2-d637-4430-a88c-e7a91a1395d9` | `04_reviewer_stage2_adjudication.md` | 48,207 | `987f077fe91e5fd41eafaae30de0d309ea20ef771dab4c5021f3f4926dd560e1` | `2026-12-09T09:45:06Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications & All Mandatory Stage 2 Repairs Applied (`PRC-E07-01..16`)

- **Transition distribution (`Q-E07-01..12`):** **`PRESERVE: 1`** (`Q-E07-03`), **`STRENGTHEN: 4`** (`Q-E07-02`, `05`, `06`, `12`), **`REVISE: 6`** (`Q-E07-01`, `04`, `07`, `08`, `09`, `10`), **`REJECT` (sub-claims) / `REVISE` (overall): `1`** (`Q-E07-11`), `DOWNGRADE: 0`, `OPEN: 0`.
- **Entering forecasts (`RC-FC-0030..0034` + triggered carried `0025..0029`, strictly canonical vocabulary):** `0030` `REVISE`, `0031` `REVISE`, `0032` `STRENGTHEN`, `0033` `STRENGTHEN`, `0034` `OPEN`; carried `0025` `STRENGTHEN`, `0026` `REVISE`, `0027` `STRENGTHEN`, `0028` `STRENGTHEN` (`PRC-E07-14`), `0029` `STRENGTHEN`.
- **Stage 2 verdict (`PASS_WITH_MANDATORY_REPAIRS`) — all 16 mandatory repairs executed and verified directly against primary media prior to commit:**
  1. **`PRC-E07-01` (`C320` Speaker Overturn):** Verified directly by Integrator on `E07_roleD_c319_c320_tight_1275.00_1285.00_lossless.flac`; reassigned `C320` (`彼女の名は、アルタイル`) from Nakanogane to **Sota Mizushino (`山下大輝`)** acting as off-screen L-cut voice bridge into `ufotable Cafe`.
  2. **`PRC-E07-02` (`niwavideo` Video Title & `nekonekoP` Uploader Boundary):** Overturned Role A's `"宇宙[??]曲"` and `"ZERO uploader handle"` overclaim; locked **`アルタイル「争論協奏曲」`** (`再生 3,582,901 / コメント 351,402 / ブックマーク 27,091`) uploaded by derivative fan **`nekonekoP`** (`1276.50s` `f_0001.jpg`), while preserving the negative truth that `シマザキセツナ` / `しましまP` / original creator NEVER appears or is named.
  3. **`PRC-E07-03`–`05` & `16` (Four Empirical Acoustic Locks):** Locked briefing BGM onset **`~1278.3s`** on `001112` (after `1277.0–1277.8s` collective gasp `おお…`), split café `225.8s` zero-`M1` floor into ultra-quiet diegetic overhead guitar `M2` (`~1055–1115s`) + `~163.3s` dry `M0` (`~1115–1278.3s`) with all **7** silences `>= 2.0s`, locked Role C's lounge BGM (`428–486.2s` `M0`, `486.3–573.2s` `M1`, `573.5–598.4s` `M1` hard cutout), and calibrated 2ch trauma piano onset to **`~864.5–865.0s`**.
  4. **`PRC-E07-06`–`09` (Secondary Speakers, 2-Day Chronology Drift, Clock & Props):** Locked `C001` `[AO: しんどいわね！]`, `C005` Selesia, `C018` `菊地原亜希`, `C035` Mamika `[AO: だめっ！]`, `C103` Selesia, `C183` Marine, `C234` (no `そして`), `C266` Sota `[AO: あ…ええ / え…ええ]`, `C296` Marine; transparently documented the **2-day cross-episode prop-date drift** (`E06 11/28` vs `E07 000940` `11月30日` + `000616` `16.11.30` + `001101` early-Dec) + `2016/6/23(水)` slip (`000847`); locked platform clock **`~7:50–7:51 AM`** (`000983`, overturning Role C), tan kraft paper cash envelope (`茶封筒`, `000977`), and `000674`/`000652` **`真実の残響`** + **`絶望がひろがｔｔ`** + `無題1`.
  5. **`PRC-E07-10`–`15` (Long-Take Audit, ED Precision, Quarantine & Ledger Strengthening):** Locked `21` genuine unbroken diegetic long takes (`#26`/`#232` `34.117s`, `#30` `28.862s`) + `14` FPs + `2` ED + `Shot #83` missed cut (`~184.00s`) + `Ch03c` `28.7 cpm` + 3 rack-focuses; fixed ED count to **`15` credited roles / `16` voice actors** + `取材協力 ufotable Cafe TOKYO`; scrubbed stray romanized `"Setsuna"` and kept `[AO: はんがく]` strictly kanji-free; added `RC-CHAR-0024` (`駿河駿馬`), `RC-REL-0089`/`0090`, `RC-WORLD-0039`, `RC-FC-0028` -> `STRENGTHEN`, `RC-FC-0037` update, and all compression-lost micro-details (`000776` blazer crest `...SUI / ...chool`, dropped vocal tells, `001104` fan-video meta-easter-eggs, Mamika `お話 -> 物語 -> 世界` ascent).

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1–§2), Analytical Prose (§3–§5), and Ledgers (§6): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld for all still-quarantined readings (`亜希`, `友則`, `瀬戸卓哉`, `西口外延`, `逆神那烏也`) and unprinted kanji (`シマザキセツナ`, `[AO: はんがく]`, `[AO: ぎがすまきな]`, etc.) while properly admitting newly certified E07 unlocks (`[AO: ちくじょういん まがね]`, `『言葉無限欺』`, `夜窓鬼録`, `鞍隈天球`, `駿河駿馬`, spoken `アルタイル`); locked `RC-CHAR-0001..0022` immutable; all 12 new `RC-STATE-0055..0066` rows strictly single-subject; all 14 new `RC-REL-0077..0090` rows strictly directed `A -> B`; zero ambiguous pronouns; canonical adjudication vocabulary strictly enforced.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0` `Supplied_Japanese` + `331` audited `Whisper_ASR` + resolved `C055` overlap & `4` CN flags; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md`: `RC-CHAR-0023..0024` (+ E07 updates to `0003`, `0021`), `RC-STATE-0055..0066`, `RC-REL-0077..0090`, `RC-WORLD-0034..0039`, `RC-KNOW-0049..0056`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md`: `RC-EV-0069..0076`, `RC-CL-0058..0065` (all adjudicated), `RC-FC-0030..0034` (+ triggered `0025..0029`) adjudicated, `RC-FC-0035..0039` frozen for `E08`.
  - `RC_SOURCE_REGISTER.md`: registered `RC-AVMIRROR-E07` & verified Japanese audio language.
  - `CURRENT_STATE_AND_CORPUS_MAP.md`: high-water mark advanced to **`E07`**; next authorized sequential operation **`E08`**.
