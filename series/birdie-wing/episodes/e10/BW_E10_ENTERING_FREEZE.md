---
title: "Birdie Wing — BW-E10 Entering Freeze"
artifact_id: BW_E10_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E10
season_alias: S01E10
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E10"
source_boundary: "BW-E01–BW-E09 (S01E01–S01E09) admitted"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E10 Entering Freeze

**Freeze status:** Frozen prior to any inspection of `BW-E10` frames, contact sheets, dialogue cues, subtitles, audio, video, or episode title strings.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E09` (`S01E09`, `『早乙女イチナはプロキャディーを目指してる』`) accepted, validated (`PASS: phase=current snapshot=INDEX paths=13483`), and committed (`cff663713`) across [BW_E09_DEEP_READING.md](../e09/BW_E09_DEEP_READING.md), [BW_E09_CHECKPOINT.md](../e09/BW_E09_CHECKPOINT.md), and all cumulative ledgers.
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). **Zero exposure** to `BW-E10`–`BW-E25` frames, contact sheets, dialogue cues, subtitle bodies, episode titles (all non-ASCII characters in `S01E10` technical metadata were programmatically masked before reading), synopses, audio, or previews, and zero exposure to the excluded historical `S01E01` review.
- **Planned independent participants:** Two freshly spawned isolated subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed), scoped strictly to committed `BW-E01`–`BW-E09` state + `BW-E10` witness strictly `< 00:23:39.90` (stripping orphaned tail cue `C0347` `00:23:39.930`–`00:23:41.090` and verifying pure digital black `>= 00:23:40.0`!), enforcing explicit RTX 3080 Ti CUDA High-10 probe + logged batched CPU fallback, `100%` continuous spoken-audio audit + targeted `48 kHz` lossless stereo WAVs + high-fps bursts, and blind-first two-stage critical review.

## 2. Pre-admission witness binding (`BW-E10-W01`)

Verified solely from masked `S01E10` technical preparation metadata, numeric bundle stats, and `ffprobe` prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E10` / `S01E10` |
| Witness ID / source filename | `BW-E10-W01` / `Birdie Wing - S01E10.mkv` (IrizaRaws Blu-ray-derived stream-copied softsubbed working MKV) |
| Duration / container size | `1421.090 s` (`00:23:41.090` — preview-less Blu-ray cut; `3` broadcast `次回予告` cues already dropped outside video; orphaned tail cue `C0347` `00:23:39.930`–`00:23:41.090` to be stripped programmatically and video `>= 00:23:40.0` verified pure digital black) / `1,118,405,647` bytes |
| Video stream | Stream 0: H.264 **`High 10`** (`yuv420p10le`, 10-bit), `1920x1080`, `23.976 fps`; packet hash `SHA256=d5cab5d9b3fa2ec9ef29023dbbbbda790a4e290e751f905fc00993e9c056aed6` *(expected RTX 3080 Ti NVDEC High-10 CPU-decode fallback + GPU `h264_nvenc` preview encode; explicitly logged per call)* |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo (source audio stream index `1`; commentary excluded); packet hash `SHA256=ba79bf232c640880319109f7d67d3abc5261c3621f6dd2759d16b79659679459` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `6978`, `347` retained cues, `3` dropped outside video; trailing cue `C0347` `00:23:39.930`–`00:23:41.090` to be stripped programmatically); 2-segment piecewise alignment onto Blu-ray main clock: `offset = 0.0 s` for `source_start < 173.974 s`, `offset = -10.0 s` for `source_start >= 173.974 s` (Blu-ray Part A chapter cut `163.038 s`), verified across 7 distributed Whisper sample windows (`25s: +0.234s [13]`, `210s: -9.811s [14]`, `450s: -9.903s [3]`, `690s: -9.999s [9]`, `930s: -10.059s [11]`, `1180s: -9.818s [6]`, `1325s: -9.814s [3]`); sample-based timing check, not manual per-cue wording certification |
| Bundle derivative (`BW-E10-B01`) | `539` kept clean `1920x1080` JPG frames (`shot_change_count: 0`; last kept frame `000825` at `00:23:36.590`; no burned subtitles), `27` contact sheets (`contact_sheet_001.jpg`–`contact_sheet_027.jpg`), `347`-row `dialogue_index` (no paired English), heuristic `scene_index` (`3` segments), stream-copied complete Japanese stereo FLAC |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:41.090` (narrative inspection strictly bounded `< 00:23:39.90` once tail black verified) |

## 3. Entering state summary (carried forward strictly from `BW-E01`–`BW-E09`)

- **Japan arc opened at Raiō Girls' Academy (`BW-CT-015`, `BW-TQ-018`, `BW-AC-017`–`018`, `BW-CL-0019`, `CL-0021`–`0023`):** On **`June 18`** (`07:57`, ~3.5 weeks after `BW-E08`'s `2022/5/23` Nafres permits/passport), **Eve** arrives in Japan (`今日`), tracks Aoi online, walks onto Raiō Girls' Academy's practice course carrying only a blue-magenta backpack, her driver, and Lily's pink-wing ball, and—after opening in fluent English—switches effortlessly into native-level Japanese while marveling **`しゃべってるね 何でだろ？`** (`BW-CL-0021`, concrete pre-amnesia clue). Confronted by **Student Golf Club Captain Kinue Jingūji (`神宮寺部長`)** (corrected from `"Coach Kinue"`, wearing student uniform + black sling over anatomical right shoulder immobilizing her **anatomical LEFT arm** for **`2` months**, `完治まで２か月`), Eve reads **`イヴァンジェリン・Ｆ・キミシマ`** off a navy **`NAFRES OFFICIAL PASSPORT`** and defeats 1st-year middle-school #3 **Haruka Misono (`実園遥香`)** (`Ἀθηνᾶ` ball, `0` new `Arios`, cumulative **`13`**) `1 UP` in a Par-4 1-hole match (`BW-CT-015`, `Blue Bullet` → borrowed `RAIOH` **`7`-iron `Red Bullet`** `BW-TQ-018` → out-of-turn pin-in Birdie `3` [`Rule 6.4a(2)`] vs. Haruka's `< 1 in` missed birdie putt after Eve's volunteer caddie **Ichina Saotome** gave Haruka an accurate but `Rules 10.2a/10.3c`-violating putting read).
- **Live reunion, Amuro's alarm & cut-elided Raiō transfer (`BW-RL-049`–`053`):** Aoi (who had been checking `REALTY GOLF` [sic] active users and suffering focus errors diagnosed by Amane) bolts into a flying hug that Eve sidesteps, forgives Eve's VR silence, postpones their golf match until `"tomorrow"` (`明日にしよう`, `C0305`), invites Eve to stay in her dorm room, and drags her off left-hand-in-left-hand past stunned Amane. **Head Coach Reiya Amuro (`亜室監督`)** immediately recognizes Eve as Nafrece `U15`'s **`イヴ・アレオン`** (while Kinue's `なぜか 今は` proves neither knows `KIMISHIMA`/`F.`), and flags Kinue's `2`-month injury as `厄介だな` (`C0302`). Inside Raiō's communal dorm shower, Eve confesses she cannot return to Nafrece (`理由は言えない`) and claims no family (`いない`) while silently missing **`姐さん` = Klein Clara** & Lily; naked Eve interrupts Aoi's `私 考えがあるんだけど` (`C0330`). In the Post-ED coda, **Klein, Lily (`C0349` `あたし`), Emily, Charlotte, and Jessica** thrive at sunlit rebuilt **`The White Hart`** in Nafrece (zero Rose/mafia news), before a hard cut reveals **Eve enrolled as a Raiō `転入生`** (in ribbon-less blazer & Nafrece boots, reading her name off her passport in a classroom where **only Ichina** from the named golf cast is visibly seated).
- **Carryover open questions:** (1) Who sponsored, legally guaranteed, funded, and approved Eve's cut-elided Raiō transfer (`C0330`→`C0354`), and how will **Seira Amawashi** & **Amane Shinjō** react once `Evangeline F. KIMISHIMA` collides with Seira's `BW-E06` blacklist? (2) Which domestic tournament/team lineup is jeopardized by Captain Kinue's `2`-month left-arm injury (and will `灘南`'s Mizuho/Kaede reappear)? (3) Eve & Aoi's postponed `"tomorrow"` match + Eve & Ichina's formal caddie pairing and rules literacy; (4) Origin of Eve's unremembered Japanese fluency (`C0105`), `NAFRES OFFICIAL PASSPORT` cover variant, `KIMISHIMA`/`F.` provenance, Rose's post-gunshot status (`BW-E08 C0345`), Catherine's hitmen, Leo's `ある男`/`確かめたかった`/`眠っているもの`, remaining `2` Rainbow Bullet colors, `穂鷹一彦`, and cumulative `Arios = 13`.

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E10-FC-01` | `BW-E10` explains how **Eve (`イヴァンジェリン・Ｆ・キミシマ`) was enrolled as a transfer student (`転入生`) at Raiō Girls' Academy** (closing the cut-elided `BW-E09 C0330`→`C0354` gap by disclosing who arranged, approved, or sponsored her admission — such as Aoi Amawashi, Coach Reiya Amuro, Seira Amawashi, or school leadership) AND depicts Eve's **initial integration into Raiō school or golf-club life** (such as joining the Raiō Golf Club, advancing her caddie partnership with Ichina Saotome, or interacting with classmates, Haruka Misono, Captain Kinue Jingūji, or Amane Shinjō). | High | `BW-E10` neither discloses any concrete explanation of how/by whom Eve's Raiō transfer was arranged nor depicts Eve's initial integration into Raiō school or golf-club life. |
| `BW-E10-FC-02` | `BW-E10` depicts **consequential golf play in Japan involving Eve and/or Aoi Amawashi** — specifically at least ONE of: (a) their postponed real-world **head-to-head match** (`BW-E09 C0304`–`C0305` `"明日にしよう"`), (b) a **Raiō internal qualifying, doubles, or roster-selection match/trial** tied to Captain Kinue's `2`-month injury (`BW-E09 C0301`–`C0302`), OR (c) a **domestic competition or encounter against `灘南` rivals (`Mizuho Himekawa` / `Kaede Oikawa`) or another Japanese school/tournament field**. | High | `BW-E10` depicts zero consequential Japanese golf play involving Eve or Aoi (no Eve–Aoi match, no Raiō qualifying/doubles/roster play, and no domestic school/tournament competition). |
| `BW-E10-FC-03` | `BW-E10` triggers an **institutional or relational collision** over Eve's presence at Raiō — specifically at least ONE of: (a) **Seira Amawashi** (or `調査部` / **Amane Shinjō**) confronting, blocking, or intervening over `Evangeline F. KIMISHIMA` being U15's `Eve Aleon` (`BW-E05`/`E06`), (b) **formal Japanese golf/club rules friction** testing Eve's underground habits or Ichina's caddie rules literacy (`BW-E09` `Rules 10.2a/10.3c`), OR (c) a **Raiō domestic tournament / doubles roster crisis** explicitly triggered by Captain Kinue's `2`-month left-arm injury. | Medium | `BW-E10` depicts zero institutional or relational collision from Seira/Amane's pushback, formal golf/club rules friction, or a Raiō tournament/roster crisis caused by Kinue's injury. |
| `BW-E10-FC-04` | `BW-E10` discloses concrete new evidence on at least ONE **technical or backstory mystery** — specifically: (a) unveiling a **6th Rainbow Bullet color** (beyond Blue, Red, Green, Yellow, Purple) or a **new named golf technique / competitive constraint** in Japanese play, (b) disclosing concrete new facts on **Eve's unremembered Japanese fluency (`BW-E09 C0102`–`C0105`), `KIMISHIMA`/`F.` provenance, or her pre-amnesia childhood/parentage**, OR (c) updating **Nafrece/family carryovers** (**Rose Aleon's** post-gunshot status, **Catherine's hitmen**, **Leo Millafoden**, or **`穂鷹一彦`**). | Medium | `BW-E10` neither unveils a 6th Rainbow Bullet color / new named golf technique or constraint, nor discloses concrete new facts on Eve's Japanese fluency/`KIMISHIMA`/pre-amnesia origins, nor updates Rose/Catherine's hitmen/Leo/`穂鷹一彦`. |
