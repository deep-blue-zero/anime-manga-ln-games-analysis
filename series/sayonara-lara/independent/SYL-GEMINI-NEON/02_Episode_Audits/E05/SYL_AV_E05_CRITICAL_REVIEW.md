---
artifact_id: SYL_AV_E05_CRITICAL_REVIEW
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# *Sayonara Lara* (`さよならララ`) — Episode 05 (`第5話 ケーキのためなら死ねます！`)
## Independent Blind Critical Review (`av-critical-reviewer`)

- **Episode:** `E05` — `第5話 ケーキのためなら死ねます！`
- **Role:** Independent Blind Critical Reviewer (`av-critical-reviewer`)
- **Blind Isolation Attestation:** `blind_order_achieved: true`
  - Inspected **ONLY** Episode 05 read-only primary MKV (`[SubsPlease] Sayonara Lara - 05 (1080p) [AAA4ECFF].mkv`, `1440.032 s`), untouched E05 ABEMA Japanese CC SRT (`338` cues), E05 native `1080p` bundle stills, E05 diagnostic assets, and the four blind E05 drafts (`SYL_AV_E05_OBSERVATION_LOG_FROZEN.md`, `SYL_AV_E05_SPEC_A_CHARACTER.md`, `SYL_AV_E05_SPEC_B_LANGUAGE.md`, `SYL_AV_E05_SPEC_C_FORM.md`).
  - **ZERO** canonical repository files, **ZERO** prior-episode (`E01`–`E04`) or later-episode (`E06`–`E12`) audits/ledgers/media, and **ZERO** external summaries were opened.
- **Methodological Protocol:**
  - **Phase 1A (Uncontaminated Primary Inspection):** Directly extracted and inspected GPU-decoded (`-hwaccel cuda`) high-fps contact sheets, native `1080p` stills, and lossless PCM WAVs (`-vn -acodec pcm_s16le`) across `D1`–`D8` and 5 independent non-focal/ordinary-life passages *prior* to reading the four drafts.
  - **Phase 1B (Full Draft & SRT Interrogation):** Read all 338 cues of the untouched ABEMA JP CC SRT and all four blind drafts line by line, logging every factual collision, attribution error, overstatement, production confound, and dropped mundane detail.
  - **Phase 2 (Targeted Adversarial Verification):** Extracted second-pass `12 fps` strips, `180°`-rotated optical zooms, isolated lossless WAVs, and deterministic `wave`/`numpy` spectral band profiles to settle every disputed claim cleanly.
- **Calibrated Clock Convention:** Primary MKV timeline (`MM:SS` / `MM:SS.ss`). Untouched ABEMA JP CC SRT runs uniformly `+0.117 s` behind the MKV/CSV clock (`CSV - SRT` median `-0.117 s`, zero macro-drift). Verbatim on-screen E05 ED cast credits (`E05_ref_ed_cast_21m42.jpg`, `21:42`) govern all Japanese character names; zero voice actors are identified by ear.

---

## 1. Independent Primary-Source Inspection Receipt

### 1.1 Freshly Extracted GPU (`-hwaccel cuda`) Visual Assets (`01_Working_Media\E05\diag\rev_check_*`)
All 37 freshly generated visual verification assets below were decoded on the RTX 3080 Ti (`-hwaccel cuda`, zero CPU fallback) in batched `ffmpeg` runs and directly inspected via `read_file`:

| Category | Extracted Visual Asset (`diag\`) | MKV Window / Timestamp | Sampling / Processing | Verification Target |
|---|---|---|---|---|
| **D1** | `rev_check_D1_flash_11m23_11m30_6fps.jpg` | `11:23.0`–`11:30.0` | `6 fps` (`6×7` tile) | Broad window -> streetlamp -> rearview mirror progression |
| **D1** | `rev_check_P2_D1_11m25_11m28_12fps.jpg` | `11:25.00`–`11:28.42` | `12 fps` (`7×6` tile, `0.083 s/f`) | Exact frame durations & dark-gap separation across all 3 surfaces |
| **D2** | `rev_check_D2_op_car_00m41_00m44.jpg` | `00:41.0`–`00:44.0` | `1 fps` (`3×1` tile) | Daylight vehicle color & body silhouette in OP |
| **D2** | `rev_check_D2_car_11m12_11m16.jpg` | `11:12.0`–`11:16.0` | `1 fps` (`2×2` tile) | Night exterior car orientation & initial cabin cut |
| **D2** | `rev_check_D2_car_11m32_11m36.jpg` | `11:32.5`–`11:36.5` | `1 fps` (`2×2` tile) | Overhead rear green bodywork, plate `ん 99-99`, rack-focus moth |
| **D2** | `rev_check_D2_car_interior_11m14_11m23.jpg` | `11:14.0`–`11:23.0` | `1 fps` (`3×3` tile) | Full Kōta & Lisa cabin blocking and seatbelt directions |
| **D2** | `rev_check_D2_car_interior_20m53_21m01.jpg` | `20:53.5`–`21:01.0` | `1 fps` (`4×2` tile) | Steering column, GPS, Kōta cheek stitch, Starlight lead-in |
| **D2** | `rev_check_D2_car_interior_21m17_21m27.jpg` | `21:17.0`–`21:27.0` | `1 fps` (`5×2` tile) | Kōta RHD cabin layout (`21:18`), Lisa green dress & fin-ear |
| **D2** | `rev_check_D2_car_20m55_1080p.jpg` | `20:55.0` | Native `1080p` | Analog speedometer dial, left `R/L` stalk, GPS `西に進む` |
| **D2** | `rev_check_D2_car_21m20_1080p.jpg` | `21:20.0` | Native `1080p` | Lisa's dark-green red-belted dress facing monolith & bridge |
| **D2** | `rev_check_P2b_D2_cabin_11m15.jpg` | `11:15.5` | Native `1080p` | High-res OTS check: Kōta beside Mari's white fence (right seat) |
| **D2** | `rev_check_P2b_D2_lisa_11m19.jpg` | `11:19.0` | Native `1080p` | High-res Lisa left-shoulder seatbelt & left C-pillar window |
| **D3** | `rev_check_D3_c116_07m11_07m15.jpg` | `07:11.0`–`07:15.0` | `1 fps` (`2×2` tile) | Lip-sync proof of Ishiyama (`石山`) speaking Cue `#116` |
| **D3** | `rev_check_D3_c249_259_16m23_16m43.jpg` | `16:23.0`–`16:43.0` | `1 fps` (`5×4` tile) | Hirata elbow jab (`16:24`), Seta (`#256`), Lara (`#258`), Shinohara (`#259`) |
| **D3** | `rev_check_D3_c266_16m57_17m00.jpg` | `16:57.5`–`17:00.5` | `2 fps` (`3×2` tile) | Ema (`江万`) smiling in profile during Cue `#266` (`ウフフフ…`) |
| **D3** | `rev_check_P2_D3_c201_12m43_12m48.jpg` | `12:43.5`–`12:48.5` | `1 fps` (`5×1` tile) | Visual context of Cue `#200` (Musa) -> `#201` (Ichibe off-screen) |
| **D4** | `rev_check_D4_yoshiya_23m22_23m26_4fps.jpg` | `23:22.8`–`23:26.0` | `4 fps` (`4×4` tile) | Cut from living room (`23:23.05`) to Mari (`23:23.30`) |
| **D4** | `rev_check_P2b_D4_coda_mari_12fps.jpg` | `23:23.20`–`23:25.80` | `12 fps` (`6×6` tile) | Frame-exact proof of **Mari** lip-syncing `いい加減 飽きたわ` & `ん？` |
| **D5** | `rev_check_D5_star1_21m01_21m04_6fps.jpg` | `21:01.0`–`21:04.5` | `6 fps` (`5×5` tile) | Starlight #1 black-screen cutaway & monolith cut |
| **D5** | `rev_check_D5_star2_maw_21m12_21m17_6fps.jpg` | `21:12.0`–`21:17.5` | `6 fps` (`6×6` tile) | Starlight #2 & monolith crimson barbed vertical seam split |
| **D5** | `rev_check_D5_crash_21m26_21m33_6fps.jpg` | `21:26.5`–`21:33.0` | `6 fps` (`6×7` tile) | Lisa scream, Kōta shadow/flinch, aerial cutaway before car contact |
| **D5** | `rev_check_P2_D5_star1_12fps.jpg` | `21:01.50`–`21:03.50` | `12 fps` (`6×4` tile) | Sub-second onset/offset of Starlight #1 on solid black |
| **D5** | `rev_check_P2_D5_star2_12fps.jpg` | `21:12.50`–`21:15.00` | `12 fps` (`6×5` tile) | Sub-second onset/offset of Starlight #2 on solid black |
| **D5** | `rev_check_P2b_D5_lisa_18m56.jpg` | `18:56.0` | Native `1080p` | Lisa's dark-green dress collar & red-rimmed yellow-green irises |
| **D5** | `rev_check_P2b_D5_lisa_18m58.jpg` | `18:58.0` | Native `1080p` | Lara's blue irises ALSO bearing red-rimmed white highlight + fin-ear |
| **D6** | `rev_check_D6_bedroom_23m38_23m44.jpg` | `23:38.0`–`23:44.0` | `1 fps` (`3×2` tile) | Bedroom calendar `24` -> Grace aquarium macro transition |
| **D6** | `rev_check_D6_bedroom_23m39_1080p.jpg` | `23:39.5` | Native `1080p` | Wall calendar `24`, glowing cyan tank, coral sculpture, fishbowl |
| **D6** | `rev_check_D6_bedroom_23m42_1080p.jpg` | `23:42.5` | Native `1080p` | Macro close-up of Grace the goldfish in lit tank |
| **D6** | `rev_check_D6_crater_23m50_23m59_1fps.jpg` | `23:50.0`–`24:00.0` | `1 fps` (`5×2` tile) | Police crater wide -> plate & rose pan -> blue `つづく` |
| **D6** | `rev_check_P2_D6_rose_strobe_23m52_23m58_2fps.jpg` | `23:52.5`–`23:58.0` | `2 fps` cropped zoom | Proves crater close-up settles into static painted frame (`23:54`–`23:57`) |
| **D6** | `rev_check_P2_D6_coda_cuts_23m37_24m00.jpg` | `23:37.5`–`24:00.0` | `1 fps` (`6×4` tile) | Exact coda shot boundaries (`23:44.0` bridge cut, `23:57.5` `つづく`) |
| **D7** | `rev_check_D7_hug_23m27_23m38.jpg` | `23:27.0`–`23:38.0` | `1 fps` (`4×3` tile) | Lara lunge/clinging hug & Mari's non-reciprocated arms-down posture |
| **D7** | `rev_check_P2_D7_situps_23m12_23m19_2fps.jpg` | `23:12.0`–`23:19.0` | `2 fps` (`5×3` tile) | Confirms Mari's barefoot sit-ups on red zabuton cushion |
| **D8** | `rev_check_D8_camera_03m46_1080p.jpg` + `rev_check_P2_D8_camera_rot180_zoom.jpg` | `03:46.3`–`03:46.5` | `1080p` + `180°` rot/zoom | Settles camera badge as **`SIGA 5D`** (sharp `5`, Canon `5D` parody) |
| **D8** | `rev_check_D8_monolith_10m58_1080p.jpg` | `10:58.4` | Native `1080p` | Confirms monolith silhouette above night Lake Biwa Bridge |
| **D8** | `rev_check_D8_cash_16m51_1080p.jpg` + `rev_check_P2_D8_payday_16m43_16m54.jpg` | `16:43.0`–`16:54.0` | `1080p` + `1 fps` (`4×3`) | Proves Lara holds **7 × ¥10,000 bills (`7万円`)**, not 6 |
| **D8** | `rev_check_D8_office_hold_14m18_14m36.jpg` + `rev_check_P2_D8_office_exact_14m18_14m38.jpg` | `14:18.0`–`14:38.0` | `0.5 fps` & `1 fps` | Confirms 17s reflection hold (`14:19`–`14:35`), Seta's anatomical left shoulder |
| **D8** | `rev_check_D8_sunset_hold_19m05_19m30.jpg` + `rev_check_P2_D8_sunset_exact_19m04_19m32.jpg` | `19:04.0`–`19:32.0` | `0.36 fps` & `1 fps` | Confirms 24s sunset monolith hold (`19:06`–`19:29`) + passing moped (`~19:11`) |
| **NF1–5** | `rev_check_NF1_bedroom_01m49_01m57.jpg`, `rev_check_NF2_resume_02m38_1080p.jpg`, `rev_check_P2b_NF2_resume_02m36.jpg`, `rev_check_P2b_NF2_resume_02m40.jpg`, `rev_check_NF3_lockers_06m03_1080p.jpg`, `rev_check_NF4_medaka_10m10_10m14.jpg`, `rev_check_NF4_timecard_10m42_1080p.jpg`, `rev_check_NF5_darkroom_18m07_1080p.jpg`, `rev_check_NF5_bday_18m31_1080p.jpg`, `rev_check_P2_NF5_bday_18m28_18m33_2fps.jpg`, `rev_check_NF5_livingroom_23m18_1080p.jpg` | Non-focal spans (`01:49`–`23:18`) | Native `1080p` & `1–2 fps` | Independent mundane/supporting-character checks (tablet, resume, lockers, medaka, darkroom, birthday board, living room) |

### 1.2 Lossless PCM WAVs Directly Auditioned (`-vn -acodec pcm_s16le`, Zero `-hwaccel cuda`)
- **Freshly extracted & auditioned (14 WAVs):**
  - `rev_check_D4_c016_02m05_02m15.wav` (`02:05`–`02:15`, Mari `#016` `エアポッズプロ`)
  - `rev_check_D3_c116_07m08_07m20.wav` (`07:08`–`07:20`, Ishiyama `#116` `愛想ないやろ`)
  - `rev_check_D4_c151_08m56_09m06.wav` (`08:56`–`09:06`, Seta `#151` `使うかな`)
  - `rev_check_D4_c197_12m26_12m36.wav` (`12:26`–`12:36`, Ishiyama `#197` `押し間違えたら`)
  - `rev_check_D8_M9_14m08_15m54.wav` (`14:08`–`15:54`, `M9` uninterrupted 100s solo guitar bridge)
  - `rev_check_D3_c249_259_16m22_16m46.wav` (`16:22`–`16:46`, elbow jab `#249`, Hirata/Ishiyama/Musa/Seta/Lara/Shinohara + background rant)
  - `rev_check_D3_D4_c266_yakiniku_16m55_17m15.wav` (`16:55`–`17:15`, Ema `#266` chuckle + Lara yakiniku `これおいしいわね！`)
  - `rev_check_D4_coda_23m20_23m30.wav` (`23:20`–`23:30`, post-`#334` coda speech & breaths)
  - `rev_check_P2_D3_c266_zoom_16m57_17m02.wav` (`16:57`–`17:02`, isolated Ema chuckle)
  - `rev_check_P2_D3_c201_12m42_12m49.wav` (`12:42`–`12:49`, isolated Ichibe `#201`)
  - `rev_check_P2_D4_coda_zoom_23m20_23m27.wav` (`23:20`–`23:27`, isolated Makoto `ん？` + Mari `いい加減 飽きたわ` + Mari `ん？`)
  - `rev_check_P2_D4_yoshiya_ref_01m50_01m54.wav` (`01:50`–`01:54`, Yoshiya voice-timbre reference)
  - `rev_check_P2_D1_shimmer_zoom_11m23_11m30.wav` (`11:23`–`11:30`, isolated 3-pulse magenta shimmer SFX + `2–8 kHz` spectral profile)
  - `rev_check_P2_D8_grace_07m30_07m54.wav` (`07:30`–`07:54`, Grace tank filter + memory chimes + Mari `知らんけど`)
- **Existing E05 lossless WAVs directly re-auditioned (3 WAVs):**
  - `E05_wav1_lisa_window_11m12_11m34.wav` (`11:12`–`11:34`)
  - `E05_wav2_monolith_crash_20m58_21m34.wav` (`20:58`–`21:34`)
  - `E05_wav4_reunion_sirens_23m10_23m59.wav` (`23:10`–`23:59`, plus deterministic `600–1200 Hz` siren-band profile)

### 1.3 Native `1080p` Bundle & Existing Diagnostic Stills Directly Inspected (32 Stills)
- **Bundle `SL_ep05_screenshots/` (25 native `1080p` stills):** `000237`, `000636`, `000656`, `000658`, `000660`, `000662`, `000665`, `000668`, `000793`, `000806`, `000945`, `000964`, `000967`, `001010`, `001065`, `001094`, `001145`, `001148`, `001173`, `001185`, `001307`, `001308`, `001319`, `001321`, `001338`.
- **Existing `diag\` assets audited directly (7 stills):** `E05_ref_timecard_10m44.jpg`, `E05_ref_photo_bday_18m31.jpg`, `E05_ref_ed_cast_21m42.jpg`, `specB_coda_2323_yoshiya.png`, `specB_coda_2325_6_post334.png`, `specB_staff_0552_shinohara.png`, `specB_staff_0903_timecards.png`.

### 1.4 Verbatim E05 On-Screen Cast Credits (`E05_ref_ed_cast_21m42.jpg`, `21:42`)
- **Left (`キャスト`):** `ララ` (`菱川花菜`), `茉里` (`川石奈奈`), `グレイス` (`深見梨加`), `リサ` (`津田美波`), `コータ` (`山本和臣`), `祥弥` (`大野智敬`), `誠` (`真殿光昭`), `江万` (`住友七絵`).
- **Right:** `瀬田` (`福田賢二`), `篠原` (`小林 都`), `石山` (`海渡 翼`), `市辺` (`岡本美歌`), `武佐` (`長谷川 禄`), `平田` (`吉川りり`).

---

## 2. Adversarial Verification & Adjudication (`D1`–`D8`)

### Summary Adjudication Matrix

| ID | Focus Window | Core Question | Verdict | Drafts Upheld | Drafts Corrected / Refined | Status |
|---|---|---|---|---|---|---|
| **`D1`** | `11:21`–`11:32` | Magenta window flash, rearview sweep & shimmer SFX sync | **3 discontinuous magenta hops** (window -> streetlamp -> mirror) locked to **3 discrete crystalline shimmer pulses** (`11:25.3`–`11:28.3`); zero traffic noise | **Principal** (core AV event & refutation of mundane headlights) | **Spec A & C** (1 fps missed hops & SFX; mundane flash/taillight hypotheses refuted); **Principal** (refine "sweeps smoothly" -> 3 discontinuous surface hops with dark gaps; mechanism stays `GENUINELY_OPEN`) | **`RESOLVED` (facts) / `REMAINS_OPEN` (mechanism)** |
| **`D2`** | `11:12`–`11:36` & `20:54`–`21:29` | Vehicle color/make, RHD/LHD layout & seating | **Dark pine-green unbadged 2-door coupe** (RHD); **Kōta in right driver's seat** in BOTH scenes; **Lisa in front-left passenger seat** at `11:15`–`11:28`; analog dial speedometer | **Spec C** (green coupe); **Principal** (Kōta in driver's seat at `11:15` & `20:54`) | **Principal** (corrected "black BMW" -> dark green unbadged coupe; "back seat" -> front-left OTS unsupported; "digital speedometer" -> analog dial); **Spec A** (corrected Kōta in "passenger seat" at `11:15`) | **`RESOLVED`** |
| **`D3`** | `07:12`, `12:44`, `16:23`–`16:42`, `16:58` | Contested speaker & action attributions (`#116`, `#201`, `#249`–`#259`, `#266`) | `#116` = **Ishiyama**; `#201` = **Ichibe**; `#249` = **Ishiyama elbow-impact grunt**; `#250–251`/`#254–255` = **Hirata**; `#252` = **Ishiyama**; `#253` = **Musa**; `#256` = **Seta**; `#258` = **Lara**; `#259` = **Shinohara**; `#266` = **Ema** | **Spec A & B** (`#116`, `#249`–`#259`, `#266`); **Spec B** (`#201`); **Principal** (`#256`–`#259` & Ishiyama rant) | **Principal** (corrected `#116` `篠原`->`石山`, `#201` `篠原`->`市辺`, `#250–251` `篠原`->`平田`, `#266` Lara->`江万`) | **`RESOLVED`** |
| **`D4`** | `02:08`, `09:00`, `12:30`, `17:08`, `23:23`–`23:25` | Tier 1 subtitle divergences & Tier 4 uncaptioned speech | All 3 Tier 1 (`#016`, `#151`, `#197`) & `17:08` yakiniku line **CONFIRMED**; post-`#334` `いい加減 飽きたわ` & `ん？` **CONFIRMED REAL BUT SPOKEN BY MARI ON SCREEN, NOT YOSHIYA** | **Spec B** (all 3 Tier 1, `17:08` Lara line, existence of post-`#334` uncaptioned lines); **Principal** (`#016`) | **Spec B (MAJOR CORRECTION):** Both stills (`specB_coda_2323_yoshiya.png`, `specB_coda_2325_6_post334.png`) show **MARI**, not Yoshiya; 12 fps lip-sync proves Mari speaks `いい加減 飽きたわ` (`23:23.62`–`23:24.53`) + female `ん？` (`23:25.1`), while Makoto utters quiet male `ん？` at `~23:23.1` | **`RESOLVED`** |
| **`D5`** | `21:01`–`21:33` | Climax 12 fps Starlights, car impact cutaway, somatic markers & causality | Both Starlights are **solid-black cutaways** (not emerging from Lara's body); **car NOT visible being struck** at `21:29.67`+; Lisa dark-green dress & no tongue suture; **red-rimmed iris highlight is a series-wide design convention (incl. Mari & Lara!)**; Lisa terror genuine | **Spec C** (Starlights on black, center-span strike); **Spec A** (Lisa no tongue suture, Kōta cheek stitch, fin-ears); **All 4** (causality `GENUINELY_OPEN`, Lisa terror real) | **Principal** (corrected Starlights "erupting from eyes/chest" -> black cutaways; Lisa "pale dress" -> dark-green dress); **Spec A** (bounded "smashing onto Kōta's car" -> cutaway before contact; corrected red-rimmed iris highlight confound) | **`RESOLVED` (facts) / `REMAINS_OPEN` (causality)** |
| **`D6`** | `23:38`–`24:00` | Rose color, calendar `24`, plate color, siren bridge, Kōta's fate | Calendar **`24`** confirmed; **white plate with green text** (`ん 99-99`); crater close-up (`23:54`–`23:57`) is a **static painted frame** (white rose with 2 static magenta petal accents); siren L-cut creeps in `~23:42.5` -> jumps `+7–10 dB` at `23:44.0` cut; Kōta's fate `GENUINELY_OPEN` | **Principal** (calendar `24`, white-and-pink visual pixel note); **Spec A & C** (white rose base, siren L-cut); **All 4** (Kōta fate `GENUINELY_OPEN`) | **Principal** (corrected "black license plate" -> white plate w/ green text); **Spec C** (corrected "pulsing strobe" at `23:52`–`23:57` -> static held frame; active pulsing is `23:44`–`23:51`) | **`RESOLVED` (facts) / `REMAINS_OPEN` (rose accents & fate)** |
| **`D7`** | `23:12`–`23:38` | Post-ED hug blocking, barefoot sit-ups, uncaptioned `うっ`, Lara–Mari framing | Barefoot sit-ups on red zabuton (`23:13`–`23:15`), Mari's non-reciprocated arms-down tolerance (`001319`), and Mari's uncaptioned `うっ` (`23:30.5`–`23:31.5`) all **CONFIRMED**; romantic vs. platonic strictly `GENUINELY_OPEN` | **Spec A** (barefoot sit-ups, blocking, `GENUINELY_OPEN` framing); **Principal** (Mari's uncaptioned `うっ`) | **No factual errors;** reinforced counterexamples against romantic over-reading (`17:47`–`18:21` collective human focus, `001319` arms-down posture) | **`RESOLVED` (facts) / `REMAINS_OPEN` (classification)** |
| **`D8`** | Multi-scene | Camera badge, `11:04` setting, `10:58` monolith, payday cash, rings/crosses, formal holds & `M9` | **`SIGA 5D`**; `11:04` = **night lakeside pergola**; `10:58` monolith **CONFIRMED**; payday = **7 × ¥10,000 (`7万円`)**; rings & cross **ABSENT** diegetically; `14:19` 17s hold, `19:06` 24s hold (+ passing moped `~19:11`), & `M9` 100s bridge **CONFIRMED** | **Principal & Spec A** (`SIGA 5D`); **Principal & Spec C** (`10:58` monolith); **Spec A & C** (no diegetic rings/cross); **Spec C** (17s/24s holds & `M9`) | **Spec C** (corrected `SIGA SD` -> `SIGA 5D`; `000806` "right shoulder" -> Seta's anatomical left shoulder; `6` bills -> `7`); **Spec B** (corrected `11:04` "Alone in her room" -> lakeside pergola); **Spec A** (corrected `6万円` -> `7万円`) | **`RESOLVED`** |

---

### Detailed Evidence Analysis (`D1`–`D8`)

#### `D1` — Magenta/Pink Window Flash, Streetlamp & Rearview-Mirror Sweep (`11:21`–`11:32`)
- **Primary Evidence (`OBSERVED [FRM-HI]/[AO]`):**
  - `12 fps` strip `rev_check_P2_D1_11m25_11m28_12fps.jpg` (`11:25.00`–`11:28.42`, `0.083 s/frame`) and `6 fps` strip `rev_check_D1_flash_11m23_11m30_6fps.jpg` establish three **spatially and temporally discontinuous** magenta-pink light events across three luminous/reflective surfaces, with ZERO illumination on the stucco wall between them:
    1. **Upstairs window (`11:25.33`–`11:25.75`, ~`0.42 s`):** A vertical magenta light enters the left pane (`11:25.33`), floods both window panes saturated pink-magenta (`11:25.42`–`11:25.50`), and recedes upward-right (`11:25.58`–`11:25.75`).
    2. **Dark gap #1 (`11:25.83`–`11:26.50`, `0.75 s`):** Window returns completely to normal warm amber; streetlamp remains normal white.
    3. **Streetlamp glass cube (`11:26.58`–`11:27.00`, ~`0.42 s`):** The exterior cubic streetlamp globe to the right of the window turns luminous magenta-pink and fades back to white.
    4. **Dark gap #2 (`11:27.08`–`11:27.50`, `0.50 s`):** Both window and streetlamp are completely normal.
    5. **Rearview mirror (`11:27.58`–`11:28.17`, ~`0.58 s`):** On the hard cut to Lisa's rearview mirror (`11:27.58`), a magenta wash floods the mirror glass and a curved pinkish-white wavefront sweeps cleanly left-to-right across Lisa's reflected eye (`11:27.67`–`11:28.08`), exiting the right rim at `11:28.17`. Lisa blinks once at `11:28.50`.
  - **Acoustic Synchronization (`rev_check_P2_D1_shimmer_zoom_11m23_11m30.wav` & `E05_wav1`):** Direct lossless audition plus deterministic `2000–8000 Hz` FFT band profiling reveals **three discrete crystalline-metallic synth shimmer pulses** (`-48.8 dB` peak at `11:25.75`, `-48.8 dB` at `11:27.00`, `-49.4 dB` at `11:28.25`, separated by `-57.4 dB` and `-62.3 dB` valleys, before dropping to `-66.2 dB` floor at `11:29.50`). Each acoustic shimmer pulse locks directly onto one visual magenta hop (`window -> streetlamp -> mirror`). There is **zero passing-vehicle engine or tire-pass noise** during `11:23`–`11:30` (engine/pull-away occurs only at `11:31`–`11:34` as Lisa & Kōta's own coupe departs).
- **Adjudication & Epistemic Boundary:**
  - **Principal UPHELD** on the core audiovisual finding and on ruling out mundane passing headlights; **Principal REFINED** on wording ("sweeps smoothly across... window, past the exterior streetlamp" overstates spatial continuity—the phenomenon hops discontinuously across three glass/luminous surfaces with `0.50–0.75 s` normal gaps in between).
  - **Specialists A & C CORRECTED** on their `1.0 fps`-limited competing hypotheses (interior `写ルンです` camera flash, TV shift, brake/tail lights): none can account for discontinuous pink flashes jumping from a second-story window -> exterior streetlamp -> interior rearview mirror synced to three non-realistic crystalline shimmer pulses.
  - **Strict `GENUINELY_OPEN` Boundary:** Ruling out mundane light sources does **not** identify the in-world supernatural mechanism (e.g., resonance/detection from inside the house vs. stylized audiovisual motif accompanying Lisa's vow). E05 offers zero verbal explanation; mechanism remains strictly `GENUINELY_OPEN`.

#### `D2` — Vehicle Color/Model (`滋賀305 ん 99-99`) & Seating Layout (`11:12`–`11:36` vs. `20:54`–`21:29`)
- **Primary Evidence (`OBSERVED [FRM]`):**
  - **Color & Make:** OP daylight (`rev_check_D2_op_car_00m41_00m44.jpg`, `00:41`–`00:42`), night side profile (`000660`, `11:12`), and overhead rear (`000668`, `11:32`) all prove the vehicle is a **dark pine/forest-green 2-door boxy European-style coupe** (`滋賀305 ん 99-99`). Although the silhouette evokes a classic late-1970s/1980s BMW E24 6-Series / E30 coupe, **no BMW roundel emblem is drawn anywhere** on the hood, trunk, or steering wheel hub.
  - **RHD/LHD Geometry & Seating:**
    - At `21:18` (`001173`, `rev_check_D2_car_interior_21m17_21m27.jpg`), Kōta grips the steering wheel directly behind the rounded dashboard instrument dome; immediately beyond the dome on Kōta's **far (right) side** are the **right A-pillar, right door window, and curved right-side ceiling assist grab-handle** (cars mount assist grips over side door windows, never windshields). That proves geometrically that the car is **Right-Hand Drive (RHD)** (standard Japanese configuration; the left-side `R/L` turn-signal stalk in `001145` is standard on Japanese-market RHD German imports).
    - At `11:12` (`000660`), the coupe is parked facing **left**, placing Mari's white gate/house wall immediately along the **right side** of the car. In `11:15` (`rev_check_P2b_D2_cabin_11m15.jpg`), Kōta sits directly beside the right-side window with Mari's white gate visible outside behind him and his seatbelt running over his right shoulder -> **Kōta is unequivocally in the right-hand (driver's) seat**.
    - Foreground Lisa occupies the **left-hand (front passenger) seat**: standard over-the-shoulder framing from behind the front-left seat places her blue head lower-right foreground (`11:15`), her frontal shot (`rev_check_P2b_D2_lisa_11m19.jpg`, `11:19`) shows her grey seatbelt over her left shoulder beside the left rear quarter window/C-pillar, and the overhead rear glass view (`000668`, `11:32`) shows no occupant in the rear seat.
    - At `20:54` (`001145`, `rev_check_D2_car_20m55_1080p.jpg`), the speedometer is an **analog needle dial** (not digital!) with markings `60–180` and its red needle pointing near `~40–45 km/h` (and GPS reading `↑ 西に進む`).
- **Adjudication:**
  - **Specialist C UPHELD** on "green coupe".
  - **Principal UPHELD** on Kōta occupying the driver's seat in both scenes, but **CORRECTED** on three factual slips: (1) "black BMW" -> dark pine-green unbadged coupe; (2) Lisa speaking "from the back seat" (`E05-OBS-008`) -> unsupported (`11:15` OTS framing + `000668` indicate front-left passenger seat); (3) "digital speedometer" (`E05-OBS-014`) -> analog dial speedometer.
  - **Specialist A CORRECTED** on placing Kōta in the "passenger seat" at `11:12`–`11:15` (misreading RHD layout / rearview-mirror reflection at `11:28`).

#### `D3` — Contested Speaker & Action Attributions (`#116`, `#201`, `#249`–`#259`, `#266`)
- **Cue `#116` (`07:12`, `ごめんな 店長 愛想ないやろ`):** `rev_check_D3_c116_07m11_07m15.jpg` + `rev_check_D3_c116_07m08_07m20.wav` show the wavy center-parted brown-haired male baker in a tall chef toque opening his eyes and speaking on camera beside Lara in a clear young male Kansai voice. At `16:28`, Hirata explicitly names this exact character **`石山` (Ishiyama)**. **Specialists A & B UPHELD; Principal (`篠原`) CORRECTED.**
- **Bonus Discrepancy — Cue `#201` (`12:44`, `ララさん！桃 早くむかないと……！`):** Isolated WAV `rev_check_P2_D3_c201_12m42_12m49.wav` confirms a bright, high young female Standard-Japanese voice (`市辺`, Ichibe), NOT Shinohara's calm lower register. **Specialist B UPHELD; Principal (`篠原`, line 110) CORRECTED.**
- **Cluster `#249`–`#259` (`16:23`–`16:42`):** Directly verified via `rev_check_D3_c249_259_16m23_16m43.jpg` + `rev_check_D3_c249_259_16m22_16m46.wav` + `specB_staff_0552_shinohara.png` + `000964`:
  - `#249` (`16:24.1`, SRT `フン`): Center green-beret woman (**`平田` Hirata**) visibly jabs her left elbow straight into Ishiyama's ribs (`Tile 2`, `16:24`); Ishiyama winces and emits a choked impact grunt (`ぐっ`/`あっ`), NOT a smug nasal `フン`. **Specialists A & B UPHELD.**
  - `#250`–`#251` (`あんなんよくあるし 大丈夫よ / 石山なんか…`) & `#254`–`#255` (`そうそう! あんたクリームよく混ぜへんから`): Visually & vocally **`平田` (Hirata)**. **Specialists A & B UPHELD; Principal (`篠原`) CORRECTED.**
  - `#252` (`16:30`, `え?`): Indignant off-screen male yelp from **`石山` (Ishiyama)** over Lara's held shot. **Specialists A & B UPHELD** (CSV `MUSA` corrected).
  - `#253` (`16:31`, `よう焦がしてた…`): Deep deadpan male **`武佐` (Musa)**. **Specialists A & B UPHELD.**
  - `#256` (`はよ着替えてき` -> **`瀬田`**), `#258` (`はい!` -> **`ララ`**), `#259` (`そろそろ歓迎会 せんとね……` -> **`篠原`**, short-haired senior staffer verified at `05:52` & `17:10` `000964`): **Principal, Specialist A, and Specialist B ALL UPHELD** against CSV's `ISHIYAMA` overlap cascade.
  - `16:35`–`16:42` uncaptioned background rant: Clearly audible underneath `#256`–`#259` (`俺/いや完璧なんで… この前もな… なら見せましょうか… ほらやってみて…`). **Principal & Specialist B UPHELD.**
- **Cue `#266` (`16:58`, `ウフフフ…`):** `rev_check_D3_c266_16m57_17m00.jpg` shows **`江万` (Ema)** smiling warmly in right-facing profile across `16:57.5`–`17:00.5`, and isolated WAV `rev_check_P2_D3_c266_zoom_16m57_17m02.wav` confirms a soft, mature chuckle (`うふふふ…`) trailing off Mari's `無駄遣いすんな` (`16:59.2`–`17:00.6`). **Specialists A & B UPHELD; Principal (Lara) & CSV (`MARI`) CORRECTED.**

#### `D4` — Tier 1 `SUBTITLE_DIVERGENCE_SUSPECTED` & Tier 4 Uncaptioned Speech Audit
- **Tier 1 Genuine Divergences (ALL 3 INDEPENDENTLY UPHELD on fresh lossless PCM WAVs):**
  1. **`#016` (`02:08`, Mari, `rev_check_D4_c016_02m05_02m15.wav`):** Clear voiceless bilabial plosive **`エアポッズプロ`** (`/p/`) vs. untouched ABEMA SRT typo `エアボッズプロ......` (`/b/`). **Principal & Specialist B UPHELD.**
  2. **`#151` (`09:00`, Seta, `rev_check_D4_c151_08m56_09m06.wav`):** Distinct non-past **`やっぱり こっち使うかな`** (`つかうかな`) vs. SRT volitional `使おかな`. **Specialist B UPHELD.**
  3. **`#197` (`12:30`, Ishiyama, `rev_check_D4_c197_12m26_12m36.wav`):** Crisp 2-mora compound stem **`このボタン押し間違えたら`** (`おしまちがえたら`) vs. SRT omission `このボタン間違えたら`. **Specialist B UPHELD.**
- **Tier 4 Yakiniku Line (`17:08`–`17:10`, `rev_check_D3_D4_c266_yakiniku_16m55_17m15.wav`):** Over the `M10` vocalise and restaurant walla, Lara's bright high voice distinctly exclaims **`これおいしいわね！`**. **Specialist B UPHELD.**
- **Tier 4 Post-`#334` Coda (`23:23.0`–`23:25.8`) — MAJOR CORRECTION ON SPECIALIST B (Character Misidentification + Lip-Sync Re-Attribution):**
  - **What is UPHELD:** Both uncaptioned utterances flagged by Specialist B — **`いい加減 飽きたわ`** (`23:23.6`–`23:24.6`) and **`ん？`** (`~23:25.1`) — are **100% genuinely audible** on lossless PCM (`rev_check_P2_D4_coda_zoom_23m20_23m27.wav`) and omitted from the ABEMA SRT.
  - **What is MATERIALLY CORRECTED:** Specialist B attributed both utterances to **Yoshiya (`祥弥`)**, citing *"while his mouth is visibly open (`23:23.8`, `specB_coda_2323_yoshiya.png`), followed by a quiet puzzled male `ん？` (`~23:25.x`) right before he lifts his eyes in alarm toward Lara (`23:25.6`, `specB_coda_2325_6_post334.png`)"*. Direct visual inspection of both of Specialist B's own PNGs plus our `12 fps` strip (`rev_check_P2b_D4_coda_mari_12fps.jpg`, `23:23.20`–`23:25.80`) proves **the character on screen in BOTH frames is `茉里` (Mari — short black hair, black T-shirt, seated before the brown tansu chest with blue trophy box finishing her sit-ups), NOT blonde `祥弥` (Yoshiya, who remains slumped at the kitchen table in the preceding shot `23:23.20`)!**
  - **Frame-Exact Audio-Visual Reconstruction (`rev_check_P2b_D4_coda_mari_12fps.jpg` + `rev_check_P2_D4_coda_zoom_23m20_23m27.wav` + `E05_wav4` band envelope):**
    1. `23:20.0`–`23:22.0`: **Makoto** (`お〜 ララちゃん おかえり〜`, `#333`).
    2. `23:21.0`–`23:23.0`: **Yoshiya** in kitchen (`えー また鍋なん！？`, `#334`).
    3. `~23:23.0`–`23:23.3`: **Makoto** on the couch (right before the `23:23.28` cut, noticing Lara walk silently past him) utters a quiet, close-mic **male `ん？`** (missed by Specialist B).
    4. `23:23.28`: Cut from living room to **Mari** lowering her hands from her sit-up.
    5. `23:23.62`–`23:24.53`: **Mari** speaks **`いい加減 飽きたわ`** ON CAMERA in frame-exact two-phrase lip-sync: mouth opens `23:23.62`–`23:23.78` (`いいかげん`, `-33.5 dB`), closes cleanly `23:23.87`–`23:23.95` (inter-word valley `-44.5 dB`), reopens `23:24.03`–`23:24.45` (`あきたわ`, `-33.8 dB`), and closes cleanly `23:24.53` — deadpan seconding Yoshiya's hotpot complaint in her flat low Kansai alto!
    6. `23:24.62`–`23:25.5`: **Mari** opens her eyes, lifts her gaze in surprise (`specB_coda_2325_6_post334.png`), and emits her own low female nasal **`ん？`** (`~23:25.1`, `-35.6 dB`) upon seeing Lara frozen in the doorway.
  - **Correction Required for Integrated Audit:** Re-attribute uncaptioned `いい加減 飽きたわ` (`23:23.6`–`23:24.6`) and `ん？` (`~23:25.1`) from **Yoshiya -> Mari**, add Makoto's quiet male `ん？` (`~23:23.1`), and flag `specB_coda_2323_yoshiya.png` / `specB_coda_2325_6_post334.png` as mislabeled (they depict Mari).

#### `D5` — Climax High-FPS Escalation (`21:01`–`21:33`), Somatic Markers, & Causal Bounds
- **(a) Starlights #1 & #2 + Monolith Seam Split (`12 fps` & `6 fps` verified):**
  - **Starlight #1 (`rev_check_P2_D5_star1_12fps.jpg`, `21:02.08`–`21:03.00`, `~1.00 s`):** Hard cut from Lara's running side profile (`……みんな……`) to **pure solid black** containing a centered 4-point spark (`21:02.08`) expanding to an 8-point white RGB/CMY-fringed star (`21:02.17`–`21:02.83`), contracting emerald-green (`21:02.92`), collapsing to a white pinpoint (`21:03.00`), then hard-cutting to the closed monolith (`21:03.08`). Synchronized on `E05_wav2` with a piercing crystalline chime launching the staccato woodwind tension ostinato.
  - **Starlight #2 & Seam Split (`rev_check_P2_D5_star2_12fps.jpg` & `rev_check_D5_star2_maw_21m12_21m17_6fps.jpg`):** Hard cut from Lara's tearful shout `マリっ！` (`21:12.67`) to **pure solid black** (`21:13.33`–`21:14.33`, `~1.08 s`), expanding much larger into a blazing 8-point chromatic star (`21:13.50`–`21:14.00`), contracting electric cyan-pink (`21:14.25`), and cutting (`21:14.42`) to the closed pointed underside of the monolith. At **`21:16.00`**, a crimson crack opens vertically along the bottom seam; across `21:16.17`–`21:17.33`, the seam rips wide apart revealing dense dark serrated/barbed bristles over a glowing red fissure emitting grey vapor, synced to a monstrous tectonic roar (`E05_wav2`).
  - **Principal CORRECTED (line 161):** Neither Starlight visually *"erupts directly from Lara's eyes/chest"* — both are **isolated solid-black graphic cutaways** with zero visual overlap on Lara's body. **Specialist C UPHELD.**
- **(b) Impact Cutaway (`rev_check_D5_crash_21m26_21m33_6fps.jpg`):**
  - Lisa screams `コータ！` (`21:26.67`–`21:27.50`) -> Kōta in cabin is engulfed by sudden shadow (`21:28.67`–`21:29.00`) and ducks/squeezes his eyes shut bracing (`21:29.17`–`21:29.50`, uncaptioned strained grunt on `E05_wav2`).
  - At **`21:29.67`**, the shot hard-cuts to an **extreme high-altitude aerial wide shot** of Lake Biwa Bridge as the monolith slams straight onto the bridge deck and throws up a billowing tan dust cloud (`21:29.67`–`21:32.83`).
  - **Adjudication:** **Kōta's green coupe is NOT visually discernible being directly struck or crushed** at `21:29`–`21:32`. **Specialist C ("impales center span") UPHELD; Specialist A's phrasing ("smashing down onto Kōta's green car", line 170) BOUNDED/CORRECTED.**
- **(c) Somatic Markers & Production-Convention Confound:**
  - **Lara tongue suture PRESENT** (`17:10` `000964`, `18:31` `rev_check_NF5_bday_18m31_1080p.jpg`, etc.) vs. **Lisa tongue suture ABSENT** (`21:27`, `001185` high-res wide-open scream showing smooth un-sutured pink tongue): **Specialist A UPHELD.**
  - **Kōta stitched left cheek** (`20:57`, `001148`, dark cross-stitches peeking past black mask) and **notched fin-ears with radiating slits** on Lara (`10:42`, `18:58`, `23:34`), Kōta (`11:15`, `21:18` `001173`), and Lisa (`21:21`, `21:27` `001185`): **Principal, Specialist A, and Specialist C UPHELD.**
  - **Lisa's outfit (`rev_check_P2b_D5_lisa_18m56.jpg`, `001065`):** **Dark forest-green puff-sleeve dress with cream/gold collar and bright red belt** — **Principal ("pale dress", line 144) CORRECTED; Specialist C UPHELD.**
  - **CRITICAL CONFOUND CATCH — Red-Outlined Iris Highlight:** Specialist A (line 59) highlighted *"a distinctive red-outlined wedge/crescent highlight inside their irises"* as a shared marker linking Lisa and Kōta against Lara's white highlights. Direct `1080p` inspection proves **BOTH Lara (`18:58`, `rev_check_P2b_D5_lisa_18m58.jpg`) AND human Mari (`17:12` `000967`, `18:22` `001010`, `23:25.6` `specB_coda_2325_6_post334.png`) display the exact same crimson/red-outlined white iris highlight!** Treating the red-rimmed highlight as a Lisa/Kōta-exclusive or nonhuman somatic trait is a **character-design coloring confound** (distinctive to Lisa & Kōta are their chartreuse/pale-grey iris colors and fin-ears, not the red highlight outline).
- **(d) Causal Overstatement & Lisa's Terror:** Lisa's trembling gasps, shocked `動き……出した……!?` (`21:20`–`21:23`), and raw, desperate shriek `コータ！` (`21:26.7`–`21:27.7`, `E05_wav2`, `001185`) **100% confirm genuine terror** and disprove any hypothesis that she commanded the monolith. Whether Lara's cries directly triggered the monolith vs. resonated sympathetically with an external force remains strictly **`GENUINELY_OPEN`** (upholding all four drafts' epistemic caution while removing Principal's misleading "erupts from Lara's eyes/chest" phrasing).

#### `D6` — Bridge Crater Coda (`23:38`–`24:00`): Rose Color, Calendar `24`, Siren Bridge & Kōta's Fate
- **(a) Rose Color, License Plate Color & Static vs. Pulsing Strobe:**
  - Zoomed `2 fps` strip `rev_check_P2_D6_rose_strobe_23m52_23m58_2fps.jpg` proves that once the crater close-up finishes its downward pan (`23:51.5`–`23:53.5`), frames `23:54.0`–`23:57.5` hold on a **completely STATIC painted background** (the red emergency-light reflections on concrete, plate, and rose do not pulse or flicker at all across those 3.5 seconds). **Specialist C ("pulsing crimson strobe" during `23:52`–`23:57`, line 199) is REFINED/CORRECTED**: active beacon pulsing occurs in the preceding wider bridge/crater shots (`23:44`–`23:51`, `rev_check_P2_D6_coda_cuts_23m37_24m00.jpg`), while `23:54`–`23:57` is a static painted hold.
  - **Rose color (`001338` & `rev_check_P2_D6_rose_strobe_23m52_23m58_2fps.jpg`):** The base blossom is clearly a **white rose** (in cool blue-grey night shadow, echoing the blooming white rose in OP `00:44`–`00:46`), bearing **two small, static, high-saturation magenta-crimson accents** on its lower-left petal and upper-right rim. Because the frame is a static painting bathed in red emergency light, whether those two magenta marks represent specular strobe glare, bi-color pink petal tips (Principal's "white-and-pink"), or blood droplets cannot be decided visually (`GENUINELY_OPEN`).
  - **License plate color (`001338`, `000668`):** Standard Japanese private passenger **white plate with dark-green characters (`滋賀305 ん 99-99`)**, darkened by night rubble shadow. **Principal ("black license plate", line 185) CORRECTED.**
- **(b) Wall Calendar `24` (`rev_check_D6_bedroom_23m39_1080p.jpg`):** **100% CONFIRMED.** Hanging prominently on the right wooden pillar beside Grace's lit aquarium (`23:37.5`–`23:40.5`) is a daily tear-off wall calendar reading **`24`**. **Principal UPHELD.**
- **(c) Aquarium -> Sirens Audio Bridge (`rev_check_P2_D6_coda_cuts_23m37_24m00.jpg` + `E05_wav4` `600–1200 Hz` band profile):**
  - `23:37.5`–`23:40.5`: Dark bedroom wide shot (`24` calendar) as Lara finishes `#338` (`早とちり したみたい……`).
  - `23:41.0`–`23:43.8`: Macro close-up of Grace (`23:41.5`–`23:43.5`); steady aquarium bubbling dominates (`-52 dB` total), with the faintest distant siren L-cut creeping into the `600–1200 Hz` band starting at **`~23:42.5`–`23:43.5`** (`-50.0` -> `-47.1 dB`).
  - `23:44.0`: Hard visual cut to wide night Lake Biwa Bridge synchronized with a sharp **`+7 to +10 dB` siren swell** (`-47.6 dB` -> `-41.0 dB` at `23:44.5` -> `-37.5 dB` at `23:45.5`), holding through the cordoned crater (`23:47.5`–`23:50.5`) and rubble close-up (`23:51.5`–`23:56.5`) until cutting to blue `つづく` (`23:57.5`–`24:00`). **Principal & Specialist C UPHELD** (with exact sub-second calibration above).
- **(d) Kōta's Fate:** Strictly **`GENUINELY_OPEN`** (no body, intact chassis, or fatality statement shown; all four drafts UPHELD).

#### `D7` — Post-ED Reunion Hug (`23:12`–`23:38`): Blocking, Uncaptioned Breath & Relational Audit
- **Barefoot sit-ups on red cushion (`rev_check_P2_D7_situps_23m12_23m19_2fps.jpg`):** **100% CONFIRMED.** Frames `23:13.0`–`23:15.0` explicitly show Mari barefoot in grey shorts doing sit-ups on a red zabuton floor cushion on the green tatami mat (adjacent to the open kitchen/dining room where Ema stands in blue slippers). **Specialist A UPHELD.**
- **Physical blocking (`rev_check_D7_hug_23m27_23m38.jpg`, `001319`, `001321`):** **100% CONFIRMED.** Lara rushes in and kneels (`23:30`), wrapping both arms tightly around Mari's neck/shoulders while weeping. Mari does **not** raise her arms to hug back—both arms remain planted straight down beside her hips—as her expression transitions from startle (`23:31`) -> half-lidded resigned deadpan (`23:32`, `001319`) -> patient closed-eye tolerance (`23:33`). **Specialist A UPHELD.**
- **Uncaptioned muffled breath `うっ` (`E05_wav4`):** **100% CONFIRMED.** Right on hug impact (`23:30.5`–`23:31.5`), Mari emits a distinct uncaptioned startled/winded grunt (`うっ`) followed by a quiet resigned exhale while Lara sobs. **Principal UPHELD.**
- **Romantic vs. Platonic/Sisterly Audit:** All four drafts maintained admirable discipline; Specialist A explicitly logged the dynamic as `GENUINELY_OPEN`. See Section 4 for full stress-test and counterexamples.

#### `D8` — Spatial, Prop & Technical Precision Cross-Checks
- **Camera lettering (`03:46`, `000237` -> `rev_check_P2_D8_camera_rot180_zoom.jpg`):** Rotating `000237` `180°` and zooming `2×` reveals the model badge clearly reads **`SIGA 5D`** — the left glyph has a sharp `90°` flat horizontal top-left corner and open lower-left hook (`5`, unmistakably distinct from the curved `S` in `SIGA` on the same camera body), parodying Canon's EOS `5D` DSLR alongside Sigma/Shiga. **Principal & Specialist A UPHELD; Specialist C (`SIGA SD`) CORRECTED** (noting the blocky stencil font makes upside-down `5` easy to misread as `S`).
- **`11:04` (`#175` `お姉ちゃん…`):** `000658` proves Lara sits **outdoors at night on a wooden lakeside pergola bench** eating Seta's sweet beside her orange backpack. **Specialist B (line 207: *"Alone in her room"*) CORRECTED; Principal & Specialists A/C UPHELD.**
- **8-minute monolith foreshadowing (`10:57`–`11:01`, `000656`):** **100% CONFIRMED.** The tall, dark vertical monolith silhouette with flared crown clearly pierces night clouds above the right third of Lake Biwa Bridge. **Principal & Specialist C UPHELD.**
- **Ema's payday cash count (`16:51`–`16:53`, `000945` & `rev_check_P2_D8_payday_16m43_16m54.jpg`):** Direct count of `000945` (`16:51.845`) AND the wider frontal fan shots at `16:52`–`16:53` (Tiles 10–11 of `rev_check_P2_D8_payday_16m43_16m54.jpg`) proves **SEVEN (`7`) × ¥10,000 banknotes (`7万円`)**, NOT six (`6万円`)! Every single `10000` denomination header and `NIPPON GINKO` band is cleanly countable left-to-right (1–7). **BOTH Specialist A (`six 10,000-yen bills (6万円)`, lines 131 & 155) AND Specialist C (`six ¥10,000 bills`, line 85) CORRECTED.** (Principal's "multiple `10000` yen bills" is accurate though uncounted.)
- **Rings & Cross Pendant in E05 diegetic scenes:** Spot-checked across close-ups of Lara, Mari, Seta, Shinohara, and the 200-years-ago moonlit flash (`000237`, `000636`, `000793`, `000945`, `000964`, `001094`) — **ZERO rings and ZERO cross pendants** appear in E05 diegetic story footage (confined exclusively to OP/ED bank imagery). **Specialists A & C UPHELD.**
- **Signature formal holds & `M9` guitar bridge:**
  - `14:19`–`14:35` office window-reflection hold (`rev_check_P2_D8_office_exact_14m18_14m38.jpg`): **17-second unbroken static take UPHELD.** *Minor anatomical correction on Specialist C (line 151):* Lara's glass reflection sits on screen-right over Seta's **anatomical LEFT shoulder**, not his "right shoulder".
  - `19:06`–`19:29` sunset monolith tableau (`rev_check_P2_D8_sunset_exact_19m04_19m32.jpg` & `rev_check_D8_sunset_hold_19m05_19m30.jpg`): **24-second locked wide composition UPHELD.** *Unnoticed mundane detail across all 4 drafts:* at `~19:11` (Tile 3 of `19m05_19m30`), an **ordinary helmeted scooter/moped rider zooms right-to-left across the foreground** right underneath the towering hovering monolith — starkly sharpening the surreal collision of ordinary Shiga traffic and cosmic omen.
  - `M9` (`14:11`–`15:50/51`) uninterrupted acoustic guitar bridge (`rev_check_D8_M9_14m08_15m54.wav`): **~99–100s continuous solo fingerpicked guitar cue UPHELD**, smoothly bridging night office -> dark bedroom (under Grace & Mari) -> dawn commute and `写ルンです` shutter clicks before stopping cleanly right at `15:51` (`おはよう〜`).

---

## 3. Independent Non-Focal / Ordinary-Life Passages Audit (5 Reviewer-Selected Checks)

To guard against climax tunnel vision and loss of supporting-character or domestic texture during synthesis, five mundane passages outside the climax focal list were independently extracted and audited against all four drafts:

1. **`NF1` — Domestic Idle Montage & Bedroom Details (`01:49`–`01:56`, `rev_check_NF1_bedroom_01m49_01m57.jpg`):**
   - **Observed (`FRM`):** Lara lounges barefoot eating `いちご大福` reading a marine picture book while Ema looms with a vacuum (`01:49`–`01:50`); a **red boxing glove hangs on the wall above Grace's aquarium** (quietly characterizing Mari's boxing commitment from minute 1). Cut to living room (`01:51`–`01:52`): Lara eats a blue popsicle casually alongside Yoshiya (turquoise shirt) while Ema stirs a pot. Cut to hallway floor (`01:53`–`01:55`): Lara's white tablet (`13:21`, `21%` battery) displays three marine videos (`【海の生き物】海の大図鑑★`, jellyfish `TIME TO HEAL`, and `鮫、鮫、鮫！見渡す限り鮫だらけ！！ #絶体絶命 #サメ #鮫`).
   - **Draft Evaluation:** Specialist A preserved all three beats richly; Principal captured the tablet videos and daifuku well but omitted the boxing glove and Yoshiya's relaxed household presence; Specialist C captured the tablet UI and Ema low-angle tilt cleanly.

2. **`NF2` — Lara's First Handwritten `履歴書` & Literacy Baseline (`02:36`–`02:40`, `rev_check_P2b_NF2_resume_02m36.jpg`, `02m38`, `02m40`):**
   - **Observed (`FRM`):** Name `おおつ らら` / `大津ララ (満15歳)` (adopting Mari's family surname), address `〒520-08xx 滋賀県大津市晴嵐十丁目82-9`, `学歴: なし`, `職歴: なし`, `免許[・資格]: なし` (Principal's `免許・資格 (なし)` is **UPHELD** at `02:40`!). Crucially, the right-hand motivation box (`志望の動機、特技、自己PR、アピールポイントなど`) contains **word-for-word corporate job-guide boilerplate** (`御社の企業理念に…持ち、働いてみたいと思い[ます。]接客の基本を早く身につ[け…]できるようにがんばり[ま]す。以上です。`) copied laboriously in uneven beginner strokes (`以上` split into `上人上`!).
   - **Draft Evaluation (Missed Link Caught):** Specialist A noted stroke-order struggles and Mari's all-night tutoring, and Principal transcribed the left fields accurately, but **all four drafts missed reading the motivation box text**, which directly plants the corporate-cliché source (`御社の企業理念`) that Lara hilariously panics and recites aloud in Seta's office at `05:16`–`05:36`!

3. **`NF3` — Staff Lockers & Shiga Localism (`06:03`, `rev_check_NF3_lockers_06m03_1080p.jpg`):**
   - **Observed (`FRM`):** Three lockers side by side: `市辺響子` (with a Shigaraki-style leaf-on-head tanuki sticker), `ララ` (taped yellow vertical handwritten note `ケーキのためなら死ねます！`), and `大津茉里`. Combined with the six patisserie staff surnames matching Shiga/Ōtsu railway stations (`瀬田`, `篠原`, `石山`, `市辺`, `武佐`, `平田`, astutely noticed by Specialist C), the bakery is deeply rooted in specific local geography rather than generic anime suburbia.
   - **Draft Evaluation:** Well preserved across all four drafts.

4. **`NF4` — Medaka Bowl, Kitchen Recipe Board & `6月` Timecard (`10:10`–`10:44`, `rev_check_NF4_medaka_10m10_10m14.jpg`, `specB_staff_0903_timecards.png`, `E05_ref_timecard_10m44.jpg`):**
   - **Observed (`FRM`):** At `10:10`–`10:13`, Seta glances out the brick doorway at a sunlit **ceramic basin of swimming medaka fish** (`10:11`–`10:13`, echoed in Lara's developed photos at `18:07`). At `09:03` (`specB_staff_0903_timecards.png`), the kitchen wall holds authentic tart-weight recipe sheets (`4号 260g / 6号 400g / フルーツタルト 650g〜660g`, `いちじく注文する`) beside pink vs. blue timecards (`篠原`/`石山`/`武佐` pink vs. `市辺`/`平田`/`ララ` blue). At `10:44`, Lara's `6月` `Rカード` logs punctual `08:54`–`08:58` clock-ins from `1月` through `13土` with Tuesdays (`2火`, `9火`) consistently off.
   - **Draft Evaluation (Supporting-Character Compression Caught):** Specialists A, B, and C preserved the bakery ensemble's distinct voices, roles, and craft props admirably. By contrast, **Principal's Frozen Log flattened the bakery crew**—dropping the medaka pillow shot completely and misattributing `Ishiyama`'s (`#116`), `Ichibe`'s (`#201`), and `Hirata`'s (`#250`–`#251`) lines onto `Shinohara`, compressing five distinct coworkers into two names. Synthesis must restore the full 5-coworker ensemble (`篠原`, `石山`, `市辺響子`, `武佐`, `平田`).

5. **`NF5` — Darkroom Print Collage, Customer Birthday Chalkboard & Living Room Coda (`18:07`–`18:32` & `23:18`, `rev_check_NF5_darkroom_18m07_1080p.jpg`, `rev_check_P2_NF5_bday_18m28_18m33_2fps.jpg`, `001308`):**
   - **Observed (`FRM`):** `18:07` shows Makoto's developed `写ルンです` prints: Grace, backlit Lara silhouette, octopus/animal cookies, medaka basin, kitchen candid, counter candid (with authentic intruding fingertip blur!), matcha parfaits, and the full-staff smiling group portrait (`18:30`–`18:32`). Crucially, as the camera tilts down (`rev_check_P2_NF5_bday_18m28_18m33_2fps.jpg`, `18:31`–`18:32.5`), the bottom-left bakery chalkboard reads **`HAPPY BIRTHDAY / 6月12日 / ゆうま / たくま`** — proving it is **the shop's daily customer birthday-cake board** (anchoring the photo date to Friday June 12, matching Lara's `12金` timecard shift!), NOT Lara's own birthday. At `23:18` (`001308`), Makoto relaxes in a yellow `HOP:` T-shirt holding a `DRY Shiga 生` beer can beside edamame while Yoshiya slouches at the kitchen table and Ema works at the counter in blue slippers.
   - **Draft Evaluation:** **Refinement on Principal (line 137):** Referring to `18:31` as *"a final celebratory birthday photo"* without mentioning `ゆうま / たくま` invites readers to mistake `6月12日` for Lara's birthday; integrated synthesis should specify it is the shop's daily customer birthday board anchoring the June 12 date.

---

## 4. Overstatement, Missing Counterexamples, Production Confounds & `GENUINELY_OPEN` Preservation Check

### 4.1 Mandatory `GENUINELY_OPEN` Boundaries & Counterexample Stress-Tests
1. **Lara–Mari Relationship Classification (`GENUINELY_OPEN`):**
   - *Warmth evidence (`OBSERVED`):* Mari's dawn resume tutoring (`02:41`), bedtime affirmation (`15:09`, `あんた がんばってた 思うけど……`), rare open smile watching Lara laugh at yakiniku (`17:12`, `000967`), soft reflected smile on the night train (`18:22`, `001010`), Lara buying taiyaki wondering how many Mari will eat (`18:45`), and Lara sprinting past Lisa specifically on hearing `あの娘` (`20:39`–`20:50`) into a tearful clinging embrace (`23:30`–`23:37`).
   - *Counterexamples against confirmed romantic reading (`OBSERVED`):* (a) In Lara's pivotal train reflection (`17:47`–`18:21`), she explicitly frames her growing affection around **`人間たちのこと` (humans collectively — bakery staff, Seta, Shinohara, Ōtsu family)**, not Mari exclusively; (b) during the reunion hug (`23:31`–`23:33`, `001319`), Mari keeps **both arms straight down beside her hips** with half-lidded deadpan tolerance rather than reciprocating physically; (c) Mari's domestic banter (`無駄遣いすんな`, `いい加減 飽きたわ`, `……なに?`) fits stoic roommate/pseudo-sister solidarity equally as well as unspoken romantic fondness.
   - *Ruling:* Romantic vs. deep platonic/sisterly bond remains strictly **`GENUINELY_OPEN`** (Specialist A's framing UPHELD).
2. **Lisa–Kōta Relationship (`GENUINELY_OPEN` on hierarchy/origin; genuine concern `OBSERVED`):**
   - Kōta's polite keigo (`会いに 行かないんですか？`, `11:12`) and Lisa's unilateral mission framing (`コータを行かせて 正解だった`, `20:23`) are sharply counterbalanced by Lisa's complete emotional breakdown screaming **`コータ!`** (`21:27`, `001185`, `E05_wav2`) when the monolith threatens him. This establishes genuine emotional stake exceeding cold instrumentality, while exact hierarchy, shared history, and the origin of Kōta's cheek suture remain `GENUINELY_OPEN`.
3. **Grace's Audibility to Mari (`07:33`–`07:53`, `14:42`–`15:13`) — `GENUINELY_OPEN`:**
   - Direct audition (`rev_check_P2_D8_grace_07m30_07m54.wav`, `rev_check_D8_M9_14m08_15m54.wav`) confirms Grace's voice carries a distinct enclosed underwater tank filter (`Specialist B UPHELD`), cleanly separating it acoustically from dry room speech. In both bedroom scenes, Mari speaks **only after Lara replies aloud** (`よく分からないわ` -> Mari `お客さんの中にいるかもしれんで…知らんけど`; Lara `明日辞めるって言うから` -> Mari `失敗したから辞めるん?`). Because Lara already announced her prince-hunting motive at the family table (`02:29`, `王子さまとも出会える！？`), Mari's `07:47` line fits **either** (a) Mari can hear Grace, or (b) Mari cannot hear Grace and reacts only to Lara's spoken half of the conversation. Remains strictly **`GENUINELY_OPEN`** (Specialist A UPHELD).
4. **Monolith Causality (`21:02`–`21:32`) — `GENUINELY_OPEN`:**
   - Editorial juxtaposition tightly pairs Lara's cries (`みんな……`, `マリっ！`) -> solid-black 8-point chromatic Starlights (`21:02`, `21:13`) -> monolith vertical seam split (`21:16`) -> bridge plunge (`21:30`). Lisa's horrified `動き……出した……!?` proves Lisa did **not** trigger it. However, E05 never states whether Lara unconsciously caused the monolith's descent or experienced sympathetic resonance with an independent entity/curse triggered by Kōta's approach. Remains strictly **`GENUINELY_OPEN`**.
5. **Magenta Window/Streetlamp/Mirror Sweep (`11:25`–`11:28`) — Mechanism `GENUINELY_OPEN`:**
   - Mundane headlights/camera flash are empirically ruled out by the 3 discontinuous surface hops and 3 synchronized crystalline shimmer pulses (`D1`), yet the diegetic source/meaning of the phenomenon is never stated in E05 (`GENUINELY_OPEN`).
6. **Kōta's Fate & Crater Rose Accents (`23:52`–`23:57`) — `GENUINELY_OPEN`:**
   - The camera cuts away before vehicle contact (`21:29.67`), and `23:52`–`23:57` displays only the mangled white-with-green plate `滋賀305 ん 99-99` and a white rose bearing two static magenta-crimson petal accents amid rubble—no body, wrecked chassis, or news report. Both Kōta's survival/death and whether the rose's magenta accents represent strobe glare, bi-color petals, or blood remain strictly **`GENUINELY_OPEN`**.

### 4.2 Production-Convention Confounds Identified Across Drafts
1. **Red-Outlined White Iris Highlight (`Specialist A` Confound):** Present on **Mari** (`000967`, `001010`, `specB_coda_2325_6_post334.png`), **Lara** (`18:58`), **Lisa** (`000665`, `001185`), and **Kōta** (`001173`). Must be classified as a **character-design coloring convention**, NOT a Lisa/Kōta-specific or nonhuman somatic marker.
2. **Held Long Takes & Static Painted Pan-Holds (`Specialist C` Framing Upheld):** Both the monumental holds (`14:19`–`14:35` 17s, `19:06`–`19:29` 24s) and the final crater close-up (`23:54`–`23:57`, static painted background after pan) simultaneously serve expressive staging AND TV-anime drawing-count economy.
3. **Anime Gag Iconography vs. Supernatural Starlights (`Specialist C` Framing Upheld):** Lara's comedic 4-pointed golden star pupils (`16:52`, `17:08`) and coworkers' vertical blue dread lines (`08:35`) are standard manga/anime gag shorthands and must never be conflated with the supernatural 8-pointed chromatic Starlights (`21:02`, `21:13`).

---

## 5. Material Disagreements Summary (`RESOLVED` vs. `REMAINS_OPEN`)

### 5.1 `RESOLVED` Items (Ready for Direct Integration into Principal's Final E05 Audit)
1. **D1 Event Geometry & Audio Sync (`RESOLVED`):** `11:25.33`–`11:28.17` consists of **3 discontinuous magenta hops** (upstairs window `11:25.33`–`11:25.75` -> `0.75 s` dark gap -> streetlamp globe `11:26.58`–`11:27.00` -> `0.50 s` dark gap -> rearview mirror left-to-right sweep `11:27.58`–`11:28.17`) locked directly to **3 discrete crystalline shimmer pulses** (`2–8 kHz` peaks at `11:25.75`, `11:27.00`, `11:28.25`), with zero passing-traffic noise. Refutes Specialists A & C's mundane light hypotheses; refines Principal's "sweeps smoothly" wording.
2. **D2 Vehicle Identity, Layout & Speedometer (`RESOLVED`):** **Dark pine-green unbadged 2-door coupe** (`滋賀305 ん 99-99`, classic European E24/E30 silhouette), **Right-Hand Drive (RHD)**. **Kōta sits in the right-hand driver's seat** in BOTH `11:12`–`11:36` and `20:54`–`21:29`; **Lisa sits in the front-left passenger seat** at `11:15`–`11:28`; `20:54` speedometer is an **analog dial** (`~40–45 km/h`). Corrects Principal ("black BMW", "back seat", "digital speedometer") and Specialist A (Kōta in "passenger seat" at `11:15`).
3. **D3 Contested Speakers & Actions (`RESOLVED`):** `#116` = **Ishiyama** (not Shinohara); `#201` = **Ichibe** (not Shinohara); `#249` = **Ishiyama's choked elbow-impact grunt** from Hirata's jab (not smug `フン`); `#250–251` & `#254–255` = **Hirata** (not Shinohara); `#252` = **Ishiyama**; `#253` = **Musa**; `#256` = **Seta**; `#258` = **Lara**; `#259` = **Shinohara**; `16:35`–`16:42` = **Ishiyama uncaptioned rant**; `#266` = **Ema** (not Lara or Mari).
4. **D4 Subtitle Divergences & Post-`#334` Speaker Re-Attribution (`RESOLVED`):** All 3 Tier 1 divergences (`#016` `エアポッズプロ`, `#151` `使うかな`, `#197` `押し間違えたら`) and Lara's `17:08` yakiniku `これおいしいわね！` are **UPHELD**. Post-`#334` uncaptioned `いい加減 飽きたわ` (`23:23.62`–`23:24.53`) and `ん？` (`~23:25.1`) are **CORRECTED from Yoshiya -> Mari** (visibly lip-synced on screen in both of Specialist B's mislabeled PNGs!), with **Makoto** uttering an earlier quiet male `ん？` at `~23:23.1`.
5. **D5 Climax Visuals, Dress & Iris Confound (`RESOLVED`):** Both Starlights (`21:02.08`–`21:03.00`, `21:13.33`–`21:14.33`) are **solid-black cutaways** (correcting Principal's "erupts from eyes/chest"); camera cuts away at `21:29.67` before visible car contact (bounding Specialist A); Lisa wears a **dark-green red-belted dress** (correcting Principal's "pale dress") with **no tongue suture** (`001185`); **red-outlined white iris highlight is a series-wide design convention** shared by Mari, Lara, Lisa, and Kōta (correcting Specialist A's somatic-marker framing).
6. **D6 Calendar `24`, Plate Color & Static Crater Close-Up (`RESOLVED`):** Bedroom wall calendar reads **`24`** (`23:39`); mangled plate is **white with dark-green characters** (correcting Principal's "black plate"); crater close-up (`23:54`–`23:57`) is a **static painted hold** (refining Specialist C's "pulsing strobe" on that shot); distant sirens L-cut creeps in `~23:42.5` and swells `+7–10 dB` on the `23:44.0` bridge cut.
7. **D7 Post-ED Sit-Ups, Hug Blocking & Uncaptioned Breath (`RESOLVED`):** Barefoot sit-ups on red zabuton (`23:13`–`23:15`), Mari's non-reciprocated arms-down posture (`001319`), and Mari's uncaptioned impact breath `うっ` (`23:30.5`–`23:31.5`) are all **UPHELD**.
8. **D8 Prop & Spatial Precision (`RESOLVED`):** Camera badge = **`SIGA 5D`** (correcting Spec C `SIGA SD`); `11:04` (`#175`) = **night lakeside pergola** (correcting Spec B "Alone in her room"); `10:58` monolith silhouette **UPHELD**; payday cash = **7 × ¥10,000 bills (`7万円`)** (correcting Spec A & C's `6万円`); diegetic rings & cross pendant **ABSENT**; `14:19` 17s hold (**Seta's anatomical left shoulder**, correcting Spec C "right shoulder"), `19:06` 24s hold (+ passing moped `~19:11`), and `M9` 100s guitar bridge **UPHELD**; `18:31` chalkboard (`HAPPY BIRTHDAY 6月12日 ゆうま / たくま`) is the **shop's daily customer birthday board** (refining Principal).

### 5.2 `REMAINS_OPEN` Items (Must Be Preserved Explicitly as `GENUINELY_OPEN` in Integrated Audit)
1. **Diegetic mechanism of the `11:25`–`11:28` 3-surface magenta shimmer** (`D1`) — mundane headlights ruled out, in-world supernatural/stylistic cause unstated.
2. **Exact causal link between Lara's cries/Starlights (`21:02`, `21:13`) and the monolith's awakening/plunge** (`D5`) — direct unintentional triggering vs. sympathetic resonance with an independent trigger.
3. **Kōta's post-crash survival/death status & the static magenta accents on the crater's white rose** (`D6`) — strobe glare vs. bi-color petals vs. blood; no body or fatality confirmed.
4. **Lara–Mari relational classification** (`D7`) — deep platonic/sisterly solidarity vs. nascent romantic fondness.
5. **Grace's audibility to Mari in the shared bedroom (`07:33`–`07:53`, `14:42`–`15:13`)** — acoustic tank filter & dialogue timing accommodate both hypotheses.
6. **Exact Lisa–Kōta hierarchy & origin of Kōta's left-cheek suture** — genuine emotional anguish confirmed (`21:27`), underlying history unstated in E05.

---

*End of Independent Blind Critical Review — Episode 05 (`SYL_AV_E05_CRITICAL_REVIEW.md`).*
