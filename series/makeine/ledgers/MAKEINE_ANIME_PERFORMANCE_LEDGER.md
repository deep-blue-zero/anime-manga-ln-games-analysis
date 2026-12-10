---
title: "Makeine — Anime performance, audiovisual form, and musical dramaturgy"
artifact_id: MAKEINE_ANIME_PERFORMANCE_LEDGER
artifact_type: anime_performance_ledger
series: makeine
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-ANIME-S01-RUN-01
run_id: MK-ANIME-S01-RUN-01
source_stream: ANIME
source_boundary: "PREPARE_ANIME_RUN INITIALIZED (0/12 episodes accepted); authorized finite boundary: Season 1 S01E01-S01E12 (12 episodes); novel baseline preserved separately; Official Anime Guide withheld until whole-run anime-native freeze; manga excluded"
canonical_home: series/makeine/ledgers/MAKEINE_ANIME_PERFORMANCE_LEDGER.md
created: 2026-12-09
last_updated: 2026-12-09
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# Makeine — Anime performance, audiovisual form, and musical dramaturgy

## Responsibility and present state

This cumulative ledger is the canonical anime-native home specified by [MAKEINE_SYNTHESIS_ARCHITECTURE.md](../framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md#4-responsibility-matrix-and-cumulative-homes) and [MAKEINE_ANALYTICAL_METHOD.md](../framework/MAKEINE_ANALYTICAL_METHOD.md#6-prepare-and-inspect-the-later-anime) for **performed Japanese voice, bodily/facial microacting, cinematography, blocking, editing rhythm, comedic timing, sound design, silence, and musical dramaturgy (including OP/ED form)** across the authorized anime corpus.

**Initialization state (2026-12-09):** Schema initialized during `PREPARE_ANIME_RUN` for authorized run `MK-ANIME-S01-RUN-01` (`S01E01`–`S01E12`, `continuous_sequential`). **Accepted anime performance records: `0` (`do_not_use_as_literary_evidence: true` until `S01E01` semantic acceptance).** This ledger transitions to `do_not_use_as_literary_evidence: false` upon committing the first accepted episode transaction (`S01E01`).

## Evidence-channel and clock discipline

Every record in this ledger preserves strict separation across verified evidence channels and analytical claims:

| Channel / Class | Scope and evidentiary boundary |
| :--- | :--- |
| `CAV` | Direct continuous audiovisual observation of synchronized single-audio Japanese video (`960x540` `H.264/AAC` GPU-derived continuous working copy, verified `1.0 fps` effective visual sampling rate + continuous `48 kHz` Japanese stereo audio). Claims shorter than `1.0 s` require `FRM` or `AM` corroboration. |
| `AO` | Direct auditory observation of Japanese voice delivery (prosody, pitch contour, tempo, breath, laughter, vocal strain/tremor, silence) and musical texture/ambience from synchronized continuous AV or PCM-verified `48 kHz` `16-bit` Japanese FLAC. Never identifies voice actors by ear; never substitutes listening transcription for `TXT`. |
| `FRM` | Direct still-image inspection of clean unoverlaid `1920x1080` bundle frames (`03_ai_analysis`) or contact sheets (overview only; fine details verified on full-resolution frames). |
| `TXT` | Primary-language Japanese AT-X broadcast closed-caption subtitles (`MK-WIT-AN-S01E<NN>-ATX-JA-SUB`, byte-identical to supplied originals) and directly read onscreen Japanese text/props (`FRM`/`CAV`). Embedded English Blu-ray subtitles are secondary cross-language reference only. |
| `AM` | Deterministic automated measurements (exact shot durations, cut counts/density, RMS energy, acoustic silence intervals, duration checksums) from the source witness or verified bundle indexes. |
| `HL` | Human listening or viewing observation (none claimed unless explicitly performed and recorded). |
| `INF` / `INT` | Source-supported analytical inference (`INF`) or contestable interpretation (`INT`), always explicitly distinguished from `OBSERVATION` (`CAV`/`AO`/`FRM`/`TXT`/`AM`) and paired with competing explanations (including production-convention alternatives such as held cels or limited animation). |

**Clock contract:** All timestamps cite the verified episode-bundle timeline (`HH:MM:SS.ss`), calibrated against the primary BD MKV source (`MK-WIT-AN-S01E<NN>-BD-JA`, `0.000 s` offset between video and Japanese audio across all 12 episodes; three-window Japanese subtitle onset alignment peaks `-0.1 s` to `+0.2 s`, `0.0 s` shift applied). Ordinary navigation tolerance (`±0.5 s`) never authorizes sub-second synchronization claims without `FRM`/`AM` corroboration.

**Epistemic separation:** This ledger captures **anime-native evidence only** (`source_stream: ANIME`). It must never import novel-only private interiority, novel character monograph conclusions, Official Anime Guide commentary, or adaptation-comparison judgments during `MK-ANIME-S01-RUN-01`.

## Performance-record schema

| Field | Required meaning |
| :--- | :--- |
| `ap_id` | Stable `MK-AP-0001` sequence; never renumbered |
| `unit` | Admitted anime episode (`S01E01`–`S01E12`) and dramatic movement / sequence |
| `interval_and_anchor` | Calibrated episode timestamp range, nearest Japanese cue (`C###`), and clean bundle frame filename (`FRM`) where applicable |
| `channels_and_sampling` | Actual channels inspected (`CAV [1.0 fps]`, `AO`, `FRM`, `TXT`, `AM`) plus re-view status (`RE-VIEWED` for load-bearing beats) |
| `domain` | `VOCAL_DELIVERY`, `FACIAL_BODILY_MICROACTING`, `CAMERA_BLOCKING`, `EDITING_TIMING`, `MUSIC_DRAMATURGY` (`M0`/`M1`/`M2`/`M3`), `SOUND_SILENCE`, or `OP_ED_PARATEXT` |
| `observation_and_contrast` | Descriptive audiovisual observation anchored to within-character / within-episode contrast baselines (separating observable form from inner-state inference) |
| `analytical_significance_and_alternatives` | Bounded `INF`/`INT` significance, competing explanations (including comedic/situational and production-convention alternatives), and linked `MK-EV` / `MK-CL` IDs |

## Episode Coverage & Escalation Summary (`MK-ANIME-S01-RUN-01`)

| Episode | Escalation State | Continuous AV Object (`SHA-256[:12]`) | Clock Offset / Calibration | Effective Visual Sampling | Independent AV Specialist Context | Critical Reviewer Context | Records Added | Acceptance Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `S01E01`–`S01E12` | `VIDEO_FULL_EPISODE_ESCALATION` (planned for whole-episode audiovisual structure inquiry) | Pending per-unit execution | `0.000 s` (verified at preparation) | `1.0 fps` continuous AV + full-res `FRM` + `AM` | Pending | Pending | `0` | `PENDING_EXECUTION` |

## Anime Performance & Audiovisual Form Records (`MK-AP-0001`+)

*(No episode records admitted prior to `S01E01` acceptance.)*

## Recurring Vocal Baselines, Musical Motifs & OP/ED Tracking (`ANIME` — Longitudinal)

*(Populated sequentially as verified motifs, vocal baselines, and OP/ED variations are established across `S01E01`–`S01E12`.)*
