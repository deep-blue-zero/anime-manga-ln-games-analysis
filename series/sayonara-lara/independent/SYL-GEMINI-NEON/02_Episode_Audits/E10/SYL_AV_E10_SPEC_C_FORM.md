---
document_id: SYL_AV_E10_SPEC_C_FORM
episode: E10
episode_title: 第10話「刃を持ったプリンセス」
series: さよならララ (Sayonara Lara)
specialist_role: Independent Blind Specialist C (Audiovisual Form and Directorial Construction)
blind_order_achieved: true
freeze_state: FROZEN
primary_video_source: "[SubsPlease] Sayonara Lara - 10 (1080p) [4D5D30D1].mkv (H.264 High, 1920x1080, 23.976 fps, bt709, 34527 frames, 1440.065 s)"
primary_audio_source: "ep10.complete-audio.flac (44100 Hz, 16-bit stereo PCM, 63509504 samples, 1440.1248 s)"
working_media_dir: "[external-av-audit-workspace]\\01_Working_Media\\E10\\spec_c\\"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Episode 10 Audiovisual Form & Directorial Construction Audit — Independent Blind Specialist C

> **Verification & Epistemic Notice:** Every observation below is grounded strictly in direct inspection of E10 primary media (`E10_seg1`–`E10_seg4` continuous AV segments), deterministic GPU `-hwaccel cuda` `blackdetect`/`scdet` logs (`gpu_metrics.json`), sample-exact PCM digital-zero and `100 ms` RMS envelope telemetry (`audio_metrics.json`, `audio_rms_100ms.csv`), 12 directly auditioned lossless 44.1 kHz stereo WAV clips (`wav01`–`wav12`), 11 GPU-extracted high-fps contact strips (`strip01`–`strip11`), and directly inspected native 1080p stills and pixel-zoomed crops (`still01`–`still34`, `cred01`–`cred13`, `zoom01`–`zoom14`). Zero external knowledge, zero web searches, zero other episodes, and zero other specialists' files were consulted. All staff, cast, composer, vocalist, and local cooperation credits are transcribed exclusively from pixel-inspected E10 OP/ED frames.

---

## 1. Macro-Structural Architecture, Paratextual Deviations & Automated-Index Blind-Spot Audit

### 1.1 Calibrated Container & Paratextual Structure
Episode 10 (`1440.125 s` total runtime; `0` MKV chapter markers) deploys a deliberately compressed, anti-ornamental broadcast architecture that strips away two standard TV anime paratextual dividers—**no on-screen episode title card** and **no mid-episode eyecatch**—while substituting an austere **five-card calendar-progression spine** (`9月30日` through `10月4日`) and an unpunctuated **pure cobalt-blue `つづく` cliffhanger card** directly into the Ending.

| Structural Act | Calibrated Clock (`MM:SS`) | Duration (`s`) | `scdet` Cuts (`t=10.0`) | Pace (`CPM`) | Mean / Median / Max Shot (`s`) | Paratextual & Transitional Mechanics |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **1. Cold Open** | `00:00.0–02:53.1` | `173.1` | `66` | `22.9` | `2.58` / `2.00` / `21.40` | `1.423 s` opening digital zero; 5 starburst pulses (`strip01`); Grace battle & violet-flame destruction; police cordon (`still03`); `508.7 ms` digital zero into OP. |
| **2. Opening Theme (`OP`)** | `02:53.1–04:23.0` | `89.9` | `59` | `39.4` | `1.50` / `0.25` / `12.39` | Standard `90 s` OP (`「さよならララ」`, white-matted cel aesthetic); ends on warm beach-footprint logo card (`さよならララ / Goodbye, Lara`). |
| **3. Post-OP Awakening** | `04:23.0–04:48.5` | `25.5` | `2` | **`4.7`** | `8.50` / `4.05` / `21.44` | **NO episode title card.** Hard cut to `3.59 s` dark-dome black (`263.01–266.60 s`, `strip03`) with `999.5 ms` digital zero; near-static Rowan awakening; `4.13 s` black hold (`284.45–288.58 s`) + `1231.6 ms` digital zero out. |
| **4. Date 1 (`9月30日`): Search, Palace & Trauma** | `04:48.5–07:09.3` | `140.8` | `33` | `14.1` | `4.14` / `3.08` / `15.60` | Opens with double-line Date 1 card `三日後 / 9月30日` (`still04`); completely unscored (`wav03`–`wav05`); 3 rapid-cut trauma bursts (`strip05`) → `2.34 s` black (`378.09–380.42 s`) + `1216.3 ms` digital zero → Mari's dark room → `2.46 s` black (`426.88–429.35 s`) + `854.6 ms` digital zero. |
| **5. 3-Day Montage (`10月1日–3日`)** | `07:09.3–07:54.0` | `44.7` | `11` | `14.8` | `3.72` / `3.00` / `11.89` | Single-line Date 2 (`10月1日`, `still31`), Date 3 (`10月2日`, `strip11`), Date 4 (`10月3日`, `strip11`); minimalist pizzicato cue `C4` (`wav05`–`wav06`). |
| **6. Throne, Forest & Rose Bloom** | `07:54.0–12:15.0` | `261.0` | `57` | `13.1` | `4.50` / `3.75` / `17.02` | Unscored throne confrontation (`07:54–08:36`, `wav06`) → Rowan lore (`C5`) → cobalt starburst rose-bloom spectacle (`11:04–11:19`, `strip06`, `C6`) → TV news (`11:46`), JR Biwako Line (`11:58`), Lake Biwa aerial. |
| **7. B-Part Crisis Montage** | `12:15.0–14:16.2` | `121.2` | `42` | `20.8` | `2.82` / `2.92` / `13.14` | **NO mid-episode eyecatch / NO black frame.** Direct hard cut at `12:15.00` (`strip04`) straddled solely by `990.9 ms` digital zero (`12:14.573–12:15.564`). Escalates via 3 living-room TV cutaways (`still16`–`still18`) to horror eye-rose mutation & cobalt starburst whiteout (`strip07`). |
| **8. Dark Alley & Return Home** | `14:16.2–14:56.0` | `39.8` | `6` | **`9.0`** | `5.69` / `6.38` / `9.63` | **`6.76 s` pure black hold** (`856.19–862.95 s`, longest black in E10) punctuated by 4 digital-zero bursts (`wav07`); unscored streetlamp chiaroscuro confrontation (`still22`); `2.13 s` black (`883.84–885.97 s`) + `1865.2 ms` digital zero into Mari slamming door. |
| **9. Blade Lore & Family Rupture** | `14:56.0–18:34.0` | `218.0` | `77` | `21.2` | `2.79` / `1.38` / `15.64` | Unscored palace confrontation (`14:56–15:47`, `wav11`) → `2.79 s` black (`957.25–960.04 s`) → kinetic `C8` blade-lore flashback (`15:59–16:46`, `strip08`, median `1.38 s`) → **cross-dissolve architectural match (`17:11–17:12`, `still34`)** into Mari's domestic breakdown (`8:04` → `8:06` TV clock, `still24`–`still25`). |
| **10. Midnight Call, Teardrop & Cry** | `18:34.0–21:00.9` | `146.9` | `19` | **`7.8`** | `7.35` / `4.50` / **`38.91`** | **Longest unscored stretch** (`18:24–21:16` total) & **longest continuous shot** (`38.91 s`). Nocturnal bedroom trophies (`still26`), phone call (`wav08`, `wav12`), 7 disconnect tones (`wav09`), single windowsill teardrop (`20:40.333`, `strip09`), Mari's `4.38 s` black-screen confession (`1256.46–1260.84 s`) & **`2321.1 ms` digital zero** (longest in E10). |
| **11. Date 5 (`10月4日`): Departure & Ambush** | `21:00.9–22:30.0` | `89.1` | `20` | `13.5` | `4.24` / `4.00` / `10.89` | Opens with double-line Date 5 card `七日後 / 10月4日` (`still30`); warm guitar/strings `C9` (`21:16–22:25`) severed by locked-off wide sea-snake ambush (`strip10`) → Luca/Yoshiya shock cut → **pure cobalt-blue `つづく` card** (`22:27.75–22:29.25`) → `2.21 s` black (`1349.56–1351.77 s`) + `1790.2 ms` digital zero. |
| **12. Ending Theme (`ED`)** | `22:30.0–24:00.1` | `90.1` | `37` | `24.6` | `2.37` / `0.75` / `15.93` | Standard `90 s` ED (`「Hearts Glow」`, painterly red/indigo underwater surrealism); ends on `1.58 s` tail black (`1438.44–1440.02 s`) + `559.6 ms` digital zero. **Zero post-credits tag / zero next-episode preview (`NEP`).** |
| **TOTAL** | **`00:00.0–24:00.1`** | **`1440.1`** | **`429`** | **`17.9`** | — | **22 `blackdetect` intervals (`d>=0.04, pix_th=0.10`), 17 exact digital-zero intervals (`>=30 ms`).** |

#### Verified Paratextual Anomalies
1. **Absence of Episode Title Card (`strip03`, `04:22–04:28`):** The OP concludes on the bright beach-footprint title logo (`さよならララ / Goodbye, Lara`, copyright `©キネマシトラス／「さよならララ」製作委員会`) and hard-cuts directly at `04:23.01` (`263.013 s`) to pure darkness inside the underwater palace dome; faint pink bioluminescent spores bloom by `04:23.75` and Rowan emerges by `04:26.60`. No `第10話「刃を持ったプリンセス」` title card appears anywhere in the broadcast stream.
2. **Absence of Mid-Episode Eyecatch & Visual Black Break (`strip04`, `12:13–12:17`):** The A-part/B-part transition at `12:15.00` (`735.0 s`) executes as an immediate **hard picture cut** from the high-altitude aerial view of Lake Biwa's Okishima monolith to floating pink-rimmed white roses on turquoise lake surface, with **zero black frames** in `blackdetect`. The break is carried strictly on the audio stem by a **`990.91 ms` exact digital zero** (`12:14.573–12:15.564`).
3. **Asymmetric 5-Card Date Spine (`still04`, `still31`, `strip11`, `still30`):**
   - **Card 1 (`04:50`, `still04`):** Double-line `三日後 / 9月30日` (centered white translucent Mincho serif over sunlit rural forest trail).
   - **Card 2 (`07:10`, `still31`):** Single-line `10月1日` (centered bottom over bright blue aerial Lake Biwa + monolith plate).
   - **Card 3 (`07:29`, `strip11`):** Single-line `10月2日` (reusing the identical aerial Lake Biwa + monolith plate `[PROD-CONV]`).
   - **Card 4 (`07:49–07:51`, `strip11`):** Single-line `10月3日` (**breaking the aerial bank pattern** via a monumental low-angle close-up of the monolith's concentric curved ridge looming against blue sky).
   - **Card 5 (`21:05`, `still30`):** Double-line `七日後 / 10月4日` (bookending Card 1's `X日後` syntax over the static dawn exterior of Mari's house with her shattered/boarded bedroom window).
4. **Absence of Post-Credits Scene & Next-Episode Preview (`23:58–24:00`):** The ED fades to black at `23:58.44` (`1438.44 s`) and terminates cleanly at `24:00.125`.

### 1.2 Automated Bundle Index (`manifest.csv` / `scene_index.csv`) Blind-Spot Audit
Comparing our GPU `scdet`/`blackdetect` measurements and high-fps contact strips against the read-only E10 bundle indexes (`SL_ep10_screenshots\manifest.csv`: `789` kept rows; `manifest_visual_dedupe_removed.csv`: `463` dropped rows via 5-second local perceptual dedupe; `scene_index.csv`: automated scene segmentation) exposes severe dark-frame and micro-motion blind spots that would distort any screenshot-only audit:

| Blind-Spot Zone | Clock Window | `manifest.csv` Kept vs. Removed | Missed Formal / Narrative Events Verified via GPU Strips & WAVs |
| :--- | :--- | :--- | :--- |
| **Scene 6 Macro-Collapse** (`scene_index.csv`) | `02:43.413–05:36.680` (`173.27 s`) | Merged into a single automated scene | Collapses **four distinct structural units**: Cold-Open police coda + entire `90 s` OP + `25.5 s` Post-OP Rowan awakening + Date 1 (`9月30日`) rural shop phone call. |
| **Post-OP Dark Dome** | `04:23.0–04:49.0` (`263–289 s`) | `11` kept / `5` removed (`280.34–288.00 s`) | Drops final `4.5 s` of Rowan's closing beat and `4.13 s` black hold (`284.45–288.58 s`). |
| **Midpoint A/B Cut** | `12:12.0–12:18.0` (`732–738 s`) | `3` kept (`735.027`, `736.0`, `738.0`) / `1` removed (`734.0`) | Drops pre-cut aerial frame `734.0`; without `strip04` & `audio_metrics.json`, hard picture cut vs. `990.91 ms` digital-zero audio split cannot be verified. |
| **Dark Alley & Black Hold** | `14:16.0–14:46.0` (`856–886 s`) | **`7` kept / `19` removed** | Produces an **`8.15 s` blind gap** (`878.962–887.11 s`) and strips 73% of candidate frames across the **`6.76 s` pure black hold** (`856.19–862.95 s`), Luca's chiaroscuro alley breakdown (`still22`), and the `2.13 s` exit black (`883.84–885.97 s`). |
| **Midnight Call & Windowsill Teardrop** | `18:34.0–21:01.0` (`1114–1261 s`) | `51` kept / **`37` removed** | Inside the critical `1232–1244 s` window, dedupe drops `1234.34`, `1237.34`, and `1240.34`, opening a **`7.38 s` blind gap** (`1232.691–1240.073 s`) that **completely erases the single falling teardrop at `20:40.333` (`1240.333 s`, `strip09`)**—visible for `<0.5 s` against the static dark window frame! |

---

## 2. Cinematography, Framing, Camera Movement, Blocking, Focalization & Color/Lighting Architecture

### 2.1 Macro Editing Cadence & Shot-Duration Contrasts
Episode 10 constructs dramatic tension through violent oscillations in cutting density (`structural_stats.json`):
- **Kinetic Compression Peaks (`20.8–22.9 cpm`, median `1.38–2.92 s`):** Cold Open (`22.9 cpm`), B-Part Ecological Crisis Montage (`20.8 cpm`), and Rowan's Blade-Lore Revelation + Domestic Rupture (`21.2 cpm`, **median shot duration `1.38 s`** driven by `0.5–1.5 s` rapid mythic/flashback cuts in `strip08`).
- **Contemplative / Asphyxiating Deceleration Troughs (`4.7–9.0 cpm`, mean `5.69–8.50 s`):** Post-OP Dome Awakening (`4.7 cpm`, max `21.44 s`), Dark Alley Confrontation (`9.0 cpm`, mean `5.69 s`), and Midnight Call & Aftermath (`7.8 cpm`, mean `7.35 s`, containing the episode's **single longest unbroken shot: `38.91 s`**).
- **Sub-Second Impact / Flash Punctuation:** Verified in `gpu_metrics.json` and `strip02`/`strip07`/`strip08`: `42 ms` (`1 frame`) black impact cut at `01:20.25` (`80.25 s`), `84 ms` (`2 frames`) black flash right before the neon-magenta arm-severance slash at `01:51.11` (`111.11–111.19 s`, `strip02`), and a triple rapid-strobe black cascade (`42 ms`, `167 ms`, `209 ms`) across `14:14.52–14:15.77` (`854.52–855.77 s`) immediately preceding the `6.76 s` black void (`strip07`).

### 2.2 Signature Cinematographic Constructions, Spatial Blocking & Focalization
1. **Overhead God's-Eye Enclosure vs. Keyhole Subjective POV (`still01`, `strip02`, `strip05`):**
   - At `00:15` (`still01`), Lara's awakening is framed from a rigid vertical **90° overhead god's-eye angle**: curled in fetal posture facing screen-right inside a glowing emerald-mint giant clamshell ringed by concentric stone floor grooves, rendering her specimen-like and spatially contained. The same vertical enclosure returns at `06:20.50` (`strip05`), where overhead red-brown coral branches arch across the lens like a cage directly above Lara.
   - By contrast, the cold-open combat shifts into **visceral first-person subjective focalization** (`02:01.25–02:03.50`, `strip02`): Lara's viewpoint peers through a jagged dark keyhole opening as a **viscous black liquid/ink wipe** curtains downward across the frame (`333 ms` `blackdetect` at `123.46–123.79 s`), visually sealing off the space before cutting to Grace's collapsed body.
2. **Symmetrical Monumental Prophecy Framing (`still02` ↔ `strip08`):**
   - At `00:34` (`still02`), a flat painterly white-edged vignette locks onto absolute bilateral symmetry: two tiny black silhouettes—**Luca (screen-left)** and **Lara (screen-right)**—face each other along a horizontal wooden bridge balustrade while gigantic metallic-blue curved toothed jaws fill the upper 75% of the cobalt frame symmetrically on both sides.
   - This exact architectural diagram recurs verbatim inside Rowan's prophecy montage at **`16:31.00–16:32.00` (`strip08`)**, immediately followed by a **black circular void descending top-to-bottom across Luca's face** (`16:32.50–16:34.50`) and a **`9.5 s` slow-motion retraction of the closing iron-grey toothed jaws** into total blackness (`16:35.00–16:44.00`).
3. **Locked-Off Axial Progression Triptych (`still16` → `still17` → `still18`):**
   - Across the B-part ecological crisis montage (`12:58`, `13:27`, `13:50`), the camera returns three times to an **identical front-axial composition of Mari's empty tatami living room** centered on the television console (flanked by the white sleeping figurine on screen-left and Mari's golden clenched-fist boxing trophy on screen-right).
   - Between `still16` (`12:58`), `still17` (`13:27`), and `still18` (`13:50`), two subtle formal shifts accumulate: **(a) progressive axial tightening** (gradually cropping out the left shoji perimeter so the TV dominates the frame), and **(b) diurnal chromatic collapse** from overexposed midday sunbeams (`still16`) → warmer afternoon diagonal light (`still17`) → crimson sunset encroached from screen-left by saturated royal-blue vignetting as the TV screen abandons human anchors altogether to display a **pure cobalt-blue void containing a single rippling white-pink rose** (`still18`).
4. **Monumental Vertical vs. Horizontal Vector Contrast (`still21`, `14:01`):**
   - Against an electric apricot-magenta-cobalt twilight sky, the colossal floating dark monolith bisects the frame vertically from upper sky to distant mountain ridge (with a minuscule silhouetted helicopter on screen-right supplying scale), while **Mari in solid black silhouette** sprints horizontally toward screen-left directly underneath the monolith's suspended tip—pitting tiny kinetic human urgency against immobile monolithic mass.
5. **Chiaroscuro Corridor Isolation (`still22`, `14:40`):**
   - In the dark alley confrontation, perspective lines of a tall diagonal stone retaining wall (`screen-left`) and dense black bamboo grove (`screen-right`) funnel deep into frame toward a single tall streetlamp projecting a sharp cool-blue conical beam downward onto **Luca (screen-left)** and **Mari (screen-right)** standing rigidly face-to-face. Camera distance remains deliberately withheld in wide/medium framing, amplifying nocturnal exposure and spatial entrapment.
6. **Cross-Dissolve Architectural & Thematic Superimposition (`still34`, `17:11.8`):**
   - Rather than cutting between Rowan's underwater palace and Mari's home, the episode executes a slow, precisely aligned **optical cross-dissolve** (`17:11–17:12`, `still34`): kneeling profile **Lara** (facing screen-right in the palace dome, open clamshell behind her shoulder) sits directly superimposed across the center of Mari's low tatami dining table while **Mari** stands in dark uniform facing her father (`誠`) and brother (`祥弥`) in the kitchen doorway behind her. Crucially, the palace's bright cyan light shafts pouring from screen-right match the exact geometric angle of the living-room shoji doorway and floor lamp on screen-right, visually fusing the two realms across a single continuous musical phrase (`C8`).
7. **Locked-Off Wide Detachment in the Sea-Snake Ambush (`strip10`, `22:16–22:27`):**
   - After tight close-ups show the blue-and-black-striped sea snake rising silently into frame behind Mari's right shoulder (`screen-left`, `22:17.50–22:19.50`) while she serenely closes her eyes and smiles (`22:18.75–22:19.50`), the episode **cuts wide to an unflinching, completely static long shot** framed through a dark tree silhouette on screen-left (`22:19.75–22:24.50`).
   - Across `4.75 s` without a single cut-in or camera pan, the snake whips backward (`22:21.50`), wraps Mari in tight figure-eight coils (`22:21.75`), yanks her 45° backward off the bow toward screen-left (`22:22.00–22:22.50`), erupts in a white bow splash (`22:23.00–22:23.75`), and leaves the **empty red outboard motorboat drifting quietly on calm sunset water** (`22:24.00–22:24.50`). The sudden cut to **Luca (screen-left) and Yoshiya (screen-right)** nose-to-nose (`22:24.75–22:27.00`) undergoes an abrupt **overhead cold-grey shadow slam + rapid push-in (`22:27.25–22:27.50`)** before snapping to the cobalt-blue `つづく` card (`22:27.75`).

### 2.3 Six-Tier Color & Lighting Palette System
Episode 10 codes its narrative spaces and ontological registers through six sharply segregated color-lighting tiers:

| Tier | Palette & Key Light Characteristics | Primary Verified Scenes & Anchors |
| :--- | :--- | :--- |
| **Tier 1: Underwater Palace Bioluminescence** | Deep emerald-mint, turquoise caustics, abyssal teal shadows, drifting pink glowing spores. | Clamshell wake-up (`00:15`, `still01`); Rowan dome awakening (`04:24–04:47`, `strip03`); Throne/palace talks (`07:35`, `07:54–08:36`, `14:56–15:59`, `strip11`, `still33`). |
| **Tier 2: Incandescent Combat & Temperature Snap** | Saturated furnace amber/scarlet flames → **instant 2-frame neon-magenta slash** → cold slate-blue/charcoal inversion → violet flames consuming Grace. | Cold-open breach & arm severance (`01:17–02:36`, `strip02`). |
| **Tier 3: Mundane Shiga Naturalistic Daylight** | Crisp azure skies, lush yellow-green foliage, warm diagonal indoor sunbeams, neutral fluorescent transit interiors. | Date 1 rural shop (`05:14`, `still06`); Bakery (`07:17`, `still10`); Atelier (`07:23`, `still11`); JR Biwako Line (`11:58`, `still14`); Harbor boats (`13:31`, `still19`); Fishbowl flashback (`06:16`, `still07`). |
| **Tier 4: Twilight / Dusk Escalation** | Burnt apricot-gold horizon gradients, crimson-magenta mid-skies, encroaching royal-blue vignette shadows. | Luca lakeside dissolve (`07:25–07:27`, `strip11`); Dusk TV cutaway (`13:50`, `still18`); Boat-center fence (`13:57`, `zoom06`); Mari running beneath monolith (`14:01`, `still21`); Sunset cove ambush (`22:16–22:24`, `strip10`). |
| **Tier 5: Nocturnal Desaturated Indigo / Chiaroscuro** | Crushed midnight blues, unlit interior slate shadows, sparse cool cyan rim highlights or isolated streetlamp cones. | Police cordon (`02:38`, `still03`); Mari dark room (`06:32–07:08`); Yoshiya hallway (`07:47`, `still12`); Streetlamp alley (`14:40`, `still22`); Midnight trophy pan, phone call, windowsill teardrop (`18:34–20:58`, `still26`, `still28`, `strip09`). |
| **Tier 6: Pure Cobalt-Blue & Prismatic Liminal Void** | Flat hyper-saturated cobalt blue (`#0020FF`-class), stark white 8-point starbursts, RGB chromatic-aberration fringes. | Cold-open starbursts (`00:01–00:13`, `strip01`); Bridge jaws (`00:34`, `still02`); Rose-bloom burst (`11:04`, `strip06`); Eye-rose flash (`14:15`, `strip07`); Blade flight & Luca eclipse (`16:11–16:34`, `strip08`); Final `つづく` cliffhanger card (`22:27.75–22:29.25`, `strip10`). |

### 2.4 Animation Density & Production-Economy Distribution
- **High-Density Sakuga & Effects Peaks:** Cold-open fire/arm-severance/ink-wipe sequence (`01:17–02:04`, `strip02`), liquid-to-rose-petal organic metamorphosis (`11:04–11:19`, `strip06`), body-horror stamen-to-amphibian-eye morph (`14:10–14:14`, `strip07`), rapid dagger/balcony/jaws prophecy montage (`16:00–16:45`, `strip08`), and whip-coil sea-snake strike (`22:21.50–22:23.75`, `strip10`). (Consistent with E10's unusually deep animation supervision roster: `6` credited `作画監督` + `1` `作画監督協力` + `34+` key animators including `Kinema citrus`, `スタジオコロリド`, and `WIT STUDIO` on `第2原画` — see §5.3.)
- **Deliberate Limited Animation / Static Holds `[PROD-CONV]` vs. Expressive Restraint:** Repeated aerial Lake Biwa bank background (`10月1日` and `10月2日`, `still31`/`strip11`), slow pan/static cels in Rowan's post-OP awakening (`04:23–04:47`, `4.7 cpm`), immobile wide living-room TV holds (`still16`–`still18`), and the `5.33 s` completely frozen bedroom windowsill shot (`20:36.00–20:41.33`, `strip09`) where total stillness ensures the single `0.33 s` falling teardrop registers with maximal graphic contrast.

---

## 3. Complete Music Cue Sheet (`M0`–`M3`), Lossless-Verified Unscored Stretches, Exact Digital-Zero Census & Sound Design

> **Lossless Verification Protocol:** Every quiet or dark passage in E10 was directly auditioned on uncompressed 44.1 kHz 16-bit stereo WAV slices (`wav01`–`wav12`) derived from `ep10.complete-audio.flac` so low-mix strings/piano beds could never be mislabeled as unscored. Exact PCM digital zero (`abs(L)==0 & abs(R)==0`, `>=30 ms`) is tabulated strictly separately from quiet non-zero ambient room tone (`100 ms` RMS `< -48 dBFS` / `< -55 dBFS`).

### 3.1 Music Cue Sheet (Dramaturgical Scale: `M0` Incidental / `M1` Supportive / `M2` Diagnostic / `M3` State-Changing)

| Cue ID | Calibrated Clock (`MM:SS`) | Dur. | Status & Tier | Instrumentation & Dynamic Arc | Exact Entry / Exit Mechanics & Verification Anchor |
| :--- | :--- | ---: | :--- | :--- | :--- |
| **`C1`** | `00:46.5–01:17.0` | `30.5 s` | Nondiegetic **`M2`** | Low ominous sub-drone (`00:46.5`) blooming into delicate crystalline celesta/piano arpeggio (`00:52.0`) with hushed string shimmer. | Enters seamlessly under Grace exposition (`wav01`); bridges into `C2` battle percussion at `01:17`. |
| **`C2`** | `01:17.0–02:05.0` | `48.0 s` | Nondiegetic **`M3`** | Full orchestral strings, urgent timpani/percussion hits, brass swells driving fiery breach and arm severance. | Escalates through `01:51` neon-magenta slash (`strip02`); drops/yields across the viscous black ink wipe (`02:01–02:04`). |
| **`C3`** | `02:05.0–02:36.0` | `31.0 s` | Nondiegetic **`M2`** | Sparse, fragile high-register solo piano notes over sustained violet-flame crackling SFX. | Enters post-wipe on Grace's collapse; fades cleanly out before the nocturnal police siren/radio coda (`02:37–02:53`). |
| **`OP`** | `02:53.6–04:22.6` | `89.0 s` | Paratextual Theme | Pop-rock vocal theme `「さよならララ」` (`いきものがかり`, `cred02`). | Framed cleanly by `508.7 ms` digital zero at entry (`02:53.100–02:53.609`) and `999.5 ms` digital zero at exit (`04:22.563–04:23.562`). |
| **`C4`** | `07:09.4–07:54.0` | `44.6 s` | Nondiegetic **`M1`** | Minimalist plucked harp / pizzicato-string clockwork ostinato with soft atmospheric sustain. | **Exact entry verified on `wav05`** right out of `854.6 ms` digital zero (`07:08.536–07:09.390`) on `10月1日`; cleanly concludes (`wav06`) at `07:54.0` as throne confrontation starts. |
| **`C5`** | `08:36.2–10:15.0` | `98.8 s` | Nondiegetic **`M2`** | Rhythmic ticking/pizzicato strings entering softly (`08:36.2`), swelling into resonant cello and legato strings across Rowan's forest walk & Riguma/warship lore. | **Exact entry verified on `wav06`** at `08:36.2` following `42.2 s` unscored throne dialogue; resolves before monolith arrival (`10:15`). |
| **`C6`** | `10:29.0–12:14.5` | `105.5 s` | Nondiegetic **`M3`** | Contemplative woodwind/chamber ostinato expanding into luminous orchestral swell across the cobalt starburst rose bloom (`11:04–11:19`, `strip06`), then cooling into rhythmic pulse over TV news (`11:46`) and JR Biwako Line (`11:58`). | Exits cleanly into the **`990.9 ms` midpoint digital zero** (`12:14.573–12:15.564`, `wav10`). |
| **`C7`** | `12:54.0–14:15.2` | `81.2 s` | Nondiegetic **`M3`** | Driving, urgent chamber-string & percussion ostinato accumulating harmonic tension across harbor crisis, living-room TV daylight progression (`still16`–`still18`), Mari's dusk sprint (`still21`), and horror eye-rose mutation (`strip07`). | **Exact entry verified on `wav10`** (`12:54.0`) after `38.4 s` unscored harbor/lab opening; **violently snapped off** (`wav07`, `14:15.2`) on the cobalt starburst flash into a crystalline ring-out and `6.76 s` black hold. |
| **`C8`** | `15:47.0–18:24.0` | `157.0 s` | Nondiegetic **`M3`** | **E10's longest continuous dramatic cue (`2m37s`):** begins as quiet, stark solo piano (`15:47.0`, `wav11`, directly on Rowan's "Aisuru mono wo"), builds through layered strings, percussion, and dissonant orchestral peaks across blade lore (`strip08`), **bridges seamlessly across the `17:11` cross-dissolve (`still34`)** into Mari's family argument, cresting during her mermaid-truth outburst. | **Exact entry verified on `wav11`** (`15:47.0`); **hard-cut off** at `18:24` as Mari bolts past Yoshiya toward her bedroom, inaugurating E10's longest unscored silence (`2m52s`). |
| **`C9`** | `21:16.0–22:24.8` | `68.8 s` | Nondiegetic **`M3` (Ironized)** | Warm, tender acoustic guitar arpeggios joined by delicate piano and lyrical strings across Luca's apology, lakeside tracking walk, and Mari standing serenely in the sunset red motorboat. | **Abruptly severed** (`22:24–22:25`) on the locked-off wide empty-boat beat right after the sea-snake drag splash (`strip10`), creating severe affective whiplash. |
| **`ED`** | `22:30.6–23:59.6` | `89.0 s` | Paratextual Theme | Atmospheric dream-pop vocal theme `「Hearts Glow」` (`Hana Hope`, `cred10`). | Enters out of **`1790.2 ms` digital zero** (`22:28.815–22:30.605`) following cobalt `つづく` card; exits into `559.6 ms` tail digital zero (`23:59.565–24:00.125`). |

### 3.2 Confirmed Unscored Stretches (100% Lossless-WAV Verified)
Excluding OP/ED (`178 s`), E10 leaves **approximately `8m55s` (~42% of narrative runtime)** entirely devoid of musical score—concentrating radical musical withholding around trauma, grief, ecological dread, and relational rupture:

1. **`00:14.0–00:46.5` (`32.5 s`, `wav01`):** Clamshell wake-up, breath/water reverb, car wind hum, sub-bass rumble beneath bridge jaws (`still02`). Zero music.
2. **`04:23.6–07:08.5` (`2m44.9s`, `wav02`–`wav05`):** Post-OP Rowan awakening (`wav02`), Date 1 rural shop & Mari's phone call (`wav03`), palace conversation + **all three rapid-cut trauma flashbacks** (`06:01–06:18.9`, `wav04`, `strip05` — strictly rhythmic heartbeat thumps + low wind resonance, **zero melodic BGM**), and Mari's dark-room monologue (`06:32–07:08.5`, `wav05`).
3. **`07:54.0–08:36.2` (`42.2 s`, `wav06`):** Throne hall confrontation ("minikui ashi") — underwater palace room tone, footsteps, single starlight chime (`08:22–08:25`). Zero music.
4. **`12:15.6–12:54.0` (`38.4 s`, `wav10`):** B-part opening on floating Lake Biwa roses, water lapping, warning horn (`12:26–12:30`), medaka monitoring lab (`still15`), fishermen arguing (`koukou kinshi`). Zero music.
5. **`14:15.2–15:47.0` (`1m31.8s`, `wav07`, `wav11`):** `6.76 s` black hold (`wav07`), dark streetlamp alley breakdown (`still22`), Mari bursting home, and palace confrontation up to Rowan's "Aisuru mono wo" (`15:47.0`, `wav11`). Zero music.
6. **`18:24.0–21:16.0` (`2m52.0s`, `wav08`, `wav12`, `wav09` — LONGEST UNSCORED STRETCH IN E10):** Mari fleeing past Yoshiya, **`21.2 s` unbroken nocturnal room tone (`18:34.1–18:55.3`, median `-60.96 dBFS`)**, smartphone vibration buzzes (`wav08`), entire desperate Lara–Mari telephone call (`19:00–20:03`, `wav12`), **7 consecutive disconnected-line tone pairs (`20:04–20:11`, `wav09`)**, Lisa catching sobbing Lara in dome reverb (`20:11–20:28`), nocturnal bedroom windowsill teardrop (`20:40.333`, `strip09`), Mari's black-screen confession ("Watashi... sabishigari nan ya kara!", `20:54–20:58.5`), and Oct 4 dawn opening (`still30`) up to Luca's apology (`21:16`).

### 3.3 Recurring High Crystalline / Metallic Chime SFX Motif (Lossless-Verified)
Distinct from musical score, a sharp, reverberant **high-frequency crystalline chime / singing-bowl resonance** punctuates six liminal cognitive or ecological boundary crossings across the episode:
1. **`05:20–05:24` (`wav03`):** Subtle crystalline shimmer surfacing as Mari recalls the sunset bridge during her rural-shop phone call.
2. **`06:53–06:55` (`wav05`):** Piercing singing-bowl/tinnitus ring cutting across quiet nocturnal room tone inside Mari's dark bedroom.
3. **`08:22–08:25` (`wav06`):** Bright starlight chime inside the unscored throne hall confrontation.
4. **`12:26–12:30` (`wav10`):** High crystalline resonance layered over a distant harbor foghorn as floating white roses spread across Lake Biwa.
5. **`14:15.2–14:18.4` (`wav07`):** Sharp crystalline ring-out decaying directly out of `C7`'s violent cutoff into the `6.76 s` black void (`strip07`).
6. **`15:23–15:25` (`wav11`):** High crystalline bell cutting through unscored palace reverb during Lara's crisis over her powers.

### 3.4 Exact Digital-Zero Census vs. Non-Zero Quiet Ambient Floor (`audio_metrics.json`)
To eliminate any conflation between true digital mute and theatrical room tone, `ep10.complete-audio.flac` (`63,509,504` samples) was scanned sample-by-sample for `abs(L)==0 & abs(R)==0` independently of `100 ms` RMS silence windows.

#### Table A: All 17 Exact Digital-Zero Intervals (`>= 30 ms`)
*(Five additional sub-30 ms micro-zeros `10–30 ms` occur as fade-out quantization tails at `287.26 s [13.5 ms]`, `378.88 s [27.6 ms]`, `378.91 s [12.4 ms]`, `858.45 s [14.8 ms]`, and `884.13 s [10.2 ms]`.)*

| # | Start (`MM:SS.mmm`) | End (`MM:SS.mmm`) | Duration (`ms`) | Samples | Structural / Audiovisual Function |
| :-: | :--- | :--- | ---: | ---: | :--- |
| 1 | `00:00.000` | `00:01.423` | `1422.9` | `62,750` | Broadcast head silence before first cobalt starburst pulse (`strip01`). |
| 2 | `02:53.100` | `02:53.609` | `508.7` | `22,432` | Clean structural mute separating cold-open police coda from OP downbeat. |
| 3 | `04:22.563` | `04:23.562` | `999.5` | `44,076` | Post-OP mute straddling OP beach card → dark palace dome black (`strip03`). |
| 4 | `04:47.279` | `04:48.511` | `1231.6` | `54,313` | Inside `4.13 s` black hold (`04:44.45–04:48.58`) separating Post-OP from Date 1 (`9月30日`). |
| 5 | `06:18.923` | `06:20.139` | `1216.3` | `53,638` | Inside `2.34 s` black hold (`06:18.09–06:20.42`) terminating Lara's 3-burst trauma montage (`strip05`, `wav04`). |
| 6 | `07:08.536` | `07:09.390` | `854.6` | `37,689` | Inside `2.46 s` black hold (`07:06.88–07:09.35`) ending `2m45s` unscored stretch right before `C4` & `10月1日` (`wav05`). |
| 7 | `12:14.573` | `12:15.564` | **`990.9`** | `43,699` | **Audio-only A/B midpoint divider** straddling hard picture cut at `12:15.00` (`strip04`, `wav10`). |
| 8 | `14:18.477` | `14:19.817` | `1340.1` | `59,099` | Inside `6.76 s` black hold (`14:16.19–14:22.95`) after `14:15` chime ring-out decays to zero (`wav07`). |
| 9 | `14:20.751` | `14:21.456` | `705.3` | `31,105` | Second silence trough inside `6.76 s` black hold (flanking Luca's disembodied gasps/whispers in the dark, `wav07`). |
| 10 | `14:21.811` | `14:21.904` | `92.6` | `4,082` | Breath gap inside `6.76 s` black hold (`wav07`). |
| 11 | `14:22.744` | `14:22.992` | `247.7` | `10,925` | Final mute frame-lock immediately before cold slate-blue alley cut at `14:23.00` (`strip07`, `wav07`). |
| 12 | `14:44.143` | `14:46.009` | `1865.2` | `82,257` | Inside `2.13 s` black hold (`14:43.84–14:45.97`) separating dark alley breakdown from Mari bursting home (`wav07`). |
| 13 | `20:56.587` | `20:56.729` | `142.4` | `6,281` | Sharp breath cut right after Mari's black-screen line `"Watashi..."` (`wav09`). |
| 14 | `20:58.568` | `21:00.890` | **`2321.1`** | `102,361` | **LONGEST EXACT DIGITAL ZERO IN E10:** holds absolute vacuum inside `4.38 s` black (`20:56.46–21:00.84`) after Mari's sobbed confession before Oct 4 dawn (`wav09`). |
| 15 | `22:27.884` | `22:28.199` | `314.3` | `13,860` | Immediate shock-mute on entry of cobalt-blue `つづく` card (`22:27.75`, `strip10`). |
| 16 | `22:28.815` | `22:30.605` | `1790.2` | `78,946` | Pre-ED mute spanning latter half of `つづく` card & `2.21 s` black into ED downbeat. |
| 17 | `23:59.565` | `24:00.125` | `559.6` | `24,676` | Broadcast tail silence after ED decay. |

#### Table B: Major Non-Zero Quiet Ambient Stretches (`100 ms` RMS `< -48 dBFS` / `< -55 dBFS`)
Unlike the 17 zero-sample mutes above, E10's most devastating emotional passages preserve a **continuous, non-zero nocturnal noise floor (`-58` to `-63 dBFS`)** so the audience hears physical rooms and air rather than dead digital mute:
- **`04:48.5–04:53.5` (`5.0 s`, median `-57.81 dBFS`):** Date 1 (`9月30日`) rural outdoor air bed (`wav03`).
- **`06:48.8–07:08.6` (segmented quiet floor, longest continuous span `4.9 s` at `06:48.8–06:53.7`, median `-61.29 dBFS`):** Mari's dark room air tone punctuated by the `06:53` singing-bowl chime (`wav05`).
- **`14:51.5–14:56.2` (`4.7 s`, median `-58.98 dBFS`):** Silent interior tension after Mari bursts home (`wav07`).
- **`18:34.1–18:55.3` (`21.2 s` continuous `< -48 dBFS`, median `-60.96 dBFS`; including `16.3 s` uninterrupted `< -55 dBFS` from `18:34.1–18:50.4`, median `-61.31 dBFS`):** **LONGEST CONTINUOUS AMBIENT QUIET STRETCH IN E10** (`wav08`), spanning the dark-blue pan over Mari's boxing trophy & framed certificate photo (`still26`) right up to her phone buzzing on the bed (`still28`).
- **`20:28.5–20:56.6` (clustered quiet spans, led by `7.1 s` at `20:28.5–20:35.6`, median `-59.94 dBFS`, and `3.0 s` at `20:52.1–20:55.1`, median `-61.54 dBFS`):** Envelops the static bedroom window (`strip09`, teardrop at `20:40.333`) and Mari curled under her quilt before her line snaps into absolute `2321.1 ms` digital zero (`wav09`).

### 3.5 Sound-Image Synchronization, Spatial Acoustics & Counterpoint
- **Telephone Acoustic Band-Limiting & Spatial Perspective (`wav12`, `wav09`):** Throughout the `19:00–20:03` phone call, vocal equalization rigorously tracks visual focalization—when cutting to Mari's dark bedroom, Lara's voice drops into narrow bandpass telephone-earpiece filtering; when cutting to Lara in the palace dome, Lara's voice opens into cavernous wet reverberation while Mari's voice compresses into tinny handset audio. When the line cuts dead (`20:04–20:11`, `wav09`), **seven rhythmic double-beep Japanese disconnect tones (`tu-tu...`)** tick mercilessly against dark quiet room tone (`-58` to `-60 dBFS`).
- **Music-Image Irony (`C9` vs. `strip10`):** `C9`'s gentle acoustic guitar and lyrical strings sustain undisturbed throughout the sea snake's `4.25 s` silent approach (`22:17.50–22:21.75`) behind an unaware, smiling Mari—refusing horror-stinger clichés—and only snap off *after* the bow splash subsides (`22:24–22:25`), weaponizing idyllic pastoral warmth as dramatic counterpoint.
- **Voice-Over-Black Separation (`14:18–14:22`, `20:56–20:58`):** Both of E10's emotional collapses strip away picture first, delivering disembodied vocal vulnerability (Luca's breath/whispers in `wav07`; Mari's `"Watashi... sabishigari nan ya kara!"` in `wav09`) suspended in pure black frames directly flanked by exact digital zeros.

---

## 4. Recurring Visual & Auditory Motifs and Structural Transformations

| Motif | Primary Occurrences (`MM:SS` & Asset Anchor) | Structural Transformation Across Episode 10 |
| :--- | :--- | :--- |
| **1. Cobalt-Blue 8-Point Starburst** | `00:01.5–00:13.75` (`strip01`) → `11:04.7` (`strip06`) → `14:14.7–14:16.0` (`strip07`) → `16:11.5`, `16:26.5`, `16:44.5` (`strip08`) → `22:27.75` (`strip10`) | Evolves across five functions: **(1)** mnemonic trauma pulse opening E10 (`strip01`), **(2)** miraculous hydro-botanical genesis (`strip06`), **(3)** sensory shock rupture into `6.76 s` black (`strip07`), **(4)** cosmic weapon/prophecy ignition leaving a solitary white star in pitch black (`16:44.5`, `strip08`), and **(5)** pure cobalt paratextual seal on the `つづく` cliffhanger (`strip10`). |
| **2. White/Pink Roses** | `11:05–11:19` (`strip06`) → `11:46` (`zoom05`) → `12:15` (`strip04`) → `13:50` (`still18`) → `14:10–14:13` (`strip07`) → `18:05` (`still24`) | Undergoes a **four-stage semiotic inversion**: **(1)** wondrous water-coalesced beauty around the monolith (`strip06`), **(2)** televised ecological mystery (`“真っ白の花”`, `zoom05`), **(3)** clean symbolic intrusion replacing TV anchors on a cobalt void (`still18`), and **(4)** **grotesque body-horror inversion** (`strip07`) where the identical golden-stamen macro composition morphs into a fleshy brown-yellow tadpole bulb opening a golden-ringed dark eye reflecting a tiny human silhouette (`14:13.00`). |
| **3. Monolith, Dagger & Toothed Jaws** | `00:34` (`still02`) → `07:10`, `07:29`, `07:49` (`strip11`) → `14:01` (`still21`) → `16:00–16:44` (`strip08`) | Visually links three vertical/enclosing silhouettes: the floating blade-shaped Lake Biwa monolith (escalating from distant aerial marker on `10月1日/2日` to looming close-up ridge on `10月3日` and sky-splitting blade over running Mari at `14:01`), the spiral-engraved silver prince's dagger (`16:00–16:25`), and the monumental metallic-blue toothed jaws framing Luca & Lara (`00:34` → `16:31`) before snapping shut over Luca (`16:35–16:44`). |
| **4. Clamshell, Fishbowl, Tank & Enclosed Water** | `00:15` (`still01`) → `06:16` (`still07`) → `06:20.5` (`strip05`) → `12:28` (`still15`) → `17:11.8` (`still34`) | Domestic and mythic vessels rhyme spatially: Lara curled inside the giant emerald clamshell (`still01`) echoes the goldfish in Mari & Lara's red-rimmed glass bowl (`still07`), the seven stressed medaka trapped inside the geometric `水質監視水槽` grid (`still15`), and the clamshell ghosted directly behind Lara inside Mari's living room (`still34`). |
| **5. Broken Communication & Signal Loss** | `02:38` (`still03`) → `05:14` (`still06`) → `06:29` (`still08`) → `07:17–07:25` (`still10`, `strip11`) → `18:57–20:11` (`still28`, `wav12`, `wav09`) | Smartphones recur across every act as instruments of asymmetric severance: Lara's desk phone displaying red `×` No Service (`still08`), worried calls from the bakery (`still10`) and dusk woods (`still32`), Luca staring silently at his dead screen by the bridge (`07:25`, `strip11`), and the `SIGA`-carrier midnight call (`still28`) collapsing into 7 unanswered disconnect tone pairs (`wav09`). |
| **6. OP / ED Cross-Narrative Rhymes** | `OP` (`02:53–04:23`, `cred01`–`cred03`) & `ED` (`22:30–24:00`, `cred06`–`cred13`) | OP's bright white-matted cel aesthetic, blue skies, scattering pink-white rose petals (`cred03`), and golden-sunlit domestic shadow bars (`cred02`) invert sharply in the ED's crimson/indigo fish skeletons, red coral cages (`cred07`, `zoom14`), circular underwater basin (`cred09`), and floating oval mirrors trapping characters (`cred08`)—directly echoing E10's palace coral cage (`06:20.5`), concentric clamshell floor (`still01`), and enclosed water motifs. |

---

## 5. 1080p Pixel-Verified Diegetic Text, Internalized Calendar Proofs, Identity Checks & E10 Credits

### 5.1 Diegetic Text, Props & Internalized 2026 (`令和8年`) Calendar Consistency
Direct 1080p zoom inspection proves that **every diegetic date prop in Episode 10 is mathematically locked to the real calendar of August–October 2026 (`令和8年`)**:

| Clock & Asset | Verified Native 1080p Transcription | Formal / Continuity Significance |
| :--- | :--- | :--- |
| `02:38` (`still03`, `zoom01`) | Officer back & chest vest: `滋賀県警 / POLICE` | Grounds nocturnal barricade explicitly in Shiga Prefectural Police jurisdiction. |
| `04:50` (`still04`, `zoom02`) | Date card: `三日後 / 9月30日`; Yellow sign: `[立]ち入り禁止` | Establishes `9月27日` as Day 0 (`+3 days = 9月30日`) and marks boundary trespass. |
| `05:14` (`still06`) | Rural shop fascia: `[特]産工房` / `うどんそば おみやげ 手作りみそ`; interior: `アイスクリーム`, `おみやげ`; pole sign: `そば・うどん / おみやげ` | Grounded Shiga roadside architecture framing Mari's solitary bicycle search. |
| `06:16` (`still07`, `zoom04`) | Wall *himekuri* tear-off calendar: `9月` / blue **`26`** / blue **`土曜`**; bookshelf spine: `チャンプ` | **2026 Proof #1:** Sept 26, 2026 is a **Saturday** (`土曜`, printed in Japanese calendar blue). Places Mari & Lara's sunlit fishbowl memory 4 days prior to `9月30日`. |
| `06:24` (`zoom03`) | Lanyard ID card: `滋賀県` / `琵琶湖博物館` / **`潮見 リサ`** (furigana `し お み`) / fine print: `この紙は琵琶湖のヨシを利用してつくられています` | Verifies Lisa's exact full kanji/katakana name (**Shiomi Lisa**) and Lake Biwa reed-paper museum credential (matching ED cooperation credit). |
| `06:29` (`still08`) | Smartphone status bar: greyed bars + red `×` (No Service), Wi-Fi `!`, ~40% battery; fireworks lock-screen wallpaper | Visualizes Lara's technological isolation inside the underwater/hidden realm. |
| `07:13–07:17` (`still09`, `still10`) | Bakery shift sheet: **`9/28 月`**, **`9/29 火`**, **`9/30 水`**, **`10/1 木`**, **`10/2 金`**, **`10/3 土`**; rows: `武佐`, `ララ` (`9/28–9/30` slashed out in red pen!), `石山`, `平田`, (`市辺` tiny on `still10`); yellow crate: `チーズケーキ`; wall calendar: **`10月`** (`1`=Thu, `3`=blue Sat, `4`=red Sun, `11`=red Sun, **`12`=red Mon** [Sports Day 2026]). | **2026 Proof #2:** Every weekday (`9/28 Mon`–`10/3 Sat`) and Monday `10/12` red national holiday aligns strictly with 2026. Employee surnames mirror Shiga railway/place names. |
| `07:46` (`still12`) | Wall *shikishi* autograph behind blond brother: **`よしやくんへ`** (`2016.2.2`) | Confirms spoken/colloquial reading **`Yoshiya`** for cast-credited **`祥弥`** (`zoom12`). |
| `11:46` (`zoom05`) | TV broadcast: **`10:45`** / `滋賀・近江八幡市 きょう` / badge `困惑` / `沖島周辺に異常現象 湖を覆う“謎の花”` / `生態系を脅かす事態に？` / bottom caption `“真っ白の花”` | Anchors ecological anomaly geographically at Okishima (`沖島`), Omihachiman City. |
| `11:58` (`still14`) | JR West LCD monitor: `A 普通 米原 ゆき` / `つぎは A 24 草津` / route strip `南草津 → 草津 → 栗東 → 守山 → 野洲 → 篠原 → 近江八幡 [八日市線] → 安土`; right LCD repeats `10:45` Okishima rose broadcast. | Real-world JR Biwako Line station sequence integrating regional transit realism with the escalating broadcast crisis. |
| `12:28` (`still15`) | Lab tank header plaque: **`水質監視水槽`** | Grounds medaka behavioral-stress bioassay tank (`琵琶湖環境科学研究センター` cooperation). |
| `13:31` (`still19`) | Fishing boat hull registrations: **`SG11-6175`**, **`SG11-6720`**, `SG11-6...` | Authentic `SG` (Shiga) small-vessel registration prefix. |
| `13:57` (`zoom06`) | Chain-link fence notice: `お願い / ボートが通行します / 駐車ご遠慮願います` | Grounded lakeside boathouse detail. |
| `17:20` (`zoom07`) | Living-room wall calendar: **`10月`** (`1`=Thu, `3`=blue Sat, `4`=red Sun, `11`=red Sun, `12`=red Mon) | **2026 Proof #3:** Identical Oct 2026 grid inside Mari's home. |
| `18:05` → `18:31` (`still24` → `still25`) | TV `still24`: **`8:04`** / `滋賀・近江八幡市 きょう` / `困惑` / `琵琶湖に異常現象 県は対策本部を設置`. TV `still25`: **`8:06`** / `滋賀・大津市 きょう` / **`速報`** / `琵琶湖に起きた異常現象 県は対策本部を設置` / caption **`臨時の航行制限を実施`**. | Advances real-time evening clock by 2 minutes across 26 seconds of domestic conflict while upgrading broadcast urgency from `困惑` to `速報` (prefectural press conference in Otsu). |
| `18:36–18:44` (`still26`, `zoom08`, `zoom09`) | Trophy plaque (`zoom08`): `第22回 全国U18 ジュニアボクシング大会 / 女子最優秀選手賞 /` **`2026(令和8)年8月23日`** `/ [??]川アリーナ` *(first two kanji soft in low blue light)* `/ 公益社団法人日本ボクシング連盟`. Framed photo certificate (`zoom09`): `賞状 / 女子バンタム級 優勝 /` **`大津 茉里 殿`** `/ 貴方は第二十二回全国U-18ジュニアボクシング大会において頭書の成績を収めたのでその栄誉を讃えこれを賞します /` **`令和八年八月二十三日`** `/ 公益社団法人日本ボクシング連盟`; backdrop `滋賀県 / BIWAKO`. | **2026 Proof #4:** Explicitly prints **`2026(令和8)年8月23日`** on both props and verifies Mari's full kanji name (**Ōtsu Mari**). |
| `18:57` (`still28`) | Smartphone screen: carrier **`SIGA`** / `着信` / `ララ` / `留守番電話 >` | Stylized regional carrier mark (`SIGA`) in nocturnal phone-call centerpiece. |
| `20:39` (`zoom10`, `strip09`) | Windowsill flower-vase cocoa tin: `チェ[リオ]` / `手作り[...]` / **`ココ[ア]`** (cocoa pods & kitchen illustration) | Direct pixel match to `株式会社チェリオジャパン` in ED `制作協力` (`zoom13`). |
| `21:05` (`still30`) | Date card: **`七日後 / 10月4日`** over Mari's house exterior (shattered/boarded upper-right bedroom window; balcony ceramic tanuki) | Bookends Card 1 (`三日後 / 9月30日`); exterior boarded window matches interior slats of `strip09`. |

### 5.2 Critical Visual Identity, Anatomical Left/Right & Speaker Verifications
Direct still and WAV verification resolved three high-risk misidentification traps:
1. **Horrified Split-Lit Close-Up at `14:13.67` (`strip07`) = LUCA (not Mari):** Blond hair, navy vest collar, diagonal dark face shadow, sweat bead directly following the macro amphibian-eye rose mutation (`14:13.00`)—strictly **Luca**, motivating his breakdown in the dark alley (`14:23–14:44`).
2. **Framed Boxing Certificate Photograph (`still26`, `zoom09`) = MARI on screen-left, LARA on screen-right:** In `still26`, **Mari** (in dark boxing singlet) stands on **screen-left** holding her medal in her right hand and trophy in her left arm, while **Lara** (in cream dress) stands beaming on **screen-right** holding up Mari's `大津 茉里 殿` championship certificate.
3. **Mari's Older Brother (`still12`, `zoom12`) = `祥弥` (Yoshiya):** Cast list (`zoom12`) credits **`祥弥`** (`CV: 大野智敬`), and his bedroom wall autograph (`still12`, `07:46`) explicitly spells his given name in hiragana as **`よしやくんへ`** (`Yoshiya`).
4. **Sea-Snake Ambush Orientation (`strip10`, `22:17.50–22:23.75`):** The snake rises on **screen-left** (behind Mari's anatomical **right shoulder** while she looks toward screen-left) and yanks her backward toward **screen-left** off the red boat's bow, producing the white water plume on the left side of the hull.

### 5.3 Zoomed-Pixel Verified E10 Staff, Cast, Theme & Local Cooperation Credits
All names below were read directly from native 1080p OP/ED stills (`cred01`–`cred03`, `cred06`–`cred10`, `cred13`) and zoomed crops (`zoom11`–`zoom14`):
- **Series Director (`cred01`, `04:08`):** 監督: **小出 卓史**
- **Music (`cred03`, `03:38`):** 音楽: **yuma yamaguchi** / 音楽プロデューサー: **水鳥 智栄子** / 音楽制作: **KADOKAWA**
- **OP Theme (`cred02`, `03:33`):** **「さよならララ」 いきものがかり** (`EPIC Records Japan`) — 歌: 吉岡 聖恵 / 作詞・作曲: 水野 良樹 / 編曲: 亀田 誠治 / 主題歌協力: 田坂 健太, 土岐 奈々
- **ED Theme (`cred10`, `23:23`):** **「Hearts Glow」 Hana Hope** (`Sony Music Labels`) — 作詞: Hana Hope, 小西裕子 / 作曲: Hana Hope, KEI_HAYASHI / 編曲: David Baron
- **Episode 10 Core Staff (`zoom11`, `22:33`):**
  - **脚本:** いぬいまい
  - **絵コンテ:** **小出卓史** *(Series Director storyboarded E10)*
  - **演出 (4):** 伊藤慎之助, 森 慶彦, 小里明花, 飯野慎也
  - **作画監督 (6):** 小柏奈弓, 秋竹斉一, 谷 紫織, 角田有希, 廣江啓輔, 永作友克 / **作画監督協力:** 長友かれん
- **Animation, Background, Compositing & Sound Production (`cred06`–`cred09`, `cred13`, `zoom14`):**
  - **原画 (`cred06`):** `Kinema citrus` (川瀬 蛍, 佐藤陽将), `ぎふとアニメーション` (吉武はつひ), `スタジオコロリド` (伊久美安里, 藤田理子), plus 31 credited individual key animators (including 小柏奈弓, 小里明花, 長友かれん, 三輪和宏, Saurabh Singh, Franziska van Wulfen, et al.).
  - **第2原画 (`cred07`):** `Kinema citrus` (6 names), `WIT STUDIO` (4 names), plus 8 individual animators (including Charlotte Reufly, Edouard Noizet, Taninna Bouzefrane).
  - **特殊効果 / 美術 / 背景 (`cred08`):** 特殊効果: 入佐芽詠美 / 美術監督補佐: 荒武明日香 / 美術設定: 藤野真里 / 背景: `スタジオPablo` (14 names), `SUNRISE arte` (5 names), `david production` (4 names).
  - **撮影 / 編集 / 音響 (`cred09`):** 撮影: `T2 studio` (上田 茜, 出水田和人, 佐々木景子) / ラインテスト: `REC Animation Factory`, `スタジオぴえろ`, `D.A.R.`, `スタジオoshima`, `4tune` / オンライン編集: `Imagica EMS` (大西邦侑, 桑原礼門) / 整音: **鶴巻慶典** / 音響制作: **サウンドチーム・ドンファン** / 音響制作担当: 有馬加奈子 / 録音スタジオ: `studio Don Juan`.
  - **制作進行 / 設定制作 / 制作管理 / 制作支援 (`cred13`, `zoom14`):** 制作進行: 清水 智 / 設定制作: 林 大至, 森山菜月 / 制作管理: 鳥枝太郎, 越石英一 / 制作支援: 佐渡順太, 大森璃帆, Jorge Herrera / 車両協力: 小松通商株式会社.
- **Episode 10 Cast (`zoom12`, `22:38`):**
  - ララ: 菱川花菜 / 茉里: 川石奈奈 / グレイス: 深見梨加 / ルカ: 村瀬 歩 / リサ: 津田美波 / コータ: 山本和臣 / ローワン: てらそままさき / ラウラ: 庄司宇芽香 / **祥弥**: 大野智敬 / 誠: 真殿光昭 / 江万: 住友七絵 / ウミヘビ: 勝 杏里 / アナウンサー: 上田佳耶 / オペレーター: 土井正昭 / 運転士: 野瀬育二 / 市役所職員: 新田京助 / 釣り人: 長谷川 禄.
- **Local Production Cooperation (`制作協力`, `zoom13`, `23:40`) — Verified 1-to-1 Diegetic Prop Links:**
  - **滋賀ロケーションオフィス** (regional locations across Omihachiman, Kusatsu, Okishima)
  - **滋賀県立琵琶湖博物館** → `zoom03` (`琵琶湖博物館 / 潮見 リサ` reed-paper lanyard ID)
  - **琵琶湖環境科学研究センター** → `still15` (`水質監視水槽` medaka tank)
  - **チーズケーキの店 アンデケン** → `still10` (`チーズケーキ` bakery crate & chef's cheesecake sleeve patch)
  - **株式会社チェリオジャパン** → `zoom10` (`チェ[リオ] / 手作りココア` tin vase on Mari's bedroom sill)

---

## 6. Four-Tier Epistemic Separation Matrix & Methodological Limits

### 6.1 Epistemic Separation Matrix

| Analytical Domain | Tier 1: Observable Formal Construction (Pixel / Sample Verified) | Tier 2: Production Convention (`[PROD-CONV]`) | Tier 3: Grounded Interpretive Function | Tier 4: Refused Speculative Directorial Intent |
| :--- | :--- | :--- | :--- | :--- |
| **Paratextual Omissions & Midpoint Cut** | Zero episode title card post-OP (`strip03`); direct hard picture cut at `12:15.00` with zero black frames (`strip04`) straddled solely by `990.91 ms` exact digital zero; zero NEP post-ED. | TV anime occasionally waives title cards or eyecatches to recover ~`10–15 s` of A/B narrative runtime (`[PROD-CONV]`). | Maintains unbroken atmospheric pressure across the OP → dome awakening and across the Lake Biwa rose bloom → ecological crisis escalation. | *Refused:* Claiming the director personally cut the title card or eyecatch to symbolize "Lara losing her identity" without production documentation. |
| **3-Day Aerial Monolith Repetition (`10月1日–3日`)** | Identical Lake Biwa aerial plate reused under `10月1日` (`still31`) and `10月2日` (`strip11`), then replaced by a low-angle monolith close-up on `10月3日` (`strip11`). | Bank background reuse across consecutive calendar interstitials economizes background paint load (`[PROD-CONV]`). | Establishes two days of suspended searching stasis before the `10月3日` proximity jump visually signals imminent narrative eruption. | *Refused:* Inferring budget exhaustion or schedule collapse solely from two identical bank cuts. |
| **Unscored Stretches & Ambient Floor (`18:24–21:16`)** | `2m52s` zero-score span verified on `wav08`, `wav12`, `wav09`; `21.2 s` continuous `-60.96 dBFS` room tone (`18:34–18:55`); `7` disconnect tone pairs (`20:04–20:11`); `2321.1 ms` exact digital zero (`20:58.57–21:00.89`). | Television sound-mix convention preserves low-level room tone under dialogue to prevent jarring acoustic "pumping" (`[PROD-CONV]`). | Contrasts suffocating domestic interiority against the episode's lush `2m37s` `C8` orchestral arc, amplifying raw vocal vulnerability and acoustic severance. | *Refused:* Attributing specific psychological instructions between director 小出卓史 and composer `yuma yamaguchi` regarding spotting decisions. |
| **Locked-Off Static Holds (`strip09`, `strip10`)** | `5.33 s` completely immobile windowsill frame (`20:36.00–20:41.33`) broken only by a `<0.5 s` falling teardrop (`20:40.333`); `4.75 s` static wide boat shot across the entire sea-snake drag (`22:19.75–22:24.50`). | Locked-off backgrounds with minimal single-layer effects (`teardrop`, `splash`) reduce layout and in-betweening overhead (`[PROD-CONV]`). | Maximizes graphic salience of minimal motion (the teardrop) and enforces cold observational shock when Mari vanishes from the red boat while warm `C9` guitar continues. | *Refused:* Claiming the static wide camera represents an omniscient "predator POV" or specific philosophical stance on fate. |
| **Cobalt-Blue Starburst & `つづく` Palette Unity** | Hyper-saturated cobalt blue recurs identically across `strip01`, `still02`, `strip06`, `still18`, `strip07`, `strip08`, and the `22:27.75` `つづく` card (`strip10`). | Standardized compositing color-script LUTs and reusable digital glow assets ensure visual cohesion across episodes (`[PROD-CONV]`). | Binds trauma memory, rose genesis, body-horror eye mutation, prophecy jaws, and the final cliffhanger into a single recognizable chromatic threat register. | *Refused:* Speculating on how E11–E12 will resolve the cobalt motif or asserting unverified allegorical color theories. |
| **Cross-Dissolve Match (`17:11.8`, `still34`)** | Mid-dissolve aligns palace cyan shafts (screen-right) with living-room shoji light/lamp while superimposing kneeling Lara over Mari's dining table during unbroken `C8` music. | Optical cross-dissolves are standard post-production compositing bridges (`[PROD-CONV]`). | Visually renders Lara's invisible presence at the exact center of the domestic rift Mari is fighting to defend. | *Refused:* Treating compositional alignment as proof of a supernatural telepathic link rather than formal montage juxtaposition. |

### 6.2 Methodological Scope & Sub-Second Sampling Transparency
- **Continuous AV Baseline (`1 fps` video + lossless stereo audio):** Working segments `E10_seg1`–`E10_seg4` provide continuous stereo audio and `1 fps` visual coverage—sufficient for macro-structure, lighting, blocking, and dialogue-audio mapping, but inherently blind to sub-second flashes (`<1 s`), 1–2 frame impact cuts, and fleeting micro-actions.
- **High-FPS & Sample-Exact Upgrades Executed:** All sub-second visual claims in this audit (`42–84 ms` impact blacks, neon-magenta slash, viscous black wipe, 3-burst trauma montage, rose metamorphosis, amphibian-eye pupil silhouette, `0.33 s` falling windowsill teardrop, rapid blade/jaws prophecy cuts, sea-snake coil drag, and cobalt `つづく` card) were upgraded via deterministic `-hwaccel cuda` `blackdetect`/`scdet` telemetry (`23.976 fps` native frame resolution) and `2–4 fps` GPU contact strips (`strip01`–`strip11`). All audio-silence and music-absence claims were verified at native `44.1 kHz` sample precision (`audio_metrics.json`, `wav01`–`wav12`).
- **Remaining Sub-Frame Limits:** Exact frame-level animation cadence (`1s` vs `2s` vs `3s` drawing exposure counts) inside `C2` combat (`01:17–02:04`) and `strip10` snake-coil strikes (`22:21.5–22:23.0`) would require native `23.976 fps` frame dumps rather than `4 fps` strips; accordingly, no drawing-exposure claims are asserted beyond observable motion continuity.
