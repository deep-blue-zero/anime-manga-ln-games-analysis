---
artifact_id: SYL_AV_E09_SPEC_C_FORM
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

---
audit_id: SYL_AV_E09_SPEC_C_FORM
series: Sayonara Lara (さよならララ)
episode: E09 — 第9話「本当の愛」 (assignment header; note: no on-screen episode title card appears in E09)
specialist: Independent Blind Specialist C — Audiovisual Form & Directorial Construction
blind_order_achieved: true
freeze_state: FROZEN
calibrated_runtime: "24:00.25 (1440.250s container / 1440.024s H.264 video, 34,526 frames @ 23.976 fps / 1440.078s 44.1 kHz 16-bit stereo FLAC)"
---

# *Sayonara Lara* — Episode 09 Audiovisual Form & Directorial Construction Audit (Specialist C)

---

## 0. Blind Isolation Attestation & Perception Verification Ledger

### 0.1 Strict Blind Isolation Attestation
- **Isolation Status:** `blind_order_achieved: true` | `freeze_state: FROZEN`.
- **Zero Cross-Contamination:** No files were read from `02_Episode_Audits/`, `03_Provisional_Ledgers/`, `01_Working_Media/E09/diag/`, `spec_a/`, `spec_b/`, `review/`, `anime-manga-ln-games-analysis`, or any other episode (`E01`–`E08`, `E10`–`E12`).
- **Zero External Knowledge:** All staff, cast, music, sound, and location credits are transcribed strictly from visually verified 1080p zoomed frames extracted from E09's OP and ED sequences (`c01`–`c11`).

### 0.2 Verified Primary Media & Derived Asset Inventory
All visual and auditory claims below were directly verified via `read_file` on primary media and derived assets under `[external-av-audit-workspace]\01_Working_Media\E09\spec_c\`:

| Asset Class | Count | Specification / Anchor Range | Verification Method |
|---|---:|---|---|
| Working 720p MP4 Segments | 4 | `E09_seg1_00m00s_06m10s.mp4`, `E09_seg2_06m00s_12m10s.mp4`, `E09_seg3_12m00s_18m10s.mp4`, `E09_seg4_18m00s_24m01s.mp4` | Direct audiovisual playback via `read_file` (`1 fps` video + stereo audio) |
| Primary Read-Only MKV | 1 | `[SubsPlease] Sayonara Lara - 09 (1080p) [32419239].mkv` (`1920x1080`, `H.264 High L4.0`, `yuv420p` `bt709`, `24000/1001` fps, `34,526` frames, `1440.024s` video / `1440.250s` container) | `ffprobe` (`mkv_probe.json`), GPU (`-hwaccel cuda`) `blackdetect`/`scdet` pass (`video_telemetry.json`), frame/strip extraction |
| Primary Read-Only FLAC | 1 | `ep09.complete-audio.flac` (`44.1 kHz`, 16-bit stereo PCM, `63,507,456` frames, `1440.0784s`, overall RMS `-27.68 dBFS`, peak `0.00 dBFS`) | `ffprobe` (`flac_probe.json`), lossless PCM decode (`ep09_full.wav`), deterministic sample & `10 ms`/`100 ms` telemetry (`audio_telemetry.json`, `audio_100ms_envelope.json`) |
| Bundle Indexes | 3 | `scene_index.csv` (`18` automated scenes), `manifest.csv` (`306` shot-change markers / `307` implied shots), `dialogue_index.csv` (`320` dialogue/sign cues) | Direct CSV inspection + programmatic comparison (`manifest_shot_stats.json`) |
| 1080p Stills & Text Zooms | 43 | `s01`–`s40` (full `1920x1080` JPEGs) + `3` lossless PNG zoomed crops (`s26_zoom_cal26.png`, `s28_zoom_dna.png`, `s35_zoom_cal27.png`) | Every still and crop individually inspected via `read_file` |
| 1080p Credits & Kanji Zooms | 16 | `c01`–`c11` (full `1920x1080` JPEGs) + `5` lossless PNG zoomed crops (`c02_zoom_op_theme.png`, `c06_zoom_ep09_staff.png`, `c07_zoom_cast.png`, `c08_zoom_ed_theme.png`, `c11_zoom_cooperation.png`) | Every credit frame and kanji crop individually inspected via `read_file` |
| GPU High-FPS Contact Strips | 11 | `strip_01`–`strip_11` (`0.5`–`4.0 fps` tile sheets targeting rapid cuts, low-luma blind spots, dissolves, and transitions) | Every contact sheet individually inspected and shot-counted via `read_file` |
| Lossless Targeted WAV Slices | 8 | `w01`–`w08` (`44.1 kHz` 16-bit stereo PCM clips extracted without `-hwaccel cuda`) | Every WAV clip directly listened to via `read_file` |

### 0.3 Methodological Disclosure on Sampling Limits
Direct `read_file` playback of MP4 segments samples video at `1 fps`. Consequently, **no sub-second cut timing, rapid motion gesture, optical wipe, or exact AV synchronization claim in this audit relies on `1 fps` MP4 playback alone**. Every sub-second timing claim (karaoke triple-score cadence, forehead spark, blackout cutoff, star flashes, shockwave wipes, continuous-shot chromatic restoration, and silhouette match-wipe) was independently verified via GPU-extracted high-fps contact strips (`strip_01`–`strip_11`), `blackdetect`/`scdet` frame telemetry (`video_telemetry.json`), or sample-accurate PCM telemetry (`audio_telemetry.json`).

---

## 1. Macro-Structural Architecture & Paratextual Deviations

Episode 09 spans **`24:00.25`** and is structured around a radical tonal bifurcation: a sunlit, conversational, slice-of-life first half (`00:00`–`12:32`) that incrementally leaks dread through architectural silhouettes and nocturnal lab inserts (`12:32`–`15:34`), followed by an austere, acoustically stripped second half (`15:37`–`19:41`) culminating in an apocalyptic chromatic inversion (`19:42`–`21:52`) and an unscored thriller coda (`23:23`–`24:00.25`).

### 1.1 Calibrated Macro-Timeline

| Section | Calibrated Clock (`MM:SS`) | Dur. (`s`) | `scene_index.csv` Mapping | Formal / Structural Role |
|---|---:|---:|---|---|
| **Cold Open** | `00:00.0`–`01:32.0` | `92.0` | Scene 1 (`00:00`–`01:27.5`) + start of Scene 2 | Karaoke comic triple-reveal (`00:08`–`00:42`) -> Mari exits -> 3-week lyrical montage -> dusk dome monolith (`01:24`, `s05`) -> rising crimson-swirl aquarium bubble (`01:29.5`–`01:32.0`, `s06`). |
| **Opening Theme (OP)** | `01:32.0`–`03:02.0` | `90.0` | Inside Scene 2 | 「さよならララ」; hard cut in from rising bubble; hard cut out at `03:01.974` to pure black. |
| **Post-OP Black & Act A-1: Vial, Atelier & Bridge Walk** | `03:02.0`–`06:12.9` | `190.9` | Scene 2 (`03:02`–`04:35.3`) + Scene 3 (`04:35.3`–`06:12.9`) | **No episode title card.** `2.210s` black (`03:01.97`–`03:04.18`) with Grace J-cut -> cyan vial (`s07`) -> window reflection (`s08`) -> Luca's impasto canvas (`s10`) -> energy drink (`s11`) -> startled egrets on bridge -> Mari/Lara dusk balcony -> phone chat (`s12`) -> `1.168s` black (`06:11.75`–`06:12.92`). |
| **Act A-2: Blume Hill Outing & Domestic Okonomiyaki** | `06:12.9`–`09:33.8` | `200.9` | End of Scene 3 + Scene 4 (`06:31.6`–`09:33.8`) | Blume Hill (`s13`, `s14`) -> Leo probes Lara -> Ohmi bus ride (`s15`) -> Otsu family okonomiyaki (`s16`, `s17`, sauce drops on hotplate plug) -> **breaker blackout (`09:23.9`–`09:33.8`)** with `9.01s` total dark/blackout span (`s18`). |
| **Act A-3: Underpass Bench, Cafe & Dark Threat Reveal** | `09:33.8`–`12:53.0` | `199.2` | Scenes 5–7 (`09:33.8`–`12:53.0`) | Hard cut to bright bridge -> diagonal underpass shadow split (`s19`, `09:42`) -> Luca & Mari bench talk -> emotional music bridge across Mari's trophy shelf (`s20`, `11:25.5`) into Himeka cafe talk -> Lara alone under dusk dome monolith (`s21`, `12:29.5`) -> Kota's lab sequencer (`s22`) -> vandalized mansion -> Lisa's blue-LED bed room & surveillance collage (`s23`, `s24`). |
| **Act Break (Non-Eyecatch)** | `12:52.6`–`12:53.6` | `1.0` | Boundary Scene 7 / 8 | **No mid-episode eyecatch.** Visual hard cut at `12:53.02` coupled with `1.000s` exact digital-zero audio drop (`772.570`–`773.570s`). |
| **Act B-1: Aquarium Care, Childhood Flashback & Dark Bedroom** | `12:53.0`–`15:16.5` | `143.5` | Scene 8 (`12:53.0`–`15:16.5`) | Mari's aquarium prep (`s25`, `s26`: `2026 令和 9月26日(土)`) -> soft-vignetted young-Mari flashback (`13:16`–`13:26`, `s27`) -> **19-shot dark nocturnal bedroom dialogue (`13:49.7`–`15:16.5`)** incl. 2s mermaid-prison flashback (`14:56`–`14:57`) & bank rising-bubble cut (`15:15`). |
| **Act B-2: BLAST DNA Reveal, Whiteout & Organ Sequence** | `15:16.5`–`17:11.7` | `115.2` | End of Scene 8 + Scene 9 (`15:34.6`–`17:11.7`) | Kota's DNA tablet (`s28`, `22:09 9月26日(土)`) -> zoomed tank collage (`s29`) -> **`1.7s` pure white flash (`15:34.5`–`15:36.2`) + `2.421s` digital-zero silence** -> drifting white feather + transdiegetic pipe organ (`15:37.1`) -> dissolve to Otsu house/church -> Lara's walk & **Star #1 (`16:34.8`, `s30`)** -> interior church reveal (Yoshiya & Ema). |
| **Act B-3: Unscored Sunset Bridge Confession & Failed Stars** | `17:11.7`–`19:41.1` | `149.4` | Scenes 10–14 (`17:11.7`–`19:42.3`) | Unscored sunset bridge confrontation -> Lara's confession (`17:25.7`) -> **Star #2 (`17:52.2`, `s31`)** -> aborted kiss & **1s car-wheel / 1s Mari-gloves shock intercut (`18:18`–`18:20`)** -> **Star #3 (`18:39.2`, `s32`)** -> Grace's glowing violet tank -> Lara's desperation -> Luca's `本当の愛って……なに……？`. |
| **Act B-4: Chromatic Catastrophe, Grace's Awakening & Lake Impact** | `19:41.1`–`21:52.3` | `131.2` | Scenes 15–17 + start of Scene 18 | **`1.782s` digital-zero drop (`19:41.07`–`19:42.85`)** -> soprano conlang aria -> feather/leaf-to-white-rose bloom -> pupil dive -> **Star #4 (`19:57`–`20:02.5`, `s33`)** -> rainbow-edged cobalt sky shockwave wipes (`20:03.5`–`20:06.5`) -> split-jawed monolith over Rt. 102 overpass (`s34`) -> violet-lit `9月27日(日)` calendar (`s35`) -> Grace's monstrous awakening (`s36`) -> Kota's blue sedan (`s37`) -> single-shot chromatic restoration (`21:19.0`–`21:22.5`) -> **Star #5 tear flash (`21:39.0`)** -> Lake Biwa monolith starburst impact (`21:44.5`–`21:52.0`, `s38`). |
| **Ending Theme (ED)** | `21:52.3`–`23:23.0` | `90.7` | Inside Scene 18 | `2.460s` black (`21:52.27`–`21:54.73`) + `0.589s` digital zero (`21:52.98`–`21:53.57`) -> Hana Hope dry solo vocal pickup -> 「Hearts Glow」 visuals -> `1.585s` black (`23:21.40`–`23:22.99`) + `0.497s` digital zero (`23:22.53`–`23:23.03`). |
| **Post-Credits Coda & `つづく` Card** | `23:23.0`–`24:00.25` | `37.25` | End of Scene 18 | **12-shot coda**: Unscored dusk Mari returning home -> Luca's speaker-filtered emergency call (`s39`) -> **`0.5s` silhouette match-wipe (`23:39.0`)** -> underwater monstrous Grace & Sea Serpent -> motorboat pursuit -> Lisa voiceover (`沖島へ 向かう……！`) -> shell-clack (`23:56.5`) -> **`1.95s` cobalt `つづく` card (`23:58.3`–`24:00.25`, `s40`)**. |

### 1.2 Three Structural Paratextual Deviations
1. **Omission of Episode Title Card (`03:01.97`–`03:04.18`):** Verified via `strip_03` and GPU `blackdetect` (`181.974`–`184.184s`), E09 displays zero title typography after the OP. Instead, the black void carries Grace's disembodied J-cut (`フン……`, `03:02.79`, `dialogue_index.csv` cue 21) directly into a slow fade-in on the glowing cyan vial (`s07`).
2. **Omission of Mid-Episode Eyecatch (`12:52.57`–`12:53.57`):** Verified via `strip_05`, Lisa's surveillance collage (`s24`) hard-cuts directly to Mari's aquarium supplies (`s25`) at `12:53.02`. The broadcast commercial-break seam survives solely as an exact `1000.25 ms` stereo digital-zero silence (`772.570`–`773.570s`) straddling the visual cut (`0.45s` pre-cut, `0.55s` post-cut).
3. **Extended Post-Credits Coda & Chromatic `つづく` Card (`23:23.0`–`24:00.25`):** Rather than ending at the ED fade (`23:22.99`), E09 appends `37.25s` of high-stakes narrative continuation (verified in `strip_11` and `w08`), terminating not on a neutral black/white end card, but on a `1.95s` electric cobalt-blue `つづく` card (`23:58.3`–`24:00.25`, `s40`) matching the exact saturated ultramarine chromatic register of the episode's anomaly sky (`20:03`–`21:20`).

---

## 2. Editing Rhythm, Shot Cadence & `manifest.csv` Blind-Spot Audit

### 2.1 Automated Baseline vs. GPU `scdet` vs. Frame-Verified Reality
- **`manifest.csv` Baseline (`manifest_shot_stats.json`):** `306` shot-change markers (`307` implied shots), mean duration **`4.691 s`**, median **`3.504 s`**, minimum `0.251 s`, maximum **`86.837 s`** (`shot_idx=184`), `29` shots `< 1.0 s`, `19` shots `>= 10.0 s`.
- **GPU `scdet` (`score >= 8.0`, `video_telemetry.json`):** `506` detections — sensitive enough to capture fast flashes and kinetic optical bursts inside OP (`01:56`–`02:29`) and climax (`20:01`–`21:48`), but still blind to low-luminance cuts where dark-to-dark pixel delta remains below threshold.
- **Frame-Verified Audit Result:** Manual inspection of `11` GPU-extracted high-fps contact strips (`strip_01`–`strip_11`) exposed **severe dark-scene and dissolve blind spots** in `manifest.csv`, recovering **`34+` missed cuts/transitions** and proving that the true shot count is **at least `~341` narrative/paratext shots** (eliminating `manifest.csv`'s illusory `86.837 s`, `26.235 s`, `22.731 s`, and `12.763 s` long-take artifacts).

### 2.2 Frame-Verified Blind-Spot & Rapid-Cadence Audit Table (`strip_01`–`strip_11`)

| Strip | Clock Window | `manifest.csv` Claim | Frame-Verified Reality | Recovered Delta | Exact Formal Observations |
|---|---|---|---|---:|---|
| `strip_01` | `00:07`–`00:15` | 4 cuts (`08.18`, `09.68`, `10.93`, `13.56`) | Confirmed 4 cuts (`08.17`, `09.68`, `10.93`, `13.56`) | `0` | Comic triple-score escalation: Lara `60.04点` (`1.50s`, `s01`) -> Mari `93.91点` (`1.25s`, `s02`) -> Luca `52.09点` (`2.63s`, `s03`, white impact spark on forehead at `00:12.25`) -> wide karaoke room (`00:13.56`). |
| `strip_02` | `01:26`–`01:35` | 1 cut (`01:27.50` -> `01:32.00` OP) | **2 cuts**: missed cut at **`01:29.50`** | **`+1`** | Aquarium wide (`01:27.50`) hard-cuts at `01:29.50` to macro rising crimson-swirl bubble (`s06`) before `01:32.00` OP cut. |
| `strip_03` | `03:00`–`03:06` | `03:01.97` -> `03:10.65` | `03:01.97` hard cut to black (`2.21s`), fade-in **`03:04.2`** | `0` (fade verified) | Confirms total absence of episode title card; slow optical fade-in on cyan vial (`03:04.2`–`03:05.5`). |
| `strip_04` | `09:22`–`09:35` | Single `9.97s` span (`09:23.86`–`09:33.82`) | **3 dark cuts** inside blackout (`09:23.9`, **`09:25.5`**, **`09:29.5`**) -> `09:33.8` | **`+2`** | Instant darkness at `09:23.9` when Makoto turns hotplate dial; `09:25.5` dark silhouette of Lara by diamond-pane window; `09:29.5` ultra-dark macro of Lara's blue iris (`s18`); `09:33.8` smash-cut to sunlit bridge. |
| `strip_05` | `12:32`–`12:55` | `shot_idx=169`: single `12.763s` shot (`12:40.26`–`12:53.02`) | **4 distinct shots**: `12:40.3` -> **`12:43.5`** -> **`12:46.5`** -> **`12:49.5`** -> `12:53.02` | **`+3`** | `12:43.5` dark vandalized dining room; `12:46.5` Lisa crouched on bed ringed by cyan-blue LED tubes (`s23`); `12:49.5` surveillance collage (`s24`); hard cut at `12:53.02` directly to Mari's aquarium bucket (`s25`, zero eyecatch). |
| `strip_06` | `13:49.7`–`15:16.5` | **`shot_idx=184`: ONE `86.837s` shot** | **19 distinct shots** (enumerated below; mean `~4.57s`) | **`+18`** | Massive dark-scene blind spot. Recovers 18 missed nocturnal bedroom cuts including a **2s dark-vignetted mermaid-prison flashback (`14:56`–`14:57`)** and a **bank-footage rising-bubble reprise (`15:15`–`15:16.5`)**. |
| `strip_07` | `15:24`–`15:51` | `shot_idx=187`: ONE `26.235s` shot (`15:24.17`–`15:50.41`) | **5 shots/transitions**: `15:24.2` -> **`15:28.8`** -> **`15:31.8`** -> **`15:34.5`–`15:36.2` whiteout** -> `15:36.5` feather -> **`15:43.5`–`15:44.5` dissolve** | **`+4`** | Recovers collage zoom (`s29`), **`1.7s` pure white flash (`15:34.5`–`15:36.2`)** missed by `blackdetect`, drifting white feather (`15:36.5`–`15:43.5`), and `1.0s` cross-dissolve (`15:43.5`–`15:44.5`) into soft-vignetted Otsu house + church steeple. |
| `strip_08` | `17:45`–`18:46` | Misses Star #2 entry inside `11.011s` span (`17:43.4`–`17:54.4`) & Star #3 exit; captures `18:18`–`18:20` | Verifies Star #2 **`17:52.2`–`17:54.4` (`2.25s`)**, shock intercut **`18:18`/`18:19`/`18:20`**, Star #3 **`18:39.2`–`18:41.0` (`1.75s`)** | **`+2`** (star edges) | Parallel dread intercut embeds `1s` spinning dark wheel hub of Kota's car (`18:18`) + `1s` Mari walking home with red boxing gloves (`18:19`) squarely inside the aborted-kiss tension before returning to the bridge (`18:20`). |
| `strip_09` | `19:40`–`20:10` | Partial cuts around `20:02`–`20:06` | Full transition choreography verified at `2 fps` | optical wipes verified | Feather/leaf-to-white-rose metamorphosis (`19:43`–`19:52`) -> pupil-dive to black (`19:53`–`19:56`) -> Star #4 burst (`19:57`–`20:02.5`, `s33`) -> **two diagonal rainbow-edged radial shockwave wipes (`20:03.5`–`20:04.0`, `20:06.0`–`20:06.5`)** sweeping orange dusk into electric cobalt night. |
| `strip_10` | `21:15`–`21:53` | Detects cuts at `21:19.2`, `21:23.2`, `21:36.5`, `21:43.0` | Verifies continuous-shot chromatic restoration (`21:19.0`–`21:22.5`) + **Star #5 tear flash (`21:39.0`–`21:40.5`)** + lake impact (`21:44.5`–`21:52.0`) | optical morphs verified | Mist wipes cyan anomaly back to burnt-orange dusk across Luca's cheek *within a single continuous shot* (`21:19.0`–`21:22.5`, `#09`–`#16`) as a diagonal bleeding cut opens; unconscious Lara's tear triggers Star #5 full-cobalt flash (`21:39.0`–`21:40.5`). |
| `strip_11` | `23:22`–`24:00` | **`shot_idx=305`: ONE `22.731s` shot (`23:22.99`–`23:45.72`)** + 1 cut (`23:55.39`) | **12 distinct coda shots** (**7 shots** inside `23:23.0`–`23:45.7` + 5 shots `23:45.7`–`24:00.25`) | **`+6+`** | Recovers Mari's dark-dusk entry, phone ring (`s39`), **`0.5s` chromatic silhouette match-wipe at `23:39.0`** fusing Mari's silhouette + orange window into Grace's black/red underwater hood (`23:39.5`), Sea Serpent, motorboat, Lisa, shell-clack (`23:56.5`), and cobalt `つづく` card (`23:58.3`, `s40`). |

### 2.3 Complete 19-Shot Recovery Log for Dark Bedroom (`strip_06`, `13:49.7`–`15:16.5`)
To permanently correct `manifest.csv`'s single `86.837s` `shot_idx=184` misread, all `19` frame-verified shots are logged below:
1. `13:49.7`–`13:53.x`: Ceiling orange nightlight glow (warm amber circle in darkness).
2. `13:54`–`14:04`: Wide dark bedroom showing Mari & Lara on floor futons.
3. `14:05`–`14:07`: Side profile of Mari wearing her sleep eye-mask.
4. `14:08`–`14:11`: Side profile of Lara looking across in dim moonlight.
5. `14:12`–`14:21`: High-angle framing of Lara partly screened behind the hanging green curtain/cloth.
6. `14:22`–`14:26`: Exterior-facing window framing the night moon beside the neighboring church cross.
7. `14:27`–`14:31`: Overhead close-up of Mari lying still (`……うん`).
8. `14:32`–`14:35`: Nightstand/pillow composition anchoring Mari's reassurance (`うまくいくで……絶対`).
9. `14:36`–`14:39`: Tight profile close-up of Lara.
10. `14:40`–`14:42`: Ceiling orange nightlight reprise as Grace begins speaking (`私たちは 二度生まれる`).
11. `14:43` (`~1.0s`): Brief reaction insert of Lara.
12. `14:44`–`14:50`: Low, wide foot-of-futon POV directed down the room axis toward Grace's faintly lit aquarium (`一度目は存在するために…… 二度目は生きるために……`).
13. `14:51`–`14:52`: Close-up of Mari (`……何それ`).
14. `14:53`–`14:55`: Overhead close-up of Lara in contemplation.
15. `14:56`–`14:57` (`2.0s`): **Dark-vignetted subjective flashback insert** — mermaid-form Lara outside iron bars holding a glowing cyan vial beside Grace.
16. `14:58`–`15:02`: Overhead close-up of Lara closing her eyes (`魔女さま………`).
17. `15:03`–`15:04`: Tank close-up of Grace-fish resting inside the blue whale ornament, releasing tiny bubbles.
18. `15:05`–`15:14`: Exterior dark nocturnal panorama of river, bridge, and church (`ここへ来て よかったわ……` / Grace's `フン……`).
19. `15:15`–`15:16.5`: **Bank-footage reprise** of the macro rising aquarium bubble with crimson swirl (visually identical to `01:30.2`, `s06`).

---

## 3. Cinematography, Framing, Spatial Blocking & Focalization

### 3.1 Focalization Regime Shifts
Episode 09 systematically modulates visual focalization across four distinct registers:
1. **Externalized Ensemble & Comic Staging (`00:08`–`00:42`, `06:13`–`09:23`):** Centered medium shots and crisp flat shot-reverse-shots in the karaoke room (`s01`–`s03`), Blume Hill park (`s13`–`s14`), and Otsu family dining table (`s16`–`s17`). Physical comedy is punctuated by stylized 2D graphics (white forehead impact spark on Luca at `00:12.25`).
2. **Lara's Interiorized & Reflective Focalization (`00:46`–`01:26`, `03:18`, `13:49`–`15:14`, `15:50`–`16:43`, `19:53`–`19:56`):**
   - *Reflective doubling:* At `03:18.0` (`s08`), Lara's window reflection overlays her exterior daylight silhouette while she speaks of nearing "true love."
   - *Spatial POV alignment:* At `14:44`–`14:50` (`strip_06` #12), the camera drops to pillow height along the futon floor axis, forcing the viewer's gaze down the dark room toward Grace's aquarium as Grace speaks of being "born twice," immediately followed by Lara's `2.0s` dark-vignetted mermaid-prison memory flash (`14:56`–`14:57`, #15).
   - *Extreme optical interiority:* At `19:53`–`19:56` (`strip_09`), the camera dives directly into Lara's dilated pupil until the frame collapses into pure black (`1195.779`–`1197.489s`), visually staging the ensuing prismatic burst (`19:57`–`20:06`) as erupting *outward* from subjective crisis into objective space.
3. **Mari's Nostalgic Soft-Vignette Focalization (`13:16`–`13:26`):** When Mari recalls rescuing the half-dead fish-form Grace, the frame shifts to a **soft-edged white elliptical vignette** (`s27`, `13:23.0`) with warm desaturated daylight tones, visually segregating childhood memory from the crisp-edged present and contrasting sharply with Lara's dark-vignetted prison flash (`14:56`).
4. **Observational Surveillance & Monumental Detached Wide Framing (`01:24`, `12:29.5`, `12:47`–`12:52`, `20:13`, `21:48`):** Lisa's wall collage (`s24`, `s29`) converts Lara, Mari, and the aquarium into clinical photographic evidence; simultaneously, four monumental wide low-angle compositions anchor the sky monolith (`s05`, `s21`, `s34`, `s38`), dwarfing human figures beneath vertical architectural or cosmic scale.

### 3.2 Spatial Blocking, Axis Craft & Key Compositional Rhymes
- **Underpass Geometric Shadow-Line Blocking (`09:42.0`, `s19`):** Following the violent luminance shock from `9.97s` of dining-room blackout (`09:23.9`–`09:33.8`) straight into blazing riverside daylight, Mari and Luca's encounter beneath the highway overpass is organized around a **razor-sharp diagonal cast-shadow line** slicing across the concrete and grass. Mari stands entirely inside cool slate-gray underpass shadow (screen-left), whereas Luca stands bathed in bright sunlit emerald green (screen-right). Even before they sit on the riverbank bench, blocking encodes a spatial/emotional threshold separating insider (Mari) and sunlit outsider (Luca).
- **Mari's Unfinished Confession -> Shelf Cutaway (`11:22.7`–`11:26.7`, `s20`):** As Luca asks how Mari views Lara (`大津さんから見たら……ララってどんな子?`), Mari replies `あほで おもろい奴で…… 大事な……` — and at `11:24.43` the camera cuts away from her face to a still insert of her bedroom shelf (`s20`, `11:25.5`): her `第1位` boxing trophy positioned directly beside a blue-framed photograph of Mari and Lara smiling together, flanked by boxing magazines (`チャンプ 21`, `勝ちフラグ`, `チャンプ 22`). The cut withholds Mari's final noun verbally while supplying its visual referent materially, immediately before hard-cutting to Himeka (`11:26.69`).
- **Dusk Dome Architectural Rhyme (`01:24.0` `s05` vs. `12:29.5` `s21`):**
  - *Occurrence 1 (`s05`, `01:24.0`):* Wide low-angle silhouette against vermilion-to-indigo dusk; Lara and Luca stand together beside a tree at the base of the dome walkway beneath the dark vertical floating spindle monolith as Lara narrates `私はきっと……この人と……本当の 愛を……`.
  - *Occurrence 2 (`s21`, `12:29.5`):* Exact architectural perspective reprise — same dome, same dusk gradient, same hanging vertical monolith — except **Lara now stands completely alone** clutching shopping bags (`私 すすまなきゃ……間に合わなくなる前に……`). Removing Luca from the repeated geometry converts shared anticipation into solitary urgency.
- **Sunset Bridge Proximity, Axis Rupture & Parallel Shock Intercut (`17:12`–`19:41`, `strip_08`):** Across the `2m30s` unscored bridge dialogue, framing tightens steadily from wide two-shots to claustrophobic eye-level close-ups along the bridge railing. When Luca flinches from Lara's leaning kiss, editing violently breaks bridge unity for exactly **`2.0s` (`18:18`–`18:20`)**: `1.0s` tight shot of a dark car wheel spinning (`18:18`, Kota's sedan en route) -> `1.0s` shot of Mari walking home carrying her red boxing gloves (`18:19`) -> immediate snap back to Luca stammering (`18:20`). Cross-cutting external threat and Mari's physical absence directly inside the romantic rupture binds private collapse to converging danger.
- **Chromatic Silhouette Match-Wipe (`23:39.0`–`23:39.5`, `strip_11`):** Inside the post-credits coda, as Mari gasps `ララ……` into her phone beside the burnt-orange dusk window, a `0.5s` transitional wipe (`23:39.0`) maps the dark curve of Mari's hair/shoulders against fiery orange-red light directly onto the black-and-crimson contour of Grace's monstrous hood submerged underwater (`23:39.5`).

---

## 4. Color & Lighting Design + GPU `blackdetect` Census

### 4.1 Complete GPU `blackdetect` Census (`video_telemetry.json`) + Whiteout Addenda
Single-pass `-hwaccel cuda` `blackdetect` identified **`13` black intervals** across the `1440.024s` video stream, plus **`1` pure whiteout flash** verified via `strip_07`:

| # | Start (`s` / `MM:SS.s`) | End (`s` / `MM:SS.s`) | Dur. (`s`) | Optical Type | Structural & Formal Context |
|---:|---|---|---:|---|---|
| 1 | `0.000` (`00:00.00`) | `1.752` (`00:01.75`) | `1.752` | Black lead-in | Broadcast black leader fading into karaoke room (`0.000`–`0.721s` exact digital zero). |
| 2 | `181.974` (`03:01.97`) | `184.184` (`03:04.18`) | `2.210` | Post-OP black | Replaces episode title card; carries Grace J-cut `フン……` (`03:02.79`) -> cyan vial fade-in (`strip_03`). |
| 3 | `371.747` (`06:11.75`) | `372.915` (`06:12.92`) | `1.168` | Act black fade | Closes dusk balcony / phone chat (`s12`) before bright daylight Blume Hill outing (`06:12.92`). |
| 4 | `563.897` (`09:23.90`) | `564.648` (`09:24.65`) | `0.751` | Diegetic blackout (1) | Instantaneous circuit-breaker blackout when Makoto adjusts hotplate dial (`strip_04`, `w01`). |
| 5 | `565.566` (`09:25.57`) | `573.824` (`09:33.82`) | `8.258` | Diegetic blackout (2) | Ultra-low-luma dining room blackout containing dark Lara window silhouette (`09:25.5`) and dark blue-iris macro (`09:29.5`, `s18`) below `blackdetect` pixel threshold -> bright smash-cut (`09:33.82`). |
| — | `934.50` (`15:34.5`) | `936.20` (`15:36.2`) | `1.700` | **Pure Whiteout** *(non-black)* | **Missed by `blackdetect`**, verified in `strip_07`: follows Kota's `人魚でも 人でもなく……` over tank collage (`s29`); coincides with `2.421s` exact digital zero (`w03`) before white feather + pipe organ. |
| 6 | `993.452` (`16:33.45`) | `996.288` (`16:36.29`) | `2.836` | Black field (Star #1) | Pitch-black field hosting **Star #1 (`16:34.8`, `s30`)** during Lara's monologue (`私の この気持ちの正体は 何なのかを……`). |
| 7 | `1072.155` (`17:52.16`) | `1074.408` (`17:54.41`) | `2.253` | Black field (Star #2) | Pitch-black field hosting **Star #2 (`17:52.2`–`17:54.4`, `s31`)** immediately after Luca accepts Lara's confession (`strip_08`, `w04`). |
| 8 | `1119.203` (`18:39.20`) | `1120.954` (`18:40.95`) | `1.751` | Black field (Star #3) | Pitch-black field hosting **Star #3 (`18:39.2`–`18:41.0`, `s32`)** right after Lara repeats `……ちょっとずつ……？` (`strip_08`, `w05`). |
| 9 | `1195.779` (`19:55.78`) | `1197.489` (`19:57.49`) | `1.710` | Pupil-dive black | Terminal darkness of optical dive into Lara's dilated pupil before Star #4 ignites (`strip_09`). |
| 10 | `1197.573` (`19:57.57`) | `1197.656` (`19:57.66`) | `0.083` | Star #4 blink | 2-frame dark pulse inside Star #4 ignition (`strip_09`). |
| 11 | `1197.698` (`19:57.70`) | `1201.034` (`20:01.03`) | `3.336` | Black field (Star #4) | Dark cosmic field hosting Star #4's multiplication into cyan/green/magenta stars (`s33`) before full bloom (`20:01.5`). |
| 12 | `1312.271` (`21:52.27`) | `1314.731` (`21:54.73`) | `2.460` | Pre-ED black | Separates Lake Biwa monolith impact (`s38`) from ED visual fade-in; carries `0.589s` digital zero + Hana Hope's dry vocal entrance (`w07`). |
| 13 | `1401.401` (`23:21.40`) | `1402.986` (`23:22.99`) | `1.585` | Post-ED black | Separates ED tail from unscored post-credits coda (`23:23.0`); carries `0.497s` digital zero (`w08`). |

### 4.2 Four-Tier Color & Lighting Grammar
1. **Tier 1 — Warm Domestic & Golden-Hour Naturalism (`00:08`–`09:23`, `12:53`–`13:49`, `15:44`–`19:52`):**
   - High-key daylight greens/pastels at Blume Hill (`s13`, `s14`) and warm amber-tungsten interiors at the Otsu home (`s16`, `s17`, `s25`, `s26`).
   - Golden-vermilion sunset dominates the lakeside bridge (`17:12`–`19:52`), bathing Lara and Luca in saturated amber-orange highlights that progressively deepen toward burnt crimson as tensions peak.
   - *Foreshadowing detail (`s17`, `08:22.0`):* Under warm tungsten dining light, two glossy dark droplets of `こなもんソース` sit visibly atop the black hotplate power connector — a purely visual causal setup for the `09:23.9` electrical blackout `62 seconds` later.
2. **Tier 2 — Architectural High-Contrast Daylight Split (`09:33.8`–`11:26`):**
   - Hard-edged midday shadows beneath the bridge overpass (`s19`) replace soft domestic glow with stark geometric contrast between cool slate shade and saturated sunlit turf.
3. **Tier 3 — Clinical Nocturnal Cyan-Blue Chiaroscuro (`12:32`–`12:52`, `15:16`–`15:34`):**
   - Kota's DNA sequencer (`s22`, `12:33.0`, glowing blue analysis graphs) and BLAST tablet (`s28`, `15:18.0`) share a frigid medical cyan-blue key light with Lisa's darkened bedroom (`s23`, `12:47.0`), where Lisa crouches on a stark white bed **physically ringed by rigged bare fluorescent/LED tube lamps and industrial cable reels** — casting unnatural clinical sidelight across her face and wall collage (`s24`, `s29`).
   - Distinct from this clinical cyan is the **warm amber-punctuated domestic night** of Mari & Lara's bedroom (`13:49`–`15:14`, `strip_06`): soft orange ceiling nightlight + silver moonlight + faint aquarium luminescence.
4. **Tier 4 — Catastrophic Chromatic Inversion & Single-Shot Restoration (`19:57`–`21:52`, `23:58.3`):**
   - **Inversion (`strip_09`, `20:03.5`–`20:06.5`):** Following Star #4's prismatic bloom (`s33`), two **diagonal rainbow-edged radial shockwave wipes** (`20:03.5`–`20:04.0` and `20:06.0`–`20:06.5`) physically sweep away the burnt-orange dusk across the bridge and cityscape, replacing the entire sky with **electric cobalt/ultramarine darkness filled with white stars and drifting white roses**.
   - **Diegetic Color Bleed (`20:13`–`21:18`):** This surreal cobalt-violet illumination penetrates indoors — tinting Mari's wall calendar (`s35`, `20:40.2`, `9月 27 日曜`) in eerie blue-violet light as Grace's aquarium shatters and Grace transforms into her shaggy crimson-spotted black monstrous form (`s36`, `20:53.5`) — and bathes the Rt. 102 pedestrian overpass (`s34`) and Kota's speeding blue sedan (`s37`).
   - **Continuous-Shot Restoration (`strip_10`, `21:19.0`–`21:22.5`):** Rather than cutting back to normal lighting, **a single continuous shot** (`#09`–`#16`) holds on Luca in eerie cyan-blue light as swirling mist sweeps across the frame and gradually restores warm burnt-orange dusk lighting onto his face simultaneously with a diagonal bleeding cut appearing on his right cheek (`21:22.0`).
   - **Crimson Impact & Cobalt Echo (`21:44.5`–`21:52.0`, `23:58.3`):** Lake Biwa turns blood-crimson beneath the copper-lit spindle impact (`s38`), while the episode's final `1.95s` `つづく` card (`s40`, `23:58.3`) snaps back to the exact saturated cobalt-ultramarine of the anomaly sky.

---

## 5. Music Dramaturgy (`M0`–`M3`), Acoustic Telemetry & Digital-Zero Census

### 5.1 Strict Digital-Zero Census (`abs(sample) == 0`, `>= 30 ms`)
Measured directly from lossless `44.1 kHz` 16-bit stereo PCM decoded from `ep09.complete-audio.flac` (`audio_telemetry.json`). **`-120.0 dBFS` is reserved exclusively for verified `abs(sample) == 0` intervals:**

| # | Exact Sample Span (`s`) | Exact Dur. (`ms`) | `10 ms` Zero Windows (`ms`) | Calibrated Clock (`MM:SS.ss`) | Formal & Dramatic Function |
|---:|---|---:|---:|---|---|
| 1 | `0.0000`–`0.7206` | `720.63` | `72` (`720 ms`) | `00:00.00`–`00:00.72` | Pre-program broadcast black leader silence. |
| 2 | `92.0390`–`92.5583` | `519.34` | `51` (`510 ms`) | `01:32.04`–`01:32.56` | Clean digital-zero seam between Cold Open bubble cut and OP start. |
| 3 | `181.5191`–`182.9484` | `1429.34` | `142` (`1420 ms`) | `03:01.52`–`03:02.95` | Post-OP black void (`1.43s` dead zero) broken by Grace's J-cut `フン……` (`03:02.79` cue onset / voice attack `03:02.95`). |
| 4 | `372.6372`–`372.9610` | `323.76` | `32` (`320 ms`) | `06:12.64`–`06:12.96` | Clean act-transition zero at end of balcony fade-to-black before Blume Hill. |
| 5 | **`772.5699`–`773.5701`** | **`1000.25`** | **`100` (`1000 ms`)** | **`12:52.57`–`12:53.57`** | **Non-eyecatch Act A / Act B TV CM-break boundary**: exact `1.000s` digital-zero splice straddling the hard visual cut (`12:53.02`) from Lisa's collage (`s24`) to Mari's aquarium (`s25`). |
| 6 | **`934.6876`–`937.1086`** | **`2421.04`** | **`241` (`2410 ms`)** | **`15:34.69`–`15:37.11`** | **Longest episode silence (`2.421s`)**: hits immediately after Kota's `人魚でも 人でもなく……` across the `1.7s` pure white flash (`strip_07`, `w03`), acting as a total acoustic reset before the cathedral pipe organ enters at `15:37.11`. |
| 7 | `1072.2818`–`1072.3688` | `86.96` | `7` (`70 ms`) | `17:52.28`–`17:52.37` | Micro-vacuum hard cut directly preceding Star #2's tubular bell chime (`w04`). |
| 8 | **`1181.0708`–`1182.8533`** | **`1782.49`** | **`177` (`1770 ms`)** | **`19:41.07`–`19:42.85`** | **Pre-climax vacuum drop (`1.782s`)**: hits right after Luca's `本当の愛って……なに……？` (`w06`), suspending all bridge wind/foley before the ethereal soprano conlang aria enters (`19:42.85`). |
| 9 | `1312.9777`–`1313.5667` | `588.96` | `58` (`580 ms`) | `21:52.98`–`21:53.57` | Sharp acoustic clearing after Lake Biwa monolith harmonic decay (`w07`), isolating Hana Hope's intimate dry solo vocal pickup opening ED「Hearts Glow」. |
| 10 | `1402.5280`–`1403.0255` | `497.48` | `49` (`490 ms`) | `23:22.53`–`23:23.03` | Clean zero boundary between ED tail and unscored post-credits coda (`w08`). |
| 11 | `1439.4513`–`1439.4999` | `48.59` | `3` (`30 ms`) | `23:59.45`–`23:59.50` | Tail decay micro-zero during silent cobalt `つづく` card (`s40`). |
| 12 | `1439.5210`–`1440.0784` | `557.41` | `54` (`540 ms`) | `23:59.52`–`24:00.08` | Final broadcast digital-zero end tail on `つづく` card. |

### 5.2 Non-Zero Quiet Ambient & Unscored Stretches (Distinct from Digital Zero)
Measured over `100 ms` RMS windows (`audio_100ms_envelope.json`), showing that E09's quiet dramatic stretches maintain deliberate, non-zero environmental/room-tone beds rather than digital silence:

| Dramatic Stretch | Clock (`MM:SS`) | Mean Non-Zero RMS (`dBFS`) | Min `100 ms` Non-Zero RMS (`dBFS`) | Max `100 ms` RMS (`dBFS`) | Max Peak (`dBFS`) | Dominant Acoustic Content |
|---|---:|---:|---:|---:|---:|---|
| Dining-Room Blackout (`w01`) | `09:24.0`–`09:34.0` | `-35.38` | `-58.19` | `-24.40` | `-12.10` | Instant score cutoff; frantic off-screen Otsu family chatter, footsteps, phone-flashlight rustle in darkness. |
| Kota Lab & Lisa LED Room | `12:33.0`–`12:53.0` | `-49.31` | `-61.69` | `-28.34` | `-18.88` | Subdued electronic lab hum, eerie low drone, Lisa's whispered `魔女さえ……いなくなれば……`. |
| Dark Nocturnal Bedroom (`strip_06`) | `13:50.0`–`15:16.0` | `-39.37` | `-61.28` | `-20.81` | `-11.39` | Completely unscored; soft nocturnal room tone, subtle aquarium filter/bubble hum, intimate hushed voices. |
| Unscored Sunset Bridge (`w04`/`w05`) | `17:15.0`–`19:41.0` | `-41.02` | `-67.50` | `-18.73` | `-4.87` | Completely unscored for `~146s`; riverside evening wind, faint water lapping, heightened breath foley, punctuated only by Star #2 & #3 metallic bell chimes (`-4.87 dBFS` peak) and `18:44` aquatic bloop. |
| Unscored Coda — Mari Entry (`w08`) | `23:23.0`–`23:39.5` | `-50.85` | `-60.42` | `-22.09` | `-7.25` | Desolate dusk house room tone (`~-55` to `-60 dBFS` floor), trembling footsteps, phone buzz, tinny speaker-filtered Luca emergency call. |
| Climactic Aria & Impact (`w06`/`w07`) | `19:42.9`–`21:53.0` | `-24.96` | `-82.76` | `-10.32` | `0.00` | Full dynamic ceiling of episode (`+25.9 dB` louder mean RMS than unscored coda; `0.00 dBFS` peak during shockwave/impact climax). |

### 5.3 Complete Timestamped Music Cue Sheet (`M0`–`M3` Classification)
Classification key: **`M0`** = incidental/background fill; **`M1`** = supportive (reinforces established mood/pacing); **`M2`** = diagnostic (reframes subtext, creates ironic counterpoint, or reveals interior psychological state); **`M3`** = state-changing (actively drives ontological, perceptual, or structural rupture).

| Cue # | Entry – Exit (`MM:SS`) | Status | Instrumentation & Dynamics | Class | Verification Anchor & Dramaturgical Function |
|---|---|---|---|---|---|
| **C01** | `00:02.0`–`00:13.5` | Diegetic / M0 | Tinny karaoke room machine accompaniment & chime sting on scores | `M0` | `seg1` / `strip_01` — Grounds comedic triple-score reveal (`60.04` / `93.91` / `52.09`). |
| **C02** | `00:42.0`–`01:31.5` | Nondiegetic | Gentle acoustic piano + soft strings, swelling mildly into pensive cadence before fading out on bubble | `M1` | `seg1` / `strip_02` — Supports Lara's 3-week montage narration (`大会の日から三週間……`) through dusk dome (`s05`), gently receding before the rising bubble hard-cut. |
| **OP** | `01:32.0`–`03:01.5` | Paratextual | Full pop-rock arrangement: 「さよならララ」 (いきものがかり, `c02`) | Paratext | `seg1` — Hard-cut entry; clean `1.429s` digital-zero stop at `03:01.52`. |
| **C03** | `03:04.2`–`03:39.0` | Nondiegetic | Sparse, uneasy low ambient pad / plucked undertones | `M1` | `seg1` / `strip_03` — Enters on cyan vial fade-in (`s07`) under Grace's warning (`偽物だ……`), sustaining quiet unease through Lara's window reflection (`s08`). |
| **C04** | `03:42.0`–`05:32.0` | Nondiegetic | Warm fingerpicked acoustic guitar + light melodic winds/strings | `M1` | `seg1` — Anchors Luca's sunlit atelier (`s10`), bridge energy-drink gag (`s11`), and startled egrets taking flight; warm pastoral tone contrasts with Lara's internal doubt (`王子さまじゃない……`). |
| **C05** | `05:33.0`–`06:11.7` | Unscored / Ambient | Evening crickets, balcony breeze, phone chime notification (`06:05`) | Unscored | `seg1`/`seg2` — Strips music for Mari & Lara's quiet honesty (`ちがう`) and phone chat scroll (`s12`), fading cleanly into `0.324s` digital zero (`06:12.64`). |
| **C06** | `06:13.0`–`07:48.0` | Nondiegetic | Bright, bouncy acoustic guitar/pizzicato outing theme, dipping softly during Leo's interrogation (`06:58`–`07:35`) | `M1` | `seg2` — Supports sunny Blume Hill sightseeing (`s13`, `s14`), thinning out to foreground Leo's blunt question (`ずっと そのままやで`). |
| **C07** | `08:02.0`–`09:23.9` | Nondiegetic | Light, playful domestic acoustic/marimba-tinted family cue | `M1` -> **`M2` cutoff** | **`w01`** / `strip_04` — Supports warm okonomiyaki banter (`s16`, `s17`), then **cuts dead instantaneously at `09:23.9`** on a sharp electrical pop/buzz when Makoto trips the breaker; `10s` of unscored pitch-dark commotion follow. |
| **C08** | `09:33.8`–`10:08.0` | Unscored / Foley | Outdoor wind, rhythmic jump-rope slaps, ambient riverbank birds | Unscored | `seg2` / `w01` — Harsh sonic smash-cut from dark dining room to bright bridge/underpass (`s19`); lets visual shadow-line blocking carry initial tension without musical coaching. |
| **C09** | **`10:15.0`–`11:48.0`** | Nondiegetic | Tender, wistful solo piano joined gradually by warm sustained strings | **`M2`** | **`w02`** — Enters on Luca's vulnerability (`ララの本当の顔は……`), deepens over Mari's unfinished description (`あほで おもろい奴で…… 大事な……`) + shelf cutaway (`s20`), then **bridges unbroken across the scene cut (`11:26.7`) directly underneath Himeka's exuberant love advice (`絶対つきあった方がいい!`)**, constructing sharp ironic counterpoint between Mari's unspoken devotion and Himeka's push toward Luca. |
| **C10** | `12:06.0`–`12:32.0` | Nondiegetic | Softly pulsing, bittersweet piano/string swell | `M1` | `seg3` — Accompanies Lara's echoing memory flashbacks (Leo & Makoto) and solitary resolution beneath the dusk dome monolith (`s21`, `12:29.5`). |
| **C11** | `12:32.5`–`12:52.5` | Nondiegetic | Frigid, low-frequency nocturnal drone / unsettling sparse synth pulses | `M2` | `seg3` / `strip_05` — Scores Kota's DNA sequencer (`s22`), vandalized mansion, and Lisa's blue-LED bed/surveillance collage (`s23`, `s24`), dropping sharply into the **`1.000s` digital-zero act break (`12:52.57`–`12:53.57`)**. |
| **C12** | `13:15.5`–`13:45.0` | Nondiegetic | Delicate, nostalgic music-box / gentle solo piano | `M1` | `seg3` — Enters seamlessly with the soft-white-vignetted young-Mari flashback (`s27`, `13:23.0`), reinforcing childhood tenderness before fading out as night falls (`13:49`). |
| **U01** | `13:49.7`–`15:16.5` | Unscored | Nocturnal room tone, faint aquarium hum/bubbles, hushed breathing | Unscored | `seg3` / `strip_06` — Full `86.8s` 19-shot dark bedroom dialogue plays completely unscored (mean `-39.37 dBFS`), elevating Grace's `二度生まれる` pronouncement and the `2s` prison flash into raw acoustic intimacy. |
| **C13** | `15:16.5`–`15:34.6` | Nondiegetic | Ominous low bowed/electronic tension bed rising subtly | `M2` | `seg3` / **`w03`** — Scores Kota's BLAST tablet (`s28`) and zoomed surveillance collage (`s29`), truncating abruptly into **`2.421s` of exact digital-zero silence (`15:34.69`–`15:37.11`)** across the `1.7s` pure whiteout flash. |
| **C14** | **`15:37.1`–`17:11.0`** | **Transdiegetic** (Nondiegetic -> Diegetic) | Solemn, reverberant **cathedral pipe-organ chorale**, sustained stately chords; softens subtly beneath town footsteps (`15:50`–`16:33`), pauses/dips around Star #1 (`16:34.8`), then resolves into **diegetic church-interior acoustics (`16:44`–`17:06`)** | **`M3`** | **`w03`** / `seg3` / `strip_07` — Breaks the `2.421s` whiteout void as a sacred seemingly nondiegetic requiem accompanying the drifting white feather and dissolve to the Otsu house + church steeple; `67 seconds` later (`16:44`), cutting inside the chapel with Yoshiya and Ema (`オルガン……続けとったらよかってん`) reveals the organ's physical diegetic root, retroactively fusing cosmic fate with everyday local parish space. |
| **U02** | **`17:11.7`–`19:41.1`** | Unscored + Sound Motifs | Evening riverside wind, gentle water lapping, birds, close-mic breath foley; punctuated by **identical resonant metallic/tubular bell chime + sub-bass thump** on Star #2 (`17:52.2`) and Star #3 (`18:39.2`), plus **ominous aquatic bubble-bloop** at `18:44` | Unscored / **`M2` stingers** | **`w04`**, **`w05`** / `strip_08` — Withholding score for `2m29s` during the episode's romantic centerpiece strips away melodramatic cushion, exposing the awkwardness, panic, and mechanical hollowness of each aborted star chime. |
| **C15** | **`19:42.9`–`21:52.0`** | Nondiegetic | **Ethereal female soprano vocal aria** singing non-Japanese/conlang syllables (`Fi-e-na-la-ra / Si-u-a-ti-es / Rei-so-be-la...`) over swelling strings, shimmering harp/synth -> intensifies into **glass-shattering crystalline roar & cosmic sub-bass shockwave (`20:01`–`20:04`)** -> sustains soaring tragic orchestral/choral momentum through Grace's transformation & rescue chase -> **piercing crystalline chime + massive sub-bass boom + cascading watery roar (`21:44.5`)**, decaying into an eerie high-pitched harmonic ring | **`M3`** | **`w06`**, **`w07`** / `strip_09`, `strip_10` — Enters straight out of the **`1.782s` pre-aria digital-zero drop (`19:41.07`–`19:42.85`)**. Unifies supernatural metamorphosis (feathers -> white roses), chromatic sky inversion (`20:03.5`), Grace's monstrous liberation (`20:53.5`), Luca's injury (`21:22.0`), and the Lake Biwa monolith impact (`21:48.0`, peaking at `0.00 dBFS`) into a single continuous `2m09s` state-changing audiovisual movement. |
| **ED** | `21:53.6`–`23:22.5` | Paratextual | 「Hearts Glow」 (`Hana Hope`, `c08`): opens on **intimate dry solo vocal pickup (`私は……`)** right after `0.589s` digital zero (`21:52.98`–`21:53.57`), then blooms into full atmospheric ballad | Paratext | **`w07`**, **`w08`** — The brutal dynamic plunge from `0.00 dBFS` monolith roar -> `0.589s` dead zero -> fragile dry human voice maximizes emotional whiplash. |
| **U03** | **`23:23.0`–`24:00.25`** | Unscored + Diegetic / Ambience | Desolate dusk room tone (`-50.85 dBFS` mean), Mari's footsteps, phone buzz, **tinny band-limited speaker-filtered Luca voice** (`23:34`–`23:39`) -> sudden **low-frequency underwater surge/rumble + cavernous reverberant voices** (`23:39.5`) -> **roaring motorboat engine & choppy lake spray** (`23:45.5`) -> ominous cavernous drone (`23:51`) -> sharp **diegetic shell-clack** (`23:56.5`) -> silent `つづく` card (`23:58.3`) | Unscored / **`M2` SFX arc** | **`w08`** / `strip_11` — Zero melodic score across the entire `37.25s` coda; relies exclusively on acoustic-space contrasts (dry home interior -> phone transducer -> underwater cavern -> roaring outboard boat -> percussive shell-clack -> digital zero). |

---

## 6. Recurring Visual & Auditory Motifs + OP/ED/Coda Formal Relations

### 6.1 The 5-Stage Prismatic 8-Pointed Star Arc
E09 constructs a disciplined five-beat audiovisual escalation around an 8-pointed white-core star bearing RGB chromatic-aberration tips:
1. **Star #1 (`16:34.8`, `s30`):** Pitch-black field (`2.836s` `blackdetect` span) during Lara's town walk (`私の この気持ちの正体は 何なのかを……`). Brief, non-expanding isolated flash.
2. **Star #2 (`17:52.2`–`17:54.4`, `s31`, `strip_08`, `w04`):** Triggered immediately after Luca agrees to become lovers (`うれしい……俺も そうなりたい`). Accompanied by an `87 ms` zero drop -> resonant metallic/tubular bell chime + sub-bass thump -> dies abruptly back to raw wind; Lara asks `……それだけ?`.
3. **Star #3 (`18:39.2`–`18:41.0`, `s32`, `strip_08`, `w05`):** Triggered right after Luca pulls back (`ちょっとずつ`) and Lara echoes `……ちょっとずつ……？`. Uses the **exact identical bell chime + sub-bass acoustic signature**, again aborting into silence — immediately followed at `18:44` by an ominous aquatic bubble-bloop introducing Grace's glowing neon-violet aquarium.
4. **Star #4 (`19:57.0`–`20:02.5`, `s33`, `strip_09`, `w06`):** Following the pupil-dive to black (`19:53`–`19:56`) under the soaring conlang soprano aria, the star **no longer aborts**: it multiplies into cascading cyan, emerald, and magenta prismatic stars, exploding outward into crystalline shimmer and triggering the diagonal rainbow-edged shockwave wipes (`20:03.5`–`20:06.5`) that invert the dusk sky into electric cobalt.
5. **Star #5 (`21:39.0`–`21:52.0`, `s38`, `strip_10`, `w07`):** Ignites directly from a single tear falling from unconscious Lara inside Kota's fleeing car (`21:39.0`), flashing full-screen cobalt (`21:40.5`) before manifesting physically in exterior reality as the colossal prismatic starburst radiating from the impact point where the monolith pierces Lake Biwa (`21:44.5`–`21:52.0`).

### 6.2 The 4-Stage Vertical Cetacean/Spindle Monolith Arc
1. **Stage 1 (`01:24.0`, `s05`):** Dark vertical floating spindle/cetacean silhouette hovering above the dusk dome while Lara and Luca stand together below.
2. **Stage 2 (`12:29.5`, `s21`):** Exact compositional/architectural mirror, now framing Lara **alone** with shopping bags beneath the same dark spindle.
3. **Stage 3 (`20:13.0`, `s34`):** Inside the cobalt-inverted sky above the Rt. 102 highway pedestrian bridge, the floating spindle reappears closer and materially altered — its lower extremity **split open into pale toothed jaws**.
4. **Stage 4 (`21:48.0`, `s38`):** The spindle descends vertically as a colossal copper-lit lance plunging straight into blood-crimson Lake Biwa, fusing the **Monolith motif** and the **Prismatic Starburst motif** into one unified climactic emblem.

### 6.3 Additional Recurring Material, Chromatic & Auditory Motifs
- **Aquarium Rising Bubble Macro (`s06` `01:30.2` & `15:15.0` `strip_06`):** Identical crimson-swirl rising bubble shot (`[PROD-CONV]` bank-footage reuse) terminates both the Cold Open (cutting straight into OP) and the 19-shot dark bedroom dialogue (cutting straight to Kota's DNA tablet).
- **Impasto Mermaid Portrait (`s10`, `03:43.0` & `19:40`):** Tactile, heavily textured impasto brushwork depicting a red-haired mermaid with raised arms and cyan/magenta tail — establishing striking material contrast against clean digital cel shading whenever Luca's perception of Lara is invoked.
- **White Feather -> White Rose Metamorphosis (`15:36.5` & `19:43`–`19:52`):** A single drifting white feather emerges from the `1.7s` whiteout flash (`strip_07`) alongside the sacred pipe organ; four minutes later (`strip_09`), drifting feathers and leaves swirl upward on the bridge and visibly metamorphose into white roses saturating the cobalt anomaly sky.
- **Ultramarine / Cobalt Chromatic Rhyme (`20:03`–`21:20` -> `21:40.5` -> `23:58.3` `s40`):** The episode's climactic anomaly sky color returns as the tear-flash frame and finally as the solid chromatic ground of the `1.95s` `つづく` card (`s40`), visually refusing closure.
- **OP/ED Boundary Craft:** Both paratexts are standard `~90s` templates (`[PROD-CONV]`), yet their entry/exit seams are tightly customized to E09's dramaturgy: the OP cuts abruptly off the crimson-swirl bubble (`01:32.00`) and exits into a title-less black J-cut (`03:01.97`–`03:04.18`); the ED converts the monolith impact's harmonic decay via `0.589s` digital zero directly into Hana Hope's exposed unaccompanied vocal attack (`21:53.57`), then hands off cleanly through `0.497s` digital zero into the unscored coda (`23:23.0`).

---

## 7. 1080p-Verified Diegetic Text, Props & Episode 09 Credits Ledger

### 7.1 1080p-Verified Diegetic Text & Continuity Props (`s01`–`s40` + Zooms)
Every text string below was directly read at native `1920x1080` resolution (or zoomed lossless PNG crops), explicitly correcting lower-resolution ambiguities:

| Still / Zoom | Clock (`MM:SS`) | Verified Diegetic Text / Visual Detail | Continuity / Formal Significance |
|---|---:|---|---|
| `s01`–`s03` | `00:08.5`–`00:12.0` | Karaoke scores: Lara **`60.04点`**, Mari **`93.91点`**, Luca **`52.09点`** | Rapid triple-beat score cadence (`1.50s` -> `1.25s` -> `2.63s`). |
| `s04` | `00:34.0` | Illuminated wall sign: karaoke venue styling | Grounds cold-open interior space. |
| `s09` | `03:37.5` | Phone screen: **`ルカ @LUCA_0515`**, message **`ララ明日ひま？`**, fireworks wallpaper | Establishes Luca's handle/birthday-style tag & fireworks backdrop. |
| `s11` | `04:19.5` | Energy drink can: **`ENERGYLCY`** / **`THUNDERSTRUCK`** | Visual gag prop (`毒?`) later echoed at Blume Hill (`07:40`). |
| `s12` | `06:06.0` | Chat screen (`21:14`): Luca `18:01` (`めっちゃうれしかった / ありがとう`), Lara outgoing call **`音声通話 12:49`** (`20:30` — *verified `12:49` at 1080p, not `01:49`*), Luca `21:05` (`聞くん忘れてた バス大丈夫？ / 酔わん？`), Lara `21:12` (`よわん？`) | Precision diegetic timestamping establishing growing evening intimacy before Blume Hill. |
| `s13`, `s14` | `06:21.0`, `06:32.5` | Park banner: **`滋賀農業公園 ブルーメの丘`**; shop header **`時計台の売店`** with clock hands at **`~12:42`** | Exact real-world Shiga location grounding (`c11`) & midday diegetic clock. |
| `s15` | `07:54.0` | Ohmi Railway-style bus destination **`日野駅経由 近江八幡駅南口`**; license plate **`滋賀 230 ん 39-76`** (*verified at 1080p*) | Local Shiga transit realism (`近江鉄道株式会社`, `c11`). |
| `s16` | `08:10.0` | Lara's casual home T-shirt print: **`BAUM`** | Domestic wardrobe anchor during family dinner. |
| `s17` | `08:22.0` | Sauce bottle **`こなもんソース`** (*verified at 1080p*), **`国内産 青のり`**; **two dark sauce drops visibly resting on the black hotplate power plug** | Visual micro-foreshadowing (`62s` prior) of the `09:23.9` electrical breaker blackout. |
| `s20` | `11:25.5` | Mari's room shelf: **`第1位`** boxing trophy, blue-framed photo of Mari & Lara, spines **`チャンプ 21`**, **`勝ちフラグ`**, **`チャンプ 22`** | Material cutaway completing Mari's unspoken sentence (`大事な……`). |
| `s22` | `12:33.0` | Kota's lab sequencer screen: **`00:00:18 Analyzing`** + cyan chromatogram bars | Launches clinical cyan-blue thriller visual register. |
| `s25` | `12:54.0` | Aquarium maintenance bottles: **`爆速 カルキぬき`**, **`水槽用 ミラクルスポンジ`**, **`酸素O2 タブレット`** | Grounds Mari's long-standing attentive care for fish-form Grace. |
| `s26` + `s26_zoom_cal26.png` | `12:59.0` | Mari's wall calendar: **`2026 令和 / 9月 / 26 土曜`** | Anchors exact calendar date of Act B-1 (Saturday, Sept 26, 2026). |
| `s27` | `13:23.0` | Soft-vignetted young-Mari flashback props: **`TANUTA`** mug, **`[月]刊ボクシング`** magazine | Establishes continuity of Mari's boxing passion and household history. |
| `s28` + `s28_zoom_dna.png` | `15:18.0` | Kota's tablet status bar **`22:09 9月26日(土)`** (`82%`); BLAST output: **`Sequence ID: MG051726.1`**, **`Length: 16582`**, **`Number of Matches: 1`**, **`Identities: 1534/1551 (99%)`**, **`Expect: 0.0`**, **`GebBank`** (*in-frame typo for GenBank*) | Synchronizes Kota's lab discovery to `22:09` the exact same Saturday night (`9/26`) as Mari & Lara's dark bedroom scene. |
| `s34` | `20:13.0` | Highway overpass sign: **`↑ 102 宇治 UJI 27km / 石山 ISHIYAMA 3km`**, **`50 ここから`** beneath split-jawed sky monolith | Grounds surreal cobalt catastrophe in concrete Otsu/Ishiyama geography. |
| `s35` + `s35_zoom_cal27.png` | `20:40.2` | Mari's wall calendar bathed in uncanny violet-blue glow: **`9月 27 日曜`** | Confirms exact chronological advance to **Sunday, Sept 27, 2026** for the confession & crisis. |
| `s37` | `21:09.5` | Kota's vintage blue sedan license plate: **`滋賀 305 ん・・99`** | Grounded vehicle continuity across `18:18` shock wheel-cut and `21:09` rescue. |
| `s39`, `s40` | `23:31.0`, `23:59.0` | Mari's incoming phone display (Luca call); **`つづく`** centered in crisp white on electric cobalt-blue ground | Final chromatic echo uniting catastrophe sky and cliffhanger card. |

### 7.2 1080p Zoomed-Pixel Verified Credits Ledger (`c01`–`c11`)
All kanji verified directly on zoomed lossless crops (strictly zero external lookup):
- **Series / OP Credits (`01:32`–`03:02`, `c01`–`c05`, `c02_zoom_op_theme.png`, `c09`):**
  - 原作: キネマシトラス | 監督: 小出 卓史 | シリーズ構成: 川原 杏奈 | キャラクターデザイン: 谷 紫織
  - 音楽: `yuma yamaguchi` | 音楽プロデューサー: 水鳥 智栄子 | 音楽制作: `KADOKAWA`
  - 音響監督: 山田 陽 | 音響効果: 鋤柄 務 | グラフィックデザイン: 濱 祐斗・山口 真生
  - オープニングテーマ: 「さよならララ」 いきものがかり (`EPIC Records Japan`) — 歌: 吉岡 聖恵 / 作詞・作曲: 水野 良樹 / 編曲: 亀田 誠治 / 主題歌協力: 田坂 健太・土岐 奈々
  - OPアニメーション (`c09`): 絵コンテ・演出: 小出 卓史 / 作画監督: 谷 紫織
- **Episode 09 Core Staff (`c06_zoom_ep09_staff.png`):**
  - 脚本: 川原 杏奈 | 絵コンテ・演出: 辻 彩夏 | 作画監督: 米本 えり・矢野 康平・西澤 皓人・松村 佳子 | ゲストキャラクターデザイン: 米本 えり
- **Episode 09 Cast (`c07_22m01s5_ed_cast.jpg`, `c07_zoom_cast.png`):**
  - ララ: 菱川 花菜 | 茉里: **川石 奈奈** *(verified double `奈` kanji, not `奈々`)* | グレイス: 深見 梨加 | ルカ: 村瀬 歩 | リサ: 津田 美波 | コータ: 山本 和臣 | 祥弥: 大野 智敬 | 誠: 真殿 光昭 | 江万: 住友 七絵 | レオ: 伊藤 彩沙 | ひめか: 倉丸 莉子 | ウミヘビ: 勝 杏里
- **ED Theme & ED Animation (`c08_zoom_ed_theme.png`, `c10`):**
  - エンディングテーマ: 「Hearts Glow」 `Hana Hope` — 作詞: `Hana Hope`・小西 裕子 / 作曲: `Hana Hope`・`KEI_HAYASHI` / 編曲: `David Baron` (`Sony Music Labels`)
  - EDアニメーション (`c10`): 絵コンテ・演出: もああん / 作画監督: 谷 紫織・もああん / 背景・コンセプトアート: `MON` / 撮影: `T2 studio`
- **Production Cooperation (`c11_zoom_cooperation.png`):**
  - 滋賀ロケーションオフィス / 平和堂 / チーズケーキの店 アンデケン / 株式会社チェリオジャパン / 滋賀県立琵琶湖博物館 / パン工房バオバブの木・バオバブスタンド / びわ湖バレイ / 滋賀農業公園ブルーメの丘 / 近江鉄道株式会社 / 小海 祈

---

## 8. Four-Tier Epistemic Separation Matrix

To uphold strict methodological rigor, every major formal observation in this audit is partitioned below into **(1) Observable Formal Construction**, **(2) Production Convention (`[PROD-CONV]`)**, **(3) Interpretive Function**, and **(4) Refused Speculative Intent**:

| Formal Phenomenon | 1. Observable Formal Construction | 2. Production Convention (`[PROD-CONV]`) | 3. Interpretive Function | 4. Refused Speculative Intent |
|---|---|---|---|---|
| **Missing Title Card & Missing Eyecatch (`03:02`, `12:53`)** | Zero title typography after OP (`2.210s` black + Grace J-cut `03:02.79`); zero eyecatch card at Act A/B (`1.000s` exact digital-zero audio drop `772.570`–`773.570s` across hard visual cut `12:53.02`). | `[PROD-CONV]` Retaining a `1.000s` digital-zero splice at `~12:53` reflects standard Japanese TV broadcast commercial-break master formatting even when eyecatch artwork is omitted. | Compresses paratextual interruption so dread flows seamlessly from OP directly into Grace's skepticism and from Lisa's threat (`12:50`) straight into Mari's domestic care (`12:53`). | *Refused:* Do not claim whether omission stemmed from storyboard preference, runtime pressure (accommodating the `37.25s` coda), or committee scheduling without production records. |
| **Rising Crimson-Swirl Bubble Reprise (`01:30.2` & `15:15.0`)** | Frame-identical macro rising aquarium bubble with crimson swirl (`s06` & `strip_06` #19) placed right before OP (`01:32.0`) and right before Kota's BLAST DNA tablet (`15:16.5`). | `[PROD-CONV]` Direct bank-footage / clip reuse across two transition slots within the same episode. | Operates as a visual punctuation chime linking Lara's aquatic origin/Grace's tank to the two major structural turning points (entering OP; entering Kota's forensic revelation). | *Refused:* Do not assert that identical pixel reuse proves an exclusively symbolic rather than schedule-economical choice; both operate simultaneously. |
| **Held Frames & Still Cutaways (`s20`, `s24`, `s35`, `13:49`–`15:14`)** | Static shelf cutaway (`s20`), held surveillance collage pan (`s24`, `s29`), slow-paced dark bedroom cuts (`19` shots / `86.8s`, minimal character animation), static calendar close-ups (`s26`, `s35`). | `[PROD-CONV]` Standard TV anime limited animation and held-cel/pan economy allocating full fluid key animation budget to the `19:42`–`21:48` metamorphosis and chase climax. | Slows perceived time, intensifies nocturnal stillness, and allows dense diegetic props (trophies, photos, dates `9/26` -> `9/27`, BLAST metrics) to register legibly without dialogue bloat. | *Refused:* Do not interpret every held frame or minimal-motion shot as avant-garde minimalism independent of TV episode animation budgeting. |
| **BLAST Screen Typo `GebBank` (`15:18.0`, `s28`)** | Exact pixel text `GebBank` alongside authentic bioinformatics formatting (`MG051726.1`, `1534/1551 (99%)`, `Expect: 0.0`). | `[PROD-CONV]` Routine anime English-UI prop typography slip (likely accidental substitution for `GenBank`, or intentional light trademark/database obfuscation). | Grounds Kota's investigation in realistic forensic-genetics aesthetics regardless of the single-letter typo. | *Refused:* Do not fabricate an in-universe lore meaning for `GebBank` or speculate on a specific graphic designer's error. |
| **Transdiegetic Cathedral Pipe Organ (`15:37.1`–`17:11.0`, `w03`)** | Enters out of `2.421s` whiteout digital zero over drifting feather (`15:37.1`), underscores Lara's walk & Star #1 (`16:34.8`), then coincides with interior chapel visuals of Yoshiya & Ema (`16:44`–`17:06`, `オルガン……続けとったらよかってん`). | Standard audiovisual sound-bridge technique (`L-cut` / pre-lap of diegetic space music across exterior travel shots). | Blurs sacred/fateful nondiegetic scoring with ordinary parish life, framing Lara's walk to confession as simultaneously liturgical and domestic. | *Refused:* Do not presume personal religious allegory intended by the director (`辻 彩夏`) or composer (`yuma yamaguchi`) beyond the observable acoustic-spatial hinge. |
| **Unscored Bridge (`17:12`–`19:41`) -> Conlang Aria (`19:42.9`–`21:52.0`)** | `149s` of zero musical score (`-41.02 dBFS` wind/foley + identical bell chimes on Stars #2/#3) -> `1.782s` exact digital zero -> `129s` soaring soprano conlang aria peaking at `0.00 dBFS` across chromatic sky inversion and monolith impact. | Dynamic contrast architecture common in climactic TV anime episodes (strategic silence preceding insert/orchestral peak). | Maximizes visceral shock by withholding musical warmth during the failed human intimacy and unleashing maximal acoustic/chromatic saturation only when human language breaks down (`本当の愛って……なに……？`). | *Refused:* Do not claim knowledge of the conlang lyric language's external etymology or authorial script intent beyond its audible non-Japanese phonetic texture and exact sync with visual rupture. |
| **Chromatic Ultramarine `つづく` Card (`23:58.3`–`24:00.25`, `s40`)** | `1.95s` solid electric cobalt-blue frame with centered white `つづく`, replacing neutral black/white card; matches anomaly sky (`20:03`–`21:20`) and Star #5 tear flash (`21:40.5`). | Episode-specific graphic customization of standard serialized anime cliffhanger end card (`[PROD-CONV]` slot). | Extends the episode's chromatic catastrophe visually past the final cut, signaling that the anomaly's consequences remain unresolved into E10. | *Refused:* Do not speculate on later-episode palette continuity (strictly outside E09 blind scope). |
