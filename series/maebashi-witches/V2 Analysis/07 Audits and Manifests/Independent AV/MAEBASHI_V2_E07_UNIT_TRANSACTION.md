---
document_id: MAEBASHI-V2-E07-UNIT-TRANSACTION
run_id: MAEBASHI-V2-IND-AV-01
unit_id: MAEBASHI-E07
episode_number: 7
episode_title_ja: "第7話 しんどい時しんどいって言うのしんどい"
episode_title_en: "It's Hard to Say It's Hard When It's Hard"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "MAEBASHI-E07 clean main narrative 00:00:00.000–00:23:34.700 (main narrative ceiling 1414.990 s; quarantined E08 preview >= 1414.990 s strictly uninspected)"
stage1_freeze_utc: "2026-12-05T14:42:14Z"
closeout_decision: ACCEPTED_WITHIN_INDEPENDENT_RUN
next_permitted_unit: MAEBASHI-E08
---

# MAEBASHI-V2-IND-AV-01 — Unit Transaction & Audit Record (`MAEBASHI-E07`)

> **Authority & Quarantine Notice**: This transaction record governs unit `MAEBASHI-E07` strictly inside blind independent continuous-AV run `MAEBASHI-V2-IND-AV-01`. It is `draft_noncurrent` (`do_not_use_as_current_authority: true`). Per run telemetry-separation rules, Coordinator host-transcript runtime metadata appears **exclusively in §2 of this transaction file** and is strictly excluded from `MAEBASHI_V2_E07_INDEPENDENT_AV_READING.md` and `MAEBASHI_V2_INDEPENDENT_STATE.md`.

---

## §1 Source-Binding & Quarantine Hash Manifest

All Stage 1 blind observations and Phase C/D/E targeted primary-source verifications operated strictly inside the clean main-narrative boundary (`<= 1414.990 s`, hard verification ceiling `< 1414.700 s`). Calibration formula across all clean segments: `source_time_sec = source_start_sec + clip_time_sec` (`0.000 s` offset relative to `MAEBASHI-E07-RAW-WEBRIP` and `E07_ja_cues.tsv`).

| Artifact Role | Canonical Identifier / Filename | Boundary / Scope | Size (Bytes) | Verified SHA-256 | Access Policy |
| :--- | :--- | :--- | ---: | :--- | :--- |
| Neutral Worker Packet | `MAEBASHI_V2_BLIND_WORKER_PACKET.md` (v2.0) | Run-wide blind rules | — | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` | Authorized (all workers) |
| Entering Blind State | `E06_exit_state.md` (E01–E06 cumulative) | Strictly through E06 | `275,081` | `dfa190ac00bd2517432f7eaf76471e7913652df1813338d3a1e41f8f1f53b7b8` | Authorized (all workers) |
| Upstream Source Master | `MAEBASHI-E07-RAW-WEBRIP` (`1421.056 s` total; main ends `1414.990 s`) | Packaging provenance only | — | `25bae24102c2231c4d10a7669737b10a30cf62f996c05dbca7bd028976d81a7e` | Never directly read by blind workers |
| Entering AV Probe | `probe_00m00s_00m30s.mp4` | `00:00:00.000`–`00:00:30.030` | `2,531,138` | `60fd2f367ad5feb762c423c317dd13b5f6f88f0be994ebf126c0c2b9737ccea0` | Mandatory first AV read |
| Clean AV Segment 1 | `seg01_00m00s_04m10s.mp4` (`+0.0 s`) | `00:00:00.000`–`00:04:10.004` | `27,122,291` | `3d4385f61de0bd126c9b3514ab1dd5ebf6132f38cd09f12ee53886885629efcf` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 2 | `seg02_04m00s_08m10s.mp4` (`+240.0 s`) | `00:04:00.000`–`00:08:10.041` | `22,799,169` | `b57f1243d8c56bec6bc58a93b36dac1e1ddd456ef303c0406ca534a4f5816892` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 3 | `seg03_08m00s_12m10s.mp4` (`+480.0 s`) | `00:08:00.000`–`00:12:10.041` | `23,377,536` | `1136f08a524eab022b9b71bd6eb714de4d19567055aeb5df62269b0d853a68ef` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 4 | `seg04_12m00s_16m10s.mp4` (`+720.0 s`) | `00:12:00.000`–`00:16:10.000` | `26,167,249` | `8292f071f9127d457e425e871524299e6f732913df1277adc66b28fb570ab9f7` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 5 | `seg05_16m00s_20m10s.mp4` (`+960.0 s`) | `00:16:00.000`–`00:20:10.041` | `27,382,975` | `9de2b80d1346ec54d71e14baa14f5e32679bdc531ce9c4e87ffecc11bed7b636` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 6 | `seg06_20m00s_23m35s.mp4` (`+1200.0 s`) | `00:20:00.000`–`00:23:35.006` | `22,753,284` | `03e15de174c13145c5c61a6425bcf8af0ed4f30384eb3513a06ec1fdc51180b4` | Authorized (main narrative ends `1414.990 s`) |
| Lossless Main Audio | `E07_audio_no_preview.wav` (`44.1 kHz` 16-bit stereo) | `0.000`–`1414.978 s` (audited `< 1414.700 s`) | `249,602,126` | `29b3af9dd0faadc5d343b5426c5d04505022936a23268045c14302baf67ee7bc` | Authorized (supporting witness) |
| Filtered Japanese Cues | `E07_ja_cues.tsv` (`450` main cues: `393` `Dial_JP`, `47` `OP_JP`, `10` `ED_JP`, `0` `Insert_JP`; `1` preview cue stripped) | Strictly `< 1414.990 s` | — | `194b2951c9521ba3059a480af59b4cc10d87e9966957c8fa1be3747f8acc0ed7` | Authorized (supporting witness) |
| Filtered 1080p Frame Index | `E07_frames_index.tsv` (`593` safe rows `< 1414.700 s`; `298` `shot_change` events; `2` preview rows stripped) | Strictly `< 1414.700 s` | — | `e059e7e94bb8a5232effb6faeac89b88535859c6474c8b37e010ec9df850a673` | Authorized (strict filename allowlist only) |
| Quarantined Preview | `E07_preview_quarantined.mp4` | `1414.990`–`1421.056 s` (`6.066 s`) | `220,031` | `965715988aacf99487c6d8b3dbf112d04569e6acb765de846a1797551d734178` | **QUARANTINED — ZERO WORKER ACCESS** |

**Quarantine Verification**: `0` accesses to `E07_preview_quarantined.mp4`, `0` reads or extracts `>= 1414.700 s`, `0` reads of V1 analyses, repository corpus maps, external web sources, or E08+ media across Stage 1 and Phases C–E.

---

## §2 Stage 1 Blind Execution-Profile, Freeze & Coordinator Telemetry Separation Receipt

- **Stage 1 Freeze Timestamp (UTC)**: `2026-12-05T14:42:14Z`
- **Isolation Status**: `all_isolated: true` | **Contamination / Boundary Violations**: `0` | **Worker Replacements Required**: `0` (all five Stage 1 blind workers completed cleanly on first dispatch within context budget, reflecting the E06 midpoint hygiene safeguard).
- **Total Independent Stage 1 Source Reads**: `168` across the 5 completed Stage 1 logs.
- **Coordinator Host-Transcript Runtime Telemetry Audit (Quarantined Strictly to This Section)**: Across all five completed Stage 1 workers, Coordinator host-transcript telemetry observed `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond suffix `UNKNOWN`). Worker-internal self-reported model/effort metadata remained strictly `UNKNOWN` in every Stage 1 log, in `MAEBASHI_V2_E07_INDEPENDENT_AV_READING.md`, and in `MAEBASHI_V2_INDEPENDENT_STATE.md`.

| Worker Handle | Assigned Stage 1 Role | Frozen Deliverable | Lines | Size (Bytes) | Frozen SHA-256 | Source Reads | Violations | Worker Self-Report Model/Effort | Coordinator Host-Transcript Audit |
| :--- | :--- | :--- | ---: | ---: | :--- | ---: | ---: | :--- | :--- |
| `mw-principal-e07` | Independent Principal AV Analyst & Integrator | `obs_principal.md` | `319` | `81,915` | `ba51c4bac01ae38822d222a357e2ae4299589a1977552bbdfe71f51c979224bb` | `23` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-jp-voice-char-e07` | Independent JP Language / Voice / Character Specialist | `obs_jp_voice_char.md` | `328` | `76,901` | `e0ed129190247cb61889d5aaeb17328fdbf998e37672498b56a4245b588df79b` | `36` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-music-sound-e07` | Independent Music & Sound Dramaturgy Specialist | `obs_music_sound.md` | `286` | `56,259` | `2673781b65b8b9282a2e00138eb8d5a88e5a21ac99c2fe7a691ee10ae0cf841e` | `49` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-visual-acting-e07` | Independent Visual Direction & Acting Specialist | `obs_visual_acting.md` | `286` | `55,643` | `c0bb5d309922db97cec5d392633c0ae8277d0efd59f9f7b133cf7a00a7eeb899` | `29` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-critic-e07` | Independent Skeptical Critic (Pre-Exposure Blind Pass) | `obs_critic_pre_exposure.md` | `239` | `51,265` | `b95d277c6e96000cb425f14fd3b5e473f41e833799da7a26055e82223d1c4d18` | `31` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |

**Telemetry Separation Verification**: Automated post-write hygiene audit confirms `0` occurrences of host-harness model/runtime-ID or effort-suffix strings in `MAEBASHI_V2_E07_INDEPENDENT_AV_READING.md` and `MAEBASHI_V2_INDEPENDENT_STATE.md`, and `0` occurrences outside §2 of this transaction file.

---

## §3 Coverage Matrix (Stage 1 Blind Passes & Phases C–E Primary-Source Checks)

| Analytical Lane / Phase | Entering Probe (`00:00`–`00:30`) | Chronological AV (`seg01`–`seg06`) | `E07_ja_cues.tsv` (`450` cues) | 1080p Frames (`E07_frames_index.tsv`, `< 1414.7 s`) | Lossless Audio (`E07_audio_no_preview.wav`, `< 1414.7 s`) | Key Distinct Empirical Contributions |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `mw-principal-e07` (Stage 1) | PASS (`4` AV links; ~1 fps visual) | `6/6` chronological | Full `450`-cue audit | Targeted 1080p key frames | Targeted acoustic/seam clips | End-to-end E07 narrative arc (`山田 椿` elided recital, Choko `知代子` young-carer reveal & `HYP-0001` completion, `北原家` condo pressure, Kyoka covert `マポ` raids & viewer-only Mogutan DM trauma), 4-tier knowledge walls |
| `mw-jp-voice-char-e07` (Stage 1) | PASS | `6/6` chronological | Full `450`-cue sweep | Targeted lip/text frames | Targeted speaker/F0 verification | `DIV-E07-001` (`あら、ジャガイモだ` vs. TSV `ほら`), Choko `5× 私` (`-9.1` st), Kyoka <-> Mother `あの子` mirror, `知代子` `5×`, `13× しんどい`, `cue 114` Keroppe `ウマ`, Mogutan stream-to-DM `-8.4` st plunge (`286.4 -> 176.4 Hz`), `DIV-E07-009` (`ふっ`) & `DIV-E07-012` (`うん…`) |
| `mw-music-sound-e07` (Stage 1) | PASS | `6/6` chronological | Music/lyric cues | Score/diegetic frames | Full PCM `RMS`/`F0`/cross-correlation forensics | Complete `MUS-E07_0001`–`0020` + `VOC-E07_0001`, verified `0` `M3` null result, exact `1414.70 s` checksum, `Z1`–`Z5` near-zero seams, `ISL-01`–`17`, **`0.00 s` pre-visual ED hard entry**, novel `MUS-E07_0017` wordless vocalise (`+26.05 dB`), 3-stage bedroom door EQ (`296 -> 614 -> -8.5 dB`), `1.057 s` wall clock, `16:55.0` tap shutoff, Mogutan DM-to-DM `-4.82` to `-8.67` st plunge & `1.376 s` / `33-frame` unread DM pops |
| `mw-visual-acting-e07` (Stage 1) | PASS | `6/6` chronological | Sign/cue cross-check | High-density 1080p acting/credit frames | Synchronized timing | Slowest cadence (`298` cuts, `5.37 s/cut` non-OP/ED), accurate `01170 -> 01100 -> 01050` slashed-zero digits, stationary floor fan observation (`23:28`), 4 optical reflection devices, 5-tier lighting & `15:40` doorway chiaroscuro, 2-witch `Bookman's Academy` eyecatch (`000568`), full 1080p credits (`平田貴大`, `ロマのフ比嘉`, `文真堂書店`, `0` `挿入歌` `000968`), verbatim 3 unread DMs w/ kanji `笑` |
| `mw-critic-e07` (Stage 1 + Phase D) | PASS | `6/6` chronological | Full audit + `DIV` checks | High-resolution zoom & pixel checks | Targeted `F0`/centroid/WAV re-audition | `obs_critic_pre_exposure.md` (`51,265 B`) + `critic_review_post_exposure.md` (`24,138 B`, SHA-256 `7bc6dae4ee00e4ab99cd299b177b8203ea7922d550258222ac0e9517f425bd94`, `RETURN_FOR_REVISION`: `0 BLOCKING, 5 MATERIAL, 2 MINOR`); caught pixel-refuted floor fan knockdown (`001027`=`001028`), `cues 229–230` & `250` Azu attributions, `12:39.00` locker latch vs. `12:39.50` collapse thud, `RULE-0014` tension + dropped `REL-0015`/`0016`, §5 knowledge-wall precision gaps, OP `M2` continuity, `ETH-0026` intrusion ethics, `cue 374`, & `G[r]and Ville Maedasho` fascia |
| Phase C Reconciliation (`mw-principal-e07`) | — | Targeted AV bursts | Targeted cue checks | Tight 1080p crops | Targeted PCM clips | `POST-CHK-E07-01`–`07` resolving Stage 1 cross-specialist divergences into `candidate_reading_e07.md` (`341` lines / `89,469 B`, SHA-256 `f47f16a00eb94d5c0fb072b4086a57b944d6879fe5acfd26d382b3697e9e1d2e`) |
| Phase E Verification (`mw-principal-e07`) | — | Targeted AV bursts | `cues 217–250, 374` | Tight 1080p crops & pixel diff (`001027` vs `001028`, `000491`, `000720`) | Isolated WAV auditions & spectral scans (`09:48–57`, `10:26–38`, `12:34–44`, `23:27–31`) | `POST-REV-PR-E07-01`–`05` (`POST-CHK-E07-04` revised, `POST-CHK-E07-08`–`09` added): verified `001027`=`001028` fan tight-box `MAE=0.264 / MAX=3.0`, Azu `3,408 / 3,462 Hz` vs. Mai `2,663 / 2,486 Hz`, Yuina's pink locker latch `12:39.00` (`6,062 Hz / -8.96 dBFS`) vs. `12:39.50` collapse thud (`2,460 Hz / -15.05 dBFS`), `000491` `G[r]and Ville Maedasho`, `000720` clean-shaven altar portrait, & Yuina's `20:44.5` exit before `-70 マポ` roll |

---

## §4 Phase C–E Reconciliations & Canonical ID Crosswalk

### 4.1 Direct Primary-Source Reconciliations (`POST-CHK-E07-01` – `09`)

| Check ID | Contested Item & Source Discrepancy | Primary-Source Witness Checked (`< 1414.700 s`) | Authoritative Reconciliation |
| :--- | :--- | :--- | :--- |
| `POST-CHK-E07-01` | Break-room hourglass digits (`20:41–20:56`): Principal `01172->01102->01052`; JP-Voice `01172->01100`; Visual-Acting `01170->01100->01050`. | `4×` tight crop of 1080p `000912`, `000917`, & `seg06` `20:55.6`. | **`01170 -> 01100 -> 01050` CONFIRMED** (slashed digital `0` mimicked `2` at 720p). Full E07 ledger: `01030 -> 01200 (+170) -> 01190 (-10) -> 01170 (-20) -> 01100 (-70) -> 01050 (-50)`. |
| `POST-CHK-E07-02` | `三俣弥生` cast credit (`21:18.5`): Principal/VA `森嶋優花` vs. JP-Voice `篠崎優花`. | `3×` tight crop of `seg06` `21:18.5` cast card. | **`三俣弥生：森嶋優花` CONFIRMED** (`篠崎優花` rejected). |
| `POST-CHK-E07-03` | Coda DM app name (`22:44`), kanji `笑` vs. `w`, & 3rd unread DM (`23:34.45`). | Zoom on `seg06` `22:44.0`, `4×` crop of 1080p `001032`, & `seg06` `23:34.45`. | App name **`SNStter`** (`S-N-S-t-t-e-r`, zero `i`); final glyph **`笑`**; all 3 unread DMs verified verbatim (`俺さ、声フェチなんだよね笑` / `きょんちゃんの声聞きたいな` / `電話しない？ あとタメ口でいいよ笑`). |
| `POST-CHK-E07-04` *(Revised Phase E via `POST-REV-PR-E07-01`)* | Coda flight (`23:27.4–23:30.6`) & `22:56.7` draft: Music-Sound claimed `"sends reply"` & `"phone into floor fan"`; Phase C erroneously hybridized a floor-fan knockdown; Critic & VA reported an unmoved stationary floor fan. | `1080p` pixel diff `001027` (`23:27.406`) vs. `001028` (`23:30.000`), `4 fps` burst `23:27.50–28.50`, `0.20 s` lossless WAV scan `1407.0–1411.0 s`, & `22:55–23:02` WAV. | **Draft NEVER SENT** (`22:56.7` pop = input activation; `元気をもらっています` stays unsent). **Floor fan NEVER MOVES** (tight-box pixel diff `MAE=0.264, P95=2.00, MAX=3.0` — codec noise only). At `23:28.00–23:28.20`, Kyoka leaps off bed flinging phone backward onto duvet with left arm (`-2.58 dBFS` bed-scramble/phone-fling transient, `4,167 Hz`), bolting offscreen-left past the **stationary floor fan**, followed by `-5.21 dBFS` offscreen running/door/gagging bursts (`23:29.80`). |
| `POST-CHK-E07-05` | Grandma `cue 328` (`あら` vs. TSV `ほら`), `cue 114` (`ウマ`), & `04:15.1` camera click. | Isolated lossless WAV auditions (`04:13–19.5` & `15:19.5–23.0`). | **`DIV-E07-001` CONFIRMED (`あら、ジャガイモだ`)**; **`cue 114` (`ウマ`) = Keroppe**; `04:15.1` = mechanical camera-raise ready click with **ZERO shutter exposure fired** (roll stays at `5` frames). |
| `POST-CHK-E07-06` | Location of Kyoka's hum (`VOC-E07_0001`, `08:39–08:58`): Music-Sound `"dark bedroom"` vs. peers `"dark cyan shop"`. | Continuous AV `seg03` `08:39–58` + 1080p `000413`/`000420`/`000423`. | **Already standing in pajamas inside dark cyan shop beside glowing hourglass**; giggle & hum bridge directly into `01200 -> 01190`. |
| `POST-CHK-E07-07` | Five Music-Sound visual/speaker text gloss errors (`00:01–03`, `10:50.5`, `15:00.5`, `16:50`, `19:44.5`). | Direct check of `probe`, `seg01`, `seg03`–`seg05`, & `E07_ja_cues.tsv`. | Corrected all five (`00:01–03` Choko in shop; `10:50.5` Choko & Kyoka; `15:00.5` night dinner; `16:50` Yuina washing dishes; `19:44.5` **Yuina** `ONSCREEN_LIP` `cue 409`) while preserving Music-Sound's verified deterministic WAV/spectral/stem metrics. |
| `POST-CHK-E07-08` *(Phase E via `POST-REV-PR-E07-02`)* | Lounge Azu vs. Mai attributions (`cues 229–231` & `247–250`, `CRIT-FIND-E07-002`). | Direct lossless WAV auditions (`09:48–57`, `10:26–38`) + spectral centroid matching against verified anchors. | **Azu (`3,344–3,555 Hz`) vs. Mai (`2,486–3,000 Hz`) proven:** **`cues 229–230` (`3,408 Hz`) = Azu** switching mid-cutaway into **`cue 231` (`2,663 Hz`, `キョウカリオン`) = Mai**; **`cues 247` (`3,555 Hz`) & `250` (`3,462 Hz`, `結局 本人たちの問題だしね`) = Azu**, bracketing **`cues 248–249` (`2,486 Hz`) = Mai**. |
| `POST-CHK-E07-09` *(Phase E via `POST-REV-PR-E07-03`/`04`/`05`)* | `MUS-E07_0013` `12:39` SFX vs. score (`CRIT-FIND-E07-003`), `000491` fascia (`CRIT-FIND-E07-007`), `000720` altar portrait, & `20:44.5` Yuina exit before `-70 マポ` roll (`CRIT-FIND-E07-005`). | Lossless WAV (`12:34–44`) + `0.25 s` scan + `seg04`/`seg06` bursts + tight 1080p crops `000491`/`000720`. | `12:39.00` (`6,062 Hz / -8.96 dBFS`) = **Yuina latching pink metal locker** (NOT gong/timpani); `12:39.50` (`2,460 Hz / -15.05 dBFS`) = offscreen collapse thud; low chord (`508–534 Hz`) trails to `~12:42.5`. `000491` fascia prints literal **`G[r]and Ville Maedasho / デイサービスセンター弁天通り`**. `000720` portrait = clean-shaven young man in green suit & tie veiled by glare. **Yuina exits frame completely by `20:44.5` BEFORE `-70 マポ` spins (`20:46–49`)** — all 5 witches are ignorant. |

### 4.2 Canonical Series & Unit ID Crosswalk (`E06` High-Water -> `E07` Final)

| ID Family | Entering High-Water (`E06_exit_state.md`) | Newly Assigned in `MAEBASHI-E07` | Updates to Existing `E01`–`E06` IDs |
| :--- | :--- | :--- | :--- |
| Claims (`MAEBASHI-V2-CLM-####`) | `CLM-0070` | `CLM-0071`–`CLM-0082` (`12` new) | All `CLM-0001`–`0070` preserved verbatim |
| Hypotheses (`MAEBASHI-V2-HYP-####`) | `HYP-0036` | `HYP-0037`–`HYP-0042` (`6` new) | `17` existing `HYP` rows (`0001, 0003–0005, 0014, 0016, 0018, 0024, 0026, 0028, 0030–0036`) appended cleanly with E07 forward adjudications (`HYP-0001` `UPGRADED TO CONFIRMED`) |
| Directed Relationships (`MAEBASHI-V2-REL-####`) | `REL-0028` | `REL-0029`–`REL-0030` (`2` new; `0030` upgrades `0026`) | All `REL-0001`–`0028` preserved verbatim (`30/30` edges explicitly accounted in Reading §4.5 & State §5.7, incl. restored `REL-0015`/`0016`) |
| Magic / World Rules (`MAEBASHI-V2-RULE-####`) | `RULE-0028` | `RULE-0029`–`RULE-0031` (`3` new) | All `RULE-0001`–`0028` preserved verbatim (`RULE-0011` directly demonstrated; `RULE-0014` `OPEN` tension flagged) |
| Ethics / Institutional Ledger (`MAEBASHI-V2-ETH-####`) | `ETH-0024` | `ETH-0025`–`ETH-0028` (`4` new) | All `ETH-0001`–`0024` preserved verbatim |
| Movement-Time Locators (`MAEBASHI-V2-LOC-E07_####`) | `LOC-E06_0012` | `LOC-E07_0001`–`0013` (`13` calibrated beats) | Strict canonical Movement-Time Locator table |
| Physical Represented Settings (`SPACE-E07_####`) | `SPACE-E06_0010` | `SPACE-E07_0001`–`0008` (`8` physical settings) | Cleanly separated from `LOC-E07` |
| Episode-Local Structured Ledgers | `E06` equivalents | `STATE-E07_0001`–`0010`, `BEH-E07_0001`–`0007`, `VOI-E07_0001`–`0009`, `INT-E07_0001`–`0012`, `ENC-E07_0001`, `MUS-E07_0001`–`0020`, `VOC-E07_0001`, `Z1`–`Z5`, `ISL-01`–`17` (`10a`/`10b`), `OBS-E07_0001`–`0014` | `100%` canonical `MUS-E07_####` prefix hygiene, `M2` longitudinal OP alignment, & tabular `OBS-E07` retrieval index |
| Gaps, Divergences & Counterevidence | `GAP-E06`, `DIV-E06`, `ALT-E06` | `GAP-E07-01`–`10`, `DIV-E07-001`–`016`, `ALT-E07-001`–`006` | Preserves all `E01`–`E06` `GAP`/`DIV`/`ALT` rows verbatim |

---

## §5 Phase D–E Critic Adjudication & Critic §0 Self-Corrections

### 5.1 Phase E Adjudication of `CRIT-FIND-E07-001`–`007` (Source: `critic_review_post_exposure.md`, `RETURN_FOR_REVISION`)

Every contested empirical point across the Critic's `7` findings (`0 BLOCKING`, `5 MATERIAL`, `2 MINOR`) was independently verified by `mw-principal-e07` directly against primary E07 media strictly `< 1414.700 s` (`POST-REV-PR-E07-01`–`05`). **Final Scorecard: `7/7 ACCEPT_IN_FULL`** (with bonus primary-source refinements on tight-box fan `MAE=0.264 / MAX=3.0`, pink locker door closed by Yuina's right hand at `12:39.00` prior to `12:41.2` wide-eyed turn, and full `M2` longitudinal OP alignment noting Music-Sound's `M0` routine tag).

| Finding ID | Severity | Critic Finding Summary | Phase E Primary Verification | Verdict | Exact Resolution Applied in Final Deliverables |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CRIT-FIND-E07-001` | `MATERIAL` | Floor-fan knockdown claim in `POST-CHK-E07-04` and 6 downstream sections refuted by `001027` vs. `001028`; `-2.58 dBFS` transient coincides with bed scramble / backward phone fling at `23:28.00–23:28.20`. | `POST-REV-PR-E07-01` (`1080p` pixel diff `001027` vs. `001028`, `4 fps` strip, `0.20 s` WAV scan `1407.0–1411.0 s`). | `ACCEPT_IN_FULL` | Retracted floor-fan knockdown across Synopsis, `POST-CHK-E07-04`, `LOC-E07_0013`, `CLM-0078`, `DIV-E07-015`, `MUS-E07_0020`, `OBS-E07_0013`, `GAP-E07-10`, & Cumulative State (`0` residual hits verified); documented stationary floor fan (`MAE=0.264, MAX=3.0`), `-2.58 dBFS` bed-scramble/phone-fling transient (`23:28.00`), & `-5.21 dBFS` offscreen bursts (`23:29.80`). |
| `CRIT-FIND-E07-002` | `MATERIAL` | `cue 250` (`結局 本人たちの問題だしね`) silently misattributed to Mai (overriding JP-Voice & VA), and `cues 229–230` (`いや してないでしょ / チョコのほうはずっと気まずそうじゃん`) misattributed to Mai instead of Azu. | `POST-REV-PR-E07-02` (direct lossless WAV auditions `09:48–57` & `10:26–38` + spectral centroids). | `ACCEPT_IN_FULL` | Added `POST-CHK-E07-08` verifying Azu (`219–220` `3,344 Hz`, **`229–230` `3,408 Hz`**, `247` `3,555 Hz`, **`250` `3,462 Hz`**) vs. Mai (`217–218` `3,000 Hz`, `224–227` `2,730 Hz`, **`231` `2,663 Hz`**, `248–249` `2,486 Hz`); updated Synopsis, `LOC-E07_0007`, `STATE-E07_0004`/`0005`, `VOI-E07_0008`, `REL`, & State. |
| `CRIT-FIND-E07-003` | `MATERIAL` | `MUS-E07_0013` misidentified `12:39.00` high-frequency locker latch as `"sharp gong/timpani impact (12:39.2)"` and drifted collapse timing by ~2 s. | `POST-REV-PR-E07-03` (`12:34–44` WAV audition + `0.25 s` peak/centroid scan + `seg04` `12:38.2–41.2`). | `ACCEPT_IN_FULL` | Added `POST-CHK-E07-09` & revised `MUS-E07_0013`/`ISL-10a` (`12:14.5–12:42.5` / `12:42.5–12:46.54`, checksum `1414.70 s` intact): cleanly separated `12:35.25–36.75` portal shimmer, `12:39.00` pink metal locker latch (`6,062 Hz / -8.96 dBFS`, Yuina right hand on door), & `12:39.50` offscreen collapse thud (`2,460 Hz / -15.05 dBFS`) from somber low chord tail (`508–534 Hz`, `-44 to -47 dBFS` to `~12:42.5`). |
| `CRIT-FIND-E07-004` | `MATERIAL` | Omitted `RULE-0014` real-world value-persistence tension (E02 vanishing solo cash vs. E07 persistent `マポ`-backed `¥3,000` superchats) & silently dropped `REL-0015` (`Mai <-> Keroppe`) and `REL-0016` (`Azu <-> Keroppe`). | Direct check against `E06_exit_state.md` lines 457, 477, 535, 587 + `E07_ja_cues.tsv` (`cues 2–6, 238–241`). | `ACCEPT_IN_FULL` | Added `RULE-0014` `OPEN` continuity tension to Reading §6.1 & State §7/§9; restored `REL-0015` (Mai spoiled-cake warning `おなか壊すよ`) & `REL-0016` (Azu cold-open probe & `"ヨダレ 無理"`) into Reading §4.5 & State §5.7 (`30/30` edges accounted). |
| `CRIT-FIND-E07-005` | `MATERIAL` | Three precision gaps in §5 4-Tier Knowledge-Boundary Table: Tier 1(c) flattened Keroppe's awareness across SC #1/#2; Tier 2(a) omitted Mitsumata household's ignorance; Tier 3(c) implied Yuina knew of `-70 マポ`. | `POST-REV-PR-E07-05` (`seg06` `20:43.5–49.5` burst proving Yuina exits frame completely by `20:44.5` before `20:46–49` spin). | `ACCEPT_IN_FULL` | Updated §5 Table (and State §9 & TX §7.2): Tier 1(c) `Keroppe: SC #2 [OBS] / SC #1 [INF]`; Tier 2(a) added Mitsumata household's zero knowledge of witchcraft/rewinds/Yuina's `RULE-0029` impersonation; Tier 3(c) explicitly states **ALL 5 witches including Yuina** have zero witnessed knowledge of `-70 マポ` (Keroppe & Viewer ONLY). |
| `CRIT-FIND-E07-006` | `MINOR` | Unflagged cross-episode OP musical-class drift (`MUS-E07_0004` `M0` vs. E02–E06 `M2`) & blended Mogutan `F0` comparison windows in `VOI-E07_0006`. | Direct check against `E06_exit_state.md` lines 78, 94, 113 & both specialist logs. | `ACCEPT_IN_FULL` | Aligned `MUS-E07_0004` longitudinally as **`M2` paratext** matching E02–E06 (transparently recording Music-Sound's `M0` routine-incidental note); cleanly separated `obs_music_sound.md` DM-to-DM (`214.9/248.1 -> 162.7/150.4 Hz`, `-4.82` to `-8.67` st) from `obs_jp_voice_char.md` Stream-to-DM (`286.4 -> 176.4 Hz`, `-8.4` st) in `VOI-E07_0006`. |
| `CRIT-FIND-E07-007` | `MINOR` | Omitted unconsented home-intrusion ethics in `ETH-0026`, dropped Yuina's `妹ちゃんたちかわいかったし` (`cue 374`) slip in `BEH-E07_0002`, & approximate fascia glyphs in `SPACE-E07_0005`. | `POST-REV-PR-E07-04` (tight `1080p` crop of `000491` + `E07_ja_cues.tsv` `cue 374` `1058.96 s`). | `ACCEPT_IN_FULL` | Added explicit unconsented privacy/family-consent breach clause to `ETH-0026` distinct from Yuina's favorable solidarity outcome; added `妹ちゃんたちかわいかったし` (`cue 374`) to `BEH-E07_0002`; recorded tight-crop verified literal painted fascia **`G[r]and Ville Maedasho / デイサービスセンター弁天通り`** in `SPACE-E07_0005`. |

### 5.2 Transparent Critic §0 Self-Corrections (`POST-EXPOSURE`)

For methodological traceability, `mw-critic-e07` logged `6` explicit self-corrections in §0 of `critic_review_post_exposure.md` upon comparing its frozen blind log (`obs_critic_pre_exposure.md`) against primary E07 media and the Phase C candidate:

1. **Midday Wall Clock (`14:13–14:15`)**: Corrected Stage 1 `"past 4:00"` misread to verified **`~12:20–12:21`** (short thick hand just past `12`, long thin hand at `4`), aligning with Yuina's `"なんでお昼なの"` and `obs_visual_acting.md`.
2. **Coda DM App Name (`22:44.4`)**: Corrected Stage 1 typo `SNSstter` to verified **`SNStter`** (`POST-CHK-E07-03`).
3. **Stationary Floor Fan (`23:27.4` vs. `23:30.0`)**: Retracted its own Stage 1 `"kicks/knocks over the floor fan"` alongside Phase C's `POST-CHK-E07-04` upon direct `1080p` pixel comparison of `001027` vs. `001028` (`CRIT-FIND-E07-001`, confirmed by `POST-REV-PR-E07-01`).
4. **Late Father's `仏壇` Portrait (`000720`, `15:55.8`)**: Retracted Stage 1 `"smiling bearded man"` (and noted Stage 1 Principal/VA `"bespectacled"` error, already avoided in Phase C); `000720` confirmed via `POST-CHK-E07-09` as a clean-shaven young man in a green suit and tie with white specular glare across his eyes.
5. **Non-Taxonomic Flower Discipline (`000499`, `11:03.9`)**: Adopted strict `[OBS]` vs. `[INF]` restraint (`"red multi-petaled flower with yellow stamen center and glossy dark-green leaves"` rather than asserting `"red camellia (椿)"` as raw observation).
6. **Elided Offscreen Popsicle Drop (`20:04–20:06`, `GAP-E07-08`)**: Corrected Stage 1 `"slips off its stick"` to confirmed static post-drop endpoint macro.

---

## §6 Handoff §15.6 Named-Subject, Referential-Clarity & Hygiene Receipt

### 6.1 Named-Subject & Referential-Clarity Compliance

- **Unnecessary Genericization Violations**: `0` (`UNNECESSARY_GENERICIZATION = 0`). Established canonical subjects (`Akagi Yuina`, `Niisato Azu`, `Kitahara Kyoka`, `Mitsumata Choko / Chiyoko`, `Kamiizumi Mai`, `Keroppe`, `Mitsumata Yayoi`, `Mitsumata Taizo`, `Choko's Grandmother`, `Kyoka's Mother`, `Kyoka's Father`, `Yamada Tsubaki`, `Tsubaki's Daughter`, `Mogutan`) are named consistently with verified credit-only vs. in-universe boundaries (`北原キョウカ` upgraded to onscreen & spoken in-universe; `知代子` spoken `5×`; `三俣` & `山田 椿` marked strictly credit-only).
- **Honest Concealment / Anonymity Discipline**: Unestablished/uncredited figures and unresolved causal mechanisms remain strictly `[UNK]`/`OPEN` (`アキ` `cue 19`; Choko's unnamed uncredited nurse mother & late father `000720`; E06 silent `000588` passerby; `"6th onscreen depicted customer (in-story cumulative count [UNK])"`; pink `短冊` text `000897`; `-20`/`-70`/`-50` `マポ` mechanics & `RULE-0014` persistence; Kyoka's post-flight actions after `23:28.5`).
- **Attribution Evidentiary Tiers**: Speaker and vocal attributions strictly separate `ONSCREEN_LIP`, `TIMBRE_ONLY_REAR_OR_OVERHEAD`, `OFFSCREEN_TIMBRE`, and `OPEN` (including verified `POST-CHK-E07-08` Azu/Mai splits on `cues 229–231` and `247–250`, uncredited `MUS-E07_0017` vocalise vocalist `OPEN`, and OP/ED vocal splits `OPEN`).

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
| Zero residual fan-knockdown (`CRIT-FIND-E07-001`) / closed-ordinal customer-count hits | PASS (`0` / `0`) | PASS (`0` / `0`) | PASS (`0` / `0`) |
| Verbatim preservation of `E01`–`E06 Frozen Deltas` + all non-HYP E01–E06 ledger rows | N/A | PASS (`100%` byte-for-byte verbatim; `+46,837 B` E07 delta; only `17` existing `HYP` rows appended with E07 updates) | N/A |

---

## §7 E06->E07 Prospective Delta, Active Knowledge Walls & Final Published Candidate Hashes

### 7.1 Key Prospective State Deltas (`E06 -> E07`)

1. **Choko's Real Name (`知代子`), Young-Carer Reality, `RULE-0011` Proof & `HYP-0001` Completion**: Zero-rewind opening (`00:00`) resolves 6th onscreen depicted customer **`山田 椿`** (credit-only; cumulative ordinal `[UNK]`) offscreen across OP (`GAP-E07-02`, `0` `M3` null result, `+170 マポ` to `01200`), precipitating Kyoka's cold birthday rebuke (`04:15` aborted photo keeping `5` exposures) and Choko's `"ムカつく"` slam (`05:01`). After Choko's break-room collapse (`12:39.00` pink locker latch -> `12:39.50` thud), Keroppe's unconsented `RULE-0029` day-swap lets Yuina experience Choko's daily time-rewound (`RULE-0011`) young-carer grind (`チョコの祖母`, `弥生`, `泰造`, night-shift nurse mother, late father `000720`, empty pre-payday fridge, `Bookman's Academy` shifts). Switching to plain **`私`** (`5×`, `-9.1` st), Choko discloses her family-protection wish—**upgrading `HYP-0001` to `CONFIRMED` across all 4 original apprentices**—and receives Yuina's fierce non-pitying firefly-riverbank solidarity (`MUS-E07_0017` novel `M2` wordless vocalise, `+26.05 dB` surge on `他は関係ないの`, `13× しんどい`, fallen melted popsicle -> unmasked smile `20:09` -> pink Tanabata `短冊`).
2. **Kitahara Kyoka's Heir Pressure, Covert `マポ` Breach & Viewer-Only Grooming Horror**: Upgraded to full in-universe name (`1-A 北原 キョウカ` `07:22.5`, Father `北原家の跡取りの` `cue 197`) while Mother blames her friends (`あの子 / 友達が悪い`), Kyoka resists Keroppe aloud yet secretly appropriates shared `マポ` twice in the dark shop (`-10` then `-50 マポ`, `VOC-E07_0001`, flagging `RULE-0014` real-world persistence tension). After E07's **first `0.00 s` pre-visual ED hard entry** (`21:11.2`), Mogutan's `23:07` `SNStter` DMs shatter Kyoka's sanctuary with a covert event photo (`001016`), adult male baritone **`俺`** (`-4.82` to `-8.67` st DM / `-8.4` st stream), and shirtless torso photo (`001023`), driving Kyoka to fling her phone onto her bed (`-2.58 dBFS` at `23:28.00`) and bolt offscreen gagging past her **stationary floor fan** (`001027`=`001028`) as 3 unread DMs chime metronomically (`1.376 s` IOI) above her unsent formal draft `元気をもらっています`.
3. **Complete Register Ledger, Keroppe's 7th Zipper & Structural Cadence**: Exact `POST-CHK-E07-01` ledger (`01030 -> 01200 -> 01190 -> 01170 -> 01100 -> 01050`), Keroppe's 7th-episode blue back zipper + ab-roller workout (`09:05`), slowest series editing cadence (`298` cuts, `5.37 s/cut` non-OP/ED), 2-witch `Bookman's Academy` eyecatch (`000568`), and asymmetrical partial `Kyoka <-> Choko` thaw (`キョウカリオン` restored while Kyoka remains totally ignorant of Choko's home life).

### 7.2 Active 4-Tier Knowledge-Boundary Walls Entering `MAEBASHI-E08`

| Knowledge-Wall Tier | Concealed Fact / Event | Who Knows (`[OBS]`/`[INF]`) | Who Has ZERO Knowledge (`[OBS]`/`[INF]`) |
| :--- | :--- | :--- | :--- |
| **Tier 1 — Strictly Viewer-Only (+ Noted Private Actors)** | (a) Mogutan's `23:07` predatory `SNStter` DMs, covert event photo (`001016`), shirtless torso photo (`001023`), & Kyoka's flight (`22:41–23:34.7`); (b) Kyoka overhearing parents' relocation / `北原家の跡取り` talk (`07:52–08:26`); (c) Kyoka's covert midnight `マポ` raids (`-10` & `-50 マポ`, `08:36`, `20:54`); (d) Azu fuller real body (`CLM-0028`); (e) E05 Yua mended bear charm (`001356`) & E06 silent `指導室` passerby (`000588`). | Viewer (+ Kyoka on a–c; **Keroppe on c [SC #2 `[OBS]`, SC #1 `[INF]`]** & d; Azu on d; Yua on e). | **Yuina, Azu, Mai, & Choko** have ZERO knowledge of Kyoka's `マポ` raids, parental confrontation, and DM attack; **Kitahara parents** have ZERO knowledge of witchcraft or DM attack; **Keroppe** has zero shown knowledge of the DM attack. |
| **Tier 2 — Partial-Teammate Confidante Walls (Yuina-Only, Doubled)** | (a) **E07 NEW:** Choko's real given name **`知代子`**, bereaved nurse-mother / injured grandmother / Yayoi & Taizo household, `Bookman's Academy` job, daily `RULE-0011` time-rewinds, & true wish (`cue 377` secrecy vow); (b) **E06 Carried:** Kyoka's home-escape wish, `免罪符` self-critique, & `モグタン` (`キョンちゃん`) fandom. | **Akagi Yuina** (+ Choko & Keroppe on a; Kyoka on b), Viewer. | **Kyoka, Azu, & Mai** have ZERO knowledge of Choko's home life/real name/wish; **Choko's entire Mitsumata household (`チョコの祖母`, `弥生`, `泰造`, unseen mother)** has ZERO knowledge of Choko's witchcraft, daily time-rewinds, or Yuina's magical impersonation of `知代子` (`RULE-0029`); **Azu, Mai, & Choko** still have ZERO knowledge of Kyoka's true wish & Mogutan fandom. |
| **Tier 3 — Carried-Forward & New Intra-Team Asymmetries** | (a) Azu's E04 frozen-time `大好きな友達` declaration for Mai; (b) Mai's E05 Hirose canal talk (witnessed by Yuina & Kyoka only); (c) **E07 NEW:** Exact `-70 マポ` drop (`01170 -> 01100`, `20:46–49`) spinning after Yuina exits frame (`20:44.5`). | Respective E04/E05 scene participants; **Keroppe & Viewer ONLY** on c. | Mai (on a); Azu & Choko (on b); **ALL FIVE WITCHES — including Yuina herself** (on c). |
| **Tier 4 — Team-Public Facts** | Yamada Tsubaki's resolved wish (`+170 マポ` to `01200`), Kyoka's birthday rebuke & Choko's `"ムカつく"` exit, & teammates' casual petty personal `マポ` habits (Azu pimple, Yuina drink, Mai wet socks). | All 5 witches + Keroppe, Viewer. | Non-witch families & customers. |

### 7.3 Final Published Candidate Hash Manifest (`MAEBASHI-E07`)

| Deliverable | Canonical Relative Path (Under Run Root) | Lines | Size (Bytes) | Verified SHA-256 |
| :--- | :--- | ---: | ---: | :--- |
| Deliverable 1 — Final E07 Independent AV Reading | `published_candidates/02 Sequential Episode Readings/Independent AV/MAEBASHI_V2_E07_INDEPENDENT_AV_READING.md` | `357` | `101,872` | `fa44f7b9aa86951c44b30c7e83e1aa80ad4e4ca1bda1c35bd5de16806ba561b5` |
| Deliverable 2 — Updated Cumulative State (`E01`–`E07`) | `published_candidates/03 Longitudinal Ledgers/Independent AV/MAEBASHI_V2_INDEPENDENT_STATE.md` | `792` | `321,918` | `7a1e3a8a90a30af98de38b841916e8424a1bdba9b3ce46feb2a4e7807c765787` |
| Deliverable 3 — Final E07 Unit Transaction Record | `published_candidates/07 Audits and Manifests/Independent AV/MAEBASHI_V2_E07_UNIT_TRANSACTION.md` | *(self)* | *(self)* | *(computed externally post-write & reported in Coordinator Phase E receipt)* |

---

## §8 Formal Run-Local Closeout Decision

- **Unit**: `MAEBASHI-E07` (*Maebashi Witches* Episode 7, `"第7話 しんどい時しんどいって言うのしんどい"` / `"It's Hard to Say It's Hard When It's Hard"`)
- **Run**: `MAEBASHI-V2-IND-AV-01`
- **Adjudication Status**: All `7/7` Phase D Critic findings (`CRIT-FIND-E07-001`–`007`: `0 BLOCKING`, `5 MATERIAL`, `2 MINOR`) independently verified directly against primary E07 media strictly `< 1414.700 s` (`POST-REV-PR-E07-01`–`05`) and adjudicated **`ACCEPT_IN_FULL`**, with `0` isolation/quarantine violations and `0` post-write hygiene errors across all three final published candidates.
- **Closeout Decision**: **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (strictly `draft_noncurrent` / run-local authority only; `do_not_use_as_current_authority: true`).
- **Next Permitted Sequential Unit**: **`MAEBASHI-E08`**, entering from cumulative blind state `MAEBASHI_V2_INDEPENDENT_STATE.md` (`SHA-256: 7a1e3a8a90a30af98de38b841916e8424a1bdba9b3ce46feb2a4e7807c765787`).
