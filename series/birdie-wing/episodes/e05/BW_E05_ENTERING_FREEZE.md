---
title: "Birdie Wing — BW-E05 Entering Freeze"
artifact_id: BW_E05_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E05
season_alias: S01E05
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E05"
source_boundary: "BW-E01–BW-E04 (S01E01–S01E04) admitted"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E05 Entering Freeze

**Freeze status:** Frozen prior to any inspection of `BW-E05` frames, contact sheets, dialogue cues, subtitles, audio, or video.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E04` (`S01E04`) accepted and committed (`9841b9358`) across [BW_E04_DEEP_READING.md](../e04/BW_E04_DEEP_READING.md), [BW_E04_CHECKPOINT.md](../e04/BW_E04_CHECKPOINT.md), and all cumulative ledgers.
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). Zero exposure to `BW-E05`–`BW-E25` narrative content, titles, subtitles, frames, or previews, and zero exposure to the excluded historical `S01E01` review.
- **Planned independent participants:** Two freshly spawned isolated subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed), scoped strictly to `BW-E01`–`BW-E04` committed state + `BW-E05` witness, enforcing strict programmatic quarantine of any `次回予告` tail (`>= 00:23:40.000` / detected preview slate), full continuous spoken-audio audit + targeted lossless `48 kHz` WAVs + high-fps bursts, and blind-first two-stage critical review.

## 2. Pre-admission witness binding (`BW-E05-W01`)

Verified solely from `S01E05` technical preparation metadata, bundle technical stats, and `ffprobe` prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E05` / `S01E05` |
| Witness ID / source filename | `BW-E05-W01` / `Birdie Wing - S01E05.mkv` (IrizaRaws Blu-ray-derived stream-copied softsubbed working MKV) |
| Duration / container size | `1421.005 s` (`00:23:41.005`) / `1,060,349,016` bytes |
| Video stream | Stream 0: H.264 **`High 10`** (`yuv420p10le`, 10-bit), `1920x1080`, `23.976 fps`; packet hash `SHA256=6b066116a247a232710e1c896e1d0ce544a8e9946113289702079af093cc9f22` *(expected RTX 3080 Ti NVDEC High-10 CPU-decode fallback + GPU `h264_nvenc` preview encode; explicitly logged per call)* |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo (source audio stream index `1`; commentary excluded); packet hash `SHA256=dcba2f3ab20f37f404eb5e5efbb3bc65f0b1074f082522c6ebe6abb31de7723f` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `6978`, `336` cues); piecewise alignment onto the Blu-ray main clock: `offset = 0.0 s` for `source_start < 198.632 s`, `offset = -10.0 s` for `source_start >= 198.632 s`, verified across 7 distributed Whisper sample windows (`25s: +0.281s`, `210s: -9.812s`, `450s: -9.696s`, `690s: -9.713s`, `930s: -10.115s`, `1180s: -10.034s`, `1325s: -9.649s`); sample-based timing check, not manual per-cue wording certification |
| Bundle derivative (`BW-E05-B01`) | `512` kept clean `1920x1080` JPG frames (`829` pre-dedupe; `317` removed by dedupe; `shot_change_count: 0`; no burned subtitles), `26` contact sheets, `336`-row `dialogue_index` (no paired English), heuristic `scene_index` (`4` segments), stream-copied complete Japanese stereo FLAC |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:41.005` (aligned Japanese subtitles and sampled frames mapped to locked MKV clock) |

## 3. Entering state summary (carried forward strictly from `BW-E01`–`BW-E04`)

- **Competitive state:** Aoi Amawashi tapped in for par on U15 Hole 18 (`-19` overall, winning by 12 strokes over `-7` 2nd place—`SIERRA DANIEL` on `F:000005` / `MADDIE GIDALI` on `F:000413`) while tying `Eve Aleon` (`-10` vs. `-10`, `62` vs. `62`) on Final-Day strokes. `BW-E04` closed the Hole 18 sabotage mystery (`BW-CL-0012`): Anri swept a red laser dot into Aoi's anatomical left eye (`F:000054`) on Rose Aleon's orders to keep Eve hungry; Aoi refused excuses (`わたしのミスです`) and set a 5:00 AM Hole 1 rematch. That night, Rose enforced Eve's U15 entry debt (`選手権に出させてやった借り`) by deploying Eve blindfolded to Catherine's `B18` geothermal automated dome (`カトリーヌ・ゴルフコース`) for 1-hole sudden-death match play (60s shot-clock forfeit rule) against rival mafia executive Mr. Nicholas's hired mercenary **"Grim Reaper Vipère"** (`死神ヴィペール`). After halving Holes 1–2 under Vipère's zipper-modulated perfume (`三半規管` vestibular disruption), Eve isolated the trick via a left-aimed Hole 3 tee test, held her breath `~50+ s` across the 45s shot-clock scare, and holed out her 4th Rainbow Bullet—**`脱出のイエロー・バレット` (Yellow Bullet of Escape)**—from a plugged bunker lie via a short-left landing, two forward hops, and forward roll off the flagstick for Birdie `2` (collapsing in acute hypoxic debt post-shot). Rattled after Eve exposed her trick, right-handed Vipère pulled her tying putt left, securing the Yorkland `Land Title` (`14,850 ㎡`, `State of Nafres`) and planned casino control for Catherine while Nicholas slumped pale and defeated.
- **Access, patronage and institutional state:** Catherine monetizes `B18` via global VIP remote gambling (`胴元が儲かる仕組み`) and bespoke house rules. Because Eve booted Vipère to enforce their 1-day personal side-bet and roared out past humming Anri at `3:00 AM` without debriefing Rose or Catherine, whether winning this match fully discharged Eve's/Rose's debt (`“例の件”`) and how Nicholas reacts off-screen remain `OPEN`. At `日本・天鷲本社ビル`, **Seira Amawashi** immediately caught Amane omitting `Eve Aleon` (`-10`) from her `完勝` report, yet smiled warmly recognizing Aoi's joy (`喜んでたでしょう？ / 親子ですもの`). Raiō Girls' Academy and `灘南体育女子学園` did not appear in `BW-E04`.
- **Character and knowledge boundaries:** The `4`-hour drive from Catherine's dome made Eve arrive past dawn; Aoi left her white `パッくん` ball marked with a hand-drawn cyan teardrop and cursive **`Liar`** on Hole 1 tee and boarded **`NAFRECE AIRLINES`** first class with Amane. From the airport perimeter berm, Eve launched multiple (`3` depicted) blue-trailed shots toward the climbing jet, reflecting the third inside Aoi's tearful left eye as Aoi wept `嘘つき～！` while Vipère stood beside Eve watching the plane depart. Aoi knows nothing of Rose's laser sabotage or Catherine's mafia match; Eve knows nothing of Rose's sabotage or Seira's attention; Klein Clara and Lily Lipman gently left Eve alone at sunset with zero household confrontation and know nothing of Rose's pickup or Catherine's dome.
- **Carryover open questions (`BW-CL-0009`–`0013`):** Debt / `"例の件"` discharge status; Nicholas's compliance vs. mafia retaliation; Vipère's post-match role; Rose's Leo-echoing `弾丸を既に装填` (`C0253`) as diegetic connection vs. script motif; how undocumented Eve (`01/01` placeholder DOB) can bridge the international/financial barrier to Japan; Seira Amawashi's long-term intent toward `Eve Aleon`; Ichina Saotome's Raiō caddie path; Leo Millafoden & Kazuhiko Hodaka's status; official U15 round count (`-7` vs. `-9` seam); and Aoi's `BW-E02` nostalgia.

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E05-FC-01` | `BW-E05` follows up directly on the fallout of `BW-E04`'s underground match and airport parting in Nafrece — depicting Eve's return to her household (`Klein`/`Lily`) or confronting Rose/Catherine over her U15 debt (`借り`/`“例の件”`), OR depicting Mr. Nicholas's mafia fallout or Vipère's continued interaction with Eve. | High | `BW-E05` contains no follow-up in Nafrece on Eve's household, Rose/Catherine debt status, Nicholas's mafia fallout, or Vipère's post-match role (e.g., skipping away from Nafrece entirely or ignoring all four threads). |
| `BW-E05-FC-02` | `BW-E05` advances Aoi Amawashi's post-U15 return to Japan — depicting Aoi reuniting with Seira Amawashi (`天鷲世良`), returning to **Raiō Girls' Academy (`雷凰女子学園`)** (with Ichina Saotome, Haruka Misono, or coaches Amuro/Kinue), OR showing direct reactions in Japan to Aoi's U15 championship and `Eve Aleon`. | High | Aoi's return to Japan does not appear in `BW-E05`, and neither Seira Amawashi, Raiō Girls' Academy, nor Japanese rivals react to Aoi's U15 win or `Eve Aleon`. |
| `BW-E05-FC-03` | `BW-E05` introduces or escalates a consequential new golf contest, institutional hurdle, or technique/training development for Eve (e.g., a new underworld/mafia match, an attempt to reach Japan despite her undocumented `01/01` status, or a new Rainbow Bullet / curve-shaping wrinkle) OR for Aoi/Raiō in Japan (e.g., an official high-school/inter-school tournament or caddie pairing). | Medium | `BW-E05` depicts no new golf contest, qualification/travel hurdle, caddie pairing, or technical/training development for either protagonist. |
| `BW-E05-FC-04` | `BW-E05` discloses substantial new backstory on at least one carryover mystery from `BW-E01`–`BW-E04` — revealing concrete new facts about **Leo Millafoden** (or Rose's connection to him), **Kazuhiko Hodaka** (or Aoi's `BW-E02` nostalgia), OR Eve's actual legal/family origins (`01/01` DOB / surname-less past / `The White Hart` children). | Medium | `BW-E05` supplies zero new concrete backstory on Leo Millafoden, Kazuhiko Hodaka, Aoi's nostalgia, or Eve's legal/family origins. |
