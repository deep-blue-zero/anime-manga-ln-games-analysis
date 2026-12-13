---
title: "Birdie Wing — BW-E16 Entering Freeze"
artifact_id: BW_E16_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E16
season_alias: S02E03
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E16 (S02E03)"
source_boundary: "BW-E01–BW-E15 (S01E01–S02E02) admitted"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E16 Entering Freeze (`S02E03`)

**Freeze status:** Frozen strictly prior to any inspection of `BW-E16` frames, contact sheets, dialogue cues, subtitle bodies, audio, video, or episode title strings.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E15` (`S02E02`, commit `cf6d9c6e3`, validated `PASS: phase=current snapshot=INDEX paths=13501`), building on Season 1 (`BW-E01`–`BW-E13`, commit `e253c54ab`), the Season 1 Architecture Review Checkpoint (`v1.1`, commit `524a64eef`), and `BW-E14` (`S02E01`, commit `3a16afc32`).
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). **Zero exposure** to `BW-E16`–`BW-E25` frames, contact sheets, dialogue cues, subtitle bodies, episode titles (all non-ASCII characters in `S02E03` technical metadata were programmatically masked prior to reading; tail structure was checked strictly via numeric brightness, audio RMS, and boolean-only regex checks), synopses, audio, or previews, and zero exposure to the excluded historical `S01E01` review.
- **Planned independent participants:** Two freshly spawned isolated subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed), scoped strictly to committed `BW-E01`–`BW-E15` state + `BW-E16` witness (`Birdie Wing - S02E03.mkv`, `1421.090 s`, **GPU `-hwaccel cuda` HEVC 10-bit decode verified**, `v1.1` method standards, `100%` continuous spoken-audio audit + lossless `48 kHz` WAVs + `2`–`6 fps` collision/parallax/lip-sync arbitration, and strict two-stage blind-first critical review with `blind_order_achieved: true`).

## 2. Pre-admission witness binding (`BW-E16-W01`)

Verified solely from masked `S02E03` technical preparation metadata, numeric/boolean bundle checks, `ffprobe`, and a single `-hwaccel cuda` null-muxer probe prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E16` / `S02E03` |
| Witness ID / source filename | `BW-E16-W01` / `Birdie Wing - S02E03.mkv` (Moozzi2 Blu-ray-derived stream-copied softsubbed working MKV) |
| Duration / container size / chapters | `1421.090 s` (`00:23:41.090`) / `783,451,369` bytes / **`CHAPTERS: []`** (zero MKV chapter markers) |
| Video stream & GPU decode | Stream 0: **`hevc` `Main 10`** (`yuv420p10le`, 10-bit), `1920x1080`, `23.976 fps`; packet hash `SHA256=93684e28cade9619f89f5def40766dd948fe0a897096ad464f99318fe2c454a3`. **RTX 3080 Ti NVDEC CONFIRMED (`-hwaccel cuda` null-muxer probe exited `0`, zero stderr)** |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo; packet hash `SHA256=c47b06fc04e1f2fa7a56bb06a20c307df6fb99559c2fd961f1e9143f07a83010` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `1437`, **`331` retained cues**, `0` dropped outside video); single-segment alignment `offset = 0.0 s`, verified across `7` distributed Whisper sample windows (`25s: +0.27s [9]`, `210s: -0.285s [14]`, `450s: -0.12s [11]`, `690s: -0.31s [10]`, `930s: -0.1s [15]`, `1180s: -0.07s [13]`, `1325s: -0.22s [15]`); sample-based timing check, not manual per-cue wording certification |
| Blind tail-structure / preview check | Boolean-only check on `C0317`–`C0331` shows `prev=False`, `brack=False`, `music=False` throughout (`C0331` ends `1417.900 s`); last bundle frame `000903_interval_00-23-40.000.jpg` is bright (`mean=211.87, max=255`) with active final `2 s` audio (`-45.3 dB` mean, `-24.9 dB` max), indicating live C-part / epilogue or possible tail transition — to be verified immediately for `次回予告` quarantine before packet distribution |
| Bundle derivative (`BW-E16-B01`) | `565` kept `1920x1080` JPG frames (`000001_interval_00-00-00.000.jpg` … `000903_interval_00-23-40.000.jpg`); `29` contact sheets (`contact_sheets/contact_sheet_001.jpg`–`029.jpg`); `331`-row `dialogue_index.json` (no paired English); complete stream-copied Japanese stereo FLAC (`S02E03.complete-audio.flac`) |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:41.090` |

## 3. Entering state summary (carried forward strictly from `BW-E01`–`BW-E15`)

- **Championship Final Undecided at `15H` Climax (`BW-CT-024`, `BW-CT-025`, `BW-CL-0042`):** After **`高知・灘南体育女子`** (`Mizuho` & `Kaede`) defeated `香川` **`6&5`** in Day 6 SF Match 2 (Studio Continuity Error #1: Mizuho hit consecutive irons `S2` & `S3`, `Rule 22.2`), Raiō (`100%` Rule 22.3 compliant: `Eve = Odd`, `Aoi = Even`) leads the Day 7 National Doubles Championship Final: `1 UP` entering `9H` → `2 UP` after Aoi's `9H S2` Eagle `2` → `2 UP` thru `12H` (Aoi's `12H S3` stops dead motionless on the front-left cup lip for tap-in Birdie `4` halve) → `3 UP` thru `13H`–`14H` (after Mizuho's `13H` `8`-iron mishit). On **`15H 502Y Par 5`**, Nadaminami sits **`2オン`** (`Kaede S2`, Studio Continuity Error #2: odd-hole parity flip) and Eve holes **`S3`** via silent **`レインボー・ショット`** violent backspin (`Rule 13.2a(2)`) for **Eagle `3`**. **CRITICAL CLOSURE FIREWALL (`Rule 3.2`):** Because Mizuho's **`S3` Eagle putt is unplayed** (and Aisha's `22:58` phone still reads `RAIOH 3[up]`), Raiō holds minimum **`3 UP` dormie `3` (`16H`)**, while **`4&3` clinch remains `[Withheld / OPEN]`**.
- **Eve's Full Memory Recovery & Cliffhanger Parentage Bomb (`BW-CL-0038`, `BW-CL-0040`, `BW-CL-0035`):** **`天鷲一彦 = 穂鷹一彦`** is canonically locked as ONE person (`鳥海浩輔`, billed `天鷲一彦` in ED vs. `カズヒコ・ホダカ` in `C0292`; surname-shift legal mechanism `[Supported Inference / Mechanism Open]`), and Mizuho's origin is closed (`Kazuhiko` personally taught young Mizuho in Kōchi). On `15H S3`, Eve recovers her full pre-amnesia memories — **`イヴァンジェリン・バートン`** (`Barton`, `Burton` unverified variant), mother **`エリノア・バートン`** (`皆口裕子`), father **`カズヒコ・ホダカ`**, the `21:56` clinic bed with young Klein/Lily, blonde doctor & lateral skull X-ray, and brick-rooftop lessons — and discloses all three names aloud to shocked Aoi (`C0289`–`C0293`).
- **Dual Medical Thread, Amuro–Seira Conspiracy & Strict Paternity Firewall (`BW-CL-0033`, `BW-CL-0039`, `BW-CL-0043`):** Aoi cleared CT/MRI (`神経調節性失神` tentative; `3`-month checkups), yet Seira fears precocious onset (**`あの人は 二十歳過ぎてからだったのに`**) and Aoi suffered tinnitus/headache relapse on `15H S2`. **Reiya Amuro collapsed to his knees after `3` range swings** (witnessed by sling-wearing Kinue, `7/7` `100%` intact), Date raged Amuro opened `"Pandora's Box"`, Amuro flashed a silent **`"shh!"`** to Seira after `9H`, and Aoi's `12H` childhood memory **morphed vocally from Kazuhiko (`鳥海浩輔`) to Amuro (`古谷 徹`)** revealing young Amuro kneeling beside toddler Aoi. Exact clinical diagnoses, `あの人`, and **Aoi's biological paternity (`Kazuhiko` vs. `Amuro`)** stay strictly `OPEN`.
- **Overseas Threads & Longitudinal Counters (`BW-CL-0044`, `BW-CL-0006`):** At `The White Hart`, Klein warned **`イヴは恨みを買ったマフィアに 狙われてるのよ`** (no `"Catherine"` named in `BW-E15`); **Leo Millafoden** introduced smartphone-holding protégé **`アイシャ・カンバッタ`** (`芹澤 優`) as Eve's future opponent. Counters entering `BW-E16`: legible diegetic `[lion crest] Arios` = **`14`** (`0` present-day Japan); Rainbow Bullets = **`6/7`** (`1/7` `OPEN`; `レインボー・ショット` is distinct synthesis); Aoi `48`-in driver = absent; Kinue left-arm sling = **`7/7` intact**; `Evangeline F. Kimishima = Eve Aleon` firewall = **still unexploded** for Seira, Date, Nadaminami, Gōzō, and Kutsugi.

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E16-FC-01` | Immediately following `BW-E15`'s `15H` cliffhanger (`Eve`'s `Rainbow Shot` Eagle `3` vs. `Nadaminami`'s unplayed `S3` Eagle putt and `Eve`'s aloud disclosure of `イヴァンジェリン・バートン / エリノア・バートン / カズヒコ・ホダカ` to shocked `Aoi`), `BW-E16` directly depicts **the immediate emotional/interpersonal fallout between Aoi and Eve over Kazuhiko Hodaka / Eve's recovered parentage** AND **resolves the undecided `15H` / National Doubles Championship Final outcome (`BW-CT-025`)** (determining whether Raiō clinches `4&3` on `15H`, closes on `16H`–`18H`, or suffers a reversal/disruption). | High | `BW-E16` neither depicts Aoi's/Eve's immediate reaction to the `カズヒコ・ホダカ` parentage disclosure nor resolves the National Doubles Championship Final outcome (`BW-CT-025`). |
| `BW-E16-FC-02` | Following `BW-E15`'s dual medical/lineage crises (`Aoi`'s `15H` relapse, `Seira`'s `あの人は 二十歳過ぎてからだったのに`, `Amuro`'s `3`-ball collapse witnessed by `Kinue`, `Date`'s `"Pandora's Box"`, `Amuro`'s `"shh!"` to `Seira`, and the `Kazuhiko → Amuro` voice morph), `BW-E16` explicitly advances **AT LEAST ONE** of the following adult-generation secrets via dialogue or flashback: (a) **the identity/condition of Seira's `あの人`, Aoi's/Amuro's clinical diagnosis, or Kinue confronting/acting on Amuro's collapse**, (b) **the biological paternity, marital, or surname history linking `天鷲一彦 (= 穂鷹一彦)`, `エリノア・バートン`, `天鷲世良`, and `亜室麗矢`**, OR (c) **Seira, Gōzō, or Kutsugi explicitly reacting to Eve's recovered identity (`イヴァンジェリン・バートン`) or `Eve Aleon` / `Kazuhiko` connection**. | High | `BW-E16` delivers zero explicit dialogue or flashback advancement on (a) Aoi's/Amuro's diagnosis, Seira's `あの人`, or Kinue acting on Amuro's collapse, (b) the Kazuhiko–Eleanor–Seira–Amuro lineage/paternity/surname history, or (c) Seira/Gōzō/Kutsugi reacting to Eve's recovered identity or Kazuhiko connection. |
| `BW-E16-FC-03` | Following the National Doubles Championship Final resolution (or alongside its aftermath), `BW-E16` depicts **concrete competitive or institutional transition beyond high-school doubles** — such as trophy/ceremony aftermath, pro-tour / pro-test / international tournament pathways, Mizuho & Kaede's or Kōran's post-Final reaction, Raiō team/caddie changes, or **a direct institutional intervention by Gōzō Amawashi, Seira, Kutsugi, or Date** restricting or redirecting Eve's and/or Aoi's competitive access. | Medium | `BW-E16` contains zero post-Final aftermath, zero competitive/institutional transition beyond the `15H`–`18H` Final match, and zero new institutional restriction or redirection of Eve's or Aoi's access. |
| `BW-E16-FC-04` | Following `BW-E15`'s overseas setups (Klein's warning of Nafrece mafia pursuit and Leo introducing **`アイシャ・カンバッタ`** as Eve's future opponent) and carryover mysteries, `BW-E16` delivers **new screen time or concrete disclosure** on **AT LEAST ONE** of the following: (a) **Leo Millafoden and/or Aisha Khambatta**, (b) **Nafrece mafia retaliation, Rose Aleon, Vipère, Catherine, or Klein & Lily**, (c) **the exact cause of Eve's childhood fire/skull trauma (`21:56` clinic X-ray)**, OR (d) **Eve's 7th and final Rainbow Bullet color**. | Medium | `BW-E16` adds zero new screen time or concrete disclosure on Leo/Aisha, Nafrece mafia/Rose/Vipère/Catherine/Klein & Lily, Eve's childhood fire/skull injury cause, or the 7th Rainbow Bullet color. |
