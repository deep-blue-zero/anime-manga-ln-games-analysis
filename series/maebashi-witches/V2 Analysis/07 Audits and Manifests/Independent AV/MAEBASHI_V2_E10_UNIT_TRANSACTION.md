---
title: "Maebashi Witches Episode 10 — V2 Independent Run Unit Transaction & Closeout Audit"
series: MAEBASHI
unit_id: MAEBASHI-E10
episode: E10
episode_title_ja: "第10話 今日のこと、忘れても忘れないよ"
run_id: MAEBASHI-V2-IND-AV-01
artifact_id: MAEBASHI_V2_E10_UNIT_TRANSACTION
artifact_type: independent_unit_transaction
generation: V2
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
decision: ACCEPTED_WITHIN_INDEPENDENT_RUN
next_permitted_unit: MAEBASHI-E11
integrator: mw-principal-e10
stage1_freeze_utc: "2026-12-05T18:17:21Z"
blind_order_achieved: true
source_boundary: "TV Episode 10 (MAEBASHI-E10-RAW-WEBRIP 00:00:00.000–00:23:34.700 audited ceiling / main narrative ends 1414.950 s; quarantined next-episode preview >= 1414.950 s strictly uninspected; zero V1, external, or E11+ exposure)"
date: "2026-12-05"
---

# `MAEBASHI-E10` — Independent Run Unit Transaction & Phase E Closeout Audit (`MAEBASHI-V2-IND-AV-01`)

---

## §1. Source-Binding, Clean-Media Split & Quarantine Hash Manifest

| Bound Artifact / Witness | Scope & Boundary | Exact Verification Metrics & SHA-256 Digest |
|---|---|---|
| `MAEBASHI-E10-RAW-WEBRIP` | Main narrative `00:00:00.000`–`00:23:34.950`; audited clean ceiling `< 1414.700 s`; next-episode preview `>= 1414.950 s` strictly quarantined & untouched | `26e76c0b41cc1ddc4bbafe6d6d8a4c80f76eb6e739ba8d1e9d29255149b64110` |
| `probe_00m00s_00m30s.mp4` | Mandatory entering capability probe (`00:00:00.000`–`00:00:30.030`, inspected FIRST before `seg01`–`seg06`) | `8ea9b20547468a2b8568264c84c590aaa489aa790dd751d00eb536088cac02ed` |
| `seg01` – `seg06` (`1280x720` H.264 + AAC `44.1 kHz` 2ch) | Chronological continuous-AV viewing (`00:00:00.000`–`00:23:34.964`; `10 s` segment overlaps; `0.000 s` offset vs. raw MKV & TSV) | Verified via `E10_segments_manifest.json` (`preview_quarantined: true`) |
| `E10_ja_cues.tsv` | Preview-filtered Japanese text witness (`507` main cues: `421 Dial_JP`, `47 OP_JP`, `39 IN_JP_EP10`, **`0 ED_JP`**) | `35bb0b4f4cbe40bb3daedf3d1d3b08e76b0edba942338f13ef716dd621b117ea` |
| `E10_frames_index.tsv` | Preview-filtered `1080p` frame manifest (`769` rows strictly `< 1414.700 s`; `361` `shot_change` cuts / `294` non-OP/ED/Eyecatch; max `1411.619 s`) | `47a38db02cdd78714613300ebdf2af8d09fe1a0a11af75b675aa2105f7be48fc` |
| `E10_audio_no_preview.wav` | Preview-stripped lossless Japanese audio (`1414.951 s`, `44.1 kHz` 2ch PCM; all audits capped `<= 1414.700 s`) | `8da2770c20427c28d05634fe0282bc80041397fc436f2bd4be1e733e209a2e94` |
| `MAEBASHI_V2_BLIND_WORKER_PACKET.md` | Neutral Worker Packet v2.0 (protocol authority) | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` |
| `E09_exit_state.md` | Entering blind cumulative state strictly through `MAEBASHI-E09` (`425,742 B`, `993` lines) | `5673963f698746711d903335805310b285ad55e7052b05eab6a73e3f27327759` |

---

## §2. Stage 1 Blind Execution-Profile, Freeze & Telemetry-Separation Receipt

- **Stage 1 Freeze Receipt:** `freeze_utc: 2026-12-05T18:17:21Z` | `all_isolated: true` | `violations: 0` | `156` total independent source reads across all 5 blind Stage 1 logs.
- **Strict Telemetry-Separation Governance:** Coordinator host-transcript runtime metadata below is recorded **exclusively in §2 of this Unit Transaction record**. Neither `MAEBASHI_V2_E10_INDEPENDENT_AV_READING.md` nor `MAEBASHI_V2_INDEPENDENT_STATE.md` contains any host-harness model string; all worker self-reported model/effort fields remain strictly `UNKNOWN`.
- **Coordinator Host-Transcript Runtime Audit:** `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond suffix `UNKNOWN`; worker self-reported model/effort strictly `UNKNOWN`).

| Worker ID & Role | Frozen Stage 1 Deliverable | Lines / Bytes | Independent Reads / Violations | Verified SHA-256 Digest |
|---|---|---:|---:|---|
| `mw-principal-e10` (Principal AV Analyst & Run Integrator) | `obs_principal.md` | `393` / `89,733 B` | `20` / `0` | `010d4e4468fcbd23eff7f145d24f532ea93d6b15bc32e6b7378f420bafa79474` |
| `mw-jp-voice-char-e10` (JP Language, Voice & Character) | `obs_jp_voice_char.md` | `384` / `88,231 B` | `39` / `0` | `0e0122a186ec80683bba20f5255a120bc315d698ac5156367d4a25ded6be4251` |
| `mw-music-sound-e10` (Music & Sound Dramaturgy) | `obs_music_sound.md` | `315` / `65,791 B` | `47` / `0` | `d0826b409fc16b457c1192756185436d50ef1aa017888cf1ce3dd7f705171274` |
| `mw-visual-acting-e10` (Visual Direction & Embodied Acting) | `obs_visual_acting.md` | `246` / `51,716 B` | `26` / `0` | `2eb81ea3bb47d83f78de9fb2967d83d864b9e3a24b7fae7138bc373bc652e943` |
| `mw-critic-e10` (Independent Critical Reviewer, Pre-Exposure) | `obs_critic_pre_exposure.md` | `265` / `53,270 B` | `24` / `0` | `b3734dab0b3aa93a65cf3dfabf1229d25b6a1844ed264ce089079c63c36d7c76` |

- **Phase C Candidate Receipt:** `candidate_reading_e10.md` (`452` lines / `125,159 B`, SHA-256 `c1ea5f5f9498e6551bd5150dd6637c01f3c83f7cf37810a7935b6a550611ecde`).
- **Phase D Independent Critical Review Receipt:** `critic_review_post_exposure.md` (`188` lines / `39,396 B`, SHA-256 `af8cb648ee737ec2cc2e6e23764d104d10cc31d6a3689783693c5b36c80d8400`, verdict `RETURN_FOR_REVISION`: `1 BLOCKING`, `6 MATERIAL`, `3 MINOR`).

---

## §3. Channel Coverage, Entering Capability-Probe & Calibration Matrix

| Analytical Channel | Requirement | Status | Verified Coverage & Precision Notes |
|---|---|---|---|
| Continuous Synchronized AV (`probe` + `seg01`–`seg06`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | All 5 Stage 1 workers verified entering `probe_00m00s_00m30s.mp4` (`1.0 fps`, `>= 3` synchronized visible-to-audible links) BEFORE watching `seg01`–`seg06` in strict chronological source order (`00:00:00.000`–`00:23:34.950`, `0.000 s` drift across beginning/middle/end anchors). |
| Japanese Text Witness (`E10_ja_cues.tsv`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | All `507` main cues audited verbatim (`421 Dial_JP`, `47 OP_JP`, `39 IN_JP_EP10`, `0 ED_JP`); `DIV-E10-001`–`017` catalogued (incl. `DIV-E10-001` `ヘーイ！`, `DIV-E10-003` Eiko throat-catch, `DIV-E10-010` `メリーゴーランド`, `DIV-E10-014` `3` post-wipe coda murmurs, `DIV-E10-015` off-vocal ED). |
| Lossless Audio & Quantitative Acoustics (`E10_audio_no_preview.wav`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | Full `16`-cue partition (`1414.700 s` exact, `0` gaps/overlaps, `0 M3`), `「メジルシ」` bounded `~79–81 / ~158–162 BPM`, `MUS-E10_0008 <-> E07 MUS-E07_0017` `44.1 kHz` lock (`r_<150=+0.6798`), `MUS-E10_0016` off-vocal ED (`r_<150=+0.999260`, `-5.65 dB` vocal band, `4.555 s` L-cut `r_<150=+0.999621`), `0.05 s` FFT power-drill verification (`2` bursts after `< -50 dB` Pt 1 fade), `ISL-01`–`14` + `T1`, `Z1`–`Z4`. |
| `1080p` Stills & Subsecond Frame Verification (`E10_frames_index.tsv`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | Targeted `1080p` zooms & `4 fps` strips strictly `< 1414.700 s` across pastel shop (`02:53–03:17.5`), Kyoka cut (`01:09.75–01:11.50`), exam (`000241` `338.7185/550`), clocks (`000236`/`000394`), `000253` floor object, `000519` eyecatch, `000591` `23`-station board, `20:06.3` Choko cake photo, `000970 -> 20:16.0` corkboard erasure, `001064` `CAMERA AKAGI`, `001116` solo selfie, & credits (`001126`–`001201`). |
| Next-Episode Preview (`>= 1414.950 s`) | `OUT_OF_SCOPE` | `NOT_APPLICABLE` | Strictly quarantined and uninspected across all Phases A–E (`0` breaches). |

---

## §4. Phase C–E Direct Primary-Source Reconciliations & Canonical ID Crosswalk

### 4.1 Phase C Reconciliations (`POST-CHK-E10-01` – `07`) & Phase E Verifications (`POST-REV-PR-E10-01` – `05`)
- **`POST-CHK-E10-01` (`000253` `04:25.0–04:31.5`):** Confirmed Eiko's dark bedroom blue object rests **stationary on floorboards** revealed by rightward pan (falsifying Stage 1 Principal "drifting through air"); contour favors curved blue rose petal while preserving slipper ambiguity (`ALT-E10-008`).
- **`POST-CHK-E10-02` (`cue 16` `00:37.02–00:39.02`):** Confirmed **Kamiizumi Mai (`ONSCREEN_LIP`)** via 4-frame lip check & WAV comparison (correcting Principal Choko & Critic Kyoka slips).
- **`POST-CHK-E10-03` (`cue 147` & `MUS-E10_0016`):** Confirmed **Mai (`ONSCREEN_LIP`, `000311`)** speaks `cue 147` (correcting Music Azu slip) AND confirmed **100% vocal-less off-vocal instrumental ED** (`0 ED_JP`, `r_<150=+0.999260`, `-5.65 dB` vocal band, `4.555 s` L-cut) paired w/ Empty-Maebashi visuals (`22:05–47`).
- **`POST-CHK-E10-04` (`000181` & `cue 79`):** Confirmed A-part bumper reuses **standard pear-shaped Keroppe** (correcting Visual-Acting & Critic Stage 1 skinny-bumper slips) and verified audible **`ヘーイ！Ａパートスタートー！`** (`DIV-E10-001` vs. TSV `はい`).
- **`POST-CHK-E10-05` + `POST-REV-PR-E10-02` & `03` (`1080p` Props, Clocks & Kyoka `4 fps` Strip):** Verified **`第1志望 ○○医科大学 医学科` / `総合判定 D` / verbatim `338.7185/550`** (`000241`, fixing Phase C `338/7185`), wall-clock advance **`000236` `~8:22–23 PM` -> `000394` `~10:08 PM` (`~22:08`)**, `000756` **`MAEBASHI City ホール`**, `001064` **`CAMERA AKAGI`**, `000519` slender-Azu paratext eyecatch, `seg06 20:06.3` **Choko's E06 16th-birthday cake photo (`前橋ウィッチーズ チョコちゃん おめでと!!`)**, `000970 -> 20:16.0` **Zen Eiko vanishing from her E01 starry corkboard portrait** alongside intact non-witch snapshots, `001178`/`001186` sound credits, AND exact `4 fps` Kyoka cut (`01:09.75–01:10.25` Azu's bare knees/sandals -> `01:10.50` Kyoka cut-in blink/eyes-shut -> `01:10.75–01:11.25` wide-open astonished gaze).
- **`POST-CHK-E10-06` (Shiritori, Coda & Zero Embrace):** Confirmed offscreen shiritori chain `341` Yuina -> `342` Kyoka -> `343` Choko -> **`344` Mai (`メリーゴーランド`, `DIV-E10-010`)** -> `345` Azu; verified post-wipe coda murmurs at **`21:47.1 / 21:56.0 / 21:59.5–22:00.5`** (`DIV-E10-014`); confirmed **zero group embrace** at `21:11–13`.
- **`POST-CHK-E10-07` + `POST-REV-PR-E10-04` (Cuts, Tempo & `ISL-13` Drill):** Confirmed `361` total / `294` non-OP/ED/Eyecatch cuts (`4.19 s/cut`), `「メジルシ」` bounded **`~79–81 / ~158–162 BPM`** (`0 M3`), AND `0.05 s` FFT + WAV audition verifying Pt 1's cadence decays `< -50 dB` by **`18:18.70`** before Yuina's double-gasp & **exactly two (`2`) discrete motor-on/off power-drill bursts** (`18:20.60–21.65`, `0.40 s` `-49.70 dB` pause, continuous `18:22.10–24.05` w/ mid-run bit-load pitch dip).
- **`POST-REV-PR-E10-01` (`seg01 02:53–03:17.5`):** Refuted Phase C's `7×` crimson-shop hallucination: verified **bright radiant pastel white/pink daylit shop** w/ gleaming white/turquoise counter, floated red rose petals (`02:53–03:08.5`), fist-clench dispel (`03:08.5–03:09.0`), and zero magic/light onscreen at `03:11–03:17.5`.
- **`POST-REV-PR-E10-05` (`E10_ja_cues.tsv` & `E09_exit_state.md`):** Verified Azu's retained slimming wish (`cues 211–212`) & face-exposure distress (`277–278`) + `ALT-E10-009`; separated `[MEAS]` waveform lock from `[INF]` thematic inversion vs. OST library-spotting reuse (`ALT-E10-010`); confirmed `OBS-E02_0015` does not exist in `E09_exit_state.md` (replaced w/ `E02 OBS-E02_0014`–`0018` / `E02 CAMERA AKAGI`); restored Kyoka's Yoyogi-Uehara cousin (`227–228`), Yuina's unsmiling `05:41–43` mirror reflection, E01 `09:08` pentagon callback, `MAEBASHI-V2-HYP-0016` & expanded HYP IDs.

### 4.2 Canonical Global & Unit ID Crosswalk (Continuing Cleanly From `E09_exit_state.md`)
- **Entering E09 High-Water Marks:** `CLM-0105`, `HYP-0054`, `REL-0032` (incl. `REL-0011a`/`0011b` & `REL-0026 -> 0030`), `RULE-0040`, `ETH-0036`.
- **Exiting E10 High-Water Marks:** `MAEBASHI-V2-CLM-0106`–`0118` (`+13`), `MAEBASHI-V2-HYP-0055`–`0060` (`+6`), `MAEBASHI-V2-REL-0033`–`0034` (`+2`, all `32` prior edges retained explicitly = `34` edges), `MAEBASHI-V2-RULE-0041`–`0044` (`+4`), `MAEBASHI-V2-ETH-0037`–`0040` (`+4`).
- **Unit-Local Canonical IDs:** `MAEBASHI-V2-LOC-E10_0001`–`0013` (`SPACE-E10_0001`–`0008` kept distinct), `MAEBASHI-V2-STATE-E10_0001`–`0009`, `MAEBASHI-V2-BEH-E10_0001`–`0010`, `MAEBASHI-V2-INT-E10_0001`–`0012`, `MAEBASHI-V2-VOI-E10_0001`–`0011`, `DIV-E10-001`–`017`, `MAEBASHI-V2-MUS-E10_0001`–`0016` (`ISL-01`–`14` + `T1`, `Z1`–`Z4`), `MAEBASHI-V2-OBS-E10_0001`–`0016`, `GAP-E10-01`–`09`, `MAEBASHI-V2-ENC-E10_0000` (null new encounter), `ALT-E10-001`–`010`.

---

## §5. Phase D–E Independent Critical Review Adjudication Table & Critic §0 Self-Corrections

### 5.1 Adjudication of All 10 Critic Findings (`CRIT-FIND-E10-001` – `010`)

| Finding ID | Severity | Core Issue Raised by `mw-critic-e10` | Independent Verification Route | Phase E Adjudication & Applied Fix |
|---|---|---|---|---|
| `CRIT-FIND-E10-001` | **`BLOCKING`** | Fabricated `"crimson-lit shop"` / `"swirling crimson/cyan light (03:11–18)"` across `7` sections. | `POST-REV-PR-E10-01` (`seg01` `02:53–03:17.5` `8`-frame extraction) | **`ACCEPT_IN_FULL`** — Rewrote all `7` sections across Reading & State to radiant pastel white/pink daylit shop, gleaming white/turquoise counter, floated red petals (`02:53–03:08.5`), fist-clench dispel (`03:08.5–03:09.0`), zero magic onscreen `03:11–03:17.5`. |
| `CRIT-FIND-E10-002` | `MATERIAL` | Corrupted mock exam score `338.7185/550` into nonexistent rank `338/7185`. | `POST-REV-PR-E10-02` (ultra-tight `1080p` crop on `000241`) | **`ACCEPT_IN_FULL`** — Replaced `338/7185` -> verbatim **`338.7185/550`** across all occurrences in Reading & State. |
| `CRIT-FIND-E10-003` | `MATERIAL` | Mis-timed Kyoka eyes-shut at `01:10.0` (actually Azu's calves; Kyoka cuts in `01:10.50` -> wide open `01:10.75–01:11.25`). | `POST-REV-PR-E10-03` (`4 fps` `seg01` strip `01:09.75–01:11.50`) | **`ACCEPT_IN_FULL`** — Corrected `POST-CHK-E10-05`, `OBS-E10_0004`, `LOC-E10_0001`, & State to exact `4 fps` cut sequence. |
| `CRIT-FIND-E10-004` | `MATERIAL` | Overstated `"AZU TRANSCENDS SLIMMING DEPENDENCY"`, dropping `cues 211–212`, `277–278`, & `ALT-E10-04`. | `POST-REV-PR-E10-05` (`E10_ja_cues.tsv` verbatim verification) | **`ACCEPT_IN_FULL`** — Tempered `REL-0016`, `RULE-0005`/`0016`, `STATE-E10_0002`, & `HYP-0007`; explicitly cited `cues 211–212` & `277–278` and restored `ALT-E10-009`. |
| `CRIT-FIND-E10-005` | `MATERIAL` | Dropped OST library-reuse rival for `MUS-E10_0008` <-> `MUS-E07_0017` and labeled authorial intent `MEASURED`. | `POST-REV-PR-E10-05` (frozen `obs_music_sound.md` `§5.2` check) | **`ACCEPT_IN_FULL`** — Scoped `MEASURED` strictly to `44.1 kHz` waveform identity in `MUS-E10_0008` & `CLM-0113`; restored `[INF]`/`OPEN` thematic inversion vs. OST library spotting (`ALT-E10-010`). |
| `CRIT-FIND-E10-006` | `MATERIAL` | Copied nonexistent `E02 OBS-E02_0015` `3×` outside `E09_exit_state.md`. | `POST-REV-PR-E10-05` (`E09_exit_state.md` exact scan: `0` hits) | **`ACCEPT_IN_FULL`** — Replaced all `3×` occurrences with verified `E02 OBS-E02_0014`–`0018` / `E02 CAMERA AKAGI` (`E09_exit_state.md`). |
| `CRIT-FIND-E10-007` | `MATERIAL` | Genericized Choko's E06 16th-birthday cake photo (`"phone wallpapers"`) & dropped `5` verified Stage 1 details. | `POST-REV-PR-E10-02` & `05` (`20:06.3`, `000970` vs. `20:16.0`, `000394`, `000519`, `cues 227–228`) | **`ACCEPT_IN_FULL`** — Restored Choko's E06 16th-birthday cake photo, Zen Eiko vanishing from E01 corkboard portrait + intact non-witch photos, Kyoka's Yoyogi-Uehara cousin (`227–228`), `000394` `~10:08 PM` clock, `000519` slender-Azu paratext proof, Yuina's unsmiling `05:41–43` mirror gaze, & E01 `09:08` pentagon callback. |
| `CRIT-FIND-E10-008` | `MINOR` | Claimed `"3 power-drill bursts"` that `"abort 「メジルシ」 Pt 1"` (`ISL-13`). | `POST-REV-PR-E10-04` (`0.05 s` RMS/`>3 kHz` FFT + direct WAV audition) | **`ACCEPT_IN_FULL`** — Corrected to **exactly `2` discrete power-drill bursts** (`18:20.60–21.65`, `-49.70 dB` pause, continuous `18:22.10–24.05` w/ mid-run pitch dip) *after* Pt 1 faded `< -50 dB` at `18:18.70`. |
| `CRIT-FIND-E10-009` | `MINOR` | `HYP-0056` `"shedding blue rose"` self-contradiction; `20:00–02` vs. `20:03.8` conflation; `cue 234` vs. `231–234`; omitted `HYP-0016` & shorthand HYP IDs. | `POST-REV-PR-E10-05` (cross-section & `E09_exit_state.md` audit) | **`ACCEPT_IN_FULL`** — Harmonized `HYP-0056` to stationary floor petal/object (`ALT-E10-008`), separated `20:00–02` & `20:03.8`, fixed `cues 231–234`, added `MAEBASHI-V2-HYP-0016`, & expanded all grouped HYP IDs. |
| `CRIT-FIND-E10-010` | `MINOR` | Handoff §15.6 closure & omitted `001178`/`001186` sound-production staff credits. | `POST-REV-PR-E10-02` (`1080p` `001178` & `001186` direct check) | **`ACCEPT_IN_FULL`** — Closed §15.6 sample findings & appended full verified `001178`/`001186` sound-production credits in Reading `§10.1` & State `§2.1`. |

### 5.2 Transparent Critic §0 Self-Corrections (Confirming Phase C Candidate)
During `POST-EXPOSURE` primary-source auditing, `mw-critic-e10` honestly retracted **5 Stage 1 errors** in its own frozen log, independently corroborating Phase C Candidate on: **(1)** A-part bumper `000181` = reused **standard pear-shaped Keroppe** (`POST-CHK-E10-04`); **(2)** cold-open `cue 16` = **Kamiizumi Mai (`ONSCREEN_LIP`, `POST-CHK-E10-02`)**, NOT Kyoka; **(3)** offscreen train shiritori **`343` Choko / `344` Mai (`メリーゴーランド`, `DIV-E10-010`, `POST-CHK-E10-06`)**, NOT Mai-before-Choko; **(4)** `21:48.200–22:00.435` = distinct **novel solo fingerpicked acoustic guitar (`MUS-E10_0015`)** handing off at `22:00.435` to exact `4.555 s` off-vocal ED L-cut (`MUS-E10_0016`); and **(5)** `1080p` verifications of `001192` **`文真堂書店`**, `001064` **`CAMERA AKAGI`**, `000327` `5` simmered croquettes, `000756` **`MAEBASHI City ホール`**, and `000251`/`000253` stationary floor blue rose petal (`POST-CHK-E10-01`).

---

## §6. Handoff §15.6 Named-Subject, Uncredited `[UNK]` & Artifact Hygiene Receipt

- **Named-Subject & Referential Clarity (`PASS`):** All established recurring subjects use canonical names (`Akagi Yuina`, `Niisato Azu`, `Kitahara Kyoka`, `Mitsumata Choko`, `Kamiizumi Mai`, `Zen Eiko`, `Keroppe`, `ユイナの母`, `近所のおばあちゃん`, `栄子の母`). Uncredited/silent figures remain strictly bounded as `[UNK]` (`18:20` construction worker, silent park-vignette Mitsumata family, Choko's `[REP]` young-carer homework peer group, unnamed transit/arcade bystanders). Zero `UNNECESSARY_GENERICIZATION`, zero `AMBIGUOUS_REFERENT`, zero `INCORRECT_IDENTITY_OR_ATTRIBUTION` remaining post-Phase E.
- **Unresolved Unknowns Honestly Preserved (`[UNK]`):** Zen Eiko's exact `"私の願い"`, Day 2 actions (`GAP-E10-09`), & `000394` dark desk booklet; scope of `RULE-0040` outside the five witches (`ユイナの母` recall, Yua `熊井` DM persistence); contents/post-wipe state of the `4` distributed photo envelopes (`16:51`); Azu's unseen E06 birthday gift (`HYP-0035`); mock exam month digit (`2025/〇/15`); Yuina's phone case prefix (`...riends!`); finger-occluded Kyoka shooting-star phone sticker at `20:03.8` (`000956`); and Keroppe's biological/mechanical origin.
- **Automated Hygiene Verification (All 3 Final Published Candidates):** UTF-8 no BOM, strict LF (`\n`, `0` `\r`), `0` trailing whitespace, `0` private local drive paths or internal workspace prefixes, `0` transient diagnostic helper filenames, `0` host-harness telemetry strings in Reading or Cumulative State, `0` residual crimson-shop / `338/7185` / `OBS-E02_0015` defects outside audit tables, `draft_noncurrent` frontmatter quartet verified verbatim in all 3 files, and `E01`–`E09` Frozen Deltas + non-HYP rows in `MAEBASHI_V2_INDEPENDENT_STATE.md` verified **100% byte-for-byte verbatim** against `E09_exit_state.md`.

---

## §7. E09 -> E10 Prospective Delta, Active 4-Tier Knowledge Walls & Final Published Candidate Hashes

- **Key E09 -> E10 Prospective State Shifts:** Zero-rewind 24-hour countdown (`000236` `~8:22–23 PM` -> `000394` `~10:08 PM` -> Day 2 night); Eiko's effortless pastel-shop rose-petal control (`02:53–03:09`), `"ありんこ"` recoil, & trashed `D`-grade `○○医科大学 医学科` (`338.7185/550`) maternal mockery; Yuina's `"ウザったい"` / late-grandfather `LATE DISCLOSURE`, reciprocal care principle (`cue 198`), & red-lit home darkroom (`000509`/`000515`); **Azu voluntarily breaking `CLM-0028` (`08:43`)** & completing her first daylight Maebashi walk (`11:27–21:46`, retaining slimming wish `cues 211–212` `ALT-E10-009`); Kyoka (`推し -> 市長`, diegetic shooting-star case `000580`), Mai (Yua `熊井` DM decentering, `なるべく100点`), & Choko (Grandmother outdoors, `知代子ちゃん` peers); two-part non-diegetic `「メジルシ」` (`M2` null `M3`) split by `< -50 dB` fade + two-burst drill (`ISL-13`); **onscreen execution of `RULE-0040` memory erasure (`21:12.00–21:12.50`)** & selective trace deletion (`RULE-0044`) turning all 5 into polite strangers outside shuttered **`CAMERA AKAGI`** (`001064`) while leaving Yuina holding her **solo-cropped yukata selfie (`001116`)** into a **100% off-vocal ED (`MUS-E10_0016`) + Empty-Maebashi Visual Variant #2 (`22:05–47`)**; newly locked pre-E11 hypotheses **`MAEBASHI-V2-HYP-0055`–`0060`**.
- **Active 4-Tier Knowledge-Boundary Walls Exiting `MAEBASHI-E10` (Entering `MAEBASHI-E11`):**
  1. **Tier 1 (Viewer-Only + Private Actors):** Eiko's trashed `○○医科大学 医学科 D` exam (`338.7185/550`), closed-door maternal mockery, stationary floor blue petal/object (`000253`), & `"ありんこ"` flinch; Keroppe's `10×` blue back zipper, `20,000 マポ` solo quota, & `"ハーブ/ありんこ"` framing; Yua's E05 bear charm (`001356`); E09's `19:22.3` doorway sighting (`001036`); AND **all E01–E10 witchcraft & peer-bond history (now Viewer-Only relative to the 5 memory-wiped witches!)**.
  2. **Tier 2 (Partial-Teammate / Household / External):** `ユイナの母`'s sleepover recollection & Yua's `熊井` DM (post-wipe retention **`[UNK]`**); Choko's non-magical household & `ヤングケアラー` peer group (`知代子ちゃん`); pre-wipe undisclosed Azu E04 `2 マポ` `大好きな友達` & Kyoka E07 `-60 マポ` raids.
  3. **Tier 3 (Carried-Forward Open Mysteries — Unknown Even to Viewer):** Eiko's exact `"私の願い"` & entire Day 2 actions (`GAP-E10-09`); contents/post-wipe fate of the `4` distributed photo envelopes (`16:51`); Keroppe's anatomical/institutional origin; Azu's unseen E06 birthday gift (`HYP-0035`); deferred Mogutan & Kitahara parental pushback.
  4. **Tier 4 (Broken in E10 -> Severed at `21:12` + Physical Breach Anomaly):** `CLM-0028`, Yuina's `"ウザったい"` history, Mai's Yua DM, & Choko's peer group all broke team-wide (`07:27–16:30`) before **`RULE-0040` wiped 5/5 witches' episodic recall at `21:12`**, leaving Yuina visibly confronting surviving solo-cropped print **`001116`** (`21:47–22:00`).
- **Final Published Candidate Artifact Digests (`MAEBASHI-E10`):**
  - `MAEBASHI_V2_E10_INDEPENDENT_AV_READING.md`: **`136,692` bytes**, **`468` lines**, SHA-256 `575d438777b36a1ede2ef428df76f57b989d19ba62beab9d892d6e41d2044658`
  - `MAEBASHI_V2_INDEPENDENT_STATE.md` (`E01`–`E10` Cumulative): **`478,219` bytes** (`+52,477 B` / `+51.2 KB` E10 delta; `E01`–`E09` Frozen Deltas 100% verbatim), **`1,094` lines**, SHA-256 `501c03c265b5192c3b5c81de5b7243fc353146f275229f6b326986080ac6bb76`
  - `MAEBASHI_V2_E10_UNIT_TRANSACTION.md`: This closeout audit record (final byte/line/SHA-256 reported in Coordinator closeout receipt).

---

## §8. Formal Run-Local Closeout Decision

- **Closeout Decision:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`**
- **Authority Boundary:** `status: draft_noncurrent` (`do_not_use_as_current_authority: true`). Strictly confined to blind independent run `MAEBASHI-V2-IND-AV-01`; does NOT supersede any non-run repository baseline.
- **Next Permitted Sequential Unit:** **`MAEBASHI-E11`** (entering strictly from `MAEBASHI_V2_INDEPENDENT_STATE.md` / `E10_exit_state.md` after Coordinator freeze/promotion).
