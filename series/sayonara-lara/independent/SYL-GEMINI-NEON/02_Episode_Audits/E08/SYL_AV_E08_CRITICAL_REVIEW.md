---
document_type: INDEPENDENT_CRITICAL_REVIEW
series: Sayonara Lara (さよならララ)
episode: E08
episode_title: 第8話「決勝戦の夜」
reviewer_role: Independent Blind Critical Reviewer
blind_order_achieved: true
freeze_state: FROZEN
primary_mkv: "[external-primary-source-root]\\source_media\\[SubsPlease] Sayonara Lara - 08 (1080p) [B6C8BA30].mkv"
primary_flac: "[external-primary-source-root]\\03_ai_analysis\\audio\\ep08.complete-audio.flac"
primary_srt: "[external-primary-source-root]\\japanese_subtitles\\さよならララ.S01E08.決勝戦の夜.WEBRip.ABEMA.ja[cc].srt"
aligned_ass: "[external-primary-source-root]\\01_subtitles\\japanese_aligned_ass\\ep08.ja.aligned.ass"
csv_qa_source: "[external-primary-source-root]\\03_ai_analysis\\SL_ep08_screenshots\\dialogue_index.csv"
calibration_mkv_minus_abema_s: -0.1207
flac_vs_mkv_aac_lag_ms: 0.0
flac_vs_mkv_aac_rms_diff_db: 0.0
verified_pcm_digital_zero_intervals_ge30ms: 8
verified_gpu_blackdetect_intervals: 23
derived_assets_dir: "[external-av-audit-workspace]\\01_Working_Media\\E08\\review\\"
inspected_media_witness_count: 85
inspected_stills: 39
inspected_crops: 12
inspected_strips: 14
inspected_wavs: 20
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Independent Blind Critical Review — *Sayonara Lara* Episode 08 (`第8話「決勝戦の夜」`)

> **Epistemic Notation Key:**
> - `CAV`: Continuous audiovisual perception (synchronized image + sound)
> - `FRM`: Native 1080p frame inspection (`rev_check_still*`, `rev_check_crop*`)
> - `FRM-HI`: High-fps (`2`–`12 fps`) timestamped contact-strip motion/timing inspection (`rev_check_strip*`)
> - `AO`: Direct lossless FLAC PCM auditory audition (`rev_check_wav*`)
> - `AM`: Deterministic acoustic/visual telemetry (`numpy`/`wave` PCM RMS, exact digital-zero count, spectral flatness, YIN `F0`, GPU `blackdetect`)
> - `TXT`: Verbatim 1080p on-screen text or primary subtitle/CSV text verification
> - `INF` / `INT` / `CONV` / `GENUINELY_OPEN`: Inference, interpretive reading, production convention, or ambiguity deliberately preserved open.
> - **All episode timestamps below are calibrated MKV timecodes** (`MKV = ABEMA SRT - 0.121 s`, verified mean `-0.1207 s`, range `-0.125 s` to `-0.116 s`, `0` text mismatches across `336` cues).

---

## 1. Blind Isolation & Multimodal Capability Receipt

### 1.1 Strict Blind Isolation Verification (`blind_order_achieved: true`)
- **Authorized Primary & Draft Reads Only:** This review operated strictly within the E08 boundary: (1) primary 1080p MKV (`1440.125 s`, `23.976 fps`), (2) primary lossless FLAC (`1440.124807 s`, `44.1 kHz`, 16-bit stereo), (3) untouched ABEMA JP CC SRT (`336` cues), aligned ASS (`336` cues), and E08 `dialogue_index.csv` (verified path `03_ai_analysis\SL_ep08_screenshots\dialogue_index.csv`, strictly E08 only), and (4) the four frozen E08 audit drafts (`OBSERVATION_LOG_FROZEN.md`, `SPEC_A_CHARACTER.md`, `SPEC_B_LANGUAGE.md`, `SPEC_C_FORM.md`).
- **Zero Contamination:** Zero canonical repository files, zero `03_Provisional_Ledgers/`, zero `CHECKPOINTS/`, zero specialist derived folders (`diag/`, `spec_a/`, `spec_b/`, `spec_c/`), and zero files from E01–E07 or E09–E12 were read or inspected. Zero external biographical or voice-actor ear-identification knowledge was used; all cast/staff spellings were certified exclusively from zoomed 1080p E08 ED frames (`rev_check_crop09`–`crop11`).
- **Hardware & Media Compliance:** All MKV video decoding (`39` stills, `14` high-fps strips, full-episode `blackdetect`) executed via batched `ffmpeg -hwaccel cuda` (NVIDIA NVDEC, zero CUDA errors, zero CPU fallback). All lossless audio decoding (`20` WAVs + temporary full-episode telemetry decode, cleaned up after measurement) executed via `ffmpeg -vn -acodec pcm_s16le` without `-hwaccel cuda`. Zero CPU ML models were executed; all quantitative telemetry used deterministic `numpy`/`wave` DSP.

### 1.2 Direct Multimodal Perception & Telemetry Baseline
- **Direct Primary Inspection (`85/85` = 100%):** Every single cited `rev_check_*` witness — **`39` native 1080p stills, `12` lossless zoomed PNG crops (2x–6x), `14` high-fps timestamp-burned contact strips (`2`–`12 fps`), and `20` lossless PCM WAV clips** — was directly opened and visually/aurally verified via `read_file`.
- **FLAC vs. MKV AAC Equivalence (`rev_check_telemetry.json`, `AM`):** Cross-correlation across three distributed `20 s` windows (`150–170 s`, `700–720 s`, `1200–1220 s`) confirms **`0.000 ms` lag** and **`0.000 dB` RMS difference** (`-30.842`, `-30.722`, `-30.916 dBFS` identically on both streams).
- **Exact Digital-Zero PCM Census (`abs(sample) == 0`, `>= 30 ms`, `AM`):** Independently verified **exactly `8` intervals** across `63,509,504` stereo samples:
  1. `00:00.000–00:00.537` (`0.537 s`, `23,696` samples)
  2. `00:51.093–00:51.613` (`0.520 s`, `22,911` samples)
  3. `02:20.567–02:21.551` (`0.985 s`, `43,424` samples)
  4. `07:14.709–07:15.290` (`0.581 s`, `25,606` samples)
  5. `10:23.592–10:24.572` (`0.980 s`, `43,235` samples)
  6. `12:52.495–12:52.855` (`0.360 s`, `15,876` samples)
  7. `22:28.347–22:30.605` (`2.258 s`, `99,565` samples)
  8. `23:59.565–24:00.125` (`0.560 s`, `24,677` samples)
- **Full-Episode GPU `blackdetect` (`d=0.05:pix_th=0.10`, `AM`):** Independently verified **exactly `23` near-black/black intervals** (including `2` streetlamp warning flickers at `08:32`, `11` streetlamp blackouts across `09:25.983–09:40.747`, and the `4-frame` near-black shutter at `17:21.250–17:21.416`).

---

## 2. Executive Scorecard of the Four Frozen E08 Drafts

| Draft | Primary Strengths (Verified) | Specific Verified Errors / Overreaches | Overall Audit Standing |
| :--- | :--- | :--- | :--- |
| **Principal** (`OBSERVATION_LOG_FROZEN.md`) | Accurately identified cold-open genkan sequence + dark-blue mules (`D1`), smartphone TTS screen-reader voice at `06:18` (`D2`), `川石奈奈` (`D5e`), `高岡 葵` (`D5e`), 8-pointed peak starburst (`D6`), and transparently disclosed `§6` `partial_spec_a_exposure_during_recovery: true` + `§6.3` errata (cross pendant, Ōtsu family roles, van speaker `江万`). | 1. **Pre-freeze errors:** `E08-OBS-009` misattributed Match Dissolve #2 hand (`13:27`) to Mari (actually Father `誠`); `E08-OBS-015` misidentified `20:15.8` silver cross pendant as "scissors" (self-corrected in `§6.3`); pre-freeze Ōtsu family name swaps (self-corrected in `§6.3`).<br>2. **Unresolved residual errors:** `蓑島綾香` (`艹` radical) instead of verified `簑島綾香` (`⺮` radical); cold-open guitar does not fully stop at `00:30–00:32` (resumes softly `00:38–00:43` until genkan door slide `00:43.5`); missed Cue 9 unbroken `109 s` sweep (`14:16–16:05`) and Kōta's `14:57.5` `んっ` murmur; starburst begins 4-pointed (`17:21.25–17:21.50`) before becoming 8-pointed (`17:21.58`). | **SOLID WITH TARGETED CORRECTIONS** (`§6.3` errata independently confirmed by primary media; residual kanji/music/hand items patched). |
| **Spec A** (`SPEC_A_CHARACTER.md`) | Strongest relational/blocking choreography across E08: nailed Father `誠`'s Match Dissolve #2 hand (`13:27`), Grandmother `江万` on C302–305 (`20:52–21:06`), hospital silver cross (`20:15.8`), gachapon torso-clutch/capsule drop (`05:13`), Luka bench-edge stumble (`14:12`), `08:55` L/R blocking, `簑島綾香`, and Ōtsu dinner speaker roles. | 1. **Speaker/voice errors:** `§2.1` merged C17 (`誠`) + C18 (`祥弥` `おそかったやん`) onto Makoto; `§2.5` claimed "Lara reads Luka's messages aloud softly" at `06:18–06:25` (actually robotic smartphone TTS; Lara's mouth is closed).<br>2. **Kanji/text errors:** `川石奈々` (verified `川石奈奈`); `高岡 莢` (verified `高岡 葵`).<br>3. **Overstated / partial items:** `§3b` assigned `15:45` C216 definitively to `副部長` (`長谷川禄`) despite E08 bracket + CSV pointing to `長浜 千緒`; described `17:21` starburst only as "4-pointed" (missed `17:21.58` sprout to 8 points); missed Kōta's `14:57.5` `んっ` murmur; slight over-assertion on `22:19` survival vow without framing as `INF`/`INT`. | **HIGH CHARACTER VALUE, MULTIPLE AUDIO/TEXT FIXES NEEDED** |
| **Spec B** (`SPEC_B_LANGUAGE.md`) | Exceptional lossless pragmatic/subtitle audit: independently verified ALL 7 contested subtitle/pragmatic flags (`00:49.5` uncaptioned `安心したで`, `07:25` `が`-drop, `09:13` C126 shouted Mari `ウソッ！！`, `11:33` referee `ボックス！`, `12:25` C170 lethal whisper, `13:59` `なんも`, `19:02.89` C278 pain grunts, `22:12` warm laugh); accurately verified `簑島綾香`, `高岡 葵`, `15:18`/`15:22` fisherman `うん`, and C143–150 dinner speakers. | 1. **MAJOR SPEAKER MISATTRIBUTION (`D3d`):** Attributed van C302–305 (`20:52–21:06`) to Father `誠` using car-engine/piano-confounded `F0 = 146.2 Hz` without visual lip-sync check (visuals + audio + clean `F0 = 218.0/213.0 Hz` prove **Grandmother `江万`**).<br>2. **Balcony speaker error (`D2`):** Correctly flagged uncaptioned lines at `06:18–06:25` (`#9`), but misattributed robotic smartphone TTS (`304.4/309.3 Hz`) to Luka (`村瀬歩`, ref `239.9 Hz`).<br>3. **Score/BGM errors (`D4a`/`D4b`):** Claimed "ZERO BGM" during `19:05–19:19` (actually low-pass muffled orchestral strings + crowd roar) and missed `19:19.5–19:22.8` rhythmic orchestral surge + hard cut, plus missed Cue 9 unbroken continuity across `14:16–16:05`.<br>4. **Kanji/other:** `川石奈々` (verified `川石奈奈`); missed Kōta's `14:57.5` `んっ` murmur; over-read `09:56` `死んでほしくない` as intentional code-switch. | **EXCELLENT PRAGMATIC EAR, SEVERE VISUAL-BLIND SPEAKER & SCORE ERRORS** |
| **Spec C** (`SPEC_C_FORM.md`) | Remarkable deterministic telemetry & cinematography precision: **exact 8 digital-zero intervals** (to the sample!), **exact 23 `blackdetect` intervals** (`2 + 11` streetlamp flickers + `4-frame` shutter), **`~109 s` unbroken Cue 9** (`14:16–16:05`), **`19:19.5–19:22.8` surge -> `44.1 s` unscored comeback -> `8.05 s` non-zero winter-air bed**, `6 fps` Round 3 double-flash (`08:44` + `09:41`), Match Dissolves #1 & #2, `20:15.8` cross pendant. | 1. **SEVERE VISUAL FABRICATION (`D1`):** Completely fabricated the cold-open ending (`00:40–00:51`) as an "empty dark lane" and "abandoned pink-and-white shoes beside evaporating sea foam as Mari's sneaker walks screen-right out of frame" (actual footage: warm-lit Ōtsu house exterior -> indoor hallway with Father `誠` -> dark navy-blue mules with foam bubbles on grey indoor genkan tiles).<br>2. **Visual/prop fabrication (`D5e`):** Described `02:36` cheer banner as "green-and-yellow" (actual: white cloth with rainbow lettering, red/blue coral, multi-colored fish).<br>3. **Speaker/vocal errors:** `D3c` misattributed `19:24` C281 `まりっ` to Coach `草津` (actually Father `誠`); `D3e` misheard `20:03.5` C291 as `ぬかぁー！！` (actually wordless `あっ！！` / `うあぁっ！！`); cold-open guitar ends `00:43.5`, not `00:46`.<br>4. **Partial frame reading (`D6`):** Described `17:21` starburst only as "4-pointed" (missed `17:21.58` sprout to 8 points); missed Kōta's `14:57.5` `んっ` murmur. | **GOLD-STANDARD TELEMETRY MARRED BY SERIOUS VISUAL HALLUCINATION IN COLD OPEN & BANNER** |

---

## 3. Primary-Source Adjudications (`D1`–`D7`)

### `D1` — Cold Open Visual Reality (`00:00`–`00:51`), Guitar Decay & Uncaptioned 4th Genkan Line
- **Verdicts:**
  - **Spec C cold-open visuals (`§1.3`, `§2.3`, `§3.1`, `§7.2`):** **`REFUTED`** (severe visual fabrication)
  - **Principal / Spec A / Spec B genkan setting & dark-blue mules:** **`CONFIRMED`**
  - **Spec A merging C17+C18 onto Makoto (`§2.1`):** **`REFUTED`** (C17 `誠` -> C18 `祥弥` -> C19 `江万`)
  - **Principal & Spec B `SUBTITLE_DIVERGENCE_SUSPECTED #2` (uncaptioned `誠` line `安心したで` at `00:49.5–00:50.8`):** **`CONFIRMED`**
  - **Cold-open acoustic guitar timing:** **`REVISED`** (soft resumption `00:38–00:43`, stops at `00:43.5` on genkan door slide — correcting both Spec C `00:46` and Principal's dead-at-`00:32` reading)
- **Primary Evidence:**
  - `FRM-HI` (`rev_check_strip01_coldopen_00m30_00m51.jpg`, `2 fps`): `00:33.0–00:35.5` Lara hunches clutching the bridge rail with her gift bag; `00:36.0–00:39.5` forces a bright smile; `00:40.0–00:43.5` cuts to the warm-lit Ōtsu house front transom exterior (not an "empty dark lane"); `00:44.0–00:46.5` shows the wooden interior hallway where barefoot Father `誠` (glasses, yellow T-shirt) greets Lara and Mari entering the genkan; `00:47.0–00:50.5` holds on Lara's shoes on indoor grey genkan tiles.
  - `FRM` (`rev_check_still01_00m48s5_shoes.jpg`, `rev_check_crop01_shoes_foam.png`): **Dark navy-blue pointed-toe block-heel mules with cream insoles** resting on grey indoor genkan tiles with translucent wetness and spherical white/pale-blue foam bubbles inside both cream insoles, along the upper edge, and clinging to the heel block (with a brown ceramic/shoe-tray edge far upper-left). Zero pink shoes, zero sea-shore gravel, zero Mari sneaker walking screen-right.
  - `AO` (`rev_check_wav01_coldopen_00m28_00m515.wav`) & `AM` (`rev_check_telemetry.json`): Acoustic guitar dips during `00:33–00:37` (`大丈夫？`), **softly resumes under `00:38–00:43`** (`転びそうになっちゃった / まだ慣れてへんちゃう その脚 / ちがうわよ`), and ceases cleanly at **`00:43.5`** on the sliding genkan door (`ただいま！`). Inside the genkan (`00:45.6–00:50.8`), **four distinct family utterances** are unambiguously audible: (1) Father `誠` `ああ、ララちゃん` (C17), (2) Brother `祥弥` (younger male tenor/baritone) `おそかったやん` (C18), (3) Grandmother `江万` (warm older female) `心配したで` (C19), and (4) **Father `誠` overlapping at `00:49.5–00:50.8` with an unmistakable uncaptioned 4th line: `安心したで`**, immediately preceding exact digital-zero interval #2 (`00:51.093–00:51.613`, `22,911` samples).

---

### `D2` — Balcony Chat Voice Attribution (`06:16`–`06:33`)
- **Verdicts:**
  - **Principal (`E08-OBS-005`, smartphone TTS / screen-reader voice):** **`CONFIRMED`**
  - **Spec A (`§2.5`, "Lara reads Luka's messages aloud softly"):** **`REFUTED`**
  - **Spec B (`#9`, uncaptioned spoken lines exist):** **`CONFIRMED` (existence of uncaptioned lines) / `REFUTED` (speaker attribution to Luka `村瀬歩`)**
- **Primary Evidence:**
  - `AO` (`rev_check_wav04_balcony_06m15_06m34.wav`) & `AM` (`rev_check_telemetry.json`): Preceded by UI chime/buzzes, the voice reading **`アトリエにてんとう虫が出た`** (`06:17.8–06:21.0`, YIN `F0` median **`304.4 Hz`**) and **`てんとう虫ってわかる？`** (`06:22.8–06:25.6`, YIN `F0` median **`309.3 Hz`**) exhibits flat synthetic prosody, mechanical syllabic spacing, subtle vocoder buzz, and zero human inhalation — unambiguously a **female-pitched Japanese smartphone TTS / accessibility screen-reader voice**, sharply distinct from Luka (`村瀬歩`, reference `F0` median **`239.9 Hz`** at `13:38–13:44` with warm Kansai intonation) and distinct from Lara's own natural breathy human voice (`331.0 Hz` at `06:28–06:31`, ref `298.1 Hz` at `00:05–00:14`).
  - `FRM-HI` (`rev_check_strip03_balcony_06m16_06m33.jpg`, `2 fps`): Lara's face is off-screen/phone-insert during `06:17.0–06:25.0`; when her face enters at `06:25.5–06:28.0`, her lips are **strictly closed** as she taps the phone, opening only for her own typed reply `今度……私にも見せて` (`06:28.0–06:31.0`, C81).

---

### `D3` — Consequential Speaker, Character & Attribution Disputes (`3a`–`3f`)

#### `D3a` — Match Dissolve #2 Hand in Van Trunk (`13:26`–`13:33`)
- **Verdict:** **Spec A & Spec C (Father `誠`'s right hand) `CONFIRMED`; Principal pre-freeze `E08-OBS-009` ("Mari") `REFUTED`.**
- **Evidence:** `FRM-HI` (`rev_check_strip07_match2_hand_13m26_13m33.jpg`, `4 fps`): A broad, tanned adult male right hand rests directly over the green `の` of `近江の稲妻` (`13:27.25–13:30.50`), lifting right before `13:30.75` cuts wide to Father `誠` leaning inside the yellow van trunk packing the banner while Mari stands screen-right with both arms folded across her chest.

#### `D3b` — Hallway Senior Scolding Coach `草津` (`15:40`–`15:48`, Cue 216 `一年に何言うてるんですか!`)
- **Verdict:** **`REVISED` (`長浜` strongly favored over Spec A's `副部長` by E08 primary bracket + CSV + boxing-competitor singlet, while exact E08-only voice-to-credit mapping among `長浜`/`三好`/`副部長` remains `GENUINELY_OPEN` without external VA ID).**
- **Evidence:**
  - `FRM` (`rev_check_still25_15m45s0_senpai_scold.jpg`, `rev_check_still35_19m56s5_coach_senpai.jpg`, `rev_check_still03_02m28s0_gym_wide.jpg`, `rev_check_still17_11m37s5_day2_corner.jpg`): The speaker of C216 (`15:45`, female voice `F0 = 286.1 Hz` in `rev_check_wav11b`) is a tall female boxer with a **high brown ponytail secured by a carrot hair-tie**, wearing a **black singlet with red trim** (`still25`, `still35`) — the same senior boxer seen in blue boxing gloves and green shorts in the Zeze Minami gym (`still03`, `02:28`), and visually distinct from the shorter-haired teammate in white T-shirt/green headband shouting beside Coach `草津` at `11:37.5` (`still17`).
  - `TXT` (`rev_check_crop05_bracket_names.png`, `rev_check_csv_compact.txt`, `rev_check_crop10_ed_cast.png`): The `11:51` U-18 bracket proves **`長浜 千緒` (`滋賀県 膳所南高校`)** is Mari's fellow Zeze Minami female bantamweight boxer (lost semifinal to Homare), and `dialogue_index.csv` line 216 explicitly labels Cue 216 **`NAGAHAMA`**. However, no character speaks the names `長浜`, `三好`, or `副部長` aloud in E08's 336 cues, and E08's ED (`crop10`) credits all three (`長浜 相羽あいな`, `三好 有坂涼香`, `副部長 長谷川禄`) plus three `女子部員`. Under strict blind-E08 constraints (no external VA ear-ID), **Spec A's categorical `副部長` attribution is unsubstantiated and disfavored**, **`長浜` (`長浜 千緒`) is the primary evidence-backed candidate**, and final canonical lock awaits cross-episode / roster verification.

#### `D3c` — Round 3 Canvas Drop Shout (`19:23`–`19:26`, Cue 281 `まりっ`)
- **Verdict:** **Principal / Spec A / Spec B (Father `誠`) `CONFIRMED`; Spec C ("Coach Kusatsu") `REFUTED`.**
- **Evidence:** `FRM` (`rev_check_still28_19m24s0_mari_shout.jpg`) shows **Father `誠`** (messy black hair, glasses, stubble, white shirt) leaning over the arena balcony railing mouth wide open shouting beside blonde Brother `祥弥`; `AO` (`rev_check_wav13a_r3_drop_18m58_19m30.wav`) confirms Father `誠`'s raw cracked baritone **`マリッ!!`** (followed by a tiny quiet startled gasp/breath right before Mari's unscored panting).

#### `D3d` — Post-Match Van Cabin Cues 302–305 (`20:48`–`21:06`) — CRITICAL CONTRADICTION RESOLVED
- **Verdict:** **Principal `§6.3` & Spec A (Grandmother `江万`, `住友七絵`) `100% CONFIRMED`; Spec B (Father `誠`, `F0 = 146.2 Hz`) `100% REFUTED`.**
- **Evidence:**
  - `FRM-HI` (`rev_check_strip11a_van_cabin_20m48_20m57.jpg`, `rev_check_strip11b_van_cabin_20m57_21m06.jpg`, `4 fps`): At **`20:55.50–20:56.75`**, **Grandmother `江万`** (seated front passenger side, foreground-right) visibly opens her mouth speaking `帰ったら説教やで！` while **Father `誠`** (driver's seat, far-left) keeps his mouth **100% closed** staring straight at the road. At **`20:57.00–20:57.50`**, `江万` turns her head back toward the sleeping girls in the rear seat while `誠` remains facing forward driving (`20:57.00–21:05.75`).
  - `AO` (`rev_check_wav14_van_ride_20m48_21m07.wav` cross-checked directly against `rev_check_wav07_dinner_10m50_11m14.wav`): Warm, husky older female voice 100% identical to Grandmother `江万` at the Ōtsu dinner table (`10:52–11:09`) speaks all four cues (`2人とも…… / 帰ったら説教やで！ / ……寝とる…… / よう似てるわ……この寝顔`).
  - `AM` (`rev_check_telemetry.json`): Our YIN `F0` measures **`218.0 Hz`** (`20:52.5–20:56.8`) and **`213.0 Hz`** (`21:00.0–21:05.5`), matching `ref_ema_10m57` (**`212.4 Hz`**) and standing nearly an octave above `ref_makoto_10m55` (**`129.4 Hz`**). Spec B's `146.2 Hz` error was an algorithmic confound caused by low-frequency van engine rumble + piano bass chords, compounded by skipping visual lip-sync inspection.

#### `D3e` — Final Knockout Cry (`20:03`–`20:09`, Cue 291 `あっ！！` vs. `ぬかぁー！！`)
- **Verdict:** **ABEMA SRT / Principal / Spec A / Spec B (`あっ！！`) `CONFIRMED` acoustically; Spec C (`ぬかぁー！！`) `REFUTED`; exact cry emitter (`Homare` vs. `Mari`) flagged `GENUINELY_OPEN`.**
- **Evidence:**
  - `AO` (`rev_check_wav13b_comeback_19m30_20m16.wav`): At `20:03.5–20:05.2`, the vocalization on the finishing blow is a **raw wordless impact cry (`あっ！！` / `うあぁっ！！`)**, NOT `ぬかぁー！！` (Spec C likely misheard/displaced Homare's guttural `19:49–19:51` yell `その顔っ` [`sono kaa—!!`]).
  - `FRM-HI` (`rev_check_strip13_ko_20m02_20m07.jpg`, `3 fps`): During `20:03.67–20:06.00`, Mari's face is held in tight close-up with tears streaming and **teeth clenched tight in a fierce triumphant grin** (mouth closed across the punch follow-through, after opening briefly at `20:02.33`), matching `dialogue_index.csv` leaving Cue 291 blank/unattributed. Thus, while `あっ！！` is confirmed, whether it represents Homare's off-screen knockout cry or Mari's finishing exertion cry remains honestly `GENUINELY_OPEN`.

#### `D3f` — Ōtsu Household Verification, Off-Screen C161–163, Family Cheers & `コータ` (`山本和臣`) ED Credit Mystery
- **Verdicts:**
  - **Ōtsu household visual/vocal identity & Principal `§6.3` name-swap errata:** **`CONFIRMED`** (`誠` = father, messy black hair/glasses/stubble; `祥弥` = blonde brother; `江万` = short blonde-grey haired grandmother with glasses; `恵子` = deceased mother heard in hospital flashback `20:16–20:40`). Note: E08 never pronounces `祥弥`'s name aloud, so `Shōya` vs. `YOSHIYA` (CSV/EN subs) is flagged as an unverified reading within strict E08 blind bounds.
  - **Dinner speakers (`10:52–11:11`, C143–150):** **`CONFIRMED`** (`rev_check_still14_10m56s5_otsu_dinner.jpg`, `rev_check_wav07_dinner_10m50_11m14.wav`): C143 `江万`, C144 `誠`, C145–146 `江万`, C147 `祥弥`, C148 `茉里` (plus uncaptioned surprised male `ん？` immediately after), C149 `江万`, C150 `茉里`.
  - **Day 2 off-screen C161–163 (`11:52–11:57`):** **`CONFIRMED` with nuance** (`rev_check_wav08_day2_box_offscr_11m30_11m58.wav`): C161 (`まり すごい……`) is unmistakably younger male **`祥弥`** (refuting CSV `SIGN`), C163 (`明日 決勝やで……!`) is unmistakably adult male **`誠`**, and C162 (`うん`, `11:54.0`) is a soft low-mid warm assent hum (`んん`) best matching **`江万`** (per Spec A/B) though piano chords confound isolated F0 (`177.8 Hz` in `rev_check_extra_f0.json`) — keep slight acoustic caution on C162.
  - **Round 3 family cheers (`19:54–19:57`, C288–289):** **`CONFIRMED` against CSV shift error** (`rev_check_still29_19m54s5_family_cheer.jpg`, `rev_check_wav13b`): **`江万`** (mouth open, fist raised right) yells C288 `そうや、まりー！！`, overlapped at `19:54.8` by **`誠`/`祥弥`** shouting `まりー！！` (plus uncaptioned Coach/teammate yells at `19:57–19:59`).
  - **LANDMARK DISCOVERY — `コータ` (`山本和臣`) ED Credit (`22:37.8`):** **`REVISED` (ALL FOUR FROZEN DRAFTS MISSED THIS!)**
    - All four drafts stated Kōta produces zero audible vocalizations in E08. Direct audition of `03:58–04:25` (`rev_check_wav03`) and `17:42–17:56` (`rev_check_wav12`) confirms **zero** vocalizations in those two scenes.
    - **HOWEVER**, in the UV corridor (`14:52–14:58`), `AO` (`rev_check_wav16_kota_uv_14m51_14m59.wav` & `+10 dB` `rev_check_wav18_kota_zoom_14m56_14m59.wav`), `AM` (`rev_check_fine_profiles.json`: `14:57.50` spikes `+6.5 dB` peak to `-20.9 dBFS` vs. `-27.4 dBFS` at `14:57.00`), and `FRM-HI` (`rev_check_strip12_kota_uv_14m52_14m58.jpg`, `2 fps`) uncover a **discrete, dry, soft closed-mouth human male vocal murmur (`んっ`) at `14:57.5–14:57.9`** right on the slow push-in tight close-up of Kōta's masked face (`strip12` `05.500`), immediately before the `14:58.0` cut to the sunset arena! Because Kōta wears a black mask (no visible lip movement) and high strings play concurrently (`490 Hz` harmonic), we strictly tag the acoustic event as `AO` + `AM`, and its attribution to `コータ` (`山本和臣`)'s sole credited vocalization in E08 as strong **`INF`** — resolving the E08 cast-credit mystery without overclaiming lip-sync.

---

### `D4` — Music Dramaturgy, Acoustic Beds, Digital-Zero & Vocal Pragmatics (`4a`–`4c`)

#### `D4a` — Unbroken Cue 9 (`14:16`–`16:05`) Across Five Locations
- **Verdict:** **Spec C `CONFIRMED` (with +1 s precision refinement: `~109 s`, `14:16`–`16:05.0`, followed by Cue 10 entry at `~16:06.0–16:06.5`); Principal & Spec B (who missed continuity across `15:04–16:04`) `REFUTED`.**
- **Evidence:** `AO` (`rev_check_wav11a_cue9_part1_14m16_15m16.wav`, `rev_check_wav11b_cue9_part2_15m14_16m12.wav`, `rev_check_wav17_cue9_end_15m52_16m10.wav`) + `AM` (`rev_check_telemetry.json`, `rev_check_fine_profiles.json`): Solo cello/violin/strings starting at `14:16` (Clam Dome, `SFM=0.0076`) run **continuously without breaking** through Kōta's UV corridor (`14:52–14:58`, `SFM=0.0073`), Sunset Arena PA (`14:58–15:04`, `SFM=0.0098`), Ferry departure (`15:04–15:14`, `SFM=0.0168`), tuck momentarily beneath the louder diesel boat engine and fisherman's call (`15:14–15:25`), swell right back in cleanly across Coach `草津`/Mari/senior in the dark arena hallway (`15:26–15:48`, `SFM=0.0159`), and continue underneath Luka's arena balcony pickup (`15:55.4` `もしもし？`) and Lara's windy deck call (`15:56–16:04`) before **resolving cleanly at `~16:05.0` right as the ferry cabin door slides shut**. Cue 10 (soft urgent synth/arpeggio pulse + strings) enters at **`~16:06.0–16:06.5`** under `ララ！？今どこ？`.

#### `D4b` — Round 3 Acoustic Architecture (`19:04`–`20:16`) & Digital-Zero Audit
- **Verdicts:**
  - **`19:05–19:19` BGM status:** **`REVISED`** — **Spec B ("ZERO BGM") `REFUTED`**; **Spec C ("hollowed low drone") `REVISED` to precision:** `AO` (`rev_check_wav13a_r3_drop_18m58_19m30.wav`) proves this `13 s` passage (`mean_rms = -23.39 dBFS`, `SFM = 0.012`) is a **low-pass muffled / submerged continuation of the sweeping boxing orchestral strings + muffled crowd roar** beneath Mari's reverberant panting (`はぁ…はぁ…あ、あかん…`), NOT "ZERO BGM" and not purely a non-musical synthetic drone.
  - **`19:19.5–19:22.8` orchestral surge & hard cut:** **Spec C `CONFIRMED`; Spec B (missed) `REFUTED`.** `AO` (`rev_check_wav13a`) confirms a `~3.3 s` urgent rhythmic string-and-percussion swell rising on Homare's flurry and **hard-cutting dead at `~19:22.8`** on Mari's canvas drop.
  - **`19:22.8–20:06.9` (`44.1 s`) unscored comeback:** **Spec B & Spec C `CONFIRMED`** (`rev_check_wav13a`, `rev_check_wav13b`: zero BGM from canvas impact through `まりっ`, panting, `なんで……言うこと聞かんねん`, Homare's `なんやねん その顔っ`, family cheers, and finishing punch).
  - **`20:06.93–20:14.98` (`8.05 s`) non-zero winter-air bed:** **Spec C `CONFIRMED`** (`rev_check_wav13b`, `rev_check_telemetry.json`: `0/805` digital-zero `10 ms` bins, window `mean_rms = -57.21 dBFS`, `min_10ms_rms = -73.04 dBFS`, `peak = -37.38 dBFS`, resolving gently into solo piano at `20:15.0`). Note transparently: Spec C's reported `-61.14 dBFS` reflects the arithmetic mean of `10 ms` dB bins, whereas our `-57.21 dBFS` is true energy RMS across the `8.05 s` window — both independently prove a non-zero ambient bed (zero `-120.0 dBFS` digital silence).
  - **8 Exact PCM Digital-Zero Intervals & FLAC/MKV Equivalence:** **Spec C `100% CONFIRMED`** down to exact sample counts (`§1.2`).

#### `D4c` — Direct Lossless Audition of Spec B's Top 7 Subtitle/Pragmatic Flags
All **7/7** contested pragmatic flags from Spec B are **`100% CONFIRMED`** on lossless PCM WAVs:
1. **`09:13` Cue 126 (`ウソ……`) — `CONFIRMED` + CRITICAL CSV CORRECTION (`rev_check_wav06_bridge_arg_09m08_09m22.wav`):** Spoken by **Mari** (NOT Lara, refuting `dialogue_index.csv`!) as an **explosive shouted accusation `ウソッ！！`**, NOT a quiet trailing ellipsis `ウソ……`, instantly met by Lara's `ウソじゃないっ！！`.
2. **`12:25` Cue 170 (`もう邪魔は させない!`) — `CONFIRMED` (`rev_check_wav09_lisa_whisper_12m18_12m32.wav`):** Delivered by Lisa in a **dead-cold, hushed, lethal whisper/murmur** — ZERO raised volume; the ABEMA SRT exclamation mark directly inverts vocal register.
3. **`19:02.89` Cue 278 (`ハッハッハッ`) — `CONFIRMED` (`rev_check_wav13a`):** **Painful gasping/choking impact-recoil grunts (`うっ / はっ / はっ`)**, zero laughter.
4. **`07:25` Cue 95 (`できるわけがないの.....`) — `CONFIRMED` (`rev_check_wav05_lisa_fb_07m13_07m36.wav`):** Lisa audibly drops `が` (`できるわけないの`).
5. **`11:33` Uncaptioned Referee — `CONFIRMED` (`rev_check_wav08_day2_box_offscr_11m30_11m58.wav`):** Loud, crisp uncaptioned male referee command **`ボックス！`** (`BOX!`) immediately after the Day 2 bell.
6. **`13:59` Cue 194 (`何も知らんなんて`) — `CONFIRMED` (`rev_check_wav10_luka_mari_13m54_14m15.wav`):** Luka speaks colloquial Kansai syncope **`なんも知らんなんて`** (plus uncaptioned `あ` before `ちょ、冷たない？` at `14:10`).
7. **`22:12` Epilogue Uncaptioned Laugh — `CONFIRMED` (`rev_check_wav15_epilogue_22m08_22m28.wav`):** Mari emits a **warm, genuine suppressed chuckle (`くふっ` / `ふっ`)** before `ほんまかな` (`22:14.9`) / Lara's bright `ほんまよ` (`22:16.5`).

---

### `D5` — Sub-Second Visual Mechanics, Props & 1080p Zoom-Certified Text (`5a`–`5e`)

- **`D5a` — Hospital Bed Prop (`20:15.8`):** **Spec A & Spec C `CONFIRMED`; Principal pre-freeze "scissors" `REFUTED` (`§6.3` erratum verified).** `FRM` (`rev_check_still30_20m15s8_hospital_prop.jpg`, `rev_check_crop07_hospital_prop.png`, 3x zoom): Unambiguously a **silver cross/crucifix pendant on a black cord** looped over young Mari's curled-up fingers on the white hospital sheet, with Mother `恵子`'s pale arm in a light-blue hospital sleeve resting upper-left.
- **`D5b` — Round 3 Sub-Second Double Mental Flash (`19:01`–`19:09`):** **Spec C `CONFIRMED`.** `FRM-HI` (`rev_check_strip10_r3_flash_19m01_19m09.jpg`, `6 fps`) + `FRM` (`rev_check_still36_08m44s0_lara_bridge.jpg`): Following the `19:01.00–19:01.66` banner pan, Mari undergoes an exact two-beat memory flash: **Flash #1 (`19:01.83–19:02.16`, `~0.4 s`)** = exact match to **`08:44.0` smiling eyes-closed Lara** lit by the warm golden streetlamp (`still36`), **Flash #2 (`19:02.33–19:02.66`, `~0.4 s`)** = exact match to **`09:41` pale terrified night-profile Lara** (`strip05` `09:40.66–09:41.66`) -> Mari's wide eyes over red gloves (`19:02.83–19:03.83`) -> Homare's blue glove smashing cleanly through guard (`19:04.16`) -> dramatic slow-motion recoil (`19:04.50–19:06.16`) -> blinding white impact flash (`19:06.33–19:07.16`) -> **double-vision POV** of Homare weaving (`19:07.33–19:08.83`).
- **`D5c` — Streetlamp Blackouts & `08:55` L/R Blocking:** **Spec A & Spec C `CONFIRMED` (with luma nuance).** `FRM-HI` (`rev_check_strip04_flicker1_08m315_08m340.jpg`, `8 fps`; `rev_check_strip05_flicker2_09m25_09m42.jpg`, `3 fps`) + `AM` (`rev_check_telemetry.json`): Exactly **`2` warning blackouts** (`08:32.429` `3f`, `08:32.888` `9f`) + **`11` confrontation blackouts** (`09:25.983–09:40.747`, including a `53-frame` / `2.211 s` dark hold at `09:32.364–09:34.575`). Nuance: frames are dark-blue near-black silhouettes (lamp fixture and leaves faintly visible), not pure `#000000`. At `08:55.0` (`rev_check_still09_08m55s0_lamp_bisect.jpg`), the vertical lamppost bisects **Mari screen-left** (standing inside the warm light pool facing left) from **Lara screen-right** (seated on the curb behind the post facing left).
- **`D5d` — Gachapon Recoil (`05:10–05:19`) & Luka Bench Stumble (`14:04–14:15`):** **Spec A `CONFIRMED`.** `FRM-HI` (`rev_check_strip02_gachapon_05m10_05m20.jpg`, `2.5 fps`): At `05:13.20–05:13.60` Lara hunches clutching her torso **before** Luka kneels beside her at `05:14.00`; at `05:15.60` she drops the red-and-clear capsule, which rolls across green/white floor tiles (`05:17.20–05:19.20`) revealing a **grey Lake Biwa fish figurine** (`滋賀県コレクション 400円`). `FRM-HI` (`rev_check_strip08_luka_stumble_14m04_14m15.jpg`, `2.5 fps`): As Mari stalks screen-right (`14:08.80–14:11.20`), Luka clips the **right edge of the park bench** and pitches forward off-balance at `14:11.60–14:12.80` synchronously with Cue 200 `オッ` (`rev_check_wav10`).
- **`D5e` — 1080p Zoom-Certified Kanji, Props & Text Adjudications:** (Full verbatim table in `§5.2` below; headline verdicts here:)
  - **Mari's VA (`22:37.8`, `rev_check_crop10`):** **`川石奈奈`** (`CONFIRMED` Principal; `川石奈々` Spec A & B `REFUTED`).
  - **作画監督 / ゲストキャラクターデザイン (`22:33.5`, `rev_check_crop09`, 6x `rev_check_crop11`):** **`簑島綾香`** (`簑`, bamboo radical `⺮` U+7C11, `CONFIRMED` Spec A & B; `蓑島綾香` grass radical `艹` Principal `REFUTED`).
  - **Bracket R1 opponent (`11:51.5`, `rev_check_crop05`):** **`高岡 葵`** (`富山県 三之宮高校`, `CONFIRMED` Principal & Spec B; `高岡 莢` Spec A `REFUTED`).
  - **Cheer banner (`02:36.0`, `rev_check_still04`, `rev_check_still39`):** **White cloth sheet** with rainbow-painted **`近江 の 稲妻`**, red & blue branching coral, and green/red/blue/yellow painted fish (+ digital tablet coral photo) — **Spec C ("green-and-yellow") `REFUTED`**.
  - **Business card (`05:35.5`, `rev_check_still08`, `rev_check_crop02`):** **`滋賀県立 琵琶湖博物館 / 潮見 リサ / Lisa Shiomi`** (`CONFIRMED`); right-hand address/phone script is stylized/partially illegible; Kōta & Lisa's hands holding tray are bare.
  - **Phone slip (`16:03.5`, `rev_check_still26`, `rev_check_crop06`):** **`秋月 ルカ / 080-6851-3[thumb-obscured]`** above Lara's fish-motif stitched pouch.
  - **Farewell letter (`10:53.0`, `rev_check_still13`, `rev_check_crop03`):** Verbatim readable lines confirmed (`急にいなくなってしまって、ごめんなさい。 / この家で過ごせた時間は、今でも大切に思っています。 / ……迷惑をかけてしまったこともあった…… / 本当に、ありがとう。`); irregular flat cel-gray marks across the white faces (e.g., across `本当に、ありがとう。`) match the exact opaque cel-gray palette of the fold shadows rather than translucent water rings — **dried tear/water stains vs. stylistic paper-crumple shading is preserved `GENUINELY_OPEN`**.
  - **Victory certificate (`22:25.0`, `rev_check_still32`, `rev_check_crop08`, `rev_check_crop12`):** Verbatim **`賞状 / 女子バンタム級 優勝 / 大津 茉里 殿 / 貴方は第二十二回全国U-18ジュニアボクシング大会において頭書の成績を収めたのでその栄誉を讃えこれを賞します / 令和八年八月二十三日 / 公益社団法人 全国ボクシング連盟`** (`August 23, 2026`, cross-verified by arena poster `2026 / 8 21` in `still29`).
  - **Villa tray (`11:13.0`, `rev_check_still15`, `rev_check_crop04`):** **`NEW スーパーバニラ / バニラ味 / ラクトアイス`** cup + brass spoon beside red sea-bream `sugata-zukuri` sashimi, sea grapes, kombu rolls, scallop-shell chopstick rest.

---

### `D6` — High-FPS Verification of Graphic Match Dissolves & Starlight/Monolith Plunge
- **Graphic Match Dissolve #1 (`11:11.33–11:12.50`, `~1.17 s`, `rev_check_strip06_match1_fish_11m105_11m135.jpg`, `6 fps`):** **`CONFIRMED`** (Spec A & C). Exact 1:1 overhead spatial registration transforming Mari's left-facing half-eaten grilled blue-back fish + rice bowl into Lara's left-facing whole red sashimi fish + rice bowl + `NEW スーパーバニラ` on the red lacquer tray.
- **Graphic Match Dissolve #2 (`13:27.25–13:28.50`, `~1.25 s`, `rev_check_strip07_match2_hand_13m26_13m33.jpg`, `4 fps`):** **`CONFIRMED`** (Spec A & C; Principal hand attribution refuted). Exact registration onto Father `誠`'s broad tanned right hand resting over the green `の` inside the yellow van trunk.
- **`12 fps` Starlight Flash & Monolith Plunge (`17:20.5–17:25.5`, `rev_check_strip09_star_monolith_17m205_17m255.jpg`):** **`REVISED` (SYNTHETIC RESOLUTION — BOTH DRAFTS SAW HALF OF A CONTINUOUS `4 -> 8` TRANSFORMATION!):**
  - `17:21.250–17:21.416` (`4 frames`, `gpu_blackdetect`): Confirmed near-black shutter, **not** empty blank black — a pinpoint **4-pointed cyan (`17:21.25`) -> emerald-green (`17:21.33`) spark** ignites at center screen.
  - `17:21.41–17:21.50`: Expands into a crisp **4-pointed** white starburst with chromatic cyan/magenta/green fringes (**what Spec A & Spec C saw**).
  - **`17:21.58–17:22.16`:** Four diagonal rays sprout cleanly between the cardinal axes, transforming the star into an **unmistakable 8-pointed white/prismatic starburst** (**what Principal saw**).
  - `17:22.25–17:22.33`: Rapidly contracts while staying **8-pointed**, shifting through **electric cyan (`17:22.25`) -> vivid emerald-green (`17:22.33`)**.
  - `17:22.41–17:23.08`: Cuts to a dark metallic/stone concentric dome-aperture expanding toward the viewer -> `17:23.16–17:25.33` cuts to the **pointed dark spindle-pod monolith plunging nose-first** down a crimson-orange swirling maelstrom, emitting circular shockwave rings (`17:24.66–17:25.00`) before plunging into a vertical splash column at `17:25.41` (`AM` `rev_check_telemetry.json`: `peak = 0.0 dBFS`, `low_ratio = 0.826`).

---

### `D7` — Adversarial Stress-Test of Psychological, Relational & Methodological Claims

1. **Mari's `なんで……言うこと聞かんねん……！` (`19:43`, `rev_check_wav13b`) — `GENUINELY_OPEN` (Guard Against Single-Target Reduction):**
   - Physically grounded (`CAV`/`AO`): Mari has just taken a concussive knockdown, suffered double vision, dropped to the canvas, and is sobbing uncontrollably while trying to force her exhausted body back up. In the immediate diegetic frame, the line naturally targets **her own body/tears refusing to obey**. Simultaneously, structurally across E08's parallel climax, it resonates directly with her earlier frustration at Lara refusing to obey (`お姉のとこ帰りっ`). Any draft claiming *only* "directed at Lara" or *only* "directed at her body" overstates psychological certainty; the **dual-layered ambiguity** should be explicitly preserved (`INT` / `GENUINELY_OPEN`).
2. **Mari's `絶対やで / 絶対……約束な` (`22:19–22:24`, `rev_check_wav15`) — `REVISED` (Prosody Supports Gravity; "Survival Vow" Remains `INF`/`INT`):**
   - `AO` (`rev_check_wav15_epilogue_22m08_22m28.wav`) proves an unmistakable **prosodic drop**: after Mari's warm chuckle (`22:12`) and light exchange (`ほんまかな` / `ほんまよ`), her pitch drops, tempo slows, and warmth yields to quiet, measured gravity on `……絶対やで` (`22:19.1`) and `絶対……約束な` (`22:21.2`), answered softly and solemnly by Lara (`うん……約束`, `22:24.1`). This **refutes** reading the moment as purely playful cake banter. Yet Mari never explicitly mentions mortality or foam here; reading the vow as a displaced **survival promise** ("stay alive until I become world champion") is a compelling, well-grounded **`INT`**, NOT a literal `TXT` fact.
3. **Lisa's Polarity (Control vs. Sisterly Care) — `REVISED` (Hold Both Poles in Tension):**
   - Drafts that frame Lisa purely as a "coercive captor/antagonist" flatten primary domestic evidence: our non-focal audit uncovered an entire **`アイスクリーム` chest freezer** installed inside the lakeside villa living room (`04:26` `still07`, `11:26` `still16`), directly supplying the ordinary convenience-store **`NEW スーパーバニラ (ラクトアイス)`** cup + brass spoon Lisa places beside luxury sea-bream sashimi for Lara (`11:13` `still15`), alongside genuine vocal vulnerability (`できるわけないの`, `07:25` `wav05`). Conversely, drafts romanticizing her care flatten her institutional isolation of Lara (`11:26`, `14:16`), possessive demand (`ララを返してほしいの`), and chilling hushed threat (`もう邪魔はさせない`, `12:25` `wav09`). Primary evidence supports **anxious, controlling sisterly devotion coupled with ruthless protective exclusion** (`INT`), not a caricature on either pole.
4. **Mari's `死んでほしくない` (`09:56`) & Lara's `ほんまよ` (`22:16`) — `REVISED` (Sociolinguistic Restraint):**
   - Attributing `死んでほしくない` (`09:56`) to a deliberate "Tokyo Standard code-switch" (`SPEC_B`) over-interprets morphosyntax: Shiga/Kansai teenagers routinely use `〜てほしくない` in unguarded earnest speech (whereas `〜てほしゅうない` sounds archaic/dialect-heavy), so treating it as intentional code-switching is **`GENUINELY_OPEN` / `INF`**, not proven. By contrast, Lara's **`ほんまよ`** (`22:16`, `wav15`) *is* directly grounded as a playful immediate lexical echo of Mari's `ほんまかな` (`22:14.9`) combined with Lara's own standard feminine particle `よ` (`TXT`/`AO`).
5. **Lara's Gachapon Recoil (`05:11–05:17`, `rev_check_strip02`) — `CONFIRMED` Somatic Lean (`INF`), Keep Minor Openness:**
   - `FRM-HI` (`strip02`) provides crucial timing proof: Lara hunches clutching her torso at **`05:13.20–05:13.60` BEFORE Luka kneels into frame at `05:14.00`**, accompanied by Lisa's voiceover (`ララの身体に……異変はない?`). This strongly favors **somatic deterioration onset** (`INF`), while acknowledging off-camera proximity/anticipation cannot be 100% excluded.
6. **Principal Section 6 Contamination Audit (`partial_spec_a_exposure_during_recovery: true`):**
   - **Audit Finding: `VERIFIED CLEAN RECOVERY` (Zero Unverified Leakage; Independent Primary Proof Settles Every Item).**
   - Principal transparently recorded `blind_order_achieved: false` specifically for `§6` (while Parts 1–4 and Specs A/B/C/CR remain `true`). Checking every concrete factual item in `§6.1–§6.3` independently against fresh primary E08 MKV/FLAC witnesses shows: (a) ALL four `§6.3` factual errata (`20:15.8` silver cross pendant, Ōtsu family names `誠`/`祥弥`/`江万`, van speaker `江万`, bracket `高岡 葵`) are **100% independently verified** by primary evidence (`crop07`, `still14`, `strip11a/b`, `wav14`, `crop05`); (b) Principal did *not* copy Spec A's errors (`§2.1` C17+C18 merge, `§2.5` Lara reading balcony chat aloud, `高岡 莢`, `川石奈々`); and (c) Principal still missed two errors that our independent review caught (`E08-OBS-009` Match Dissolve #2 hand -> Father `誠`, and `蓑島綾香` -> `簑島綾香`), confirming independent adjudication rather than copy-over.

---

## 4. Reviewer-Selected Non-Focal Checks (`NF1`–`NF5`)

To test whether synthesis flattened ordinary-life or supporting-character evidence outside the Principal's focal highlights, five independent non-focal passages were directly audited:

1. **`NF1` — Zeze Minami Boxing Gym Ordinary Morning (`02:21–02:32`; `rev_check_still02`, `rev_check_still03`, `rev_check_wav02`):**
   - `FRM` (`still02`, `02:24.5`): Yellow poster `大会まであと 1 日!!` (taped red `1` over prior days) sits above two non-focal national bracket sheets — blue **`男子フライ級`** (`…山 歩夢`, `…崎 匠澄`) and pink **`女子フライ級`** (`川口 愛莉`, `佐渡 愛音`, `綾部 璃乃`) — anchoring Mari's tournament inside a lived-in multi-division national sport ecosystem.
   - `FRM` (`still03`, `02:28.0`) & `AO` (`wav02`): Before Coach `草津` dismisses practice (`02:25`), heavy-bag thuds, jump-rope slaps, and **uncaptioned female boxing kiai** (`02:21.5–02:24.8`, confirming Spec B `#3`) ground gym routine; center-back stands the **high-ponytail carrot-tie senior boxer** (`15:45` C216!) in blue gloves and green shorts alongside three teammates (including a buzz-cut male `男子部員`), beneath motivational calligraphy (`為せば成る`, `不撓不屈`, `必ず報われる`).
2. **`NF2` — Lakeside Villa Domestic Architecture, Clock Bridge & Hidden Freezer (`04:08–04:26`, `11:26`; `rev_check_still05`–`still07`, `rev_check_still16`, `rev_check_wav03`):**
   - `AO` (`wav03`): Pendulum wall-clock ticking enters cleanly as a diegetic sound bridge at **`~04:14`** (confirming Spec C) before the visual clock cut (`04:21`, `still06`, hands at **`~5:30 PM`** sunset), later mirrored at nighttime (`11:26`, `still16`, hands at **`~7:06 PM`** under stars).
   - `FRM` (`still05`, `still07`, `still16`): Reveals **three details missed by all four drafts**: (1) Kōta's hands are **bare** (no white gloves; cool tint at `04:08` is through the car window glass); (2) a **framed blue abstract silhouette of Lake Biwa** hangs right of the villa window; and (3) a white commercial **`アイスクリーム` chest freezer** sits prominently in the lower-left corner of the living room at BOTH `04:26` and `11:26`, concretely foreshadowing Lisa serving Lara `NEW スーパーバニラ` at `11:13` (`still15`)!
3. **`NF3` — Luka's Unread Morning Texts & Homare's Silent Pre-Final Sizing-Up (`10:47`, `11:56`; `rev_check_still12`, `rev_check_still19`):**
   - `FRM`/`TXT` (`still12`, `10:47.0`): Luka's phone displays exact timestamps and zero read receipts: `ララ (7:21): しばらく会えない` -> `ルカ (9:03): てんとう虫見に / こーへんの！？` -> `ルカ (12:20): また連絡して 😎✨` — illustrating ordinary teenage emotional buoyancy masking confusion five hours after Lara's disappearance.
   - `FRM` (`still19`, `11:56.5`): Immediately after Mari's Day 2 semifinal win (`still37`/`still38`), **Homare Fukuchiyama (`福知山 誉`)** stands wordlessly in the shadowy corridor doorway (blue singlet, taped fists, water bottle) staring toward the bright arena light — a quiet sports-drama beat largely omitted from the relational-heavy drafts.
4. **`NF4` — Lake Biwa Ferry Civilian & Royal Trident Motif (`15:14–15:25`, `16:07`; `rev_check_still24`, `rev_check_still27`, `rev_check_wav11b`):**
   - `FRM` (`still24`, `still27`) & `AO` (`wav11b`): The friendly fisherman wears an olive **`SAKANA`** cap with a red fish/bobber logo, speaking relaxed Shiga/Kansai (`うん、いま船乗って帰ってるところやで！` + uncaptioned `うん` at `15:22`, confirming Spec B `#27`), walking down the cabin aisle past childlike boat-safety sketches on the corkboard — mundane public-transit texture that directly enables Lara's rescue call. Simultaneously, `still27` reveals a **shared gold trident crest (`Ψ`)** on Kōta's jacket chest and Lisa's red belt buckle, visually uniting them as royal merfolk attendants.
5. **`NF5` — Mari's Bedroom Domestic Material Culture Arc (`10:12–10:14`, `12:26–12:42`, `22:18`; `rev_check_still10`, `still11`, `still20`–`still22`, `still31`):**
   - Tracks an unobtrusive visual-object arc across E08 largely compressed in synthesis: dawn wake-up (`still10`, `SIGA` Saturn tee, **boxer-glove alarm clock reading `6:17 AM`**, single white daisy in a red `ココア` tin) -> Lara's neatly folded futon topped with her letter & phone (`still11`) -> starburst-cracked arched mirror right after Lisa's whisper (`still20`, `12:26`) -> Gon/Grace's aquarium containing a **miniature blue clam + faceted purple monolith crystal** (`still21`, `12:32.5`, domestic microcosm of Lara's clam dome & the falling monolith!) -> Mari lying supine with her teal whale plushie (`still22`, `12:42`) -> epilogue shelf (`still31`, `22:18`) displaying the framed championship photo beside `チャンプ 21/22` and a book spine literally titled **`勝ちフラグ`** ("Victory Flag")!

---

## 5. Master `dialogue_index.csv` QA & Verified 1080p Staff/Cast/Text Correction Table

### 5.1 Systematic `dialogue_index.csv` Error Audit (`336` Cues)
Cross-checking all 336 rows of `03_ai_analysis\SL_ep08_screenshots\dialogue_index.csv` (`rev_check_csv_compact.txt`) against primary MKV/FLAC witnesses reveals **four systematic error classes** (downstream integrators MUST NOT trust `paired_speaker` blindly):

| Error Class | Affected Cues (Calibrated MKV Time) | CSV `paired_speaker` / `paired_text` Error | Primary-Source Verified Truth |
| :--- | :--- | :--- | :--- |
| **`SIGN` / ASS-Vector Misalignment Overwriting Spoken Dialogue** | **C24–26** (`02:35–02:43`)<br>**C143** (`10:52`)<br>**C161** (`11:52`)<br>**C222** (`16:03`)<br>**C277** (`18:59`)<br>**C335–336** (`22:24–22:27`) | C24–26: `SIGN` (`Omi's Lightning`)<br>C143: `SIGN` (letter text)<br>C161: `SIGN` (bracket title)<br>C222: `SIGN` (`Luca Akizuki`)<br>C277: `SIGN` (`Omi's Lightning`)<br>C335–336: `SIGN` (`m 0 0 l 230 0 l 230 215 l 0 215`) | C24–26: **Lara** (`オウダンマク…`)<br>C143: **Grandmother `江万`** (`こんな手紙だけで…`, `wav07`)<br>C161: **Brother `祥弥`** (`まり すごい……`, `wav08`)<br>C222: **Lara** (`もしもし？聞こえてる？`, `wav17`)<br>C277: **Mari** (`……負けたくない！`, `wav13a`)<br>C335–336: **Lara** (`うん… / 約束`, `wav15`) |
| **Wrong Spoken Character Attribution** | **C126** (`09:13`)<br>**C158** (`11:36`)<br>**C239** (`16:41`)<br>**C243** (`16:48`)<br>**C246** (`16:52`)<br>**C264** (`18:17`)<br>**C276** (`18:57`)<br>**C287–289** (`19:51–19:56`) | C126: `LARA` (`ウソ……`)<br>C158: `KUSATSU` (`いけ！前へ前へ！`)<br>C239: `TOURNAMENT ANNOUNCER` (`私は……`)<br>C243: `TOURNAMENT ANNOUNCER` (`茉里の……試合……?`)<br>C246: `TOURNAMENT ANNOUNCER` (`ララがくる思って…`)<br>C264: `LARA` (`シュッ`)<br>C276: `FEMALE CLUB MEMBER B` (`嫌や！！`)<br>C287: `EMA` (`シュ シュ シュ`), C288–289: `YOSHIYA` (`そうやマリー / マリー`) | C126: **Mari** shouted `ウソッ！！` (`wav06`)<br>C158: **Female teammate** (green headband, `still17`, `wav08`)<br>C239: **Lara** (`私は……`)<br>C243: **Lara** (`茉里の……試合……?`)<br>C246: **Luka** (`ララがくる思って来てもうた`)<br>C264: **Mari** boxing breath (`シュッ`)<br>C276: **Mari** (`嫌や！！`, `wav13a`)<br>C287: **Mari** punches; C288: **`江万`** (`そうや、まりー！`); C289: **`誠`/`祥弥`** overlap (`wav13b`, `still29`) |
| **Blank Unattributed Vocal Cues** | **C162** (`11:54`), **C200** (`14:12`), **C252** (`17:17`), **C278** (`19:02`), **C282–283** (`19:25–19:43`), **C290** (`19:58`), **C291** (`20:03`) | `[BLANK]` | C162: **`江万`** (`うん`, `wav08`, see caution); C200: **Luka** (`オッ`, `wav10`, `strip08`); C252: **Lara** (`ん…！`); C278/282/283/290: **Mari** (`wav13a/b`); C291: **`あっ！！`** (`GENUINELY_OPEN`: Homare vs Mari) |
| **Unverified Reading Variant** | **C18, C147, C288–289** | `YOSHIYA` | ED kanji is **`祥弥`** (`crop10`); name is never spoken aloud in E08, so `Yoshiya` vs. `Shōya` cannot be certified inside strict E08 blind scope. |

### 5.2 Verified 1080p On-Screen Text, Bracket & ED Staff/Cast Master Table
| Timestamp & Witness | Category | Exact 1080p Zoom-Certified Text | Disputed Draft Readings Adjudicated |
| :--- | :--- | :--- | :--- |
| `02:24.5` (`still02`) | Gym Countdown & Brackets | `大会まであと 1 日!!` / `第22回 全国 U-18 ジュニアボクシング大会` `【男子フライ級】` / `【女子フライ級】` (`川口 愛莉`, `佐渡 愛音`, `綾部 璃乃`) | Non-focal verification (`NF1`). |
| `02:36.0` (`still04`, `still39`) | Cheer Banner | White cloth: rainbow **`近江 の 稲妻`** (green `の`), red & blue coral, green/red/blue/yellow fish | Refutes Spec C `"green-and-yellow"`. |
| `04:26.0`, `11:26.0` (`still07`, `still16`) | Villa Freezer | **`アイスクリーム`** | Missed by all 4 drafts (`NF2`). |
| `05:35.5` (`still08`, `crop02`) | Business Card | **`滋賀県立 琵琶湖博物館`** / **`潮見 リサ`** / **`Lisa Shiomi`** | Confirmed verbatim. |
| `10:47.0` (`still12`) | Luka's Phone | `ララ 7:21: しばらく会えない` / `9:03: てんとう虫見に こーへんの！？` / `12:20: また連絡して 😎✨` | Confirmed verbatim (`NF3`). |
| `11:13.0` (`still15`, `crop04`) | Villa Tray Cup | **`NEW スーパーバニラ / バニラ味 / ラクトアイス`** | Confirmed verbatim (`D5e`/`D7`). |
| `11:51.5` (`still18`, `crop05`) | 8-Boxer Bantamweight Bracket | `第22回 全国 U-18 ジュニアボクシング大会 【女子バンタム級】`:<br>1. **`大津 茉里`** (`滋賀県 膳所南高校`)<br>2. **`高岡 葵`** (`富山県 三之宮高校`)<br>3. **`平塚 千春`** (`神奈川県 東出雲高校`)<br>4. **`早川 芽生`** (`山梨県 阪東高校`)<br>5. **`浅口 花帆`** (`岡山県 大塚女子高校`)<br>6. **`長浜 千緒`** (`滋賀県 膳所南高校`)<br>7. **`浜田 李夏`** (`島根県 天海高校`)<br>8. **`福知山 誉`** (`京都府 文英高校`) | Confirms **`高岡 葵`** (Principal & Spec B); refutes **`高岡 莢`** (Spec A). |
| `16:03.5` (`still26`, `crop06`) | Phone Slip | **`秋月 ルカ`** / **`080-6851-3`** (final 3 digits thumb-obscured) | Confirmed verbatim. |
| `19:54.5` (`still29`) | Arena Poster | `全国 U-18 ジュニアボクシング大会` / **`2026 / 8 21`** | Corroborates `令和八年八月二十三日` certificate. |
| `22:18.0` (`still31`) | Bedroom Bookshelf | `第1位`, `チャンプ 21`, `チャンプ 22`, **`勝ちフラグ`** | Non-focal verification (`NF5`). |
| `22:25.0` (`still32`, `crop08`, `crop12`) | Victory Certificate | **`賞状`** / **`女子バンタム級 優勝`** / **`大津 茉里 殿`** / `貴方は第二十二回全国U-18ジュニアボクシング大会において頭書の成績を収めたのでその栄誉を讃えこれを賞します` / **`令和八年八月二十三日`** / **`公益社団法人 全国ボクシング連盟`** | Confirmed verbatim. |
| `22:33.5` (`still33`, `crop09`, `crop11`) | ED Key Staff | `脚本`: **`青瀬 宥介`** / `絵コンテ・演出`: **`吉邉 尚希`** / `作画監督`: **`簑島 綾香`** / `ゲストキャラクターデザイン`: **`簑島 綾香`** / `プロップ協力`: **`高倉 武史`** | **6x pixel zoom certifies `簑島綾香` (`⺮` bamboo radical)** — confirms Spec A & B; refutes Principal `蓑島綾香`. |
| `22:37.8` (`still34`, `crop10`) | ED Cast Column | Left: `ララ 菱川花菜` / `茉里 川石奈奈` / `グレース 深見梨加` / `ルカ 村瀬歩` / `リサ 津田美波` / `コータ 山本和臣` / `ローワン てらそままさき` / `祥弥 大野智敬` / `誠 真殿光昭` / `江万 住友七絵` / `恵子 相川奈都姫`<br>Right: `福知山 生田輝` / `草津 武蔵真之介` / `長浜 相羽あいな` / `三好 有坂涼香` / `副部長 長谷川禄` / `女子部員 小畑穂奈美・岡本美歌・小林都` / `男子部員 田村僚佑` / `釣り人 土井正昭` | **Certifies `川石奈奈` (two `奈`)** — confirms Principal; refutes Spec A & B `川石奈々`. |

---

## 6. Unresolved Disagreements Preserved Open for Integration (`GENUINELY_OPEN`)

The following items legitimately resist categorical resolution from E08 primary evidence alone and MUST be preserved open (or flagged for cross-episode verification) rather than flattened during integration:

1. **`15:45` Cue 216 Senior Boxer Identity (`D3b`):** Visual/bracket/CSV evidence strongly points to **`長浜 千緒`** (`滋賀県 膳所南高校`), refuting unverified `副部長` certainty, yet E08 never speaks `長浜`, `三好`, or `副部長` aloud; final role-to-design lock requires non-blind series/character-sheet reconciliation.
2. **Reading of `祥弥` (`Shōya` vs. `Yoshiya`, `D3f`):** Never pronounced aloud in E08; CSV/EN subs render `YOSHIYA`, drafts render `Shōya` — defer canonical reading to an episode where his given name is spoken.
3. **`14:57.5` UV Corridor Vocalization (`んっ`, `D3f`):** Directly audited as a real, dry, closed-mouth male murmur right on Kōta's solo close-up (`wav16`, `wav18`, `strip12`), plausibly accounting for `コータ` (`山本和臣`)'s E08 ED credit — yet because Kōta wears a black mask (no visible mouth) and high strings sound simultaneously, attribution remains rigorous `INF` rather than lip-sync-certified `CAV`.
4. **`20:03.5` Cue 291 (`あっ！！`) Emitter (`D3e`):** Acoustic cry (`あっ！！` / `うあぁっ！！`) is confirmed and `ぬかぁー！！` is refuted, but because Mari's teeth are clenched grinning across `20:03.67–20:06.00` (`strip13`) and `dialogue_index.csv` leaves C291 blank, whether the cry belongs to Homare (taking the knockout blow off-screen) or Mari (effort cry) remains `GENUINELY_OPEN`.
5. **`10:53` Farewell Letter Gray Blotches (`D5e`):** Flat opaque cel-gray marks on the white paper (`still13`, `crop03`) match the paper-fold shadow palette — whether they represent dried tear/water stains or stylistic paper-wrinkle shading remains `GENUINELY_OPEN`.
6. **Interpretive & Sociolinguistic Ambiguities (`D7`):** (a) Dual target of Mari's `なんで……言うこと聞かんねん……！` (`19:43`, own battered body/tears vs. Lara); (b) displacement of Mari's grave `絶対……約束な` (`22:19`) into an unstated survival vow (`INT`); (c) whether `09:56` `死んでほしくない` reflects intentional code-switching vs. ordinary Shiga youth grammar; (d) minor off-camera startle residual alongside strong somatic timing in `05:13` gachapon recoil.

---

## 7. Complete Index of Inspected `rev_check_*` Primary Assets

All assets reside in `[external-av-audit-workspace]\01_Working_Media\E08\review\`. Every single one of the **85 media witnesses (`39` stills, `12` zoomed crops, `14` high-fps strips, `20` lossless WAVs)** was directly inspected via `read_file`.

### 7.1 Native 1080p Stills (`39`, GPU `-hwaccel cuda`)
`rev_check_still01_00m48s5_shoes.jpg` · `rev_check_still02_02m24s5_gym_board.jpg` · `rev_check_still03_02m28s0_gym_wide.jpg` · `rev_check_still04_02m36s0_banner.jpg` · `rev_check_still05_04m08s5_aide_gloves.jpg` · `rev_check_still06_04m21s0_villa_clock1.jpg` · `rev_check_still07_04m26s0_villa_interior.jpg` · `rev_check_still08_05m35s5_card_vials.jpg` · `rev_check_still09_08m55s0_lamp_bisect.jpg` · `rev_check_still10_10m12s0_bedroom_dawn.jpg` · `rev_check_still11_10m13s8_futon_note.jpg` · `rev_check_still12_10m47s0_luka_phone.jpg` · `rev_check_still13_10m53s0_farewell_letter.jpg` · `rev_check_still14_10m56s5_otsu_dinner.jpg` · `rev_check_still15_11m13s0_villa_tray.jpg` · `rev_check_still16_11m26s0_villa_clock2.jpg` · `rev_check_still17_11m37s5_day2_corner.jpg` · `rev_check_still18_11m51s5_bracket2.jpg` · `rev_check_still19_11m56s5_homare_doorway.jpg` · `rev_check_still20_12m26s0_cracked_mirror.jpg` · `rev_check_still21_12m32s5_tank_crystal.jpg` · `rev_check_still22_12m42s0_mari_bed_plush.jpg` · `rev_check_still23_14m55s0_kota_uv.jpg` · `rev_check_still24_15m19s0_fisherman.jpg` · `rev_check_still25_15m45s0_senpai_scold.jpg` · `rev_check_still26_16m03s5_phone_slip.jpg` · `rev_check_still27_16m07s0_fisherman_cabin.jpg` · `rev_check_still28_19m24s0_mari_shout.jpg` · `rev_check_still29_19m54s5_family_cheer.jpg` · `rev_check_still30_20m15s8_hospital_prop.jpg` · `rev_check_still31_22m18s0_bedroom_shelf.jpg` · `rev_check_still32_22m25s0_victory_cert.jpg` · `rev_check_still33_22m33s5_ed_staff.jpg` · `rev_check_still34_22m37s8_ed_cast.jpg` · `rev_check_still35_19m56s5_coach_senpai.jpg` · `rev_check_still36_08m44s0_lara_bridge.jpg` · `rev_check_still37_11m45s0_day2_win.jpg` · `rev_check_still38_11m48s0_day2_win2.jpg` · `rev_check_still39_02m42s0_lara_smile.jpg`

### 7.2 Zoomed Lossless PNG Crops (`12`, 2x–6x from 1080p Stills)
`rev_check_crop01_shoes_foam.png` · `rev_check_crop02_business_card.png` · `rev_check_crop03_farewell_letter.png` · `rev_check_crop04_vanilla_cup.png` · `rev_check_crop05_bracket_names.png` · `rev_check_crop06_phone_slip.png` · `rev_check_crop07_hospital_prop.png` · `rev_check_crop08_victory_cert.png` · `rev_check_crop09_ed_staff.png` · `rev_check_crop10_ed_cast.png` · `rev_check_crop11_minoshima_kanji.png` · `rev_check_crop12_cert_text.png`

### 7.3 High-FPS Timestamped Contact Strips (`14`, `2`–`12 fps`, GPU `-hwaccel cuda`)
`rev_check_strip01_coldopen_00m30_00m51.jpg` · `rev_check_strip02_gachapon_05m10_05m20.jpg` · `rev_check_strip03_balcony_06m16_06m33.jpg` · `rev_check_strip04_flicker1_08m315_08m340.jpg` · `rev_check_strip05_flicker2_09m25_09m42.jpg` · `rev_check_strip06_match1_fish_11m105_11m135.jpg` · `rev_check_strip07_match2_hand_13m26_13m33.jpg` · `rev_check_strip08_luka_stumble_14m04_14m15.jpg` · `rev_check_strip09_star_monolith_17m205_17m255.jpg` · `rev_check_strip10_r3_flash_19m01_19m09.jpg` · `rev_check_strip11a_van_cabin_20m48_20m57.jpg` · `rev_check_strip11b_van_cabin_20m57_21m06.jpg` · `rev_check_strip12_kota_uv_14m52_14m58.jpg` · `rev_check_strip13_ko_20m02_20m07.jpg`

### 7.4 Lossless FLAC PCM Audio Witnesses (`20`, `pcm_s16le`, No `-hwaccel cuda`)
`rev_check_wav01_coldopen_00m28_00m515.wav` · `rev_check_wav02_gym_02m21_02m32.wav` · `rev_check_wav03_kota_car_clock_03m58_04m25.wav` · `rev_check_wav04_balcony_06m15_06m34.wav` · `rev_check_wav05_lisa_fb_07m13_07m36.wav` · `rev_check_wav06_bridge_arg_09m08_09m22.wav` · `rev_check_wav07_dinner_10m50_11m14.wav` · `rev_check_wav08_day2_box_offscr_11m30_11m58.wav` · `rev_check_wav09_lisa_whisper_12m18_12m32.wav` · `rev_check_wav10_luka_mari_13m54_14m15.wav` · `rev_check_wav11a_cue9_part1_14m16_15m16.wav` · `rev_check_wav11b_cue9_part2_15m14_16m12.wav` · `rev_check_wav12_kota_boat_17m42_17m56.wav` · `rev_check_wav13a_r3_drop_18m58_19m30.wav` · `rev_check_wav13b_comeback_19m30_20m16.wav` · `rev_check_wav14_van_ride_20m48_21m07.wav` · `rev_check_wav15_epilogue_22m08_22m28.wav` · `rev_check_wav16_kota_uv_14m51_14m59.wav` · `rev_check_wav17_cue9_end_15m52_16m10.wav` · `rev_check_wav18_kota_zoom_14m56_14m59.wav`

### 7.5 Reproducible Scripts & Telemetry Logs (`9`)
`rev_check_telemetry.py` · `rev_check_telemetry.json` · `rev_check_extract_media.py` · `rev_check_crops_and_profiles.py` · `rev_check_fine_profiles.json` · `rev_check_micro.py` · `rev_check_extra_f0.json` · `rev_check_cues_csv.txt` · `rev_check_csv_compact.txt`
