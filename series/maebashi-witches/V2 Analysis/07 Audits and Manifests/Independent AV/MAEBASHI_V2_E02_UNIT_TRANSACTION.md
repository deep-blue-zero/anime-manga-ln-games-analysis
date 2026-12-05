---
title: "Maebashi Witches — E02 Independent AV Unit Transaction & Reconciliation Record (V2)"
series: MAEBASHI
episode: 2
episode_code: E02
unit_id: MAEBASHI-E02
artifact_id: MAEBASHI_V2_E02_UNIT_TRANSACTION
artifact_type: independent_unit_transaction
generation: V2
run_id: MAEBASHI-V2-IND-AV-01
analysis_mode: independent_continuous_av_sequential
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "TV Episode 02 (MAEBASHI-E02-RAW-WEBRIP, 00:00:00.000–00:23:34.910; next-episode preview quarantined); independent blind V2 run with E01 entering state and zero V1 exposure"
---

# Maebashi Witches — Episode 02 (`MAEBASHI-E02`) Unit Transaction & Reconciliation Record

## 1. Bound Source Objects, Packet & Calibration Hashes

| Bound Object | Scope / Metrics | SHA-256 | Status |
|---|---|---|---|
| `MAEBASHI_V2_BLIND_WORKER_PACKET.md` (v2.0) | Neutral protocol & epistemic rules | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` | `VERIFIED` |
| `E01_exit_state.md` (Entering Frontier) | Strictly blind V2 E01 exit state (`MAEBASHI-E01`) | `60af861e4b8880f9c206ed6d96d35d3398358a51852489d7e20d55296363eb3c` | `VERIFIED` |
| `MAEBASHI-E02-RAW-WEBRIP` | `609,813,985 B`, `1420.963 s` (authorized `00:00:00.000`–`00:23:34.910`) | `bf02691e3d0cf50b3d0609512c607340aa67dd8b2306e9b06c49c937cc24291e` | `PRIMARY_SOURCE` |
| `probe_00m00s_00m30s.mp4` | `00:00:00.000`–`00:00:30.030` (`+0.0 s`) | `2d7bde9a635c0d0d00158d8d162ffbe964666528a2d9085168bbcd011981f828` | `PASSED_ALL_5` |
| `seg01_00m00s_04m10s.mp4` | `00:00:00`–`00:04:10` (`+0.0 s`, `25,845,317 B`) | `c0a27fccea78f292d3fabbeabf9147ae53f12e195af463792f6c745c5ea07967` | `COMPLETE` |
| `seg02_04m00s_08m10s.mp4` | `00:04:00`–`00:08:10` (`+240.0 s`, `23,972,944 B`) | `ce10b1af52c2193e7058462ec880d1353b8684ed7735302169858c11136d86ac` | `COMPLETE` |
| `seg03_08m00s_12m10s.mp4` | `00:08:00`–`00:12:10` (`+480.0 s`, `24,860,103 B`) | `28b3c4fc54d89d092865a3506a2a11f26a7a2544fb965d9a7c9e10278d3283d` | `COMPLETE` |
| `seg04_12m00s_16m10s.mp4` | `00:12:00`–`00:16:10` (`+720.0 s`, `26,213,923 B`) | `57d77b0286910c36bc7fb1dd620111d4a3e3d75701b5999a068b95572b682892` | `COMPLETE` |
| `seg05_16m00s_20m10s.mp4` | `00:16:00`–`00:20:10` (`+960.0 s`, `24,737,213 B`) | `9b6c4024ced63af819ab8a303ed2f3d5c096921ba8845c8b52fa1b1d0e105fa7` | `COMPLETE` |
| `seg06_20m00s_23m35s.mp4` | `00:20:00`–`00:23:34.910` (`+1200.0 s`, `25,553,010 B`) | `439498974459a8f26889c167982936e1663207ff21f1166f1ded18faf5883a6d` | `COMPLETE` |
| `MAEBASHI-E02-JP-ASS` / `E02_ja_cues.tsv` | `539` raw lines / `537` main cues (`480` Dial, `47` OP, `10` ED) | `83dbde2bb208cf1c4c4458a50f438b05d828e2efeb83562ec0c2b848dd0b0187` / `7bf715db23b7c3dc9556f4085665260815054816a07d3c328469592074cf3951` | `COMPLETE` |
| `E02_frames_index.tsv` | `762` rows (`< 1414.7 s`, last row `1413.579 s`) | `5e0292ddcedfe32f35a35c318c9cb0f83c7f55f746ea5df7daef20c034ba5620` | `COMPLETE` |
| `E02_audio_no_preview.wav` | `249,589,838 B`, `44.1 kHz` stereo PCM, `1414.908 s` | `b0318d24bd8b6d85f0ef9e02c0b5f0ec32a83ed19fccede32f31d248650b3027` | `COMPLETE` |
| Quarantined Next-Episode Preview | `00:23:34.910`–`00:23:40.963` (`>= 1414.91 s` / stills `>= 1414.7 s`) | `8587accc9d5d338c9befc28316aeb13a52b3e389dbd21fd0335d10bb5f5fcc17` | `OUT_OF_SCOPE` / `QUARANTINED_PARATEXT` (UNINSPECTED) |

- **Clock Calibration Verification:** `source_time_sec = source_start_sec + clip_time_sec`; verified `0.000 s` offset and `0.000 s` drift across seven independent episode anchors (`00:02.07`, `00:27.72`, `04:14.55`, `11:40.80`, `13:36.98`, `19:48.50`, `23:28.18`).

---

## 2. Five-Worker Stage 1 Execution, Isolation & Telemetry Receipt

- **Stage 1 Pre-Freeze Timestamp:** `freeze_utc: 2026-12-05T06:55:00Z`.
- **Coordinator Isolation Audit Result:** `all_isolated: true`, `violations: 0` across all five Stage 1 worker transcripts (`346` independent source reads; `blind_order_achieved: true`; zero peer cross-reads, zero V1/repo/web/E03+ access, zero preview `>= 1414.7 s` inspection).
- **Model & Effort Telemetry Separation (Packet §4 / `CRIT-FIND-E02-005`):**
  - *Worker Self-Observation:* **`UNKNOWN`** across all five workers (internal model string and server-side effort settings are hidden inside subagent context).
  - *Coordinator Host-Transcript Telemetry Audit:* Independently observed `model_id_observed: gemini-4-neon-xhigh` across all five participants (`Model: inherit` requested; internal server-side effort knob beyond model ID suffix remains `UNKNOWN`).

| Participant ID | Role | Frozen Stage 1 Artifact | Lines / Bytes | SHA-256 | Isolation & Blindness |
|---|---|---|---|---|---|
| `mw-principal-e02` | Principal AV Analyst & Integrator | `frozen/obs_principal.md` | `236` / `75,972 B` | `0bbb80cfea1cbdaeec2f047787c4e75326fbc5b2440a1e2866d021878de5e2e8` | `ISOLATED` / `blind: true` |
| `mw-jp-voice-char-e02` | Japanese Language, Voice & Character | `frozen/obs_jp_voice_char.md` | `384` / `76,343 B` | `1e42cf530add837dadb0744ede4d9ec0d2a1c9b3dbdfd969b22beb09d17e2d18` | `ISOLATED` / `blind: true` |
| `mw-music-sound-e02` | Music & Sound Dramaturgy | `frozen/obs_music_sound.md` | `278` / `66,812 B` | `d01abb0c623967c1ce51d911b51b65d3a2224a09dd2a75288d4c666b0ab36ec4` | `ISOLATED` / `blind: true` |
| `mw-visual-acting-e02` | Visual Direction & Embodied Acting | `frozen/obs_visual_acting.md` | `319` / `64,099 B` | `a113bb3bb7268c37038aedd9e80ac9f1c0f5d5b656704c6354ab675cde0ef8b8` | `ISOLATED` / `blind: true` |
| `mw-critic-e02` | Independent Critical Reviewer | `frozen/obs_critic_pre_exposure.md` | `246` / `57,954 B` | `f5a84af65df1a88104547fb4194d6ce4ca8326e4df7ad2a2744fcf704b48b496` | `ISOLATED` / `blind: true` |

- **Intermediate Stage 2–3 Artifacts:**
  - Phase C Candidate Reading: `candidate_reading_e02.md` (`358` lines, `85,643 B`, SHA-256 `9068cc2ab849a9319a1fb3e61f86935f4e35f4ae5501766b0ca4e621d31143ad`).
  - Phase D Post-Exposure Critical Audit: `critic_review_post_exposure.md` (`195` lines, SHA-256 `32366b41a431da68b623b0d983966c221bd00eecc0a5a38b612dfe14e06a0cc9`, verdict `RETURN_FOR_REVISION`, `3 BLOCKING`, `6 MATERIAL`, `2 MINOR`).

---

## 3. Requirement vs. Inspection Matrix

| Analysis Channel | Requirement | Inspection Status | Observed Precision / Limits |
|---|---|---|---|
| Entering Continuous-AV Probe (`00:00`–`00:30`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | Passed independently across all 5 workers; `~1.0 fps` effective visual rate + full Japanese audio |
| Full Chronological Continuous AV (`seg01`–`seg06`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | Strict sequential source order (`+0.0 s` to `+1200.0 s`, `0.000 s` drift) |
| Japanese Dialogue & Lyric Cue Witness (`E02_ja_cues.tsv`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | All `537` cues audited; `0` OP/ED lexical errors; `19` divergence/omission/control entries (`DIV-E02-001`–`019`) |
| Full-Resolution `1080p` Stills (`< 1414.7 s`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | `50+` distinct stills verified across cast/staff credits, `00003`, `91.323年後`, flyers, `Marl` `¥200,000`, `MOGUTAN`, `PALADA`, `グミのメグミ`, condo, bedroom mirror |
| Subsecond Multi-Frame Bursts (`2`–`5 fps`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | Verified Attempt A chant, `cue 258`, `09:30` Keroppe groan, `09:41` Mai behind Kyoka, `11:43.6` Yuina grin, `21:37`–`21:39` Rinko/Azu cut, `23:15`–`23:18` stage bows, `23:20`–`23:34` Azu body expansion |
| Deterministic `44.1 kHz` WAV Acoustics (`E02_audio_no_preview.wav`) | `REQUIRED` | `COMPLETE_FOR_DECLARED_SCOPE` | Exact RMS/peaks, 4 digital-zero seams, OP `165.21 BPM` & ED `100.00 BPM`, signed FFT waveform reuse (`r=+0.6349`, `r=+0.9196`, controls `-0.0485` / `<=0.0622`), `4.82 s` ED L-cut, `-12.1 dB` roll call, `-7.29 dB` `デブ嫌い` inversion |
| E02 Next-Episode Preview (`00:23:34.910`–`00:23:40.963`) | `OUT_OF_SCOPE` | `QUARANTINED_PARATEXT` (UNINSPECTED) | Strictly excluded across all stages |

---

## 4. Substantive Stage 1 Digest & Canonical ID Crosswalk

- **Principal (`obs_principal.md`):** Chronological dramatic architecture (`LOC-E02_0001`–`0009`), E01 `HYP-0001`–`0006` prospective adjudication, 4-fps bedroom body-expansion verification (`23:22.8`–`23:26.7`), ethical appraisals (`ETH-0005`–`0008`), and six Phase C `post-release` cross-participant checks (`POST-CHK-E02-01`–`06`) plus five Phase E `post-review` checks (`POST-REV-E02-01`–`05`).
- **JP Language, Voice & Character (`obs_jp_voice_char.md`):** Full pronoun/register census (`VOI-E02_0001`–`0012`), `-12.1 dB` roll-call lag (`07:44` vs. `07:45`), semantic projection chain onto Rinko (`cue 462 -> 464 -> 520`), Azu's pre-dossier scoff (`18:04`) and swallowed grunt (`12:03`), `cue 147` (`OPEN`), `cue 258` = Mai solo (`POST-CHK-E02-05`). *(Three imported errors caught & corrected: `03:41` broom vs. lint roller via `POST-CHK-E02-03`; `09:30` Keroppe groan vs. Kyoka via `CRIT-FIND-E02-002`; `12:10` Yuina bright rebound vs. deflated stammer via `CRIT-FIND-E02-006`.)*
- **Music & Sound (`obs_music_sound.md`):** Complete 23-cue `M0`–`M3` screening (`MUS-E02_0001`–`0023`: `0` `M3`, `11` `M2`, `12` `M1`), Attempt A Mai solo catch (`POST-CHK-E02-01`), signed FFT splice/misfire proofs (`+0.6349`, `+0.9196`), `4.82 s` ED L-cut & `+9.08 dB` arc + non-exclusive ED counterevidence, independent bedroom piano (`|r|<=0.0622`), `-7.29 dB` whisper inversion, 4 digital-zero seams, and 1080p music/sound credits. *(Slips caught & corrected: Rinko wish via `POST-CHK-E02-02`, `cue 233` Mai via `POST-CHK-E02-03`, `12:47` shutter lockout via `POST-CHK-E02-04`, lollipop `[AUD/DERIVATIVE]` hedging via `CRIT-FIND-E02-007`, and Attempt A/E01 causal overreach via `CRIT-FIND-E02-003`/`004`.)*
- **Visual Direction & Embodied Acting (`obs_visual_acting.md`):** `394` `shot_change` cadence bands (`OBS-E02_0001`–`0018`), dual-footstep match cut (`01:48.7`–`01:48.9`), split-screen cohesion meter (`001203`), optical containment frames, Azu offscreen-gap ledger, 3-way domestic contrast (Ogo home vs. Kyoka concierge condo vs. Azu ordinary bedroom), 5-phone matrix (`001329`), Keroppe zipper timestamps, ED staff credits (`山元隼一`, `ユウ イナミ`, `林 絢雯`), and 5 production-economy tests. *(Error caught & corrected: false Yuina `23:16.55` stage bow removed via `CRIT-FIND-E02-001`.)*
- **Critical Reviewer (`obs_critic_pre_exposure.md` & `critic_review_post_exposure.md`):** Pre-exposure verification of `cue 54` = Azu, `~7:04` clock, `JITAKU` flag, `Maebashi Witches!` sting, viewer-only bedroom boundary, and post-exposure discovery of 3 `BLOCKING`, 6 `MATERIAL`, and 2 `MINOR` defects (`CRIT-FIND-E02-001`–`011`).

- **Canonical Global ID Continuation Verified (Zero Collisions with E01):**
  - `MAEBASHI-V2-CLM-0011` – `0021` (after E01 `0001`–`0010`)
  - `MAEBASHI-V2-HYP-0001` – `0006` adjudicated forward (original E01 formulations preserved untouched) + new frozen `MAEBASHI-V2-HYP-0007` – `0012`
  - `MAEBASHI-V2-REL-0001` – `0011` carried/updated + new `MAEBASHI-V2-REL-0012` – `0015`
  - `MAEBASHI-V2-RULE-0001`, `0004`, `0005`, `0008` updated + new `MAEBASHI-V2-RULE-0010` – `0016`
  - `MAEBASHI-V2-ETH-0005` – `0008` (after E01 `0001`–`0004`)
  - Episode-scoped E02 IDs: `LOC-E02_0001`–`0009`, `STATE-E02_0001`–`0007`, `BEH-E02_0001`–`0007`, `VOI-E02_0001`–`0012`, `DIV-E02-001`–`019`, `INT-E02_0001`–`0009`, `MUS-E02_0001`–`0023`, `MS-SND-E02-001`–`018`, `OBS-E02_0001`–`0018`, `ENC-E02_0001`.

---

## 5. Complete Critical Review Adjudication Table (`CRIT-FIND-E02-001` – `011`)

| Finding ID | Severity | Critical Challenge Summary | Independent `post-review` Verification | Disposition | Applied Action Across E02 Artifacts |
|---|---|---|---|---|---|
| `CRIT-FIND-E02-001` | **`BLOCKING`** | Yuina falsely listed among `23:16.55` stage bowers; `cue 536` plausibility tilted toward Yuina | `POST-REV-E02-01` (`5 fps` 15-frame burst `23:15.0`–`23:18.0` + WAV): **ONLY Kyoka (`23:15.2`) & Mai (`23:16.6`–`23:17.2`) bow 90°**; Yuina remains frozen upright facing Azu's exit alongside Choko | **`ACCEPT_IN_FULL`** | Removed Yuina bow across `§1.2`, `§2.1`, `§3.2`, `§4.1`, `§7`, `§8.2`, `§10.3`, & cumulative state; rebalanced `cue 536` (`OPEN` / `OFFSCREEN_TIMBRE`) to Mai primary-plausible / Yuina secondary-plausible |
| `CRIT-FIND-E02-002` | **`BLOCKING`** | `09:30` `うーん…` misattributed to "Kyoka's sympathetic sigh" | `POST-REV-E02-02` (`5 fps` 9-frame burst `09:29.4`–`09:31.2` + WAV): unmistakable adult male Sugita Tomokazu groan synced to **Keroppe's** open mouth (`09:30.0`–`09:30.6`); Kyoka's mouth stays 100% closed | **`ACCEPT_IN_FULL`** | Purged Kyoka sigh from `REL-0006`, `VOI-E02`, `DIV-E02-009`, & state; reattributed `09:30` `うーん…` to Keroppe (`ONSCREEN_LIP` + male timbre) |
| `CRIT-FIND-E02-003` | **`BLOCKING`** | Self-contradiction & confounding fallacy between `CLM-0012` ("falsifies `<5`") and `RULE-0001`/`RULE-0013` ("requires 5") | Direct audit of `POST-CHK-E02-01` & `cues 477–510`: Azu's abstention made Attempt A a 1-witch Mai solo; `cue 509` states onstage unity (`気持ちを一つにしないと`), not a 5-witch song minimum | **`ACCEPT_IN_FULL`** | Aligned `CLM-0012`, `RULE-0001`, `RULE-0013`, `§6.1`, `§10.3`, & state: 2-witch earnest song capacity strictly **`UNTESTED`**; mere 5-body presence falsified; onstage unity rule anchored |
| `CRIT-FIND-E02-004` | **`MATERIAL`** | `CLM-0017` overreaches by claiming E02 unity rule "rules out" non-earnest resistance in E01 `CLM-0010` | Direct check of `cues 129–130`, `229`: Keroppe confirms heavy pre-open assistance (`たくさんお手伝いしちゃったし`) withdrawn in E02, confounding elimination of E01 magical assist | **`ACCEPT_IN_FULL`** | Downgraded `CLM-0017` cleanly; preserved E01 `MAEBASHI-V2-CLM-0010`'s three-way rival split strictly **`OPEN`** |
| `CRIT-FIND-E02-005` | **`MATERIAL`** | `§0` stamped coordinator telemetry label as worker-observed runtime violating Packet §4 | Packet §4 + Coordinator Stage 3 receipt check | **`ACCEPT_IN_FULL`** | Separated worker self-observation (`UNKNOWN`) from Coordinator host-transcript audit (`model_id_observed: gemini-4-neon-xhigh`, effort knob `UNKNOWN`) in `§0` & Transaction §2 |
| `CRIT-FIND-E02-006` | **`MATERIAL`** | Yuina `12:10` `cue 316` mischaracterized as "soft deflated stammer" | `POST-REV-E02-03` (WAV `12:02`–`12:12`): fractional startled beat (`あっ…あ…`) instantly rebounding bright/energetic (`うんっ！だねっ！`) | **`ACCEPT_IN_FULL`** | Corrected `CLM-0015`, `STATE-E02_0001`, `VOI-E02`, `DIV-E02-011`, & state; anchored `CLM-0015` hurt evidence cleanly to `11:43.6` flinch & `16:31`–`16:51` `ペラペラガール` |
| `CRIT-FIND-E02-007` | **`MATERIAL`** | Unhedged verbatim quotation of Keroppe's muffled `19:59` lollipop vocalization across text & `HYP-0012` | `POST-REV-E02-04` (`2 fps` burst + WAV `19:57.5`–`20:02.0`): tongue wrapped around lollipop making wet muffled slurping (`んー、なるなるん…ぺろっぺろっ`) | **`ACCEPT_IN_FULL`** | Re-tagged explicitly as `[AUD/DERIVATIVE]` across `§1.2`, `§2.1`, `§3.2`, `DIV-E02-015`, `§6.3`, `§9.1`, & state; grounded `HYP-0012` primarily in lollipop non-intervention + `cue 507` `さっきから` |
| `CRIT-FIND-E02-008` | **`MATERIAL`** | Missing explicit Character-vs.-Viewer knowledge boundary on Azu's bedroom reversion | Packet §2 + `seg06` (`23:12`–`23:34.9`) audit | **`ACCEPT_IN_FULL`** | Added unmistakable explicit statement across `§1.2`, `STATE-E02_0002`, `REL-0001`, `§10.3`, `§10.4`, & cumulative state that Yuina/Kyoka/Mai/Choko/Rinko have **zero knowledge** of Azu's bedroom reveal (viewer-only; Keroppe `[UNK]`) |
| `CRIT-FIND-E02-009` | **`MATERIAL`** | Dropped music/sound/ED credits, divergences (`cue 54`/`へ？`, `06:28`, `Maebashi Witches!`), ED counterevidence, `~7:04`/`JITAKU`/zipper locators, OP paratext notes; `09:41` Mai blocking & `21:37`–`21:39` attribution slips | `POST-REV-E02-05` (`2.5 fps` `09:40.5`–`09:41.7`, `4 fps` `21:37.0`–`21:39.5`, 3 WAVs + frozen logs): all dropped facts confirmed; **`09:41` 3-frame burst refined both readings** (Mai raises palm behind shoulder `09:40.9`, then grips Kyoka's right sleeve `09:41.3`); `21:37.2`–`21:37.9` Rinko (`OFFSCREEN_TIMBRE`) -> `21:38.0` Azu (`ONSCREEN_LIP`) | **`ACCEPT_IN_FULL`** *(with `POST-REV-E02-05` 3-frame refinement on `09:41`)* | Restored all credits, divergences (`DIV-E02-004`, `008`, `014`, `017`, `019`), ED non-exclusive counterevidence, `~7:04`/`JITAKU`/5 zipper timestamps/OP paratext details, exact `09:40.9`->`09:41.3` two-beat blocking, and `21:37.2`–`21:39.2` cut attribution |
| `CRIT-FIND-E02-010` | **`MINOR`** | Handoff §15.6 referential-clarity fixes (identity errors, genericized groupings in `REL-0012` & `§6.1`–`§6.2`, overstated `§10.4`) | Direct full-text audit of `MAEBASHI_V2_E02_INDEPENDENT_AV_READING.md` | **`ACCEPT_IN_FULL`** | Fixed all identity/attribution tags, named bowing (`Kyoka, Mai`) vs. upright (`Yuina, Choko`) pairs in `REL-0012` & active Attempt B chanters (`Choko, Yuina, Kyoka, Mai`) in `§6.1`–`§6.2`, and tightened `§10.4` accurately |
| `CRIT-FIND-E02-011` | **`MINOR`** | `§0` says "six" then lists seven anchors; `RULE-0016` heading subtly favors "Glamour" | Direct check of `§0` & `§8.1` | **`ACCEPT_IN_FULL`** | Fixed `six` -> `seven` anchors and neutralized `RULE-0016` heading to `Bedroom Luminous Silhouette Expansion / Physical Reversion (Mechanism [UNK])` |

---

## 6. Handoff §15.6 Referential-Clarity & Hygiene Verification Receipt

- **Named-Subject & Referential Audit (`MAEBASHI_V2_E02_INDEPENDENT_AV_READING.md` & `MAEBASHI_V2_INDEPENDENT_STATE.md`):**
  - `UNVERIFIED_NAME_LEAK`: **`0`** (all canonical names grounded strictly in E01–E02 dialogue and `1080p` credits; unnamed E01 camera man and `CAMERA AKAGI` kept separated from unverified identity assertions).
  - `INCORRECT_IDENTITY_OR_ATTRIBUTION`: **`0`** (all Phase D identity errors cleared via `POST-REV-E02-01`, `02`, `05`).
  - `UNNECESSARY_GENERICIZATION`: **`0`** (bowing vs. frozen-upright stage pairs and 4 active Attempt B chanters explicitly named).
  - `VIEWER_VS_CHARACTER_BOUNDARY`: **`VERIFIED`** (post-credit bedroom expansion explicitly walled off as viewer-only entering E03).
- **Formatting & Sanitization Gate (Deterministic Verification Across All 3 Closeout Deliverables):**
  - Exact `draft_noncurrent` YAML frontmatter quartet (`status: draft_noncurrent`, `supersedes: []`, `superseded_by: []`, `do_not_use_as_current_authority: true`) at byte 0.
  - Strictly LF (`\n`) newlines (`0` CR bytes), `0` trailing whitespace lines, and **`0` private local drive-letter paths or internal workspace directory names**.

---

## 7. E01-to-E02 Prospective Delta & Frozen Exit State Summary

- **E01 Hypotheses Adjudicated Forward (Zero Retroactive Rewrites):** `HYP-0004` **`CONFIRMED`**; `HYP-0001` & `HYP-0002` **`STRENGTHENED`**; `HYP-0003` & `HYP-0005` **`PRESERVE / OPEN`**; `HYP-0006` **`PARTIALLY SUPPORTED / OPEN`**.
- **New Frozen E02 Prospective Hypotheses Locked Pre-E03:** `MAEBASHI-V2-HYP-0007` through `MAEBASHI-V2-HYP-0012` (covering Azu's slimming/reversion mechanism & youth wish, Rinko's real career dilemma vs. Azu's projection, E03 direct continuation vs. time reset, `Yuina <-> Azu` repair mechanics, Kyoka's non-financial wish constraint, and Keroppe's withheld Attempt A diagnosis).
- **Cumulative State Promotion:** Promoted atomically into `MAEBASHI_V2_INDEPENDENT_STATE.md`, advancing active high-water mark from `MAEBASHI-E01` to **`MAEBASHI-E02`** while preserving every E01 record and the immutable `E01 Frozen Delta` intact.

---

## 8. Atomic Unit Closeout Decision

- **Unit Closeout Verdict:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (`draft_noncurrent`; `do_not_use_as_current_authority: true`).
- **Active Run High-Water Mark:** **`MAEBASHI-E02`** (`00:00:00.000`–`00:23:34.910`, preview quarantined).
- **Next Permitted Candidate Unit:** **`MAEBASHI-E03`** (pending coordinator dispatch).
