---
title: "Maebashi Witches — E04 Independent AV Unit Transaction Record (V2)"
series: MAEBASHI
episode: 4
episode_code: E04
unit_id: MAEBASHI-E04
artifact_id: MAEBASHI_V2_E04_UNIT_TRANSACTION
artifact_type: independent_unit_transaction
generation: V2
run_id: MAEBASHI-V2-IND-AV-01
analysis_mode: independent_continuous_av_sequential
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "TV Episode 04 (MAEBASHI-E04-RAW-WEBRIP, 00:00:00.000–00:23:34.950 coordinator quarantine ceiling; audited WAV <= 1414.952 s & safe stills < 1414.7 s; next-episode preview 00:23:34.950–00:23:41.010 quarantined & uninspected); independent blind V2 run with E01–E03 entering state and zero V1 exposure"
---

# *Maebashi Witches* — Episode 04 Independent AV Unit Transaction (`MAEBASHI-E04`)

## 1. Transaction Summary & Closeout Decision

- **Run ID / Unit ID / Episode:** `MAEBASHI-V2-IND-AV-01` / `MAEBASHI-E04` / TV Episode 04 (`第4話 100点よりも70点`)
- **Entering High-Water Mark -> Closing High-Water Mark:** `MAEBASHI-E03` -> **`MAEBASHI-E04`**
- **Phase D Critical Review Verdict:** `RETURN_FOR_REVISION` (`10` structured findings: `1 BLOCKING`, `6 MATERIAL`, `3 MINOR`)
- **Phase E Adjudication Result:** **`10/10` `ACCEPT_IN_FULL`** (every empirical challenge independently re-verified via `POST-REV-PR-E04-01`–`05` directly against primary E04 media `< 1414.7 s` and lossless WAV slices)
- **Final Atomic Unit Closeout Decision:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (`draft_noncurrent`, `do_not_use_as_current_authority: true`)
- **Next Permitted Sequential Candidate Unit:** **`MAEBASHI-E05`** (subject to Coordinator gate advancement)
- **Exposure / Isolation Compliance:** **`all_isolated: true`**, **`violations: 0`**, zero inspection of quarantined next-episode preview (`00:23:34.950`–`00:23:41.010`), V1 corpus, external commentary, or `E05+`.

---

## 2. Cryptographic Source, Witness & Quarantine Manifest

| Artifact / Witness Role | Identifier | Bounds / Volume | SHA-256 Digest | Inspection Status |
|---|---|---|---|---|
| Neutral Worker Packet | `MAEBASHI_V2_BLIND_WORKER_PACKET.md` (v2.0) | Standing protocol | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Entering Blind State | `E03_exit_state.md` (strictly `E01`–`E03`) | Entering horizon | `a3f7d1839f2732d6e5fb6e7d248a898afc3587063558ff8cae0d1306db960c9a` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Primary Video Source | `MAEBASHI-E04-RAW-WEBRIP` | `585,622,110` B, `1421.010 s` (main ceiling `1414.950 s`) | `597aebc1b6dcb353b23067c83065f9277a6f1b49d7ebeb7aa109f901750f7fea` | `COMPLETE_FOR_DECLARED_SCOPE` (via non-preview cuts) |
| Entering Capability Probe | `probe_00m00s_00m30s.mp4` | `00:00:00.000`–`00:00:30.030` (`1.0 fps` AV) | `ea688eb17b31c490b549e360bb91807a61d4b7e4f2f768bc9b46101c93871a0e` | `PASS` (all 5 workers independently verified `>=3` AV links) |
| Continuous AV Segment 01 | `seg01_00m00s_04m10s.mp4` | `+0.0 s` (`00:00`–`04:10`, `25,162,227` B) | `4e4b79e94a442b3132a87f6f10d9e24efa9b52f27ed8677ba226688970cddaba` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 02 | `seg02_04m00s_08m10s.mp4` | `+240.0 s` (`04:00`–`08:10`, `26,086,674` B) | `e2416c23da41f9373ac76967b947de543eea077671479fa2c3048b8c90f69407` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 03 | `seg03_08m00s_12m10s.mp4` | `+480.0 s` (`08:00`–`12:10`, `21,986,507` B) | `8d36783787763e3df8e44ea02b4e250d2f5144037d63ebde39420baa83316478` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 04 | `seg04_12m00s_16m10s.mp4` | `+720.0 s` (`12:00`–`16:10`, `23,152,321` B) | `bcdc739c5b2e9f46b66bc13ff06b58842dd0e25de89342686f74d4093d6c8e2f` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 05 | `seg05_16m00s_20m10s.mp4` | `+960.0 s` (`16:00`–`20:10`, `24,775,545` B) | `d48eafb641a6a3fad79e2eb34916ed0e089bd90404dc865dd40475cbe5a957c5` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Continuous AV Segment 06 | `seg06_20m00s_23m35s.mp4` | `+1200.0 s` (`20:00`–`23:34.95`, `23,975,829` B) | `5e4b96fdc7db79b8e9569a5c525f738bfadecb28e30410c71b041461f0f9208c` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Raw JP Subtitle Source | `MAEBASHI-E04-JP-ASS` | `543` raw lines (`2` preview lines stripped) | `c29f2482391b59d9e7f482d49e1946297ef4ebc7c3c7d19f64deb38ad08d4882` | Witness provenance only |
| Bound Main JP Cues | `E04_ja_cues.tsv` | `541` main cues (`49,691` B, `<= 23:34.50`) | `19c9026d20f7abc8974c3d27379a9c9832ab0f57414429aa97a3ce2542a8ec1f` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Bound Safe Frames Index | `E04_frames_index.tsv` | `625` safe data rows (`<= 1411.994 s < 1414.7 s`, `70,159` B) | `fb7295469fb13abdba9850079cd50c3c6179fba54ac79c79f8f34d3fee341f0a` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Non-Preview Full Audio | `E04_audio_no_preview.wav` | `249,597,550` B, `1414.952 s`, `44100 Hz` stereo | `be1def8edbae639568f4af0e3992d2f2a168a67cae5c8497be6f4468a359eb88` | `COMPLETE_FOR_DECLARED_SCOPE` |
| Quarantined Next-Ep Preview | E04 Preview (`00:23:34.950`–`00:23:41.010`) | `6.060 s` | `f79ce30f91d56b23124a971dbc1b0439839cd1d3b8d08087107dd03e1d23ec80` | `OUT_OF_SCOPE` / `QUARANTINED_PARATEXT` (**UNINSPECTED**) |

---

## 3. Stage 1–Stage 3 Execution, Telemetry Honesty & Isolation Receipt

### 3.1 Pre-Freeze Stage 1 & Intermediate Pipeline Artifacts (`freeze_utc: 2026-12-05T09:06:38Z`)
- **Coordinator Host-Transcript Isolation Audit:** `all_isolated: true`, **`violations: 0`** across all 5 independent Stage 1 worker transcripts (`437` total independent source reads; zero cross-worker leaks, zero preview reads `>= 1414.7 s`, zero V1/repo/web/`E05+` reads).
- **Strict Separation of Runtime Telemetry:**
  - *Worker-Internal Self-Observation (all 5 participants):* **`UNKNOWN`** (not exposed inside subagent runtime contexts).
  - *Coordinator Host-Transcript Telemetry Audit (external host observation):* `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond model ID suffix remains `UNKNOWN`).

| Participant / Role | Frozen / Intermediate Artifact | Lines | Bytes | SHA-256 Digest | Stage / Audit Status |
|---|---|---|---|---|---|
| `mw-principal-e04` (Principal & Integrator) | `frozen/obs_principal.md` | `363` | `86,197` | `977caa6076577ae4fcc7a754981f42c939caeb7bb8607f7618fc3875101268eb` | Frozen pre-exposure (`2026-12-05T09:06:38Z`) |
| `mw-jp-voice-char-e04` (JP Language/Voice/Char) | `frozen/obs_jp_voice_char.md` | `250` | `60,247` | `f0cbd25a0be2f46d597a933b2de3767a6eb2fda85a7772f2df164e82dd05e77b` | Frozen pre-exposure (`2026-12-05T09:06:38Z`) |
| `mw-music-sound-e04` (Music & Sound) | `frozen/obs_music_sound.md` | `311` | `63,275` | `4c5ce0e6f1a70ad509c11f0ce1a3e332b0210c050a1da6cbb592e7583b4631f8` | Frozen pre-exposure (`2026-12-05T09:06:38Z`) |
| `mw-visual-acting-e04` (Visual & Embodied Acting) | `frozen/obs_visual_acting.md` | `287` | `51,985` | `221cea3efd5e686262cc8ae671c3f538ab40220bf9f3a4fd7ef6f48bfcf87d2f` | Frozen pre-exposure (`2026-12-05T09:06:38Z`) |
| `mw-critic-e04` (Independent Critical Reviewer) | `frozen/obs_critic_pre_exposure.md` | `261` | `53,812` | `c17fdbd231458482eea100c4beaea0f2c5caed4fc047eb7e3c9398c953cff513` | Frozen pre-exposure (`2026-12-05T09:06:38Z`) |
| `mw-principal-e04` (Phase C Candidate) | `candidate_reading_e04.md` | `278` | `77,894` | `7f8caffc31b56f088ec875c6e505ccb80e8d3115a14ce4a890b70ece02647afb` | Audited in Phase D -> `RETURN_FOR_REVISION` |
| `mw-critic-e04` (Phase D Critical Audit) | `critic_review_post_exposure.md` | `191` | `42,143` | `08e1dc8dedc9929ad35f06a5c128536578a3c2a94f597ab1f2f48eeb41f97714` | Completed Phase D (`10` findings: `1B/6M/3m`) |

### 3.2 Requirement vs. Inspection Matrix
| Protocol Requirement | Channel / Method | Status | Notes |
|---|---|---|---|
| Entering-Interval AV Probe (`1.0 fps`, `>=3` AV links) | `probe_00m00s_00m30s.mp4` | `COMPLETE_FOR_DECLARED_SCOPE` | Verified independently by all 5 workers prior to full viewing |
| Full Chronological Continuous AV (`seg01`–`seg06`) | Synchronized `.mp4` playback | `COMPLETE_FOR_DECLARED_SCOPE` | `0.000 s` offset / `0.000 s` drift across all 6 segments |
| Japanese Dialogue & Lyric Witness + Divergence Audit | `E04_ja_cues.tsv` + isolated WAVs | `COMPLETE_FOR_DECLARED_SCOPE` | `DIV-E04-001`–`015` + non-frontal trap ledger audited (`POST-CHK-01`–`11`) |
| Native `1080p` Stills `< 1414.7 s` (Credits, Signage, Props) | Safe still archive (`<= 1411.994 s`) | `COMPLETE_FOR_DECLARED_SCOPE` | Verified `保坂優愛：鬼頭明里`, `ピクセルアート：村上瞬二`, `[大]技林 / [かみい]ずみマイ 作`, `臨江閣`, `前橋るなぱあく`, 6 `スタポス` HUDs, `貴方が望むなら` |
| Subsecond Multi-Frame Bursts (`2–6 fps`) for Actions | Primary `.mp4` bursts (`Stage 1`, `post-release`, `post-review`) | `COMPLETE_FOR_DECLARED_SCOPE` | Verified `04:21–33`, `05:23–43`, `08:24–52`, `10:06–08`, `19:13–52`, `20:21–42`, `21:38–41.2` |
| Deterministic WAV RMS / Onset / FFT / EQ Measurements | `E04_audio_no_preview.wav` (`<= 1414.952 s`) | `COMPLETE_FOR_DECLARED_SCOPE` | Verified `0` `M3`, 2-stage D/Bm guitar + `4.66 s` ED L-cut, `19:52.2` `-5.42/-5.49 dBFS` chime, `672.9 -> 566.6 Hz` chime, `>30×` bandpass EQ, `Z1–Z5`, `ISL-01`–`12` |
| Next-Episode Preview Quarantine (`>= 1414.950 s`) | Excluded container tail | `OUT_OF_SCOPE` / `NOT_APPLICABLE` | Strictly uninspected across all stages |

---

## 4. Substantive Stage 1 Contribution Digest & Canonical ID Crosswalk

| Frozen Stage 1 Worker | Preserved Core Contributions | Stage 1 Errors Transparently Corrected in Phase C (`POST-CHK-01`–`08`) / Phase E (`POST-CHK-09`–`11`) | Canonical ID Crosswalk |
|---|---|---|---|
| **`mw-principal-e04`** (`obs_principal.md`) | Core thematic synthesis (`100点よりも70点` polysemy, `[大]技林` -> `熊井` risk-minimization craft, Azu's `臨江閣` protective loyalty, dual viewer-only boundaries), `DIV-E04-001` (`バグった`), `cue 251` Keroppe target, `cue 473` Keroppe commercial-loan pitch, full `1080p` credits & E01–E03->E04 hypothesis continuity. | Self-corrected in Phase C: `cues 505/507` Azu/Choko (`POST-CHK-02`), `08:46.8` gong SFX + hollowed `ああ…うん` (`POST-CHK-06`), `cue 539` glottal `うっ、うん！もちろん！` (`POST-CHK-07`). Corrected in Phase E: fabricated Azu quote `顔隠してるやつは信用できない` (`CRIT-FIND-001`), false `"zero audible SFX"` at `19:52.2` (`CRIT-FIND-002`), `5.93 -> 4.80 s/cut` coda (`CRIT-FIND-003`), omitted 5 active `REL` edges & `BEH-E04` (`CRIT-FIND-004`), `"omniscient"` overclaim & joint `-17 マポ` responsibility (`CRIT-FIND-005`), Keroppe `ONSCREEN_LIP` tag (`CRIT-FIND-006`). | `LOC-E04_0001`–`0010`, `CLM-0034`–`0045`, `HYP-0001`–`0024`, `STATE-E04_0001`–`0007`, `BEH-E04_0001`–`0006`, `REL-0001`–`0021`, `RULE-0020`–`0022`, `ENC-E04_0001`, `ETH-0013`–`0016` |
| **`mw-jp-voice-char-e04`** (`obs_jp_voice_char.md`) | Quantitative 36-window within-character RMS baselines (Mai's 4 modes, Yua's `13`-hit `よき` collapse & `-12.69 dB` vocal cliff, Azu's `-2.71 dB` `大好きな友達` softening), verified `cues 505/507` (Azu/Choko), `000594` `[大]技林 / [かみい]ずみマイ 作`, `08:50.8` `ああ…うん`, `15:02` Azu retch, `17:22.5` Mai gasp, and `1080p` guest credits (`保坂優愛：鬼頭明里`, `マイの父/母`). | Rejected in Phase C: `cue 135` `かかった` clean-control error (`POST-CHK-01`), `cue 251` Choko target error (`POST-CHK-03`). Corrected in Phase E: wide-terrace `cue 230` (`「マポ」気に入ってるし`) attributed to Azu -> verified **Keroppe** (`POST-CHK-11` / `CRIT-FIND-006`). | `VOI-E04_0001`–`0007`, `DIV-E04-001`–`015`, `BEH-E04_0001`–`0006`, `STATE-E04_0001`–`0007` |
| **`mw-music-sound-e04`** (`obs_music_sound.md`) | Verified `0` `M3` null result (`24` cues), 2-stage climax-to-ED acoustic fracture (separate D/Bm guitar `21:28.55` -> `+9.0 dB` rain wall `21:34.50` -> Bb-major True ED `21:36.35` -> `-6.28 dBFS` shutter slam `21:39.55`; chroma cosine `0.4948`), `Z1`–`Z5` `< -90 dBFS` seams, `12` WAV-verified unscored islands (`ISL-01`–`12`, falsifying `04:34–05:06`), post-credit intercom forensics (`-65.46 dBFS` rain, `672.9 -> 566.6 Hz` chime, `-16.82 dBFS` click, `+18–21 dB` static, `>30×` bandpass EQ proof on Yua's voice), and honest internal BGM recurrence negative control (`max|r| <= 0.0676`). | Corrected in Phase C: `cue 473` Kyoka misattribution -> Keroppe (`POST-CHK-04`), visual ED frame `21:40.00 -> 21:41.01` (`4.66 s` L-cut, `POST-CHK-05`), and 4 cue-table narrative gloss slips (`002`, `009`, `010`, `015`, `POST-CHK-08`), while preserving 100% of verified WAV/spectral measurements. | `MUS-E04_0001`–`0024`, `MS-SND-E04`, `CLM-0034`, `CLM-0039`, `CLM-0040` |
| **`mw-visual-acting-e04`** (`obs_visual_acting.md`) | `323` `shot_change` cadence audit (incl. `4.80 s/cut` coda & `3.77–3.82 s/cut` rupture), pixel-matched warm-day vs. cold-cyan domestic triplet (`000007`/`001112`, `000022`/`001124`), `000032` bear-sticker foreshadowing, `000547` Mai-omitting `前橋るなぱあく` eyecatch, 5-idiom staging, reversed-HUD shot (`001013`), subsecond correction of Yuina's arms-up `はいっ！` (`20:21.75`, NOT finger-snap), Yua zero-contact exit (`21:25`) & backward shutter fist (`21:38.5–39.55`), subsecond `00022 -> 00001` counter ledger, 7-span Offscreen-Gap Ledger, expanded Witch-Verse map (`000549`), and `000430` 4th-episode Keroppe blue zipper. | Corrected in Phase C: `000594` `…枝林` -> **`[大]技林`** (`POST-CHK-08`). | `OBS-E04_0001`–`0016`, `BEH-E04_0001`–`0006`, `CLM-0043`, `CLM-0044` |
| **`mw-critic-e04`** (`obs_critic_pre_exposure.md` & `critic_review_post_exposure.md`) | Independent pre-exposure baseline + rigorous Phase D post-exposure audit identifying all `10` candidate defects (`1 BLOCKING`, `6 MATERIAL`, `3 MINOR`): catching the fabricated Azu quote, the `19:52.2` deduction chime, the `4.80 s/cut` coda count, the 5 dropped `REL` edges & `BEH-E04` ledger, `"omniscient"` overreach & joint `-17 マポ` accountability, wide-terrace `cue 230` Keroppe attribution & Keroppe `TIMBRE_ONLY_REAR_OR_OVERHEAD` tag, the E03->E04 `マポ` coinage seam, shutter-fist vector, and 3 prosody beats. | Zero factual errors in Phase D findings (`10/10` independently verified via `POST-REV-PR-E04-01`–`05` and accepted in full). | Adjudicated across all `10` findings (`CRIT-FIND-E04-001`–`010`) |

---

## 5. Complete Phase D -> Phase E Critical Review Adjudication Table (`CRIT-FIND-E04-001` – `010`)

| Finding ID | Severity | Critical Defect Summary | Independent Principal `post-review` Verification (`< 1414.7 s`) | Disposition | Exact Propagated Locations (Reading & Cumulative State) |
|---|---|---|---|---|---|
| **`CRIT-FIND-E04-001`** | **`BLOCKING`** | Fabricated Azu quote (`顔隠してるやつは信用できない` / `"and distrusts faceless accounts"`) carried from Principal Stage 1 into §2 Synopsis and `CLM-0036`. | **`POST-REV-PR-E04-01` CONFIRMED:** Full regex scan of `E04_ja_cues.tsv` (`0` hits) + `23.0 s` isolated WAV (`02:44–03:07`) prove Azu speaks ONLY `最初から70点目指してるやつは / 絶対70点も取れないし` (`cues 74–75`) & `ほんとそれ / 無難とかしょうもなくて無理` (`cues 80–81`). | **`ACCEPT_IN_FULL`** | Purged from Reading §2, `CLM-0036`, `VOI-E04_0004`, `BEH-E04_0003`, documented in `POST-CHK-E04-09`; State §1.2, §3, §4.5. |
| **`CRIT-FIND-E04-002`** | **`MATERIAL`** | False `"zero audible [offscreen] SFX"` claim for the `00007 -> 00003` red drain (`19:47.8–19:52.5`) in `RULE-0022` and `OBS-E04_0012` (`GAP-05`). | **`POST-REV-PR-E04-02` CONFIRMED:** Deterministic `250 ms` WAV scan (`1187.5–1193.5 s`) reveals continuous slot-spin roll (`-28.3` to `-28.1 dBFS`, `1191.00–1192.00 s`) peaking in a crisp register chime (`-22.17 dBFS` RMS / `-5.42 dBFS` stereo pk, `-5.49 dBFS` mono pk at `19:52.2`). | **`ACCEPT_IN_FULL`** | Updated Reading §2, `LOC-E04_0008`, `CLM-0045`, `RULE-0022`, `ISL-10`, `OBS-E04_0012` (`GAP-05`), `POST-CHK-E04-10`; State §1.2, §6, §7, §8, §9. |
| **`CRIT-FIND-E04-003`** | **`MATERIAL`** | Miscomputed post-credit coda cadence (`5.93 s/cut`) contradicting `E04_frames_index.tsv` & `VA-FORM-E04-001` (`4.80 s/cut`). | **`POST-REV-PR-E04-03` CONFIRMED:** Exact `shot_change` index lists `5` coda cuts (`1111` `1390.973 s`, `1115` `1398.230 s`, `1118` `1401.358 s`, `1122` `1409.116 s`, `1124` `1411.994 s`): `23.98 s / 5 = 4.80 s/cut`. | **`ACCEPT_IN_FULL`** | Fixed in Reading `LOC-E04_0010`, `OBS-E04_0001`, `POST-CHK-E04-09`; State §1.1, §8. |
| **`CRIT-FIND-E04-004`** | **`MATERIAL`** | Omitted 5 active entering `REL` edges (`REL-0002`, `0004`, `0005`, `0014`, and major adversarial dyad `REL-0016` Azu <-> Keroppe), omitted inactive carry-forward line, and collapsed the canonical `MAEBASHI-V2-BEH-E04` ordinary-conduct ledger. | Cross-verified directly against `E03_exit_state.md` & all 4 frozen Stage 1 logs. | **`ACCEPT_IN_FULL`** | Restored `REL-0002/0004/0005/0014/0016` + inactive carry-forward line in Reading §5.1 & State §5.4; restored canonical `MAEBASHI-V2-BEH-E04_0001`–`0006` in Reading §4.4 & State §3. |
| **`CRIT-FIND-E04-005`** | **`MATERIAL`** | Epistemic overreach (`"confirmed omniscient shop surveillance"`) in `STATE-E04_0007` and asymmetric accountability framing in `CLM-0038` / `ETH-0014` focusing solely on Yuina's final `-2 マポ` cast while underplaying Mai and Yuina's joint `-17 マポ` spree. | Cross-verified against `13:01` startled Keroppe (`おっ、あっ`), `09:46` motive silence, and `19:08–19:56` Mai+Yuina spending sequence. | **`ACCEPT_IN_FULL`** | Downgraded Keroppe to `"multi-day shop-register surveillance (はや数日; non-shop/motive [UNK], startled 13:01)"` in `STATE-E04_0007`; broadened `CLM-0038`, `STATE-E04_0002`, `ENC-E04_0001`, & `ETH-0014` to joint Mai+Yuina `-17 マポ` accountability; propagated to State §1.2, §2.2, §7, §9. |
| **`CRIT-FIND-E04-006`** | **`MATERIAL`** | Un-audited non-frontal speaker traps (`cues 101–102`, `225–232`, `283–284`, `399`), missing correction of JP-Voice's `cue 230` slip (Azu -> Keroppe), and Keroppe `ONSCREEN_LIP` overclaim on static collage `cue 473` & tiny midair `タタトゥトゥ！`. | **`POST-REV-PR-E04-04` CONFIRMED:** Direct audition of 4 isolated WAVs proves **Keroppe speaks BOTH `229` & `230`** (falsifying JP-Voice Azu on `230`), verifies `101/102`, `283/284`, `399`, and confirms zero readable lip-flap on Keroppe `19:13.4` / `19:15.4`. | **`ACCEPT_IN_FULL`** | Added Non-Frontal Attribution Trap Table in Reading §4.2 & `POST-CHK-E04-11`; fixed Keroppe tag to `TIMBRE_ONLY_REAR_OR_OVERHEAD` across `POST-CHK-04`, `VOI-E04_0007`, `DIV-E04-012`; propagated to State §4.5 & §5.4 (`REL-0014`). |
| **`CRIT-FIND-E04-007`** | **`MATERIAL`** | Buried the E03->E04 `マポ` coinage continuity quirk (`001060` printed `消費マポ` & E03 spoken `マポ` vs. E04 Yuina coining `マポ` anew at `06:38–07:04`) in a parenthetical instead of surfacing it inside `CLM-0045` & `RULE-0020`. | Verified directly against `E03_exit_state.md` (`RULE-0018`, `001060`/`001061`) & E04 `06:38–07:04`. | **`ACCEPT_IN_FULL`** | Surfaced explicitly as `OPEN` continuity quirk inside BOTH Reading `CLM-0045` & `RULE-0020`; propagated to State §1.2, §7, §9. |
| **`CRIT-FIND-E04-008`** | **`MINOR`** | Imprecise shutter-fist vector (`"winds her right fist up/outward"`) vs. exact back-to-shutter overhead/inward cock -> backward strike behind head (`21:38.5–21:39.55`). | Verified against `obs_visual_acting.md` & subsecond `seg06` frames (`21:38.5`, `21:39.1`, `21:39.3–39.55`). | **`ACCEPT_IN_FULL`** | Refined exact embodied trajectory in Reading `POST-CHK-E04-05`, §2, `LOC-E04_0009`, `CLM-0040`, §7.2, `OBS-E04_0006`; State §1.2, §6, §8. |
| **`CRIT-FIND-E04-009`** | **`MINOR`** | Three omitted uncaptioned prosody beats (`05:46.8` Keroppe `お？`, `08:24.8–26.2` Kyoka `うん…` + teammates' `あ…`, `15:32–38` Yuina's `あれ？お客さん？ あー、らっしゃいませーい！`) and omitted explicit naming of `"Mai and Yuina"` as `マポチャージ` casters in §2 Synopsis. | **`POST-REV-PR-E04-05` CONFIRMED:** Direct WAV auditions (`08:23.5–28.0`, `15:32.0–39.0`) + `seg02` verify all three beats cleanly. | **`ACCEPT_IN_FULL`** | Added all 3 beats to `DIV-E04-006`/`008`/`010` & `POST-CHK-E04-11`; explicitly named **"Mai and Yuina"** in Reading §2 & `LOC-E04_0008`; propagated to State §4.5 & §9. |
| **`CRIT-FIND-E04-010`** | **`MINOR`** | Extend §1.2 Post-Release Table to log Phase E primary-source adjudications (`POST-CHK-E04-09`–`11`) transparently. | Full audit of §1.1–§1.2 traceability. | **`ACCEPT_IN_FULL`** | Extended Reading §1.1 (5-worker synthesis) & §1.2 table (`POST-CHK-E04-09`, `10`, `11`). |

---

## 6. Handoff §15.6 Named-Subject & Referential-Clarity Verification Receipt

- **Canonical Subject Naming Audit:** **`PASS`** across §2 Synopsis, §4 Subject Register/Voice/Exit States/Conduct, §5 Relationships, §6 Magic/Encounter/Ethics, §7 Music, and §8 Visual/Spatial Index:
  - All Phase D §15.6 defects (`CRIT-FIND-E04-001` fabricated Azu quote; `CRIT-FIND-E04-004` omitted active `REL` edges & `BEH-E04`; `CRIT-FIND-E04-006` wide-terrace `cue 230` Azu->Keroppe & Keroppe `TIMBRE_ONLY_REAR_OR_OVERHEAD`; `CRIT-FIND-E04-009` explicit `"Mai and Yuina"` caster naming) are resolved and verified.
  - Honest naming boundaries preserved throughout: **`保坂`** (`Hosaka Yua`, CV `鬼頭明里`) strictly **credit-only** (`優愛ちゃん` / `優愛姉ぇ` in dialogue); **`[かみい]ずみマイ 作`** hiragana surname fragment newly visible on childhood notebook (`000594`) while full kanji surname `上泉` remains unspoken aloud; role-only **`マイの父`** / **`マイの母`**; unnamed, unvoiced **`お姉ちゃん`** (`000022` portrait + `cue 16` `[REP]`); credit-only surnames for Kyoka & Choko.
- **Formatting & Private-Path Sanitization Audit:** Strict LF (`\n`), zero trailing whitespace, zero UTF-8 BOM, exact `draft_noncurrent` YAML frontmatter at byte 0, and **zero** private local filesystem paths or transient helper filenames across all three published candidate files.

---

## 7. E03 -> E04 Prospective Delta & Frozen Exit Frontier Entering `MAEBASHI-E05`

- **Frozen E01–E03 Hypothesis Adjudications (locked verbatim before appending):**
  - `CONFIRMED`: `HYP-0002` (durable détente), `HYP-0004` (elaborated: active `マポ` consumption economy), `HYP-0007` (unchanged), `HYP-0008` & `HYP-0009` (closed E03), **`HYP-0017`** (E04 squarely foregrounds Kamiizumi Mai).
  - `STRENGTHENED`: `HYP-0001` (Mai inner life opened; exact wishes `OPEN`), `HYP-0003` (withheld `RULE-0020`, `はや数日` wait, `-2 マポ` billing, consumer-loan pitch; blue zipper `4×` still `OPEN`), **`HYP-0012`** (Keroppe's multi-day silence pattern corroborated).
  - `PARTIALLY CONFIRMED / REVISED`: **`HYP-0013`** (missing points, Keroppe exposure, trust rupture & apology occurred, yet Mai refuses to disclose what she bought `[UNK]`).
  - `PARTIALLY FALSIFIED / PIVOTED`: **`HYP-0016`** (pivots immediately from theft audit to consensual `マポチャージ` spending `00020 -> 00001`).
  - `PRESERVE / UNTESTED OR UNCHANGED IN E04`: `HYP-0005`, `HYP-0006`, `HYP-0010`, `HYP-0011` (slightly enriched via `Not found`), `HYP-0014`, `HYP-0015`, `HYP-0018`.
- **Newly Frozen Prospective Hypotheses Locked Pre-E05 (`MAEBASHI-V2-HYP-0019` – `0024`):** Mai's undisclosed covert `マポ` drain funded/accelerated `無難コーディネーター熊井` (`0019`); direct E05 continuation without rewind testing whether Mai rejects surrendering `熊井` (`0020`); RED `00001` operational vulnerability / `00000` penalty test (`0021`); Mai arc unifying `70点` armor & `[大]技林` craft via Mai-centered bounded `M3` song, Yua arena & botanical token (`0022`); Yua's status arrogance masking Tokyo/Miss-Contest insecurity parallel to Azu's `同族嫌悪` (`0023`); mid-episode 4-witch eyecatch functioning as a systematic focal-witch omission index (`0024`).
- **Dual Viewer-Only Knowledge Boundaries Active Entering `MAEBASHI-E05`:**
  1. Yuina, Kyoka, Mai, and Choko (plus Yua) still have **zero knowledge** of Azu's fuller real body and interior-only slimming bargain (E02–E03).
  2. Yuina, Azu, Kyoka, Choko, AND Keroppe have **zero knowledge** of Yua's rainy midnight intercom ultimatum to Mai (`じゃあ 熊井のアカウント… 私にちょうだい`, `23:11–23:34.95`).
  *(Additionally, Mai's exact prior covert `マポ` purchase remains `[UNK]` to teammates and viewer alike; Mai remains unaware that Azu called her `大好きな友達` during the `臨江閣` time-stop.)*
- **Procedural Upgrades Reinforced in E04 for `MAEBASHI-E05`–`E12`:**
  1. **Zero Unverified Dialogue Quotes:** Every quoted Japanese phrase or paraphrase attributed to a character in Principal prose MUST be regex-verified directly against the bound `ja_cues.tsv` and lossless WAV before candidate freeze (prevented carrying a fabricated Azu quote forward).
  2. **Deterministic Acoustic Scans on Quiet Cutaways:** Never assert `"zero audible SFX"` on a short silent-seeming gap (`19:47.8–19:52.5`) without running a `250 ms` RMS/peak scan across the exact interval (recovered the `-5.42/-5.49 dBFS` register chime at `19:52.2`).
  3. **Full Non-Frontal Attribution Audit & Complete Carry-Forward Tables:** Audit every wide, rear-head, inset, or static-collage dialogue cluster directly on isolated WAV before promotion (caught JP-Voice's `cue 230` Azu->Keroppe error and tightened Keroppe's `TIMBRE_ONLY_REAR_OR_OVERHEAD` tags), and carry forward ALL active entering `REL` edges plus a dedicated canonical `BEH` ledger in every episode reading.

---

## 8. Final Atomic Closeout Receipt

- **Closeout Decision:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`**
- **Active Cumulative High-Water Mark:** **`MAEBASHI-E04`**
- **Published Candidate Deliverables Verified & Synchronized:**
  1. `MAEBASHI_V2_E04_INDEPENDENT_AV_READING.md` (`draft_noncurrent`, `do_not_use_as_current_authority: true`)
  2. `MAEBASHI_V2_E04_UNIT_TRANSACTION.md` (`draft_noncurrent`, `do_not_use_as_current_authority: true`)
  3. `MAEBASHI_V2_INDEPENDENT_STATE.md` (advanced `MAEBASHI-E03` -> `MAEBASHI-E04`, preserving every E01, E02, and E03 record and all three Frozen Deltas `E01`–`E03` verbatim; `draft_noncurrent`, `do_not_use_as_current_authority: true`)
- **Next Sequential Candidate Unit:** **`MAEBASHI-E05`**
