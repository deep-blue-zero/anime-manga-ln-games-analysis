---
title: "Birdie Wing — BW-E03 Entering Freeze"
artifact_id: BW_E03_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E03
season_alias: S01E03
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E03"
source_boundary: "BW-E01–BW-E02 (S01E01–S01E02) admitted"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E03 Entering Freeze

**Freeze status:** Frozen prior to any inspection of `BW-E03` frames, contact sheets, dialogue cues, subtitles, audio, or video.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E02` (`S01E02`) accepted and committed (`7b0f1edf8`) across [BW_E02_DEEP_READING.md](../e02/BW_E02_DEEP_READING.md), [BW_E02_CHECKPOINT.md](../e02/BW_E02_CHECKPOINT.md), and all cumulative ledgers.
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). Zero exposure to `BW-E03`–`BW-E25` narrative content, titles, subtitles, frames, or previews, and zero exposure to the excluded historical `S01E01` review.
- **Planned independent participants:** Two freshly spawned isolated subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed), scoped strictly to `BW-E01`–`BW-E02` committed state + `BW-E03` witness, using blind-first Stage 1 critical review, lean high-fps burst grids + targeted audio clips (avoiding multi-minute MP4 context bloat), and strict `次回予告` quarantine (`BW-E03-W01` duration `1431.100 s` indicates a likely ~10 s end preview to verify and exclude).

## 2. Pre-admission witness binding (`BW-E03-W01`)

Verified solely from `S01E03` technical preparation metadata, bundle technical stats, and `ffprobe` prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E03` / `S01E03` |
| Witness ID / source filename | `BW-E03-W01` / `Birdie Wing - S01E03.mkv` (IrizaRaws Blu-ray-derived stream-copied softsubbed working MKV) |
| Duration / container size | `1431.100 s` (`00:23:51.100`) / `1,361,666,970` bytes |
| Video stream | Stream 0: H.264 **`High 10`** (`yuv420p10le`, 10-bit), `1920x1080`, `23.976 fps`; packet hash `SHA256=8b0b86972bdb98e3cd8e2915d47a1ce1d4af4c8249fd364aa7bc0e0d866b0a9d` *(expected RTX 3080 Ti NVDEC High-10 CPU-decode fallback + GPU `h264_nvenc` preview encode; verified per call by `bw_inspect.py`)* |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo (source audio stream index `1`; commentary excluded); packet hash `SHA256=aaed7fd44ba334c39d4f790d9918f88095148ac8d3d9d5c1f521cd39d92200fb` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `6978`, `334` cues); piecewise alignment onto the Blu-ray main clock: `offset = 0.0 s` for `source_start < 251.985 s`, `offset = -10.0 s` for `source_start >= 251.985 s` (two stable speech-anchor offset groups across the BD opening/Part A chapter boundary), verified across 5 distributed CUDA Whisper sample windows (`25s: -0.045s`, `450s: -9.746s`, `690s: -9.679s`, `930s: -10.417s`, `1180s: -9.813s`); sample-based timing check, not manual per-cue wording certification |
| Bundle derivative (`BW-E03-B01`) | `571` kept clean `1920x1080` JPG frames (`792` pre-dedupe; `221` removed by dedupe; `shot_change_count: 0`; no burned subtitles), `29` contact sheets, `334`-row `dialogue_index` (no paired English), heuristic `scene_index` (`7` segments), stream-copied complete Japanese stereo FLAC |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:51.100` (aligned Japanese subtitles and sampled frames mapped to locked MKV clock) |

## 3. Entering state summary (carried forward strictly from `BW-E01`–`BW-E02`)

- **Competitive state:** On Hole 14 (`490yd Par 5`), Aoi Amawashi defeated Eve mathematically (standard-driver `352 yd` slice + under-clubbed `9`-iron stopping inches short of an albatross for guaranteed tap-in `3` Eagle, vs. Eve's `Blue Bullet`, `Red Bullet` opened `7`-iron, and `Green Bullet` brass putter deflected off the rigid white flagstick to rest outside the cup). Eve conceded sprawled flat on her back and verbally consented (`うん`, `00:19:57`) to Aoi's promise for **1 full 18-hole round together at full strength**. In the U15 Women's Championship, Aoi led Day 1 at `-7` (`65`, Par 72, Hole 14 Par `5`) and enters the **Final Day (`最終日`)** in final Group 9 (`9番目`) leading 2nd place by `7` (`2位との差は7アンダー`). Meanwhile, Eve unexpectedly teed off in **Group 6** alongside Rachel Anderson and Victoria Mendes in formal tournament golf attire with a red-shafted driver and unshouted blue-trailed drive.
- **Access and obligations:** Eve disrupted underground hustler Anri's magnet-rigged `[lion crest] Arios` putting mat (`L→R→L→R` 4-rail bank snapping the pin) and waived the `1,000 Euru` prize to reach underground boss **Rose Aleon**. Rose invoked patron **Catherine (`カトリーヌ`)**—a U15 Women's Championship main sponsor—while warning that the debt will cost Eve dearly (`この借りは高くつくぜ`; exact terms withheld). Amane enforces CEO **Seira Amawashi (`セイラ・アマワシ`)**'s schedule and club rules (banning Aoi's `48`-inch driver pre-tournament).
- **Character and knowledge boundaries:**
  - Aoi knows Eve's given name (`イヴ`, no surname), `Red`/`Green` Bullets, verbal consent (`うん`) to a 1-round rematch, and Group 6 Final Day entry (still thinking `青い弾丸`), and bolted from `NAFRES C.C CLUBHOUSE` dropping her `JACKBUNNY` tote bag; Aoi does **not** know Eve's squatter poverty, Rose/Catherine debt, or airplane-broadcast disguise. Aoi's smile visibly collapsed under Amane's championship-mandate reminder (`BW-E02` `00:10:47.5`–`00:10:49.0`) and felt unexplained nostalgia watching Eve (`C0205`).
  - Eve knows Aoi's Day 1 `-7` lead, parentage (`セイラ・アマワシ` Athena CEO + 4× Money King `カズヒコ・ホダカ`), and `Athena` backing; Eve is **not** depicted seeing Aoi behind the Group 6 tee at `BW-E02` close.
  - Amane has **not** yet seen Eve on the lounge TV (`C0331`–`C0332`) and exits unaware why Aoi fled.
- **Carryover open questions:** Mechanism of Eve's Final Day Group 6 insertion after Day 1 night (tournament length, withdrawal/replacement of Hélène Robert?, eligibility); Group 6 vs. Group 9 rematch geometry; undisclosed Rose/Catherine debt terms; provenance of Eve's formal uniform/visor emblem/red-shafted driver; meaning of Aoi's nostalgia (`C0205`) & Kazuhiko Hodaka's current status; commercial vs. personal meaning of 5-context `[lion crest] Arios` (`BW-CL-0006`); Eve's legal status/lack of surname, children's parentage (`BW-CL-0009`), Leo Millafoden's status (`BW-CL-0010`), and Hélène Robert's U15 status.

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E03-FC-01` | `BW-E03` explains how Eve obtained entry into U15 Women's Championship Final Day Group 6 (addressing Catherine/Rose's sponsor mechanism, eligibility/replacement, or tournament structure) and depicts active Final Day championship golf play by Eve and/or Aoi. | High | `BW-E03` leaves Eve's Final Day entry mechanism completely unaddressed or depicts no Final Day championship shots by either protagonist. |
| `BW-E03-FC-02` | Amane Shinjō discovers Eve's presence in the U15 Championship field and actively intervenes, investigates Catherine's/officials' role, or tries to manage Aoi's focus and 7-stroke lead around Eve. | High | Amane never learns Eve is competing in the U15 Championship during `BW-E03`, or takes no verbal, investigative, or managerial action regarding Eve's entry. |
| `BW-E03-FC-03` | Eve's Final Day tournament play either clashes directly with formal tournament rules/conditions (unlike informal underground play) or brings Eve into direct scoring/on-course convergence with Aoi (including any new club, color variant, or limit beyond Blue/Red/Green). | Medium | Eve plays a routine, unconstrained tournament round with no formal rules friction, no new technical wrinkle/limit, and no scoring or on-course convergence with Aoi. |
| `BW-E03-FC-04` | `BW-E03` reveals concrete terms, obligations, or underworld stakes attached to Eve's debt to Rose Aleon and patron Catherine (`この借りは高くつくぜ`), or introduces Catherine directly on screen. | Medium | Neither Catherine nor any concrete repayment term, condition, or underworld stake of the Rose/Catherine debt appears or is disclosed in `BW-E03`. |
