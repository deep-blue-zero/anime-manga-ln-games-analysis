---
title: "Birdie Wing — BW-E04 Entering Freeze"
artifact_id: BW_E04_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E04
season_alias: S01E04
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E04"
source_boundary: "BW-E01–BW-E03 (S01E01–S01E03) admitted"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E04 Entering Freeze

**Freeze status:** Frozen prior to any inspection of `BW-E04` frames, contact sheets, dialogue cues, subtitles, audio, or video.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E03` (`S01E03`) accepted and committed (`e9c4886b6`) across [BW_E03_DEEP_READING.md](../e03/BW_E03_DEEP_READING.md), [BW_E03_CHECKPOINT.md](../e03/BW_E03_CHECKPOINT.md), and all cumulative ledgers.
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). Zero exposure to `BW-E04`–`BW-E25` narrative content, titles, subtitles, frames, or previews, and zero exposure to the excluded historical `S01E01` review.
- **Planned independent participants:** Two freshly spawned isolated subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed), scoped strictly to `BW-E01`–`BW-E03` committed state + `BW-E04` witness, using blind-first Stage 1 critical review, compact MP3 narrative slices + targeted short lossless WAVs + high-fps burst grids, and strict programmatic quarantine of any `次回予告` segment prior to narrative admission.

## 2. Pre-admission witness binding (`BW-E04-W01`)

Verified solely from `S01E04` technical preparation metadata, bundle technical stats, and `ffprobe` prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E04` / `S01E04` |
| Witness ID / source filename | `BW-E04-W01` / `Birdie Wing - S01E04.mkv` (IrizaRaws Blu-ray-derived stream-copied softsubbed working MKV) |
| Duration / container size | `1421.005 s` (`00:23:41.005`) / `1,302,194,822` bytes |
| Video stream | Stream 0: H.264 **`High 10`** (`yuv420p10le`, 10-bit), `1920x1080`, `23.976 fps`; packet hash `SHA256=2c778b13fcf16ebfbe1db1e8be9a3d966bef22a15cb6b67981d2b81ab156d1c2` *(expected RTX 3080 Ti NVDEC High-10 CPU-decode fallback + GPU `h264_nvenc` preview encode; logged explicitly per call)* |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo (source audio stream index `1`; commentary excluded); packet hash `SHA256=b9737769fc0ececce60ddd07044be21c6b0e769c2341d7684f21c9b041e8d9dd` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `6978`, `313` cues); piecewise alignment onto the Blu-ray main clock: `offset = 0.0 s` for `source_start < 137.971 s`, `offset = -10.0 s` for `source_start >= 137.971 s`, verified across 5 distributed Whisper sample windows (`25s: +0.205s`, `210s: -10.101s`, `450s: -9.848s`, `690s: -9.802s`, `1180s: -9.998s`); sample-based timing check, not manual per-cue wording certification |
| Bundle derivative (`BW-E04-B01`) | `549` kept clean `1920x1080` JPG frames (`782` pre-dedupe; `233` removed by dedupe; `shot_change_count: 0`; no burned subtitles), `28` contact sheets, `313`-row `dialogue_index` (no paired English), heuristic `scene_index` (`8` segments), stream-copied complete Japanese stereo FLAC |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:41.005` (aligned Japanese subtitles and sampled frames mapped to locked MKV clock) |

## 3. Entering state summary (carried forward strictly from `BW-E01`–`BW-E03`)

- **Competitive state:** In the U15 Women's World Championship Final Day (carry-your-own-bag, no on-fairway caddies, Par `72` = `37+35`), Aoi Amawashi entered leading at `-9` (seven shots over five players tied `-2`, including active Hélène Robert; 2-stroke cross-episode seam vs. `BW-E02` Day 1 `-7` logged and tournament total round count `OPEN`). Eve entered as Final-Day-only special invitee `Eve Aleon` in Group 6 using Rose's borrowed full `[pink rose shield crest] Rose` bag and challenged Aoi face-to-face to an all-club 18-hole stroke-play duel. Eve shot `-10` (`62`), debuting `渾身のブルー・バレット` (at real physical stamina cost), calibrating H9 `強欲のグリーン・バレット` to bank off the flagstick cleanly, threading `BW-E02`'s splintered Hole 14 pine gap for Eagle (`-8`, legal under Rule 8.1a), and dropping her two visible bogeys on Par 3s (`H8`, `H13`). Aoi clinched the overall championship at `-16` cumulative (`-7` today), tied Eve at `-10` on Hole 17, and saw her winning Hole 18 `-11` birdie putt horseshoe around the left-front rim and stop motionless outside the cup after a coastal wind gust, `00:22:03` shattering sting, and backlit Rose-matching silhouette (`F:000752`) — leaving Aoi overall champion (implied `-19`, tap-in cut-elided) and the private 18-hole duel tied `-10` vs. `-10`.
- **Access, patronage and institutional state:** To secure Eve's Final Day `特別招待枠`, Rose Aleon irreversibly accepted main sponsor Catherine (`カトリーヌ`/`マダム`)'s undisclosed **`“例の件”`** after Catherine dismissed Eve's bodily offer (`C0011`–`C0019`), withholding the terms from Eve (`C0022`) while telling lieutenant Anri it was for `宣伝` / `金のにおい` (`C0074`, `C0119`). In Japan, **Raiō Girls' Academy (`雷凰女子学園`)** (Head Coach `亜室麗矢`, Coach `神宮寺絹江`, middle-school #3 `実園遙香`, analytical aspiring caddie `早乙女イチナ` keeping millimeter/`2°` swing notes, uncredited `水原先輩`) and rival powerhouse **`灘南体育女子学園`** (`及川 楓`, `姫川みずほ`) both flagged `Eve Aleon` leading Aoi on Final-Day score; **Seira Amawashi** did not appear and was unmentioned.
- **Character and knowledge boundaries:** Eve and Aoi share deepened mutual trust and exhilaration (`C0297`–`C0298`, `C0314`–`C0323`); Amane Shinjō shifted from pragmatic tolerance (flashing silent gallery hand signals) to strategic alarm (`強敵よ！`, `C0265`); Klein Clara and Lily Lipman reached the venue, yet Eve met Rose privately and Lily concealed the underground betting origin of Eve/Aoi's bond from Klein (`C0311`–`C0313`). Aoi knows `Eve Aleon` only as a Final-Day invitee (ignorant of poverty, Rose's network, `"例の件"`, airplane disguise); Eve remains ignorant of `"例の件"`.
- **Carryover open questions:** Exact content/legality/repayment terms of **`“例の件”`**; causal mechanism of Aoi's Hole 18 horseshoe lip-out & backlit Rose-matching silhouette (`F:000752`); post-round aftermath/farewell & Seira Amawashi's reaction; Eve's `01/01` placeholder DOB / legal-ID precarity (`BW-CL-0009`); Ichina Saotome's caddie path at Raiō; Leo Millafoden's & Kazuhiko Hodaka's current status (`BW-CL-0010`); Aoi's `BW-E02` nostalgia (`C0205`); and official U15 round count (`BW-CL-0011`).

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E04-FC-01` | `BW-E04` depicts the immediate aftermath of the U15 Women's Championship Final Day (`BW-E03`'s Hole 18 lip-out and `-10` vs. `-10` tie) — including Eve/Aoi's post-match exchange, farewell, or reaction to the tie, OR Aoi's return to Japan / Seira Amawashi's or Raiō's direct response to `Eve Aleon`. | High | `BW-E04` skips past the U15 aftermath completely with zero depiction of Eve/Aoi's post-tie reaction/farewell and zero response from Aoi's Japanese circle (`Seira`, `Amane`, or `Raiō`). |
| `BW-E04-FC-02` | `BW-E04` advances the Catherine / Rose Aleon patronage thread by disclosing part or all of `“例の件”` ("that matter"), presenting a concrete job/match/obligation Rose imposes on Eve as repayment, OR showing Catherine directly enforcing her bargain with Rose. | High | Neither Catherine nor Rose advances, discloses, or invokes any repayment job, match, or concrete stake tied to `“例の件”` or Eve's debt during `BW-E04`. |
| `BW-E04-FC-03` | `BW-E04` introduces a consequential new golf contest or challenger for Eve (e.g., an underworld/mafia match or high-stakes opponent tied to Rose/Catherine) OR for Aoi/Raiō in Japan, exhibiting at least one new tactical condition, course obstacle, or technique wrinkle/limit. | Medium | `BW-E04` contains no new consequential golf contest or challenger for either protagonist (purely non-golf exposition/aftermath). |
| `BW-E04-FC-04` | `BW-E04` creates direct friction or disclosure pressure across Eve's compartmentalized worlds (Klein Clara or Lily confronting Eve over the U15 broadcast, Rose's patronage, or the household's financial/legal precarity) OR advances Ichina Saotome's caddie/biomechanical thread at Raiō Girls' Academy. | Medium | Neither Eve's household (`Klein`/`Lily`) nor Ichina Saotome's Raiō caddie thread experiences any friction, confrontation, or developmental step in `BW-E04`. |
