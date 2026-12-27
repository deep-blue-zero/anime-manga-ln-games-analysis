---
artifact_type: independent_specialist_audit
specialist: Specialist C (Audiovisual Form & Directorial Construction)
series: Sayonara Lara (さよならララ)
episode: E11 — 第11話「魔女グレイス」
blind_order_achieved: true
freeze_state: FROZEN
clock_calibration: "MKV = ABEMA - 0.123 s (origin 00:00.000 MKV); FLAC = MKV + 0.000000 s (0 samples offset)"
primary_sources_used:
  - "E11_seg1_00m00s_06m10s.mp4 (chronological blind watch #1)"
  - "E11_seg2_06m00s_12m10s.mp4 (chronological blind watch #2)"
  - "E11_seg3_12m00s_18m10s.mp4 (chronological blind watch #3)"
  - "E11_seg4_18m00s_24m01s.mp4 (chronological blind watch #4)"
  - "[SubsPlease] Sayonara Lara - 11 (1080p) [D783C7EA].mkv (1440.250 s, 1920x1080, 23.976 fps)"
  - "ep11.complete-audio.flac (1440.124807 s, 44100 Hz, 16-bit stereo)"
  - "SL_ep11_screenshots/{manifest.csv, manifest_visual_dedupe_removed.csv, scene_index.csv} (read-only blind-spot audit)"
derived_assets_dir: "[external-av-audit-workspace]\\01_Working_Media\\E11\\spec_c\\"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# *Sayonara Lara* (さよならララ) — Episode 11 (第11話「魔女グレイス」)
# Specialist C: Audiovisual Form & Directorial Construction Audit

## 0. Verification Protocol, Clock Calibration & Provenance Ledger

### 0.1 Blind Chronological Perception & Isolation Attestation
- **Strict Blind Order Achieved (`blind_order_achieved: true`)**: All four continuous overlapping AV segments (`E11_seg1` → `E11_seg2` → `E11_seg3` → `E11_seg4`) were viewed and auditioned chronologically via `read_file` prior to reading any CSV index, running any FFmpeg/Python telemetry, or extracting high-fps strips/stills.
- **Effective Sampling Limits Honored**: Direct MP4 viewing provides ~1 fps visual sampling alongside continuous audio. All sub-second cut/motion/sync claims, chromatic flips, absent title-card verification, micro-silences, and tiny text/prop/credit transcriptions were independently verified through GPU NVDEC (`-hwaccel cuda`) high-fps contact strips (`2–6 fps`), full 1080p stills, zoomed crops, 20 lossless 16-bit 44.1 kHz WAV cue-boundary clips (`wav01`–`wav20`), and sample-exact PCM / GPU `blackdetect` + `scdet` telemetry.
- **Strict Isolation**: Zero reads of `02_Episode_Audits/`, `03_Provisional_Ledgers/`, `01_Working_Media/E11/diag|spec_a|spec_b|review/`, pre-existing prior-run files in `spec_c/`, `dialogue_index.csv`, earlier or later episodes, canonical ledgers, or external web sources. All staff/cast/song attributions derive exclusively from E11's own pixel-verified 1080p on-screen credits.

### 0.2 Deterministic Clock & Media Calibration
| Source Stream | Exact Duration | Stream Specs | Clock Offset vs. MKV |
| :--- | :--- | :--- | :--- |
| Primary 1080p MKV (`[SubsPlease] ... 11`) | `1440.250 s` (`24:00.250`) | `1920×1080`, `24000/1001` (`23.976`) fps, H.264 8-bit, AAC 44.1 kHz stereo | `0.000 s` (Reference Clock: **`MKV = ABEMA - 0.123 s`**) |
| Complete Lossless FLAC (`ep11.complete-audio.flac`) | `1440.124807 s` (`63,509,504` samples) | `44,100 Hz`, 16-bit PCM stereo | **`0` samples (`+0.000000 s`)** via FFT cross-correlation (`65–80 s`, `pcm_audit.py`) |

### 0.3 Session-Generated Derived Asset Manifest (`spec_c\`)
Pre-existing subdirectories/files from an earlier aborted run were ignored. All `127` verification assets created and directly inspected by this session reside in clean isolated targets:
- **`v2_strips\` (`8` high-fps GPU contact strips)**: `strip01_op_exit_02m35_02m39.jpg` (`6 fps`), `strip02_cobalt_shock_12m12_12m23.jpg` (`3 fps`), `strip03_witch_birth_12m54_13m06.jpg` (`3 fps`), `strip03b_strobe_aftermath_13m35_13m52.jpg` (`2 fps`), `strip04_fish_sakuga_19m58_20m15.jpg` (`2 fps`), `strip05_ending_climax_23m39_24m00.jpg` (`2 fps`), `strip06_star03_peak.jpg` (`4 fps`), `strip07_star09_peak.jpg` (`4 fps`).
- **`v2_stills\` (`43` full-1080p GPU stills)**: 12 prismatic star frames (`star01`–`star12`), 9 ring/hand frames (`ring01`–`ring07`, `ring06a/b`), 16 narrative props/dissolves (`prop01`–`prop16`), 5 Custom ED diegetic prop frames (`edprop01`–`edprop05`), and `tsuzuku_23m59s.jpg`.
- **`v2_crops\` (`12` zoomed 1080p crops)**: 7 low-contrast credit verification crops (`crop01`, `crop02a/b`, `crop03a/b`, `crop04`, `crop04b`) and 5 diegetic text/prop crops (`crop05`–`crop08b`).
- **`v2_credits\` (`38` assets)**: 2 full overview grids (`op_grid.jpg`, `ed_grid.jpg`), 16 OP credit frames (`op01`–`op16`), 18 Custom ED credit frames (`ed01`–`ed18`), `ed_flashback_22m59s0.jpg`, and `cpart_23m55s0.jpg`.
- **Lossless WAV boundary clips (`20` files)**: `wav01_00m00_00m14.wav` through `wav20_23m18_24m01.wav` (all 20 auditioned via `read_file`).
- **Deterministic Telemetry (`6` files)**: `pcm_audit.py`, `manifest_audit.py`, `e11_pcm_telemetry.json`, `e11_rms_250ms.tsv`, `e11_gpu_black_scdet.log`, `e11_scdet_black_summary.json`.

---

## 1. Macro-Architecture & Paratextual Deviations

Episode 11 radically restructures standard broadcast TV anime packaging to construct an unbroken, claustrophobic biographical tragedy framed by Mari's confrontation with Grace's magic mirror, concluding with an integrated narrative ED and an explosive C-part cliffhanger.

### 1.1 Major Paratextual Deviations (Pixel- & Sample-Verified)
1. **Zero Episode Title Card**: Verified at `6 fps` (`0.167 s` intervals) via `v2_strips\strip01_op_exit_02m35_02m39.jpg`. The OP title logo `さよならララ / Goodbye, Lara` holds through `02:36.83` (`op16`) and hard-cuts directly to dark water bordered by coral branches (`02:37.00`), followed by a single water droplet ripple (`02:38.00`) across `1.0788 s` of PCM digital zero (`02:36.494–02:37.573`). Not even a single sub-second episode title card (`魔女グレイス`) appears anywhere in the broadcast stream.
2. **Zero Mid-Episode Eyecatch**: No commercial bumper, logo card, or midpoint pause occurs anywhere in E11. The exact midpoint (`12:00–12:22`) is instead occupied by the episode's most violent formal rupture — the electric-cobalt chromatic inversion and tongue-severing shock (`12:13–12:21`).
3. **Hybrid Custom Narrative ED (`21:54.3–23:28.5`) — Zero Standard ED Bank**:
   - The ending theme `"Hearts Glow"` (credited `Hana Hope`) enters **early at `21:54.3`** out of a `-83.04 dBFS` near-silence hush (`21:53.0–21:54.25`) over Young Mari's cross pendant (`prop14`, `21:52`) — **6.2 seconds before** the first credit card appears (`22:01`, `ed01`).
   - Rather than cutting to a separate ED bank animation (note: **no `エンディングアニメーション` staff block exists** in E11's credits), the song scores two consecutive diegetic movements:
     - **Phase A (`22:00–22:45`)**: Custom-animated domestic timeline montage from the aquarium vantage of Grace-as-betta-fish, tracking Mari growing from elementary school through middle/high school until she catches Lara under the full moon (`22:32`, `ed06`) and shares baumkuchen with Lara (`22:36`, `ed08`).
     - **Phase B (`22:46–23:28.5`)**: White flash return to the present-day hidden chamber (`22:46–22:48`) where the magic mirror fractures and shatters around Mari's loafers while **spoken dialogue from Witch Grace (`22:50–23:18`) and diegetic glass-shatter SFX (`23:18–23:21`) overlap directly on top of the vocal track**, carrying all remaining staff/OP/cooperation/studio credits through `23:26` (`ed18`).
4. **Unscored Post-ED Epilogue (`23:28.5–23:44.5`) + Shock Cliffhanger C-Part (`23:45.0–23:58.5`)**: Following the final decay chord of `"Hearts Glow"` (`23:28.5`), `16.0 s` of unscored chamber silence carry Grace's final disembodied injunction (`掟ではなく、愛のために生きろ`) and the solitary crack of the last glowing pink mirror shard (`23:42.0`). At `23:44.8–23:45.2`, a white explosive flash triggers a `13.5 s` cliffhanger C-part (Lara transformed with a glowing pink mermaid tail; Rowan leaping from a shattered giant violet clam/throne with his trident; `製作 「さよならララ」製作委員会` & copyright overlaid at `23:53–23:57`, `cpart_23m55s0.jpg`).
5. **Silent Electric-Cobalt `つづく` End-Card (`23:58.5–24:00.125`) & Zero NEP**: No Next Episode Preview (`NEP`) exists. The episode terminates on a flat electric-cobalt card (`#0526D7`, `tsuzuku_23m59s.jpg`) bearing pale sans-serif `つづく` at bottom-right under `1.5997 s` (`70,547` samples) of absolute digital zero (`23:58.525–24:00.125`).

### 1.2 Calibrated Structural Timeline & Editing Pace (`scdet >= 15.0`)
| Section | MKV Clock | Duration | `scdet >= 15` Cuts | ASL (`s/cut`) | Dominant Visual / Sonic Regime |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Cold Open** | `00:00.0–01:07.0` | `67.0 s` | `7` | `9.57 s` | Deep-sea abyssal indigo; ring-hand silhouette; melancholic piano+strings -> Star #1 (`00:54.3`) -> unscored descent |
| **OP (`さよならララ`)** | `01:07.5–02:36.5` | `89.0 s` | `24` | `3.73 s` | Bright cyan/daylight kinetic montage + 4:3 analog cel insert (`02:22`); prismatic logo (`02:33`) |
| **Act 1: Mirror Chamber & Shipwreck Past** | `02:37.0–08:57.0` | `380.0 s` | `38` | `10.01 s` | Slowest contemplative rhythm: violet chamber (`02:38–03:22`) -> mossy sunken ship & triptych (`03:23–05:28`) -> Star #2 -> unscored King's funeral (`05:36–06:08`) -> Grace/Rowan debate & `08:35` throne dissolve -> lakeside water-pillar (`08:54`) |
| **Act 2: Storybook Surface, Courtship & Betrayal** | `08:57.0–12:22.0` | `205.0 s` | `51` | `4.02 s` | Fastest dramatic cutting: pastel narcissus meadow (`08:57–09:28`) -> `1.51 s` digital zero -> Rigmore whisper -> light-restoration fanfare & waltz (`09:45–10:30`) -> Elder warning & Melusine capital dissolve (`11:18`) -> scale reveal (`11:35`) -> **electric-cobalt shock (`12:13–12:21`)** |
| **Act 3: Witch Birth, Rigmore's Death & Rowan's Law** | `12:22.0–16:30.5` | `248.5 s` | `30` | `8.28 s` | Fragile music-box counterpoint (`12:23`) -> jaw-dagger metamorphosis (`12:55–13:05`) -> dark cavern carnage & low-luma abyssal swim (`13:36–13:51`) -> unscored dawn beach weeping & Rigmore's death (`13:55–15:11`) -> `1.41 s` digital zero -> Rowan's ruthless mermaid-law oath (`15:13–16:15`) -> booming mirror warning (`16:17–16:30`) |
| **Act 4: Lara's Foam, Betta Metamorphosis & Young Mari** | `16:30.5–21:54.3` | `323.8 s` | `45` | `7.19 s` | `9.59 s` blackout (`16:30–16:40`) -> mirror crack & Lara foam (`17:12–17:52`) -> Stars #10–#11 (`18:24`, `18:33.5`) -> Rowan sealed in webbed clam (`19:08–19:23`) -> **`20:00–20:15` betta-fish sakuga morph** -> shore despair & Star #12 over jaw-dagger (`20:42`) -> unscored sunset riverbank with Young Mari (`21:07–21:54`) |
| **Custom Narrative ED (`Hearts Glow`)** | `21:54.3–23:28.5` | `94.2 s` | `22` | `4.30 s` | Warm domestic fish-POV montage (`22:00–22:45`) -> white flash (`22:46`) -> fracturing chamber mirror & Mari's loafers (`22:47–23:28`) |
| **Post-ED Epilogue + C-Part + `つづく`** | `23:28.5–24:00.25` | `31.8 s` | `6` | `5.29 s` | Unscored chamber epilogue (`23:29–23:44`, last shard cracks `23:42`) -> explosive pink-tail/Rowan C-part (`23:45–23:58.5`) -> silent electric-cobalt `つづく` (`23:58.5–24:00.125`) |
| **Episode Total** | `00:00.0–24:00.25` | `1440.25 s` | `223` (`351` `>=10`) | `6.46 s` | — |

---

## 2. Visual Regimes, Cinematography, Blocking & Color-Lighting Architecture

Episode 11 deploys **five distinct, systematically bounded visual regimes** that partition historical strata, epistemic frames, and affective states without relying on title cards or exposition banners:

### 2.1 Five Visual Regimes
1. **Present-Day Hidden Chamber (`02:38–03:22`, `16:17–16:30`, `22:47–23:44`)**: Deep bruised violet, magenta backlighting, dark draped curtains with gold fleur-de-lis finials (`ed12`), pale coral-like branches creeping across a shallow floor pool, and a tall oval mirror glowing pink-white at center stage. Mari is consistently blocked small and back-turned against towering vertical drapery (`ed12`, `23:01.5`) or reduced to low-angle black tights and brown loafers surrounded by falling glass (`ed14`–`ed17`, `23:09–23:18`).
2. **Deep-Sea Historical Flashback (`00:00–01:07`, `03:23–08:52`, `09:43–10:04`, `12:22–13:51`, `15:16–16:15`, `17:13–20:05`)**: Rich painterly underwater teal, slate-navy, and mossy wood (shipwreck interior `04:04–05:27`), shifting to luminous emerald-cyan floor glow in Rowan's throne room (`prop05`, `08:40`) and sickly violet-indigo webbing inside Rowan's giant clam prison (`prop12`, `19:08`). Camera framing frequently uses **tilted Dutch angles** inside the sunken ship (`prop02`, `04:24`) and drifting zero-gravity buoyancy (floating books, hourglass, mug, oar, sea-moss) to visually materialize underwater spatial dislocation.
3. **Pastel Storybook Surface Realm (`08:57–09:28`, `10:05–12:12`)**: High-key luminous daylight, soft mint-green meadows crowded with white-and-yellow **narcissus blossoms** (`strip06`, `09:23.5`), flat crisp storybook linework, and warm Romanesque/Gothic vaulted stone corridors bathed in diagonal shafts of sunlight (`prop08`, `11:18`). Notice how the visual flatness and idyllic symmetry make the sudden invasion of shadows and the `12:13` chromatic rupture maximally jarring.
4. **Electric-Cobalt & Monochrome Trauma Space (`12:13–12:21`, bookended at `23:58–23:59`)**: At `12:13.3` (`strip02`), the muted stone arcade instantly strips away all realistic lighting and floods with hyper-saturated **electric cobalt blue** (measured median RGB `(15, 34, 222)`, hex **`#0F22DE`** in `star08_12m15s0.jpg`). Grace collapses into pure black silhouette, facial features flatten into stark graphic planes against solid cobalt (`12:16–12:21`), and every environmental spatial cue vanishes until the toothed jaw-dagger opens with a severed tongue (`12:21.3`). At the very end of the episode (`23:58.5–24:00.125`), the `つづく` end-card returns to the **near-identical electric cobalt** (measured median RGB `(5, 38, 215)`, hex **`#0526D7`** in `tsuzuku_23m59s.jpg`; channel delta `(-10, +4, -7)`).
5. **Warm Domestic Sunlit Montage (`21:07–22:45`)**: Entering on golden-orange sunset tones along the fenced riverbank (`prop13`, `21:29`), this regime softens lineweight, warms shadows into peach/amber/mint-green aquarium reflections (`edprop01`–`edprop04`), and adopts gentle handheld-like domestic compositions — culminating in the monumental luminous full moon silhouette (`ed06`, `22:32`) before the `22:46` white flash slams back into the violet chamber.

### 2.2 Framing, Staging & Key Formal Constructions
- **Architectural Symmetry as Trap (`12:12–12:15`, `strip02`)**: Grace is placed tiny at the exact horizontal center of an endlessly repeating 17-arch colonnade — isolating her geometrically moments before the background turns electric cobalt.
- **Inverted Subjective Framing (`09:21–09:22`, `star03_09m22s1.jpg`, `strip06`)**: Grace's amber eye fills the screen **upside-down** against bright meadow green right before Star #3 blossoms, destabilizing gravitational orientation at the instant she first gazes upon the human Knight.
- **Vertical Tilt Reveal (`23:52–23:57.5`, `strip05`)**: After Rowan leaps from the shattered purple shell (`23:48.5–23:51.5`), the camera executes a deliberate unbroken vertical tilt upward from Lara's glowing pink-scaled mermaid tail to her pale wide-eyed face, withholding her reaction until the final second before the hard cut to electric-cobalt `つづく`.
- **Optical-Prismatic Signature Across Paratext & Diegesis**: Both the OP title logo `さよならララ` (`op16`, `02:33.5`) and all clean 8-pointed star flashes share identical cyan/magenta/green chromatic edge-splitting — unifying the show's optical grammar across paratext and narrative.

---

## 3. Editing Rhythm, Match Dissolves & `blackdetect` Telemetry Audit

### 3.1 Three Structural Match-Dissolves
1. **Shipwreck Mast -> Grace Close-Up (`05:10–05:18`, `prop03`)**: Slow cross-dissolve bridging the sunken wooden hull's geometry into Grace's resolute gaze (missed by `manifest.csv`'s `7.56 s` gap `05:10.91–05:18.46`).
2. **Young Rowan -> King Rowan (`08:35`, `prop04` -> `prop05`)**: Seamless temporal match-dissolve carrying young Rowan (`土屋神葉`) into adult King Rowan (`てらそままさき`) slumped on the spiked purple coral throne while the elegiac strings/horn cue bridges smoothly underneath (`wav06`).
3. **Elder's Eyes -> Carved Twin-Tailed Melusine Capital (`11:16–11:19`, `prop08`)**: Graphic/conceptual dissolve linking the underwater `老婆`'s warning directly into a Romanesque carved stone column capital depicting a bare-breasted twin-tailed mermaid grasping both scaly tails (`prop08`) — visually translating merfolk taboo into human architectural iconography across continuous ominous contrabass ostinato (`wav09`).

### 3.2 `blackdetect` Telemetry Audit (`35` Intervals) — Separating Genuine Blackouts from Low-Luma False Positives
GPU `blackdetect` (`d=0.1:pix_th=0.10`) logged `35` dark intervals (`e11_scdet_black_summary.json`). Direct visual verification via `strip01`, `strip03b`, and `strip07` proved **critical differentiation** between intentional pure-black punctuation cards and dark-blue abyssal shots that dip below `pix_th=0.10`:

| Category | Exact MKV Intervals (`blackdetect`) | Duration | Verified Formal Status |
| :--- | :--- | :---: | :--- |
| **Genuine Black Punctuation / Lead-In** | `00:00.000–00:03.545` | `3.545 s` | Episode cold-open dark fade-in over piano/strings (`wav01`) |
| **Low-Luma Dark Water (NO Title Card)** | `02:37.032–02:38.200` | `1.168 s` | Dark water + coral foreground before droplet (`strip01`) |
| **Genuine Transition Blackouts** | `03:21.994–03:23.287` (`1.293 s`); `05:04.805–05:06.431` (`1.626 s`); `05:33.375–05:35.752` (`2.377 s`); `12:47.184–12:48.644` (`1.460 s`); `13:21.635–13:23.387` (`1.752 s`); `17:11.865–17:13.367` (`1.502 s`, `strip07`); `18:34.281–18:36.992` (`2.711 s`); `19:21.787–19:24.748` (`2.961 s`); `20:51.960–20:53.212` (`1.252 s`); `21:05.516–21:06.975` (`1.459 s`) | `1.25–2.96 s` | Narrative chapter / shock blackouts punctuation (several paired with Star chimes or `M3` hard score stops) |
| **Extended Narrative Blackout #1 (Confession)** | `09:29.069–09:33.991` | `4.922 s` | Contains **`1.5095 s` PCM digital zero** (`09:28.614–09:30.124`) followed by Rigmore's dry whisper in pure blackness (`ローワン…あなたを…愛してる`) before Star #4 (`09:34.0`) |
| **Extended Narrative Blackout #2 (Post-Death)** | `15:11.245–15:16.500` | `5.255 s` | Contains **`1.4066 s` PCM digital zero** (`15:11.375–15:12.782`) after Rigmore's final words, broken inside darkness by `15:12.8` chilling mechanical synth-pizzicato L-cut into Rowan's oath |
| **Extended Narrative Blackout #3 (Longest)** | `16:30.699–16:40.292` | **`9.593 s`** | Longest dark interval in E11; contains `-80.61 dBFS` quiet valley (`16:31.0–16:32.0`), then ghostly echoing underwater court voices over low abyssal rumble (`wav14`) |
| **Telemetry False-Positive Artifact (`strip03b`)** | 6 intermittent flags across `13:36.650–13:50.664` (`13:36.65–13:37.90`, `13:38.40–13:39.53`, `13:40.07–13:41.20`, `13:42.45–13:43.82`, `13:45.12–13:46.33`, `13:48.54–13:50.66`) | `14.0 s` span | **NOT strobe-blackouts!** `strip03b` proves continuous dark-navy abyssal ink/bubbles (`13:36.5–13:40.0`) followed by a tiny Witch Grace swimming left-to-right carrying Rigmore across an ultra-low-luma ocean floor (`13:40.5–13:50.0`) whose luminance hovers right on the `0.10` threshold. |

---

## 4. Focalization & Subjective Viewpoint Architecture

Episode 11 builds a three-tier nested focalization structure that progressively shifts the viewer's perceptual anchor:
1. **Outer Frame — Mari as Compelled Witness (`02:38–03:22`, `16:17–16:30`, `22:47–23:44`)**: Mari is physically bound to the magic mirror's spectacle. The booming disembodied command at `16:17–16:30` (`目を逸らすな。その鏡は見る者の心を試す。見届けろ、最後まで、全てを`) explicitly enforces non-averted viewing; when the mirror finally fractures (`22:50–23:25`), Mari's tearful reflection splits across jagged pink glass panes overlaid with Witch Grace's profile (`ed11`, `22:55.5`), visually collapsing witness and witnessed inside the same fractured surface.
2. **Inner Historical Focalization — Grace's Acoustic & Chromatic Dissociation (`12:13–12:21`, `13:27–13:35`)**:
   - At `12:13–12:21`, focalization locks violently into Grace's subjective trauma: realistic architectural lighting vanishes into electric cobalt (`#0F22DE`), the music hard-cuts, four muffled heartbeat thumps replace external sound, and the Knight's moving mouth emits **zero vocal sound** (`wav10`, `strip02`) — an audiovisual depiction of shock-induced acoustic dissociation broken only by the visceral wet slice of the tongue (`12:21.0`).
   - At `13:27–13:35` (`wav11`), chaotic mob carnage abruptly drops into an echoing solitary slow piano pulse over hollow muffled noise, marking a second subjective withdrawal during the massacre.
3. **Observational Betta-Fish Vantage in the Custom ED (`22:00–22:45`)**: Throughout the Custom ED montage, the camera repeatedly positions itself **with or behind the betta fish inside its aquarium/bowl** (`edprop01`, `edprop02`, `ed03`, `edprop04`, `ed07`), watching Mari eat, win a boxing trophy (`第1位`), read a newspaper (`JAH`), and catch Lara beneath the full moon — where the little glass fishbowl sits conspicuously on the pavement directly between Mari's feet (`ed06`, `22:32.0`) as silent witness to their first meeting.

---

## 5. Music Dramaturgy, Complete Cue Sheet & Sample-Exact Acoustic Audit

Scoring function scale: **`M0`** (incidental/ambient texture), **`M1`** (supportive emotional underline), **`M2`** (diagnostic/dramaturgic framing), **`M3`** (state-changing formal pivot, abrupt entrance/cutoff, or structural collision).

### 5.1 Complete Lossless-Verified Music Cue Sheet & Unscored Stretches
| Cue # | MKV Clock | Function & Status | Instrumentation / Acoustic Profile & Exact Sync Anchor (WAV Verified) |
| :--- | :--- | :--- | :--- |
| **C01** | `00:00.6–00:54.3` | **M1** Nondiegetic | Melancholic slow solo piano + sustained low strings over abyssal narration (`wav01`–`wav02`); terminates cleanly on **Star #1 chime (`00:54.3`)**. |
| *Gap 1* | `00:55.0–01:07.0` | **Unscored** | Abyssal bubbles and low ocean rumble (`wav02`), hard-cutting into `0.5136 s` digital zero (`01:07.032–01:07.545`). |
| **OP** | `01:07.55–02:36.49` | **Paratextual** | Opening theme `「さよならララ」` (`いきものがかり`, vocal `吉岡聖恵`); exits cleanly into `1.0788 s` digital zero (`02:36.494–02:37.573`, `wav03`). |
| *Gap 2* | `02:37.6–03:04.5` | **Unscored** | Solitary water droplet (`02:38.0`), faint slither/cavern footsteps (`wav03`). |
| **C02** | `03:05.0–04:04.0` | **M1 -> M2** Nondiegetic | Ethereal floating synth pad enters on `魔法の鏡` (`03:05.0`), pivoting at `03:19–03:22` across the `03:22` blackout into taut low plucked/pulsing strings (`wav03`–`wav04`). |
| *Gap 3* | `04:04.0–04:22.0` | **Unscored** | Underwater shipwreck creaks & quiet buoyancy as Grace and Rigmore inspect the mossy Annunciation triptych (`prop01`, `wav04`). |
| **C03** | `04:22.0–05:28.0` | **M1** Nondiegetic | Poignant solo piano enters inside the shipwreck cabin (`04:22.0`), gradually swelling with warm strings through `05:27`; cut by **Star #2 chime (`05:28.0`)** + blackout gasp (`05:33–05:35`, `wav04`–`wav05`). |
| *Gap 4* | `05:36.0–06:08.5` | **Unscored (`32.5 s`)** | **Zero melodic BGM for the King's funeral** (`ring02`): only cavernous underwater rumble/drone and hushed mourning ambience (`wav05`). |
| **C04** | `06:09.0–09:04.5` | **M1 -> M2** Nondiegetic | Solitary melancholy piano enters along the castle avenue (`06:09.0`, `wav05`), expanding into somber orchestral strings + solo horn across Grace and Rowan's debate (`08:11–08:42`, `wav06`), smoothly bridging the **`08:35` Rowan match-dissolve** (`prop04`->`prop05`), thinning to spare high tolling piano chords over the lakeside water-pillar (`08:50–09:04`, `wav07`) and fading cleanly at `09:04.5`. |
| *Gap 5* | `09:05.0–09:28.6` | **Unscored (`23.6 s`)** | Crisp pastoral meadow breeze, birdsong, and grass footsteps (`wav07`); pierced at **`09:22.0–09:22.5`** by **Star #3 chime** over Grace's upside-down eye, followed by Grace's hushed `美しい…` (`09:26–09:28`). |
| *Zero + Gap 6* | `09:28.6–09:44.9` | **Digital Zero -> M3 Chimes** | **`1.5095 s` exact PCM digital zero (`09:28.614–09:30.124`)** -> Rigmore's dry whisper in pure blackness (`09:30.1–09:33.5`, `ローワン…あなたを…愛してる`, non-zero pauses `-72.76/-65.75 dBFS`) -> **Star #4 chime + magic swirl (`09:34.0`, M3)** -> **Star #5 chime (`09:39.0`)** -> jubilant underwater crowd (`09:42–09:45`, `wav07`). |
| **C05** | `09:45.0–10:04.0` | **M2 -> M3** Nondiegetic | Triumphant orchestral light-restoration fanfare (sweeping harp, shimmering strings, warm brass/woodwinds) peaking on the Elder's proclamation (`10:00–10:03`, `wav07`–`wav08`). |
| **C06** | `10:04.5–10:30.5` | **M2** Nondiegetic | Seamless transition into a lilting romantic chamber waltz (pizzicato/harp, warm strings, celesta) scoring Grace and the Knight's courtship (`wav08`). Notably, **Star #6 chime (`10:21.5–10:23.0`) rings *inside* the waltz without interrupting it**. |
| **C07** | `10:31.0–11:07.5` | **M1/M2** Nondiegetic | Stately glowing harp + sustained high strings under Rowan's reflection (`wav08`). |
| **C08** | `11:08.0–11:35.0` | **M2** Nondiegetic | Low ominous contrabass/cello ostinato + agitated tremolando violins under the Elder's warning, bridging the `11:18` stone Melusine dissolve (`prop08`); **halted sharply by Star #7 piercing dark metallic chime (`11:35.0`, M3)** (`wav09`). |
| **C09** | `11:36.0–12:13.0` | **M2 -> M3 Cutoff** Nondiegetic | Cold dissonant sustained strings + sparse bass as the Knight recoils (`11:37–11:46`), escalating into frantic dissonant string climax under `私は人間だ！` / `醜い化け物め！` (`12:06–12:12.5`) -> **`12:13.0` HARD MUSIC CUT (M3)** synchronized to the electric-cobalt flip (`wav09`–`wav10`). |
| *Gap 7 (Shock)* | `12:13.0–12:22.9` | **Unscored Subjective Vacuum** | 4 rapid muffled heartbeat thumps (`12:14.2–12:15.2`, containing **`22.9 ms` micro-zero `12:14.997–12:15.020`** at Star #8 on cobalt) -> hollow reverberant metallic vacuum with **zero speech** while the Knight's mouth moves (`12:15.5–12:20.5`) -> visceral wet slice/tear SFX (`12:21.0`, severed tongue) -> Rigmore's gasp (`12:22.2`, `wav10`). |
| **C10** | `12:23.0–12:55.0` | **M2 Counterpoint** Nondiegetic | Delicate sparse music-box/celesta + high piano enters at `12:23.0` in fragile ironic counterpoint while aggressive mob shouts erupt in the distance (`12:28–12:34`), accelerating into cascading dissonant piano/harp runs (`12:51–12:54.5`, `wav10`–`wav11`). |
| **C11** | `12:55.0–13:26.5` | **M3 Metamorphosis & Carnage** Nondiegetic | **`12:55.0–12:56.5` explosive magical boom/gong + crystalline blast** launches cavernous choir/brass/organ roar + jagged descending chromatic piano (`12:56–13:04`) -> brief cave-drip trough (`13:05–13:09`) -> ominous low brass swell (`13:11+`) -> full percussion/strings/choir carnage climax (`13:17–13:26`, `wav11`). |
| **C12** | `13:27.0–13:36.0` | **M3 Subjective Drop** Nondiegetic | Abrupt acoustic withdrawal to an echoing solitary slow piano chord ostinato over muffled aftermath; broken violently by **`13:36.0` smash SFX** (`wav11`). |
| **C13** | `13:38.0–13:54.5` | **M1** Nondiegetic | Tender high-register solo piano/harp melody entering over dark-abyssal swim (`リグモア…`, `13:44`, `wav11`). |
| *Gap 8* | `13:55.0–15:11.3` | **Unscored (`76.3 s` — Longest Narrative Silence of BGM!)** | Completely unscored coastal dawn sequence (`wav12`–`wav13`): hollow sea breeze (`13:55–14:02`), crisp seagulls & gentle surf under Grace's hysterical sobbing (`私は大馬鹿者だ！`, `14:12–14:14`), continuing through Rigmore wiping Grace's tear (`ring06a`), Rigmore's ringed left hand slipping onto Grace's feathers (`ring06`, `14:58`), and Rigmore's dying `私たちの…夢は…` (`15:05–15:11.3`). |
| *Zero* | `15:11.375–15:12.782` | **Digital Zero (`1.4066 s`)** | Exact `62,032`-sample digital silence inside the `5.255 s` post-death blackout (`15:11.245–15:16.500`, `wav13`). |
| **C14** | `15:12.8–16:15.0` | **M3 L-Cut -> M2** Nondiegetic | **Chilling mechanical/stuttering high synth-pizzicato + dark bass drone enters INSIDE pure blackness (`15:12.8`)**, relentlessly driving Rowan's reverberant hatred oath and mermaid-law decree (`15:35–16:14.5`) until **`16:15.0` massive trident shockwave slam hard-cuts the score** (`wav13`–`wav14`). |
| *Gap 9* | `16:15.5–17:51.9` | **Unscored (`96.4 s` — Longest Overall Unscored Span)** | Eerie cavern resonance + faint ominous swell (`16:25–16:29`) under booming mirror voice -> **`9.593 s` blackout (`16:30.7–16:40.3`, valley `-80.61 dBFS`)** -> ghostly echoing court voices -> Witch Grace's dry `愚かな人魚の物語の結末を` (`17:08–17:11.5`) -> **Star #9 metallic bell (`17:12.0`)** -> rising bubbles (`17:14–17:17`) -> wind surge (`17:19–17:22`) -> crystalline shatter-slash (`17:24–17:26`, `prop11`) -> eerie whistling cavern ambience as `ウミヘビ` speaks with Grace (`17:27–17:51.9`, `wav14`–`wav15`). |
| **C15** | `17:52.0–18:35.0` | **M2/M3** Nondiegetic | Sweeping poignant solo piano chords + surging tragic strings enter cleanly right before `ララ…お前は自分の命を捨ててでも…` (`17:52.5`, `wav15`); **Star #10 (`18:24.0`)** drops cue into floating sustained strings + harp (`愛のために、生きることさえできれば`); **Star #11 (`18:33.5`)** + whispered `グレイス…` (`18:35`, `wav16`). |
| **C16** | `18:41.0–19:23.0` | **M2 -> M3 Cutoff** Nondiegetic | Dark brooding strings/low bass enter under Grace's resolute vow (`まだだ。終わらせはしない`, `18:41`, `wav16`), escalating into tense choral/organ sustain under Rowan's clam monologue (`19:15–19:22`) -> **`19:23.0` massive thud/slam SFX hard-cuts the score** (`wav17`). |
| **C17** | `19:25.5–21:06.5` | **M2 -> M3 Cutoff** Nondiegetic | Ominous pulsing dark strings + bass enter as `ウミヘビ` rushes in (`19:25.5`, `wav17`), propelling the `20:00–20:15` betta-fish transformation and sweeping into tragic solo piano + strings climax (`なぜここまで来たんだ！`, `20:55–21:05`) -> **`21:06.5` abrupt M3 score drop-out** on gasp/shimmer (`wav18`). |
| *Gap 10* | `21:07.0–21:54.2` | **Unscored (`47.2 s`)** | Natural sunset riverbank ambience (soft breeze, flowing water, grass rustle) under Young Mari's Kansai lines (`動いた…あ…生きてた` `21:13–21:19`; `大丈夫。まだ死なんでいいで` `21:48–21:53.0`), dropping to **`-83.04 dBFS` near-silence** (`21:53.0–21:54.25`) over her cross pendant (`wav18`–`wav19`). |
| **ED** | `21:54.3–23:28.5` | **M3 Hybrid Narrative ED** | `「Hearts Glow」` (`Hana Hope`) enters dry a cappella out of `-83.04 dBFS` stillness (`21:54.3`, `wav19`), scoring both domestic fish-POV montage (`22:00–22:45`) and chamber mirror-shattering (`22:47–23:28.5`, overlaid with Grace's dialogue & `23:18–23:21` glass-cracking SFX), decaying cleanly on final chord (`23:25.5–23:28.5`, `wav20`). |
| *Gap 11* | `23:28.5–23:44.7` | **Unscored (`16.2 s`)** | Post-ED silent chamber epilogue: Mari's sobbing (`23:26–23:32`), Grace's reverberant `ララ…マリ…掟ではなく、愛のために生きろ` (`23:29–23:41.5`), and **sharp solitary glass crack (`23:42.0`)** as final pink shard splits & goes dark (`wav20`, `strip05`). |
| **C18 (C-Part)** | `23:44.8–23:58.5` | **M3 Shock Cliffhanger** Nondiegetic | Massive explosive shatter-crash (`23:44.8–23:45.2`) launches `13.5 s` screeching industrial/metallic resonance + cavernous sub-bass rumble + rising high-pitched harmonic whine across Lara's pink tail & Rowan's leap (`wav20`). |
| *Zero* | `23:58.525–24:00.125` | **Digital Zero (`1.5997 s`)** | Hard cutoff to absolute digital silence over solid electric-cobalt `つづく` card (`wav20`, `tsuzuku_23m59s.jpg`). |

### 5.2 Complete Sample-Exact PCM Digital-Zero Census (`>= 10 ms`) vs. Non-Zero Quiet Floor
Measured directly on `ep11.complete-audio.flac` (`44,100 Hz`, 16-bit stereo; `pcm_audit.py` -> `e11_pcm_telemetry.json`). Total exact digital zero across E11 (`>= 10 ms` runs): **`302,133` samples = `6.8511 s`** (`7` runs total):

| # | MKV / FLAC Timestamp | Duration (`s`) | Exact Samples | Formal / Narrative Function |
| :-: | :--- | :---: | :---: | :--- |
| **1** | `00:00.000–00:00.579` | `0.5792 s` | `25,541` | Episode head lead-in (`[PROD-CONV]` broadcast buffer) |
| **2** | `01:07.032–01:07.545` | `0.5136 s` | `22,649` | Cold-open abyss -> OP clean boundary |
| **3** | `02:36.494–02:37.573` | `1.0788 s` | `47,574` | OP tail -> dark water droplet (confirms zero title-card stinger) |
| **4** | `09:28.614–09:30.124` | **`1.5095 s`** | `66,570` | **Dramatic structural void #1**: hard drop after Grace's `美しい…` right before Rigmore's whisper in blackness |
| **5** | `12:14.997–12:15.020` | **`0.0229 s`** | `1,011` | **Sub-frame acoustic rupture**: `22.9 ms` digital zero right inside the `-75.57 dBFS` heartbeat valley (`12:14.25–12:15.00`) aligned to **Star #8 blooming on electric cobalt** (`star08_12m15s0.jpg`) |
| **6** | `15:11.375–15:12.782` | **`1.4066 s`** | `62,032` | **Dramatic structural void #2**: post-death silence after Rigmore's final words inside `5.255 s` blackout, shattered by `15:12.8` synth-pizzicato L-cut |
| **7** | `23:58.525–24:00.125` | **`1.5997 s`** | `70,547` | **Dramatic structural void #3**: abrupt mute cutting off C-part drone onto silent electric-cobalt `つづく` card |

**Key Non-Zero Quiet Valleys (`< -55 dBFS`, retaining live room-tone/ambience floor rather than digital mute)**:
- `05:35.25–05:35.75` (`-56.94 dBFS`): transition into unscored King's funeral.
- `09:15.25–09:15.75` (`-55.16 dBFS`) & `09:17.75–09:18.75` (`-55.39 dBFS`): pastoral stillness before Star #3.
- `09:30.75–09:31.50` (`-72.76 dBFS`) & `09:32.25–09:32.75` (`-65.75 dBFS`): breathable live silence between Rigmore's whispered phrases in darkness.
- `12:14.25–12:15.00` (`-75.57 dBFS`): shock trough framing the `22.9 ms` micro-zero at Star #8.
- `16:31.00–16:32.00` (`-80.61 dBFS`): live abyssal threshold inside the `9.593 s` blackout (`16:30.7–16:40.3`).
- **`21:49.50–21:54.25` (`-60.74`, `-65.23`, bottoming at `-83.04 dBFS` during `21:53.00–21:54.25`)**: deepest non-zero dramatic hush in E11, preparing `"Hearts Glow"`'s unaccompanied vocal entry at `21:54.3` over Mari's cross pendant.

---

## 6. Recurring Visual & Auditory Motifs Census

### 6.1 Complete 12-Instance Prismatic 8-Pointed Star Census (+ Corrupted & OP Variants)
Every occurrence in E11 was individually extracted and verified (`v2_stills\star01`–`star12`, `strip02`, `strip03`, `strip06`, `strip07`, `op03`, `op14`):

| # | Exact Peak MKV Clock | Ground / Visual Context | Auditory Pair | Reuse / Variation Notes |
| :-: | :--- | :--- | :--- | :--- |
| *OP-A* | `01:20.5` (`op03`) | Silhouette holding prismatic star in palm | OP song | Paratextual prototype |
| *OP-B* | `02:16.5` (`op14`) | Giant prismatic starburst erupting from Lara's chest | OP song | Paratextual climax |
| **1** | `00:54.3` (`star01`) | Pure black field | Bright crystalline chime | Ends cold-open BGM `C01` |
| **2** | `05:28.1` (`star02`) | Pure black field | Resonant chime | Ends shipwreck cue `C03` -> King's death/funeral |
| **3** | `09:22.5–09:23.25` (`strip06`) | Pure black -> contracts to cyan-core star over narcissus meadow | Bright chime cutting birdsong | Follows Grace's upside-down eye (`09:22.1`) |
| **4** | `09:34.1` (`star04`) | Pure black field | Chime + magic swirl (`M3`) | Breaks Rigmore's whispered confession blackness |
| **5** | `09:39.1` (`star05`) | Pure black field | Chime | Immediately precedes underwater light restoration (`[PROD-CONV]` identical cel geometry to Star #4 & #7) |
| **6** | `10:22.1` (`star06`) | Pure black field (larger scale) | Chime *inside* continuous waltz | Only star embedded mid-cue without stopping BGM (`C06`) |
| **7** | `11:35.2` (`star07`) | Pure black field | **Piercing dark metallic chime** | Halts contrabass ostinato (`C08`) on scale reveal |
| **8** | **`12:15.0–12:15.67`** (`star08`, `strip02`) | **Solid electric cobalt `#0F22DE`** (4-point -> 8-point) | **`22.9 ms` digital micro-zero** inside muffled heartbeats | Unique cobalt-ground shock variant; ZERO chime! |
| *Var-9* | `12:56.0–12:58.0` (`strip03`) | Dark water / crouched Grace | Explosive magical boom/gong (`M3`) | **Corrupted vermilion-and-white 8-pointed starburst** + ribbon vortex birthing Witch Grace |
| **9** | `17:12.5–17:13.25` (`strip07`) | Pure black -> contracts to green-cyan star over sea-foam stone | Resonant metallic bell/chime | Pivots from Witch Grace's mirror frame to Lara's dissolution |
| **10** | `18:24.1` (`star10`) | Pure black field | Bright shimmering glissando chime | Drops `C15` into floating sustained strings (`愛のために…`) |
| **11** | `18:33.5` (`star11`) | Pure black field (large scale) | Resonant chime -> whispered `グレイス…` | Exact asset geometry match to Star #6 (`46,755` vs `46,871` B) |
| **12** | **`20:42.1`** (`star12`) | **Rippled reflection in shallow blue water over blood-stained jaw-dagger** | Continuous tragic strings (`C17`) | Only diegetic water-distorted reflection variant — visually fusing the light motif directly onto the instrument of mutilation |

### 6.2 Secondary Recurring Motifs (1080p Pixel-Verified)
- **Braided-Gold Oval Ring (Navy + Crimson Crescent Stone)**: Appears across **both OP and main narrative**, with exact finger-placement tracking:
  - `01:10.5` (`op01`): Left hand **middle finger** cupping glowing blue orb.
  - `00:07.0` (`ring01`): Right hand **middle finger** held up against dark spires.
  - `07:16.0` (`ring03`): **Middle finger** gripping green shipwreck timber.
  - `14:58.0` (`ring06`): Dying Rigmore's **left ring finger** slipping down onto Witch Grace's dark-blue feathered/scaled cloak (distinct from the late King's circular cerulean compass/eye signet at `05:37`, `ring02`).
  - `17:55.0` (`ring07`): Abandoned on gray stone surrounded by pinkish-white sea foam (Lara's foam), stone reflecting tiny green points of light.
- **White Narcissus Flower**: Unifies the OP (`op_grid` `k=24, 29, 30`), the idyllic pastel meadow (`09:04–09:24`, `strip06`), and **Witch Grace's own hair ornament** in the present-day chamber (`prop15` `22:48`, `prop16` `23:35`: 6-petal white narcissus with yellow cup pierced by three upright pink-tipped quills).
- **Fish-Jaw Dagger**: First echoed formally in Rigmore's oval gold hair-clasp with a black serrated vertical cleft (`prop02`, `04:24`; `ed_flashback_22m59s0.jpg`, `22:59`), materialized as the serrated fish-head blade slicing Grace's tongue (`strip02`, `12:21.3`), holding a glowing golden orb between its teeth (`prop09`, `12:35`), triggering Grace's witch metamorphosis (`strip03`, `12:55`), and reappearing blood-streaked beneath the rippled Star #12 reflection (`star12`, `20:42.1`).
- **Dual Voice Casting as Metamorphic Marker**: Verified in `edprop01` cast credits — both Grace (`小倉 唯` -> `深見梨加` across `12:55`) and Rowan (`土屋神葉` -> `てらそままさき` across `08:35`) undergo irreversible voice-actor handoffs synchronized to their formal/visual transformations.

---

## 7. Epistemic Separation Matrix: Observable Construction vs. `[PROD-CONV]` vs. Interpretive Function vs. Refused Speculation

| Phenomenon | Observable Formal Construction | Production Convention (`[PROD-CONV]`) | Grounded Interpretive Function | Refused Speculative Intent |
| :--- | :--- | :--- | :--- | :--- |
| **Prismatic 8-pointed stars (`star01`–`star11`)** | Centered white 8-pointed star with cyan/magenta/green chromatic edges on black (`10` times) or cobalt (`12:15`). | Identical frame geometry/byte profiles across `star04/05/07` and `star06/11` prove a **reusable digital effects bank** deployed economically as scene/beat punctuation. | Establishes an instantly legible audiovisual leitmotif linking luminous aspiration, revelation, and catastrophe—making the cobalt (`#8`) and watery jaw-dagger (`#12`) deviations stand out as structural corruptions. | Refused: claiming every reuse timestamp encodes a hidden mathematical numerology or bespoke frame-by-frame hand-drawn redraw. |
| **Low-luma abyssal swim (`13:40–13:50`, `strip03b`)** | Tiny Witch Grace figure translating slowly left-to-right across near-black underwater BG; held facial profiles (`13:50.5`). | Classic TV anime limited-animation economy (`[PROD-CONV]` held figure translation across static dark BG) conserving key-animation budget right before/after effects bursts. | Sustains elegiac aftermath pacing after the massacre while keeping the frame visually oppressive and claustrophobic before the dawn beach cut. | Refused: asserting `blackdetect` flags here were deliberate subliminal strobe-flashes (disproved by `strip03b`). |
| **Animation Density Spikes (`12:56–13:04` & `20:00–20:15`)** | High-frame-rate fluid effects ribbons (`strip03`) and full morphing shadow-wave -> mid-air betta fish -> water-crown splash (`strip04`). | Concentrated `sakuga` allocation (`原画` list includes 22+ domestic/international animators, `ed03`) reserved specifically for irreversible physical metamorphoses, offsetting static dialogue holds elsewhere. | Visually authenticates Grace's two bodily transformations (mermaid -> witch; witch -> betta fish) as kinetic ruptures breaking the slower `8–10 s` ASL stillness of surrounding scenes. | Refused: attributing specific uncredited cuts to individual animators on `ed03` from external sakuga databases. |
| **Electric-Cobalt Bookend (`12:15` `#0F22DE` vs `23:59` `#0526D7`)** | Saturated electric cobalt replaces realistic lighting during mutilation shock (`12:13–12:21`) and returns identically as the silent `つづく` end-card (`23:58.5–24:00.125`). | Flat solid-color background fills are production-economical (`[PROD-CONV]`), yet replacing the standard NEP/bright card with exact cobalt + `1.60 s` digital zero is a non-default editorial construction. | Formally binds the episode's final cliffhanger paralysis back to its mid-episode trauma rupture without verbal commentary. | Refused: claiming external painterly homage (e.g., naming Klein or specific film directors) absent primary production documentation. |
| **Rigmore's Hair-Clasp (`04:24`) vs. Jaw-Dagger (`12:21`)** | Gold oval clasp with black vertical jagged/zigzag fissure (`prop02`, `22:59`) shares visual geometry with the serrated jaw-dagger (`prop09`). | Recurring prop/costume design vocabulary under single Guest Character Designer (`中村真由美`) & Prop Designer (`川瀬 蛍`). | Creates an observable visual rhyme between Rigmore's adornment and the weapon that destroys Grace's voice. | Refused: declaring Rigmore's hair-clasp is diegetically the same object or claiming deliberate foreshadowing intent beyond observable graphic resemblance. |

---

## 8. Automated Screenshot Bundle Blind-Spot Audit (`SL_ep11_screenshots\`)

Audited strictly read-only against `manifest.csv`, `manifest_visual_dedupe_removed.csv`, and `scene_index.csv` (calibrated to MKV clock):

### 8.1 Quantitative Sampling & Visual-Dedupe Telemetry
- **Total automated captures**: `1,071` (`699` kept in `manifest.csv`; `372` purged in `manifest_visual_dedupe_removed.csv` = **`34.73%` visual-dedupe removal rate**).
- **Shot-change retention**: `0` pure `shot_change` rows removed, but **`9` composite `*+shot_change` rows were purged** by visual deduplication.
- **`scene_index.csv` macro-collapse errors (`16` automated scenes)**:
  - **`S02` (`01:06.984–05:38.630`, `271.646 s`)**: Collapses the entire OP (`01:07.5–02:36.5`), absent title card, violet mirror chamber (`02:38–03:22`), shipwreck & Annunciation triptych (`03:23–05:28`), and Star #2 -> King's funeral onset into one monolithic scene.
  - **`S07` (`09:43.333–12:17.863`, `154.530 s`)**: Merges light restoration, courtship waltz, Elder warning + Melusine dissolve, and scale discovery, then **severs the electric-cobalt trauma sequence right in half** at `12:17.863`.
  - **`S14 -> S15` (`22:00.529`)**: Misses the true structural Custom ED onset (`"Hearts Glow"` enters **6.2 seconds earlier** at `21:54.3` over Mari's cross pendant).
  - **`S16` (`23:18.941–24:00.250`, `41.309 s`)**: Lumps the tail of the Custom ED, the `16.2 s` unscored chamber epilogue, the `23:45` C-part shock cliffhanger, and the silent electric-cobalt `つづく` card into one undifferentiated scene.

### 8.2 High-Impact Uncaptured Gaps & Visual-Dedupe Casualties
| Blind-Spot Class | Exact MKV Timestamp / Gap | Missed Formal / Narrative Event Verified in Primary Media |
| :--- | :--- | :--- |
| **Uncaptured Gap** | `00:54.3` (`7.21 s` gap) | **Star #1** prismatic flash & cold-open score cutoff |
| **Uncaptured Gap** | `05:10.91–05:18.46` (`7.56 s` gap) | Shipwreck mast -> Grace match-dissolve (`prop03`) |
| **Uncaptured Gap** | `05:28.0` (`7.00 s` gap) | **Star #2** prismatic flash pivoting to King's funeral |
| **Uncaptured Gap** | `08:35` | Young Rowan -> King Rowan throne match-dissolve (`prop04`) |
| **Uncaptured Gap** | `09:39` / `12:15` / `18:33.5` | **Stars #5, #8 (on electric cobalt + `22.9 ms` micro-zero!), and #11** |
| **Uncaptured Gap (Longest)** | `14:02.93–14:11.96` (`9.03 s` gap) | Dawn sky, seagulls, and unscored coastal build-up to Grace's breakdown |
| **Uncaptured Gap** | `19:23` | Massive slam/blackout hard-cutting Rowan's clam monologue (`wav17`) |
| **Visual-Dedupe Casualty** | `09:22.000` | Grace's inverted amber eye immediately triggering **Star #3** (`strip06`) |
| **Visual-Dedupe Casualty** | `09:29.950` | Pure blackout containing **`1.5095 s` digital zero** before Rigmore's whisper |
| **Visual-Dedupe Casualty** | `21:53.780` | **Young Mari's cross pendant** (`prop14`) at the `-83.04 dBFS` threshold right before Custom ED vocal entry |
| **Visual-Dedupe Casualty** | `23:11.540` | Shards accumulating around Mari's loafers on locked camera during shattering mirror |
| **Visual-Dedupe Casualty (Critical)** | **`23:42.000`** | **Final glowing pink mirror shard snapping cleanly in half and turning dead slate-gray** (`strip05`, Tiles 7–8) — purged purely because the top-down camera stays locked! |

---

## 9. 1080p Pixel-Verified Diegetic Text, Props & Complete E11 Credits

### 9.1 Diegetic Text & Cultural Props (1080p Stills & Zoomed Crops Verified)
| MKV Clock | Asset Anchor | Pixel-Verified Text / Visual Content |
| :--- | :--- | :--- |
| `04:12` | `prop01_triptych_04m12s.jpg` | Three-panel wooden altar **Annunciation triptych** overgrown with underwater sea-moss: kneeling winged Archangel Gabriel in crimson (center-left) addressing haloed seated Virgin Mary in blue mantle with open book (center-right), flanked by robed haloed saints holding staff/cross/palm fronds. |
| `04:24` | `prop02_cabin_04m24s.jpg` | Antique maritime wall map (stylized/no legible text), floating red hardcover book, hourglass, wooden mug & spoon, oar; Rigmore's gold oval hair-clasp with black vertical serrated cleft. |
| `09:19` | `prop07_sun_medallion_09m19s.jpg` | Knight's segmented gold-bar collar holding sky-blue orb set in 5-rayed downward golden sunburst with tiny 3-point crown. |
| `11:18` | `prop08_stone_mermaid_11m18s.jpg` | Romanesque/Gothic carved stone column capital depicting a bare-breasted **twin-tailed mermaid (Melusine)** grasping both upturned scaly tails. |
| `21:52` | `prop14_mari_cross_21m52s.jpg` | Pointed-tip pewter/iron Latin cross on dark cord worn by Young Mari, bisected diagonally by her red boxing-glove cord. |
| `22:06` | `ed02` + `crop05_books_22m06.jpg` | Bookshelf left of aquarium: yellow spine clearly reads **`英和辞典`** (English-Japanese Dictionary); 4 matching blue volumes show painterly brush-stroke faux titles (`!` visible, kanji deliberately unreadable). |
| `22:16` | `edprop02` + `crop06_coffee_bowl_22m16.jpg` | Dark brown beverage can behind red-rimmed scalloped fishbowl showing partial vertical white katakana **`コ...ア`** (`ココア`/cocoa-style can); betta fish nibbling crusted bread/cake crumb. |
| `22:22` | `edprop03` + `crop07_trophy_shirt_22m22.jpg` | Mari's cream T-shirt shows tanuki face + **`TANUTANU`**; golden boxing-glove trophy plaque clearly reads **`第1位`** (1st Place; upper line abstract dashes); magazine in orange chair pocket has stylized yellow-red katakana title (`[partially legible stylized strokes]`). |
| `22:27` | `edprop04_paper_22m27s.jpg` | Newspaper/sheet held by Mari behind aquarium prominently prints **`JAH`** above cartoon character illustration and icons; beside purple amethyst geode & white quartz crystal cluster. |
| `22:34` | `ed07` + `crop08a_calendar_22m34.jpg` | Daily tear-off wall calendar (`日めくりカレンダー`) above aquarium reading **`25`**; Mari's white shirt back bears blue box + pink 4-point star graphic. |
| `22:36` | `ed08` + `crop08b_textbooks_22m36.jpg` | Upper-shelf school textbooks clearly reading (L→R): **`英`**, **`Vision Fo...`** (orange spine), **`「強い...`** (partially cropped), **`テーピング`**, **`生...`**, **`世界史 B`**, **`体育`**; Mari & Lara hold clear-wrapped **baumkuchen** cakes (`株式会社クラブハリエ` credited under `制作協力`, `ed15`). |
| `23:59` | `tsuzuku_23m59s.jpg` | Solid electric-cobalt card (`#0526D7`) bearing pale-white sans-serif **`つづく`** at lower-right. |

### 9.2 Complete Pixel-Verified OP Credits (`01:10–02:34`, `op01`–`op16`)
- **原作 (`01:10.5`, `op01`)**: キネマシトラス
- **企画 (`01:15.5`, `op02`)**: 工藤大丈
- **エグゼクティブプロデューサー (`01:15.5`, `op02`)**: 田中 翔 / 三澤幸三 / 星野 歩 / 坂井智成 / 森 直樹 / 西村裕明 / 曽根孝治 / 藤本感人
- **キャラクターデザイン (`01:20.5`, `op03`)**: 谷 紫織
- **シリーズ構成 (`01:20.5`, `op03`)**: 川原杏奈
- **ウォーターアーティスト (`01:26.5`, `op04`)**: 吉邉尚希
- **深海イメージ (`01:26.5`, `op04`)**: MON
- **クリエイティブアシスタント (`01:28.5`, `op05`)**: 佐藤陽将
- **プロップデザイン (`01:28.5`, `op05`)**: 川瀬 蛍
- **色彩設計 (`01:34.5`, `op06`)**: 相澤里佳
- **美術監督 (`01:34.5`, `op06`)**: 藤野真里（スタジオPablo）
- **撮影監督 (`01:40.5`, `op07`)**: 出水田和人（T2 studio）
- **編集 (`01:40.5`, `op07`)**: 黒澤雅之
- **オープニングテーマ (`01:46.5`, `op08`)**: 「さよならララ」 いきものがかり（EPIC Records Japan）／ 歌：吉岡聖恵 ／ 作詞・作曲：水野良樹 ／ 編曲：亀田誠治 ／ 主題歌協力：田坂健太・土岐奈々
- **音楽 (`01:52.5`, `op09`)**: yuma yamaguchi ／ **音楽プロデューサー**: 水鳥智栄子 ／ **音楽制作**: KADOKAWA
- **音響監督 (`01:58.5`, `op10`–`op11`)**: 山田 陽 ／ **音響効果**: 鋤柄 務 ／ **グラフィックデザイン**: 濱 祐斗・山口真生
- **プロデューサー (`02:04.5`, `op12`)**: 上田清香 / 嶋岡良介 / 佐野貢一 / 指宿優太 / 大貫一雄 / 松井優子 / 秋友宏紀
- **シニアプロデューサー (`02:10.5`, `op13`)**: 小笠原宗紀 ／ **チームプロデューサー**: 石川祥気 ／ **クリエイティブプロデューサー**: 森山菜月
- **アニメーション制作 (`02:16.5`, `op14`)**: Kinema citrus
- **監督 (`02:22.5`, `op15`)**: 小出卓史
- **タイトル・著作権表記 (`02:33.5`, `op16`)**: さよならララ / Goodbye, Lara ／ © キネマシトラス／「さよならララ」製作委員会

### 9.3 Complete Pixel-Verified E11 Custom ED & C-Part Credits (`22:01–23:57`, `ed01`–`ed18`, `cpart`)
*(Note: Any kanji partially washed out by bright white mirror-shard highlights on `ed05`/`ed14`/`ed15`/`ed17` is explicitly flagged rather than guessed.)*

- **Episode Core Staff (`22:02.0`, `ed01`)**:
  - **脚本**: 青瀬宥介
  - **絵コンテ・演出**: 佐藤陽将
  - **作画監督 / ゲストキャラクターデザイン**: 中村真由美
- **キャスト (`22:07.0`, `edprop01`)**:
  - ララ：菱川花菜 ／ 茉里：川石奈々 ／ グレイス：深見梨加 ／ リサ：津田美波 ／ ローワン：てらそままさき ／ ルナ：井上ほの花 ／ ラウラ：庄司宇芽香 ／ グレイス(若い頃)：小倉 唯 ／ ローワン(若い頃)：土屋神葉 ／ リグモア：石原夏織 ／ 老婆：斉藤貴美子 ／ ウミヘビ：勝 杏里 ／ 騎士：山元聖也 ／ 人魚たち：田中啓太郎・岡本美歌・結川あさき・虎島貴明・末安廣平
- **原画 (`22:12.0`, `ed03`)**:
  - 小堀史絵 / 小松英司 / 秋竹斉一 / 芳治治哉 / 林 弘子 / 長友かれん / 杉浦尭侑 / 清水麻未 / 松本鉄也 / じゅら / Nelson Morin. / Alphonse JUBERT / Chavdar Yordanov / CLNDSTN / 中条 仁 / 持田 愛 / 伊藤玖留未 / 石井珠樹 / 田巻智子 / あかもく / 馬場 健 / 宮川治雄 / 稲田有華
  - **スタジオコロリドteamヤマヒツヂ**: 櫻井哲也
  - **Kinema citrus**: 佐藤陽将 / 谷 紫織 / 濱田佳奈英
- **第2原画 (`22:12.0`, `ed03`)**:
  - **Kinema citrus**: 和泉智恵 / 伊藤美咲 / 高橋佑太朗 / 樋口 蒼 / 藤野 翔 / 柳廻恭弥
  - **ぎふとアニメーション**: 小林 和 / 高橋瑠実 / 野月平奈子 / 涌井大征
  - 中村季実代
- **動画検査 / 動画検査協力 / 動画 (`22:16`–`22:27.5`, `edprop02`, `ed04`, `ed05`, `crop01`)**:
  - **動画検査**: くるせる・竹村秀和 ／ **動画検査協力**: 郡 英寿
  - **動画 — Kinema citrus**: 石田ゆうか / 岩田真衣 / 河原優太 / 郡 英寿 / 佐藤麻陽 / 沢村まな花 / 四宮駿也 / 信達 任 / 橋本涼介 / 長谷春華 / 早瀬未悠 / 渡邊 葵
  - **動画 — ぎふとアニメーション**: 居川もえの / 川崎祐実 / 木村 涼 / 國分結香 / 小林ふうか / 小松夏海 / 鈴木蛍斗 / 多田靖子 / 野月平奈子 / 長谷川優美 / 巴山まつり / 古家阿沙子 / 堀 みづき
  - **動画 — くるせる**: 竹村秀和 / 小島知之 / 大越武志
  - **動画 — studio daisy**: 阿部孝宏 / JANG SOOIN / 富樫太朗
  - **動画 — OUTLINE**: 田中結子 / 山口真利百 / 吉村奈々美
  - **動画 — ゆめ太カンパニー**: 松木優愛 / 横山綾香 / 大山真智優 / 村嶋優依 / 田山芽依 / 宮田早彩 / 古賀遥斗
  - **動画 — グラフィニカ**: Pak Sarah Byung Hwa / 堤 `[侃/保 — 2nd char partially obscured by white crystal highlight]` / 関口美羽
  - **動画 — Studio Bus**: Min Kyung-ae / Park Kyung-sook / Shin Sun-mi / PARK JEE YOUNG / Jang Yun-young / YEE SIN WOO / Han su yeon
- **色指定・検査 / 仕上げ検査協力 / 仕上げ (`22:32.0`, `ed06`, `crop04b`)**:
  - **色指定・検査**: くるせる・矢ケ部 諭 ／ **仕上げ検査協力**: ぴえろD.A.R.・長島真弓
  - **仕上げ — Kinema citrus**: 町田樹香 / 山下宮緒 ／ **アニタス神戸**: 吉木絵理 / 本田怜也 / 時尾愛華 / 西脇洋平 ／ **スタジオぴえろ D.A.R.**: 長島真弓 / 村崎 泉 / 高橋寿美 ／ **スタジオMAT**: 森本冬音 ／ **Studio Bus**: Na Jong-ah / Kim seo-young / Kim Jung-hye / Kim Tae-hee / Kim Yeon-mi / Baek Sung-hee ／ **BEEP**
- **美術監督補佐 / 背景 / 美術設定 (`22:34–22:36`, `ed07`–`ed08`)**:
  - **美術監督補佐**: 荒武明日香 ／ **美術設定**: 藤野真里
  - **背景 — スタジオ Pablo**: 河合ゆか / 福田健二 / 大西智代 / 斉藤 恵 / 鈴木寿弥 / 荒武明日香 / 羽原宏樹
  - **背景 — SUNRISE arte**: 石田めぐみ / 主代理紗 / 井上 彩 / 小曽根里咲
  - **背景 — david production**: 奥村泰浩 / 村形夏海 / 渡邊 伸
- **撮影 / ラインテスト / オンライン編集 (`22:40.0`, `ed09`)**:
  - **撮影 — T2 studio**: 上田 茜 / 出水田和人 / 佐々木景子
  - **ラインテスト**: スタジオぴえろ D.A.R. / REC Animation Factory / 木下諒人 / 志賀 傑
  - **オンライン編集スタジオ**: Imagica EMS ／ **オンライン編集**: 大西邦侑 / 桑原礼門 ／ **スタジオコーディネート**: 鈴木基子 / 小川眞美
- **音響 (`22:50.0`, `ed10`)**:
  - **整音**: 鶴巻慶典 ／ **音響制作**: サウンドチーム・ドンファン ／ **音響制作担当**: 有馬加奈子 ／ **録音スタジオ**: studio Don Juan
- **エンディングテーマ (`22:55.5`, `ed11`)**:
  - 「Hearts Glow」 Hana Hope（Sony Music Labels）／ 作詞：Hana Hope・小西裕子 ／ 作曲：Hana Hope・KEI_HAYASHI ／ 編曲：David Baron
- **オープニングアニメーション (`23:03.5–23:09.5`, `ed13`–`ed14`, `crop02a/b`)**:
  - **絵コンテ・演出**: 小出卓史 ／ **作画監督**: 谷 紫織
  - **原画 — Kinema citrus**: 川瀬 蛍 / 佐藤陽将 / 谷 紫織 ／ 井上俊之 / 西村貴世 ／ 松竹徳幸 / 吉邉尚希 / 谷田部透湖 / 山下清悟 / 森 匡三 / 伊藤秀次 / 澤 真平 / 小嶋慶祐 / 加茂千夏 / 辻 彩夏 / 矢野康平 / 芳治治哉 / 井上和俊 / 稲田有華 / 久武伊織 / 高木麻穂 / 小堀史絵 / 河浪栄作 / 角田有希 / 大島塔也 / 澤田英彦 / 秋竹斉一 / 中村真由美 / けろりら / 森 大貴 / 西澤皓人 / 廣江啓輔 / 益山亮司 / 池田由美 / 榎本柊斗
  - **第二原画 — Kinema citrus**: 和泉智恵 / 藤野 翔 / 柳廻恭弥 ／ 田巻智子
  - **動画検査**: 佐藤陽将
  - **動画 — Kinema citrus**: 石田ゆうか / 伊藤美咲 / 河原優太 / 郡 英寿 / 佐藤麻陽 / 沢村まな花 / 四宮駿也 / 信達 任 / 橋本涼介 / 長谷春華 / 早瀬未悠 / 樋口 蒼 / 渡邊 葵 ／ **ぎふとアニメーション**: 川崎祐実 / 木村 涼 / 鈴木蛍斗 / 多田靖子 / 古家阿沙子 / 堀 みづき ／ **Studio Bus**: Min Kyung-ae / PARK JEE YOUNG ／ **Rakun Digital Studio**: SyahmiZ / John / YusufAgus / Kouyu / UsopRamly / Shahrul.N / Azzimi / Eurylena / Cata / Nuqman / Wafiq / Azri ／ **studio GIGA ltd**: 前田 彩 / 守本優子
  - **指定検査**: 相澤里佳 ／ **仕上げ検査協力**: 渡邊由佳
  - **仕上げ — Kinema citrus**: 山下宮緒 / 渡邊由佳 / 町田樹香 ／ **Studio Bus**: Na Jong-ah / Kim seo-young ／ **Rakun Digital Studio**: Azzimi / Eurylena / UsopRamly / Yann / Sani / Cata / John / SyahmiZ / Kouyu / Shahrul.N / Nuqman / Wafiq / Azri ／ **studio GIGA ltd** / **BEEP**
  - **背景 — スタジオ Pablo**: 福田健二 / 斉藤 恵 / 荒武明日香 / 鈴木寿弥 ／ 小坂部直子 / 長澤康司 / 松村良`[樹 — partially washed out]`
  - **撮影 — T2 studio**: 上田 茜 / 出水田`[和人 — washed out on white shard]` / 佐々木景子 / 鈴木麻予 / 赤須由麻 *(first 3 chars partially obscured on `crop02a`, readable on un-boosted `ed14`)*
  - **ラインテスト**: REC Animation Factory ／ **タイポグラフィ**: 濱 祐斗 / 山口真生
  - **アナログパート** *(explains OP's physical cel/film grain segment, `op15`)*: 動画検査：渡辺美佐 ／ 動画：たくらんけ・江山梨恵 ／ 色指定・検査：根岸せつ子・相澤里佳 ／ マシントレース：奥井恵美子 ／ セル仕上げ：Wish（石川直樹・安藤有由美・根岸せつ子）／ 撮出し：小島正幸 ／ 撮影監督：小川 猛（T2 studio）／ 撮影：小川 猛（T2 studio）・鎌田克明（スタジオ トゥインクル）／ 撮影協力：森下成一（スタジオ トゥインクル）／ 現像：Imagica EMS ／ タイミング：高橋守朗 ／ カラーグレーディング：関口正人 ／ フィルム撮影制作進行：清水 智
  - **制作進行（OP）**: 石川祥気 / 濱本 航
- **宣伝・ライセンス・協力・制作協力 (`23:13.5`, `ed15`, `crop03a/b`)**:
  - **宣伝プロデューサー**: 笹谷有希乃 ／ **宣伝**: 清水結実 / 暮地圭佑 ／ **宣伝協力**: 彦惣康宏 / 坂口 空 / 飯塚咲希 / 二木裕之 / 川村碧衣
  - **配信ライセンス**: 石橋侑希子 / 長澤秀尚 / 武井海薫 / 豊永莉菜 ／ **国内ライセンス**: 孫 珮慈 / 吉成有紀 ／ **海外ライセンス**: 朱 佳 / Manuela Leon / Kristin Lin / ワンミシェル / 濱 智子 / 中原加琳 / 新保美`[樹 — partially washed out]`
  - **パッケージ製造**: 両角美`[有]`紀 ／ **パッケージデザイン**: 濱祐斗デザイン事務所 ／ **セールスプロモーション**: 木村綾子 / 大輝洋平 / 三浦健志 / 瀧川えつ子
  - **協力**: 菊島憲文 / 中山卓也 / 清原誠巳 / 石井一成 / 大谷志穂 / 酒井拓也 / 岩崎あゆみ / 新貝奈々子 / 安田孝史 / 有水宗治郎 / 鴻巣貴明
  - **制作協力**: **滋賀ロケーションオフィス** / **株式会社チェリオジャパン** / **株式会社クラブハリエ**
  - **タイトルロゴデザイン**: 濱 祐斗 / 山口真生 ／ **公式サイト制作**: ソルト株式会社（山本和男 / 齋藤 舞 / 清水真純 / 菅原裕也）
- **スタジオマネージメント・制作進行・制作 (`23:17.5–23:55.0`, `ed17`–`ed18`, `cpart`, `crop04`)**:
  - **スタジオマネージメント**: 曽根孝治 / 満若成天 / 松本直子 / 秋間美智子 / 川村晋平 / 青島健介 ／ **システム担当**: 砂賀貴範 / 伊藤`[康彦 — washed out on shard]` / 山口孝明 ／ **クリエイト部管理**: 井上実`[優 — washed out]` / 岩本岳大 / 藤野光`[彦 — washed out]` ／ **制作支援**: Jorge Herrera ／ **車両協力**: 小松通商株式会社 ／ **英語翻訳協力**: 長谷川博美
  - **制作進行**: 濱本 航 ／ **設定制作**: 林 大至 / 森山菜月 ／ **制作管理**: 鳥枝太郎 / 越石英一
  - **アニメーション制作 (`23:25.5`, `ed18`)**: Kinema citrus Co.
  - **製作 (`23:55.0`, `cpart`)**: 「さよならララ」製作委員会 ／ © キネマシトラス／「さよならララ」製作委員会
