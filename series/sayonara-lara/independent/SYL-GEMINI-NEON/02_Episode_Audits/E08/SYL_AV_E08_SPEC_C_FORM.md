---
series: "Sayonara Lara (さよならララ)"
episode: "E08"
episode_title: "第8話「決勝戦の夜」"
specialist: "Specialist C — Audiovisual Form and Directorial Construction"
audit_mode: "Independent Blind Primary-Source Audit"
blind_order_achieved: true
freeze_state: "FROZEN"
calibrated_duration_s: 1440.125
calibrated_duration_tc: "24:00.125"
primary_video: "[external-primary-source-root]/source_media/[SubsPlease] Sayonara Lara - 08 (1080p) [B6C8BA30].mkv"
primary_audio: "[external-primary-source-root]/03_ai_analysis/audio/ep08.complete-audio.flac"
derived_workspace: "[external-av-audit-workspace]/01_Working_Media/E08/spec_c/"
derived_assets_verified:
  stills_1080p: 48
  contact_strips_high_fps: 11
  lossless_wav_clips: 11
  deterministic_json_reports: 3
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Episode 08 (`第8話「決勝戦の夜」`) — Specialist C Blind Audit: Audiovisual Form and Directorial Construction

## 1. Blind Isolation Attestation, Perception Verification & Calibrated Clock

### 1.1 Strict Blind Isolation Attestation
This audit was executed under complete blind isolation (`blind_order_achieved: true`, `freeze_state: FROZEN`). Only the authorized E08 primary-source media, E08 bundle CSV indexes, and derived verification assets created under `01_Working_Media/E08/spec_c/` were inspected:
1. **Four overlapping 720p working MP4 segments** (`E08_seg1`–`E08_seg4`, spanning `00:00`–`24:01`) watched and listened to end-to-end via `read_file`.
2. **Primary read-only 1080p MKV** (`[SubsPlease] Sayonara Lara - 08 (1080p) [B6C8BA30].mkv`: `1920x1080`, H.264, `24000/1001` = `23.976 fps`, stereo AAC `44.1 kHz`, duration `1440.125 s` / `24:00.125`), decoded via GPU (`-hwaccel cuda`) for batched 1080p still extraction, high-fps contact strips, and single-pass `blackdetect`/`scdet` telemetry.
3. **Primary read-only lossless FLAC** (`ep08.complete-audio.flac`: `44100 Hz`, 2ch, 16-bit PCM, duration `1440.124807 s`), decoded to lossless PCM (`ep08_full_s16le.wav`, `-vn -acodec pcm_s16le`) for deterministic `10 ms` sample-level silence/RMS measurement and lossless WAV verification clips.
4. **E08 bundle CSV indexes** (`SL_ep08_screenshots/scene_index.csv`, `manifest.csv`, `dialogue_index.csv` — all 336 dialogue cues).

No files in `02_Episode_Audits/`, `03_Provisional_Ledgers/`, `01_Working_Media/E08/diag/`, `spec_a/`, `spec_b/`, `anime-manga-ln-games-analysis`, or any other episode (E01–E07, E09–E12) were read or referenced. No external biographical, discographic, or production knowledge was used to identify staff, composers, singers, or cast; every proper name in Section 8 was read directly from 1080p on-screen credits and diegetic frames.

### 1.2 Direct Perception Capability & Sampling-Limit Mitigation
- **Video/Audio MP4 Perception:** Direct visual and auditory comprehension of `E08_seg1`–`E08_seg4` was verified via `read_file`. Because MP4 ingestion samples video at effectively ~`1 fps`, **no sub-second cut, flicker, dissolve, flash, or audio-visual sync claim rests on MP4 viewing alone**.
- **High-FPS & 1080p Verification:** Every rapid transition, streetlamp flicker, graphic dissolve, starburst impact, sub-second mental flash, and micro-prop was verified via `48` full-resolution `1080p` stills (`s01`–`s48`) and `11` timestamp-burned high-fps contact strips (`1`–`8 fps`, `strip01`–`strip10` incl. `strip04a`/`strip04b`).
- **Lossless Audio & 10 ms PCM Verification:** All musical entries/exits, sound bridges, and silence distinctions were verified both auditorily via `11` lossless WAV excerpts (`wav01`–`wav11`) and deterministically via `10 ms` (`441`-sample) stereo PCM RMS/peak/exact-zero analysis (`audio_metrics_e08.json`).

### 1.3 Calibrated Episode Clock — Three Distributed Timing Anchors
All four MP4 segments, the primary 1080p MKV (`24:00.125`), the lossless FLAC (`24:00.125`), and `manifest.csv`/`dialogue_index.csv` align 1:1 on the episode clock (`MM:SS.mmm`):

| Anchor | Calibrated TC | Visual Event (1080p / Strip Verified) | Audio / PCM Verification (`audio_metrics_e08.json` & WAV) |
| :--- | :--- | :--- | :--- |
| **Anchor 1 (Head Seam)** | `00:51.051` (`00:51.093`–`00:51.613`) | Hard cut from Cold Open close-up of empty pink-and-white shoes & sea foam (`s01_00m48s_shoes_foam.jpg`) to OP opening shot (`00:51.051`). | Exact PCM digital zero (`abs(sample)==0`) for `0.520 s` (`00:51.093`–`00:51.613`, `22,911` samples) immediately preceding OP lead vocal intake (`wav01`). |
| **Anchor 2 (Mid-Episode Act Seam)** | `10:23.592`–`10:24.572` (`10:24.000` cut) | Hard cut from Kota's blue car driving away (`10:23.9`) to daylight exterior of Higashiomi City Notogawa Arena (`10:24.0`, `s16`, `strip05`), followed by Day 1 ring bell (`10:26.5`) and `8月21日 大会一日目` intertitle (`10:27`, `s17`). | Exact PCM digital zero for `0.980 s` (`10:23.592`–`10:24.572`, `43,235` samples) straddling the cut — a silent TV commercial-break seam without an eyecatch card (`wav05`, `[PROD-CONV]`). |
| **Anchor 3 (Tail / ED Seam)** | `22:28.27`–`22:31.77` (`22:28.347`–`22:30.605`) | Victory photo (`s31`) cuts to sky-blue `つづく` card (`22:28.27`–`22:29.39`, `1.12 s`, `s32`), hard cut to black (`22:29.391`–`22:31.768`, `2.377 s`, `strip10`), ED visual fade-in (`22:31.77`). | Exact PCM digital zero for `2.258 s` (`22:28.347`–`22:30.605`, `99,565` samples); ED solo vocal (`「Hearts Glow」`) pre-laps over black at `22:30.61`, `1.16 s` before visual fade-in (`wav08`). |

---

## 2. Macro-Structure & Editing Rhythm: Automated Metrics vs. Frame-Verified Construction

### 2.1 Macro-Structural Architecture
- **No Episode Title Card & No Mid-Episode Eyecatch `[PROD-CONV]`:** Unlike standard TV-anime episodes that insert an episode title card (`第8話「決勝戦の夜」`) after the OP and an eyecatch bumper at the midpoint, E08 omits both. Instead, the midpoint commercial break is marked solely by a `0.980 s` exact digital-zero audio cut across a hard visual transition (`10:23.592`–`10:24.572`, `strip05`/`wav05`), and the post-break tournament progression is punctuated by **three blue-outlined white Mincho date intertitles**:
  1. `8月21日 大会一日目` (`10:27`, `s17`) — overlaid directly over the Day 1 scoreboard.
  2. `8月22日 大会二日目` (`11:30`, `s21`) — overlaid directly over the Day 2 scoreboard after a `1.168 s` black bridge (`11:29.189`–`11:30.357`).
  3. `8月23日 大会三日目 決勝` (`12:53`, `s23`) — overlaid over Lake Biwa's morning ferry wake after a `1.167 s` black bridge (`12:51.647`–`12:52.814`) containing a `0.360 s` digital-zero core.

### 2.2 Automated Shot Metrics (`manifest.csv`) vs. High-FPS Verification
`manifest.csv` (PySceneDetect threshold `0.3`) records `338` shot changes (`339` derived auto-shots; overall ASL `4.248 s`, median `3.003 s`, min `0.251 s`, max `40.165 s`), while single-pass GPU `scdet(t=10.0)` triggers `513` events (+52%). Direct frame inspection reveals that `manifest.csv` substantially undercounts low-luminance night scenes, optical dissolves, and rapid flicker blackouts, yet accurately captures the episode's macro-rhythmic acceleration curve toward the Act 3 climax:

| Macro Section | Calibrated Range | Span (s) | Auto Shots (`manifest.csv`) | Auto CPM | Auto ASL (s) | Auto Median (s) | Shortest / Longest Auto Shot | Frame-Verified Structural Note |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| **Cold Open** | `00:00.000`–`00:51.051` | `51.05` | `4` | `4.70` | `12.76` | `3.94` | `3.00 s` / `40.17 s` (`#1`) | **Severely undercounted:** `strip01` proves **13 true shots (ASL ~`3.93 s`, ~`15.3 cpm`)**; auto-shot `#1` swallowed 10 dark-indigo night cuts. |
| **OP (`さよならララ`)** | `00:51.051`–`02:21.000` | `89.95` | `27` | `18.01` | `3.33` | `1.31` | `0.33 s` / `15.98 s` (`#29`) | Standard kinetic anime OP cadence `[PROD-CONV]`; `scdet` registers dense flash/motion bursts (`01:20`–`01:29`, `01:41`). |
| **Act 1 (Gym, Home, Villa, Bridge)** | `02:21.000`–`10:15.000` | `474.00` | `90` | `11.39` | `5.27` | `4.51` | `0.25 s` / `27.49 s` (`#121`) | Deliberate domestic/conversational pacing, concealing 2+11 lamp blackouts (`#118`), collapse blackout (`#96`), and confession blackout (`#121`). |
| **Act 2 (Days 1–2, Villa, Clam Dome)** | `10:15.000`–`14:52.700` | `277.70` | `65` | `14.04` | `4.21` | `3.50` | `0.29 s` / `15.64 s` (`#135`) | Rhythmic tightening via tournament/villa intercutting, 2 symmetrical `1.25 s` graphic match dissolves, and clam memory cascade (`strip06`). |
| **Act 3 (Finals, Ferry, Climax, Hospital)** | `14:52.700`–`20:47.600` | `354.90` | `117` | `19.78` | `3.03` | `2.28` | `0.26 s` / `17.77 s` (`#198`) | **Episode velocity apex:** surges to **`22 cpm`** (`17:00`), **`30 cpm`** (`18:00`), **`29 cpm`** (`19:00`) during ferry-to-ring cross-cutting, then decelerates into `8.05 s` sweat-to-snow hold (`strip09`) and `13.65 s` hospital hold (`#304`). |
| **Epilogue (Sunset Drive, Veranda, Photo)** | `20:47.600`–`22:29.000` | `101.40` | `13` | `7.69` | `7.55` | `5.26` | `2.00 s` / `21.48 s` (`#313`) | **Deliberate contemplative decompression** (`5 cpm` in min 21): sustained veranda long takes (`#313`, `21.48 s`), white bloom, trophy shelf, static photo (`strip10`). |
| **ED (`Hearts Glow`)** | `22:29.000`–`24:00.125` | `91.13` | `20` | `13.17` | `4.54` | `2.13` | `0.50 s` / `15.71 s` (`#323`) | Softly paced pastel/illustrated ED sequence `[PROD-CONV]`, ending in fade-to-black `23:58.438`–`24:00.023`. |

**Per-Minute Auto-Cut Velocity Profile (`manifest.csv`, cuts/min):**
`M00: 5` (true `~14`) | `M01: 23` (OP) | `M02: 11` | `M03: 17` | `M04: 13` | `M05: 12` | `M06: 13` | `M07: 7` | `M08: 10` | `M09: 9` (excludes 11 blackouts) | `M10: 12` | `M11: 17` | `M12: 11` | `M13: 13` | `M14: 15` | `M15: 11` | `M16: 13` | **`M17: 22`** | **`M18: 30`** | **`M19: 29`** | `M20: 16` | **`M21: 5`** | `M22: 8` | `M23: 16` (ED).

### 2.3 Audited Automated Blind Spots (High-FPS Verified Corrections)
Direct visual inspection of the longest auto-shots and rapid transitions exposed eight major automated blind spots:
1. **Cold Open Night-Indigo Swallowing (`#1`, `00:00.000`–`00:40.165`, `40.165 s`):** Because all ten shots share an identical deep-indigo night sky and dark shoreline luminance histogram, `manifest.csv` missed every internal cut and even `scdet(t=10)` detected only `00:15.516`. `strip01` (`1 fps`, 42 tiles) confirms **10 distinct shots inside `#1` (`13` total Cold Open shots)**:
   - Shot 1 (`00:00`–`00:03`): Night lakeside wide, dark silhouettes walking screen-left to screen-right.
   - Shot 2 (`00:04`–`00:08`): Medium profile tracking Mari & Lara walking L->R (`SIGA` tee visible).
   - Shot 3 (`00:09`–`00:12`): Close-up Lara speaking (`ねえ、マリ`).
   - Shot 4 (`00:13`–`00:15`): Reverse close-up Mari responding.
   - Shot 5 (`00:16`–`00:19`): Two-shot walking further along shoreline embankment.
   - Shot 6 (`00:20`–`00:23`): Close-up Mari smiling gently.
   - Shot 7 (`00:24`–`00:27`): Close-up Lara looking down/forward.
   - Shot 8 (`00:28`–`00:31`): Medium-wide silhouettes continuing L->R under streetlights.
   - Shot 9 (`00:32`–`00:35`): Low angle on walking legs/feet pacing L->R.
   - Shot 10 (`00:36`–`00:40`): Wide shot as Mari stops and turns back while Lara's footsteps cease behind her.
   - Shots 11–13 (`00:40.17`–`00:51.05`, detected by `manifest.csv`): Mari looking back into empty dark lane (`00:40.17`–`00:43.92`), reverse empty lakeside path (`00:43.92`–`00:46.92`), and static ground-level shot of Lara's abandoned pink-and-white shoes beside evaporating sea foam as Mari's sneaker walks screen-right out of frame (`00:46.92`–`00:51.05`, `s01`).
2. **Collapse Blackout & Porch-Lamp Flashback (`#96`, `07:00.295`–`07:20.983`, `20.688 s`):** Encompasses Lara's under-bridge fainting collapse, a `2.043 s` full visual blackout (`07:13.392`–`07:15.435`, housing the `0.581 s` digital-zero audio drop `07:14.709`–`07:15.290`), and a gentle fade-in to the warm porch-lamp childhood flashback (`07:15.44`–`07:20.98`).
3. **Streetlamp Strobe Sequence (`#118`, `09:24.982`–`09:40.747`, `15.765 s`):** `manifest.csv` and `scdet(t=10)` both logged **0 internal cuts** across `15.77 s` because each blackout snaps back to the exact same static camera setup under the bridge. GPU `blackdetect` + `strip03` (`5 fps`, 48 tiles) confirm **11 discrete lamp blackouts** ranging from `0.083 s` (2 frames) to `2.211 s` (53 frames), preceded by **2 earlier warning flickers** at `08:32.429` (`0.125 s`) and `08:32.888` (`0.375 s`, `strip02`, `8 fps`).
4. **Confession-to-Dawn Transition (`#121`, `09:47.421`–`10:14.907`, `27.486 s`):** Swallows the cut from Mari's tearful close-up (`私…あんたに死んでほしくない`) to the half-moon in night sky (`09:57`), a `3.253 s` blackout (`09:59.391`–`10:02.644`), and dawn bedroom cuts (Gon-chan's fish tank and Mari waking beside Lara's empty futon).
5. **Two Symmetrical `1.25 s` Graphic Match Dissolves (`#135` & `13:27`):** Auto-shot `#135` (`11:04.957`–`11:20.597`, `15.640 s`) completely missed **Graphic Match Dissolve #1** (`11:11.25`–`11:12.50`, `1.25 s`, `strip04a` at `4 fps`), which cross-dissolves the Otsu household's grilled fish plate (`s44`) directly into Lisa's villa tray of red sea-bream (`鯛`) sashimi (`s20`) with near-1:1 spatial plate alignment and both fish heads facing **screen-left**. Two minutes later, **Graphic Match Dissolve #2** (`13:27.25`–`13:28.50`, `1.25 s`, `strip04b` at `4 fps`) matches Lara's pale right hand lifting from the iridescent green giant clam shell (`s45`) directly onto Makoto's right hand resting on the green painted hiragana `の` of the `近江の稲妻` cheer banner (`s46`).
6. **Dark Arena Hallway (`#198`, `15:28.470`–`15:46.238`, `17.768 s`):** Low-key shadow staging in the concrete arena corridor caused `manifest.csv` to merge multiple shot/reverse-shots between Mari, Coach Kusatsu, and Homare (`15:28`–`15:46`).
7. **Sub-Second Mental Double-Flash & Knockdown POV (`19:02`–`19:09`, `strip08`, `4 fps`):** Masked at `1 fps` MP4 rate, `strip08` resolves an exact sub-second editing shock:
   - `19:01.00`–`19:01.75`: Mari pressing forward (`負けたくない！`).
   - `19:02.00`–`19:02.45` (`~0.45 s`): Sudden **bright-flash memory cut** of smiling, warm-lit Lara (`08:44` pose).
   - `19:02.50`–`19:02.75` (`~0.25 s`): Hard-cut **trauma inversion** to terrified, shadow-slashed Lara under the flickering bridge (`09:42` pose) — this split-second juxtaposition visually drops Mari's guard.
   - `19:03.00`–`19:05.75`: Homare steps in and lands a clean counter straight to Mari's chin (`19:04.0`).
   - `19:06.25`–`19:07.00` (`~0.75 s`): Full-screen **radial white impact flash** expanding from center.
   - `19:07.25`–`19:08.75`: **Subjective double-vision/motion-streaked POV** tilting upward toward arena floodlights as Mari collapses.
8. **Epilogue Moon-to-Tank Dark Cut (`#312`, `21:07.226`–`21:25.619`, `18.393 s`):** Merges the nocturnal half-moon (`21:07`–`21:20`) with the dark-indigo cut to Gon-chan's illuminated aquarium (`21:20`–`21:25`) because both share dark blue-black luminance floors.

---

## 3. Cinematography, Framing, Spatial Blocking, Screen Direction & Focalization

### 3.1 Directional Vector & Audience-Exclusive Irony (Cold Open `00:00`–`00:51`)
Throughout Shots 1–9 of the Cold Open (`strip01`), Mari and Lara walk strictly from **screen-left to screen-right**, establishing an unbroken forward momentum. At `00:46.92`–`00:51.05` (`s01`), the camera drops to a locked, low ground-level frame showing Lara's empty pink-and-white shoes sitting beside a translucent cluster of dissipating sea-foam bubbles in the left-center foreground. Mari's lone sneaker enters from screen-left and exits screen-right without turning down. This creates **strictly audience-exclusive focalization**: the camera withholds the foam/shoes from Mari's visual field while pinning them in center-left focus for the viewer just as the warm guitar drops out (`00:46`) before the OP cut.

### 3.2 Spatial Bisection, Barriers & Architectural Framing
The episode deploys vertical architectural dividers systematically whenever interpersonal trust fractures or physical confinement takes hold:
- **Under-Bridge Lamppost Bisection (`08:55`, `s43`):** At the climax of the under-bridge argument, a symmetrical wide shot positions the thick black metal lamppost pole dead-center down the frame's vertical meridian, splitting the sodium-amber pool of light in half: **Mari stands screen-left** (dark athletic silhouette facing right) and **Lara stands screen-right** (white dress facing left), visually locking them into opposing ideological halves before the lamp begins failing.
- **Cracked Mirror Reflection (`12:26`, `s41`):** Following Lisa's balcony threat, Lara is framed solely inside an oval wall mirror split by diagonal fracture lines across her eyes and cheek, using shallow interior framing to materialize psychological splintering without dialogue.
- **Concrete Corridor & Steel Bars (`14:53`, `s42`; `15:28`–`15:46`):** Kota's ultraviolet corridor (`s42`) uses stark one-point linear perspective and overhead fluorescent bars to compress his figure into a tiny dark silhouette at the vanishing point. Immediately afterward, the Notogawa Arena hallway (`15:28`–`15:46`) shoots Mari and Homare through shadowed steel framing and low-key side light, creating a visual rhyme between physical imprisonment and athletic confrontation.
- **Abandoned Ice-Cream Villa Interior (`04:26` `s39`; `11:26` `s40`):** Wide establishing shots inside Lisa's hideout stage large expanses of empty tiled floor, shuttered wood paneling, a glass-top white chest freezer labeled `アイスクリーム` along the left/back wall, and the prominent wall-mounted pendulum clock, framing Lara as diminutive inside a defunct commercial space rather than a lived-in home.

### 3.3 Screen Direction & Axis Geometry
- **Boxing Ring Spatial Consistency (`10:27`–`20:06`):** Across Days 1–3, Notogawa Arena establishes consistent color-coded corner geometry: **Mari occupies the red corner** (red gloves/headgear/trim) and her Finals opponent **Homare Fukuchiyama occupies the blue corner** (blue gloves/headgear/trim), matching the `赤 / 青` scoreboard layout (`s17`, `s21`, `s25`). During Round 2–3 exchanges (`18:35`–`20:05`), rapid whip-cuts and low-angle ring-apron tilts dynamically cross the plane of action only during clinch impacts and knockdowns (`strip08`), preserving spatial legibility of punches while escalating kinetic disorientation.
- **Epilogue Veranda 180° Axis Reversal (`21:25`–`22:13`, `s48`):** Inside the Otsu veranda reconciliation (mirroring the `06:14` warm lantern staging, with Mari now wearing the exact white `SIGA` + ringed-planet T-shirt from the Cold Open and OP), the camera executes a deliberate, calm **180° spatial reversal**:
  - Wide exterior shot (`21:25`–`21:47`, `#313`, `21.48 s`): **Mari sits screen-left, Lara sits screen-right**, framed across the wooden veranda deck with the glowing paper lantern suspended between/above them (`s48`).
  - Interior over-the-shoulder reverse (`21:48`–`22:13`): The camera moves inside the sliding glass doors looking outward, cleanly flipping the horizontal arrangement to **Lara screen-left, Mari screen-right**. Unlike the violent bisection of `s43`, no vertical post divides them; the lantern glow bridges both silhouettes until the frame dissolves into a gentle white bloom (`22:14`, `strip10`).

### 3.4 Focalization Register & Animation Economy
- **Subjective Sensory Intrusion:** Beyond the knockdown double-vision POV (`19:07.25`–`19:08.75`, `strip08`) and sub-second mental flash (`19:02.00`–`19:02.75`), the clam grotto sequence (`14:24`–`14:52`, `strip06`) shifts into an externalized memory theater: translucent, softly glowing memory vignettes float over the emerald dome interior (including a tight close-up of Rowan bearing a glowing crescent moon mark on his forehead at `14:28.5`).
- **Audience-Exclusive Focalization:** Four key beats deliver crucial visual information withheld from the active protagonist: (1) Lara's abandoned shoes & foam (`00:48`, `s01`), (2) Kota's ultraviolet corridor (`14:53`, `s42`), (3) the monolith's celestial plunge into Lake Biwa (`17:21`–`17:25`, `strip07` — unseen by Mari inside the arena), and (4) the symmetrical sleeping drool drops on both Lara's and Mari's cheeks in the sunset car (`20:58`–`21:01`).
- **Animation & Production Register `[PROD-CONV]`:** Standard TV-anime resource allocation is clearly visible: expository domestic scenes (living room dialogue, villa meals, phone-screen inserts `s13`–`s15`/`s18`, tournament brackets `s08`/`s22`, trophy shelf `s30`, and victory still `s31`) rely heavily on held cels, limited lip-flap animation, and slow camera pans/zooms (`[PROD-CONV]`). Full-movement character animation, dynamic hair/fabric physics, expressive facial deformation, volumetric dust/sweat particles, and aggressive camera tilts concentrate specifically in three set-pieces: (a) the under-bridge emotional rupture (`08:30`–`09:59`), (b) the Lake Biwa monolith tidal wave (`17:21`–`17:42`), and (c) the Round 3 championship climax (`18:35`–`20:07`).

---

## 4. Color Scripting & Lighting Design

### 4.1 Macro Color & Luminance Arc
E08 constructs an explicit color-temperature pendulum swinging between **warm amber/gold domesticity & sunset vitality** and **cold indigo/blue nocturnal isolation & institutional shadow**, punctuated by **emerald (memory/grotto)**, **ultraviolet (captivity)**, and **pure whiteout (catharsis)**:

| Time Range | Locale / Scene | Dominant Palette & Lighting Key | Visual Contrast Function |
| :--- | :--- | :--- | :--- |
| `00:00`–`00:51` | Cold Open Night Lakeside | Deep night indigo (`#0D152E`), cool cyan streetlamp rim, pale foam white (`s01`) | Low-key nocturnal mystery; suppresses facial detail until shoes/foam reveal. |
| `02:21`–`03:46` | Boxing Gym & Otsu Home | High-key warm daylight, beige plaster, bold crimson/yellow banners (`s06`–`s09`), warm honey wood interior | Everyday athletic optimism & warm family normality; cheek droplet (`03:27`) breaks warmth via stark close-up stillness. |
| `04:15`–`05:40` | Lisa's Villa (Abandoned Cafe) | Saturated sunset amber/ochre shafts cutting through dust, dark wood shadows, cool teal-white freezer (`s39`, `s12`) | Liminal nostalgia turning clinical/uncanny as three sea-foam vials and museum business card (`s12`) appear. |
| `06:14`–`06:38` | Veranda Night (1st) | Cool evening navy exterior vs. soft golden paper-lantern pool on Lara (`s13`–`s15`) | Warm protective pocket around Lara; prefigures the `21:25` epilogue reconciliation. |
| `06:40`–`09:59` | Under-Bridge Confrontation | Pitch-black perimeter enclosing a single harsh sodium-amber overhead spotlight (`s43`); interrupted by 2 + 11 full blackouts | Chiaroscuro theatrical stage; lighting failure physically enacts the collapse of communication. |
| `10:02`–`10:23` | Dawn Bedroom & Roadside | Desaturated dawn slate-blue, cool cyan aquarium glow, overcast morning roadside (`strip05`) | Emotional hangover & absence (empty futon, farewell letter `s19`). |
| `10:24`–`12:52` | Days 1–2 Arena & Villa Night | Crisp overhead arena fluorescent white/blue (`s16`–`s17`, `s21`–`s22`) alternating with dim ochre/navy villa interior (`s40`–`s41`) | Public daylight sport vs. private nocturnal entrapment. |
| `13:20`–`14:52` | Giant Clam Grotto | Bioluminescent **emerald-aqua** bounce light (`s45`, `strip06`) with pearlescent memory overlays | Otherworldly sanctuary/womb aesthetic completely distinct from both lakeside and arena palettes. |
| `14:53`–`14:57` | Kota's Corridor (`s42`) | Extreme **ultraviolet-magenta/indigo** institutional wash | Single 4-second chromatic shock signalling covert threat/captivity. |
| `14:58`–`20:06` | Finals Climax Cross-Cut | **Golden-orange Lake Biwa sunset** (ferry/shore) cross-cut against **deep indigo-violet & cobalt volumetric spotlights** (arena ring, `s25`, `s29`) | Maximum complementary color contrast (orange/gold vs. cobalt/indigo) keeping the two simultaneous timelines instantaneously separable even at `30 cpm`. |
| `20:06`–`20:15` | Sweat-to-Snow Climax (`strip09`) | Blown-out **pure whiteout** (`20:07`–`20:09`) cooling into **pale ice-blue winter sky** with drifting snowflakes | Visual purge erasing both arena spotlights and violent motion. |
| `20:15`–`20:47` | Hospital Flashback (`s47`) | Cold clinical hospital blue-grey shadows, soft silver gleam on crucifix necklace | Vulnerable childhood origin anchored in cool stillness. |
| `20:48`–`21:07` | Sunset Car Drive | Deep amber-crimson sunset pouring across car backseat | Visual exhale restoring warm domestic harmony (mirrored drool drops). |
| `21:07`–`22:28` | Epilogue Veranda & Morning | Nocturnal indigo -> warm lantern gold (`s48`) -> soft white bloom (`22:14`) -> crisp natural morning daylight (`s30`–`s31`) | Closes the Cold Open's night-indigo anxiety in illuminated daylight permanence. |

### 4.2 Deterministic Black-Interval & Streetlamp Flicker Ledger (`video_black_scdet_e08.json`)
GPU single-pass `blackdetect=d=0.08:pix_th=0.10` logged exactly **23 full-screen black intervals** across E08, verified against `strip02`, `strip03`, `strip07`, and `strip10`:

| # | Start TC | End TC | Duration (s) | Approx. Frames (`23.976 fps`) | Verified Formal Context |
| ---: | :--- | :--- | ---: | ---: | :--- |
| 1 | `07:13.392` | `07:15.435` | `2.043` | `49` | Under-bridge collapse blackout; encloses `0.581 s` PCM digital zero (`07:14.709`–`07:15.290`, `wav03`). |
| 2 | `08:32.429` | `08:32.554` | `0.125` | `3` | **Streetlamp Warning Flicker 1A** (`strip02`, `8 fps`) — early electrical stutter. |
| 3 | `08:32.888` | `08:33.263` | `0.375` | `9` | **Streetlamp Warning Flicker 1B** (`strip02`, `8 fps`). |
| 4 | `09:25.983` | `09:26.108` | `0.125` | `3` | **Climax Lamp Blackout #1** (`#118`). |
| 5 | `09:29.736` | `09:29.862` | `0.126` | `3` | **Climax Lamp Blackout #2**. |
| 6 | `09:30.237` | `09:30.320` | `0.083` | `2` | **Climax Lamp Blackout #3** (shortest 2-frame strobe). |
| 7 | `09:31.989` | `09:32.114` | `0.125` | `3` | **Climax Lamp Blackout #4** (`strip03`, `5 fps`). |
| 8 | `09:32.364` | `09:34.575` | `2.211` | `53` | **Climax Lamp Blackout #5** (sustained `2.21 s` pitch-dark plunge mid-argument, `strip03`). |
| 9 | `09:34.867` | `09:35.117` | `0.250` | `6` | **Climax Lamp Blackout #6** (`strip03`). |
| 10 | `09:35.868` | `09:35.993` | `0.125` | `3` | **Climax Lamp Blackout #7** (`strip03`). |
| 11 | `09:38.120` | `09:38.245` | `0.125` | `3` | **Climax Lamp Blackout #8** (`strip03`). |
| 12 | `09:39.246` | `09:39.413` | `0.167` | `4` | **Climax Lamp Blackout #9** (`strip03`). |
| 13 | `09:39.496` | `09:40.122` | `0.626` | `15` | **Climax Lamp Blackout #10** (`strip03`). |
| 14 | `09:40.622` | `09:40.747` | `0.125` | `3` | **Climax Lamp Blackout #11** (`strip03`), snapping back to shadow-slashed terrified Lara (`09:42`, later reused in `19:02.50` mental flash!). |
| 15 | `09:59.391` | `10:02.644` | `3.253` | `78` | Sustained post-confession blackout after `私…あんたに死んでほしくない`; non-zero piano tail -> aquarium filter (`wav04`). |
| 16 | `11:29.189` | `11:30.357` | `1.168` | `28` | Fade-to-black bridge from Day 1 villa night into Day 2 scoreboard (`s21`); non-zero `-59.05 dBFS` ambient. |
| 17 | `12:51.647` | `12:52.814` | `1.167` | `28` | Fade-to-black bridge from Day 2 night balcony into Day 3 ferry (`s23`); encloses `0.360 s` digital zero (`12:52.495`–`12:52.855`). |
| 18 | `13:11.083` | `13:13.377` | `2.294` | `55` | Dark underwater/tunnel luminance hold entering clam grotto sequence. |
| 19 | `13:15.921` | `13:18.340` | `2.419` | `58` | Dark luminance hold immediately inside clam shell closure. |
| 20 | `17:21.250` | `17:21.416` | `0.166` | `4` | **4-frame black impact shutter** (`strip07`, `6 fps`) immediately preceding the monolith's chromatic starburst ignition (`17:21.42`). |
| 21 | `20:46.830` | `20:47.581` | `0.751` | `18` | Clean black cut from hospital flashback to sunset car drive; unbroken Cue 13 music bridges across. |
| 22 | `22:29.391` | `22:31.768` | `2.377` | `57` | Post-`つづく` black gap before ED fade-in (`strip10`); encloses latter half of `2.258 s` digital zero & ED vocal pre-lap (`22:30.61`, `wav08`). |
| 23 | `23:58.438` | `24:00.023` | `1.585` | `38` | Episode tail fade-to-black; encloses final `0.560 s` digital zero (`23:59.565`–`24:00.125`). |

---

## 5. Action Choreography & Parallel Cross-Cutting Architecture

### 5.1 Three-Day Tournament Escalation
E08 compresses Days 1 and 2 into swift rhythmic vignettes (`10:27`–`10:36` Day 1 win; `11:30`–`11:51` Day 2 semifinal advancement + bracket close-up `s22`) so that the entire Finals bout (`15:02`–`20:07`, `~5 minutes` of screen time) carries the full weight of parallel narrative convergence.

### 5.2 Ferry/Lake Biwa <-> Boxing Ring Cross-Cutting Engine (`16:04`–`20:15`)
Once Luca answers Lara's phone call at `16:04`, E08 binds the lakefront rescue and the championship ring into a single alternating montage whose cut frequency climbs from `13 cpm` (min 16) -> `22 cpm` (min 17) -> **`30 cpm` (min 18)** -> **`29 cpm` (min 19)**:
1. **Acoustic & Visual Ignition (`17:18`–`17:26`, `strip07`, `wav06`):** The Round 1 boxing bell (`17:18`) launches Mari's opening exchange; three seconds later, a `4-frame` black shutter (`17:21.250`–`17:21.416`) detonates a blazing chromatic four-point starburst high above Lake Biwa (`17:21.4`–`17:22.4`), releasing the colossal floating monolith into a whale-like plunge into the lake (`17:24`–`17:25`, `0.0 dBFS` audio peak) that hurls a towering tsunami onto the ferry.
2. **Ideological & Physical Convergence (`18:00`–`19:09`):** As Lara confronts Lisa on the beached shore (`この地上にこそ光を感じるの！` / `止まらない！`) and Luca sprints toward the arena, cuts tighten to `~2.0 s` average between Lara's defiant close-ups and Mari's relentless Round 2–3 flurries. The climax turns on the **sub-second mental double-flash (`19:02.00`–`19:02.75`, `strip08`)**: Mari's fleeting bright memory of Lara flips instantaneously to the shadow-slashed bridge frame (`09:42`), exposing her jaw to Homare's knockdown punch (`19:04.0`), white radial flash (`19:06.25`), and skewed double-vision POV (`19:07.25`–`19:08.75`).
3. **Unscored Somatic Comeback & Liquid Match Cut (`19:22.8`–`20:06.9`, `wav11`, `s29`):** Stripped of all music for `44.1 seconds`, the choreography slows into visceral, rhythmic breath-matching: Lara arrives at the upper arena rail (`s29`, foreground silhouette overlooking the distant bright ring below), her **sweat droplet falls (`19:36`)**, and the edit matches it directly to **Mari's tears splashing onto the ring canvas (`19:41`)**. Rising on raw crowd chants (`まりー！`), Mari unleashes a tight combination culminating in her guttural roar (`ぬかぁー！！`) and a decisive full-extension right blow (`20:05.3`).
4. **Sensory Transfiguration (`20:06.9`–`20:15.0`, `strip09`, `3 fps`, `wav07`):** Upon impact, the fight shifts abruptly into hyper-slow motion: droplets of glowing sweat detach from Homare's/Mari's motion (`20:05.5`–`20:07.0`), bloom into a blinding pure-white exposure (`20:07.5`–`20:09.0`), and seamlessly morph into **delicate falling snowflakes against a quiet pale-blue winter sky** (`20:10.0`–`20:14.8`), introducing the childhood hospital flashback (`20:15.0`).

---

## 6. Recurring Visual, Auditory & Structural Motifs (Incl. OP/ED Mapping)

| Motif | Exact Calibrated Occurrences | Verified Formal Construction & Cross-Episode/OP-ED Echo |
| :--- | :--- | :--- |
| **Liquid / Water Metamorphosis** | `00:48` (`s01` foam), `03:27` (cheek droplet), `05:35` (`s12` three foam vials), `06:00`/`10:06`/`21:20` (aquarium bubbles), `17:24` (`strip07` tsunami), `19:36`->`19:41` (Lara's sweat -> Mari's tears), `20:06`–`20:14` (`strip09` sweat -> snow), `20:58`–`21:01` (mirrored sleeping drool drops) | Tracks Lara's existential threat (dissolution into sea foam) and systematically transforms liquid from fatal disappearance into shared exertion (sweat/tears), poetic release (snow), and comic domestic parity (synchronized car-ride drool). |
| **Floating Monolith & Chromatic Starburst** | OP (`01:41`–`01:45` chromatic sky/monolith flashes), `10:18` (distant sky object), `17:21`–`17:25` (`strip07` 4-frame black shutter -> starburst -> lake plunge) | Connects E08's climactic supernatural intrusion directly to the OP's visual iconography; acoustically marked by a crystalline chime followed by the episode's single `0.0 dBFS` sub-bass impact (`wav06`). |
| **Half-Moon & Crescent Forehead Mark** | `09:57` (half-moon after under-bridge confession), `14:28.5` (`strip06` glowing crescent on Rowan's forehead in clam memory), `21:07` (half-moon opening epilogue) | Structural nocturnal bracket framing both the episode's emotional nadir (`09:57`) and its peaceful resolution (`21:07`), while visually linking celestial lunar imagery to Rowan's mermaid-lore origin. |
| **Symmetrical `1.25 s` Graphic Match Dissolves** | **#1:** `11:11.25`–`11:12.50` (`strip04a`, `s44`->`s20` Otsu grilled fish -> Lisa's red sea-bream sashimi, both facing screen-left); **#2:** `13:27.25`–`13:28.50` (`strip04b`, `s45`->`s46` Lara's right hand on green clam shell -> Makoto's right hand on green `の` of `近江の稲妻`) | Identical `1.25 s` (~30-frame) optical cross-dissolve duration and tight compositional/chromatic registration bridging separated characters (Lara vs. Otsu family) across Lake Biwa without dialogue. |
| **Pendulum Wall Clock** | `04:14`–`04:21` (diegetic sound bridge `wav02` -> clock at `~6:28` sunset `s39`); `11:26` (same clock at `~7:12` night `s40`) | Establishes Lisa's defunct ice-cream lodge (`アイスクリーム` freezer) as a site of arrested, ticking time; sound enters 6 seconds ahead of the visual reveal. |
| **Lantern-Lit Veranda & `SIGA`+Planet Tee** | Cold Open (`00:04`–`00:35`), OP (`01:06`–`01:15`), Veranda 1 (`06:14`–`06:38`), Veranda 2 (`21:25`–`22:13`, `s48`) | Mari's `SIGA` + ringed-planet white tee visually binds the anxious Cold Open walk and OP directly to the warm lantern reconciliation (`21:54`, `s48`), visually closing the temporal loop. |
| **Cracked Mirror (`s41`) & Silver Crucifix (`s47`)** | `12:26` (`s41` fractured oval mirror); `20:15.5` (`s47` young Mari's hand clutching a **silver crucifix/cross necklace on a black cord** beside her hospital bed) | Tight object inserts carrying psychological resonance without verbal explanation. *(Note: `s47` verified at 1080p corrects an ambiguous 720p silhouette that briefly resembled scissors.)* |
| **`近江の稲妻` Cheer Banner** | `02:36` (`s09` hand-painted on Otsu floor), `13:28` (`s46` Match Dissolve #2), `17:05`–`19:50` (displayed in arena stands) | Tracks communal solidarity from domestic preparation into the public arena climax. |

---

## 7. Complete Music Dramaturgy, Sound Design & Silence Architecture (`M0`–`M3`)

### 7.1 Dramaturgical Classification Legend
- **`M0` (Incidental):** Neutral acoustic wallpaper/transition with minimal narrative steering.
- **`M1` (Supportive):** Reinforces established spatial mood, domestic warmth, or character demeanor.
- **`M2` (Diagnostic):** Tracks unspoken psychological tension, concealed grief, or ominous dramatic irony beneath dialogue.
- **`M3` (State-Changing):** Actively drives a major narrative/emotional reversal, rhythmic escalation, or structural rupture.

### 7.2 Master Music Cue Sheet (100% Calibrated & WAV-Verified)

| Cue ID | Calibrated Span | Dur. (s) | Class | Status | Instrumentation, Dynamics & Dramaturgical Function | Verification Anchor |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| **Cue 1** | `00:04.0`–`00:46.0` | `42.0` | `M1` | Nondiegetic | Warm sparse acoustic guitar plucking over night lakeside walk; **exits cleanly `5 s` early** so the audience-exclusive empty shoes & foam reveal (`00:47`–`00:51`) plays over raw night air/footsteps alone. | `E08_seg1`, `wav01` |
| **OP** | `00:51.61`–`02:20.57` | `89.0` | Theme | Theme | `「さよならララ」` — bright pop-rock band + female lead vocal; bracketed by exact digital zero at both ends (`0.520 s` pre-OP, `0.985 s` post-OP). | `wav01`, `audio_metrics` |
| **Cue 2** | `02:32.0`–`03:22.0` | `50.0` | `M1` | Nondiegetic | Light, playful woodwind, pizzicato strings, and marimba underscoring banner painting and domestic banter; **drops out cleanly at `03:22`** to expose `~23 s` of quiet non-zero domestic room tone (`-57.8` to `-66.1 dBFS`) around Lara's cheek droplet (`03:27`) and departure. | `E08_seg1`, `audio_metrics` |
| *Bridge* | `04:14.0`–`04:21.0` | `7.0` | SFX | **Diegetic Sound Bridge** | Heavy mechanical pendulum wall-clock ticking enters *over* the car-exterior transition `6 s` before the clock appears on screen (`04:20`), pulling Lisa's isolated lodge aurally into the preceding space. | **`wav02`** |
| **Cue 3** | `05:05.0`–`06:13.0` | `68.0` | `M2` | Nondiegetic | Minimalist tense plucked pulse & muted low suspense bed entering after Lisa's sea-foam explanation; bridges car ride home and bedroom tension beside Gon-chan's tank. | `E08_seg1` |
| **Cue 4** | `06:14.0`–`06:38.0` | `24.0` | `M1` | Nondiegetic | Soft nocturnal celesta/harp & delicate ambient pad on the lantern-lit veranda during Lara's LINE exchange with Luca (`s13`–`s15`); drops cleanly as Mari approaches the river embankment (`06:38`). | `E08_seg2` |
| **Cue 5** | `07:15.3`–`07:38.0` | `22.7` | `M1`/`M2` | Nondiegetic | Fragile, melancholy solo piano entering **immediately after the `0.581 s` collapse digital-zero silence (`07:14.709`–`07:15.290`)** over the warm porch-lamp flashback. | **`wav03`** |
| **Cue 6** | `07:45.0`–`10:01.0` | `136.0` | `M2`->`M3` | Nondiegetic | Multi-stage under-bridge escalation: quiet strings/piano on Lara waking (`07:45`) -> tense low cello ostinato (`08:08`) -> driving urgent strings/percussion through lamppost bisection (`08:55`) and 11 lamp blackouts (`09:26`–`09:41`) -> **strips back at `09:50` to stark solo piano chords** beneath Mari's tearful `私…あんたに死んでほしくない`; final piano resonance tails seamlessly across the `09:59.39` black screen into the dawn aquarium filter bed (`10:01`–`10:15`, `0` zero bins). | **`wav04`** |
| **Cue 7** | `10:37.0`–`11:28.0` | `51.0` | `M1`/`M2` | Nondiegetic | Sparse, fragile acoustic guitar & piano bridging Lara at the villa, Luca reading phone/letter (`s18`–`s19`), Otsu dinner, **Graphic Match Dissolve #1 (`11:11.25`–`11:12.50`)**, and Lisa-Lara villa dinner; fades into `2.11 s` non-zero quiet bridge (`11:28.32`–`11:30.43`, `-59.05 dBFS` mean) before Day 2. | `E08_seg2`, `audio_metrics` |
| **Cue 8** | `11:58.0`–`12:47.0` | `49.0` | `M1`/`M2` | Nondiegetic | Contemplative nocturnal piano & sustained low strings across Lake Biwa night, Lisa's balcony threat, cracked mirror (`12:26`, `s41`), and Mari's bedroom; fades at `12:47` before quiet night balcony (`12:47`–`12:52.5`) -> `0.360 s` digital zero (`12:52.495`–`12:52.855`). | `E08_seg2`/`seg3`, `audio_metrics` |
| **Cue 9** | `14:16.0`–`16:04.0` | `108.0` | `M2`->`M3` | Nondiegetic | **Continuous unbroken 108-second cross-locale string bridge:** opens as a haunting solo violin & string lament inside the emerald clam dome (`14:16`), swells across the translucent memory montage (`14:25`–`14:52`, `strip06`), **carries unbroken** across Kota's ultraviolet corridor (`14:53`, `s42`), sunset arena exterior (`14:58`), Lake Biwa ferry departure (`15:04`–`15:25`, solo violin soaring above ferry engine/wind), AND Mari's dark arena hallway confrontation with Kusatsu (`15:26`–`16:04`, `ボコボコにしてきます`), **stopping cleanly at `16:04` on the exact beat Luca answers his phone (`もしもし`)**. | **`wav09`** |
| **Cue 10** | `16:09.0`–`17:17.5` | `68.5` | `M1`/`M2` | Nondiegetic | After `5.0 s` of raw wind, boat engine, and telephone dialogue (`16:04`–`16:09`), warm solo piano & tender swelling strings enter on Lara's `ルカ、今どこ？` / `船の上にいるの`; sustains emotional intimacy across the boat-to-arena split call and **fades out cleanly at `17:17.5` (`0.5 s` before the Round 1 bell at `17:18`)**. | **`wav09`**, **`wav06`** |
| **Cue 11** | `17:21.3`–`17:59.5` | `38.2` | `M3` | Nondiegetic + SFX Fusion | Sharp crystalline starburst chime (`17:21.3`–`17:22.3`, synced to `strip07` flare) detonating into apocalyptic low brass, tremolo strings, and **`0.0 dBFS` sub-bass impact (`17:24`–`17:25`)** as the monolith plunges into Lake Biwa; settles into ominous low pulsing strings as the ferry beaches (`17:42`–`17:59`), cutting away cleanly at `17:59.5` right on Lisa's desperate shout `無理なの！`. | **`wav06`**, **`wav10`** |
| **Cue 12** | `18:00.0`–`19:22.8` | `82.8` | **`M3`** | Nondiegetic | **State-Changing Climax Anthem & Acoustic Hollowing:** (a) `18:00` (`無理かもしれない`) ethereal wordless female vocalise + warm swelling strings; (b) `18:10`–`18:56` full driving orchestral strings, percussion, and soaring choral/vocalise anthem propelling Lara's manifesto (`この地上にこそ光を感じるの！`), Luca's sprint, and Round 2–3 boxing; (c) `18:56`–`19:04` aggressive brass/string tension through Mari's `負けたくない！`, `19:02` Lara double-flash, and Homare's knockdown punch (`19:04`); (d) **`19:06`–`19:19` drastic acoustic drop-out/hollowing** on the white impact flash — percussive anthem vanishes into an eerie, muffled low drone + faint heartbeat/ringing under Mari's double-vision POV; (e) `19:19.5`–`19:22.5` brief `~3 s` urgent staccato/pizzicato string surge as Homare closes in — **HARD-CUTS TO ZERO MUSIC at `19:22.8`** on Homare's impact / Kusatsu shouting `マリ！`. | **`wav10`** |
| **UNSCORED CLIMAX** | **`19:22.8`–`20:06.9`** | **`44.1`** | **Absence (`M3` effect)** | **Pure Diegetic / Somatic** | **ZERO nondiegetic music for `44.1 seconds` across the episode's decisive championship comeback:** stripped exclusively to hyper-intimate ragged breathing (Lara's panting + Mari's sobbing gasps `なんで……言うこと聞かんねん！`), sweat/tear drop foley (`19:36`->`19:41`), echoing arena chants (`まりー！` / `そうやまりー！`), sharp glove-leather impacts, Mari's visceral roar (`ぬかぁー！！`), and the finishing blow (`20:05.3`). | **`wav11`**, **`wav07`** |
| *Winter Bed* | `20:06.93`–`20:14.98` | `8.05` | Sound Design | Stylized Non-Zero Bed | Ethereal reverberant winter-air/snow wash following the final punch (`-61.14 dBFS` mean, `-73.04 dBFS` min, **`0` exact zero bins** — *audibly present, NOT digital silence!*). | **`wav07`**, `audio_metrics` |
| **Cue 13** | `20:15.0`–`21:07.0` | `52.0` | `M2`/`M3` | Nondiegetic | Delicate solo piano entering cleanly at `20:15.0` at the head of the blue-lit hospital flashback (`茉里は強いわ`, silver crucifix `s47`), blooming into warm tender strings that bridge unbroken across the `20:46.83`–`20:47.58` black cut into the sunset car drive (`20:48`–`21:07`). | **`wav07`**, `E08_seg4` |
| **Cue 14** | `21:07.0`–`22:28.3` | `81.3` | `M1`/`M2` | Nondiegetic | Gentle nocturnal piano & warm chamber strings supporting the half-moon, Gon-chan's aquarium, the lantern-lit veranda reconciliation (`s48`), white bloom (`22:14`), morning trophies (`s30`), and full-frame victory photo (`s31`, `約束な / うん、約束`); final chord decays cleanly to exact digital zero at `22:28.347`. | `E08_seg4`, **`wav08`** |
| **ED** | `22:30.61`–`23:58.85` | `88.2` | Theme | Theme | `「Hearts Glow」` — solo female vocal pre-laps over black at `22:30.61` (`1.16 s` before visual fade-in at `22:31.77`), building into luminous pop ballad; decays into final `0.560 s` digital zero (`23:59.565`–`24:00.125`). | **`wav08`**, `audio_metrics` |

### 7.3 Strict Digital-Zero (`-120.0 dBFS`) vs. Quiet Non-Zero Ambient Beds (`audio_metrics_e08.json`)
Deterministic `10 ms` lossless PCM verification (`ep08_full_s16le.wav`, `44100 Hz`, 16-bit stereo) confirms **EXACTLY EIGHT** digital-zero intervals (`abs(sample) == 0`, duration `>= 30 ms`) across the entire 24-minute episode. Only **two** of those eight (`#4` at `07:14.709` and `#6` at `12:52.495`) occur inside the narrative body rather than at broadcast/theme seams (`[PROD-CONV]`):

#### A. Complete Table of Exact Digital-Zero Intervals (`-120.0 dBFS`, `abs(sample) == 0`)
| # | Start TC | End TC | Duration (s) | Exact Zero Samples (`44.1 kHz` frames) | Formal / Production Role |
| ---: | :--- | :--- | ---: | ---: | :--- |
| 1 | `00:00.000` | `00:00.537` | `0.537` | `23,696` | Broadcast episode head silence `[PROD-CONV]`. |
| 2 | `00:51.093` | `00:51.613` | `0.520` | `22,911` | Pre-OP seam immediately after Cold Open shoes/foam cut (`wav01`) `[PROD-CONV]`. |
| 3 | `02:20.567` | `02:21.551` | `0.985` | `43,424` | Post-OP seam into Part A gym exterior `[PROD-CONV]`. |
| 4 | **`07:14.709`** | **`07:15.290`** | **`0.581`** | **`25,606`** | **Dramatic narrative digital-zero cut-out** inside collapse blackout (`07:13.39`–`07:15.44`) right after Mari's scream `ララ！` and right before solo piano Cue 5 (`wav03`). |
| 5 | `10:23.592` | `10:24.572` | `0.980` | `43,235` | Silent mid-episode TV commercial-break seam straddling car->arena cut (`strip05`, `wav05`) `[PROD-CONV]`. |
| 6 | **`12:52.495`** | **`12:52.855`** | **`0.360`** | **`15,876`** | **Structural act-turn digital zero** at the floor of the Day 2 -> Day 3 fade-to-black before ferry engine erupts at `12:53`. |
| 7 | `22:28.347` | `22:30.605` | `2.258` | `99,565` | Longest digital zero: spans the blue `つづく` end card (`s32`) and black gap until ED vocal pre-lap (`22:30.61`, `wav08`) `[PROD-CONV]`. |
| 8 | `23:59.565` | `24:00.125` | `0.560` | `24,677` | Broadcast episode tail silence `[PROD-CONV]`. |

#### B. Verified Quiet Non-Zero Ambient Beds (`0` Exact Zero Bins — STRICTLY NOT `-120.0 dBFS`)
| Calibrated Span | Dur. (s) | Mean RMS (dBFS) | Min RMS (dBFS) | Max Peak (dBFS) | Zero Bins | Audible Content Verified via WAV |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `03:22.98`–`03:45.87` *(multi-run)* | `~22.9` | `-57.8` to `-60.3` | `-66.10` | `-38.07` | **`0`** | Domestic living-room room tone, soft foley, and breath pauses across cheek-droplet beat (`03:27`) and Lara stepping outside. |
| `10:01.85`–`10:14.96` *(3 runs)* | `~12.0` | `-56.5` to `-59.2` | `-65.93` | `-38.55` | **`0`** | Decaying solo piano tail crossfading into soft continuous aquarium filter/bubble bed across the `3.253 s` blackout (`09:59.39`–`10:02.64`) and dawn bedroom (`wav04`). |
| `11:28.32`–`11:30.43` | `2.11` | `-59.05` | `-66.28` | `-38.85` | **`0`** | Subtle interior night room tone across the Day 1 -> Day 2 fade-to-black (`11:29.19`–`11:30.36`). |
| **`20:06.93`–`20:14.98`** | **`8.05`** | **`-61.14`** | **`-73.04`** | **`-37.38`** | **`0`** | **Ethereal winter-air reverb/snowfall wash** across slow-mo sweat -> whiteout -> falling snow (`strip09`, `wav07`) — perceptually hushed, physically continuous non-zero audio. |

- **Dynamic Ceiling Benchmark:** Maximum episode loudness occurs at **`17:24`–`17:25`** during the monolith lake plunge (`0.0 dBFS` instantaneous peak, `-11.2 dBFS` 1-second RMS mean at `17:25`, `wav06`), yielding a verified **~`61.8 dB` narrative dynamic range** between the quietest sustained non-zero ambient floor (`-73.04 dBFS` at `20:11`) and peak impact (`-11.2 dBFS` RMS / `0.0 dBFS` peak at `17:25`).

---

## 8. Diegetic Text & On-Screen Credits Inventory (1080p-Verified, Zero External ID)

### 8.1 On-Screen Credits (`s02`–`s05`, `s33`–`s38`)
- **OP Credits:**
  - Title Card (`s05`, `02:18`): `さよならララ`
  - Director (`s04`, `02:06`): `監督 小出卓史`
  - Opening Theme (`s02`, `01:30`): `オープニングテーマ「さよならララ」いきものがかり (EPIC Records Japan)` / `歌 吉岡聖恵` / `作詞・作曲 水野良樹` / `編曲 亀田誠治` / `主題歌協力 田坂健太 土岐奈々`
  - Music (`s03`, `01:36`): `音楽 yuma yamaguchi` / `音楽プロデューサー 水鳥智栄子` / `音楽制作 KADOKAWA`
  - OP Animation (credited in ED `s36`, `23:28`): `オープニングアニメーション 絵コンテ・演出 小出卓史` / `作画監督 谷紫織`
- **Episode 08 Core Staff (`s33`, `22:33`):**
  - `脚本 青瀬宥介` | `絵コンテ・演出 吉邉尚希` | `作画監督 簑島綾香` | `ゲストキャラクターデザイン 簑島綾香` | `プロップ協力 高倉武史`
- **Episode 08 Voice Cast (`s34`, `22:38`):**
  - `ララ 菱川花菜` | `茉里 川石奈々` | `グレイス 深見梨加` | `ルカ 村瀬歩` | `リサ 津田美波` | `コータ 山本和臣` | `ローワン てらそままさき` | `祥弥 大野智敬` | `誠 真殿光昭` | `江万 住友七絵` | `恵子 相川奈都姫` | `福知山 生田輝` | `草津 武蔵真之介` | `長浜 相羽あいな` | `三好 有坂涼香` | `副部長 長谷川禄` | `女子部員 小畑穂奈美 / 岡本美歌 / 小林都` | `男子部員 田村僚佑` | `釣り人 土井正昭`
- **ED Credits (`s35`, `s37`, `s38`):**
  - Ending Theme (`s35`, `23:23`): `エンディングテーマ「Hearts Glow」Hana Hope` / `作詞 Hana Hope / 小西裕子` / `作曲 Hana Hope / KEI_HAYASHI` / `編曲 David Baron (Sony Music Labels)`
  - ED Animation (`s37`, `23:35`): `エンディングアニメーション 絵コンテ・演出 もああん` / `作画監督 谷紫織` / `背景・コンセプトアート MON`
  - Location / Prop Cooperation (`s38`, `23:40`): `滋賀ロケーションオフィス` / `平和堂` / `能登川アリーナ` / `滋賀県立琵琶湖博物館` / `株式会社チェリオジャパン`

### 8.2 Diegetic Text & Props Inventory (1080p Stills)
| TC | Still Anchor | Verified Exact Text / Object |
| :--- | :--- | :--- |
| `02:21`–`02:26` | `s06`, `s07`, `s08` | Gym wall banners `近畿制覇!` / `全国制覇!!`; red countdown banner `大会まであと1日!!`; wall tournament bracket `第22回 全国U-18ジュニアボクシング大会`. |
| `02:36` | `s09` | Hand-painted green-and-yellow cheer banner `近江の稲妻` (also `13:28`, `s46`). |
| `03:54` | `s10` | Lisa's sedan license plate: `・滋賀305・` / `ん・・99`. |
| `04:26` / `11:26` | `s39`, `s40` | White chest freezer in Lisa's lodge reading `アイスクリーム` (confirming defunct ice-cream shop); wall pendulum clock reading `~6:28` (`s39`) and `~7:12` (`s40`). |
| `05:10` | `s11` | Capsule-toy machines: `琵琶湖コレクション 400円` and `やわやわクラゲ 200円`. |
| `05:35` | `s12` | Business card beside three glass foam vials: `滋賀県立琵琶湖博物館` / `潮見リサ Lisa Shiomi`. |
| `06:18`–`06:31` | `s13`–`s15` | Lara's LINE-style phone chat with Luca (ladybug sticker/messages in Japanese). |
| `10:24` / `15:52` | `s16`, `s27` | Arena facade signage `東近江市能登川アリーナ`; poster dates `2026. 8.21 Fri 22 Sat 23 Sun` (`第22回 全国U-18ジュニアボクシング大会`). |
| `10:27` / `11:30` / `12:53` | `s17`, `s21`, `s23` | Three tournament date intertitles: `8月21日 大会一日目`, `8月22日 大会二日目`, `8月23日 大会三日目 決勝`. |
| `10:46` / `10:52` | `s18`, `s19` | Luca's phone message (`s18`) and Lara's handwritten farewell letter on the table (`s19`). |
| `11:12` | `s20` | Villa dinner tray featuring red sea-bream sashimi and a `NEW スーパーバニラ` ice-cream cup. |
| `11:51` | `s22` | Official Women's Bantamweight bracket (`女子バンタム級`, 8 verified competitors): `大津茉里 (滋賀県 膳所南高校)`, `高岡莢 (富山県 三之宮高校)`, `平塚千春 (神奈川県 東出雲高校)`, `早川芽生 (山梨県 坂東高校)`, `浅口花帆 (岡山県 大塚女子高校)`, `長浜千緒 (滋賀県 膳所南高校)`, `浜田李夏 (島根県 天海高校)`, `福知山誉 (京都府 文英高校)`. |
| `13:45` | `s24` | Riverside warning signboard: `花火、たき火等の火の使用禁止`. |
| `15:19` | `s26` | Fisherman's cap lettering: `SAKANA`. |
| `16:03` | `s28` | Handwritten contact slip: `秋月ルカ 080-6851-3...`. |
| `20:15.5` | `s47` | Young Mari clutching a **silver crucifix/cross necklace on a black cord** in the blue-lit hospital bed. |
| `21:54` | `s48` | Mari's white T-shirt printed with `SIGA` + ringed-planet emblem (matching Cold Open and OP). |
| `22:16` / `22:24` | `s30`, `s31` | Bedroom shelf trophies & boxing magazine `チャンプ` (`21`/`22` markings); full-frame championship photo with certificate `賞状 / 女子バンタム級 優勝 / 大津茉里殿 / 令和八年八月二十三日` (`2026-08-23`). |
| `22:28` | `s32` | Sky-blue end card: `つづく` (held `1.12 s`, `22:28.27`–`22:29.39`). |

---

## 9. Explicit Epistemic Separation Matrix

To prevent formal regularity from being conflated with unverified directorial intent or production-pipeline defaults, E08's primary formal findings are segregated across four epistemic tiers:

| Formal Feature (Calibrated TC) | 1. Observable Formal Construction | 2. Production Convention `[PROD-CONV]` | 3. Grounded Interpretive Function | 4. Speculative Authorial Intent *(Explicitly Refused as Fact)* |
| :--- | :--- | :--- | :--- | :--- |
| **No title card, no eyecatch, `0.980 s` silent seam (`10:23.59`)** | Hard cut from blue car to arena exterior straddled by `43,235` zero PCM samples; 3 Mincho date overlays divide Part B. | Standard TV-anime ad-break formatting omitting eyecatch art to reclaim runtime and maintain dramatic continuity `[PROD-CONV]`. | Prevents jarring tonal interruption between Act 1's somber departure and Day 1's tournament start while preserving clean temporal pacing. | *Refused:* Cannot infer without staff interviews whether eyecatch omission was an artistic choice by storyboarder Yoshibe Naoki or a broadcast/schedule mandate. |
| **13 true Cold Open shots & audience-exclusive shoes (`00:00`–`00:51`, `s01`)** | Consistent L->R walk in deep night indigo; Cue 1 guitar exits at `00:46`; static low frame holds shoes + sea foam as Mari exits right. | Cold open teaser framing before fixed OP package `[PROD-CONV]`. | Establishes immediate dramatic irony by granting viewers visual proof of Lara's fragile liquid materiality that Mari fails to notice. | *Refused:* Cannot assert whether the Cold Open is deliberately positioned as a flash-forward or symbolic omen without cross-episode continuity (out of blind scope). |
| **Lamppost bisection (`08:55`, `s43`) & 2+11 lamp blackouts (`08:32`, `09:26`–`09:41`)** | Dead-center pole splits amber light pool (Mari L / Lara R); 2 warning flickers + 11 timed full-frame blackouts (`0.083 s`–`2.211 s`) under escalating Cue 6 strings. | Reusable static background layout during flickering cuts conserves full-frame redraw cost while intensifying tension `[PROD-CONV]`. | Externally spatializes the fracture between Mari and Lara and primes the terrifying `09:42` shadow-slashed frame later weaponized in `19:02.50`. | *Refused:* Cannot attribute specific psychological theories to individual blackout millisecond lengths beyond observable escalating irregularity. |
| **Two `1.25 s` Graphic Match Dissolves (`11:11.25`, `13:27.25`)** | Exact `1.25 s` optical dissolves aligning Otsu grilled fish -> villa sashimi (`strip04a`) and Lara's hand on green shell -> Makoto's hand on green `の` (`strip04b`). | Optical cross-dissolve is a standard scene-transition device `[PROD-CONV]`, though exact spatial/chromatic alignment exceeds baseline transition norms. | Visually stitches Lara's estranged exile to the Otsu family's domestic routine and cheer preparations across physical distance. | *Refused:* Cannot claim intentional numerological symmetry for `1.25 s` (~30 frames); `30f` is a common round storyboard timing block in 24 fps anime. |
| **Unbroken `108 s` Cue 9 bridge (`14:16`–`16:04`, `wav09`)** | Single string/violin cue crosses 5 distinct locales (grotto, memory montage, Kota corridor, ferry, dark arena hallway), terminating precisely on Luca's `もしもし`. | Long L-cut music bridges across short montage beats are common in anime climax setups `[PROD-CONV]`. | Binds four separate character threads (Lara, Rowan memory, Kota threat, Mari's pre-bout resolve) into one shared fate line until phone contact re-grounds real time. | *Refused:* Cannot speculate on composer–director spotting-session intent beyond observed audio-visual boundary precision. |
| **`44.1 s` Unscored Climax Comeback (`19:22.8`–`20:06.9`, `wav11`)** | Cue 12 cuts cleanly to zero music at `19:22.8`; entire rally, sweat->tear cut, crowd chant, and finishing blow play with zero score, decaying into `8.05 s` `-61.14 dBFS` winter-air wash (`wav07`). | Deliberate structural inversion of standard anime climax scoring (where insert songs/anthems typically peak over the final blow). | Elevates somatic physicality (breath, tears, leather impacts, crowd voices) above musical manipulation, making Mari's rally feel raw and earned before the poetic snow transfiguration. | *Refused:* Cannot claim specific auteur philosophy behind withholding music beyond its directly audible contrast against Cue 12's prior orchestral density. |
| **Veranda 180° axis reversal (`21:25`–`22:13`, `s48`) & held epilogue shots** | `21.48 s` exterior wide (Mari L / Lara R) flips to interior OTS (Lara L / Mari R); static trophy shelf (`s30`) and victory photo (`s31`). | Long static holds and illustrated still frames at episode end conserve animation frames `[PROD-CONV]`. | Decompresses the `30 cpm` climax down to `5 cpm`, replacing vertical bisection (`s43`) with shared lantern warmth and daytime permanence. | *Refused:* Cannot infer unstated romantic/subtextual authorial coding beyond observable compositional symmetry and visual callbacks (`SIGA` tee, lantern). |

---

## 10. Complete Derived Asset Verification Ledger (`spec_c/`)

All derived files below are stored under `[external-av-audit-workspace]\01_Working_Media\E08\spec_c\` and were **100% directly inspected via `read_file`**:

- **Deterministic JSON Telemetry & Scripts (3 JSON reports + 3 scripts + lossless PCM):**
  - `audio_metrics_e08.json` (10 ms stereo PCM RMS/peak/exact-zero analysis from `ep08_full_s16le.wav`)
  - `shot_metrics_e08.json` (complete `manifest.csv` per-section & per-minute shot cadence stats)
  - `video_black_scdet_e08.json` (GPU `-hwaccel cuda` single-pass `blackdetect` 23 intervals + `scdet(t=10)` 513 events)
  - Scripts: `analyze_e08.py`, `query_metrics.py`, `extract_strips_and_wavs.py`
- **1080p Verified Stills (`48` files, `stills/`):**
  - `s01_00m48s_shoes_foam.jpg` through `s48_21m54s_veranda_lantern_siga.jpg` (`s01`–`s05` Cold Open/OP credits; `s06`–`s15` Act 1 gym/plate/gachapon/vials/phone; `s16`–`s24` Act 2 arena/intertitles/letter/dinner/bracket/ferry/sign; `s25`–`s29` Act 3 finals/cap/poster/slip/Round 3; `s30`–`s32` epilogue shelf/photo/`つづく`; `s33`–`s38` ED staff/cast/theme/OP-ED anim/coop credits; `s39`–`s48` targeted formal/framing/prop checks incl. villa clocks, cracked mirror, violet corridor, lamppost bisection, match-dissolve pairs, hospital silver crucifix, and veranda `SIGA` tee).
- **High-FPS Contact Strips (`11` files, `strips/`):**
  - `strip01_coldopen_00m00_00m42.jpg` (`1 fps`, 42 tiles)
  - `strip02_flicker1_08m31_08m34.jpg` (`8 fps`, 24 tiles)
  - `strip03_flicker2_09m31_09m41.jpg` (`5 fps`, 48 tiles)
  - `strip04a_match1_fish_11m10_11m14.jpg` (`4 fps`, 16 tiles)
  - `strip04b_match2_hand_13m25_13m29.jpg` (`4 fps`, 16 tiles)
  - `strip05_actbreak_10m21_10m27.jpg` (`4 fps`, 24 tiles)
  - `strip06_clam_montage_14m24_14m42.jpg` (`2 fps`, 36 tiles)
  - `strip07_star_whale_17m18_17m26.jpg` (`6 fps`, 48 tiles)
  - `strip08_boxing_climax_19m01_19m09.jpg` (`4 fps`, 32 tiles)
  - `strip09_sweat_snow_20m02_20m16.jpg` (`3 fps`, 42 tiles)
  - `strip10_epilogue_22m12_22m32.jpg` (`2 fps`, 40 tiles)
- **Lossless Verification WAV Clips (`11` files, `wavs/`):**
  - `wav01_00m45_00m55_coldopen_op.wav`
  - `wav02_04m10_04m25_clock_bridge.wav`
  - `wav03_07m08_07m20_collapse_zero.wav`
  - `wav04_09m52_10m14_confession_dawn.wav`
  - `wav05_10m20_10m30_actbreak_zero.wav`
  - `wav06_17m15_17m30_star_monolith.wav`
  - `wav07_20m02_20m20_sweat_snow.wav`
  - `wav08_22m22_22m34_tsuzuku_ed.wav`
  - `wav09_15m05_16m15_hallway_boat_cue.wav`
  - `wav10_17m55_19m30_climax_anthem_drop.wav`
  - `wav11_19m20_20m05_unscored_comeback.wav`
