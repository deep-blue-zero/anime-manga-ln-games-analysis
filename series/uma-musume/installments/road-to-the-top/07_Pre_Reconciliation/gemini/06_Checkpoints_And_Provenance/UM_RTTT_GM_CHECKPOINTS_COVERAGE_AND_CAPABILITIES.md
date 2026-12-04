---
title: "ROAD TO THE TOP — Gemini Checkpoints, Coverage, Capabilities and Provenance"
artifact_id: UM_RTTT_GM_CHECKPOINTS_COVERAGE_AND_CAPABILITIES
artifact_type: checkpoint_and_coverage_record
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: gemini
team_namespace: GM
version: "1.1"
status: draft_noncurrent
stage_state: FROZEN_PRE_RECONCILIATION
team_checkpoint: CKP05_STAGE_B_RECONCILED
freeze_state: FROZEN_PRE_RECONCILIATION
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
scope: Source identity, clock calibration, verified capability receipts, prospective checkpoints, exposure provenance, OCR audit, coverage, and unresolved verification queue
source_boundary: "Blu-ray theatrical film only (UM-RTTT-2024-FILM-BD-W01); zero Codex exposure; zero private host paths"
created: 2026-12-04
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: false
---

# Gemini Checkpoints, Coverage, Capabilities and Provenance (`RTTT-BD-GM`)

This operational provenance record binds our independent analytical basis, source verification, calibrated clock, synthetic capability receipts, prospective checkpoint chain, participant isolation/exposure logs, OCR corrections, actual channel coverage, and unresolved verification queue under the [independent-team contract](../../../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md). It creates **no second `sequential_execution` declaration**.

---

## 1. Integrated Architectural Basis & Verified Source Identity

```yaml
analytical_basis_commit: d0a35726dd0662b13cb68d8efc002166bec87afd
basis_commit_origin: "PR #785 integrated on origin/main (2026-12-04 01:44:14 -0500)"
analytical_workspace_isolation: "Detached-HEAD isolated Git worktree pinned strictly to d0a35726dd0662b13cb68d8efc002166bec87afd; zero Codex pre-reconciliation commits (1f8bd90a / PR #787 onward), Codex ledgers, PR comments, openai_audio_harness/, or vision_responses/ accessed"
source_unit: RTTT_FILM_BD
source_id: UM-RTTT-2024-FILM-BD-W01
edition: BLU_RAY_THEATRICAL_FILM
source_bytes: 4834160408
source_sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f
source_technical_profile: "1080p HEVC Main10, 24000/1001 fps, 142,621 video frames, 01:39:08.484 container / 01:39:08.568 segmented continuous clock; Stream 0 video, Stream 1 Japanese FLAC stereo 48 kHz 24-bit, Stream 2 Japanese PGS bitmap subtitles"
excluded_corpus_items:
  - "2023 four-episode ONA release (not admitted)"
  - "Companion .mka audio commentary (excluded)"
  - "Real-world 1999 JRA racing records (strictly quarantined)"
  - "Fan commentary, external OST tracklists, and Codex pre-reconciliation artifacts"
```

---

## 2. Clock Calibration & `av_tools.py` Offset Audit

1. **Continuous Film Source Clock (`SOURCE_PRESENTATION_TIME_ZERO`):** All 20 continuous-AV working segments (`SEG01`–`SEG20`, H.264 960×540 clean video without burned subs + AAC 128k 48 kHz stereo, forced keyframes at `300 s`, derived outside Git in `segment_manifest.json`) span **`[00:00:00.000, 01:39:08.568)` (`[0, 5948568) ms`)** with exact millisecond boundaries and zero clock resets across scenes, flashbacks, or checkpoints.
2. **20-Segment Portable Hash Manifest (`segment_manifest.json`):**
   - `SEG01` `[0, 300091)` `a49eb8bf...` | `SEG02` `[300091, 600100)` `3371a734...` | `SEG03` `[600100, 900108)` `c9e35636...` | `SEG04` `[900108, 1200116)` `36e50923...` | `SEG05` `[1200116, 1500124)` `02824e85...`
   - `SEG06` `[1500124, 1800090)` `6e41729a...` | `SEG07` `[1800090, 2100098)` `7cd633c0...` | `SEG08` `[2100098, 2400106)` `d45682d8...` | `SEG09` `[2400106, 2700114)` `11806339...` | `SEG10` `[2700114, 3000122)` `c73d101e...`
   - `SEG11` `[3000122, 3300088)` `7eebf449...` | `SEG12` `[3300088, 3600096)` `a7922fc2...` | `SEG13` `[3600096, 3900105)` `635a76c0...` | `SEG14` `[3900105, 4200113)` `5b3fd5ac...` | `SEG15` `[4200113, 4500121)` `3834b8a8...`
   - `SEG16` `[4500121, 4800087)` `2ed001d9...` | `SEG17` `[4800087, 5100095)` `87468095...` | `SEG18` `[5100095, 5400103)` `60804031...` | `SEG19` `[5400103, 5700111)` `52aa39a6...` | `SEG20` `[5700111, 5948568)` `6f722c3f...`
3. **Forensic Tool Audit — Dual `av_tools.py strip` Timing Artifacts (`OBJ001` Resolved):**
   - **Bug #1 (`meta.json` `-5.0 s` PTS under-report):** `av_tools.py strip` executes a fast seek to `pre = max(0, start_s - 5.0)` before `-i` followed by an accurate `-ss 5.0` after `-i`, causing extracted individual `f_XXX.png` frames to span `[start_s, start_s + duration_s)` while `showinfo`-based `meta.json` `approx_source_pts_s` under-reports true source PTS by `5.000 s`.
   - **Bug #2 (`_sheet.jpg` `tile=` batch shift when `(cols*rows)/fps != 5.0 s`, diagnosed by `CR` Stage A/B):** Because `av_tools.py` places `-ss 5.0` *after* the `tile=cols x rows` filter when rendering `_sheet.jpg`, `tile` groups frames from `pre` in batches of `tile_batch_s = (cols * rows) / fps` and discards batches `< 5.0 s` — shifting `_sheet.jpg` forward relative to `f_XXX.png` and `start_s` by `ceil(5.0 / tile_batch_s) * tile_batch_s - 5.0` seconds (producing `+3.0 s` / `+5.0 s` errors on `SP4`'s Derby wire/aerial and Kikuka Corner-4 box-in sheets!).
   - **Remediation Executed (`OBJ001`):** All shifted sub-second race timestamps were re-verified using mathematically **zero-shift `duration_s = 5.0 s` `4.0 fps` strips** (`cr_stageB_strip04` Derby wire `00:45:57.500–00:45:59.750+`, `cr_stageA_strip07` Derby aerial `00:46:05.500`, `cr_stageB_strip07` Kikuka Corner-4 box-in `01:24:55.250–01:24:59.000`), raw `00:00:XX` seek clocks were scrubbed from all published files, and `SP2`'s shift-invariant *relative* frame-to-frame durations (`0.25 s`, `0.50 s`, `0.75 s`, `3.00 s`, `4.50 s`) are preserved with approximate `~` absolute clock qualifiers wherever derived from `duration_s != 5.0 s` sheets.

---

## 3. Independent Capability Verification Receipts (`neutral_av_probe.mp4`)

Before inspecting any film segment, **all six participants independently inspected** the synthetic neutral test clip `neutral_av_probe.mp4` (`sha256: 5512920b7fb30d87438b451060b11d8b4c9753584449a87b1ae124efa7bfa213`, 6.0 s: 2 s Red / 2 s Green / 2 s Blue with burned-in timecodes and three ascending pure stereo sine tones shifting cleanly at `2.0 s` and `4.0 s`).

- **Empirically Measured Result Across All 6 Participants (`PRINCIPAL`, `SP1`, `SP2`, `SP3`, `SP4`, `CR`):**
  - **Lane Status:** **`CONTINUOUS_AV` VERIFIED**
  - **Empirically Measured Effective Visual Sampling Rate:** **`1.0 fps`** (6 frames delivered at `00:00`–`00:05`, burned-in `T= 00:00:00.458` through `00:00:05.458`, exact 1.000 s spacing)
  - **Synchronized Audio Status:** Continuous stereo audio verified in lockstep with the `2.0 s` and `4.0 s` visual color-field cuts
  - **Operational Limit Enforced:** Because `CONTINUOUS_AV` samples visuals at `1.0 fps` (960×540 clean video), no sub-second gaze change, micro-gesture, kinetic wipe, blurred board digit, or frame-level wire crossing is asserted from `1.0 fps` alone; consequential sub-second events were escalated to native 1080p dense strips (`4.0–8.0 fps`), native Blu-ray Stream 2 PGS bitmap overlays, or lossless Stream 1 FLAC `silencedetect`/`volumedetect`.

---

## 4. Participant Roster, Observation-Release Barrier & Exposure Provenance

*(Observed model/environment note: executed in Google Antigravity multi-agent session using inherited primary model configuration; no external OpenAI audio API calls were needed because native `CONTINUOUS_AV` plus lossless local `ffmpeg` FLAC measurements were verified directly.)*

| Participant / Isolated Context | Assignment & Reasoning Scope | Source Coverage Actually Inspected | Prior Exposure Before Freeze | Independent Freeze File, Bytes & SHA-256 (Pre-Barrier) | Freeze Timestamp |
|---|---|---|---|---|---|
| **Principal & Integrator** (parent session) | Complete chronological film inspection, prospective checkpoints `CKP00`–`CKP05`, escalations, integration (`DEEP_SYNTHESIS`) | **20/20** MP4s (`100%`) + 20/20 TSVs + 8 strips + 5 PGS + 4 lossless FLAC audio windows | Zero specialist, zero CR, zero Codex | `RTTT-BD-GM-PRINCIPAL_obs_frozen.md` (`13,349` B, `3f42f8f012f153d6b254df4b44f4af81bd8b8645eb890657f16c3af5101c3dc3`) | `2026-12-04T13:30:03-05:00` |
| **`CR` (Stage A Blind + Stage B Adversarial)** (`rttt_critical_reviewer`) | Blind pre-claim diagnostics (Stage A) + adversarial full-package & reserve-segment audit (Stage B) (`SUBSTANTIVE_ANALYSIS`) | Stage A: **14/20** MP4s + 7 strips + 6 PGS + 4 FLAC audio; Stage B: remaining **6/20** clean reserve MP4s (**20/20 = 100%**) + 7 zero-shift `5.0 s` strips + 4 PGS | Stage A: Zero Principal/specialists/Codex; Stage B: Candidate package + `SP1`–`SP4` frozen files (zero Codex) | Stage A: `RTTT-BD-GM-CR_stageA_blind_frozen.md` (`86,334` B, `511c714a169f492ad96e5d5bee62f05030cbe63789556e2b53f3682c31ff710c`); Stage B: `RTTT-BD-GM-CR_stageB_review.md` (`55,537` B, `7625a8eeb3a6301444d29006af9642f0016a6fc052de73865ec16b3d903abb0b`) | Stage A: `13:31:24-05:00`; Stage B: `14:27:00-05:00` |
| **`SP1`** (`rttt_lang_char_specialist`) | Japanese language, pragmatics, register, psychology, ordinary-life & directed states (`SUBSTANTIVE_ANALYSIS`) | **20/20** MP4s (`100%`) + 20/20 TSVs (`1,664` cues) + **25 native PGS checks** | Zero Principal, zero peers, zero Codex | `RTTT-BD-GM-SP1_lang_char_frozen.md` (`153,414` B, `057814b13b1ffa38a623b06f767eb620f40cf79638619a556db8028e3230c32d`) | `2026-12-04T13:38:45-05:00` |
| **`SP3`** (`rttt_music_sound_specialist`) | Music cues, vocal acting, spatial acoustics & silence (`SUBSTANTIVE_ANALYSIS`) | **20/20** MP4s (`100%`) + 20/20 TSVs + **24 lossless FLAC audio measurements** + 2 OP credit strips | Zero Principal, zero peers, zero Codex | `RTTT-BD-GM-SP3_music_sound_frozen.md` (`143,637` B, `259d51ac7473165cb249499cf94dc1b3171895d23d9ea6c8274b3f61608e8c86`) | `2026-12-04T13:40:16-05:00` |
| **`SP4`** (`rttt_racing_specialist`) | Depicted races, tactics, training/strain & historical quarantine (`SUBSTANTIVE_ANALYSIS`) | **20/20** MP4s (`100%`) + 20/20 TSVs + **17 native-1080p strips (577 frames)** + 1 PGS check | Zero Principal, zero peers, zero Codex | `RTTT-BD-GM-SP4_racing_frozen.md` (`111,294` B, `2e8e96adfe9fadffff9dbf34b6381b3fad2c8e11229a28e98f345d029c8bc99a`) | `2026-12-04T13:44:30-05:00` |
| **`SP2`** (`rttt_visual_form_specialist`) | Visual direction, blocking, editing, lighting & motifs (`SUBSTANTIVE_ANALYSIS`) | **20/20** MP4s (`100%`) + **11 native-1080p `4.0 fps` strips (416 frames)** | Zero Principal, zero peers, zero Codex | `RTTT-BD-GM-SP2_visual_form_frozen.md` (`134,354` B, `d691fa37875ca4b2027fb0195a6f7dec8e625c48625ff0a8385c95e436f0a9fc`) | `2026-12-04T13:48:59-05:00` |

- **Observation-Release Barrier Verification Receipt:** Saved externally in `observation_barrier_verification.json` at **`2026-12-04T13:50:08-05:00`**, cryptographically confirming all 6 independent files existed on disk with matching byte counts and SHA-256 hashes before Integrator read `SP1`–`SP4`. Integrator intentionally deferred reading `CR_stageA_blind_frozen.md` until after Stage B submission to maximize Stage B adversarial independence.

---

## 5. Principal Prospective Checkpoint Chain (`CKP00`–`CKP05`) & Boundary Tail Disclosures

| Checkpoint | Coverage Frontier | Bytes | SHA-256 | Honest Boundary Overlap Disclosure |
|---|---|---:|---|---|
| `CKP00` | Entering state (`00:00:00.000`) | 5,145 | `9ce8e29b3f7f7548aebc53935476d5c4f136b41a40e5e54baad693634f10ad19` | None (pre-viewing baseline). |
| `CKP01` | Movement 1 (`SEG01`–`SEG05`, `00:00:00–00:24:25.5`) | 6,763 | `a43bfe761ecb30f2a7ea54b5a23a46e712b80a3d38e1eb401919be6fc02c4a05` | `SEG05` fixed 300 s boundary (`00:24:25.5–00:25:00.1`) exposed ADV's dark-track ankle-taping start prior to `CKP01` freeze. |
| `CKP02` | Movement 2 (`SEG06`–`SEG10`, `00:25:00.1–00:49:13.5`) | 19,741 | `d6112f55fed51f3cc43322ab06fbcb9602ea82ec704683c6e8e2adb7d9040402` | `SEG10` tail (`00:49:13.5–00:50:00.1`) exposed summer camp bus/beach arrival prior to `CKP02` freeze. |
| `CKP03` | Movement 3 (`SEG11`–`SEG14`, `00:50:00.1–01:09:35.5`) | 17,908 | `84a2f3a5ab1ae169d103504e9b3ad338909e566210eb53c61e59a7c9a0c53615` | `SEG14` tail (`01:09:35.5–01:10:00.1`) exposed live TV studio opening prior to `CKP03` freeze. |
| `CKP04` | Movement 4 Pre-Race (`SEG15`–`SEG16`, `01:10:00.1–01:19:00.1`) | 11,068 | `726f81d586d8c2cb09eace38eacf89cf874e15143ac8e5f01c644d16fb9351f7` | `SEG16` tail (`01:19:00.1–01:20:00.1`) exposed Kyoto crowd/locker opening prior to `CKP04` freeze. |
| `CKP05` | Movement 4 Climax & Credits (`SEG17`–`SEG20`, `01:20:00.1–01:39:08.568`) | 13,509 | `7188fc275d49bcf4d1f2e2da933e78431a0f372ac3cbd05eb6bbf74b6234a299` | Complete film terminal boundary (`01:39:08.568`). |

---

## 6. Consolidated Japanese Text Witness & Hybrid-OCR Error Audit

| Film Clock | Hybrid OCR TSV Text (`segXX_ja_cues.tsv`) | Verified Primary Witness (Stream 2 PGS / Stream 1 Audio) | Verification Ref | Classification |
|---|---|---|---|---|
| `00:07:44.0` | `アヤバさん` (cues 146, 153) | **`アヤベさん`** | `sp1_pgs02` (`a3873626`) | Hybrid OCR error |
| `00:07:47.5` | `弥生賞は 目いっぱい走りました` (cue 147) | **`弥生賞は 目いっぱい走れました`** (potential past `れ`) | `cr_stageA_pgs01` (`29ce13ad`, `OBJ004`) | Hybrid OCR pragmatic corruption (`れ`->`り`) |
| `00:08:08.5` | `(チャイム)` only (cues 151–152) | `(チャイム)` + **`あっ みんなのノート / 職員室に持っていかなきゃ`** | `sp1_pgs01` (`4331af15`) | Dual-region PGS OCR omission |
| `00:13:27.5` | `末勝利戦` (cue 250) | **`未勝利戦`** | `sp1_pgs03` (`d8642486`) | Hybrid OCR error |
| `00:14:28.5` | `聞こえてくだろ？` (cue 269) | **`聞こえてくるだろ？`** | `sp1_pgs04` (`5f002f3e`) | Hybrid OCR dropped `る` |
| `00:20:07.0` | `委員長 行けよ！` (cue 356) | Native BD PGS **`委員長 行けよ！`** vs. Japanese Audio **`「委員長 いけるよーっ！」`** | `sp1_pgs06` (`9ea9375f`) | **Native BD PGS-vs-audio divergence** (NOT OCR) |
| `00:22:09.5` | `アドマイアバガ` (cue 392) | **`アドマイヤベガ`** | `sp1_pgs07` (`31b13c50`) | Hybrid OCR error |
| `00:40:48.0` | `室々の２番人気` (cue 674) | **`堂々の２番人気`** | `sp1_pgs09` (`87473746`) | Hybrid OCR error |
| `00:45:17.0` | `夕方からアドマイヤ！` (cues 742–743) | **`（実況）外からアドマイヤ！`** | `sp1_pgs10` / `p_pgs_derby_soto` (`ed511dd2`) | Hybrid OCR error (`外`->`夕方`) |
| `00:50:07.0` | `妙にかんでるせいで` (cue 803) | **`妙に力んでるせいで`** | `sp1_pgs11` / `p_pgs_beach_rikinde` (`6056c6e3`) | Hybrid OCR error (`力`->`か`) |
| `00:54:47.5` | `うえっ!? ふがいあったよ！` (cue 885) | **`うえっ!? ふがいあったよ！`** (identical in PGS & audio) | `sp1_pgs12` (`a5dd8d8c`) | **Intentional character malapropism** (NOT OCR) |
| `00:58:18.5` | `ティエムオペラオー` (recurring across 10 segments) | **`テイエムオペラオー`** (large `イ`) | `sp1_pgs13/22/23` (`57ae252c`) | Systematic katakana OCR error |
| `01:06:54.5` | `こんなほど脚が痛むのか` (cue 1094) | **`これほど脚が痛むのか`** | `sp1_pgs14` (`cd6daab3`) | Hybrid OCR error |
| `01:23:41.5` | `牙を確かめている` (cue 1364) | **`外を確かめている`** | `sp1_pgs18` / `p_pgs_kikuka_soto` (`e4a2e3f5`) | Hybrid OCR error (`外`->`牙`) |
| `01:23:49.5` | `各クマ娘` (cue 1367) | **`各ウマ娘`** | `sp1_pgs19` (`e4a9fddf`) | Hybrid OCR error (`ウ`->`ク`) |
| `01:24:56.5` | `動きが取れない` (cue 1392) | **`身動きが取れない`** | `sp1_pgs22` (`be7a912c`) | Hybrid OCR dropped `身` |
| `01:28:38.5` | `迫りすがる！` (cue 1454) | **`追いすがる！`** | `sp1_pgs23` (`3e025b03`) | Hybrid OCR error (`追`->`迫`) |
| `01:28:57.5` | `頂点への道を！` (cue 1459) | **`頂点への道を！`** (disambiguates shouted `-o`/`-yo` glide) | `sp1_pgs24` (`24395097`) | Vocal-glide confirmation |
| `01:31:20.4` | `（テイエムオペラオー） / フフッ… 今日のウマスタは` (cue 1500) | Vertical right **`（テイエムオペラオー）ハーッハハハハ…`** + bottom **`フフッ… 今日のウマスタは`** (**Curren Chan**) | `cr_stageA_pgs05` (`e8ed6059`, `OBJ004`) | **Dual-region PGS speaker-tag splicing** (OCR grafted TMO's tag onto Curren!) |
| `01:33:54.0` | `♪ 煌めく思い 胸あるから` (cue 1528) | Native BD PGS **`♪ 煌めく思い 胸あるから`** vs. sung audio **`胸にあるから`** | `cr_stageB_pgs02` (`9e2612d0`, `OBJ004`) | **Native BD PGS-vs-audio divergence #2** (NOT OCR; PGS omits `に`) |
| `01:34:08.5` | `♪ 諦めないノート` (cue 1536) | **`♪ 諦めないハート`** | `sp1_pgs25` / `p_pgs_live_heart` (`67de2439`) | Hybrid OCR error (`ハー`->`ノー`) |

*(Plus audio-verified minor OCR artifacts logged in `SP1` Sec 4.1: `ぎこちななくなってる`, `取り戻さないな`, `勝つた`, `走れなかつた`, `アドマイヤカガ`/`ヤバガ`, and ED `うまぴょい伝説` sokuon/kana glitches.)*

---

## 7. Evidence-Channel Coverage Matrix & Unresolved Verification Queue

| Queue ID | Priority | Channel / Responsibility | Actual Coverage Achieved | Remaining Gap / Next Verification Condition |
|---|---|---|---|---|
| `RTTT-BD-GM-Q0001` | `OPTIONAL` | **Continuous AV (`1.0 fps` video + continuous audio)** | **`COMPLETE_FOR_DECLARED_SCOPE`** (`20/20` segments across all 6 participants: Principal, `SP1`–`SP4`, `CR`) | Ultra-rapid sakuga & flash cuts (`00:03:33–52`, `00:45:48–57`, `01:25:08–19`, `01:29:00–10`) and Winning Live 3DCG/2D dance handoffs (`01:32:53–01:34:47`) were not stripped past `1.0 fps`; no sub-second frame timing claims asserted there. |
| `RTTT-BD-GM-Q0002` | `REQUIRED_LIMIT_PRESERVED` | **Native 1080p Dense Visual Strips (`4–8 fps`)** | **`COMPLETE_FOR_DECLARED_SCOPE`** (`50` verified strips: Principal `8`, `SP2` `11`, `SP4` `17`, `CR` `14` incl. 7 zero-shift `5.0 s` ambush strips) | Kikuka Sho background result board (`01:30:32–01:30:37`) is top-cropped above `I`/`II` with illegible blue rank discs (`IV: 2`/`V: 10` = wire-aligned ordinal inference) and heavy bokeh on `III` (`3`/`9`), `クビ`, `3.07.6` (`6` grazed by chin), `芝 良`; Kikuka jumbotron odds (`01:21:44`) and TMO's 2nd-win black bib (`00:13:59`, `2`/`12`-like blur) remain `UNVERIFIED`. |
| `RTTT-BD-GM-Q0003` | `OPTIONAL` | **Primary Japanese Text Witness (Stream 2 PGS + Audio + TSV)** | **`COMPLETE_FOR_DECLARED_SCOPE`** (`1,664` cues + `41` native PGS bitmap renders: `SP1` `25`, `CR` `10`, Principal `5`, `SP4` `1`) | Two verified native BD PGS-vs-audio divergences (`00:20:07.0` `行けよ！` vs. `いけるよーっ！`; `01:33:54.0` `胸あるから` vs. `胸にあるから`) preserved without smoothing. |
| `RTTT-BD-GM-Q0004` | `OPTIONAL` | **Lossless Audio Signal Measurements (Stream 1 FLAC `0:a:0`)** | **`COMPLETE_FOR_DECLARED_SCOPE`** (`32` lossless FLAC windows: `SP3` `24`, Principal `4`, `CR` `4`) | Crossfading BGM pairs (`M11`/`12`, `M28`/`29`, `M30`/`31`, `M48`/`49`, `M55`/`56`) carry `~0.5 s` boundary tolerance; onscreen credits omit standalone BGM composer and twin-sister VA lines (`UNVERIFIED_UNCREDITED`). |
| `RTTT-BD-GM-Q0005` | `OUT_OF_SCOPE_DEFERRED` | **Historical 1999 JRA Records & 2023 ONA Edition Comparison** | `DEFERRED_CONTEXT` (`0` external records admitted) | Deferred to separately authorized optional work (`RTTT-HYP0018`, `RTTT-HYP0020`). |
