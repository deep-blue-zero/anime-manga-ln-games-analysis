---
artifact_id: SYL_AV_E12_SPEC_C_FORM
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

---
document_id: SYL_AV_E12_SPEC_C_FORM
series: Sayonara Lara (さよならララ)
episode: E12 — 第12話「さよならララ」
role: Independent Blind Specialist C (Audiovisual Form & Directorial Construction)
freeze_state: FROZEN
blind_order_achieved: true
audit_date: 2026-12-15
primary_video_source: [external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 12 (1080p) [47938DD3].mkv
primary_audio_source: [external-primary-source-root]\03_ai_analysis\audio\ep12.complete-audio.flac
chronological_watch_segments:
  - [external-av-audit-workspace]\01_Working_Media\E12\E12_seg1_00m00s_06m10s.mp4
  - [external-av-audit-workspace]\01_Working_Media\E12\E12_seg2_06m00s_12m10s.mp4
  - [external-av-audit-workspace]\01_Working_Media\E12\E12_seg3_12m00s_18m10s.mp4
  - [external-av-audit-workspace]\01_Working_Media\E12\E12_seg4_18m00s_24m01s.mp4
derived_assets_dir: [external-av-audit-workspace]\01_Working_Media\E12\spec_c\
bundle_audit_sources:
  - [external-primary-source-root]\03_ai_analysis\SL_ep12_screenshots\manifest.csv
  - [external-primary-source-root]\03_ai_analysis\SL_ep12_screenshots\manifest_visual_dedupe_removed.csv
  - [external-primary-source-root]\03_ai_analysis\SL_ep12_screenshots\scene_index.csv
---

# *Sayonara Lara* (さよならララ) — Episode 12 Audiovisual Form & Directorial Construction Audit (Specialist C)

## 0. Verification Protocol, Source Provenance & Epistemic Boundaries

1. **Strict Blind Isolation (`blind_order_achieved: true`)**: All observations in this report derive exclusively from primary E12 video/audio (`E12_seg1`–`E12_seg4` watched and listened to chronologically *before* any telemetry or CSV access), GPU-decoded 1080p stills and multi-fps contact strips extracted from `[SubsPlease] Sayonara Lara - 12 (1080p) [47938DD3].mkv` (`-hwaccel cuda`), sample-exact PCM analysis and 13 lossless FLAC verification slices (`s01`–`s13`) decoded from `ep12.complete-audio.flac` (CPU FLAC decode), and post-watch blind-spot comparison against `manifest.csv`, `manifest_visual_dedupe_removed.csv`, and `scene_index.csv` (located on disk at `03_ai_analysis\SL_ep12_screenshots\`). Zero reads were made of `02_Episode_Audits/`, `03_Provisional_Ledgers/`, `diag|spec_a|spec_b|reviewer/`, E01–E11 files, `dialogue_index.csv`, English subtitles, canonical repository files, or web sources.
2. **Primary Stream Calibration (`ffprobe_mkv.json` & `ffprobe_flac.json`)**:
   - **Video**: `1920x1080` progressive H.264 High@L4.0, `yuv420p` (`bt709` / TV range), `24000/1001 fps` (`23.976 fps`), `34,527` frames, container duration `1440.125000 s` (`24:00.125`), video stream `1440.065 s`, `7.99 Mbps`.
   - **Lossless Audio (`ep12.complete-audio.flac`)**: `16-bit s16` stereo FLAC, `44100 Hz`, `63,509,504` samples (`1440.124807 s`), overall RMS `-27.81 dBFS`, peak `-0.0 dBFS` (`1` clipped channel-sample across the entire episode).
   - **Clock Calibration**: All timestamps use calibrated episode clock `MM:SS` / `MM:SS.ss` (`00:00.00` = `0.000 s`).
3. **Sampling & Attribution Discipline**: Chronological MP4 viewing was constrained to 1 fps visual sampling; every sub-second cut, flash, morph, prop inscription, credit card, and dark-frame candidate was re-verified on 13 GPU multi-fps contact strips (`1`–`8 fps`, `spec_c\strips\strip_01`–`strip_13`), 35 full-resolution 1080p stills/crops (`spec_c\props_1080p\`), and 110 credit-extraction frames (`spec_c\op_credits_1080p\`, `ed_credits_1080p\`). Under blind epistemic constraints, external track titles (e.g., uncredited song names) and uncredited performers/composers are **never** supplied from outside knowledge.

---

## 1. Macro-Architecture & Paratextual Audit

### 1.1 Complete Dissolution of Broadcast Paratexts
Episode 12 systematically eliminates every standard television anime paratextual wrapper and absorbs structural demarcation directly into narrative image, sound, and integrated credits:

| Standard Broadcast Paratext | E12 Status | Verified Formal Construction & Anchors |
| :--- | :--- | :--- |
| **Standard Opening Sequence (OP)** | **OMITTED / SUBSTITUTED** | Replaced at `04:32–05:59` (`87.7 s`) by an **in-narrative Special Opening**: Lara floats upward underwater as a white rose blooms (`04:32–04:58`), drifts limply under the overlaid main series title (`04:59–05:11`), and loses the narcissus from her braid (`05:10–05:12`) before cutting to an eerie pink-sky Otsu/Lake Biwa/monolith montage (`05:13–05:59`). Eleven clean sans-serif white OP staff cards (`op_credits_1080p`) overlay the narrative footage over an original non-lexical vocal-and-piano hymn (`Cue 2`). |
| **Episode Title Card (第12話)** | **OMITTED** | Zero `第12話` or episode-subtitle card appears anywhere in the 24-minute runtime. Only the main series title logo **`さよならララ / Goodbye, Lara`** appears at `04:59–05:11` (visually verified on `op_credits_1080p`, centered over drifting underwater Lara). |
| **Commercial Eyecatch (CM A/B)** | **OMITTED / SUBSTITUTED** | No branded eyecatch card or jingle exists. Act boundaries are instead marked by **two matching 8-pointed chromatic star transitions** (`01:47.67–01:48.83` on ultramarine blue; `18:09.75–18:11.25` emerging from a rising iridescent pearl onto pure black) accompanied by identical crystalline chimes, plus a central **5.130 s abyssal blackout** (`14:02.01–14:07.14`) when the whale maw closes over Lara. |
| **Standard Ending Sequence (ED)** | **OMITTED / INTEGRATED** | Replaced at `18:36–21:02` (`146 s`) by **19 integrated white credit cards** laid directly over the spring epilogue (`半年後`) farewells (Risa at sakura bench, Ruka on Omi-Ohashi overpass, empty-house pillow shots, and street goodbye). Crucially, credits begin **10.6 seconds before** the epilogue piano cue enters (`18:46.8`). |
| **OP/ED/Insert Song Credits** | **ABSENT** | Zero theme-song title, vocalist, lyricist, or arranger credit cards appear in either OP (`04:46–05:54`) or ED (`18:36–21:02`). All music is credited solely under `音楽: yuma yamaguchi / 音楽プロデューサー: 水鳥智栄子 / 音楽制作: KADOKAWA` (`op_credits_1080p`). |
| **Next-Episode Preview / End Card** | **OMITTED** | After the 2m 46s unscored JR Seta Station coda, Mari's final sunlit close-up (`23:51.31–23:57.9`) hard-cuts at `23:58.06` to **1.96 s of pure black** (`23:58.06–24:00.02`, `strip_13`) with zero end-card illustration, zero "FIN/終" caption, and zero music—only a 1.55 s L-cut of faint outdoor spring wind fading into tail silence (`23:59.610–24:00.125`). |

### 1.2 Thirteen-Section Macro-Structural Timeline

| Sec | Calibrated Clock | Dur | Formal Unit & Key Visual/Auditory Events | Scoring Regime |
| :--- | :--- | :--- | :--- | :--- |
| **S1** | `00:00.00–01:47.67` | `107.7 s` | **Cold Open & Palace Collapse**: White flash -> King Rowan's spear slash (`00:01–00:06`, `strip_01`); overexposed pale memory montage (`00:07–00:27`); dagger drop & **solid cobalt-blue frame #1** (`00:33.16–00:34.91`, `strip_02`); Lara's legs revert to mermaid tail (`00:40–00:49`); stone face cracks open -> `1.25 s` blackout + `1001.1 ms` digital-zero silence (`00:54.80–00:56.60`, `strip_03`); palace floods (`01:05–01:28`); Mari runs out of forest stone tunnel (`01:36–01:47`). | `Cue 1` (`00:00.8–00:28.0`, M2/M3) -> **Unscored** (`00:28.0–01:47.7`) |
| **—** | `01:47.67–01:48.83` | `1.17 s` | **8-Pointed Chromatic Star Transition #1** (`strip_04`, 6 fps): Prismatic star expands on saturated ultramarine blue with crystalline chime/gong. | Sound-signature chime |
| **S2** | `01:48.83–02:27.00` | `38.2 s` | **Lake Biwa Pink-Sky Anomaly**: Pink sky over Otsu revealed retrospectively as live TV news frame (`01:53`, `大津市で異常現象`); Makoto & Ema indoors (`01:54–02:02`); Shoya & Ruka at waterfront (`02:03–02:13`); Risa cradling dissolving Kota, framed through dark tree trunks (**surveillance frame #1**, `02:15–02:26`). | **Unscored** |
| **S3** | `02:27.00–04:31.80` | `124.8 s` | **Clam Necropolis & Ghostly Sisters' Chorus**: Submerged marble ruins & giant clam (`02:27–03:07`); **cobalt whale-jaw flash** (`03:08.19–03:09.31`, `strip_05`); Rowan unconscious (`03:11–03:20`); disembodied voices of Lara's mermaid sisters (`03:21–04:02`); crimson mermaid-army dissolve (`04:03–04:07`); floating dagger morphs into cobalt whale (`04:14–04:17`, `strip_06`); **2-frame crimson sisters horror flash** (`04:19.5`, `prop_04m19.5s_sisters_flash.jpg`) -> `4.171 s` blackout (`04:19.84–04:24.01`); underwater palace implosion (`04:24–04:31`). | **Unscored** (reverb vocal chorus + underwater rumble, `s02`) |
| **S4** | `04:31.80–05:59.50` | `87.7 s` | **Special In-Narrative Opening & Title Sequence**: Lara ascends underwater -> white rose blooms -> **`さよならララ / Goodbye, Lara`** overlaid (`04:59–05:11`) -> narcissus slips from braid (`05:10–05:12`) -> pink-sky Otsu cityscape, Lake Biwa & whale-blade monolith montage with 11 OP credit cards (`04:46–05:54`) -> white petal lands on Mari's loafer (`05:59`). | `Cue 2` (`04:31.8–05:59.5`, M3 vocal+piano hymn, `s03`) |
| **S5** | `05:59.50–08:49.00` | `169.5 s` | **Extended Unscored Lakeshore Confrontation**: Mari confronts Risa beside Kota under pink sky; `14.51 s` wide take with helicopter crossing (`06:13–06:28`); moonlight flashback insert (`06:31–06:32`); Mari walks into shallow water, aligns axially with distant black monolith (`08:19–08:22`); dark tree-trunk **surveillance frame #2 & #3** (`08:23–08:28`). | **Unscored** (`2m 53s` pure waves, wind, gravel, heli) |
| **S6** | `08:49.00–09:51.50` | `62.5 s` | **Coral/Shell Realm Entry & Phone Call**: Misty coral tip (`08:49`); rescue truck `広域消防局` (`08:55–08:58`); Shoya phones Mari as Oki Island (`沖島`) sits on the horizon (`08:59–09:30`); Mari steps onto shell-carpeted shore (`09:35–09:51`). | `Cue 3` (`08:52.8–09:51.5`, M1/M2 piano+guitar/strings, `s04`) |
| **S7** | `09:51.50–12:19.50` | `148.0 s` | **Shell Realm Reunion & Blade Confrontation**: Unscored exchange (`09:52–10:18`); boxing trophy & photo insert (`10:05–10:07`, `crop_trophy_plaque.jpg`); **`1001.4 ms` digital-zero non-blackout caesura** (`10:17.58–10:18.58`) bridging Lara CU to shadow-drenched Mari; floating hilt detaches above monolith (`10:39–10:42`); whale-blade shrinks to hand scale (`10:55`), toothed cobalt jaw opens (`11:04–11:08`); cruciform cross-shadow on shells (`11:09–11:10`); Mari's crunchy loafer march (`11:11–11:41`); lyrical musical pivot (`11:41.5`) & cracked stone tablet insert (`12:07–12:08`); Mari's tearful smile (`12:13–12:19`) as music drops out. | **Unscored** (`09:52–10:18.6`) -> `Cue 4` (`10:18.6–12:19.5`, M3 pulse/ostinato -> lyrical pivot, `s05`) |
| **S8** | `12:19.50–14:02.01` | `102.5 s` | **Autonomous Strike, Daylight Rupture, Void Star & Plunge**: Whale-blade autonomously pierces Mari's chest (`12:20.0–12:22.8`, `strip_07`, front/back cloth tear, zero gore), rips necklace cord, clamps and crushes her **silver cross/4-pointed star charm** into golden eruption (`12:26.5–12:29.0`) while Lara grips empty broken hilt (`12:26`); blood-tipped blade falls on shells (`12:36–12:38`); zenithal supine Mari (`12:41–12:45`); **sky ruptures from surreal pink to harsh midday blue** (`12:46`); full-frame trophy/certificate photo flash (`13:02`, `crop_certificate.jpg`); dark void with Lara cupping blazing 8-pointed light (`13:09–13:46`); **solid cobalt-blue frame #2** (`13:36.11–13:38.99`, `strip_08`); Grace dark-lipped smile flash (`13:43.3–13:43.8`); Lara shatters dagger tip on shells (`13:47–13:49`), cobalt-core steel morphs into giant whale maw (`13:51–13:59`, `strip_09`), Lara plunges headlong in (`13:59–14:01`). | **Unscored** + Liminal Void Harmonic Drone (`13:08.0–13:46.8`, sound-design/M2, `s06`) |
| **S9** | `14:02.01–15:20.00` | `78.0 s` | **Whale Interior — Blackout, Blue Thorns & Despair**: `5.130 s` total blackout (`14:02.01–14:07.14`); rapid memory flashes (`14:07.0` indoors / `14:07.2–07.4` sunset Mari / `14:07.5` balcony); low-luma cobalt-blue thorns erupt showering **stylized crimson rose petals** (`14:21–14:33`, `strip_10`); segmented despair blackouts (`14:33–15:06`); **longest digital-zero silence** (`15:06.652–15:08.483`, `1831.3 ms`) over Mari's cyan-white smiling flash (`15:07–15:08`); rim-lit eye opens (`15:10–15:12`). | **Unscored** (sparse crackle, thorns, wind, raw voice) |
| **S10** | `15:20.00–17:34.50` | `134.5 s` | **Sakuga Metamorphosis & Prismatic Meteor Shower**: Defiant monologue over sparse vocal chant (`15:20–15:56`, `s07`); **sub-second dual-memory rhyme** (`15:51.0` empty night lobby / `15:51.67` empty balcony -> `15:57.67` populated lobby / `15:58.2` golden sunset lakeshore / `15:58.33` populated lit balcony, `strip_11`); thorns ignite magenta/crimson (`16:00–16:07`); mermaid scales violently shatter as bare human legs erupt (`16:12–16:25`) with prismatic 8-pointed star flashes; Lara catches Mari mid-air (`16:28–16:29`) -> chromatic sky burst (`16:31–16:35`) -> spinning aerial sakuga amidst cyan-green-pink meteors (`16:36–16:53`, Mari wakes `16:43–16:44`) -> Shiga witness montage (Risa/Kota `16:55`, Biwa egrets `17:00`, `アンデケン` bakery `17:03`, window girl `17:05`, Ema in yellow car mirror `17:08`, Shoya & Ruka pergola `17:19`) -> Lake Biwa splash (`17:29`). | `Cue 5a` (`15:20.0–17:34.5`, M3 OP-motif vocal chant -> full symphonic/choral anthem, `s07` & `s12`) |
| **S11** | `17:34.50–18:14.43` | `39.9 s` | **Lake Biwa Floating Postlude & Act-Break Star #2**: Mari & Lara float on their backs beside white roses (`17:34–18:00`); Lara's bare human feet underwater (`18:01–18:02`); serene teal clam necropolis (`18:03–18:09`) where rising iridescent pearl morphs directly at `18:09.75` (`strip_12`, 4 fps) into **8-Pointed Chromatic Star #2** on black (`18:09.75–18:11.25`), contracting into `~2.9 s` blackout (`18:11.5–18:14.4`). | `Cue 5b` (`17:34.5–17:58.5`, M2 piano/strings postlude) -> Unscored underwater -> Star Chime #2 (`18:09.7`, `s08`) |
| **S12** | `18:14.43–21:14.00` | `179.6 s` | **Epilogue (`半年後`) & Integrated ED Credits**: News voiceover over clear blue Otsu/Biwa (`18:14–18:27`, visual rhyme with `05:34` pink cityscape); **4x Daisy-Walk chapter dividers** (`18:28`, `19:49`, `20:45`, `21:10–21:14`); 19 integrated white ED credit cards (`18:36–21:02`); **Farewell #1** Risa at sakura bench (`21.27 s` symmetrical wide with convex mirrors `18:47–19:08`; returns gold-sapphire royal ring `19:24–19:40`); **Farewell #2** Ruka on `近江大橋` pedestrian overpass (`19:51–20:44`; cutaway to finished fiery impasto painting of upright bare-legged Lara `20:42–20:44`); **Farewell #3** Ozu-style empty house pillow shots (balcony Shigaraki tanuki `20:48`, genkan shoes `20:51`, sunlit room calendar `28` `20:54`, dry-shell glass fishbowl `20:59–21:02`) + street send-off by Shoya, Makoto, Ema (`21:03–21:09`). | **Unscored** (`18:14–18:46.8`, incl. first 10.6 s of ED credits!) -> `Cue 6` (`18:46.8–21:14.0`, M1/M2 piano+strings ballad, `s09` & `s10`) |
| **S13** | `21:14.00–24:00.12` | `166.1 s` | **Extended Unscored Finale Coda at JR Seta Station (`瀬田駅`)**: Station plaza (`21:16`) -> platform LED board `10:50 神戸・加古川` & analog clock `~10:43` (`21:20`); Lara's royal ring (`21:32.5`) & moving-company chat (`10:44`, `21:35`); **`28.65 s` static plan-séquence** under `瀬田` sign (`21:38.05–22:06.70`); Mari confesses `"Watashi, sabishii wa"` beside `SOS 非常ボタン` (`22:11–22:32`) underscored solely by **diegetic JR West approach chime** (`22:02.6–22:25.5`, `s11`); Lara stumbles boarding `普通 加古川` with **violent jagged hand-drawn pain lines** around sneaker (`22:41.2`, `prop_22m41.2s.jpg`); radiant frontal smile (`23:04–23:09`); train departs (`23:10–23:37`) as Mari sprints sakuga down platform -> Lara behind `ドアにご注意` glass blooms to **white-out** (`23:36.67`, `strip_13`) -> `13.76 s` wet platform wide (`1 △`, `23:37.54–23:51.31`) -> `6.7 s` sunlit Mari smile CU (`23:51.31–23:57.9`) -> hard cut to pure black (`23:58.06–24:00.02`). | **100% Unscored** (`2m 46.1s` pure station realism + diegetic JR West PA & approach chime, `s11` & `s13`) |

---

## 2. Cinematography, Spatial Blocking, Color/Lighting, Animation Density, Editing Rhythm & `blackdetect` Audit

### 2.1 Color & Lighting Regimes
Episode 12 operates across **seven sharply bounded chromatic/luminance regimes** rather than a uniform naturalistic palette:
1. **Overexposed Bleached Memory White (`00:00–00:27`, `15:07–15:08`, `23:36.67`)**: High-key bloomed white-outs bracket trauma, memory flashes, and transcendence—opening the episode on Rowan's spear flash (`00:00`), isolating Mari's cyan-white smiling apparition inside total silence (`15:07`), and dissolving Lara's final wave behind the departing JR West window (`23:36.67`).
2. **Saturated Cobalt-Blue Shock Frames (`00:33.16–00:34.91`, `03:08.19–03:09.31`, `13:36.11–13:38.99`)**: Full-frame monochromatic cobalt/ultramarine interruptions (`strip_02`, `strip_05`, `strip_08`) act as chromatic jump-cuts tied to the whale/dagger curse. Because Rec.709 luminance weights blue at only `0.0722`, automated `blackdetect` misclassifies all three as blackouts (see §2.5).
3. **Surreal Rose-Pink Lake Biwa Anomaly (`01:49–02:26`, `05:13–08:48`, `09:52–12:45`)**: Sky, water reflections, and mist shift to unnatural coral-magenta-pink across the entire middle act, establishing the anomaly's atmospheric reach before an **abrupt, non-gradual cut to harsh clear midday blue at `12:46`** immediately after the blade crushes Mari's pendant—turning daylight itself into shock realism.
4. **Murky Abyssal Teal & Crimson Horror (`02:27–04:31`)**: Desaturated cyan-teal underwater haze punctuated by crimson silhouettes (`04:03–04:07` dissolving mermaid army; `04:19.5` 2-frame crimson-eyed sisters flash).
5. **Near-Black Indigo Whale Interior (`14:02–16:00`)**: Ultra-low-luma indigo-blue darkness pierced only by cobalt thorns, a centered golden pinpoint (`14:11–14:12`), rim-lit cyan contours (`15:10–15:12`), and stylized **crimson rose petals** (`14:21–14:33`) that displace graphic blood into floral iconography.
6. **Prismatic Ignition & Chromatic Sky Burst (`16:00–17:30`)**: Blue thorns ignite into hot magenta/crimson (`16:00–16:07`), followed by rainbow-edged 8-pointed star flashes (`16:11–16:24`) and cyan-emerald-pink meteor ribbons streaking across clearing Lake Biwa skies (`16:31–17:29`).
7. **Restored Spring Naturalism (`17:34–23:58`)**: High-clarity spring daylight—pale sakura pink, cerulean Biwa water, vivid yellow-green overpass railings, warm wood interiors, and neutral concrete-grey JR Seta platform tones—visually rhymes the restored Otsu skyline (`18:14–18:27`) directly against the pink-sky OP cityscape (`05:34`).

### 2.2 Framing, Spatial Blocking, Camera Movement & Focalization
- **Dark Tree-Trunk Surveillance Framing (3x Recurrence)**: At `02:15–02:26` (Risa cradling Kota) and twice at `08:23–08:28` (Risa watching Mari wade toward the monolith), the camera pulls behind thick dark vertical tree trunks in foreground silhouette, compressing the characters into narrow vertical apertures and shifting focalization from intimate empathy to detached, trapped external observation.
- **Axial Alignment & Shadow Symbolism**: At `08:19–08:22`, Mari wading into Lake Biwa aligns dead-center along the vertical axis of the distant black monolith, foreshadowing her collision with the whale-blade. At `11:09–11:10` (verified in `props_1080p`), the hovering whale-blade casts an unmistakable **cruciform shadow** onto the white shell floor directly ahead of Lara, prefiguring the blade's subsequent seizure of Mari's cross/4-pointed-star pendant (`12:26.5–12:29.0`).
- **Zenithal Detachment vs. Low-Angle Threat**: After the autonomous strike, the camera cuts to a high **zenithal (top-down) overhead shot** of Mari supine amid white shells (`12:41–12:45`), flattening her body against an undifferentiated shell plane; conversely, the whale-blade and monolith tower in repeated steep low-angle tilts (`10:29.80–10:42.81`, `13.01 s`).
- **Locked Symmetrical Long Takes & Ozu-Style Pillow Shots (Epilogue/Coda)**:
  - `18:47.09–19:08.36` (`21.27 s`): Locked symmetrical wide shot of Lara and Risa seated beneath twin lakeside pavilions and cherry blossoms, with **two circular convex traffic mirrors** (`注意`) mounted center-right doubling the empty road behind them (`ed_009.jpg`).
  - `20:48–21:02`: Four quiet architectural pillow shots of Mari's/the family house devoid of human figures—balcony with Shigaraki tanuki figurine (`20:48`), neatly aligned genkan shoes (`20:51`), sunlit empty bedroom with planet mobile and calendar `28` (`20:54`), and desk with a glass fishbowl now holding dry seashells instead of water (`20:59–21:02`).
  - `21:38.05–22:06.70` (`28.65 s`): The episode's longest genuine single take—a locked lateral two-shot on JR Seta Station Platform 1 beneath the `瀬田 / せた Seta` signboard (`みなみくさつ` ← / → `いしやま`), allowing awkward silence, posture shifts, and the approaching PA announcement to unfold in real time without reverse-shot punctuation.
- **Subjective POV & Graphic Pain Materialization**: Subjective visual bursts occur in the sub-second memory flashes inside the whale (`14:07.0–14:07.5`; `15:51.0–15:51.67` vs. `15:57.67–15:58.33`). Most strikingly, at `22:41.2` (`prop_22m41.2s.jpg`), as Lara steps across the train door threshold, the naturalistic realism is momentarily punctured by **violent, spiky/jagged hand-drawn black-and-white graphic pain lines** radiating directly around her sneaker—materializing invisible somatic pain directly onto the frame without dialogue explanation.

### 2.3 Animation Density: `Sakuga` Peaks vs. `[PROD-CONV]` Limited Animation
- **Verified `Sakuga` Peaks (High Frame-Density / Expressive Linework)**:
  1. `10:15–10:17`: High-detail fluid hair-and-expression close-up of Lara right before the `1001.4 ms` digital-zero silence.
  2. `12:20.0–12:29.0` (`strip_07`): Dynamic blade impact tearing Mari's uniform front and back, snapping necklace cord, toothed jaw clamping/crushing her pendant in a high-contrast golden burst.
  3. `13:47–14:01` (`strip_09`): Elastic morphing of shattered cobalt-core steel into a vast skeletal whale maw and Lara's full-body dive into darkness.
  4. `15:56–16:53` (`strip_11`): Episode centerpiece—expressive heavy-line metamorphosis as blue thorns ignite magenta, mermaid scales violently peel and shatter off Lara's lower body to reveal bare human legs and feet (`16:12–16:25`), seamless aerial catch of Mari (`16:28–16:29`), and 3D-camera-like rotational spinning aerial sakuga amidst prismatic meteors (`16:36–16:53`).
  5. `23:19–23:37` (`strip_13`): Expressive full-body tracking sakuga of Mari sprinting along Seta Station platform alongside the accelerating JR West train, hair and clothing whipping against parallax pillars.
- **Production Conventions (`[PROD-CONV]` Limited Animation & Resource Allocation)**:
  - Held cels with localized mouth flaps dominate the extended lakeshore dialogue (`06:00–08:48`), Risa sakura bench conversation (`18:36–19:48`), and Omi-Ohashi overpass exchange (`19:51–20:41`).
  - Panning background plates with minimal foreground animation cover the pink-sky Otsu montage (`05:13–05:58`) and Shiga meteor-witness cuts (`16:55–17:20`).
  - Locked wide compositions (`18:47`, `21:38`, `23:37`) simultaneously serve contemplative pacing and reduce per-frame character-acting draw load; in-between (`動画`) and color-finish (`仕上`) credits (`ed_009`–`ed_021`) confirm multi-studio outsourcing (Kinema citrus, きふとアニメーション, BAKKEN RECORD, コミックス・ウェーブ・フィルム, アニタス神戸, Wish, Rakun Digital Studio, 上海樊特姆動画, 上海弘凰藝術).

### 2.4 Editing Rhythm (`scdet` Cut Census, Sectional ASL & Rec.709 Blue-Luma Caveat)
GPU-decoded `scdet` (`t=10.0`, `scdet_blackdetect_raw.txt`) registers **`449` cuts (`450` shots; episode-wide raw ASL `3.20 s`)**, **`301` cuts at `t>=15.0` (ASL `4.77 s`)**, and **`220` cuts at `t>=20.0` (ASL `6.52 s`)**.

| Section | Clock (`Dur`) | Cuts (`t>=10`) | ASL (`t>=10`) | Cuts (`t>=15`) | ASL (`t>=15`) | Rhythmic Profile |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **S1** Cold Open & Palace Collapse | `00:00–01:48` (`108.0 s`) | `66` | **`1.61 s`** | `31` | `3.38 s` | Fastest montage pacing (spear flash + memory cascade) |
| **S2** Biwa Pink-Sky Anomaly | `01:48–02:27` (`39.0 s`) | `10` | `3.55 s` | `8` | `4.33 s` | Measured observational cutaways |
| **S3** Clam Necropolis & Sisters | `02:27–04:32` (`125.0 s`) | `28` | `4.31 s` | `18` | `6.58 s` | Slow underwater drift; sub-second horror spikes (`03:08`, `04:19.5`) |
| **S4** Special In-Narrative OP | `04:32–06:00` (`88.0 s`) | `28` | `3.03 s` | `15` | `5.50 s` | Dissolve-heavy montage (softened `t>=15` count) |
| **S5** Unscored Lakeshore Confrontation | `06:00–08:49` (`169.0 s`) | `38` | `4.33 s` | `36` | `4.57 s` | Deliberate shot/reverse-shot + `14.51 s` wide anchor |
| **S6** Coral Transition & Phone Call | `08:49–09:52` (`63.0 s`) | `15` | `3.94 s` | `13` | `4.50 s` | Steady transit rhythm |
| **S7** Shell Realm Reunion & Blade Climax | `09:52–12:20` (`148.0 s`) | `56` | **`2.60 s`** | `36` | `4.00 s` | Accelerating confrontation & marching rhythm |
| **S8** Strike, Void & Whale Plunge | `12:20–14:02` (`102.0 s`) | `42` | **`2.37 s`** | `31` | `3.19 s` | Sharp impact cuts (`strip_07`–`strip_09`) |
| **S9** Whale Interior *(Low-Luma Caveat)* | `14:02–15:20` (`78.0 s`) | `6`* | `11.14 s`* | `5`* | `13.00 s`* | **\*UNDER-DETECTED by `scdet`** (Rec.709 blue-luma floor; see below) |
| **S10** Sakuga Metamorphosis & Meteors | `15:20–17:34` (`134.0 s`) | `67` | **`1.97 s`** | `34` | `3.83 s` | Climax kinetic surge + sub-second memory cluster (`15:51`, `15:58`) |
| **S11** Lake Biwa Postlude & Star #2 | `17:34–18:14` (`40.0 s`) | `5` | **`6.67 s`** | `4` | `8.00 s` | Decompressed floating holds (`11.51 s`, `10.51 s`) |
| **S12** Epilogue & Integrated ED | `18:14–21:14` (`180.0 s`) | `36` | **`4.86 s`** | `36` | `4.86 s` | Clean hard cuts (`c10 == c15`), `21.27 s` sakura hold |
| **S13** Unscored JR Seta Station Coda | `21:14–24:00` (`166.1 s`) | `52` | `3.13 s` | `34` | `4.75 s` | Bimodal: `28.65 s` & `13.76 s` holds vs. rapid sprint sakuga (`23:19–23:37`) |

> **Methodological Caveat (Rec.709 Blue-Luma Under-Detection)**: The two longest raw `scdet` intervals—`59.06 s` (`14:07.72–15:06.78`) and `41.71 s` (`15:09.41–15:51.12`)—are **NOT** single long takes. Visual inspection on `strip_10` and `strip_11` confirms multiple cuts between pure blackouts, low-luma cobalt thorns, crimson petals, and dark rim-lit close-ups whose luma difference falls below `scdet`'s `t=10.0` threshold because Rec.709 luma weights pure blue at only `7.22%`.

**Top Genuine Long Takes (Verified Visually, Excluding Low-Luma Under-Detection)**:
1. **`28.65 s`** (`21:38.05–22:06.70`): Locked lateral two-shot under JR Seta Station `瀬田` signboard (finale plan-séquence).
2. **`21.27 s`** (`18:47.09–19:08.36`): Locked symmetrical wide shot of Lara & Risa on sakura bench with convex traffic mirrors.
3. **`14.51 s`** (`06:13.42–06:27.93`): Unscored lakeshore confrontation wide take with helicopter crossing the pink sky.
4. **`14.14 s`** (`11:46.96–12:01.10`): Slow tilt-down/hold on Mari's clenched fist & posture during lyrical musical pivot.
5. **`13.76 s`** (`23:37.54–23:51.31`): Post-departure wide shot of Mari panting alone on wet JR Seta platform (`1 △`).
6. **`13.01 s`** (`10:29.80–10:42.81`): Slow tilt-up from shell realm into pink sky as floating hilt detaches from monolith.
7. **`12.26 s`** (`01:04.98–01:17.24`): Slow tilt-down along fissuring underwater palace columns as floodwaters rush in.
8. **`11.51 s`** (`17:33.85–17:45.36`) & **`10.51 s`** (`17:45.36–17:55.87`): Back-to-back floating holds on Lake Biwa amidst white roses.

### 2.5 Complete `blackdetect` Visual Verification Table (All 22 Intervals Audited)
Running `blackdetect=d=0.04:pic_th=0.98:pix_th=0.10` yielded **22 candidate intervals**. Every single interval was audited visually on `strip_02`, `strip_03`, `strip_05`, `strip_06`, `strip_08`, `strip_09`, `strip_10`, `strip_12`, and `strip_13`, separating **9 pure false positives** (saturated blue/dark-teal content) from **13 genuine or mixed blackouts**:

| # | `blackdetect` Interval | Dur | Visual Verification Verdict | Exact On-Screen Content & Strip Anchor |
| ---: | :--- | ---: | :--- | :--- |
| 1 | `00:33.16–00:34.91` | `1.752 s` | **FALSE POSITIVE (Cobalt Blue)** | **Solid cobalt-blue shock frame #1** (`strip_02`); NOT black. |
| 2 | `00:54.80–00:56.06` | `1.251 s` | **GENUINE BLACKOUT** | Pure black after stone face splits (`strip_03`), aligned with `1001.1 ms` digital-zero silence (`00:55.602–00:56.603`). |
| 3 | `03:08.19–03:09.31` | `1.126 s` | **FALSE POSITIVE (Cobalt Blue)** | **Cobalt-blue whale-jaw silhouette flash** (`strip_05`, 8 fps); NOT black. |
| 4 | `04:19.59–04:19.68` | `0.083 s` | **GENUINE MICRO-BLACK** | 2-frame black gap immediately following the 2-frame crimson sisters horror flash (`04:19.5`, `prop_04m19.5s_sisters_flash.jpg`). |
| 5 | `04:19.84–04:24.01` | `4.171 s` | **GENUINE BLACKOUT** | Sustained pre-implosion abyss blackout (`strip_06`), containing 4 digital-zero micro-clusters inside a `726.9 ms` near-zero valley. |
| 6 | `13:36.11–13:38.99` | `2.878 s` | **FALSE POSITIVE (Cobalt Blue)** | **Solid cobalt-blue shock frame #2** (`strip_08`); NOT black. |
| 7 | `14:02.01–14:07.14` | `5.130 s` | **GENUINE BLACKOUT** | **Longest continuous pure blackout**: whale jaws slam shut over Lara (`strip_09`). |
| 8 | `14:08.01–14:10.27` | `2.252 s` | **MIXED (Black -> Low-Luma)** | Brief black after `14:07` memory flashes transitioning to ultra-dark Lara face (`strip_09`). |
| 9 | `14:11.43–14:12.81` | `1.376 s` | **MIXED (Void + Pinpoint)** | Pitch-dark void with tiny centered golden light pinpoint (`strip_09`). |
| 10 | `14:20.57–14:21.11` | `0.542 s` | **FALSE POSITIVE (Low-Luma Indigo)** | Dark cobalt-blue thorns & crimson rose petals (`strip_10`); NOT black. |
| 11 | `14:21.86–14:21.99` | `0.125 s` | **FALSE POSITIVE (Low-Luma Indigo)** | Dark cobalt-blue thorns & crimson rose petals (`strip_10`); NOT black. |
| 12 | `14:24.62–14:26.66` | `2.043 s` | **FALSE POSITIVE (Low-Luma Indigo)** | Indigo thorn onslaught & falling crimson petals (`strip_10`); NOT black. |
| 13 | `14:27.45–14:29.33` | `1.877 s` | **FALSE POSITIVE (Low-Luma Indigo)** | Indigo thorns coiling around Lara & crimson petals (`strip_10`); NOT black. |
| 14 | `14:30.04–14:32.12` | `2.085 s` | **FALSE POSITIVE (Low-Luma Indigo)** | Indigo thorns & falling crimson petals (`strip_10`); NOT black. |
| 15 | `14:33.29–14:37.79` | `4.504 s` | **MIXED (Black -> Low-Luma)** | True black (`14:34–14:35.9`, aligned with `1.80 s` `-84.86 dBFS` valley) -> low-luma petals (`14:36–14:37.8`, `strip_10`). |
| 16 | `14:42.01–14:47.97` | `5.964 s` | **MIXED (Black -> Low-Luma)** | True black (`14:42–14:43.9`) -> faint pinpoint & cobalt thorns (`14:44–14:47.9`, `strip_10`). |
| 17 | `14:49.01–14:55.35` | `6.340 s` | **MIXED (Black -> Low-Luma)** | True black (`14:49–14:51.9`) -> barely visible curled Lara in indigo shadow (`14:52–14:55.3`, `strip_10`). |
| 18 | `15:01.28–15:06.78` | `5.506 s` | **GENUINE FADE -> BLACKOUT** | Fades to pure black (`15:03–15:06.78`, `strip_10`), leading directly into the `1831.3 ms` digital-zero silence. |
| 19 | `15:09.41–15:12.96` | `3.546 s` | **MIXED (Black -> Rim-Lit Eye)** | Brief pure black (`15:09.4–15:09.9`) after Mari cyan flash -> cyan rim-lit eye opening (`15:10–15:12.9`, `strip_10`). |
| 20 | `18:03.25–18:03.62` | `0.375 s` | **FALSE POSITIVE (Dark Teal)** | Dark underwater teal dissolve-in to clam necropolis; NOT black. |
| 21 | `18:10.51–18:14.43` | `3.921 s` | **MIXED (Star on Black -> Blackout)** | Contracting 8-pointed chromatic star on black (`18:10.5–18:11.4`, `strip_12`) -> **`~2.9 s` pure act-break blackout** (`18:11.5–18:14.4`, `-90.89 dBFS` valley). |
| 22 | `23:58.06–24:00.02` | `1.960 s` | **GENUINE BLACKOUT (Episode End)** | Hard cut from Mari's sunlit smile to pure black (`strip_13`); zero end card. |

---

## 3. Music Dramaturgy, Soundscape & Sample-Exact PCM Silence Audit

### 3.1 Music Scoring Budget & Epistemic Note on Uncredited Track Naming
Across `1440.125 s` (`24:00.125`), melodic nondiegetic music occupies **`600.2 s` (`10m 00.2s`, `41.7%`)**, leaving **`839.9 s` (`13m 59.9s`, `58.3%`) completely devoid of melodic nondiegetic score** (or `55.6%` unscored even if the `38.8 s` liminal void harmonic drone at `13:08.0–13:46.8` is counted as tonal score). This unusually austere finale ratio concentrates orchestral/vocal weight into four high-impact peaks while entrusting the longest dramatic confrontations (`S5`, `S8`–`S9`, `S13`) to bare environmental acoustics and voice.

> **Blind-Audit Attribution Notice**: E12's on-screen credits list only `音楽: yuma yamaguchi / 音楽制作: KADOKAWA` and display zero song titles or vocalist credits. Accordingly, Specialist C classifies the two recurring non-lexical/constructed-language vocal cues (`Cue 2` and `Cue 5a`) strictly by their lossless-verified acoustic relationship—confirming they share the exact same solo female vocalese chant motif (`"de ya... so..."`)—and **refuses to import external track titles** (such as unverified series song titles) not grounded in E12's primary files.

### 3.2 Complete Lossless-Verified Music & Tonal Sound-Design Cue Sheet (`ep12.complete-audio.flac`)

| Cue ID | Entry -> Exit (`Dur`) | Class / Diegesis | Lossless Slice | Instrumentation, Dynamics & Dramaturgical Function |
| :--- | :--- | :--- | :--- | :--- |
| **Cue 1** | `00:00.8–00:28.0` (`27.2 s`) | **M2 -> M3** / Nondiegetic | `s01` | Deep metallic tolling bell strikes (`00:00.8–00:07.1`, sound-music hybrid under King's spear slash) handing off at `00:07.1` to stark, reverberant minimalist solo piano dyads/single notes (`00:07.1–00:28.0`) over overexposed memory cascade; sheared off cleanly by a metallic dagger ring (`00:28.2`). |
| *Sig #1* | `01:47.7–01:49.5` (`1.8 s`) | Structural Chime / Nondiegetic | `seg1` | Bright crystalline bell/gong strike synchronized to 8-pointed chromatic star wipe #1 (`strip_04`). |
| **Cue 2** | `04:31.8–05:59.5` (`87.7 s`) | **M3** / Nondiegetic (Special OP) | `s03` | Solitary reverberant piano chords + breathy solo female constructed-syllable vocal chant (`"Ta ya re ta, de ya da ro de ya..."`), swelling into soaring high register across `さよならララ` title and pink-sky Otsu/monolith OP credits, cadencing cleanly onto a solo piano chord (`05:59.5`) as a white petal touches Mari's loafer. |
| **Cue 3** | `08:52.8–09:51.5` (`58.7 s`) | **M1/M2** / Nondiegetic | `s04` | Warm, intimate acoustic piano + delicate plucked acoustic guitar/harp-like arpeggios and soft sustained pads entering over misty coral tip (`08:52.8`), bridging Shoya's frantic phone call into Mari's resolute arrival on the Oki Island shell shore; fades cleanly at `09:51.5`. |
| **Cue 4** | `10:18.6–12:19.5` (`120.9 s`) | **M3** / Nondiegetic (Climax) | `s05` | Enters directly after the `1001.4 ms` digital-zero vacuum (`10:17.58–10:18.58`): taut repeating minor-mode piano pulse (`10:18.6`), darkened by sustained cello/low strings (`10:30+`), escalating into a driving rhythmic low-percussion ostinato (`10:45–11:41`) tightly synchronized with the shrinking blade and Mari's crunching footsteps on shells. At **`11:41.5`**, percussion drops away completely—**state-changing lyrical pivot** into soaring warm strings and piano arpeggios under Mari's tearful confession—before tapering into bare wind at `12:19.0–12:19.5`, leaving the `12:20.0` strike totally bare. |
| *SD-M2* | `13:08.0–13:46.8` (`38.8 s`) | **Liminal M2 / Sound Design** | `s06` | Sustained high-pitched shimmering metallic/glass harmonic ringing drone tied directly to Lara cupping the blazing stolen 8-pointed light in the void; cuts off instantaneously at `13:46.8` when Lara smashes the dagger tip on the shells. |
| **Cue 5a** | `15:20.0–17:34.5` (`134.5 s`) | **M3** / Nondiegetic (Anthem) | `s07`, `s12` | Three-phase structural culmination: **(A) `15:20.0–15:56.0`** reprises the exact sparse reverberant solo female vocal chant (`"de ya... so..."`) from `Cue 2` in quiet counterpoint under Lara's sobbing self-affirmation; **(B) `15:56.0–16:28.0`** swells with orchestral strings, bright piano arpeggios, and synchronized glass/crystalline shattering SFX as thorns ignite and scales peel into bare human legs; **(C) `16:28.0–17:34.5`** detonates on the mid-air catch into full luminous symphonic/choral climax (layered soaring female vocals singing constructed pseudo-Romance liturgical syllables `"te se na / te se na vi / di ma la kri te / la si te / le i so ne i o..."` over sweeping strings, piano, timpani swells, and bell sparkles) across spinning aerial sakuga and Shiga meteor montage, eliding seamlessly into `Cue 5b` over Lake Biwa splash (`17:29–17:34.5`). |
| **Cue 5b** | `17:34.5–17:58.5` (`24.0 s`) | **M2** / Nondiegetic (Postlude) | `s08` | Seamless major-key resolution of `Cue 5a`: glistening sunlit solo piano arpeggios and soft warm strings under Mari and Lara floating on Lake Biwa beside white roses; fades softly under Lara's breath at `17:58.5`. |
| *Sig #2* | `18:09.7–18:12.5` (`2.8 s`) | Structural Chime / Nondiegetic | `s08` | Crisp crystalline glass/celesta bell shimmer (auditory twin of `01:47.7`) synchronized to the pearl-to-8-pointed-star morph (`strip_12`), ringing out into the `-90.89 dBFS` act-break blackout. |
| **Cue 6** | `18:46.8–21:14.0` (`147.2 s`) | **M1/M2** / Nondiegetic (Epilogue) | `s09`, `s10` | Enters **10.6 s after ED credits begin**, synchronized precisely to the cut into the `21.27 s` symmetrical sakura-bench wide shot (`18:47.09`): spacious, tender solo acoustic piano joined by warm cello/strings across Risa's ring return, Ruka's overpass farewell, empty-house pillow shots, and family street goodbye; resolves onto a single quiet sustained piano chord over Daisy-Walk #4 and fades cleanly out at `21:14.0`. |
| *Dieg #1* | `22:02.6–22:25.5` (`22.9 s`) | **M0 -> Counterpoint** / Diegetic | `s11` | Real-world **JR West commuter-platform approach chime** looping brightly over station PA loudspeakers (preceded by female PA `世戸さおり` at `22:01.2`) *directly beneath* Mari's choking confession (`"Watashi... sabishii wa"`, `22:11–22:14`), gradually engulfed by approaching steel rail-clatter and squealing pneumatic brakes (`22:15–22:29`). |

### 3.3 Extended Unscored Stretches & Environmental Sound Dramaturgy
1. **Unscored Stretch #1 (`00:28.0–04:31.8`, `4m 03.8s`)**: Palace collapse, pink-sky Lake Biwa reveal, TV news report, and the entire underwater clam necropolis run without melodic score; verified on `s02` (`03:10–03:40`), the necropolis relies exclusively on low-pass muffled sub-aquatic pressure rumble, dripping water, and heavily reverberated disembodied sisters' vocal chorus.
2. **Unscored Stretch #2 (`05:59.5–08:52.8`, `2m 53.3s`)**: Entire Mari/Risa lakeshore confrontation unfolds in bare environmental acoustics—lapping Lake Biwa ripples, open wind, crunching lakeside gravel, and the distant Doppler thrum of a passing helicopter (`06:26`).
3. **Unscored Stretch #3 (`09:51.5–10:18.6`, `27.1 s`)**: Shell-realm reunion operates in stark shell-crunch and wind ambience culminating in exact 1-second digital-zero silence (`10:17.58–10:18.58`).
4. **Unscored Stretch #4 (`12:19.5–15:20.0`, `3m 00.5s`, excluding void harmonic drone)**: Autonomous strike (`12:20`), sudden daylight shock (`12:46`), dagger smashing (`13:47`), whale plunge (`13:59–14:02`), cobalt thorn onslaught (`14:21–14:33`), and abyssal despair run wholly unscored so every impact crack, gasp, and blackout silence hits unbuffered.
5. **Unscored Stretch #5 (`17:58.5–18:46.8`, `48.3 s`)**: Spans Lara's underwater reflection (`17:59–18:09`), act-break chime & blackout (`18:10–18:14`), "Six Months Later" news broadcast (`18:14–18:27`), Daisy-Walk #1 (`18:28–18:30`), and the **first 10.6 seconds of the integrated ED credits** (`18:36–18:46.8`).
6. **Unscored Stretch #6 — Finale Coda (`21:14.0–24:00.12`, `2m 46.1s`)**: Verified 100% score-free on `s10`, `s11`, and `s13`. Sound dramaturgy shifts into radical railway realism: urban station murmur, diegetic JR West PA & approach jingle (`22:02–22:25`), pneumatic door hiss (`23:10–23:14`), rising **VVVF traction-motor inverter whine** as the commuter train accelerates (`23:15–23:36`), Mari's pounding sneakers and ragged gasping breaths (`23:19–23:49`), settling late-spring breeze under her final smile (`23:51–23:58`), and a **1.55 s audio L-cut of faint spring wind trailing over pure black** (`23:58.06–23:59.61`) before tail digital zero!

### 3.4 Sample-Exact PCM Digital-Zero Silence Census (`>= 10 ms`) & Non-Zero Quiet Valleys
Direct 16-bit PCM scan of `ep12.complete-audio.flac` (`audio_audit_summary.json`, `L == 0 & R == 0` exact digital zero) identifies **10 digital-zero spans `>= 10 ms`** (grouped into 6 structural events), **6 near-zero spans (`<= 2 LSB`, `>= 50 ms`)**, and **20 deep quiet valleys (`< -55 dBFS`, `>= 250 ms`)**:

| # | Exact Timecode (MM:SS.mmm) | Sample Range (`44.1 kHz`) | Samples | Dur (ms) | Formal Synchronization & Dramaturgical Role |
| ---: | :--- | :--- | ---: | ---: | :--- |
| 1 | `00:00.000–00:00.544` | `0–24,000` | `24,000` | `544.218` | Broadcast/master head pad prior to opening flash & bell strike (`00:00.8`). |
| 2 | **`00:55.602–00:56.603`** | `2,452,053–2,496,201` | `44,148` | **`1001.088`** | **Hard 1-second blackout vacuum** inside stone-face fissure blackout (`00:54.80–00:56.06`, `strip_03`), overlapping the return cut by `0.54 s` before flood rumble hits. |
| 3–6 | `04:20.326–04:20.392` *(4 micro-clusters: `11.61`, `15.49`, `11.34`, `17.85 ms`)* | `11,480,369–11,483,282` | `2,482` *(net)* | `56.282` *(inside `726.9 ms` `<=2 LSB` valley `04:19.674–04:20.400`)* | Post-horror-flash vacuum immediately inside the `4.171 s` pre-implosion blackout (`04:19.84–04:24.01`), dropping RMS to `-103.37 dBFS`. |
| 7 | **`10:17.580–10:18.581`** | `27,235,271–27,279,433` | `44,162` | **`1001.406`** | **Non-blackout visual caesura**: exact 1-second digital-zero vacuum spanning full-visibility cuts from Lara's sakuga CU into shadow-drenched Mari right before `Cue 4` enters at `10:18.6` (`s05`). |
| 8–9 | `15:06.636–15:06.647` (`11.00 ms`) + **`15:06.652–15:08.483`** | `39,982,640–40,064,097` | `81,246` *(main: `80,761`)* | **`1831.315`** *(inside `2004.5 ms` `<=2 LSB` & `4.00 s` `<-55 dBFS` valley `15:04.50–15:08.50`)* | **Longest internal digital-zero vacuum of E12**: spans the floor of the despair blackout (`15:06.65`) directly across the silent cyan-white smiling apparition of Mari (`15:07–15:08`) until Lara's voice breaks the void (`15:08.5`). |
| 10 | `23:59.610–24:00.125` | `63,486,786–63,509,504` | `22,718` | `515.147` | Tail pad beginning `1.55 s` *after* the visual cut to black (`23:58.06`), confirming the deliberate outdoor-wind L-cut over final black. |

**Key Non-Zero Structural Quiet Valleys (`< -55 dBFS`, NOT Digital Zero)**:
- `04:31.15–04:31.75` (`0.60 s`, min `-69.12 dBFS`): Pre-OP breath separating underwater palace implosion from `Cue 2` entry (`04:31.8`).
- `10:04.80–10:08.15` (three dips `0.50 s` / `0.75 s` / `0.30 s`, min `-64.01 dBFS`): Hushed stillness cradling the boxing trophy & photo insert (`10:05–10:07`).
- `14:34.45–14:36.25` (`1.80 s`, min `-84.86 dBFS`): Near-silent trough inside the post-thorn despair blackout (`14:33.29–14:37.79`).
- `18:03.30–18:03.65` (`0.35 s`, min `-71.48 dBFS`): Acoustic air-lock dipping from Lake Biwa surface into underwater clam necropolis.
- **`18:12.45–18:14.50`** (`2.05 s`, min **`-90.89 dBFS`**): Deep non-zero act-break trough after Star Chime #2 decays, separating the mythic climax from the dry TV news broadcast (`"Biwako..."` at `18:14.5`).

---

## 4. Recurring Visual/Auditory Motifs, Pixel-Verified Diegetic Text & Complete E12 Credits

### 4.1 Recurring Visual & Auditory Motif Census

| Motif | Verified Occurrences & Variations (Calibrated Clock & Assets) | Formal Structural Progression |
| :--- | :--- | :--- |
| **8-Pointed Chromatic / Radiant Star** | (1) `01:47.67–01:48.83` (`strip_04`, ultramarine wipe + chime); (2) `13:09–13:46` (`strip_08`, crimson-white blazing light cupped by Lara in dark void); (3) `16:11`, `16:17`, `16:21`, `16:23–16:24` (`strip_11`, prismatic metamorphosis flashes); (4) `18:09.75–18:11.25` (`strip_12`, pearl-to-star morph on black + chime). | Evolves from external graphic wipe (#1) -> internal stolen energy (#2) -> bodily transformation bursts (#3) -> self-generated organic pearl morph (#4). |
| **Solid Cobalt-Blue Shock Frames** | (1) `00:33.16–00:34.91` (`strip_02`, after dagger drops); (2) `03:08.19–03:09.31` (`strip_05`, whale-jaw silhouette); (3) `13:36.11–13:38.99` (`strip_08`, inside void before Grace smile flash). | Pure chromatic ruptures indexed exclusively to the dagger/whale curse; disappear entirely once the whale is shattered (`16:31`). |
| **Botanical Quartet (White Rose, Narcissus, Crimson Petals, White Daisies)** | **White Roses**: bloom underwater in Special OP (`04:35–04:55`), float alongside Mari & Lara on Lake Biwa (`17:34–18:00`). **Narcissus**: slips off Lara's braid in OP (`05:10–05:12`). **Crimson Rose Petals**: shower off cobalt thorns inside whale (`14:21–14:33`, `strip_10`, non-gore pain metaphor). **White Daisies (4x Walk Dividers)**: foreground low-angle sneakers walking behind roadside white daisies at `18:28–18:30`, `19:49–19:50`, `20:45–20:47`, and `21:10–21:14` (stopping on #4 right as `Cue 6` ends!). | Shifts from submerged/mythic funerary flowers (white rose/narcissus) -> violent internal crimson petals -> humble terrestrial roadside daisies structuring the epilogue's four chapter transitions. |
| **Dagger / Whale Monolith / Cross Pendant** | Underwater dagger (`00:28–00:33`) -> morphs into cobalt whale (`04:14–04:17`, `strip_06`) -> towering Lake Biwa monolith (`05:45`, `08:19`) -> detached hilt (`10:39`) & cruciform shadow (`11:09`) -> autonomous whale-blade pierces Mari & crushes her **silver cross/4-pointed star charm pendant** (`12:20–12:29`, `strip_07`) -> blood-tipped steel blade (`12:36–12:38`) -> smashed tip morphs into devouring whale maw (`13:47–14:01`, `strip_09`). | Visualizes curse scalability across four orders of magnitude: jewelry/hand blade <-> architectural tower <-> devouring beast. |
| **Royal Gold-and-Sapphire Ring** | Returned by Risa beneath cherry blossoms (`19:24–19:40`, `ed_031.jpg`); worn visibly on Lara's hand while checking her smartphone at JR Seta Station (`21:32.5`, `props_1080p`). | Converts mythic royal insignia into a carried terrestrial keepsake alongside smartphone photos. |
| **Mirrors, Glass & Empty Fishbowl** | Cracked stone tablet/mirror insert (`12:07–12:08`); Ema reflected in yellow car side-mirror (`17:08`); twin circular convex traffic mirrors (`注意`) behind sakura bench (`18:47–19:08`, `ed_009.jpg`); **glass fishbowl on sunlit desk now holding dry seashells instead of water** (`20:59–21:02`); JR West sliding door glass (`ドアにご注意`) blooming to white-out (`23:19–23:37`). | Recurring reflective/transparent boundaries mediating distance, doubled perspectives, and departure; the dry shell-filled fishbowl physically rhymes with Lara's departure from water. |
| **Dual-Memory Empty -> Populated Rhyme** | Sub-second flashes inside metamorphosis (`strip_11` & `prop_15m58.2s.jpg`): **Pair 1** (`15:51.0` empty night lobby -> `15:51.67` empty night balcony); **Cluster 2** 6 s later (`15:57.67` populated lit lobby -> `15:58.2` golden sunset lakeshore facing each other -> `15:58.33` populated lit balcony). | Formal graphic rhyme directly contrasting desolate solitude against shared lived space immediately before Lara's scales shatter. |
| **Non-Lexical Vocalese Hymn Motif** | `Cue 2` (`04:31.8–05:59.5`) -> reprised verbatim in `Cue 5a` Phase A (`15:20.0–15:56.0`) and expanded into symphonic/choral climax (`16:28.0–17:34.5`). | Only recurring melodic/vocal motif across the entire episode, binding Lara's passive underwater drift in S4 directly to her active rebirth in S10. |

### 4.2 Pixel-Verified Diegetic Text, Props & Shiga Landmarks (`props_1080p\`)

| Timestamp | Verified Source Still | Location / Prop | Pixel-Verified Verbatim Japanese / English Text & Details |
| :--- | :--- | :--- | :--- |
| `01:53` | `prop_01m53.0s.jpg` | TV News Chyron | `滋賀・大津市 きょう` / `困惑` / `大津市で異常現象 空が赤く変色、原因は不明` / `"原因不明のガス"発生か?` |
| `08:55–08:58` | `props_1080p` | Fire/Rescue Truck & Gear | `広域消防局` / `広域消防`; **Oki Island (`沖島`)** silhouette visible on Lake Biwa horizon (`08:59–09:15`). |
| `10:06` | `crop_trophy_plaque.jpg` | Boxing Trophy Base Plaque | `第22回 全国U-18 ジュニアボクシング大会` / `女子最優秀選手賞` / `2026(令和8)年8月23日` / `能登川アリーナ` / `公益社団法人日本ボクシング連盟` |
| `13:02` | `crop_certificate.jpg` | Framed Boxing Certificate & Photo Backdrop | Certificate: `賞状 / 女子バンタム級 優勝 / 大津 茉里 殿 / 貴方は第二十二回全国U-18ジュニアボクシング大会において頭書の成績を収めたのでその栄誉を讃えこれを賞します / 令和八年八月二十三日 / 公益社団法人全国ボクシング連盟`. Backdrop banners: `滋賀県`, `BIWAKO`, `公益社団法人 全国ボクシング連盟`. |
| `17:03` | `prop_17m03.0s.jpg` | Red-Brick Shiga Bakery | `チーズケーキの店 アンデケン` (matches ED `制作協力: チーズケーキの店 アンデケン`). |
| `19:57` | `prop_19m57.0s.jpg` | Blue Pedestrian Overpass & Road Signage | `近江大橋 OMI-OHASHI` / `P 大津港駐車場 大津港口右折 3.5 km` / `予告信号`. |
| `20:42–20:44` | `prop_20m43.0s.jpg` | Ruka's Finished Canvas | Expressionist fiery yellow-red impasto painting depicting Lara standing upright on bare human legs. |
| `20:48` | `prop_20m48.0s.jpg` | House Balcony Figurine | **Shigaraki tanuki ceramic figurine (`信楽焼の狸`)** seated beside potted plants. |
| `20:54` | `prop_20m54.0s.jpg` | Sunlit Empty Bedroom | Wall tear-off calendar showing red numeral **`28`**; hanging solar-system planet mobile. |
| `21:16` | `prop_21m16.0s.jpg` | Station Exterior Plaza | **`瀬田駅`** station signage; storefront sign `ハンバーガー`. |
| `21:20` | `prop_21m20.0s.jpg` | JR Platform 1 LED Board & Analog Clock | LED: `2 琵琶湖線 京都・大阪方面` / `普通 △3〜10 10:50 神戸・加古川 ➡` / `⬅ 通過`. Platform analog clock reads **`~10:43`** (tight temporal continuity with smartphone `10:44` 15 seconds later!). |
| `21:35` | `prop_21m35.0s.jpg` | Lara's Smartphone Screen (Clear Purple Case w/ Photos) | Clock `10:44`, date header `今日`. Moving company (`10:30`): `本日のご引越しについて確認のご連絡です` / `現在のところ到着は15:00〜16:00ごろを予定しております`. Lara (`10:43`): `はい！だいじょうぶです`. Unsent input draft: `よ`. |
| `21:40` | `prop_21m40.0s.jpg` | JR West Platform Signboard | **`瀬田 / せた Seta`** (`みなみくさつ` ← / → `いしやま`). |
| `22:28` | `prop_22m28.0s.jpg` | Platform Safety Column | `SOS 非常ボタン` (positioned directly beside Mari during her `"sabishii wa"` breakdown). |
| `22:41.2` | `prop_22m41.2s.jpg` | Train Door Threshold | Lara's stumbling sneaker surrounded by jagged hand-drawn graphic pain lines. |
| `22:50` | `prop_22m50.0s.jpg` | JR West Train Side Display | `普通 | 加古川`. |
| `23:19` / `23:39` | `strip_13` | Train Door & Platform Floor | Door sticker: `ドアにご注意`; wet platform boarding marker: `1 △`. |

### 4.3 Complete Pixel-Verified E12 Credits (OP 11 Cards + ED 19 Cards)

#### A. Special In-Narrative Opening Credits (`04:46–05:54`, 11 Cards Verified at 1080p)
- **Original Work & Logo**: `原作` キネマシトラス | Main Logo: **`さよならララ / Goodbye, Lara`** (`04:59–05:11`)
- **Planning & Executive Producers**: `企画` 工藤大丈 | `エグゼクティブプロデューサー` 田中翔, 三澤幸三, 星野歩, 坂井智成, 森直樹, 西村裕明, 曽根孝治, 藤本感人
- **Character Design & Series Composition**: `キャラクターデザイン` 谷紫織 | `シリーズ構成` 川原杏奈
- **Visual Design Specialists**: `ウォーターアーティスト` 吉邉尚希 | `深海イメージ` MON | `クリエイティブアシスタント` 佐藤陽将 | `プロップデザイン` 川瀬蛍
- **Core Technical Directors**: `編集` 黒澤雅之 | `撮影監督` 出水田和人 (T2 studio) | `色彩設計` 相澤里佳 | `美術監督` 藤野真里 (スタジオPablo)
- **Music**: `音楽` yuma yamaguchi | `音楽プロデューサー` 水鳥智栄子 | `音楽制作` KADOKAWA *(zero OP/ED/insert song cards)*
- **Graphic Design & Sound**: `グラフィックデザイン` 濱祐斗, 山口真生 | `音響監督` 山田陽 | `音響効果` 鋤柄務
- **Producers**: `プロデューサー` 上田清香, 嶋岡良介, 佐野貢一, 指宿優太, 大貫一雄, 松井優子, 秋友宏紀 | `シニアプロデューサー` 小笠原宗紀 | `チームプロデューサー` 石川祥気 | `クリエイティブプロデューサー` 森山菜月
- **Studio & Director**: `アニメーション制作` Kinema citrus | `監督` 小出卓史

#### B. Integrated In-Narrative Ending Credits (`18:36–21:02`, 19 Cards Verified at 1080p)
- **Episode Core Staff (`ed_002`)**: `脚本` 川原杏奈 | `絵コンテ・演出` 小出卓史 | `作画監督` 谷紫織 | `作画監督協力` 辻彩夏 *(notably: director Koide Takushi personally storyboarded & directed E12, and character designer Tani Shiori served as sole chief AD with Tsuji Ayaka assisting)*
- **Voice Cast (`ed_004` + `ed_006`, 20 Credited Roles)**:
  - ララ: 菱川花菜 | 茉里: 川石奈奈 | グレイス: 深見梨加 | ルカ: 村瀬歩 | リサ: 津田美波 | コータ: 山本和臣 | ローワン: てらそままさき | ルナ: 井上ほの花 | ラウラ: 庄司宇芽香 | レア: 鈴木みのり | ローザ: 高木美佑
  - 祥弥: 大野智敬 | 誠: 真殿光昭 | 江万: 住友七絵 | ひめか: 倉丸莉子 | 瀬田: 福田賢二 | レオ: 伊藤彩沙 | リグモア: 石原夏織 | TVアナウンサー: 喜多有里子 | 電車アナウンス: 世戸さおり
- **Key Animation (`ed_007`)**: `原画` Kinema citrus (川瀬蛍, 濱田佳奈英, 左近充杏華, 本間理莉, 佐藤陽将, わたべもえの), 澤田英彦, 高橋尚矢, 真野佳孝, 櫻井琴乃, 吉邉尚希, 島崎琴美, 角田有希, 伊藤優希, 山本ゆうすけ, 小里明花, 河浪栄作, 辻彩夏, 芳治治哉, 諏訪真弘, 穂積彩夏, 久武伊織, 秋竹斉一, 西澤皓人, 太田慎之介, 矢野康平, けろりら, 和田慎平, 中村七左, 小柏奈弓, 澤真平, 内山玄基, 清田千萌, 長友かれん, 加茂千夏, コズエ, 吉川由華, 超級豆仁, 井上和俊, 中村真由美, 稲田有華, MON; WIT STUDIO (真鍋元); スタジオコロリド teamヤマヒツヂ (武田紀香). `第2原画` Kinema citrus (和泉智恵, 伊藤美咲, 藤野翔, 西澤皓人, 秋竹斉一, 矢野康平, 長友かれん).
- **In-Betweens (`ed_009`, `ed_011`, `ed_013`)**: `動画検査` 樋口蒼, 藤野翔 | `動画検査協力` 四宮駿也 | `動画` Kinema citrus (石田ゆうか, 伊藤美咲, 岩田真衣, 郡英寿, 佐藤麻陽, 沢村まな花, 四宮駿也, 信達任, 高橋佑太朗, 橋本涼介, 長谷春華, 早瀬未悠, 樋口蒼, 藤野翔, 渡邊葵), きふとアニメーション, 甲斐美有, 佐藤陽菜, 手塚帆香, BAKKEN RECORD (山根あこ, 服部なな), コミックス・ウェーブ・フィルム (金原知美, 小丸朱里, 橋本実里), plus additional domestic/overseas in-between units (`ed_011`, `ed_013`).
- **Color & Finish (`ed_021`)**: `色指定・検査` デファー (佐藤はじめ, 矢島未侑) | `仕上げ` Kinema citrus (町田樹香, 渡邊由佳), アニタス神戸 (吉木絵理, 本田怜也, 時尾愛華, 西脇洋平), Wish (宇都野陽子, 久島早映子, 泉貴明, 伊藤敦子), Rakun Digital Studio, 上海樊特姆動画, 上海弘凰藝術.
- **Background Art (`ed_024`)**: `美術監督補佐` 荒武明日香 | `背景` スタジオ Pablo (福田健二, 斉藤恵, 神宮司桃子, 大西智代, 荒武明日香, 鈴木寿弥, 羽原宏樹, 亀井佑果, 小坂部直子, 金山えみ子, 長澤康司, 須藤理子, 松村良樹) | `美術設定` 藤野真里.
- **Photography & Editing (`ed_031`)**: `撮影` T2 studio (上田茜, 出水田和人, 佐々木景子, 赤須由麻, 染谷和正) | `ラインテスト` 野中咲良, 佐田まゆみ, REC Animation Factory, スタジオぴえろ D.A.R. (川島香織, 宗田亜友美), スタジオoshima, 4tune | `オンライン編集スタジオ` Imagica EMS | `オンライン編集` 大西邦侑, 桑原礼門 | `スタジオコーディネート` 鈴木基子, 小川眞美.
- **Sound Production (`ed_040`)**: `整音` 鶴巻慶典 | `音響制作` サウンドチーム・ドンファン | `音響制作担当` 有馬加奈子 | `録音スタジオ` studio Don Juan.
- **Promotion, Licensing & Packaging (`ed_046`)**: `宣伝プロデューサー` 笹谷有希乃 | `宣伝` 清水結実, 暮地圭佑 | `宣伝協力` 彦惣康宏, 坂口空, 飯塚咲希, 二木裕之, 川村碧衣 | `配信ライセンス` 石橋侑希子, 長澤秀尚, 武井海薫, 豊永莉菜 | `国内ライセンス` 孫珮慈, 吉成有紀 | `海外ライセンス` 朱佳, Manuela Leon, Kristin Lin, ワンミシェル, 濱智子, 中原加琳, 新保美樹 | `パッケージ製造` 両角美有紀 | `パッケージデザイン` 濱祐斗デザイン事務所 | `セールスプロモーション` 木村綾子, 大輝洋平, 三浦健志, 瀧川えつ子.
- **Location & Production Cooperation (`ed_048`, `ed_062`)**: `制作協力` **滋賀ロケーションオフィス**, **西日本旅客鉄道株式会社 (JR West)**, **チーズケーキの店 アンデケン**, **株式会社チェリオジャパン** | `タイトルロゴデザイン` 濱祐斗, 山口真生 | `公式サイト制作` ソルト株式会社 | `車両協力` 小松通商株式会社 | `英語翻訳協力` 長谷川博美.
- **Studio Management & Production Desk (`ed_058`, `ed_068`)**: `スタジオマネージメント` 曽根孝治, 満若成天, 松本直子, 秋間美智子, 川村晋平, 青島健介 | `システム担当` 砂賀貴範, 伊藤康彦, 山口孝明 | `クリエイト部管理` 井上実優, 岩本岳大, 藤野光彦 | `制作進行` 芳村憲治 | `設定制作` 林大至, 森山菜月 | `制作進行補佐` 清水智 | `制作管理` 鳥枝太郎, 越石英一.
- **Closing Banners (`ed_069`, `ed_071`, `ed_073`)**: `アニメーション制作 Kinema citrus Co.` | `監督 小出卓史` | `製作 「さよならララ」製作委員会` / `©キネマシトラス／「さよならララ」製作委員会`.

---

## 5. Automated Screenshot Bundle Blind-Spot Audit & Epistemic Separation Matrix

### 5.1 Automated Bundle Blind-Spot Audit (`SL_ep12_screenshots`)
Post-watch quantitative audit (`bundle_blindspot_audit.json`) of `manifest.csv` (**`757`** kept frames), `manifest_visual_dedupe_removed.csv` (**`464`** removed frames; **`38.0%`** of `1,221` candidates dropped), and `scene_index.csv` (**`12`** coarse subtitle-gap-driven scenes) reveals four systematic structural blind spots that an audit relying on the screenshot bundle alone would miss or misread:

1. **Severe Stripping of Integrated ED Credit Cards (`58.4%` Removal Rate)**: Across the integrated ED window (`18:36–21:02`), visual deduplication drops **`59` of `101` candidates** (`42` kept). Because thin white Japanese credit typography overlays locked wide shots (`18:47.09–19:08.36`), perceptual hashing classifies successive credit-card swaps as visually identical backgrounds. As a result, **`manifest.csv`'s single largest temporal gap of the entire episode (`8.245 s`, `18:47.085–18:55.330`)** plus two adjacent top-20 gaps (`6.780 s`, `18:55.330–19:02.110`; `6.247 s`, `19:02.110–19:08.357`) strip out complete credit cards—including **100% of `ed_002` (Episode Core Staff: Script/Storyboard/Episode Dir/AD — `18:36.25`, `18:38.48`, `18:40.03` all dropped)**, **100% of `ed_009` (In-Between Check & Unit 1 — `18:51.16` dropped)**, and **100% of `ed_013` (In-Between Unit 3 — `19:00.10` dropped)**.
2. **Coarse Multi-Act Mergers in `scene_index.csv`**: Because `scene_index.csv` partitions only on large dialogue gaps (`8.2 s`–`106.8 s`), four of its 12 scenes collapse fundamentally distinct macro-sections:
   - **Scene 5 (`04:24.01–06:30.93`, `126.9 s`)** fuses underwater palace implosion + the **entire Special In-Narrative OP (`04:32–05:59`)** + Mari's arrival on the lakeshore.
   - **Scene 7 (`07:06.09–12:20.16`, `314.1 s`)** collapses 5 minutes 14 seconds across Mari/Risa lakeshore confrontation + Shoya's rescue phone call + Oki Island shell-realm reunion + the entire climax blade confrontation up to the strike.
   - **Scene 9 (`13:05.83–16:27.49`, `201.7 s`)** merges the dark void star + Grace smile + dagger smashing + whale plunge + 5.13 s blackout + cobalt thorn onslaught + 1.83 s silence + the entire metamorphosis sakuga.
   - **Scene 10 (`16:27.49–19:44.64`, `197.2 s`)** merges the mid-air catch + meteor shower + Lake Biwa floating postlude + **8-Pointed Star Act-Break #2** + `"6 Months Later"` epilogue + Risa's cherry-blossom ring return!
3. **Sub-Second Flash, Morph & Graphic-Action Truncation**: Even where `manifest.csv` has 1–2 timestamps inside a window, high-fps GPU strips (`spec_c\strips\`) caught pivotal sub-second visual events missed or flattened by sparse bundle keyframes:
   - **`04:19.5` 2-frame crimson sisters horror flash** (`prop_04m19.5s_sisters_flash.jpg`) preceding the `0.083 s` micro-black and `4.171 s` blackout.
   - **`12:26.5–12:29.0` pendant-crushing mechanics** (`strip_07`): bundle keyframes drop `12:26.0` and `12:26.79`, obscuring the exact mechanical transition from Mari's uniform tear to the whale-blade's toothed jaws snapping her silver cross/4-pointed-star charm while Lara clutches the empty hilt.
   - **`15:51.0–15:58.33` dual-memory empty-to-populated rhyme** (`strip_11`): `manifest.csv` omits `15:51.67` (empty balcony) and drops `15:58.0`, concealing the exact 5-shot graphic contrast peaking at the `15:58.2` golden sunset lakeshore frame.
   - **`18:09.75` pearl-to-8-pointed-star morph** (`strip_12`): `manifest.csv` retains only `18:10.925` (mid-contraction on black), missing the direct metamorphosis of the rising pearl into the act-break star.
4. **Long-Take Sampling Gaps Inside Unscored Dialogue**: Three other top-10 `manifest.csv` gaps (`7.397 s` at `22:32.60–22:40.00`, `7.205 s` at `21:45.17–21:52.38`, `7.100 s` at `12:12.90–12:20.00`) fall across slow holds right before decisive emotional/physical ruptures (`22:41.2` threshold stumble, Seta plan-séquence posture shifts, and Mari's `12:13–12:19` tearful smile before the `12:20.0` blade strike).

### 5.2 Four-Column Epistemic Separation Matrix

| Observable Formal Construction (Primary Media Verified) | Production Convention `[PROD-CONV]` / Technical Pipeline Artifact | Grounded Interpretive Function (Bound to E12 Text) | Refused Speculative Directorial Intent |
| :--- | :--- | :--- | :--- |
| Complete absence of standard OP, episode title card, commercial eyecatch, standard ED, theme-song credits, preview, and end card; replaced by in-narrative Special OP (`04:32`), 2x 8-pointed star chimes (`01:48`, `18:10`), integrated ED (`18:36–21:02`), and 1.96 s black cut (`23:58`). | Final-episode broadcast TV anime frequently expands story runtime by folding OP/ED credits over narrative footage (`[PROD-CONV]` special-finale formatting). | Maintains uninterrupted dramatic continuity from mythic crisis through terrestrial epilogue, framing E12 as a continuous closing movement rather than a modular weekly broadcast installment. | **REFUSED**: Claiming Koide Takushi "intended to reject anime television conventions as an anti-commercial manifesto" without external production statements. |
| `58.3%` (`13m 59.9s`) of E12 runs without melodic nondiegetic score, including the entire `2m 53s` lakeshore confrontation (`S5`), `3m 00s` strike/whale-interior crisis (`S8–S9`), and `2m 46s` JR Seta Station coda (`S13`), where Mari's `"sabishii wa"` is backed solely by a diegetic JR West approach chime (`22:02–22:25`). | JR West cooperation (`制作協力: 西日本旅客鉄道株式会社`) supplies authentic railway signage/audio reference; sparse scoring reduces BGM licensing/cue count on extended dialogue stretches. | Maximizes dynamic contrast when `Cue 4` and `Cue 5a` enter after 1.0 s / 1.83 s digital-zero silences, and grounds the final farewell in everyday Shiga commuter realism rather than sentimental orchestral closure. | **REFUSED**: Attributing the unscored coda to "a deliberate homage to Yasujirō Ozu's or Hirokazu Kore-eda's specific filmographies" (structural resemblance to Ozu pillow shots is noted strictly as formal descriptor, not claimed authorial citation). |
| `28.65 s` locked two-shot at JR Seta Station (`21:38–22:07`), `21.27 s` locked sakura-bench wide (`18:47–19:08`), and held cels/mouth flaps during `06:00–08:48` and `19:51–20:41`, contrasted sharply with fluid `sakuga` bursts (`12:20–12:29`, `15:56–16:53`, `23:19–23:37`). | `[PROD-CONV]` TV animation resource budgeting concentrates high key-animation density (`原画` 40+ credited animators) onto metamorphosis/sprint climaxes while economizing static dialogue holds across outsourced in-between/finish studios. | Creates stark kinetic contrast between contemplative stasis/hesitation in terrestrial farewells and visceral bodily upheaval during Lara's transformation and Mari's sprint. | **REFUSED**: Asserting every held cel or static wide shot reflects pure aesthetic minimalism rather than joint aesthetic + TV schedule resource allocation. |
| Nine `blackdetect` candidates (`00:33`, `03:08`, `13:36`, 5x `14:20–14:32`, `18:03`) and two giant `scdet` intervals (`59.06 s`, `41.71 s`) trigger automated black/no-cut flags despite containing saturated cobalt blue or dark indigo thorns/crimson petals. | **Pure technical pipeline artifact** of Rec.709 luminance (`Y = 0.2126R + 0.7152G + 0.0722B`), which suppresses pure blue channels below standard luma thresholds. | Visually confirms E12 deploys saturated cobalt-blue shock frames (`#1`, `#2`, whale-jaw flash) and dark indigo floral-pain imagery as distinct chromatic signifiers separate from pure blackouts (`00:55`, `04:20`, `14:02`, `15:03`, `18:11`, `23:58`). | **REFUSED**: Reading automated `blackdetect` spans as "22 intentional blackouts" without pixel verification. |
| `1.55 s` of faint outdoor spring wind continues over pure black (`23:58.06–23:59.61`) after Mari's final close-up hard-cuts out (`s13`). | Standard broadcast sound-mix practice often tails ambient room/outdoor tone to avoid an abrupt digital pop at final picture cut (`[PROD-CONV]` mix hygiene), though `1.55 s` exceeds minimal anti-click fade length (`~50–150 ms`). | Extends the lived physical space of Seta Station slightly past visual closure, echoing the episode's refusal of a triumphant musical cadence or static end card. | **REFUSED**: Claiming the 1.55 s wind tail represents a hidden diegetic sound cue (e.g., an unseen returning train or offscreen voice). |
| Two `Cue 2` / `Cue 5a` vocal passages share identical constructed-syllable solo female chant (`"de ya... so..."`), with zero artist/song-title credit cards in OP or ED. | Soundtracks under single-composer credit (`音楽: yuma yamaguchi / 音楽制作: KADOKAWA`) routinely fold non-lexical vocal BGM into the main score credit without separate theme-song cards (`[PROD-CONV]`). | Establishes E12's sole recurring musical leitmotif, transforming the elegiac underwater drift hymn (`S4`) into a triumphant symphonic/choral metamorphosis anthem (`S10`). | **REFUSED**: Identifying any uncredited vocalist, lyricist, or external soundtrack track title not verified inside E12's primary media. |

---
**Specialist C Sign-Off**: `SYL_AV_E12_SPEC_C_FORM.md` | `freeze_state: FROZEN` | `blind_order_achieved: true`
