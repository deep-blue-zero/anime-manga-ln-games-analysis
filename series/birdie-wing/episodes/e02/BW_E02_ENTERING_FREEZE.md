---
title: "Birdie Wing — BW-E02 Entering Freeze"
artifact_id: BW_E02_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E02
season_alias: S01E02
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E02"
source_boundary: "BW-E01 (S01E01) admitted"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E02 Entering Freeze

**Freeze status:** Frozen prior to any inspection of `BW-E02` frames, contact sheets, dialogue cues, subtitles, audio, or video.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E01` (`S01E01`) accepted and committed across [BW_E01_DEEP_READING.md](../e01/BW_E01_DEEP_READING.md), [BW_E01_CHECKPOINT.md](../e01/BW_E01_CHECKPOINT.md), and the three cumulative ledgers.
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (observed Antigravity session setting `Gemini 4 Neon (XHigh)`). Zero exposure to `BW-E02`–`BW-E25` narrative content, titles, subtitles, frames, or previews, and zero exposure to the excluded historical `S01E01` review.
- **Planned independent participants:** Freshly spawned `bw_independent_specialist` and `bw_critical_reviewer` contexts (`Model: inherit`; per-subagent reasoning control unexposed), scoped strictly to `BW-E01` committed context + `BW-E02` witness, with blind-first Stage 1 critical review and mandatory high-fps escalation for any sub-second physical contact or trajectory claims.

## 2. Pre-admission witness binding (`BW-E02-W01`)

Verified solely from `S01E02` technical preparation metadata, bundle technical stats, and `ffprobe` prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E02` / `S01E02` |
| Witness ID / source family | `BW-E02-W01` / IrizaRaws Blu-ray-derived encode (stream-copied softsubbed working MKV) |
| Duration / container size | `1421.090 s` (`00:23:41.090`) / `1,409,919,259` bytes |
| Video stream | Stream 0: H.264 `1920x1080`, `23.976 fps`; packet hash `SHA256=425d83908f3bd829ea6dfda62b1aaf3e1a5427899233fa4ba14b704dcf088489` |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo (source audio stream index `1`; commentary excluded); packet hash `SHA256=0b0385cc85f27ab2e3c016e1f57e09a75b7dfd8730b1e6dd564ed5d20f845987` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `6978`, `341` cues); piecewise alignment onto the Blu-ray main clock: `offset = 0.0 s` for `source_start < 165.632 s`, `offset = -10.0 s` for `source_start >= 165.632 s` (two stable speech-anchor offset groups across the BD opening/Part A chapter boundary), verified across 7 distributed CUDA Whisper sample windows (`25s: -0.089s`, `210s: -9.691s`, `450s: -9.994s`, `690s: -9.934s`, `930s: -9.753s`, `1180s: -9.802s`, `1325s: -9.790s`); sample-based timing check, not manual per-cue wording certification |
| Bundle derivative (`BW-E02-B01`) | `587` kept clean `1920x1080` JPG frames (`818` pre-dedupe; `231` removed by dedupe; `shot_change_count: 0`; no burned subtitles), `30` contact sheets, `341`-row `dialogue_index` (no paired English), heuristic `scene_index` (`2` segments), stream-copied complete Japanese stereo FLAC |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:41.090` (aligned Japanese subtitles and sampled frames mapped to locked MKV clock) |

## 3. Entering state summary (carried forward strictly from `BW-E01`)

- **Competitive state:** Eve (`イヴ`, 3 clubs: driver, `7`-iron, brass blade putter) and Aoi Amawashi (`天鷲 葵`, `48`-inch driver) agreed on the U15 Championship resort course to an unpaid ("zero-Euru") "life-or-death" golf duel (`BW-CT-004`) after Aoi's serene-smile `48`-inch drive visibly rolled past Eve's Hole 2 `Blue Bullet`. Eve swung between white tee markers declaring `虹色の弾丸` (`C0322`) as `BW-E01` cut mid-follow-through before any ball flight. Only one color shot (`直撃のブルー・バレット`) has been demonstrated; the U15 Women's World Golf Championship is two days away (`C0249`).
- **Access and obligations:** Eve won `2,000 Euru` from fixer Robert after Hélène Robert forfeited, preserving Lily Lipman's rare `1/60 PG` Gundam; Eve previously surrendered her `6,000 Euru` rail-yard haul to repel a corrupt police officer threatening Klein Clara over illegal squatting and unlicensed bar operation at `The White Hart` (`BW-AC-002`). Aoi is backed by Amawashi Group / Athena Golf (`天鷲世良`, Amane Shinjō).
- **Character and knowledge boundaries:**
  - Aoi knows Eve's appearance, 3-club kit, gambling demand, Hole 2 resting ball distance, and the aloud phrase `虹色の弾丸`, but does **not** know Eve's name (`イヴ`), `Blue Bullet`, underground epithet `レインボー・バレット`, squatter-bar poverty, or that Eve was the disguised golfer on the airplane broadcast.
  - Eve knows Aoi's name (`アオイ・アマワシ`), anti-gambling stance (`神聖なゴルフ`), and `48`-inch drive, but does **not** know Aoi's Amawashi/Athena Golf corporate backing or U15 Championship entry.
- **Carryover open questions:** Exact format/outcome of the Eve–Aoi match; unseen colors of `虹色の弾丸`; Leo Millafoden's identity/whereabouts and the `[lion crest] Arios` bag-to-ball connection; Hélène's status entering the U15 Championship; Eve's legal status, the children's parentage, and the spoken given-name reading of `天鷲世良`.

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E02-FC-01` | `BW-E02` depicts actual competitive golf play between Eve and Aoi (resolving at least one full hole or match turn) rather than cutting away before their match begins, and shows Aoi's golf extending beyond pure driving distance (e.g., approach, short game, putting, or course management). | High | Eve and Aoi are interrupted before completing any hole together, or Aoi hits no shots beyond a tee drive in `BW-E02`. |
| `BW-E02-FC-02` | Eve unveils at least one new named color variant of her `虹色の弾丸` (Rainbow Bullet) beyond `直撃のブルー・バレット`, or explicitly discloses a tactical/physical limit of `Blue Bullet` against Aoi. | Medium | Eve uses only `Blue Bullet` (or ordinary unnamed shots) throughout `BW-E02` with no new color variant or newly established tactical limit. |
| `BW-E02-FC-03` | At least one major knowledge asymmetry from `BW-E01` narrows in `BW-E02`—specifically, Aoi learns Eve's name (`イヴ`) or Eve learns Aoi's U15 Championship / institutional status—while Amane actively intervenes or investigates Eve as an unindexed threat. | High | Eve and Aoi finish `BW-E02` without exchanging Eve's name or Aoi's tournament status, and Amane takes no investigative or protective action regarding Eve. |
| `BW-E02-FC-04` | Off-course institutional or economic pressure (either Nafrece underground/fixer/police entanglement around Eve's household or U15 Championship / Amawashi oversight around Aoi) directly constrains or interrupts the Eve–Aoi rivalry in `BW-E02`. | Medium | `BW-E02` takes place entirely as an unconstrained on-course match with no off-course household, underground, fixer, police, or Amawashi/U15 pressure affecting either protagonist. |
