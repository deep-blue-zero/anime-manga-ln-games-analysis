---
artifact_id: SYL_AV_E05_SPEC_B_LANGUAGE
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# *Sayonara Lara* (`さよならララ`) — Episode 05 (`第5話 ケーキのためなら死ねます！`)
## Specialist B: Japanese Language & Vocal Performance Audit (`av-specialist-language`)

- **Episode:** E05 — `第5話 ケーキのためなら死ねます！`
- **Blind Isolation Status:** `blind_order_achieved: true` (inspected exclusively Episode 05 primary-source media, untouched ABEMA Japanese CC SRT, E05 `dialogue_index.csv`, and MKV embedded English ASS for witness-pairing diagnostics; zero prior/later episodes, longitudinal ledgers, canonical drafts, or sibling specialist reports consulted).
- **Calibrated Episode Clock:** Source MKV timeline (`00:00.00`–`24:00.032`, 23.976 fps, AAC 44.1 kHz stereo `jpn`), identical to `dialogue_index.csv` timestamps (`MM:SS`). Programmatic alignment against the untouched ABEMA JP CC SRT establishes a uniform `-0.117s` median offset (`CSV - SRT`, min `-0.122s`, max `-0.113s`), with acoustic speech onset on quiet-start cues occurring ~`0.10–0.20s` after CSV cue start (i.e., virtually aligned to ABEMA SRT start, with zero commercial/splash macro-drift). All timestamps below cite the calibrated MKV/CSV clock (`MM:SS`) alongside the Japanese cue index (`#001`–`#338`) and verbatim untouched ABEMA JP CC SRT string.
- **Primary Witnesses Inspected:**
  - Read-Only Source MKV: `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 05 (1080p) [AAA4ECFF].mkv`
  - Continuous Full-Episode AV Segments (`00:00`–`24:01`, all 4 directly auditioned end-to-end):
    - `E05_seg1_00m00s_06m10s.mp4`, `E05_seg2_06m00s_12m10s.mp4`, `E05_seg3_12m00s_18m10s.mp4`, `E05_seg4_18m00s_24m01s.mp4`
  - Untouched ABEMA JP CC SRT (`338` cues): `さよならララ.S01E05.ケーキのためなら死ねます！.WEBRip.ABEMA.ja[cc].srt`
  - Bundle Dialogue CSV (`338` rows): `SL_ep05_screenshots\dialogue_index.csv`

---

## Inspection Receipt (Direct Audiovisual, Lossless PCM, GPU Stills & Deterministic Scripts)

1. **Full-Episode Direct Audiovisual Audition (4 / 4 segments via `read_file`):**
   - `E05_seg1_00m00s_06m10s.mp4` (`00:00`–`06:10`)
   - `E05_seg2_06m00s_12m10s.mp4` (`06:00`–`12:10`)
   - `E05_seg3_12m00s_18m10s.mp4` (`12:00`–`18:10`)
   - `E05_seg4_18m00s_24m01s.mp4` (`18:00`–`24:01`)
2. **Targeted Lossless PCM WAV Spot-Checks (`-vn -acodec pcm_s16le`, 16 / 16 freshly extracted & auditioned via `read_file` inside `01_Working_Media\E05\diag\`):**
   - `specB_wav01_kitchen_airpods.wav` (`01:49.5`, 38s) — Cues `#007`–`#022` (Cue `#009` Lara swap, Cue `#016` `エアポッズプロ`, Makoto Kansai readings `ええ`/`でおたんや`)
   - `specB_wav02_car_sighs.wav` (`03:16.5`, 11s) — Cues `#039`–`#042` (Lara & Mari unison sighs)
   - `specB_wav03a_interview_20ko.wav` (`04:36.5`, 30s) — Cues `#066`–`#077` (`20個 ぐらい` -> `にじゅっこくらい`, Seta deadpan disbelief)
   - `specB_wav03b_cake_shinohara_locker.wav` (`05:40.0`, 32s) — Cues `#084`–`#097` (title-drop declaration, Cue `#097` Lara whisper swap)
   - `specB_wav04a_araimon_goumon.wav` (`06:28.0`, 58s) — Cues `#101`–`#120` (`洗い物` -> `あらいもん`, `拷問`, Cue `#120` Lara wail swap)
   - `specB_wav04b_grace_tank_shirankedo.wav` (`07:29.5`, 26s) — Cues `#122`–`#126` (Grace underwater acoustic filter, Mari `知らんけど……`)
   - `specB_wav05a_tasting_overlap.wav` (`08:06.0`, 37s) — Cues `#129`–`#145` (R&D cake tasting, rapid overlaps Cues `#140`, `#143`, `#145`)
   - `specB_wav05b_peach_tsukaukana_cream.wav` (`08:57.0`, 28s) — Cues `#150`–`#155` (Cue `#151` `使おかな` -> `使うかな`, Cues `#150`, `#153`, `#155` Lara overlaps)
   - `specB_wav05c_montage_kawamuki_otsukare.wav` (`09:25.0`, 56s) — Cues `#157`–`#169` (montage calls, Cues `#162`–`#163`, Hirata `お疲れ様〜` Cue `#167`)
   - `specB_wav06a_oven_oshimachigaetara.wav` (`12:14.0`, 35s) — Cues `#189`–`#201` (Cue `#191` Ishiyama, `#193`/`#196` swaps, `#194` `でしょ`, `#197` `押し間違えたら`, `#198` `ぜったい`)
   - `specB_wav06b_aftermath_ishiyama.wav` (`13:35.5`, 27s) — Cues `#205`–`#215` (Ishiyama subdued senpai calm, `#209` `ゆってきます`, uncaptioned sigh before `#214`)
   - `specB_wav07a_apology_staff_cluster.wav` (`15:50.5`, 53s) — Cues `#237`–`#259` (Lara full-chest apology `#245`–`#246`, `#249` elbow impact grunt, `#251` `石山`, `#256`–`#259` swap cluster & Ishiyama uncaptioned rant)
   - `specB_wav07b_payday_chuckle_yakiniku.wav` (`16:43.0`, 45s) — Cues `#260`–`#267` (`#261` Lara swap, `#266` Ema chuckle swap, yakiniku uncaptioned chatter)
   - `specB_wav08_lisa_omotteiru_zettai.wav` (`19:37.5`, 33s) — Cues `#307`–`#316` (`#308` `思ってる`, `#312` `いい？`, Lisa cold finality `絶対に`)
   - `specB_wav09_coda_nabe_relief.wav` (`23:17.0`, 26s) — Cues `#332`–`#338` (Yoshiya uncaptioned `いい加減 飽きたわ`, Lara weeping relief confession)
   - `specB_wav10_cue252_zoom.wav` (`16:28.0`, 7.5s) — Surgical isolation of Cue `#252` (`え?`) confirming off-screen Ishiyama vocal timbre over Lara's held reaction shot
3. **GPU-Decoded (`-hwaccel cuda`) 1080p Verification Stills (35 freshly extracted & visually inspected via `read_file` inside `01_Working_Media\E05\diag\`):**
   - ED credits: `specB_ed_cast_card.png` (`21:42.5`), `specB_ed_cast_card_b.png`
   - Diegetic text & cast identification: `specB_resume_0237.png`, `specB_locker_0603_ichibe.png` (`06:03.2` — `市辺響子`), `specB_staff_0903_timecards.png`, `specB_staff_0923_timecards.png`, `specB_group_photo_1830.png`
   - Lip-sync, physical blocking & speaker attribution verification (28 stills): `specB_cue009_yoshiya_lara.png`, `specB_cue042_car_sigh.png`, `specB_staff_0552_shinohara.png`, `specB_cue097_locker_whisper.png`, `specB_staff_0808_tasting.png`, `specB_staff_0834_overlap.png`, `specB_staff_0932_cue158.png`, `specB_staff_0938_cue159.png`, `specB_staff_0942_cue160.png`, `specB_staff_1013_cue167a.png`, `specB_staff_1014_cue167.png`, `specB_staff_1015_cue167b.png`, `specB_oven_1224_cue193.png`, `specB_oven_1230_cue196.png`, `specB_staff_1554_cue238.png`, `specB_staff_1624_cue249_elbow.png`, `specB_staff_1625_cue250.png`, `specB_staff_1630_1_cue252a.png`, `specB_staff_1630_cue252.png`, `specB_staff_1630_8_cue252b.png`, `specB_staff_1631_5_cue253.png`, `specB_staff_1635_cue256.png`, `specB_staff_1637_cue258.png`, `specB_staff_1639_cue259.png`, `specB_payday_1647_cue261.png`, `specB_cue266_ema_chuckle.png`, `specB_coda_2323_yoshiya.png`, `specB_coda_2325_6_post334.png`
4. **Deterministic Programmatic Audits:**
   - SRT-vs-CSV witness comparator (`338` cues, offset distribution, normalized text diff, blank `speaker`, `SIGN`, `<BLANK>`, `[EN-META]` inventory).
   - Acoustic RMS floor & cue-gap script (`measure_silences.py`) over full-episode 16 kHz mono PCM (`e05_full_mono16k.wav`).

---

## 1. Programmatic Witness Audit (Untouched ABEMA JP CC SRT vs. `dialogue_index.csv` vs. MKV EN ASS)

### 1.1 Structural & Clock Summary
| Metric | Result | Diagnostic Implication |
|---|---|---|
| Total cue count | **338** ABEMA SRT cues = **338** CSV rows | 1:1 cue indexing preserved |
| Normalized text diffs (SRT vs. CSV `text`) | **0 / 338** | CSV `text` faithfully copies untouched ABEMA JP CC SRT |
| Clock offset (`CSV - SRT`) | Start: median **`-0.1170s`** (mean `-0.1175s`, range `-0.1220s` to `-0.1130s`)<br>End: median **`-0.1170s`** (mean `-0.1168s`, range `-0.1250s` to `-0.1080s`) | Uniform `-117 ms` lead adjustment on MKV clock; zero macro commercial drift. Acoustic energy jumps ~`0.10–0.20s` after CSV start (aligning closely to SRT start). |
| Blank primary `speaker` column in CSV | **338 / 338 (100%)** | CSV contains zero verified Japanese-side speaker tags; all speaker strings reside exclusively in auto-paired `paired_speaker` derived from MKV English ASS. |
| `SIGN` mis-pairings in `paired_speaker` | **15 rows** (including 2 raw ASS vector-drawing leaks) | Automated nearest-timestamp matcher collides spoken JP dialogue with EN typeset signs. |
| `<BLANK>` `paired_speaker` rows | **15 rows** | Non-lexical sighs, cheers, backchannels, and effort vocalizations omitted in EN ASS. |
| `[EN-META]` `GON (GRACE)` leaks in `paired_speaker` | **4 rows** (`#122`, `#123`, `#226`, `#227`) | Neither `ゴン` nor `グレイス` is spoken in E05 audio; E05 ED credits credit the role strictly as `グレイス` (see §3). |
| Verified Wrong-Speaker Swaps in `paired_speaker` | **18 rows** (all acoustically verified on lossless PCM; 14+ additionally verified via 1080p lip-sync/blocking) | Automated EN-ASS pairing fails systematically on vocal overlaps, rapid reaction yelps, and uncaptioned background lines. |

### 1.2 Complete `SIGN` Mis-Pairing Table (15 Rows)
| Cue | Calibrated Clock | Verbatim ABEMA JP SRT | CSV `paired_speaker` / Leaked `paired_text` | Verified Audible Speaker |
|---|---|---|---|---|
| `#001` | `01:37` | `ララちゃん……あんた` | `SIGN` / `Lara Otsu` | **Ema** |
| `#007` | `01:50` | `あぅっ` | `SIGN` / `Strawberry Daifuku` | **Lara** |
| `#010` | `01:53` | `フンフンフンフン...` | `SIGN` / `Ocean Creatures Ocean Encyclopedia Sharks!...` | **Lara** |
| `#026` | `02:35` | `私！！働く！！` | `SIGN` / **`m 0 0 l 230 0 l 230 215 l 0 215`** (raw ASS vector clip!) | **Lara** |
| `#028` | `02:41` | `文字書くんはじめてやって……` | `SIGN` / **`m 0 0 l 230 0 l 230 215 l 0 215`** (raw ASS vector clip!) | **Mari** |
| `#066` | `04:37` | `へえ……2人で応募` | `SIGN` / `Office` | **Seta** |
| `#067` | `04:40` | `はい!` | `SIGN` / `Office` | **Lara & Mari (unison)** |
| `#094` | `06:04` | `まり……` | `SIGN` / `Lara` | **Lara** |
| `#127` | `07:54` | `おはようございます！今日は……` | `SIGN` / `Andeken` | **Lara** |
| `#147` | `08:45` | `うっ……` | `SIGN` / `Peach` | **Lara** |
| `#148` | `08:49` | `うっ……！！` | `SIGN` / `Peach` | **Lara** |
| `#216` | `14:07` | `めんどくさいこと 言いたないけどな` | `SIGN` / `Office` | **Seta** |
| `#236` | `15:21` | `今日で……最後` | `SIGN` / `Andeken` | **Lara** |
| `#289` | `18:38` | `これ ください!!` | `SIGN` / `Taiyaki` | **Lara** |
| `#290` | `18:40` | `はーい` | `SIGN` / `Taiyaki` | **Taiyaki Vendor (uncredited)** |

### 1.3 Complete `<BLANK>` `paired_speaker` Attributions (15 Rows)
- `#003` (`01:43`, `え……?`) -> **Lara**
- `#039` (`03:17`, `ハア......`) -> **Lara & Mari (unison sigh)** (`wav02`)
- `#059` (`04:18`, `ふぅん……`) -> **Lara**
- `#105` (`06:45`, `う〜〜〜`), `#106` (`06:48`, `う〜〜〜！！`), `#107` (`06:49`, `…ハァハァ`) -> **Lara** (dishwashing strain, `wav04a`)
- `#128` (`07:57`, `しっ!`) -> **Ishiyama** (shushing Lara at kitchen tasting)
- `#162` (`09:48`, `……フゥ……`) -> **Lara** (exhausted exhale, `wav05c`)
- `#163` (`09:58`, `おーーー`) -> **Kitchen Staff unison cheer** (male + female ensemble chorus, `wav05c`)
- `#191` (`12:21`, `ええ……`) -> **Ishiyama** (reluctant overlap beneath Lara `#190`, `wav06a`)
- `#284` (`18:22`, `ふうん`) -> **Mari**
- `#288` (`18:37`, `うん`) -> **Lara**
- `#324` (`20:59`, `ハァ…ハァ…ハァ…`), `#329` (`23:05`, `ハァ…ハァ…ハァ…`), `#335` (`23:29`, `……ハァ〜`) -> **Lara** (sprinting pants & weeping relief exhale, `wav09`)

### 1.4 Verified Wrong-Speaker Swaps in CSV `paired_speaker` (18 Confirmed Rows)
| # | Cue | Clock | Verbatim ABEMA JP SRT | Wrong CSV `paired_speaker` | Verified True Speaker | Verification Basis |
|---|---|---|---|---|---|---|
| 1 | `#009` | `01:51` | `うん` | `YOSHIYA` | **LARA** | `wav01` + `specB_cue009_yoshiya_lara.png` (Lara nodding/speaking while Yoshiya walks past silent) |
| 2 | `#042` | `03:24` | `ハァ......` | `MAKOTO` | **LARA & MARI (unison)** | `wav02` + `specB_cue042_car_sigh.png` (dual teenage female exhalation in backseat) |
| 3 | `#097` | `06:09` | `え……` | `MARI` | **LARA** | `wav03b` + `specB_cue097_locker_whisper.png` (Lara startled whisper to locker note) |
| 4 | `#120` | `07:20` | `うう…うあ〜` | `ISHIYAMA` | **LARA** | `wav04a` (Lara weeping/groaning overlap under Ishiyama's `洗い物` remarks) |
| 5 | `#140` | `08:32` | `えっ` | `ICHIBE` | **LARA** | `wav05a` + `specB_staff_0834_overlap.png` (Lara's distinct high bewildered interjection) |
| 6 | `#143` | `08:36` | `えっ えっ………` | `SETA` | **LARA** | `wav05a` (Lara panicking beneath Seta's cake R&D deliberation) |
| 7 | `#145` | `08:40` | `え〜〜〜` | `SETA` | **LARA** | `wav05a` (Lara's drawn-out protest) |
| 8 | `#150` | `08:57` | `... んん... ハァハァ...` | `SETA` | **LARA** | `wav05b` (Lara panting over peaches while Seta mutters `#151`) |
| 9 | `#153` | `09:13` | `あ……あああ……` | `SETA` | **LARA** | `wav05b` (Lara's strained moan overlapping Seta's tasting notes) |
| 10 | `#155` | `09:18` | `ああ…くう…う！！` | `SETA` | **LARA** | `wav05b` (Lara's comic anguish overlapping Seta) |
| 11 | `#193` | `12:24` | `え？え？？` | `LARA` | **ISHIYAMA** | `wav06a` + `specB_oven_1224_cue193.png` (male double-take overlapping Lara `#192`) |
| 12 | `#196` | `12:30` | `えっ......` | `ISHIYAMA` | **LARA** | `wav06a` + `specB_oven_1230_cue196.png` (close-up of Lara's open mouth as Ishiyama grabs her wrist) |
| 13 | `#252` | `16:30` | `え?` | `MUSA` | **ISHIYAMA** | `wav10` + `specB_staff_1630_1_cue252a.png`–`1631_5_cue253.png` (indignant off-screen male yelp reacting to Hirata `#251`, held over Lara's static reaction face) |
| 14 | `#256` | `16:34` | `はよ着替えてき` | `ISHIYAMA` | **SETA** | `wav07a` + `specB_staff_1635_cue256.png` (Seta's gruff low Kansai command to Lara) |
| 15 | `#258` | `16:37` | `はい!` | `ISHIYAMA` | **LARA** | `wav07a` + `specB_staff_1637_cue258.png` (Lara beaming with open mouth beside Seta) |
| 16 | `#259` | `16:38` | `そろそろ歓迎会 せんとね……` | `ISHIYAMA` | **SHINOHARA** | `wav07a` + `specB_staff_1639_cue259.png` (Shinohara smiling and speaking on camera) |
| 17 | `#261` | `16:47` | `え！？` | `EMA` | **LARA** | `wav07b` + `specB_payday_1647_cue261.png` (Lara front-right with sweatdrop and open mouth; Ema's mouth closed) |
| 18 | `#266` | `16:58` | `ウフフフ…` | `MARI` | **EMA** | `wav07b` + `specB_cue266_ema_chuckle.png` (mature warm chuckle immediately after Mari `#265`, Ema smiling warmly) |

> **Mechanical Root Cause of the Cues `#256`–`#259` Cascade:** In `wav07a` (`16:34`–`16:42`), Ishiyama continues a defensive background rant immediately after `#257` (`い 今は完璧なんで`) — audible as `いや、完璧ですよ！この前もな……なら見せましょうか？……` (uncaptioned in ABEMA JP CC SRT). The MKV English ASS translated Ishiyama's background rant (`"Just the other day, I made the best one ever."`) while omitting Seta (`#256`), Lara (`#258`), and Shinohara (`#259`). Automated timestamp pairing therefore stamped `ISHIYAMA` across all three foreground speakers.

*(Note: Cue `#167` at `10:13`, `お疲れ様〜`, is **confirmed correct** as `HIRATA` via `wav05c` timbre + `specB_staff_1015_cue167b.png` showing Hirata and Ichibe leaving through the hallway doorway.)*

---

## 2. `SUBTITLE_DIVERGENCE_SUSPECTED` Ledger (Lossless PCM Verified; Verbatim SRT Preserved)

To maintain strict textual fidelity, verbatim ABEMA JP CC SRT strings are never silently overwritten. Every verified audio-vs-caption discrepancy is stratified into four tiers so genuine typos/lexical omissions are kept distinct from normal Japanese colloquial orthography and kanji-to-dialect readings.

### Tier 1 — Confirmed Genuine Lexical Omissions, Typos & Morphological Mismatches (3)
| Tag | Cue | Clock | Speaker | Verbatim ABEMA JP CC SRT | Verified Audible Japanese (`-vn` PCM WAV) | Diagnostic Analysis |
|---|---|---|---|---|---|---|
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#016` | `02:08` | Mari | `エアボッズプロ......` | **`エアポッズプロ`** (`wav01`) | **Dakuten typo:** Clear voiceless bilabial plosive `ポ` (AirPods Pro), mis-captioned as voiced `ボ`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#151` | `09:00` | Seta | `やっぱり こっち使おかな` | **`やっぱり こっち使うかな`** (`wav05b`) | **Morphological mismatch:** Distinct non-past dictionary form `つかうかな` (`u`-vowel clearly articulated), captioned as volitional `つかおかな`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#197` | `12:30` | Ishiyama | `このボタン間違えたら全部台無しや` | **`このボタン押し間違えたら全部台無しや`** (`wav06a`) | **2-mora lexical omission:** Compound verb stem **`押し`** (`おしまちがえたら`) is crisply pronounced in rapid warning; ABEMA CC dropped `押し`, flattening the tactile specificity ("press the wrong button") to generic "get wrong." |

### Tier 2 — Phonetic, Prosodic, Colloquial & Pragmatic Realization Divergences (6)
| Tag | Cue | Clock | Speaker | Verbatim ABEMA JP CC SRT | Verified Audible Japanese (`-vn` PCM WAV) | Diagnostic Analysis |
|---|---|---|---|---|---|---|
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#075` | `05:03` | Lara | `20個 ぐらい……` | **`にじゅっこくらい`** (`wav03a`) | Unvoiced `くらい` vs. captioned voiced `ぐらい` (standard colloquial variation). |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#194` | `12:27` | Lara | `このボタンを押すんでしょう？` | **`このボタンを押すんでしょ？`** (`wav06a`) | Shortened colloquial `でしょ` without final mora prolongation `う`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#198` | `12:33` | Ishiyama | `ぜーったい 触ったらあかん` | **`ぜったい 触ったらあかん`** (`wav06a`) | Crisp, taut stern geminate without the prolonged vowel `ぜー` implied by the caption's chōonpu; delivery is urgent warning rather than teasing drawl. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#209` | `13:44` | Ichibe | `店長に言ってきます` | **`店長にゆってきます`** (`wav06b`) | Standard spoken Tokyo/colloquial `言う` -> `ゆう` realization. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#249` | `16:23` | Ishiyama | `フン` | **Choked impact grunt `ぐっ`/`あっ`** (`wav07a` + `specB_staff_1624_cue249_elbow.png`) | **Pragmatic/action mismatch:** `フン` implies a smug/dismissive nasal huff; visually (`16:24.1`) Hirata visibly jabs her left elbow into Ishiyama's side, causing him to squeeze his eyes shut and emit a startled, winded impact grunt. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` | `#308` | `19:40` | Lara | `家族を救いたいって 思っている……` | **`家族を救いたいって思ってる`** (`wav08`) | Normal colloquial `い`-dropping (`思ってる`), notable because it precedes her stiff literary obligation form `結ばれなくてはならない` (`#310`) by only 4 seconds — an audible micro-shift between vulnerable spoken honesty and recited witch-trial duty. |

### Tier 3 — Normal Kanji-to-Kansai / Standard Dialect Readings (Documented, NOT Errors)
- `#021` (`02:21`, Makoto, `wav01`): `良いこともあるで` -> voiced **`ええこともあるで`** (Kansai `ええ`).
- `#022` (`02:23`, Makoto, `wav01`): `僕は働いてる時に妻と出会うたんや` -> voiced **`でおたんや`** (Kansai `ウ`-onbin contraction of `出会うた`).
- `#101`, `#103`, `#108`, `#112` (`06:29`–`07:03`, Ishiyama & Seta, `wav04a`): `洗い物` -> consistently voiced **`あらいもん`** (Kansai nasal reduction of `-mono` -> `-mon`), contrasting with Lara's standard **`あらいもの`** at `#277` (`17:59`).
- `#312` (`19:56`, Lisa, `wav08`): `良い？ ララ……` -> voiced **`いい？ ララ`** (standard spoken `いい`, not `よい`).

### Tier 4 — Substantive Uncaptioned Audible Japanese Speech (3 Verified Omissions)
1. **`16:35`–`16:42` (`wav07a`, overlapping Cues `#256`–`#259`) — Ishiyama's Uncaptioned Defensive Rant:** Continuing uninterruptedly from `#257` (`い 今は完璧なんで`), Ishiyama mutters defensively underneath Seta, Lara, and Shinohara: **`いや、完璧ですよ！この前もな……なら見せましょうか？……やってみせて……`** (`SUBTITLE_DIVERGENCE_SUSPECTED` — omitted in ABEMA JP CC SRT; partially captured in EN ASS).
2. **`17:04`–`17:20` (`wav07b`, Cue `#266` -> `#267` gap) — Yakiniku Welcome-Party Chatter:** Underneath the vocal insert song (`た〜やりた〜…`), lively uncaptioned party voices are audible, including Lara's clear, delighted **`これおいしいわね！`** (`~17:08`–`17:10`) plus overlapping male/female toast and beer-order banter (`ビール…`, `ほらほら…`, laughter). Because the insert song masks rapid background exchanges, no intelligible voicing of the surname `瀬田` can be verified here.
3. **`23:23.2`–`23:25.2` (`wav09` + `specB_coda_2323_yoshiya.png`, immediately after Cue `#334` `えーまた鍋なん!?`) — Yoshiya's Uncaptioned Follow-Up Complaint:** Immediately after overlapping Makoto's `おかえり〜` with `#334`, Yoshiya continues in a tired, flat Kansai groan: **`いい加減 飽きたわ`** (`いいかげん あきたわ`) while his mouth is visibly open (`23:23.8`), followed by a quiet puzzled male `ん？` (`~23:25.x`) right before he lifts his eyes in alarm toward Lara (`23:25.6`, `specB_coda_2325_6_post334.png`). (`SUBTITLE_DIVERGENCE_SUSPECTED` — omitted completely from ABEMA JP CC SRT and EN ASS.)

---

## 3. Verbatim E05 ED Cast Card & Voiced vs. Unvoiced Name Audit

Transcribed verbatim directly from 1080p GPU frame `specB_ed_cast_card.png` (`21:42.5`, header `キャスト`; zero ear-identification of voice actors):

| Column | Role (Verbatim ED Kanji/Kana) | Credited Cast (Verbatim ED) | Voiced in E05 Audio? | E05 Witness Evidence & `[EN-META]` Audit |
|---|---|---|---|---|
| Left 1 | `ララ` | `菱川花菜` | **VOICED** | Frequent (`#001`, `#094`, `#127`–`#161`, `#177`, `#312`, `#333`) |
| Left 2 | `茉里` | `川石奈奈` | **VOICED** | Full name voiced at `#032` (`大津 茉里 高校生です`); `まり` in `#002`, `#094`, `#264`, `#326`, `#331`; locker `大津茉里` (`06:03.2`) |
| Left 3 | `グレイス` | `深見梨加` | **UNVOICED** | Neither `グレイス` nor `ゴン` is voiced in E05 audio. CSV/ASS `GON (GRACE)` (`#122–123`, `#226–227`) is an **`[EN-META]` leak** (`ゴン` does not appear in E05 audio or E05 ED credits). |
| Left 4 | `リサ` | `津田美波` | **VOICED** | Voiced at `#294` (`リサ......!?`) |
| Left 5 | `コータ` | `山本和臣` | **VOICED** | Voiced at `#319` (`コータを行かせて 正解だった`) & `#328` (`コータ!`) |
| Left 6 | `祥弥` | `大野智敬` | **UNVOICED** | Never addressed by name in E05 audio; CSV/ASS `YOSHIYA` is `[EN-META READING]`. |
| Left 7 | `誠` | `真殿光昭` | **VOICED** | Voiced at `#046` (`誠さんも仕事をしているの？`). **NOT** `[EN-META READING]`. |
| Left 8 | `江万` | `住友七絵` | **VOICED** | Voiced at `#183` (`江万さんが言ってた10万`) & `#220` (`江万さんに働けって言われて`). **NOT** `[EN-META READING]`. |
| Right 1 | `瀬田` | `福田賢二` | **UNVOICED** | Addressed exclusively as `店長` in audible dialogue (`#180`, `#209`, `#242`, `#267`). Cue `#267` (`しのはらさんって 店長のこと呼び捨てなのね`) proves diegetically that Shinohara uses his bare surname, but the yakiniku insert song masks background dialogue; CSV/ASS `SETA` is `[EN-META READING]`. |
| Right 2 | `篠原` | `小林 都` | **VOICED** | Voiced at `#267` (`しのはらさんって`). **NOT** `[EN-META READING]`. |
| Right 3 | `石山` | `海渡 翼` | **VOICED** | Voiced at `#251` (`石山なんか もっとひどいミスするしな…`, verified `wav07a`/`wav10`). **NOT** `[EN-META READING]`. |
| Right 4 | `市辺` | `岡本美歌` | **UNVOICED** | Surname unvoiced in audio; full diegetic kanji **`市辺 響子`** visible on locker nameplate at `06:03.2` (`specB_locker_0603_ichibe.png`). CSV/ASS `ICHIBE` is `[EN-META READING]`. |
| Right 5 | `武佐` | `長谷川 禄` | **UNVOICED** | Unvoiced in E05 audio; CSV/ASS `MUSA` is `[EN-META READING]`. |
| Right 6 | `平田` | `吉川りり` | **UNVOICED** | Unvoiced in E05 audio; CSV/ASS `HIRATA` is `[EN-META READING]`. |
| Uncredited | *(Taiyaki Vendor)* | *(Uncredited)* | **UNVOICED** | Single line `#290` (`18:40`, `はーい`); MKV ASS `TAIYAKI WORKER`, CSV `SIGN`. |

---

## 4. Original Japanese Language, Shiga/Kansai Dialect, Register & Pragmatics

### 4.1 Shiga / Kansai Dialect Stratification Across the Episode
Episode 05 uses regional dialect not as uniform background flavor, but as a sharp **sociolinguistic boundary** separating Shiga locals (Otsu household + Andeken kitchen staff) from the non-human / fairy-tale outsiders (Lara, Lisa, Grace, Kota) and selectively differentiating within the kitchen team itself:

- **Otsu Household (Warm, Intimate Kansai / Shiga Baseline):**
  - **Ema:** Copula `やろ` (`働いたんやろ` `#262`), negative `へん` (`なーんもしてへんやないの` `#002`), noun contraction `あんたのもん` (`#260`).
  - **Makoto:** Soft, gentle Kansai — `ええ` (`良いこともあるで` `#021`), `ウ`-onbin `でおたんや` (`出会うたんや` `#022`), particle `で` (`#021`), warm trailing `〜`.
  - **Mari:** Youth Kansai — `知らんけど……` (`#126`, classic Kansai epistemic hedge used with deadpan detachment), `辞めるん?` (`#230`), `どうするん？` (`#233`), `怒るで` (`#234`), `やったんやな` (`#268`), `辞めへんってこと?` (`#285`), brusque prohibitive `ムダ遣いすんな` (`#265`). Notice Mari's **code-switch to crisp Standard Japanese `desu/masu`** during job interviews (`大津 茉里 高校生です` `#032`).
  - **Yoshiya:** Casual Kansai — `えーまた鍋なん!?` (`#334`) + uncaptioned **`いい加減 飽きたわ`** (`23:23`, flat falling Kansai `わ`, NOT feminine Tokyo `わ`).
- **Andeken Bakery Kitchen (Four-Tier Dialect Gradient):**
  - **Seta (Owner / `店長`):** Dense, gruff, authoritative Kansai — copula `や` (`工程や` `#103`, `拷問や` `#115`, `ことや` `#184`), `っちゅうのは` (`仕事っちゅうのは` `#115`), negative `〜へん` / `〜ん` / `あかん` (`分からんけど` `#181`, `着替えんとキッチン入ったらあかん` `#240`), `〜てまうで` (`持ちこんでまうで` `#241`), `〜たるで`/`〜たんで` (`時給も上げたんで` `#187`, `助かってんで` `#171`), `〜せなな` (`商品にせなな` `#164`), `〜やったら…ちゃう` (`このペースやったら7万ぐらいちゃう` `#181`), `はよ` (`はよ着替えてき` `#256`), `あらいもん` (`#103`, `#112`), `言いたないけどな` (`#216`), `辞めてええんやで` (`#225`).
  - **Ishiyama:** High-energy colloquial Kansai — `あらいもん` (`#101`, `#108`), `くるで` (`#108`), `早いわ` (`#189`), `アカン` (`#195`), `触ったらあかん` (`#198`), `触ってもうたん？` (`#205`), `それでええ` (`#215`), `ほんま大変やったで` (`#247`) — but noticeably **switches to polite `desu/masu` when defending his professional skill to colleagues** (`い 今は完璧なんで` `#257`; uncaptioned `いや、完璧ですよ！`).
  - **Hirata & Musa:** Crisp everyday Kansai — Hirata: `やってみよか!` (`#158`), `あんなんよくあるし` (`#250`), `よく混ぜへんから` (`#255`), `するしな` (`#251`); Musa: `今はあかん 今度な` (`#200`), `よう焦がしてた…` (`#253`, Kansai `よう` = "often/habitually").
  - **Shinohara:** Mild, warm Kansai-inflected seniority — `せんとね……` (`そろそろ歓迎会 せんとね……` `#259`), combining Kansai negative `せんと` ("if we don't") with soft gentle `ね`.
  - **Ichibe (Notable Contrast Within the Kitchen):** Predominantly **Standard Tokyo colloquial Japanese** — `めっちゃうまいです!` (`#129`, nationwide youth slang + `です`), `店長に言ってきます` / `終業時間超えちゃうと思うんで` (`#209`–`#210`, Tokyo `〜ちゃう` instead of Kansai `〜てまう`!), `早くむかないと……！` (`#201`), `またね〜〜` (`#169`), with only light Kansai-compatible `入らんようにね` (`#157`) and `皮むきしよ` (`#165`). This subtly positions Ichibe as a more standard-speaking coworker amidst heavier local voices.
- **Mermaid / Non-Human Speakers (Zero Kansai Dialect):**
  - **Lara:** Elevated, storybook feminine Standard Japanese — sentence-final `〜わ` (rising/poised feminine `わ`, contrasting sharply with Yoshiya's and Ishiyama's flat Kansai `わ`: `買えてしまうわ` `#263`, `面白かったわ` `#269`, `知りたかったんだわ` `#276`), `〜かしら` (`できるかしら` `#020`), `〜の` (`したいの` `#190`, `思うの` `#283`), literary `〜なくてはならない` (`#310`), self-reproach `大バカ者ね` (`#337`). Crucially, Lara adopts polite workplace `desu/masu` (`おはようございます` `#127`, `#239`; `ハイ！お疲れ様です！` `#168`; `ケーキのためなら死ねます!` `#085`; `ごめんなさい` `#206`, `#246`), yet **retains Standard `洗い物` (`あらいもの`, `#277`)** even after days of hearing Seta and Ishiyama say `あらいもん` — preserving her linguistic outsiderhood even as she warms to human company.
  - **Lisa:** Poised, archaic-tinged feminine Standard Japanese (`守るわ` `#177`, `ないの` `#315`, `許さない` `#320`, `あの娘` `#322`) with zero regional markers and zero youthful contractions.
  - **Grace:** Formal, archaic-masculine/commanding Standard Japanese (`全くだ 成すべき試練を忘れるな` `#122`, `忘れたわけじゃあるまいな?` `#227` — literary negative presumptive `〜まい`).
  - **Kota:** Deferential Standard `desu/masu` toward Lisa (`会いに 行かないんですか？` `#176`).

### 4.2 Address Forms & Social Hierarchy Dynamics
- **Lara's Name & Honorific Asymmetry in the Kitchen:** Everyone older/senior calls Lara `ララさん` (`Seta`, `Ichibe`, `Hirata`, `Musa`, `Shinohara`: `#157`–`#161`, `#171`, `#218`) EXCEPT **Ishiyama**, who consistently calls her **`ララちゃん`** (`#189`, `#213`, `#238`) — mirroring the Otsu family (`Ema` `#001`, `Makoto` `#333`) and audibly signaling his approachable, slightly big-brother/peer warmth (which makes his gentle `#213` `ララちゃん` after the oven disaster land so softly).
- **The `呼び捨て` Reveal (`#267`–`#268`):** Lara's observant comment `……しのはらさんって 店長のこと呼び捨てなのね` (`17:24`) and Mari's reply `あっちが先輩やったんやな` (`17:28`) encode a classic Japanese workplace hierarchy inversion through pure address mechanics: Shinohara's bare-surname usage flips the apparent owner/employee power axis, reinforcing Lara's theme of discovering hidden human depths (`知れば知るほど 新しい姿が見えて` `#279`).
- **Lara's Kinship vs. Given-Name Switch for Lisa:** Alone in her room, Lara longs for **`お姉ちゃん`** (`#175`, `11:04`, vulnerable younger-sister plea); face-to-face on the street in shock, she gasps **`リサ......!?`** (`#294`, `18:53`), registering the jarring distance between the remembered sister and the cold figure standing before her on human legs.
- **Lisa's Depersonalizing Deixis (`#322`):** Referring to the Otsu household and Mari not by name but as **`あの家も……あの娘も`** (`20:35`, distal demonstrative `あの` + `娘`), triggering Lara's horrified echo **`……娘……？`** (`#323`, `20:39`) and driving the climax's misunderstanding.

### 4.3 Core Lexical Chains & Semantic Pivots
1. **`洗い物` (`あらいもん` vs. `あらいもの`):** Starts as humiliating drudgery (`#101`, `#103`, `#108`, `#112`, equated by Seta to `拷問` `#115`), then gets reframed by Lara at `#277` (`17:59`, `洗い物も皮むきも大変だけど……`) as the gateway to understanding humans.
2. **`大きい仕事` (`#186` -> `#188` -> `#190`):** Seta's figurative workplace idiom (`大きい仕事ができるようになったら 時給も上げたんで` `#186`–`#187`) is taken literally and urgently by Lara (`……大きい 仕事……` `#188` -> `大きな仕事がしたいの！` `#190`), directly precipitating the oven crisis (`#194`–`#205`). Notice Lara shifts Seta's colloquial prenominal `大きい仕事` to slightly more standard/literary `大きな仕事` (`#190`).
3. **`辞める` (`#225` -> `#229` -> `#230` -> `#271` -> `#285`):** Seta's gentle release (`辞めたかったら 辞めてええんやで` `#225`) triggers Lara's defeat (`明日辞めるって……言うから` `#229`), Mari's blunt reality check (`失敗したから 辞めるん?` `#230`), and finally the joyful reversal (`じゃあ店は辞めへんってこと?` `#285` -> `うん とりあえず 今日はね!` `#286`–`#287`).
4. **`本当の愛` / `王子さま` vs. `人間`:** Lara's fairy-tale goal (`王子さまに... 出会わなきゃいけないのに...` `#223`–`#224`, `人間と 結ばれなくてはならない` `#310`) briefly expands through Andeken into genuine curiosity (`私が探す『本当の愛』に つながってるんだって……` `#282`), only to collide head-on with Lisa's categorical negation (`人魚と人間が 愛し合うなんて…… できるわけ ないの…… 絶対に` `#314`–`#316`; `許さない……` `#320`).

### 4.4 Divergences Between Literal Japanese Wording & Performed Pragmatic Force
| Cue | Clock | Speaker | Verbatim ABEMA JP SRT | Literal Gloss | Performed Pragmatic Force (`wav` Verified) |
|---|---|---|---|---|---|
| `#085` | `05:41` | Lara | `ケーキのためなら死ねます!` | "I could die for cake!" | Delivered dead-serious in breathless panic after stuttering `#084` (`わ わ わ 私……！！`, `wav03b`); zero playful irony — comedic precisely because she utters hyperbole with life-or-death sincerity. |
| `#115` | `07:09` | Seta | `仕事っちゅうのは拷問や` | "Work is torture." | Flat, low, deadpan monotone (`wav04a`); sounds like gruff workplace cynicism, yet functions pragmatically as dry banter that Lara takes with literal terror (`ごうもん……！？` `#117`). |
| `#205` | `13:36` | Ishiyama | `……何で触ってもうたん？` | "Why did you go and touch it?" | Literally an accusation, but performed (`wav06b`) in a hushed, drained, non-shouting register — pragmatic force is bewildered exhaustion rather than anger, immediately cushioning into shared accountability (`俺にも責任あるから` `#214`). |
| `#225` | `14:37` | Seta | `...辞めたかったら 辞めてええんやで` | "If you want to quit, it's okay to quit." | On paper could read as cold dismissal; vocally delivered softly with warm falling Kansai `〜んやで`, functioning as unpressured permission/kindness rather than firing. |
| `#247`–`#248` | `16:20` | Ishiyama | `いやー ほんま大変やったで あの後……` | "Man, it was really rough after that..." | Prefaced by an audible teasing scoff `ふっ` (`wav07a`); breezy, grin-tinged ribbing meant to defuse Lara's hyper-formal bow (`#245`–`#246`), which Hirata promptly checks with a physical elbow (`#249`). |
| `#312` | `19:56` | Lisa | `良い？ ララ……` | "Listen / okay, Lara?" | Gentle older-sister phrasing (`いい？`) performed (`wav08`) with icy, measured downward cadence — pragmatically an ultimatum cloaked in maternal pedagogy. |

---

## 5. Vocal Performance, Acoustic Filters, Uncaptioned Vocalizations & Measured Silences

*(Methodological guardrail: Emotional impressions are never presented as acoustic measurements; zero unmeasured F0 or millisecond values are claimed. Every vocal shift is benchmarked against the character's E05 baseline with explicit alternative explanations.)*

### 5.1 Within-Character Vocal Baselines & Shifts (With Alternative Explanations)
1. **Lara:**
   - **E05 Baseline:** Bright, airy, clear mid-high timbre with polite rounded phrasing (`#020`, `#127`, `#273`–`#283`).
   - **Shift A — Comedic Physical/Emotional Extremes (`#084`–`#085`, `#105`–`#107`, `#120`, `#140`–`#155`, `#263`–`#264`):** Wide pitch excursions, breathless gasps, exaggerated trembling/wailing (`wav03b`, `wav04a`, `wav05a`–`b`, `wav07b`). *Alternative explanation:* Standard anime slice-of-life/gag vocal stylization for montage and payday-euphoria beats rather than lasting distress.
   - **Shift B — Whispered Shame (`#206`–`#207`, `wav06b`) vs. Full-Chest Reverberant Apology (`#245`–`#246`, `wav07a`):** At `13:38`, Lara's `ごめんなさい……` drops into thin, breathy, minimal-projection vocalization; at `16:12`–`16:18`, after an audible sharp intake breath, she projects `皆さんっ / 昨日は迷惑かけて ごめんなさい!!` with full chest support and audible kitchen-room acoustic reflection. *Alternative explanation:* Physical blocking (standing in doorway addressing the entire kitchen at `16:12` vs. proximity to Ishiyama at `13:38`) and microphone/reverb mixing for spatial scale, in addition to psychological resolve.
   - **Shift C — Weeping Relief Dissolution (`#335`–`#338`, `wav09`):** Transition from sprinting hyperventilation (`#329`–`#330`) into multi-stage shaky sob-exhales (`23:26`–`23:34`) and tear-cracked laughing-through-relief speech (`私…… 大バカ者ね 早とちり したみたい……`). *Alternative explanation:* Post-exertion breath recovery (having just sprinted home) layered with acute comic-emotional deflation.
2. **Ishiyama (Marked Three-Tier Vocal Architecture):**
   - **Tier 1 — High-Energy Panicked/Teasing Baseline (`#101`, `#108`, `#189`, `#193`, `#195`, `#197`–`#198`, `#238`, `#247`, `#252`, `#257`):** Fast, bright, clipped male cadence with sharp pitch spikes on startled yelps (`#193`, `#195`, `#252`).
   - **Tier 2 — Subdued, Protective Senpai Calm (`#205`, `#208`, `#213`–`#215`, `wav06b`):** Dramatic drop in volume, tempo, and vocal tension; punctuated by a deep, weary uncaptioned sigh (`はぁー…`) between `#213` and `#214` before calmly claiming `俺にも責任あるから`. *Alternative explanation:* Physical fatigue from dealing with ruined oven batches and close-mic quiet room atmosphere after the oven commotion stops, alongside deliberate emotional restraint to avoid scaring a new hire.
   - **Tier 3 — Flustered Defensive Muttering (`#257` + uncaptioned rant `16:35`–`16:42`, `wav07a`):** Fast, slightly recessed mix-level babbling under foreground dialogue (`Seta`, `Lara`, `Shinohara`) as coworkers roast his past mistakes. *Alternative explanation:* Ensemble background-mix attenuation to keep Seta and Shinohara intelligible in the foreground.
3. **Seta:**
   - **Baseline:** Low, gravelly, economical phrasing with steady tempo (`#066`, `#103`, `#115`, `#181`, `#184`–`#187`, `#240`–`#241`, `#256`).
   - **Shift:** Noticeable softening of attack and slight breathy warmth during his two private/one-on-one moments (`#171`–`#172` thanking Lara; `#216`–`#218`, `#225` offering her an out in the office), contrasting with his brisk kitchen bark (`#164`, `#240`, `#256`). *Alternative explanation:* Quiet interior acoustic setting (office/after-hours) vs. noisy active kitchen floor.
4. **Lisa:**
   - **Baseline (`#177`, `#305`–`#315`):** Controlled, low-mid resonant chest voice, even phrasing, deliberate pauses.
   - **Shift (`#316` `絶対に` vs. `#327`–`#328` `動き……出した……!?` / `コータ!`):** On `絶対に` (`20:07`, `wav08`), Lisa does **not** raise volume; she drops into razor-quiet, tight-voiced finality (preceded at `19:51`–`19:53` by an uncaptioned dark breathy scoff/intake before `#311`). By contrast, at `21:20`–`21:28`, her composure cracks into tense, strained urgency. *Alternative explanation:* Dynamic contrast engineered by the sound mix (quiet ominous stillness at `20:07` setting up musical/dramatic escalation at `21:20`).

### 5.2 Acoustic Filters & Spatial Processing
- **Grace Fish-Tank Acoustic Filter (`#122`–`#123` at `07:33`–`07:40`, `wav04b`; `#226`–`#227` at `14:42`–`14:49`):** Grace's voice is processed with a pronounced **underwater/enclosed-glass filter** — audible band-limiting / low-pass dulling of high-frequency crispness paired with hollow resonant reverberation and subtle water-bubbling ambience underneath. This cleanly distinguishes Grace acoustically from every dry, close-mic human voice in the room (`Lara`, `Mari`).
- **Kitchen Interior vs. Exterior Reverberation:** Lara's doorway apology (`#245`–`#246`, `wav07a`) carries slight tile-room decay matching the wide bakery interior, whereas her intimate bedroom/lakeside lines (`#173`–`#175`, `#307`–`#310`) are mixed tight and dry.

### 5.3 High-Value Uncaptioned Vocalizations Inventory (Verified on Lossless PCM)
- `wav04a` (`06:28`–`07:26`): Lara startled `ふっ` right after Seta `#115` (`拷問や`); startled `あっ!` after `#117` (`ごうもん……！？`).
- `wav04b` (`07:29`–`07:55`): Lara deep fatigued sigh in the `4.37s` pause between Grace `#123` and Lara `#124`; tiny questioning `ん？` before Mari `#126` (`知らんけど……`).
- `wav05a` (`08:06`–`08:43`): Staff tasting murmurs/mmms right before Ichibe `#129` (`めっちゃうまいです!`).
- `wav05b` (`08:57`–`09:25`): Lara staggered bewildered reactions (`ん？`, `ええっ？`, `ええーっ！`) layered beneath Seta's ingredient muttering after `#151`, `#154`, `#156`.
- `wav05c` (`09:25`–`10:21`): Rapid montage startle gasps (`はっ`, `あっ`) from Lara across `#157`–`#161` and `#164`–`#165`; quiet fatigued exhale after `#169` (`またね〜〜`).
- `wav06a` (`12:14`–`12:49`): Musa brief startled `うぇっ!` right before `#200` (`今はあかん 今度な`); Lara quiet deflated `うん…` around Ichibe `#201`.
- `wav06b` (`13:35`–`14:02`): Ishiyama startled `おっ` overlapping Lara `#211` (`私が何とかするわ！`); Ishiyama deep weary exhale `はぁー…` between `#213` and `#214` (`ララちゃん` -> `俺にも責任あるから`); Lara deflated sigh after `#215`.
- `wav07a` (`15:50`–`16:43`): Lara sharp pre-speech inhale gasp right before `#245` (`皆さんっ`); Ishiyama teasing scoff `ふっ` right before `#247`.
- `wav08` (`19:37`–`20:10`): Lisa sharp dark breathy scoff/intake (`19:51`–`19:53`) before `#311` (`魔女が そう言ったの……？`); Lara tiny startled vocalization (`えっ`/`っ`) between `#311` and `#312`; Lara trembling breathless exhales (`はぁ…はぁ…`) immediately after Lisa's `絶対に` (`#316`).
- `wav09` (`23:17`–`23:43`): Quiet male `ん？` (`~23:25.x`, Yoshiya reacting as he lifts his head toward Lara); multi-stage weeping relief pants/sobs from Lara (`23:26`–`23:34`, only a single `……ハァ〜` captioned at `#335`).

### 5.4 Turn-Taking, Overlaps & Comic Timing
- **Deadpan Unison Sigh Beats (`#038`–`#042`, `wav02`):** Lara's earnest starfish trivia (`#038`) lands into a `1.89s` car silence before Lara & Mari emit a synchronized sigh (`#039`); immediately after Mari's `#041` (`私は受かると思ってたのに......`), a zero-gap cut launches their second synchronized sigh (`#042`, `gap = 0.00s`).
- **Title-Drop Stutter & Freeze (`#084`–`#086`, `wav03b`):** Lara's manic `わ わ わ 私……！！` (`#084`) triggers a razor-thin `0.10s` acoustic vacuum (`-58.8 dBFS`) right before her shouted `ケーキのためなら死ねます!` (`#085`), followed by a `2.30s` stunned dead-air beat (`RMS -49.5 dBFS`) before Seta's dry, deadpan `……君は?` (`#086`, redirecting straight to Mari).
- **Stacked Polyphonic Kitchen Overlaps (`#140`–`#156`, `#190`–`#197`, `#251`–`#259`):** E05 repeatedly builds comedic momentum via simultaneous foreground/background tracks — Lara's anguished/panicked interjections riding under Seta's calm R&D deliberation (`wav05a`–`b`), Ishiyama's panicked interruptions colliding with Lara's naive oven confidence (`wav06a`), and the 5-speaker ensemble pile-on at `16:27`–`16:42` (`Hirata` -> off-screen `Ishiyama` -> `Musa` -> `Hirata` -> overlapping `Seta` + `Ishiyama` -> `Lara` -> `Shinohara`, `wav07a`/`wav10`).

### 5.5 Programmatically Verified Key Cue-Gap Silences & Acoustic Floors
Measured deterministically via `measure_silences.py` across full-episode 16 kHz mono PCM (`50 ms` RMS windows, calibrated MKV/CSV clock):

| Cue Pair | Calibrated Window | Cue Gap | Window RMS / Min dBFS | Longest Contiguous `<-40 dBFS` / `<-45 dBFS` | Dramatic / Conversational Function |
|---|---|---|---|---|---|
| `#038` -> `#039` | `03:15.22` -> `03:17.11` | **`1.89s`** | `-36.7` / `-47.4 dBFS` | `0.45s` / `0.15s` | Post-interview awkward car road-noise beat before Lara/Mari unison sigh |
| `#084` -> `#085` | `05:41.56` -> `05:41.66` | **`0.10s`** | `-58.8` / `-60.7 dBFS` | `0.10s` / `0.10s` | Split-second breath catch before title-drop shout `ケーキのためなら死ねます!` |
| `#085` -> `#086` | `05:44.10` -> `05:46.40` | **`2.30s`** | `-49.5` / `-63.0 dBFS` | `1.20s` / `0.75s` | Stunned comedic freeze before Seta's deadpan `……君は?` |
| `#123` -> `#124` | `07:40.38` -> `07:44.75` | **`4.37s`** | `-46.0` / `-66.3 dBFS` | `3.15s` / `2.60s` | Heavy nocturnal silence (with Lara's uncaptioned sigh) after Grace's prince question |
| `#204` -> `#205` | `13:08.17` -> `13:36.50` | **`28.33s`** | `-33.5` / `-120.0 dBFS` | `2.65s` / `2.10s` | Oven alarm crisis -> dead-quiet digital drop -> ruined-cake aftermath before Ishiyama `#205` |
| `#215` -> `#216` | `14:01.06` -> `14:07.56` | **`6.50s`** | `-45.9` / `-62.6 dBFS` | `5.60s` / `1.60s` | Extended quiet transition (`5.60s < -40 dBFS`) from kitchen cleanup to Seta's office |
| `#217` -> `#218` | `14:13.74` -> `14:16.67` | **`2.93s`** | `-52.7` / `-61.5 dBFS` | **`2.95s`** / **`2.95s`** | Complete hushed room stillness (`100% < -45 dBFS`) after Seta asks `何 焦ってるんや`, prompting Lara's confession |
| `#244` -> `#245` | `16:10.42` -> `16:12.42` | **`2.00s`** | `-38.4` / `-48.3 dBFS` | `0.85s` / `0.30s` | Lara's hesitation + sharp uncaptioned inhale pivoting from quitting to apologizing (`皆さんっ`) |
| `#294` -> `#295` | `18:54.68` -> `18:59.76` | **`5.08s`** | `-42.0` / `-51.2 dBFS` | `3.00s` / `2.00s` | Shocked recognition beat (`リサ......!?` -> `その 脚……!?`) |
| `#316` -> `#317` | `20:08.99` -> `20:15.93` | **`6.94s`** | `-45.2` / `-54.0 dBFS` | `3.85s` / `3.25s` | Prolonged chilled silence after Lisa's whispered `絶対に` (broken only by Lara's shaky breaths) before `でも……` |
| `#331` -> `#332` | `23:13.41` -> `23:17.91` | **`4.50s`** | `-49.1` / `-56.4 dBFS` | `2.65s` / `2.00s` | Suspenseful doorway beat after Lara's frantic `まり!!` before Mari's completely ordinary `......なに?` |
| `#334` -> `#335` | `23:23.22` -> `23:29.22` | **`6.00s`** | `-39.1` / `-56.9 dBFS` | `2.50s` / `2.50s` | Contains Yoshiya's uncaptioned `いい加減 飽きたわ` (`23:23.2`–`23:25.2`) followed by `2.50s` quiet realization before Lara's relief exhale |

---

*End of Specialist B (`av-specialist-language`) Episode 05 Independent Blind Audit.*
