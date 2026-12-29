---
title: "Maebashi Witches Episode 11 — V2 Independent Run Unit Transaction & Closeout Audit"
series: MAEBASHI
unit_id: MAEBASHI-E11
episode: E11
episode_title_ja: "第11話 ……どちら様ですか？"
run_id: MAEBASHI-V2-IND-AV-01
artifact_id: MAEBASHI_V2_E11_UNIT_TRANSACTION
artifact_type: independent_unit_transaction
generation: V2
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
decision: ACCEPTED_WITHIN_INDEPENDENT_RUN
next_permitted_unit: MAEBASHI-E12
integrator: mw-principal-e11
stage1_freeze_utc: "2026-12-05T19:33:48Z"
blind_order_achieved: true
source_boundary: "TV Episode 11 (MAEBASHI-E11-RAW-WEBRIP 00:00:00.000–00:23:34.700 audited ceiling / main narrative ends 1415.030 s; quarantined next-episode preview >= 1415.030 s strictly uninspected; zero V1, external, or E12+ exposure)"
date: "2026-12-05"
---

# `MAEBASHI-E11` — Independent Run Unit Transaction & Phase E Closeout Audit (`MAEBASHI-V2-IND-AV-01`)

---

## §1. Source-Binding, Clean-Media Split & Quarantine Hash Manifest

| Bound Artifact / Witness | Scope & Boundary | Exact Verification Metrics & SHA-256 Digest |
|---|---|---|
| Raw Source MKV (`MAEBASHI-E11-RAW-WEBRIP`) | Full episode `1421.103 s`; main narrative `0.000–1415.030 s` | `80e76ba2a3e73b687c08ecd10dd3f9671034eedbe002ad76de56d782909ff5d5` |
| Neutral Worker Packet v2.0 | Blind protocol & schema contract | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` |
| Entering Blind Cumulative State (`E10_exit_state.md`) | Strictly `E01`–`E10` (`478,219 B`, `1,094` lines) | `501c03c265b5192c3b5c81de5b7243fc353146f275229f6b326986080ac6bb76` |
| Clean Media Manifest (`E11_segments_manifest.json`) | Calibration `0.000 s`, preview quarantine flag `true` (`5,447 B`) | `ce74b93002874e43df58300a96a97806a541f8b919bba5a90df69853a227678c` |
| Entering Capability Probe (`probe_00m00s_00m30s.mp4`) | `00:00:00.000–00:00:30.030` (`3,527,185 B`) | `efce8925f6f6c9ab247822e71c1773997a2ef8eb42b69c901791bfd61b373ce1` |
| Clean Segment 1 (`seg01_00m00s_04m10s.mp4`) | `00:00:00.000–00:04:10.005` (`28,492,893 B`) | `63b6d263eb5ae19075ddef1cbb738696ef206cffc56154ba888fad61d9766d23` |
| Clean Segment 2 (`seg02_04m00s_08m10s.mp4`) | `00:04:00.000–00:08:10.041` (`28,314,546 B`) | `f3035206fdf6631f6f58faeb8194bd83949a18a798d0b4677177c4979f5052d7` |
| Clean Segment 3 (`seg03_08m00s_12m10s.mp4`) | `00:08:00.000–00:12:10.041` (`25,387,617 B`) | `80ed071b193de430fcdca82be0a41b4fc1ff9c6ad1e674f1f4d1a4dbd1bb38ff` |
| Clean Segment 4 (`seg04_12m00s_16m10s.mp4`) | `00:12:00.000–00:16:10.000` (`26,106,079 B`) | `03e87dfe1d0b865a0e12c91d8b89ebb32b7957960aa9e55e1c0806fb8dffd4c3` |
| Clean Segment 5 (`seg05_16m00s_20m10s.mp4`) | `00:16:00.000–00:20:10.041` (`23,607,579 B`) | `9ccf0a45a7a438ebfc431ae6a731ea9293d0db08934b3fd969a1bc09430f2b47` |
| Clean Segment 6 (`seg06_20m00s_23m35s.mp4`) | `00:20:00.000–00:23:35.030` (`25,848,342 B`; audited `< 1414.700 s`) | `624e09b4abc266cdca1eaff54d797939c47d160b5a0397d9c48335c6a8ff3f5e` |
| Japanese Cue Witness (`E11_ja_cues.tsv`) | `416` main cues (`2` preview cues stripped; `37,524 B`) | `eb060c67c637fd7822fa139aa295713234d5a587c4cfaac73fde6ea434ca2f39` |
| Frame Index (`E11_frames_index.tsv`) | `725` kept rows strictly `< 1414.700 s` (`2` preview rows stripped; `77,881 B`) | `dd0e98490c3cd3395e417bf128ceec4cee0ffe1b6b9dfe0830d82566dcbf918d` |
| Lossless Main Audio (`E11_audio_no_preview.wav`) | `44.1 kHz` 2ch PCM, `1415.024 s` (`249,610,318 B`) | `45b5e32d6bdc4e3a378e1ef5d2bb027ef15a3797fcc9ea4cf0feea6a927c1896` |
| Quarantined Preview (`E11_preview_quarantined.mp4`) | `1415.030–1421.103 s` (`6.073 s`, `336,528 B`) — **STRICTLY UNINSPECTED** | `4e2090cafb6e39090f1b1874efb54835a6a05a09cc740faf8010d34d5e027922` |

---

## §2. Stage 1 Blind Execution-Profile, Freeze & Telemetry-Separation Receipt

- **Stage 1 Freeze Governance:** `freeze_utc: 2026-12-05T19:33:48Z` | `all_isolated: true` | `violations: 0` | **`163` total independent source reads** across all five blind Stage 1 workers prior to any cross-worker exposure.
- **Strict Telemetry Separation (Recorded Exclusively in Unit Transaction §2 — Zero Host Telemetry in Reading or Cumulative State):**
  - *Coordinator Host-Transcript Runtime Audit:* `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond suffix `UNKNOWN`).
  - *Worker Self-Reported Model / Effort Telemetry:* Strictly `UNKNOWN` across all five worker deliverables and both Reading/State published candidates.

| Stage / Worker | Frozen Deliverable | Lines / Bytes | Source Reads | Violations | SHA-256 Digest |
|---|---|---:|---:|---:|---|
| Stage 1 (`mw-principal-e11`) | `obs_principal.md` | `310` / `90,483 B` | `21` | `0` | `b782f4f92c8bb60e03ca69eb35ffdbe49aacf20e670f1da08683c1e9e8240573` |
| Stage 1 (`mw-jp-voice-char-e11`) | `obs_jp_voice_char.md` | `281` / `68,040 B` | `41` | `0` | `a2c550fe9ea50d2809ce8e360d03736ffbf8c589b0af6923182a186e971c90a6` |
| Stage 1 (`mw-music-sound-e11`) | `obs_music_sound.md` | `272` / `68,188 B` | `52` | `0` | `561728babe755b48d44effd5ebbf1b714f742387e41db2c2a70c82cd4898e649` |
| Stage 1 (`mw-visual-acting-e11`) | `obs_visual_acting.md` | `271` / `60,573 B` | `26` | `0` | `43aab0fc9df4539db9622ce5b6a3d07ed415a58937bafb2c27a126fbb0cfae5c` |
| Stage 1 (`mw-critic-e11`) | `obs_critic_pre_exposure.md` | `163` / `47,579 B` | `23` | `0` | `5465721fdf9898e82ec16b363589b7ebf2218f64f6f988637a9d88602f183fe1` |
| Phase C (`mw-principal-e11`) | `candidate_reading_e11.md` | `521` / `143,438 B` | — | `0` | `fea22069d45014cc5ef177c71c6ad7d38480d98f8d218ffd99c37d049d2fb3a4` |
| Phase D (`mw-critic-e11`) | `critic_review_post_exposure.md` | `183` / `27,273 B` | — | `0` | `d8bbd0cd75eb5f7f2f3d47138804131532007d005a6b9c406567ac39b9bd9b99` |

---

## §3. Channel Coverage, Entering Capability-Probe & Calibration Matrix

- **Entering Capability Probe (`probe_00m00s_00m30s.mp4`, `00:00:00.000–00:00:30.030`):** Independently executed as the FIRST AV read by all five Stage 1 workers (`1.0 fps` effective visual sampling observed; `>= 4` concrete visible-to-audible links verified across white-studio footsteps, headphone click, `お願いします`, glitching teammates, and wake-up scream).
- **Continuous AV & Supporting Witness Coverage (`COMPLETE_FOR_DECLARED_SCOPE`):** All six main segments (`seg01`–`seg06`) viewed sequentially in strict chronological source order; `100%` of `E11_ja_cues.tsv` (`416` cues), `E11_frames_index.tsv` (`725` rows `< 1414.700 s`), and `E11_audio_no_preview.wav` (`1415.024 s`) verified with **`0.000 s` clock drift** (`source_time_sec = source_start_sec + clip_time_sec`).
- **Deterministic Partition & Cadence Audits (`< 1414.700 s`):**
  - *Soundtrack Partition:* **`1,414.700 s` (`100.00%`, `0.000 s` residual)** = `26` `MAEBASHI-V2-MUS-E11_0001`–`0026` (`1,125.430 s` / `79.55%`: `0 M0`, `11 M1`, `14 M2` incl. OP & restored full-vocal ED, `1` bounded coercive `M3` `「Wither」`) + `22` `ISL-01`–`22` (`285.250 s` / `20.16%`) + `5` `Z1`–`Z5` (`4.020 s` / `0.28%`, longest `Z4` `1.4159 s` exact bit-level zero across `000788`).
  - *Shot-Change Cadence:* **`336` total `shot_change` rows** (`48` OP, `18` ED, `2` eyecatch edges [`000601`/`000606`], **`269` narrative cuts `4.58 s/cut`**; `「Wither」` = **`22` Witch-Verse vocal cuts across `04:12.980–05:47.700` [`000276`–`000355`, `4.31 s/cut`]**, `23` incl. `000359`, `24` through `000362`, `27` across full `MUS-E11_0006` [`04:01.500–05:55.800`, `4.23 s/cut`]).

---

## §4. Phase C–E Direct Primary-Source Reconciliations & Canonical ID Crosswalk

### 4.1 Phase C Reconciliations (`POST-CHK-E11-01` – `08`) & Phase E Verifications (`POST-REV-PR-E11-01` – `05`)
- **Phase C (`POST-CHK-E11-01`–`08`, Zero Consensus Voting):** Directly verified `寧音：稗田寧々` (reading `[UNK]`), `16` roles / `17` VAs + uncredited voiced `マイの父` (`cue 214`, `POST-CHK-E11-01`); `Botanicalcafe KING-GOD` (`000601`, `POST-CHK-E11-02`); exact `4` classroom girls (`000057`), `1-Cクラス(38)` exit modal + `3` `MIKA` retractions (`000711`), & Keroppe tuxedo+mustache strictly `03:10.97–03:17.97` (`POST-CHK-E11-03`); `アームレスリング 秋大会` (`000460`), `>= ¥10,000` cash (`000469`/`000482`), & `25`-photo empty-center corkboard (`000042`, `POST-CHK-E11-04`); `00113 -> 01634` (`000386`/`000639`), `3× E` mock exams (`001064`), `…神社` (`000359`), & `LOVE NANAIRO STUDIO LIVE 2025` (`000517`, `POST-CHK-E11-05`); `01:26` Eiko scoff, `「Wither」` `枯れてゆく` + `OMITTED_VOCALISE` (`DIV-E11-018`) + `冷めないで`, `来ちゃった！トッキョーじゃん！` (`DIV-E11-008`), & `まなざし` vs. TSV typo `まざなし` (`DIV-E11-015`, `POST-CHK-E11-06`); Mai bare-`キョウカ` (`000848`, `cue 274`), Azu `cue 351` (`TIMBRE_ONLY_REAR_OR_OVERHEAD`), & `16:09.5` forward torso tackle (`POST-CHK-E11-07`); and exact `336`-cut / `1,414.700 s` partition totals (`POST-CHK-E11-08`).
- **Phase E (`POST-REV-PR-E11-01`–`05`, Independent Re-Verification of All 9 Critic Findings `< 1414.700 s`):**
  - `POST-REV-PR-E11-01`: Full `E11_frames_index.tsv` membership check + 1080p verification of `000569`, `000727`/`000730`, `001024`/`001027`, `001160`, `001212`, `000601`, `000788`, & `001158`.
  - `POST-REV-PR-E11-02`: 1080p `000663` (`11:14.215`) + lossless WAV `11:09.0–11:18.0` proving `cue 197` (`もう 静かにしてなきゃダメじゃん`) is `ONSCREEN_LIP` -> `悟りの魔女` (`桑島法子`).
  - `POST-REV-PR-E11-03`: 1080p `000450` (100% blank quad-folded white sheet), `000097` (ordinary dark sailor uniform, zero capelet), `000008` (stark-white studio void corrupting at `00:20`), `001063` (exams on wooden desktop beside binders), `001090` (silver/grey teal-cab Jomo train bursting from purple-magenta rift), & 1:1 tight zoom of `001064` confirming **`個人成績表` (`表`)** on both exam headers.
  - `POST-REV-PR-E11-04`: `seg03 @ 11:22.5` (glowing cyan wrist hourglass sigil on `悟りの魔女`'s left inner wrist), `seg02 @ 04:13.5` (thorny blue-rose crown), `seg02 @ 05:15.0` (Eiko covering her *own* eyes with her **bare dark-blue-nailed right hand**, refining Critic's "gloved left hand"), `seg02 @ 06:16–39` (`0` additional onscreen customers), `001160`/`001193`/`seg06 @ 23:08.0` (`EIKO(CV.芹澤 優)`, `脚本協力：Queen-B`, `総作画監督 / MV作画監督：mosh`, `作画監督`, `アイキャッチ`).
  - `POST-REV-PR-E11-05`: `E10_exit_state.md` E05 `#4` vs. E11 `[REP]` `３位` (`cue 212`) check; `E11_frames_index.tsv` exact `「Wither」` cut windows (`22`/`23`/`24`/`27`); and lossless WAV `05:41.5–05:48.5` confirming `cue 113` (`涙のあと乾くまで`) is 100% verbatim clean (zero `/ga/`).

### 4.2 Canonical Global & Unit ID Crosswalk (Continuing Cleanly From `E10_exit_state.md`)
- **Global Sequential IDs Promoted:** `MAEBASHI-V2-CLM-0119`–`0129` (after `0118`), `MAEBASHI-V2-HYP-0061`–`0066` (after `0060`, with full forward adjudication of all active `HYP-0001`–`0060`), `MAEBASHI-V2-REL-0001`–`0036` (retaining ALL `34` prior edges incl. split `REL-0011a`/`0011b` & `0026 -> 0030`, adding `REL-0035` [`Eiko <-> 寧音`] & `REL-0036` [`5 Witches <-> 悟りの魔女`]), `MAEBASHI-V2-RULE-0045`–`0049` (after `0044`), `MAEBASHI-V2-ETH-0041`–`0044` (after `0040`).
- **E11 Unit-Local IDs:** `MAEBASHI-V2-LOC-E11_0001`–`0015`, `SPACE-E11_0001`–`0006`, `MAEBASHI-V2-OBS-E11_0001`–`0014`, `MAEBASHI-V2-MUS-E11_0001`–`0026` + `ISL-01`–`22` + `Z1`–`Z5`, `MAEBASHI-V2-STATE-E11_0001`–`0009`, `MAEBASHI-V2-BEH-E11_0001`–`0010`, `MAEBASHI-V2-VOI-E11_0001`–`0006`, `MAEBASHI-V2-INT-E11_0001`–`0012`, `MAEBASHI-V2-ENC-E11_0001` (`9th onscreen depicted customer encounter [寧音, credit-only, reading [UNK]]; in-story cumulative count [UNK]`), `DIV-E11-001`–`018`, `ALT-E11-001`–`008`, `GAP-E11-01`–`10`.

---

## §5. Phase D–E Independent Critical Review Adjudication Table & Critic §0 Self-Corrections

### 5.1 Adjudication of All 9 Critic Findings (`CRIT-FIND-E11-001` – `009`)
*Phase D Verdict: `RETURN_FOR_REVISION` (`3 BLOCKING`, `4 MATERIAL`, `2 MINOR`). Phase E Outcome: **`9/9 ACCEPT_IN_FULL`** (zero unresolved findings).*

| Finding ID | Severity | Core Defect Identified | Principal Phase E Verification & Verdict | Applied Remediation in Final Reading & State |
|---|---|---|---|---|
| **`CRIT-FIND-E11-001`** | `BLOCKING` | Nonexistent/mismatched Phase C frame IDs (`000560`, `000757`, `000975`/`000977`, `001212 @ 22:45+`) & clock rounding | **`ACCEPT_IN_FULL`** (`POST-REV-PR-E11-01`) | Replaced with verified `000569` (`09:05.670`), `000730` (`12:37.298`, shot `000727`), `001024` (`18:29.692`) -> `001027` (`18:32.000`), re-anchored `001212` (`23:31.702`) as 5-case clover flat-lay (citing `001160` `22:14.770` for Kyoka's portrait), aligned exact timestamps (`000601`/`000788`/`001158`), & prefixed `E05`/`E06`/`E09` IDs (`100%` E11 index validity). |
| **`CRIT-FIND-E11-002`** | `BLOCKING` | `cue 197` (`もう 静かにしてなきゃダメじゃん`) misattributed to offscreen Kyoka | **`ACCEPT_IN_FULL`** (`POST-REV-PR-E11-02`) | Reassigned `cue 197` (`000663` `11:14.215` + WAV) strictly to `ONSCREEN_LIP` -> `悟りの魔女` (`桑島法子`); restricted offscreen Kyoka strictly to `cue 195` (`確かに`). |
| **`CRIT-FIND-E11-003`** | `BLOCKING` | Five Phase C visual corruptions (blank sheet `000450` called "handwritten", phantom Eiko capelet, "dark" studio, exams on "floor", "pink-magenta" Jomo train) | **`ACCEPT_IN_FULL`** (`POST-REV-PR-E11-03`) | Corrected all 5 consistently across Reading & State (`000450` 100% blank quad-folded white sheet; `000097` dark sailor uniform; `000008` stark-white studio corrupting at `00:20`; `001063` desktop beside binders; `001090` silver/teal Jomo train bursting from purple-magenta rift). |
| **`CRIT-FIND-E11-004`** | `MATERIAL` | Unflagged continuity discrepancy on Hosaka Yua's contest rank (E05 `#4` vs. E11 `cue 212` `３位`) | **`ACCEPT_IN_FULL`** (`POST-REV-PR-E11-05`) | Bounded `３位` strictly as `マイの母` `[REP]` and logged E05 `#4` vs. E11 `３位` discrepancy honestly as `OPEN` across Synopsis, `CLM-0119`, `STATE-E11_0005`, `BEH-E11_0007`, `REL-0019`, `GAP-E11-10`, & `HYP-0022`/`0027`/`0057`. |
| **`CRIT-FIND-E11-005`** | `MATERIAL` | Dropped `悟りの魔女`'s `11:22` wrist hourglass sigil, `Queen-B`/`mosh`/`作画監督`/eyecatch credits, & `HYP-0018` blue-rose crown | **`ACCEPT_IN_FULL`** (`POST-REV-PR-E11-04`) | Restored `11:22.5` glowing cyan wrist hourglass sigil, complete verified staff credits (`001160`, `23:08.0`), & Eiko's thorny blue-rose headpiece (`04:13.5`) in `OBS-E11_0003`/`HYP-0018`. |
| **`CRIT-FIND-E11-006`** | `MATERIAL` | Phantom "two silent montage customers (`06:16–32`)", Eiko "shutting `寧音`'s eyes", & single-shot `1 -> 4 -> 5` conflation | **`ACCEPT_IN_FULL`** (`POST-REV-PR-E11-04`, w/ `05:15.0` right-hand precision upgrade) | Removed phantom onscreen customers (`0` extra onscreen in `06:16–39`); fixed `05:15.0` to Eiko covering her *own* eyes with her **bare dark-blue-nailed right hand** (refining Critic's "gloved left hand"); separated `13:09–22` (`1 -> 4`) from `18:29.7–32.0` (`4 -> 5`, `001024 -> 001027`). |
| **`CRIT-FIND-E11-007`** | `MATERIAL` | Unverified `寧音` phonetic reading, `EIKO(CV.芹澤 優)` typography, `……` middots, literalized train transit, & `個人成績表/票` check | **`ACCEPT_IN_FULL`** (`POST-REV-PR-E11-03`/`04`) | Flagged `寧音` reading strictly `[UNK]`, standardized verbatim `EIKO(CV.芹澤 優)` & `第11話 ……どちら様ですか？`, revised `07:57–08:00` to comedic match-cut (transit offscreen), & confirmed **`個人成績表` (`表`)** on 1:1 `001064` crop. |
| **`CRIT-FIND-E11-008`** | `MINOR` | Reproducible `「Wither」` cut-count window & lossless WAV check of `cue 113` `涙のあと(が)乾くまで` | **`ACCEPT_IN_FULL`** (`POST-REV-PR-E11-05`) | Documented exact windows (`22` Witch-Verse vocal cuts `04:12.98–05:47.70` = `4.31 s/cut`; `23`/`24`/`27` extended); lossless WAV `05:41.5–05:48.5` verified `cue 113` 100% verbatim clean (zero `/ga/`). |
| **`CRIT-FIND-E11-009`** | `MINOR` | Phase D filename (`critic_e11.md`) & `HYP-0004` parenthetical polish | **`ACCEPT_IN_FULL`** | Aligned to `critic_review_post_exposure.md` and removed `HYP-0004` from the `"untouched"` parenthetical in §11.1. |

### 5.2 Transparent Critic §0 Self-Corrections (Confirming Phase C Primary Checks)
1. **Uncredited Adult Male `マイの父` (`cue 214`, `12:13.41–12:15.38`):** Critic's Stage 1 FFT misattributed `cue 214` to Mai; Critic's `POST-EXPOSURE` lossless WAV audition independently confirmed `POST-CHK-E11-01` (uncredited adult male `マイの父`).
2. **Rear Classroom Headcount (`000057`, `00:49.299`):** Critic's Stage 1 `3`-girl count corrected `POST-EXPOSURE` to exact **`4` rear classmate girls** (`POST-CHK-E11-03(a)` confirmed).
3. **Keroppe Tuxedo-Less Entry (`000097`, `01:23.333`):** Critic's Stage 1 vest note corrected `POST-EXPOSURE` to tuxedo-less/mustache-less entry, popping into black tuxedo + brown mustache strictly for `03:10.97–03:17.97` (`POST-CHK-E11-03(c)` confirmed).

---

## §6. Handoff §15.6 Named-Subject, Uncredited `[UNK]` & Artifact Hygiene Receipt

- **Named-Subject & Credit-Only Boundary Integrity:** Canonical names (`Akagi Yuina`, `Niisato Azu`, `Kitahara Kyoka`, `Mitsumata Choko`, `Kamiizumi Mai`, `Zen Eiko`, `Keroppe`) used consistently; credit-only labels **`寧音`** (unspoken; phonetic reading `[UNK]`) and **`悟りの魔女`** (unspoken; called strictly `魔女` in dialogue) explicitly tagged credit-only; uncredited voiced **`マイの父`** (`cue 214`) and silent extras (`寧音`'s senpai/girlfriend, passersby) kept cleanly marked; rapid OP/ED vocalists and `4`-girl/`2`-VA `同級生` splits kept `OPEN`.
- **Automated Hygiene Verification (`PASS` across all 3 Published Candidates):** UTF-8 no-BOM, pure LF `\n` (`0` `\r`), `0` trailing whitespace, `0` private local Windows drive or working-directory paths, `0` transient helper filenames, `0` host-harness telemetry strings inside Reading or Cumulative State (telemetry restricted strictly to Transaction §2), `100.00%` valid E11 `00####` frame-ID membership against `E11_frames_index.tsv`, `0` broken Markdown table rows, and **100% byte-for-byte verbatim preservation of `E01`–`E10 Frozen Delta` blocks** inside `MAEBASHI_V2_INDEPENDENT_STATE.md`.

---

## §7. E10 -> E11 Prospective Delta, Active 4-Tier Knowledge Walls & Final Published Candidate Hashes

- **Key Prospective Delta (`E10` -> `E11`):** Confirms **`HYP-0055`**, **`HYP-0056`**, & **`HYP-0057`** in full (with Yuina's unscored `ISL-18` delayed-anger twist), resolves `HYP-0051` via Tokyo national hub (`SPACE-E11_0004` / `RULE-0045`–`0048`), restores all `5` witches' memories & `4 -> 5` live yukata print (`001024 -> 001027`), consolidates Mai's bare-`キョウカ` milestone (`274`), sharpens `HYP-0058`/`0059`/`0060` (`11×` blue zipper `000381`, skinny at `01634 > E06 01030`, `11:22.5` cyan wrist hourglass sigil, Eiko `3× E` desk exams `001063`–`001064`, Yuina territorial renunciation `21:42`), and locks **`MAEBASHI-V2-HYP-0061`–`0066`** pre-E12.
- **Active 4-Tier Knowledge Walls at E11 Close (`23:34.700`):**
  - *Tier 1A (Viewer-Only):* Eiko's `3× E` exams (`001063`–`001064`), `栄子の母` locked-door siege (`ISL-19`), closet panic (`4,558 Hz`), hollow `"そんな素質あっても…"`, solo ledger `00113 -> 01634`, coercive `「Wither」` / `寧音`, Keroppe's private remarks to Eiko, `E05 001356` bear charm, E07 `-60`/`-70 マポ` raids, & Keroppe's unmentioned `11×` blue zipper.
  - *Tier 1B (Concealed From Viewer):* The 5 witches' muted `19:13` collective wish (`GAP-E11-08`), exact referent of Yuina's `"忘れ物を取りに来ただけ"` (`GAP-E11-09`), Zen Eiko's exact `"私の願い"` (`E09 cue 468`), Keroppe's anatomy/origin, & `悟りの魔女`'s institutional tie to Keroppe.
  - *Tier 2 (Partial-Teammate):* Azu's E04 frozen-time `"大好きな友達"` (Mai unaware); Mai's E05 canal details (Azu/Choko missed onscreen); Kyoka's E07 `-60 マポ` raids; Azu's unseen E06 gift.
  - *Tier 3 (Ordinary-World Families/Public):* All families, `教師`, & `寧音` remain wholly outside witchcraft.
  - *Tier 4 (Team-Public Restored/Broken):* Full E01–E10 shared memories & bonds restored across all 5; `悟りの魔女`'s `5人` rule; Azu's ongoing outdoor dread (`15:49`); Mai's bare `キョウカ`; Eiko's direct grievance (`無責任な発言と応援`); & Yuina's renunciation of reclaiming the shop (`21:42`).
- **Final Published Candidate Receipts (Verified Pre-Closeout):**
  - `MAEBASHI_V2_E11_INDEPENDENT_AV_READING.md`: **`155,063` B**, **`549` lines**, SHA-256 `eb1a1eb802d57af2decccbc7991cb7f9e3d49e94ca2fc2521f1147a9ca39d062`
  - `MAEBASHI_V2_INDEPENDENT_STATE.md`: **`529,513` B**, **`1,204` lines**, SHA-256 `e36bea6e00a0914322fe32fe6d330f4c059e17a95eaac6abfa226f8fdbef7b5f`
  - `MAEBASHI_V2_E11_UNIT_TRANSACTION.md`: *(self-record; verified byte/line/SHA-256 reported directly in Phase E completion message).*

---

## §8. Formal Run-Local Closeout Decision

- **Decision:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (`status: draft_noncurrent`, `do_not_use_as_current_authority: true`).
- **Next Permitted Unit:** **`MAEBASHI-E12`** (using `MAEBASHI_V2_INDEPENDENT_STATE.md` [`SHA-256: e36bea6e00a0914322fe32fe6d330f4c059e17a95eaac6abfa226f8fdbef7b5f`] strictly as the verified `E01`–`E11` entering frontier).
