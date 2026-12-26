---
title: "Sayonara Lara AV Audit — Capability Verification, Source Inventory, and Clock Calibration Receipt"
artifact_id: SYL_AV_GEMINI_NEON_CAPABILITY_RECEIPT
artifact_type: capability_and_calibration_receipt
series: Sayonara Lara
status: draft_noncurrent
verified_on: "2026-12-14 America/New_York"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Capability Verification, Source Inventory, and Clock Calibration Receipt

## 1. Local Hardware & GPU Media Processing Backend

- **GPU:** NVIDIA GeForce RTX 3080 Ti (`12288 MiB` VRAM, driver `617.14`)
- **FFmpeg / FFprobe:** `ffmpeg 8.1.1-essentials_build` with verified `cuda` hwaccel (NVDEC) and `h264_nvenc`, `hevc_nvenc`, `av1_nvenc` hardware encoders.
- **Verified GPU Processing Pipeline:** Every video decode uses `-hwaccel cuda` before `-i`; working episode segments encode via `h264_nvenc -preset p4 -cq 26 -vf scale=1280:-2` paired with stereo `aac 160k` at source `44100 Hz` sample rate (`-movflags +faststart`). No silent CPU fallback occurred. Any future CPU fallback (e.g., lossless audio extraction from FLAC or Python deterministic measurement) is explicitly logged.

## 2. Empirical Capability Verification (`read_file` Multimodal Inspection Route)

```yaml
execution_profile:
  product_surface: Antigravity desktop/runtime
  tool_runtime_location: owner-controlled local Windows workstation
  observation_date: "2026-12-14"
  model_label_observed: "Gemini 4 Neon (XHigh)"
  inspection_lanes: [CONTINUOUS_AV, BUNDLE_MEDIATED, STILL_IMAGE, TEXT]
  source_transport: VERIFIED_LOCAL_READ_ONLY
  filesystem_read: VERIFIED
  filesystem_write: VERIFIED
  image_inspection: VERIFIED
  audio_decode_and_metadata: VERIFIED (ffprobe/ffmpeg 8.1.1)
  audio_content_inspection: VERIFIED (native audio/wav via read_file)
  continuous_av_inspection: VERIFIED (native video/mp4 with synchronized audio via read_file)
  effective_visual_sampling_rate: "1.0 fps (runtime exposes exact 1-second frame timestamps 00:00, 00:01, ... synchronized with continuous full-rate stereo audio)"
  verified_segment_transport_scale: "Up to 6m10s / ~53.6 MB 720p H.264/AAC MP4 (automatically chunked by runtime into 5-minute parts with full audio and 1.0 fps frames)"
  gpu_media_backend: "NVIDIA RTX 3080 Ti — NVDEC (-hwaccel cuda) + NVENC (h264_nvenc)"
  git_write: NOT_ASSIGNED (repository read-only; no mutations or pushes)
```

### 2.1 Principal Analyst Capability Probes (E01 Contrasting Clips)

| Probe File | Source Window (E01) | Media Type & Size | Tested Capability | Verified Empirical Result |
|---|---|---|---|---|
| `probe_02_low_speech_opening.mp4` | `00:00:00`–`00:00:26` (26 s) | `video/mp4` (2.57 MB) | Low-speech / no-hallucination check, environmental SFX, abrupt silence, music onset, Cue 1 timing | Correctly identified silent studio card (`00:00`–`00:03`), rising motorboat/water engine SFX over trophy/photo (`00:04`–`00:11`) with zero hallucinated dialogue, sharp audio cut to title card (`00:12`), crystalline star chime (`00:14`–`00:15`), harp/celesta underscore (`00:16`–`00:25`), and Cue 1 「ほんと？」 landing at `00:18`–`00:19` (aligned `18.57s`). |
| `probe_01_grace_reveal.mp4` | `00:02:40`–`00:03:36` (56 s) | `video/mp4` (13.0 MB) | Mid-sentence vocal morph, speaker changes, nonverbal SFX/laughter, sound-image L-cut | Directly perceived aged wet-nurse voice transforming mid-sentence (`00:08`–`00:13`) into Grace's resonant contralto (`00:14`–`00:15`), rapid attendant gasp + Rowan baritone exchange (`00:16`–`00:18`), sea-snake hissing (`00:31`–`00:37`), spear thrusts (`00:44`–`00:46`), and Grace's echoing laughter bridging across the `00:52`→`00:53` hard cut into the sunlit reef. |
| `probe_03_lara_luna_exchange.mp4` | `00:05:22`–`00:06:10` (48 s) | `video/mp4` (6.50 MB) | Subtle conversational prosody, breath/pauses, facial performance, dissolve + music-only passage | Directly perceived Luna's teasing wink vs pragmatic tonal shift (`00:07`–`00:10`, `00:25`–`00:29`), Lara's audible breath + brightening earnestness (`00:12`–`00:19`), soft self-conscious 「ばかかなあ……」 (`00:23`–`00:24`), eye-to-grotto dissolve with solo piano/strings (`00:31`–`00:41`), and quiet bruised murmur 「大バカ……だって……」 (`00:42`–`00:45`). |
| `probe_04_audio_only.wav` | `00:02:44`–`00:03:06` (22 s) | `audio/wav` (3.88 MB, from lossless FLAC) | Pure `audio_content_inspection` without visuals | Direct lossless stereo audio perceived cleanly (`禁じられている` through Grace reveal and Rowan's response). |
| `probe_05_seg_6min_720p.mp4` | `00:00:00`–`00:06:00` (360 s) | `video/mp4` (53.6 MB) | Full-segment transport capacity for 4-segment episode coverage | Loaded completely across `part_0` (`00:00`–`04:59`) and `part_1` (`05:00`–`05:59`) with intact 1.0 fps frames and continuous stereo audio. |

### 2.2 Independent Subagent Capability Probe

- **Subagent:** `av-specialist-language` (isolated conversation `2591e7fb-e6b5-4855-a9a1-8bff15d6fe67`, `Model: "inherit"`)
- **Files inspected directly via `read_file`:** `probe_01_grace_reveal.mp4` and `probe_04_audio_only.wav`
- **Verified result:** Independently confirmed native `CONTINUOUS_AV` at **1.0 fps** (`00:00`–`00:55`) with continuous audio AND direct `audio/wav` perception, accurately reporting the mid-sentence vocal morph, sea-snake hissing, guard cries under reverberant laughter, and the `00:52`→`00:53` L-cut audio bridge while flagging 1.0 fps temporal-resolution limits.
- **Per-episode enforcement:** Every per-episode specialist and critical reviewer will still independently verify and report its own AV perception receipt on that episode's assigned media.

### 2.3 Binding Temporal-Resolution & Measurement Policy

Because `CONTINUOUS_AV` via `read_file` samples visuals at **1.0 fps** while providing continuous audio:
- Claims about scene structure, blocking, gesture trajectories lasting >1 s, sustained facial expression shifts, music entrances/exits, vocal timbre/prosody, and sound bridges are directly supported (`CAV`/`AO`).
- **Sub-second visual events, rapid choreography, brief facial flickers (<1 s), lip-sync verification, or cut-to-beat synchronization** MUST NOT be asserted solely from 1.0 fps video. Whenever such a moment is load-bearing or contested, we escalate to GPU-extracted high-fps frame strips (e.g., 6–12 fps or native 23.976 fps stills inspected via `read_file`) and/or deterministic FFmpeg/Python acoustic measurements (`AM`).

## 3. Source Media Reconnaissance & `SYL-D0003` Untouched ABEMA Witness Audit

Full machine-verified JSON inventory: `00_Governance_and_Capability/source_inventory_verified.json`.

- **Source MKVs (`source_media/`):** All 12 episodes (`E01`–`E12`) present as read-only 1080p SubsPlease MKVs (`H.264 1920x1080 @ 24000/1001 fps`, `AAC 44100 Hz stereo`, 1 embedded English ASS track), matching all 12 CRC tags in canonical `SYL_SOURCE_REGISTER.md`.
- **Canonical Lock Verification:** 60/60 SHA-256 locks verified **100% byte-identical** to `SYL_SOURCE_REGISTER.md` (12 bundle ZIPs, 12 stereo FLACs, 12 aligned JP ASS, 12 `dialogue_index.csv`, 12 `manifest.csv`).
- **Untouched ABEMA Japanese Closed-Caption Recovery (`SYL-D0003` cryptographic & textual audit):** All 12 untouched ABEMA `.srt` files were recovered in `japanese_subtitles/` and hashed. Automated full-corpus comparison established:
  - **Cue count match:** 12/12 episodes exact match (total 4,095 Japanese cues across E01–E12).
  - **Japanese text identity (`untouched ABEMA .srt` vs `epXX.ja.aligned.srt` vs `epXX.ja.aligned.ass` vs bundle `selected_subtitles.ass`):** **0 wording diffs across all 12 episodes** (`diffs=0`, `bundle_ass_byte_eq=True` for E01–E12).
  - **Exact transformation verified:** Alignment applied ONLY a per-episode constant timing offset (`-0.118 s` to `-0.287 s`), preserving 100% of untouched ABEMA Japanese characters. Note: this resolves derivative-history provenance for `SYL-D0003`, while any discrepancy between ABEMA captions and **audible Japanese speech** is still audited episode-by-episode and logged as `SUBTITLE_DIVERGENCE_SUSPECTED`.

| Ep | Source MKV CRC Tag | MKV SHA-256 (prefix) | MKV Dur (s) | FLAC Dur (s) | Untouched ABEMA SRT SHA-256 (prefix) | Cues | ABEMA→MKV Offset (s) | Onset MAD (s) | Reg. Locks | Text Diffs |
|---:|---|---|---:|---:|---|---:|---:|---:|---|---:|
| E01 | `B35CE9B2` | `f4bc51d0e46b` | 1439.985 | 1439.985 | See JSON | 323 | -0.153 | 0.0180 | 5/5 MATCH | 0 |
| E02 | `6BA90D3E` | `6308fb116cb1` | 1440.125 | 1440.125 | See JSON | 327 | -0.174 | 0.0190 | 5/5 MATCH | 0 |
| E03 | `BDA70D82` | `550619acdee2` | 1440.078 | 1440.078 | See JSON | 399 | -0.219 | 0.0185 | 5/5 MATCH | 0 |
| E04 | `FC189C9E` | `5b1fa5957ebc` | 1440.078 | 1440.078 | See JSON | 416 | -0.174 | 0.0170 | 5/5 MATCH | 0 |
| E05 | `AAA4ECFF` | `b71238b70c92` | 1440.032 | 1440.032 | See JSON | 338 | -0.118 | 0.0180 | 5/5 MATCH | 0 |
| E06 | `48A6E3AB` | `8d86a4b8ed31` | 1440.032 | 1440.032 | See JSON | 279 | -0.123 | 0.0170 | 5/5 MATCH | 0 |
| E07 | `584CBF7E` | `6ea96fb0a56a` | 1440.250 | 1440.125 | See JSON | 323 | -0.287 | 0.0190 | 5/5 MATCH | 0 |
| E08 | `B6C8BA30` | `85f9a8dcb0c7` | 1440.125 | 1440.125 | See JSON | 336 | -0.121 | 0.0170 | 5/5 MATCH | 0 |
| E09 | `32419239` | `908660bd817f` | 1440.250 | 1440.078 | See JSON | 320 | -0.125 | 0.0175 | 5/5 MATCH | 0 |
| E10 | `4D5D30D1` | `6a8ac4b059a5` | 1440.125 | 1440.125 | See JSON | 341 | -0.139 | 0.0175 | 5/5 MATCH | 0 |
| E11 | `D783C7EA` | `0a73016906b2` | 1440.250 | 1440.125 | See JSON | 330 | -0.123 | 0.0140 | 5/5 MATCH | 0 |
| E12 | `47938DD3` | `1826d544f556` | 1440.125 | 1440.125 | See JSON | 376 | -0.137 | 0.0165 | 5/5 MATCH | 0 |

## 4. Clock Calibration Convention

Full baseline data: `00_Governance_and_Capability/timestamp_calibration_baseline.json`.
- **Citation clock:** Source MKV & bundle aligned timeline (`0.000s` origin). All 12 MKVs have `format.start_time = 0.0s`, `video.start_time = 0.0s`, `audio.start_time = 0.0s` (`mkv_to_bundle_clock_offset_s = 0.0s`).
- **4-segment episode mapping formula:**
  - `seg1_00m00s_06m10s.mp4`: `source_time = 0 + clip_time` (`00:00`–`06:10`)
  - `seg2_06m00s_12m10s.mp4`: `source_time = 360 + clip_time` (`06:00`–`12:10`)
  - `seg3_12m00s_18m10s.mp4`: `source_time = 720 + clip_time` (`12:00`–`18:10`)
  - `seg4_18m00s_24m01s.mp4`: `source_time = 1080 + clip_time` (`18:00`–`24:00`)
- **Per-episode live anchor verification:** During each episode audit, at least 3 distributed audiovisual anchors (beginning, middle, end) are directly checked in the actual viewed MP4 segments against the bundle's `dialogue_index.csv` and clean frames to confirm zero seek drift within the `±0.5 s` navigation tolerance (with subsecond claims escalated as required).
