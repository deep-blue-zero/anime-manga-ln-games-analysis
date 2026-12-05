---
title: "Maebashi Witches Episode 09 — V2 Independent Run Unit Transaction & Closeout Audit"
series: MAEBASHI
unit_id: MAEBASHI-E09
episode: E09
episode_title_ja: "第9話 前橋ウィッチーズは永遠不滅"
run_id: MAEBASHI-V2-IND-AV-01
artifact_id: MAEBASHI_V2_E09_UNIT_TRANSACTION
artifact_type: independent_unit_transaction
generation: V2
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
decision: ACCEPTED_WITHIN_INDEPENDENT_RUN
next_permitted_unit: MAEBASHI-E10
integrator: mw-principal-e09
stage1_freeze_utc: "2026-12-05T17:01:38Z"
blind_order_achieved: true
source_boundary: "TV Episode 09 (MAEBASHI-E09-RAW-WEBRIP 00:00:00.000–00:23:34.700 audited ceiling / main narrative ends 1415.030 s; quarantined next-episode preview >= 1415.030 s strictly uninspected; zero V1, external, or E10+ exposure)"
date: "2026-12-05"
---

# `MAEBASHI-E09` — Independent Run Unit Transaction & Phase E Closeout Audit (`MAEBASHI-V2-IND-AV-01`)

---

## §1. Source-Binding, Clean-Media Split & Quarantine Hash Manifest

| Bound Artifact / Witness | Scope & Boundary | Exact Verification Metrics & SHA-256 Digest |
|---|---|---|
| `MAEBASHI-E09-RAW-WEBRIP` | Main narrative `00:00:00.000`–`00:23:35.030`; audited clean ceiling `< 1414.700 s`; next-episode preview `>= 1415.030 s` strictly quarantined & untouched | `b7771796cb88a324831a88c6a9d05ec56142978f5086ee35dbb15468b088fcf5` |
| `probe_00m00s_00m30s.mp4` | Mandatory entering capability probe (`00:00:00.000`–`00:00:30.030`, inspected FIRST before `seg01`–`seg06`) | `9d63bc8179018ad4cd12c338c7fb142ba40cc236e9e6f80c6b08445b445c528a` |
| `seg01` – `seg06` (`1280x720` H.264 + AAC `44.1 kHz` 2ch) | Chronological continuous-AV viewing (`00:00:00.000`–`00:23:35.047`; `10 s` segment overlaps; `0.000 s` offset vs. raw MKV & TSV) | Verified via `E09_segments_manifest.json` (`preview_quarantined: true`) |
| `E09_ja_cues.tsv` | Preview-filtered Japanese text witness (`501` main cues: `421 Dial_JP`, `47 OP_JP`, `23 IN_JP_EP09`, `10 ED_JP`) | `383e9c4686307b6a8851ccb3336fdbbf09ad70f3967227fb0508fbc2b5f8b75f` |
| `E09_frames_index.tsv` | Preview-filtered `1080p` frame manifest (`802` rows strictly `< 1414.700 s`; `384` `shot_change` events; max `1411.702 s`) | `2847f74adadfd7ccc543ea68eb71baefdd420ecf0cc7560ff14b19084cb658fe` |
| `E09_audio_no_preview.wav` | Preview-stripped lossless Japanese audio (`1415.024 s`, `44.1 kHz` 2ch PCM) | `e2e10e8a5afe6705b2af79b0396ea3ee9d5a80ba33ffc75dc7c650e6c3e46bae` |
| `MAEBASHI_V2_BLIND_WORKER_PACKET.md` | Neutral Worker Packet v2.0 (protocol authority) | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` |
| `E08_exit_state.md` | Entering blind cumulative state strictly through `MAEBASHI-E08` (`370,717 B`, `895` lines) | `2608b88595e46462976f848cee4c2ac17bdcbdaa7fa0e78a9da303c77e83598d` |

---

## §2. Stage 1 Blind Execution-Profile, Freeze & Telemetry-Separation Receipt

- **Stage 1 Freeze Receipt:** `freeze_utc: 2026-12-05T17:01:38Z` | `all_isolated: true` | `violations: 0` | `177` total independent source reads across all 5 blind Stage 1 logs.
- **Strict Telemetry-Separation Governance:** Coordinator host-transcript runtime metadata below is recorded **exclusively in §2 of this Unit Transaction record**. Neither `MAEBASHI_V2_E09_INDEPENDENT_AV_READING.md` nor `MAEBASHI_V2_INDEPENDENT_STATE.md` contains any host-harness model string; all worker self-reported model/effort fields remain strictly `UNKNOWN`.
- **Coordinator Host-Transcript Runtime Audit:** `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond suffix `UNKNOWN`; worker self-reported model/effort strictly `UNKNOWN`).

| Worker ID & Role | Frozen Stage 1 Deliverable | Lines / Bytes | Independent Reads / Violations | Verified SHA-256 Digest |
|---|---|---:|---:|---|
| `mw-principal-e09` (Principal AV Analyst & Run Integrator) | `obs_principal.md` | `330` / `81,442 B` | `24` / `0` | `c025fd349cd70fd8d7fb7a12a1e94bccacd2e47fd42f30fcd51177af6ced067b` |
| `mw-jp-voice-char-e09` (JP Language, Voice & Character) | `obs_jp_voice_char.md` | `302` / `85,386 B` | `39` / `0` | `4d3d19350df84025a891b6a021a2e4168afbfc829e7f19104c9dec396fc32e1f` |
| `mw-music-sound-e09` (Music & Sound Dramaturgy) | `obs_music_sound.md` | `354` / `70,719 B` | `56` / `0` | `cfc57b6696299a1dc3cd3cf6114f8be85d8edbec3e56b2ab46ced25010068c7d` |
| `mw-visual-acting-e09` (Visual Direction & Embodied Acting) | `obs_visual_acting.md` | `291` / `54,929 B` | `30` / `0` | `7ac667a56eb8039e3781316f4f08cc1c3b92a051a51092959e5170ffc3edb718` |
| `mw-critic-e09` (Independent Critical Reviewer, Pre-Exposure) | `obs_critic_pre_exposure.md` | `235` / `53,893 B` | `28` / `0` | `cd81974001109d9a40f3408d0e50916a1f62c964a9b977f7c875ef3a0042c106` |

- **Phase C Candidate Receipt:** `candidate_reading_e09.md` (`385` lines / `104,639 B`, SHA-256 `3f14f50ebc47b0b680c3ae41d97a5997a8066f5a40920c40bc46bbe4efd97c05`).
- **Phase D Independent Critical Review Receipt:** `critic_review_post_exposure.md` (`254` lines / `44,163 B`, SHA-256 `9aeb7b88c3fbf14f06e2987a2479d8d7dbe3e2584b79b8d0f81c03bca09f263c`, verdict `RETURN_FOR_REVISION`: `0 BLOCKING`, `4 MATERIAL`, `4 MINOR`).

---

## §3. Channel Coverage, Entering Capability-Probe & Calibration Matrix

| Analytical Channel | Requirement | Status | Verified Coverage & Precision Notes |
|---|---|---|---|
| Continuous Synchronized AV (`probe` + `seg01`–`seg06`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | All 5 Stage 1 workers verified entering `probe_00m00s_00m30s.mp4` (`1.0`–`~2 fps`, `>= 3` synchronized visible-to-audible links) BEFORE watching `seg01`–`seg06` in strict chronological source order (`00:00:00.000`–`00:23:35.030`, `0.000 s` drift across beginning/middle/end anchors). |
| Japanese Text Witness (`E09_ja_cues.tsv`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | All `501` main cues audited verbatim; `DIV-E09-001`–`018` catalogued (incl. `DIV-E09-005` Eiko sigh, `DIV-E09-006` `9.15 s` uncaptioned `"Don't think! Feel!"` ×3, `DIV-E09-010` `前、市長`, `DIV-E09-013`/`014` coup vocalizations). |
| Lossless Audio & Quantitative Acoustics (`E09_audio_no_preview.wav`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | Full `18`-cue partition (`1414.700 s`), `147.95 ± 0.3 BPM`, `11` cross-episode waveform locks (incl. `E01 @05:27.3` takeover `r=+0.5289` & `E08 @15:09.5` phase-locked duck `r=+0.7935`/`+0.7109`), `< 150 Hz` `4.555 s` ED L-cut (`r_<150=+0.9999`), F0/centroid metrics, `ISL-01`–`15`, `Z1`–`Z4`. |
| `1080p` Stills & Subsecond Frame Verification (`E09_frames_index.tsv`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | Targeted `1080p` zooms & subsecond checks strictly `< 1414.700 s` across registers (`000212`/`000529`/`001100`), Azu arrival/realization (`001142`/`001146`/`001147`), Keroppe zipper/pupils/snap (`000550`/`000858`/`001166`/`001175`), `1-C` retractions (`000648` vs. `11:33.60`), props (`000010`/`000449`/`000803`/`001186`/`16:50`), & credits (`001195`–`001249`). |
| Next-Episode Preview (`>= 1415.030 s`) | `OUT_OF_SCOPE` | `NOT_APPLICABLE` | Strictly quarantined and uninspected across all Phases A–E (`0` breaches). |

---

## §4. Phase C–E Direct Primary-Source Reconciliations & Canonical ID Crosswalk

### 4.1 Phase C Reconciliations (`POST-CHK-E09-01` – `08`) & Phase E Verifications (`POST-REV-PR-E09-01` – `05`)
- **`POST-CHK-E09-01` (`000661` `11:42.8`):** Confirmed **`チョコの祖母`** (revising Principal Stage 1 `チョコの母`; Mother spoken-only in E09).
- **`POST-CHK-E09-02` (`001100` `20:38.99` + `seg06`):** Confirmed stationary pre-drain cyan **`22020`** (`-1,000 マポ` offscreen indoor-festival fee across `GAP-E09-08`) -> full verified ledger `01150 -> 22800 -> 23000 -> 23020 -> 22020 -> 00000`.
- **`POST-CHK-E09-03` + `POST-REV-PR-E09-02` (`001142` `21:07.35`, `001146`/`001147` `21:10.0–10.33`, `seg06`):** Confirmed Azu lands **already visibly reverted fuller** on Yuina's bed at `21:07.35` (`RULE-0005`, `0` morphological change at `21:09.8–21:10.4`), experiences delayed shocked palm realization (`21:09.85–21:10.40`), and pulls Yuina's quilt completely over herself (`21:10.68 -> 21:10.95`) while all 4 teammates face away (`~3.6 s` unobstructed exposure window; pale cyan background shimmer confirmed as static window crystal chimes).
- **`POST-CHK-E09-04a–d` (Isolated WAVs + `seg02 04:02.8` + `001178`):** `cue 116` (`04:02.14`) = **Azu (`OFFSCREEN_TIMBRE`, Mai mouth shut)**; `cue 260` (`11:18.76`) = **Azu**; `cue 488` (`21:50.10` `そんな`) = **Yuina (`OFFSCREEN_TIMBRE`, `469.1 Hz`, Azu mouth hidden behind quilt `001178`)**; `cue 202` (`08:53.36`) = **Azu (`TIMBRE_ONLY_DISTANT_WIDE`)**.
- **`POST-CHK-E09-05a–d` + `POST-REV-PR-E09-05` (`1080p` Crops):** `000010` = exact **`21` table prints**; `001186` = exact **`8` desk prints (`7` in `001189`) + `5` nail polish bottles + framed E01 grandfather photo**; `000803` `花火大会MAP` = `上毛大橋`/`大渡橋`/`中央大橋`, `駅`, `ここで見る👀`, `6` stalls; `000449` Azu banner = **`元気 [右端切れ] 出してこ[!]`** (correcting `出してけ！`, dropping unverified `アゲアゲ`); `000858` Keroppe pupils = **static boxy dark-teal `S`-shaped sideways-squint pupils** (refuting `"lightning pupils"`); `000648` (`11:30.00`, pre-retraction) vs. `seg03 11:33.60` (`3` full bars + `1` top-clipped `…した` bar = **`4` retractions**); `seg05 16:50.50` = **Gunma *yakimanju*-style skewers**; `000657` = shuttered **`AKAGI`** (distinct from E02 `CAMERA AKAGI`, pedestrians `[UNK]`); `001238` = **`橋浦優和 / 原田 杜 / 藤田朱美 / 飯塚弘一 / 渡邉しのぶ`** (fixing 1 kanji slip each in Principal & Visual-Acting).
- **`POST-CHK-E09-06` (`cue 281` WAV):** Confirmed **`前、市長 [Kyoka] が持ってきたルバーブ`** (`/ma-e, shi-chō/`, `/b/` not `/v/`, `DIV-E09-010`).
- **`POST-CHK-E09-07` (`000515`–`000517` + WAV):** Refuted Music-Sound's `08:38` Eiko-cheer claim (Eiko stays unsmiling/clinging stiffly; `08:43.5` is a festival *kakegoe* synced to the 5 witches' pose, strengthening bounded `M2` null `M3`).
- **`POST-CHK-E09-08` + `POST-REV-PR-E09-01` (WAV RMS + `seg05`):** Confirmed exact **`4.555 s` pre-visual ED L-cut** (`22:00.519 -> 22:05.074`, `r_<150=+0.9999`) AND corrected Music-Sound's third scene-label error (`MUS-E09_0014` `0.60 s` hard-duck at `16:37.50–16:38.10` `-67.39/-68.63 dBFS` aligns to **Azu's pre-typing hesitation** `2.5 s` before `cue 387` `なんか熱っぽいかも` and `6.0 s` before Choko's `16:43.57` alert `cue 389`).
- **`POST-REV-PR-E09-03` & `04` (`E08_exit_state.md` & `E09_ja_cues.tsv`):** Verified `岸田勇気` spine already restored in E08 `「Meteor Shower」` (so E09 *continues* it), restored split edges `MAEBASHI-V2-REL-0011a`/`0011b` (`c109`/`c484`), restored omitted active hypotheses (`HYP-0035`, `HYP-0010`, `HYP-0015`, `HYP-0028`, `0007`/`0016`/`0022`), logged Eiko's E08 Coda B flyer omission (`c132–133`), and verified exact `Dial_JP` counts (`21` `"無理"` = **`13` Azu**, `3` Keroppe, `2` Choko, `2` Mai, `1` Eiko; Eiko polite-phase `"私"` `4×` across `04:58–13:54` + `5th` at `c468`).

### 4.2 Canonical Global & Unit ID Crosswalk (Continuing Cleanly From `E08_exit_state.md`)
- **Entering E08 High-Water Marks:** `CLM-0093`, `HYP-0048`, `REL-0031`, `RULE-0034`, `ETH-0032`.
- **Exiting E09 High-Water Marks:** `MAEBASHI-V2-CLM-0094`–`0105` (`+12`), `MAEBASHI-V2-HYP-0049`–`0054` (`+6`), `MAEBASHI-V2-REL-0032` (`+1`, with all 31 prior edges including split `REL-0011a`/`0011b` retained), `MAEBASHI-V2-RULE-0035`–`0040` (`+6`), `MAEBASHI-V2-ETH-0033`–`0036` (`+4`).
- **Unit-Local Canonical IDs:** `MAEBASHI-V2-LOC-E09_0001`–`0014` (`SPACE-E09_0001`–`0009` kept distinct), `MAEBASHI-V2-STATE-E09_0001`–`0007`, `MAEBASHI-V2-BEH-E09_0001`–`0008`, `MAEBASHI-V2-INT-E09_0001`–`0007`, `MAEBASHI-V2-VOI-E09_0001`–`0008`, `DIV-E09-001`–`018`, `MAEBASHI-V2-MUS-E09_0001`–`0018` (`ISL-01`–`15`, `Z1`–`Z4`), `MAEBASHI-V2-OBS-E09_0001`–`0012`, `GAP-E09-01`–`10`, `MAEBASHI-V2-ENC-E09_0001`, `ALT-E09-001`–`008`.

---

## §5. Phase D–E Independent Critical Review Adjudication Table & Critic §0 Self-Corrections

### 5.1 Adjudication of All 8 Critic Findings (`CRIT-FIND-E09-001` – `008`)

| Finding ID | Severity | Core Issue Raised by `mw-critic-e09` | Independent Verification Route | Phase E Adjudication & Applied Fix |
|---|---|---|---|---|
| `CRIT-FIND-E09-001` | `MATERIAL` | `MUS-E09_0014` `0.60 s` hard-duck (`16:37.50–16:38.10`) misattributed to Choko's `16:43.57` alert (`6.0 s` later). | `POST-REV-PR-E09-01` (`0.25 s` WAV RMS + `seg05 16:37.75` vs. `16:43.80` + TSV `c387`–`389`) | **`ACCEPT_IN_FULL`** — Re-anchored duck to Azu's pre-typing hesitation `2.5 s` before `cue 387` (`なんか熱っぽいかも`, retaining verbatim TSV text) across `LOC-E09_0011`, §7.1, `MUS-E09_0014`, §11, & State. |
| `CRIT-FIND-E09-002` | `MATERIAL` | Body text said Azu reverted on-camera (`21:09.8–21:10.95`), contradicting `POST-CHK-E09-03` & `001142` (`21:07.35`). | `POST-REV-PR-E09-02` (`1080p` side-by-side crops `001142` `21:07.35` vs. `001146` `21:10.00`) | **`ACCEPT_IN_FULL`** — Harmonized Synopsis, `POST-CHK-E09-03`, `LOC-E09_0013`, `CLM-0099`, `STATE-E09_0001`, Tier 1 wall, `OBS-E09_0011`, `ALT-E09-005`, & State: already visibly fuller on arrival `001142` (`21:07.35`), shocked realization `21:09.85–21:10.40`, quilt dive `21:10.95` (`~3.6 s` window). |
| `CRIT-FIND-E09-003` | `MATERIAL` | Omitted active carried-forward open hypotheses in §10.1 (`HYP-0035`, `HYP-0010`, `HYP-0015`, `HYP-0028`, plus `0007`/`0016`/`0022`). | `POST-REV-PR-E09-03` (deterministic `E08_exit_state.md` `HYP-0001`–`0048` audit) | **`ACCEPT_IN_FULL`** — Added explicit E09 adjudications/cross-references for all 7 IDs in Reading §10.1 and Cumulative State §1.3 & §9. |
| `CRIT-FIND-E09-004` | `MATERIAL` | Claimed E09 *"restores `岸田勇気`"* (already restored in E08), collapsed `REL-0011a`/`0011b` & dropped `c109`/`c484`, and omitted Eiko's E08 Coda B flyer omission (`04:39`). | `POST-REV-PR-E09-03` (`E08_exit_state.md` L365/L892/L652–653 + `E09_ja_cues.tsv` `c109`/`c132–133`/`c484`) | **`ACCEPT_IN_FULL`** — Updated `MUS-E09_0008` to *continues* `岸田勇気`, restored split `MAEBASHI-V2-REL-0011a`/`0011b` w/ `c109`/`c484`, and logged Eiko's `04:39` flyer omission across Synopsis, `LOC-E09_0005`, `STATE-E09_0006`, Tier 1 wall, `ALT-E09-001`, & State. |
| `CRIT-FIND-E09-005` | `MINOR` | `"無理"` Azu count (`14` vs. `13`) & Eiko polite-phase `"私 4×"` window (`04:19–06:24` vs. `04:19–15:00`). | `POST-REV-PR-E09-04` (deterministic `E09_ja_cues.tsv` `Dial_JP` scan) | **`ACCEPT_IN_FULL`** — Fixed to exact **`13` Azu** (`13/3/2/2/1` of `21`) and Eiko `"私"` `4×` across **`04:58–13:54` (within `04:19–15:00`)** + `5th` at `c468` in `VOI-E09_0002`/`0003` & State §4.10. |
| `CRIT-FIND-E09-006` | `MINOR` | `DIV-E09-009` cited `3` retraction banners on `000648` (which is pre-retraction; `11:33.60` has `4` bars). | `POST-REV-PR-E09-05` (`000648` vs. `seg03 11:33.60` full phone crop) | **`ACCEPT_IN_FULL`** — Separated `000648` (`11:30.00`, pre-retraction) from `seg03 11:33.60` (`3` full bars + `1` top-clipped `…した` bar = `4` retractions matching `4` pops) in `DIV-E09-009`, `REL-0032`, & State. |
| `CRIT-FIND-E09-007` | `MINOR` | `000449` Azu banner `出してけ！`/`アゲアゲ` & `000858` Keroppe `"lightning pupils"`. | `POST-REV-PR-E09-05` (`1080p` centered crops `000449` & `000858`) | **`ACCEPT_IN_FULL`** — Fixed `000449` Azu banner to **`元気 [右端切れ] 出してこ[!]`** and replaced `"lightning pupils"` everywhere with **static boxy dark-teal `S`-shaped sideways-squint pupils (`000858`, `15:55.66–15:56.35`)**. |
| `CRIT-FIND-E09-008` | `MINOR` | `000010` exact `21` prints (vs. `~20+`), `16:50` Gunma *yakimanju*-style skewers dropped, `000657` `AKAGI` needed disambiguation from `CAMERA AKAGI`. | `POST-REV-PR-E09-05` (`000010` count, `seg05 16:50.50` crop, `000657` inspection) | **`ACCEPT_IN_FULL`** — Tightened `000010` to exact `21` prints, restored Gunma *yakimanju*-style skewers at `16:50`, and explicitly bounded `000657` `AKAGI` as distinct from E02 `CAMERA AKAGI` (pedestrians unnamed `[UNK]`). |

### 5.2 Transparent Critic §0 Self-Corrections (Confirming Phase C Candidate)
During `POST-EXPOSURE` primary-source auditing, `mw-critic-e09` logged **5 transparent self-corrections** of its own blind Stage 1 log, independently corroborating the Phase C Candidate on: **(1)** cold-open `cues 1–2` = **Yuina (`OFFSCREEN_TIMBRE` J-cut)**, NOT Azu; **(2)** `cue 281` = **`前、市長 [Kyoka]`** (`POST-CHK-E09-06`), NOT `マイ市長`; **(3)** opening `22800` (`000212`) & stationary pre-drain `22020` (`001100`, `POST-CHK-E09-02`, `-1,000 マポ` indoor festival fee); **(4)** bedroom wall banner **`I LOVE ♥ GUNMA`** (`001160`), NOT `I IOVE`; and **(5)** `< 150 Hz` exact **`4.555 s` pre-visual ED L-cut** (`22:00.519 -> 22:05.074`, `POST-CHK-E09-08`).

---

## §6. Handoff §15.6 Named-Subject, Uncredited `[UNK]` & Artifact Hygiene Receipt

- **Named-Subject & Referential Clarity (`PASS`):** All established recurring subjects use canonical names (`Akagi Yuina`, `Niisato Azu`, `Kitahara Kyoka`, `Mitsumata Choko`, `Kamiizumi Mai`, `Zen Eiko`, `Keroppe`, `チョコの祖母`). Uncredited/silent figures remain strictly bounded as `[UNK]` (`1-Cクラス(38)` handles `MIKA` & `ゆりり`, faceless `栄子の母` vignette, `000657` generic pedestrians, cram-school classmates). Zero `UNNECESSARY_GENERICIZATION`, zero `AMBIGUOUS_REFERENT`, zero `INCORRECT_IDENTITY_OR_ATTRIBUTION` remaining post-Phase E.
- **Unresolved Unknowns Honestly Preserved (`[UNK]`):** Zen Eiko's exact `"私の願い"` (`cue 468`), in-story cumulative customer count across `GAP-E06-01` & `GAP-E09-01`, Azu's school name (`1-C` only), Azu's unseen E06 birthday gift (`HYP-0035`), Yuina's dim bedroom corkboard center (`001142`), itemized split of the `-1,000 マポ` festival fee (`GAP-E09-08`), and Keroppe's biological/mechanical anatomy.
- **Automated Hygiene Verification (All 3 Final Published Candidates):** UTF-8 no BOM, strict LF (`\n`, `0` `\r`), `0` trailing whitespace, `0` private local drive paths or internal workspace prefixes, `0` transient diagnostic helper filenames, `0` host-harness telemetry strings in Reading or Cumulative State, `draft_noncurrent` frontmatter quartet verified verbatim in all 3 files, and `E01`–`E08` Frozen Deltas + non-HYP rows in `MAEBASHI_V2_INDEPENDENT_STATE.md` verified **100% byte-for-byte verbatim** against `E08_exit_state.md`.

---

## §7. E08 -> E09 Prospective Delta, Active 4-Tier Knowledge Walls & Final Published Candidate Hashes

- **Key E08 -> E09 Prospective State Shifts:** Multi-week late-August boom (`01150 -> 22800 -> 23000 -> 23020 -> 22020 [-1,000] -> 00000`); Azu's moral refusal of Keroppe's rain curse (`-12.6` st) & upright smiling *teru teru bōzu* (`16:11`); non-coercive indoor fireworks (`理由とかいいから`) & diegeticized OP `02:47` selfie (`20:08–09`); Zen Eiko's misdiagnosed `+20` bounded-`M2` `「MATSURI day PARTY!!」` recital, awakened superior aptitude, silent `19:22.3` doorway sighting (`001036`), and hostile `22020 -> 00000` shop coup expelling all 5 witches into Yuina's bedroom; severed futon-closet portals; skinny Keroppe (`21:20.5`, 9th blue zipper) disclosing the **24-hour memory-erasure failure penalty (`RULE-0040`)**; newly locked pre-E10 hypotheses **`MAEBASHI-V2-HYP-0049`–`0054`**.
- **Active 4-Tier Knowledge-Boundary Walls Exiting `MAEBASHI-E09` (Entering `MAEBASHI-E10`):**
  1. **Tier 1 (Viewer-Only + Private Actors):** Azu's fuller real body (`CLM-0028`, already reverted on arrival `001142` `21:07.35` -> quilt dive `21:10.95` while teammates faced away across `~3.6 s`, now physically trapped!); Azu's `1-C` exclusion (`000648` -> `11:33.60`), water lunch (`000670`), weather-doll flip, & rain-curse refusal; Eiko's E08 Coda B flyer (omitted `04:39`) & `19:22.3` doorway sighting (`001036`); Eiko's exact `"私の願い"` (`[UNK]` even to Viewer); carried-forward Kyoka E07 `-60 マポ` raids & parental eavesdropping, Yuina `-70` drop, Yua `001356`, E06 `000588`, & parental ignorance.
  2. **Tier 2 (Partial-Teammate / Household):** Kyoka's E06 home-escape wish (`Yuina-only` unless E08 beam #2 `[UNK]`); all 5 households ignorant of witchcraft (`RULE-0033`).
  3. **Tier 3 (Intra-Team Asymmetries):** All 4 teammates now openly know **that** Azu refuses to leave the shop (`17:04–28`) without knowing **why** (`CLM-0028`); Azu E04 `大好きな友達` (Mai unaware); Mai E05 canal details (Azu/Choko unaware); unitemized `-1,000` festival split.
  4. **Tier 4 (Team-Public — Newly Broken):** Eiko's return, exam/parental dread, Keroppe visibility, superior aptitude, trial, hostile `22020 -> 00000` coup, severed futon-closet portals, skinny Keroppe, & 24-hour memory-erasure penalty (`RULE-0040`); Kyoka `"市長"` & `生徒会長選挙`; Mai `ゲーム実況`; Yuina `"ずっとここで"` plea (`19:34`).
- **Final Published Candidate Artifact Digests (`MAEBASHI-E09`):**
  - `MAEBASHI_V2_E09_INDEPENDENT_AV_READING.md`: **`114,134` bytes**, **`399` lines**, SHA-256 `aa9c4f1ed0bdd19831b7a0f79edba288a671f70bde4ce403cc0b0c3b9531d760`
  - `MAEBASHI_V2_INDEPENDENT_STATE.md` (`E01`–`E09` Cumulative): **`425,742` bytes** (`+55,025 B` / `+53.7 KB` E09 delta; `E01`–`E08` Frozen Deltas 100% verbatim), **`993` lines**, SHA-256 `5673963f698746711d903335805310b285ad55e7052b05eab6a73e3f27327759`
  - `MAEBASHI_V2_E09_UNIT_TRANSACTION.md`: This closeout audit record (final byte/line/SHA-256 reported in Coordinator closeout receipt).

---

## §8. Formal Run-Local Closeout Decision

- **Closeout Decision:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`**
- **Authority Boundary:** `status: draft_noncurrent` (`do_not_use_as_current_authority: true`). Strictly confined to blind independent run `MAEBASHI-V2-IND-AV-01`; does NOT supersede any non-run repository baseline.
- **Next Permitted Sequential Unit:** **`MAEBASHI-E10`** (entering strictly from `MAEBASHI_V2_INDEPENDENT_STATE.md` / `E09_exit_state.md` after Coordinator freeze/promotion).
