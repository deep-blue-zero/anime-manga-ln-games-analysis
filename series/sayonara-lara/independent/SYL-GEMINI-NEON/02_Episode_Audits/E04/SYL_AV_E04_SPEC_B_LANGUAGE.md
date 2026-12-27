---
artifact_id: SYL_AV_E04_SPEC_B_LANGUAGE
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# *Sayonara Lara* (さよならララ) — Episode 04 (`第4話 姫と王子`)
## Independent Specialist B Audit: Japanese Language & Vocal Performance

- **Audit Role**: Specialist B — Japanese Language & Vocal Performance
- **Target Episode**: *Sayonara Lara* (`さよならララ`) Episode 04 (`第4話 姫と王子`), runtime `00:00`–`24:01`
- **Isolation Status**: `blind_order_achieved: true` (strictly blind to E01–E03 audits/ledgers, E05–E12 media/indexes, repository corpus monographs, Principal/sibling drafts, and any non-`specB_` diagnostic files)
- **Primary Text Layer**: Untouched ABEMA Japanese CC SRT (`さよならララ.S01E04.姫と王子.WEBRip.ABEMA.ja[cc].srt`, 416 cues)
- **Calibrated Clock Reference**: Calibrated AV segment & bundle CSV timeline (`MM:SS`; programmatic comparison confirms ABEMA SRT timestamps run systematically `+0.169s` to `+0.178s` [median `+0.174s`] later on cue starts and `+0.164s` to `+0.182s` [median `+0.173s`] later on cue ends relative to calibrated `dialogue_index.csv` `start_seconds`/`end_seconds`). All timestamps below cite the calibrated episode clock (`MM:SS`), paired with exact cue index (`#001`–`#416`) and verbatim ABEMA SRT Japanese text.

---

## 1. Audit Scope & `blind_order_achieved: true` Media Perception Receipt

Every observation in this report is grounded in direct audiovisual and lossless audio perception via `read_file`, supplemented by deterministic Python programmatic verification of the untouched ABEMA SRT and `dialogue_index.csv`.

### 1.1 Authorized Primary Sources Inspected
- **Primary Source MKV (read-only extraction source)**: `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 04 (1080p) [FC189C9E].mkv`
- **Primary Japanese Caption Witness**: `[external-primary-source-root]\japanese_subtitles\さよならララ.S01E04.姫と王子.WEBRip.ABEMA.ja[cc].srt` (416 cues)
- **Bundle Dialogue Index CSV (witness-integrity audit only)**: `[external-primary-source-root]\03_ai_analysis\SL_ep04_screenshots\dialogue_index.csv` (416 rows)

### 1.2 Calibrated Continuous AV Segments Directly Auditioned (`4/4` — Full Episode `00:00`–`24:01`)
1. `[external-av-audit-workspace]\01_Working_Media\E04\E04_seg1_00m00s_06m10s.mp4` (`+0s`, `00:00`–`06:10`)
2. `[external-av-audit-workspace]\01_Working_Media\E04\E04_seg2_06m00s_12m10s.mp4` (`+360s`, `06:00`–`12:10`)
3. `[external-av-audit-workspace]\01_Working_Media\E04\E04_seg3_12m00s_18m10s.mp4` (`+720s`, `12:00`–`18:10`)
4. `[external-av-audit-workspace]\01_Working_Media\E04\E04_seg4_18m00s_24m01s.mp4` (`+1080s`, `18:00`–`24:01`)

### 1.3 Lossless `-vn` PCM WAV Spot-Checks Directly Auditioned (`28/28`, all in `...\E04\diag\`)
1. `specB_01_coldopen_00m03s_00m54s.wav` (`#001`–`#018`, cold open prince discussion)
2. `specB_02a_montage_grace_02m55s_03m38s.wav` (`#027`–`#044`, nagging montage & Grace reproof, `#035` check)
3. `specB_02b_threat_monologue_03m41s_04m27s.wav` (`#045`–`#059`, Grace's threat, `#051`->`#052` silence, Mari's monologue)
4. `specB_02c_cue57_04m16s_04m21s.wav` (`#057`, focused check of `そう思ったんやけど……`)
5. `specB_03_train_rain_04m27s_05m14s.wav` (`#060`–`#078`, rainy commute & Mari's first `-んといて`)
6. `specB_03b_hallway_club_05m24s_06m16s.wav` (`#081`–`#091`, hallway search `#081` & clubroom ban)
7. `specB_04_car_risa_kota_06m16s_06m48s.wav` (`#092`–`#099`, Risa & Kota car scene)
8. `specB_05_yoshiya_bench_06m49s_07m39s.wav` (`#100`–`#119`, bench scene, `#101` & `#113` checks)
9. `specB_05b_oshi_banter_07m38s_08m25s.wav` (`#120`–`#141`, hallway girls, `#120` overlap, `推し` banter, `#134` check)
10. `specB_06_girls_teacher_oji_08m24s_09m06s.wav` (`#142`–`#159`, Teacher `#151`, Yoshiya `#152`, Ouji `#153` `ほな 行くわ`, Lara `#156`)
11. `specB_07a_himeka_fluster_09m47s_10m06s.wav` (`#175`–`#179`, `婚約の契り` & Himeka's `#176` `何言うてんの!`)
12. `specB_07b_roof_shift_mari_10m45s_11m38s.wav` (`#191`–`#213`, rooftop tonal chill, `#195` & `#204` misattributions, Mari pickup)
13. `specB_08_lake_confession_12m13s_13m08s.wav` (`#221`–`#239`, lakeside snack `#223`/`#224`, Himeka confession `#238` check)
14. `specB_09a_tv_comedy_13m09s_13m51s.wav` (`#240`–`#256`, triple-track TV comedy overlap, `#245` & `#255` misattributions)
15. `specB_09b_bedroom_witch_13m53s_14m43s.wav` (`#257`–`#271`, night pleading & underwater witch voice-taking flashback)
16. `specB_09c_himeka_low_14m51s_15m23s.wav` (`#272`–`#281`, Himeka's quiet regret)
17. `specB_10a_carriage_15m22s_16m04s.wav` (`#282`–`#291`, carriage mute-breath flashback & `#290`–`#291` `思ってた`)
18. `specB_10b_plea_16m05s_16m51s.wav` (`#292`–`#301`, Lara's choked plea & Himeka's `#301` `好き勝手……言わんといて……`)
19. `specB_10c_mari_break_16m51s_17m24s.wav` (`#302`–`#312`, Mari's `しんきくさい` deflation & Himeka's `#310` laughter)
20. `specB_11a_oji_himeka_climax_17m24s_18m16s.wav` (`#313`–`#332`, Ouji rejection whisper -> Lara bawling smash-cut -> Himeka resolve)
21. `specB_11b_friends_silence_18m18s_18m53s.wav` (`#333`–`#342`, `友達 でしょ？`, 12.71s silence, Mari's `#338` `うん`)
22. `specB_11z_cue339_342_18m43s_18m52s.wav` (`#338`–`#342`, targeted verification of `#339` & `#342` as Lara)
23. `specB_12_market_pun_18m53s_19m34s.wav` (`#343`–`#362`, HEIWADO jingle, `#343` dialect adoption, `クマノミ`/`お好み`, `任せて!`, `たのもかな`)
24. `specB_13_kota_risa_call_19m51s_20m50s.wav` (`#364`–`#379`, Kota's vassal `keigo`, `ローワンさま`, first bandpass phone call)
25. `specB_14_post_ed_phone_22m19s_23m10s.wav` (`#380`–`#397`, post-ED call & `#396` instantaneous bandpass-filter drop on `プリンセス`)
26. `specB_15_ending_overlaps_23m11s_23m59s.wav` (`#398`–`#416`, mirror monologues, dual recessed overlaps, pre-horn gasp & car horn)
27. `specB_15z1_cue402_404_23m20s_23m26s.wav` (`#401`–`#404`, targeted check of Mari's recessed `#402` `遅いで` & `#404` `目 腫れてんで`)
28. `specB_15z2_outro_23m51s_23m59s.wav` (`#416`–`23:59`, targeted check of uncaptioned Risa distressed vocalization & horn)

### 1.4 Verification Frames Directly Inspected (`9/9`, GPU-decoded with `-hwaccel cuda`, in `...\E04\diag\`)
- ED Cast Card: `specB_ed_cast_20m56s.jpg`, `specB_ed_cast_20m58s.jpg`
- Cue `#156` Speaker Verification: `specB_cue156_08m57s5.jpg`, `specB_cue156_08m58s8.jpg`, `specB_cue156_08m59s9.jpg`
- Cue `#339` Speaker Verification: `specB_cue339_18m44s8.jpg`, `specB_cue339_18m45s4.jpg`
- Post-`#416` Outro Source Verification: `specB_outro_23m54s2.jpg`, `specB_outro_23m55s5.jpg`

---

## 2. ED Cast Card Verification (`20:56`–`20:59`) & Primary-Voiced vs. Unvoiced Naming Audit

All cast-to-role pairings below are transcribed strictly from the E04 ED cast card stills (`specB_ed_cast_20m56s.jpg`, `specB_ed_cast_20m58s.jpg`); no voice actor is identified by ear.

### 2.1 Verbatim E04 ED Cast Card Transcription (`20:56`–`20:59`)

| Column | Role Credit (Verbatim Japanese) | Credited Cast (Verbatim Japanese) | Voiced in E04 Audio? |
| :--- | :--- | :--- | :--- |
| Left | `ララ` | `菱川花菜` | **Yes** (voiced `らら` across episode, e.g., `#045`, `#054`, `#364`, `#378`) |
| Left | `茉里` | `川石奈々` | **Given name voiced** (`まり`, e.g., `#028`, `#202`, `#210`); kanji `茉里` unvoiced (`[EN-META READING]` Mari) |
| Left | `グレイス` | `深見梨加` | **Not voiced by name in E04** (addressed/referred to only via `#099` `魔女め`; CSV alias `GON (GRACE)` is an unvoiced leak `[EN-META READING]`) |
| Left | `リサ` | `津田美波` | **Yes** (voiced `りさ` at `#373` `リサ様`, `#374` `リサ……`; CSV spelling `LISA` is `[EN-META READING]`) |
| Left | `コータ` | `山本和臣` | **Yes** (voiced `こーた` at `#372` `今は コータと名乗っています`, `#387` `コータだけ`) |
| Left | `祥弥` | `大野智敬` | **Given name + surname voiced** (`よしや` at `#102`, `#105`, `#123`; surname `大津` [`おおつ`] voiced by Teacher at `#151`); kanji `祥弥` unvoiced (`[EN-META READING]` Yoshiya) |
| Left | `米原ひめか` | `倉丸莉子` | **Yes — full name voiced** (`まいばら ひめか` at `#161` `私が米原ひめか`; `ひめか` at `#146`, `#233`, `#315`) |
| Left | `守山央士` | `永守栄治` | **Yes — full name voiced** (`もりやま おうじ` at `#144` `守山央士?`, `#160` `守山 央士`; `おうじ` at `#146`, `#159`, `#163`, `#214`, `#230`, `#239`) |
| Right | `王子` | `村瀬歩` | **Role only** (no personal name voiced in E04; CSV label `NIKOLAI` is an unvoiced external leak `[EN-META READING]`) |
| Right | `大臣` | `田島章寛` | **Role only** (`#190`, unvoiced name) |
| Right | `教師` | `四宮豪` | **Role only** (`#151`, unvoiced name; CSV label `MIZUGUCHI` is an unvoiced external leak `[EN-META READING]`) |
| Right | `女子学生` | `彩咲莉加`, `小林都`, `乾夏寧` | **Role only** (`#120`, `#122`–`#148`, `#220`) |
| Right | `テレビ俳優` | `山元聖也`, `有坂涼香`, `中村源太`, `結川あさき` | **Role only** (`#240`–`#256`, TV drama & sci-fi movie) |

### 2.2 Additional Primary-Voiced Proper Nouns & Unvoiced Leak Boundaries
- **Voiced off-card proper noun**: **`ローワン`** (`ろーわんさま`, `#369` `海の守護者 ローワンさまの 城で……`, clearly voiced by Kota in `specB_13` as Lara's father `お父さま` `#370`).
- **Voiced Shiga geographical markers**: **`滋賀`** (`しが`, `#107`), **`石山`** (`いしやま`, `#211`, Otsu/JR Biwako Line station district), **`大津`** (`おおつ`, `#151`, Yoshiya's surname—also Shiga's prefectural capital), **`守山`** (`もりやま`, `#144`/`#160`, Ouji's surname—also a Shiga municipality), **`米原`** (`まいばら`, `#161`, Himeka's surname—also a Shiga municipality). All three local students carry Shiga municipality surnames!
- **Unvoiced metadata leaks in `dialogue_index.csv` (must carry `[EN-META READING]` whenever referenced as witness labels)**: `GON (GRACE)` (11 cues, inconsistent with `GRACE` on 7 cues), `NIKOLAI` (4 cues, ED credits `王子`), `MIZUGUCHI` (2 cues, ED credits `教師`), `LISA` (18 cues, English romanization vs. voiced Japanese `リサ`).

---

## 3. Witness Integrity Audit (`ABEMA SRT` vs. `dialogue_index.csv` vs. Audible Speech)

### 3.1 Deterministic Programmatic Counts (Verified via Python)

| Metric | Verified Programmatic Count / Value |
| :--- | :--- |
| Total cues in ABEMA SRT / rows in `dialogue_index.csv` | `416` / `416` |
| Normalized Japanese text mismatches (ABEMA SRT vs. CSV `text`) | `0` |
| Systematic clock offset (`SRT` minus calibrated `CSV` `start_seconds`) | `+0.169s` to `+0.178s` (median `+0.174s`) |
| Systematic clock offset (`SRT` minus calibrated `CSV` `end_seconds`) | `+0.164s` to `+0.182s` (median `+0.173s`) |
| CSV `speaker` column non-blank cells | `0 / 416` (`416/416` blank) |
| CSV `paired_speaker` blank (`<BLANK>`) rows | `13` (`#003, #052, #084, #086, #113, #169, #246, #319, #320, #321, #329, #336, #342`) |
| CSV `paired_speaker` `SIGN` label collisions (dialogue overwritten by on-screen sign track) | `28` (`#002, #004, #017, #028–#034, #044, #056, #057, #069, #070, #085, #092–#094, #149, #159, #160, #376, #377, #390–#393`) |
| CSV `paired_speaker` `WALLA STUDENTS` collision | `1` (`#081` — actually Lara solo) |
| CSV `paired_speaker` **confirmed wrong-speaker misattributions** (incl. `#081`) | **`14`** (13 character-to-character swaps + 1 `WALLA STUDENTS` swap; enumerated in §3.2) |
| CSV `paired_speaker` unvoiced metadata leaks | `GON (GRACE)` (`11`), `NIKOLAI` (`4`), `MIZUGUCHI` (`2`, 1 misattributed), `LISA` (`18`, 1 misattributed) |

### 3.2 Complete Table of Confirmed `dialogue_index.csv` Wrong-Speaker Misattributions (`14` Rows)

Every row below was audited directly against lossless PCM WAVs (and verification frames where visual confirmation resolves ambiguity):

| Cue | Calibrated `MM:SS` | Verbatim ABEMA SRT | CSV `paired_speaker` | Verified Actual Speaker | Primary Verification Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `#081` | `05:28` | `……まりーー……` | `WALLA STUDENTS` | **Lara** | `specB_03b`: Lara's distinct breathy high call searching for Mari in the hallway (not crowd walla). |
| `#120` | `07:40` | `めっちゃおもろいやん` | `YOSHIYA` | **Female Student** | `specB_05b`: Bright female Kansai voice laughing off-screen just before `#122` `アハハハ`, overlapping Yoshiya's `#121`. |
| `#152` | `08:51` | `うっ！！やばっ！！` | `MIZUGUCHI` | **Yoshiya** | `specB_06`: Higher-pitched youthful male panic immediately overlapping Teacher's low booming `#151` `大津！お前来とるやんけ！`. |
| `#153` | `08:53` | `まな 行くわ` *(aud. `ほな 行くわ`)* | `HIMEKA` | **Ouji** | `specB_06`: Calm teenage male voice departing right before Himeka's `#154` `ほなね` (also `SUBTITLE_DIVERGENCE_SUSPECTED`). |
| `#156` | `08:58` | `……あなた……` | `HIMEKA` | **Lara** | `specB_06` + `specB_cue156_08m57s5/58s8/59s9.jpg`: Lara's starry-eyed breathless timbre while gripping Himeka's hands directly into `#157` `おしえて……`. |
| `#195` | `10:56` | `ずっと……今みたいに？` | `HIMEKA` | **Lara** | `specB_07b`: Lara's earnest echoing question repeating Himeka's `#194` `ずっと今みたいに`. |
| `#204` | `11:22` | `えっ` | `MARI` | **Lara** | `specB_07b`: Lara's startled squeak reacting to Mari's deadpan `#203` `テレビ禁止`, directly preceding Lara's `#205` `で 出たのは窓からよ！`. |
| `#223` | `12:17` | `どんなお返しをすれば……` | `HIMEKA` | **Lara** | `specB_08`: Lara's awe-struck formal gratitude after `#222` `……おいしすぎるわ……`, answered by Himeka's `#224` `大ゲサやな なんもいらんで`. |
| `#245` | `13:16` | `どうして……どうして！！` | `LARA` | **Female TV Actor** | `specB_09a`: Processed TV-speaker melodramatic female voice overlapping Lara's dry-mic `#244` monologue. |
| `#255` | `13:43` | `ウウ〜〜〜〜` | `PRINCE IN MOVIE` | **Lara** | `specB_09a`: Lara's loud live-room wailing overlapping the TV sci-fi movie prince's `#254`/`#256`. |
| `#310` | `17:08` | `フハッ ハハハ…… ハハ……` | `MARI` | **Himeka** | `specB_10c`: Himeka bursting into released giggles after Mari's dry `#309` `明日から部活やねんで` (Mari stays completely deadpan). |
| `#339` | `18:44` | `あぁ……！` | `HIMEKA` | **Lara** | `specB_11b`, `specB_11z`, `specB_cue339_18m44s8/45s4.jpg`: Lara's radiant breathy gasp (`はぁぁっ！`) with closed eyes opening wide in joy at Mari's `#338` `うん`. |
| `#402` | `23:20` | `遅いで` | `LARA` | **Mari** | `specB_15`, `specB_15z1`: Recessed diegetic Kansai remark (`-で`) in Mari's flat register under Lara's `#401` narration. |
| `#413` | `23:46` | `全然帰ってこーへんねんもん` | `LISA` | **Mari** | `specB_15`: Recessed diegetic Kansai complaint (`こーへんねんもん`) in Mari's voice under Risa's `#412`/`#414` monologue. |

*(Note on `#342` `18:49` `ふふっ` [CSV `<BLANK>`]: `specB_11z` confirms this soft breathy giggle is **Lara** reacting to Himeka's parting `#340`–`#341`.)*

### 3.3 Confirmed `SUBTITLE_DIVERGENCE_SUSPECTED` Entries (`5` Cues)

Every discrepancy below was confirmed on lossless `-vn` PCM WAV playback; per protocol, the primary ABEMA SRT text layer is preserved verbatim and never silently overwritten:

| Flag & Cue | Calibrated `MM:SS` | Speaker | Verbatim ABEMA SRT | Audible Speech (Lossless WAV) | Severity & Analytical Impact |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`SUBTITLE_DIVERGENCE_SUSPECTED`** `#035` | `03:11` | Grace | `結局 何もしていないじゃないか` | `結局 なんにもしてないじゃないか` | **Moderate** (`specB_02a`): Emphatic colloquial `なんにも` + `い`-dropping `してない` makes Grace's exasperation sharper and more conversational than the textbook SRT spelling. |
| **`SUBTITLE_DIVERGENCE_SUSPECTED`** `#101` | `06:52` | Yoshiya | `あ～～～～クソッ` | `あぁクソッ` *(short, clipped)* | **Low–Moderate** (`specB_05`): Audible cue is a brisk, compact curse rather than an elongated four-wave groan. |
| **`SUBTITLE_DIVERGENCE_SUSPECTED`** `#113` | `07:22` | Yoshiya *(CSV `<BLANK>`)* | `あ ああ……` | `お…… お…… おお……` | **Moderate** (`specB_05`): Rounded `[o]` stammers convey stunned, flustered self-consciousness at Lara's sincere praise (`#112` `とってもすてきー`), acoustically distinct from flat `[a]`. |
| **`SUBTITLE_DIVERGENCE_SUSPECTED`** `#153` | `08:53` | Ouji *(CSV `HIMEKA`)* | `まな 行くわ` | **`ほな 行くわ`** | **HIGH** (`specB_06`): Clear `ほ`->`ま` caption corruption. Restoring audible `ほな 行くわ` exposes the exact Kansai parting pair with Himeka's `#154` `ほなね`, establishing their casual childhood-friend symmetry on first introduction. |
| **`SUBTITLE_DIVERGENCE_SUSPECTED`** `#238` | `12:56` | Himeka | `私 さっき ウソついた……` | `私 さき ウソついた……` | **Low–Moderate** (`specB_08`): Audibly non-geminate `さき` (without crisp stop closure `っ`), matching Himeka's soft, tear-brink Kansai/regional articulation. |

### 3.4 Explicitly Separated Categories: Verified Non-Divergences & Standard Orthographic Colloquialisms
- **Verified Non-Divergences (WAV matches ABEMA SRT verbatim)**:
  - `#057` (`04:17`, Mari, `specB_02c`): Audible `そう思ったんやけど……` matches SRT (`思った` realized softly, not dialectal `思た`).
  - `#134` (`08:06`, Yoshiya, `specB_05b`): Audible `……芸人やん` matches SRT verbatim.
  - `#224` (`12:18`, Himeka, `specB_08`): Audible `大ゲサやな なんもいらんで` matches SRT verbatim.
  - `#311` (`17:15`, Himeka, `specB_10c`): Audible `……ララちゃんごめん……やっぱり あたしも` matches SRT verbatim (including Himeka's shift from `私` to softer `あたし`).
- **Standard Japanese Orthographic Colloquialisms (Not Captions Errors)**:
  - Phonetic `いう` -> `ゆう` realization: `#006` `何か言った？` (`ゆった`, `specB_01`), `#012` `王子様って言えば` (`ゆえば`, `specB_01`), `#176` `何言うてんの!` (`なにゆうてんのー`, `specB_07a`), `#216` `言うてたのに......` (`ゆうてた`, `E04_seg2`).
  - Kansai monomoraic noun lengthening: `#012` `獣のような目 やろ` (audible `めーやろ`, `specB_01`) — natural Western Japanese phonological rule on 1-mora noun `目`, parallel to explicitly spelled `出ーへん` (`#107`) and `こーへん` (`#413`).

---

## 4. Japanese Dialect, Register & Lexical Architecture

### 4.1 Shiga / Kansai Regional Feature Inventory
Episode 04 systematically anchors its human schoolworld in authentic Shiga/Kansai speech (`滋賀弁`/`関西弁`), contrasting it starkly against Lara's storybook standard, Grace's archaic witch idiom, and Kota/Risa's courtly aquatic register:

| Linguistic Feature | E04 Attestations (Calibrated `MM:SS`, `#cue`, Speaker, Verbatim SRT) | Pragmatic / Sociolinguistic Function |
| :--- | :--- | :--- |
| **Copula `や` / `やねん` / `やねんで` / `やろ` / `やん` / `やわ` / `やから`** | `#012` `目 やろ` (Mari), `#041` `今回だけやからな!` (Mari), `#057` `思ったんやけど……` (Mari), `#059` `しまったんやろ……` (Mari), `#109` `せやで` (Yoshiya), `#120` `おもろいやん` (Girl), `#130` `おらんやろ` (Girl C), `#132`/`#134` `アイドルやん`/`芸人やん` (Yoshiya), `#138` `ええねん` (Girl B), `#159` `央士やねん` (Himeka), `#206` `一緒や！` (Mari), `#239` `好きやわ……` (Himeka), `#309` `部活やねんで` (Mari), `#316` `ほんまやから` (Ouji), `#324` `あんたやん` (Mari), `#353` `さすがや` (Mari), `#355` `お好み焼きや` (Mari) | Universal local baseline across Mari, Yoshiya, Himeka, Ouji, and classmates. Note Himeka's gentle explanatory `やねん`/`やわ` vs. Mari's blunt `や`/`やねんで`/`やん`. |
| **Negative `-へん` & `-んといて` (Prohibitive)** | `#073` `私に言わんといて わからへんから` (Mari), `#107` `一生滋賀から出ーへんし` (Yoshiya), `#137` `付き合えへんやん` (Yoshiya), `#218` `いかへんの ララ` (Mari), `#301` `好き勝手……言わんといて……` (Himeka), `#305` `しんきくさいカオせんといて` (Mari), `#413` `全然帰ってこーへんねんもん` (Mari) | Both everyday negation (`-へん` with Kansai vowel lengthening `出ーへん`/`こーへん`) and a crucial emotional motif (`-んといて`, see §4.3). |
| **Existential `おる` (Animate)** | `#103` `何でおんの` (Yoshiya), `#129` `学校におる……?` (Girl A), `#130` `おらんやろ` (Girl C), `#146` `ひめかちゃんがおるから` (Girl C), `#148` `2人 おるで` (Girl A), `#194` `仲良い関係でおれたらいいねん` (Himeka) | Consistent Western Japanese `おる` vs. Lara/Risa's standard `いる` (`#038` `居る`, `#061` `いる`, `#388` `居るの`, `#392` `居るの`). |
| **Negation `ちゃう` / `あかん`** | `#029`/`#260`/`#262` `あかん` (Mari), `#139` `ゴールちゃうしな` (Girl A), `#167` `ちゃうちゃう` (Himeka), `#186` `大したことちゃうで` (Himeka), `#200` `生徒ちゃうよな` (Himeka), `#330` `王子さま ちゃうしな` (Himeka), `#343` **`『あいつだけが王子様ちゃう』……`** (**Lara** quoting Himeka!) | `あかん` marks Mari's curt domestic boundary; `ちゃう` supplies the episode's key moment of Lara adopting local dialect (`#343`). |
| **Regional Lexical & Formulaic Markers** | `#053` `はよ行くでー!` (Mari), `#076` `何回聞くねん` (Mari), `#118` `ほんなら 任しとき!` (Yoshiya), `#119` `紹介したるわ！！` (Yoshiya), `#151` `来とるやんけ！` (Teacher), `#153` audible `ほな 行くわ` (Ouji), `#154`/`#217` `ほなね` (Himeka), `#174`/`#249` `おもろい` (Himeka/Mari), `#242` `しょうもな` (Mari), `#305` **`しんきくさい`** (Mari — classic Kansai "gloomy/stifling/boring"), `#362` **`じゃ……たのもかな`** (Mari — colloquial Kansai contraction of `頼もうかな`, affectionate reluctant delegation), `#402` `遅いで` & `#404` `目 腫れてんで` (Mari) | Grounded idiomatic density rather than caricature: `たのもかな`, `しんきくさい`, `ほな 行くわ`/`ほなね`, `目 腫れてんで`, and `来とるやんけ！` differentiate generation, gender, and intimacy cleanly across local speakers. |

### 4.2 Contrastive Character Register Map
- **Lara (`私` / `わたし`, feminine-storybook `わ` / `の` / `のよ` / `かしら` / `もの`)**: Markedly bookish, polite-earnest, non-regional standard (`#018` `何なのかしら……`, `#026` `そうしたいわ！`, `#038` `知らないんだもの！`, `#175` `婚約の契りはもう交わしているの?`). Shifts sharply into **archaic royal-daughter register** the instant Kota utters her father's name (`#370` `どうして お父さまの 名前を……`) and dips briefly into **adopted Kansai** when savoring Himeka's maxim (`#343` `『あいつだけが王子様ちゃう』……`).
- **Mari (`私` / `ウチ`, dry Kansai `や` / `で` / `ねん` / `あかん`)**: Terse, anti-romantic, clipped phrasing (`#029` `あかん`, `#031` `無理`, `#062` `知らん`, `#064` `うるさい`, `#242` `しょうもな`). Notably switches to polite **standard-leaning Japanese** (`#209` `もう連れてこないんで`) when briefly addressing non-intimate schoolmate Himeka, showing situational register control (`ウチ` / `私` vs. peer distance).
- **Himeka (`私` / `あたし`, warm soft Kansai `やねん` / `やわ` / `ほなね` / `で`)**: Gentler, rounder Kansai than Mari's; notably drops into **standard Japanese** in moments of vulnerability or polite address to Lara (`#273`–`#276` `ずっと好きじゃないフリ してた……`, `#279` `私と央士が結ばれることは ない`, `#311`–`#312` `やっぱり あたしも / 央士に 伝えなきゃって 思う……`, `#337` `……友達 でしょ？`, `#341` `またいつでも 会いに来てね`).
- **Ouji (calm youthful Kansai `わ` / `ほんまやから` / `なんは`)**: Economical, unforced local male speech (`#153` audible `ほな 行くわ`, `#219` `じゃあ 行こ`, `#316` `恋愛感情がなくても 大事なんは ほんまやから`).
- **Yoshiya (`俺`, energetic male Kansai `せやで` / `ほんなら 任しとき!` / `したるわ` / `やん`)**: Brash, generous, comic-straight-man energy (`tsukkomi` cadence in `#132`–`#137`).
- **Grace (archaic imperious witch register `お前` / plain imperatives `行け` / `するな` / `ぞ` / `さ` / `じゃないか`)**: Authoritative, gruff, ominous (`#023` `お前は何をやっている`, `#046` `余計なことを言うんじゃないぞ`, `#051` `舌をちょん切られたくなければな`, `#266` `声をもらっておくぞ`, `#270` `また 返してやるさ`). *(Note: E04 uses `私` at `#050` `私のことも`; `ワシ` does not appear in E04's dialogue witness.)*
- **Kota (courtly vassal `keigo`)**: Elevated honorifics and humble forms (`#364` `ララさま`, `#366` `本当に お久しぶりです ララさま……`, `#368` `あなた様とお会いしたことがあります……`, `#369` `海の守護者 ローワンさまの 城で……`, `#373` `あなたの姉君である / リサ様の命により 伺いました`, `#375` `ここには いらっしゃいません`). Explicitly flags his modern cover via `#372` `……今は コータと名乗っています`.
- **Risa (composed older-sister feminine standard `私` / `わ` / `のよ` / `だめ`, pivoting to cold solemnity)**: Uses gentle feminine sentence-final `わ`/`よ` (`#382` `本当に嬉しいわ`, `#389` `私もよ……でも 今はだめ`, `#395` `すぐにあなたに会いに行くわ`, `#410` `まちがいなく ララの声だったわ……`), yet drops to clipped contempt in `#099` (`……魔女め`) and stark gravity on `#396` (`特別なプリンセスである あなたに`) and `#416` (`でも……`).
- **Flashback Prince (`僕` / `僕たち`, gentle princely standard)**: Soft, warm, non-imperious (`#282` `名前は?`, `#284` `僕たち どこかで 出会っている気がするんだ`, `#285` `これって 運命なのかな──……`), contrasting sharply with the melodramatic TV movie prince (`#251` `わが星の100人のフィアンセが 待ってるんだ!`).

### 4.3 Structural Lexical Chains Across Episode 04

1. **`王子` / `央士` & `姫` / `ひめか` -> `#396` `プリンセス` (The Central Homophone & Loanword Pivot)**
   - Opens with Lara chanting `#001`–`#002` `おうじさま` (hiragana — fairytale concept) and `#005` `これが 王子さま……？` (mismatched onto gym-class/muscular imagery `#012`/`#014`).
   - Collides with real Shiga surnames/names at `08:29`–`09:13`: `#144` `守山央士?` -> Lara `#145` `王子!?` -> `#146` `ひめかちゃん` -> Lara `#147` `姫!?` -> `#149`–`#150` `王子と…… / 姫……!`, before Himeka punctures the fairytale illusion at `#159`–`#161` (`…… "おうじ" って 名前が央士やねん / 守山 央士 / それで 私が米原ひめか`).
   - Evolves from singular fairytale fate into plurality at `#330`–`#332` (`あいつだけが……王子さま ちゃうしな` / `新しい王子に出会えんのがっ`) and `#343`–`#347` (`『あいつだけが王子様ちゃう』……` / `自分だけの 王子さま`).
   - **Shattered in the post-ED climax (`#396`, `23:01`)**: After 395 cues built exclusively on Japanese `姫` (`ひめ`) / `ひめか`, Risa introduces the **lone English loanword `プリンセス`** (`特別なプリンセスである あなたに`) at the exact millisecond the telephone bandpass filter drops out — linguistically alienating Lara from the warm domestic `姫`/`王子` world she just learned to inhabit.
2. **The `-んといて` Prohibitive Triad (`#073` -> `#301` -> `#305`)**
   - `#073` (`04:55`, Mari): `私に言わんといて わからへんから` — defensive wall against Lara's "true love" talk.
   - `#301` (`16:46`, Himeka, after a `7.01s` silence): `好き勝手……言わんといて……` — wounded echo of Mari's exact verb `言わんといて`, rejecting Lara's projection of her past regret onto Himeka.
   - `#305` (`16:59`, Mari): `ウチの部室の前でしんきくさいカオせんといて` — comic third iteration that intentionally breaks the heavy stalemate (`せんといて`) and unlocks Himeka's laughter (`#310`) and courage (`#311`–`#312`).
3. **The `任せて!` Trust Redemption Arc (`#047`/`#049` -> `#361`)**
   - `#047` (`03:46`) & `#049` (`03:50`): Lara chirps `任せて!` twice to Grace in anxious, over-eager compliance right before Grace silences her with the `#051` tongue-cutting threat (`舌をちょん切られたくなければな`).
   - `#361` (`19:29`): Inside the HEIWADO supermarket, Mari hesitates (`#360` `……できる?`), Lara responds with a bright, unburdened **`任せて!`**, and Mari yields with warm Kansai trust (`#362` `じゃ……たのもかな`) — redeeming the exact phrase from coerced obedience into chosen friendship.
4. **The Parting Symmetry `ほな 行くわ` / `ほなね` (`#153`–`#154`, `#217`)**
   - Restoring audible `#153` `ほな 行くわ` (Ouji, misprinted `まな` in SRT) reveals the reciprocal Kansai cadence with Himeka's `#154` `ほなね`, later echoed wistfully when Himeka chases after Ouji at `#217` (`声 かけてくるわ 今日は ほなね`).
5. **The Past-Tense Wound `思ってた` (`#290`–`#291`)**
   - Lara's `#288`–`#290` (`言葉がなくても / 私たちは 通じ合えてる…… / そう 思ってた……`) pivots the entire flashback from bliss to catastrophe on a single past-progressive verb; Himeka's hushed echo `#291` (`……思ってた……?`) isolates the exact grammatical marker of loss.
6. **The Mermaid Domestic Pun `クマノミ` / `お好み` (`#355`–`#357`)**
   - Mari `#355` `今晩はお好み焼きや` -> Lara `#356` `クマノミ?` (clownfish — acoustic misparsing of `おこのみ` into marine fauna `くまのみ`) -> Mari `#357` deadpan `お好み`.
7. **The Structural Mirror Monologues (`#399`–`#400` vs. `#410`–`#416`)**
   - Lara (`23:14`–`23:18`, `#399`–`#400`): `……それは / 間違いなくお姉ちゃんの声だった` -> `#405` `この日は 嬉しいことばかりだった` -> `#409` `お姉ちゃんが 生きてる!`
   - Risa (`23:40`–`23:53`, `#410`, `#412`, `#414`, `#416`): `まちがいなく ララの声だったわ……` -> `彼女は たしかに / 私の愛する 妹……` -> **`でも……`**
   - Near-identical syntax (`間違いなく [X] の声だった[わ]`) splits into opposite emotional trajectories: Lara's ecstatic affirmation vs. Risa's chilling adversative `でも……`.

---

## 5. Character Vocal Baselines, Within-Character Shifts, Interlocutor Matrices & Alternative Explanations

*Methodological note: Vocal descriptions below compare audible delivery shifts against each character's own within-episode baseline without equating perceptual impressions to acoustic measurements or fabricating unmeasured Hz/ms metrics.*

### 5.1 Lara (`ララ`)
- **Within-Character Baseline**: Clear, airy, forward-placed youthful timbre; buoyant rising pitch contours on questions (`#005`, `#011`, `#013`), earnest unguarded projection, crisp standard Japanese articulation.
- **Interlocutor Matrix**:
  - *To Mari*: Playfully persistent, pleading (`#028`–`#034` escalating whisper-nagging `まり！` -> `……がっこう……`), quick-reflex comic panic (`#091` `一生!?`, `#204` `えっ`), gradually relaxed domestic banter (`#350` `だめ`, `#352` `最高よ`, `#361` `任せて!`).
  - *To Grace*: Submissive, hurried self-justification (`#024` `勉強のために……!`), tight over-bright compliance (`#047`/`#049` `任せて!`), then frozen silence (`4.94s`) broken only by a terrified intake gasp (`#052` `は……!!`).
  - *To Yoshiya*: Utterly earnest, unironic admiration (`#108` `固い 決意なのね`, `#110` `すてきね`, `#112` `とってもすてきー`), flattening Yoshiya's bravado simply by taking it literally.
  - *To Himeka*: Begins starry-eyed and breathless (`#156`–`#158`, `#162`), drops into startlingly hushed fatalism on the rooftop (`#197` `……そんなの 無理よ`, `#199` `いつか必ず終わりがくるの……絶対`), reaches tear-choked urgency during her confession/plea (`#294`–`#300`), then erupts into uninhibited sympathetic bawling (`#319`–`#323`).
  - *To Kota & Risa*: Suspicious hesitation (`#365` `あなたは……？`), abrupt royal-register shock (`#370` `お父さま`), fragile tear-cracked whisper (`#379` `お姉 ちゃん......`), overflowing breathless weeping on the phone (`#380`, `#383`–`#384`, `#388`), and a sharp, abandoned cry on disconnect (`#397` `お姉ちゃん!`).
- **Key Within-Character Shift & Alternative Explanations (`#197`–`#199`, `11:03`–`11:10`, `specB_07b`)**: Lara's voice drops sharply in brightness, pace, and breath support (`……そんなの 無理よ` / `いつか必ず終わりがくるの……絶対`), shedding her bright fairytale melody.
  - *Primary explanation*: Involuntary resurfacing of her own unresolved loss of the flashback Prince (later explicitly narrated at `#287`–`#300`).
  - *Alternative explanation*: Literal-minded observation of temporal impermanence (echoing her earlier confusion over earthly customs) delivered without social tact, which Himeka hears as uncanny adult bleakness rather than malice — triggering Himeka's immediate suspicion `#200` (`ぜったいウチの生徒ちゃうよな`).

### 5.2 Mari (`茉里` `[EN-META READING]`)
- **Within-Character Baseline**: Low-energy, level-contour, economical Kansai delivery; minimal vocal ornamentation, crisp consonant closures on curt refusals (`#029` `あかん`, `#031` `無理`, `#062` `知らん`, `#242` `しょうもな`).
- **Interlocutor Matrix**:
  - *To Lara*: Blunt exasperation (`#067` `それ以上しゃべったら 置いていく`, `#078` `あんたの方がおかしい`, `#090` `一生テレビ禁止`), softening subtly into quiet protectiveness (`#324` `泣いてんの あんたやん`, `#348`–`#353` grocery teamwork, `#362` `じゃ……たのもかな`, `#404` `目 腫れてんで`).
  - *To Himeka*: Guarded, slightly more formal/clipped at first meeting (`#209` `もう連れてこないんで`, `#211` `石山`), dryly unsentimental at the clubroom (`#305` `しんきくさいカオせんといて`), then notably vulnerable in the `12.71s` pause before `#338` `うん`.
- **Key Within-Character Shift & Alternative Explanations (`#338`, `18:43`, `specB_11b`)**: After Himeka asks `#337` `……友達 でしょ？`, Mari holds `12.71s` of silence before emitting a remarkably soft, unguarded, single-mora **`うん`** with none of her habitual clipped dryness.
  - *Primary explanation*: Genuine emotional lowering of defenses — acknowledging Lara as a friend aloud for the first time.
  - *Alternative explanation*: Social awkwardness under direct peer questioning by Himeka (who framed it as a leading confirmation `でしょ？`), making minimal assent `うん` the lowest-friction exit while still sincerely felt — both accounts remain consistent with Mari's visibly recessed care at `#402`/`#404`.

### 5.3 Himeka (`米原ひめか`)
- **Within-Character Baseline**: Warm, easygoing, melodious mid-register Kansai; quick friendly laughter (`#176` `あはは 何言うてんの!`, `#227` `はは……何の学びよ`), relaxed cadence.
- **Within-Character Shifts & Alternative Explanations**:
  1. *Flustered denial (`#176`–`#177`, `09:51`–`09:57`, `specB_07a`)*: Laugh (`あはは`) runs slightly bright and brisk before trailing downward on `ただの幼馴染やから……`. Could reflect embarrassed concealment of romantic feelings (confirmed at `#238`–`#239`) OR genuine amusement at Lara's archaic phrasing `婚約の契り` (`#175`) turning awkward once Lara asks bluntly `#179` `愛し合って いないということ？`.
  2. *Lakeside confession (`#236`–`#239`, `12:53`–`13:04`, `specB_08`)*: After a `3.94s` silence, emits a fragile breathy exhale-laugh (`……ハハ……`) and thin, low-volume standard-to-Kansai admission (`私 さき ウソついた…… / やっぱり……央士のこと……好きやわ……`), dropping all cheerful projection.
  3. *Wounded snap (`#301`, `16:46`, `specB_10b`)*: Following a `7.01s` silence after Lara's plea, Himeka's `好き勝手……言わんといて……` tightens with suppressed resentment — either defensive anger at an outsider meddling in a lifelong bond, or acute fear that saying it aloud will confirm the rejection she anticipates (`#274` `関係が壊れる気がして`).
  4. *Post-rejection resolve (`#330`–`#332`, `18:01`–`18:13`, `specB_11a`)*: Trembling breath and tight glottal stops (`出会えんのがっ` / `楽しみやっ`) betray tear-holding effort beneath resilient phrasing — a classic divergence between brave literal semantics ("I'm looking forward to meeting a new prince!") and audibly strained vocal control.

### 5.4 Ouji (`守山央士`), Yoshiya (`祥弥` `[EN-META READING]`), Grace (`グレイス`), Kota (`コータ`), Risa (`リサ`), Flashback Prince (`王子`)
- **Ouji**: Baseline is breezy, unhurried male Kansai (`#153` audible `ほな 行くわ`, `#219` `じゃあ 行こ`). At `#313`–`#318` (`17:24`–`17:37`, `specB_11a`), his delivery drops to a hushed, careful, soft-breathed murmur (`ひめかは 家族みたいで……` / `大事なんは ほんまやから` / `だから......ひめか......`) — either tender guilt over hurting a lifelong friend, or conflict-avoidant reluctance to deliver an explicit refusal cleanly.
- **Yoshiya**: High-energy, broad-projected male Kansai baseline (`#106` `ええねんええねん`, `#119` `紹介したるわ！！`) with crisp deadpan comedic drop on his `tsukkomi` triad (`#132`/`#134`/`#136`). Shifts abruptly at `#111`/`#113` (`すてき……？` -> audible `お…… お…… おお……`) into hushed, stammering fluster when praised sincerely — alternatively read as sudden teen bashfulness or stunned cognitive dissonance at having truancy reframed as noble conviction.
- **Grace**: Deep, gravelly, commanding baseline (`#022`–`#025`, `#035`). Tightens into slow, menacing quiet at `#050`–`#051` (`舌をちょん切られたくなければな`) and resonant, cavernous underwater reverb at `#264`–`#271` (`声をもらっておくぞ` / `いつかな`), where the warm-sounding filler `なあに` (`#270`) is rendered ominously patronizing by slow pacing and low chest timbre.
- **Kota**: Measured, poised, hushed polite register (`#093` `……はい 見つかりました`, `#098` `ララ様には 人間の脚が`), sustaining calm solemnity throughout `#364`–`#377` even when delivering shocking revelations. Subtle hesitation pauses (`#097` `……それが……`, `#376` `しかし......`) can signal dutiful deference to a superior's distress OR uneasy awareness of Risa's concealed agenda.
- **Risa**: Starts in low, composed, silky calm in the car (`#092`, `#094`–`#096`) with one sharp hissed drop into venom (`#099` `……魔女め`). On the telephone (`#378`, `#381`–`#395`), adopts a warm, trembling, soothing older-sister timbre; then executes the episode's starkest **timbre + acoustic processing shift at `#396`** (`特別なプリンセスである あなたに` — dry, close, cooler, heavier), culminating in quiet restrained finality (`#410`–`#416` `でも……`) shattered by her uncaptioned teeth-clenched distress sound (`23:54.2`). Alternative explanation for `#396`–`23:54`: rather than pure malice toward Lara, the shift can equally encode fierce protective dread or agonized conflict over what Lara's "special princess" status entails — her tears/clenched jaw at `23:54.2` plus `#414` `私の愛する 妹……` keep the pragmatic motive deliberately ambiguous.
- **Flashback Prince**: Warm, luminous, soft-spoken standard Japanese (`#282`–`#285`), intentionally unhurried and intimate so that his `#285` `これって 運命なのかな──……` feels genuinely tender rather than theatrical, sharpening the tragedy of Lara's silent `#282`->`#283` inability to answer.

---

## 6. Pragmatic Force vs. Literal Wording, Comic Timing, Turn-Taking & Multi-Track Overlaps

1. **Cold Open Semantic Cross-Wiring (`#001`–`#016`, `00:03`–`00:44`, `specB_01`)**:
   - Rapid alternating call-and-response (`#011` Lara `透き通るような 目？` -> `#012` Mari `獣のような目 やろ` -> `#013` Lara `サラサラの髪？` -> `#014` Mari `ムキムキの 体`) derives its punch from crisp zero-gap overlap (`00:29.79`->`00:29.86`, `00:36.03`->`00:36.03`) and completely opposite referents (fairytale romance vs. Mari's boxing/combat framing), capped by Yoshiya's lazy narcissistic intrusion `#015` (`おれの……話ー…？`) with a drawn-out upward lilt.
2. **Escalating Nagging Montage Compression (`#028`–`#034`, `02:57`–`03:10`, `specB_02a`)**:
   - Four rapid Lara-Mari exchanges compress turn lengths and drop Lara's vocal energy from bright pleading (`#028` `まり！学校に連れていって！`) down to a ghostly dying whisper (`#034` `……がっこう……`) against Mari's accelerating staccato dismissals (`あかん` -> `無理` -> `うっさい`).
3. **Bench Sincerity Irony (`#105`–`#114`, `07:03`–`07:27`, `specB_05`)**:
   - Yoshiya delivers `#107` `一生滋賀から出ーへんし` as throwaway slacker bravado; Lara's completely unironic, warm praise (`#108` `固い 決意なのね`, `#112` `信念があるってことでしょ？ / とってもすてきー`) converts casual truancy into philosophical nobility, short-circuiting Yoshiya's turn-taking into `#113` stammering (`お…… お…… おお……`) and a loud topic-change escape (`#114` `そ それで 何しに来たんやっけ!`).
4. **Triple-Beat `推し` `Tsukkomi` (`#131`–`#143`, `08:01`–`08:29`, `specB_05b`)**:
   - Classic Kansai rhythm: three girls reveal phones (`#131` `これは?`, `#133` `これ 私の王子さま`, `#135` `私の推し`) met by Yoshiya's three progressively deflated deadpan drops (`#132` `……アイドルやん` -> `#134` `……芸人やん` -> `#136` trailing disbelief `……Vチューバー……`, dropping even `やん` on the third beat for maximum comic exhaustion). Notice also his comic boomerang `#128` `そう！……俺でもいいけど！` and `#143` `俺でもいいけど!` — completely ignored by all three girls both times.
5. **Triple-Track TV Comedy Overlap (`#240`–`#256`, `13:09`–`13:50`, `specB_09a`)**:
   - Three distinct acoustic planes collide simultaneously:
     1. *TV speaker plane (band-limited, melodramatic)*: `#240`–`#241`, `#243`, `#245` (`どうして……どうして！！`, misattributed to `LARA` in CSV), then sci-fi movie `#250`–`#254`, `#256`.
     2. *Lara foreground (dry room mic, hyper-earnest weeping)*: `#244` (`王子さまに愛される者と 愛されない者がいる……`), `#246` (`ウウ〜〜〜`), `#247`, `#255` (`ウウ〜〜〜〜`, misattributed to `PRINCE IN MOVIE` in CSV).
     3. *Mari foreground (dry room mic, bone-dry Kansai deflation)*: `#242` `しょうもな` cutting straight across the soap opera, `#248`–`#249` `その感受性やと / 何見てもおもろいな`.
6. **Mari's Deadpan Melodrama Deflation (`#302`–`#312`, `16:51`–`17:22`, `specB_10c`)**:
   - Following `#301`'s raw clash (`好き勝手……言わんといて……`), Mari's completely flat `#302` `ハナシ 終わった?`, `#305` `しんきくさいカオせんといて`, `#307` `縁起わるい……`, and `#309` `明日から部活やねんで` refuse emotional escalation. The literal complaint is self-centered (her clubroom luck), yet its **performed pragmatic force** is comedic relief that dissolves the impasse, causing Himeka to break into `#310` laughter (`フハッ ハハハ…… ハハ……`) and decide to confess (`#311`–`#312`).
7. **Whisper-to-Bawling Smash-Cut (`#318`–`#324`, `17:35`–`17:49`, `specB_11a`)**:
   - Ouji's fragile sunset whisper `#318` (`だから......ひめか......`) ends at `17:37.22`; just `0.06s` later (`17:37.28`), the track smash-cuts straight into Lara's loud, wet sobbing (`#319`–`#321` `ヴヴッ` / `ウッウゥ～` / `ウッウッ......ウウーーー`), setting up the ironic reversal where Lara tells dry-eyed Himeka `#323` `思いっきり......ウッ 泣いて いいのよ......` and Mari deadpans `#324` `泣いてんの あんたやん`.
8. **Ending Dual-Overlap Mirror Monologues & Pragmatic Deception (`#392`, `#396`, `#398`–`#416`, `22:49`–`23:59`, `specB_14`, `specB_15`, `specB_15z1`, `specB_15z2`)**:
   - **Deception exposed by sound & space**: Risa's tender phone claim `#392` `とても遠い所に居るの……` ("I am still very far away") is undercut acoustically at `#396` (bandpass drop) and exposed as a literal falsehood at `23:55` when her car horn blares from the very HEIWADO parking lot Lara just left (`specB_outro_23m55s5.jpg`).
   - **Dual recessed diegetic overlaps**:
     - *Overlap 1 (`23:19`–`23:25`, `specB_15z1`)*: Under Lara's glowing past-tense monologue `#401`/`#403`, Mari speaks recessed Kansai `#402` `遅いで` (CSV wrongly `LARA`) and `#404` `目 腫れてんで` — revealing that Mari noticed Lara's tear-swollen eyes right away.
     - *Overlap 2 (`23:44`–`23:51`, `specB_15`)*: Under Risa's chilling monologue `#412`/`#414`, joyful muffled room/walking chatter between Lara (`#411` `ちゃんと買えたわよ`, `#415` `それが あのね……`) and Mari (`#413` `全然帰ってこーへんねんもん`, CSV wrongly `LISA`) plays as an innocent domestic counterpoint right before Risa's `#416` `でも……` and the car horn sever it.

---

## 7. Nonverbal Vocalizations, Acoustic Processing & Programmatically Measured Silences

### 7.1 High-Leverage Nonverbal & Uncaptioned Vocalizations
- **Lara's stomach growl (`#003`, `00:08`, `ぐ〜〜〜`, CSV `<BLANK>`)**: Grounds her fairytale contemplation in comic physical appetite (`specB_01`).
- **Lara's silent freeze & wake-up gasp (`#052`, `04:04`, `は……!!`, CSV `<BLANK>`)**: Sharp startled inhalation snapping her out of the `4.94s` shock freeze after Grace's `#051` tongue-cutting threat (`specB_02b`).
- **Grace's underwater voice-severing FX (`14:39`–`14:42`, uncaptioned, `specB_09b`)**: Following `#271` `いつかな`, underwater bubbles swell and a crisp metallic snip cuts through the soundscape alongside Lara's soft uncaptioned breath/gasp.
- **Lara's mute carriage struggle (`15:25`–`15:32`, uncaptioned, `specB_10a`)**: Across the `7.11s` gap between the Prince's `#282` (`名前は?`) and `#283` (`なんだか`), Lara produces **uncaptioned, strained, voiceless air-only mouth/breath efforts** (soft unvoiced exhalations trying and failing to form a name), giving acoustic body to Grace's voice theft without a single captioned syllable.
- **Lara's radiant gasp & soft giggle (`#339` `18:44` `あぁ……！` [CSV wrongly `HIMEKA`] & `#342` `18:49` `ふふっ` [CSV `<BLANK>`], `specB_11z`)**: Acoustic payoff of the `12.71s` friendship pause.
- **Risa's uncaptioned teeth-clenched distress vocalization + blaring horn (`23:54.2`–`23:59`, uncaptioned, `specB_15z2`, `specB_outro_23m54s2/55s5.jpg`)**: Roughly `1.1s` after `#416` (`でも……`) ends, Risa clenches her jaw and emits a sharp, strangled, uncaptioned guttural gasp-hiss (`くっ… / はっ…`) immediately severed at `~23:54.9` by a sustained blaring car horn that carries to black/silence.

### 7.2 Acoustic Processing & Spatial Sound Design
1. **Underwater Voice-Taking Reverb (`#264`–`#271`, `14:14`–`14:39`, `specB_09b`)**: Heavy cavernous/submerged reverb bathes Grace's voice and Lara's echoed `#267` `声……`, contrasting against the dry, intimate bedroom whisper of `#257`–`#263` immediately before.
2. **Diegetic TV Band-Limiting (`#240`–`#256`, `13:09`–`13:50`, `specB_09a`)**: Clear speaker-emulation EQ separates TV actors cleanly from Lara and Mari's full-range living-room dialogue, allowing rapid three-way overlaps without speech-stream confusion.
3. **HEIWADO Regional Supermarket Jingle (`18:53`–`19:39`, `specB_12`)**: Cheerful upbeat Shiga supermarket background jingle (`かけっこ とびっこ…`) runs diegetically beneath `#343`–`#363`, anchoring Lara's adoption of Kansai (`#343`) and `任せて!` (`#361`) inside concrete everyday Shiga soundspace.
4. **Telephone Bandpass Filter & Instantaneous Filter Drop (`#378` `20:43`, `#381`–`#396` `22:22`–`23:05`, `specB_13`, `specB_14`)**: Risa speaks through narrow-band telephone filtering from `#378` through `#395`. At **`#396` (`23:01.51`, `特別なプリンセスである あなたに`)**, the telephone EQ **vanishes instantaneously**, snapping to full-bandwidth, close-mic, resonant presence before a crisp call-disconnect click drops into dead air ahead of Lara's `#397` (`お姉ちゃん!`).
5. **Recessed Room/Walking Plane (`#402`, `#404`, `#411`, `#413`, `#415`, `23:20`–`23:51`, `specB_15`, `specB_15z1`)**: Diegetic conversation between Lara and Mari is pulled back in level and mildly diffused behind foreground narration/monologue, layering domestic warmth physically beneath psychological foreboding.

### 7.3 Programmatically Verified Cue-Gap Silence Table (Deterministic SRT & CSV Values)

| Boundary | Calibrated CSV Window | Exact CSV Gap | Exact SRT Gap | Audible Content & Dramatic Function |
| :--- | :--- | :--- | :--- | :--- |
| `#051` -> `#052` | `03:59.46` -> `04:04.40` | **`4.94s`** | `4.94s` | Tense frozen silence after Grace's tongue-cutting threat, broken by Lara's `#052` wake-up gasp (`specB_02b`). |
| `#235` -> `#236` | `12:49.06` -> `12:53.00` | **`3.94s`** | `3.94s` | Lakeside stillness after Lara's cut-off `ねぇ ひめかちゃ……` before Himeka breaks into `#236` `……ハハ……` (`specB_08`). |
| `#263` -> `#264` | `14:05.64` -> `14:14.81` | **`9.17s`** | `9.18s` | Quiet bedroom transition into submerged underwater flashback (`specB_09b`). |
| `#282` -> `#283` | `15:25.58` -> `15:32.69` | **`7.11s`** | `7.11s` | Carriage stillness containing Lara's **uncaptioned voiceless breath attempts** to answer `名前は?` (`specB_10a`). |
| `#300` -> `#301` | `16:39.26` -> `16:46.27` | **`7.01s`** | `7.01s` | Heavy confrontation pause after Lara's tearful plea before Himeka snaps `#301` `好き勝手……言わんといて……` (`specB_10b`). |
| `#318` -> `#319` | `17:37.22` -> `17:37.28` | **`0.06s`** | `0.07s` | Near-zero smash-cut from Ouji's sunset whisper straight into Lara's loud sobbing (`specB_11a`). |
| `#337` -> `#338` | `18:30.94` -> `18:43.65` | **`12.71s`** | `12.71s` | Episode's longest dramatic dialogue pause: soft acoustic guitar holds the air after Himeka's `……友達 でしょ？` until Mari yields `#338` `うん` (`specB_11b`). |
| `#364` -> `#365` | `19:53.96` -> `20:01.09` | **`7.13s`** | `7.14s` | Night-street freeze after Kota's low `ララさま` before Lara turns with `#365` `あなたは……？` (`specB_13`). |
| `#377` -> `#378` | `20:40.93` -> `20:43.70` | **`2.77s`** | `2.77s` | Phone-handover beat before Risa's bandpass-filtered `#378` `.....ララ` (`specB_13`). |
| `#378` -> `#379` | `20:44.83` -> `20:46.64` | **`1.81s`** | `1.80s` | Stunned gasp beat before Lara's tear-cracked `#379` `お姉 ちゃん......` (`specB_13`). |
| `#396` -> `#397` | `23:05.15` -> `23:06.75` | **`1.60s`** | `1.60s` | Call-disconnect click & dead air following Risa's dry-mic `#396` `プリンセス`, broken by Lara's `#397` `お姉ちゃん!` (`specB_14`). |
| `#397` -> `#398` | `23:08.25` -> `23:12.19` | **`3.94s`** | `3.94s` | Trailing soft breath into Mari's off-screen `#398` `ララ!` (`specB_14`/`specB_15`). |
| `#409` -> `#410` | `23:37.31` -> `23:40.65` | **`3.34s`** | `3.34s` | Musical drop from Lara's ecstatic `#409` `お姉ちゃんが 生きてる!` into Risa's cold mirror `#410` (`specB_15`). |
| `#416` -> End | `23:53.09` -> `24:01.00` | **`~7.91s`** | `~7.73s` | Contains Risa's uncaptioned teeth-clenched distress vocalization (`~23:54.2`) cleaved by the blaring HEIWADO car horn (`~23:54.9`) into blackout (`specB_15z2`). |

---

## 8. Chronological Scene-by-Scene High-Precision Cue Ledger

| Scene & Span | Calibrated `MM:SS` | Cue | Verified Speaker | Verbatim ABEMA SRT Japanese | Linguistic / Vocal Performance Audit Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Cold Open: Prince Concept** (`00:03`–`00:53`) | `00:03` | `#001` | Lara | `おうじさま` | Soft dreamy chant; hiragana fairytale register (`specB_01`). |
| | `00:08` | `#003` | Lara *(CSV `<BLANK>`)* | `ぐ〜〜〜` | Stomach growl puncturing romantic reverie. |
| | `00:29` | `#012` | Mari | `は？王子様って言えば 獣のような目 やろ` | Crisp zero-gap undercut; phonetic `ゆえば` + Kansai lengthening `めーやろ` + `やろ`. |
| | `00:37` | `#015` | Yoshiya | `おれの……話ー…？` | Lazy upward lilt; comic self-insertion. |
| | `00:50` | `#018` | Lara | `何なのかしら……` | Storybook feminine `かしら`; puzzled falling cadence. |
| **2. Living Room & School Nagging** (`02:30`–`04:07`) | `02:44` | `#023` | Grace *(CSV `GON (GRACE)`)* | `お前は何をやっている` | Gruff witch authority (`お前`); unvoiced `GON` leak in CSV. |
| | `02:57`–`03:08` | `#028`–`#034` | Lara / Mari *(CSV `SIGN`)* | `まり！学校に連れていって！` / `あかん` … `……がっこう……` | Accelerating montage; Lara drops from bright plea to dying whisper (`specB_02a`). |
| | `03:11` | `#035` | Grace | `結局 何もしていないじゃないか` | **`SUBTITLE_DIVERGENCE_SUSPECTED`**: audible `なんにもしてないじゃないか`. |
| | `03:46`/`03:50` | `#047`/`#049` | Lara | `任せて!` | Over-bright anxious compliance; sets up `#361` redemption (`specB_02b`). |
| | `03:55` | `#051` | Grace | `……あの時のように / 舌をちょん切られたくなければな` | Low menacing cadence -> `4.94s` freeze -> Lara's `#052` gasp `は……!!`. |
| **3. Rainy Commute & Clubroom** (`04:08`–`06:16`) | `04:17` | `#057` | Mari *(CSV `SIGN`)* | `そう思ったんやけど……` | Verified non-divergence (`specB_02c`); resigned Kansai narration. |
| | `04:55` | `#073` | Mari | `私に言わんといて わからへんから` | First `-んといて` prohibition; guarded defensive wall (`specB_03`). |
| | `05:28` | `#081` | Lara *(CSV `WALLA STUDENTS`)* | `……まりーー……` | Confirmed CSV misattribution; solo Lara calling in hallway (`specB_03b`). |
| | `06:11` | `#090` | Mari | `ここ越えたら 一生テレビ禁止` | Deadpan threat -> Lara's high panicked `#091` `一生!?`. |
| **4. Car Interlude: Risa & Kota** (`06:17`–`06:47`) | `06:19` | `#093` | Kota *(CSV `SIGN`)* | `……はい 見つかりました` | Calm subordinate `keigo`; poised low delivery (`specB_04`). |
| | `06:45` | `#099` | Risa *(CSV `LISA`)* | `……魔女め` | Sudden venomous drop from serene baseline; unvoiced `LISA` spelling in CSV. |
| **5. Bench & Hallway `推し` Banter** (`06:49`–`08:49`) | `06:52` | `#101` | Yoshiya | `あ～～～～クソッ` | **`SUBTITLE_DIVERGENCE_SUSPECTED`**: audible clipped `あぁクソッ` (`specB_05`). |
| | `07:09` | `#107` | Yoshiya | `一生滋賀から出ーへんし` | Local Shiga pride; Kansai lengthening `出ーへん`. |
| | `07:16` | `#112` | Lara | `信念があるってことでしょ？ / とってもすてきー` | Sincere reframing that short-circuits Yoshiya into `#113`. |
| | `07:22` | `#113` | Yoshiya *(CSV `<BLANK>`)* | `あ ああ……` | **`SUBTITLE_DIVERGENCE_SUSPECTED`**: audible rounded `お…… お…… おお……`. |
| | `07:40` | `#120` | Female Student *(CSV `YOSHIYA`)* | `めっちゃおもろいやん` | Confirmed CSV misattribution; off-screen girl overlapping `#121` (`specB_05b`). |
| | `08:03`–`08:11` | `#132`/`#134`/`#136` | Yoshiya | `……アイドルやん` / `……芸人やん` / `……Vチューバー……` | Three-beat `tsukkomi` deflation; `#134` verified non-divergence. |
| | `08:29`–`08:37` | `#144`–`#147` | Girl B/C & Lara | `守山央士?` / `王子!?` / `ひめかちゃんがおるから` / `姫!?` | Core `王子`/`央士` & `姫`/`ひめか` homophone launch (`specB_06`). |
| **6. Teacher Chase & Meeting Himeka** (`08:51`–`11:58`) | `08:51` | `#151`–`#152` | Teacher / Yoshiya | `大津！お前来とるやんけ！` / `うっ！！やばっ！！` | Voices `大津`; CSV leaks `MIZUGUCHI` and misattributes `#152` (`specB_06`). |
| | `08:53`–`08:54` | `#153`–`#154` | Ouji *(CSV `HIMEKA`)* / Himeka | `まな 行くわ` / `ほなね` | **`SUBTITLE_DIVERGENCE_SUSPECTED`** + CSV misattribution: audible **`ほな 行くわ`** mirrors `#154` `ほなね`. |
| | `08:58` | `#156` | Lara *(CSV `HIMEKA`)* | `……あなた……` | Confirmed CSV misattribution via `specB_06` + `specB_cue156_*.jpg`. |
| | `09:05`–`09:13` | `#159`–`#161` | Himeka *(CSV `SIGN` on `#159`–`#160`)* | `…… "おうじ" って 名前が央士やねん` / `守山 央士` / `それで 私が米原ひめか` | Full voiced Shiga-municipality names; casual Kansai demystification. |
| | `09:47`–`09:54` | `#175`–`#176` | Lara / Himeka | `婚約の契りはもう交わしているの?` / `あはは 何言うてんの!` | Archaic storybook phrasing triggers bright flustered laughter (`specB_07a`). |
| | `10:56`–`11:10` | `#195`–`#199` | Lara / Himeka | `ずっと……今みたいに？` … `……そんなの 無理よ` / `いつか必ず終わりがくるの……絶対` | `#195` misattributed to `HIMEKA`; Lara's sudden fatalistic drop (`specB_07b`). |
| | `11:22` | `#204` | Lara *(CSV `MARI`)* | `えっ` | Confirmed CSV misattribution reacting to Mari's `#203` `テレビ禁止`. |
| **7. Lakeside Snack & Confession** (`12:14`–`13:04`) | `12:17`–`12:18` | `#223`–`#224` | Lara *(CSV `HIMEKA`)* / Himeka | `どんなお返しをすれば……` / `大ゲサやな なんもいらんで` | `#223` misattributed to `HIMEKA`; `#224` verified non-divergence (`specB_08`). |
| | `12:56`–`13:04` | `#238`–`#239` | Himeka | `私 さっき ウソついた……` / `やっぱり……央士のこと……好きやわ……` | **`SUBTITLE_DIVERGENCE_SUSPECTED`** on `#238` (audible non-geminate `さき`); tear-brink quiet Kansai `やわ`. |
| **8. TV Comedy & Underwater Flashback** (`13:09`–`14:43`) | `13:15`–`13:19` | `#244`–`#245` | Lara / Female TV Actor *(CSV `LARA`)* | `王子さまに愛される者と 愛されない者がいる……` / `どうして……どうして！！` | Triple-track overlap; `#245` misattributed to `LARA` (`specB_09a`). |
| | `13:43` | `#255` | Lara *(CSV `PRINCE IN MOVIE`)* | `ウウ〜〜〜〜` | Confirmed CSV misattribution; live room crying over movie audio. |
| | `14:20`–`14:39` | `#266`–`#271` | Grace / Lara | `ただしその前に……声をもらっておくぞ` … `いつかな` | Submerged reverb + uncaptioned snip FX (`specB_09b`). |
| **9. Carriage Flashback, Plea & Deflation** (`14:51`–`17:22`) | `15:24`–`15:38` | `#282`–`#285` | Prince *(CSV `NIKOLAI`)* | `名前は?` … `これって 運命なのかな──……` | Unvoiced `NIKOLAI` leak; `7.11s` gap holds Lara's uncaptioned mute-breath efforts (`specB_10a`). |
| | `15:54`–`15:59` | `#290`–`#291` | Lara / Himeka | `そう 思ってた……` / `……思ってた……?` | Past-progressive pivot of loss. |
| | `16:46` | `#301` | Himeka | `好き勝手……言わんといて……` | Second `-んといて` after `7.01s` tension pause (`specB_10b`). |
| | `16:59`–`17:14` | `#305`–`#310` | Mari / Himeka *(CSV `MARI` on `#310`)* | `ウチの部室の前でしんきくさいカオせんといて` … `フハッ ハハハ…… ハハ……` | Third `-んといて` breaks impasse; `#310` misattributed to `MARI` (`specB_10c`). |
| **10. Sunset Rejection & Friendship Pause** (`17:24`–`18:51`) | `17:30`–`17:37` | `#316`–`#318` | Ouji | `恋愛感情がなくても 大事なんは ほんまやから` … `だから......ひめか......` | Soft hushed Kansai -> `0.06s` smash-cut into Lara's bawling `#319`–`#321` (`specB_11a`). |
| | `17:47` | `#324` | Mari | `泣いてんの あんたやん` | Dry Kansai comic counterpoint. |
| | `18:01`–`18:13` | `#330`–`#332` | Himeka | `……あいつだけが……王子さま ちゃうしな` / `……新しい王子に出会えんのがっ` / `今から楽しみやっ` | Audibly tear-strained glottal stops under brave literal words. |
| | `18:29`–`18:45` | `#337`–`#339` | Himeka / Mari / Lara *(CSV `HIMEKA`)* | `……友達 でしょ？` -> [`12.71s`] -> `うん` -> `あぁ……！` | Longest pause; `#339` confirmed as Lara via `specB_11z` + `specB_cue339_*.jpg`. |
| **11. HEIWADO Supermarket** (`18:53`–`19:39`) | `18:53` | `#343` | Lara | `『あいつだけが王子様ちゃう』……` | Lara adopts Kansai `ちゃう` over HEIWADO jingle (`specB_12`). |
| | `19:17`–`19:22` | `#355`–`#357` | Mari / Lara / Mari | `今晩はお好み焼きや` / `クマノミ?` / `お好み` | Marine-to-domestic pun (`くまのみ`/`おこのみ`). |
| | `19:29`–`19:33` | `#361`–`#362` | Lara / Mari | `任せて!` / `じゃ……たのもかな` | Redeems `#047`/`#049` `任せて!`; warm Kansai contraction `たのもかな`. |
| **12. Night Ambush & First Phone Contact** (`19:52`–`20:49`) | `20:09`–`20:19` | `#368`–`#370` | Kota / Lara | `あなた様とお会いしたことがあります……` / `海の守護者 ローワンさまの 城で……` / `どうして お父さまの 名前を……` | Courtly vassal `keigo`; voices `ローワン`; snaps Lara into royal `お父さま` (`specB_13`). |
| | `20:21`–`20:28` | `#372`–`#373` | Kota | `……今は コータと名乗っています` / `あなたの姉君である / リサ様の命により 伺いました` | Marks `コータ` as alias; archaic `姉君` + humble `伺いました`. |
| | `20:43`–`20:48` | `#378`–`#379` | Risa / Lara | `.....ララ` / `お姉 ちゃん......` | Bandpass-filtered call -> `1.81s` shock gasp -> fragile tear-cracked whisper. |
| **13. Post-ED Call, Filter Drop & Mirror Epilogue** (`22:19`–`24:01`) | `22:49`–`22:52` | `#391`–`#392` | Risa *(CSV `SIGN`)* | `今はまだ` / `とても遠い所に居るの……` | Tender phone lie contradicted by HEIWADO lot at `23:55` (`specB_14`). |
| | `23:01` | `#396` | Risa | `特別なプリンセスである あなたに` | **Pivotal acoustic shift**: bandpass filter drops instantly to close dry mic + darker gravity + alienating loanword `プリンセス` -> disconnect click -> `#397` `お姉ちゃん!`. |
| | `23:14`–`23:25` | `#399`–`#404` | Lara + Mari *(CSV `LARA` on `#402`)* | `……それは / 間違いなくお姉ちゃんの声だった` … [`遅いで` / `目 腫れてんで`] | Joyful past narration over recessed Kansai care (`specB_15`, `specB_15z1`); `#402` misattributed. |
| | `23:40`–`23:53` | `#410`–`#416` | Risa + Lara + Mari *(CSV `LISA` on `#413`)* | `まちがいなく ララの声だったわ……` … [`全然帰ってこーへんねんもん`] … `でも……` | Chilling lexical mirror over domestic chatter (`#413` misattributed); followed at `~23:54.2` by uncaptioned Risa teeth-clenched distress vocalization & blaring HEIWADO car horn (`specB_15z2`, `specB_outro_*.jpg`). |
