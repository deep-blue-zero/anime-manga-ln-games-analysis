---
title: "Re:Creators — E12 Atomic Episode Transaction Checkpoint (Tranche 2 Capstone, RC-GEMINI-NEON)"
artifact_id: RC_E12_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E12
source_id: RC-BD-ENC01-E12
derivative_id: RC-AVMIRROR-E12
admitted_horizon: E12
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

# Re:Creators — E12 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`, Tranche 2 Capstone)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E11` (`RC_E11_TRANSACTION.md`, `validate_episode_closeout.py 11` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E12` (`sha256: 1ec37ed66d7c0427551f53062a8433274a75e6c0e5d67d6d18d77246008fc9e7`, `344,936,212` B, `1511.977s`, **`6` chapters** including **`Ch06` `1438.979–1511.977s` [`72.998s`] verified canonical post-ED narrative coda**, `717` clean 1080p frames, `36` contact sheets) -> `RC-AVMIRROR-E12` (`RC_E12_av_mirror.mp4`, `69.57 MB` / `72,948,640` B, `1511.970s`, `sha256: d6c7efcb8fe41d3fcf58ab7b6733513378e9bbf0e222e7f290381d5862bb9024`, CUDA `av1_cuvid -> h264_nvenc` on RTX 3080 Ti, `69.37s` encode; clock residual `0.0000s`, `r = 0.99949–0.99990`; canonical 48 kHz lossless FLAC `sha256: fbd7046f045d697fc53de00e38fb85195948e4ef961ee5a38fa95bbd79522649`).
- **Text-layer audit (`RC-GAP-0001`):** `0/382` `Supplied_Japanese`, `382/382` `Whisper_ASR` (`asr_corrections/ep12.json` verified `3/3`: `C244` `恒常的` + `700.6s` excluded artifacts over Takarada's real `5.3s` scream `701.5–706.8s`; `ep12.root_review.json` `C342` resolved as `[AO: なまなかではない]`; unmatched CN #82 resolved as hushed `[AO: でも…]` `~408.8s`; `C057` CN 180° polarity inversion & `C257` CN full-clause omission exposed; `C010`/`C288` split cues & `C354` triple defect resolved; `C358–C360` verified `0` spoken dialogue inside `Ch05` ED). Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` passed with **`0` quarantine leaks across ALL 8 working files AND all canonical closeout outputs**. Certified E12 unlocks (`001050`/`001055`/`001067`, `000433`, `000475`, `000742`, `001045`, `Ch06`): exact `17` credited speaking roles / `17` unique VAs (**`RC-CHAR-0028` `セツナの母` `櫻井浩美`**, **`RC-CHAR-0029` `廃墟の男` `小野大輔`**, returning `弥勒寺優夜` `鈴村健一`, pure-katakana `シマザキセツナ`; `築城院真鑑`/`八頭司遼` absent), **surname kanji `島崎` newly `FRM`-certified (`000433` `Mobile / 島崎さん`)**, `09_輪.jpg` behind foreground `棘` (`000475`), `2BO` (`2016/09/10 22:57`, `Barrage Blossom`, `Imitation game`, `mn14044578`), and `#12 エンドロールには早すぎる / “Be desperate and draw something fascinating.”`. Still strictly quarantined: unprinted kanji (`セツナ`, `[AO: ゆな]`, `[AO: りゅうすけ]`, `[AO: はんがく]`, `[AO: くろなぎまる]`, `[AO: ぎがすまきな]`, `[AO: ほろぷしこん]`, `[AO: けいじか]`, `[AO: せいしんのいち]`, `[AO: くびき]`, `[AO: げんかい]`), `廃墟の男` personal identity/work, unprinted Latinizations, unuttered personal-name readings (`亜希`, `友則`, `那烏也`, `瀬戸卓哉`, `西口外延`), external OST/composer names, and `Ch02` OP / `Ch05` ED visuals & lyrics. Zero access to `E13`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 10,579 | `2bd1ac09b474dad45cd217399fd0e75519a25b77f70f51cfaa728663377855f8` | `2026-12-10T01:13:26Z` | `N/A` (pre-exposure) |
| Role B — Source-Language & Causal | `f0c95e47-b74a-4691-abae-bce30bdd7f4c` | `02_specialist_lang_causal_frozen.md` | 71,412 | `fb18e7667aed01bf94ef5f5388e3a52eb46f2b9281692dfed51c03d468054258` | `2026-12-10T01:42:08Z` | **`true`** |
| Role C — AV & Character | `afe5700f-f1d7-402e-8903-03c95328486e` | `03_specialist_av_character_frozen.md` | 59,537 | `fa432af1942957d9328f5d3c80eb7e5d36bcc7294ac8a24a3df6654bba60217d` | `2026-12-10T01:48:30Z` | **`true`** |
| Role A — Principal AV Analyst | `ed8bd6c2-62ce-4037-a770-01793f463082` | `01_principal_observation_log.md` | 54,498 | `a3f266ae44e9c2efdc1b3671e0a6dd629dd0053040dd24000d2dd0513731e061` | `2026-12-10T01:49:36Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `ed8bd6c2-62ce-4037-a770-01793f463082` | `01_principal_draft_reading.md` | 51,690 | `7780bf3454dc4f8373c3f4698bd81c1d6897ac28e9ebe09dfb82d1572d573023` | `2026-12-10T01:49:36Z` | `N/A` (principal) |
| Role A — Neutral Packet | `ed8bd6c2-62ce-4037-a770-01793f463082` | `01_neutral_observation_packet.md` | 17,892 | `fd19bd67135fbc9de668bc5910023004f9de90623fd55e972276b98c17f298b3` | `2026-12-10T01:49:36Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `ed8bd6c2-62ce-4037-a770-01793f463082` | `01_withheld_adjudication_packet.md` | 24,492 | `eef67b731240708ae444a9ebe3b9d99e34d1ffe032c510e1fb79af3fc7078d48` | `2026-12-10T01:49:36Z` | `withheld_until_stage2` |
| Role D — Critical Reviewer Stage 1 | `d2bf0536-986c-4793-b2a3-6056c0641293` | `04_reviewer_stage1_blind_frozen.md` | 47,909 | `c46a70c7991fc4cf675ece47688c4de8a1ce3da31e237dff03b441f150f5f042` | `2026-12-10T02:12:33Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `d2bf0536-986c-4793-b2a3-6056c0641293` | `04_reviewer_stage2_adjudication.md` | 72,114 | `52a7824c1bb225df198dbbae3e8ea63b8b68622b13c4abed9b5ce42003bba603` | `2026-12-10T02:22:03Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications, `PRC-E12-01`..`14` Repairs & Tranche 2 Qualification Summary

- **Transition distribution (`Q-E12-01..14`):** **`PRESERVE: 4`** (`Q-E12-08`, `09`, `12`, `13`), **`REVISE: 10`** (`Q-E12-01`–`07`, `10`, `11`, `14`, with explicit sub-claim `REJECT`s on `S10` room mislabel, `09_棘.jpg`, `[AO: かみよのち]`, Mirokuji smirk, `280` uploader, and `26`-take count), `STRENGTHEN: 0` *(top-level)*, `DOWNGRADE: 0`, `REJECT: 0` *(top-level)*, `OPEN: 0`.
- **Entering forecasts (`RC-FC-0055..0059` + ALL `20` carried `OPEN`, strictly canonical vocabulary):** `0055` **`REVISE`** (`OPEN` on trace), `0056` **`STRENGTHEN`**, `0057` **`REVISE`** (`OPEN` on `[AO: せいしんのいち]` & deadline), `0058` **`REVISE`** (`OPEN` on Magane/Yatoji), `0059` **`PRESERVE`** (`OPEN`); carried `OPEN`: `0038` **`STRENGTHEN`**; `0037`/`0050`/`0052` **`STRENGTHEN`** (`OPEN`); `0028`/`0029`/`0034`/`0039`/`0040`/`0042`/`0044`/`0046`/`0048`/`0049`/`0051`/`0053`/`0054` **`REVISE`** (`OPEN`); `0026`/`0031`/`0036` **`PRESERVE`** (`OPEN`).
- **Stage 2 verdict (`CONDITIONAL PASS — MANDATORY REPAIRS PRC-E12-01..14`) — ALL `14` repairs executed and verified prior to commit:**
  1. **`PRC-E12-01`–`04` (24fps Long Takes, Props, Telemetry & `M0` Pillars):** Certified **`34` unbroken narrative takes `>= 10.0s`** (`28` full + `6` inner, max `S26`/`#31` `22.064s`) paired with `渡部周` + `4` ADs (`飯飼一幸`/`池田広明`/`山﨑展義`/`和田伸一`) + `9` `劇中版権・原画` economy control; triple-verified **`2BO`** (`2016/09/10 22:57`, `mn14044578`, `Imitation game`), foreground **`棘`** w/ **`09_輪.jpg`** behind it (Integrator eyewitnessed `000475`), `6` `blackdetect` spans (`810.977–811.310s`, `460.960–462.545s`), `-96.07` to `-96.61 dBFS` dither floor (`0` digital-zero bins), `14` RMS / `4` `silencedetect` silences, sole `L=1` rail at `389.133250s`, and all three `M0` pillars (`53.5s`, `125.9s`, **`163.6s`** longest unscored corridor lifting `1221.7s`).
  2. **`PRC-E12-05`–`08` (Locators, `0.5x` FLAC Fixes, Continuity Resets & Counterexamples):** Fixed `000258` (`JB 02 吉祥寺`), `1119.2–1119.7s` full moon, `S10` bedroom desk, `000061` right hand / `~53.0–53.5s` right shoe, closed-mouth Alicetaria smile, solemn eyes-closed Mirokuji (`t0570_0`, zero smirk), `C127` `[AO: しんだいのち]`, `C148` `答えよ`, `C177–178` `煉獄煮えたつ / 不幸な物語だが`, `C029` `ように`, `C257` CN omission, `C342` `[AO: なまなかではない]`, `C368` `余にも`, `OOQ-E12-01` dual injury reset (Selesia cheek gauze + Mirokuji forehead bandage), `OOQ-E12-02` `~15:50` wall clock, and specialist behavioral details (`39.8s` glare, `65.36s` ember, `228.5s` fist unclench, `430.5s` alarm tap, bare-surname `菊地原`, `総進撃` <-> `進撃`).
  3. **`PRC-E12-09`–`14` (Epistemic Bounds, §15.6 Named Lists, Forecast Alignment & Tranche 2 Qualification):** Locked `C088->C089` verbal death-method ellipsis, Alicetaria's continuing blindness on Altair killing Mamika, bounded named-subject lists in `RC-KNOW-0081`/`0085`, repurposed `RC-KNOW-0087` to `E12` timeline/continuity anchor, aligned all `25` adjudicated forecasts + `RC-FC-0060..0064`, and executed the **formal Tranche 2 (`E12`) 29-character qualification assessment** in `RC_CHARACTER_AND_WORLD_LEDGER.md` §6 (**`14` `QUALIFIED_PENDING`** [retaining `6` + upgrading `0003`, `0007`, `0010`, `0013`, **`0014` `高良田概`**, `0016`, `0017`, `0021`] / **`15` `DEFERRED_EVIDENCE`** [`5` high-priority `E18` triggers: `0012`, `0015`, `0024`, `0025`, `0029`] / `0` `COMPLETE_AT_BOUNDARY`).

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1–§2), Analytical Prose (§3–§5), and Ledgers (§6): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across all 8 working files and all 6 canonical closeout outputs; immutable `RC-CHAR-0001..0027` preserved and `RC-CHAR-0028` (`セツナの母` `櫻井浩美`) & `RC-CHAR-0029` (`廃墟の男` `小野大輔`) cleanly added; all `12` new `RC-STATE-0103..0114` rows strictly single-subject; all `14` new `RC-REL-0130..0143` rows strictly single-direction `A -> B`; bounded named-subject lists enforced in `RC-KNOW-0081`/`0085`; canonical adjudication vocabulary strictly enforced.

## 5. Coupled State Changes & Channel Completion (Tranche 2 Complete)

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0` `Supplied_Japanese` + `382` audited `Whisper_ASR` + `asr_corrections` `3/3`, `ep12.root_review`, CN #82, `C057`/`C257` CN divergences, `C010`/`C288` splits, `C354` triple defect, & `C358–360` ED hallucinations resolved; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.11-RC-GEMINI-NEON`): **`RC-CHAR-0028` (`セツナの母`)**, **`RC-CHAR-0029` (`廃墟の男`)**; updated `RC-CHAR-0007` (`島崎` kanji certified), `0010`, `0013`, `0014`; `RC-STATE-0103..0114`; `RC-REL-0130..0143`; `RC-WORLD-0054..0058`; `RC-KNOW-0081..0087`; **formal Tranche 2 (`E12`) 29-character §6 Qualification Register (`14` `QUALIFIED_PENDING` / `15` `DEFERRED_EVIDENCE`)**.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.11-RC-GEMINI-NEON`): `RC-EV-0115..0122`; `RC-CL-0096..0109`; canonical adjudications of `RC-FC-0055..0059` + all `20` carried `OPEN` forecasts; `RC-FC-0060..0064` frozen for **`E13`** (Tranche 3 start).
  - `RC_SOURCE_REGISTER.md` (`v1.11-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E12` & verified Japanese audio language across all 4 narrative chapters (`Ch01`/`Ch03`/`Ch04`/`Ch06`).
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.11-RC-GEMINI-NEON`): high-water mark advanced to **`E12` (Tranche 2 Complete)**; next authorized sequential operation **`E13` (Tranche 3 opening)**.
