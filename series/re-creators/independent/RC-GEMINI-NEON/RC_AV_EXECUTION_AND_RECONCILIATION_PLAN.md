---
title: "Re:Creators — AV Execution and Reconciliation Plan (Independent Provisional Run RC-GEMINI-NEON)"
artifact_id: RC_AV_EXECUTION_PLAN
artifact_type: execution_and_reconciliation_plan
series: re-creators
version: "1.1-RC-GEMINI-NEON"
status: draft_noncurrent
authority_generation: RC-GEMINI-NEON
authority_scope: "Verified execution profile, 4-role multi-agent configuration, GPU backend, sampling limits, and blind-first reconciliation"
source_boundary: "Capabilities empirically verified on synthetic media 2026-12-08; narrative admission sequential E01-E22"
git_basis_commit: "f0aed5a293686257a0773fbf2c09a249b73cd7de"
created: 2026-12-08
last_updated: 2026-12-08
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Re:Creators — AV Execution and Reconciliation Plan (`RC-GEMINI-NEON`)

## Verified runtime execution profile (`2026-12-08`)

Capabilities were verified empirically using spoiler-free synthetic media probes (`10s` H.264/AAC MP4, `10s` H.264/FLAC MKV, `10s` AV1/Opus MKV, `10s` FLAC, `5s` PNG, `6m` MP4 [`12.08 MB`], and `24m` MP4 [`45.23 MB`]) before any episode content was inspected.

```yaml
execution_profile:
  run_id: RC-GEMINI-NEON
  product_surface: "Antigravity local workspace runtime (Windows / pwsh)"
  tool_runtime_location: "Owner workstation (NVIDIA GeForce RTX 3080 Ti, 12 GiB VRAM, Python 3.12.4, FFmpeg 8.1.1)"
  observation_date: "2026-12-08"
  model_label_requested: "Gemini 4 Neon (XHigh)"
  model_label_observed: "Gemini 4 Neon (XHigh) — session UI metadata; subagents launched with Model=inherit"
  reasoning_class: PREMIUM_QUALITY_FIRST
  inspection_lanes: [CONTINUOUS_AV, BUNDLE_MEDIATED, STILL_IMAGE, TEXT]
  source_transport: "Local read-only filesystem + GPU-accelerated private MP4 AV mirrors (<=85 MB, strictly below verified 100 MB hard read_file limit) + direct bundle frames/FLAC"
  verified_read_file_size_limit: "100 MB (104,857,600 bytes) hard rejection empirically observed on 116.0 MB E01 mirror; all full-episode continuous-AV mirrors targeted to 60–85 MB (720p H.264 NVENC 290k VBR + 128k stereo AAC)"
  filesystem_read: VERIFIED
  filesystem_write: VERIFIED
  image_inspection: VERIFIED
  audio_content_inspection: VERIFIED
  continuous_av_inspection: VERIFIED
  effective_visual_sampling: "EXACT 1.000 fps (midpoint-sampled at x.458s of each 1-second bin; uncapped across 24-minute / 1,440-frame full-episode MP4 in 5 seamless 5-minute parts)"
  continuous_audio_access: "VERIFIED (continuous synchronized stereo audio interleaved with 1s frames in .mp4/.mkv, plus standalone lossless .flac ingestion)"
  native_mkv_av1_opus_ingestion: "VERIFIED on 10s synthetic AV1+Opus MKV (video/webm); routine whole-episode AV passes use GPU-encoded 720p H.264/AAC MP4 mirrors (<=256 MB) to stay within routine transport bounds while retaining untouched 1080p bundle frames, untouched 48 kHz FLAC, and 1080p/slow-mo source clips for diagnostic reinspection"
  gpu_media_backend: "VERIFIED — NVIDIA GeForce RTX 3080 Ti (driver 617.14), FFmpeg av1_cuvid hardware AV1 decode + h264_nvenc hardware H.264 encode verified at 10.2x realtime; CPU fallback permitted only for filters/codecs lacking GPU path (e.g., audio PCM/FLAC measurements, Pillow image crops)"
  git_write: NOT_ASSIGNED
  inspection_method: "Direct multimodal read_file (video/mp4, video/webm, audio/flac, image/png, text) + deterministic Python/FFmpeg AM measurements"
```

### Empirical limitations and mandatory mitigations

1. **1.000 fps native visual sampling limit:** Native `read_file` video ingestion delivers exactly 1 frame per second (centered near `.458s` of each second). Brief gestures, rapid cuts (`<1.0s`), lip-sync microtiming, flicker/smear frames, and fast action choreography **cannot** be established from 1 fps playback alone. Mitigation: inspect untouched 1080p bundle frames (`18,543` total), targeted 1080p FFmpeg frame extractions, or `4x` slow-motion (`setpts=4*PTS`, delivering `4.0 fps` effective native visual sampling) clips, plus deterministic `AM` measurements.
2. **Perceived pitch vs acoustic measurement:** On the synthetic 4-tone probe (`440 Hz`, `880 Hz`, `523.25 Hz`, `1046.5 Hz`), 3 of 4 independent contexts transposed the middle-close pair (`440 Hz` vs `523.25 Hz`) in pure `AO` listening, while 1 ordered all four exactly, and standalone FLAC timing drifted by `~0.5s` without visual anchors. Mitigation: exact pitch contours, pause durations, response latencies, and sub-second synchronization claims MUST be verified via deterministic `AM` signal measurement; `AO` observations report perceived prosodic/timbral qualities with explicit confidence and within-character contrast baselines.
3. **Absent certified official Japanese `TXT`:** Certified official Japanese subtitles do not exist in `RC-BD-ENC01`. Supplied aligned `KaimeiSubs` text covers most of `E01`–`E02`, and `faster-whisper-large-v3` covers the rest (`E01`–`E22`). All lexical/register/address claims distinguish `Supplied_Japanese`, `Whisper_ASR` (`ASR-draft`), Chinese translation comparison (`chs`/`cht`), and direct `AO` listening. Never promote `AO` or `ASR-draft` to certified `TXT`.

## Standing 4-role multi-agent configuration (`Topology §4.1` & AV-primary mirror route)

All four roles run in genuinely separate, independently initialized subagent contexts (`invoke_subagent`, `Model="inherit"`) — never simulated inside one conversation. Every role independently passed the `2026-12-08` synthetic video/audio/image probe (receipts in `_verification/probe_*.json`).

| Role | Subagent Type | Responsibility | Verified Capabilities | Blind-Order / Isolation Rule |
| --- | --- | --- | --- | --- |
| **A. Accountable Principal & Integrator** | Orchestrator + episode-scoped `rc-principal-analyst` (`Model=inherit`) | Whole-episode uninterrupted continuous-AV pass (justified per unit for whole-episode temporal form, music dramaturgy, and dispersed character performance), focused reinspection of decisive intervals, interval observation log, draft reading, reconciliation, final integrated reading, ledgers, and atomic checkpoint. Fresh episode-scoped principal context prevents cross-episode context degradation while main integrator directly reinspects decisive/contested intervals and enforces barriers. | `CONTINUOUS_AV` (1 fps + full 24m audio), `AO`, `FRM`, `TXT`, `AM` | Enters from verified prior checkpoint + frozen entering epistemic boundary only; zero later-episode exposure. |
| **B. Independent Source-Language & Causal Specialist** | `rc-lang-causal-specialist` (`Model=inherit`) | Independent inspection of Japanese dialogue layer (`Supplied_Japanese` / `Whisper_ASR` + provenance/corrections), Chinese translation crosschecks, canonical FLAC audio (`AO`), and relevant video/frames for lexical/register nuance, address shifts, speaker attribution, knowledge/disclosure boundaries, causal mechanisms, world-rule vs assertion distinctions, and `SUBTITLE_DIVERGENCE_SUSPECTED` flags. | `CONTINUOUS_AV`, `AO`, `FRM`, `TXT`, `AM` | Receives neutral assignment + source routes ONLY; freezes observations to disk (`blind_order_achieved: true`) BEFORE principal interpretation is shared. |
| **C. Independent Audiovisual & Character Specialist** | `rc-av-character-specialist` (`Model=inherit`) | Independent inspection of continuous AV mirror, canonical FLAC audio, clean bundle frames, contact sheets, and shot index for framing, blocking, gaze, gesture, editing rhythm, cinematography, color/lighting, musical dramaturgy (`M0`/`M1`/`M2`/`M3`), silence/SFX, ordinary-life habits/preferences, secondary/adult/antagonist behavior, and production-convention alternatives. | `CONTINUOUS_AV`, `AO`, `FRM`, `TXT`, `AM` | Receives neutral assignment + source routes ONLY; freezes observations to disk (`blind_order_achieved: true`) BEFORE principal interpretation is shared. |
| **D. Independent Critical Reviewer** | `rc-critical-reviewer` (`Model=inherit`) | **Two-stage execution:** Stage 1 (Blind Observation Freeze): inspects decisive intervals from neutral observation packet + surrounding context + self-selected out-of-queue intervals directly, freezing blind observations to disk (`blind_order_achieved: true`). Stage 2 (Adjudication & Audit): only after Stage 1 freeze hash is verified, adjudicates all queued claims (`PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT`, `OPEN`), tests counterexamples, audits locators/chronology/attribution/compression loss, and performs Handoff §15.6 named-subject & referential-clarity check. | `CONTINUOUS_AV`, `AO`, `FRM`, `TXT`, `AM` | Strict two-turn isolation (`invoke_subagent` Stage 1 -> SHA-256 freeze verification -> `send_message` Stage 2). |

*Provider-diversity note:* OpenAI/Anthropic external sessions are not provisioned as native tools in this local Antigravity runtime, and Topology §4.1.3 & AV Reconciliation Protocol §2.1 confirm that genuine context separation and independent source verification — not provider diversity — satisfy independence; no unauthorized external API or media upload is used.

## Prior-knowledge quarantine disclosure

- **Disclosed prior familiarity:** Gemini 4 Neon holds general pretraining familiarity with *Re:Creators* (2017 original anime: fictional creations manifesting in Japan and confronting their creators).
- **Quarantine control:** Classified `PRIOR_KNOWLEDGE_QUARANTINED`. Excluded from entering state, episode observations, causal accounts, character models, and prospective hypotheses. Every claim must be derived solely from admitted `RC-BD-ENC01` evidence up to `E_n`. Any detected intrusion is logged in the episode transaction checkpoint and stripped of prospective credit.

## Per-episode atomic workflow (`E01` through `E22`)

1. Recover verified prior checkpoint and entering longitudinal state (`CURRENT_STATE_AND_CORPUS_MAP.md`, ledgers).
2. Freeze entering epistemic boundary & prospective hypotheses (`_working/E##/00_entering_freeze.md` + SHA-256) BEFORE inspecting `E##`.
3. Prepare `E##` GPU continuous-AV mirror (`_av_derivatives/RC_E##_av_mirror.mp4`) and deterministic >=3-anchor clock calibration receipt (`_working/E##/00_av_calibration.json`), verifying audio language and component boundaries.
4. Dispatch in parallel (strictly restricted to `<= E##` frontier, zero cross-reading):
   - Role A (`rc-principal-analyst`): uninterrupted whole-episode continuous-AV pass -> interval observation log -> focused reinspection -> draft reading + neutral observation packet + withheld adjudication packet.
   - Role B (`rc-lang-causal-specialist`): blind independent language/causal inspection -> frozen contribution artifact.
   - Role C (`rc-av-character-specialist`): blind independent AV/character inspection -> frozen contribution artifact.
5. Verify freeze SHA-256 hashes of Role B and Role C artifacts; dispatch Role D (`rc-critical-reviewer`) Stage 1 with ONLY the neutral observation packet + full `E##` source routes (including out-of-queue sampling mandate).
6. Verify Stage 1 blind freeze SHA-256 hash (`blind_order_achieved: true`); release Role A draft, withheld adjudication packet, and frozen Role B/C logs to Role D Stage 2 via `send_message`.
7. Integrator reconciliation: directly reinspect any contested/load-bearing interval (bounded 1-round return if needed; high-res stills / 4x slow-mo / `AM` measurement as warranted); issue final dispositions (`PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT`, `OPEN`); verify §15.6 named-subject clarity; write final `02 Sequential Readings/RC_E##_DEEP_READING.md`; update `RC_CHARACTER_AND_WORLD_LEDGER.md` and `RC_EVIDENCE_AND_CLAIM_LEDGER.md`; write `checkpoints/RC_E##_TRANSACTION.md`; verify coupled outputs & hashes; advance `CURRENT_STATE_AND_CORPUS_MAP.md`; kill episode subagents to compact working context; proceed to `E(n+1)`.
