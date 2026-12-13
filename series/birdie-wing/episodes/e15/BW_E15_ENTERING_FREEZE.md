---
title: "Birdie Wing — BW-E15 Entering Freeze"
artifact_id: BW_E15_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E15
season_alias: S02E02
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E15 (S02E02)"
source_boundary: "BW-E01–BW-E14 (S01E01–S02E01) admitted"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E15 Entering Freeze (`S02E02`)

**Freeze status:** Frozen strictly prior to any inspection of `BW-E15` frames, contact sheets, dialogue cues, subtitle bodies, audio, video, or episode title strings.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E14` (`S02E01`, Season 2 Premiere, commit `3a16afc32`, validated `PASS: phase=current snapshot=INDEX paths=13498`), building on Season 1 (`BW-E01`–`BW-E13`, commit `e253c54ab`) and the Season 1 Architecture Review Checkpoint (`v1.1`, commit `524a64eef`).
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). **Zero exposure** to `BW-E15`–`BW-E25` frames, contact sheets, dialogue cues, subtitle bodies, episode titles (all non-ASCII characters in `S02E02` technical metadata were programmatically masked prior to reading; tail structure was checked strictly via numeric brightness, audio RMS, and boolean-only regex checks), synopses, audio, or previews, and zero exposure to the excluded historical `S01E01` review.
- **Planned independent participants:** Two freshly spawned isolated subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed), scoped strictly to committed `BW-E01`–`BW-E14` state + `BW-E15` witness (`Birdie Wing - S02E02.mkv`, `1421.005 s`, **GPU `-hwaccel cuda` HEVC 10-bit decode verified**, `v1.1` method standards, `100%` continuous spoken-audio audit + lossless `48 kHz` WAVs + `2`–`6 fps` collision/parallax/lip-sync arbitration, and strict two-stage blind-first critical review with `blind_order_achieved: true`).

## 2. Pre-admission witness binding (`BW-E15-W01`)

Verified solely from masked `S02E02` technical preparation metadata, numeric/boolean bundle checks, `ffprobe`, and a single `-hwaccel cuda` null-muxer probe prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E15` / `S02E02` |
| Witness ID / source filename | `BW-E15-W01` / `Birdie Wing - S02E02.mkv` (Moozzi2 Blu-ray-derived stream-copied softsubbed working MKV) |
| Duration / container size / chapters | `1421.005 s` (`00:23:41.005`) / `1,019,978,919` bytes / **`CHAPTERS: []`** (zero MKV chapter markers) |
| Video stream & GPU decode | Stream 0: **`hevc` `Main 10`** (`yuv420p10le`, 10-bit), `1920x1080`, `23.976 fps`; packet hash `SHA256=01dea8ea71920daefc1941a5f7b5d87a0e02019323f83a9422759058a599d341`. **RTX 3080 Ti NVDEC CONFIRMED (`-hwaccel cuda` null-muxer probe exited `0`, zero stderr)** |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo; packet hash `SHA256=d1127b21d0ce53ffee6e7bcdda5264400009d9daad777bc2b00173d6a5464273` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `1437`, **`293` retained cues**, `0` dropped outside video); single-segment alignment `offset = 0.0 s`, verified across `6` distributed Whisper sample windows (`25s: -0.24s [7]`, `210s: +0.085s [10]`, `450s: -0.04s [11]`, `690s: -0.125s [12]`, `930s: -0.07s [11]`, `1325s: -0.215s [10]`); sample-based timing check, not manual per-cue wording certification |
| Blind tail-structure / preview check | Boolean-only check on `C0279`–`C0293` shows `prev=False`, `brack=False`, `music=False` throughout (`C0293` ends `1415.280 s`); last bundle frame `000825_interval_00-23-40.000.jpg` verified **pure digital black (`mean=0.00, max=0`)** with final `2 s` audio `-62.2 dB` mean, indicating zero next-episode preview (re-verified visually/aurally during inspection) |
| Bundle derivative (`BW-E15-B01`) | `496` kept `1920x1080` JPG frames (`000001_interval_00-00-00.000.jpg` … `000825_interval_00-23-40.000.jpg`); `25` contact sheets (`contact_sheets/contact_sheet_001.jpg`–`025.jpg`); `293`-row `dialogue_index.json` (no paired English); complete stream-copied Japanese stereo FLAC (`S02E02.complete-audio.flac`) |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:41.005` |

## 3. Entering state summary (carried forward strictly from `BW-E01`–`BW-E14`)

- **Championship Bracket Entering the Final (`BW-CT-022`, `BW-CT-023`, `BW-CL-0022`):** At `アテナ・ゴルフコース` (`OUT 35 / IN 37 / Par 72`, noting cross-episode `8H Par 3` vs. `BW-E13 370yds` art slip), **Raiō (`Aoi` & `Eve`)** defeated Hokkaido's `神威女子` **`1 UP`** in Day 4 QF Match 2 (`18H` `強欲のグリーン・バレット` backstop reverse-roll par halve; `4–4` mistake bet draw) and defeated Shizuoka's `香蘭女子` (`飯島薫子` & `伊勢芝九葉`) **`1 UP`** in Day 5 SF Match 1 (`17` straight halves + `18H` walk-off flagstick slam-dunk Eagle `3` via `確信のオレンジ・バレット`, noting Raiō's unremarked `17H`–`18H` studio Rule 22.3 parity flip while Kōran stayed `100%` compliant). **Raiō advances to the National Doubles Final**; **SF Match 2** (Lower Half / `高知・灘南` Mizuho & Kaede) remained blank at `13:24.8` and its outcome is not yet reported.
- **Medical, Emotional & Interpersonal Crises Triggered on `18H` (`BW-CL-0033`, `CL-0039`, `BW-RL-080`):** Aoi secretly packed and swung her returned **`48`-inch driver** (`直ドラ`) on `18H S2`, but after an earlier concealed temple pain (`15:05`), suffered acute **tinnitus (`キーン`), vertigo (`ちょっと めまいが…`), and headache (`少し…`)** and collapsed. Panicked, **Reiya Amuro** shattered his formal `天鷲葵くん` boundary, screaming bare **`葵！`** and asking unprompted **`頭が痛むのか？`**—a slip silently clocked by sling-wearing Captain **Kinue Jingūji** (`今 天鷲を名前で？`, `5/5` sling intact). Under `BW-E14`'s dual-medical-thread guardrail, Aoi's collapse and `BW-E13`'s literal **`亜室の体のこと`** (echoed by Amuro's `他にも理由はあるが…`) stay distinct pending explicit disclosure.
- **Kazuhiko ↔ Leo ↔ Eve Explosion (`BW-CL-0034`, `CL-0035`, `CL-0038`, `CL-0040`):** Amuro revealed Leo Millafoden crushed him once and **`天鷲一彦`** (`BW-E02`/`E05` `穂鷹一彦` surname seam preserved) is the sole known victor over Leo. Deploying **`確信のオレンジ・バレット`** (`6/7` Rainbow Bullet colors; `1/7` `OPEN`) inflicted throbbing headaches (`頭がズキズキと痛む`) and unlocked **8 pre-amnesia memory frames** (silhouetted woman, smiling chin-stubbled golf-gloved man, Leo, **Klein & Lily beside bandaged young Eve in a clinic with a blonde doctor viewing a human skull X-ray**, kneeling golf-grip lesson, brick-terrace swing, rainbow iron), followed by Eve's off-face whisper **`ママ パパ…`** and **simultaneous Kazuhiko recognition from Mizuho (`あのショットは…`), Date (`あのフォーム！`), and Amuro (`《それは一彦だけが打てる ショットのはずだ！》`)** (biological parentage strictly `OPEN`).
- **Carryover counters & firewalls:** `[lion crest] Arios` diegetic = **`14`** (`+1` in `04:54.100` Leo flashback ball; `0` present-day Japan); Rainbow Bullet colors = **`6/7`** (`1` `OPEN`); `Evangeline F. Kimishima = Eve Aleon` remains **unexploded** for Seira (who skipped SF, attended by **`矩継麻琴`**), Gōzō, Kutsugi, Date, and Nadaminami; Nafrece post-`BW-E08` threads (Rose vital status, Catherine's hitmen, Leo's `ある男`/`眠っているもの`) stay `OPEN`.

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E15-FC-01` | `BW-E15` directly addresses the **immediate aftermath of SF Match 1 (`BW-CT-023`)** and the **medical/eligibility status of Aoi Amawashi** following her `18H` vertigo/headache collapse (depicting medical examination, rest/recovery, symptom discussion, or coach/team debate over whether Aoi can compete in the National Doubles Final) AND/OR **confirms the Semifinal Match 2 outcome** (setting up the Final opponent—projected as `高知・灘南` Mizuho & Kaede). | High | `BW-E15` skips both Aoi's post-collapse medical/eligibility aftermath and any confirmation or setup of the National Doubles Final / SF Match 2 opponent. |
| `BW-E15-FC-02` | Following `BW-E14`'s simultaneous three-observer Kazuhiko recognition (`Mizuho`, `Date`, `Amuro`) and Eve's `ママ パパ…` / skull-X-ray flashes, `BW-E15` delivers **explicit follow-up dialogue, inquiry, or flashback exposition on AT LEAST ONE of the following**: (a) **Amuro, Date, or Mizuho confronting or questioning how Eve can execute Kazuhiko's `Orange Bullet` shot/form**, (b) **Eve's pre-amnesia childhood, clinic trauma, or biological/familial link to Kazuhiko / Aoi / Leo**, OR (c) **Kinue Jingūji acting on or confronting Amuro over calling Aoi by bare given name (`葵！`)**. | High | `BW-E15` contains zero follow-up dialogue, inquiry, or flashback exposition regarding Eve's Kazuhiko-identical `Orange Bullet`, Eve's pre-amnesia/parental origins, or Kinue's suspicion over Amuro's `"葵！"` slip. |
| `BW-E15-FC-03` | `BW-E15` advances the **National Doubles Championship Final** (opening live play at `アテナ・ゴルフコース` or depicting decisive pre-Final preparations/confrontations with **`灘南体育女子`** [`Mizuho` & `Kaede`] and/or **`天鷲世良`** / **`天鷲剛三`** attending), including at least ONE concrete competitive or institutional escalation (e.g., Seira arriving at the venue, a direct pre-Final or on-course clash with Mizuho/Kaede, or a rules/eligibility intervention). | Medium | `BW-E15` neither opens Championship Final play nor depicts any direct pre-Final confrontation/escalation involving Nadaminami (`Mizuho`/`Kaede`) or Seira/Gōzō arriving at the venue. |
| `BW-E15-FC-04` | `BW-E15` discloses **concrete new information** on at least ONE hitherto-withheld major mystery: (a) **the medical diagnosis/cause behind Aoi's collapse and/or Amuro's `BW-E13` concealed physical condition (`亜室の体のこと` / `他にも理由はあるが…`)**, (b) **Seira Amawashi, Gōzō Amawashi, or Makoto Kutsugi discovering `Evangeline F. Kimishima = Eve Aleon` (or reacting to Eve's face/Leo link)**, (c) **Eve's 7th and final Rainbow Bullet color**, OR (d) **a present-day Nafrece update** (Leo, Rose, Klein/Lily, Vipère, or Catherine). | Medium | `BW-E15` adds zero concrete new disclosure on Aoi's/Amuro's medical diagnosis, Seira/Gōzō/Kutsugi discovering Eve's identity/Leo link, the 7th Rainbow Bullet color, or present-day Nafrece characters. |
