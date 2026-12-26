---
document_id: MAEBASHI-V2-E06-UNIT-TRANSACTION
run_id: MAEBASHI-V2-IND-AV-01
unit_id: MAEBASHI-E06
episode_number: 6
episode_title_ja: "第6話 チョコのまんまるチョコケーキ"
episode_title_en: "Choko's Round Chocolate Cake"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "MAEBASHI-E06 clean main narrative 00:00:00.000–00:23:34.700 (main narrative ceiling 1415.030 s; quarantined E07 preview >= 1415.030 s strictly uninspected)"
stage1_freeze_utc: "2026-12-05T13:21:21Z"
closeout_decision: ACCEPTED_WITHIN_INDEPENDENT_RUN
next_permitted_unit: MAEBASHI-E07
---

# MAEBASHI-V2-IND-AV-01 — Unit Transaction & Midpoint Audit Record (`MAEBASHI-E06`)

> **Authority & Quarantine Notice**: This transaction record governs unit `MAEBASHI-E06` strictly inside blind independent continuous-AV run `MAEBASHI-V2-IND-AV-01`. It is `draft_noncurrent` (`do_not_use_as_current_authority: true`). Per run telemetry-separation rules, Coordinator host-transcript runtime metadata appears **exclusively in §2 of this transaction file** and is strictly excluded from `MAEBASHI_V2_E06_INDEPENDENT_AV_READING.md` and `MAEBASHI_V2_INDEPENDENT_STATE.md`.

---

## §1 Source-Binding & Quarantine Hash Manifest

All Stage 1 blind observations and Phase C/D/E targeted primary-source verifications operated strictly inside the clean main-narrative boundary (`<= 1415.030 s`, hard verification ceiling `< 1414.700 s`). Calibration formula across all clean segments: `source_time_sec = source_start_sec + clip_time_sec` (`0.000 s` offset relative to `MAEBASHI-E06-RAW-WEBRIP` and `E06_ja_cues.tsv`).

| Artifact Role | Canonical Identifier / Filename | Boundary / Scope | Size (Bytes) | Verified SHA-256 | Access Policy |
| :--- | :--- | :--- | ---: | :--- | :--- |
| Neutral Worker Packet | `MAEBASHI_V2_BLIND_WORKER_PACKET.md` (v2.0) | Run-wide blind rules | — | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` | Authorized (all workers) |
| Entering Blind State | `E05_exit_state.md` (E01–E05 cumulative) | Strictly through E05 | `219,493` | `980e0dad4a9207b9370f24d5a928a98e8056b6a2738ea7db80b8b9a09b109401` | Authorized (all workers) |
| Upstream Source Master | `MAEBASHI-E06-RAW-WEBRIP` (`1421.103 s` total; main ends `1415.030 s`) | Packaging provenance only | — | `acb07b13704a82a1b4475e9c3eb12f57e08a28c8f60ea4da1c55be5158cf0984` | Never directly read by blind workers |
| Entering AV Probe | `probe_00m00s_00m30s.mp4` | `00:00:00.000`–`00:00:30.030` | `4,049,320` | `90784de4fac1025e441cc26d1bb1ef62e64d2a348fc15cf15a117e5732f5d30f` | Mandatory first AV read |
| Clean AV Segment 1 | `seg01_00m00s_04m10s.mp4` (`+0.0 s`) | `00:00:00.000`–`00:04:10.004` | `28,867,607` | `86335261279f26e6ad97dbb50df67a8bf82aae36566a452177b089cf012070b4` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 2 | `seg02_04m00s_08m10s.mp4` (`+240.0 s`) | `00:04:00.000`–`00:08:10.041` | `22,436,143` | `c70827df83e6a1450c2ecd0913833c71cf733dca35b1d33d77c23a4b8a658abb` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 3 | `seg03_08m00s_12m10s.mp4` (`+480.0 s`) | `00:08:00.000`–`00:12:10.041` | `22,304,940` | `41472846e8474b4e55cfec04434d806d17b49ad6642a230732486ec0610dd11b` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 4 | `seg04_12m00s_16m10s.mp4` (`+720.0 s`) | `00:12:00.000`–`00:16:10.000` | `22,000,958` | `4d22c9f23f905500953ec28819ebed6446f09c735b4dd60c180d92a950f8f4c5` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 5 | `seg05_16m00s_20m10s.mp4` (`+960.0 s`) | `00:16:00.000`–`00:20:10.041` | `21,181,705` | `6421f1e3a0d13e89964ae3400385c37d13a760d0d7ff26ff4870f6583e7a45ba` | Authorized (clean 720p H.264/AAC) |
| Clean AV Segment 6 | `seg06_20m00s_23m35s.mp4` (`+1200.0 s`) | `00:20:00.000`–`00:23:35.047` | `23,838,030` | `fc413ef6a328f6186a674c1dc3b935e6cad3d94577805a68b56f98cf6613551c` | Authorized (main narrative ends `1415.030 s`) |
| Lossless Main Audio | `E06_audio_no_preview.wav` (`44.1 kHz` 16-bit stereo) | `0.000`–`1415.024 s` (audited `< 1414.700 s`) | `249,610,318` | `d776c4273c1c37ea82804bd4b59692232e3b2393c6b9edbad91ead9eb6148d72` | Authorized (supporting witness) |
| Filtered Japanese Cues | `E06_ja_cues.tsv` (`794` main cues: `447` `Dial_JP`, `290` `IN_JP`, `47` `OP_JP`, `10` `ED_JP`; `2` preview cues stripped) | Strictly `< 1415.030 s` | — | `651a5ba7d11fccbc6e659839d732afe893fd584f5fbd299fb0e1c8d0a8c672a2` | Authorized (supporting witness) |
| Filtered 1080p Frame Index | `E06_frames_index.tsv` (`684` safe rows `< 1414.700 s`; `340` `shot_change` events; `2` preview rows stripped) | Strictly `< 1414.700 s` | — | `36868ed264bbede6f3e70fbf685e4e66d8d8fc15d801b4e1475116e69a2ded45` | Authorized (strict filename allowlist only) |
| Quarantined Preview | `E06_preview_quarantined.mp4` | `1415.030`–`1421.103 s` (`6.072 s`) | `254,084` | `042f8c25036ce1df0f0a28d4939eb386278bc974f87a91382dc0263ebdb77fdc` | **QUARANTINED — ZERO WORKER ACCESS** |

**Quarantine Verification**: `0` accesses to `E06_preview_quarantined.mp4`, `0` reads or extracts `>= 1414.700 s`, `0` reads of V1 analyses, repository corpus maps, external web sources, or E07+ media across Stage 1 and Phases C–E.

---

## §2 Stage 1 Blind Execution-Profile, Freeze, Replacement Transparency & Coordinator Telemetry Separation

- **Stage 1 Freeze Timestamp (UTC)**: `2026-12-05T13:21:21Z`
- **Isolation Status**: `all_isolated: true` | **Contamination / Boundary Violations**: `0`
- **Total Independent Stage 1 Source Reads**: `852` across the 5 completed Stage 1 logs.
- **Operational Replacement Transparency (`mw-jp-voice-char-e06` -> `mw-jp-voice-char-e06-b`)**: Initial Japanese Language / Voice / Character specialist `mw-jp-voice-char-e06` aborted on host context overflow prior to writing any deliverable and was retired cleanly without exposing any peer log or partial draft. Fresh blind replacement worker `mw-jp-voice-char-e06-b` executed the complete entering capability probe, strict chronological AV viewing (`seg01`–`seg06`), cue-table verification, and targeted audio/frame checks from scratch, completing Stage 1 with `34` independent source reads and `0` isolation violations before the `2026-12-05T13:21:21Z` freeze.
- **Coordinator Host-Transcript Runtime Telemetry Audit (Quarantined Strictly to This Section)**: Across all five completed Stage 1 workers, Coordinator host-transcript telemetry observed `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond suffix `UNKNOWN`). Worker-internal self-reported model/effort metadata remained strictly `UNKNOWN` in every Stage 1 log, in `MAEBASHI_V2_E06_INDEPENDENT_AV_READING.md`, and in `MAEBASHI_V2_INDEPENDENT_STATE.md`.

| Worker Handle | Assigned Stage 1 Role | Frozen Deliverable | Lines | Size (Bytes) | Frozen SHA-256 | Source Reads | Violations | Worker Self-Report Model/Effort | Coordinator Host-Transcript Audit |
| :--- | :--- | :--- | ---: | ---: | :--- | ---: | ---: | :--- | :--- |
| `mw-principal-e06` | Independent Principal AV Analyst & Integrator | `obs_principal.md` | `320` | `78,572` | `25a98a9f7e88689be24eaf448f80cc4365ed8fe9e5a1224f639dfe5a614a7ec8` | `99` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-jp-voice-char-e06` | Initial JP Language / Voice / Character Specialist | *(aborted on context overflow; retired before writing)* | `0` | `0` | `N/A` | *(retired)* | `0` | `UNKNOWN` | Retired prior to freeze; replaced cleanly by `-b` |
| `mw-jp-voice-char-e06-b` | Replacement Blind JP Language / Voice / Character Specialist | `obs_jp_voice_char.md` | `260` | `65,906` | `9178096b487dde28906f55910c8e80f2a3a7e3ddaeadad4f3b4e83c2fa965dd3` | `34` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-music-sound-e06` | Independent Music & Sound Dramaturgy Specialist | `obs_music_sound.md` | `308` | `66,750` | `abaf40aed8f1ba95a0c3433d75fe186ce127fe1ee44b53e01f2221761b95e9c8` | `544` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-visual-acting-e06` | Independent Visual Direction & Acting Specialist | `obs_visual_acting.md` | `305` | `60,000` | `542f9f74f4547e48bb7a1db22794d6d07cdc882a1ab1d1295cb133a8ccbf223a` | `105` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |
| `mw-critic-e06` | Independent Skeptical Critic (Pre-Exposure Blind Pass) | `obs_critic_pre_exposure.md` | `243` | `52,381` | `a973d41ce437b9a65486c7b08924f395720d94c5fc73fefb78984fddc93753e5` | `70` | `0` | `UNKNOWN` | `gemini-4-neon-xhigh` (`Model: inherit`; knob `UNKNOWN`) |

**Telemetry Separation Verification**: Automated post-write hygiene audit confirms `0` occurrences of host-harness model/runtime-ID or effort-suffix strings in `MAEBASHI_V2_E06_INDEPENDENT_AV_READING.md` and `MAEBASHI_V2_INDEPENDENT_STATE.md`.

---

## §3 Coverage Matrix (Stage 1 Blind Passes & Phases C–E Primary-Source Checks)

| Analytical Lane / Phase | Entering Probe (`00:00`–`00:30`) | Chronological AV (`seg01`–`seg06`) | `E06_ja_cues.tsv` (`794` cues) | 1080p Frames (`E06_frames_index.tsv`, `< 1414.7 s`) | Lossless Audio (`E06_audio_no_preview.wav`, `< 1414.7 s`) | Key Distinct Empirical Contributions |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `mw-principal-e06` (Stage 1) | PASS (`>= 3` AV links; ~1 fps visual) | `6/6` chronological | Full audit | Targeted 1080p key frames | Targeted acoustic/lyric clips | End-to-end E06 narrative arc (Kasumi *in medias res*, `01030` Mapo, Kyoka's `崎女`/`モグタン`/maternal pressure, Choko's 16th birthday dual-cake tears & post-credit rupture), `2025 July` planner chronology, knowledge walls |
| `mw-jp-voice-char-e06-b` (Stage 1) | PASS | `6/6` chronological | Full `794`-cue sweep | Targeted lip/text frames | Targeted speaker/F0 verification | Verified 4-way call speaker map (`cues 617–640`), `DIV-E06-001`–`016`, Azu `8× あんた`, Kyoka/Mai `4× あの子` (exclusively Choko), Choko `23×` self-ref -> polite `消します` -> vulgar `ふざけんな ババア`, Kyoka's uncaptioned remorse gasps (`20:48.4`, `20:54.0`) |
| `mw-music-sound-e06` (Stage 1) | PASS | `6/6` chronological | Music/lyric cues | Score/diegetic frames | Full PCM `RMS`/`F0`/cross-correlation forensics | Complete `MUS-E06_0001`–`0028` (`1 M0, 15 M1, 11 M2, 1 M3`), `Z1`–`Z6` digital-zero seams, `ISL-01`–`13`, E05->E06 `-6.965 s` sample-locked guitar/ED master (`r=+0.7739`/`+0.9964`), E03->E06 piano recurrence (`r=+0.278`), `「ハピハピハッピーバースデー」` (`M2`) causal firewall, Choko `-15.6 st` plunge (`184.9 Hz`) & `10,278 Hz` `チッ` |
| `mw-visual-acting-e06` (Stage 1) | PASS | `6/6` chronological | Sign/cue cross-check | High-density 1080p acting/credit frames | Synchronized timing | `340` `shot_change` cadence bands (`4.51 s/cut`), 5-tier lighting, `KEYAKI WALK` video-call eyecatch (`000604`), Kyoka `3.0 s` cabinet slam, Azu `~1.5 s` fuller-body calf massage, autonomous `000928` hourglass sun-wheel `◀ MUSIC`, full 1080p ED credits (`Queen-B`, `Tonari Animation`, `YOKO`, `真村 躍`, 5-VA `JKケーキデザイン協力`, eyecatch staff) |
| `mw-critic-e06` (Stage 1 + Phase D) | PASS | `6/6` chronological | Full audit + `DIV` checks | High-resolution zoom checks | Targeted `F0`/speaker re-audition | `obs_critic_pre_exposure.md` (`52,381 B`) + `critic_review_post_exposure.md` (`37,918 B`, SHA-256 `728af1e9f2b323e001a0615919e599b9e1415a60d6da010526841aa4080e9ee2`); caught `LOC-E06` schema drift (`BLOCKING`), `cue 716` Yuina `-強っ`, `DIV-E06-017` (`尊え` -> `てぇてぇー！`), `11` dark-cake candles, `4th/5th onscreen depicted customer`, and 4-tier knowledge walls |
| Phase C Reconciliation (`mw-principal-e06`) | — | Targeted AV bursts | Targeted cue checks | Targeted 1080p crops | Targeted PCM clips | `POST-CHK-E06-01`–`08` resolving all Stage 1 specialist divergences into `candidate_reading_e06.md` (`302` lines / `84,796 B`, SHA-256 `cba49d20e8c0feca713bc740a48381d1800c9f039b4b2566e08b150a43d9799a`) |
| Phase E Verification (`mw-principal-e06`) | — | Targeted AV bursts | `cues 510, 714–717` | Tight 1080p crops (`000246`, `000874`, `000927`, `000928`) | Targeted PCM `F0`/`RMS` & lip-sync clips | `POST-REV-PR-E06-01`–`04` (`POST-CHK-E06-09`, `DIV-E06-017`, `11` chocolate candles confirmed, **`JKケーキ` slim candles refined from Critic's `4` to verified `5` five-witch-color slim spiral candles flanking `1` `6`**, Choko clean cake-whisper `580.3 Hz` / `<300 Hz 0.03%`) |

---

## §4 Phase C Reconciliations & Canonical ID Crosswalk

### 4.1 Direct Primary-Source Reconciliations (`POST-CHK-E06-01`–`09`)

| Check ID | Contested Item & Source Discrepancy | Primary-Source Witness Checked (`< 1414.700 s`) | Authoritative Reconciliation |
| :--- | :--- | :--- | :--- |
| `POST-CHK-E06-01` | `01:04.8–01:11.3` (`cues 294–295` `次の方` / `お話 お伺いできますか`): Principal said Kyoka; JP-Voice & Visual-Acting said Azu & Mai. | `4 fps` burst + lossless WAV | **Azu (`cue 294`, `ONSCREEN_LIP`)** & **Mai (`cue 295`, `ONSCREEN_LIP`)**; uncaptioned `"うん…"` (`01:08.8`) anchors `お客（田中しおり）` (`000078`). Principal Kyoka slip retracted. |
| `POST-CHK-E06-02` | `00:00.48–02.86` cold-open `やいの` splice (`cues 1–32`) & giant *maneki-neko* text (`000041`): TSV `3×`, JP-Voice `2×` & `I ♥ 前橋`, Music-Sound `1×`, Principal/VA `I ♥ MG / Maegami Witches`. | Lossless audio (`00:00.0–00:03.2`) + 1080p `000041` / `000050` | Confirmed mid-phrase splice on **`1× やいの` + `へのへのへのかっぱ`** (`DIV-E06-001`) and 1080p collar `祈`, belly **`I ♥ MG.`**, cursive **`Maegami Witches`**, forehead `無敵☆PAYAPAYA`. |
| `POST-CHK-E06-03` | `04:21–04:27` (`cues 387–388` `クーラーまでマポ取るわけ？ / 労働環境悪すぎ`) & `05:56` (`cue 428` `エモの使い方間違ってるから`): Principal said Choko/Azu; JP-Voice said Mai. | `4 fps` burst + lossless WAV (`000269`) | **Mai (`ONSCREEN_LIP`)** snaps uncaptioned `"はぁ？！"` + `cues 387–388` and speaks `cue 428` (`TIMBRE_ONLY_REAR_OR_OVERHEAD`). Principal slips retracted. |
| `POST-CHK-E06-04` | `13:55–14:56` 4-way call (`cues 617–640`): Principal vs. JP-Voice swaps between Mai, Azu, and Yuina. | `61 s` lossless audition (3-way EQ) + `12`-frame lip grid | Fully reconciled to JP-Voice map: **Mai** (`617`, `620`, `624`, `630`, `633–634`, `638`), **Azu** (`619` `マポドロ`, `623`, `625–626`, `628–629`, `631`, `636`, `637`), **Kyoka** (`618`, `627`). |
| `POST-CHK-E06-05` | `19:27` `◀ MUSIC` wheel (`000928`), `20:32–36` (`cues 757–759` `マイか`/`ちょっと`), & `21:27` gift box. | 1080p `000928` + `19:26.8–28.6` / `20:32.8–35.8` / `21:27.6` bursts | **`◀ MUSIC`** is the top sun-wheel of the shop's white hourglass/register stand activating **remotely/autonomously with no hand/paw touching it**; **Azu (`ONSCREEN_LIP`)** speaks `cues 757–758` (`マイか`), **Mai (`ONSCREEN_LIP`)** speaks `cue 759` (`ちょっと`); Kyoka presents a yellow square gift box w/ green ribbon (`21:27.6`). |
| `POST-CHK-E06-06` | `21:34.5–21:39.1` Pre-visual ED L-cut: Visual-Acting claimed `"zero L-cut"`; Principal & Music-Sound measured onset `21:34.45–34.54`. | Lossless WAV `<150 Hz` jump + `5.5 kHz` cross-correlation vs. E05 ED/guitar | Visual-Acting refuted; verified **`4.55 s` pre-visual ED L-cut** (`21:34.54 -> 21:39.09`, `r=+0.9964` vs. E05 ED, exact `-6.965 s` lag matching `MUS-E06_0026` guitar `r=+0.7739`) embedding delayed title card `001057`. |
| `POST-CHK-E06-07` | `23:27–23:32` coda attributions (`cue 793` `このタイミングとか` & `23:31.5` uncaptioned `"えっ？"`). | `5 fps` burst + lossless WAV | **Azu (`ONSCREEN_LIP`)** speaks `cue 792`, **Mai (`ONSCREEN_LIP`)** speaks `cue 793` (Music-Sound Azu slip corrected), **Choko (`ONSCREEN_LIP`)** fires `23:30.60` `チッ` (`-6.19 dBFS`), **Yuina (`ONSCREEN_LIP`)** opens lips on `23:31.50` `"えっ？"` (`-13.41 dBFS`) alongside Kyoka's simultaneous inward head-turn. |
| `POST-CHK-E06-08` | Kasumi's `00:58` flower (`000069`) / `03:33` outdoor cutaway (`000246`) & `12:18` silent passerby (`000588`). | 1080p `000069`, `000246`, `000588`, `001063` | Non-taxonomic flower wording upheld (`ひまわり` never spoken); `000246` proves regrown bangs persist outdoors with **no flower visible in hand or tote (`[UNK]`)**; `000588` has `0` lines & `0` cast credit -> formally **`[UNK]`** (`ALT-E06-004`). |
| `POST-CHK-E06-09` | *(Phase E via `POST-REV-PR-E06-01`–`04`)* `cues 714–717`, `cue 510` (`尊え`), `「無敵☆PAYAPAYA」` `00:35`/`00:41`, `000927` cake candles & Choko `20:45.6–48.2` clean `F0`. | Isolated WAV clips + tight 1080p crops (`000874`, `000927`) | `714` Azu (`TIMBRE_ONLY`), `715` Mai (`TIMBRE_ONLY`), **`716` Yuina (`ONSCREEN_LIP` borrowing `-強っ`)**, `717` Kyoka (`ONSCREEN_LIP`); `cue 510` TSV `尊え` -> audible Yuina **`てぇてぇー！`** + Kyoka uncaptioned **`え？`** (`DIV-E06-017`); `00:35`/`00:41` = visual close-ups over ensemble vocals (`OPEN`); **`11` chocolate candles** + **`5` five-witch-color slim spiral candles flanking `1` `6`** on `JKケーキ`; Choko clean cake-whisper `RMS -24.92 dBFS`, `<300 Hz 0.03%`, `medF0 ~541–580 Hz`. |

### 4.2 Canonical Series & Unit ID Crosswalk (`E05` High-Water -> `E06` Final)

| ID Family | Entering High-Water (`E05_exit_state.md`) | Newly Assigned in `MAEBASHI-E06` | Updates to Existing `E01`–`E05` IDs |
| :--- | :--- | :--- | :--- |
| Claims (`MAEBASHI-V2-CLM-####`) | `CLM-0058` | `CLM-0059`–`CLM-0070` (`12` new) | All `CLM-0001`–`0058` preserved verbatim |
| Hypotheses (`MAEBASHI-V2-HYP-####`) | `HYP-0030` | `HYP-0031`–`HYP-0036` (`6` new) | `17` existing `HYP` rows (`0001, 0003–0006, 0011, 0014, 0016–0018, 0024–0030`) appended cleanly with E06 forward adjudication |
| Directed Relationships (`MAEBASHI-V2-REL-####`) | `REL-0023` | `REL-0024`–`REL-0028` (`5` new) | All `REL-0001`–`0023` preserved verbatim (E06 developments tracked in Reading §5.1 & E06 Frozen Delta) |
| Magic / World Rules (`MAEBASHI-V2-RULE-####`) | `RULE-0025` | `RULE-0026`–`RULE-0028` (`3` new) | All `RULE-0001`–`0025` preserved verbatim |
| Ethics / Institutional Ledger (`MAEBASHI-V2-ETH-####`) | `ETH-0020` | `ETH-0021`–`ETH-0024` (`4` new) | All `ETH-0001`–`0020` preserved verbatim |
| Movement-Time Locators (`MAEBASHI-V2-LOC-E06_####`) | `LOC-E05_####` | `LOC-E06_0001`–`0012` (`12` calibrated beats) | Restored canonical Movement-Time schema per `CRIT-FIND-E06-001` |
| Physical Represented Settings (`SPACE-E06_####`) | *(re-namespaced in E06)* | `SPACE-E06_0001`–`0010` (`10` physical settings) | Cleanly separated from `LOC-E06` |
| Episode-Local Structured Ledgers | `E05` equivalents | `STATE-E06_0001`–`0010`, `BEH-E06_0001`–`0012`, `INT-E06_0001`–`0012`, `ENC-E06_0001`–`0003`, `MUS-E06_0001`–`0028`, `Z1`–`Z6`, `ISL-01`–`13`, `OBS-E06_0001`–`0018` | `100%` canonical `MUS-E06_####` prefix hygiene & tabular `OBS-E06` retrieval index |
| Gaps, Divergences & Counterevidence | `GAP-E05`, `DIV-E05`, `ALT-E05` | `GAP-E06-01`–`09`, `DIV-E06-001`–`017`, `ALT-E06-001`–`006` | Preserves all `E01`–`E05` `GAP`/`DIV`/`ALT` rows verbatim |

---

## §5 Phase D–E Critic Adjudication & Critic §0 Self-Corrections

### 5.1 Phase E Adjudication of `CRIT-FIND-E06-001`–`007` (Source: `critic_review_post_exposure.md`, `RETURN_FOR_REVISION`)

Every contested empirical point in the Critic's `7` findings (`1 BLOCKING`, `4 MATERIAL`, `2 MINOR`) was independently re-verified by `mw-principal-e06` directly against primary E06 media strictly `< 1414.700 s` (`POST-REV-PR-E06-01`–`04`). **Final Scorecard: `7/7 ACCEPT_IN_FULL`** (with one primary-source high-zoom empirical refinement on `JKケーキ` slim candles logged transparently under `CRIT-FIND-E06-006`).

| Finding ID | Severity | Critic Finding Summary | Phase E Primary Verification | Verdict | Exact Resolution Applied in Final Deliverables |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CRIT-FIND-E06-001` | `BLOCKING` | Candidate `LOC-E06` drifted into physical setting catalog instead of calibrated Movement-Time Locators matching `E05_exit_state.md`; §8.2 `OBS-E06` lacked structured cross-linked retrieval table. | Direct schema comparison against `E05_exit_state.md` + `seg01`–`seg06` timing clocks. | `ACCEPT_IN_FULL` | Restored canonical calibrated Movement-Time Locator Table `MAEBASHI-V2-LOC-E06_0001`–`0012` in Reading & Cumulative State; re-namespaced physical settings as `SPACE-E06_0001`–`0010`; converted §8.2 `OBS-E06_0001`–`0018` into a structured cross-linked retrieval table. |
| `CRIT-FIND-E06-002` | `MATERIAL` | Missing `cues 714–717` attribution reconciliation (specifically `cue 716` Yuina `ONSCREEN_LIP` borrowing `-強っ`) and missing `cue 510` (`09:30.02`) `尊え` -> audible `てぇてぇー！` + Kyoka uncaptioned `え？` divergence. | `POST-REV-PR-E06-01` (isolated WAV + lip frames) & `POST-REV-PR-E06-02` (`09:29–09:33` WAV). | `ACCEPT_IN_FULL` | Added `POST-CHK-E06-09` verifying `714` Azu (`TIMBRE_ONLY`), `715` Mai (`TIMBRE_ONLY`), `716` Yuina (`ONSCREEN_LIP`, frame right), `717` Kyoka (`ONSCREEN_LIP`); added `DIV-E06-017` documenting `cue 510` TSV `尊え` vs. audible Yuina `てぇてぇー！` + Kyoka uncaptioned `え？` (`09:31.5`). |
| `CRIT-FIND-E06-003` | `MATERIAL` | Ordinal labels `"Customer #4"` / `"Customer #5"` implied a closed in-story cumulative total across `GAP-E06-01` (skipping E05's post-credit silhouetted schoolgirls). | Re-check of E05 exit horizon (`E05_exit_state.md`) vs. E06 cold-open gap (`GAP-E06-01`). | `ACCEPT_IN_FULL` | Replaced all `"Customer #4/#5"` labels (`0` remaining hits verified in Reading & State) with **`4th/5th onscreen depicted customer`** and explicit note `in-story cumulative count [UNK]` across `GAP-E06-01`. |
| `CRIT-FIND-E06-004` | `MATERIAL` | Needed explicit 4-tier Active Knowledge-Boundary Wall Table, `CLM-0070` alignment, and explicit **`spoken aloud (ONSCREEN_LIP, NOT internal monologue)`** tagging on Choko's `"ふざけんな　ババア"` in §1 and `CLM-0068`. | Direct AV & lip-sync re-verification of `23:30–23:34.4` + full knowledge-wall audit across Reading & State. | `ACCEPT_IN_FULL` | Inserted dedicated 4-Tier Active Knowledge-Boundary Wall Table (§3.2: Viewer-Only, Partial-Teammate Yuina-Only, Carried-Forward, Newly Broken Public Wall), aligned `CLM-0070`, and stated **`spoken aloud (ONSCREEN_LIP, NOT internal monologue)`** explicitly in §1 and `CLM-0068`. |
| `CRIT-FIND-E06-005` | `MATERIAL` | Several specialist nuances compressed or flattened: `「無敵☆PAYAPAYA」` solo vs. ensemble layering (`00:35`/`00:41`), inconsistent `MUS` prefixes / partial `ISL` index, `000246` Kasumi outdoor no-flower nuance, `000928` autonomous `◀ MUSIC` activation, Azu `8× あんた` / Kyoka–Mai `4× あの子` / Choko `23×` self-ref baseline, genuine daytime warmth counterevidence (`ALT-E06-005`), and Kyoka's `"そうなるかどうかは / だといいけど"` realism. | `POST-REV-PR-E06-03` (`00:35–00:41` WAV, 1080p `000246`, 1080p `000928`) + full specialist log audit. | `ACCEPT_IN_FULL` | Split `「無敵☆PAYAPAYA」` cleanly into `ONSCREEN_LIP audible solos/leads` (`00:10–00:29`) vs. `focal close-ups atop ensemble-layered vocals` (`00:35`/`00:41`, `OPEN`); standardized `100%` `MUS-E06_####` prefixes & complete `ISL-01`–`13` index; added `000246` Kasumi regrown-bangs without visible flower (`[UNK]`), `000928` autonomous/remote `◀ MUSIC` activation, all lexical register counts, `ALT-E06-005`, and Kyoka's guarded realism lines. |
| `CRIT-FIND-E06-006` | `MINOR` | Dark-chocolate cake candle count was `11` (not `10`); `JKケーキ` slim candle count needed verification (Critic counted `4`); minor text/credit & Choko `20:45.6–20:48.2` clean `F0` unifications needed. | `POST-REV-PR-E06-04` (high-zoom 1080p crops of `000927` + `000874` + `20:45.6–20:48.2` PCM `F0`/`RMS`). | `ACCEPT_IN_FULL` *(with primary-source zoom refinement)* | Corrected dark-chocolate cake to **`11` slim yellow-striped spiral candles**; **refined Critic's `4` slim candles on Yuina's `JKケーキ` to verified `5` five-witch-color slim spiral candles (`green, purple, yellow, blue directly in front of cyan 6, pink`) flanking numerals `1` and `6`**; unified `HAPPY 1 ❤️ 6 BIRTH DAY` / `チョコちゃんおめっ！` (`000874`), `001104` & full specialist ED staff credits (`Queen-B`, `Tonari Animation`, `YOKO`, `真村 躍`, 5-VA `JKケーキデザイン協力`, eyecatch staff), and verified Choko's clean cake-whisper (`20:45.6–20:48.2`: `RMS = -24.92 dBFS`, `<300 Hz = 0.03%`, `medF0 = 580.3 Hz` Principal / `541.1 Hz` Critic — both confirming ultra-high soprano fragility prior to the `-15.6` semitone drop). |
| `CRIT-FIND-E06-007` | `MINOR` | Non-standard Latin phrase `"in media res"` appeared in candidate text. | Automated regex sweep across Reading and State. | `ACCEPT_IN_FULL` | Replaced all instances with standard Latin **`in medias res`** (`0` remaining hits verified in Reading & State). |

### 5.2 Transparent Critic §0 Self-Corrections (`POST-EXPOSURE`)

For methodological traceability, `mw-critic-e06` logged `7` explicit self-corrections in §0 of `critic_review_post_exposure.md` upon comparing its frozen blind log (`obs_critic_pre_exposure.md`) against the frozen specialist logs and Phase C candidate:

1. **Cold-Open `やいの` Splice (`00:00.48–02.86`)**: Corrected Stage 1 misimpression to confirmed `1× やいの` splice matching primary audio.
2. **Non-Taxonomic Flora Discipline (`000069`)**: Withdrew speculative botanical labels in favor of strict non-taxonomic description.
3. **`12:18` Passerby (`000588`)**: Formalized `[UNK]` status rather than asserting character identity.
4. **Kyoka Call Avatar (`000614`)**: Corrected Stage 1 Mogutan misidentification to ordinary brown cartoon mole in green grass.
5. **`cues 714–715` Speaker Swap**: Corrected its own Stage 1 Azu/Mai swap upon re-auditioning isolated audio (`714` Azu / `715` Mai), while holding firm on `716` Yuina (`ONSCREEN_LIP`).
6. **Dark-Chocolate Cake Candle Count**: Self-corrected from Stage 1 `12` to verified `11` slim spiral candles (subsequently confirmed by `POST-REV-PR-E06-04`).
7. **Credit to Specialist Discoveries Surpassing Critic Stage 1**: Explicitly credited `mw-jp-voice-char-e06-b` for catching Kyoka's faint uncaptioned remorse gasps (`20:48.4`, `20:54.0`) and `mw-music-sound-e06` for proving the exact sample-locked E05->E06 `-6.965 s` guitar/ED master stem (`r=+0.7739`/`+0.9964`) and E03->E06 rainy-night piano recurrence (`r=+0.278`).

---

## §6 Handoff §15.6 Named-Subject, Referential-Clarity & Hygiene Receipt

### 6.1 Named-Subject & Referential-Clarity Compliance

- **Unnecessary Genericization Violations**: `0` (`UNNECESSARY_GENERICIZATION = 0`). Established canonical subjects (`Akagi Yuina`, `Niisato Azu`, `Kitahara Kyoka`, `Mitsumata Choko`, `Kamiizumi Mai`, `Keroppe`, `Nozawa Kasumi`, `Mogutan`, `Kyoka's Mother`) are named consistently with credit-only surname boundaries preserved (`野沢` strictly credit-only; `北原`/`三俣` credit-only; `上泉` hiragana fragment).
- **Honest Concealment / Anonymity Discipline**: Unnamed, unvoiced, or visually indeterminate subjects remain strictly `[UNK]`/`OPEN` at the E06 horizon (`000588` `12:18` silent `指導室` passerby; `001136` `23:24` silent smiling elderly woman; role-credited `お客：田中しおり` 5th depicted customer; E05's unseen post-credit silhouetted schoolgirls separated cleanly from E06's `4th/5th onscreen depicted customer` via `GAP-E06-01`; `000246` Kasumi outdoor absent-flower provenance).
- **Attribution Evidentiary Tiers**: Speaker and vocal attributions rigorously distinguish `ONSCREEN_LIP`, `TIMBRE_ONLY` / `OFFSCREEN_TIMBRE`, and `OPEN` (e.g., `cues 714–717`, `cues 617–640`, and `「無敵☆PAYAPAYA」` `00:35`/`00:41` focal close-ups over ensemble-layered vocals).

### 6.2 Automated Published-Candidate Hygiene Audit

All three final published candidates were audited mechanically before closeout:

| Check Criterion | Deliverable 1 (`READING`) | Deliverable 2 (`STATE`) | Deliverable 3 (`UNIT_TRANSACTION`) |
| :--- | :---: | :---: | :---: |
| UTF-8 without BOM | PASS (`bom=False`) | PASS (`bom=False`) | PASS (`bom=False`) |
| Strict LF line endings (`0` `\r`) | PASS (`cr=0`) | PASS (`cr=0`) | PASS (`cr=0`) |
| Zero trailing whitespace | PASS (`0` lines) | PASS (`0` lines) | PASS (`0` lines) |
| Complete `draft_noncurrent` frontmatter quartet | PASS | PASS | PASS |
| Zero private local OS paths or internal workspace/scratch directory strings | PASS (`0`) | PASS (`0`) | PASS (`0`) |
| Zero transient helper/scratch filenames | PASS (`0`) | PASS (`0`) | PASS (`0`) |
| Zero host-harness telemetry strings (strictly forbidden in Reading & State; permitted ONLY in TX §2) | PASS (`0`) | PASS (`0`) | PASS (quarantined strictly to §2) |
| Zero residual Latin-typo (`CRIT-FIND-E06-007`) / closed-ordinal (`CRIT-FIND-E06-003`) hits | PASS (`0` / `0`) | PASS (`0` / `0`) | PASS (cited strictly in audit tables) |
| Verbatim preservation of `E01`–`E05 Frozen Deltas` + all `74` non-HYP structured E01–E05 ledger rows | N/A | PASS (`100%` byte-for-byte verbatim; only `17` existing `HYP` rows appended with E06 forward updates) | N/A |

---

## §7 E05->E06 Prospective Delta, Active Knowledge Walls & Final Published Candidate Hashes

### 7.1 Key Prospective State Deltas (`E05 -> E06`)

1. **Scaling, Chronology & Normalized Micro-Spending (`00053 -> 01030`)**: Across an undated multi-week spring-to-summer skip (`GAP-E06-01`, skipping unseen past E05's two post-credit silhouetted schoolgirls), the shop scales to cyan **`01030` Mapo** (`000273`) via Kyoka's direct customer interviews (`RULE-0027`) and chore wheel (`000350`), locks exact **Tue July 1, 2025** calendar dates (`000838`), demonstrates 3-recital stamina conditioning (`RULE-0026`), installs wall AC (`cue 412`, cost `[UNK]`), and reveals normalized petty personal `マポ` micro-spending (`ニキビ`/`花瓶`, `RULE-0028`) alongside plump Keroppe's 6th-episode blue back zipper (`000269`, `001127`) and ominous `"いろんな意味で"` (`cue 297`).
2. **Kitahara Kyoka's Gilded Cage, `免罪符` Self-Critique & `モグタン` Sanctuary**: Disclosed exclusively to Yuina (`cues 525–558`, unlocked by Yuina's wishless honesty `cue 520`), Kyoka's **`崎女`** pedigree (`cue 443`) and luxury condo conceal suffocating maternal/paternal policing (`学歴`, alumni recommendation, dress, hair as `"武器"` delivered while `キョウカの母` scrolls her phone across `42.8 s` unbroken silence `ISL-08` -> `-9.39 dB` whispered `そう` -> formal `わかりました`), pushing Kyoka to seek refuge in gender-free VTuber **`モグタン`** (`キョンちゃん`, `3.0 s` cabinet slam, E03-recurring piano `r=+0.278` `MUS-E06_0014`).
3. **Collective Blind Spot on Choko, Birthday Dual-Cake Breakdown & Public Post-Credit Rupture**: Teammates admit `"正直 あの子のことあんまり知らないのよね"` (`cue 624`) and misread Choko's daytime drowsiness and cookie hoarding (`14:42–47`) as carefree (`悩みとかなさそう` / `やる気ない`) while the viewer alone sees Choko exhausted at a night crosswalk in **round glasses** with a chocolate-stuffed yellow tote whispering `"フレフレ 頑張れチョコちゃん"` (`ISL-09`). On July 1, Yuina's 4-witch non-magical diegetic song **`「ハピハピハッピーバースデー」`** (`MUS-E06_0023`, `M2`, `100%` uncaptioned in TSV `DIV-E06-014`) and two whole round cakes (`000927`: `11` chocolate candles from Kyoka's aunt; numeral `1` `6` flanked by `5` five-witch-color slim spiral candles on Yuina's `JKケーキ`) break Choko into tears (`"チョコだけのまんまるケーキ ２つもある"`), drawing Kyoka's uncaptioned remorse gasps (`はっ…/はぁぁ…`) and yellow-box gift redo (`21:27`) across E05's **sample-locked pre-ED guitar/ED master stem (`-6.965 s` lag, `r=+0.7739`/`+0.9964`, `4.55 s` pre-visual L-cut embedding delayed title card `001057`)** — before the post-credit arrival of a silent, smiling, unnamed elderly woman (`001136`) triggers Choko's `10,278 Hz` `チッ` (`-6.19 dBFS`), Yuina's `えっ？`, brick-wall `-240.00 dBFS` digital vacuums (`Z4`/`Z5`/`Z6`), and Choko's unblinking **spoken-aloud `ONSCREEN_LIP`** **`-15.6` semitone drop**: **`"ふざけんな　ババア"`** (`001143`, `184.9 Hz`).
4. **Post-E05 Mai Integration & Intact Azu Boundary**: Mai retains **`熊井たん`** for genuine friendships and plans **`ゲーム実況`** (`cues 598–607`), while Azu integrates warmly indoors (`次の方`, `掃除当番`, `KEYAKI WALK` video-call eyecatch `000604`, broadened affectionate `あんた`, Yuina borrowing Azu's `-強っ` on `cue 716`) while massaging her calves in her **fuller real home body** on the audio-only call (`12:47–15:49`, `CLM-0028` unbroken).
5. **Routine Customer Workflow & Anti-Overreach Preservation**: `4th onscreen depicted customer` **Nozawa Kasumi** (`野沢` credit-only) resolves *in medias res* via `「無敵☆PAYAPAYA」` (`MUS-E06_0001`, bounded `M3`, bangs persisting outdoors `000246` with yellow flower whereabouts `[UNK]`); `5th onscreen depicted customer` **`お客：田中しおり`** (`000078`) transpires offscreen (`GAP-E06-03`); both the `12:18` `指導室` passerby (`000588`, visual match `[INF]` to E01 Zen Eiko, `ALT-E06-004`) and the `23:24` elderly woman (`001136`, `ALT-E06-003`) stay strictly `[UNK]`/`OPEN`.

### 7.2 Active 4-Tier Knowledge-Boundary Walls Entering `MAEBASHI-E07`

| Knowledge-Wall Tier | Concealed Fact / Event | Who Knows (`[OBS]`) | Who Remains Ignorant (`[OBS]`/`[INF]`) |
| :--- | :--- | :--- | :--- |
| **Tier 1 — Viewer-Only (`E06` New & `E02`/`E05` Intact)** | Azu's fuller real home body & nightly calf massage (`12:47–15:49`, `CLM-0028`); Choko's solitary night crosswalk walk in round glasses w/ chocolate-stuffed tote (`17:41–55`, `000847`/`000850`); Kyoka's dark condo maternal policing (`16:40–17:29`, `000815`) & cabinet slam (`16:28–30`); silent `12:18` `指導室` passerby (`000588`); Yua's E05 undated backstage mended bear charm (`001356`). | Respective solo actors (+ `キョウカの母` in living room only, + Keroppe on Azu E03), Viewer | **Teammates remain wholly unaware** of each respective private scene; Keroppe/witches unaware of Yua's E05 bear charm & `000588` passerby. |
| **Tier 2 — Partial-Teammate Wall (Yuina ONLY)** | Kyoka's true home-escape wish (`早く家を出たい`), `免罪符` self-critique, and secret **`モグタン`** (`キョンちゃん`) fandom (`10:05–11:37`). | **Kitahara Kyoka, Akagi Yuina ONLY**, Viewer | **Azu, Mai, Choko, Keroppe, Kyoka's parents** |
| **Tier 3 — Carried-Forward Unbreached (`E04`)** | Azu's E04 frozen-time `大好きな友達` declaration for Mai (`14:15`). | Azu, Kyoka, Choko, Keroppe, Viewer | **Kamiizumi Mai** |
| **Tier 4 — Newly Broken Public Wall (`23:30–23:34`)** | Choko's `10,278 Hz` `チッ` (`23:30.6`) and **`"ふざけんな　ババア"`** (`23:32.5–34.4`, **spoken aloud `ONSCREEN_LIP`**). | **All 5 witches, Keroppe, Unnamed Elderly Woman (`001136`), Viewer** | **Acute recognition asymmetry:** Choko displays immediate personal enmity, whereas Yuina, Azu, Kyoka, and Mai see only an ill-timed `お客さん` and have zero context for the woman's identity (`[UNK]`). |

### 7.3 Final Published Candidate Hash Manifest (`MAEBASHI-E06`)

| Deliverable | Canonical Relative Path (Under Run Root) | Lines | Size (Bytes) | Verified SHA-256 |
| :--- | :--- | ---: | ---: | :--- |
| Deliverable 1 — Final E06 Independent AV Reading | `published_candidates/02 Sequential Episode Readings/Independent AV/MAEBASHI_V2_E06_INDEPENDENT_AV_READING.md` | `355` | `101,343` | `9dfedf84ad9d3879cadaee43ae3c93ef95270c24fe901cdedd9f9876bcdea43d` |
| Deliverable 2 — Updated Cumulative State (`E01`–`E06`) | `published_candidates/03 Longitudinal Ledgers/Independent AV/MAEBASHI_V2_INDEPENDENT_STATE.md` | `685` | `275,081` | `dfa190ac00bd2517432f7eaf76471e7913652df1813338d3a1e41f8f1f53b7b8` |
| Deliverable 3 — Final E06 Unit Transaction Record | `published_candidates/07 Audits and Manifests/Independent AV/MAEBASHI_V2_E06_UNIT_TRANSACTION.md` | *(self)* | *(self)* | *(computed externally post-write & reported in Coordinator Phase E receipt)* |

---

## §8 Midpoint Coverage & Analytical-Dimension Self-Audit (`E01`–`E06`)

At the exact halfway point of the 12-episode independent continuous-AV reread (`E01`–`E06` complete), this candid self-audit evaluates methodological coverage, analytical balance, recurring tensions, and concrete safeguards for `E07`–`E12`.

| Dimension | Midpoint Assessment (`E01`–`E06`) | Demonstrated Strengths | Observed Friction / Honest Gaps | Concrete `E07`–`E12` Safeguards |
| :--- | :--- | :--- | :--- | :--- |
| **1. Continuous-AV & Primary-Source Coverage** | **STRONG** (`0` boundary violations across `E01`–`E06`) | `100%` chronological segment viewing preceded by mandatory entering AV probes; strict preview quarantine (`< 1414.700 s` in E06); direct primary-source reconciliations (`POST-CHK` / `POST-REV-PR`) replacing majority voting. | E06 `mw-jp-voice-char-e06` hit host context overflow before writing (cleanly retired & replaced blind by `-b`). | Keep Stage 1 specialist cue/frame extraction lean and modular; checkpoint findings cleanly well below context ceiling. |
| **2. Character State & Late-Disclosure vs. Development Discipline** | **STRONG** | Cleanly distinguished newly disclosed pre-existing states (Azu E02/E03 body bargain, Mai E04/E05 `熊井` origin, Kyoka E06 maternal policing/`モグタン`, Choko E06 nocturnal fatigue) from genuine behavioral development (Azu's indoor thaw, Mai's authentic `熊井たん` integration, Kyoka's `免罪符` opening & birthday redo). | Risk of retroactively flattening Choko's E01–E06 daytime cheerfulness into pure artifice after the `23:32` coda rupture. | Preserve explicit `LATE DISCLOSURE` vs. `DEVELOPMENT` tags and mandate at least one counterevidence (`ALT`) entry whenever a hidden persona cracks (`ALT-E06-005`). |
| **3. Ordinary Conduct, Habits, Tastes & Counterexamples** | **SOLID (IMPROVED IN E06)** | Captured daily texture (`半身浴`, `kensakusaku.com` `JK ケーキ`, `000614` brown-mole avatar, `2025 July` planner `ひとりカラオケ`, Yuina borrowing Azu's `-強っ` on `cue 716`, Kyoka's terrible poker face & class-blind `"別に普通だよ"`). | Phase C initially compressed a few subtle beats (`000246` Kasumi outdoor no-flower nuance, Kyoka's `"そうなるかどうかは / だといいけど"` realism), restored via `CRIT-FIND-E06-005`. | Run an explicit "Ordinary Life & Counterevidence Retention Checklist" during Phase C integration before handing off candidate to Critic. |
| **4. Japanese Voice, Register, Acoustic `F0`/`RMS` & Subtitle Auditing** | **VERY STRONG** | Logged `17` audio/cue divergences in E06 alone (`DIV-E06-001`–`017`), including `100%` TSV omission of `「ハピハピハッピーバースデー」`, Kyoka's faint uncaptioned remorse gasps (`20:48.4`/`20:54.0`), `尊え` -> `てぇてぇー！` (`DIV-E06-017`), Choko's `10,278 Hz` `チッ` (`-6.19 dBFS`), and quantitative `-15.6` semitone drop (`~541–580 Hz` clean cake-whisper -> `184.9 Hz` `ババア`). | Multi-speaker banter (`cues 617–640`, `714–717`) and OP/insert ensemble vocal layering (`00:35`/`00:41`) remain error-prone without isolated WAV + lip-frame bursts. | Enforce mandatory `ONSCREEN_LIP` / `TIMBRE_ONLY` / `OPEN` tags on every rapid ensemble banter cluster and musical solo/chorus claim. |
| **5. Directed Asymmetric Relationships (`A -> B` vs. `B -> A`)** | **STRONG** (`REL-0001`–`0028`) | Accurately maps non-reciprocal dynamics (Kyoka's `君` disclosure to Yuina only; Kyoka's skepticism -> remorse -> gift redo toward Choko; Azu's broadened `あんた` thaw; Kyoka's Mother phone-scrolling directives vs. Kyoka's `-9.39 dB` whispered compliance). | Cumulative `REL` ledger grows dense by midpoint (`28` active edges); risk of duplicating narrative across Reading §5 and Cumulative State. | Keep canonical `REL` rows crisp and append cross-episode edge evolutions inside each unit's Frozen Delta without altering prior rows. |
| **6. Music & Sound Dramaturgy (`M0–M3`, Silence & Stems)** | **EXCEPTIONAL** | Full `MUS-E06_0001`–`0028`, `Z1`–`Z6` exact `-240.00 dBFS` digital-zero seams, `ISL-01`–`13` silent architecture, sample-locked cross-episode master proofs (`E05->E06 -6.965 s` lag `r=+0.7739`/`+0.9964`; `E03->E06` piano `r=+0.278`), and rigorous `M2` causal restraint on `「ハピハピハッピーバースデー」` (`22.5 s` `ISL-11` firewall). | Phase C initially omitted some `MUS-E06_####` prefixes and summarized `ISL` intervals instead of indexing all `13`; Visual-Acting briefly miscalled the `4.55 s` pre-visual ED L-cut (`POST-CHK-E06-06`). | Mechanically lint `100%` canonical `MUS-E##_####` prefix consistency, complete `ISL` table inclusion, and lossless `<150 Hz` waveform checks on every ED transition. |
| **7. Magic Mechanics, Customer Encounters & Institutional Ethics** | **STRONG** (`RULE-0001`–`0028`, `ETH-0001`–`0024`) | Tracks stamina adaptation (`RULE-0026`), non-magical intake bypassing dossier fees (`RULE-0027`), normalized petty personal `マポ` spending (`RULE-0028`), Keroppe's `6/6` blue back zipper & `"いろんな意味で"`, and ethical restraint suspending judgment on the silent smiling coda elder (`ETH-0024`). | Easy to over-count cumulative customers across undated time skips (`GAP-E06-01` skipping E05's two post-credit silhouetted schoolgirls), caught by `CRIT-FIND-E06-003`. | Strictly use `"Nth onscreen depicted customer (in-story cumulative count [UNK])"` whenever an episode opens across an undated offscreen jump. |
| **8. Visual Form, Spatial Blocking, Production Economy & 1080p Credits** | **VERY STRONG** | Full `shot_change` rhythm audits (`340` cuts in E06), 5-tier lighting & domestic contrast analysis, complete 1080p ED credit verification (`Queen-B`, `Tonari Animation`, `YOKO`, `真村 躍`, 5-VA `JKケーキデザイン協力`), and tight-crop prop verification (`11` chocolate candles; `5` five-witch-color slim spiral candles flanking `1` `6`). | Counting tiny tabletop props at 720p yielded `10` vs. `11` vs. `12` and `4` vs. `5` discrepancies before tight 1080p zoom crops (`POST-REV-PR-E06-04`). | Require tight 1080p zoom crops for any numerical prop claim (`candles`, `register digits`, `petals`, `planner dates`, `sign text`) prior to Phase C candidate release. |
| **9. Evidence/Revision Hygiene & Open Cross-Episode Tensions** | **STRONG (SELF-CORRECTING)** | Critic loop proved high structural value in E06 by catching `BLOCKING` `LOC-E06` schema drift before publication while logging `7` transparent Critic §0 self-corrections. All genuine cross-episode `OPEN` seams remain honestly preserved (`E01 LOC-E01_0007` outdoor slim-Azu anomaly vs. `RULE-0005`, `E03->E04` `マポ` coinage seam, `E05->E06 GAP-E06-01`, `000588` & `001136` `[UNK]` discipline). | Schema drift on `LOC-E06` and minor Latin typo (`in media res`) escaped Phase C self-review before Phase D Critic audit. | Run an automated pre-Phase-D structural & hygiene linter checking `LOC-E##_####` timestamp syntax, `OBS-E##` table syntax, `draft_noncurrent` frontmatter quartet, LF/BOM/trailing whitespace, zero local OS paths, and zero forbidden telemetry strings. |

---

## §9 Formal Run-Local Closeout Decision

- **Unit**: `MAEBASHI-E06` (*Maebashi Witches* Episode 6, `"第6話 チョコのまんまるチョコケーキ"` / `"Choko's Round Chocolate Cake"`)
- **Run**: `MAEBASHI-V2-IND-AV-01`
- **Adjudication Status**: All `7/7` Phase D Critic findings (`CRIT-FIND-E06-001`–`007`, including `1 BLOCKING` and `4 MATERIAL`) verified directly against primary E06 media strictly `< 1414.700 s` and adjudicated **`ACCEPT_IN_FULL`** (`POST-REV-PR-E06-01`–`04`, including `POST-REV-PR-E06-04`'s tight-zoom refinement of `JKケーキ` slim candles from `4` to verified `5` five-witch-color slim spiral candles flanking `1` `6`).
- **Midpoint Audit Status**: `E01`–`E06` midpoint analytical-dimension self-audit completed and recorded in §8.
- **Closeout Decision**: **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (strictly `draft_noncurrent` / run-local authority only; `do_not_use_as_current_authority: true`).
- **Next Permitted Sequential Unit**: **`MAEBASHI-E07`**, entering from cumulative blind state `MAEBASHI_V2_INDEPENDENT_STATE.md` (`SHA-256: dfa190ac00bd2517432f7eaf76471e7913652df1813338d3a1e41f8f1f53b7b8`).
