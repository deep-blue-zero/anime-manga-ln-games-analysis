---
document_id: SYL_AV_E10_SPEC_B_LANGUAGE
series: "Sayonara Lara (さよならララ)"
episode: "E10 — 第10話「刃を持ったプリンセス」"
role: "Independent Blind Specialist B (Japanese Language and Vocal Performance)"
blind_order_achieved: true
freeze_state: FROZEN
calibrated_clock_formula: "MKV = ABEMA - 0.139 s"
abema_cc_cue_count: 341
abema_cc_span_mkv: "00:05.399–22:29.443"
primary_sources:
  - "E10_seg1_00m00s_06m10s.mp4 (720p, 1 fps video + continuous stereo audio)"
  - "E10_seg2_06m00s_12m10s.mp4 (720p, 1 fps video + continuous stereo audio)"
  - "E10_seg3_12m00s_18m10s.mp4 (720p, 1 fps video + continuous stereo audio)"
  - "E10_seg4_18m00s_24m01s.mp4 (720p, 1 fps video + continuous stereo audio)"
  - "ep10.complete-audio.flac (44.1 kHz, 16-bit stereo lossless PCM source)"
  - "[SubsPlease] Sayonara Lara - 10 (1080p) [4D5D30D1].mkv (1080p credit & onscreen text stills only)"
  - "さよならララ.S01E10.刃を持ったプリンセス.WEBRip.ABEMA.ja[cc].srt (untouched 341-cue Japanese CC witness)"
derived_assets_spec_b:
  stills_1080p_png: 8
  lossless_pcm_wav_clips: 10
  telemetry_scripts: 1
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — Episode 10 (第10話「刃を持ったプリンセス」)
# Independent Blind Specialist B Audit: Japanese Language & Vocal Performance

---

## 1. Verification Protocol, Clock Calibration Anchors, ED Cast/Sound Attribution & Perception Limits

### 1.1 Direct Media & Perception Verification Protocol

All observations in this report derive exclusively from direct inspection of Episode 10 primary media and the untouched Episode 10 ABEMA Japanese closed-caption file under strict blind isolation (no prior episode audits, no peer drafts, no diagnostic logs, no external cast/wiki lookups):

1. **Continuous Audiovisual Inspection (`CAV`)**: Inspected all four continuous 720p/1 fps + stereo audio segments (`E10_seg1_00m00s_06m10s.mp4` through `E10_seg4_18m00s_24m01s.mp4`) directly via `read_file`, verifying continuous audiovisual perception across `00:00`–`24:01`.
2. **Untouched Japanese CC Witness (`TXT`)**: Read all `341` cues (`1,375` lines) of `さよならララ.S01E10.刃を持ったプリンセス.WEBRip.ABEMA.ja[cc].srt` in full and verified every cited cue index, timestamp, and verbatim Japanese string programmatically via `spec_b_telemetry.py`.
3. **1080p Stills (`FRM`)**: Extracted one batched GPU pass (`-hwaccel cuda` before every `-i`) of 8 native 1080p PNG stills into `spec_b\` (`still01_risa_badge_05m00s.png` through `still08_op_sound_03m44s.png`) to verify ED cast, OP/ED sound credits, workplace ID badge, TV news telop, sleeping mermaid visual, and Mari's boxing trophy/certificate kanji.
4. **Focused Lossless PCM Audio Clips (`WAV`)**: Decoded one clean set of 10 stereo 16-bit / 44.1 kHz uncompressed PCM WAV excerpts (`wav01`–`wav10`, durations `26–90 s`, CPU-decoded without `-hwaccel cuda`) from `ep10.complete-audio.flac` covering all dense vocal, dialect, overlapping-dialogue, whisper, sobbing, and suspected caption-divergence windows, and listened to all 10 directly via `read_file`.
5. **Deterministic Telemetry (`WAV`/`TXT`)**: Executed one compact Python `wave`/`numpy` script (`spec_b\spec_b_telemetry.py`) to verify early/mid/late vocal-onset clock stability and extract composite-mix RMS dBFS and silence/pause spans.

### 1.2 Early / Mid / Late Vocal-Onset Clock Calibration Verification (`WAV`/`TXT`)

All episode citations below use the assigned calibrated MKV clock **`MKV = ABEMA - 0.139 s`**. To verify clock stability across the episode (`01:16`–`21:55`), `spec_b_telemetry.py` measured 20 ms short-window RMS envelope onsets (`+8` to `+12 dB` above immediate local baseline) for 11 quiet-backed speech cues across early (`wav01`–`wav02`), mid (`wav06`), and late (`wav08`–`wav10`) excerpts of `ep10.complete-audio.flac`:

| Band | Clip & Cue # | Verbatim ABEMA CC Text (`TXT`) | Raw ABEMA Start | Calibrated MKV (`ABEMA - 0.139 s`) | Observed FLAC 20 ms RMS Onset (`WAV`) | `Obs - ABEMA` | Residual (`Obs - MKVcal`) | Local Floor (dBFS) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Early | `wav01` #021 | `この音は......!` | `01:16.343` | `01:16.204` | `01:16.319` | `-0.024 s` | `+0.115 s` | `-22.5` |
| Early | `wav02` #069 | `ゴンちゃん……` | `06:57.550` | `06:57.411` | `06:57.579` | `+0.029 s` | `+0.168 s` | `-59.8` |
| Early | `wav02` #070 | `……ララ……` | `07:01.187` | `07:01.048` | `07:01.219` | `+0.032 s` | `+0.171 s` | `-62.0` |
| Early | `wav02` #071 | `帰ってくるやんな......` | `07:04.858` | `07:04.719` | `07:04.869` | `+0.011 s` | `+0.150 s` | `-61.8` |
| Mid | `wav06` #187 | `大津さん……` | `14:19.926` | `14:19.787` | `14:19.934` | `+0.008 s` | `+0.147 s` | `-109.5` |
| Mid | `wav06` #198 | `お父！` | `14:47.253` | `14:47.114` | `14:47.318` | `+0.065 s` | `+0.204 s` | `-50.2` |
| Mid | `wav06` #200 | `......お姉ちゃん......！` | `15:03.670` | `15:03.531` | `15:03.748` | `+0.078 s` | `+0.217 s` | `-41.5` |
| Late | `wav08` #260 | `全部 ウソなんやからっ` | `18:13.893` | `18:13.754` | `18:13.959` | `+0.066 s` | `+0.205 s` | `-36.9` |
| Late | `wav09` #297 | `もう これっきりに して頂戴` | `20:22.555` | `20:22.416` | `20:22.464` | `-0.091 s` | `+0.048 s` | `-42.6` |
| Late | `wav10` #310 | `大津さん ごめん！` | `21:25.285` | `21:25.146` | `21:25.354` | `+0.069 s` | `+0.208 s` | `-40.2` |
| Late | `wav10` #321 | `……ボート！` | `21:55.348` | `21:55.209` | `21:55.424` | `+0.076 s` | `+0.215 s` | `-32.0` |

**Calibration Findings (`WAV`/`INF`)**:
- **Zero cumulative drift**: Across 20+ minutes (`01:16` to `21:55`), the median offset stays rock-steady (early median `Obs - MKVcal = +0.159 s`, mid `+0.204 s`, late `+0.206 s`; inter-band spread `< 50 ms`).
- **Fixed `+0.15`–`+0.21 s` envelope lag vs. `MKVcal`**: Two non-speculative factors jointly account for this tiny constant lag: (1) Japanese WEBRip CC cues routinely appear 2–4 video frames (`~80–160 ms`) ahead of the full voiced vowel nucleus where a `+10/+12 dB` RMS threshold triggers (especially after voiceless initial stops like `/k/` in `#069`/`#071` or soft whispered attack in `#200`), and/or (2) a fixed container-level audio-stream alignment delta (`~0.14 s`) between `ep10.complete-audio.flac` and the SubsPlease MKV timeline. Because drift is zero, every cue timestamp in this report is standardized cleanly to **`MKV = ABEMA - 0.139 s`**.

### 1.3 Episode 10 Sound, Script & Full 17-Role ED Cast Attribution (`FRM`/`CAV`/`INF`)

#### Sound & Script Staff (`FRM`/`CAV`)
- **OP Sound Credits (`still08_op_sound_03m44s.png`, `03:44`, `FRM`)**: `音響監督 山田 陽`, `音響効果 鋤柄 務`.
- **ED Sound Credits (`still07_ed_sound_23m09s.png`, `23:09`, `FRM`)**: `整音 鶴巻慶典`, `音響制作 サウンドチーム・ドンファン`, `音響制作担当 有馬加奈子`, `録音スタジオ studio Don Juan`.
- **ED Script / Storyboard / Direction (`22:33`, `CAV`)**: `脚本 いぬいまい`, `絵コンテ 小出卓史`, `演出 伊藤慎之助 / 森 慶彦 / 小里明花 / 飯野慎也`.

#### Full 17-Role ED Cast Grounding Table (`still06_ed_cast_22m38s.png`, `22:38`, `FRM`)

Per strict blind protocol, voice actors are NEVER identified by ear. Roles whose personal names are NOT spoken or printed inside E10 are explicitly tagged `INF` / `GENUINELY_OPEN`:

| ED Column & Order | Credited Role (`FRM`) | Credited Cast (`FRM`) | Name Uttered / Printed in E10? | E10-Internal Visual / Acoustic Grounding & Epistemic Tag |
| :--- | :--- | :--- | :--- | :--- |
| Left 1 | `ララ` | 菱川花菜 | **Yes** (spoken repeatedly; shift chart `07:13`) | Protagonist mermaid princess; speaks `00:05`–`20:03` (`CAV`/`WAV`/`TXT`). |
| Left 2 | `茉里` | 川石奈奈 | **Yes** (`まり` spoken; `大津 茉里 殿` on `still05`) | Human protagonist, Shiga boxer; speaks `02:41`–`22:24` (`FRM`/`CAV`/`WAV`/`TXT`). |
| Left 3 | `グレイス` | 深見梨加 | **No** (addressed only as `魔女` / `魔女さま`) | Attributed to the Witch (`01:18`–`01:57`, cues #023, #025) by E10 structural credit-billing + mature monstrous-to-frail female voice (`INF`/`GENUINELY_OPEN`). |
| Left 4 | `ルカ` | 村瀬 歩 | **Yes** (addressed `ルカ……？` cue #307 at `21:15`) | Mari's male peer/ally; speaks `02:38`–`22:29` (`CAV`/`WAV`/`TXT`). |
| Left 5 | `リサ` | 津田美波 | **Yes** (`リサさま！` cue #072; `潮見 リサ` badge `still01`) | Mermaid elder sister / Lake Biwa Museum employee; speaks `00:16`–`20:25` (`FRM`/`CAV`/`WAV`/`TXT`). |
| Left 6 | `コータ` | 山本和臣 | **No** (never named aloud or printed in E10) | Attributed to the masked boyish palace attendant speaking `この音……！` (`01:16`, #021) and `リサさま！ ローワン王が！` (`07:51`–`07:54`, #072–#073); identical crisp boyish timbre in `wav01` & `wav03` (`INF`/`GENUINELY_OPEN`). |
| Left 7 | `ローワン` | てらそままさき | **Yes** (`ローー……ワン……！！` #025; `ローワン王が！` #073) | Mermaid King / Lara's father (`お父様`); speaks `02:30`–`17:11` (`CAV`/`WAV`/`TXT`). |
| Left 8 | `ラウラ` | 庄司宇芽香 | **No** (addressed only as `お姉ちゃん` #200 at `15:03`) | Attributed to the sleeping mermaid with red-streaked hair in giant clamshell (`still03`, `14:59`), emitting uncaptioned airy female sleep-exhalations at `14:58.5`–`15:12` (`WAV`); only non-verbal vocalization in E10 (`INF`/`GENUINELY_OPEN`). |
| Left 9 | `祥弥` | 大野智敬 | **No** (addressed only as `お兄` #306, #318) | Attributed to Mari's older brother (`17:39`–`22:29`) via Otsu-family credit cluster `祥弥 / 誠 / 江万` + young adult male Kansai voice (`INF`/`GENUINELY_OPEN`). |
| Left 10 | `誠` | 真殿光昭 | **No** (addressed `お父` #198; self-referred `お父さん` #244) | Attributed to Mari's father (`06:32`–`18:33`) via Otsu-family credit cluster + mature adult male Kansai voice (`INF`/`GENUINELY_OPEN`). |
| Left 11 | `江万` | 住友七絵 | **No** (neither name nor kinship title uttered in E10) | Attributed to the senior female Otsu household member (`06:46`, `17:36`–`17:49`) via Otsu-family credit cluster; whether mother or grandmother is not spoken in E10 (`INF`/`GENUINELY_OPEN`). |
| Right 1 | `ウミヘビ` | 勝 杏里 | **Visual/role** (`こんちゃん` / CC `ゴンちゃん` spoken; sea-snake visible `22:20`) | Reverberant gravelly bass-baritone sea-snake speaking `待ちくたびれたぞ……` (`22:20`, #336) (`CAV`/`WAV`/`TXT`). |
| Right 2 | `アナウンサー` | 上田佳耶 | **Role** (TV news broadcasts `11:43`–`18:34`) | Neutral standard female news anchor across 5 broadcast segments (`CAV`/`WAV`/`TXT`). |
| Right 3 | `オペレーター` | 土井正昭 | **Role** (institutional phone/radio/port voice) | Candidate for formal keigo institutional refusal (`13:13`–`13:20`, #169–#170) or offscreen radio dispatch (`12:47`); exact split vs. `市役所職員` is `GENUINELY_OPEN`. |
| Right 4 | `運転士` | 野瀬育二 | **Role** (boat operator at harbor) | Rough Shiga/Kansai boat captain (`わしらも分からんねん`, `藻がえろうはってる`, `航行禁止？`) at `12:39`–`12:53` (#156–#161) (`CAV`/`WAV`/`TXT`). |
| Right 5 | `市役所職員` | 新田京助 | **Role** (municipal official) | Primary candidate for formal keigo institutional refusal (`現在の措置は県と連携した緊急対応でして…`, `13:13`–`13:20`, #169–#170); split vs. `オペレーター` is `GENUINELY_OPEN`. |
| Right 6 | `釣り人` | 長谷川 禄 | **Role** (harbor fishermen / anglers) | Male Kansai harbor observers (`12:31`–`12:36`, #152–#154) and/or dock refusers (`13:32`–`13:43`, #176–#179) (`CAV`/`WAV`/`TXT`). |

#### Onscreen Diegetic Japanese Text & Dates Verified in E10 (`FRM`/`CAV`)
- **Workplace ID Badge (`still01_risa_badge_05m00s.png`, `05:00`, `FRM`)**: `滋賀県 / 琵琶湖博物館 / 潮見 リサ (しおみ)` with eco-footer `この紙は琵琶湖のヨシを利用してつくられています`.
- **TV News Telop (`still02_news_telop_11m50s.png`, `11:50`, `FRM`)**: Clock `10:45`; headline `困惑 / 沖島周辺に異常現象 湖を覆う"謎の花" / 生態系を脅かす事態に？`; interviewee subtitle `花が湖に咲くなんて不思議です / 実際目にしてびっくりしました` (note: earlier `11:46` telop also shows `滋賀・近江八幡市 きょう` and `"真っ白の花"` vs. announcer's audible `白い花のような物体`, `CAV`).
- **Mari's Boxing Trophy (`still04_trophy_photo_18m43s.png`, `18:43`, `FRM`)**: `第22回 全国U18 / ジュニアボクシング大会 / 女子最優秀選手賞 / 2026(令和8)年8月23日 / 琵琶湖アリーナ / 公益社団法人日本ボクシング連盟`.
- **Mari's Framed Award Certificate (`still05_award_cert_20m48s.png`, `20:48`, `FRM`)**: Backdrop `滋賀県 / 公益社団法人 全国ボクシング連盟 / BIWAKO`; vertical certificate `賞状 / 女子バンタム級 優勝 / 大津 茉里 殿 / 貴方は第二十二回全国U18ジュニアボクシング大会において頭書の成績を収めたのでその栄誉を讃えこれを賞します`.
- **Date Cards & Shift Schedule (`CAV`)**: `三日後 9月30日` (`04:50`), `10月1日` (`07:10`), shift roster (`07:13`: `武佐`, `ララ` [red slashes `9/28`–`9/30`], `石山`, `平田`), `10月2日` (`07:29`), `10月3日` (`07:49`), `七日後 10月4日` (`21:04`).

### 1.4 Perception Limits & Composite-Mix Caveat

- **Composite-Mix Caveat**: Every RMS dBFS, short-term peak RMS (`50 ms`), and sample peak measurement reported from `spec_b_telemetry.py` measures the **finished stereo composite mix** (dialogue + BGM + SFX + aquatic/cavern reverb), NOT isolated dry voice stems. Loud BGM or SFX (e.g., helicopter rotors at `13:48`, Witch battle impacts at `01:18`, purple flames at `02:13`) elevates reported floor and window dBFS; numeric dynamic contrasts are therefore interpreted strictly alongside local ambience and perceptual listening.
- **No Unmeasured Acoustic Metrics**: No pitch (F0/Hz), formant frequencies, or spectral centroids are guessed or estimated by ear. Pitch/timbre descriptions (`low`, `strained`, `cracking`, `breathy`, `nasal`, `reverberant`) are explicitly qualitative perceptual descriptions (`WAV`/`CAV`).
- **No Voice-Actor Ear Identification**: All cast attributions rely strictly on E10 ED credits (`still06`) and E10-internal dialogue/visual anchors.
- **Unspoken Kinship & Name Boundaries**: Where E10 leaves a personal name (`グレイス`, `コータ`, `ラウラ`, `祥弥`, `誠`, `江万`) or kinship relation (`江万` as mother vs. grandmother) unspoken, this audit marks the binding `INF`/`GENUINELY_OPEN`.

---

## 2. Full Chronological Japanese Dialogue, Dialect & Vocal Performance Audit (`00:00`–`24:01`)

### Block 1 (`00:00`–`02:44`, Cues #001–#033): Cold Open — Awakening, Witch's Destruction, Rowan's Stirring & Hard Cut (`CAV`/`WAV` `wav01`)

- **`00:05.4`–`00:14.1` (Cues #001–#003, `CAV`/`TXT`)**: Over heartbeat SFX, Lara repeats `わたし……` / `わたし……` / `わたし……！`, stepping from fragile breathy whisper to sharp rising realization, followed by uncaptioned rapid inhale (`00:14`) and trembling breaths (`00:15`–`00:16`).
- **`00:16.5`–`00:32.9` (Cues #004–#010, `CAV`/`TXT`)**: Lisa calls `ララ！` (`#004`). Lara gasps (`はっ`, uncaptioned) and breathes `お姉ちゃん……！？` (`#005`), `どうして……` / `私……` (`#006`–`#007`). Lisa responds in poised, standard-feminine elder-sister register (`大丈夫よ あなたを 迎えに来たの`, `#008`, particles `よ`/`の`, second-person `あなた`), shifting into plain declarative narrative cadence (`あれが動き始めたのを見て / あなたのもとへ 向かった……`, `#009`–`#010`). Lara exhibits uncaptioned hyperventilating breaths (`00:39`–`00:42`).
- **`00:42.8`–`01:15.2` (Cues #011–#020, `CAV`/`TXT`)**: Lisa warns `ララ……! / よく聞いて 魔女が ここへ来る` (`#011`–`#012`), referring to the Witch with bare noun `魔女`. Lara immediately responds with deferential honorific `-さま`: `魔女さま……！？どういう こと……！？` (`#013`), exposing an acute allegiance/fear gap. Lisa coldly diagnoses the Witch's instrumentality (`魔女は……貴女の生み出す光を…… / 利用したかっただけ……`, `#016` — note ABEMA renders `貴女` in literary kanji for Lisa's `あなた`, then switches back to kana `あなたも......そして 私たちも...... / 居る必要はない......`, `#018`–`#019`). Lara trails off in trembling denial `......でも......` (`#020`).
- **`01:16.2` (Cue #021, `WAV` `wav01`, `SUBTITLE_DIVERGENCE_SUSPECTED`)**: Masked boyish attendant (`コータ`, `INF`) gasps and utters clipped **`この音……！`** — ABEMA CC prints `この音は......!`, inserting a topic particle `は` absent from the lossless audio.
- **`01:18.0`–`01:57.0` (Cues #022–#025, `WAV` `wav01`)**:
  - `01:18`–`01:25`: Uncaptioned guttural monstrous roar/groan (`うぅぅ……`) and strained effort breaths from the Witch (`wav01` composite mean `-17.53 dBFS`, max 50 ms `-7.38 dBFS`, peak `-0.48 dBFS` — highest peak in the episode, composite-mix caveat: includes impact SFX).
  - `01:26.6` (Cue #022): Sharp terror cry `魔女っ！` (mean `-24.73 dBFS`, peak `-5.19 dBFS`). Primarily matches Lara's high trembling timbre — crucially **dropping `-さま` in acute shock** before reverting to deferential `魔女さまっ` (`01:36.0`, `#024`) when confronted directly (alternative possibility: strained cry by Lisa, kept open as `INF`/`GENUINELY_OPEN`). Preceded by uncaptioned effort grunt (`くっ`) and followed by ragged panting.
  - `01:29.4` (Cue #023): Witch's monstrous, gravelly, heavily reverberant **`ララ......！！`** (mean `-20.02 dBFS`, peak `-5.28 dBFS`), followed by uncaptioned combat grunts (`01:31`–`01:50`).
  - `01:54.5` (Cue #025): **Dramatic within-character vocal collapse**: The Witch's final cry **`ローー……ワン……！！`** (mean `-18.29 dBFS`, peak `-3.78 dBFS` over explosion SFX) fractures out of her monstrous growl into a **frail, aged, hoarse, cracking female rasp**, collapsing into wet dying exhalations (`01:56`–`01:58`).
- **`02:13.8`–`02:26.3` (Cues #026–#029, `WAV` `wav01`)**: Over crackling flames, Lisa delivers a cool, subdued, clinically controlled eulogy (mean `-32.20 dBFS`, max 50 ms `-20.39 dBFS` — nearly 14 dB quieter mean than the preceding Witch clash): `......こんなに 老いていたのね......` (`#026`), `......だから ララの光が必要だった......` (`#027`), `でも......もう終わり / これで魔女は消えた` (`#028`–`#029`).
- **`02:30.5`–`02:37.1` (Cues #030–#032, `WAV` `wav01`)**: Rowan's voice emerges heavily muffled, dry, and hollow (low-pass/cavern reverb, mean `-36.53 dBFS`): fractured single morae `……な……` (`#030`), `……きこ……え……る……` (`#031`), `だれ……だ……` (`#032`), interleaved with Lara's uncaptioned startled gasps (`02:31`–`02:32.8`).
- **`02:38.3`–`02:44.0` (Cue #033, `WAV` `wav01`, `SUBTITLE_DIVERGENCE_SUSPECTED`)**: Jarring acoustic smash-cut to dry street ambience. Luka speaks hurried Kansai into his phone: `そう！橋の前おって...` (Kansai `おる` gerund `おって`), followed by **uncaptioned startle interjection `あ！`** (`02:40.4`) and Mari's uncaptioned heavy running/panting breaths (`02:41`–`02:44`).

### Block 2 (`02:45`–`04:31`): Opening Theme & Episode Title Card (`CAV`/`FRM`)

- OP plays `02:45`–`04:15` (`still08_op_sound_03m44s.png` verifies `音響監督 山田 陽`, `音響効果 鋤柄 務`). Silent/atmospheric transition through episode title card `第10話 刃を持ったプリンセス` (`~04:20`–`04:30`).

### Block 3 (`04:31`–`06:04`, Cues #034–#057): Blind Awakening, Three Days Later Phone Search & Royal Edict (`CAV`/`TXT`)

- **`04:31.9`–`04:46.2` (Cues #034–#040, `CAV`/`TXT`)**: Rowan awakens blind in cavernous reverb (`何 も……` `#034`, Lara's captioned gasp `はっ` `#035` + uncaptioned second breath catch, `何も……見えない……` `#036`, `どこ だ……` `#037`, hoarse searching `ララ…… / ララ……！` `#038`–`#039`). Lara inhales sharply and cries reverently **`お父様……！！`** (`#040`, respectful honorific `お父様`).
- **`04:50`–`05:35` (Cues #041–#052, `CAV`/`FRM`/`TXT`)**: Date card `三日後 9月30日`. Outdoor phone call: Mari (unfiltered close-mic) vs. Luka (telephone bandpass EQ).
  - **Cross-register contrast**: Mari speaks urgent, breathless Shiga/Kansai (`お姉さんもララも どこにもおらん……` `#041`, interrupting `あかん！行ったってララには…… / 身分も何も無い……` `#045`–`#046`, double-Kansai potential-negative `ここで生きていけへんくなったら…ララは……！` `#049`, assertive Kansai `……とにかく ララが居そうなとこ探すで！` `#052`). Luka relays institutional news about Lisa's museum job (`still01`: `琵琶湖博物館 / 潮見 リサ`) in near-standard Japanese (`こっちも……！ / お姉さんの職場も / 急に居なくなって驚いてるって…… / やっぱり ちゃんと警察に……！`, `#042`–`#044`), then drops into peer Kansai copula **`やろ`** the instant he pushes back personally (`でも安否の方が大事やろ`, `#047`).
  - `05:20.8`–`05:24.8` (Cue #050): Reverberant bright memory insert of Lara (`この地上で 本当の愛を見つけるの……`, pure feminine `の`), juxtaposed against Luka's dry phone-filtered confusion (`……何の話……？`, `#051`).
  - `05:30.5`–`05:34` (`UNCAPTIONED_DIEGETIC_SPEECH` / paralinguistic): Mari hangs up mid-run; 3–4 telephone disconnect beeps sound, followed by Luka's uncaptioned baffled sigh (`はぁ……`, `05:33`–`05:34`).
- **`05:42.9`–`06:01.2` (Cues #053–#057, `CAV`/`TXT`)**: Cavern exposition. Lisa starts with sisterly feminine particle `よ` (`お父さまは…… / 魔女の力が解けて…… / 一時的に 眠りから覚めただけ…… / まだ 光は失われたままよ……`, `#053`–`#055`), then hardens into formal-written obligation (`一刻もはやく 光を与えなければならない……`, `#056`) before landing two deliberately spaced hammer blows (`あなたの 力で……`, `#057`).

### Block 4 (`06:04`–`07:50`, Cues #058–#071): Triple `なぜ`, Otsu Home Peach Exchange, Bedroom Plea & Silent Date Montage (`WAV` `wav02` + `CAV`)

- **`06:05.2`–`06:31.2` (Cues #058–#063, `WAV` `wav02`)**:
  - Lara whispers formal-archaic **`……なぜ……`** (`#058`), **`……なぜ`** (`#059`), **`なぜ……`** (`#060`) — notably NEVER colloquial `なんで` — tightening incrementally across hollow silence (mean `-34.48 dBFS`, max 50 ms `-19.59 dBFS`), breaking into a tear-choked whisper **`......まり......`** (`06:20.1`, `#061`) followed by uncaptioned sharp inhale and throat catch (`はっ……くっ……`, `06:22`–`06:25`).
  - Lisa cuts in with clipped, cool elder-sister imperative (`〜なさい`, mean `-36.29 dBFS`, max 50 ms `-24.53 dBFS`): `人間とのことなんて…… / もう 忘れなさい……` (`#062`–`#063`).
- **`06:32.6`–`06:49.0` (Cues #064–#068, `WAV` `wav02`, `UNCAPTIONED_DIEGETIC_SPEECH`)**:
  - Warm domestic cut to Otsu household. Father (`誠`, `INF`) speaks broad, affectionate Shiga/Kansai (`まり！おいしい桃もろたで` [`もらった` -> `もろた` + `で`], `#064`; `ララちゃん お姉さんとこおるんやろ？ / 送ってあげて欲しいんやけど`, `#065`–`#066`). Mari gives a tiny uncaptioned startle breath (`あっ`, `06:32.8`), then delivers a flat, muted, drained evasion (`連絡 してみるわ`, `#067`) lacking her usual energetic Kansai prosody.
  - **Uncaptioned paternal backchannels (`06:44`–`06:49`)**: As Mari retreats, Father murmurs hesitant **`うん……うん……`** (`06:44`–`06:45.5`). Senior female household member (`江万`, `INF`) remarks quietly in Kansai `やっぱりおかしいな` (`06:46.1`, `#068`), and Father answers with a heavy, resigned agreeing **`うん……`** + exhale (`06:48`–`06:49.5`) — both paternal vocal turns are omitted from ABEMA CC.
- **`06:57.4`–`07:06.7` (Cues #069–#071, `WAV` `wav02`, `SUBTITLE_DIVERGENCE_SUSPECTED`)**:
  - Dead-quiet bedroom floor (`-59.8` to `-62.0 dBFS`). Mari whispers **`こんちゃん……`** (`06:57.4`, `#069`, mean `-38.47 dBFS`, max 50 ms `-27.50 dBFS`) — **lossless audio articulates an unmistakable aspirated voiceless velar stop `/k/` (`こんちゃん`), contradicting ABEMA CC's voiced `ゴンちゃん……`**.
  - **Deterministic Silence Architecture (`spec_b_telemetry.py`)**: A **`3.10 s`** near-total room silence (`< -52.0 dBFS`, `06:58.130`–`07:01.230`; mean `-61.55 dBFS`) precedes her fragile whisper **`……ララ……`** (`07:01.0`, `#070`), followed by a second **`3.32 s`** silence (`< -52.0 dBFS`, `07:01.560`–`07:04.880`) before her tender, rising-pleading Kansai tag question **`帰ってくるやんな......`** (`07:04.7`, `#071`, particle `やんな` seeking fragile reassurance).
- **`07:08`–`07:50` (`CAV`)**: Zero dialogue cues across date-card & workplace montage (`10月1日` `07:10`, shift board `07:13` showing red slashes on `ララ`, `10月2日` `07:29`, `10月3日` `07:49`).

### Block 5 (`07:50`–`10:40`, Cues #072–#119): Royal Audience, Revulsion, Rigmor's History & Light's Emergence (`WAV` `wav03` + `CAV`)

- **`07:51.4`–`07:54.2` (Cues #072–#073, `WAV` `wav03`)**: Attendant (`コータ`, `INF`) bursts in with urgent crisp boyish timbre — **acoustically identical to `01:16` (`#021`)**: `リサさま！ / ローワン王が！`, followed by an uncaptioned sharp gasp (`07:54`).
- **`07:56.8`–`08:22.0` (Cues #074–#080, `WAV` `wav03`)**: Rowan's reverberant royal bass-baritone opens in slow, halting paternal tenderness (mean `-33.62 dBFS`, max 50 ms `-22.43 dBFS`): `……うれ しいぞ……` (`#074`, masculine royal particle `ぞ`), `魔女の……力が解け…… / 少しずつ……お前たちの姿が…… / 見えるように なった……` (`#075`–`#077`). Across Lara's uncaptioned trembling breaths (`08:07`–`08:09`), Rowan pivots abruptly via formal adversative `……しかし……` (`#078`) into visceral revulsion (mean `-31.16 dBFS`, peak `-10.56 dBFS`): `その醜い脚を見る......のは...... / 引き裂かれるように......つらい......` (`#079`–`#080`). Lara emits uncaptioned suppressed sniffling (`08:20`–`08:22`).
- **`08:24.0`–`09:15.0` (Cues #081–#092, `WAV` `wav03`)**: Rowan gives a startled low grunt (`うっ`, uncaptioned, `08:24`) -> `これ......は......` (`#081`), Lara gasps -> `たの......みがある......` (`#082`) -> softly remorseful `すまない…… / ララ……` (`#083`–`#084`). When Lara timidly attempts to speak (`わたし……`, `#085`), Rowan cuts her off with an **explosive royal bark** `もう やめろ……` (`#086`, peak `-12.57 dBFS` — note ABEMA's trailing `……` understates the harsh imperative force!), escalating into declamatory archaic monarchy rhetoric: `後悔のことばなど…… / おまえに ふさわしくない…… / プリンセスは…… / 誇り高い存在でなければならん……` (`#087`–`#090`, archaic negative `〜なければならん`), shifting blame onto humans with contemptuous plural suffix **`-ども`**: `全ては……人間どものせいだ` (`#092`). Lara lets out an uncaptioned shocked gasp (`09:14`).
- **`09:15.2`–`10:40.2` (Cues #093–#119, `CAV`/`TXT`)**: Rowan delivers the historical indictment of humanity: `我が城は…… / お前がいなくなるその前から…… / 光を失いはじめていた…… / おまえの母 リグモアが / 人間どもに殺された ために……` (`#093`–`#096`, literary possessive `我が`, first-person royal plural `我々` `#105`/`#109`, contemptuous `奴ら` `#108`, rhythmic triadic predicate `占有し 奪い 汚す……！` `#100`, emphatic repetition `我々は 忘れない / 絶対に…… / 忘れない……` `#109`–`#111`). At `10:20.6`, Rowan's voice swells into hushed awe (`おお…… / これを…… / 感じていた のだ…… / 光……！ / ララ…… / あれが おまえの…… / プリンセスの 光 なのだな……`, `#112`–`#118`), answered by Lara's bewildered whisper `……光……？` (`#119`).

### Block 6 (`10:40`–`12:30`, Cues #120–#151): Blade-Essence Doctrine, Okishima News Broadcast & Mari's Resolve (`WAV` `wav04` + `CAV`)

- **`10:42.3`–`11:42.4` (Cues #120–#135, `WAV` `wav04`)**:
  - Lara recoils in horrified feminine royal register (`あれは……光なんかじゃない…… / だれかを 傷つけようとする…… / 呪われたっ……力だわ……`, `#120`–`#122`, feminine `だわ`).
  - Rowan reframes the blade in elevated classical/literary Japanese: `あの刃は… / ただの形態でしかない…… / おまえの光が…… / 仮そめの形を持ったにすぎないのだ……` (`#123`–`#126`, `〜でしかない`, `仮そめの形`, `〜にすぎないのだ`), curt imperative `見ろ` (`#127`, Lara's uncaptioned gasp at `11:03`), `あの力こそが…おまえの光の本質だ…… / 無限の命を与えている......` (`#128`–`#131`), Lara's hushed awe `これは......` (`#132`), and classical negative auxiliary **`-ぬ`** (`人間どもには......理解し得ぬ 力...... / あの光は...... / 我々人魚にしか 見えぬものだ......`, `#133`–`#135`).
- **`11:43.7`–`11:57.7` (Cues #136–#140, `WAV` `wav04`, `FRM` `still02`, `SUBTITLE_DIVERGENCE_SUSPECTED`)**:
  - Neutral standard female TV `アナウンサー` reports over Lake Biwa news footage (`still02`: `10:45`, `沖島周辺に異常現象 湖を覆う"謎の花"`): `早朝 漁に出た住民の通報によって / 発覚したこの現象 / 沖島の周囲数百メートルにわたる水面には / "白い花"のような物体が浮かんでおり……` (`#136`–`#138`).
  - **Uncaptioned broadcast continuation (`11:55`–`11:56`)**: Under Father's overlapping Kansai puzzlement (`……何や？このニュース……`, `#139`), the TV anchor audibly continues **`地元の住民や観光——`** (cut mid-word around `11:56` by Mari's soft realization `沖島……？`, `#140`), completely absent from ABEMA CC.
- **`11:57.7`–`12:25.1` (Cues #141–#151, `WAV` `wav04` + `CAV`)**: Close-mic intimate Kansai internal monologue from Mari: soft `うん` (`#141`), `ニュースで見た あの 花…… / ララとあの日…… / あの場所にあらわれた花と…… / 一緒やねん` (`#142`–`#145`, explanatory Kansai `やねん`), firm promise `ララ…… / 会いに 行くからな……！` (`#146`–`#147`). At `12:16`, Luka concurs in Kansai (`やっぱりあの花や… / 一体……何が起きてんねん……`, `#148`–`#149`), and Mari resolves cleanly: `ララがおるなら…… / 沖島…行くだけや` (`#150`–`#151`).

### Block 7 (`12:30`–`14:18`, Cues #152–#186): Harbor Crisis Montage, Shiga Dialect Clashes, Institutional Keigo & Mari's Triple `なんで` (`WAV` `wav05` + `CAV`)

- **`12:31.4`–`12:36.8` (Cues #152–#154, `WAV` `wav05`)**: Male harbor observers (`釣り人`, `CAV`/`WAV`) speak natural Kansai: `何かおかしいで` (`#152`), `……何やこの色……？` (`#153`), gruff trailing `さあ……` (`#154`).
- **`12:37.8`–`12:54.0` (Cues #155–#161, `WAV` `wav05`)**:
  - **Mari's instant public code-switch**: Addressing an adult boat captain (`運転士`), Mari shifts immediately to polite standard-tinted `何で 出せないんですか！？` (`#155`, `〜んですか`).
  - **Rich Shiga/Kansai occupational vernacular (`運転士`)**: `ワシらも分からんねん` (`#156`, masculine/regional plural `わしら` + `わからんねん`), `漁協から連絡来ててな……` (`#157`), and hallmark Kansai/Shiga adverbial intensifier **`えろう`** ("terribly/heavily"): `とにかく 藻がえろうはってるみたいで……` (`#158`). After radio squelch: `お……` (`#159`), `……え？航行禁止？` (`#160`), Mari's quick uncaptioned `えっ` (`12:51`), and the captain's drawn-out Kansai astonishment `ええ〜〜？ほんまかい……` (`#161`).
- **`12:54.4`–`13:12.4` (Cues #162–#167, `WAV` `wav05`)**: TV news montage (`アナウンサー`, standard formal broadcast keigo `よりますと`, `確認されているという……`, plus Lake Biwa-specific invasive waterweed `また 南湖一帯で コカナダモとみられる……`, `#167` — note: despite brief ambient masking at `13:09`, ABEMA's `コカナダモ` is botanically accurate for Lake Biwa and acoustically compatible, NOT flagged as divergence).
- **`13:11.8`–`13:24.6` (Cues #168–#172, `WAV` `wav05`)**: Mari pleads in polite standard `どうしても行きたいんです！` (`#168`). Institutional male official (`市役所職員` or `オペレーター`, `GENUINELY_OPEN`) replies in crisp bureaucratic keigo (`現在の措置は 県と連携した緊急対応でして / 個別の運航にはご対応できないんです`, `#169`–`#170`, `〜でして`, `ご対応できない`). The millisecond they turn to each other, both teens snap straight back into raw peer Kansai: Mari `どっか船出てへんか……！？` (`#171`) -> Luka `乗してくれる人……探すで！` (`#172`).
- **`13:24.7`–`13:58.3` (Cues #173–#183, `WAV` `wav05`)**:
  - News cut (`滋賀県は午後 緊急の記者会見を開き / 琵琶湖の一部区域における`, `#173`–`#174`).
  - Alternating polite youth pleas (`お願いします！`, `#175` Mari, `#178` Luka) vs. rough Kansai dock refusals (`……あかんあかん 何言うてんねん / 解除されるまでは待っとき`, `#176`–`#177`, Kansai imperative `〜とき`; `誰も出せへんで こんな状況じゃ……`, `#179`, `-へん` + `で`), punctuated by uncaptioned exasperated breaths and running footsteps (`13:44`–`13:47`).
  - Over heavy helicopter rotor noise, TV `アナウンサー` delivers `#180`–`#181` (`水質悪化による視界不良や / 藻類の攪拌による拡散の懸念などから / 観光船や漁業関係者に対して……`), overlapped mid-phrase at `13:54.4` by Mari screaming over rotors `誰も乗してくれへん！` (`#182`) and Luka panting `こっちも……！` (`#183`).
- **`13:59.6`–`14:04.5` (Cues #184–#186, `CAV`/`TXT`)**: Mari repeats colloquial **`なんで…… / なんで…… / なんで……！`** — a direct vernacular structural mirror to Lara's triple formal `なぜ……` (`06:05`–`06:17`).

### Block 8 (`14:18`–`15:48`, Cues #187–#214): Luka's Breakdown, Sleeping Mermaid Breath & Rowan's Lethal Command (`WAV` `wav06`)

- **`14:19.8`–`14:44.5` (Cues #187–#197, `WAV` `wav06`)**: **Luka's emotional breakdown (signature hybrid register)**:
  - Out of digital-quiet transition (`-109.5 dBFS` local floor), Luka pairs respectful surname address **`大津さん……`** (`#187`) with colloquial Kansai vulnerability **`ララって何なん……？`** (`#188`), pauses **`2.76 s`** (`< -45.0 dBFS`, `14:23.000`–`14:25.760`), then fractures through a third iteration of the episode's triple-interrogative motif: `ララって……` (`#189`) -> `何で……` (`#190`) -> voice gulping/cracking on second `何で……` (`#191`) -> raw full-voice Kansai shout **`何でこんなことなってんねん！`** (`#192`, window mean jumps `+7.54 dB` from `-33.86` to `-26.32 dBFS`, peak `-8.74 dBFS`).
  - After a **`1.88 s`** stunned drop (`14:33.000`–`14:34.880`), his voice collapses by `-9.47 dB` mean (`-35.79 dBFS`) into exhausted resignation: `明日もう…… / おれ……` -> audible sharp strained inhale -> `警察 行く…… / だって俺らにできること…… / もう 無いやん` (`#193`–`#197`, self-defeating Kansai `やん`).
- **`14:47.1`–`14:52.5` (Cues #198–#199, `WAV` `wav06`)**: Acoustic smash-cut (`+8.65 dB` mean surge to `-27.14 dBFS`, peak `-8.07 dBFS`) to Otsu home: Mari bursts in yelling clipped Kansai familial vocative **`お父！`** (`#198`) -> `ボート持ってる知り合いおらん！？` (`#199`), followed by an uncaptioned confused reaction grunt (`ん？`, `14:51`–`14:52`).
- **`14:58.5`–`15:21.5` (Cues #200–#205, `WAV` `wav06`, `FRM` `still03`, `UNCAPTIONED_DIEGETIC_SPEECH`)**:
  - **Uncaptioned Sleeping Mermaid Vocalizations (`ラウラ`, `INF`/`GENUINELY_OPEN`)**: Inside the giant clamshell chamber (`still03_sleeping_mermaid_14m59s.png`), slow, airy, reverberant female sleep-exhalations/moans (`はぁぁ……` / `ふぅ……`) are distinctly audible across `14:58.5`–`15:02.0` (composite mean `-40.52 dBFS`, max 50 ms `-37.43 dBFS`, peak `-30.46 dBFS`) and softly again under Lisa's lines at `15:09` and `15:12` — **zero captioned cues in ABEMA CC**.
  - `15:03.5` (Cue #200): Lara whispers in fragile, childlike vulnerability `......お姉ちゃん......！` (note: Lara uses `お姉ちゃん` for BOTH Lisa in `#005` and the sleeping clamshell mermaid here).
  - `15:05.4`–`15:20.6` (Cues #201–#205): **Notable within-character shift for Lisa**: Dropping her earlier clinical detachment (`02:13`, `06:26`), Lisa speaks in a hushed, breath-laced, slightly tremulous urgent whisper (mean `-29.55 dBFS`, audible sharp inhale at `15:09.8`): `皆を眠らせた魔女の力は / 次第に弱まっている / でも......このまま目覚めても...... / 光を失ったままでは 皆すぐに消えてしまうわ…… / はやく あなたの光を......!` (feminine `わ` softening the plea).
- **`15:22.1`–`15:48.0` (Cues #206–#214, `WAV` `wav06`)**:
  - Lara's despair climbs into breath-choked, pitch-strained breaking: `でも......！` (`#206`), metallic chime, `あの力は......私の自由にはならないの......` (`#207`), audible sob-breath, `あの人と...... / 本当の愛を 手に入れられなかった...... / 私には......もう何も......!` (`#208`–`#210`).
  - Rowan's resonant bass-baritone intervenes calmly (`できることは ある`, `#211`), drawing a sharp uncaptioned gasp (`あっ`, `15:38.5`) from Lara before delivering the cold ceremonial archaic edict **`お前の刃で 刺し貫けば良い`** (`#212`, archaic evaluative `〜ばよい`) and postposing the lethal direct object after a deliberate beat: **`愛する 者を`** (`#213`). Lara answers only with a tiny stunned breathy `え……` (`#214`).

### Block 9 (`15:48`–`17:13`, Cues #215–#239): Blood-Purification Doctrine & Climax Interrogation (`CAV` + `WAV` `wav07`)

- **`15:48.1`–`16:45.5` (Cues #215–#232, `CAV`/`TXT`)**: Rowan unfolds his ideological interpretation of Lara's blade in solemn, echoing literary monologue (`お父さま……何……を……` `#217`; `鋭い刃を持つのはなぜだ…… / 獰猛に飢えた牙を / 持つのは なぜだ……` `#219`–`#221`; `叶わぬ愛に裏切られ……汚れてしまった / ゆえに / 血によって清めることを求めたのだ……` `#223`–`#225`, classical conjunction `ゆえに`; `愛する者の血を 魂を…… / 求め さまよっている……！ / 正しき光の姿に……戻るはずだ……` `#228`–`#232`, classical attributive `正しき`).
- **`16:47.0`–`17:13.0` (Cues #233–#239, `WAV` `wav07`, TWO MAJOR `SUBTITLE_DIVERGENCE_SUSPECTED`)**:
  - `16:47.0` (Cue #233): Rowan commands `……ララ 迷いを捨てろ`.
  - **`16:49.9` (Cue #234 — MAJOR LEXICAL DIVERGENCE)**: ABEMA CC reads `あの短剣が未だ……` (`短剣` = *tanken*, 3 morae). On lossless solo foreground audio (`wav07`), Rowan **unambiguously articulates `あの刃（やいば）が未だ……`** (`/jaiba/`), consistent with the episode title (`刃を持ったプリンセス`) and his own cues `#123`, `#212`, `#227`, `#231`.
  - **`16:52.0` (Cue #235 — MAJOR LEXICAL/PHONOLOGICAL DIVERGENCE)**: ABEMA CC reads `誰の魂も喰らうことなく 停まっているのは……` (`停まっている` = *tomatte iru*, 5 morae). On lossless `wav07`, Rowan **unambiguously articulates 6-mora `とどまっているのは`** (`留まっているのは`, *todomatte iru*, "lingering/remaining arrested in place").
  - `16:56.5`–`17:01.3` (Cue #236): `おまえの心がまだ……確信を持たないからだ` -> Lara's soft uncaptioned gasp/whimper (`17:01`).
  - `17:02.6`–`17:13.0` (Cues #237–#239 + Lara): Rowan erupts in an **explosive imperative bark** **`だれだ`** (`#237`, peak `-4.34 dBFS`, max 50 ms `-18.44 dBFS`; ABEMA omits exclamation mark!), triggering Lara's uncaptioned choked double gasp (`はっ……えっ……`, `17:03`–`17:05`), then delivers a slow, reverberant, pressurized build **`お前が本当に愛する者は…… / だれだ……`** (`#238`–`#239`, peak `-6.21 dBFS`). At `17:12.0`–`17:13.0`, Lara breathes a tiny, soft realization **`まり……`** (`mean -34.84 dBFS`, peak `-12.40 dBFS` — overlapping/transitioning directly into Father's cue `#240` `まり……どういうことや`, an extraordinary audio bridge that ABEMA CC collapses into Father's `#240`!).

### Block 10 (`17:13`–`18:59`, Cues #240–#264): Otsu Dinner Table Confrontation, Truth Explosion & Trophy Aftermath (`CAV` + `WAV` `wav08` + `FRM` `still04`)

- **`17:12.6`–`17:32.4` (Cues #240–#245, `CAV`/`TXT`)**: Seamless name-bridge from Lara's `まり……` into Father's grave Kansai inquiry at the dinner table: `まり……どういうことや / 学校……もう四日も休んでるって / ……まり……ちゃんと 話して / ……ララちゃんの ことやろ？ / お父さんかて ララちゃんのこと心配やで / どない してんねん？` (`#240`–`#245`, classic Kansai topic particle **`かて`** ["even Dad"], interrogative **`どないしてんねん`**).
- **`17:33.8`–`17:53.9` (Cues #246–#252, `WAV` `wav08`, `UNCAPTIONED_DIEGETIC_SPEECH`)**:
  - Mari answers flatly `……お姉さん とこに……` (`#246`).
  - **Senior Female Household Member (`江万`, `INF`) — Kyoto/Shiga Honorific Dialect Peak**: Sharp, rapid-fire maternal/elder Kansai interrogation (mean `-29.63 dBFS`, peak `-10.68 dBFS`): `まり！あんた / 私がおかしいおもてへんとおもてんの？` (`#247`, elided `おもてへん` / `おもてんの`), `じゃあ何で窓ムチャクチャなん？` (`#248`), **`お姉さんなんてどこにいはんの？`** (`#249` — hallmark Kyoto/Shiga honorific progressive **`いはん`** from `いはる`, deployed here with sharp skeptical sarcasm!), sharp audible inhale before `……前電話くれたおばさんからも / 一向に連絡こーへんやないの！` (`#250`, Kansai negative `こーへんやないの`).
  - **Uncaptioned brother interjections (`17:39` & `17:44`)**: Brother (`祥弥`, `INF`) emits two quiet puzzled/muttered interjections (`ん？` at `17:39`, `んっ` at `17:44`) omitted from ABEMA CC.
  - Mari stutters a flimsy Kansai hedge (`い…… / いそがしいんちゃう……`, `#251`–`#252`, `〜んちゃう`).
- **`17:54.1`–`18:22.4` (Cues #253–#263, `WAV` `wav08`, `SUBTITLE_DIVERGENCE_SUSPECTED`)**:
  - Father lowers into firm, quiet seriousness (`まり……それ ウソやないな？` `#253`; Mari's uncaptioned nervous sniff/choked breaths `17:57`–`17:58`; `……ボートって何や……？ / ちゃんと 教えて……まり`, `#254`–`#255`).
  - Background TV `アナウンサー` enters at `18:03.6` (`滋賀県は今夜 緊急の対応本部を設置し / 住民の安全確保と水上交通の……`, `#256`–`#257` — partially masked under Mari's overlapping `#258`).
  - Mari starts low and trembling (`……言えるわけないやん…… / 全部ウソなんやからっ……`, `#258`–`#259`, mean `-30.12 dBFS`), then **detonates** (`+6.91 dB` mean jump to `-23.21 dBFS`, max 50 ms `-15.58 dBFS`, peak `-5.65 dBFS`): `全部 ウソなんやからっ` (`#260`) -> **`おばさんはゴンちゃんやし / ゴンちゃんは窓から出て行ったし`** (`#261`–`#262` — **CC voicing divergence**: ABEMA prints `ゴンちゃん` twice; lossless audio shows slightly lenited/intervocalic velocity on rapid `#261` after `は`, followed by **unmistakable voiceless aspirated `/k/` `こんちゃん`** at utterance-initial `#262` `18:17`!) -> full-throat pitch-cracking shriek **`ララは人魚なんやからっ！`** (`#263`).
- **`18:23.0`–`18:34.5` (Cue #264, `WAV` `wav08`, TWO `UNCAPTIONED_DIEGETIC_SPEECH`)**:
  - Mari runs out with raw uncaptioned sob-gasps (`18:23`–`18:25`). After a `0.71 s` silence (`< -45.0 dBFS`), **Brother emits an uncaptioned hushed stunned `えっ……？`** (`18:25.5`–`18:26.5`), followed by a `1.82 s` room-dead silence (`< -50.0 dBFS`, `18:26.670`–`18:28.490`).
  - **Completely uncaptioned TV news report (`18:29.5`–`18:34.5`)**: At `18:29.688` (deterministically detected `+9.9 dB` jump over `-57.2 dBFS` silence), the female TV `アナウンサー` clearly speaks **`かつてない、この湖上の異変は、自然の美しさを超えて……`** — completely absent from ABEMA CC — directly under Father's stunned, near-whisper Kansai **`……今 何て言うた……？`** (`18:30.4`, `#264`, Kansai u-onbin past `言うた` [*yuuta*], total reversal from his warm baseline!).
- **`18:35`–`18:59` (`CAV`/`FRM` `still04`)**: Zero dialogue cues; silent bedroom framing over Mari's boxing trophy (`still04`: `第22回 全国U18 ジュニアボクシング大会 女子最優秀選手賞 2026(令和8)年8月23日 琵琶湖アリーナ`) until phone rings.

### Block 11 (`18:59`–`24:01`, Cues #265–#341): Midnight Phone Climax, Lisa's Intrusion, Certificate Monologue, Boat Banter & Cliffhanger (`WAV` `wav09`–`wav10` + `CAV` + `FRM` `still05`–`still07`)

- **`18:59.5`–`20:03.7` (Cues #265–#295, `WAV` `wav09`, `SUBTITLE_DIVERGENCE_SUSPECTED`)**:
  - Mari answers panting (`はぁ……`) in desperate Kansai (`ララ！ ララ！？ なあ 聞こえてる！？ / ララ！！`, `#265`–`#266`). Through narrow-band **telephone EQ**, Lara sob-breathes `まり……まり……！` (`#267`). Mari rushes in relieved Kansai (`ララ！よかった…… 今どこ！？ / 沖島おるん！？ララ！ / 私 そっち行こうと思って……`, `#268`–`#270`).
  - Lara slices across with shrill telephone-EQ prohibition `来ないでっ` (`#271`) -> Mari stunned `……え……` (`#272`) -> `絶対に 来ちゃだめ……` (`#273`). Mari snaps back in Kansai (`な……どうしてん！？`, `#274`; `何言うてんねん！ララ！`, `#277`), while Lara retains poetic/formal second-person `あなた` + feminine `の` even through choking sobs (`私…… / あなたにもう会えないって伝えたくて / 電話したの！`, `#275`–`#276`; `お願い……時間がないの…！ / でもあなたに…… / ありがとうって伝えたくて……！ / たくさん迷惑かけたけど 私……！ / まりが居たから……！`, `#278`–`#282`).
  - **Overlapping panic climax (`19:41`–`20:03.7`, mean `-25.63 dBFS`, max 50 ms `-15.82 dBFS`, peak `-5.73 dBFS`)**: Mari overlaps relentlessly in Kansai (`ちゃう…… ちゃう！どうしてん！ / 何かあったんか！？ちゃんと教えて！ / ララ！`, `#283`–`#285`; `何やねんっ / アンタもっ ゴンちゃんも……！ / 私 絶対 会いに行くからな！`, `#288`–`#290` — **#289 at `19:53` is unambiguously voiceless aspirated `/k/` `こんちゃんも` on lossless `wav09`, contradicting ABEMA's `ゴンちゃんも`**). As Mari screams `ララ！ / ララ！` (`#291`, `#293`), Lara shatters out of royal diction into raw colloquial panic **`もう会えないのっ！ / 魔女さまだってもう / 死んじゃったんだからっ！`** (`#292`, `#294`–`#295` — keeping deferential `魔女さま` while breaking into colloquial `死んじゃったんだから`!).
- **`20:03.2`–`20:25.1` (Cues #296–#297, `WAV` `wav09`, `PROSODIC_PUNCTUATION_MISMATCH`)**:
  - **Deterministic Disconnect-Tone Architecture (`spec_b_telemetry.py`)**: Immediately after `#295` cuts off (`20:03.2`), a `0.99 s` dead gap (`< -52.0 dBFS`) and disconnect click (`20:03.75`–`20:04.00`) give way to **7 consecutive 1.0-second Japanese busy-tone cycles** (`20:05.00`–`20:11.50`, alternating `-46.5 dBFS` ON / `-60.0 dBFS` OFF; mean `-49.38 dBFS`), pierced only by Mari's tiny stunned gasp at `20:06.25` (`-41.41 dBFS`, peak `-28.49 dBFS`).
  - Hard acoustic cut to cavern ambience (`20:11.75`) + Lara's startled gasp. Lisa speaks **`だれと......電話をしていたの！`** (`20:12.2`, `#296`, mean `-33.46 dBFS`, max 50 ms `-23.28 dBFS`) — **prosodic punctuation mismatch**: ABEMA's `!` suggests a shouted demand, whereas Lisa's lossless delivery is **ice-cold, quiet, calm, and chillingly measured**.
  - **7.21 s raw weeping void (`20:15.200`–`20:22.410`)**: Continuous uncaptioned hiccuping sobs from Lara (`mean -46.11 dBFS`, `peak -20.32 dBFS`) before Lisa closes with imperious refined feminine prohibition **`もう これっきりに して頂戴`** (`20:22.4`, `#297`, archaic-refined `頂戴`, mean `-28.73 dBFS`) over Lara's escalating cries.
- **`20:34`–`21:04` (Cues #298–#303, `CAV`/`FRM` `still05`/`TXT`)**: Extended uncaptioned bedroom sniffling (`20:34`–`20:41`) before Mari gazes at her framed boxing certificate (`still05`: `大津 茉里 殿`) and whispers her barest, most unguarded Shiga/Kansai confession: `ちゃうねん……ララ…… / 迷惑で……いいねん…… / 迷惑なあんたらに…… / ずっと 居て欲しかってん……！ / わたしっ / さびしがりなんやからっ` (`#298`–`#303`, Kansai past-explanatory `-かってん` [`居て欲しかってん`], `あんたら`). Followed by date card `七日後 10月4日` (`21:04`).
- **`21:11.2`–`22:29.4` (Cues #304–#341, `WAV` `wav10`, FOUR `SUBTITLE_DIVERGENCE_SUSPECTED`)**:
  - **Dawn driveway clash (`21:11`–`21:41`)**: Brother (`祥弥`, `INF`) accosts Luka in gruff Kansai (`なんやお前 は？何してんねん`, `#304`) overlapping Luka's panic stammering (`あ ちょ…いや あ…いや…`, `#305`) — **ABEMA omits Brother's audible Kansai imperative tail `お前、言うてみい！`** at `21:14`! Mari steps out sleepy (`お兄…… / とルカ……？`, `#306`–`#307`). Brother reports in vivid colloquial Kansai (`まり こいつ家ん前ウロチョロしとったぞ…… / 何してんねん おまえ……`, `#308`–`#309`, `家ん前`, `-とったぞ`).
  - **Luka's sincere apology (`21:25.1`–`21:33.9`, `#310`–`#312`, mean `-27.52 dBFS`)**: Returns to his signature hybrid (`大津さん ごめん！ / 俺……昨日……なんかダサかった…… / どうしたらいいかは まだ分からへんけど……`, respectful surname + earnest plain Kansai `分からへん`).
  - Brother grumbles **`おい！大声出すな！`** (`#313` — lossless audio sounds clipped toward `おい、声出すな！`, flagged conservatively as possible rapid elision/divergence), sighs heavily, and yields in dry Kansai (`しゃーない…… / お前も着いてくるか？`, `#314`–`#315` -> Luka startled `え……？`, `#316`).
  - **Sibling banter & boat reveal (`21:42.8`–`22:03.9`, `#317`–`#325`)**: Brother teases `学校サボったらあかんやろ` (`#317`), Mari shoots back deadpan contracted Kansai `お兄に言われたない……` (`#318`, `-たくない` -> `-たない`), Brother drawls smugly `俺はええねん / マリはサボんの へたくそやからな` (`#319`–`#320`). At the shore, Mari gasps `……ボート！` (`#321`), and Brother explains buoyantly `いるんやろ？ / 友達に借りたんや / 免許なしでも乗れるやつ / でも危ないから俺も一緒やで` (`#322`–`#325`, protective Kansai `やで`).
  - **Comedic register clash (`22:03.0`–`22:18.2`, `#326`–`#333`, mean `-27.84 dBFS`)**: Luka yelps `はー？！ / 一緒でも危ないやろ！` (`#326`–`#327`). When Brother needles `……なんや ビビってんのか` (`#328`), **Luka slips comically into stretched polite keigo fused onto Kansai syntax**: **`こんなちっちゃいボートやと / 危ない言うてるんです！`** (`#329`, Kansai `やと` + `言うてる` capped with panicked stretched `んですぅ！` toward Mari's older brother!). Brother deadpans `じゃあ来んでいい` (`#330`, Kansai negative `来んで`), Luka protests `そういう話ちゃう！` (`#331`), Brother switches instantly to warm big-brother care (`あ まりライフジャケットは着な`, `#332`), Luka shrieks `着てもあかん！` (`#333`).
  - **Four-way overlapping cliffhanger (`22:18.2`–`22:29.4`, `#334`–`#341`)**:
    - Brother grumbles `うっさいやつやなー…… / あかんあかん言うて` (`#334`–`#335`).
    - **`ウミヘビ` (`22:19.9`–`22:22.1`, `#336`)**: Deep, aquatic-reverberant gravelly bass-baritone slices across the banter: **`待ちくたびれたぞ……`** (`ぞ`, window mean `-26.50 dBFS`, peak `-6.40 dBFS`).
    - **Overlapping uncaptioned tail (`22:20.8`–`22:22.2`, `#337`)**: Oblivious, Brother mutters `何が悪いねん` plus an audible uncaptioned Kansai dismissive tail (`ほんでええやろが` / `来んでええやろが`, partially masked by sea-snake reverb & splash) just as a huge splash triggers startled male shout `おおっ！！` (`#338`).
    - **`22:24.2` (Cue #339)**: **Radical within-character tonal whiplash**: Amid chaos, Mari speaks a single utterly calm, flat, dry, unhurried word **`行く`** (`mean -29.02 dBFS`, max 50 ms `-23.08 dBFS`) as she steps straight onto the sea-snake!
    - **`22:25.1`–`22:29.4` (Cues #340–#341)**: ABEMA's single `は？` (`#340`) compresses a **staggered two-speaker comic double-take** (`あ……えっ？` / `えっ？` + sharp gasp `はっ！`), erupting into a **synchronized dual-layered male scream** (Brother + Luka together) **`マリーー！！`** (`#341`, ABEMA `まり！！`, mean jumps `+5.50 dB` to `-23.52 dBFS`, max 50 ms `-15.98 dBFS`, peak `-7.92 dBFS`), smashing cleanly into ED (`22:30`–`24:01`, `still06`, `still07`).

### Deterministic Composite-Mix Dynamic Contrast Summary (`spec_b_telemetry.py`, `WAV`)

*(Composite-mix caveat: all values include concurrent BGM/SFX/reverb and are NOT isolated vocal stems.)*

| Passage & Calibrated MKV Window | Mean RMS (dBFS) | Max 50 ms RMS (dBFS) | Sample Peak (dBFS) | Key Vocal / Dramatic Function |
| :--- | :---: | :---: | :---: | :--- |
| `wav01` Witch roar/groan (`01:18.0`–`01:25.0`, uncap) | `-17.53` | `-7.38` | `-0.48` | Episode peak intensity (monstrous vocals + wall impact SFX) |
| `wav01` Lisa eulogy (`02:12.8`–`02:26.5`, #026–#029) | `-32.20` | `-20.39` | `-13.25` | `-14.7 dB` mean drop into clinical detachment |
| `wav02` Bedroom silence gap (`06:58.5`–`07:01.0`) | `-61.55` | `-56.40` | `-49.52` | `3.10 s` / `3.32 s` dead-air pauses framing Mari's fragility |
| `wav06` Luka shout (`14:31.0`–`14:35.5`, #192) vs. collapse (`14:35.5`–`14:44.5`) | `-26.32` vs. `-35.79` | `-18.39` vs. `-24.95` | `-8.74` vs. `-15.32` | `-9.47 dB` immediate collapse into defeated `警察行く` |
| `wav06` Sleeping mermaid breaths (`14:58.5`–`15:02.0`, uncap) | `-40.52` | `-37.43` | `-30.46` | Quiet airy exhalations grounding `ラウラ` credit |
| `wav07` Rowan bark `誰だ！` (`17:01.5`–`17:03.8`) vs. Lara `まり……` (`17:11.5`–`17:13.0`) | `-28.78` vs. `-34.84` | `-18.44` vs. `-25.28` | `-4.34` vs. `-12.40` | `-6.06 dB` mean / `-8.06 dB` peak drop to whispered realization |
| `wav08` Mari scream (`18:13.0`–`18:22.5`, #260–#263) vs. stunned silence (`18:24.5`–`18:29.0`) | `-23.21` vs. `-40.54` | `-15.58` vs. `-22.89` | `-5.65` vs. `-12.10` | `-17.33 dB` shock drop after `ララは人魚なんやからっ！` |
| `wav09` Phone climax (`19:52.0`–`20:03.2`) vs. busy-tone void (`20:03.5`–`20:11.0`) | `-25.63` vs. `-49.38` | `-15.82` vs. `-36.27` | `-5.73` vs. `-28.49` | `-23.75 dB` acoustic cliff into 7-cycle busy-tone isolation |
| `wav09` Lisa `誰と…` (`20:11.5`–`20:16.0`) vs. Lara 7.21 s sobs (`20:16.0`–`20:21.5`) | `-33.46` vs. `-46.11` | `-23.28` vs. `-31.35` | `-12.80` vs. `-20.32` | Quiet icy interrogation (not shouted) over raw weeping |
| `wav10` Mari flat `行く` (`22:23.5`–`22:25.0`) vs. dual scream `マリーー！！` (`22:27.5`–`22:29.8`) | `-29.02` vs. `-23.52` | `-23.08` vs. `-15.98` | `-12.16` vs. `-7.92` | `+5.50 dB` comedic-cliffhanger detonation |

---

## 3. Character-by-Character Linguistic & Vocal Profiles (All 17 ED-Credited Roles)

1. **`ララ` (菱川花菜) — Directly Grounded (`CAV`/`WAV`/`TXT`)**
   - **Register & Lexical Markers**: Refined, non-regional feminine royal standard (`わたし`/`私`, `あなた`, sentence-final `の` `#050`/`#207`/`#276`/`#292`, `だわ` `#122`, formal interrogative `なぜ` `#058`–`#060`). Zero Kansai features even after living with Mari.
   - **Address Forms**: `お姉ちゃん` (to both Lisa `#005` and the clamshell mermaid `#200`), `お父様`/`お父さま` (`#040`, `#217`), `魔女さま` (`#013`, `#024`, `#294` — dropped once to bare `魔女っ！` in `#022`), bare intimate `まり` (`#061`, `#267`, `#282`, `17:12`).
   - **Vocal Baseline & Shifts**: High, pure, airy, tremulous soprano baseline (`00:05`, `05:20`). In E10 she exhibits severe **breath-architecture destabilization** (hyperventilating breaths `00:39`, suppressed sniffling `08:20`, choked double-gasp `17:03`, 7.21 s raw hiccuping weeping `20:15`–`20:22`) and a striking **register crack** at the phone climax (`19:59`–`20:03`, `#294`–`#295`), breaking from courtly diction into colloquial panic `死んじゃったんだからっ！` while still clinging to honorific `魔女さま`.

2. **`茉里` / `大津 茉里` (川石奈奈) — Directly Grounded (`FRM` `still05`/`CAV`/`WAV`/`TXT`)**
   - **Register & Lexical Markers**: Anchored core **Shiga/Kansai vernacular**: `おらん` (`#041`, `#199`), `あかん` (`#045`), `生きていけへんくなったら` (`#049`), `探すで` (`#052`), `帰ってくるやんな` (`#071`), `一緒やねん` (`#145`), `行くだけや` (`#151`), `出てへんか` (`#171`), `乗してくれへん` (`#182`), `いそがしいんちゃう` (`#252`), `言えるわけないやん` (`#258`), `なんやから` (`#263`, `#303`), `どうしてん` (`#274`, `#283`), `何言うてんねん` (`#277`), `ちゃう` (`#283`, `#298`), `居て欲しかってん` (`#301`), `言われたない` (`#318`). **Public code-switching**: shifts effortlessly to polite standard-tinted `〜んですか` / `〜んです` / `お願いします` (`#155`, `#168`, `#175`) with adult harbor authorities.
   - **Address Forms**: `ララ`, `こんちゃん` (CC `ゴンちゃん` `#069`, `#261`–`#262`, `#289`), `お姉さん` (`#041`, `#043`, `#246`, referring to Lisa), `お父` (`#198`), `お兄` (`#306`, `#318`), `ルカ` (`#307`), angry/vulnerable `アンタ` / `あんたら` (`#289`, `#300`).
   - **Vocal Baseline & Shifts**: Direct, energetic, clear adolescent alto/mezzo baseline (`04:53`, `12:11`). E10 drives her across four extreme poles: (a) **drained flat evasion** (`06:41` `連絡 してみるわ`, `17:33` `お姉さんとこに`), (b) **fragile bedroom whisper** (`06:57`–`07:06`, `20:41`–`20:59`), (c) **full-throat pitch-cracking shriek** (`18:13`–`18:22` `ララは人魚なんやからっ！`, peak `-5.65 dBFS`), and (d) **deadpan zero-affect resolve** (`22:24` flat single-word `行く`).

3. **`グレイス` (深見梨加) — Witch (`魔女`/`魔女さま`), Attributed `INF`/`GENUINELY_OPEN` (`FRM` `still06`/`WAV` `wav01`)**
   - **Utterances in E10**: Only two captioned proper names — `ララ......！！` (`01:29.4`, `#023`) and `ローー……ワン……！！` (`01:54.5`, `#025`) — plus uncaptioned guttural roars/groans (`01:18`–`01:25`) and combat grunts (`01:31`–`01:50`).
   - **Vocal Shift**: Dramatic acoustic collapse from booming, heavily processed/reverberant monstrous roar (`#023`) into a **frail, aged, cracked, hoarse female death-rasp** (`#025`), acoustically motivating Lisa's immediately subsequent remark `こんなに 老いていたのね` (`#026`).

4. **`ルカ` (村瀬 歩) — Directly Grounded (`CAV`/`WAV`/`TXT`)**
   - **Register & Lexical Markers**: **Adaptive Kansai–Standard Hybrid**. Uses `俺`/`おれ`, `俺ら`, Kansai `おって` (`#033`), `やろ` (`#047`, `#327`), `起きてんねん` (`#149`), `探すで` (`#172`), `何なん` (`#188`), `なってんねん` (`#192`), `無いやん` (`#197`), `分からへん` (`#312`), `ちゃう` (`#331`), `あかん` (`#333`). Switches to near-standard when reporting workplace/police matters (`#043`–`#044`), polite `お願いします` (`#178`), and produces a standout **comic keigo-Kansai hybrid** when rattled by Mari's older brother: `こんなちっちゃいボートやと 危ない言うてるんです！` (`#329`).
   - **Address Forms**: Consistently respectful **`大津さん`** (`#187`, `#310`) even during raw breakdown and apology — never first-name `まり` until the dual cliffhanger scream (`#341`, where Brother leads `まり！！` and Luka screams layered alongside him). Calls Lara bare `ララ` and Lisa `お姉さん`.
   - **Vocal Baseline & Shifts**: Quick, slightly anxious tenor baseline (`02:38`, `04:56`). E10 spans anxious phone pragmatism -> sob-cracking peak shout (`14:31`, `#192`, peak `-8.74 dBFS`) -> deflated quiet defeat (`14:38` `警察 行く……`) -> earnest steady apology (`21:25`) -> high-strung comedic panic (`22:03`–`22:29`).

5. **`リサ` / `潮見 リサ` (津田美波) — Directly Grounded (`FRM` `still01`/`CAV`/`WAV`/`TXT`)**
   - **Register & Lexical Markers**: Poised, elevated standard feminine (`あなた`/`貴女`, `私たち`, particles `よ` `#008`/`#055`, `の` `#008`/`#296`, `わ` `#204`, `のね` `#026`), alternating with authoritative elder-sister/courtly commands: `よく聞いて` (`#012`), `与えなければならない` (`#056`), `もう 忘れなさい` (`#063`), and archaic-refined feminine prohibition **`もう これっきりに して頂戴`** (`#297`). Zero dialectal markers despite working at Lake Biwa Museum (`still01`).
   - **Vocal Baseline & Shifts**: Cool, even, composed mezzo baseline (`00:24`, `02:13`, `06:26`). Two decisive shifts: (a) **breath-laced, slightly tremulous urgent whisper** at the clamshell (`15:05`–`15:20`, `#201`–`#205`), revealing genuine underlying panic beneath her royal composure; and (b) **ice-cold low-intensity surveillance** (`20:12`, `#296` `だれと......電話をしていたの！` — delivered calmly/quietly despite ABEMA's `!`, escalating only in icy finality on `#297`).

6. **`コータ` (山本和臣) — Palace Attendant, Attributed `INF`/`GENUINELY_OPEN` (`FRM` `still06`/`WAV` `wav01`, `wav03`)**
   - **Utterances**: `この音……！` (`01:16`, `#021`, CC adds `は`) and `リサさま！ / ローワン王が！` (`07:51`–`07:54`, `#072`–`#073`).
   - **Register & Vocal Baseline**: Deferential court attendant (`リサさま`, `ローワン王`). Crisp, agile, urgent boyish voice; exact timbre match across `wav01` and `wav03` anchors both appearances to a single speaker.

7. **`ローワン` (てらそままさき) — Directly Grounded (`CAV`/`WAV`/`TXT`)**
   - **Register & Lexical Markers**: Full **archaic literary royal register** — the polar linguistic opposite of Otsu-family Shiga/Kansai. Pronouns `我が` (`#093`), `我々` (`#105`, `#109`), downward `お前`/`おまえ`, contemptuous `人間ども` (`#092`, `#096`, `#098`, `#104`, `#133`) & `奴ら` (`#108`). Archaic grammar: masculine sovereign `ぞ` (`#074`), `〜なければならん` (`#090`), `〜にすぎないのだ` (`#126`), classical negative `-ぬ` (`理解し得ぬ` `#133`, `見えぬ` `#135`, `叶わぬ` `#223`), classical conjunction `ゆえに` (`#224`), classical adjective `正しき` (`#232`), `〜ば良い` (`#212`), curt bare imperatives (`見ろ` `#127`, `もう やめろ` `#086`, `迷いを捨てろ` `#233`).
   - **Vocal Baseline & Shifts**: Heavy, deep, reverberant bass-baritone. Progresses through four distinct physical-emotional stages: (a) muffled, disembodied broken whisper (`02:30`–`02:37`), (b) hoarse blind groping (`04:31`–`04:43`), (c) tender paternal warmth (`07:57` `うれしいぞ`) curdling instantaneously into horrified disgust (`08:12` `醜い脚`) and explosive royal wrath (`08:54` `もう やめろ`), and (d) solemn, hypnotic doctrinal declamation (`10:51`–`16:56`) snapping into percussive interrogative barks (`17:02` `だれだ`, peak `-4.34 dBFS`).

8. **`ラウラ` (庄司宇芽香) — Sleeping Clamshell Mermaid, Attributed `INF`/`GENUINELY_OPEN` (`FRM` `still03`, `still06`/`WAV` `wav06`)**
   - **Vocal Presence in E10**: Zero captioned lines. Sole acoustic presence consists of slow, airy, reverberant female sleep-exhalations/sighs (`はぁぁ……` / `ふぅ……`) clearly audible at `14:58.5`–`15:02.0` (`mean -40.52 dBFS`, `peak -30.46 dBFS`) and softly under Lisa at `15:09` and `15:12`, immediately before Lara whispers `お姉ちゃん……！` (`#200`).

9. **`祥弥` (大野智敬) — Mari's Older Brother (`お兄`), Attributed `INF`/`GENUINELY_OPEN` (`FRM` `still06`/`WAV` `wav08`, `wav10`)**
   - **Register & Lexical Markers**: Rough, unpretentious young-male Shiga/Kansai (`俺`, `お前`, `なんやお前`, `何してんねん`, uncaptioned `言うてみい`, `家ん前ウロチョロしとったぞ`, `しゃーない`, `あかんやろ`, `ええねん`, `サボんのへたくそやからな`, `借りたんや`, `一緒やで`, `ビビってんのか`, `来んでいい`, `着な`, `うっさいやつやなー`, `何が悪いねん`).
   - **Vocal Baseline & Shifts**: Dry, gruff, teasing baritone-tenor baseline (`21:11`, `21:42`). Shifts cleanly between startled genuine vulnerability (uncaptioned hushed `えっ……？` at `18:25` after Mari's confession), gruff protective warmth (`21:56`–`22:03` lending the boat; `22:14` `ライフジャケットは着な`), dry deadpan dismissal of Luka (`22:10` `じゃあ来んでいい`), and panicked unison screaming (`22:28` `マリーー！！`).

10. **`誠` (真殿光昭) — Mari's Father (`お父` / `お父さん`), Attributed `INF`/`GENUINELY_OPEN` (`FRM` `still06`/`WAV` `wav02`, `wav04`, `wav08`)**
    - **Register & Lexical Markers**: Warm, grounded adult Shiga/Kansai (`もろたで` `#064`, `おるんやろ？` `#065`, `欲しいんやけど` `#066`, `何や？` `#139`/`#254`, `どういうことや` `#240`, `ことやろ？` `#243`, **`お父さんかて`** `#244`, `心配やで` `#244`, `どないしてんねん？` `#245`, `ウソやないな？` `#253`, Kansai u-onbin past **`言うた`** `#264`). Calls Lara affectionate `ララちゃん`.
    - **Vocal Baseline & Shifts**: Genial, open, resonant mid-baritone baseline (`06:32`–`06:40`). Undergoes a stark 3-step descent: puzzled/weary uncaptioned sighs (`06:44`–`06:49`) -> firm, quiet, low-pitched paternal gravity (`17:12`–`18:03`) -> **stunned, breathless near-whisper** (`18:30` `……今 何て言うた……？`), signaling sudden cognitive shock.

11. **`江万` (住友七絵) — Senior Female Otsu Household Member, Attributed `INF`/`GENUINELY_OPEN` (`FRM` `still06`/`WAV` `wav02`, `wav08`)**
    - **Register & Lexical Markers**: Sharpest **Kyoto/Shiga traditional Kansai** in E10: `やっぱりおかしいな` (`#068`), `あんた`, elided `おもてへんとおもてんの？` (`#247`), `ムチャクチャなん？` (`#248`), **Kyoto/Shiga honorific progressive `どこにいはんの？`** (`#249`), emphatic negative `一向に連絡こーへんやないの！` (`#250`).
    - **Vocal Baseline & Shifts**: Quietly perceptive low-voiced observation (`06:46`) -> brisk, cutting, rapid-fire prosecutorial delivery (`17:36`–`17:49`) with a sharp audible intake before `#250`. (Kinship label — mother vs. grandmother — is never spoken in E10; kept `GENUINELY_OPEN`.)

12. **`ウミヘビ` (勝 杏里) — Sea-Snake (`こんちゃん` / CC `ゴンちゃん`), Directly Grounded (`CAV`/`WAV` `wav10`)**
    - **Utterance**: Single line `待ちくたびれたぞ……` (`22:19.9`, `#336`, archaic/rough masculine particle `ぞ`).
    - **Vocal Quality**: Deep, resonant, gravelly bass-baritone wrapped in aquatic reverb, cutting right across Brother's oblivious muttering without raising volume into a shout.

13. **`アナウンサー` (上田佳耶) — TV News Anchor, Directly Grounded (`CAV`/`WAV` `wav04`, `wav05`, `wav08`)**
    - **Register & Vocal Baseline**: Immaculate **standard Tokyo broadcast Japanese & keigo** (`よりますと`, `確認されているという`, `緊急の記者会見を開き`, `拡散の懸念などから`), crisp, even, emotionless female diction serving as an institutional foil against both Otsu-family Kansai and mermaid-palace archaism. Emits **two completely uncaptioned audible broadcast fragments** (`11:55`–`11:56` and `18:29.5`–`18:34.5`).

14. **`運転士` (野瀬育二) — Harbor Boat Captain, Directly Grounded (`CAV`/`WAV` `wav05`)**
    - **Register & Vocal Baseline**: Earthy, weathered male **Shiga/Kansai occupational vernacular** (`ワシらも分からんねん`, `漁協から連絡来ててな`, **`藻がえろうはってるみたいで`**, `ほんまかい……`, `#156`–`#161`). Shifts from gruff matter-of-fact explanation to genuine drawn-out shock upon hearing the radio ban.

15. **`市役所職員` (新田京助) & 16. `オペレーター` (土井正昭) — Institutional Voices (`CAV`/`WAV` `wav05`, exact cue split `GENUINELY_OPEN`)**
    - **Register & Vocal Baseline**: Polite, smooth, impersonal male bureaucratic keigo (`現在の措置は 県と連携した緊急対応でして / 個別の運航にはご対応できないんです`, `#169`–`#170`), contrasting acutely with Mari's desperate breathiness and Luka's subsequent Kansai switch. One of these two credits voices `#169`–`#170` (likely `市役所職員` or telephone `オペレーター`), while the other maps to background dispatch/harbor-office voice (`GENUINELY_OPEN`).

17. **`釣り人` (長谷川 禄) — Harbor Fishermen / Anglers (`CAV`/`WAV` `wav05`)**
    - **Register & Vocal Baseline**: Casual male Kansai observers (`何かおかしいで`, `何やこの色……？`, `さあ……`, `#152`–`#154`) and gruff dockside refusers (`あかんあかん 何言うてんねん / 解除されるまでは待っとき`, `誰も出せへんで こんな状況じゃ……`, `#176`–`#179`), grounding Lake Biwa's local working-class soundscape.

---

## 4. Pragmatic Force vs. Literal Wording, Cross-Interlocutor Shifts & Competing Interpretations

### 4.1 Tri-System Linguistic Architecture of Episode 10

Episode 10 organizes its entire moral and dramatic conflict through three sharply segregated Japanese speech systems (`TXT`/`WAV`):

1. **Shiga/Kansai Vernacular (Human Intimacy, Domestic Care & Regional Reality)**: Carried by Mari, Father, Brother, `江万`, Luka, `運転士`, and `釣り人`. Marked by Lake Biwa/Kansai lexemes (`えろう`, `かて`, `どない`, `もろた`, `わしら`, `ほんまかい`), Kyoto/Shiga honorific `いはん` (`#249`), Kansai negations (`おらん`, `〜へん`, `来んでいい`, `言われたない`), explanatory `やねん`/`〜かってん`, and tag particles (`やろ`, `やんな`, `やで`).
2. **Archaic / Literary Royal Standard (Mermaid Hierarchy, Grievance & Fatalism)**: Carried by Rowan (`我が`, `我々`, `人間ども`, `奴ら`, `ぞ`, `〜なければならん`, `理解し得ぬ`, `見えぬ`, `叶わぬ`, `ゆえに`, `正しき`, `刺し貫けば良い`), Lisa (`貴女`/`あなた`, `与えなければならない`, `忘れなさい`, `して頂戴`), and Lara (`なぜ`, `だわ`, `の`, `お父様`, `魔女さま`).
3. **Standard Institutional Broadcast & Bureaucratic Keigo (State Containment & Distance)**: Carried by `アナウンサー` (`11:43`–`18:34`), `市役所職員`/`オペレーター` (`13:13`–`13:20`), and momentarily adopted by Mari (`#155`, `#168`, `#175`) and Luka (`#043`–`#044`, `#178`, comical slip `#329`) whenever negotiating institutional or elder-male boundaries.

### 4.2 Address-Form & Interpersonal Distance Matrix (`TXT`/`WAV`)

| Target | Speaker & Address Form(s) | Pragmatic Signal |
| :--- | :--- | :--- |
| **Witch (`グレイス`)** | Lara: `魔女さま` (`#013`, `#024`, `#294`) -> bare `魔女っ！` (`#022`) vs. Lisa: bare `魔女` (`#012`, `#016`, `#029`, `#201`) | Lara maintains internalized deference/trauma even after death (`#294`), breaking only in raw split-second terror (`#022`); Lisa treats her purely as an enemy/object. |
| **Mari (`大津 茉里`)** | Lara: bare `まり` (`#061`, `#267`, `#282`, `17:12`) vs. Luka: **`大津さん`** (`#187`, `#310`) -> dual `まり！！` (`#341`) vs. Family: bare `まり` / `あんた` | Luka's stubborn retention of surname `大津さん` right inside his tearful Kansai breakdown (`#187`–`#192`) encodes respectful distance/boundaries that dissolve only in the final cliffhanger crisis. |
| **Lisa (`潮見 リサ`)** | Lara: `お姉ちゃん` (`#005`) vs. Attendant (`コータ`): `リサさま` (`#072`) vs. Mari/Luka/Family: `お姉さん` (`#041`, `#043`, `#065`, `#246`, `#249`) | Three-tier naming splits Lisa's identity cleanly across mermaid kinship, court hierarchy, and her museum-worker human cover (`still01`). |
| **Rowan** | Lara: `お父様`/`お父さま` (`#040`, `#217`); Lisa: `お父さま` (`#053`); Attendant: `ローワン王` (`#073`); Witch: bare `ローー……ワン` (`#025`) | The Witch's dying invocation of his bare given name strips away royal title and implies deep pre-curse personal history (`INT`). |
| **Sea-Snake (`ウミヘビ`)** | Mari: audible **`こんちゃん`** (ABEMA `ゴンちゃん`, `#069`, `#261`–`#262`, `#289`); `江万`: `前電話くれたおばさん` (`#250`) | Mari's diminutive `-ちゃん` contrasts comically/uncannily with the sea-snake's deep reverberant bass-baritone `待ちくたびれたぞ……` (`#336`). |

### 4.3 Pragmatic Force vs. Literal Wording — Six Case Studies (`WAV`/`INT`)

1. **Lisa's `だれと......電話をしていたの！` (`20:12.2`, `#296`)**: Literally a simple past-progressive inquiry (`Who were you on the phone with?`), rendered by ABEMA with an exclamation mark. Performed in a **hushed, ice-cold, flatly controlled mezzo** (`mean -33.46 dBFS`), its pragmatic force is NOT curiosity or hot anger, but **surveillance assertion and quiet total control**, culminating in the polite-surface/iron-core command `もう これっきりに して頂戴` (`#297`).
2. **Rowan's `すまない…… ララ……` (`08:42.3`, `#083`–`#084`) & `もう やめろ……` (`08:54.7`, `#086`)**: Literally an apology followed by comforting her not to regret (`後悔のことばなど……おまえに ふさわしくない`). Vocally, the explosive harsh bark on `もう やめろ` silences Lara's first syllable (`わたし……`, `#085`), functioning pragmatically as **coercive narrative foreclosure** — denying Lara the right to express human attachment or personal guilt so his anti-human narrative remains intact (`INT`).
3. **Mari's `連絡 してみるわ` (`06:41.3`, `#067`)**: Literally a casual cooperative promise ("I'll try contacting her"). Delivered with flattened, drained intonation devoid of her baseline Kansai lift, it immediately triggers Father's uncaptioned puzzled `うん……うん……` and `江万`'s `やっぱりおかしいな` (`#068`) — its pragmatic force is transparent **exhausted deflection**.
4. **Lara's `たくさん迷惑かけたけど…… ありがとうって伝えたくて` (`19:34.5`–`19:40.9`, `#280`–`#282`)**: Literally a polite gratitude/apology farewell. Performed over frantic gasping sobs right after `来ないでっ / 絶対に 来ちゃだめ`, its pragmatic force is a **protective severance lie** (keeping Mari away from Rowan's blade doctrine) colliding against genuine love — which Mari decodes and rejects verbatim at `20:41`–`20:59` (`迷惑で……いいねん…… / 迷惑なあんたらに…… / ずっと 居て欲しかってん……！`).
5. **Brother's `学校サボったらあかんやろ` (`21:42.8`, `#317`) & `ライフジャケットは着な` (`22:14.0`, `#332`)**: Surface scolding and offhand teasing (`サボんのへたくそやからな`). Pragmatically, paired with borrowing a license-free boat and insisting `危ないから俺も一緒やで` (`#325`), his gruff Kansai banter functions as **embarrassed, action-first protective solidarity** without ever forcing Mari to re-explain her mermaid secret.
6. **Mari's `行く` (`22:24.2`, `#339`)**: Literally a bare 2-mora verb ("I'm going"). Spoken in an ultra-flat, unhurried, zero-tremor cadence (`mean -29.02 dBFS`) amid splashing chaos and sea-snake reverb, its pragmatic force is **absolute emotional clarity and comic deadpan fearlessness**, weaponizing understatement to detonate Brother and Luka's staggered double-take and dual scream (`#340`–`#341`).

### 4.4 Within-Character Vocal Shifts & Competing Interpretations (`WAV`/`INT`)

| Character & Moment | Shift Against Within-Character Baseline | Primary Interpretation (`INT`) | Competing / Alternative Explanation (`INT`) |
| :--- | :--- | :--- | :--- |
| **Witch (`グレイス`)**: `01:29` (`#023`) -> `01:55` (`#025` `ローー……ワン……！！`) | Booming processed guttural roar -> frail, aged, cracking female rasp. | Magical/monstrous glamour collapses as her life ends, exposing her true aged mortality and unresolved bond to Rowan. | Purely physiological vocal-cord failure from fatal flame/blade trauma, with age revealed visually/lexically by Lisa (`#026`) rather than intended as a tender call to Rowan. |
| **Lisa**: `02:13`/`06:26` -> `15:05`–`15:20` (`#201`–`#205`) -> `20:12` (`#296`) | Clinical cool mezzo -> breath-laced, slightly tremulous urgent whisper (`15:05`) -> icy low surveillance (`20:12`). | Beneath her authoritarian shell, Lisa genuinely fears losing her sleeping family (`ラウラ` and palace kin), making her cold phone interception (`20:12`) driven by survival desperation. | Tactical vocal modulation: Lisa softens into a breathy pleading register specifically beside the sleeping `お姉ちゃん` (`#200`) to maximize emotional leverage over Lara, reverting to cold command once Lara resists. |
| **Rowan**: `07:57` (`#074`) -> `08:12` (`#079`) -> `08:54` (`#086`) | Halting warm paternal relief -> visceral revulsion (`醜い脚`) -> explosive imperative bark (`もうやめろ`). | Genuine paternal love warped by unprocessed grief over Rigmor's murder (`#095`–`#096`), making human legs an unbearable trauma trigger. | Patriarchal ideological rigidity: his affection is conditional on Lara conforming to mermaid purity, and his bark serves chiefly to assert monarchic control over his daughter's agency. |
| **Mari**: `18:13`–`18:22` (`#260`–`#263`) -> `22:24` (`#339` `行く`) | Full-throat cracking shriek (`peak -5.65 dBFS`) -> utterly flat, calm, single-word declaration (`max 50 ms -23.08 dBFS`). | Overnight grief (`20:41`–`20:59`) resolves into crystal-clear athletic/boxer focus (`still04`/`still05`); seeing `こんちゃん` removes all doubt. | Emotional exhaustion/dissociation after four days of sleepless panic and family confrontation, producing deadpan flatness that doubles structurally as comedic timing before the ED cut. |
| **Lara**: `01:26` (`#022` `魔女っ！`) & `20:01` (`#295` `死んじゃったんだからっ！`) | Deferential royal standard (`魔女さま`, `の`, `だわ`) -> dropped honorific (`#022`) and raw colloquial `〜じゃったんだから` (`#295`). | Extreme acute terror (`#022`) and hysterical grief/panic (`#295`) strip away royal court conditioning into unguarded teenage vernacular. | For `#022`, alternative speaker attribution (strained high cry from Lisa, who consistently uses bare `魔女`) remains plausible (`GENUINELY_OPEN`); for `#295`, Lara subconsciously mirrors Mari's colloquial urgency to make Mari stay away. |

---

## 5. Systematic Audible Speech vs. Untouched ABEMA Japanese CC SRT Audit

Every suspected divergence or uncaptioned audible speech/vocal event verified across `wav01`–`wav10` and `E10_seg1`–`E10_seg4` against the untouched 341-cue ABEMA Japanese CC SRT is cataloged below. **No primary ABEMA CC string is silently altered; both witnesses are presented verbatim.**

| # | Flag | Calibrated MKV Time | ABEMA Cue # | Verbatim ABEMA CC Text (`TXT`) | Lossless Audible Transcript (`WAV`/`CAV`) | Category | Analytical Impact |
| :-: | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| 1 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `01:16.2` | `#021` | `この音は......!` | `この音……！` (particle `は` absent; `wav01`) | Particle insertion in CC | Tighter urgent alarm cadence from boyish attendant (`コータ`, `INF`). |
| 2 | `UNCAPTIONED_DIEGETIC_SPEECH` | `01:18`–`01:25`, `01:31`–`01:50` | None (`#021`–`#025`) | *(omitted)* | Witch guttural roar/groan (`うぅぅ……`) + combat grunts (`wav01`, peak `-0.48 dBFS`) | Uncaptioned vocal/paralinguistic | Establishes monstrous acoustic baseline prior to frail death collapse (`#025`). |
| 3 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `02:38.3`–`02:44.0` | `#033` | `そう！橋の前おって...` | `そう！橋の前おって……あ！` (`02:40.4`) + Mari's running pants (`02:41`–`02:44`, `wav01`) | Omitted interjection & breath | Captures exact split-second visual spotting beat before OP cut. |
| 4 | `UNCAPTIONED_DIEGETIC_SPEECH` | `05:33`–`05:34` | None (`#052`–`#053`) | *(omitted)* | Luka baffled exhale/sigh (`はぁ……`) after 3–4 phone disconnect beeps (`CAV`) | Uncaptioned paralinguistic | Registers Luka's disorientation after Mari hangs up mid-run. |
| 5 | `UNCAPTIONED_DIEGETIC_SPEECH` | `06:44`–`06:45.5`, `06:48`–`06:49.5` | None (`#067`–`#068`) | *(omitted)* | Father (`誠`) hesitant `うん……うん……` (`06:44`) & heavy resigned `うん……` + sigh (`06:48`, `wav02`) | Omitted verbal backchannels | Shows Father immediately shares `江万`'s suspicion (`#068`) days before the dinner clash. |
| 6 | **`SUBTITLE_DIVERGENCE_SUSPECTED`** | **`06:57.4`** | **`#069`** | **`ゴンちゃん……`** | **`こんちゃん……`** (crisp aspirated voiceless `/k/` in dead-quiet room, `wav02`) | **Proper-name initial voicing mismatch (`/k/` vs. `/g/`)** | **Systematic 4-token divergence (#069, #261, #262, #289)**: ABEMA consistently writes voiced `ゴンちゃん`, while Mari audibly articulates voiceless `/k/` **`こんちゃん`** on all clear non-masked tokens. |
| 7 | `UNCAPTIONED_DIEGETIC_SPEECH` | `11:55`–`11:56` | None (after `#138`, under `#139`) | *(stops at `#138` `"白い花"のような物体が浮かんでおり……`)* | TV `アナウンサー` continues: **`地元の住民や観光——`** (cut mid-word by Mari `#140`, `wav04`) | Uncaptioned overlapping diegetic broadcast | Confirms news coverage continues continuously underneath Father's `#139`. |
| 8 | `UNCAPTIONED_DIEGETIC_SPEECH` | `12:51` | None (`#160`–`#161`) | *(omitted)* | Mari quick shocked gasp/interjection `えっ` (`wav05`) | Omitted brief reaction | Registers Mari's immediate shock at `航行禁止？` before captain's `#161`. |
| 9 | **`UNCAPTIONED_DIEGETIC_SPEECH`** | **`14:58.5`–`15:02.0`**, `15:09`, `15:12` | None (`#199`–`#200`, under `#202`–`#203`) | *(omitted)* | Sleeping mermaid (`ラウラ`, `INF`) slow airy reverberant sleep-exhalations (`はぁぁ……` / `ふぅ……`, `wav06`, peak `-30.46 dBFS`) | **Uncaptioned character vocalization** | **Sole audible vocal presence in E10** grounding ED credit `ラウラ (庄司宇芽香)`. |
| 10 | **`SUBTITLE_DIVERGENCE_SUSPECTED`** | **`16:49.9`–`16:52.0`** | **`#234`** | **`あの短剣が未だ……`** | **`あの刃（やいば）が未だ……`** (clear solo foreground bass-baritone, `wav07`) | **Major lexical substitution (`短剣` vs. `刃`)** | **High-impact thematic divergence**: Rowan audibly speaks **`刃（やいば）`**, unifying the climax with episode title 「刃を持ったプリンセス」 and cues `#123`/`#212`/`#227`/`#231`; ABEMA's `短剣` likely reflects an earlier script draft or caption paraphrase. |
| 11 | **`SUBTITLE_DIVERGENCE_SUSPECTED`** | **`16:52.0`–`16:56.1`** | **`#235`** | **`誰の魂も喰らうことなく 停まっているのは……`** | **`誰の魂も喰らうことなく、とどまっているのは……`** (`留まっているのは`, 6 morae `/todomatte iru/`, `wav07`) | **Major lexical/kanji-reading divergence (`停まる` vs. `留まる`)** | Semantic precision: `留まっている` ("lingering/remaining suspended in place") vs. mechanical `停まっている` ("stopped"); classic near-homograph kanji mismatch. |
| 12 | `SUBTITLE_DIVERGENCE_SUSPECTED` (speaker/cue collapse) | `17:12.0`–`17:13.0` | `#240` | `まり……どういうことや` | Lara's soft whispered realization **`まり……`** (`17:12.0`–`17:13.0`, `wav07`) bridges directly into Father's `まり……どういうことや` | Two-speaker audio bridge collapsed into single cue | ABEMA misses Lara's climactic whispered answer to Rowan's `だれだ` (`#239`), collapsing it into Father's scene-cut opening. |
| 13 | `UNCAPTIONED_DIEGETIC_SPEECH` | `17:39`, `17:44` | None (`#247`–`#250`) | *(omitted)* | Brother (`祥弥`, `INF`) quiet startled/puzzled `ん？` (`17:39`) and `んっ` (`17:44`, `wav08`) | Omitted background interjections | Tracks Brother quietly processing the broken window & missing sister clues. |
| 14 | **`SUBTITLE_DIVERGENCE_SUSPECTED`** | **`18:15.8`–`18:19.7`** | **`#261`–`#262`** | `おばさんはゴンちゃんやし` / **`ゴンちゃんは窓から出て行ったし`** | Rapid `#261` slightly lenited intervocalically; **`#262` (`18:17`) unmistakably voiceless aspirated `/k/` `こんちゃんは……`** (`wav08`) | **Proper-name initial voicing mismatch** | Second & third tokens of systematic `こんちゃん` vs. CC `ゴンちゃん` divergence. |
| 15 | `UNCAPTIONED_DIEGETIC_SPEECH` | `18:25.5`–`18:26.5` | None (`#263`–`#264`) | *(omitted)* | Brother (`祥弥`) hushed stunned **`えっ……？`** (`wav08`) after Mari's sob-gasps | Uncaptioned reaction line | Acoustic hinge inside the stunned post-confession silence (`0.71 s` before, `1.82 s` after). |
| 16 | **`UNCAPTIONED_DIEGETIC_SPEECH`** | **`18:29.5`–`18:34.5`** | None (overlapping `#264`) | *(completely omitted)* | TV `アナウンサー`: **`かつてない、この湖上の異変は、自然の美しさを超えて……`** (`wav08`, onset detected `18:29.688`) | **Uncaptioned overlapping diegetic broadcast** | Dramatic irony: the TV's reference to an unprecedented Lake Biwa anomaly runs straight underneath Father's stunned whisper `今 何て言うた……？`. |
| 17 | **`SUBTITLE_DIVERGENCE_SUSPECTED`** | **`19:52.3`–`19:54.4`** | **`#289`** | **`アンタもっ ゴンちゃんも……！`** | **`アンタもっ、こんちゃんも……！`** (clear aspirated voiceless `/k/` at `19:53`, `wav09`) | **Proper-name initial voicing mismatch** | Fourth and loudest clear token confirming Mari's voiceless `/k/` articulation (`こんちゃん`). |
| 18 | `PROSODIC_PUNCTUATION_MISMATCH` | `20:12.2`–`20:15.2` | `#296` | `だれと......電話をしていたの！` | Quiet, icy, calm interrogative (`wav09`, mean `-33.46 dBFS`), followed by `7.21 s` of uncaptioned raw hiccuping sobs by Lara (`20:15.2`–`20:22.4`) | Punctuation vs. performed prosody + uncaptioned weeping | ABEMA's `!` misrepresents icy controlled menace as a loud exclamatory shout. |
| 19 | **`SUBTITLE_DIVERGENCE_SUSPECTED`** | **`21:11.2`–`21:14.5`** | **`#304`** | `なんやお前 は？何してんねん` | Brother adds audible Kansai imperative tail: **`……何してんねんお前、言うてみい！`** (`21:14`, `wav10`) | **Omitted Kansai clause tail** | Truncates Brother's aggressive driveway interrogation overlapping Mari's `#306`. |
| 20 | `SUBTITLE_DIVERGENCE_SUSPECTED` (minor/possible elision) | `21:33.9`–`21:35.9` | `#313` | `おい！大声出すな！` | Audible clipped **`おい、声出すな！`** (or heavily elided rapid `大声`, `wav10`) | Possible lexical reduction / fast-speech elision | Flagged conservatively; rapid casual Kansai elision of `おおごえ` -> `ごえ`/`こえ` remains possible (`GENUINELY_OPEN`). |
| 21 | **`SUBTITLE_DIVERGENCE_SUSPECTED`** | **`22:20.8`–`22:22.2`** | **`#337`** | `何が悪いねん` | Brother mutters past `#337` over sea-snake `#336` with audible Kansai tail (**`ほんでええやろが`** / **`来んでええやろが`**, partially masked by splash/reverb, `wav10`) | **Omitted overlapping Kansai tail** | Amplifies Brother's comic obliviousness directly over `ウミヘビ`'s ominous entrance. |
| 22 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `22:25.1`–`22:26.6`, `22:28.0`–`22:29.4` | `#340`–`#341` | `は？` / `まり！！` | `#340`: Staggered **two-speaker double-take** (`あ……えっ？` / `えっ？` + sharp gasp `はっ！`); `#341`: **Synchronized dual-male layered scream** **`マリーー！！`** (Brother + Luka, `wav10`) | Multi-speaker overlap collapsed into solo captions | Preserves the comedic-chorus timing of both boys reacting together to Mari's deadpan `行く`. |

#### Negative-Control / Non-Divergence Verification Note (`WAV`/`TXT`)
Disciplined comparison against lossless audio confirmed ABEMA CC accuracy on several fast or noise-masked passages initially inspected with caution (NOT flagged as divergences): `#141` (`うん`, Mari's soft breathy catch), `#167` (`コカナダモ`, botanically accurate Lake Biwa invasive waterweed under harbor mix), `#180` (`藻類の攪拌による拡散の懸念などから`, acoustically plausible under helicopter rotors), `#249` (`お姉さんなんてどこにいはんの？`, preserving Kyoto/Shiga honorific progressive `いはん`), `#257` (`住民の安全確保と水上交通の……`, under Mari's overlapping speech), and `#258` (`言えるわけないやん`, standard Kansai).

---

## 6. Epistemic Tagging Legend & Open Evidentiary Questions (`GENUINELY_OPEN`)

### 6.1 Epistemic Tag Legend
- **`CAV`**: Directly perceived on continuous working audiovisual segments (`E10_seg1`–`E10_seg4`).
- **`WAV`**: Directly audited on lossless stereo 16-bit/44.1 kHz PCM clips decoded from `ep10.complete-audio.flac` and/or measured deterministically via `spec_b_telemetry.py` (subject to composite-mix caveat).
- **`TXT`**: Verbatim text/timing witness from untouched 341-cue ABEMA Japanese CC SRT.
- **`FRM`**: Directly verified from native 1080p MKV PNG stills (`still01`–`still08`).
- **`AO`**: Audio-only observation (non-visual vocalization/offscreen speech).
- **`INF`**: Structured E10-internal inference grounded in primary evidence (never VA ear-ID).
- **`INT`**: Interpretive pragmatic or dramatic reading supplied with competing explanations.
- **`GENUINELY_OPEN`**: Evidentiary ambiguity that E10 primary media alone cannot definitively close.

### 6.2 Consolidated Register of `GENUINELY_OPEN` Questions (E10-Only Blind Scope)
1. **Six ED-Credited Personal Names Unuttered in E10**: Binding `グレイス` -> Witch, `コータ` -> masked attendant (`01:16`, `07:51`), `ラウラ` -> sleeping clamshell mermaid (`14:59`), and `祥弥` / `誠` / `江万` -> Mari's brother / father / senior female household member is structurally strong within E10 (`INF`) but remains formally `GENUINELY_OPEN` without earlier-episode verbal confirmation.
2. **Kinship Status of `江万` (住友七絵)**: Neither `お母さん` nor `おばあちゃん` is uttered toward her in E10; whether she is Mari's mother or grandmother is `GENUINELY_OPEN` from E10 alone.
3. **`市役所職員` vs. `オペレーター` Cue Split (`13:13`–`13:20`, `#169`–`#170`)**: Both credits appear in the ED right column; exact speaker mapping between the formal keigo official line and offscreen harbor dispatch/radio audio is `GENUINELY_OPEN`.
4. **Cue #022 (`01:26.6` `魔女っ！`) Speaker Attribution**: Vocal timbre and following breath rhythm strongly favor Lara (dropping `-さま` in acute shock), but a strained high cry from Lisa (who always uses bare `魔女`) remains a defensible secondary reading (`GENUINELY_OPEN`).
5. **Production-Pipeline Origin of `短剣` (`#234`) / `停まっている` (`#235`) & `ゴンちゃん` (`#069`, `#261`–`#262`, `#289`)**: Lossless audio unambiguously documents `刃（やいば）`, `とどまっている`, and voiceless `/k/` `こんちゃん`, whereas ABEMA CC preserves `短剣`, `停まっている`, and `ゴンちゃん`. Whether these stem from earlier script drafts provided to the captioning house, recording-booth script revisions, or captioner transcription/orthography conventions is `GENUINELY_OPEN`.
6. **Cue #313 (`21:33.9` `おい！大声出すな！`)**: Whether Brother audibly omits `大` (`声出すな`) or rapidly elides `大声` in casual Kansai remains `GENUINELY_OPEN`.
