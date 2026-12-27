---
episode: E08
title_ja: "第8話「決勝戦の夜」"
series_ja: "さよならララ"
series_en: "Sayonara Lara"
specialist: "Specialist B — Japanese Language and Vocal Performance"
blind_order_achieved: true
freeze_state: FROZEN
calibration_formula: "MKV = ABEMA - 0.121 s"
primary_audio_witness: "[external-primary-source-root]\\03_ai_analysis\\audio\\ep08.complete-audio.flac"
primary_subtitle_witness_ja_srt: "[external-primary-source-root]\\japanese_subtitles\\さよならララ.S01E08.決勝戦の夜.WEBRip.ABEMA.ja[cc].srt"
aligned_subtitle_witness_ja_ass: "[external-primary-source-root]\\01_subtitles\\japanese_aligned_ass\\ep08.ja.aligned.ass"
abema_srt_cue_count: 336
aligned_ass_cue_count: 336
mp4_segments_verified: 4
lossless_wav_excerpts_audited: 14
visual_verification_frames_inspected: 22
am_vocal_attack_anchors_verified: 3
subtitle_divergence_flags_logged: 33
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Specialist B Independent Blind Audit — Episode 08 (`第8話「決勝戦の夜」`)
**Domain:** Original Japanese Dialogue, Shiga/Kansai & Kyoto Dialect Ecology, Interlocutor Register Shifts, Vocal Performance & Prosodic Baselines, Acoustic Hygiene, and Exhaustive 336-Cue Subtitle Witness Verification.

---

## 1. Blind Isolation Attestation, Verified Perception Capabilities, Calibration & Cast Grounding

### 1.1 Blind Isolation Attestation
This audit was executed strictly inside the assigned blind isolation boundary. **Only** the following primary E08 media and untouched Japanese subtitle witnesses were inspected:
1. All 4 assigned 720p MP4 segments (`E08_seg1_00m00s_06m10s.mp4` through `E08_seg4_18m00s_24m01s.mp4`, covering `00:00`–`24:01`), directly perceived via `read_file`.
2. Primary read-only lossless audio FLAC (`ep08.complete-audio.flac`, 44100 Hz, 2ch, 16-bit PCM, duration `1440.124807 s`), decoded exclusively via audio-only `ffmpeg -vn -acodec pcm_s16le` (without `-hwaccel cuda`) into **14 scene-aligned lossless PCM WAV excerpts** (`wav01_cold_open_00m00s_00m52s.wav` through `wav14_car_veranda_epilogue_20m52s_22m29s.wav`, covering **100% of all 336 cues**, 0 uncovered cues), every single one directly auditioned via `read_file`.
3. Untouched E08 ABEMA Japanese CC SRT (`336` cues) and aligned JP ASS (`336` Dialogue lines), parsed in full and verified programmatically.
4. **22 visual verification frames** extracted from the 4 assigned E08 MP4 segments (using GPU-decoded `-hwaccel cuda` batch extraction) and inspected via `read_file` solely to confirm ED cast/sound credits, on-screen text/business card/tournament bracket readings, and visual speaker/setting grounding for ambiguous or off-screen audio lines.

No files in `02_Episode_Audits/`, `03_Provisional_Ledgers/`, `diag/`, `spec_a/`, `spec_c/`, `anime-manga-ln-games-analysis`, or any other episode (E01–E07, E09–E12) were read or consulted. No voice actor was identified by ear; all cast attributions derive strictly from the E08 ED frames (`frame_22m37s_ed_cast1.png`, `frame_22m38s_ed_cast2.png`).

### 1.2 Clock Calibration & Distributed Deterministic `AM` Vocal-Attack Anchors
Programmatic verification across all `336` cues confirms a constant clock offset between the aligned ASS witness and untouched ABEMA JP CC SRT (`ASS - SRT`: min `-0.125 s`, max `-0.116 s`, mean **`-0.121 s`**; **`MKV = ABEMA - 0.121 s`**). All `MM:SS` timestamps in this report follow the calibrated MKV episode clock.

To verify acoustic-to-caption synchronization without drift across the full runtime, three primary distributed `AM` vocal-attack anchors (plus two supplemental backups) were measured deterministically in Python (`numpy` + `scipy.io.wavfile`, 250–3500 Hz speech-band RMS envelope crossing +8 to +10 dB above local pre-onset floor sustained ≥15 ms in 5 ms hops):

| Anchor ID | Position | Calibrated MKV `MM:SS` | Cue | Speaker | Verbatim ABEMA JP Quote | ABEMA SRT Start | Aligned ASS Start | Measured PCM Vocal Onset | `Onset - ASS` | `Onset - SRT` |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|
| **AM-1 (Early)** | `02:25` | `02:25.09` | 20 | 草津 (Coach) | `よぉし 今日は午前で終わりや!` | `145.211 s` | `145.090 s` | **`145.099 s`** | `+0.009 s` | `-0.112 s` |
| **AM-2 (Mid)** | `13:31` | `13:31.29` | 181 | 誠 (Father) | `今日も はりきって応援するで!` | `811.411 s` | `811.290 s` | **`811.468 s`** | `+0.178 s` | `+0.057 s` |
| *AM-2b (Backup)* | `11:44` | `11:44.85` | 159 | 場内アナウンス | `ただいまの競技の結果は……` | `704.971 s` | `704.850 s` | **`705.028 s`** | `+0.178 s` | `+0.057 s` |
| **AM-3 (Late)** | `22:15` | `22:14.95` | 331 | 茉里 | `ほんまかな` | `1335.068 s` | `1334.950 s` | **`1334.979 s`** | `+0.029 s` | `-0.089 s` |
| *AM-3b (Backup)* | `21:10` | `21:10.22` | 306 | 茉里 | `どうすんの？これから` | `1270.337 s` | `1270.220 s` | **`1270.423 s`** | `+0.203 s` | `+0.086 s` |

*Result:* Acoustic vocal attacks align cleanly to the calibrated MKV/ASS clock across early (`+9 ms`), mid (`+178 ms`, reflecting natural caption pre-roll before consonant attack), and late (`+29 ms`) episode boundaries with zero cumulative drift.

### 1.3 Verified E08 Cast & Sound Staff (Strictly from E08 ED Frames)
- **Cast (`frame_22m37s_ed_cast1.png`, `frame_22m38s_ed_cast2.png`):**
  - **ララ:** 菱川花菜 | **茉里 (大津茉里):** 川石奈奈 | **グレイス (`ゴンちゃん`, bedroom aquarium fish, verified `fr_06m02s_grace.jpg`):** 深見梨加 | **ルカ:** 村瀬 歩 | **リサ (`潮見リサ`, 琵琶湖博物館, verified `fr_05m35s_card.jpg`):** 津田美波 | **コータ:** 山本和臣 | **ローワン:** てらそままさき | **祥弥 (Mari's older brother):** 大野智敬 | **誠 (Mari's father):** 真殿光昭 | **江万 (Mari's grandmother):** 住友七絵 | **恵子 (Mari's mother, hospital flashback `fr_20m26s_hosp1.jpg`):** 相川奈都姫
  - **福知山 (`福知山 誉`, 京都府 文英高校, finals opponent `fr_11m51s_bracket.jpg` / `fr_19m50s_homare.jpg`):** 生田 輝 | **草津 (boxing coach):** 武蔵真之介 | **長浜 (`長浜 千緒`, 滋賀県 膳所南高校 teammate/senior `fr_11m51s_bracket.jpg` / `fr_15m45s_senpai.jpg`):** 相羽あいな | **三好:** 有坂涼香 | **副部長:** 長谷川 禄 | **女子部員:** 小畑穂奈美 / 岡本美歌 / 小林 都 | **男子部員:** 田村僚佑 | **釣り人:** 土井正昭
- **Sound Production (`frame_23m09s_ed_sound.png`):** 整音: 鶴巻慶典 / 音響制作: サウンドチーム・ドンファン / 録音スタジオ: studio Don Juan.

---

## 2. Strict Acoustic Hygiene & Deterministic Vocal Register (`F0`) Benchmarks

### 2.1 Objective BGM vs. Ambient/Silence Verification
To eliminate impressionistic misattribution of background score vs. ambient beds, non-speech windows across all major quiet/transitional scenes were both auditioned on lossless PCM WAVs and measured deterministically for RMS level (dBFS), Spectral Flatness Measure (`SFM`, where lower values indicate strong harmonic/tonal BGM and higher values indicate broadband noise), and spectral peak-to-median ratio (`PeakRatio`):

| Scene Window (Calibrated MKV) | WAV Witness | Direct Lossless Audit Finding | RMS (dBFS) | Median SFM | PeakRatio | Acoustic Classification |
|---|---|---|---:|---:|---:|---|
| Cold open night walk (`00:03–00:05`) | `wav01` | Fingerpicked acoustic guitar arpeggio over night footsteps | `-31.22` | `0.0109` | `8409.5` | **Genuine BGM** |
| Lakeside pre-collapse (`06:38–06:43`) | `wav05` | Evening lake water/air stillness; NO musical score | `-43.36` | `0.0217` | `3384.0` | **Pure Ambient (NO BGM)** |
| Room recovery onset (`07:46–07:49`) | `wav06` | Minimalist brooding piano & low strings entering beneath breaths | `-43.09` | `0.0383` | `1650.7` | **Genuine BGM** |
| Post-climax silence (`10:04–10:07`) | `wav07` | Piano fully faded; quiet indoor room tone + soft rustling | `-54.13` | `0.0751` | `900.0` | **Pure Room Tone (NO BGM)** |
| Domed sanctuary transition (`12:58–13:01`) | `wav09` | Cicada/outdoor wash transitioning into echoing aquatic chamber hum | `-48.12` | `0.3933` | `36.4` | **Broadband Ambient (NO melodic BGM)** |
| Embankment start (`13:36–13:38`) | `wav10` | Outdoor cicadas, gravel footsteps, Luka's running breaths | `-49.56` | `0.0552` | `1232.7` | **Pure Outdoor Ambient (NO BGM)** |
| Finals knockout drop (`20:07–20:14`) | `wav13` | 10-second stunned near-silence following Cue 291 (`あっ！！`) | `-59.81` | `0.0173` | `2466.1` | **Stunned Near-Silence (NO BGM)** |
| Veranda epilogue (`21:07–21:10`) | `wav14` | Luminous solo piano + sustained gentle strings over quiet night air | `-35.09` | `0.0028` | `62562.3` | **Genuine BGM (Confirmed)** |

*Additional Verified Acoustic Beds:*
- `04:13–05:05` (`wav03`) & `05:06–05:58` (`wav04`): Sparse metallic/clock-like minimalist pulses and low brooding plucked drone (NOT lush strings); `11:13–11:30` (`wav08`): Minimalist echoing piano paired with an unmistakable **rhythmic ticking clock** behind Risa & Lara; `12:00–12:46` (`wav09`): Delicate eerie celesta/music-box + piano spanning both Risa's room speech and Mari/Grace's bedroom scene; `13:01–13:29` (`wav09`): **No melodic BGM** — large-chamber aquatic hum + architectural dome reverb (`fr_13m06s_sanctuary.jpg`); `19:05–19:19` (`wav12`) & `19:24–20:15` (`wav13`): **ZERO BGM** during Mari's 18-second hyperventilation collapse and final clash with Homare.

### 2.2 Deterministic YIN `F0` Vocal Register Benchmarks (Adult Female Contralto vs. Male Bass/Baritone & Within-Character Shifts)
To ensure strict acoustic objectivity — specifically preventing deep female contralto voices (**グレイス / 深見梨加**) from being misclassified as male bass — voiced pitch (`F0`) was measured directly on lossless PCM WAVs using the octave-error-resistant YIN CMND algorithm (`win = 46 ms`, `hop = 10 ms`, `yin_thresh = 0.18`):

| Character (Verified ED Cast) | Audited Window / Cue(s) | Voiced Frames (`n`) | Median `F0` (Hz) | IQR `p25–p75` (Hz) | Objective Register & Analytical Note |
|---|---|---:|---:|---:|---|
| **グレイス** (深見梨加) | `wav04` Cue 77 (`06:01`) | `63` | **`185.5 Hz`** | `166.8–219.7` | **Deep adult female contralto** (clean tank room tone; NOT male bass) |
| **グレイス** (深見梨加) | `wav04` Cue 80 (`06:09`) | `33` | **`232.3 Hz`** | `143.5–241.6` | Contralto range descending to `143.5 Hz` (`p25`) on `誰から 聞いた` |
| **グレイス** (深見梨加) | `wav10` Cue 205 (`14:39`) | `78` | **`177.4 Hz`** | `171.7–194.8` | Deep contralto imperative (`本当の愛を探せ ララ`) in same mix as Rowan |
| **ローワン** (てらそままさき) | `wav10` Cue 201 (`14:25`) | `93` | **`129.6 Hz`** | `91.7–188.7` | **True adult male bass/baritone** — ~48 Hz below Grace in same `wav10` mix |
| **草津** (武蔵真之介) | `wav11` Cue 211 (`15:30`) | `98` | **`143.7 Hz`** | `126.1–163.7` | Adult male baritone (locker room); rises to `213.7 Hz` shouting in gym (Cue 20–21) |
| **誠** (真殿光昭) | `wav14` Cue 303 (`20:55`) | `27` | **`146.2 Hz`** | `105.0–148.6` | Adult male baritone (car); rises to `204.7 Hz` shouting outdoors (Cue 181) |
| **釣り人** (土井正昭) | `wav10` Cues 208–209 (`15:14`) | `54` | **`187.5 Hz`** | `156.3–212.8` | Older male voice pushed upward by shouted vocal effort over boat motor |
| **リサ** (津田美波) | `wav09` Cues 175–177 (`13:01`) | `275` | **`201.4 Hz`** | `185.7–230.8` | Controlled adult female mezzo (`257.8 Hz` outdoors Cue 46–47; below Lara baseline) |
| **恵子** (相川奈都姫) | `wav13` Cues 292–294 (`20:16`) | `194` | **`229.1 Hz`** | `202.7–319.3` | Warm, breath-softened adult female maternal voice |
| **福知山 誉** (生田 輝) | `wav13` Cue 286 (`19:48`) | `52` | **`194.8 Hz`** | `119.9–209.9` | Teen female rival; gritty low snarl (`p25 = 119.9 Hz`) erupting into combat roar |
| **ルカ** (村瀬 歩) | `wav10` Cues 183–189 (`13:38`) | `459` | **`250.8 Hz`** | `217.4–304.1` | Expressive youth male high-register timbre |
| **茉里** (川石奈奈) — *Baseline* | `wav01` Cue 14 / `wav02` Cue 34 | `121 / 98` | **`217.1 / 247.3 Hz`** | `203.5–261.7` | Conversational deadpan/Kansai baseline (`252.6 Hz` restored at veranda Cue 331–334) |
| **茉里** (川石奈奈) — *Argument Peak* | `wav06` Cues 124–129 (`09:10`) | `128` | **`441.0 Hz`** | `380.1–513.3` | **+194 to +224 Hz spike** above baseline during strained emotional clash |
| **ララ** (菱川花菜) — *Baseline* | `wav01` Cues 2–4 (`00:05`) | `196` | **`307.9 Hz`** | `266.8–328.6` | Bright youthful standard feminine baseline (`284.8 Hz` warm epilogue Cue 332–336) |
| **ララ** (菱川花菜) — *Breakdown Peak* | `wav07` Cue 138 (`09:47`) | `36` | **`536.3 Hz`** | `473.8–657.8` | **+228 Hz spike** above baseline on raw cracking shriek `こわいに決まってるでしょ!!` |

*Transparent DSP Caveat:* On heavily hushed/whispered lines overlaid with resonant solo piano (specifically Mari's Cue 139 `私... あんたに 死んでほしく...` in `wav07`, where YIN returns `332.4 Hz`), low-amplitude unvoiced breath causes the pitch tracker to lock onto concurrent piano harmonics; such whisper lines are therefore characterized strictly by direct auditory assessment rather than raw YIN `F0`.

---

## 3. Dialectal Ecology — Shiga/Kansai Morphology, Kyoto Kinship & Sociolinguistic Stratification

Episode 08 constructs a sharply stratified sociolinguistic world pitting an earthy, multi-generational **Shiga/Kansai** terrestrial community (and its **Kyoto** athletic rival) against an elevated, standard-to-archaic **mermaid/aquatic** linguistic sphere.

### 3.1 Shiga / Kansai Morphological Inventory (Directly Verified Across Generations)
| Feature Class | Verified E08 Examples (Calibrated MKV `MM:SS`, Cue, Speaker) | Sociolinguistic Function |
|---|---|---|
| **`-hen` / `-hin` Negatives** | `慣れてへんちゃう` (`00:40`, C014, 茉里); `言ってくれへんかったん` (`07:03`, C090, 茉里); `連絡取れへんの?` (`11:01`, C147, 誠); `いーひんの？` (`13:38`, C183, ルカ); `取ってへん` (`13:46`, C187, 茉里); `帰ってこーへん` (`13:52`, C190, 茉里); `聞こえへんわ！` (`15:14`, C208, 釣り人); `聞こえへんねんけど` (`16:01`, C221, ルカ); `こーへんの！？` (`17:07`, C249, ルカ) | Note authentic Shiga/Kansai **`いーひん`** (`いる` -> `いーひん`, distinct from Osaka's `おらへん`) and vowel-lengthened **`こーへん`** across both youth speakers (Luka & Mari). |
| **`-n` Plain Negatives & `nen` Emphatics** | `よう分からん` (`00:22`, C010, 茉里); `言わんのやな` (`12:37`, C172, 茉里); `知らんねん / 分からん！` (`14:06`, C197, 茉里); `平気なフリすんねん！` (`09:10`, C124, 茉里); `言うこと 聞かんねん……` (`19:45`, C285, 茉里) | `すんねん` / `知らんねん` / `聞かんねん` mark peak emotional pressure, defensive outburst, or exasperated insistence. |
| **Kansai Copula `ya` & Sentence-Finals (`yan` / `yade` / `yanen` / `yaro` / `yanna`)** | `どやった？` (`00:04`, C001, 茉里); `何やねん` (`00:14`, C005, 茉里); `よかったやん` (`00:20`, C008, 茉里); `おそかったやん` (`00:47`, C018, 祥弥); `心配したで` (`00:48`, C019, 江万); `終わりや!` (`02:25`, C020, 草津); `うそやんな` (`06:05`, C079, 茉里); `会ったで` (`06:50`, C085, 茉里); `急やったな` (`10:55`, C144, 誠); `くれるんやろ` (`11:05`, C149, 江万); `決勝やで……!` (`11:54`, C163, off-screen); `応援するで!` (`13:31`, C181, 誠); `おかしいやん` (`14:00`, C194, ルカ); `上がるもんや` (`15:30`, C211, 草津); `やる気なったやないか` (`15:46`, C217, 草津); `心配したんやで` (`16:18`, C229, ルカ); `嫌や！！` (`18:57`, C276, 茉里); `そうやマリー` (`19:54`, C288, 誠); `説教やで！` (`20:55`, C303, 誠); `今まで通りやん` (`21:15`, C308, 茉里); `かっこいいやろ？` (`21:45`, C320, 茉里); `絶対 やで` (`22:19`, C333, 茉里) | Unifies every terrestrial household, school, and lakeside speaker across three generations (grandmother 江万 -> parents 誠/恵子 & coach 草津 & fisherman -> teens 茉里/祥弥/ルカ/長浜). |
| **`oru` Existential & `-toru` Aspectual** | `今はどこにおるん?` (`13:41`, C184, ルカ); `......寝とる......` (`21:00`, C304, 誠); `何言うてるんですか!` (`15:44`, C216, 長浜) | Authentic Kansai progressive/resultative (`-toru`, `-teru` with `yūteru` vowel retention). |
| **Adverbial `yō`, `-te mouta`, `chau`, `akan`, `seyana`, `ku`-Drop** | `よう分からん` (C010); `よう見ろ！` (`11:36`, C157, 草津); `よう似てるわ` (`21:02`, C305, 誠); `来てもうた` (`16:52`, C246, ルカ); `ちゃう` (`12:44`, C174, 茉里); `そんな顔ちゃうで` (`15:36`, C213, 草津); `あかん` (C117, C274, C280, 茉里); `せやな` (`21:37`, C316, 茉里); `冷たない？` (`14:10`, C199, ルカ); `ちょっとは楽なった？` (`07:50`, C101, 茉里); `プロになろかな` (`21:51`, C322, 茉里) | High-authenticity morphological density; note direct contrast within 10 s between Mari's particle-dropped `楽なった？` (`07:50`, C101) and Lara's full standard `楽になったみたい` (`08:02`, C104). |
| **Local Shiga Toponymy & Kyoto Dialect Kinship** | PA readings: **`膳所南` = `ぜぜみなみ`** (`11:46`, C160; `16:46`, C242); **`文英` = `ぶんえい`** / **`福知山 誉` = `ふくちやま ほまれ`** (`16:51`, C245); Homare's Kyoto Kansai **`なんやねん その顔っ`** (`19:48`, C286) | Accurate local Shiga reading (`Zeze-minami`); Kyoto opponent Homare shares identical Kansai syntax (`なんやねん`) with Shiga's Mari, creating an uncanny vocal mirror. |

### 3.2 Aquatic / Mermaid Linguistic Sphere vs. Terrestrial Dialect
- **ララ (`菱川花菜`):** Warm, clear, storybook-adjacent **standard feminine Japanese** (`なの`, `わよ`, `のよ`, `でしょ`, `わ`), politely using `-さん` for elders (`誠さんに教えてもらったの!`, `02:37`, C025) and katakana-marked lexical innocence for unfamiliar human words (`オウダンマクっていうのよ`, `02:35`, C024).
- **リサ (`津田美波`):** Elevated, aristocratic **literary-archaic standard feminine** (`お父さまたち`, classical adnominal `忌まわしき魔女`, `棲家`, refined `かしら?`, literary `ええ` / `けれど`, C054–C059, C164–C167). Even when offering maternal warmth (`ゆっくり……ここに慣れればいいわ`, `11:25`, C155), her syntax maintains regal distance from the colloquial Kansai world — cracking only once under panic into colloquial contempt (`人間なんかと……無理なの!`, `17:55`, C258).
- **ローワン (`てらそままさき`):** Hostile archaic-literary masculine declarative (`人間どもは……醜く忌むべき存在だ`, `14:25`, C201 — pejorative plural `-domo`, classical `忌むべき`).
- **グレイス (`深見梨加`):** Blunt, rough, plain-register contralto (`……なんだ`, `……誰から 聞いた`, `……リサめ……`, `……そう 言ってほしいのか?`, `本当の愛を探せ ララ`, C077, C080, C171, C173, C205) — eschewing both Kansai markers and aristocratic feminine particles (`わ`/`かしら`).

### 3.3 Bilateral Code-Accommodation & Emotional-Bedrock Register Stripping
1. **Lara's Sole Kansai Lexical Adoption (`22:14–22:18`, Cues 331–332):** Across all 336 cues, Lara speaks pure standard Japanese — until Mari asks shyly in Kansai **`ほんまかな`** (`22:14`, C331) and Lara affectionately echoes her lexical stem while retaining her own feminine particle: **`ほんまよ`** (`22:16`, C332). This single hybrid token represents classic **speech accommodation / bilateral convergence**, linguistically sealing their reconciliation.
2. **Mari's Emotional-Bedrock Particle Stripping (`08:29–08:35` C110–C111; `09:56–10:01` C139–C140; `18:59` C277):** At three peaks of existential vulnerability, Mari drops assertive Kansai particles (`ねん`/`で`/`やん`) into stripped-down forms: `人間と結ばれた人魚なんて いないって聞いた… / それでも?` (C110–C111), `私... あんたに 死んでほしく... / ない` (C139–C140, retaining only intimate `あんた`), and `......負けたくない！` (C277, immediately pivoting out of Kansai `あかん！ / 嫌や！！`).
   - *Alternative Explanation (Methodological Rigor):* Rather than pure "Tokyo-standard code-switching," modern Shiga youth routinely use `～てほしくない` and `～たくない` natively alongside `～てほしない` / `～たない`; thus the perceptual shift is driven jointly by **morphological simplification** (shedding emphatic Kansai sentence-final armor `ねん`/`で`/`やん`) and **extreme prosodic stripping** (hushed whisper in C139–C140; raw unguarded scream in C277).

---

## 4. Interlocutor Register Shifts, Address-Form Trajectories & Structural Verbal Motifs

### 4.1 Mari's Dynamic Interlocutor Code-Switching Map
Mari exhibits the episode's widest sociolinguistic range depending on interlocutor status and emotional state:
- **With Lara (baseline & epilogue):** Relaxed, deadpan affectionate Shiga/Kansai (`どやった？`, `よかったやん`, `せやな`, `絶対 やで`).
- **With Risa (unfamiliar authoritative adult, `04:24–04:39`, C048–C051):** Immediate **Kansai-keigo hybrid** — inserting polite `-んですか` / `-どうですか` while preserving local lexicon/phonetics (`……ホンマにララのお姉さんなんですか？`, `言ったら [ゆったら] どうですか?`). Contrasts sharply with Risa's cold surname-plus-given-name yobisute (`初めまして 大津茉里`, `04:04`, C046).
- **With Coach 草津 (`15:35–15:44`, C212–C215):** Clean switch into disciplined **sports-club keigo** (`はい……` / `気のせいです`), immediately followed by an iconic **boxing-slang + keigo hybrid** (`ボコボコに してきます`, C215), prompting Senpai 長浜 (`相羽あいな`) to protest in her own Kansai-keigo hybrid (`一年に何言うてるんですか!`, `15:44`, C216).
- **With Otsu Family & Luka during Crisis (`11:02–11:11`, C148–C150; `13:44–14:11`, C185–C197):** Abrupt withdrawal into terse, clipped, flat defensive Kansai (`ムリ スマホ置いてった`, `……知らん`, `うっさい`), culminating in her three-stage `知らん` escalation to Luka (`……知らん` flat -> `知らん……` tight whisper -> `知らんねん 人魚のことなんか 分からん！` explosive shout).

### 4.2 Mari's Address-Form Trajectory for Risa (Micro-Tracking Pragmatic Escalation)
Across four scenes, Mari's kinship label for Risa systematically strips away politeness as emotional urgency mounts:
1. `04:24` (C048, polite to Risa's face): **`ララのお姉さん`**
2. `06:50` (C085, blunt disclosure to Lara): **`あんたのお姉ちゃん`**
3. `07:58` (C103, careful while tending collapsed Lara): **`お姉さんが今のララに 効くって……`**
4. `08:48` (C115, harsh desperate ultimatum): terse, clipped **`お姉`** (`あんた……もう……お姉のとこ 帰りっ` + Kansai imperative `帰りっ`)

### 4.3 Four Episode-Spanning Structural Verbal Motifs
1. **The `顔` (Face) 4-Point Structural Arc:**
   - `09:15–09:18` (C128–C129, Mari -> Lara): **`じゃあ 何やねん / その顔っ`** (explosive Kansai indictment of Lara's forced smile).
   - `15:36` (C213, Coach 草津 -> Mari): **`……お前 今 全然そんな顔ちゃうで`** (calling out Mari's distracted ring face).
   - `19:48` (C286, Kyoto rival 福知山 誉 -> Mari): **`なんやねん その顔っ`** (verbatim Kansai mirror hurled back at Mari during the finals!).
   - `21:02` (C305, Father 誠 -> sleeping Mari & Lara): **`よう似てるわ...... この寝顔`** (tender domestic resolution closing the motif).
2. **The `こわい` (Fear) Arc:** Lara's calm innocent question (`こわくないの?`, `03:15`, C040) -> raw breakdown shriek (`こわいに決まってるでしょ!!`, `09:47`, C138) -> clear-eyed acceptance (`わたしもこわかった / でも......こわくても...... / だから こわくても……！`, `18:04–18:40`, C260–C261, C270) -> quiet epilogue vow (`私はもう 恐れない / たとえ こわくても……`, `21:17–21:24`, C309–C310).
3. **Deadpan Q&A & Mirrored Teasing Symmetry:** Living-room Q&A (`03:05–03:14`, C035–C039: `勝って どうするのよ / もっと強いやつと戦う / そのあとは? / さらに強いやつと……`) is re-enacted verbatim on the veranda (`21:32–21:49`, C313–C321), bracketed by perfectly mirrored `ふうん` callbacks (`ふうん…… / ふうんって何よ`, C311–C312 <-> `ふうん...... / ふうんって何や`, C325–C326).
4. **Ideological Re-Signification of `光`:** Risa defines `光` as exclusively oceanic/ancestral (`海の世界への深い愛によって / 光を生んできた......例外は 無いわ`, `13:04–13:11`, C176–C177); Lara directly subverts this using emphatic focus particle **`こそ`**: **`この地上にこそ 光を感じるの……!`** (`18:34`, C269).

---

## 5. Within-Character Vocal Baselines, Baseline-Referenced Shifts & Paralinguistic Architecture

### 5.1 Major Character Profiles (Baseline vs. Shifts + Alternative Explanations)
- **茉里 (`川石奈奈`):**
  - *Baseline:* Compact, low-mid conversational Kansai (`~217–247 Hz`), tight dynamic envelope, dry deadpan timing (`何やねん` C005, `……嬉しいわ` C027, `それでも私が勝つけどな` C034).
  - *Shift 1 (Panic Breakdown, `06:02–06:08` C078–C079):* Rapid breathless stutters (`ララが……ララが泡になるって……`) and pitched pleading `そんなんうそやんな`, trailing into 4 seconds of ragged shaking breaths after Grace's silent confirmation.
  - *Shift 2 (Lakeside Argument Surge -> Bedrock Whisper, `08:48–10:01` C115–C140):* Pitch rockets +200 Hz above baseline (`441.0 Hz` median on C124–C129) with choked mid-clause sobbing (`09:16.5`), then collapses completely into a flat, breath-starved whisper (`私... あんたに 死んでほしく... / ない`, with a ~0.8 s beat before the near-inaudible `ない`).
  - *Shift 3 (Shutdown -> Combat Exhaustion -> Restored Warmth):* Monosyllabic shutdown at dinner/embankment (`知らん`, C150, C185), 18 seconds of wheezing hyperventilation (`19:25–19:43`) erupting into raw combat screaming (`言うこと 聞かんねん……`, C285), finally softening into warm affectionate hush (`ほんまかな / ...絶対 やで / 絶対...約束な`, C331–C334).
  - *Alternative Explanations:* Mari's rapid panting and hoarse breaking voice in `wav12`–`wav13` (`18:56–20:04`) arise primarily from cumulative **physiological athletic exhaustion and body blows**, amplified (not solely caused) by emotional distress over Lara. Similarly, her clipped monosyllables at dinner (`11:02–11:11`) could reflect normal pre-tournament mental focus as well as emotional suppression — though her subsequent outburst at Luka (`14:06`, C197) disambiguates the latter as dominant.

- **ララ (`菱川花菜`):**
  - *Baseline:* Luminous, buoyant standard feminine (`~285–308 Hz`), light chuckles (`うふふっ`, C006), eager upward inflections (`素敵でしょ!`, C026).
  - *Shift 1 (Physical Deterioration & Forced Bravado, `00:29–00:38`, `03:21–03:43`, `08:35–08:45`):* Audible ragged panting, wobbles, and tremulous exhales repeatedly undercut her bright verbal reassurances (`大丈夫！`, C013, C044, C113).
  - *Shift 2 (Monologue Unraveling & Peak Shriek, `09:19–09:50` C130–C138):* Increasingly rapid gasps fracture her domestic future list (`09:23–09:32`), throat constricts mid-word inside `仲良くっ……なって……` (`09:34.5`), dissolves into ~4.3 s of uncaptioned weeping (`09:43.5–09:47.8`), and explodes at **`536.3 Hz` median** on `こわいに決まってるでしょ!!` (`09:47.8`, C138) over a sudden BGM drop.
  - *Shift 3 (3-Step `私は……` Resolution Crescendo):* Hollow tearful whisper over phone filter (`16:41`, C239) -> shaky hesitant onset (`17:14`, C251) -> soaring, steady full-voice declaration (`17:20`, C253) carried into calm, resonant ideological conviction (`17:50–18:46`, C256–C271).

- **リサ (`津田美波`):**
  - *Baseline:* Poised, velvety, lower-mid adult female (`201.4–257.8 Hz`), measured cadence with deliberate dramatic pauses (`ララを…… / 返して欲しいの`, C049–C050; `死んで しまう……`, C064).
  - *Shifts:* Softens into sorrowful echoed pleading in flashback (`07:16–07:35`, C092–C097); drops into a **chilling hushed whisper** on `もう邪魔は させない!` (`12:25`, C170); maintains hypnotic large-chamber resonance in the domed sanctuary (`13:01–13:27`, C175–C180); and shatters completely for the first time into frantic high-pitched shouting (`ララ!`, `17:45`, C254; `無理なの!`, `17:55`, C258).

- **グレイス (`深見梨加`):** Rich, authoritative **adult female contralto** (`177.4–232.3 Hz`, `p25` down to `143.5 Hz`), physically emanating from the tiny aquarium fish (`fr_06m02s_grace.jpg`), pairing groggy nonchalance (`んー……なんだ`, C077) with weighty, economical authority (`……誰から 聞いた`, C080; `本当の愛を探せ ララ`, C205).

- **誠 (`真殿光昭`):** Boisterous, warm Kansai father baseline (`今日も はりきって応援するで!`, `204.7 Hz`, C181; `そうやマリー`, C288) -> hushed, grief-softened tender backchannels (`うん`, `ああ……`, C293, C301) during the snowy hospital flashback (`fr_20m26s_hosp1.jpg`, `fr_20m44s_hosp2.jpg`) -> amused parental warmth (`帰ったら説教やで！` melting into `......寝とる...... / よう似てるわ...... この寝顔`, `146.2 Hz`, C302–C305). *(Visual frame `fr_19m24s_shout.jpg` confirms Father 誠 — NOT Luka — shouts `まりっ`, Cue 281 at `19:23.84`.)*

- **福知山 誉 (`生田 輝`):** Single explosive finals line (`なんやねん その顔っ`, `19:48`, C286) showcasing an extraordinary bimodal vocal delivery — starting in a gritty low snarl (`p25 = 119.9 Hz`) and erupting into a fierce combat roar (`194.8 Hz` median).

### 5.2 Spatial-Acoustic Engineering & Conversational Turn-Taking
1. **Dynamic Telephone Bandpass Perspective Switching (`15:55–17:22`, `wav11`):** Every visual cut between Luka (arena) and Lara (lake boat) instantaneously flips the narrowband telephone filter between speakers, pairing clean-mic boat wind/engine masking on Lara's side with cavernous hall-reverb PA announcements on Luka's side. *Alternative Explanation:* Luka's shouted repetition (`もっと大きく言って？`, C233) and the fisherman's elevated pitch (`187.5 Hz`, C208–C209) are driven primarily by **diegetic acoustic masking** (Lombard effect over outboard engine + lake wind) rather than purely emotional agitation.
2. **Simultaneous 3-Layer Overlap (`16:42–16:58`, Cues 239–248):** Continuous hall-reverb PA announcements (`赤コーナー膳所南高等学校大津茉里 / 青コーナー文英高等学校福知山誉`) weave directly beneath Lara's stunned recognition (`茉里の……試合……?`) and Luka's rapid Kansai excitement (`来てもうた / はじまりそうやで!`).
3. **Off-Screen Attribution Discipline (`11:52–11:57`, Cues 161–163):** Visual checks (`fr_11m53s_fam1.jpg`, `fr_11m56s_fam2.jpg`) show Cues 161–163 (`まり すごい…… / うん / 明日 決勝やで……!`) are delivered **off-screen** over the tournament bracket board and corridor cut (audibly matching male Otsu family voices, Father 誠 / Brother 祥弥, with no on-screen lip-sync shown — flagged explicitly as off-screen vocal attribution).

---

## 6. Divergences Between Literal Japanese Wording and Performed Pragmatic Force

| Calibrated MKV | Cue | Speaker | Verbatim ABEMA JP Quote | Literal Surface Meaning | Performed Pragmatic Force (Verified on Lossless PCM) |
|---|---:|---|---|---|---|
| `00:36` / `03:34` / `08:40` | 13, 44, 113–114 | ララ | `大丈夫！転びそうになっちゃった！` / `私 大丈夫 / 明日にはもっと元気になるわっ` | Calm reassurance of physical well-being | **Brittle defensive bravado**: forced bright vocal lift delivered directly over audible panting, breath catches, and physical collapse. |
| `02:44` | 27 | 茉里 | `……嬉しいわ` | "I'm happy" (warm gratitude) | **Stoic shy embarrassment**: delivered in deadpan flat low monotone with a mild exhale (`わ` = flat Kansai assertion, NOT high Tokyo feminine `わ`). |
| `06:09` | 80 | グレイス | `……誰から 聞いた` | Neutral information-seeking question ("Who told you?") | **Unspoken fatal confirmation**: answering Mari's plea "that's a lie, right?" with a low flat evasion confirms Lara is truly dying, instantly triggering Mari's 4-second trembling hyperventilation. |
| `11:02–11:11` | 148, 150 | 茉里 | `ムリ スマホ置いてった` / `……知らん` | Simple factual inability / lack of knowledge | **Emotional stonewalling**: flat, shut-down staccato deflecting family concern to hide the previous night's confrontation. |
| `11:16–11:29` | 152, 155 | リサ | `安心して……これでしばらくは持つ……` / `ゆっくり……ここに慣れればいいわ` | Gentle, soothing maternal care | **Velvet enclosure / veiled containment**: serene softness juxtaposed with audible clock-ticking and Risa's concealed knowledge (`一時しのぎ`, C105). |
| `12:25` | 170 | リサ | `もう邪魔は させない!` | Exclamatory warning/shout (`!`) | **Chilling whispered possessiveness**: performed as an ultra-quiet, breathy, intimate whisper — far more menacing than an exclamation. |
| `14:06` | 197 | 茉里 | `知らんねん 人魚のことなんか 分からん！` | Claim of total ignorance & indifference | **Guilty helplessness**: explosive defensive outburst driven by knowing too much and feeling powerless to save Lara. |
| `15:41–15:44` | 214–215 | 茉里 | `気のせいです` / `ボコボコに してきます` | Polite denial + violent street slang | **Disciplined fighting-spirit reset**: stiff polite cover immediately pivoted into gritty athletic resolve, delighting Coach 草津 (`やる気なったやないか`). |
| `22:19–22:24` | 333–334 | 茉里 | `...絶対 やで` / `絶対...約束な` | Playful insistence on getting a celebratory cake | **Plea for Lara's survival**: hushed, earnestly urgent repetition of `絶対` with a mid-phrase catch pragmatically reprises `死んでほしくない` (C139–C140) — binding Lara to stay alive into the future. |

---

## 7. Comprehensive 336-Cue Subtitle Witness Audit (`SUBTITLE_DIVERGENCE_SUSPECTED` Ledger)

All `336` cues of the untouched ABEMA JP CC SRT were audited chronologically against the 14 lossless PCM WAV clips (`wav01`–`wav14`). Every divergence is flagged below as `SUBTITLE_DIVERGENCE_SUSPECTED` without modifying or silently overriding the untouched primary caption witness.

*Summary Breakdown (`33` logged items):* **3** complete uncaptioned spoken dialogue lines; **4** wording / particle / dialect-contraction / lexical-realization shifts; **3** punctuation / orthographic pragmatic-force mismatches; **23** omitted turn-triggering nonverbals, backchannels (`aizuchi`), breakdown weeping, referee commands, or heavily compressed multi-beat boxing exertions.

| # | Flag Status | Calibrated MKV `MM:SS` | Cue / Anchor | Verbatim ABEMA JP Quote | Audible Lossless PCM Speech / Nonverbal | Category | Pragmatic / Analytical Impact |
|---:|---|---|---|---|---|---|---|
| 1 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `00:29–00:35` | Between C011–C012 | *(omitted)* | Loud labored panting & stumbling gasps (`はぁっ……はぁっ……あっ……`, Lara) | Turn-triggering nonverbal omission | Directly motivates Mari's sudden concerned `……大丈夫?` (C012). |
| 2 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `00:49.5–00:51.0` | Overlapping/post C019 | `心配したで` (江万) | Father **誠** audibly speaks **`安心したで`**, followed by soft gasp before OP cut | **Uncaptioned spoken line** | Complete spoken parental greeting omitted behind Grandmother's line. |
| 3 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `02:21–02:25` | Pre-C020 | *(omitted)* | Gym boxing kiai/exertions (`うっ！` / `はいっ！`) over jump-ropes & heavy bags | Athletic vocalization omission | Establishes diegetic athletic baseline prior to Coach 草津's dismissal. |
| 4 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `03:21–03:35` | Around C042–C043 | `ララ......?` / `ララ?` | Lara's physical wobble/whimper (`03:21`), Mari's sharp gasp `はっ！` (`03:30`), Lara's weak exhales (`03:33`, `03:41`) | Turn-triggering nonverbal omission | Audibly signals Lara's accelerating deterioration before verbal admission. |
| 5 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `03:54.5–04:34.2` | Around C046–C050 | *(omitted)* | Mari's 4 startled breaths/flinches: horn `あっ` (`03:54.5`), flinch `んっ` (`04:06.5`), gasp `あっ` (`04:11.5`), catch `っ` (`04:34.2`) | Reactive nonverbal omission | Tracks Mari's progressive shock at Risa's sudden arrival & identity. |
| 6 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `05:27.5–05:28.5` | Between C066–C067 | *(omitted)* | Mari's sharp involuntary realization gasp **`はっ……`** | Turn-triggering nonverbal omission | Directly triggers Risa's knowing `……そうだと 思った` (C067). |
| 7 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `06:01.0` | Onset of C077 | `……なんだ` | Audible low groggy contralto groan/hum **`んー……`** preceding `なんだ` (グレイス) | Nonverbal onset omission | Establishes Grace's sleepy, unhurried baseline inside the aquarium. |
| 8 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `06:11.5–06:17.0` | Post-C080 | *(omitted)* | Mari's choked gasp `はっ！` + ~5.5 s of ragged trembling hyperventilation (`はっ……ふっ……はぁ……`) | Emotional nonverbal omission | Reveals the devastating pragmatic impact of Grace's `……誰から 聞いた` (C080). |
| 9 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `06:18–06:26` | Pre-C081 | *(omitted)* | **ルカ (`村瀬 歩`)** reads two complete audible text-message VO lines: **`アトリエに テントウムシが出た`** (`06:18`) & **`テントウムシって 分かる？`** (`06:23`) | **2 Uncaptioned spoken VO lines** | Major omission: ABEMA begins only at Lara's reply C081 (`……今度 私にも見せて`), leaving its antecedent uncaptioned. |
| 10 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `06:53.0–07:03.5` | Around C085–C089 | `あんたのお姉ちゃんに 会ったで` … | Tiny sharp Lara gasp `はっ` (`06:53.0`) before `……リサ……?` + fragile exhale `はぁ……` (`07:01.5`) | Turn-triggering nonverbal omission | Marks instant silent dread between Mari's disclosure and Lara's whisper. |
| 11 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `07:08–07:13.5` | Between C090–C091 | *(omitted)* | Lara gasps `はっ！`, stutters broken abortive **`だっ……たっ……うっ……`** and collapses; Mari sharp panic gasp **`はっ！`** before `ララ！` | **Broken speech & panic omission** | Captures Lara's abortive attempt at explanation (`だって…`) cut short by physical collapse. |
| 12 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `07:25.29` | C095 | `できるわけがないの.....` | Risa audibly omits particle `が`, delivering **`できるわけないの`** | **Particle drop (`が` omitted)** | Softens literary precision slightly during emotional flashback pleading. |
| 13 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `07:38–07:41` | Pre-C098 | *(omitted)* | Lara's labored recovery panting (`はぁ……はぁ……`) before Mari's relieved `……ララ` | Physiological nonverbal omission | Grounds physical recovery prior to C098–C104. |
| 14 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `08:19.5–08:52.8` | Around C106–C116 | *(omitted)* | Lara's quizzical `ん？` (`08:19.5`), startled `はっ` (`08:35.8`), double-gasp `はっ……あっ` (`08:51.8`) before `……どうして！？` | Turn-triggering nonverbal omission | Punctuates escalating confrontation beats. |
| 15 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `09:13.13` | C126 | `ウソ……` | Mari performs an immediate, sharp, forceful shout **`ウソ！`** directly latched into C127 (`ウソじゃないっ`) | **Punctuation / pragmatic-force mismatch** | Trailing `……` implies quiet disbelief; lossless audio proves sharp confrontational bark. |
| 16 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `09:16.5–09:18.5` | C128–C130 | `じゃあ 何やねん` / `その顔っ` | Mari's choked sob/gasp mid-accusation (`09:16.5`) + Lara's sharp intake (`09:18.5`) | Emotional nonverbal omission | Exposes Mari's cracking composure beneath her anger. |
| 17 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `09:43.5–09:47.8` | Between C137–C138 | *(omitted)* | ~4.3 s of raw weeping/choked sobbing (`うっ……ひっく……`, Lara) + sharp intake launching C138 (`こわいに決まってるでしょ!!`) | **Extended crying breakdown omission** | Pivotal emotional bridge between Lara's unfinished hope (C137) and terror shriek (C138). |
| 18 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `10:06–10:09` | Post-C140 | *(omitted)* | Faint choked sniffle/whimper in pure room tone after piano fades | Emotional nonverbal omission | Lingering vulnerability after Mari's whisper `死んでほしくない`. |
| 19 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `10:29–10:48` | Around C141–C142 | `ワァ〜〜〜〜〜〜` | Rhythmic boxing exertions (`しっ！しっ！ / はっ！`, `10:29–10:32`), crowd shouts (`いけー！` / `やったー！`), twilight weary sigh `ふぅ……` (`10:47`) | Athletic / crowd / sigh omission | Compresses fight exertion and post-match exhaustion into generic cheers. |
| 20 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `10:54.8–11:05.0` | Around C143–C149 | *(omitted)* | Soft family aizuchi backchannels (`うん` `10:54.8`, `11:00.8`; questioning `ん？` `11:05.0`) | Conversational backchannel omission | Authentic domestic Kansai turn-taking rhythm omitted in SRT. |
| 21 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `11:33.3` | During C156 | `ワーーー` | Loud, crisp referee match-start command **`ボックス！`** (`Box!`) + subsequent corner cheers (`いけー！` / `ナイス！`) & punch grunt `はっ！` (`11:41.5`) | **Uncaptioned referee command & crowd** | Distinct intelligible official ring command subsumed under `ワーーー`. |
| 22 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `11:53.96` | C162 | `うん` | Audibly realized as a closed-mouth nasal affirmative hum **`んー` / `んっ`** | Phonetic realization detail | Subtle off-screen male vocal backchannel over tournament bracket. |
| 23 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `12:13.3–12:22.5` | Around C166–C169 | `魔女と居たのね` … | Lara's startled choke `うっ` (`12:13.3`), shaken exhale `はぁ……` (`12:19.5`), terrified sharp intake `はっ……` (`12:22.2`) | Fearful nonverbal omission | Reveals Lara's silent intimidation under Risa's interrogation. |
| 24 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `12:25.16` | C170 | `もう邪魔は させない!` | Performed by Risa as a **chilling, ultra-soft, low-volume whisper** rather than a raised exclamation | **Punctuation / pragmatic-force mismatch** | Exclamation mark `!` obscures the sinister whispered delivery. |
| 25 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `13:14–13:24` | Around C178–C180 | *(omitted)* | Soft strained breathing/sighs (`はぁ……うっ……`) audible inside domed sanctuary between Risa's clauses | Emotional/physiological nonverbal omission | Underscores Lara's silent distress kneeling before Risa (`fr_13m06s_sanctuary.jpg`). |
| 26 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `13:36.5–14:08.5` | Pre-C183 & C194 / C197 | `何も知らんなんて 絶対おかしいやん` | (a) Luka's breathless running pants (`13:36.5`); (b) Luka audibly articulates Kansai contracted **`なんも知らんなんて`** (`なんも`, vs. standard kanji `何も`); (c) Mari's strained mid-cue breath catch (`14:08.5`, C197) | **Kansai phonetic contraction & nonverbals** | Kanji `何も` risks flattening audible Kansai `なんも` (contrast C208 where SRT spells `なんも` in kana). |
| 27 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `15:18.76–15:25.3` | C209 & Post-C209 | `おう いま船乗って帰ってるところやで！` | Fisherman's onset sounds closer to gruff nasal **`うん`**, followed post-cue by uncaptioned confirming **`うん……`** (`15:22.8`) & faint **`ん？`** (`15:25.2`) | **Onset realization & trailing backchannel** | Preserves natural one-sided phone conversation cadence over boat motor. |
| 28 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `15:34.8–15:54.8` | Around C212–C218 | *(omitted)* | Mari's tiny startled `あっ` (`15:34.8`), Senpai's exasperated scoff `ふっ` (`15:44.0`), Coach's satisfied chuckle `ふっふっ` (`15:48.5`), Luka's phone pickup `ん？` (`15:54.8`) | Character-defining nonverbal omission | Coach's omitted chuckle confirms his approval of Mari's `ボコボコに してきます`. |
| 29 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `16:36–17:07` | C237–C239 & Pre-C249 | `何も分からなくなっちゃった……` … | Audible quiet weeping/sniffles breaking Lara's voice beneath the telephone filter (`16:36–16:43`) + strained panting over boat motor (`17:01–17:07`) | Filtered weeping & panting omission | Crucial emotional texture masked by clean text captions. |
| 30 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `17:47–19:02` | C255, C264, C272–C275 | `シュッ` / `負けんなー` | Rapid multi-beat boxing exhale bursts (`しっしっしっしっ！ / はっ！`), hit grunt `うっ！` (`18:55.5`), and distinct intelligible arena cheers (`いけー！` / `まりー！` / `頑張れー！`) | **Severe athletic & crowd compression** | Single `シュッ` tokens flatten intense multi-second rhythmic combat audio. |
| 31 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `19:02.89` | C278 | `ハッハッハッ` | Audibly **pained heavy-blow stagger grunts (`うっ！ / はっ！ / ぐっ！`)**, NOT laughter | **Orthographic pragmatic-force mismatch** | `ハッハッハッ` risks misreading as laughter when lossless PCM proves staggering pain impacts. |
| 32 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `19:25.2` & `19:51–20:03` | Post-C281 & C287–C291 | `まりっ` / `シュ シュ シュ` | Startled male murmur `ん？`/`おっ？` (`19:25.2`) after Father 誠's `まりっ`; dense overlapping combat exertions & uncaptioned final flurry (`20:01–20:03`) before `あっ！！` | Nonverbal & flurry omission | Bridges stunned mid-fight scare and knockout blow. |
| 33 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `20:30.3–22:14.2` | C296–C304 & C316 / C330 | *(omitted)* | (a) Father 誠's quiet affirming `うん` (`20:30.3`) & soft weeping breaths (`20:41–20:48`, hospital); (b) Back-seat sleeping sighs `はぁ……` (`20:52.8`, `20:58.5`) triggering `......寝とる......`; (c) Mari's thinking hum `んー` (`21:37.5`); (d) Mari's warm tender **stifled chuckle-sniffle (`くふっ……ふっ`)** (`22:12.2–22:14.2`) bridging C330 (`カスタードだって作れるの`) into C331 (`ほんまかな`) | **Turn-triggering breath & tender laugh omission** | Mari's omitted warm laugh at `22:12` directly marks her emotional thaw leading into the episode's final `ほんまかな / ほんまよ` promise. |

---
*End of Frozen Specialist B Independent Blind Audit (`SYL_AV_E08_SPEC_B_LANGUAGE.md`).*
