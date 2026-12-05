---
title: "Maebashi Witches — E05 Independent AV Unit Transaction Record (V2)"
series: MAEBASHI
episode: 5
episode_code: E05
unit_id: MAEBASHI-E05
artifact_id: MAEBASHI_V2_E05_UNIT_TRANSACTION
artifact_type: independent_unit_transaction
generation: V2
run_id: MAEBASHI-V2-IND-AV-01
analysis_mode: independent_continuous_av_sequential
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "TV Episode 05 (MAEBASHI-E05-RAW-WEBRIP, 00:00:00.000–00:23:34.990; next-episode preview quarantined); independent blind V2 run with E01–E04 entering state and zero V1 exposure"
---

# Maebashi Witches (`MAEBASHI-E05`) — Independent AV Unit Transaction Record (`V2`)

- **Run / Unit / Integrator:** `MAEBASHI-V2-IND-AV-01` / `MAEBASHI-E05` / `mw-principal-e05` (Independent Principal Audiovisual Analyst & Run Integrator)
- **Sequential Gate:** `SEQUENTIAL_ANALYSIS_LOCK = OPEN` (continuous-sequential owner authorization `MAEBASHI-E01`–`MAEBASHI-E12`; entering high-water mark `MAEBASHI-E04`; exiting high-water mark `MAEBASHI-E05`; next permitted candidate `MAEBASHI-E06`)
- **Closeout Status:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** *(run-local `draft_noncurrent` candidate authority ONLY; `do_not_use_as_current_authority: true`; zero V1, repo, preview, or E06+ exposure)*

---

## 1. Source-Binding, Entering-State & Quarantine Hash Manifest

Every primary, supporting, entering-state, and quarantined object bound for `MAEBASHI-E05` is recorded below using canonical logical object names (zero private local paths):

| Object Role | Canonical Object Identifier | Size / Extent | Verified SHA-256 | Isolation / Quarantine Status |
|---|---|---|---|---|
| **Neutral Worker Packet** | `MAEBASHI_V2_BLIND_WORKER_PACKET.md` (v2.0) | Protocol spec | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` | `BOUND / READ` |
| **Entering Independent State** | `E04_exit_state.md` (strictly E01–E04 blind state) | `473` lines / `161,796 B` | `07ed3e573e85961a046e9f6216005a7abc45315fc3ecad209337360321c8219e` | `BOUND / READ` (zero V1 exposure) |
| **Primary Episode Video** | `MAEBASHI-E05-RAW-WEBRIP` (main `00:00:00.000`–`00:23:34.990`) | `757,689,097 B` / `1421.056 s` | `cdcb40a21ffcfe62296e014d173207cbc102d7a7dc6f2f568794bc35062e0612` | `BOUND` (ingested via `probe` + `seg01`–`seg06`) |
| **Entering Capability Probe** | `probe_00m00s_00m30s.mp4` (`00:00:00.000`–`00:00:30.030`) | `3,001,688 B` / `30.030 s` | `323351a329ed01f3b150a59a7f077286760fe2f6479c1b126e5a5fd2a578c637` | `PASSED BY ALL 5 WORKERS` |
| **Chronological Segment 01** | `seg01_00m00s_04m10s.mp4` (`+0.0 s`) | `29,360,112 B` | `b2f2101b6a03270f529857b1ae3ffa449d326200825cc8d181318d6028f3eb6c` | `WATCHED IN ORDER` |
| **Chronological Segment 02** | `seg02_04m00s_08m10s.mp4` (`+240.0 s`) | `25,660,830 B` | `cac3ba116128f646db6849944318c6a29fcd663a8740f160f6e90ca2a1e9628a` | `WATCHED IN ORDER` |
| **Chronological Segment 03** | `seg03_08m00s_12m10s.mp4` (`+480.0 s`) | `27,213,356 B` | `01bd46886503e76d7ad30d0067201dfc889572a2a50a5495afec3b12a783d08f` | `WATCHED IN ORDER` |
| **Chronological Segment 04** | `seg04_12m00s_16m10s.mp4` (`+720.0 s`) | `27,490,057 B` | `bda57f8e80d19ef959a0d62e6c14b807c3f41da3cc46d91a7919cfa60d9d5f46` | `WATCHED IN ORDER` |
| **Chronological Segment 05** | `seg05_16m00s_20m10s.mp4` (`+960.0 s`) | `27,060,231 B` | `5e776ca6a6dba9dd932fb37235c1c3fb29b87a7a8f6726a097eb25473436f43e` | `WATCHED IN ORDER` |
| **Chronological Segment 06** | `seg06_20m00s_23m35s.mp4` (`+1200.0 s`, ends `23:34.990`) | `24,806,017 B` | `8093c73bd60679300f3ab81d5b1fdc8ce5f02cde47d1607abf5de104d1eef6f4` | `WATCHED IN ORDER` |
| **Raw Subtitle Track** | `MAEBASHI-E05-JP-ASS` | `669` raw lines | `157b812ee698c9774431b356715383ae434a920712b63c907423d3b7cec58c87` | `SOURCE FOR TSV` |
| **Filtered Main Cues TSV** | `E05_ja_cues.tsv` (`449` Dial, `47` OP, `162` IN [`18×9`], `10` ED) | `668` main cues / `61,489 B` | `94b71fd49cb62060416eea5f29520acc2819ebc2bab380ddaeb0a0c8e99a82ad` | `BOUND / VERIFIED` (preview excluded) |
| **Safe 1080p Frame Index** | `E05_frames_index.tsv` (strictly `< 1414.7 s`, max `1412.920 s`) | `916` rows (`413` `shot_change`) / `102,754 B` | `538f1cbbe2dc251680142258d4f8e1960d664a697b6f95ad8fd3f2646af66776` | `BOUND / VERIFIED` (`>= 1414.7 s` excluded) |
| **Lossless Audio Witness** | `E05_audio_no_preview.wav` (`44.1 kHz`, 2ch 16-bit PCM) | `249,602,126 B` / `1414.978 s` | `4b2ac90f57e51e74db276d6d4fff17af1de210c68ca6912b4b0ea711a88ac3a7` | `BOUND / AUDITED` (preview excluded) |
| **Next-Episode Preview** | `E05_preview` (`00:23:34.990`–`00:23:41.056`) | `6.066 s` | `146c8a79139e1f6281a47dd1e2dca3fa85f315c50cccdf367465a773ee21e77f` | **`OUT_OF_SCOPE` / `QUARANTINED_PARATEXT` (STRICTLY UNINSPECTED)** |

---

## 2. Stage 1 Blind Execution-Profile, Freeze & Telemetry-Separation Receipt

- **Coordinator Pre-Freeze Audit Receipt:** `freeze_utc: 2026-12-05T10:11:55Z` | `all_isolated: true` | `violations: 0` | `365` independent source reads across all five Stage 1 logs.
- **Strict Telemetry-Separation Enforcement (`CRIT-FIND-E05-003`):** Worker-internal self-observation of hidden model/effort configuration remains strictly **`UNKNOWN`** across every analytical record. The Coordinator's independent host-transcript runtime audit (`model_id_observed: gemini-4-neon-xhigh`; `Model: inherit` requested; internal effort knob beyond model ID suffix `UNKNOWN`) is logged **exclusively** in the execution-profile table below and is completely excluded from `MAEBASHI_V2_E05_INDEPENDENT_AV_READING.md` and `MAEBASHI_V2_INDEPENDENT_STATE.md`.

| Participant ID | Role | Frozen Pre-Exposure Log | Lines / Bytes | Frozen Stage 1 SHA-256 | Entering Probe & `seg01`–`seg06` | Worker Self-Report Model / Effort | Coordinator Host-Transcript Audit | Isolation Status |
|---|---|---|---|---|---|---|---|---|
| `mw-principal-e05` | Principal AV Analyst & Integrator | `obs_principal.md` | `371` / `108,966 B` | `ea9475e28a3303ffc37a3fa84cd5269f62cb67d9c8224e9f35851d16f452d02a` | `PASS` (`0.000 s` drift) | `UNKNOWN` / `UNKNOWN` | `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit`; internal effort `UNKNOWN`) | `ISOLATED` (`0` violations) |
| `mw-jp-voice-char-e05` | Japanese Language, Voice & Character Specialist | `obs_jp_voice_char.md` | `304` / `76,969 B` | `7e1264513716efd9134e7e839ad13a89bfec8db49484702499300923459006b4` | `PASS` (`0.000 s` drift) | `UNKNOWN` / `UNKNOWN` | `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit`; internal effort `UNKNOWN`) | `ISOLATED` (`0` violations) |
| `mw-music-sound-e05` | Music & Sound Specialist | `obs_music_sound.md` | `309` / `68,345 B` | `d8042ca7fba6b92d0978fe8f7eb6c378a79dbc7f2e56607a2b34928d49f282c2` | `PASS` (`0.000 s` drift) | `UNKNOWN` / `UNKNOWN` | `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit`; internal effort `UNKNOWN`) | `ISOLATED` (`0` violations) |
| `mw-visual-acting-e05` | Visual Direction & Embodied Acting Specialist | `obs_visual_acting.md` | `317` / `67,685 B` | `f7a7351ca7b49a3873a38495224f4edb1e8b0b60fbc8ce4b2216a9281ae9c522` | `PASS` (`0.000 s` drift) | `UNKNOWN` / `UNKNOWN` | `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit`; internal effort `UNKNOWN`) | `ISOLATED` (`0` violations) |
| `mw-critic-e05` | Independent Critical Reviewer (Pre-Exposure) | `obs_critic_pre_exposure.md` | `255` / `48,483 B` | `b1000583d78c1862d498a11b00a282a2be5ecdd967f0d0080107613bcb9e2180` | `PASS` (`0.000 s` drift) | `UNKNOWN` / `UNKNOWN` | `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit`; internal effort `UNKNOWN`) | `ISOLATED` (`0` violations) |

- **Phase C Candidate Receipt (Pre-Audit):** `candidate_reading_e05.md` — `289` lines, `88,792 B`, SHA-256 `e1cb60e6a84b409d34690ab3d52ecd8a1058abbf10a61765d5b5f313e480f567`.
- **Phase D Critical Audit Receipt (Post-Exposure):** `critic_review_post_exposure.md` — `172` lines, `34,161 B`, SHA-256 `98cf5605b81c4c87174f45b9e8a9f77d14b826179b2826378b8f6a18d6f31645` (`verdict: RETURN_FOR_REVISION`: `0` `BLOCKING`, `5` `MATERIAL`, `1` `MINOR`; `blind_order_achieved: true`).

---

## 3. Requirement vs. Inspection Coverage Matrix

| Protocol Requirement | Executed Inspection Scope | Outcome |
|---|---|---|
| **Entering Capability Probe (`probe_00m00s_00m30s.mp4`)** | Independently passed by all 5 workers (`>= 3` visible-to-audible links verified at `1.0 fps` prior to `seg01`–`seg06`). | `PASS` |
| **Chronological Continuous AV Viewing (`seg01`–`seg06`)** | All 6 main segments watched in strict source order (`00:00:00.000`–`00:23:34.990`), `source_time_sec = source_start_sec + clip_time_sec`, `0.000 s` drift across `6+` anchors. | `PASS` |
| **Subsecond Bursts & 1080p Still Verification** | Multi-frame `2–5 fps` bursts & full-res `1080p` frames (`< 1414.7 s`) verified register rollover (`0.7000`, front + mirrored rear), password upward tilt, counter slam & teacup hold, `0.40 s` tear eye, `1.0 s` wrist unclasp, `18:36.5` `Pre-Chorus A` spotlight, `23:23.6` coda framing, Azu center welcome, all social UI screens (`000525`, `000553`, `000565`, `000734`, `000894`, `001232`), bear-charm 4-stage arc (`000028`/`000039`/`000247`/`000818`/`001129`/`001356`), and full closing credits (`001364`–`001435`). | `PASS` |
| **Lossless WAV Spectral, RMS, Seam & Recurrence Audits** | Full `1414.978 s` `E05_audio_no_preview.wav` audited: `30` canonical `MUS-E05_####` cues (`2 M0, 24 M1, 3 M2, 1 bounded M3`), `16` unscored islands (`ISL-01`–`10`), `7` digital-zero seams (`Z1`–`Z7`, incl. `Z5` `2.52 s` longest seam in E01–E05), `5.5 kHz` stem-recurrence control (`+0.2673` blue shutter drone vs. `<= 0.0410` BGM floor), two-stage pre-ED acoustic transition (`MUS-E05_0029` `21:33.0–21:41.2` -> `MUS-E05_0030` `21:41.30+`, `r = -0.0344`, `+25.14 dB` bass surge), and isolated audition of every contested line (`cue 376` `すごいな`, `~21:38.0` `"ん？"`, `03:17.0` `"…うん"`, `cue 645` `飲んじゃおう`, `16:39.5` `"はぁ？"`). | `PASS` |
| **Verbatim Japanese Quote & Attribution Discipline** | Automated scan + manual TSV cross-check confirmed `0` memory-fabricated quotes; every non-frontal/over-shoulder/wide-shot line tagged (`ONSCREEN_LIP`, `OFFSCREEN_TIMBRE`, `OPEN`); rapid vocal harmony splits inside `「You Are My World」`, OP, and ED preserved as `OPEN`. | `PASS` |
| **Strict Quarantine, Blind Isolation & Sanitization** | Zero reads of next-episode preview (`>= 1414.7 s` stills / `>= 1414.99 s` video/audio), V1 analyses, repo maps, reconciliation files, or `E06+`. Zero private local paths, zero CRLF, zero trailing whitespace, and zero host-harness telemetry in Reading or Cumulative State. | `PASS` |

---

## 4. Substantive Stage 1 Digest, Phase C Reconciliation & Canonical ID Crosswalk

### 4.1 Phase C Inter-Specialist Reconciliations (`POST-CHK-E05-01` – `09`)
1. **`POST-CHK-E05-01` (Register Survival Decimal):** Locked to **`0.7000`** (`00001 -> 00000 -> 00000. -> 0. -> 0.7000`, `70%` of `1 マポ`) via 4× front-view (`10:18.88`) & horizontally flipped rear-cone (`000623`) comparison against known `00001` (`000599`/`000613`), falsifying `mw-jp-voice-char-e05`'s `0.1000` and `mw-music-sound-e05`'s `0.0001`.
2. **`POST-CHK-E05-02` (`09:18–09:25` Console Player):** Locked to **Kamiizumi Mai** (`000543`/`000545`, `VAMY`/`UAMY` controller), falsifying `mw-music-sound-e05`'s Azu attribution on `MUS-E05_0018`.
3. **`POST-CHK-E05-03` (Shop Morning `cues 128, 131, 133, 134, 140`):** Locked to Choko (`128, 131, 134`), Yuina (`133`), and Kyoka (`140`), correcting `mw-jp-voice-char-e05` on `128/131/133/140`.
4. **`POST-CHK-E05-04` (Rap Scene `cues 234–241`, expanded in Phase E `POST-REV-PR-E05-03`):** Locked to Yuina (`234` `ONSCREEN_LIP`, `241` `OFFSCREEN_TIMBRE`), Kyoka (`235`), Azu (`236`), and offscreen Yuina+Choko giggles over Mai's closed-lip furrowed-brow wistful gaze (`000494`), correcting `mw-music-sound-e05` (`236`, Mai laugh) and `mw-principal-e05` (`234, 241`).
5. **`POST-CHK-E05-05` (`cues 264, 272–274, 607, 610–616`):** Locked to Choko (`264, 272`), Yuina (`273, 607`), Kyoka (`274, 616`), and Azu (`610–615`), correcting `mw-jp-voice-char-e05` (`264, 607`) and `mw-music-sound-e05` (`610`).
6. **`POST-CHK-E05-06` (Cold Open Props):** Locked to `mw-visual-acting-e05` — **clear glass of water** and broken bear charm atop **low TV stand** (`000028`/`000039`).
7. **`POST-CHK-E05-07` (Two-Stage Pre-ED Acoustic Transition, refined in Phase E `POST-REV-PR-E05-02`):** Locked to `MUS-E05_0029` (`21:33.0–21:41.2`, carrying across Yua's soft `"ん？"` `~21:38.0`) -> `-48.54 dBFS` trough -> `MUS-E05_0030` (`21:41.30–41.50` `+25.14 dB` surge, `r = -0.0344`, `4.95–5.15 s` L-cut to `21:46.45`).
8. **`POST-CHK-E05-08` (Botanical Naming Discipline):** Locked to species-agnostic `"pale-blue / sky-blue five-petaled yellow-centered blossom"`, rejecting unprinted `"forget-me-not"`.
9. **`POST-CHK-E05-09` (Unified Soundtrack & Divergence Ledger, expanded in Phase E `POST-REV-PR-E05-01`/`04`/`05`):** Standardized all `30` musical cues to canonical `MUS-E05_####` (`2 M0, 24 M1, 3 M2, 1 bounded M3`), merged `16` unscored islands + `7` seams + `DIV-E05-001`–`016` (including `cue 376` `すごいな` and `~21:38.0` `"ん？"`).

### 4.2 Canonical Global Series ID Crosswalk (`E04` High-Water Mark -> `E05` Additions)
- **Locators:** `MAEBASHI-V2-LOC-E05_0001` – `0013` (`413` `shot_change` events across `916` safe rows `< 1414.7 s`)
- **Material Claims:** `MAEBASHI-V2-CLM-0046` – `0058` (continuing sequentially from E04 max `0045`)
- **Character Exit States & Conduct:** `MAEBASHI-V2-STATE-E05_0001` – `0007`; `MAEBASHI-V2-BEH-E05_0001` – `0007`
- **Voice & Divergences:** `MAEBASHI-V2-VOI-E05`; `DIV-E05-001` – `016`
- **Relationships & Interactions:** Carried forward `REL-0001`–`0021` (with `REL-0011` split cleanly into `REL-0011a` `Choko <-> Mai` and `REL-0011b` `Choko <-> Keroppe`) + new `MAEBASHI-V2-REL-0022` – `0023`; `MAEBASHI-V2-INT-E05_0001` – `0009`
- **Magic Rules, Encounters & Ethics:** `MAEBASHI-V2-RULE-0023` – `0025` (continuing from E04 max `0022`) + updates to `RULE-0004/0005/0009/0012/0017/0018/0019`; `MAEBASHI-V2-ENC-E05_0001` (closing `ENC-E04_0001`); `MAEBASHI-V2-ETH-0017` – `0020` (continuing from E04 max `0016`)
- **Music, Sound & Formal Visual Index:** `MAEBASHI-V2-MUS-E05_0001` – `0030` & `SND-E05`; `MAEBASHI-V2-OBS-E05_0001` – `0018` (including `GAP-E05-01` – `10`)
- **Hypotheses:** Forward adjudications appended onto preserved verbatim `MAEBASHI-V2-HYP-0001` – `0024`; newly locked pre-E06 `MAEBASHI-V2-HYP-0025` – `0030`

---

## 5. Phase D–E Independent Critical Review Adjudication (`CRIT-FIND-E05-001` – `006`)

All **6** findings (`0 BLOCKING`, `5 MATERIAL`, `1 MINOR`) from `critic_review_post_exposure.md` were independently re-verified directly against primary E05 media (`POST-REV-PR-E05-01` – `05`, strictly `< 1414.7 s`) and resolved at **`6/6 ACCEPT_IN_FULL`**:

| Finding ID | Severity | Core Challenge Raised by `mw-critic-e05` | Independent Phase E Primary-Source Verification (`POST-REV-PR-E05`) | Disposition | Applied Revisions in Final Reading & Cumulative State |
|---|---|---|---|---|---|
| `CRIT-FIND-E05-001` | `MATERIAL` | Missed genuine lexical particle divergence on `cue 376` (`すごいな` vs. TSV `すごいね`) & missed uncaptioned backstage Yua `"ん？"` (`~21:38.0`). | **`POST-REV-PR-E05-01`** (`14:45.5–14:49.0` WAV): confirmed Yuina audibly exclaims **`すごいな、熊井ファンパワー！`** (`/na/`); **`POST-REV-PR-E05-02`** (`21:32.5–21:42.0` WAV): confirmed Yua's soft uncaptioned **`"ん？"`** at `~21:38.0`. | **`ACCEPT_IN_FULL`** | Updated `DIV-E05-011` (`cue 376` lexical divergence), `DIV-E05-015` (backstage `"ん？"`), §1.1, §2.2, §3.1, §6.1, `ALT-E05-001`, and Cumulative State §4.6/§9. |
| `CRIT-FIND-E05-002` | `MATERIAL` | Dropped frozen `obs_principal.md`'s rival ethical account (`Account B: Defensive Shame Avoidance` — Yua never apologizes for expropriating/burning `kumai_ootd` or denying `"友達？"`) & `obs_jp_voice_char.md`'s `ALT-E05-006` (`保留` trajectory), tilting `CLM-0049`/`ETH-0018` toward one-sided praise. | Direct check across `14:18–21:46` cues confirms Yua never apologizes for burning `kumai_ootd` (`1023` posts / `12万` followers) or denying `"友達？"`; `ごめん / やっぱ重い` addresses strictly Mai's floral offer. | **`ACCEPT_IN_FULL`** | Restored `ALT-E05-005` (`Account A` vs. `Account B: Defensive Shame Avoidance / Unpaid Relational Accountability`) & `ALT-E05-006` (`保留` trajectory) in §8.1; nuanced `CLM-0049`, `STATE-E05_0002`, `REL-0019`, and `ETH-0018` across Reading & State. |
| `CRIT-FIND-E05-003` | `MATERIAL` | Raw host-harness telemetry (`model_id_observed: gemini-4-neon-xhigh, 365 independent source reads across all five Stage 1 logs`) leaked into Reading §0.1 L32 and clashed with L23 pre-audit wording. | Protocol & telemetry-boundary verification against Neutral Worker Packet §4 & §8. | **`ACCEPT_IN_FULL`** | Purged all host-harness telemetry from Reading §0.1 (and excluded from State), kept worker self-report strictly `UNKNOWN`, quarantined Coordinator host-transcript telemetry solely inside this Unit Transaction (§2), and updated Reading header to finalized Phase E status. |
| `CRIT-FIND-E05-004` | `MATERIAL` | Dropped Yua's Tokyo->Maebashi transit gap (`09:41 -> 14:12`) and likely asynchronous calendar gap between shop Frappuccinos and backstage pageant finals, while Synopsis L54 implied simultaneity (`"Over a celebratory Frappuccino toast..."`). | Direct check of `seg03`/`seg04` (`09:41 -> 14:12`) & `seg06` (`21:33 -> 21:46 -> 23:15.5`). | **`ACCEPT_IN_FULL`** | Revised Synopsis §1.1 (`"Cutting from the witches' celebratory Frappuccino toast to an undated, strictly viewer-only backstage epilogue..."`) and expanded §7 `OBS-E05_0010–0012` to `10` gaps appending `GAP-E05-09` & `GAP-E05-10` (propagated to State §8/§9). |
| `CRIT-FIND-E05-005` | `MATERIAL` | Integration omissions/inconsistencies: `000525` early skepticism (`いや、ちょっと違わない？？`) & `000894` backlash lines; `cue 311 -> cue 429` `いい子ちゃん` callback; unreconciled `cue 234` (`はい エビバディセイ` = Yuina) & `000494` expression precision; `POST-CHK-E05-07` `21:36.4` vs. `21:33.0` guitar onset mismatch; canal-confession non-witness boundary missing inside `STATE-E05_0004`/`0006`. | **`POST-REV-PR-E05-02`** confirmed solo guitar starts cleanly at `~21:33.2–21:33.5`; **`POST-REV-PR-E05-03`** (`08:23.2` frame) proved **Akagi Yuina (`ONSCREEN_LIP`)** delivers `cue 234`; `E05_ja_cues.tsv` verified `cue 311` (`これまたいい子ちゃん発言？`) -> `cue 429` (`みんないい子ちゃんすぎ`). | **`ACCEPT_IN_FULL`** | Restored `000525` (`sittukari_say_2929`, `mogutan_3nnasuki`) & `000894` texts in §7; restored `cue 311 -> 429` callback in §3.1; locked `cue 234` = Yuina (`ONSCREEN_LIP`) & refined `000494` to `"closed-lip furrowed-brow wistful gaze"`; fixed `POST-CHK-E05-07` onset to `21:33.0–21:41.2`; embedded canal-confession non-witness boundary directly inside `STATE-E05_0004` (Azu) & `STATE-E05_0006` (Choko). |
| `CRIT-FIND-E05-006` | `MINOR` | Mixed local vs. canonical `MUS-E05_####` IDs; `REL-0011` dual-edge bundling; `23:23.6` Kyoka solo laugh vs. overlapping chuckles; `10 booms` (`5` primary + rebounds) precision; `18:36.5` `Pre-Chorus A` spotlight staging; minor Handoff §15.6 phrasing polish. | **`POST-REV-PR-E05-04`** (`18:36.5` frame): confirmed Mai solo vertical spotlight surrounded by 4 kneeling teammates right before `001148`; **`POST-REV-PR-E05-05`** (`23:23.6` frame): confirmed distant high-angle side-profile wide shot without close-up lip-flap proof. | **`ACCEPT_IN_FULL`** | Standardized 100% of musical IDs to `MUS-E05_####`; split `REL-0011` into `REL-0011a` (`Choko <-> Mai`) & `REL-0011b` (`Choko <-> Keroppe`); reconciled `23:23.6–25.2` as overlapping ensemble / Kyoka-leaning warm chuckles (`OFFSCREEN_TIMBRE` / distant wide shot); clarified `10 <200 Hz rank-boom peaks (5 primary hits + reverb rebounds)`; added `18:36.5` staging to `MUS-E05_0025`; polished `"the trio"` -> `"Yuina, Kyoka, and Mai"` and `"the witch's (here, Mai's) desired interpersonal outcome"`. |

- **Critical Reviewer Transparent Self-Corrections Logged (`POST-EXPOSURE`, `critic_review_post_exposure.md` §0):** Direct post-exposure primary-source re-checks falsified five errors from `obs_critic_pre_exposure.md` where `candidate_reading_e05.md` held: (1) `cue 140` (`05:01.16`) is **Kyoka (`ONSCREEN_LIP`)**, not Mai; (2) `cue 417` (`16:37.76`) is **Yuina**, not Mai; (3) `cue 665` (`23:21.48`) is **Choko (`ONSCREEN_LIP`)**, not Mai; (4) `cue 645` (`21:17.25`) audibly shifts to volitional **`飲んじゃお(う)`** vs. TSV `飲んじゃう`; and (5) `HYP-0015` in `E04_exit_state.md` tracks **`RULE-0017` chant-less solo repeatability** (correctly adjudicated by the Candidate).

---

## 6. Handoff §15.6 Named-Subject, Referential-Clarity & Hygiene Verification Receipt

- **Named-Subject Standard:** Every established character is named canonically across Synopsis, Character/Rule ledgers, and Prospective Hypotheses (`Akagi Yuina`, `Niisato Azu`, `Kitahara Kyoka`, `Mitsumata Choko`, `Kamiizumi Mai`, `Keroppe`, `Hosaka Yua` [with `保坂` explicitly upgraded from `CREDIT-ONLY` to onscreen in-universe via `MISS DAIBACITY CONTEST` leaderboards]). Minor generic shorthand polished (`"the trio"` -> `"Yuina, Kyoka, and Mai"`; `"the witch's (here, Mai's) desired interpersonal outcome"`).
- **Concealed / Unnamed Subject Integrity:** Unmuted Tokyo staffers (`実行委員`, `ライター`, `候補者`) stay strictly role-credited; onscreen leaderboard rivals (`堀 桃実`, `浦辻 美琴`, `天沼 美咲`, `黒羽 ぽめら`) stay print-only; and the **two silhouetted post-credit schoolgirls (`23:25–23:34`, `cue 666`, zero guest-cast row in `001369`)** stay strictly **`[UNK]`** with zero external name or actor imports.
- **Automated Hygiene Verification (All Three Published Candidate Files):** Verified `0` CRLF (`\r\n`), `0` CR (`\r`), `0` trailing-whitespace lines, `0` private local filesystem paths or transient helper-file references, `0` host-harness telemetry strings in Reading or Cumulative State, `0` residual non-canonical local musical cue prefixes, exact `draft_noncurrent` YAML frontmatter quartet at byte 0, and `0` fabricated Japanese quotes against `E05_ja_cues.tsv` + audited lossless WAV divergences.

---

## 7. E04-to-E05 Prospective Delta, Active Knowledge Walls & Final Published Candidate Hashes

- **Key Prospective Outcomes (`E04 -> E05`):** `HYP-0013` `CONFIRMED` (stolen `マポ` paid for repeat Miss Contest votes for Yua, `000734`); **`HYP-0019` `FALSIFIED`** (`熊井` built organically); `HYP-0020` `CONFIRMED + EXCEEDED` (zero rewind, `kumakuMai` handover); `HYP-0021` `CONFIRMED` (`節約モード`, `00000 -> クビ`, fractional **`0.7000`** hold); `HYP-0022` `PARTIALLY CONFIRMED / SUBVERTED` (`「You Are My World」` bounded `M3` crashes into `BITTER END`, `保留で`, floral bear charm); `HYP-0023` `CONFIRMED` (Tokyo staffer humiliation); **`HYP-0024` `FALSIFIED / REVISED`** (3-witch `前橋文学館` eyecatch `000540` includes focal Mai and tracks active outdoor squad). Newly locked pre-E06: `MAEBASHI-V2-HYP-0025` – `0030`.
- **Active Knowledge Walls Carried Into `MAEBASHI-E06`:** (1) Teammates remain wholly ignorant of Azu's real body (`CLM-0028`); (2) Teammates & Mai remain wholly ignorant of Yua's undated backstage mended bear charm (`001356`; Yua's conscious shop memory `OPEN`); (3) Azu & Choko missed Mai's `11:53–14:10` Hirose canal disclosures onscreen while minding the shop; (4) Mai still never heard Azu's E04 frozen-time `大好きな友達` declaration.
- **Final Published Candidate Deliverables Verified at Closeout:**
  1. `MAEBASHI_V2_E05_INDEPENDENT_AV_READING.md` — `292` lines, `97,452 B`, SHA-256 `3e1f10f39c629e3400bc0b8a3630458a7c59a87af22fc3b6ebc45035e841929e`
  2. `MAEBASHI_V2_INDEPENDENT_STATE.md` (High-Water Mark `MAEBASHI-E05`) — `578` lines, `219,493 B`, SHA-256 `980e0dad4a9207b9370f24d5a928a98e8056b6a2738ea7db80b8b9a09b109401`
  3. `MAEBASHI_V2_E05_UNIT_TRANSACTION.md` — this transaction record (final byte count & SHA-256 verified and relayed in Coordinator closeout receipt)

---

## 8. Formal Run-Local Closeout Decision

- **Unit Disposition:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (`MAEBASHI-E05` closed atomically within `MAEBASHI-V2-IND-AV-01`).
- **Cumulative Run State:** Advanced cleanly from `MAEBASHI-E04` to **`MAEBASHI-E05`** with zero alteration of frozen E01–E04 wording or hypotheses.
- **Next Permitted Unit:** **`MAEBASHI-E06`** (pending Coordinator dispatch under clean blind isolation; zero E06+ or preview materials accessed).
