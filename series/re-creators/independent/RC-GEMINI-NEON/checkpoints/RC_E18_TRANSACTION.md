---
title: "Re:Creators — E18 Atomic Episode Transaction Checkpoint (Tranche 3 Capstone, RC-GEMINI-NEON)"
artifact_id: RC_E18_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E18
tranche_capstone: "TRANCHE_3_CAPSTONE_COMPLETE"
source_id: RC-BD-ENC01-E18
derivative_id: RC-AVMIRROR-E18
admitted_horizon: E18
version: "1.0-RC-GEMINI-NEON"
status: draft_noncurrent
authority_generation: RC-GEMINI-NEON
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
transaction_state: ACCEPTED_PROVISIONAL_PRIVATE_RUN
created: 2026-12-11
---

# Re:Creators — E18 Atomic Transaction Checkpoint (`RC-GEMINI-NEON` — Tranche 3 Capstone)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E17` (`RC_E17_TRANSACTION.md`, `validate_episode_closeout.py 17` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E18` (`sha256: e55254bd395dbd79abc3e9d5c08c2f47ead7d7a7d66c014e2d23a4ecb8ac6ce4`, `422,937,911` B, `1422.012 s`, **`5` chapters** [`Ch01` cold open `0.000–96.013 s`, `Ch02` OP2 `96.013–185.977 s`, `Ch03` A-part `185.977–904.946 s`, `Ch04` B-part `904.946–1330.996 s`, `Ch05` ED2 `1330.996–1422.012 s` — verified ZERO post-ED coda/preview], `915` clean 1080p frames, `46` contact sheets) -> `RC-AVMIRROR-E18` (`RC_E18_av_mirror.mp4`, `70.40 MB` / `73,817,098` B, `1422.005 s`, `sha256: 8da446a4d411ef5dc6a4f8996502509af78317add584808aeddfdf24477b400b`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `53.95 s` encode; clock residual `0.0000 s`, `r = 0.99910–0.99991`; canonical 48 kHz lossless FLAC `sha256: f454fd0b7ed4e83958678db59fd002df8f0e2ccb7d2662799fce12f255a376f1`).
- **Text-layer audit (`RC-GAP-0001`):** `0/338` `Supplied_Japanese`, `338/338` `Whisper_ASR` audited directly on lossless FLAC + `0.40x`–`0.65x` slowed clips + `10 ms` `F0` envelope measurements. Solved sole `unresolved_chinese_dialogue_count: 1` (`CN #168` `702.41–703.03 s` `"等等"` -> `真鑑` pressing gloved finger onto `颯太`'s lips `[AO: おっと！]`); refuted BOTH `ep18.json` stock candidates (`107.6 s`, `120.3 s`) + `C029` as pure OP2 vocals; resolved `C159` (`[AO: かいじょう]` `開錠` primary / elongated `解除` minor rival), polarity inversions `C266` (`満たされた`) & `C295` (`ネタバレ言いやがった`), `C234` (`じくじたる`), `C329` (`[AO: けいやくのもんよう]` `紋様` primary / `門よ` rival), `C338` (`[AO: かろん……]`), unindexed `972.8 s` `まりね` gasp & `1302.1 s` `鹿屋` cry, and `4` major CN divergences (`C047–048`, `C124`, `C240`, `C329`). Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` upheld with **`0` quarantine leaks across ALL 5 Stage 1 working files, Stage 2 report, AND all 6 canonical closeout outputs**. `Ch02` (OP2) and `Ch05` (ED2) artwork & lyrics 100% excluded. Newly certified `E18` `FRM`/`TXT` nomenclature: `#18 すべて不完全な僕たちは / “As long as we’re alive, we have to enjoy our lives to the fullest.”`, `撃殺 コスモ 地獄拳` + red hanko `ひかゆ`, `参` neon sign, `ギガスマキナ` HUD (`ACTIVE PHASED ARRAY ANTENNA`, `SYNC LADER STATUS` [sic], `SCAN MODE`, `全天モニタに反映`, `走査モード`), Nico comment walls (`板額`, `弥勒寺`, `優夜`, `翔`, `伏線はあったぞ`, `翔と優夜の最強タッグw`, `作者にケンカ売ったぞこいつww`), and staff (`中本宗応 (ライトワークス)`, `中田誠`, `鈴木拓磨`, `アニメーション協力: ノーマッド`). `RC-CHAR-0029` (`廃墟の男` / `[AO: かろん]`, `0` lines, uncredited) surname, dark mecha proper name, unprinted Latinization, and unspoken motive remain 100% quarantined. Zero post-`E18` access.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 12,259 | `efdd3c123ef71b7b41b6ad2cc7ca209d0ebce83beb5f3ccf637b23a31e63e11c` | `2026-12-10T10:13:00Z` | `N/A` (pre-exposure) |
| Role A — Principal AV Analyst | `f1db7847-f4c9-4f1d-9a28-10b97373ba65` | `01_principal_observation_log.md` | 53,143 | `c52f71a0e756cfa9ceabe80862283a44a556ca59e7e68465eee9625f124e5929` | `2026-12-11T06:55:09Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `f1db7847-f4c9-4f1d-9a28-10b97373ba65` | `01_principal_draft_reading.md` | 17,654 | `71f0d5d7cac66486fb8d19cb2392d6b64424c8b25916bc1cdc4a3140006c067e` | `2026-12-11T06:55:09Z` | `N/A` (principal) |
| Role A — Neutral Packet | `f1db7847-f4c9-4f1d-9a28-10b97373ba65` | `01_neutral_observation_packet.md` | 22,657 | `239dd71a8b194389af30681c06794be19e9bb7eaf31c4eda2fa53c18f0719e93` | `2026-12-11T06:55:09Z` | `neutral_verified: true` |
| Role A — Withheld Queue + §5 Qual. | `f1db7847-f4c9-4f1d-9a28-10b97373ba65` | `01_withheld_adjudication_packet.md` | 59,770 | `50ae421d1db011df820c98406a256b72ea614ef80cd57c26da694707ec87e92f` | `2026-12-11T06:55:09Z` | `withheld_until_stage2` |
| Role B — Source-Language & Causal | `7769d1f4-4c00-415b-8b56-bf87864f2cfa` | `02_specialist_lang_causal_frozen.md` | 80,674 | `56ff2485548f5b02298223aa34d6d84c62062f8a9640ef387dd8d79669560773` | `2026-12-11T06:55:09Z` | **`true`** |
| Role C — AV & Character | `86a41100-5002-4b9a-8037-b2d15b3e0c23` | `03_specialist_av_character_frozen.md` | 55,972 | `16b88fe7d398e6144ddddaa2a2e59f77eb7db6dfcfcb4d9bd6892291df5d26ac` | `2026-12-11T06:55:09Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `73b37163-2981-446f-9cbc-bbc61df73412` | `04_reviewer_stage1_blind_frozen.md` | 40,501 | `a5ac8b75ee727d1e18333923efcfda505779cfb3157dbb3d130d6fe00933a4e6` | `2026-12-11T07:12:51Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `73b37163-2981-446f-9cbc-bbc61df73412` | `04_reviewer_stage2_adjudication.md` | 49,883 | `ce78d5ffd2dc5cdd21fbe02e95950a5a0417331e1418d29eef694f6bdd248b08` | `2026-12-11T07:21:00Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications, `PRC-E18-01..12` & Tranche 3 Qualification Summary

- **Transition distribution (`Q-E18-01..13`):** **`PRESERVE: 1`** (`Q-E18-13`), **`STRENGTHEN: 3`** (`Q-E18-06`, `07`, `11`), **`REVISE: 9`** (`Q-E18-01`–`05`, `08`–`10`, `12`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **Entering & carried forecasts (`52/52` strictly canonical vocabulary, `PRC-E18-12`):** Primary `RC-FC-0085` **`STRENGTHEN`** (`OPEN`), `0086` **`REVISE`** (`OPEN`), `0087` **`STRENGTHEN`** (`OPEN`), `0088` **`REVISE`** (`OPEN`), `0089` **`REVISE`** (`OPEN`); carried `OPEN` (`47` items): `26` **`STRENGTHEN`** (`0026`/`0028`/`0029`/`0039`/`0044`/`0049`/`0050`/`0052`/`0053`/`0058`/`0060`/`0061`/`0064`/`0066`/`0069`/`0070`/`0072`/`0074`/`0075`/`0077`/`0078`/`0079`/`0080`/`0082`/`0083`/`0084`), `14` **`REVISE`** (`0034`/`0036`/`0040` [**`RC-KNOW-0066` BROKEN ONSCREEN** via `C333`]/`0042`/`0048`/`0059`/`0062`/`0063`/`0067`/`0068`/`0071`/`0073`/`0076`/`0081`), `7` **`PRESERVE`** (`0031`/`0037`/`0046`/`0051`/`0054`/`0055`/`0057`). New prospective forecasts **`RC-FC-0090`..`0094`** frozen for **`E19`**.
- **Tranche 3 (`E18` Capstone) Multi-Character Qualification Assessment (`34/34` audited independently in Stage 2):**
  - **`18` `QUALIFIED_PENDING`:** `14` retained from `E12` (`0001`, `0002`, `0003`, `0004`, `0007`, `0008`, `0009`, `0010`, `0011`, `0013`, `0014`, `0016`, `0017`, `0021`) + **`4` ratified Tranche 3 upgrades**: **`RC-CHAR-0024` (`駿河駿馬`)**, **`RC-CHAR-0025` (`八頭司遼`)**, **`RC-CHAR-0030` (`星河ひかゆ`)**, **`RC-CHAR-0031` (`白亜翔`)**.
  - **`16` `DEFERRED_EVIDENCE`:** `6` active deferrals to `E22` (`0012` `まりね`, `0015` `中乃鐘昌明`, `0029` `廃墟の男`/`[AO: かろん]`, `0032` `大西にしお`, `0033` `リュウスケ`, `0034` `エリナ`) + `10` closed single-episode witnesses (`0005`, `0006`, `0018`, `0019`, `0020`, `0022`, `0023`, `0026`, `0027`, `0028`).
  - **`0` `COMPLETE_AT_BOUNDARY` / `0` `REASSESS_AFTER_REVISION`** (next & final reassessment: **`E22`** Terminal Boundary).
- **Stage 2 verdict (`CONDITIONAL_PASS_PENDING_REPAIRS` — ALL `12` mandatory repairs `PRC-E18-01..12` executed prior to commit):**
  1. **`PRC-E18-01`–`03` (Long Takes, `C159` & Balcony Sequencing):** Settled **`25` verified `>= 10.000 s` takes** (`tiebreak_66s_24fps.jpg` confirming unbroken `Ch01 57.8–72.7 s`, `426` shots, `ASL = 2.913 s`); kept `[AO: かいじょう]` (`開錠`) primary + `[AO: かいじょ]` (`解除`) minor rival; separated `659.5–661.2 s` crimson smoke from smoke-free `662.67 s` snap and fixed `702.6 s` gloved finger onto `颯太`'s lips (`[AO: おっと！]`, CN #168).
  2. **`PRC-E18-04`–`08` (Speakers, `AO`/`FRM`, `ノーマッド` & Clipping):** Locked `C115` (`0021`), `C238–240` (`0004`), `C241` (`0011`), `C242` (`0014` + `0012` gasp), `C278` (`0016`), `C321` (`0025`), `C322` (`0017`), `C325` (viewer 3); fixed `C234` (`じくじたる`), `C295` (`ネタバレ言いやがった`), `C329` (`紋様` primary / `門よ` rival), `1064.5 s` HUD (`SYNC LADER STATUS` [sic] + `SCAN MODE`), mirrored `901.5–904.9 s` eyecatch, verbatim Nico comment walls, `Ch05` `アニメーション協力: ノーマッド` / `TROYCA` economy control, `駿河`'s `1080p` matte black ballistic vest (`726.2–727.2 s`), and invariant `7,175 OR / 377 BOTH-MONO` across all 4 merge windows (`0.25 s`–`1.00 s`).
  3. **`PRC-E18-09`–`12` (§15.6 Hygiene, `RC-KNOW-0066` Break, Forecasts & Qualification):** Applied ledger wording & epistemic tightenings (`RC-STATE-0171/0182`, `RC-REL-0205/0210`, `RC-WORLD-0092/0095`, `RC-KNOW-0122/0125/0127`); ratified **`RC-KNOW-0066` BREAK** (`0011` moved to Holders, offscreen channel `OPEN`); preserved Role B's `C047–048`/`C124`/`C240`/`C329` CN divergences & causal rivals; committed exact `52/52` forecasts + `RC-FC-0090..0094` + `34/34` Tranche 3 §6 Qualification Register.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§3), and Ledgers (§4): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across ALL working and canonical outputs; immutable `RC-CHAR-0001..0034` preserved with **`0` new `RC-CHAR-0035+`** minted (`RC-CHAR-0029` updated in place strictly inside `E04`/`E16` `カロン` horizon); all `15` new `RC-STATE-0171..0185` rows strictly single-subject; all `14` new `RC-REL-0199..0212` rows strictly single-direction `A -> B`; strictly bounded named-subject lists enforced across `RC-KNOW-0066` update + `RC-KNOW-0120..0127` (`0` generic group labels); canonical adjudication vocabulary strictly enforced across all `52` forecasts; formal Tranche 3 §6 qualification audit (`34/34`) independently ratified.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0/338` `Supplied_Japanese`, `338/338` audited `Whisper_ASR`, `CN #168` + `2/2` OP2 stock exclusions + `C159`/`C266`/`C295`/`C329`/`C338` + `4` CN divergences resolved; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.17-RC-GEMINI-NEON`): `0` new `RC-CHAR-0035+`, `0029` updated in place + `E18` `20`-role/`20`-VA cast note; `RC-STATE-0171..0185`; `RC-REL-0199..0212`; `RC-WORLD-0091..0097`; `RC-KNOW-0066` updated (`BROKEN`) + `RC-KNOW-0120..0127`; **§6 Formal Tranche 3 (`E18` Capstone) Qualification Register (`34/34`: `18` `QUALIFIED_PENDING`, `16` `DEFERRED_EVIDENCE`, `0` `COMPLETE_AT_BOUNDARY`)**.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.17-RC-GEMINI-NEON`): `RC-EV-0193..0205`; `RC-CL-0180..0192`; canonical adjudications of `RC-FC-0085..0089` + all `47` carried `OPEN` forecasts (`RC-FC-0040` updated for `RC-KNOW-0066` break); `RC-FC-0090..0094` frozen for **`E19`**.
  - `RC_SOURCE_REGISTER.md` (`v1.17-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E18` & verified Japanese audio across `Ch01`/`Ch03`/`Ch04` + masked `Ch05` credits.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.17-RC-GEMINI-NEON`): **Tranche 3 (`E13`–`E18`) COMPLETE**; high-water mark advanced to **`E18`**; next authorized sequential operation **`E19`** (Tranche 4 opening; paused at user-requested session handoff checkpoint).
