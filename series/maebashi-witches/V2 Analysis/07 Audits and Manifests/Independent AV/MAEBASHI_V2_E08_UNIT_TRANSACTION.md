---
document_id: MAEBASHI-V2-E08-UNIT-TRANSACTION
run_id: MAEBASHI-V2-IND-AV-01
unit_id: MAEBASHI-E08
episode_number: 8
episode_title_ja: "第8話 キョウカちゃんって馬鹿なんだね"
episode_title_en: "You're Kind of an Idiot, Kyoka-chan"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "MAEBASHI-E08 clean main narrative 00:00:00.000–00:23:34.700 (main narrative ceiling 1414.990 s; quarantined E09 preview >= 1414.990 s strictly uninspected)"
stage1_freeze_utc: "2026-12-05T15:46:14Z"
closeout_decision: ACCEPTED_WITHIN_INDEPENDENT_RUN
next_permitted_unit: MAEBASHI-E09
---

# MAEBASHI-V2-IND-AV-01 — Unit Transaction & Audit Record (`MAEBASHI-E08`)

> **Authority & Quarantine Notice**: This transaction record governs unit `MAEBASHI-E08` strictly inside blind independent continuous-AV run `MAEBASHI-V2-IND-AV-01`. It is `draft_noncurrent` (`do_not_use_as_current_authority: true`). Per run telemetry-separation rules, Coordinator host-transcript runtime metadata appears **exclusively in §2 of this transaction file** and is strictly excluded from `MAEBASHI_V2_E08_INDEPENDENT_AV_READING.md` and `MAEBASHI_V2_INDEPENDENT_STATE.md`.

---

## §1 Source-Binding & Quarantine Hash Manifest

All Stage 1 blind observations and Phase C/D/E targeted primary-source verifications operated strictly inside the clean main-narrative boundary (`<= 1414.990 s`, hard verification ceiling `< 1414.700 s`; plus permitted earlier-frontier witness `E04_ja_cues.tsv` for `CRIT-FIND-E08-001`). Calibration formula across all clean segments: `source_time_sec = source_start_sec + clip_time_sec` (`0.000 s` offset relative to `MAEBASHI-E08-RAW-WEBRIP` and `E08_ja_cues.tsv`).

| Artifact Role | Canonical Identifier / Filename | Boundary / Scope | Size (Bytes) | Verified SHA-256 | Access Policy |
| :--- | :--- | :--- | ---: | :--- | :--- |
| Neutral Worker Packet | `MAEBASHI_V2_BLIND_WORKER_PACKET.md` (v2.0) | Run-wide blind rules | — | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` | Authorized (all workers) |
| Entering Blind State | `E07_exit_state.md` (E01–E07 cumulative) | Strictly through E07 | `321,918` | `7a1e3a8a90a30af98de38b841916e8424a1bdba9b3ce46feb2a4e7807c765787` | Authorized (all workers) |
| Upstream Source Master | `MAEBASHI-E08-RAW-WEBRIP` (`1421.056 s` total; main ends `1414.990 s`) | Packaging provenance only | — | `c39ec74805cff910fc5a11cf0fb1dd2497bb1cfe8a28f6cb3d7b02666e66e9de` | Never directly read by blind workers |
| Entering AV Probe | `probe_00m00s_00m30s.mp4` | `00:00:00.000`–`00:00:30.030` | `2,968,988` | `0295010079e8f2c8d4308a74465daa3c8c3d986b196507aa3e4e6197f8db3be2` | Mandatory first AV read |
| Clean AV Segment 1 | `seg01_00m00s_04m10s.mp4` (`+0.0 s`) | `00:00:00.000`–`00:04:10.004` | `27,871,684` | `7da975ca854d128aba731c75a66f9cf94c7a6e2aa9af19ba95ef0fbdd1a1a59f` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 2 | `seg02_04m00s_08m10s.mp4` (`+240.0 s`) | `00:04:00.000`–`00:08:10.041` | `23,944,319` | `8cc185a9ecb877efe55a286854ac8e8b3a174ae706b5fcb498c77fc474800ba4` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 3 | `seg03_08m00s_12m10s.mp4` (`+480.0 s`) | `00:08:00.000`–`00:12:10.041` | `26,050,300` | `7ee7ef0774171683d9b6865dbeae9fa9653e662229256f3053be0387617be833` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 4 | `seg04_12m00s_16m10s.mp4` (`+720.0 s`) | `00:12:00.000`–`00:16:10.000` | `23,362,466` | `a2a66b1648b6d68f4df68fc710ca9dc36c49bfddcd78d25e1ed273adf7e01731` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 5 | `seg05_16m00s_20m10s.mp4` (`+960.0 s`) | `00:16:00.000`–`00:20:10.041` | `27,667,102` | `5d52140b7269e3b41f90c69005bc2380818f47787d5677de8e8c5ba932cf706e` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 6 | `seg06_20m00s_23m35s.mp4` (`+1200.0 s`) | `00:20:00.000`–`00:23:35.006` | `25,344,567` | `57720d0d4f4944519673831dbfe18ff94187121fb089a9e8a8c635232d76ead0` | Authorized (main narrative ends `1414.990 s`) |
| Lossless Main Audio | `E08_audio_no_preview.wav` (`44.1 kHz` 16-bit stereo) | `0.000`–`1414.978 s` (audited `< 1414.700 s`) | `249,602,126` | `8628ac7f12226e8f5b2c2dab1df25a708e488d7ee084794afb80c9ac1a30e482` | Authorized (supporting witness) |
| Filtered Japanese Cues | `E08_ja_cues.tsv` (`465` main cues: `396` `Dial_JP`/`Dial_JP2`, `47` `OP_JP`, `12` `IN_JP`, `10` `ED_JP`; `2` preview cues stripped) | Strictly `< 1414.990 s` | — | `510b3854000831340e3719a1078fb13b0fe65af9e904b7c325ce26554ef85e70` | Authorized (supporting witness) |
| Filtered 1080p Frame Index | `E08_frames_index.tsv` (`801` safe rows `< 1414.700 s`; `374` `shot_change` events; `2` preview rows stripped) | Strictly `< 1414.700 s` | — | `e2e0743ef530d8cdbf9e5f11434cadf3d132991a30b261e1e117decf358773a9` | Authorized (strict filename allowlist only) |
| Quarantined Preview | `E08_preview_quarantined.mp4` | `1414.990`–`1421.056 s` (`6.066 s`) | `324,131` | `74b65771563c9c2475d4b083e0b9aa90a9c6deac26483c7fb33f9ef2a67cc34d` | **QUARANTINED — ZERO WORKER ACCESS** |

**Quarantine Verification**: `0` accesses to `E08_preview_quarantined.mp4`, `0` reads or extracts `>= 1414.700 s`, `0` reads of V1 analyses, repository corpus maps, external web sources, or E09+ media across Stage 1 and Phases C–E.

---

## §2 Stage 1 Blind Execution-Profile, Freeze & Coordinator Telemetry Separation Receipt

- **Stage 1 Freeze Timestamp (UTC)**: `2026-12-05T15:46:14Z`
- **Isolation Status**: `all_isolated: true` | **Contamination / Boundary Violations**: `0` | **Worker Replacements Required**: `0` (all five Stage 1 blind workers completed cleanly on first dispatch within context budget).
- **Total Independent Stage 1 Source Reads**: `174` across the 5 completed Stage 1 logs.
- **Coordinator Host-Transcript Runtime Telemetry Audit (Quarantined Strictly to This Section)**: Across all five completed Stage 1 workers, Coordinator host-transcript telemetry observed `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond suffix `UNKNOWN`). Worker-internal self-reported model/effort metadata remained strictly `UNKNOWN` in every Stage 1 log, in `MAEBASHI_V2_E08_INDEPENDENT_AV_READING.md`, and in `MAEBASHI_V2_INDEPENDENT_STATE.md`.

| Worker Handle | Assigned Stage 1 Role | Frozen Deliverable | Lines | Size (Bytes) | Frozen SHA-256 | Source Reads | Violations | Worker Self-Report Model/Effort | Coordinator Host-Transcript Audit |
| :--- | :--- | :--- | ---: | ---: | :--- | ---: | ---: | :--- | :--- |
| `mw-principal-e08` | Independent Principal AV Analyst & Integrator | `obs_principal.md` | `377` | `93,766` | `b6c9e7fe92dffa3dbe435c871fa3b36714d1ca9ae9bf1abdef3dbe1a54ab022b` | `27` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-jp-voice-char-e08` | Independent JP Language / Voice / Character Specialist | `obs_jp_voice_char.md` | `277` | `69,672` | `fca1b76acbc8d9ba76a2a2f960863f687890ae4523e2115c01558ac87589ff4b` | `39` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-music-sound-e08` | Independent Music & Sound Dramaturgy Specialist | `obs_music_sound.md` | `284` | `61,279` | `c9d024d3a7ab9d79f33891bbec2377ea24631aab2ff223cfa9b18bfbb821b597` | `43` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-visual-acting-e08` | Independent Visual Direction & Acting Specialist | `obs_visual_acting.md` | `312` | `61,522` | `0e5a9993d777784a7c2d6f84de814c7a28ce26c4158118767ca2faa52c87b1e2` | `35` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-critic-e08` | Independent Skeptical Critic (Pre-Exposure Blind Pass) | `obs_critic_pre_exposure.md` | `209` | `48,347` | `ff546c2a0bed3e6953b63879429a8255cbe6a7fc80ae2b195f3f7fdbe4eb8526` | `30` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |

**Telemetry Separation Verification**: Automated post-write hygiene audit confirms `0` occurrences of host-harness model/runtime-ID or effort-suffix strings in `MAEBASHI_V2_E08_INDEPENDENT_AV_READING.md` and `MAEBASHI_V2_INDEPENDENT_STATE.md`, and `0` occurrences outside §2 of this transaction file.

---

## §3 Coverage Matrix (Stage 1 Blind Passes & Phases C–E Primary-Source Checks)

| Analytical Lane / Phase | Entering Probe (`00:00`–`00:30`) | Chronological AV (`seg01`–`seg06`) | `E08_ja_cues.tsv` (`465` cues) | 1080p Frames (`E08_frames_index.tsv`, `< 1414.7 s`) | Lossless Audio (`E08_audio_no_preview.wav`, `< 1414.7 s`) | Key Distinct Empirical Contributions |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `mw-principal-e08` (Stage 1) | PASS (`4` AV links; ~1 fps visual) | `6/6` chronological | Full `465`-cue audit | Targeted 1080p key frames | Targeted acoustic/tempo clips | Full E08 dramatic arc (`01050 -> 01150` register sighting, Choko `三俣` spoken surname & `ヤングケアラー` welfare relief, Kyoka floor-pit collapse & `前橋市長になる`, Yayoi/Taizo 7th depicted encounter, `「Meteor Shower」` bounded `M3`, Zen Eiko Coda B), 4-tier knowledge walls |
| `mw-jp-voice-char-e08` (Stage 1) | PASS | `6/6` chronological | Full `465`-cue sweep | Targeted lip/text frames | Targeted speaker/F0/centroid verification | **`DIV-E08-009` (`エロー！` vs. TSV `ゲロー`)**, **`DIV-E08-006` (`/kyu/` vs. `/gyu/`)**, **`DIV-E08-013` (`入れちゃお！`)**, `DIV-E08-004` (`-30.01 dBFS` swallowed `うん`), `DIV-E08-014` (Zen Eiko uncaptioned exhale), Mai `cue 457` (`2780 Hz`), Mai `20:09` `はっ！` & Azu `20:11.8` `えへっ`, Kyoka `+14.6` st collapse & `1905 Hz` warm `ありがとう チョコ` |
| `mw-music-sound-e08` (Stage 1) | PASS | `6/6` chronological | Music/lyric cues | Score/diegetic frames | Full PCM `RMS`/`F0`/cross-correlation forensics | Complete `MUS-E08_0001`–`0020`, `ISL-01`–`17`, `Z1`–`Z7` (`100.00%` `1414.700 s` partition), `173.00 s` unscored disclosure islands (`ISL-10`/`11`), **`MUS-E08_0017` sample-lock (`+202.73 s`) to E03 & E01 Series Main Theme Suite**, restored **`4.555 s` pre-visual ED L-cut**, E08-distinct pre-ED guitar `MUS-E08_0018`, `2.64 s` Coda B orchestral bridge -> **Eastern Japan `50/100/150 Hz` fluorescent lamp hum (`ISL-17`)**, `「Meteor Shower」` `~129 BPM` & `編曲：岸田勇気` spine restoration |
| `mw-visual-acting-e08` (Stage 1) | PASS | `6/6` chronological | Sign/cue cross-check | High-density 1080p acting/credit frames | Synchronized timing | **`374` cuts (`4.03 s/cut` non-OP/ED; `加瀬充子` / `小坂春女`)**, **FIRST-EVER ED VISUAL VARIANT (`001208`: 5-witch-color shooting star replacing Mogutan on Kyoka's phone case)**, `001243` hair specular rim-light refuting cheek tear streak, `000156`/`000465` `8×` Keroppe back zipper, `>= 6` sofa flash starbursts, full 1080p credits (`織江珠生`, `芹澤 優`, `JINS PARK`) |
| `mw-critic-e08` (Stage 1 + Phase D) | PASS | `6/6` chronological | Full audit + `41`-quote diff + `E04_ja_cues.tsv` | High-resolution zoom & E02–E08 pixel diff | Targeted lossless WAV re-auditions | `obs_critic_pre_exposure.md` (`48,347 B`) + `critic_review_post_exposure.md` (`36,844 B`, SHA-256 `4aed7ceb45c833f7ea8cd3c2593da635641b3da54a38dcd9322de03ecabd965d`, `RETURN_FOR_REVISION`: `0 BLOCKING`, `4 MATERIAL`, `5 MINOR`); caught `E04` `RULE-0033` fabricated quote/timestamp (`私 マイ` -> `ウソ マイ？`), unobserved `"gold crest"` on `000448`, backwards `001241` flyer occlusion geometry (bottom-left sleeve beside Azu), false `000171` back-zipper citation, `OBS-E08_0007` cross-ref, `[INF]` dates, `~129 BPM` precision drift, `001054` signs + `DIV-E08-011` vocalizations, & `REL-0026`/`RULE-0014` housekeeping |
| Phase C Reconciliation (`mw-principal-e08`) | — | Targeted AV bursts | Targeted cue checks | Tight 1080p crops | Targeted PCM clips & fine-hop AC | `POST-CHK-E08-01`–`10` resolving Stage 1 cross-specialist divergences into `candidate_reading_e08.md` (`335` lines / `82,940 B`, SHA-256 `00792ac6c78e349558dab92fdd1ffde4dcb03dfba7a9a778a1edfcd792c85e9b`) |
| Phase E Verification (`mw-principal-e08`) | — | — | `E04_ja_cues.tsv` (`cues 266–272`) | Tight 1080p crops (`000156`/`000171`/`000443`/`000448`/`000465`/`001054`/`001241`) | Lossless WAV (`20:08–20:14`) | `POST-REV-PR-E08-01`–`05`: independently verified all `9/9` Critic findings directly against primary witnesses (`E04 cues 266–272` adding `cue 272 全然わからなかった`; `000448` occluded chest; `001241` bottom-left sailor sleeve; `000171` zero zipper; `001054` `オリオン通り商店街` & `フラビ[／プラビ]通り商店街` pixel nuance; `20:09` Mai `はっ！` & `20:11.8` Azu `えへっ`; `000443` Kasumi bangs) |

---

## §4 Phase C–E Reconciliations & Canonical ID Crosswalk

### 4.1 Direct Primary-Source Reconciliations (`POST-CHK-E08-01` – `10` & `POST-REV-PR-E08-01` – `05`)

| Check ID | Contested Item & Source Discrepancy | Primary-Source Witness Checked (`< 1414.700 s`) | Authoritative Reconciliation |
| :--- | :--- | :--- | :--- |
| `POST-CHK-E08-01` | `マポ` register balance: JP-Voice & VA `0` readouts vs. Principal sighting. | Tight 1080p zooms on `000340` (`06:16.8`), mirrored `000407` (`07:39.9`), & `001115` (`20:34.3`). | **`01050 -> 01150` (`+100` net) CONFIRMED** across two paid memory beams + `「Meteor Shower」` (individual costs/payout `[UNK]`). |
| `POST-CHK-E08-02` | Cold-open banknote count (`000012`): Principal `3` vs. VA `2–3` vs. JP-Voice `2`. | `4×` nearest-neighbor zoom on `000012` (`00:11.262`). | **EXACTLY `2` `¥10,000` `前橋銀行` bills (`¥20,000`) CONFIRMED** (correcting Principal & tightening VA). |
| `POST-CHK-E08-03` | `M-MART` `CANDLE SET` count & `森のきいちご` date (`001109`): Principal/JP `6` candles vs. VA `5` candles & `2025年 10月 1日`. | `4×` nearest-neighbor crops of `001109` (`20:30.000`). | **`6` colored candles** (orange, light blue, green, yellow, pink, purple) & **`2030年 10月 1日`** CONFIRMED (correcting both VA misreads). |
| `POST-CHK-E08-04` | Zen Eiko Coda B cheek line (`001243`, `23:30.0`): Principal tear streak vs. VA hair rim-light. | `4×` nearest-neighbor zoom of `001243`. | **Hair specular rim-light CONFIRMED (`0` cheek tear streak)**; bright moist highlights inside eyes only (correcting Principal). |
| `POST-CHK-E08-05` | ED final-frame phone-case variant (`001208`, `22:32.643`): VA variant vs. peers standard ED. | Native 1080p crop of `001208` (+ Critic E02–E07 pixel-diff corroboration). | **MAJOR ED VISUAL VARIANT CONFIRMED**: Mogutan on Kyoka's lime-green phone case replaced by 5-witch-color rainbow shooting star. |
| `POST-CHK-E08-06` | Disputed spoken attributions `cues 84`, `319`, `457`. | Isolated lossless WAV (`204.5–209.0`, `835.5–842.5`, `1371.5–1391.5 s`) + 1080p `000752`. | **ALL THREE = KAMIIZUMI MAI** (`cue 84` continuous Mai voice; `cue 319` sole `ONSCREEN_LIP` on `000752`; `cue 457` `OFFSCREEN_TIMBRE`, `2780 Hz`). |
| `POST-CHK-E08-07` | `チョコの母` CV kanji (`21:13.5`): Principal/VA `織江珠生` vs. JP `堀江珠生` vs. Critic Stage 1 `細江珠生`. | `3×` lossless zoom of `seg06` `21:13.5` guest cast card. | **`織江珠生` (`Orie Tamao`) CONFIRMED** (`糸 + 音 + 戈` strokes unambiguous). |
| `POST-CHK-E08-08` | Disputed divergences `cues 241/248/249/330`, `333`, `462`. | Direct lossless WAV auditions (`614–621`, `861.5–865.5`, `868.5–875.0`, `1371.5–1391.5 s`). | **`DIV-E08-009` CONFIRMED** (`cue 333` opens vowel-initial **`エロー！`** + `モグタンケロ（／ゲロ）ー！`); **`DIV-E08-006` CONFIRMED** (`/kyu/` vs. Azu `/gyu/`); **`DIV-E08-013` CONFIRMED** (`入れちゃお！`). |
| `POST-CHK-E08-09` *(Revised Phase E via `POST-REV-PR-E08-03`)* | Flyer chibi roster/occlusion (`001241`) & delayed title card (`21:04–05`). | Tight 1080p crop of `001241` + `seg06` `21:04–05` AV cross-check. | `4` chibi witches visible L-to-R (`Azu/Yuina/Kyoka/Mai`) w/ unobstructed open pink right border; right thumb grips upper-right text margin; **Eiko's grey-and-white sailor left sleeve occludes bottom-left edge beside Azu (`[UNK]`)**; title card `第8話 キョウカちゃんって馬鹿なんだね` (`21:04–05`) sits after `001137` hug inside `4.555 s` pre-visual ED L-cut. |
| `POST-CHK-E08-10` | `「Meteor Shower」` BPM & Yuina sofa flash burst (`03:47–04:04`). | Fine 2 ms hop onset-AC (`1045–1122 s`) + transient scan (`226.5–245.5 s`). | **`~129 BPM` (`128.8–129.0 BPM`; Music `129.02 BPM`)**; rapid `~0.375 s` comic shutter burst (`>= 6` visible starbursts after `03:47.4` shot #1), leaving E06 `あと5枚` strictly **`OPEN` (`ALT-E08-004`)**. |
| `POST-REV-PR-E08-01`–`05` *(Phase E Critic Checks)* | `E04` `RULE-0033` recognition, `000448` `"gold crest"`, `001241` geometry, `000171` zipper, `001054` signs, `20:08–14` micro-vocalizations, & `000443` bangs. | `E04_ja_cues.tsv` (`cues 266–272`), 1080p crops (`000156`, `000171`, `000443`, `000448`, `000465`, `001054`, `001241`), & lossless WAV (`20:08–20:14`). | All `9/9` Critic findings verified directly on primary media: `E04 10:40–10:57` (`私 マイ` -> `ウソ マイ？` / `全然わからなかった`); `000448` chest occluded (`crest [UNK]`); `001241` bottom-left sleeve occlusion; `000171` zero zipper (`000156`/`000465` valid `8×`); `001054` `オリオン通り商店街` & `フラビ[／プラビ]通り商店街`; `20:09` Mai `はっ！` & `20:11.8` Azu `えへっ`; `000443` Kasumi outdoor bangs (`RULE-0014`). |

### 4.2 Canonical Series & Unit ID Crosswalk (`E07` High-Water -> `E08` Final)

| ID Family | Entering High-Water (`E07_exit_state.md`) | Newly Assigned in `MAEBASHI-E08` | Updates to Existing `E01`–`E07` IDs |
| :--- | :--- | :--- | :--- |
| Claims (`MAEBASHI-V2-CLM-####`) | `CLM-0082` | `CLM-0083`–`0093` (`11` new) | All `CLM-0001`–`0082` preserved verbatim |
| Hypotheses (`MAEBASHI-V2-HYP-####`) | `HYP-0042` | `HYP-0043`–`0048` (`6` new) | `23` existing `HYP` rows (`0003`–`0006, 0012, 0014, 0015, 0018, 0024, 0027`–`0030, 0032, 0034`–`0042`) appended cleanly with E08 forward adjudications (`HYP-0032` `UPGRADED TO FULLY CONFIRMED`) |
| Directed Relationships (`MAEBASHI-V2-REL-####`) | `REL-0030` | `REL-0031` (`1` new) | All `REL-0001`–`0030` preserved verbatim (`31/31` edges accounted incl. `REL-0026 -> REL-0030` parenthetical) |
| Magic / World Rules (`MAEBASHI-V2-RULE-####`) | `RULE-0031` | `RULE-0032`–`0034` (`3` new) | All `RULE-0001`–`0031` preserved verbatim (`RULE-0001`/`0005`/`0009`/`0014`/`0017`/`0023` updated cleanly) |
| Ethics / Institutional Ledger (`MAEBASHI-V2-ETH-####`) | `ETH-0028` | `ETH-0029`–`0032` (`4` new) | All `ETH-0001`–`0028` preserved verbatim |
| Movement-Time Locators (`MAEBASHI-V2-LOC-E08_####`) | `LOC-E07_0013` | `LOC-E08_0001`–`0016` (`16` calibrated beats) | Strict canonical Movement-Time Locator table |
| Physical Represented Settings (`SPACE-E08_####`) | `SPACE-E07_0008` | `SPACE-E08_0001`–`0010` (`10` physical settings) | Cleanly separated from `LOC-E08` |
| Episode-Local Structured Ledgers | `E07` equivalents | `STATE-E08_0001`–`0007`, `BEH-E08_0001`–`0006`, `VOI-E08`, `INT-E08_0001`–`0011`, `ENC-E08_0001`, `MUS-E08_0001`–`0020`, `Z1`–`Z7`, `ISL-01`–`17`, `OBS-E08_0001`–`0014` | `100%` canonical `MUS-E08_####` prefix hygiene, `M2` OP alignment, `100.00%` `1414.700 s` partition, & tabular `OBS-E08` retrieval index |
| Gaps, Divergences & Counterevidence | `GAP-E07`, `DIV-E07`, `ALT-E07` | `GAP-E08-01`–`09`, `DIV-E08-001`–`015`, `ALT-E08-001`–`006` | Preserves all `E01`–`E07` `GAP`/`DIV`/`ALT` rows verbatim |

---

## §5 Phase D–E Critic Adjudication & Critic §0 Self-Corrections

### 5.1 Phase E Adjudication of `CRIT-FIND-E08-001`–`009` (Source: `critic_review_post_exposure.md`, `RETURN_FOR_REVISION`)

Every contested empirical point across the Critic's `9` findings (`0 BLOCKING`, `4 MATERIAL`, `5 MINOR`) was independently verified by `mw-principal-e08` directly against primary E08 media strictly `< 1414.700 s` and permitted earlier-frontier witness `E04_ja_cues.tsv` (`POST-REV-PR-E08-01`–`05`). **Final Scorecard: `9/9 ACCEPT_IN_FULL`** (with bonus primary-source sharpenings: `E04 cue 272 全然わからなかった` tightening `RULE-0033`/`ALT-E08-005`, and first-glyph handakuten pixel nuance `フラビ[／プラビ]通り商店街` on `001054`).

| Finding ID | Severity | Critic Finding Summary | Phase E Primary Verification | Verdict | Exact Resolution Applied in Final Deliverables |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CRIT-FIND-E08-001` | `MATERIAL` | Fabricated JP quote (`マイちゃん！？`), wrong timestamp (`E04 12:41`), and distorted sequence (`immediately recognized`) in `RULE-0033` / `ALT-E08-005` / `CLM-0089`. | `POST-REV-PR-E08-01` (`E04_ja_cues.tsv` `cues 266–272`, `10:40.21–10:57.20`). | `ACCEPT_IN_FULL` | Corrected `RULE-0033`, `ALT-E08-005`, `CLM-0089`, & State §7/§9 to verified **`E04 (10:40–10:57, cues 266–272)`**: Yua initially said **`"全然わからなかった"` (`cue 272`)**, then exclaimed **`"ウソ マイ？"` (`cue 270`)** only *after* Mai verbally self-identified (**`"私 マイ"`**, `cue 269`), accepting her real identity seamlessly thereafter. |
| `CRIT-FIND-E08-002` | `MATERIAL` | Unobserved `"gold crest"` imported from E06 `000588` and asserted as `[OBS]` on E08 `000448` Zen Eiko (`OBS-E08_0008`, `HYP-0034`). | `POST-REV-PR-E08-02` (1080p tight nearest-neighbor crop of `000448`). | `ACCEPT_IN_FULL` | Stripped `"w/ gold crest"` from `000448` across `OBS-E08_0008`, `HYP-0034`, & State; accurately recorded grey sailor top w/ white navy-striped collar & red ribbon/tie, lower chest occluded by raised red book/hands (`crest visibility [UNK]`). |
| `CRIT-FIND-E08-003` | `MATERIAL` | Backwards occlusion geometry and wrong occluding body part on `001241` flyer (`right edge under thumb` vs. unobstructed right border + bottom-left sleeve beside Azu). | `POST-REV-PR-E08-03` (1080p full & chibi-row crops of `001241`). | `ACCEPT_IN_FULL` | Revised `POST-CHK-E08-09`, `OBS-E08_0014`, & State: `4` chibi L-to-R (`Azu/Yuina/Kyoka/Mai`), open pink doodle margin & unobstructed right border to Mai's right, right thumb gripping upper-right text margin, and **grey-and-white sailor left sleeve cutting diagonally across bottom-left edge beside Azu (`[UNK]`)**. |
| `CRIT-FIND-E08-004` | `MATERIAL` | False Keroppe back-zipper citation `000171` (`02:15.3`, side profile w/ zero zipper) propagated across `5` loci (`LOC-E08_0003`, `OBS-E08_0003`, `STATE-E08_0006`, `CLM-0089`, `HYP-0045`). | `POST-REV-PR-E08-04` (1080p side-by-side crops of `000156`, `000171`, `000465`). | `ACCEPT_IN_FULL` | Excised `000171` across all `5` loci in Reading & `0` hits in Cumulative State; updated `OBS-E08_0003` to `"2 verified overhead rear shots (000156 02:00.0, 000465 08:56.6)"` (sustaining `8×` consecutive continuity). |
| `CRIT-FIND-E08-005` | `MINOR` | Broken cross-reference on `OBS-E08_0007` (`J!NS PARK` eyecatch) citing `ALT-E08-006` (Zen Eiko's bridge coda). | Direct cross-check of Reading §4.1 & §7.3. | `ACCEPT_IN_FULL` | Replaced `(ALT-E08-006)` on `OBS-E08_0007` with `(HYP-0014 / HYP-0024)` and linked `(ALT-E08-006)` onto `OBS-E08_0014` in Reading & State. |
| `CRIT-FIND-E08-006` | `MINOR` | Calendar dates (`Saturday, July 5, 2025`, `July 6`, `July 7`) stated without `[INF]` tag despite E08 showing only `あと 3->2->1->0 日` countdowns. | Direct audit of E08 text cues & visual countdowns. | `ACCEPT_IN_FULL` | Explicitly tagged all inferred July 5/6/7 dates as **`[INF]`** (`inferred from E06 000838 7/7 + E08 countdown`, noting minor `週末まで` friction on `000012` & `5日->3日->2日` gap) across §1, `LOC-E08_0003/0005/0008`, `GAP-E08-01/09`, `ALT-E08-004`, & State. |
| `CRIT-FIND-E08-007` | `MINOR` | Tempo precision drift: `POST-CHK-E08-10` locks `128.8–129.0 BPM (~129 BPM)` while 5 downstream loci printed bare `129.02 BPM`. | Direct check across Reading §1, §3.1, §5.2, §7.2, §8.1. | `ACCEPT_IN_FULL` | Harmonized all `5` downstream loci in Reading & State to **`~129 BPM` (`128.8–129.0 BPM`; Music `129.02 BPM`)**. |
| `CRIT-FIND-E08-008` | `MINOR` | Omitted `001054` vertical arcade signage; flattened Mai `20:09` `はっ！` & Azu `20:11.8` `えへっ` in `DIV-E08-011`; `001137` pre-title hug clarity in `OBS-E08_0013`. | `POST-REV-PR-E08-05` (`2×` mid-zoom of `001054` + lossless WAV `20:08–20:14`). | `ACCEPT_IN_FULL` | Added `オリオン通り商店街` & `フラビ[／プラビ]通り商店街` (`001054`, noting faint/ambiguous first-glyph handakuten at 1080p) to `SPACE-E08_0007`; restored verified Mai `20:09` `"はっ！"` & Azu `20:11.8` `"えへっ"` in `DIV-E08-011`; added `(001137 pre-title hug)` clarity in `OBS-E08_0013`. |
| `CRIT-FIND-E08-009` | `MINOR` | Missing parenthetical accounting for E07-superseded `REL-0026` (`-> REL-0030`) & omitted `RULE-0014` persistence update on `000443` Kasumi bangs. | Direct check of `E07_exit_state.md` L628/631 & 1080p crop of `000443`. | `ACCEPT_IN_FULL` | Added `(REL-0026 previously superseded by REL-0030 in E07)` in Reading §6.3 & State §5.8 (`31/31` edges transparently accounted); added `RULE-0014` outdoor non-botanical persistence bullet citing `000443` Kasumi bangs in Reading §7.1 & State §7/§9. |

### 5.2 Transparent Critic §0 Self-Corrections (`POST-EXPOSURE`)

For methodological traceability, `mw-critic-e08` logged `7` explicit self-corrections in §0 of `critic_review_post_exposure.md` upon comparing its frozen blind log (`obs_critic_pre_exposure.md`) against primary E08 media and the Phase C candidate:

1. **`cues 84 & 319` Speaker Attribution**: Corrected Stage 1 misattributions (`cue 84` Azu, `cue 319` Yuina) to verified **Kamiizumi Mai** on lossless WAV + 1080p `000752` (`POST-CHK-E08-06` upheld).
2. **`cue 333` Lexical Divergence (`14:28.97`)**: Retracted Stage 1 deferral to TSV `ゲロー` after lossless WAV confirmed unmistakable vowel-initial **`エロー！`** + `モグタンケロ（／ゲロ）ー！` (`DIV-E08-009` upheld).
3. **`チョコの母` Guest Cast CV (`21:13.5`)**: Corrected Stage 1 `720p` misread `細江珠生` to verified **`織江珠生`** (`POST-CHK-E08-07` upheld).
4. **First-Ever ED Visual Variant (`001208`, `22:32.643`)**: Verified via direct E02–E08 pixel-difference audit (`0` diff pixels `> 25` across E02–E07 `MOGUTAN` vs. `68,844` diff pixels on E08 `001208` 5-witch-color shooting star; `POST-CHK-E08-05` upheld).
5. **Keroppe `8th` Consecutive Back Zipper (`000156`, `000465`)**: Confirmed on 1080p zoom after missing at 1 fps in Stage 1 (while catching false `000171` citation under `CRIT-FIND-E08-004`).
6. **Choko's Solo Spoken Chant (`cue 386`)**: Corrected Stage 1 `"duo chant-less launch"` to confirmed solo spoken **`心の花が咲きますように`** by Choko holding Kyoka's hands (`RULE-0017` variant upheld).
7. **Pre-Recital Register Numerals (`000340` & `000407`)**: Confirmed **`01050 -> 01150`** (`+100 マポ` net) on tight 1080p zooms (`POST-CHK-E08-01` upheld).

---

## §6 Handoff §15.6 Named-Subject, Referential-Clarity & Hygiene Receipt

### 6.1 Named-Subject & Referential-Clarity Compliance

- **Unnecessary Genericization Violations**: `0` (`UNNECESSARY_GENERICIZATION = 0`). Established canonical subjects (`Kitahara Kyoka`, `Akagi Yuina`, `Mitsumata Choko / Chiyoko`, `Niisato Azu`, `Kamiizumi Mai`, `Keroppe`, `Mitsumata Yayoi`, `Mitsumata Taizo`, `Choko's Grandmother`, `チョコの母` CV `織江珠生`, `Nozawa Kasumi`, `Zen Eiko` CV `芹澤 優`, `Mogutan`) are named consistently with explicit credit-only vs. in-universe boundaries (**`三俣`** upgraded to in-universe spoken `cue 272`; **`チョコの母`** upgraded to voiced/role-credited/visually depicted; `野沢` remains credit-only).
- **Honest Concealment / Anonymity Discipline**: Unestablished/uncredited figures and unresolved causal mechanisms remain strictly `[UNK]`/`OPEN` (flustered male homeroom teacher, supportive female teacher, support-center staff/children, boy in blue yukata `000443`, Eiko's classmate `000448`; Choko's school name & Mother's personal name; `"7th onscreen depicted customer encounter [duo] (in-story cumulative count [UNK])"`; `000448` occluded chest crest; `001241` bottom-left sleeve occlusion; individual `マポ` beam costs/payout; Yuina's `>= 6` sofa flashes vs. E06 `あと5枚`; Zen Eiko Coda B timing & motive).
- **Attribution Evidentiary Tiers**: Speaker and vocal attributions strictly separate `ONSCREEN_LIP`, `TIMBRE_ONLY_REAR_OR_OVERHEAD`, `OFFSCREEN_TIMBRE`, and `OPEN` (including verified `POST-CHK-E08-06` Mai lines `84/319/457`, Kyoka's internal reverberant echoes `307–308`, Zen Eiko's `001243` `ONSCREEN_LIP` exhale, and `OPEN` layered chorus/harmony splits inside `「Meteor Shower」`, OP, and ED).

### 6.2 Automated Published-Candidate Hygiene Audit

All three final published candidates are mechanically verified prior to closeout:

| Check Criterion | Deliverable 1 (`READING`) | Deliverable 2 (`STATE`) | Deliverable 3 (`UNIT_TRANSACTION`) |
| :--- | :---: | :---: | :---: |
| UTF-8 without BOM | PASS (`bom=False`) | PASS (`bom=False`) | PASS (`bom=False`) |
| Strict LF line endings (`0` `\r`) | PASS (`cr=0`) | PASS (`cr=0`) | PASS (`cr=0`) |
| Zero trailing whitespace | PASS (`0` lines) | PASS (`0` lines) | PASS (`0` lines) |
| Complete `draft_noncurrent` frontmatter quartet | PASS | PASS | PASS |
| Zero private local OS paths or internal workspace/scratch strings | PASS (`0`) | PASS (`0`) | PASS (`0`) |
| Zero transient helper/scratch filenames | PASS (`0`) | PASS (`0`) | PASS (`0`) |
| Zero host-harness telemetry strings (strictly forbidden in Reading & State; permitted ONLY in TX §2) | PASS (`0`) | PASS (`0`) | PASS (quarantined strictly to §2) |
| Zero residual `CRIT-FIND-E08-001`–`004` defects outside explicit audit-trace tables | PASS (`0`) | PASS (`0`) | PASS (audit-trace §3–§5 only) |
| Verbatim preservation of `E01`–`E07 Frozen Deltas` + all non-HYP E01–E07 ledger rows | N/A | PASS (`100%` byte-for-byte verbatim; `+48,799 B` E08 delta; only frontmatter/headers + `23` existing `HYP` rows appended with E08 updates) | N/A |

---

## §7 E07->E08 Prospective Delta, Active Knowledge Walls & Final Published Candidate Hashes

### 7.1 Key Prospective State Deltas (`E07 -> E08`)

1. **Dual Wall-Breaking & Non-Magical Welfare Agency**: Across `~2–3 days` (`あと 3 -> 2 -> 1 -> 0 日`, July 5–7 `[INF]`, `GAP-E08-01`), both E07 central secrecy walls break team-wide via Keroppe's paid telepathic broadcasts (`RULE-0032`) inside `173.0 s` of stark unscored dialogue (`ISL-10`/`11`). Choko speaks **`三俣`** aloud in-universe (`cue 272`), reveals her Day-1 glasses-removal origin (`11:49`), and achieves real-world caregiving relief strictly via non-magical institutional outreach (**`ヤングケアラー生活支援相談所`**, `000680`) and family candor (`ただの知代子`, Mother `織江珠生` voiced/visual debut, rehab-committed Grandmother).
2. **Kyoka's Collapse, Dual-Lead `「Meteor Shower」`, ED Visual Variant & Civic Turn**: Overwhelmed by self-reproach (`+14.6` st) and involuntary floor-pit magic (`RULE-0034`), Kyoka exposes Mogutan's predatory DMs to protective peers (`エロー！`, `性犯罪`, Yuina's `上も下もないよ`). **Mitsumata Yayoi & Taizo** enter voluntarily (**7th depicted encounter [duo]; cumulative ordinal `[UNK]`**) wishing `"キョウカちゃんが泣きやんでほしい"` under `RULE-0033` (in explicit `OPEN` nuance vs. E04 `10:40–10:57` Yua `全然わからなかった` -> Mai `私 マイ` -> Yua `ウソ マイ？`). Choko leads a **solo-chanted (`cue 386`) dual-lead transformation** into bounded **`M3` `「Meteor Shower」`** (`~129 BPM`, restoring `編曲：岸田勇気` `001179`), earning net `+100 マポ` (`01050 -> 01150`) with `0` outdoor botanical token (`001054`/`001056`). Mutual repair yields team-wide **`名前呼び`**, Kyoka's humble `M-MART` DIY cake kit (`001109`, `6` candles, `2030年 10月 1日`), unscored null bound `ISL-15` (`実際 特に何も解決してないけど`), restored `4.555 s` pre-visual ED L-cut, **first ED visual variant (`001208`: 5-witch-color shooting star replacing Mogutan on Kyoka's phone case)**, Kyoka's **`前橋市長になる`** pledge, and first-ever **`ありがとう チョコ`** (`cue 465`).
3. **Ordinary Peer Warmth, Keroppe's 8th Zipper & Zen Eiko Nocturnal Cliffhanger**: Azu sheds E03 secondhand shame (`フリマアプリ` `PALADA`) building reciprocal hobby friendship with Mai while staying strictly indoors (`CLM-0028` intact); Keroppe logs his `8th` consecutive blue back zipper (`000156`, `000465`) + two LCD mouth displays; and Coda B (`23:26.86–23:34.99`) drops a `2.64 s` orchestral bridge into Eastern Japan `50/100/150 Hz` fluorescent lamp hum (`ISL-17`) over **Zen Eiko** (`芹澤 優`) clutching Yuina's flyer (`001241`, bottom-left sleeve occlusion `[UNK]`) with an uncaptioned exhale (`DIV-E08-014`; `0` cheek tear streak on `001243`).

### 7.2 Active 4-Tier Knowledge-Boundary Walls Entering `MAEBASHI-E09`

| Knowledge-Wall Tier | Concealed Fact / Event | Who Knows (`[OBS]`/`[INF]`) | Who Has ZERO Knowledge (`[OBS]`/`[INF]`) |
| :--- | :--- | :--- | :--- |
| **Tier 1 — Strictly Viewer-Only (+ Noted Private Actors)** | (a) **E08 NEW:** Zen Eiko's nocturnal bridge flyer crisis & fragile exhale (`23:27–34.7`, `001240`–`1246`); (b) Azu's fuller real body & indoor slimming lock (`CLM-0028` / `RULE-0005`); (c) Kyoka's E07 covert `-10`/`-50 マポ` raids & parental eavesdropping (`ALT-E08-002`); (d) Yuina's E07 `-70 マポ` exit drop; (e) E05 Yua mended bear charm (`001356`) & E06 silent `000588` passerby; (f) Kitahara parents' total ignorance of Mogutan, witchcraft, & Mayor vow. | Viewer (+ Eiko on a; Azu & Keroppe on b; Kyoka & **Keroppe [SC #2 `[OBS]` / SC #1 `[INF]`]** on c; **Keroppe ONLY** on d; Yua on e). | **All 5 witches** have ZERO knowledge of Eiko's nocturnal bridge crisis (`a`) and Yuina's `-70 マポ` drop (`d`); **Yuina, Azu, Mai, & Choko** have ZERO knowledge of Kyoka's `-60 マポ` raids (`c`); **Yuina, Kyoka, Mai, & Choko** have ZERO knowledge of Azu's real body (`b`); **Kitahara parents** know none of Kyoka's crisis/witchcraft/Mayor vow. |
| **Tier 2 — Partial-Teammate & Household Walls** | (a) Kyoka's E06 full home-escape wish & pedigree pressure (`免罪符` / `北原家の跡取り`) remains explicitly disclosed to **Yuina ONLY** unless implicitly transmitted offscreen in `ギュギュギュン` #2 (`[UNK]`); (b) **Mitsumata household** (`チョコの母`, `祖母`, `弥生`, `泰造`) now shares Choko's caregiving strain yet still has **ZERO knowledge** of witchcraft, daily rewinds, Yuina's E07 impersonation, or Choko being Witch `チョコ` (`RULE-0033`). | Yuina & Kyoka (on a); all 5 witches & Keroppe (on b's witchcraft). | Azu, Mai, & Choko (on a, `[UNK]` if beam #2 omitted it); **entire Mitsumata household** (on b). *(Former Yuina-only Choko home/wish wall BROKEN to Tier 4 in E08.)* |
| **Tier 3 — Carried-Forward Intra-Team Asymmetries** | (a) Azu's E04 frozen-time `大好きな友達` for Mai; (b) Mai's E05 Hirose canal details (Yuina & Kyoka only); (c) exact itemized `マポ` charges for `キュキュキューン` #1/#2 & gross `「Meteor Shower」` payout (`01050 -> 01150`); (d) Mogutan remains unaware all 5 witches saw his predatory DMs. | Respective E04/E05 participants; Keroppe on c; all 5 witches on d. | Mai (on a); Azu & Choko (on b); all 5 witches (on c); Mogutan (on d). |
| **Tier 4 — Team-Public Facts (Newly Expanded in E08)** | **NEWLY BROKEN:** Choko's full `三俣 知代子` young-carer life, father's death, daily rewinds, `ヤングケアラー` outreach, & family wish (`10:37–13:19`); **Mogutan's predatory DMs, covert event photo, & shirtless torso photo** (`14:28–14:37`); Kyoka's `M-MART` DIY cake gift, `名前呼び` pact, & `"前橋市長になる"` ambition; Yayoi & Taizo's wish for Kyoka. | All 5 witches + Keroppe, Viewer. | Non-witch families, Mogutan, & Zen Eiko. |

### 7.3 Final Published Candidate Hash Manifest (`MAEBASHI-E08`)

| Deliverable | Canonical Relative Path (Under Run Root) | Lines | Size (Bytes) | Verified SHA-256 |
| :--- | :--- | ---: | ---: | :--- |
| Deliverable 1 — Final E08 Independent AV Reading | `published_candidates/02 Sequential Episode Readings/Independent AV/MAEBASHI_V2_E08_INDEPENDENT_AV_READING.md` | `346` | `89,082` | `cf0439b54e6d7e304531e85b8ca055aaaab650fdd1a3df61235f67f192c562da` |
| Deliverable 2 — Updated Cumulative State (`E01`–`E08`) | `published_candidates/03 Longitudinal Ledgers/Independent AV/MAEBASHI_V2_INDEPENDENT_STATE.md` | `895` | `370,717` | `2608b88595e46462976f848cee4c2ac17bdcbdaa7fa0e78a9da303c77e83598d` |
| Deliverable 3 — Final E08 Unit Transaction Record | `published_candidates/07 Audits and Manifests/Independent AV/MAEBASHI_V2_E08_UNIT_TRANSACTION.md` | *(self)* | *(self)* | *(computed externally post-write & reported in Coordinator Phase E receipt)* |

---

## §8 Formal Run-Local Closeout Decision

- **Unit**: `MAEBASHI-E08` (*Maebashi Witches* Episode 8, `"第8話 キョウカちゃんって馬鹿なんだね"` / `"You're Kind of an Idiot, Kyoka-chan"`)
- **Run**: `MAEBASHI-V2-IND-AV-01`
- **Adjudication Status**: All `9/9` Phase D Critic findings (`CRIT-FIND-E08-001`–`009`: `0 BLOCKING`, `4 MATERIAL`, `5 MINOR`) independently verified directly against primary E08 media strictly `< 1414.700 s` and permitted earlier-frontier witness `E04_ja_cues.tsv` (`POST-REV-PR-E08-01`–`05`) and adjudicated **`ACCEPT_IN_FULL`**, with `0` isolation/quarantine violations and `0` post-write hygiene errors across all three final published candidates.
- **Closeout Decision**: **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (strictly `draft_noncurrent` / run-local authority only; `do_not_use_as_current_authority: true`).
- **Next Permitted Sequential Unit**: **`MAEBASHI-E09`**, entering from cumulative blind state `MAEBASHI_V2_INDEPENDENT_STATE.md` (`SHA-256: 2608b88595e46462976f848cee4c2ac17bdcbdaa7fa0e78a9da303c77e83598d`).
