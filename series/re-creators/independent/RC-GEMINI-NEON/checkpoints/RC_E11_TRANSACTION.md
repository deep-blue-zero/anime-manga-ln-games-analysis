---
title: "Re:Creators — E11 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E11_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E11
source_id: RC-BD-ENC01-E11
derivative_id: RC-AVMIRROR-E11
admitted_horizon: E11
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

# Re:Creators — E11 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E10` (`RC_E10_TRANSACTION.md`, `validate_episode_closeout.py 10` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E11` (`sha256: 96d971a0a59f4a0adf256f151a7994b193b822a756440cb36e6e510b464a48c5`, `359,350,842` B, `1422.012s`, `5` chapters, `745` clean 1080p frames, `38` contact sheets, zero post-ED coda) -> `RC-AVMIRROR-E11` (`RC_E11_av_mirror.mp4`, `70.73 MB` / `74,167,499` B, `1422.005s`, `sha256: 16361eb01f55acd17432b74aeda9b1df50f7465bb138ff5afdfe91124f060336`, CUDA `av1_cuvid -> h264_nvenc` on RTX 3080 Ti, `43.45s` encode; clock residual `0.0000s`, `r = 0.99886–0.99988`; canonical 48 kHz lossless FLAC `sha256: 85e0707840d64a4e4dc90fbaaab34fab797632a848f7a12b073185c3d0662228`).
- **Text-layer audit (`RC-GAP-0001`):** `0/365` `Supplied_Japanese`, `365/365` `Whisper_ASR` (`asr_corrections/ep11.json` excised `raw[75]` & `raw[364]` boilerplates but injected a verified duplicate-cue bug on `C075` `ホントよ` + `C076` `本当よ` over Selesia's single `[AO: ほんとよ]`; `C122` `またね。` & `C158` `また会いましょう` certified `100%` phantom hallucinations; unmatched CN cues `84` & `172` resolved to spoken `[AO: でも]` onset lags; `C357–358` single `[AO: でも]` split; untranscribed `~237.8s` Matsubara `[AO: ああ?]`; canonical `C363–365` are Sota's final 3 narrative confession lines, `0` dialogue cues in `Ch05`). Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` strictly enforced across all canonical closeout outputs (`0` leaks; Role A's `3` working-draft quarantine defects caught by Role D Stage 2 and 100% sanitized before commit). Certified E11 unlocks (`001009`–`001016`, `001026`–`001027`, `000031`, `000629`, `000650`–`000651`, `000672`, `000896`, `000899`, `000912`, `C297`): exact `12` credited speaking roles / `12` VAs (`RC-CHAR-0007` first voiced credit `シマザキセツナ` `大橋彩香` + spoken `[AO: しまざき ゆな]` zero kanji; **`RC-CHAR-0027` `医師` `相馬康一` registered**; `弥勒寺優夜` silent/omitted), `カロン・セイガ`, `前田P`, `イロハサイクル`, `棘`, `しましまP`, `Setuna Shimazaki`, `給湯室`, `#11 軒下のモンスター / “We cannot decide where we go but you can.”`. Still strictly quarantined: unprinted kanji (`シマザキセツナ`, `[AO: しまざき ゆな]`, `[AO: はんがく]`, `[AO: くろなぎまる]`, `[AO: ぎがすまきな]`, `[AO: としろう]`, `[AO: さかき たかつ]`, `[AO: なかはら さくら]`, `[AO: えねるぎあ]`), unprinted Latinizations, unuttered readings (`亜希`, `友則`, `那烏也`, `瀬戸卓哉`, `西口外延`), external OST/composer names, and `Ch02` OP / `Ch05` ED visuals & lyrics. Zero access to `E12`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 12,943 | `39cd749f6fcd8a412388093195630cb12e72dbb3847f4a5a9cb9cdcc3cc0923a` | `2026-12-09T23:04:08Z` | `N/A` (pre-exposure) |
| Role B — Source-Language & Causal | `6504a763-141f-4aa6-ab24-c28bbc0f27e6` | `02_specialist_lang_causal_frozen.md` | 63,539 | `bdcd2111c8da410c2f87629ecf138db58d27bbca1ed26e978acbc6ce9675f148` | `2026-12-09T23:22:50Z` | **`true`** |
| Role A — Principal AV Analyst | `30a587f1-ae6c-4465-8e48-27bf8dbacd78` | `01_principal_observation_log.md` | 46,882 | `abbcb0c353ad5c651650fc731feb08caf79416f8fa3c0fa5c7266859a35b7e71` | `2026-12-09T23:24:44Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `30a587f1-ae6c-4465-8e48-27bf8dbacd78` | `01_principal_draft_reading.md` | 32,194 | `5aa457bd2716faf4a0541f39378ecd547b57c24ac7b49660a32cf2633b7981fd` | `2026-12-09T23:24:44Z` | `N/A` (principal) |
| Role A — Neutral Packet | `30a587f1-ae6c-4465-8e48-27bf8dbacd78` | `01_neutral_observation_packet.md` | 10,829 | `036da7d30861aac5d7731a1e3af82722211881b93e1e591cdd8a71e6e20c0e0f` | `2026-12-09T23:24:44Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `30a587f1-ae6c-4465-8e48-27bf8dbacd78` | `01_withheld_adjudication_packet.md` | 18,132 | `63f2bb9b6c5dfb48b48d18e0c1003b407280bbacecd548f4873fb923b492db97` | `2026-12-09T23:24:44Z` | `withheld_until_stage2` |
| Role D — Critical Reviewer Stage 1 | `c93edbd7-8333-4485-af61-b8bd7dfad999` | `04_reviewer_stage1_blind_frozen.md` | 59,567 | `5bdf34d7de983d1f05666867e425af5fccd54ff382246d9bf14c6c65ab0a6245` | `2026-12-09T23:49:09Z` | **`true`** |
| Role C — AV & Character | `7596ff99-3f2e-49c4-bdec-5a1c31c31ff9` | `03_specialist_av_character_frozen.md` | 54,857 | `d143f6bf088d1ff824de43dc20826b8281759040bb9da9b6380136389569a2c2` | `2026-12-10T00:53:54Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `c93edbd7-8333-4485-af61-b8bd7dfad999` | `04_reviewer_stage2_adjudication.md` | 62,016 | `3e284242dca0a1aded0c0a6a25ad314e4b199e5db158ee5e4269a58fb6dbea03` | `2026-12-10T01:05:27Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications & All `18` Mandatory Stage 2 Repairs Applied (`PRC-E11-01`..`18`)

- **Transition distribution (`Q-E11-01..14`):** **`PRESERVE: 1`** (`Q-E11-13`), **`REVISE: 11`** (`Q-E11-01`, `03`, `04`, `05`, `06`, `08`, `09`, `10`, `11`, `12`, `14`), **`REJECT: 2`** (`Q-E11-02`, `Q-E11-07`), `STRENGTHEN: 0` *(top-level; multiple verified sub-claims strengthened)*, `DOWNGRADE: 0` *(top-level; explicit sub-claim downgrades executed on `000548` clock corroboration & `000650` `おおきなズボン` -> `INF`)*, `OPEN: 0` *(top-level)*.
- **Entering forecasts (`RC-FC-0050..0054` + carried `OPEN`, strictly canonical vocabulary):** `0050` **`REVISE`** (`OPEN`), `0051` **`PRESERVE`** (`OPEN`), `0052` **`PRESERVE`** (`OPEN`), `0053` **`REVISE`** (`OPEN`), `0054` **`REVISE`** (`OPEN`); carried `OPEN` (`0028`, `0029`, `0037`–`0039`, `0042`, `0044`, `0046`, `0049` -> **`REVISE`** [`OPEN`]; `0026`, `0031`, `0034`, `0036`, `0040`, `0048` -> **`PRESERVE`** [`OPEN`]).
- **Stage 2 verdict (`REVISE` — blocked pending `PRC-E11-01..18`) — all `18` mandatory repairs executed and directly verified prior to commit:**
  1. **`PRC-E11-01`–`03` (Purge Fabricated `Ch01`/`Ch03a` Dialogue & Bogus `RC-WORLD-0053`):** Deleted all non-existent surgical dialogue, removed fabricated Marine bedside presence, purged fabricated `一過性`/`場当たり的`/`修復力` snap-back lecture and **`REJECT`ed proposed `RC-WORLD-0053` completely**; restored actual `医師` `C002–008`, `C012–014` Rui / `C015` Nakanogane, actual `C054–081` reader-`共感` dialogue, `C085` `[AO: ええ]`, actual `C086–097` (`そっか`/`悪いな`/`生きてたって証`, deleting `ごめんよ、セレジア…`), `C075`/`C076` duplicate-cue bug, `C045` `書いたのは`, and `~237.8s` `[AO: ああ?]`.
  2. **`PRC-E11-04`–`06` (Direct Eyewitness/Earwitness `C251` Selesia Fix, Canonical Cue Re-Lock & `000548` Clock Anomaly):** Directly verified on `strip_814.0_825.5_conf_c251_254.jpg` + `0.5x` FLAC that `814.46–816.46s` (`000570–000571`) is a wordless collective gasp pan and **Selesia Upitiria (`小松未可子`, `000572`) speaks `C251` `颯太くん…` (`817.340–818.240s`) on-camera** -> **`REJECT`ed `RC-REL-0127` (`まりね -> 水篠颯太`)** and replaced with `セレジア -> 水篠颯太`; deleted false `C363–365` ED-hallucination claim (canonical `C363–365` are Sota's final 3 narrative confession lines; `raw[364]` excluded); recalibrated all drifted cues & frame timestamps; eyewitnessed `crop4x_000548_clock.jpg` proving `~1:55` / `~11:08` non-diagnostic art mismatch against `000518` (`15:09`).
  3. **`PRC-E11-07`–`10` (`24` Long Takes, Standardized Audio Matrix, Rooftop & Medical Props):** Replaced `4`-take undercount with exact **`24` verified unbroken narrative takes `>= 10.0s`** (`22` full + `2` inner/trimmed `S02`/`S26`, longest `S08`/`#106` `22.898s`) paired with Nomad/TROYCA staff control (`荒井和人`, `2` ADs, `15` `原画`, `5` `第二原画`, `9` `劇中作画・担当`); locked **`15`** 50 ms Stereo RMS (`1187.750–1192.150s` `4.400s` cutting at `1191.273s`) + **`6`** `silencedetect` spans, **`L=0 / R=17 / L|R=17 / mono=0 (-0.5701 dBFS)`** launch rails, and `M-E11-01..09` + `5` `M0` corridors; purged rooftop bench/dorayaki/`乗ってみるか？`, restored actual snacks/HUD/`C131–135`/`C140`/`C155`/`C176–179`, dual medical quirks (`SpO2 100->102%` + `CVP M 032->033`), and `給湯室` (`000031`).
  4. **`PRC-E11-11`–`18` (Linguistic/Behavioral Restorations, Registry, Epistemic Bounds, Forecasts & Quarantine):** Restored `C002`/`C030`/`C310`/`C337`/`C343`/`C346` CN ownership inversion/`C347`/`C357–358`/`5.6s` & `3.0s` sob pauses/`前田P` `000899`/`000651` `棘`/`000966` `#743`/`#744`/`5` BBS voices (`C343–344` uncredited female), two-stage catwalk choreography & ordinary-life counterexamples; locked `REPORTED`/`INF` boundaries; registered **`RC-CHAR-0027` (`医師`, `相馬康一`)** & updated `RC-CHAR-0007`; renumbered `RC-WORLD-0053`; locked all `RC-KNOW` nodes (`9` listeners excl. absent `八頭司`, `07/04–08/23` unnarrated); aligned canonical forecasts; and passed strict `0`-leak quarantine check.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1–§2), Analytical Prose (§3–§5), and Ledgers (§6): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks (sanitizing all `3` Role A working-draft defect classes prior to commit); immutable `RC-CHAR-0001..0026` preserved and `RC-CHAR-0027` cleanly assigned to individually credited `医師` (`相馬康一`, excluding collective `掲示板メンバー`); all `10` new `RC-STATE-0093..0102` rows strictly single-subject; all `9` new `RC-REL-0121..0129` rows strictly single-direction `A -> B` (`0127` replaced with `セレジア -> 水篠颯太`); canonical adjudication vocabulary strictly enforced.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0` `Supplied_Japanese` + `365` audited `Whisper_ASR` + `C075`/`C076` duplicate-cue bug, `C122`/`C158` phantom hallucinations, & unmatched CN `84`/`172` `[AO: でも]` resolved; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.10-RC-GEMINI-NEON`): `RC-CHAR-0007` updated (`シマザキセツナ`, CV `大橋彩香`, `[AO: しまざき ゆな]`); **`RC-CHAR-0027` (`医師`, CV `相馬康一`)** added; `RC-STATE-0093..0102`; `RC-REL-0121..0129`; `RC-WORLD-0052..0053`; `RC-KNOW-0076..0080`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.10-RC-GEMINI-NEON`): `RC-EV-0103..0114`; `RC-CL-0086..0095`; canonical adjudications of `RC-FC-0050..0054` + carried `OPEN`; `RC-FC-0055..0059` frozen for `E12`.
  - `RC_SOURCE_REGISTER.md` (`v1.10-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E11` & verified Japanese audio language.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.10-RC-GEMINI-NEON`): high-water mark advanced to **`E11`**; next authorized sequential operation **`E12`** (Tranche 2 boundary + formal multi-character qualification assessment).
