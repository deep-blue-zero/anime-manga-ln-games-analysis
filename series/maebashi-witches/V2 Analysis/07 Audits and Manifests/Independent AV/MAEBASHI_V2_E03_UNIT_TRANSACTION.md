---
title: "Maebashi Witches — E03 Independent AV Unit Transaction Record (V2)"
series: MAEBASHI
episode: 3
episode_code: E03
unit_id: MAEBASHI-E03
artifact_id: MAEBASHI_V2_E03_UNIT_TRANSACTION
artifact_type: independent_unit_transaction
generation: V2
run_id: MAEBASHI-V2-IND-AV-01
analysis_mode: independent_continuous_av_sequential
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "TV Episode 03 (MAEBASHI-E03-RAW-WEBRIP, 00:00:00.000–00:23:34.950 coordinator quarantine ceiling; audited WAV <= 1414.931 s & safe stills < 1414.7 s; next-episode preview 00:23:34.950–00:23:41.010 quarantined & uninspected); independent blind V2 run with E01–E02 entering state and zero V1 exposure"
---

# *Maebashi Witches* — Episode 03 Independent AV Unit Transaction (`MAEBASHI-E03`)

## 1. Transaction Summary & Closeout Decision

- **Run ID / Unit ID / Episode:** `MAEBASHI-V2-IND-AV-01` / `MAEBASHI-E03` / TV Episode 03 (`第3話　怠慢と書いて、ありのままと読む`)
- **Entering High-Water Mark -> Closing High-Water Mark:** `MAEBASHI-E02` -> **`MAEBASHI-E03`**
- **Phase D Critical Review Verdict:** `RETURN_FOR_REVISION` (`9` structured findings: `2 BLOCKING`, `5 MATERIAL`, `2 MINOR`)
- **Phase E Adjudication Result:** **`9/9` `ACCEPT_IN_FULL`** (every empirical challenge independently re-verified via `POST-REV-PR-01`–`05` directly against primary E03 media `< 1414.7 s`)
- **Final Atomic Unit Closeout Decision:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (`draft_noncurrent`, `do_not_use_as_current_authority: true`)
- **Next Permitted Sequential Candidate Unit:** **`MAEBASHI-E04`** (subject to Coordinator gate advancement)
- **Exposure / Isolation Compliance:** **`all_isolated: true`**, **`violations: 0`**, zero inspection of quarantined next-episode preview (`00:23:34.950`–`00:23:41.010`), V1 corpus, external commentary, or `E04+`.

---

## 2. Cryptographic Source, Witness & Quarantine Manifest

| Artifact / Witness Role | Identifier | Bounds / Volume | SHA-256 Digest | Inspection Status |
|---|---|---|---|---|
| Neutral Worker Packet | `MAEBASHI_V2_BLIND_WORKER_PACKET.md` (v2.0) | Standing protocol | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Entering Blind State | `E02_exit_state.md` (strictly `E01`–`E02`) | Entering horizon | `620292059d09615c6534c821b93539cd188698f20a247dcfce931a448d59d292` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Primary Video Source | `MAEBASHI-E03-RAW-WEBRIP` | `816,520,363` B, `1421.010 s` (main ceiling `1414.950 s`) | `564329530c65609613998b99aecb1fbe57670c8779e316099c6fcd963c187e4f` | `COMPLETE_FOR_DECLARED_SCOPE` (via non-preview cuts) |
| Entering Capability Probe | `probe_00m00s_00m30s.mp4` | `00:00:00.000`–`00:00:30.030` (`1.0 fps` AV) | `cb045f5199264b015831e9eec5a02afa7292c5bedc8f45663fb5548fa9147267` | `PASS` (all 5 workers independently verified `>=3` AV links) |
| Continuous AV Segment 01 | `seg01_00m00s_04m10s.mp4` | `+0.0 s` (`00:00`–`04:10`) | `7fed97496a3457ba7983f468f55005b71108e8513f0aa2d04629a6c00cb6c613` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 02 | `seg02_04m00s_08m10s.mp4` | `+240.0 s` (`04:00`–`08:10`) | `6ae38517a12d4b21c3f23eb1a45dc127a9ed693d8cacfdf4b8042e8d177aedd2` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 03 | `seg03_08m00s_12m10s.mp4` | `+480.0 s` (`08:00`–`12:10`) | `ceb80d6e4429715a025f5880db4d69e56cd2ce648721ca952378e91c27a8a126` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 04 | `seg04_12m00s_16m10s.mp4` | `+720.0 s` (`12:00`–`16:10`) | `580d43b4e19aaff6a5bffd531950eb42cfb0b5f8c8d26177e75a98f5b477605f` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 05 | `seg05_16m00s_20m10s.mp4` | `+960.0 s` (`16:00`–`20:10`) | `82fdd57fef4855e5be5e82f80a90c101d28c2e4501e3f733dbcd2f670700c546` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 06 | `seg06_20m00s_23m35s.mp4` | `+1200.0 s` (`20:00`–`23:34.96`) | `f07a25e5486fdd3016b2d102fffefe47a45b372d279e3e02d104c45e82bddb66` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Raw JP Subtitle Source | `MAEBASHI-E03-JP-ASS` | `441` raw lines (1 preview line stripped) | `2440314fedf225594774a61d010fd47db255cfc723231010dcb72ddd30f01940` | Witness provenance only |
| Bound Main JP Cues | `E03_ja_cues.tsv` | `440` main cues (`<= 23:33.59`) | `0727ff60ceeeb88411b70b860bf23aa94ee2c48e0b51c102497746ec5699a42c` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Bound Safe Frames Index | `E03_frames_index.tsv` | `801` safe data rows (`<= 1411.494 s < 1414.7 s`, `87,220` B) | `2bb98663e9b404b6eb38dc670e1ad921235bb1ab60f020936e70eae5aade4fd1` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Non-Preview Full Audio | `E03_audio_no_preview.wav` | `249,593,934` B, `1414.931 s`, `44100 Hz` stereo | `76698e37dbf6e8d237d5b4a5f0d494f396238a0ce6dabdb8b132d75ad4692241` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Quarantined Next-Ep Preview | E03 Preview (`00:23:34.950`–`00:23:41.010`) | `6.060 s` | `9b225dcd09683f5d92b2ca81f815bf1b112403043f7e2b12aa784100e2500221` | `OUT_OF_SCOPE` / `QUARANTINED_PARATEXT` (**UNINSPECTED**) |

---

## 3. Stage 1–Stage 3 Execution, Telemetry Honesty & Isolation Receipt

### 3.1 Pre-Freeze Stage 1 & Intermediate Pipeline Artifacts (`freeze_utc: 2026-12-05T07:45:06Z`)
- **Coordinator Host-Transcript Isolation Audit:** `all_isolated: true`, **`violations: 0`** across all 5 independent Stage 1 worker transcripts (`311` total independent source reads; zero cross-worker leaks, zero preview reads `>= 1414.7 s`, zero V1/repo/web/`E04+` reads).
- **Strict Separation of Runtime Telemetry:**
  - *Worker-Internal Self-Observation (all 5 participants):* **`UNKNOWN`** (not exposed inside subagent runtime contexts).
  - *Coordinator Host-Transcript Telemetry Audit (external host observation):* `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond model ID suffix remains `UNKNOWN`).

| Participant / Role | Frozen / Intermediate Artifact | Lines | Bytes | SHA-256 Digest | Stage / Audit Status |
|---|---|---|---|---|---|
| `mw-principal-e03` (Principal & Integrator) | `frozen/obs_principal.md` | `286` | `79,928` | `033311319ed8e4c595fcdb90f535966c5059e1ddba6139caee49a5a89bcfd2c4` | Frozen pre-exposure (`2026-12-05T07:45:06Z`) |
| `mw-jp-voice-char-e03` (JP Language/Voice/Char) | `frozen/obs_jp_voice_char.md` | `338` | `83,846` | `c08f0bae70a721e99450a5bce3d238f035fbb29da00dcec1029764ba49fd6768` | Frozen pre-exposure (`2026-12-05T07:45:06Z`) |
| `mw-music-sound-e03` (Music & Sound) | `frozen/obs_music_sound.md` | `332` | `71,061` | `a077bd50bea48b85da2c63365c25322223ba74f06f9096986d867dfca3b71af1` | Frozen pre-exposure (`2026-12-05T07:45:06Z`) |
| `mw-visual-acting-e03` (Visual & Embodied Acting) | `frozen/obs_visual_acting.md` | `274` | `56,090` | `c74783b2456b72166266a2b0e43fa4412e6b6f2fcd00f110ef178d1185f01ba9` | Frozen pre-exposure (`2026-12-05T07:45:06Z`) |
| `mw-critic-e03` (Independent Critical Reviewer) | `frozen/obs_critic_pre_exposure.md` | `286` | `59,451` | `b6d83c459ad9c3c10ef33f4142dc9c21e5a2d3b8f25d1ad3d652680f812481cd` | Frozen pre-exposure (`2026-12-05T07:45:06Z`) |
| `mw-principal-e03` (Phase C Candidate) | `candidate_reading_e03.md` | `309` | `97,296` | `85ca78693293f9329b0d60aae9e5797bb98bfe7544483aa34aa81aca90a9b7c0` | Audited in Phase D -> `RETURN_FOR_REVISION` |
| `mw-critic-e03` (Phase D Critical Audit) | `critic_review_post_exposure.md` | `247` | `58,297` | `e545c8d08c1a4bf0ff03d6ce13995c9be7cebd846649ad09915ee024d572c293` | Completed Phase D (`9` findings: `2B/5M/2m`) |

### 3.2 Requirement vs. Inspection Matrix
| Protocol Requirement | Channel / Method | Status | Notes |
|---|---|---|---|
| Entering-Interval AV Probe (`1.0 fps`, `>=3` AV links) | `probe_00m00s_00m30s.mp4` | `COMPLETE_FOR_DECLARED_SCOPE` | Verified independently by all 5 workers prior to full viewing |
| Full Chronological Continuous AV (`seg01`–`seg06`) | Synchronized `.mp4` playback | `COMPLETE_FOR_DECLARED_SCOPE` | `0.000 s` offset / `0.000 s` drift across `>= 5` anchors |
| Japanese Dialogue & Lyric Witness + Divergence Audit | `E03_ja_cues.tsv` + isolated WAVs | `COMPLETE_FOR_DECLARED_SCOPE` | `DIV-E03-001`–`010` adjudicated (`POST-CHK-01/02/04/06`) |
| Native `1080p` Stills `< 1414.7 s` (Credits, Signage, Props) | Safe still archive (`<= 1411.494 s`) | `COMPLETE_FOR_DECLARED_SCOPE` | Verified `茜：田中しおり`, `Boom` `000679`, `001060` ledger, `000532` eyecatch, `001103` cheer, `001169` coda |
| Subsecond Multi-Frame Bursts (`2–12 fps`) for Actions | Primary `.mp4` bursts (`post-release` & `post-review`) | `COMPLETE_FOR_DECLARED_SCOPE` | Verified `00:19`, `04:13–27`, `13:56–14:03`, `16:07–40`, `20:29–35`, `23:21–28` |
| Deterministic WAV RMS / Onset / Seam Measurements | `E03_audio_no_preview.wav` (`<= 1414.931 s`) | `COMPLETE_FOR_DECLARED_SCOPE` | Verified `175.19 BPM`, `10` chimes at `40.0 BPM`, `4.62 s` ED L-cut, `Z1–Z5`, `~20:51.5–21:29.5` rally BGM |
| Next-Episode Preview Quarantine (`>= 1414.950 s`) | Excluded container tail | `OUT_OF_SCOPE` / `NOT_APPLICABLE` | Strictly uninspected across all stages |

---

## 4. Substantive Stage 1 Contribution Digest & Canonical ID Crosswalk

| Frozen Stage 1 Worker | Preserved Core Contributions | Stage 1 Errors Transparently Corrected in Phase C (`POST-CHK`) / Phase E (`POST-REV-PR`) | Canonical ID Crosswalk |
|---|---|---|---|
| **`mw-principal-e03`** (`obs_principal.md`) | Core thematic synthesis (`怠慢` vs. `ありのまま`, `それなり` envy critique, Keroppe `88.5%` fee skimming, `M3` double null bounds), upward orb drift in Mai coda, `1080p` staff/cast credits (`茜：田中しおり`), E01–E02->E03 hypothesis continuity. | Self-corrected in Phase C: `cue 5` Keroppe misattribution (`POST-CHK-01`), `cue 202` `デレ` hearing (`POST-CHK-02`), `cue 274` 4-teammate harmony (`POST-CHK-03`), `000532` eyecatch recall (`POST-CHK-08`), `00033` opening digit (`POST-CHK-07`). Corrected in Phase E: `REL-0016` Azu `この詐欺ガエルめ` carryover (`CRIT-FIND-002`), E01 Hirose River `RULE-0005` tension (`CRIT-FIND-006`). | `LOC-E03_0001`–`0009`, `CLM-0022`–`0033`, `HYP-0001`–`0018`, `STATE-E03_0001`–`0007`, `REL-0001`–`0018`, `RULE-0017`–`0019`, `ENC-E03_0001`, `ETH-0009`–`0012` |
| **`mw-jp-voice-char-e03`** (`obs_jp_voice_char.md`) | `DIV-E03-002` (`急な照れ展開！`), `DIV-E03-003` (`せかい` hearing), Rinko stammers (`ああ、あ、はい、まあ…`, `う…ううん、まだ`, `うん…`), Azu `16:25.5` gasp `あっ…`, Kyoka `08:57` laugh, Mai `09:13` exhale & `001103` eyes-closed minimal fist, `新里アズ` first spoken debut (`11:05.40`), `本当のアズ`/`無理` & `-強っ` tracking, Yuina pink no-show socks (`17:33`), `11:24` teacher-platitude rebuttal. | Rejected in Phase C: `cue 5` physical shove + Azu cry (`POST-CHK-01`), `cues 306–307` Kyoka misattribution (`POST-CHK-05`), `茜` misread as `客`/male partner (`POST-CHK-06`), `~16–18` chimes (`POST-CHK-07`). Corrected in Phase E: Kyoka `お代は結構です` (`CRIT-FIND-001`), Azu `この詐欺ガエルめ` (`CRIT-FIND-002`), single-still `"red partition"` illusion (`CRIT-FIND-004`). | `VOI-E03_0001`–`0012`, `DIV-E03-001`–`010`, `BEH-E03_0001`–`0008`, `STATE-E03_0001`–`0006` |
| **`mw-music-sound-e03`** (`obs_music_sound.md`) | `175.19 BPM` insert tempo & `164.06`/`100.35 BPM` OP/ED, exact `10` chimes at `40.0 BPM` (`1.500 ± 0.003 s` IOI), `4.62 s` ED L-cut (`21:43.4`->`21:48.015`), `Z1–Z5` `< -90 dBFS` seams, Rinko `-26.13 -> -31.49 -> -26.92 dBFS` RMS arc, honest negative-control BGM recurrence floor (`|r| <= 0.0437`), `MUS-E03_0018` `16:19.2` minor-strings pivot, diegetic balloon pops (`12:37–38`), **`編曲：岸田勇気`** 3-song arranger spine. | Rejected in Phase C: fabricated insert-song lyrics & hallucinated scene summaries (`03:25–05:04`, `18:58–19:30`, `21:05–21:43` `"sunset walk-home"`, `POST-CHK-03`). Corrected in Phase E: false `20:25–21:43.4` unscored island omitting `~38 s` upbeat rally BGM `~20:51.5–21:29.5` (`CRIT-FIND-003`). | `MUS-E03_0001`–`0025`, `MS-SND-E03`, `CLM-0024`, `CLM-0029`, `CLM-0030` |
| **`mw-visual-acting-e03`** (`obs_visual_acting.md`) | `376` shot-change cadence bands (`6.46 s/cut` -> `1.44 s/cut`), seated Azu at `00:19` (no shove), 4-tier color grammar & simultaneous two-plane color wash (`01:03.6–04.7`), inverted glossy floor reflection (`12:12.3`), `Real\|Fake` -> `FAKE or REAL` callback, `14:20.80` Rinko thigh fist-clench & `14:59.4` sole full-color younger Rinko, `000532` 4-witch eyecatch, `000679` `Boom` (`20代女性` copy + `ピッグ アップ`) & `001060` `瞬間着替え`, continuous lap uniform (`18:05–21:47`), Offscreen-Gap Ledger, Maebashi signage (`千代田町薬[局]`, `Le Vin`), Choko `20:32` attribution, Mai kimono outing (`07:53–08:13`), `05:57` toenails / `09:23` bottle / `09:28` outfit. | Refined in Phase C: Mai coda orb direction verified rising upward out of base pile (`12 fps`, `POST-CHK-07`, reinforcing point-drain verdict). Corrected in Phase E: unverified `"purple-hydrangea"` floral label (`CRIT-FIND-008`) and `"郵便ポスト divider"` wording (`CRIT-FIND-004`). | `OBS-E03_0001`–`0018`, `BEH-E03_0001`–`0004`, `CLM-0031` |
| **`mw-critic-e03`** (`obs_critic_pre_exposure.md` & `critic_review_post_exposure.md`) | Pre-exposure baseline (`CRIT-PRE-E03-001`–`016`, `TRAP-E03-01`–`10`, `DIV-PRE-E03-001`–`012`) plus 10 `POST-EXPOSURE` checks (`POST-REV-E03-01`–`10`) catching all 9 candidate defects (`2 BLOCKING`, `5 MATERIAL`, `2 MINOR`)—most critically rescuing Yuina's solo restitution/bow, Choko's `この詐欺ガエルめ！`, `~20:51.5–21:29.5` rally BGM, Azu's crimson armchair geometry, E01 Hirose River `RULE-0005` tension, and Mai's E02->E03 kimono-shyness shift. | Transparently self-calibrated in Phase D `POST-EXPOSURE` against Principal/specialists on `cue 5` (`いっ、たーい！`), `cue 202` (`急な照れ展開！`), `23:21.96` `00033` digit, and `23:27` upward-rising orbs while leaving `obs_critic_pre_exposure.md` immutable. | Adjudicated across all 9 findings (`CRIT-FIND-E03-001`–`009`) |

---

## 5. Complete Phase D -> Phase E Critical Review Adjudication Table (`CRIT-FIND-E03-001` – `009`)

| Finding ID | Severity | Critical Defect Summary | Independent Principal `post-review` Verification (`< 1414.7 s`) | Disposition | Exact Propagated Locations (Reading & Cumulative State) |
|---|---|---|---|---|---|
| **`CRIT-FIND-E03-001`** | **`BLOCKING`** | Wrongly attributed Yuina's `お代は結構です` (`cue 102`) to Kyoka and collapsed Yuina's solo bouquet bow (`04:13–04:24`) + Mai/Choko/Kyoka's 3-witch unison bow (`04:25–04:26`) into a false "4-witch unison bow". | **`POST-REV-PR-01` CONFIRMED:** `14.5 s` isolated WAV + multi-frame burst (`04:13–04:27.5`) proves Yuina ALONE speaks `cues 100–103` (`お代は結構です`) and bows solo, followed by Mai, Choko, and Kyoka's frontal bowed-face 3-witch unison bow (`cue 104`). | **`ACCEPT_IN_FULL`** | Reading §1, §2.3, `LOC-E03_0002`, `STATE-E03_0002/0005`, `BEH-E03_0002/0005`, `VOI-E03_0002/§5.1`, `REL-0012`, `ENC-E03_0001`, `OBS-E03_0007–0011`; State §1.1, §2.2, §4.4, §5.3, §7, §8, §9. |
| **`CRIT-FIND-E03-002`** | **`BLOCKING`** | Wrongly attributed Choko's `この詐欺ガエルめ！` (`20:32`, `cue 404`) to Azu in `REL-0016` (contradicting `STATE-E03_0006`). | **`POST-REV-PR-02` CONFIRMED:** `6.5 s` isolated WAV + multi-frame burst (`20:29–20:35.5`) proves `cue 403` (`やっぱアズたちを魔女にする気ないんだ`) = **Azu (`ONSCREEN_LIP`)** and `cue 404` (`この詐欺ガエルめ！`) = **Choko (`ONSCREEN_LIP`)** leaning forward on the purple sofa. | **`ACCEPT_IN_FULL`** | Reading §1, §2.3, `LOC-E03_0008`, `STATE-E03_0001/0006`, `BEH-E03_0006`, `VOI-E03_0006/§5.1`, `REL-0007/0011/0016`, `INT-E03_0008`, `OBS-E03_0007–0011`; State §2.2, §3, §4.4, §5.3. |
| **`CRIT-FIND-E03-003`** | **`MATERIAL`** | Imported Music/Sound's false `20:25–21:43.4` "unscored dialogue island", omitting `~38 s` of upbeat rally BGM across `~20:51.5–21:29.5`. | **`POST-REV-PR-03` CONFIRMED:** `44.0 s` isolated WAV audition (`20:49–21:33`) confirms continuous bouncy piano/woodwind/percussion rally BGM across `~20:51.5–21:29.5` resolving on a comic sting at `21:29.5`, leaving `20:25–20:51` and `21:30.0–21:43.4` (`~13.4 s`) unscored. | **`ACCEPT_IN_FULL`** | Reading §1, §2.3, `LOC-E03_0008`, §7 header (`13` `M1`, `MUS-E03_0001`–`0025`), §7.2 (`MUS-E03_0023` added; unscored islands split); State §6. |
| **`CRIT-FIND-E03-004`** | **`MATERIAL`** | Repeated single-still illusion `"behind the red partition"` (`8×`) & `"red 郵便ポスト divider"` where wide shots show Azu's crimson armchair beside standing Yuina. | **`POST-REV-PR-04` CONFIRMED:** 12-frame burst (`16:07–16:38.4`) proves zero room partition exists—Keroppe hovers beside the high curved backrest of Azu's crimson armchair next to a freestanding red `郵便ポスト` while Yuina stands ~2–3 ft away holding the manju box (`16:07`, `16:35.6–38.4`). | **`ACCEPT_IN_FULL`** | Purged all 9 occurrences across Reading §1, §2.2, §2.3, `LOC-E03_0007`, `CLM-0028`, `STATE-E03_0007`, `BEH-E03_0007`, §5.1, `REL-0016`, `INT-E03_0008`, `MUS-E03_0018`, `OBS-E03_0013–0018`; propagated to State §1.2, §2.2, §8, §9. |
| **`CRIT-FIND-E03-005`** | **`MATERIAL`** | Self-contradictory `cue 279` tag (`ONSCREEN_LIP` vs. `OPEN`) and missing `TIMBRE_ONLY_DISTANT_PROFILE` tag on Yuina `cue 115` (`05:01.46`). | **`POST-REV-PR-05` CONFIRMED:** Still at `05:01.5` confirms distant 4-girl profile framing for Yuina `cue 115`; `cue 279` cleanly separates visual Jumbotron focal lip-flap (Choko `ONSCREEN_LIP`, `13:56.65–13:57.30`) from layered multi-voice audio-track vocal split (`OPEN`). | **`ACCEPT_IN_FULL`** | Reading §2.3, `VOI-E03_0002`, §5.1 attribution ledger; State §4.4. |
| **`CRIT-FIND-E03-006`** | **`MATERIAL`** | Marked `RULE-0005` ("shop-only transformation") cleanly `"RESOLVED"` while omitting E01 Hirose River (`LOC-E01_0007`) outdoor slim-Azu continuity tension. | Verified directly against bound `E02_exit_state.md` (`LOC-E01_0007`: `13:51–17:42` Hirose River council outdoors with slim Azu). | **`ACCEPT_IN_FULL`** | Added explicit **Unresolved E01->E03 Continuity Tension (`OPEN`)** to Reading `CLM-0022`, `CLM-0033`, `HYP-0007`, §8.1 (`RULE-0005`), §10 #3; propagated to State §1.2, §7, §9. |
| **`CRIT-FIND-E03-007`** | **`MATERIAL`** | Dropped Mai's E02->E03 kimono-shyness shift (`07:53–08:13`), Rinko's `Boom` `20代女性` demographic credibility (`000679`), `05:34 -> 11:24` teacher-platitude rebuttal, 4 ordinary-life visual details, and `編曲：岸田勇気` 3-song arranger spine. | Cross-checked against `E02_exit_state.md` (`BEH-E02_0004`), `obs_visual_acting.md`, `obs_jp_voice_char.md`, and `obs_music_sound.md`. | **`ACCEPT_IN_FULL`** | Restored all 5 continuities across Reading §1, `LOC-E03_0003/0004/0005/0007`, `CLM-0023/0027`, §4.1, `STATE-E03_0003/0004`, `BEH-E03_0001–0004/0008`, `REL-0003/0009/0018`, §7.1, `ENC-E03_0001`, `ETH-0010/0011`, `OBS-E03_0007–0011`; propagated to State §2–§9. |
| **`CRIT-FIND-E03-008`** | **`MINOR`** | Repeated unverified botanical species guess `"purple-hydrangea"` (`6×`) for Azu's door & bespoke transformation. | **`POST-REV-PR-05` CONFIRMED:** Direct stills at `03:15.0` and `13:36.4` display five-petaled purple floral/vine blossoms on pointed-leaf stems (not four-sepal globular hydrangeas; species unstated `[UNK]`). | **`ACCEPT_IN_FULL`** | Replaced all 6 occurrences with neutral `[OBS]` `"purple five-petaled floral/vine motif"` across Reading §1, `LOC-E03_0006`, `CLM-0031`, §7.1, `OBS-E03_0005–0006`, `OBS-E03_0013–0018`; propagated to State §8. |
| **`CRIT-FIND-E03-009`** | **`MINOR`** | Boundary phrasing (`1414.950 s` vs. WAV `1414.931 s`), Rinko exit call recipient & mild `"the girls"` genericization, and transient internal scratch filenames (`post_audit.py` etc.) in canonical prose. | Audited full final text + programmatic path/hygiene check across all 3 deliverables. | **`ACCEPT_IN_FULL`** | Clarified quarantine ceiling vs. audited WAV/stills in YAML & §2.1; tightened §1 Rinko exit (`"the five witches"`, inferred agency/manager `[UNK]`); replaced all transient scratch filenames with neutral method labels across Reading, Transaction & State. |

---

## 6. Handoff §15.6 Named-Subject & Referential-Clarity Verification Receipt

- **Canonical Subject Naming Audit:** **`PASS`** across §1 Synopsis, §4 Character States, §5 Voice/Attribution, §6 Relationships, §7 Music, and §8 Magic/Encounter/Ethics:
  - All Phase D §15.6 defects (`CRIT-FIND-E03-001` Kyoka/Yuina restitution & 4-witch bow conflation; `CRIT-FIND-E03-002` Azu/Choko `この詐欺ガエルめ！`; `CRIT-FIND-E03-005` `cue 279` & `cue 115`; `CRIT-FIND-E03-009` `"the girls"` -> `"the five witches"` & call recipient `[INF]`/`[UNK]`) are resolved and verified.
  - Honest naming boundaries preserved throughout: **`新里アズ`** first in-universe spoken full name (`11:05.40`, `cue 230`), credit-only **`茜`** (`田中しおり`, visually unseen `[UNK]`), role-only **`恩師`** / **`生徒`** / **`同級生男子`**, unvoiced onscreen chat **`マネージャー`** (`[UNK]`), and credit-only surnames for Kyoka/Choko/Mai.
- **Formatting & Private-Path Sanitization Audit:** Strict LF (`\n`), zero trailing whitespace, zero UTF-8 BOM, exact `draft_noncurrent` YAML frontmatter at byte 0, and **zero** private local filesystem paths across all three published candidate files.

---

## 7. E02 -> E03 Prospective Delta & Frozen Exit Frontier Entering `MAEBASHI-E04`

- **Frozen E01–E02 Hypothesis Adjudications (locked verbatim before appending):**
  - `CONFIRMED`: `HYP-0002`, `HYP-0004` (elaborated), `HYP-0007`, `HYP-0008`, `HYP-0009`.
  - `STRENGTHENED`: `HYP-0001` (Azu confirmed; Mai urgency sharpened; Kyoka/Choko `OPEN`), `HYP-0003` (predatory fees confirmed; blue zipper `OPEN`), `HYP-0006` (Arena #2 confirmed; schools `OPEN`).
  - `PARTIALLY CONFIRMED / REVISED`: `HYP-0010` (real Yuina–Azu détente achieved *without* teammates learning Azu's body secret).
  - `PRESERVE / UNTESTED IN E03`: `HYP-0005`, `HYP-0011`, `HYP-0012`.
- **Newly Frozen Prospective Hypotheses Locked Pre-E04 (`MAEBASHI-V2-HYP-0013` – `0018`):** Mai's midnight point expenditure triggering team rupture (`0013`); Azu's retained slimming/stamina drain leading to collapse or peer disclosure (`0014`); solo-recital chant bypass & stamina anchor rule (`0015`); non-magical shop self-reliance colliding with missing register points (`0016`); Mai focus arc mirroring E02->E03 Azu coda rhythm (`0017`); bespoke physical botanical tokens for every resolved customer (`0018`).
- **Dual Viewer-Only Knowledge Boundaries Active Entering `MAEBASHI-E04`:**
  1. Yuina, Kyoka, Mai, and Choko still have **zero knowledge** of Azu's fuller real body and interior-only slimming bargain (Rinko hears `偽物`/`本物のアズ` without seeing Azu's fuller body).
  2. All four teammates have **zero knowledge** of Mai's midnight point expenditure (`00033 -> 00032 -> 00031`, rising orbs, `10` chimes at `40.0 BPM`, `魔法ってチートすぎ`; Keroppe awareness `[UNK]`).
- **Procedural Upgrades Reinforced in E03 for `MAEBASHI-E04`–`E12`:**
  1. Never import a single specialist's unverified speaker attribution (`お代は結構です`, `この詐欺ガエルめ！`), spatial geometry (`"red partition"` from a tight single-still crop), or "unscored span" claim (`20:25–21:43.4`) into a candidate reading without running direct wide-context bursts and continuous WAV audition across the full interval.
  2. Always cross-check newly revealed magic rules (`RULE-0005` shop-only transformation) against prior episodes' spatial staging (`E01` `LOC-E01_0007` Hirose River) and preserve unresolved continuity tensions explicitly as `OPEN` rather than silently patching or ignoring them.
  3. Distinguish visual focal lip-flap (`ONSCREEN_LIP`) from layered multi-voice audio-track vocal splits (`OPEN`) during dense ensemble MV cuts, and avoid unverified botanical/object species naming when neutral `[OBS]` morphology is exact.

---

## 8. Final Atomic Closeout Receipt

- **Closeout Decision:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`**
- **Active Cumulative High-Water Mark:** **`MAEBASHI-E03`**
- **Published Candidate Deliverables Verified & Synchronized:**
  1. `MAEBASHI_V2_E03_INDEPENDENT_AV_READING.md` (`draft_noncurrent`, `do_not_use_as_current_authority: true`)
  2. `MAEBASHI_V2_E03_UNIT_TRANSACTION.md` (`draft_noncurrent`, `do_not_use_as_current_authority: true`)
  3. `MAEBASHI_V2_INDEPENDENT_STATE.md` (advanced `MAEBASHI-E02` -> `MAEBASHI-E03`, preserving every E01 & E02 record and both `E01 Frozen Delta` & `E02 Frozen Delta` verbatim; `draft_noncurrent`, `do_not_use_as_current_authority: true`)
- **Next Sequential Candidate Unit:** **`MAEBASHI-E04`**
