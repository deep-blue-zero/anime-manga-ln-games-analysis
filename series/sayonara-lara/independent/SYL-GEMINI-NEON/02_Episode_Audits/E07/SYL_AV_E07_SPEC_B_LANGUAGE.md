---
episode: E07
episode_title_jp: 土曜の10時、びわ湖テラスで
participant: av-specialist-language
role: Independent Blind Specialist B (Japanese Language and Vocal Performance)
blind_order_achieved: true
freeze_state: FROZEN
clock_reference: MKV_SOURCE_CLOCK (aligned JP ASS; ABEMA JP SRT - 0.287 s)
primary_sources_verified:
  mp4_segments: 4
  lossless_wav_excerpts: 23
  jp_srt_cues: 323
  jp_ass_cues: 323
blind_attestation: "100% independent; zero files read from 02_Episode_Audits/, 03_Provisional_Ledgers/, 01_Working_Media/E07/diag/, anime-manga-ln-games-analysis, pre-existing spec_b WAVs, or E08-E12 media/subtitles."
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara E07 (`土曜の10時、びわ湖テラスで`) — Specialist B Audit: Japanese Language and Vocal Performance

## 1. Capability Verification Receipt, Blind Isolation & Calibrated Timing Anchors

### 1.1 Empirical Audiovisual & Lossless Audio Perception Receipt

All observations in this report derive exclusively from direct primary-source perception of E07 media and Japanese subtitle witnesses:

1. **Continuous Full-Episode Audiovisual Inspection (`video/mp4` via `read_file`, 1.0 fps 720p video + continuous stereo audio)**:
   - `E07_seg1_00m00s_06m10s.mp4` (`source_s = 0 + clip_s`) — fully inspected (`00:00`–`06:10`).
   - `E07_seg2_06m00s_12m10s.mp4` (`source_s = 360 + clip_s`) — fully inspected (`06:00`–`12:10`).
   - `E07_seg3_12m00s_18m10s.mp4` (`source_s = 720 + clip_s`) — fully inspected (`12:00`–`18:10`).
   - `E07_seg4_18m00s_24m01s.mp4` (`source_s = 1080 + clip_s`) — fully inspected (`18:00`–`24:01`).
2. **Japanese Subtitle Witnesses (read completely, 1:1 cue mapping verified)**:
   - Untouched ABEMA JP SRT: `さよならララ.S01E07.土曜の10時、びわ湖テラスで.WEBRip.ABEMA.ja[cc].srt` — 323 cues.
   - Aligned JP ASS: `ep07.ja.aligned.ass` — 323 Dialogue cues (`ABEMA - ASS` offset across all 323 cues: `min = 0.282 s`, `max = 0.291 s`, `median = 0.286 s`, confirming calibrated `MKV = ABEMA - 0.287 s` within `±5 ms`).
3. **Lossless PCM Audio Source (`ep07.complete-audio.flac`, `ffprobe`-verified `44100 Hz`, 2ch stereo, 16-bit, `1440.125 s`) & 23 Freshly Extracted Lossless PCM WAV Excerpts (`audio/wav` via `read_file` in `01_Working_Media\E07\spec_b\`)**:
   - `wav01_00m18s_00m40s_coldopen_bridge_underwater.wav` (`00:18`–`00:40`)
   - `wav02_02m12s_02m42s_bedroom_dialect_baseline.wav` (`02:12`–`02:42`)
   - `wav03a_03m19s_03m56s_bakery_ruka_intro.wav` (`03:19`–`03:56`)
   - `wav03b_03m59s_04m35s_bakery_whisper_exit.wav` (`03:59`–`04:35`)
   - `wav04_05m40s_06m23s_phone_voiceinput_omissions.wav` (`05:40`–`06:23`)
   - `wav05_06m42s_07m07s_ropeway_overlap_dialect.wav` (`06:42`–`07:07`)
   - `wav06_07m44s_08m18s_chairlift_prince_contrast.wav` (`07:44`–`08:18`)
   - `wav07_08m50s_09m35s_cafe_overlap_vo_split.wav` (`08:50`–`09:35`)
   - `wav08_11m12s_11m51s_leo_kansai_codeswitch.wav` (`11:12`–`11:51`)
   - `wav09_13m23s_14m05s_atelier_laughter_tsukkomi.wav` (`13:23`–`14:05`)
   - `wav10_14m34s_15m02s_sunset_flight_call.wav` (`14:34`–`15:02`)
   - `wav11_16m02s_16m19s_platform_schoolmates.wav` (`16:02`–`16:19`)
   - `wav12_16m54s_17m37s_dagger_dual_voice.wav` (`16:54`–`17:37`)
   - `wav13a_18m54s_19m05s_leo_self_interrupt.wav` (`18:54`–`19:05`)
   - `wav13b_19m24s_19m55s_mari_confrontation.wav` (`19:24`–`19:55`)
   - `wav14a_19m58s_20m56s_footbridge_rejection.wav` (`19:58`–`20:56`)
   - `wav14b_21m08s_22m09s_footbridge_crying_confession.wav` (`21:08`–`22:09`)
   - `wav15_23m45s_24m00s_epilogue_overlap.wav` (`23:45`–`24:00`)
   - `wav16_12m38s_13m23s_atelier_manifesto.wav` (`12:38`–`13:23`)
   - `wav17_15m31s_15m52s_risa_kota_scene.wav` (`15:31`–`15:52`)
   - `wav18_16m27s_16m45s_flashback_love.wav` (`16:27`–`16:45`)
   - `wav19_17m46s_18m30s_aftermath_grace_mari.wav` (`17:46`–`18:30`)
   - `wav20_23m18s_23m26s_fireworks_vo.wav` (`23:18`–`23:26`)

**Blind Isolation Attestation**: Zero files were accessed from `02_Episode_Audits/`, `03_Provisional_Ledgers/`, `01_Working_Media/E07/diag/`, `anime-manga-ln-games-analysis`, pre-existing WAV files in `spec_b/`, or any E08–E12 files. All timestamps below follow the calibrated **MKV source clock (`MM:SS`)**, paired with the ABEMA JP cue index (`#N`) and exact verbatim Japanese text from the untouched ABEMA JP SRT. Deterministic Python measurements over the lossless 16-bit 44.1 kHz PCM WAVs are explicitly tagged **`AM`**; perceptual observations are never conflated with acoustic measurements, and no voice actors are identified by ear.

### 1.2 Three Distributed Deterministic Timing Anchors (`AM`)

To verify zero clock drift across the 24-minute runtime and anchor the subtitle clock against the lossless PCM waveform, 50 ms sliding-window RMS envelopes were computed (`AM`) around clean vocal attacks emerging from silence or low ambient floors in Segments 1, 2, and 4:

| Anchor | Segment / WAV | Cue & Verbatim ABEMA JP | Aligned ASS Start (MKV) | `ABEMA - 0.287 s` | Deterministic WAV Vocal Attack (`AM`) | Delta (`WAV - ASS`) | Pre-Attack Acoustic Floor (`AM`) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Anchor 1 (Early)** | Seg 1 / `wav02` | `#002` `人魚に戻るってどういうこと!?` | `02:12.71` (`132.71 s`) | `02:12.71` (`132.71 s`) | **`02:13.05`** (`-29.6` → `-22.6 dBFS` at `133.10 s`) | `+0.34 s` | Digital black `-120.0 dBFS` through `02:12.50`; room/breath `-37` to `-40 dBFS` `02:12.55–02:12.90` |
| **Anchor 2 (Mid)** | Seg 2 / `wav06` | `#116` `その醜くおぞましい 姿で！` | `07:54.69` (`474.69 s`) | `07:54.68` (`474.68 s`) | **`07:55.00`** (`-38.6` → `-27.2 dBFS` at `475.05 s`) | `+0.31 s` | Ambient chairlift/flashback floor `-44` to `-47 dBFS` `07:54.65–07:54.95` |
| **Anchor 3 (Late)** | Seg 4 / `wav15` | `#318` `ただいま！` | `23:46.81` (`1426.81 s`) | `23:46.80` (`1426.80 s`) | **`23:47.15`** (`-60.7` → `-28.5 dBFS` at `1427.15 s`) | `+0.34 s` | Digital black `-120.0 dBFS` through `23:46.45`; foyer room tone `-60 dBFS` (brief door click `-42.3 dBFS` at `23:46.75`) |

**Timing Calibration Conclusion (`AM`)**: The aligned JP ASS and `ABEMA - 0.287 s` tracks maintain sub-10 ms agreement from start to finish and display an extraordinarily uniform **`+0.31 s` to `+0.34 s` broadcast caption pre-roll** ahead of physical vocal onset across the entire 24-minute episode, confirming zero linear clock drift.

---

## 2. Within-Character and Between-Character Vocal Baselines

All cast role labels strictly follow the E07 end credits (`22:29–22:32`: `ララ`, `茉里`, `グレイス`, `ルカ`, `リサ`, `コータ`, `祥弥`, `誠`, `草津`, `石山`, `篠原`, `レオ`, `アナウンス`, `子供`, `母親`, `店員`, `男子学生` ×2) and diegetic on-screen attribution, with no speculative name-to-speaker mapping for unshown characters.

### 2.1 Character Vocal Baselines and Baseline-Referenced Shifts

#### 1. Lara (`ララ`)
- **Within-Character Baseline**: High, clear, light-timbre soprano with prominent breathiness, gentle phrasing, soft glottal onsets, and frequent tentative ellipses/rising contours (`#005` `それに またすぐに戻っちゃって……`, `#026` `私の着替え……`, `#088` `どこへ……行くの……？`).
- **Verified Within-Character Shifts**:
  - *Defensive fluster / comic shrillness*: Pitch rises sharply with staccato urgency when pressed on the Prince (`#009` `ちょっと似てただけよ`, `#015` `あの時とはちがうわ！`, `#022` `運命の相手なんかじゃ ないわ！`), when guarding her mermaid secret (`#041` `絶対！言わないで！`, `AM`: RMS `-28.09 dBFS`, Peak `-9.82 dBFS`), or when Ruka eats both curry breads (`#135–#136` `えっ2つとも！？私にくれないの！？` / `なんで1人で食べちゃうの！？ねえ！！`).
  - *Uncontrollable laughter (`13:36–13:46`, `wav09`)*: Breaks completely out of her poised fairytale delivery into a choked snort (`#198` `……プッ`), cascading airy giggles (`#199–#200`, `#202`), and breathless high wheezing (`#203` `ヒ〜〜ッヒ〜〜ッ`), followed by rare playful warmth (`#208` `全然ちがうんだもの……`, `#210` `いい絵だと思うわよ`).
  - *Detached retrospective narration (`09:21–09:34`, `wav07`, `#137–#140`) vs. dread internal monologue (`17:46–18:15`, `wav19`, `#260–#267`) vs. tearful acceptance VO (`21:55–22:04`, `wav14b`, `#312–#314`; `23:19–23:24`, `wav20`, `#316–#317`)*: Centered, close-mic, steady phrasing stripped of interpersonal squeaks and feminine SFPs; acoustically shifts from light observational neutrality (`#137–#140`) to dark breathy dread (`#260–#267`) to warm tear-softened resolve (`#312–#317`).
  - *Peak terror vs. forced rejection vs. fragile release*: Hyperventilating fear on the ropeway (`#093–#095`), dry close-mic terror in the dagger hallucination (`#249` `何……？` `AM` RMS `-34.99 dBFS` → `#259` `だめっ` `AM` RMS `-17.59 dBFS`, `+17.40 dB`), strained breath-held crescendo on `#301` `会いたくないの` (`AM` RMS `-26.43 dBFS`, Peak `-8.06 dBFS`), and whisper-soft tearful release on `#315` `ありがとう……` (`AM` RMS `-29.20 dBFS`, composite mix includes strings).
  - *Episode peak vocal brightness (`23:46–23:53`, `wav15`)*: Open, sparkling, high-energy foyer greeting `#318` `ただいま！` and `#322` `花火すごかったわよね` — Lara's most relaxed, unguarded cheerful vocalization in E07.
- **Alternative Explanations**: Lara's vocal constriction on `#298–#301` (`20:28–20:44`) can reflect either conflicted reluctance to hurt Ruka (consistent with Mari's prompt `#288` and Lara's immediate tears in `#312–#315`) or residual acute fear triggered by the dagger vision (`#267`), or both simultaneously; her detached tone in `#137–#140` may reflect retrospective narrative distance rather than emotional indifference during the outing itself.

#### 2. Ruka (`ルカ` / `秋月 ルカ`)
- **Within-Character Baseline**: Low-energy, understated, slightly breathy-dry mid-low teenage male voice with minimal pitch excursion, short blunt turns, and soft unhurried pacing (`#023–#024` `ええと…… / これ`, `#033` `……おれ ルカ`, `#039` `へー`, `#042` `言わんわ` `AM` RMS `-33.92 dBFS`, `#085–#086` `うん / こっち`, `#239` `行かんわ`, `#241` `ゼロ人目や`).
- **Verified Within-Character Shifts**:
  - *Close-mic whisper (`04:03–04:06`, `wav03b`)*: Intimate leaned-in softness on `#040` `ララが人魚って みんな知ってんの？` (`AM` RMS `-30.66 dBFS`, low vocal effort compensated by proximity).
  - *Quiet reverent sincerity (`07:46–07:49`, `wav06`; `12:39–13:19`, `wav16`)*: Drops blunt flatness for carefully breath-spaced, hushed, slightly warmer cadence when speaking about beauty and painting (`#114` `『美しいもの』が......すき`, `#184–#195` `AM` composite RMS `-30.49 dBFS`).
  - *Brother-exasperated edge (`11:15–11:36`, `wav08`)*: Sharper consonant attack and lowered chest exasperation toward Leo (`#157` `お前来んなって言うたやろ！`, `#165` `レオ！`), softening instantly into embarrassed defensive mutter alone with Lara (`#169` `下手くそちゃうし……`).
  - *Comic wall-shatter / Kansai tsukkomi (`13:46–13:58`, `wav09`)*: Unprecedented high-energy volume surge and pitch excursion when Lara laughs at his painting (`#204` `な 何やねん!` `AM` RMS `-25.75 dBFS`, `+8.17 dB` vs. `#042`; `#206` `何笑ってんねん……！！` `AM` RMS `-23.02 dBFS`, `+10.90 dB` vs. `#042`).
  - *Open-air vocal projection (`14:55–15:01`, `wav10`)*: Rare full-chest outdoor projection across physical distance (`#221` `ララ またきてな！`, `#222` `絵 完成させたいから……！`, `AM` RMS `-29.30 dBFS`, distance-attenuated in mix yet clearly projected phonation).
  - *Hollow numbed drop → raw weeping breakdown (`20:49–21:44`, `wav14a`/`wav14b`)*: Collapses into emptied-out low flat monotone on `#302–#303` `そうか...... / わかった......` (`AM` RMS `-33.67 dBFS`, matching his bakery deadpan level but stripped of dry irony), then fractures into heavy audible sobbing (`21:14–21:18`), cracked upward vocal breaks (`#308` `俺が人間やから 嫌なん？`), and stuttered breath-choked pleas (`#305–#311`, `AM` composite RMS `-28.46 dBFS`, `+5.21 dB` vs. `#302–#303`).
- **Alternative Explanations**: Ruka's flat, terse baseline (`#033–#044`, `#085–#086`, `#239–#241`) could indicate temperamental shyness/social awkwardness (as Leo diagnoses in `#164` `結構どんくさいやろ？`), deliberate deadpan humor, or emotional guardedness; similarly, his sudden vocal crack in `#305–#311` is heightened in composite RMS by the entering piano/strings score, though phonatory vocal-break roughness and audible inhalatory sobs are clearly isolated in the foreground vocal channel.

#### 3. Mari (`茉里` / `大津まり`)
- **Within-Character Baseline**: Grounded, brisk, expressive, clear mid-register teenage female voice with natural Shiga/Kansai pitch-accent contours, lively tempo, and direct conversational energy (`#002`, `#004`, `#007`, `#029–#030`, `#054–#056`, `#067–#081`).
- **Verified Within-Character Shifts**:
  - *Comic panic & vocal slapstick (`05:59–06:22`, `wav04`)*: Rapid-fire staccato Kansai (`#078` `指離すねん！はよ！`, `#080` `貸して！`) culminating in the L-cut duet shriek (`#082`).
  - *Quiet empathetic reflection (`18:20–18:54`, `wav19`)*: Noticeably slower, softer, breathier delivery with lowered vocal intensity when talking to Grace/Gon-chan (`#269–#271`) and gently offering Lara the fireworks invitation (`#273–#280`).
  - *Serious, firm confrontational grounding (`19:24–19:49`, `wav13b`)*: Drops comic energy into steady, serious, unflinching questioning (`#284`, `#286`, `#288` `……相手の気持ちも聞かんと 一方的に離れるん?`) with no shouting, relying on measured pacing and direct downward-inflected inquiry.

#### 4. Grace (`グレイス`, nicknamed `ゴンちゃん` by Mari in `#269`)
- **Within-Character Baseline**: Deep, gravelly, resonant authoritative masculine bass with deliberate slow cadence and subtle aquatic/tank acoustic coloration (`#003` `何だと……?`, `#006` `どんなやつに見られたんだ!?`, `#011–#020`, `#060–#064`).
- **Verified Shift**: Softens markedly from stern interrogator (`#006`) and stern realist (`#060–#064`) to brief, hushed, almost tender low-voiced checking-in on `#268` (`18:17`, `気になるか？`).

#### 5. Leo (`レオ`)
- **Within-Character Baseline**: Bright, high-energy, fast-paced child male voice with rapid Shiga/Kansai prosody, bold comedic exaggeration, playful conspiratorial stage-whisper (`#164` `結構どんくさいやろ？`), and exuberant off-axis door-muffled shouting (`#168` `本人のためやで！`).
- **Verified Shift (`18:56–19:03`, `wav13a`)**: Dramatically subdued, gentler, slower tone when noticing his brother's gloom (`#281` `……最近元気ないやん ララちゃんにでもフラれ`), catching himself mid-verb with an uncaptioned swallowed `おっ` and awkward groan `うぅ……`.

#### 6. Risa (`リサ`) and Kota (`コータ`)
- **Risa Baseline (`05:11` flashback `#057`; `15:31–15:51`, `wav17`, `#227–#228`, `#230–#233`; lore flashback `16:28–16:37`, `wav18`, `#243–#245`)**: Cool, low-to-mid alto-mezzo, razor-articulated, unhurried, commanding, with zero dialect coloring and crisp falling terminal intonation. Crucially, her authority operates via **low-volume dominance**: `#228` measures **`-32.00 dBFS` RMS (`AM`)**, and her abrupt cut-off `#230` (`だめ……`) drops by **13.10 dB to `-45.10 dBFS` RMS (Peak `-24.51 dBFS`, `AM`)**, instantly silencing Kota without raising her voice.
- **Kota Baseline (`15:40`, `wav17`, `#229` `それでも僕に`)**: Youthful, urgent, earnest mid-register Standard male voice; cut off mid-clause by Risa's `#230`.

#### 7. 200-Year-Old Prince (Flashback `07:54–07:58`, `wav06`, `#116`) vs. Ruka
- **Acoustic Polarity (`wav06`)**: Despite visual resemblance, the Prince's flashback line `#116` (`その醜くおぞましい 姿で！`) is diametrically opposed to Ruka's acoustic profile (`#114`, just 5 seconds earlier): heavy spatial reverb/echo, full chest projection, sneering contemptuous articulation, higher composite loudness (`AM`: RMS `-26.19 dBFS`, Peak `-8.85 dBFS`, `+2.69 dB` RMS over Ruka's `#114` `-28.88 dBFS` despite Ruka's line sharing the same chairlift ambience), and **zero Kansai dialect features** (literary/theatrical contemptuous Standard Japanese).
- **Alternative Explanation**: The reverb and louder projection on `#116` are partly attributable to flashback audio-design processing rather than vocal anatomy alone; nevertheless, phonatory tension, sneering sibilant/stop articulation, and lexical-register choice (`醜くおぞましい`) independently establish a stark character-level polarity against Ruka's soft unguarded voice.

#### 8. Background and Minor Speakers
- **Bakery Male Coworker (`#031`, `03:40`, `wav03a`)**: Warm, slightly older, polite-bemused male Standard Japanese (`お客さまがたずねてきて……`).
- **Ropeway Female PA (`#089`, `06:43–06:51`, `wav05`) & Lift Staff (`07:06–07:07`)**: Bandpass-filtered public-address keigo; bright neutral broadcast cadence.
- **Ropeway / Cafe Family (`母親` `#091`, `#121`; `子供` `#090`, `#092`, `#123`)**: Warm local Shiga/Kansai mother (`いい景色やねー` `#091`, `ほんまにひとつ食べれるん？` `#121`) + cheerful child.
- **Cafe Clerk (`店員`, `#122`, `#124`, `wav07`)**: Crisp, polite retail keigo female voice (`おまたせしました` / `カレーパン2つでお間違いなかったでしょうか`).
- **Station Classmates (`男子学生` ×2, `#236–#238`, `#240`, `#242`, `wav11`)**: Lively, casual local Shiga/Kansai teenage boys contrasting with Ruka's deadpan minimalism.
- **Off-Screen Foyer Adult Male (`#320–#321`, `#323` + uncaptioned continuation, `23:48–23:58`, `wav15`)**: Deep, hearty, gravelly Shiga/Kansai baritone (plausibly Mari's father `おとう` referenced in `#055`, though unshown on-screen in E07).

### 2.2 Deterministic Comparative Acoustic Summary (`AM`)

> **Measurement Note (`AM`)**: All dBFS values below were computed deterministically in Python over exact calibrated MKV cue windows of the 16-bit 44.1 kHz stereo lossless PCM WAVs (mono-summed). Because these are final broadcast mix tracks, windows with BGM or SFX reflect composite energy rather than isolated vocal stems; relevant background confounds are explicitly logged.

| Token / Scene | WAV File | Cue(s) & MKV Span | RMS (`dBFS`, `AM`) | Peak (`dBFS`, `AM`) | Mix Context / Confounds |
| :--- | :--- | :--- | :---: | :---: | :--- |
| Ruka close whisper | `wav03b` | `#040` `04:03.22–04:05.92` | `-30.66` | `-12.15` | Dry indoor bakery; light ambient floor |
| Lara secret-guard shout | `wav03b` | `#041` `04:05.96–04:07.96` | `-28.09` | `-9.82` | Dry indoor bakery (`+2.57 dB` over `#040`) |
| Ruka deadpan baseline | `wav03b` | `#042` `04:07.99–04:09.16` | `-33.92` | `-20.61` | Dry indoor bakery (baseline anchor) |
| Ruka chairlift earnest | `wav06` | `#114` `07:46.75–07:49.45` | `-28.88` | `-9.05` | Chairlift wind + light BGM |
| Prince flashback outburst | `wav06` | `#116` `07:54.69–07:58.19` | `-26.19` | `-8.85` | Flashback reverb + chime (`+2.69 dB` over `#114`) |
| Ruka atelier manifesto | `wav16` | `#184–#195` `12:39.11–13:19.41` | `-30.49` | `-8.98` | Acoustic guitar + rising strings BGM |
| Ruka tsukkomi burst 1 | `wav09` | `#204` `13:46.64–13:48.78` | `-25.75` | `-9.14` | Quiet atelier (`+8.17 dB` over `#042` deadpan) |
| Ruka tsukkomi burst 2 | `wav09` | `#206` `13:51.04–13:52.51` | `-23.02` | `-9.31` | Quiet atelier (`+10.90 dB` over `#042` deadpan) |
| Ruka sunset outdoor call | `wav10` | `#221–#222` `14:55.24–15:00.62` | `-29.30` | `-11.16` | Outdoor lakefront wind; distance-attenuated projection |
| Risa measured statement | `wav17` | `#228` `15:36.08–15:39.98` | `-32.00` | `-14.06` | Quiet atmospheric pad |
| Risa low-volume cut-off (`だめ……`) | `wav17` | `#230` `15:41.35–15:42.55` | `-45.10` | `-24.51` | **`-13.10 dB` below `#228`** yet halts Kota instantly |
| Present Lara dry whisper | `wav12` | `#249` `17:01.94–17:03.37` | `-34.99` | `-18.52` | Dry close-mic over low horror drone |
| Dagger Past Lara step 1 (`食べたい……`) | `wav12` | `#256` `17:27.16–17:28.60` | `-29.27` | `-15.10` | Heavy echo + horror swell |
| Dagger Past Lara step 2 (`食べたい……`) | `wav12` | `#257` `17:29.53–17:31.03` | `-23.77` | `-7.57` | **`+5.50 dB` over step 1** (composite swell + voice) |
| Dagger Past Lara step 3 (`食べたいっ！`) | `wav12` | `#258` `17:31.43–17:32.40` | `-16.56` | `-0.14` | **`+12.71 dB` over step 1**; near 0 dBFS ceiling |
| Present Lara dry scream (`だめっ`) | `wav12` | `#259` `17:34.17–17:35.27` | `-17.59` | `-2.62` | Dry close-mic (`+17.40 dB` over `#249` whisper) |
| Lara strained rejection (`会いたくないの`) | `wav14a` | `#301` `20:41.99–20:44.19` | `-26.43` | `-8.06` | Night breeze; no BGM |
| Ruka hollowed acceptance | `wav14a` | `#302–#303` `20:49.73–20:54.07` | `-33.67` | `-16.33` | Night breeze; matches `#042` floor |
| Ruka weeping breakdown | `wav14b` | `#305–#311` `21:18.49–21:43.85` | `-28.46` | `-8.66` | Piano/strings enter (`+5.21 dB` over `#302–#303`) |
| Footbridge post-confession silence | `wav14b` | `21:45.50–21:55.00` (`9.50 s`) | `-45.86` | `-29.27` | Includes **`~1.0 s` digital black (`-100.4` to `-120.0 dBFS`)** at `21:48.0–21:49.0` |
| Lara tearful whisper (`ありがとう……`) | `wav14b` | `#315` `22:05.31–22:06.98` | `-29.20` | `-11.50` | Strings swell underpins fragile vocal whisper |

---

## 3. Original-Japanese Sociolinguistic, Register & Shiga/Kansai Dialect Audit

### 3.1 Shiga/Kansai Dialect Morphology Inventory & Sociolinguistic Stratification

E07 treats Shiga/Kansai dialect not as generic regional flavor, but as a **structural boundary marker separating local Otsu/Shiga humans from non-local/supernatural figures and formal registers**:

| Dialect Feature Category | Verified E07 Forms (with Cue # & Speaker) |
| :--- | :--- |
| **Copula `や` & Paradigms** | `や` (`そうや` #044 Ruka, `ほんまや` #237 Classmate, `ゼロ人目や` #241 Ruka); `やん` (`デートやん` #077 Mari, `全然ちがうやん` #120 Ruka, `女の子やん` #158 & `可愛いやん` #161 & `元気ないやん` #281 Leo, `遅かったやん` #224 Mari / #321 Adult Male, `花火やん` #236 Classmate); `やろ` (`帰ったやろ` #028 & `言うたやろ` #157 Ruka, `どんくさいやろ` #164 Leo, `おるんやろ` #242 Classmate, `ゴンちゃんもやろ` #269 & `ないやろ` #274 Mari); `やから` (`綺麗やから` #111, `場所やから` #151, `人魚やから` #305, `人間やから` #308, `ララやから` #310 Ruka; `減量中やから` #234 Mari); `やで` (`ララやで` #196 Ruka; `ためやで` #168 Leo); `やけど` (`スマホやけど` #055 Mari; `そうやけど` #113 Ruka); `やっけ` (`人やっけ?` #007 Mari; `何人目やったっけ？` #240 Classmate); `やった` (`どうやった` #225 Mari); `やな` (`一緒やな` #280 Mari); `やねー` (**audible `#091`** Mother, flattened to `だね〜` in SRT); `やからな` (`見せるんやからな` #152 Ruka) |
| **Kansai Negation (`-ん`, `-へん`, `ちゃう`, `-んと`)** | `-ん` (`言わんわ` #042, `行かんわ` #239, `分からん` #294 Ruka); `-へん` (`完成してへんだけ` #209 Ruka; diegetic chat `会えへん？` `09:38`); `ちゃう` (`下手くそちゃうし` #169, `今はちゃう` #306 Ruka); `-んと` ("without doing": `戻らんと` #028 Ruka, `遠慮せんと` #167 Leo, `聞かんと` #288 Mari) |
| **Explanatory / Assertive `-ねん`, `-てん`, `-ん`** | `-てん` past explanatory (`見られてん` #004 Mari; `興味持ってん` #305 Ruka); `-ねん` (`指離すねん` #078, `見てんねん` #275 Mari; `何やねん` #204, `何笑ってんねん` #206 Ruka); `-ん` interrogative/topic (`知ってんの？` #040, `どうしたん` #216, `嫌なん？` #308 Ruka; `どしたん?` #056, `どうなん？` #142, `ええん？` #286, `離れるん?` #288 Mari; `食べれるん？` #121 Mother; `行くん?` #238 Classmate; `連れてきたんは` #149 Ruka) |
| **Verbal u-onbin & Existential `おる`** | `言うてた` (`言うてたのに` #096 Ruka, `言うてた王子` #270 Mari); `言うた` (`言うたやろ` #157 Ruka); `言うてな` (`#167` Leo); `おる` (`おるんやろ？` #242 Classmate, `おったで` #284 Mari) |
| **Modal Particles & Imperatives (`で`, `わ`, `か`, `な`)** | Informative/reassuring `で` (`使ってええで` #054, `おったで` #284 Mari; `すぐ着くで` #102, `もうすぐ着くで` #119 Ruka); masculine/gender-neutral Kansai `わ` (`言わんわ` #042, `話すわ` #118, `行かんわ` #239 Ruka; `勿体ないわ` #161 Leo — morphologically distinct from Standard feminine `わ`); volitional `行こか` (`#097` Ruka); warm Kansai `またきてな` (`#221` Ruka) |
| **Lexical & Morphological Kansai Items** | `ほんま` (`ほんまに` #121 Mother, `ほんまの俺` #182 Ruka, `ほんまや` #237 Classmate); `めっちゃ` (`めっちゃ綺麗` #111 Ruka, `めっちゃ可愛い` #161 Leo); `ええ` (`ええで` #054, `ええん？` #286 Mari); `はよ` (`#078` Mari); `どんくさい` (`#164` Leo); `もん` (`美しいもん` #184, `見えるもん` #185, `美しいもん` #186 Ruka); `おとう` (`#055` Mari); `食べといて` (`#234` Mari); `知らんが` / `かもしれん` (Grace `#016`, `#061` — archaic/masculine literary negative `-ん`, NOT Kansai copula system!) |

**Dialect Stratification Finding**:
- **100% Zero-Kansai / Non-Local Cluster**: **Lara**, **Risa**, **Kota**, **200-Year-Old Prince**, and **Grace** (who uses gruff literary masculine `-ん` in `かもしれん`/`知らんが`, never Kansai `や`/`やん`/`ねん`), plus formal service-domain **Cafe Clerk** and **PA Announcer**. Every character tied to the mermaid/200-year-old realm speaks pure Standard Japanese.
- **Grounded Local Shiga/Kansai Baseline**: **Mari**, **Leo**, **Station Classmates**, **Ropeway Mother**, and **Off-Screen Foyer Adult Male**. Notice **Leo's hybrid child idiolect** (`wav08`): he combines Standard boyish first-person **`ぼく`** (`#159`, `#163`) with the **highest per-clause Kansai density in the episode** (`やっぱり女の子やん！` #158, `めっちゃ可愛いやん！お兄ちゃんには勿体ないわ` #161, `結構どんくさいやろ？` #164, `下手くそやし` #166, `遠慮せんと…言うてな！` #167, `本人のためやで！` #168).

### 3.2 Ruka's Five-Mode Interlocutor & Topical Code-Switching Matrix

Ruka exhibits the richest sociolinguistic code-switching in E07, shifting systematically across **five distinct linguistic modes** depending on interlocutor, topic abstraction, and emotional vulnerability:

| Mode | Interlocutor / Context | Linguistic Profile | Attested E07 Cues |
| :--- | :--- | :--- | :--- |
| **1. Public Service Polite Standard** | Cafe Clerk (`店員`) | Clean Standard polite `はい`; zero dialect leakage. | `#125` (`08:57`) `はい` |
| **2. Earnest Aesthetic Philosophy (Standard Predicates + Lexical `もん`)** | Lara — explaining beauty and artistic motivation | Retains colloquial Kansai noun contraction `もん` (`#184–#186`), **yet switches 100% of copulas, negatives, and predicates to earnest Standard Japanese** (`好き` `#114`, `だけじゃない`, `残したくなる`, `描きたくなった`, `思うようになった`, `思った`, `だから`) — zero `や`/`ちゃう`/`やから`/`へん`. | `#114` (`07:46`), `#184–#195` (`12:39–13:19`, `wav16`) |
| **3. Guarded / Intimate Soft Kansai** | Lara — everyday outings, gentle reassurance, unveiling canvas | Soft-spoken local Kansai with reassuring `で`, warm `な`, gentle `やけど`/`やで`/`やから`, soft `ん？`. Snaps immediately back from Mode 2 into **`ララやで`** (`#196`) the moment he lifts the drop-cloth! | `#028`, `#040`, `#042`, `#044`, `#096–#097`, `#102`, `#111`, `#113`, `#118–#120`, `#149`, `#151–#152`, `#169`, `#196`, `#216`, `#221` |
| **4. Rough Older-Brother / Male-Peer Kansai** | Younger brother Leo; male station classmates | Drops softness into brusque masculine register: sole appearance of **`お前`** (`#157`), clipped prohibitive `来んな`, sharp `言うたやろ！`, terse flat peer denials `行かんわ` (`#239`), `ゼロ人目や` (`#241`). | `#157` (`11:16`, `wav08`), `#239`, `#241` (`16:09–16:14`, `wav11`) |
| **5. Unfiltered Emotional Surrender (Comic Tsukkomi & Weeping Breakdown)** | Lara — embarrassment (`wav09`) & heartbreak (`wav14b`) | **Total collapse into raw, dense, unguarded Shiga/Kansai** (`な 何やねん!` `#204`, `何笑ってんねん……！！` `#206`, `完成してへんだけ！` `#209`; and after the numb Standard-neutral shock of `#302–#303` `そうか / わかった`, bursting back into `#305` `人魚やから興味持ってん`, `#306` `今はちゃう`, `#308` `俺が人間やから 嫌なん？`, `#310` `ララやから`). | `#204`, `#206`, `#209` (`wav09`), `#305–#310` (`wav14b`) |

**Key Sociolinguistic Insight**: Observe the striking contrast at `20:49–21:44` (`wav14a` → `wav14b`): when Ruka accepts Lara's rejection in stunned emotional shutdown (`#302–#303`), he briefly retreats into **dialect-neutral Standard Japanese** (`そうか...... / わかった......`), stripping away local warmth; the instant his composure breaks into tears (`#305`), **100% raw Shiga/Kansai floods back** (`やから`, `興味持ってん`, `ちゃう`, `嫌なん？`, `ララやから`), coding Kansai as his truest, most unarmored emotional voice.

### 3.3 Lara's Four-Mode Register Architecture & the Risa vs. Lara Feminine `わ` Polarity

Lara speaks exclusively Standard Japanese across E07, yet exhibits **four sharply differentiated functional registers**:

1. **Diegetic Interpersonal Classical-Storybook Feminine (Primary Spoken Baseline)**:
   - Heavy use of refined/literary feminine sentence-final particles rare in contemporary casual teenage speech: **`わ`** (`#015` `ちがうわ！`, `#022` `ないわ！`, `#133` `パンは無事だわ`, `#289` `まりの 言う通りだわ`), **`よ`** (`#009` `だけよ`, `#017` `そうよ……`), **`わよ`** (`#210` `いい絵だと思うわよ`), **`わよね`** (`#322` `花火すごかったわよね`), **`かしら`** (`#059` `いいのかしら……`, `#141` `寝られないのかしら`), **`ね`** (`#175` `不思議な部屋ね……`), **`んだもの`** (`#208` `全然ちがうんだもの……`), and soft explanatory **`の`** (`#046`, `#088`, `#110`, `#144`, `#170`, `#177`, `#183`, `#247`, `#285`, `#287`, `#293`, `#295`, `#301`).
   - Politeness and distance markers: formal polite **`あなた`** toward Ruka (`#103` `……あなた何者なの？`, `#126` `......あなた......`, `#170` `これ あなたが描いたの……？`) and toward the Prince (`#246` `人間を……あなたを……`), alongside euphemistic **`あの人`** (`#021`, `#127`, `#146`) to avoid naming the Prince. Notice her shift from `あなた` (`#103`, `#126`, `#170`) to direct given-name **`ルカ`** (`#146`, `#291` `ルカ！`, `#304` `ルカ……？`) as emotional closeness develops!
2. **100% SFP-Stripped Internal Monologue & Retrospective Narration (Episode-Wide Law)**:
   - Across **every single non-diegetic / internal monologue sequence in E07**, Lara **completely strips away feminine SFPs (`わ`/`よ`/`の`/`かしら`)**, shifting into bare plain declarative Standard Japanese:
     - Cafe retrospective VO (`09:21–09:34`, `#137–#140`, `wav07`): `こういうのをデートっていうらしい` / `私にはよくわからなかったけど` / `なぜかその日を境に` / `ルカから連絡が来るようになった──`
     - Post-dagger dread VO (`17:46–18:15`, `#260–#267`, `wav19`): `形を変えた……` / `分からない……` / `あれは 私の心 そのもの……` / `今度は…誰かを傷つけてしまうかもしれない……`
     - Footbridge tearful realization VO (`21:55–22:04`, `#312–#314`, `wav14b`): `……私は……` / `その言葉を……` / `ずっと 待っていたのかも しれない……`
     - Post-ED fireworks VO (`23:19–23:24`, `#316–#317`, `wav20`): `私......この人に......` / `もっと 近づきたい......`
   - **Sociolinguistic Implication**: Lara's classical feminine SFPs (`わ`/`かしら`/`の`) function specifically as her *interpersonal spoken register*; inside her own unmediated thought/narration, she thinks in stark, unadorned plain Standard Japanese.
3. **Formal Propositional Defense Wall (`19:51`, `20:28`)**:
   - When steeling herself to sever ties with Ruka, Lara temporarily drops feminine softening even in spoken dialogue: `#290` `……ちゃんと 終わらせる` (bare decisive plain verb) and `#298` `私に近づくことは / 人間同士が近付くことと違う……` (stiff, abstract nominalized clause `～ことは～ことと違う`, maximally distancing syntax).
4. **Risa vs. Lara Feminine `わ` Polarity**:
   - Both Lara and Risa use Standard feminine `わ`, yet deploy it at opposite ends of the sociolinguistic spectrum: Lara's `わ` (`#015`, `#133`, `#210`, `#289`, `#322`) is airy, high-pitched, and defensive or affectionate; **Risa's `わ`** (`#228` `きっと排除されてしまうわ`, `#232` `絶対に ララを取り戻すわ`, `wav17`) is delivered in a cool, low-volume alto with decisive falling pitch — coding authoritarian certainty and non-negotiable resolve (reinforced by ceremonial archaic `選ばれしプリンセス` in `#243`, `wav18`).

### 3.4 Pronouns and Address-Form Matrix

| Speaker | 1st-Person Pronoun | 2nd / 3rd-Person Address Forms Used in E07 | Pragmatic / Relational Force |
| :--- | :--- | :--- | :--- |
| **Lara** | `私` (`#026`, `#046`, `#134–#135`, `#138`, `#160`, `#220`, `#261`, `#296–#298`, `#312`, `#316`) | `王子`/`王子様` (`#001`, `#059`), `あの人` (`#021`, `#127`, `#146`), `あなた` (`#103`, `#126`, `#170`, `#246`), `ルカ` (`#146`, `#291`, `#304`), `茉里`/`まり` (`#052`, `#283`, `#289`), `この人` (`#316`) | Shifts from guarded `あなた` (`#103–#170`) to direct `ルカ` (`#291`, `#304`) and intimate `この人` (`#316`); uses `あの人` as trauma avoidance for the Prince. |
| **Ruka** | `俺`/`おれ` (`#033–#034`, `#043`, `#049`, `#182`, `#184`, `#308`, `#310`) | `ララ` (bare given name from first introduction `#040` onward!), `レオ` (`#156`, `#165`), `お前` (`#157` to Leo only) | Instant first-name informality (`ララ` with zero honorific `-さん`/`-ちゃん`) signals awkward directness/lack of social filter; `お前` strictly reserved for younger brother. |
| **Mari** | `私` (`#234`) | `ララ` (`#142`, `#280`, `#282`), `この方` (`#030` polite-teasing in bakery), `変なイケメン` (`#051`), `ルカって人` (`#142`), `あの人` (`#284`), `おとう` (`#055`), `ゴンちゃん` (`#269` affectionate nickname for Grace!) | Uses affectionate diminutive `ゴンちゃん` for Grace (sharply deflating Grace's solemn bass persona!) and shifts from playful `この方`/`変なイケメン` to serious `相手` (`#288`). |
| **Leo** | `ぼく`/`僕` (`#159`, `#163`) | `お姉ちゃん` (`#159`) → instant `ララちゃん` (`#167`, `#281`), `お兄ちゃん` (`#161`, `#163`), `本人` (`#168` precocious comic register) | Child-polite `ぼく` paired with hyper-familiar Shiga/Kansai and precocious comedic phrasing (`勿体ないわ`, `本人のためやで`). |
| **Grace** | *(omitted in E07)* | `お前` (`#011`, `#014`), `どんなやつ` (`#006`), `そいつ` (`#019`), `リサ` (`#061`) | Senior-to-junior guardian authority (`お前`) + gruff male dismissal (`そいつ`) toward human stranger. |
| **Risa / Kota** | Risa: `私たち` (`#227`); Kota: `僕` (`#229`) | Risa: `魔女` (`#227`), `ララ` (`#228`, `#232`) | Risa uses authoritative collective `私たち` and cool bare `ララ`; Kota uses deferential youthful `僕`. |
| **Off-Screen Adult Male** | *(omitted)* | `ララちゃん` (`#320`) | Warm family-elder intimacy welcoming Lara home. |

---

## 4. Vocal Performance, Prosody, Paralinguistics, Turn-Taking & Pragmatic Divergence

### 4.1 Measured Dramatic Silences (`AM`) and Paralinguistic Pacing

1. **Atelier Portrait-Reveal Suspense Gap (`13:30.42–13:36.33`, `wav09`, `AM` duration `5.91 s`)**:
   - After Ruka's hesitant `#197` `今日はこれを見て欲しくて......` ends (`13:30.42`), a **`5.91 s` speech gap** holds over quiet acoustic-guitar ambience (`-36.1` to `-42.3 dBFS`, `AM`), broken only by Lara's soft uncaptioned awe-like breath `ふぅ……` (`13:33–13:35`, `-34.9` to `-33.9 dBFS`). The extended quiet primes the listener for romantic reverence — maximizing the comic whiplash when `#198` `……プッ` explodes at `13:36.33`.
2. **Footbridge Post-Confession Dramatic Silence (`21:43.85–21:55.56`, `wav14b`, `AM` duration `11.71 s`)**:
   - Following Ruka's weeping `#311` `一緒に いたい……` (`21:43.85`) and an uncaptioned exhausted sob-exhale (`21:44–21:45`), the musical score cuts completely out. Between `21:45.50` and `21:55.00` (`9.50 s`, `AM` mean RMS `-45.86 dBFS`), the audio track drops into **near-complete digital silence at `21:48.0–21:49.0` (`-100.4 dBFS` at `21:48.0–21:48.5`, `-120.0 dBFS` at `21:48.5–21:49.0`, `AM`)** before faint night-wind ambience resumes (`-45` to `-42 dBFS`) and Lara's internal monologue `#312` `……私は……` enters at `21:55.56` (`-26.9 dBFS`). That `~1.0 s` digital-zero vacuum serves as the emotional pivot of the entire episode.

### 4.2 Turn-Taking, Naturalistic Overlap & Vocal Comedy

- **Comic Loudness Irony (`04:03–04:11`, `wav03b`)**: Ruka drops to an intimate leaned-in whisper (`#040` `ララが人魚って みんな知ってんの？`), prompting Lara to panic-shout her secret aloud in a public bakery (`#041` `絶対！言わないで！`, `AM` `+2.57 dB` above `#040`), undercut instantaneously by Ruka's ultra-flat quiet Kansai punchline `#042` `言わんわ` (`AM` `-5.83 dB` below Lara's shout!).
- **Voice-Input Slapstick & L-Cut Scream (`05:40–06:22`, `wav04`)**: Fast overlapping back-and-forth (`#071–#081`) where Mari's casual offhand Kansai remark `#077` `デートやん` accidentally enters voice-to-text, triggering clipped overlapping panic (`#078` `指離すねん！はよ！`, `#080` `貸して！` overlapping `#081` `えっえっ！`) and a synchronized duet shriek (`#082`) bridging directly across the scene cut to Shiga Station.
- **Layered Naturalistic Public-Space Overlap (`06:43–06:51`, `wav05`; `08:50–08:58`, `wav07`; `23:46–23:58`, `wav15`)**:
  - *Ropeway (`wav05`)*: Female PA keigo (`#089` + uncaptioned continuation) runs continuously underneath the overlapping Kansai family (`#090–#092`, audible `いい景色やねー`) and Lara's open-vowel terror wail (`#093`).
  - *Cafe (`wav07`)*: Kansai mother (`#121` `ほんまにひとつ食べれるん？`) and child (`#123`) overlap directly with the polite clerk (`#122`, `#124`), immediately preceding Lara's hushed breathy trauma question (`#126–#127`) — which is shattered by Ruka's slapstick face-plant (`#128` `あ` + uncaptioned impact grunt `うっ` at `09:05`), Lara's deadpan priority shift (`#133` `パンは無事だわ`), and Ruka's muffled floor-level `うん` + tiny amused chuckle (`09:14`).
  - *Epilogue Foyer (`wav15`)*: Warm overlapping household chorus (`#318` Lara + `#319` Mari `ただいま` overlapping; `#322` Lara overlapped by both an uncaptioned lighter `すごかったなぁ` and the deep baritone `#323` `おーすごかったなぁ` + uncaptioned animated Kansai fireworks storytelling continuing off-screen over the ominous dripping-heels close-up).
- **Simultaneous Within-Character Diegetic/VO Split (`09:21–09:25`, `wav07`)**: At `09:21.21–09:24.91`, **two acoustically distinct Laras speak at the exact same moment**: diegetic background Lara shrieks indignantly (`#136` `なんで1人で食べちゃうの！？ねえ！！` + trailing uncaptioned protests) *simultaneously beneath* calm, centered, SFP-stripped retrospective Narrator Lara (`#137` `こういうのをデートっていうらしい`).

### 4.3 Acoustic & Spatial Processing as Narrative Grammar

- **Underwater Reverb (`00:36`, `wav01`, `#001`)**: Low-pass/reverb aquatic sheen on `……王子……？` marks Lara's return to mermaid vulnerability.
- **Trauma / Memory Reverb (`05:11` `#057` Risa; `07:54` `#116` Prince; `16:28–16:43` `#243–#247` Risa lore + Past Lara)**: Heavy echo separates 200-year-old and warning voices from dry present-day dialogue.
- **Door-Muffled Off-Axis Shouting (`11:43`, `wav08`, `#168`)**: Leo's `本人のためやで！` is physically attenuated behind the shut atelier door, turning physical blocking into a vocal gag.
- **Dual-Layer Dagger Hallucination (`16:57–17:35`, `wav12`, `#248–#259`)**: Masterful acoustic separation of **two Laras within one psychological breakdown**:
  - *Layer 1 (Floating Dagger / Past Lara, `#248`, `#250`, `#252–#258`)*: Heavy cavernous reverb, hollow doubled resonance, predatory-mournful drawl escalating across a deterministic **`+12.71 dB` 3-step crescendo (`AM`)** on `食べたい` (`#256` `-29.27 dBFS` → `#257` `-23.77 dBFS` → `#258` `-16.56 dBFS`, Peak `-0.14 dBFS`).
  - *Layer 2 (Present Collapsed Lara, `#249`, `#251`, `#259`)*: Completely **dry, close-mic, un-reverbed** fragile terror (`#249` `-34.99 dBFS` → dry panicked gasps → `#259` `だめっ` `-17.59 dBFS`), preserving clear perceptual distance between the haunting urge and Lara's present terrified self.

### 4.4 Divergence Between Literal Japanese Wording and Performed Pragmatic Force

| Cue(s) & MKV Clock | Verbatim ABEMA JP | Literal Meaning | Performed Prosodic & Pragmatic Force (with Cross-Episode Echo Contrast) |
| :--- | :--- | :--- | :--- |
| `#032` (`03:43`) vs. `#315` (`22:05`) | `……あ……ありがとう……` vs. `ありがとう……` | "Thank you" | **Polar pragmatic inversion**: `#032` (bakery) is stiff, stammered, guarded, eyes-averted courtesy; `#315` (footbridge) is a fragile, tear-warmed, unguarded whisper of profound emotional gratitude and acceptance. |
| `#205` (`13:48`) vs. `#219` (`14:48`) vs. `#299` (`20:36`) | `ご……ごめんなさい……` / `ごめんなさい……` / `ごめんなさい……` | "I'm sorry" | **Triadic emotional arc on one lexeme**: `#205` (atelier) is giggling, breathless affectionate apology through laughter; `#219` (sunset flight) is tear-choked, terrified guilt fleeing the dagger memory; `#299` (footbridge) is low, hollow, heavy-hearted pre-rejection apology. |
| `#267` (`18:10`) vs. `#314` (`21:59`) | `今度は…誰かを傷つけてしまうかもしれない……` vs. `ずっと 待っていたのかも しれない……` | "Might hurt someone" vs. "Might have been waiting" | **Structural modal echo (`かもしれない`)**: Identical SFP-stripped internal-monologue epistemic hedge pivots from dark dread-trembling self-fear (`wav19`) to tearful, warm self-recognition (`wav14b`). |
| `#300–#301` (`20:39–20:44`, `wav14a`) | `もう…… / 会いたくないの` | "I don't want to see you anymore" | **Maximum literal-vs-pragmatic divergence**: Literally a blunt romantic/personal rejection; performed with tight inhaled vocal strain, quivering pitch-crack crescendo (`AM` RMS `-26.43 dBFS`, Peak `-8.06 dBFS`), and audible emotional agony — communicating forced self-protective distancing rather than genuine dislike (confirmed by Lara's immediate internal tears in `#312–#315`). *Alternative explanation*: Strained volume could reflect genuine panic at the dagger risk (`#267`) forcing her to push him away firmly so he will not follow. |
| `#218` (`14:47`, `wav10`) | `ララ...？` | "Lara...?" | Gentle upward worried inflection contrasts with `#292` `……ララ……！？` (`20:03`, shocked breathy disbelief) and `#221` `ララ またきてな！` (`14:55`, open-air warm calling). |
| `#322` (`23:50`, `wav15`) | `花火すごかったわよね` | "The fireworks were amazing, weren't they!" | **Peak dramatic irony**: Delivered in Lara's brightest, happiest, most unguarded voice of the entire episode, directly over the eerie visual juxtaposition of her wet, water-dripping blue heels on the foyer floor. |

---

## 5. Diegetic Written Japanese & Chat Orthography Log

Direct frame inspection of the 4 MP4 segments reveals systematic **orthographic characterization** mirroring spoken sociolinguistic registers:

- **`04:26` Paper Contact Memo**: Handwritten `秋月 ルカ` + phone number `080-685...` (establishes Ruka's surname `秋月`).
- **`05:17–05:33` SNS Friend Suggestions**: `カケル @Kakeru`, `陸 @RED_Bird`, `だいち @Ichigo_2025`, `下沢俊 @S_Shimozawa`, `やっくん @Yamauchi_Ken...`, `ルカ @LUCA_0515` (Shigaraki tanuki ceramic avatar — localized Shiga cultural touch).
- **`05:44–06:17` First Chat Exchange (`20:47–20:48`)**:
  - Lara (voice input): `ララ` → `次はどうすればいいの？`
  - Ruka: `俺と会って` (short, blunt, zero emoji/punctuation)
  - Lara (Mari's accidental voice input): `デートやん` (Kansai voice-input leak under Lara's account!)
  - Ruka: `今週土曜日の10時 びわ湖テラスで` (episode title verbatim, minus comma).
- **`06:20`, `06:40`, `06:52`, `16:10` Local Signage**: `志賀 (しが Shiga)`, `ロープウェイのりば`, `THE BIWAKO TERRACE びわ湖テラス BIWAKO VALLEY`, `唐橋前`.
- **`09:36–10:49` Chat Montage Orthography Contrast**:
  - **Ruka's texts** blend natural kanji with casual spoken **Shiga/Kansai morphology**: `学校終わった` / `今日バイト？` / `会えへん？` / `すぐ行く` / `昨日楽しかった` / `びわ湖テラスの写真また送る` / `何してるん？` / `京都のお菓子買ってきた` / `家の近くまで持ってく` / `ララ、おやすみ` / `今度連れていきたいとこがある`.
  - **Lara's replies** use **beginner all-hiragana** (signaling newly learned smartphone typing, zero dialect, polite `お-` prefix): `いまおわった`, `ありがとう`, **`おせんたく`**, `うん`.
- **`15:14–15:29` Unanswered Ruka Messages**: `元気？` / `また会いたい` / `ごめん` / `また連絡する` / `おやすみ` (progressive softening from inquiry to apology).
- **`16:24` Message Inbox**: `ルカ @LUCA_0515` (`今晩電話できる？`, `18:34`, `新着18件`); `大津まり @mari_boxing` (`スタンプを送信しました`, `既読`).
- **`18:29–18:34` Web Page**: `びわ湖大花火大会 2026` (`2026年8月6日(木)、滋賀県大津市の県営大津港沖一帯...`).

---

## 6. Comprehensive 323-Cue Audible Speech vs. Untouched ABEMA JP SRT Audit

All 323 cues of the untouched ABEMA JP SRT were audited against full-episode MP4 stereo audio and the 23 lossless PCM WAV excerpts. Per audit protocol, every discrepancy is flagged **`SUBTITLE_DIVERGENCE_SUSPECTED`** without silently overriding the primary ABEMA caption witness.

### 6.1 Tier 1 — Complete Spoken Sentence, Clause, or Overlapping Turn Omissions

| Flag | MKV Clock | Nearest Cue(s) | Source WAV | Untouched ABEMA JP SRT | Audible Speech Verified in Lossless PCM |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`05:58.2–05:59.2`** | Between `#074` (`05:56–05:57`) & `#075` (`05:59.5`) | `wav04` | *(completely omitted)* | **Mari audibly reads Ruka's chat bubble aloud: 「俺と会って」** (`AM`: clear speech burst peaking `-22.1 dBFS` over `-59 dBFS` room tone). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`06:14.1–06:17.2`** | Between `#081` (`06:10–06:12`) & `#082` (`06:20.7`) | `wav04` | *(completely omitted)* | **Mari audibly reads Ruka's chat bubble aloud in two phrases: 「今週土曜日の10時」 [0.3 s pause] 「びわ湖テラスで」** (`AM`: two clear bursts `06:14.1–06:15.7` and `06:16.1–06:17.2`, both peaking `-24.4 dBFS` over `-59 dBFS` floor). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`06:48.5–06:51.0`** & **`07:06–07:07`** | After `#089` (`06:43–06:48`) & `#098` (`07:04–07:05`) | `wav05` | *(PA continuation & lift announcement omitted)* | Female ropeway PA continues audibly past `#089` (`山頂の散策に……` under Lara's scream); faint male lift-boarding PA begins at `07:06–07:07` (`ご乗車……`). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`19:48.5–19:49.0`** | Immediately before `#289` (`19:49.07`) | `wav13b` | *(completely omitted)* | **Mari audibly starts to call Lara's name 「ラ……」** and is interrupted as Lara speaks `#289` (`まりの 言う通りだわ`). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`23:52.5–23:54.4`** | Overlapping `#323` (`23:52.51–23:54.45`) | `wav15` | `#323` `おーすごかったなぁ` (single speaker only) | A **second, lighter overlapping voice** chimes `すごかったなぁ` simultaneously alongside the deep adult male baritone's `おーすごかったなぁ`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`23:54.5–23:57.8`** | After final cue `#323` (`23:54.45`) | `wav15` | *(completely omitted — SRT ends at `23:54.45`)* | **Off-screen adult male continues cheerful Kansai fireworks storytelling** over the dripping-heels final shot, with clearly audible expressive mimetic **`パーン / バーンって……`** + trailing animated Kansai chatter through `23:57.8` before the hard cut to digital black at `23:58.2` (`AM`). |

### 6.2 Tier 2 — Dialect Flattening, Lexical & Vocalization Divergences

| Flag | MKV Clock | Cue # | Source WAV | Untouched ABEMA JP SRT | Audible Speech Verified in Lossless PCM |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`06:46.0–06:48.0`** | **`#091`** | `wav05` | `いい景色だね〜` | **Major Dialect Flattening**: Mother (`母親`) unambiguously says Shiga/Kansai **`いい景色やねー`** (copula **`や`**, NOT Standard `だ`), consistent with her Kansai `#121` (`ほんまにひとつ食べれるん？`). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `03:22.8–03:24.3` | `#025` | `wav03a` | `え……` | Audibly aspirate-initial surprised **`へっ？`** (Lara). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `03:54.6–03:55.8` | `#037` | `wav03a` | `え？` | Audibly aspirate-initial startled **`へっ？`** (Lara). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `06:49.7–06:52.0` | `#093` | `wav05` | `キャ〜` | Audibly a sustained open-vowel terror wail **`うわああああー！`** rather than `キャ〜`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `07:04.7–07:05.8` | `#098` | `wav05` | `え？` | Audibly a tearful, frightened nasal squeak/whimper (`ふぇぇん……` / `うぇぇん……`) reacting to Ruka's `#097` `もっと上行こか`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `09:08.3–09:09.6` | `#131` | `wav07` | `……ん` | Audibly a muffled two-mora **`うん`** from Ruka face-down on the deck. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `09:21.2–09:26.0` | `#136` | `wav07` | `なんで1人で食べちゃうの！？ねえ！！` | Diegetic background Lara continues trailing uncaptioned indignant protests underneath Narrator Lara's `#137–#138`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `16:02.8–16:04.8` | `#236` | `wav11` | `あ 来週花火やん` | Initial interjection sounds closer to rounded casual **`おっ、来週花火やん`** (minor vowel-rounding divergence). |

### 6.3 Tier 3 — Uncaptioned Turn-Triggering Interjections & Backchannels

| Flag | MKV Clock | Neighboring Cue(s) | Source WAV | Audible Uncaptioned Utterance & Conversational Function |
| :--- | :---: | :---: | :---: | :--- |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `00:23–00:24` | Pre-`#001` | `wav01` | Ruka's quiet startled **`おっ`** on the bridge spotting the fleeing figure. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `03:25` | `#025`→`#026` | `wav03a` | Bakery coworker's quiet curious **`ん？`**. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`03:48–03:49`** | `#033`→`#034` | `wav03a` | **Turn-triggering omission**: Lara's puzzled rising nasal **`んー？`** directly motivates Ruka's firmer self-introduction repeat `#034` (`俺 ルカ`). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`04:17`** | `#045`→`#046` | `wav03b` | Ruka's quiet confirming **`うん`** answering Lara's `#045` (`連絡先……？`). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `04:25` | `#048`→`#049` | `wav03b` | Mari's quick uncaptioned **`あっ`** noticing Ruka writing the memo. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `06:05` & `06:12` | `#077`→`#078`; `#081`→omitted read | `wav04` | Quick startled **`あっ`** (seeing `デートやん` typed) and **`おっ / ん？`** (new reply chime). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `08:05`, `08:12.5`, `08:15–08:16` | `#116`→`#119` | `wav06` | Ruka hesitant **`ん…`** (`08:05`), Lara puzzled rising hum **`ん？`** (`08:12.5`), and Lara frightened squeaks **`っ！あっ、うっ！`** (`08:15–08:16`). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `11:15`, `11:22`, `11:31` | `#155`–`#163` | `wav08` | Lara's soft micro-reactions (`あっ？`, `ん？`, `ん？`) punctuating Leo's rapid Kansai ambush. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`13:38.2`**, **`13:45.8`**, **`13:56`** | `#199`–`#209` | `wav09` | Ruka's bewildered **`ん？`** (`13:38.2`), **`あっ…`** (`13:45.8`), and defensive frustrated click **`くっ`** (`13:56`, before `#209`). *(Note: Ruka's `えっえっ` at `13:40.9–13:42.0` IS accurately captioned as `#201`.)* |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | **`19:01.2–19:03`** | End of `#281` | `wav13a` | Leo's startled swallowed **`おっ`** and awkward groan **`うぅ……`** as he cuts off `ララちゃんにでもフラれ` (`#281`), plus hesitant mutter at `18:55`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `19:26`, `19:41` | `#282`–`#288` | `wav13b` | Lara startled **`あっ`** (`19:26`); Mari tiny breathy catch **`んっ`** (`19:41`). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `20:01`, `20:26`, `20:36` | `#291`–`#299` | `wav14a` | Ruka's startled **`っ！/あっ`** (`20:01`), quiet stunned **`あっ…`** (`20:26`), and shocked breath **`あっ`** (`20:36`). |

### 6.4 Tier 4 — Uncaptioned Paralinguistic Nonverbals & Critical Speaker Attribution Verifications

- **Uncaptioned Paralinguistic Nonverbals (`SUBTITLE_DIVERGENCE_SUSPECTED`)**:
  - `00:20–00:22` (`wav01`): Mari's bridge panting; `00:32–00:33`: Lara's underwater gasp.
  - `02:25` (`wav02`): Lara's sharp surprised gasp after Grace's `#006`.
  - `03:59–04:02`, `04:05`, `04:11`, `04:32` (`wav03b`): Lara confused breaths, sharp pre-`#041` yelp, relieved sigh after `#043`, and soft exit exhale.
  - `08:00.5–08:04.0` (`wav06`): Lara's prolonged trembling cold-sweat exhale following the Prince flashback `#116`.
  - `09:05`, `09:14` (`wav07`): Ruka's slapstick face-plant impact grunt (`うっ`) and quiet amused chuckle (`ふっ`) after `#133`.
  - `12:38.2`, `12:55–12:56`, `13:12–13:13`, `13:20–13:22` (`wav16`) & `13:24.5`, `13:33–13:35` (`wav09`): Lara's soft awed intake/exhales (`はっ`, `はぁ…`, `ふぅ……`) structuring the emotional rhythm of the atelier reveal.
  - `14:40–14:41` (`wav10`): **Ruka's heavier male panting** catching up to Lara immediately after Lara's female panting `#215` (not differentiated in SRT).
  - `16:11` (`wav11`): Classmate's breathy chuckle (`ふっ`) preceding `#240`.
  - `16:43.8–16:44.5` (`wav18`): Past Lara's choked emotional gasp after `#247`.
  - `16:56–16:58`, `17:02`, `17:20`, `17:29` (`wav12`): Present-day collapsed Lara's dry close-mic terrified gasps (`はぁ……`, `うっ……`, `はっ……`, `はぁっ……`) anchoring Layer 2 throughout the echoing dagger monologue.
  - `18:28.5` (`wav19`): Mari's soft wistful exhale after `#271`.
  - `20:46`, `20:54–20:55` (`wav14a`) & `21:09–21:11`, `21:14–21:18`, `21:31`, `21:44–21:46` (`wav14b`): Lara's shaky exhale (`20:46`) and stunned gasp `はっ` (`21:31`); Ruka's subdued catch (`20:54`), heavy audible crying/sniffling (`21:09–21:11`, `21:14–21:18`), and exhausted open crying exhale (`21:44–21:46`).
- **Critical Speaker Attribution Verifications (Correcting Text-Only Ambiguities)**:
  - **`#031` (`03:40`, `お客さまがたずねてきて……`, `wav03a`)**: Spoken by the **older male bakery coworker**, NOT Lara or Mari.
  - **`#243–#245` (`16:28–16:37`, `選ばれしプリンセスが……みなぎる光が生まれる……`, `wav18`)**: Spoken by a **solemn, echo-reverbed mature female voice matching Risa's timbre/register**, NOT Grace.
  - **`#316–#317` (`23:19–23:24`, `私......この人に...... / もっと 近づきたい......`, `wav20`)**: Spoken by **Lara's close-mic breathless voiceover** over the fireworks insert/ED song (SFP-stripped internal monologue).
  - **`#320–#321`, `#323` (`23:48–23:54`, `wav15`)**: Spoken by an **off-screen deep-baritone Shiga/Kansai adult male family member** (overlapping an uncaptioned lighter voice at `#323`).
