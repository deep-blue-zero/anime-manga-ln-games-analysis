---
title: "Birdie Wing — BW-E01 Entering Freeze"
artifact_id: BW_E01_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E01
season_alias: S01E01
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E01"
source_boundary: "No episodes admitted (pre-BW-E01)"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E01 Entering Freeze

**Freeze status:** Frozen prior to any inspection of `BW-E01` frames, contact sheets, dialogue cues, subtitles, audio, or video.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `NONE` (project initialization opened in `CURRENT_STATE_AND_CORPUS_MAP.md` for `continuous_sequential` run `BW-E01`–`BW-E25`).
- **Admitted narrative state:** None. No episode content has been admitted. The only non-narrative framing present in `BW_ANALYTICAL_METHOD.md` is TV Tokyo's public series premise identifying Eve and Aoi Amawashi as golfers from different competitive worlds, with their motives, contrasts, and relationship explicitly left as open questions for admitted episodes.
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (Antigravity local workstation, observed setting `Gemini 4 Neon (XHigh)`). Zero exposure to the historical private `S01E01` review (`independent_s1e01_review_20261006`), zero exposure to `BW-E01` narrative content, and zero exposure to `BW-E02`–`BW-E25`.
- **Planned independent participants:** Fresh `bw_independent_specialist` and `bw_critical_reviewer` contexts (`Model: inherit`; subagent reasoning control unexposed), strictly isolated from historical E01 review and from any episode beyond `BW-E01`.

## 2. Pre-admission witness binding (`BW-E01-W01`)

Verified from `00_metadata/season_build/S01E01.{item,prepared,timing}.json`, bundle technical metadata (`analysis_stats.json`, `00_READ_THIS_FIRST.txt`), and `ffprobe` prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E01` / `S01E01` |
| Witness ID / source family | `BW-E01-W01` / IrizaRaws Blu-ray-derived encode (stream-copied softsubbed working MKV) |
| Duration / container size | `1431.055 s` (`00:23:51.055`) / `1,363,587,682` bytes |
| Video stream | Stream 0: H.264 `1920x1080`, `23.976 fps`; packet hash `SHA256=75ef21c451ec61ca4198adf9f3028618cfcf3476f26d5bfc32edeb63db1c3a06` |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo (source audio stream index `1`; commentary excluded); packet hash `SHA256=1af58d9e87e1fdd07ca4b453284b47b28b359b0a8332c8bc076d19a99efe62a5` |
| Subtitle provenance | Jimaku original Japanese SRT (entry `6978`, `322` cues); aligned ASS/SRT uses a single zero-offset segment (`source_start: 0`, `offset: 0.0 s`) verified across 5 distributed CUDA Whisper windows (`25s: +0.453s`, `210s: -0.038s`, `450s: -0.223s`, `930s: +0.088s`, `1180s: +0.220s`); sample-based timing check, not manual per-cue wording certification; inline speaker labels preserved where supplied |
| Bundle derivative (`BW-E01-B01`) | `605` kept clean `1920x1080` JPG frames (`825` pre-dedupe from cue onsets, midpoints, and 4 s grid; `220` removed by local 5 s dedupe; `shot_change_count: 0`; no burned subtitles), `31` contact sheets, `322`-row `dialogue_index` (no paired English), heuristic `scene_index` (`10` segments), stream-copied complete Japanese stereo FLAC |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:51.055` (`0.0 s` offset between video, complete FLAC audio, frames, and aligned Japanese subtitles) |

## 3. Entering state summary

- **Competitive state:** No matches, holes, scores, named techniques, or institutional access rules admitted yet.
- **Character and relationship state:** No characters, utterances, obligations, promises, or directed relationships admitted yet beyond the public premise names Eve and Aoi Amawashi.
- **Open knowledge questions:** Who controls access to golf in Eve's and Aoi's respective settings? What formats, wagers, rules, or restrictions govern play in `BW-E01`? How do Eve and Aoi first appear, what does each know about the other, and what audiovisual or linguistic patterns establish their contrasts?

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E01-FC-01` | `BW-E01` introduces Eve and Aoi Amawashi in contrasting competitive golf settings and depicts at least one concrete difference in rules, access, or stakes between their worlds. | Medium | Only one protagonist appears in `BW-E01`, or both occupy the same institutional competitive circuit without depicted contrast. |
| `BW-E01-FC-02` | `BW-E01` stages at least one consequential on-course shot or match turn whose format, stakes, and depicted outcome establish a protagonist's playable style or risk profile. | High | `BW-E01` contains no consequential golf play or omits any depicted shot outcome. |
| `BW-E01-FC-03` | Eve and Aoi either encounter each other directly by the close of `BW-E01` (creating an immediate competitive or interpersonal asymmetry) or are introduced via parallel tracks establishing why their paths will intersect. | Medium | Aoi does not appear in `BW-E01`, or Eve and Aoi already have an established prior relationship at the opening of `BW-E01`. |
| `BW-E01-FC-04` | Institutional gatekeepers, handlers, coaches, caddies, or patrons visibly mediate at least one player's entry, wager, resources, or obligations in `BW-E01`. | Medium | All golf play in `BW-E01` is purely informal and self-directed with no institutional, financial, or handler mediation. |
