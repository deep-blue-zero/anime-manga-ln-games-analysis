---
artifact_id: SYL_AV_E07_CRITICAL_REVIEW
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — Episode 07 Independent Blind Critical Review
**Episode:** `第7話「土曜の10時、びわ湖テラスで」` (*Sayonara Lara* / `さよならララ`)
**Role:** Independent Blind Critical Reviewer (`av-critical-reviewer`)
**Audit Status:** `FROZEN`
**Blind Order Certification:** `blind_order_achieved: true`

---

## 0. Blind Isolation & Methodology Certificate
- **Strict Blind Boundary Maintained:** This review inspected **ONLY** the permitted E07 primary media (`[SubsPlease] Sayonara Lara - 07 (1080p) [584CBF7E].mkv`, `ep07.complete-audio.flac`), untouched E07 ABEMA Japanese CC SRT (`さよならララ.S01E07.土曜の10時、びわ湖テラスで.WEBRip.ABEMA.ja[cc].srt`, 323 cues), E07 bundle CSVs (`dialogue_index.csv`, `scene_index.csv`), and the four frozen blind E07 drafts (`SYL_AV_E07_OBSERVATION_LOG_FROZEN.md`, `SYL_AV_E07_SPEC_A_CHARACTER.md`, `SYL_AV_E07_SPEC_B_LANGUAGE.md`, `SYL_AV_E07_SPEC_C_FORM.md`).
- **Zero Prohibited Access:** Zero canonical repository files (`anime-manga-ln-games-analysis`), zero E01–E06 or E08–E12 files, and zero pre-existing agent working media (`diag/`, `spec_a/`, `spec_b/`, `spec_c/`) were read.
- **Two-Phase Adversarial Sequence:**
  1. **Phase 1A (Blind Primary Inspection First):** All diagnostic high-fps GPU strips (`-hwaccel cuda`), 1080p stills, 3x–4x zoom/brightness crops, lossless PCM WAV clips, and deterministic Python (`wave`/`numpy`) RMS, band-energy, cross-correlation, silence-run, and vocal `F0` analyses were extracted and directly inspected via `read_file` **prior to reading any of the four drafts**.
  2. **Phase 1B (Line-by-Line Draft & Bundle Audit):** All four frozen drafts and all 323 cues of the ABEMA SRT and `dialogue_index.csv` were audited against the Phase 1A primary evidence.
  3. **Phase 2 (Targeted Tie-Breakers):** Additional native-rate/high-fps strips (`12 fps` Star Flash #2, `2–4 fps` Daisy #3, Shōya wave-freeze, bakery sprawl tail, Luca overpass eye-wipe, Luca fireworks gaze shift, full-frame gym banners) and isolated lossless WAV clips (`19:55–20:38`, `21:18–21:45`, `19:47–19:52`, `23:46–23:55`, `00:07–00:16`, `15:31–15:50`) were extracted and directly inspected to resolve every residual disagreement.
- **Hardware Compliance:** 100% of MKV video decodes used NVIDIA NVDEC (`-hwaccel cuda` before every `-i`) with zero CUDA errors or CPU fallbacks. All FLAC/MKV lossless audio extractions used `-vn -acodec pcm_s16le` without `-hwaccel cuda`. No voice actors were identified by ear; all staff and cast names are certified strictly from inspected `1080p` ED frames.

---

## 1. Independent Primary-Source Inspection Receipt

### 1.1 Fresh Reviewer Asset Inventory (`01_Working_Media\E07\diag\rev_check_*`)
| Asset Category | Extracted on Disk | Directly Inspected via `read_file` | Coverage Notes |
|---|---:|---:|---|
| Lossless PCM WAV clips (`16-bit 44.1 kHz`) | 23 | **23 / 23 (100%)** | 22 from `ep07.complete-audio.flac` + 1 from primary MKV AAC stream (`rev_check_d2_genkan_mkv.wav`) for `D2` cross-check. Continuous full listening achieved across `19:15–22:18` and `23:44–24:00.125`. |
| GPU-decoded contact strips (`.jpg`, `0.25 fps`–`23.976 fps`) | 40 | **40 / 40 (100%)** | Covers `D1` (`4–10 fps`), `D2` (`0.25–8 fps`), `D3` (`2 fps`), `D4` (`2–6 fps`), `D5` sweeps (`1 fps`), `D6` (`2–23.976 fps`), `D7` monolith (`0.5–1 fps`), `NF1–NF5` (`0.5–2 fps`), and Phase 2 tie-breakers (`2–12 fps`). |
| Full `1080p` PNG stills | 40 | **26** | All primary diagnostic stills directly inspected; 14 intermediate full frames were used solely to crop/brighten inspected `3x–4x` zooms or represent redundant adjacent ED cards. |
| Zoomed (`3x–4x`) / brightness-enhanced `1080p` PNG crops | 16 | **16 / 16 (100%)** | Includes `04:26.5` slip `4x`, `05:21` SNS bezel crop, `07:07` gym banners `3x`, `22:24`/`22:30`/`23:01` ED credits, `22:30` bench footwear brightened zoom, `22:52`/`23:01` darkened-room brightened crops, `23:46`/`23:47`/`23:55` footprints & mules zooms. |
| **Total `rev_check_*` Assets** | **119** | **105 directly inspected** | Every cited visual and acoustic claim in this review is backed by directly inspected `rev_check_*` media. |

### 1.2 Verbatim `1080p` ED Staff, Cast, Song & Production Certification
Verified strictly from inspected `1080p` frames (`rev_check_d5_ed_2224_staff1_bottom_zoom.png`, `rev_check_d5_ed_2230_cast.png`, `rev_check_d5_ed_2230_cast_zoom.png`, `rev_check_d5_ed_2301_t2_zoom.png`, `rev_check_d5_ed_2316_song.png`, `rev_check_d5_ed_2328_prod.png`, `rev_check_d5_2356_prod_credit.png`):

- **`22:24` Core Episode Staff:**
  - `脚本`: `いぬいまい`
  - `絵コンテ・演出`: `河浪栄作`
  - `作画監督`: `川瀬蛍`・`谷紫織`
- **`22:30` Complete Episode 07 Cast Card (Verbatim Kanji):**
  - Left/main column: `ララ 菱川花菜` | **`茉里 川石奈奈`** *(two `奈` characters — NOT `川石奈々`)* | `グレイス 深見梨加` | `ルカ 村瀬歩` | `リサ 津田美波` | `コータ 山本和臣` | `祥弥 大野智敬` | `誠 真殿光昭` | `草津 武蔵真之介` | `石山 海渡翼` | `篠原 小林都` | `レオ 伊藤彩沙`
  - Right/supporting column: `アナウンス 白浜灯奈乃` | `子供 吉川りり` | `母親 柚木尚子` | `店員 山元聖也` | `男子学生 土井正昭`・`長谷川禄`
  - *(Note: No character credited as Mari's mother; `誠` [Makoto] and `祥弥` [Shōya] are the credited adult/older-brother household males alongside `コータ` [Kōta].)*
- **`23:01` Photography & Online Editing:**
  - `撮影`: `T2 studio` (`上田茜`, `出水田和人`, `佐々木景子`)
  - `オンライン編集スタジオ`: `Imagica EMS` (`大西邦侑`, `桑原礼門`)
- **`23:16` Ending Theme:**
  - `エンディングテーマ`: `「Hearts Glow」` — `Hana Hope`
- **`23:28` / `23:56` Production & Copyright:**
  - `アニメーション制作`: `キネマシトラス` (`23:28`)
  - `製作`: `「さよならララ」製作委員会` / `©キネマシトラス／「さよならララ」製作委員会` (`23:56`)

### 1.3 Deterministic PCM, Spectral & Vocal `F0` Measurement Tables

#### Table 1A — Complete Episode Exact Digital-Zero (`-120.0 dBFS`) & Near-Silence (`<= -80 dBFS`) Scan
Computed deterministically across all `1440.125 s` (`24:00.125`, stereo `44.1 kHz` 16-bit) of `ep07.complete-audio.flac` in `10 ms` hops (`>= 0.25 s` contiguous runs):

| # | Exact Digital Zero (`abs == 0`) | Duration | Near-Silence (`<= -80 dBFS`, `abs <= 3`) | Duration | Structural / Dramatic Context |
|---:|---|---:|---|---:|---|
| 1 | `00:00.000 -> 00:00.530` | `0.530 s` | `00:00.000 -> 00:00.540` | `0.540 s` | Head leader prior to cold-open wind |
| 2 | `00:42.090 -> 00:42.600` | `0.510 s` | `00:42.090 -> 00:42.600` | `0.510 s` | Cold-open to OP transition |
| 3 | `02:11.560 -> 02:12.550` | `0.990 s` | `02:11.560 -> 02:12.560` | `1.000 s` | OP to A-Part title-card gap |
| 4 | `10:52.610 -> 10:53.610` | `1.000 s` | `10:52.560 -> 10:53.610` | `1.050 s` | Eyecatch / A-Part to B-Part commercial break |
| 5 | `14:21.500 -> 14:21.810` | **`0.310 s`** | `14:21.090 -> 14:21.820` | `0.730 s` | Post-dagger-drop black-out micro-vacuum (`D6`) |
| — | *(no exact-zero run `>= 0.25 s`)* | — | `19:08.300 -> 19:08.650` | `0.350 s` | Brief scene-cut trough before dusk overpass |
| 6 | `21:48.160 -> 21:49.180` | **`1.020 s`** | `21:47.800 -> 21:49.180` | `1.380 s` | Post-confession vacuum over Daisy #3 + clock (`D3`) |
| 7 | `22:06.540 -> 22:13.630` | **`7.090 s`** | `22:06.530 -> 22:13.630` | `7.100 s` | Post-`ありがとう……` chasm across Daisy #4 + 1st silent firework (`D3`) |
| 8 | `23:45.490 -> 23:46.510` | **`1.020 s`** | `23:44.390 -> 23:46.510` | `2.120 s` | Post-ED fade into genkan cutaway (`D2`) |
| 9 | `23:58.030 -> 24:00.120` | **`2.090 s`** | `23:58.030 -> 24:00.120` | `2.090 s` | Hard cut onto solid cobalt-blue `つづく` end card (`D2`) |

#### Table 1B — `D2` Post-Credits Genkan Cross-Check: `FLAC` vs. `MKV AAC` (`23:54.00–24:00.00`)
Cross-correlation over `23:44.00–24:00.125`: **identical stream timing (`lag = 3 samples = 0.068 ms`)**, matching RMS to `0.0–0.1 dB` in every `0.25 s` bin. Zero source divergence exists between FLAC and MKV AAC.

| Window (`mm:ss`) | FLAC RMS (`dBFS`) | FLAC Peak (`dBFS`) | MKV AAC RMS (`dBFS`) | `20–150 Hz` Band RMS (`dBFS`) | Verified Audible Content |
|---|---:|---:|---:|---:|---|
| `23:54.00–54.25` | `-42.9` | `-31.2` | `-42.9` | `-63.8` | Tail of `#323` family voices / laughter |
| `23:54.25–54.50` | `-47.3` | `-33.7` | `-47.3` | `-60.2` | Offscreen Kansai chatter receding into house |
| `23:54.50–55.50` | `-52.4` to `-55.9` | `-40.5` to `-45.2` | `-52.4` to `-55.9` | `-61.2` to `-64.3` | Continuous muffled family fireworks chatter (`パーンって` / laughter); **NO cello/synth drone** |
| `23:55.50–55.75` | `-55.1` | `-41.2` | `-55.1` | `-61.7` | Offscreen chatter continues |
| **`23:55.75–56.00`** | `-55.2` | **`-27.6`** | `-55.2` | `-64.3` | **Crisp foreground WATER-DRIP transient** (`+15–20 dB` peak above ambient bed), synced to falling heel droplet |
| `23:56.00–58.00` | `-58.4` to `-60.1` | `-45.4` to `-49.2` | `-58.4` to `-60.1` | `-60.7` to `-65.2` | Receding family chatter (`な〜` / laughter); flat noise-floor low band (**NO musical swell**) |
| `23:58.00–58.25` | `-86.0` | `-64.7` | `-85.9` | `-120.0` | Hard audio termination at **`23:58.020`** on visual cut to cobalt `つづく` card (`23:58.00`) |
| `23:58.25–60.00` | **`-120.0`** | **`-120.0`** | **`-120.0`** | **`-120.0`** | Exact digital zero over solid **cobalt-blue `つづく` end card** (`2.090 s`) |

#### Table 1C — `D3` Overpass `M_07` Acoustic Landmarks (`19:16.50–22:08.00`)
| Timestamp Window | RMS (`dBFS`) | Peak (`dBFS`) | Directly Heard & Measured Audio State |
|---|---:|---:|---|
| `19:16.50–19:19.25` | `-46.4` to `-49.4` (exc. Mari `ん？` `-37.5` at `19:17.50`) | `-36.6` to `-39.5` | Bare dusk wind + overpass footsteps |
| **`19:19.25–19:19.75`** | **`-40.9 -> -29.2`** | **`-24.9 -> -21.3`** | **Unambiguous `M_07` solo fingerpicked nylon acoustic guitar onset** (coinciding with Luca's forearm eye-wipe) |
| `19:55.00–20:42.00` | Continuous guitar bed | — | Verified continuously across `rev_check_p2_d3_1955_2038.wav` |
| `20:42.25–20:45.25` | `-43.7` to `-48.3` (between vocal peaks `-21.6`) | `-33.0` to `-38.3` | **Brief `3.2 s` guitar phrasing breath/rest** over `#301` (`会いたくないの`) leaving bare dusk breeze |
| **`20:45.50–21:18.00`** | **`-29.9` to `-38.7`** (pratfall impact `-26.4` / peak **`-14.7`** at `21:01.25`) | `-19.7` to `-30.6` | **Guitar re-enters richly with low plucked bass + arpeggios**, playing continuously through `#302–#304` and Luca's 3rd pratfall |
| `21:18.00–21:45.00` | Continuous solo guitar + trembling confession `#305–#310` | — | Verified via `rev_check_p2_d3_2118_2145.wav`: **pure solo nylon acoustic guitar ONLY — ZERO piano, ZERO strings** |
| `21:48.160–21:49.180` | **`-120.0`** | **`-120.0`** | Exact digital zero (`1.020 s`; `<= -80 dBFS` `21:47.800–21:49.180`) over Daisy #3 + boxer-glove clock cutaway |
| `21:49.19–22:06.52` | Inter-line troughs `-42.7` to `-46.9` (`21:49–21:58`), dropping to **`-64.3 dBFS`** at `22:04–22:05` | `-29.3` to `-50.3` | **Bare unscored dusk wind ONLY** under `#312–#315` (`ありがとう……`); **ZERO strings / ZERO BGM** (trough drops to `-64.3 dBFS` immediately before `#315`) |
| `22:06.540–22:13.630` | **`-120.0`** | **`-120.0`** | **`7.090 s` exact digital-zero chasm** spanning Daisy #4 fade + entire 1st silent firework (`22:11.5–22:13.5`); `Hearts Glow` solo guitar enters at `22:13.64` |

#### Table 1D — `D4` Objective Vocal Fundamental Frequency (`F0`) Verification
Computed via autocorrelation on voiced frames (`RMS >= 0.015`, normalized autocorr peak `> 0.55`):

| Utterance / Cue | Median `F0` (`Hz`) | `p10–p90` Range (`Hz`) | Voiced Frames | Forensic Takeaway |
|---|---:|---|---:|---|
| Grace `#006` (`02:23.8–02:26.0`) | `210.0 Hz` | `[170.8, 275.6] Hz` | 109 | Female alto/contralto register (`深見梨加`), NOT masculine bass |
| Grace `#011` (`02:36.8–02:39.8`) | `176.0 Hz` | `[137.8, 235.8] Hz` | 162 | Deep dry female contralto (`~70–110 Hz` above male bass/baritone) |
| Grace `#020` (`03:00.8–03:04.5`) | `165.8 Hz` | `[145.1, 192.6] Hz` | 211 | Lowest solo Grace phrase still solidly contralto, ~1 octave above male bass |
| Ishiyama `#029` (`03:36.6–03:38.2`) | `299.0 Hz` | `[163.9, 426.1] Hz` | 66 | Panicked young-male exclamation (`びわ湖にダイブ！？`); **lip-synced on-camera** to wavy-haired male patissier |
| Shinohara `#031` (`03:40.7–03:43.0`) | `289.2 Hz` | `[218.3, 352.8] Hz` | 96 | Calm conversational **female** patissier (`小林都`); **lip-synced on-camera** frame-left |
| Ishiyama `#051` (`04:56.8–04:58.6`) | **`96.5 Hz`** | `[85.5, 110.6] Hz` | 49 | Deadpan low **male** mutter (`変な イケメン......`, `海渡翼`), refuting Mari attributions |
| Lisa on-screen (`15:35–15:46`) | `201.4 Hz` | `[160.5, 254.9] Hz` | 233 | Smooth poised Standard feminine (`津田美波`) |
| Lore VO `#243–#245` (`16:28.5–16:36.5`) | `252.0 Hz` | `[211.0, 315.0] Hz` | 313 | Smooth feminine narrative timbre matching Lisa (`16:34.5` closeup), NOT Grace |
| Makoto `#320` (`23:48.5–23:49.8`) | `202.3 Hz`* | `[137.4, 216.2] Hz`* | 31 | *Contaminated by overlapping `#319` Mari tail (`23:48.5–23:49.0`); true male fundamental lies at `p10 ≈ 137 Hz` |
| Shōya? `#321` (`23:49.8–23:51.0`) | `179.6 Hz`* | `[106.5, 259.9] Hz`* | 28 | *Contaminated by `#322` Lara onset (`23:50.7`); auditory timbre is distinctly younger/lighter male than Makoto `#320` |

---

## 2. Complete Adjudication Matrix (`D1`–`D7`)

### 2.1 Executive Per-Agent Scorecard
| Docket | Principal (`OBS_LOG`) | Spec A (`CHARACTER`) | Spec B (`LANGUAGE`) | Spec C (`FORM`) | Primary-Source Ground Truth Summary |
|---|---|---|---|---|---|
| **`D1` Cold Open** | **WRONG** (unshown actions/timestamps); **PARTIALLY RIGHT** (shove inference) | **WRONG / IMPRECISE** (misread Mari's push as reaching; Lara as fleeing) | `N/A` (minimal focus) | **PARTIALLY RIGHT** (optical sequence); **WRONG** (`00:12.9` hands = Lara) | White flash (`00:10.0–00:10.9`) + effort grunt (`~00:09.5`) elides contact; `00:12.9–00:15.3` palms-outward thrust = **Mari's shove follow-through** (`00:15.5` ballistic arc); exact physical contact remains elliptically inferred (`GENUINELY_OPEN` contact mechanics). |
| **`D2` Genkan Audio & Shoes** | **WRONG** (hallucinated cello drone); **RIGHT** (cobalt `つづく`, shoes flagged open) | **RIGHT** (shoes `GENUINELY_OPEN`); **IMPRECISE** (missed `22:30` bench heels & `#321` timbre shift) | **RIGHT** (Kansai chatter & `#323` overlap); **WRONG** (digital black `23:58.2`, missed water drip); **OVERSTATED** (Lara's heels) | **BADLY WRONG** (`-120 dBFS` `23:54.5–24:00.25` & `23:41.75–23:47.0`); **OVERSTATED** (Lara's mules) | Identical FLAC/MKV: active chatter `-52.4` to `-60.1 dBFS` through `23:58.020`, **crisp `-27.6 dBFS` water drip at `23:55.75`**, ZERO cello drone, exact zero ONLY `23:58.030–24:00.120` over **cobalt-blue `つづく`**. Shoe owner strictly **`GENUINELY_OPEN`** (static BG footprints; Lara wears dark bare-ankled heels at `22:30`, keeping Hyp. A & B both live). |
| **`D3` Overpass `M_07` & Silence** | **WRONG** (`21:15` piano/strings onset; missed `21:48` exact zero); **RIGHT** (`#312–#315` bare wind) | `N/A` (noted Mari tear `21:49.5` — **RIGHT**) | **WRONG** (`20:40–21:14` `"no BGM"`; **hallucinated strings** on `#315`); **RIGHT** (`21:48–21:49` exact zero) | **RIGHT** (`19:19` onset, `20:45–21:45` continuity, bare wind `#312–#315`, `7.09 s` chasm); **IMPRECISE** (missed `3.2 s` phrasing rest `20:42–20:45`) | Solo nylon guitar enters `19:19.25`, takes `3.2 s` rest `20:42.2–20:45.4`, plays continuously as **solo guitar ONLY** (no piano/strings) through `21:45`; exact zero `21:48.16–21:49.18` (`1.02 s`); `#312–#315` **bare wind ONLY** (`-64.3 dBFS` trough at `22:04–22:05`); `7.090 s` chasm `22:06.54–22:13.63`. |
| **`D4` Speakers, Register & Divergences** | **WRONG** (`#029–#030` Shōya; `#051` Mari); **RIGHT** (Grace deep alto; `#243–#245` flagged) | **RIGHT** (`#029` male patissier, `#031` female staff, `#051` male coworker, `#243–#245` Lisa); **IMPRECISE** (`#031` is on-camera, not off-screen) | **WRONG** (`#029–#030/#051` Mari, `#031` older male, Grace `"masculine bass"`); **BIG WINS** (`05:58`/`06:14` spoken, `#091`/`#093`/`#098`, `19:48.5` Mari cut-off, `#243–#245` Lisa) | `N/A` | `#029–#030` & `#051` = **Ishiyama** (male); `#031` = **Shinohara** (on-camera female chef, `289 Hz`); Grace = **female contralto** (`166–210 Hz`); `#243–#245` = **Lisa**. All 6 verified Spec B subtitle divergences confirmed! |
| **`D5` Diegetic Text & Credits** | **RIGHT** (`川石奈奈`); **OVERSTATED** (`...01` slip, unoccluded `昨日の自分に勝て`); **WRONG** (`20:51` clock on `18:30` phone) | **RIGHT** (`川石奈奈`, calendar/inbox/web) | **IMPRECISE** (`@Yamauchi_Ken...` adds unseen `n` past bezel crop) | **WRONG** (`川石奈々` kanji error); **CLOSER** (`...21`/`...31` slip); **RIGHT** (most texts/clocks) | Exact ED cast: **`川石奈奈`**; slip final digits occluded arch + `1`; SNS bezel cuts at `@Yamauchi_Ke`; `07:07` far-left wall has partially occluded `[…]日[chain]分に勝て`; `18:30.5` phone has **no `20:51` clock**. |
| **`D6` High-FPS & Optical Mechanics** | **IMPRECISE** (`17:38–17:42` shatter 2–4 s late) | **IMPRECISE** (`04:45` sprawl `~4 s` understates `>10 s` wide-shot hold) | **RIGHT** (dual-layer Lara voice; chairlift polarity) | **WRONG** (`04:43.600` "single double-exposure frame" = `2.5 fps` aliasing of 8-fr dissolve; `07:51` "right-facing" = actually **left-facing**; `14:20.0–14:21.75` `-120 dBFS` = actually `0.31 s`); **RIGHT** (`17:34–17:37` deflection) | Native `23.976 fps` proves 8-frame dissolve `04:43.534–04:43.825` + `>10 s` sprawl; chairlift profile faces **LEFT**; ALL 4 star flashes ramp `4-pt -> 8-pt -> chromatic collapse`; atelier zero is `0.310 s`; `8 fps` confirms rightward deflection at `17:35.125–17:37.625`. |
| **`D7` Epistemic Hygiene & Leaks** | **BADLY COMPROMISED** (3 cross-episode leaks: `E06 flashlight`, `1793 Prince`, `Lisa bedroom`/`gold mirror` + multiple visual confabulations) | **STRONGEST** (cleanest blind discipline; minor psychological smoothing in spots) | **GOOD** (strong blind discipline; slight poetic/interpretive drift) | **GOOD** (clean blind discipline; over-asserted Lara shoes + false `-120 dBFS` precision) | Luca shows **zero visual awareness** of monolith (`GENUINELY_OPEN`). Grace `#011/#020` & Lara `#266` are **character testimony**, not proven world law. Strip Principal's external E06/`1793`/Lisa-bedroom leaks completely. |

---

### 2.2 Detailed Adjudications (`D1`–`D7`)

#### `D1` — Cold Open Overpass Fall Mechanics (`00:00–00:25`)
*Primary Assets Inspected:* `rev_check_d1_coldopen_start_4fps_0000_0005.jpg`, `rev_check_d1_coldopen_4fps_0005_0022.jpg`, `rev_check_d1_coldopen_10fps_0008_0017.jpg`, `rev_check_d1_0013_hands.png`, `rev_check_d1_0015_bridge.png`, `rev_check_d1_0015_bridge_zoom.png`, `rev_check_d1_0016_bridge_zoom.png`, `rev_check_d1_0020_mari_rail.png`, `rev_check_d1_coldopen.wav`, `rev_check_p2_d1_grunt_0007_0016.wav`.

- **Verified Frame-by-Frame & Acoustic Ground Truth:**
  - `00:00.0–00:03.5`: Lara (in human form) and Mari stand facing Luca across the pedestrian overpass while petals drift. Nobody carries or runs with anyone.
  - `00:03.75–00:05.0`: Reverse shot of Luca facing them. `00:05.25`: single black frame -> `00:05.50–00:06.75`: halation flash of the blond Prince.
  - `00:07.0–00:09.9`: Extreme closeup of Lara's blue eye dilating in shock.
  - `00:10.0–00:10.9`: **Pure white flash** eliding the physical transition/launch, accompanied acoustically at `~00:09.5–00:10.5` (`rev_check_p2_d1_grunt_0007_0016.wav`) by a sharp physical thud/rustle plus a **strained female athletic effort grunt** (`「んっ！／えいっ！」`).
  - `00:11.0–00:12.8`: Extreme closeup of Lara's red hair and white star-flower hairclip sweeping rightward out of the white flash.
  - `00:12.9–00:15.3` (`rev_check_d1_0013_hands.png`): **Two bare arms/hands thrust PALMS-OUTWARD with wrists cocked at ~90°** (two sweat drops near the wrist) against blue sky as fluted crimson mermaid scales sweep past across the foreground — an unmistakable **shove/heave follow-through**, not a palms-inward reach or grab.
  - `00:15.4–00:18.25` (`rev_check_d1_0015_bridge_zoom.png`, `00:16_bridge_zoom.png`): Wide shot of the overpass — Mari leans over the white guardrail in **that exact palms-outward thrust follow-through posture**, while mermaid-tailed Lara is **already launched 3–4 body-lengths high in the open sky on a steep ballistic arc** over the lakeside trees (wide-eyed, arms splayed involuntarily, NOT swimming or executing a voluntary dive).
  - `00:18.5–00:20.25`: Top-down aerial plunge into Lake Biwa.
  - `00:20.5–00:21.75` (`rev_check_d1_0020_mari_rail.png`): Front shot of Mari braced over the railing, **both hands still held wide palms-outward**, sweatdrop on cheek; behind her lie Lara's dropped green bakery bag and two stray crimson scales while Luca stands frozen far down the walkway.
- **Per-Agent Rulings:**
  - **Principal (`WRONG` on depicted frames/timestamps; `PARTIALLY RIGHT` on shove-heave inference):** Asserted *"Mari sweeps up mermaid-tailed Lara in both arms and sprints (00:00–00:08)"* and *"heaves Lara cleanly over the railing (00:10–00:12)"*. **Neither visual action appears on screen** (`00:00–00:08` is the static face-off + eye closeup; `00:10–00:12` is white flash + hair closeup). Principal confabulated unshown transitional staging. However, combining the `00:09.5` effort grunt, Mari's `00:12.9–00:15.3` palms-outward 90°-wrist follow-through, Lara's involuntary high aerial arc (`00:15.5`), and Mari's `#004` (`ごまかしたけど……`) strongly supports **an elliptically compressed panic shove/heave by Mari** across the white flash.
  - **Spec A (`WRONG / IMPRECISE`):** Claimed *"Lara flees/plunges off the bridge while Mari reaches desperately over the railing (00:15–00:17)"*. Refuted visually by Mari's palms-outward shove geometry (`00:12.9–00:15.5`, `00:20.5`) and Lara's involuntary upward ballistic trajectory (`00:15.5`). Luca's later phrase `"琵琶湖にダイブして"` (`#028`) reflects only his distant, bewildered viewpoint from the far end of the overpass, not objective launch mechanics.
  - **Spec C (`PARTIALLY RIGHT`, `WRONG` on hand attribution):** Accurately logged the optical cut cadence (`00:04.2–00:15.4`), but misattributed the `00:12.9–00:15.3` outstretched hands to *"Lara's outstretched fingers"* — the matching wide shot at `00:15.4–00:15.5` proves those palms-outward hands belong to **Mari leaning over the railing**.
- **Epistemic Boundary (`GENUINELY_OPEN` Contact Detail):** Because the exact physical pick-up/push moment is deliberately elided inside the `00:10.0–00:10.9` white flash, final synthesis must separate **[OBS]** (effort grunt `~00:09.5`, white flash `00:10`, Mari's palms-outward follow-through `00:12.9–00:15.5` & `00:20.5`, Lara's involuntary high aerial arc `00:15.5`) from **[INF]** (Mari panicked and physically shoved/heaved newly-transformed Lara over the railing to hide her tail).

---

#### `D2` — Post-Credits Genkan Audio (`23:44–24:00.25`), Voices (`#318–#323`), End Card & Navy Heeled Mules
*Primary Assets Inspected:* `rev_check_d2_genkan_flac.wav`, `rev_check_d2_genkan_mkv.wav`, `rev_check_p2_d2_genkan_lines_2346_2355.wav`, `rev_check_d2_genkan_2p5fps_2345_2358.jpg`, `rev_check_d2_footprints_8fps_2346_2349.jpg`, `rev_check_d2_endcard_4fps_2357_2400.jpg`, `rev_check_d2_fireworks_0p5fps_2220_2344.jpg`, `rev_check_d2_overpass_shoes_0p25fps_1915_2205.jpg`, `rev_check_d2_2230_bench_shoes_bright_zoom.png`, `rev_check_d2_2346_footprints_zoom.png`, `rev_check_d2_2347_footprints_zoom.png`, `rev_check_d2_2353_all3shoes.png`, `rev_check_d2_2355_mules_zoom.png`.

- **1. Three-Way Audio Dispute — Decisively Settled (See Table 1B):**
  - `ep07.complete-audio.flac` and primary MKV AAC are **bit-equivalent in timing and level** (`lag = 0.068 ms`, identical `0.25 s` RMS to `0.1 dB`). There is zero source-media discrepancy.
  - Pre-scene exact digital zero runs **`23:45.490–23:46.510` (`1.020 s`)** (`<= -80 dBFS` `23:44.390–23:46.510`).
  - Across **`23:54.50–23:58.020`**, active audio continues steadily at **`-52.4` to `-60.1 dBFS` RMS** (peaks `-40.5` to `-49.2 dBFS`), consisting of muffled offscreen Kansai family fireworks chatter (`「パーンって」「な〜」` + laughter) **punctuated at `23:55.75` by a crisp foreground WATER-DRIP transient peaking at `-27.6 dBFS`** (synced exactly to the visual water droplet falling off the right navy heel at `23:55.6–23:56.0`!).
  - The low-frequency `20–150 Hz` band sits completely flat at `-60.7` to `-65.2 dBFS` (ambient room floor) — **ZERO cello or synth drone exists anywhere in `23:51–23:58`**.
  - Exact digital zero (`-120.0 dBFS`) runs **ONLY `23:58.030–24:00.120` (`2.090 s`)**, cutting hard on the visual cut (`23:58.00`) to a **solid vivid cobalt-blue `つづく` end card (`rev_check_d2_endcard_4fps_2357_2400.jpg`), NOT digital black**.
  - **Per-Agent Audio & End-Card Rulings:**
    - **Principal (`WRONG` on cello drone; `RIGHT` on chatter & cobalt `つづく`):** Hallucinated an *"ominous low bowed string / synth-cello dissonant drone swells subtly 23:51–23:57"*. Missed the `23:55.75` `-27.6 dBFS` water-drip transient.
    - **Spec B (`RIGHT` on offscreen Kansai chatter `パーン/バーン` through `~23:58` & `#323` overlap; `WRONG` on visual end card):** Misstated *"hard cut to digital black at 23:58.2"* (actually `23:58.00` cut to vivid **cobalt-blue `つづく`**, audio zero at `23:58.030`). Also missed the `23:55.75` water-drip transient.
    - **Spec C (`BADLY WRONG` on both silence spans):** Claimed exact `-120.0 dBFS` dead silence at `23:41.75–23:47.0` (actually `23:45.490–23:46.510`) and **`23:54.5–24:00.25`** (erasing `3.52 s` of audible family chatter AND the `-27.6 dBFS` water drip!). This exposes a systemic thresholding/reporting flaw in Spec C's audio pipeline (labeling `-52` to `-60 dBFS` ambient/receded dialogue as `"-120.0 dBFS"`).

- **2. Genkan Voice Attribution (`#318–#323`, `23:46.8–23:54.5`):**
  - Verified via isolated `rev_check_p2_d2_genkan_lines_2346_2355.wav` + ABEMA SRT + `22:30` ED Cast:
    - `#318` (`ただいま！`, `23:47.1`): **Lara** (bright soprano, stepping onto the genkan floor in her navy-blue sailor-collar dress).
    - `#319` (`ただいま`, `23:47.8`): **Mari** (flatter, lower Kansai cadence overlapping `#318`'s tail).
    - `#320` (`あ ララちゃん`, `23:48.7`): **Makoto (`誠`)** (deep warm Kansai adult male, `真殿光昭`).
    - `#321` (`おそかったやん`, `23:50.0`): **Distinct lighter/younger Kansai male voice** — NOT identical in timbre to `#320` Makoto! Matches `dialogue_index.csv`'s speaker split (`#320 MAKOTO` -> `#321 YOSHIYA`, a mistransliteration of ED-credited `祥弥` / Shōya `大野智敬`, who was visually present on the family balcony at `22:56`). **Principal, Spec A, and Spec B all flattened `#320–#321` into a single adult male voice (`IMPRECISE`)**; however, because `#321` is off-screen and overlaps `#322`, final attribution should record **"distinct younger/lighter Kansai male (`[OBS]`), consistent with `祥弥`/Shōya (`[INF]`, per ED cast & `22:56` balcony presence)"**.
    - `#322` (`花火すごかったわよね`, `23:51.0`): **Lara** (bright feminine `〜わよね`).
    - `#323` (`おーすごかったなぁ`, `23:52.8`): **Makoto** closely overlapped by a **second lighter voice (`すごかったな`) + warm household laughter** (confirming Spec B's overlap catch).

- **3. Dripping Navy Heeled Mules & Damp Footprints (`23:46.4–23:57.75`) — PRESERVE `GENUINELY_OPEN`:**
  - **Static-BG Footprints Verification (`rev_check_d2_footprints_8fps_2346_2349.jpg`):** Pixel-by-pixel inspection from `23:46.50` through `23:49.125` proves the dark damp footprint marks on the floral mat and wooden plank are **static painted background art already visible in frame `23:46.50` BEFORE Lara's sockless foot lands on the mat**. Because limited-animation anime frequently paints static wet prints onto the BG layer rather than animating footprint reveals frame-by-frame, the pre-existing damp marks **CANNOT by themselves falsify either hypothesis** (production-convention confound!).
  - **Crucial Counterexample Missed by Spec A (`rev_check_d2_2230_bench_shoes_bright_zoom.png`):** Spec A asserted Lara only wore flat brown Mary-Janes with white socks (`14:30`, `19:24`) and therefore could not have worn navy heels. Brightness-enhanced zoom of the fireworks bench at **`22:30` REFUTES that premise**: at the fireworks festival, wearing her **navy-blue sailor-collar dress**, **Lara is clearly wearing bare-ankled dark low-heeled dress shoes (NO white socks!)** tucked beneath the bench!
  - **Evidence Remaining Live on BOTH Sides (`rev_check_d2_2353_all3shoes.png`, `2355_mules_zoom.png`):**
    - Three pairs sit on the tile: (1) brown cross-strap sandals (toes pointing out toward door), (2) **soaking-wet navy pointed-toe heeled mules with milky water/foam streaks across both cream insoles and a fresh droplet arc on the wooden `上がり框` step behind them** (toes pointing out toward door, matching guest alignment), and (3) black slip-ons with red insole logo (toes pointing in toward house).
    - **Hypothesis A (Unannounced Mermaid Visitor / Lisa):** Supported by (i) adult pointed-toe mule silhouette + neatly turned toes-out guest alignment, (ii) Lara's ankles appearing dry at `23:46.5` as she enters, (iii) earlier visual cut (`23:01`) to an empty darkened room sharing an orange cable reel with Lisa's `15:34` dressing vanity (`NF4`), and (iv) dripping water/foam as a classic mermaid cue.
    - **Hypothesis B (Lara's Own Fireworks Shoes Manifesting Mermaid Moisture/Foam):** Kept genuinely live by (i) **`22:30` bench proof that Lara wore bare-ankled dark low-heeled dress shoes with her matching navy dress**, (ii) static-BG painting convention explaining the `23:46.5` footprints, and (iii) the camera tilting directly down from Lara stepping inside (`23:46.5`) onto the tile (`23:53`) without ever showing a third figure in the house.
  - **Per-Agent Rulings:** **Spec C (`"her/Lara's discarded navy-blue heeled mules"`) and Spec B (`"her wet, water-dripping blue heels"`) OVERSTATE** attribution as settled fact. **Spec A (`GENUINELY_OPEN`, Hyp. A vs. B) and Principal (`FLAGGED FOR REVIEW`) rightly preserve ambiguity**, though Spec A must be corrected on its factual error claiming Lara never wore dark bare-ankled heels at the fireworks (`22:30`).

---

#### `D3` — Overpass Climax Score (`M_07`) & Post-Confession Silence/Strings (`19:15–22:18`)
*Primary Assets Inspected:* `rev_check_d3_1915_1955.wav`, `rev_check_p2_d3_1955_2038.wav`, `rev_check_d3_2035_2120.wav`, `rev_check_p2_d3_2118_2145.wav`, `rev_check_d3_2140_2218.wav`, `rev_check_p2_daisy3_2145_2151_2fps.jpg`, `rev_check_d3_daisy_firework_2fps_2205_2218.jpg`.

All five sub-disputes are resolved with 100% deterministic + direct-listening certainty (see Tables 1A & 1C):
- **(a) `M_07` Nylon Guitar Onset:** Enters unambiguously at **`19:19.25–19:19.50`** (`RMS -40.9 -> -29.2 dBFS`), immediately after Mari's `"ん？"` (`19:17.5`) and synchronized to Luca's forearm eye-wipe (`19:19.0–19:20.5`), continuing uninterrupted across `19:55–20:38`.
  - **Verdict:** **Spec C RIGHT** (`19:19`); **Principal BADLY WRONG** (`21:15` — nearly two minutes late, and also wrongly claimed `"piano and strings"` enter at `21:15`!).
- **(b) `20:40–21:14` (`#301–#303` & Luca's 3rd Pratfall):** There is a **brief `3.2 s` musical phrasing rest/breath** over `#301` (`会いたくないの`, `20:42.25–20:45.25`, ambient dusk wind `-43.7` to `-48.3 dBFS`), after which **`M_07` re-enters richly at `20:45.50`** (`RMS -29.9 dBFS`) with deep plucked bass notes and arpeggios, playing **continuously** across `#302–#303`, Luca's pratfall impact (`21:01.25`, peak `-14.7 dBFS`), `#304`, and **staying pure solo nylon acoustic guitar ONLY throughout the entire confession `#305–#310` (`21:18–21:45`, verified on `rev_check_p2_d3_2118_2145.wav` — ZERO piano, ZERO strings)**.
  - **Verdict:** **Spec C RIGHT** on continuity (slightly `IMPRECISE` only in omitting the `3.2 s` phrasing rest at `20:42.2–20:45.4`); **Spec B WRONG** (`"no BGM"` across `#301–#303`); **Principal WRONG** (`21:15` onset + non-existent piano/strings).
- **(c) Post-Confession Digital Silence (`21:47–21:49`):** `M_07` decays `21:45.0–21:47.8`; `<= -80 dBFS` spans **`21:47.800–21:49.180` (`1.380 s`)**; exact digital zero (`-120.0 dBFS`) spans **`21:48.160–21:49.180` (`1.020 s`)** directly over the **Daisy #3 + boxer-glove clock cutaway (`21:47.5–21:48.5`)**, immediately preceding **Mari's single translucent tear rolling down her cheek at `21:49.500`** (`rev_check_p2_daisy3_2145_2151_2fps.jpg`, confirming Spec A's visual catch!).
  - **Verdict:** **Spec B (`21:48.0–21:49.0`) MOST PRECISE** on exact digital zero; **Spec C (`21:47.5–21:49.25`) CLOSE** (matches `<= -80 dBFS` fade envelope); **Principal (`21:45–22:10` `"raw ambient silence"`) IMPRECISE** (missed the exact digital-zero vacuum).
- **(d) `#312–#315` (`21:49.19–22:06.52`, `ありがとう……`):** **BARE UNSCORED DUSK WIND ONLY** (`-42.7` to `-46.9 dBFS` between lines, fading down to **`-64.3 dBFS` at `22:04–22:05`** immediately before `#315` `ありがとう……`) — **ZERO strings, ZERO musical swell!**
  - **Verdict:** **Principal & Spec C RIGHT**; **Spec B WRONG** (*"composite mix includes strings"*, *"Strings swell underpins fragile vocal whisper"* on `#315` — clear auditory hallucination refuted both perceptually and by the `-64.3 dBFS` pre-`ありがとう` trough).
- **(e) Post-`ありがとう……` Digital-Silence Chasm (`22:06.5–22:13.6`):** **100% CONFIRMED!** Exact digital zero (`-120.0 dBFS`) runs **`22:06.540–22:13.630` (`7.090 s`)**, bridging top-down Daisy #4 (`22:05–22:09` fade to black) straight through the **entire first silent pink/gold firework bloom (`22:11.5–22:13.5`)**, broken directly by `Hearts Glow` solo acoustic guitar at **`22:13.64`** (`rev_check_d3_daisy_firework_2fps_2205_2218.jpg`).
  - **Verdict:** **Spec C RIGHT** (refined from `6.5–7.0 s` to `7.090 s`).

---

#### `D4` — Patisserie Coworkers (`03:20–04:58`), Vocal Register, Lore VO & Subtitle Divergences
*Primary Assets Inspected:* `rev_check_d4_patisserie_4fps_0335_0345.jpg`, `rev_check_d4_patisserie_4fps_0455_0501.jpg`, `rev_check_p2_sprawl_end_0448_0455_2fps.jpg`, `rev_check_d4_patisserie_0332_0346.wav`, `rev_check_d4_patisserie_0454_0503.wav`, `rev_check_d4_grace_0220_0306.wav`, `rev_check_d4_phone_0554_0620.wav`, `rev_check_d4_gondola_0643_0707.wav`, `rev_check_d4_lore_1626_1645.wav`, `rev_check_d4_lore_2fps_1626_1640.jpg`, `rev_check_p2_d4_lisa_1531_1550.wav`, `rev_check_d4_mari_cut_6fps_1947_1951.jpg`, `rev_check_p2_d4_mari_1947_1952.wav`.

- **1. Patisserie Speaker Clash (`#029–#031` & `#051`) — 100% Settled:**
  - **`#029` (`びわ湖にダイブ！？`, `03:36.8`) & `#030` (`っていうか この方は……？`, `03:38.9`):** Spoken by the **wavy-haired young male patissier in tall white chef toque (`石山` / Ishiyama, `海渡翼`)**, with on-camera mouth open in shock at `03:36.50–03:37.50` (`rev_check_d4_patisserie_4fps_0335_0345.jpg`).
    - **Verdict:** **Spec A RIGHT**; **Principal WRONG** (attributed to *"Shōya behind the counter"* — Shōya isn't even in the shop!); **Spec B WRONG** (attributed to Mari — Mari does not enter the frame until after `#031`!).
  - **`#031` (`お客さまがたずねてきて……`, `03:40.9`):** Spoken by the **calm short-haired FEMALE patissier in tall white chef toque standing on frame-left (`篠原` / Shinohara, `小林都`)**, verified both by **on-camera lip-sync (`03:41.75–03:43.50`)** AND **conversational female `F0 = 289.2 Hz` (`[218.3, 352.8] Hz`)**.
    - **Verdict:** **Spec A RIGHT on vocal gender/role** (slightly `IMPRECISE` calling her *"off-screen"* when she speaks visibly on frame-left); **Spec B WRONG** (called her *"older male bakery coworker"*).
  - **`#051` (`変な イケメン......`, `04:57.1`):** Spoken by the **male patissier (`石山` / Ishiyama)** in dry deadpan low register (`F0 = 96.5 Hz`, `[85.5, 110.6] Hz` — `rev_check_d4_patisserie_0454_0503.wav`).
    - **Verdict:** **Spec A RIGHT** (`male coworker`); **Principal & Spec B WRONG** (both attributed `#051` to Mari!).

- **2. Grace's Vocal Register (`02:20–03:06`) & Lore VO (`#243–#245`, `16:28–16:36`):**
  - **Grace's Register:** Objective solo `F0` medians across `#006`, `#011`, `#020` are **`165.8–210.0 Hz`** (`p10–p90 [137.8, 275.6] Hz`) — a **deep, dry female alto/contralto** (`深見梨加`), nearly a full octave higher than male deadpan baritone/bass (`96.5 Hz`).
    - **Verdict:** **Principal RIGHT** (`deep, dry alto`); **Spec B WRONG** (`"masculine bass"`, `"solemn bass persona"` — inaccurate acoustic category).
  - **Lore VO (`#243–#245`, `16:28–16:36`):** Visually cuts directly to a closeup of blue-haired **Lisa** (`16:34.5–16:36.0`, `rev_check_d4_lore_2fps_1626_1640.jpg`), and acoustically matches Lisa's smooth Standard feminine voice (`rev_check_p2_d4_lisa_1531_1550.wav`, `津田美波`; `#243–#245` `F0 = 252.0 Hz`), NOT Grace's lower smoky contralto.
    - **Verdict:** **Spec A & Spec B RIGHT** (`Lisa`/`Risa`); **Principal APPROPRIATELY CAUTIOUS** (flagged for verification rather than guessing).

- **3. Verification of Spec B's Tier 1 & Tier 2 `SUBTITLE_DIVERGENCE_SUSPECTED` Flags (100% Confirmed):**
  | Cue / Timestamp | ABEMA SRT Text | Directly Verified Audio (`rev_check_*.wav`) | Verdict on Spec B |
  |---|---|---|---|
  | `05:58.2` (unsubtitled) | *(omitted completely)* | Mari clearly reads aloud **`「俺と会って」`** from Lara's phone (`rev_check_d4_phone_0554_0620.wav`) | **CONFIRMED — Major Spec B catch** |
  | `06:14.1` (unsubtitled) | *(omitted completely)* | Mari clearly reads aloud **`「今週土曜日の10時、びわ湖テラスで」`** (`rev_check_d4_phone_0554_0620.wav`) | **CONFIRMED — Major Spec B catch** |
  | `#091` (`06:46.3`) | `いい景色だね〜` | Audible Kansai-inflected **`「いい景色やねー」`** (`rev_check_d4_gondola_0643_0707.wav`) — *[Post-review adjudication erratum: the original CR draft misattributed `#091` to Lara; direct synchronized primary video + lossless WAV reinspection of `06:35–07:00` confirms the speaker is the **background tourist mother (`母親`, `柚木尚子`)** answering her child (`#090` `すごーい！` -> `#091` `母親` -> `#092` `うん！`) while silent, sweating Lara stays pressed frozen against the gondola glass until her `06:48.8` panic gasp and `#093` wail, upholding Specialist B.]* | **CONFIRMED — Dialect flattening in CC SRT (`母親`, not Lara)** |
  | `#093` (`06:50.0`) | `キャ〜` | Lara actually lets out a sustained visceral terror wail **`「うわああああー！」`** | **CONFIRMED — CC sanitization of terror vocalization** |
  | `#098` (`07:05.0`) | `え？` | Lara actually produces a tiny frightened nasal squeak/whimper over the chibi soul-ghost | **CONFIRMED** |
  | `19:48.5–19:49.0` (pre-`#289`) | *(omitted)* | **BOTH `6 fps` lip-sync (`19:48.667–19:49.167`) AND isolated WAV (`rev_check_p2_d4_mari_1947_1952.wav`)** confirm Mari opens her mouth and begins a brief cut-off alveolar onset (`「な…」`/`「ラ…」`) overridden immediately by Lara's `#289` (`まりの言う通りだわ`) | **CONFIRMED — Exceptional multimodal catch by Spec B** |

---

#### `D5` — Diegetic Text, Credit Kanji & Visual Prop Precision (`1080p` Zoom Crops)
*Primary Assets Inspected:* `rev_check_d5_exact_0426_slip_4x.png`, `rev_check_d5_ed_2224_staff1_bottom_zoom.png`, `rev_check_d5_ed_2230_cast_zoom.png`, `rev_check_d5_ed_2301_t2_zoom.png`, `rev_check_d5_2356_prod_credit.png`, `rev_check_d5_0229_calendar_zoom.png`, `rev_check_d5_exact_0518_sns_kakeru.png`, `rev_check_d5_exact_0521_sns_yama_zoom.png`, `rev_check_d5_exact_0533_sns_luca.png`, `rev_check_d5_exact_0707_gym_wide.png`, `rev_check_d5_exact_0707_gym_banners_3x.png`, `rev_check_d5_0851_cafe_menu.png`, `rev_check_d5_1624_inbox.png`, `rev_check_d5_1830_fireworks_web.png`, `rev_check_d5_0303_cocoa_clock.png`, `rev_check_d5_1952_clock2.png`, `rev_check_p2_daisy3_2145_2151_2fps.jpg`, `rev_check_d3_daisy_firework_2fps_2205_2218.jpg`.

- **`04:26.5` Handwritten Contact Slip (`rev_check_d5_exact_0426_slip_4x.png`):**
  - Verbatim visible ink: `秋月 ルカ` / `080-685[1/7?]-[thumb-occluded][upper arch consistent with 2/3/9/0]1`. Only the final digit `1` and the top curve of the penultimate digit are visible beside Luca's thumb.
  - **Verdict:** **Principal OVERSTATED** (`...01` as clean fact); **Spec C CLOSER** (`...21`/`...31` hedged), best recorded strictly as `080-685[?]-[occluded][?arch]1`.
- **`22:30` ED Cast Kanji (`rev_check_d5_ed_2230_cast_zoom.png`):**
  - Mari's voice actor is printed verbatim as **`茉里 川石奈奈`** (two `奈`). All other key ED credits (`川瀬蛍・谷紫織`, `T2 studio`, `Imagica EMS`, `「さよならララ」製作委員会`) verified verbatim in §1.2.
  - **Verdict:** **Principal & Spec A RIGHT (`川石奈奈`)**; **Spec C WRONG (`川石奈々`)**.
- **`02:29` Wall Calendar (`rev_check_d5_0229_calendar_zoom.png`):** `2026 / 7月 / 4 / 土曜` — **verified across drafts**.
- **`05:18–05:33` SNS Screens (`rev_check_d5_exact_0518–0533`):** Verified handles `カケル @Kakeru`, `陸 @RED_Bird`, `だいち @Ichigo_2025`, `下沢俊 @S_Shimozawa`, `ルカ @LUCA_0515`. Crucially, on `05:21` (`rev_check_d5_exact_0521_sns_yama_zoom.png`), the phone bezel cleanly clips **`やっくん @Yamauchi_Ke`** right after the `e` — **Spec B's `@Yamauchi_Ken...` extrapolates an unseen `n` (`IMPRECISE`)**.
- **`07:07` Boxing Gym Banners (`rev_check_d5_exact_0707_gym_wide.png` + `3x` crop):**
  - Center/right walls cleanly read: `最大集中！`, `大会まであと8日`, `全国制覇`.
  - **Crucial Wide-Frame Nuance:** On the far-left wall behind the hanging black punching bag (`rev_check_d5_exact_0707_gym_wide.png`), a red banner IS present reading **`[cropped]日[chain-occluded]分に勝て`** (`...分に勝て` cleanly legible!). Thus **Principal did NOT fabricate that banner from thin air**, though reporting the full unobstructed phrase `昨日の自分に勝て` without noting left-edge/chain occlusion is slightly **OVERSTATED** as a direct E07 reading.
- **`08:51` Cafe Menu (`rev_check_d5_0851_cafe_menu.png`):** `CAFE STAND / THE BIWAKO TERRACE`, `テラスカレーパン ¥400`, `テラスチーズカレーパン ¥450`, etc. — **verified**.
- **`16:24` Phone Inbox (`rev_check_d5_1624_inbox.png`):** `ルカ @LUCA_0515` (`今晩電話できる？`, `18:34`, `新着18件`), `大津まり @mari_boxing` (`スタンプを送信しました`, `既読`) — **verified**.
- **`18:30.5` Fireworks Webpage (`rev_check_d5_1830_fireworks_web.png`):** Header `SIGA`, banner `びわ湖 大花火大会 2026`, date `2026年8月6日(木)`, venue `滋賀県大津市の県営大津港沖一帯`. **NO status-bar clock showing `20:51` exists anywhere in the frame — Principal's `"phone time 20:51"` is a flat hallucination (`WRONG`)**.
- **Cocoa Tin (`手作り風 ココア`) & Boxer-Glove Clock Progression:**
  - `03:03` (`rev_check_d5_0303_cocoa_clock.png`): Full clock visible right of windowsill daisy in `手作り風 ココア` tin (daylight; hands near `~10:10`).
  - `19:52` (`rev_check_d5_1952_clock2.png`): Warm dusk windowsill (`手作り風 ココア` daisy; clock edge-cropped right showing `11–7`, red gloved hand pointing toward `~6–7`).
  - `21:47.5–21:48.5` (`rev_check_p2_daisy3_2145_2151_2fps.jpg`): Golden dusk cutaway synced directly to the `1.02 s` digital-zero vacuum (same edge-cropped framing of `手作り風 ココア` daisy + boxer-glove clock).
  - `22:05–22:09` (`rev_check_d3_daisy_firework_2fps_2205_2218.jpg`): Top-down close shot of Daisy #4 fading to black into the `7.09 s` digital-silence chasm.

---

#### `D6` — High-FPS Dramatic & Optical Mechanics Verification (`2–23.976 fps`)
*Primary Assets Inspected:* `rev_check_d6_doorslam_24fps_0443_0444.jpg`, `rev_check_d6_sprawl_2fps_0444_0450.jpg`, `rev_check_p2_sprawl_end_0448_0455_2fps.jpg`, `rev_check_d6_chairlift_4fps_0751_0802.jpg`, `rev_check_d6_chairlift_0746_0805.wav`, `rev_check_d6_star1_12fps_0842_0847.jpg`, `rev_check_p2_star2_0847_0851_12fps.jpg`, `rev_check_d6_star2_12fps_1636_1639.jpg`, `rev_check_d6_star3_12fps_1804_1807.jpg`, `rev_check_d6_knife_3fps_1401_1422.jpg`, `rev_check_d6_atelier_1405_1425.wav`, `rev_check_d6_cobalt_2fps_1704_1738.jpg`, `rev_check_d6_deflect_8fps_1733_1738.jpg`, `rev_check_d6_cobalt_1656_1740.wav`.

- **1. `04:42–04:55` Patisserie Glass-Door Slam & Doormat Sprawl:**
  - Native `23.976 fps` extraction (`rev_check_d6_doorslam_24fps_0443_0444.jpg`) **REFUTES Spec C's claim of a *"single double-exposed collision frame at 04:43.600"*** (classic `2.5 fps` temporal-aliasing artifact!). It is actually an **8-frame (`~0.33 s`) cross-dissolve spanning `04:43.534–04:43.825`**, followed by the arms-splayed face-splat against the glass (`04:43.867–04:44.076`) and floor impact at **`04:44.117`**.
  - `rev_check_p2_sprawl_end_0448_0455_2fps.jpg` shows Luca lying **completely motionless face-down on the painted welcome doormat across `04:44.1–04:49.5` (closeup hold)** AND **STILL lying flat motionless on the doormat in the wide interior shot at `04:52.0–04:54.5`** (`>10 s` total sprawl!). **Spec A (`~4 s` motionless sprawl) understated total stillness (`IMPRECISE`)** by measuring only the closeup hold (`04:45.5–04:49.5`).
- **2. `07:51–08:02` Chairlift Profile Match-Dissolve & Acoustic Polarity:**
  - `rev_check_d6_chairlift_4fps_0751_0802.jpg` proves Luca's chairlift silhouette (`07:51.5–07:54.75`) is a **LEFT-facing profile** (nose pointing frame-left), dissolving smoothly (`~1.5 s`) into the roaring Prince. **Spec C stated *"right-facing profile"* (`WRONG` directional error!)**.
  - `rev_check_d6_chairlift_0746_0805.wav` **CONFIRMS the stark acoustic polarity** between `#114` (Luca's dry, intimate close-mic Kansai) and `#116` (Prince's harsh, reverberant hollow chamber echo).
- **3. All Four RGB Prismatic Star Flashes (`08:43`, `08:49`, `16:37`, `18:05`):**
  - Inspected at `12 fps` across ALL FOUR occurrences (`rev_check_d6_star1`, `p2_star2_0847_0851`, `star2_1636`, `star3_1804`): **every single flash follows the exact same 3-stage optical morphology** over `~1.0–1.25 s`:
    1. **4-point `+` cross onset** with RGB/cyan-magenta-green fringing (e.g., `08:48.917–08:49.083`),
    2. **Expansion into an 8-point RGB-fringed white star** (long cardinal + 4 diagonal rays, e.g., `08:49.167–08:49.750`),
    3. **Chromatic collapse** through saturated cyan/blue -> emerald-green (or pink/green) to pinpoint black (e.g., `08:49.833–08:50.000`, followed by `~0.92 s` solid black before `08:51.000` Cafe menu cut).
  - Any draft describing these as static pure `8-pt` flashes without the `4-pt -> 8-pt -> chromatic collapse` ramp is `IMPRECISE`.
- **4. `14:01–14:22` Palette Knife -> Dagger & Luca -> Prince Double Match-Dissolve + Atelier Silence:**
  - `3 fps` strip (`rev_check_d6_knife_3fps_1401_1422.jpg`) **CONFIRMS** both match-dissolves (`14:09.67–14:10.67` palette knife -> ornate dagger; `14:12.33–14:13.67` Luca -> Prince) and the metallic dagger-drop clang (`14:19.25`, peak `-5.8 dBFS` in `rev_check_d6_atelier_1405_1425.wav`).
  - **Spec C WRONG on `-120 dBFS` silence `14:20.0–14:21.75`:** Metallic clang decay + room tail persist across `14:19.5–14:21.0`; `<= -80 dBFS` begins only at `14:21.090` (`0.730 s`), and **exact digital zero (`-120.0 dBFS`) runs ONLY `14:21.500–14:21.810` (`0.310 s`)** (Table 1A).
- **5. `17:04–17:38` Cobalt Chalk Shift, Dual-Layer Voice & `8 fps` Rightward Deflection:**
  - `2 fps` strip (`rev_check_d6_cobalt_2fps_1704_1738.jpg`) & lossless WAV (`rev_check_d6_cobalt_1656_1740.wav`) **CONFIRM**: cobalt-blue/chalk palette shift (`17:05–17:07`), concentric eye/drooling monstrous jaws emergence (`17:11–17:32`), and **dual-layer Lara vocal mix** (`#248–#259` echoing/chorused predatory register vs. dry close-mic terrified Lara).
  - `8 fps` strip (`rev_check_d6_deflect_8fps_1733_1738.jpg`) **CONFIRMS Spec C's mechanical discovery**: Lara squeezes her eyes shut and shouts `だめっ` (`17:34.250–17:34.750`); the jaw-blade **recoils upper-right out of frame (`17:35.125–17:35.250`)**; an RGB prismatic blast erupts **on frame-right away from the Prince (`17:35.375–17:36.000`)**, shearing the stone balcony railing (`17:36.625–17:37.625`) and leaving the stunned Prince physically untouched (`17:38.000`).
  - **Verdict:** **Spec C SUBSTANTIALLY RIGHT** on deflection mechanics and timing; **Principal IMPRECISE** (dating the balcony shatter to `17:38–17:42`, ~2–4 s late).

---

#### `D7` — Epistemic Discipline, Cross-Episode Leaks, Monolith Visibility & Overstatement Guard
*Primary Assets Inspected:* `rev_check_d7_monolith1_1fps_1427_1457.jpg`, `rev_check_d7_monolith2_0p5fps_2240_2331.jpg`, `rev_check_d7_1534_cracked_vanity.png`, `rev_check_d7_1541_lisa_room.png`, `rev_check_d7_2252_dark1_bright.png`, `rev_check_d7_2301_dark2_bright.png`, `rev_check_p2_luca_wipe_1916_1922_2fps.jpg`, `rev_check_p2_luca_fireworks_gaze_2240_2244_2fps.jpg`, `rev_check_p2_shoya_wave_0948_0954_4fps.jpg`.

- **1. Floating Monolith Visibility (`14:27–14:57`, `22:40–23:31`):**
  - Across both long strips, **Luca NEVER glances upward at, tracks, or comments upon the floating dark monolith**. Whether humans cannot perceive it at all or simply fail to notice it in these shots is **NOT established in E07** and MUST remain **`GENUINELY_OPEN`**.
- **2. Principal's Cross-Episode Contamination Leaks (MUST BE PURGED FROM BLIND E07 RECORD):**
  1. **`"E06's flashlight smash"` (`OBSERVATION_LOG_FROZEN.md`, L129):** E07 shows only a cracked dressing-table mirror at `15:34` (`rev_check_d7_1534_cracked_vanity.png`); neither E06 nor a flashlight is ever shown or mentioned in E07.
  2. **`"1793 Prince"` (`OBSERVATION_LOG_FROZEN.md`, L83, 85, 116, 120, 139, 141, 180, 198):** E07 states only `二百年前` (`#013`) against a `2026` calendar (`02:29`). The year `"1793"` NEVER appears anywhere in E07.
  3. **`"Lisa's darkened studio bedroom"` + `"gold floor mirror"` (`OBSERVATION_LOG_FROZEN.md`, L189 at `23:02`):** Brightness-enhanced `rev_check_d7_2301_dark2_bright.png` shows an unpopulated dark studio/room with window curtains, studio fixtures, and an **orange industrial cable reel** (which shares a subtle prop motif with `15:34` `rev_check_d7_1534_cracked_vanity.png`), but **Lisa is NOT shown inside `23:01` and NO gold floor mirror exists in the frame!** Strictly within E07, `23:01`'s occupant identity is an **inference (`[INF]`) from the shared orange cable reel, NOT a direct visual fact**.
- **3. Testimony vs. World Law Discipline:**
  - **Grace's `#011` / `#016` / `#020`** (`お前の心が大きく動いたからだろう` / `もちろん動揺しただけかもしれん` / `本当の愛を見つける相手だという可能性もある`) is explicitly hedged by Grace herself (`だろう`, `かもしれん`, `可能性もある`) as **character hypothesis**, NOT confirmed world law.
  - **Lara's `#266`** (`あれは私の心そのもの`) is **first-person self-interpretation / testimony**, not an omniscient metaphysical law explaining the monstrous jaw-blade or monolith.
  - **Lisa's `#243–#245` lore VO** (`選ばれしプリンセスが"本当の愛"を感じたときだけ……`) is quoted mermaid lore/testimony, not independently verified mechanics.
- **4. Psychological & Romantic Overstatement Guard:**
  - **Lara (`#300–#301` `会いたくないの`):** Do not flatten into simple romantic coyness or purely conditional-love dread; E07 visuals directly motivate **fear of harming Luca** (fresh from the `17:04–17:38` jaw-blade/Prince flashback and `#266`).
  - **Luca (`09:18` double curry bread; `19:18–19:20` overpass waiting & forearm wipe; `22:42.5` fireworks gaze shift):**
    - `09:18`: Ordering/eating two curry breads could reflect clueless enthusiasm, nervousness, or embarrassment after his faceplant — avoid over-specifying inner motive.
    - `19:19.0–19:20.5` (`rev_check_p2_luca_wipe_1916_1922_2fps.jpg`): **Visually CONFIRMED** forearm/sleeve wipe across eyes right as `M_07` starts (great catch by Spec A!), yet because no tears are drawn in this wide framing, keep tears vs. sweat/fatigue strictly marked `[INF]`.
    - `22:42.5–22:43.5` (`rev_check_p2_luca_fireworks_gaze_2240_2244_2fps.jpg`): **Visually CONFIRMED** subtle iris shift leftward toward awe-struck Lara with a soft smile (great catch by Spec A!) — record the observable gaze shift without extrapolating unspoken vows.
  - **Mari (`03:01`, `10:40`, `18:17`, `19:26`, `21:49.5`, `22:56`):** Preserve the rich tension between her silent watchful glances (`03:01`, `10:40`), her quiet tear after the overpass confession (`21:49.5`, verified), and her active, generous facilitation of Lara's meeting and outing (`18:17`, `19:26`, `22:56`) without collapsing her into one-dimensional jealousy or purely selfless martyrdom.
  - **Shōya (`09:51–09:53` wave-freeze; `22:57` balcony):** `rev_check_p2_shoya_wave_0948_0954_4fps.jpg` **CONFIRMS** Shōya smiling and waving high overhead (`09:51.0–09:52.25`), then abruptly squinting/freezing open-mouthed as his arm drops mid-wave (`09:52.5–09:53.25`), cutting directly to Luca and Lara eating ice bars together (`09:53.5`). Because Shōya speaks **zero words** here, record the edited visual cause-and-reaction (`[OBS]`) while explicitly keeping romantic jealousy vs. startled recognition/protectiveness open (`[INF]`).

---

## 3. Reviewer-Selected Non-Focal Primary-Source Audit (`NF1`–`NF5`)
Five ordinary-life / supporting-character passages outside Principal's highlight beats were inspected directly via fresh strips and lossless WAVs to catch omissions, factual errors, and synthesis smoothing:

1. **`NF1` — Biwako Valley Gondola Panic & Chibi Soul-Ghost (`06:43–07:05`):**
   - *Assets:* `rev_check_nf1_gondola_1fps_0643_0705.jpg`, `rev_check_d4_gondola_0643_0707.wav`.
   - *Findings:* Confirms the gondola scene's comedic-visceral tonal whiplash — juxtaposing the background tourist mother's (`母親`, `柚木尚子`) warm Kansai cheer (`#091` `いい景色やねー`, flattened to `だね〜` in ABEMA SRT, in exchange with child `#090`/`#092`) directly against frozen sweating Lara's genuine terror wail (`#093` `うわああああー！`, sanitized to `キャ〜` in SRT), all-fours collapse on the terrace deck (`06:53–06:58`), and stylized **chibi soul-ghost with a gold halo (`07:04–07:05`)** accompanied by a tiny nasal whimper (`#098` SRT `え？`). *[Post-review adjudication erratum: original CR prose misattributed `#091` to Lara as "borrowed Kansai cheer"; direct synchronized AV + lossless WAV reinspection of `06:35–07:00` upholds Specialist B's `母親` attribution.]* Principal and Spec C largely smoothed over the comedic-register disruption of `#091/#093/#098` and the chibi ghost's abrupt formal contrast with E07's later prestige-drama mode.
2. **`NF2` — Texting Montage, Shōya's Wave-Freeze & Blond Glasses-Wearing Sweeper (`09:35–10:25`):**
   - *Assets:* `rev_check_nf2_montage_0p5fps_0935_1025.jpg`, `rev_check_p2_shoya_wave_0948_0954_4fps.jpg`, `rev_check_d7_2252_dark1_bright.png`.
   - *Findings:*
     - Diegetic chat bubbles contrast **Lara's all-hiragana elementary orthography** (`いまおわった`, `おせんたく`) with **Luca's brisk Kansai texting** (`会えへん？`, `何してるん？`).
     - Confirms Shōya's silent `09:51–09:53` wave-freeze outside the convenience store (`D7`).
     - **Supporting-character continuity catch (`10:14–10:18`):** The **blond glasses-wearing boy sweeping outside** as Lara passes (`10:14–10:18`) visually matches the **same blond glasses-wearing youth seated on the living-room sofa at `15:54`** (`NF4`) and **standing with Makoto, Mari, and Shōya on the family balcony during the fireworks at `22:52–22:56`** (`rev_check_d7_2252_dark1_bright.png`, `rev_check_d5_ed_2256_shoya_mari.png`, consistent with ED-credited household member `コータ` [Kōta]). Most drafts dropped this quiet domestic-community observer during synthesis.
3. **`NF3` — Leo's Atelier Ambush & Door-Muffled Acoustic Staging (`11:12–11:51`):**
   - *Assets:* `rev_check_nf3_leo_atelier_1fps_1112_1151.jpg`, `rev_check_nf3_leo_door_1112_1151.wav`.
   - *Findings:*
     - **Direct Refutation of Principal (`OBSERVATION_LOG_FROZEN.md`):** Principal described Leo at `11:13` as wearing *"casual shorts/T-shirt"*. `rev_check_nf3_leo_atelier_1fps_1112_1151.jpg` proves Leo has **long wavy blonde hair tied with pink ribbons, wears a light-blue dress/smock with apron-like trim, and clutches a purple plushie** (`WRONG` visual description by Principal).
     - **Acoustic Staging Catch:** When Luca shuts the wooden sliding atelier door on Leo (`11:44–11:45`), the audio mix applies textbook **physical low-pass door muffling** to Leo's shouted `#168` (`本人のためやで！`), spatially grounding the comedic sibling dynamic in real architectural acoustics.
4. **`NF4` — Washroom Mirror Ghosting, Cracked Vanity Cable-Reel Link & Karahashimae Platform Classmate (`15:11–16:20`):**
   - *Assets:* `rev_check_nf4_washroom_platform_0p5fps_1511_1622.jpg`, `rev_check_d7_1534_cracked_vanity.png`, `rev_check_d7_1541_lisa_room.png`, `rev_check_d7_2301_dark2_bright.png`.
   - *Findings:*
     - **Washroom ghosting (`15:12–15:18`):** Lara flees the washroom frame, leaving Luca's incoming chat notifications pulsing over empty bathroom paneling (`15:15–15:18`).
     - **Cracked vanity prop motif (`15:34`):** Directly beside Lisa's cracked makeup vanity sits a distinctive **orange industrial cable reel** — the **sole E07-internal visual clue** linking Lisa's room (`15:34`) to the empty darkened room cutaway during the ED (`23:01`, `rev_check_d7_2301_dark2_bright.png`), without needing Principal's external E06 leak.
     - **Domestic Baumkuchen refusal (`15:50–16:00`):** Ordinary-life domestic counterpoint where household warmth (and the blond glasses-wearing youth on the sofa at `15:54`) gently bounces off Lara's quiet withdrawal.
     - **Unspoken classmate reaction (`16:16–16:18`):** On the **Karahashimae (`唐橋前`) train platform**, the camera lingers on a **silent glasses-wearing male classmate studying Luca's downcast profile (`16:16–16:18`)** without a single line of dialogue — an understated supporting-character beat preserved by Spec A and missed by Principal/Spec C.
5. **`NF5` — Candlelit Atelier Self-Interrupt & Preserved Crimson Scale (`18:54–19:05`):**
   - *Assets:* `rev_check_nf5_leo_candle_2fps_1854_1905.jpg`, `rev_check_nf5_leo_candle_1854_1905.wav`.
   - *Findings:*
     - **Direct Refutation of Principal (`OBSERVATION_LOG_FROZEN.md`):** Principal claimed Leo at `19:00` is *"cut off by Luka shoving/hushing him"*. Both the `2 fps` strip and lossless WAV prove **Luca sits motionless in silhouette and never touches or hushes Leo**; rather, Leo (holding a handheld game console) **abruptly self-interrupts mid-word** (`「ララちゃんにでも振られっ…おっ…」`, `19:00.5–19:01.5`, mouth snapping into a wincing grimace) upon reading the heavy atmosphere in the room.
     - At **`19:04.5`**, the scene cuts directly to **Lara's single crimson mermaid scale carefully resting on a folded white cloth beside Luca's paint palette** — concrete physical evidence that Luca has kept and tended the overpass scale, anchoring his devotion in observable prop continuity rather than mind-reading.

---

## 4. Audit-Wide Epistemic Hygiene, Failure Patterns & `dialogue_index.csv` Defect Census

### 4.1 Systemic Failure Patterns Identified Across the Four Frozen Drafts
1. **Principal (`SYL_AV_E07_OBSERVATION_LOG_FROZEN.md`) — Severe Cross-Episode Contamination + Visual/Audio Confabulation:**
   - Imported **3 non-E07 external facts** (`E06 flashlight smash`, `1793 Prince`, `Lisa's studio bedroom / gold floor mirror`).
   - Confabulated **8+ observable media details** refuted by primary frames/WAVs: `00:00–00:12` sweep/sprint/heave; `03:37` Shōya behind bakery counter; `03:43–04:45` *"seated across a cafe table"* (actually standing across the pastry display counter!); `04:57` Mari speaking `#051`; `11:13` Leo in *"shorts/T-shirt"*; `18:30` phone time `"20:51"`; `19:00` Luca shoving/hushing Leo; `21:15` piano/strings entry; `23:51–23:57` ominous cello/synth drone.
   - *Action Required:* Downstream synthesis **MUST NOT** treat Principal's log as a reliable factual backbone without substituting primary-verified corrections on every item above.
2. **Spec C (`SYL_AV_E07_SPEC_C_FORM.md`) — Systemic False-Zero Audio Floor & Low-FPS Temporal Aliasing:**
   - **False `"-120.0 dBFS"` Pipeline Bug:** Repeatedly reported `-52` to `-60 dBFS` quiet dialogue/ambient tails (`23:54.5–23:58.02`, `23:41.75–23:45.48`, `14:20.0–14:21.49`) as `"exact -120.0 dBFS"` digital silence, erasing `3.5 s` of family chatter and the `-27.6 dBFS` water drip at `23:55.75`. Only `22:06.54–22:13.63` (`7.090 s`) and `21:48.16–21:49.18` (`1.020 s`) held up against deterministic `10 ms` PCM verification.
   - **Temporal Aliasing & Directional/Kanji Slips:** Mistook an 8-frame dissolve (`04:43.534–04:43.825`) for a *"single double-exposed collision frame"* from `2.5 fps` sampling; flipped chairlift profile direction (`07:51` left-facing -> *"right-facing"*); misattributed Mari's `00:12.9` hands to Lara; misprinted `川石奈奈` as `川石奈々`; overstated shoe ownership (`D2`).
3. **Spec B (`SYL_AV_E07_SPEC_B_LANGUAGE.md`) — Auditory Hallucination + Speaker/Register Slips Despite Elite Subtitle-Divergence Catches:**
   - **Major Wins:** Caught ALL SIX confirmed subtitle divergences (`05:58.2`, `06:14.1`, `#091`, `#093`, `#098`, `19:48.5` Mari cut-off onset), `21:48–21:49` exact silence, and `23:54–23:58` offscreen Kansai chatter.
   - **Material Errors:** Hallucinated **strings swelling** over `#312–#315` (`21:55–22:07`, actually bare wind dropping to `-64.3 dBFS`); claimed `"no BGM"` at `20:40–21:14`; misattributed `#029–#030/#051` to Mari and `#031` to an older male; mislabeled Grace's `166–210 Hz` contralto as `"masculine bass"`; called `23:58.00` cobalt `つづく` *"digital black at 23:58.2"*; overstated shoe ownership (`D2`) and `@Yamauchi_Ken...` (`D5`).
4. **Spec A (`SYL_AV_E07_SPEC_A_CHARACTER.md`) — Strongest Epistemic & Speaker Discipline, Minor Visual Oversights:**
   - Best overall blind isolation, patisserie speaker accuracy (`#029`, `#031`, `#051`), Lore VO (`Lisa`), micro-behavioral catches (`09:51` Shōya wave-freeze, `19:19.5` Luca eye-wipe, `21:49.5` Mari tear, `22:42.5` Luca iris shift), and `D2` `GENUINELY_OPEN` rigor.
   - **Minor Corrections Required:** Misread `D1` cold-open mechanics (`Mari reaching` / `Lara fleeing`); missed Lara's dark bare-ankled heels at `22:30` under the fireworks bench; called on-camera Shinohara (`03:41.75`) *"off-screen"*; understated Luca's `>10 s` bakery doormat sprawl as `~4 s`; collapsed `#320–#321` into one male speaker.

### 4.2 Complete 323-Cue `dialogue_index.csv` Defect Census
Audited programmatically against the untouched 323-cue ABEMA Japanese CC SRT (`さよならララ.S01E07.土曜の10時、びわ湖テラスで.WEBRip.ABEMA.ja[cc].srt`) and verified primary media:

| Defect Class | Count | Exact Scope / Examples | Downstream Impact & Handling Rule |
|---|---:|---|---|
| **Empty native `speaker` column** | **323 / 323 (100%)** | Every row has `speaker = ""` | Native JP CC track carries zero speaker tags; all attributions must be AV-verified, never assumed from `paired_speaker`. |
| **Uniform `-286 ms` timestamp offset vs. untouched ABEMA SRT** | **323 / 323 (100%)** | `start_seconds`: `-291` to `-282 ms` (median **`-286.0 ms`**); `end_seconds`: `-295` to `-277 ms` (median **`-286.0 ms`**); `0/323` JP text diffs | CSV timestamps sit ~0.29 s early relative to untouched ABEMA SRT; always cite calibrated MKV/FLAC timestamps directly. |
| **Unpaired / empty `paired_speaker` & `paired_text`** | **20 / 323 (6.2%)** | Cues `#074, #082, #094, #098, #128, #129, #143, #154, #174, #198–#203, #212–#215, #226` (mostly gasps, laughter, panting) | Never treat missing paired English entries as absent dialogue. |
| **`SIGN` on-screen typeset hijacks** | **8 / 323 (2.5%)** | `#049` (`……これ俺の` -> `SIGN: Luca Akizuki`), `#059–#060` (`Find people to follow`), `#069–#070` (`Today`), `#075–#077` (`Luca`) | English ASS sign layers overlapped spoken JP lines and overwrote both `paired_speaker` and `paired_text`. |
| **External / non-E07 / mistransliterated English-ASS speaker leaks** | **18 / 323 (5.6%)** | **`GON (GRACE)`** (16 cues: `#003, #006, #008, #011–#014, #016, #018–#020, #061–#064, #268`); **`NIKOLAI`** (`#116`, never named/credited in E07); **`YOSHIYA`** (`#321`, mistransliteration of ED-credited `祥弥` / Shōya) | **Blind-isolation hazard!** Do NOT import `GON`, `NIKOLAI`, or `YOSHIYA` into E07 canonical text; use ED-certified names (`グレイス`/Grace, `王子`/Prince, `祥弥`/Shōya). |
| **Overlapping-line `paired_speaker` misattributions** | **5+ verified** | **`#012`** (`え……？` -> `GON (GRACE)`, actually **Lara**); **`#037`** (`え？` -> `LUCA`, actually **Lara**); **`#048`** (`ん？` -> `LUCA`, actually **Lara**); **`#091`** (`いい景色だね〜` -> `FEMALE ANNOUNCEMENT`, actually **`母親` / background tourist mother** *[post-review erratum: original CR draft wrote Lara; synchronized AV/WAV reinspection upholds Specialist B]*); **`#093`** (`キャ〜` -> `FEMALE ANNOUNCEMENT`, actually **Lara**) | Caused by nearest-timestamp pairing colliding with overlapping PA/dialogue lines; **always verify overlapping lines against lossless WAV + lip-sync**. |
| **Spoken Japanese dialogue absent from BOTH SRT & CSV** | **3 verified** | `05:58.2` Mari (`俺と会って`), `06:14.1` Mari (`今週土曜日の10時、びわ湖テラスで`), `19:48.5` Mari cut-off alveolar onset (`な…`/`ラ…`) | Proves SRT + CSV alone are incomplete transcripts; direct lossless audio inspection is mandatory. |

### 4.3 Consolidated `GENUINELY_OPEN` Preservation Register
Downstream E07 synthesis MUST explicitly preserve these items as unresolved rather than collapsing them prematurely:
1. **`D2` Dripping Navy Heeled Mules Owner (`23:53–23:58`):** Strictly open between **Hypothesis A** (unannounced mermaid visitor / Lisa, backed by empty `23:01` orange-cable-reel room, adult mule silhouette, guest toes-out alignment, dry-appearing ankles on Lara at `23:46.5`) and **Hypothesis B** (Lara's own fireworks dress shoes manifesting mermaid moisture/foam, kept live by `22:30` bench proof of bare-ankled dark low-heeled shoes + static-BG painting convention on `23:46.5` footprints).
2. **`D1` Exact Physical Contact Inside `00:10.0–00:10.9` White Flash:** Strong converging evidence (`~00:09.5` effort grunt, Mari's `00:12.9–00:15.5` & `00:20.5` palms-outward follow-through, Lara's involuntary high aerial arc) supports Mari shoving/heaving Lara `[INF]`, while the literal pick-up/push contact itself is elided off-camera.
3. **`D7` Monolith Visibility to Humans (`14:27–14:57`, `22:40–23:31`):** Luca never reacts visually; E07 alone does not establish whether it is invisible to humans or selectively perceived.
4. **`D7` `23:01` Empty Darkened Room Occupant (Strictly Within E07):** Visually linked to `15:34` (Lisa's cracked vanity) ONLY via the shared orange industrial cable reel (`[INF]`), as Lisa is never depicted inside `23:01` in E07.
5. **`D7` Unspoken Character Motives:** Shōya's `09:51–09:53` wave-freeze motive, Luca's `19:19.5` forearm wipe (tears vs. sweat/fatigue), and the metaphysical truth value of Grace's `#011/#020` hypothesis and Lara's `#266` testimony (`あれは私の心そのもの`).
