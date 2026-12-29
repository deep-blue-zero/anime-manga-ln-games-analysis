---
title: "Birdie Wing — BW-E24 Checkpoint"
artifact_id: BW_E24_CHECKPOINT
artifact_type: episode_checkpoint
series: birdie-wing
episode: BW-E24
season_alias: S02E11
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Accepted transaction checkpoint and exiting canonical state for BW-E24 (S02E11)"
source_boundary: "BW-E01–BW-E24 (S01E01–S02E11) admitted"
created: 2026-12-13
last_updated: 2026-12-13
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E24 Checkpoint (`S02E11`: `『約束』`)

## 1. Witness Receipt, Deterministic Quarantine & Three-Role Isolation Audit

- **Witnesses & Hardware Execution:** `BW-E24-W01` (`Birdie Wing - S02E11.mkv`, `1,032,944,207` B, `1421.045 s`, `hevc Main 10` `1920x1080` `24000/1001 fps` `34,071` frames `SHA256=83507577…`, Japanese `Main FLAC 2.0` `48000 Hz` native 24-bit `68,210,160` stereo PCM frames `SHA256=605fafc4…`, Jimaku original Japanese SRT `entry 1437` `[NanakoRaws] BIRDIE WING Season 2 - 11 (1080p).srt` `297` cues at `offset = 0.0 s`, `CHAPTERS: []`) and `BW-E24-B01` (`553` kept `1080p` frames, `28` contact sheets, `1421.045 s` `48 kHz` stereo FLAC). Native RTX 3080 Ti NVDEC (`-hwaccel cuda`) executed with **`0` CUDA errors and `0` CPU fallbacks** across all three roles.
- **Deterministic Bounds & Tail Quarantine (`CH-06`, `PRESERVE-01`):** Cold Open `00:00:00.000`–`00:02:08.962` (`3,092` f) → OP `00:02:09.004`–`00:03:38.969` (`2,158` f, `0` title card inside OP) → Act A Pre-Title `00:03:39.010`–`00:05:41.466` → **late mid-Act A Title Card `『約束』` `00:05:41.508`–`00:05:43.969` (`60` f = `2.502 s`, skipped by 4 s bundle sampling)** → Main Body `00:05:44.010`–`00:22:09.954` (**zero eyecatch**) → ED `「君がいるから」` **`00:22:09.995`–`00:23:40.002` (`2,159` f = `90.048 s`)** → exact **`24` Moozzi2 10-bit studio-black frames (`00:23:40.044`–`00:23:41.003` = `1.001 s`)**, **zero C-part**, **zero `次回予告`**; native 24-bit FLAC tail **`last_nz = 68,109,351` (`1418.9448125 s`, `24b=(0,+1)`)** followed by **`100,808` exact digital-zero samples (`2.100167 s`)** *(footnote: `s16le` down-conversion truncates 5 LSB samples to `last_nz=68,109,346` / `100,813` zeros = `2.100271 s`)*.
- **Independent Multi-Agent Isolation (`blind_order_achieved: true`):**
  - **Principal & Integrator (`Gemini 4 Neon`, XHigh):** Full pass (`297/297` cues, `28/28` contact sheets, `10/10` continuous audio slices, `70+` native `1080p` NVDEC frames/crops/grids, `12` surgical `48 kHz` WAVs `s01`–`s11`, plus Stage 2 arbitration inspection of `cs27_3_4`/`cs27_3_5`, `cs27_2_1`, `cs12_4_2`, `cs09_2_2`, `scorecard_r1_r2_393_401`, `24_c0276a`/`25_c0276b`, `s2_w07`, `ed_05`/`ed_06`) frozen at `principal_e24_candidate.md` prior to opening any Specialist or Reviewer report. *(Audit transparency note `CH-09`: Specialist's completion summary arrived via system messaging during context-compaction recovery while Principal's final surgical WAV slices were running; cross-audit confirms zero copying — evidenced by independent Principal slips repaired under `CH-01`/`CH-03`/`CH-04`/`CH-09` — and `0` Specialist/Reviewer files were read before freezing.)*
  - **Independent Specialist (`bw_independent_specialist`, `Model: inherit`, fresh context):** `100%` blind forensic pass (`297/297` cues, `28/28` contact sheets, `10/10` audio, `29` `48 kHz` WAVs `w01`–`w28b`, `9` ED frames, `~75` NVDEC `1080p` frames/crops/grids, deterministic video/PCM scans) → `spec_e24_report.md`.
  - **Independent Critical Reviewer (`bw_critical_reviewer`, `Model: inherit`, fresh two-stage context):** Stage 1 blind witness audit (`297/297` cues, `28/28` contact sheets, `10/10` audio, `22` NVDEC grids, `77` `1080p` frames, `59` `48 kHz` 24-bit WAVs → unaltered `reviewer_blind_obs.md`) followed by Stage 2 adversarial arbitration (`29` native `1080p` frames, `3` `-copyts` ED-edge frames, `7` `48 kHz` 24-bit WAVs, native 24-bit vs. `s16le` PCM scan → `reviewer_e24_critique.md`, including `6` transparent self-corrections `SC-01`–`SC-06`).

## 2. Stage 2 Challenge & Reconciliation Ledger (`CH-01`–`CH-09` + `SC-01`–`06` + `PRESERVE-01`–`09`)

| ID | Summary of Challenge / Lock | Principal Arbitration & Disposition |
| --- | --- | --- |
| `CH-01` | **Exact `23`-role ED Cast (`2` Cards) & Key Staff — fixes `9` Principal post-compaction memory errors & `4` Specialist orthography typos** | **ADOPTED IN FULL:** Directly verified on `1:1` `1080p` `cs27_3_4_ed_cast1.jpg` & `cs27_3_5_ed_cast2.jpg`: fixed Principal's `6` wrong VAs (`早乙女イチナ: 藤田 咲`, `敷島零華: 池澤春菜`, `ミハエル・バートン: 坂詰貴之`, `アラン・ハーヴェイ: 牛山 茂`, `伊達明弘: 咲野俊介`, `天鷲剛三: 廣田行生`) + `3` child placeholders (`シャーロット: 松本沙羅`, `エミリィ: 関根有咲`, `ジェシカ: 咲々木 瞳`), and fixed Specialist's `4` typos (`神宮寺絹江`, `シャーロット`, `エミリィ`, `伊達明弘`). Lead with diegetic katakana **`カレン・ラパーナ`** (no on-screen Latin spelling). |
| `CH-02` | **`レインボー・バレット・バースト` (`BW-TQ-040`) already debuted in `BW-E21` — ALL 3 reports corrected** | **ADOPTED IN FULL:** Verified against `BW_E21_CHECKPOINT.md` & `BW_COMPETITIVE_STATE_LEDGER.md`. Logged as **post-injury redeployment (`BW-TQ-040`)**, preventing ledger duplication; ONLY Aoi's **`シャイニング・４８` (`BW-TQ-044`)** is strictly new. |
| `CH-03` | **Day 3 `Juha -4` (fixing Principal `-3`), full R1+R2 scorecard proof refuting Specialist's `C0076` rival math, & Seams #2–#3** | **ADOPTED IN FULL:** Directly verified on `cs09_2_2_lb_day3_start.jpg` (`2: -4 Juha Hamilail`) & `scorecard_r1_r2_393_401.jpg` (`R1 71` has `2` bogeys `4H`/`13H` + `6H` birdie + `16H` eagle = `-3` gross; `R2 68` bogey-free `4` birdies = `-4` gross → `139 [-5]` net, `-7` gross under-par, proving `C0076` `６アンダー` is a `+1`-stroke script-vs-graphics error). Adopted post-`16H` gray-shading bug (Seam #2) & Day 1 mirrored `46TH ST ANNLIES` grandstand (Seam #3). |
| `CH-04` | **Japanese watch-party schools wrong in BOTH Principal (`all Kōran`) & Specialist (`Raiou/Kagawa/Date`)** | **ADOPTED IN FULL:** Restored canonical `BW-E20` split: **Oikawa Kaede & Himekawa Mizuho = `灘南体育女子学園` (Nadaminami, Kōchi)**; **Iijima Kaoruko, Iseshiba Kuyō & Coach Date Akihiro (`伊達明弘`) = `香蘭女子` (Kōran)**. |
| `CH-05` | **`16` 1P pronouns (`Karen C0016 我ら`), `21` unmarked splits (restoring `C0276` Amane→Eve), & `C0287` Eve→Aoi** | **ADOPTED IN FULL:** Directly verified `C0276` (`葵！ 葵！`, Amane→Eve) on `24_c0276a`/`25_c0276b` + `s2_w07`, and `C0287` (`100%` Eve→Aoi) on `s10`, unifying all `16` 1P tokens & `21` unmarked single-cue splits (`+ C0155`, `C0047`/`C0090`). |
| `CH-06` | **Exact ED start `1329.995 s` (`2,159` f), `24`-f black = `1.001 s`, & native 24-bit vs. `s16le` PCM tail** | **ADOPTED IN FULL:** Directly verified `ed_05.jpg` (Act B) vs. `ed_06.jpg` (ED f1 `1329.995 s`), fixed Principal's `0.959 s` → `1.001 s`, and adopted native 24-bit FLAC truth (`last_nz=68,109,351`, `100,808` zeros = `2.100167 s`, footnoting `s16le` `68,109,346`/`100,813`). |
| `CH-07` | **Shared `"IV drip"` hallucination excised (`bedside reading lamp`), nested `3-Tier Arios` (`35/44/52`), & exact Kinue denominator** | **ADOPTED IN FULL:** Directly verified `cs27_2_1_amuro_kinue_5.jpg` & `cs12_4_2_amuro_kinue_1.jpg` — fixture is a **wall-mounted articulated bedside reading lamp** (zero IV stand/bag/tubing; inpatient hospitalization retained). Locked nested `BW-CL-0006` (**Tier 1 `35`[`36`], Tier 2 `44`[`45`], Tier 3 `52`[`53`/`54`; `51` sens.], Japan `0` [`16` eps]**) and exact Kinue streak (**`0/5` Kinue-present episodes `BW-E19, E20, E21, E23, E24` across `BW-E19`–`E24`, `BW-E22` absent**). |
| `CH-08` | **Silent `~1.5 s` Day 2 Vipère bar cameo (`04:44.8`–`04:45.5`) verified & excluded from `BW-E24-FC-03` `"substantive"` bar** | **ADOPTED IN FULL:** Directly verified `day2_vipere_bar_285s.jpg` (Vipère + `ニコラスの部下`, TV `15th Hole 455 yds Par 4`, `Evangeline Burton -1`); tightened `FC-03` to **narrow `CONFIRMED` via Reika `+5` speaking cut-miss ONLY** with mandatory strict **`DISCONFIRMED`** rival reading preserved. |
| `CH-09` | **Staging (`Michael/Alan` remote in study), sequence (`Reika → VISION → 『約束』 → Hotel`), Aoi `18H` tight stop, collapse timing, & audit note** | **ADOPTED IN FULL:** Fixed Principal gallery placement (`Michael/Alan` watch remotely in Michael's study), fixed sequence order, refined Specialist's `"lip-out"` to `"stops tight near pin"`, locked `20:22` sway → `20:27`–`20:30` face-down collapse, and logged compaction-messaging overlap transparently in §1. |
| `SC-01`–`06` & `PRESERVE-01`–`09` | **Reviewer S1 `6` transparent self-corrections & `9` unanimous locks** | **ALL `9` PRESERVED** cleanly across deep reading, source register, and series ledgers (`reviewer_blind_obs.md` kept `100%` unaltered). |

## 3. Verbatim Forecast Adjudication Summary (`BW_E24_ENTERING_FREEZE.md` §3)

| Forecast ID | Adjudication | Verbatim Evidence Summary |
| --- | --- | --- |
| `BW-E24-FC-01` | **`CONFIRMED`** (`3/3` prongs) | `(a)` `「月の女帝」` = **`ユーハ・ハミライル` (`Juha Hamilail`)**, `-10` plan & situational analysis; `(b)` live `全英オープン` play/boards across Days 1–3 *(Aisha/Hélène/Janet absent)*; `(c)` live **`シャイニング・４８` (`BW-TQ-044`)** debut + post-injury redeployment of **`BW-TQ-040`** (`CH-02`). |
| `BW-E24-FC-02` | **`CONFIRMED`** (`(a)` ONLY) | `(a)` Aoi's `17H` vertigo & `18H` double-collapse, monitored by Seira & inpatient Amuro (`0` IV drip `CH-07a`) + Kinue; `(b)` Eve elbow/Burst strain & `(c)` Ichina acting on Amane's secret **`NOT MET`**. |
| `BW-E24-FC-03` | **`CONFIRMED (NARROW — (c) Reika ONLY)`** *(strict rival: `DISCONFIRMED`)* | `(a)` `BW-CL-0039` & `(b)` `BW-CL-0046`/`0019` **`0%` met** (`100%` unbreached); `(c)` narrowly met via **Reika Shikishima's** `+5` cut-miss & 3-line concession (`C0051`–`C0053`), excluding Vipère's `~1.5 s` silent cameo (`CH-08`) and with `0` movement on all other dormant threads. |
| `BW-E24-FC-04` | **`CONFIRMED`** (`3/3` prongs) | `(a)` Eve's replacement `Arios` `1W` + nested `+1/+1/+3` (`+2` sens.) `Arios` objects (Japan `0` unbroken); `(b)` `C0025` confirms `BWM` win + Aoi **`16歳`** triply locked; `(c)` explicit Final-Day climax cliffhanger entering `BW-E25`. |

## 4. Exiting Canonical State & Handoff Boundary (Entering Series Finale `BW-E25` / `S02E12`)

- **Committed High-Water Mark (upon commit):** `BW-E24` (`S02E11`, `『約束』`).
- **Competitive & Access State:** `BW-CT-034a` (`BWM` win) upgraded to `[Character Testimony / Confirmed]` (`C0025`). **`BW-CT-035` (`全英オープン` `46TH ST ANNLIES`, `セント・アンリース・ゴルフコース`, Par `72`) OPEN at Day 3 `18H` Cliffhanger:** **Aoi (`-9` thru `17H`)** has collapsed twice on `18H` fairway (`20:27`–`20:30`, `22:06.0`) **without holing out** (`Rules 3.3c/5.6a/5.7/6.5` medical/DQ peril); **Eve (`-7` finished, solo 2nd)** awaits a Day 4 final twosome with Aoi (dual rival reconstructions of `17H`–`18H` preserved); **Juha Hamilail (`-6` thru `17H`, `ユーハ・ハミライル`)** shifted gears on `18H` tee with closing score `[Cut-Elided / Unfinished]`; **Reika Shikishima** missed the Day 2 cut (`+5`). **`BW-TQ-044`** (`シャイニング・４８`) active; **`BW-TQ-040`** (`レインボー・バレット・バースト`) redeployed post-injury with `0` strain depicted.
- **Epistemic Firewalls & Trackers Exiting `BW-E24`:**
  - **`BW-CL-0039` (`Aoi's Illness & Amuro Paternity`), `BW-CL-0046` (`ホダカ = 天鷲一彦`), `BW-CL-0019` (`Michael Barton`), `BW-CL-0067` (`Aisha Arios bag`), & Amane→Ichina `最後のゴルフ` secret:** **`100%` UNBREACHED** entering the series finale!
  - **Diegetic `Arios` (`BW-CL-0006`, nested `BW_E18`):** **Tier 1 = `35`** (`36` w/ separate `B18` bag), **Tier 2 = `44`** (`45`), **Tier 3 = `52`** (`53`/`54`; sensitivity **`51`** [`52`/`53`]); **Present-day physical Japan diegetic = `0` (`16`-episode unbroken streak `BW-E09`–`BW-E24`)**.
  - **Kinue Sling (`BW-CL-0059`):** **`0/5` sling-free Kinue-present episodes (`BW-E19, E20, E21, E23, E24` across `BW-E19`–`E24`, `BW-E22` absent)**; **Amuro** visibly inpatient (`0` IV drip `CH-07a`); **Aoi age (`BW-CL-0018`):** **`16歳`** triply locked (Eve Year-2 exact age & replacement `1W` acquisition `OPEN`).
  - **Next Cumulative Ledger IDs:** `BW-CT-036` / `BW-TQ-045` / `BW-AC-043` / `BW-PS-149` / `BW-RL-149` / `BW-E25-EV-001` / `BW-CL-0079`.
- **Next Permitted & Candidate Operation:** **`BW-E25` (`S02E12`)** — FINAL episode of the authorized `continuous_sequential` run (`BW-E01`–`BW-E25`).
