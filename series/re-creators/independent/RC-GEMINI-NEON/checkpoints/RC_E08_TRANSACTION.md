---
title: "Re:Creators — E08 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E08_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E08
source_id: RC-BD-ENC01-E08
derivative_id: RC-AVMIRROR-E08
admitted_horizon: E08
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

# Re:Creators — E08 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E07` (`RC_E07_TRANSACTION.md`, `validate_episode_closeout.py 7` `PASSED`).
- **Source & derivative lock:** `RC-BD-ENC01-E08` (`sha256: f86f5dd71722ed6ff44951ad05f5e987274ec82a3f1a350c6b5867eca40455f3`, `338,234,713` B, `1422.012s`, `5` chapters, `702` clean 1080p frames, `36` contact sheets, zero post-ED coda) -> `RC-AVMIRROR-E08` (`RC_E08_av_mirror.mp4`, `67.98 MB` / `71,282,004` B, `1422.005s`, `sha256: e39fda2e41c721395cd1d9d9f0e4c8bc720457e44307b46d3a4efa3263a444ce`, CUDA `av1_cuvid -> h264_nvenc` on RTX 3080 Ti, `42.96s` encode; clock residual `0.0000s`, `r = 0.99569–0.99918`; canonical 48 kHz lossless FLAC `sha256: 8bf09ac5f66a77393747a0f5976fc62883ab9671e775e7cbf45087dadbf13537`).
- **Text-layer audit (`RC-GAP-0001`):** `0/331` `Supplied_Japanese`, `331/331` `Whisper_ASR` (`6` verified actions in `asr_corrections/ep08.json` audited verbatim; `1` unresolved audio-retry homophone `C108` `492.36–495.52s` resolved two-tier as phonetic `[AO: そうしつ]` / intended `創出`; `0` phantom boilerplates; `0` unmatched nearby CN cues; `1` unmatched JA cue `C248` resolved as Magane ad-lib humming `[AO: ふんにゃか ふん ふん ふーん と]`; `2` flagged turn-latches `C034/C035` [`0.06s`] & `C211/C212` [`913.44–915.42s` -> `915.29–919.13s`, `0.13s`] resolved on canonical 48 kHz lossless FLAC). Zero promotion of `AO` or `ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` strictly enforced across all 4 isolated contexts and Integrator closeout. Newly certified E08 orthographies (`000022`, `000181`, `000965`, `000970`, `000974`, `000986`): **`アルタイル`** (`RC-CHAR-0003` ED migration from `軍服の姫君`, `豊崎愛生`), **`八頭司遼`** (`RC-CHAR-0025`, `濱野大輝`, graduated from quarantine), **`駿河駿馬`** (`RC-CHAR-0024`, `寿美菜子`, voice-cast confirmed), **`騎士`** (`RC-CHAR-0026`, `斎藤寛仁`), **`シロツメクサ`** / `Shirotsumekusa`, and **`KISSUI`**. Still strictly quarantined at `E08` exit: unprinted Japanese kanji for `シマザキセツナ` (`[AO: せつなちゃん]`), `[AO: おおさわ ちか]`, `[AO: ごうだ りょうすけ]`, `[AO: おおさわ たけし]`, `[AO: たからだ なおや]`, `[AO: はんがく]`, `[AO: へいさく]`, `[AO: こうがくしゃ]`, `[AO: ぎがすまきな]`, `[AO: しょう]`, and `くびき` (hiragana enforced); unuttered readings (`亜希`, `友則`, `瀬戸卓哉`, `西口外延`, `逆神那烏也`); unuttered external ability/OST/composer names; and `Ch02` OP / `Ch05` ED visuals & lyrics. Zero access to `E09`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 10,986 | `c9e1c6342d62a811159575cab641ed02025cf54e63dbe40e5b372e2fb7f488e8` | `2026-12-09T09:51:57Z` | `N/A` (pre-exposure) |
| Role B — Source-Language & Causal | `9f4a2e34-9bbd-4a7f-8198-22ccaf64eda8` | `02_specialist_lang_causal_frozen.md` | 74,934 | `af43383bf33535400e08c0bcaed2e6656da1b72e5ed629de4cd6e46721c1314c` | `2026-12-09T10:12:18Z` | **`true`** |
| Role C — AV & Character | `474347e0-8dfb-4972-9f14-340fe4cd91a8` | `03_specialist_av_character_frozen.md` | 73,643 | `c2cf643d5e9a8b3d578a798e28a58686b2a290910a6e72cae59dc5afbd6e0f5c` | `2026-12-09T10:13:31Z` | **`true`** |
| Role A — Principal AV Analyst | `c8b22130-7adb-425e-a6b5-1ab7b43f0d32` | `01_principal_observation_log.md` | 73,823 | `ba8c3c6ee570debc163354e33278059811b703074d15913c43ef40b2569daaa0` | `2026-12-09T10:18:44Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `c8b22130-7adb-425e-a6b5-1ab7b43f0d32` | `01_principal_draft_reading.md` | 50,761 | `7d569c228dfd1d99cb648bdc816dff863e87c15633291d2b2d9b3a6b40977578` | `2026-12-09T10:18:44Z` | `N/A` (principal) |
| Role A — Neutral Packet | `c8b22130-7adb-425e-a6b5-1ab7b43f0d32` | `01_neutral_observation_packet.md` | 11,026 | `73a495151d9f8855d39d09acb43bd151bf90b9854ce0b493d575c0cdf5e6a465` | `2026-12-09T10:18:44Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `c8b22130-7adb-425e-a6b5-1ab7b43f0d32` | `01_withheld_adjudication_packet.md` | 26,229 | `dc0bb88288ca06be4c498218f3b7a820cd526c70788cc4c9be0b41b3f273188d` | `2026-12-09T10:18:44Z` | `withheld_until_stage2` |
| Role D — Critical Reviewer Stage 1 | `19c4a172-51de-491c-b756-f911a6046e63` | `04_reviewer_stage1_blind_frozen.md` | 58,693 | `abe3dae9317ce9e6c9ba1658eecb2e329a4fcd79e66336eb36e636694ce07b02` | `2026-12-09T10:42:56Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `19c4a172-51de-491c-b756-f911a6046e63` | `04_reviewer_stage2_adjudication.md` | 58,816 | `acc991923d37fa0a6596c37f3f9db3b6243bea30bcdd840467d4e6f0163fe44d` | `2026-12-09T11:05:21Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications & All Mandatory Stage 2 Repairs Applied (`PRC-E08-01..14`)

- **Transition distribution (`Q-E08-01..14`):** **`PRESERVE: 3`** (`Q-E08-04`, `09`, `13`), **`STRENGTHEN: 1`** (`Q-E08-03`), **`REVISE: 10`** (`Q-E08-01`, `02`, `05`, `06`, `07`, `08`, `10`, `11`, `12`, `14`), `DOWNGRADE: 0`, `REJECT` *(top-level)*: `0` *(embedded sub-claim/row `REJECT`s executed: `C056`/`C058` Selesia & `RC-REL-0101`; `000540` `"bare left hand"`; `C216` `cn_paired` mistranslation claim; 3 fabricated `asr_corrections` citations)*, `OPEN` *(top-level)*: `0` *(explicit `OPEN` locks enforced on Mamika's `C275`/`C317` pre-confrontation channel in `RC-KNOW-0062` & deferred forecast clauses)*.
- **Entering forecasts (`RC-FC-0035..0039` + carried `OPEN` `0026..0029`/`0031`/`0034`, strictly canonical vocabulary):** `0035` `STRENGTHEN` (`OPEN`), `0036` `STRENGTHEN` (`OPEN`), `0037` `REVISE` (`OPEN`), `0038` **`REVISE`** (`OPEN`, revising Role A), `0039` `REVISE` (`OPEN`); carried `0026` `STRENGTHEN` (`OPEN`), `0027` **`REVISE`** (`OPEN`, revising Role A), `0028` `REVISE` (`OPEN`), `0029`/`0031`/`0034` `PRESERVE` (`OPEN`).
- **Stage 2 verdict (`PASS_WITH_MANDATORY_REPAIRS`) — all `14` mandatory repairs executed and directly verified by Integrator prior to commit:**
  1. **`PRC-E08-01` (Quarantine & Orthography Lock):** Purged Role D Stage 1's unuttered external ability term, unprinted publisher kanji (enforcing `[AO: こうがくしゃ]`), and unprinted `くびき` kanji (enforcing hiragana `くびき`); locked all quarantined readings/kanji.
  2. **`PRC-E08-02` (Exact Lodged Saber Count `5 -> 4`):** Directly verified by Integrator on untouched 1080p `000921`/`000950`/`000951`; repaired `"5 sabers"` -> **`4` lodged cavalry sabers (`4` hilts, `4` blades)** across prose and `RC-STATE-0067`, `RC-REL-0097`, `RC-WORLD-0042`, `RC-EV-0084`, `RC-FC-0040`.
  3. **`PRC-E08-03` (Speaker Attributions & `RC-REL-0101` Replacement):** Locked `C001` Mamika, `C056`/`C058` **Marine (`RC-CHAR-0012`)** (replacing rejected `RC-REL-0101` Selesia row with **`RC-CHAR-0012` -> `RC-CHAR-0024`**), and `C086` (`嫌な予感`, `000318`) **Rui Kanoya (`RC-CHAR-0016`)**.
  4. **`PRC-E08-04` (`C216` `浮気が甘いよ` Pun & `C211/C212` Calibration):** Directly verified by Integrator on `0.5x` & `1.0x` lossless FLAC (`[AO: うわきが あまいよ そうたくん]`, vindicating `cn_paired`); calibrated `C211/C212` (`913.44–915.42s` -> `915.29–919.13s`, `0.13s` tail-latch); unified `000664` + `950.2s` flyer text.
  5. **`PRC-E08-05` (`000539`/`000540` Alicetaria's Hand):** Directly verified by Integrator on untouched 1080p `000540`; replaced `"bare left hand"` with **articulated white/light-gray plate-armor gauntlet (`000539` dorsal) + dark charcoal-gray fitted leather/fabric palm under-glove (`000540` palmar)**.
  6. **`PRC-E08-06` (Boosted `+12 dB` Lossless Acoustic Ground Truth):** Directly verified by Integrator on FLAC across all 6 boundaries — Briefing A exit `~245.5–247.5s`; Cross Area single cue `~484.8–652.5s`; Rooftop guitar onset `~801.0–806.0s`; Alley ultra-quiet drone `~960.5–996.5s` (+`971.0s` ping) -> dead cut `996.5s` -> `9.0s` raw air -> `1005.5s` groove; Ruin piano `~1119.5–1286.0s`; Climax `1290.55–1331.0s` `M0` unscored horror; standardized **`7` silences `< -45 dB`** (`11` at `< -40 dB`) and **true stereo `0.00 dBFS`** peak ceiling.
  7. **`PRC-E08-07` (`asr_corrections/ep08.json` Integrity):** Purged 3 fabricated citations & `首木` typo; cited ONLY the verbatim `6` verified rows plus `5` uncorrected `世 -> 余` errors.
  8. **`PRC-E08-08` (`41`-Span Long-Take Ground Truth):** Replaced `scdet=10` rankings with **`38` verified genuine unbroken takes `>= 10.0s`** (`30` exact + `2` FP-expanded `#242+#243` `13.56s` & `#246+#247` `19.19s` + `6` rescued from `9` compound spans; `#234` `14.18s` restored unbroken; Top 5 `#134` `26.40s`, `#237` `26.03s`, `#141` `22.02s`, `#072` `20.48s`, `#171` `20.02s`) + `#134`/`#237` dark-pillar diptych & animation-economy control.
  9. **`PRC-E08-09`–`14` (Epistemic Boundary, Forecasts, §15.6 Cleanup & Preserved Strengths):** Kept Mamika's `C275`/`C317` pre-confrontation source strictly `OPEN` (`RC-KNOW-0062`); revised `RC-FC-0038`/`0027` to `REVISE` & purged non-canonical forecast labels; split `RC-REL-0100` (`RC-CHAR-0025` Yatoji -> **`RC-CHAR-0008`** Matsubara) + new `RC-REL-0103` (**`RC-CHAR-0008`** Matsubara -> `RC-CHAR-0025` Yatoji — catching Role D Stage 2's accidental `RC-CHAR-0011` Matsubara typo!); added `ANCHORED` creator-death persistence contrast to `RC-WORLD-0040`/`0041`; restored all `PRC-E08-12` compression-lost findings (`000181` pink-haired + `09月022日`, `000237`, `000347` `~12:02 AM`/Dec 2016, `000356`/`000362` anti-`黙殺` data, `000022` `KISSUI`, `C042`, `000274`, `C060`/`うぐっ`, `C080` vs `C082–084`, `C110`/`C160`/`C082`, CN nuances, `C313`); preserved `#179` outward/forward dive (`PRC-E08-13`) and `Q-E08-04`/`09`/`13` strengths (`PRC-E08-14`).

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1–§2), Analytical Prose (§3–§5), and Ledgers (§6): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld for every still-quarantined reading and unprinted kanji while properly admitting newly certified E08 orthographies (`アルタイル`, `八頭司遼`, `駿河駿馬`, `騎士`, `シロツメクサ`, `KISSUI`); immutable `RC-CHAR-0001..0024` verified intact (`RC-CHAR-0008` = Takashi Matsubara, `RC-CHAR-0011` = Alicetaria February, `RC-CHAR-0012` = Marine); all `10` new `RC-STATE-0067..0076` rows strictly single-subject; all `13` new `RC-REL-0091..0103` rows strictly single-direction `A -> B`; zero ambiguous pronouns; canonical adjudication vocabulary strictly enforced.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0` `Supplied_Japanese` + `331` audited `Whisper_ASR` + `6` verified `asr_corrections` + resolved `C108`/`C248`/`C034-35`/`C211-12`; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.7-RC-GEMINI-NEON`): `RC-CHAR-0003` -> `アルタイル` migration, `RC-CHAR-0024` updated, `RC-CHAR-0025..0026` minted; `RC-STATE-0067..0076`; `RC-REL-0091..0103`; `RC-WORLD-0040..0043`; `RC-KNOW-0057..0064`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.7-RC-GEMINI-NEON`): `RC-EV-0077..0085`; `RC-CL-0066..0073`; `RC-FC-0035..0039` (+ carried `0026..0029`/`0031`/`0034`) adjudicated canonically; `RC-FC-0040..0044` frozen for `E09`.
  - `RC_SOURCE_REGISTER.md` (`v1.7-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E08` & verified Japanese audio language.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.7-RC-GEMINI-NEON`): high-water mark advanced to **`E08`**; next authorized sequential operation **`E09`**.
