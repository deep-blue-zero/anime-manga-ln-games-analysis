---
title: "Re:Creators — E04 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E04_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E04
source_id: RC-BD-ENC01-E04
derivative_id: RC-AVMIRROR-E04
admitted_horizon: E04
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

# Re:Creators — E04 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E03` (`RC_E03_TRANSACTION.md`, `validate_episode_closeout.py 3` `PASSED`).
- **Source & derivative lock:** `RC-BD-ENC01-E04` (`sha256: 820126d12cad21fbd0d51e26628e62e1dc67089579cd513eac5d4997e82c40e1`, `1421.972s`) -> `RC-AVMIRROR-E04` (`RC_E04_av_mirror.mp4`, `69.42 MB` / `72,795,480` B, `1421.965s`, `sha256: 63012baf7f65b4102a05d84ed72bdbc652380f9e2af327bd9dba71fbb3ee2d96`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `51.5s` encode; clock residual `0.0000s`, `r = 0.99838–0.99989`).
- **Text-layer audit (`RC-GAP-0001`):** `0/377` `Supplied_Japanese`, `377/377` `Whisper_ASR` (`1` reviewed bundle correction: Cue `209` `現界すればするだけ`; Cues `1` & `226` verified Whisper boilerplate; Cue `377` verified ED sung lyric bleed). Every decisive spoken line audited directly on 48 kHz lossless FLAC (`AO`) without upgrading `AO` or `ASR-draft` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` strictly enforced across all 4 isolated contexts. `Ch02` OP (`00:51.05–02:21.02`) and `Ch05` ED (`22:10.96–23:41.97`, zero post-ED coda on `001194`) quarantined as paratext; ED voice-cast credit overlays (`001111`/`001112`/`001118`/`001120`) admitted strictly for official Japanese spellings of E04 speaking roles (`ブリッツ・トーカー`, `高良田概`, `中乃鐘昌明`, unnamed `軍服の姫君`). `無限神機モノマギア` and `中乃鐘昌明` verified diegetically certified in prior frames `E01 000154` and `E03 000456`. Spoken-only names (`[AO: かのやるい]`, `[AO: ぎがすまきな]`, `[AO: ざるかざん]`, `[AO: ふんたーべると]`, `[AO: せつな]`) and unuttered readings of `高良田概`, `昌明`, and `皇浦綾乃` strictly quarantined. Zero access to `E05`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 6,560 | `11cb61c8ac6e845b63111ce632a97a36459be4c1ca7cb1a2da5d37147128d480` | `2026-12-09T05:23:42Z` | `N/A` (pre-exposure) |
| Role B — Source-Language & Causal | `e19118d8-0dc1-4d2d-ba17-102d49262453` | `02_specialist_lang_causal_frozen.md` | 66,213 | `358a99b0faf043bbced81cd7ed0089f9e5dd8688fbf057fab189ad14a6520909` | `2026-12-09T05:38:19Z` | **`true`** |
| Role C — AV & Character | `9eabbda8-394d-4c97-a379-eea20d388279` | `03_specialist_av_character_frozen.md` | 60,158 | `561192f9de5fd3fc0533c58950aafdfbc1c1dd5bd8c2e29dd0c9a084c94ffcba` | `2026-12-09T05:45:27Z` | **`true`** |
| Role A — Principal AV Analyst | `e322073d-bedc-408b-8ffe-1802f57922ba` | `01_principal_observation_log.md` | 50,638 | `9c132e320f63d90eb9a6deaf614555bf9a3f36482647325eb7dc6ba438733089` | `2026-12-09T05:46:36Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `e322073d-bedc-408b-8ffe-1802f57922ba` | `01_principal_draft_reading.md` | 58,990 | `0235fa257ef02e2b66bb3e7b6335f092dbc5625df295993cfb408336e2a7c4a9` | `2026-12-09T05:46:36Z` | `N/A` (principal) |
| Role A — Neutral Packet | `e322073d-bedc-408b-8ffe-1802f57922ba` | `01_neutral_observation_packet.md` | 7,684 | `2b0b1fc32fae48a53f67f80a6ed21c2c3ba923bad3b24cab7318bc20d15000f6` | `2026-12-09T05:46:36Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `e322073d-bedc-408b-8ffe-1802f57922ba` | `01_withheld_adjudication_packet.md` | 18,428 | `063ec029998c5364c2d29a73637bd416e790a994a90dd6d7a1410a770e2482fe` | `2026-12-09T05:46:36Z` | `withheld_until_stage2` |
| Role D — Critical Reviewer Stage 1 | `0eda8866-e3d3-46eb-8a64-61c3c6ae9ef5` | `04_reviewer_stage1_blind_frozen.md` | 59,796 | `f44e1fe827ee215ab50c236f2da9ae4368a333bfbf9db0d9a8ccc784f6d330f5` | `2026-12-09T06:02:18Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `0eda8866-e3d3-46eb-8a64-61c3c6ae9ef5` | `04_reviewer_stage2_adjudication.md` | 41,629 | `d809f04a79e4d59fd1aa7d9b528c38adbd07f0e481cbed1fe18e7db80e5db5ec` | `2026-12-09T06:10:03Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications & All Mandatory Stage 2 Repairs Applied (`PRC-E04-01..10`)

- **Transition distribution (`Q-E04-01..12`):** **`PRESERVE: 1`** (`Q-E04-01`), **`STRENGTHEN: 3`** (`Q-E04-03`, `07`, `09`), **`REVISE: 7`** (`Q-E04-02`, `04`, `06`, `08`, `10`, `11`, `12`), **`REJECT/REVISE: 1`** (`Q-E04-05` Item 3 `REJECT`ed & Items 1–2 `PRESERVE`d); claims `RC-CL-0030..0037`: `PRESERVE: 1` (`0036`), `STRENGTHEN: 3` (`0030`, `0031`, `0034`), `REVISE: 3` (`0033`, `0035`, `0037`), **`REJECT` (replaced): 1** (`RC-CL-0032`); entering forecasts `RC-FC-0015..0019`: `CONFIRMED: 1` (`0015`), `OPEN: 2` (`0016`, `0019`), `REVISE: 1` (`0017`), **`DOWNGRADE: 1`** (`0018`).
- **Stage 2 verdict (`REVISE_BEFORE_COMMIT`) — all 10 mandatory deterministic repairs & Integrator FLAC/1080p verifications executed prior to commit:**
  1. **`PRC-E04-01` (Critical Speaker Attribution — Integrator + Role D FLAC verified):** Refuted Role A's attribution of `C183–C187` to Sota Mizushino via lossless FLAC (`int_e04_c183`, `roleD_s2_c182_188`): **Sota (`山下大輝`) speaks `C182`** and **Marine (`金元寿子`, `RC-CHAR-0012`) speaks `C183` & `C185–C187`** across the non-synchronous aftermath montage. Replaced `RC-CL-0032`, revised `RC-EV-0041`, `RC-STATE-0026/0027`, `RC-REL-0039`, `RC-KNOW-0025`, and downgraded `RC-FC-0018` to `NOT TRIGGERED / CARRIED OPEN`.
  2. **`PRC-E04-02` (Five Audited BGM/Silence Boundaries — Integrator + Role D FLAC verified):** Locked exact story totals at **`330.99s` `M0` (`26.7%`) / `910.00s` BGM (`73.3%`, `C01–C11`)**: `C02` confirmed 1 unbroken cue (`02:55.0–05:11.5`); `C04` confirmed `08:46.5–10:31.0` (`M0-06` = `23.00s` scoreless hand-clasp & smile); `C06` onset `13:11.8` (`M0-07` = `24.30s`, stripped ASR `いや` on `C206`); `C10` `18:25.8–19:16.75` (`M0-12` = `85.25s` 100% scoreless night wind, refuting Role C's phantom `20:15` drone); `C11a` onset `21:11.0` pulse / `21:13.8` full groove (`M0-13` = `31.80s`, creating `117.05s` unbroken cross-scene `M0` across `19:16.75–21:13.80`), plus `22:06.1–22:09.0` bento bathos drop (`M0-14`) & `22:09.0–22:09.65` power-chord sting (`C11b`).
  3. **`PRC-E04-03` (Spatial Fix):** Corrected `"Marine's apartment"` (and Stage 1 `"Sota's apartment"`) -> **Matsubara's apartment** across `Q02–Q07`.
  4. **`PRC-E04-04` (`Q-E04-08` Micro-Phonetics & Vocalizations — Integrator + Role D FLAC verified):** Fixed `C245` `煉獄` -> pure vowel-onset **`[AO: えんごく]` (`炎獄`)**; restored `高良田概`'s omitted audible frightened whimpers (`~930.0s`, `944.4–945.4s`); integrated `C253` Blitz Talker CN polarity inversion & `C256` `鄙陋` nuance.
  5. **`PRC-E04-05` (`皇浦綾乃` & `000210` Clock — Integrator 1080p verified):** Refined `皇浦綾乃` (`000219`, `000492–000493`) to `VISUAL_INFERENCE_HIGH_PROBABILITY` (reading quarantined); documented `000210` `~4:20–4:22 PM` Mon 11/21 wall clock.
  6. **`PRC-E04-06` (`000732` Intact `O` Guard — Integrator 1080p verified):** Documented visible intact `O` biscuit inside tin (`000732`) guarding `RC-CL-0034` against false literal "no `O`" claims.
  7. **`PRC-E04-07` (World-Rule & Epistemic Additions):** Added verbatim `C103` `あくまでこれは私の仮説`, `C216` `REPORTED` close-range proximity sensing (`RC-WORLD-0018`, `RC-KNOW-0024`), `C363` `ANCHORED` scriptwriter (`脚本`) Creator-contact datum (`RC-WORLD-0019`), and `C138` `秘法` collocation.
  8. **`PRC-E04-08` (Compression-Loss Recovery):** Recovered `軋み`/`崩し` lexical mirror (`C210` <-> `C263`) + `だって君は` (`C268`) + dual-effect rival explanation, theatrical-prop triad (`書き割り`/`戯画化`/`演目`), Mamika's unique E03+E04 dual-asymmetry bridge, `#04` JP-vs-EN title split, triadic food-bathos pattern, twin `~-36 dB` vulnerability poles, mirrored bare hand-over-hand motif (`10:31.75` vs `19:48.75`), and cleaned 10-take long-take audit (`渡部周`, stripping `manifest.csv`'s 6 missed-cut false positives).
  9. **`PRC-E04-09` (Minor Timestamps & Props):** Fixed `いいわ、許す` (`07:49–07:53`), `C160` (`斯く`), ASR typo cleanups, `000915` boiling pouches, `001073` *Vogelchevalier* Vols 1–7, `001076` draft canon names (`アイゼンカヴァリエ`, `重機鉄塊`, `王国騎士団`, `カロン`), and `Tue 11/22` all-nighter -> `Wed 11/23` pre-dawn chronology (`001051`/`001059`/`001066` uncircled `2016 11月`).
  10. **`PRC-E04-10` (Specialist Contamination Filter):** Blocked Role C's scrambled `RC-CHAR-*` IDs, phantom `20:15` drone, and quarantined readings (`Takarada Gai`/`Nakanogane Masaaki`); blocked Role B's `"Sota at Titan Digital"`, `"darkened street"` cold open, cold-curry inference, swapped `RC-KNOW-*` IDs, and over-promotion of `[AO: ぎがすまきな]` to `ANCHORED`.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1–§2), Analytical Prose (§3–§7), and Ledgers (§8–§9): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld for unnamed `軍服の姫君` (`RC-CHAR-0003`), phonetic `[AO: かのやるい]`/`[AO: ぎがすまきな]`/`[AO: せつな]`, and unuttered readings of `高良田概`, `昌明`, and `皇浦綾乃`; locked entering IDs `RC-CHAR-0001..0012` immutable; all 12 new `RC-STATE-0024..0035` rows strictly single-subject; all 15 new `RC-REL-0036..0050` rows strictly directed `A -> B`; zero ambiguous pronouns; canonical adjudication vocabulary strictly enforced.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0` `Supplied_Japanese` + `377` audited `Whisper_ASR`; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md`: `RC-CHAR-0013..0016` (+ E04 updates to `0001..0004`, `0008`, `0009`, `0011`, `0012`), `RC-STATE-0024..0035`, `RC-REL-0036..0050`, `RC-WORLD-0018..0022`, `RC-KNOW-0023..0030`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md`: `RC-EV-0037..0046`, `RC-CL-0030..0037` (with `RC-CL-0032` replaced per `PRC-E04-01`), `RC-FC-0015..0019` adjudicated, `RC-FC-0020..0024` frozen for `E05`.
  - `RC_SOURCE_REGISTER.md`: registered `RC-AVMIRROR-E04` & verified Japanese audio language.
  - `CURRENT_STATE_AND_CORPUS_MAP.md`: high-water mark advanced to **`E04`**; next authorized sequential operation **`E05`**.
