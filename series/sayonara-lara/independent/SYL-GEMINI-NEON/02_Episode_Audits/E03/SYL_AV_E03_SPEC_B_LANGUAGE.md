---
artifact_id: SYL_AV_E03_SPEC_B_LANGUAGE
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Independent Specialist B Audit: Japanese Language & Vocal Performance — Episode 03 (`第3話 目、そらしたら負け`)

- **Series**: *Sayonara Lara* (`さよならララ`)
- **Episode**: Episode 03 — `第3話 目、そらしたら負け`
- **Role**: Independent Specialist B (Japanese Language & Vocal Performance)
- **Isolation Status**: `blind_order_achieved: true` (zero repository corpus files, canonical deep readings, E01–E02 drafts/ledgers, sibling E03 drafts/diagnostics, or E04–E12 media/indexes consulted)
- **Output Path**: `[external-av-audit-workspace]\02_Episode_Audits\E03\SYL_AV_E03_SPEC_B_LANGUAGE.md`

---

## 1. Media Perception & Primary Witness Verification Provenance

All linguistic, dialectal, prosodic, and speaker-attribution findings below were verified directly from primary E03 audiovisual media and untouched Japanese text witnesses:

1. **Full Calibrated Audiovisual Playback (`00:00`–`24:01`, `1.0 fps` video + continuous stereo audio via `read_file`)**:
   - `[external-av-audit-workspace]\01_Working_Media\E03\E03_seg1_00m00s_06m10s.mp4` (`+0s`)
   - `[external-av-audit-workspace]\01_Working_Media\E03\E03_seg2_06m00s_12m10s.mp4` (`+360s`)
   - `[external-av-audit-workspace]\01_Working_Media\E03\E03_seg3_12m00s_18m10s.mp4` (`+720s`)
   - `[external-av-audit-workspace]\01_Working_Media\E03\E03_seg4_18m00s_24m01s.mp4` (`+1080s`, including ED cast credits at `21:45`–`21:48` and post-credit scene `23:08`–`24:00`)
2. **17 Lossless Audio-Only (`-vn`) Diagnostic WAV Spot-Checks** extracted directly from `[SubsPlease] Sayonara Lara - 03 (1080p) [BDA70D82].mkv` into `[external-av-audit-workspace]\01_Working_Media\E03\diag\` and auditioned directly via `read_file`:
   - `diag_01_03m45s.wav` (`03:45`–`03:51`, Cue 37 `家おっとって` realization)
   - `diag_02_04m51s.wav` (`04:51`–`05:01`, Cue 53 sigh + preceding uncaptioned sigh)
   - `diag_03_07m24s.wav` (`07:24`–`07:31`, Cue 111 `悩んでいる` vs audible `悩んでる`)
   - `diag_04_08m11s.wav` (`08:11`–`08:25`, Cues 128–132 & uncaptioned `ほんまに可愛気ない……` overlap at `08:17`)
   - `diag_05_08m56s.wav` (`08:56`–`09:05`, Cues 144–146 cut-off `ただい……` attribution)
   - `diag_06_09m39s.wav` (`09:39`–`09:49`, Cue 164 `え？` vs audible `ん？`/`お？`)
   - `diag_07_10m00s.wav` (`10:00`–`10:09`, Cues 170–171 `かっこええなぁ！` + omitted `すげー！` + Young Mari's `はぁ……`)
   - `diag_08_10m26s.wav` (`10:26`–`10:36`, Cues 178–180 Young Mari `わたし` register shift & Keiko's `ん……？`)
   - `diag_09_12m13s.wav` (`12:13`–`12:35`, Cues 215–222 Lara's startled `あっ` & Mari's `家[うち]置いとけへんで`)
   - `diag_10_15m11s.wav` (`15:11`–`15:18`, Cues 268–269 omitted `そこ` in `そこ入れるでー！` & Yoshiya's uncaptioned `は？`)
   - `diag_11_17m32s.wav` (`17:32`–`18:36`, Cues 311–329 laughter breakthrough, apology register shift, Nagahama's `ほんま 可愛気ない 後輩や`)
   - `diag_12_18m50s.wav` (`18:50`–`19:01`, Cues 331–335 Lara's `ううう……`, Yoshiya's `はい` and clipped `っさっせん！`)
   - `diag_13_20m40s.wav` (`20:40`–`20:56`, Cues 370–374 `たぶん あほやから` / `あほで……おもろい奴はすきや` prosodic pacing)
   - `diag_14_23m08s.wav` (`23:08`–`23:30`, Cues 381–388 Cue 383 `はい` omission/prosody mismatch & speakerphone-filter vs unfiltered Grace voice impersonation)
   - `diag_15_23m44s.wav` (`23:44`–`23:59`, Cues 393–399 `買うたん` -> `こうたん` & Cues 396–397 overlap)
   - `diag_16_11m19s.wav` (`11:19`–`11:26`, Cue 195 `何も` -> `なんも` & Grandma's `言います` politeness shift)
   - `diag_17_14m34s.wav` (`14:34`–`14:39`, Cue 259 solo Nagahama `はい` vs Mari's silence)
   - Plus two visual speaker-verification frames (`specB_check_18m56s.jpg`, `specB_check_18m58s.jpg`) confirming the glasses-wearing school-gate teacher scolding Yoshiya at `18:56`–`18:58` is visually distinct from Coach Kusatsu.
3. **Complete Untouched Text Witnesses**:
   - Untouched ABEMA Japanese CC SRT: `さよならララ.S01E03.目、そらしたら負け.WEBRip.ABEMA.ja[cc].srt` (399 cues, read in full).
   - `dialogue_index.csv` (399 rows, read in full and audited against primary media).
   - **Clock Calibration Note**: All timestamps in this report use the calibrated episode MP4 / `dialogue_index.csv` clock (`MM:SS`). Untouched ABEMA SRT timestamps run consistently ~`+0.22s` later than the calibrated MP4 clock (e.g., Cue 1: MP4/CSV `00:01.35` vs ABEMA SRT `00:01.568`).

---

## 2. E03 ED Cast Credits & On-Screen Name Witness Table

Verified directly from E03 ED cast credits (`21:45`–`21:48`, Seg4 `03:45`–`03:48`), audible dialogue, and on-screen Japanese text. Per audit rigor, any kanji reading not voiced aloud in E03 and drawn only from CSV/English metadata is explicitly tagged `[EN-META READING]`. (Cast names are cited strictly from the printed ED credit scroll, never identified by ear.)

| Printed ED Credit Role (`キャスト`) | Printed Cast Credit (`21:45`) | Audible / On-Screen Japanese Witness in E03 | CSV Metadata Label & Reading Status |
|---|---|---|---|
| `ララ` | 菱川花菜 | Spoken `ララ` (Cues 1, 118, 255, 327, 378) | `LARA` (katakana directly witnessed) |
| `茉里` | 川石奈奈 | Spoken `まり` / `おうつまり` (Cues 10, 21); newspaper `大津茉里` (`00:51`), glove embroidery `茉里` (`15:35`) | `MARI` / `YOUNG MARI` (directly witnessed) |
| `グレイス` | 深見梨加 | Katakana in ED credits; addressed in dialogue as `ゴンちゃん` (Mari/Lara) and `魔女さま` (Lara) | `GON (GRACE)` (katakana directly witnessed) |
| `リサ` | 津田美波 | Spoken `リサ様！` (Cue 375) | `LISA` (directly witnessed) |
| `コータ` | 山本和臣 | Katakana in ED credits (unaddressed by name in E03 dialogue) | `KOTA` (katakana directly witnessed) |
| `祥弥` | 大野智敬 | Spoken `よしやさん` (Cue 306), `お兄ちゃん` (Cue 14) | `YOSHIYA` / `YOUNG YOSHIYA` (directly witnessed) |
| `誠` | 真殿光昭 | Unvoiced in E03 dialogue (father in flashback only utters uncaptioned `おお？`/`ん？`/`あっ` at `10:10`–`10:14`) | Unrepresented in CSV; reading `Makoto` `[EN-META READING]` |
| `江万` | 住友七絵 | Addressed only as `おばあちゃん` (Cue 203); kanji `江万` unvoiced in E03 | `EMA` -> `Ema [EN-META READING]` |
| `恵子` | 相川奈都姫 | Addressed only as `お母さん` (Cues 59, 68, 72, 172, 184); kanji `恵子` unvoiced in E03 | `KEIKO` -> `Keiko [EN-META READING]` |
| `長浜` | 相羽あいな | Spoken `長浜` / `長浜先輩` (Cues 19, 89, 135, 272, 283, 292); LINE header `長浜千緒` (`23:54`, given-name kanji `千緒` unvoiced in E03) | `NAGAHAMA` (surname directly witnessed) |
| `草津` | 武蔵真之介 | Addressed only as `コーチ` (Cue 133); kanji `草津` unvoiced in E03 | `KUSATSU` -> `Kusatsu [EN-META READING]` |
| `副部長` | 長谷川 禄 | Boxing club vice-captain (Cues 131, 133, 142) | `VICE CAPTAIN` |
| `女子部員` | 小畑穂奈美 | Female boxing club senpai (Cues 128–129, 283, 290, uncaptioned `08:17`) | `FEMALE CLUB MEMBER A` |
| `男子部員` | 中村源太 / 山元聖也 / 田村僚佑 | Male boxing club members (Cues 268–269, 272, 275, 279, 288, 292) | `MALE CLUB MEMBER A–E` |
| `市民` | 岡本美歌 | Angry neighbor mother (Cues 50–52) | `KID'S MOTHER` |
| *(Uncredited distinct role)* | *(Not listed separately in ED)* | Glasses-wearing school-gate teacher scolding Yoshiya (`18:56`–`18:58`, Cues 332, 334; visually confirmed distinct from `草津` in `specB_check_18m58s.jpg`) | `MALE TEACHER` |

*Other Japanese proper-noun witnesses*: `膳所南高校` (spoken `ぜぜみなみこうこう`, Cue 11 `00:41`), `近江の稲妻` (spoken `おうみのいなずま`, Cue 21 `01:20`), `滋賀` (`しが`, Cues 8, 30).

---

## 3. Sociolinguistic & Dialect Architecture of Episode 03

Episode 03 constructs a crisp, socially stratified linguistic soundscape pitting **zero-dialect fairy-tale/oceanic Japanese** against **generational Shiga/Kansai dialect** — and, within Mari (`茉里`) herself, contrasting **standard self-distancing/competitive language** against **visceral Shiga/Kansai emotional speech**.

### 3.1 Four Sociolinguistic Strata

1. **Fairy-Tale / Oceanic Standard-Literary Stratum (`ララ`, `グレイス`, `リサ`, `コータ`)**:
   - **Zero Kansai morphological features.**
   - **Lara (`ララ`)**: Consistently speaks refined, feminine standard/ojousama Japanese: feminine sentence-final particles (`〜わ`, `〜の`, `〜のね`, `〜もの`, `〜かしら`, `〜でしょ`), polite/humble memory phrasing (`私も昔 地上でいただいたことがあって……`, Cue 163 `09:41`), and elevated storybook injunctions (`あなたたち……！何してるの！？`, `やめなさい！！こ…んな殺し合いは！`, Cues 298–299 `16:50`–`16:53`). The episode mines recurring **register-to-bathos comedy** from placing this archaic-storybook idiom directly inside mundane Shiga life:
     - `王子さまを探そうと思うの……この滋賀で……！` (Cue 8 `00:24`)
     - `学校って王国の名前！？` (Cue 45 `04:16`)
     - `お金？がいるみたいなの` / `それって……どういうものなのかしら？` (Cues 154–155 `09:20`–`09:22`)
   - **Grace (`グレイス` / `ゴンちゃん` / `魔女さま`)**: Imperious, archaic-theatrical male-coded/lordly standard Japanese: `お前`, `奴`, literary negative obligation `克服せねばならん` (Cue 98 `06:51`), bald imperatives `探せ` / `見つけろ` / `大目に見ろ`, pompous desiderative `抜け出したいものだ` (Cue 244 `13:52`), scoffing `フン` (Cues 239, 387). Comically punctured twice:
     - Self-conscious tsundere double negative: `暮らしづらくない でもない……` (Cue 246 `14:00`), delivered with an awkward downward hedge.
     - **Extreme register-switching impersonation** at `23:22` (Cue 386): instantly abandons her gruff imperious register to perform a quivering, ultra-polite standard keigo guardian voice (`どうか どうか よろしくお願いします`) into the smartphone to fool Grandma `江万`, then snaps straight back to bass scoffing (`フン 終わったぞ`, Cue 387 `23:26`).
   - **Lisa (`リサ`) & Kota (`コータ`)**: Reverberant, solemn standard Japanese (`リサ様！あれは……！`, `私たちを救う 光になる`, `本当の 愛を`, Cues 375–380 `21:14`–`21:35`), acoustically elevated via hall-like reverb over the lake light.

2. **Core Shiga/Kansai Youth & Sports-Club Stratum (`茉里`, `長浜`, `祥弥`, `副部長`, `女子部員`, `男子部員`)**:
   - **Mari (`茉里`) — Bilingual-Style Register Switching**:
     - Uses **clean standard Japanese** for controlled self-introduction narration (`私はまり / 膳所南高校一年生 / 朝 5時に起きてランニング / 好きなものはペットのゴンちゃんとボクシング`, Cues 10–13 `00:39`–`00:45`), for elevated athletic inner mantras (`誰よりも 強くなりたい`, Cue 15 `00:55`; `目の前の相手だけっ 見えてればいいっ！`, Cue 278 `15:49`; `いつでも 一番かっこいい 私でいたい!`, Cue 281 `15:56`), and for stiff defensive politeness toward seniors (`すみません 気づきませんでした`, Cue 77 `05:56`).
     - Snaps into **visceral Shiga/Kansai** whenever raw competitive drive, irritation, household intimacy, or genuine candor breaks through: `誰にも私を 邪魔させへんっ!` (Cue 16 `00:58`), `連れて帰ってしもたな.....この 人魚.......` (Cue 36 `03:39`), `今日は家おっとって` (Cue 37 `03:45`), `考えへん.....！` (Cue 166 `09:50`), `持っていかへん` (Cue 217 `12:18`), `家[うち]置いとけへんで` (Cue 222 `12:31`), `ついてこんといて` (Cue 224 `12:42`), `誰にも負けへん!` (Cue 276 `15:43`), `何とかしたるわ` (Cue 365 `20:22`), `買うたん[こうたん]ちゃうやろ` (Cue 394 `23:45`).
     - **Within-Character Pronominal Evolution (`あたし` vs `わたし`)**: Childhood Mari uses casual childish `あたし` when sulking or boasting (`あたしは バウムクーヘン好きやし……`, Cue 58 `05:05`; `あたし 全然悪ないし`, Cue 61 `05:14`; `あたし かっこええやろ！？`, Cue 271 `15:25`), but drops into a hushed, earnest **`わたし`** at the exact moment of her vulnerable confession `……わたし ボクシングしたい` (Cue 178 `10:27`, verified in `diag_08`). Teenage Mari consistently uses `私` (`わたし`) across both standard and Kansai speech.
     - **Household Boundary Phonology (`家` = `いえ` vs `うち`)**: At `03:45` (Cue 37, `diag_01`), Mari casually refers to the house as `いえ` (`今日は家[いえ]おっとって`); at `12:31` (Cue 222, `diag_09`), echoing Grandma `江万`'s boundary (`置いとけへんで`, Cue 195), Mari switches to the Kansai in-group/household reading **`うち`** (`そんなに長く 家[うち]置いとけへんで`), acoustically marking her sudden withdrawal behind family walls.
   - **Nagahama (`長浜千緒`)**: Measured, lower-alto Kansai balanced with club-captain decorum: `朝から精が出るなぁ` (Cue 18 `01:11`), `いつまで使ってんねん` (Cue 76 `05:54`), `なんなん その目` (Cue 80 `06:03`), `揉めてないです` (Cue 84 `06:14`), `......ちゃいます......` (Cue 91 `06:31`), `逃げんなよ` (Cue 140 `08:47`), `どこ見てんねんッ!!` (Cue 287 `16:27`), `ほんま 可愛気ない 後輩や` (Cue 325 `18:18`). Notice how she alternates smoothly between Kansai-standard polite hybrid with Coach Kusatsu (`揉めてないです`, `ちゃいます`) and blunt Kansai with Mari.
   - **Yoshiya (`祥弥`)**: Warm, relaxed older-brother Kansai (`よう食べるなぁ`, Cue 29 `03:19`; `何してんねん！！`, Cue 226 `13:03`; Kansai verb-stem imperative `とりあえず拭き`, Cue 230 `13:14`; `何やその大荷物 / どこ行くん?`, Cues 264–265 `15:04`–`15:07`), flipping instantaneously into clipped athletic-deferential standard Japanese (`はい`, Cue 333 `18:57`; clipped `っさっせん！`, Cue 335 `18:58`) when scolded by the school-gate teacher.

3. **Older-Generation Shiga/Kansai Stratum (`江万` `Ema [EN-META READING]`, `恵子` `Keiko [EN-META READING]`, `草津` `Kusatsu [EN-META READING]`, `市民`)**:
   - **Grandma (`江万`)**: Exhibits the deepest older-Shiga/western Kansai morphology in E03:
     - `s -> h` lenition: `……ほうか……` (`そうか`, Cue 199 `11:30`).
     - Western/Shiga progressive `〜とる`: `最近 ピリピリしとるからな` (Cue 202 `11:35`).
     - Traditional Kansai apology & imperative: `かんにんな 気散らしてしもて` (Cue 191 `11:09`), verb-stem imperative `ほら これも食べ` (Cue 32 `03:27`), `ええ加減` (Cue 194 `11:17`), `逃げへんよ` (Cue 28 `03:16`), `何も[なんも]分からん子を 置いとけへんで` (Cue 195 `11:20`).
     - **Strategic elder politeness**: Gently switches to `-masu` inside her own family (`……話しづらいんやったら おばあちゃんから言います`, Cue 197 `11:24`) to offer protective mediation without pressuring Mari, and shifts completely into formal weeping standard keigo on the telephone (`お父様が……`, `他のご家族も 皆さん……`, `お力になれることがありましたら……`, Cues 381–385 `23:08`–`23:22`).
   - **Mother (`恵子`)**: Warm, teasing, rhythmic Kansai: `家ん中バウムクーヘンだらけや……` / `太ってまうわ……` (Cues 55, 57 `04:58`–`05:03`), `ケンカせーへん 優しい子が好きやな〜` (Cue 60 `05:11`), `あかん` (Cues 70–71 `05:41`–`05:42`), `やらへん` (Cue 174 `10:13`), `何やの？` (Cue 175 `10:21`), `よう見てる` / `急やなあ……ほんま？` / `言わへんの` (Cues 181–183 `10:35`–`10:42`), u-onbin `もっと強うなるな` (Cue 273 `15:34`), `勝ってしもた` (Cue 277 `15:46`), `かっこええ` (Cues 270, 280 `15:22`, `15:52`), and the signature **Kansai 1-mora noun lengthening `目[めー]`** (`目そらした方が負け`, Cues 65, 74, 187, 190).
   - **Coach (`草津`)**: Gruff, clipped authoritative Kansai (`もめな気ぃ済まんのか`, Cue 83 `06:11`; `させん`, Cue 87 `06:22`; `そんならええ / 大津も悪いで`, Cues 92–93 `06:32`–`06:33`; `何また揉めてんのや`, Cue 130 `08:16`; `出さへん`, Cue 137 `08:34`; `続けるで`, Cue 326 `18:22`; `似たもんどうしや`, Cue 330 `18:43`).
   - **Neighbor Mother (`市民` / `KID'S MOTHER`)**: Tense polite-to-Kansai-frustrated switch: begins with polite `子どものやることなんは重々分かってます……！` (Cue 50 `04:41`, with Kansai nominalizer `〜なんは`) before boiling over into `親なら謝る前に やることあるんちゃう！` (Cue 52 `04:48`).

4. **Explicit Negative Dialect Finding (`〜はる` / `-haru`)**:
   - **Zero `-haru` (`〜はる`) honorific verb forms occur anywhere in Episode 03 dialogue.** Shiga/Kansai indexing in E03 is instead carried entirely by `〜へん` / `〜ん` negation, `〜てしもた` / `〜てまう` completives, `〜とる` (`しとる`, `おっとって`), `おる`, `ちゃう`, `あかん`, `せえ` / `せーへん`, `かんにんな`, `ほうか`, `〜たる` benefactive (`何とかしたるわ`), verb-stem imperatives (`食べ`, `拭き`), Kansai u-onbin (`強うなる`, `買うたん` -> `こうたん`), and 1-mora noun lengthening (`目` -> `めー`, `気` -> `きぃ`).

---

## 4. Recurrent Lexical Chains, Address Forms & Pragmatic Arcs

### 4.1 Mari's Five-Stage `あほ` Pragmatic Transformation
Mari's repeated utterance of Kansai `あほ` functions as an acoustic barometer of her shifting relationship with Lara across E03:

| Stage | Time (`MM:SS`) & Cue | Exact ABEMA Japanese | Vocal Quality & Pragmatic Force |
|---|---|---|---|
| 1 | `01:38` (Cue 25) | `あほや……` | Low, flat, dry exhalation at Lara collapsing behind her after jogging — deadpan exasperation. |
| 2 | `04:19` (Cue 46) | `……あほ` | Crisp, dry comic tsukkomi beat after Lara's `学校って王国の名前！？` (Cue 45) — detached amusement/disbelief. |
| 3 | `17:07` (Cue 302) | `あほっ！今入ってくんな！` | Sharp, panicked high-volume bark when Lara vaults into the active boxing ring — protective alarm mixed with acute embarrassment. |
| 4 | `20:45` & `20:49` (Cues 371, 373) | `たぶん あほやから` / `あほで……おもろい奴はすきや` | Unhurried, warm, lightly smiling chest voice after a pensive exhale (`diag_13`) — explicit semantic re-keying of `あほ` from insult/dismissal into endearing candor and comic warmth. |
| 5 | `23:52` (Cue 397) | `……あほ` | Soft, quiet, smiling whisper overlapping Lara's ecstatic cake raving (`diag_15`) while Mari glances at Nagahama's LINE message — gentle, unguarded fondness. |

### 4.2 Inheritance & Re-Keying of `目[めー]そらしたら負け`
- **Origin (Keiko -> Young Mari)**: Keiko playfully coins the staring game using authentic Kansai 1-mora lengthening `めー` (`目そらした方が負け`, Cue 65 `05:28`; sing-song `目そらした方の負け〜〜〜`, Cue 74 `05:48`), then re-frames it with warm pride as a boxing motto right before Mari starts training (`目そらしたら 負け やで!`, Cue 190 `11:04`).
- **Compulsive distortion (Teenage Mari)**: Mari hardens the phrase into a self-isolating imperative (`相手から目を そらすな.....！`, Cue 168 `09:55`, noticeably shifting toward tense standard `めを` without lengthening when hyper-fixated) that blinds her to teammates and triggers her sensory-overload collapse when she loses rhythm.
- **Accountability & Liberation**: In her breakthrough apology to Nagahama, Mari returns to the elongated Kansai `めー` (`目 そらして すいませんでした`, Cue 323 `18:12`), acknowledging failure openly without fleeing. Moments later, she hands the motif outward to Lara as a smiling, confident challenge/invitation (`私から……目 そらすなよ`, Cue 329 `18:32`) — transforming a rigid defense mechanism into mutual visibility.

### 4.3 Three-Point `可愛気ない` Mirror
1. `01:29` (Cue 22, **Nagahama**): `かわいげのない 奴……` — cool, flat, derogatory distancing (`奴`).
2. `08:17` (**Uncaptioned overlap**, Female Club Member A, `diag_04`): **`ほんまに可愛気ない……`** — resentful background gossip echoing Nagahama's exact appraisal.
3. `18:18` (Cue 325, **Nagahama**, `diag_11`): `ほんま 可愛気ない 後輩や` — warm, amused exhale/smirk; lexical upgrade from dismissive `奴` to acknowledged in-group **`後輩`**, turning an insult into grudging senior affection.

### 4.4 `かっこええ` vs `かっこいい` & `ピリピリ` Echoes
- **Kansai `かっこええ` vs Standard `かっこいい`**: Childhood joy and maternal encouragement consistently take Kansai `かっこええ` — Young Yoshiya's audible `かっこええなぁ！` (Cue 170 `10:03`, standardized in SRT — see §6), Keiko's `かっこええなぁ！まり！` (Cue 270 `15:22`) and `かっこええ姿 見せてこい まり!` (Cue 280 `15:52`), and Young Mari's beaming `せやろ！？あたし かっこええやろ！？` (Cue 271 `15:25`). By contrast, Teenage Mari's tense perfectionism and self-judgment switch to standard **`かっこいい` / `カッコ悪かった`** (`いつでも 一番かっこいい 私でいたい!`, Cue 281 `15:56`; `かっこよく 向き合っていたいんです`, Cue 320 `18:04`; `カッコ悪かったです`, Cue 322 `18:09`; `かっこよかった やろ？`, Cue 345 `19:22`), marking how her mother's warm praise hardened into an internalized standard-language ideal — yet by Cue 345 (`かっこよかった やろ？`), delivered with casual Kansai tag `やろ？` and a sheepish grin, standard `かっこよかった` softens back into playful pride.
- **`ピリピリ` Lexical Inheritance**: Grandma `江万` diagnoses Mari's state gently (`最近 ピリピリしとるからな`, Cue 202 `11:35`), which Mari initially deflects (`おばあちゃん 気にしすぎ`, Cue 203). After Lara's ring interruption breaks Mari's tension, Mari explicitly adopts Grandma's exact word to apologize to Lara (`昨日は……ピリピリしてて ごめん`, Cue 328 `18:27`), signaling genuine self-awareness.

### 4.5 Address-Form Dynamics
- **Mari -> Nagahama**: Shifts from stiff, guarded `……長浜 先輩……` (Cue 19 `01:15`) and bristling sports-junior `……いや……なんなんすか それ` (Cue 82 `06:09`) to an unguarded, softly deferential `先輩……` (Cue 315 `17:52`) that drops the surname barrier.
- **Mari -> Lara**: Alternates between affectionate/direct `あんた` (Kansai second-person pronoun used without harshness inside family/familiar ties: Cues 160, 219, 340, 347, 394; note Grandma and Keiko also use `あんた` warmly to Lara and Mari at Cues 30, 181, 200) and direct first-name call **`ララ！`** at the moment of reconciliation (Cue 327 `18:26` — the first time in E03 Mari calls Lara warmly by name to engage her!).
- **Lara -> Mari / Grace / Yoshiya**: Consistently `まり` (no honorific, immediate fairy-tale closeness), `魔女さま` when seeking solemn counsel (Cues 162, 237, 242) vs `ゴンちゃん` when thanking her warmly in domestic complicity (Cue 388 `23:28`, adopting Mari's nickname!), and polite `よしやさん` (Cue 306 `17:15`) for Yoshiya.

---

## 5. Scene-by-Scene Vocal Performance, Prosody & Pragmatic Divergence Audit

### 5.1 Cold Open & Morning Run (`00:00`–`01:41`, Cues 1–25)
- **`00:01`–`00:28` (Cues 1–8, Lara VO)**: Opens in breathy, reverberant fairytale monologue (`私はララ / 二百年の時を越えてよみがえった人魚姫`, Cues 1–2). The solemn cadence holds all the way through Cue 7 (`だから 私は……`) and the first half of Cue 8 (`王子さまを探そうと思うの……`) before landing on the deadpan geographical punchline `この滋賀で……！` (`00:24`), followed by an uncaptioned upbeat resolute nod **`うん`** (`00:28`) that undercuts the grandiosity immediately.
- **`00:32`–`01:08` (Cues 9–17, Mari)**: Crisp household `行ってきます` (Cue 9 `00:32`), then steady, matter-of-fact standard narration (Cues 10–15) building in vocal drive until breaking into a fierce Kansai whisper-growl `誰にも私を 邪魔させへんっ!` (Cue 16 `00:58`), followed by rhythmic heavy running breaths (`ハァ......ハァ......ハァ......`, Cue 17 `01:04`, blank in CSV -> Mari).
- **`01:11`–`01:40` (Cues 18–25, Nagahama, Mari, Lara)**: Nagahama's `朝から精が出るなぁ` (Cue 18 `01:11`) sounds superficially complimentary on paper, but her slow, flat, cool alto cadence makes its performed pragmatic force distinctly appraising and guarded — confirmed by Mari's stiff, low-volume `……長浜 先輩……` (Cue 19 `01:15`) and Nagahama's icy muttered parting shot `かわいげのない 奴……` (Cue 22 `01:29`). Lara's breathless `まりー……` + ragged panting (Cues 23–24 `01:32`–`01:34`, Cue 24 blank in CSV -> Lara) triggers Mari's flat Stage-1 `あほや……` (Cue 25 `01:38`).

### 5.2 Breakfast & School-as-"Kingdom" Exchange (`03:11`–`04:22`, Cues 26–46)
- **`03:11`–`03:35` (Cues 26–34)**: Bright, tactile vocal contrast between Lara's delighted open-vowel food exclamations (`ん〜〜おいしい！`, `何？おこめ？おいしいわ！`, `何コレ おいしい！？`, Cues 26–27, 34) and the easy, overlapping domestic Shiga banter of Grandma (`そんな焦らんでも逃げへんよ`, `ほら これも食べ`, Cues 28, 32) and Yoshiya (`……よう食べるなぁ まりの友達`, Cue 29 `03:19`).
- **`03:37`–`04:20` (Cues 35–46)**: Mari's internal monologue (`どうしよう...... / 連れて帰ってしもたな.....この 人魚.......`, Cues 35–36 `03:37`–`03:39`) is hushed and mildly flustered. In the comedic exchange at the door (Cues 38–46), Lara's upward inquisitive staircase (`学校って 何？` -> `何人くらい？10人……？20人……？？` -> `学校って王国の名前！？`, Cues 41, 43, 45) accelerates in genuine wonder against Mari's deadpan minimal answers (`……学校`, `600人……？はおるな`, `……あほ`, Cues 40, 44, 46), creating tight comic timing via rhythmic asymmetry.

### 5.3 Childhood Baumkuchen Flashback & Gym Friction (`04:32`–`06:40`, Cues 47–94)
- **`04:41`–`05:51` (Cues 50–74, Neighbor Mother, Keiko, Young Mari)**: After the sharp scolding of Neighbor Mother (`市民`, Cues 50–52), Keiko releases an uncaptioned soft sigh (`04:52`, `diag_02`) followed by the longer audible sigh `はぁ......` (Cue 53 `04:54`, blank in CSV -> Keiko). Crucially, Keiko's complaint (`家ん中バウムクーヘンだらけや…… / このままやとお母さん / ブクブクに太ってまうわ……`, Cues 55–57) carries **zero bitterness** — her lilting, playful intonation turns apology-gift clutter into affectionate teasing. Young Mari defends herself in stubborn pouty `あたし` (`あたし 全然悪ないし`, Cue 61 `05:14`), drawing an uncaptioned fond chuckle from Keiko (`05:18`). During the staring game (Cues 62–74), Young Mari's uncaptioned straining `うーん` and startled `わっ！` (`05:34`–`05:36`) culminate in `お母さんずるい！` (Cue 72 `05:45`) overlapped by **Keiko's warm, laughing `ハハハ`** (Cue 73 `05:46` — misattributed to `YOUNG MARI` in CSV) and sing-song `目そらした方の負け〜〜〜` (Cue 74 `05:48`).
- **`05:52`–`06:39` (Cues 75–94, Gym Confrontation)**: An uncaptioned startled `あっ` (`05:53`) escapes Mari as Nagahama snaps `大津！ / いつまで使ってんねん` (Cues 75–76 `05:52`–`05:54`). **Literal vs. pragmatic divergence**: Mari's polite `すみません 気づきませんでした` (Cue 77 `05:56`) and `はい......` (Cue 79 `06:01`) are delivered in a tight, flat, emotionless monotone that Nagahama immediately reads as sullen defiance (`......なんなん その目 / ほんまは言いたいことありますって顔してるけど`, Cues 80–81 `06:03`–`06:06`), provoking Mari's spiky Kansai-sports-club slip `……いや……なんなんすか それ` (Cue 82 `06:09`). Coach Kusatsu's intervention shuts down Nagahama's protest (`でも そんなん中学の話です`, Cue 88 `06:24` — misattributed to `KUSATSU` in CSV) with a crisp clipped `長浜` (Cue 89 `06:25`), leaving Nagahama deflated (`......ちゃいます......`, Cue 91 `06:31`) and forcing both girls into a reluctant, subdued two-voice unison `......はい` (Cue 94 `06:38`).

### 5.4 Grace's Lecture, Tap-Water Realization & Spar Announcement (`06:41`–`08:57`, Cues 95–143)
- **`06:41`–`08:11` (Cues 95–127, Grace & Lara)**: Grace lectures solemnly from the tank (Cues 95–104); Lara's quiet tremor on `でも こわいの…… / 外の世界へ出るのが…… / まりがいないと……` (Cues 105, 107–108 `07:14`–`07:20`, preceded by an uncaptioned shuddering sigh at `07:10`) shifts her well below her bright baseline into fragile breathy vulnerability. Comic turn-taking follows immediately: Grace launches into a manipulative scheme (`あいつは気難しい娘だが / うまくだまして なんだってやらせてしまえば`, Cues 115–116 `07:33`–`07:35`) only to trail off mid-clause with a baffled `ん？ / ララ?` (Cues 117–118 `07:40`–`07:42`, Cue 117 blank in CSV -> Grace) when she realizes Lara has vanished. Lara's solo resolve (`今のままじゃぜったいだめだわ！`, Cue 120 `07:46`) crescendos earnestly right into comic awe at kitchen plumbing (`水 だわ……！`, Cue 127 `08:08`, preceded by an uncaptioned gasp at `08:06`).
- **`08:12`–`08:56` (Cues 128–143, Gym Escalation)**: Female Club Member A aggressively scolds Mari (`大津！あんた後輩やろ！ / 一年のくせになまいきやねん`, Cues 128–129 `08:12`–`08:14`), then mutters the **uncaptioned background barb `ほんまに可愛気ない……`** (`08:17`, `diag_04`) right under Coach Kusatsu (`何また揉めてんのや......`, Cue 130) and Vice Captain (`グローブをテープにせえとかせーへんとか......`, Cue 131). Kusatsu's gravelly `うーーん......` (Cue 132 `08:21`, blank in CSV) and `もうすぐ大会やな……` (Cue 134 `08:26`, misattributed to `SIGN` in CSV) precede his flat ultimatum (`明日 ガチスパーするぞ`, Cue 138 `08:40`). Nagahama's low challenge `逃げんなよ` (Cue 140 `08:47`) and Mari's immediate icy snap `逃げるわけない` (Cue 141 `08:49`) elicit Vice Captain's startled `え…!?` (Cue 142 `08:50`, blank in CSV) before Kusatsu's dry, amused `明日が楽しみや` (Cue 143 `08:53`).

### 5.5 Cake Delivery, Boxing-Origin Flashback & Grandma's Boundary (`08:58`–`12:55`, Cues 144–224)
- **`08:58`–`09:49` (Cues 144–165)**: Mari's `ただい……` (Cue 144 `08:58`, misattributed to `EMA` in CSV; verified in `diag_05`) is instantly truncated by Grandma's booming `何やってんねん!` (Cue 145 `08:58`). Lara's flustered `はいぃぃ!` (Cue 147 `09:05`) and polite puzzlement over online delivery (`お金？がいるみたいなの / それって……どういうものなのかしら？`, Cues 154–155) contrast comically with Mari's flat, deadpan `知らん` (Cue 152 `09:15`) and hurried shout downstairs `なんでもない!` (Cue 157 `09:26`). At `09:44` (Cue 164, `diag_06`), Lara reacts to the strange box with a closed puzzled hum **`ん？` / `お？`** (captioned `え？`).
- **`09:50`–`11:08` (Cues 166–190, Shadowboxing & Boxing-Origin Flashback)**: Mari's taut breathing mantras (`考えへん.....！ / 今は何も 考えへん.....！ / 相手から目を そらすな.....！`, Cues 166–168 `09:50`–`09:55`) dissolve into childhood TV-watching: Young Yoshiya shouts Kansai **`かっこええなぁ！`** (Cue 170 `10:03`, misattributed to `SIGN` and standardized in SRT; `diag_07`) plus an **uncaptioned `すげー！`** (`10:05`), while Young Mari exhales a soft, entranced `はぁ……` (Cue 171 `10:06`, misattributed to `YOUNG YOSHIYA` in CSV). When Young Mari challenges Keiko (`お母さん ケンカしよ / 目[めー]そらしたら何でも言うこときく……！`, Cues 172–173 `10:07`–`10:10`, while father `誠` utters faint uncaptioned puzzled grunts `おお？`/`ん？`/`あっ` at `10:10`–`10:14`), Keiko's playful dry `やらへん` (Cue 174 `10:13`) and affectionate concession `負けでええわ` (Cue 177 `10:24`) open the space for Young Mari's quietest, most earnest line in the flashback: **`……わたし ボクシングしたい`** (Cue 178 `10:27`, `diag_08`, dropping `あたし` -> `わたし`), prompting Keiko's soft startled `ん……？` (Cue 179 `10:30`, blank in CSV) and gentle questioning (`……なんで それふつうに言わへんの……?`, Cue 183 `10:42`). Young Mari's tiny choked `……お母さん ケンカせーへん 優しい子が好きって……` (Cue 184 `10:46`) exposes the core childhood misinterpretation that she still carries.
- **`11:09`–`11:45` (Cues 191–204, Porch Conversation with Grandma `江万`)**: Following an off-screen animal/cat-like night screech (`キャーーッ`, Cue 192 `11:13`, blank in CSV), Grandma balances firmness (`ええ加減 親御さんと連絡させて / 事情も何も[なんも]分からん子を 置いとけへんで`, Cues 194–195 `11:17`–`11:20`, `diag_16`) with tender elder-polite shielding (`……話しづらいんやったら おばあちゃんから言います`, Cue 197 `11:24`) and percipient warmth (`……ほうか…… / あんたは大丈夫か？ / 最近 ピリピリしとるからな`, Cues 199–202 `11:30`–`11:35`; Cue 201 `え？` blank in CSV -> Mari). Mari's clipped `大丈夫……` (Cue 198) and defensive `……おばあちゃん 気にしすぎ / ただ 試合前 やから……` (Cues 203–204) are acoustically tight and low-energy, belied by her tense posture.
- **`11:47`–`12:46` (Cues 205–224, Morning Run Confrontation)**: Lara's bright breathless calling (`まりーーーー`, Cues 205–207) and proud `だんだん 追いつくようになってきたわ……！` (Cue 209 `11:56`) slam into Mari's flat, guarded `……なあ…… / ……なんでついてくんの……？` (Cues 210–211 `12:03`–`12:04`). When Lara pulls out the cross charm, Mari releases a sharp uncaptioned breath (`はっ`, `12:14`, `diag_09`) and snatches it, drawing Lara's startled yelp `あっ` (Cue 215 `12:15`, blank in CSV). Notice the **vocal-vs-lexical tension** on Cues 219–224 (`diag_09`): Mari's words are blunt (`そんなに長く 家[うち]置いとけへんで`, Cue 222 `12:31`; `……ごめん……でも もう ついてこんといて`, Cue 224 `12:42`), yet her delivery is quiet, hesitant, and heavy with guilt rather than angry — softening immediately with `……ごめん……` once Lara answers only with a tiny crushed `……うん` (Cue 223 `12:40`).

### 5.6 Bath Interlude, Grace's Tsundere Slip & Sparring Breakdown (`12:58`–`17:51`, Cues 225–314)
- **`12:58`–`14:28` (Cues 225–255)**: Yoshiya's relaxed hum `ふ〜ん` (Cue 225 `12:58`, blank in CSV) detonates into comic shock (`おわっ！！何してんねん！！`, Cue 226 `13:03`) over Lara's serene deadpan `落ち着くの こうしてると……` (Cue 227 `13:06`), resolving in Yoshiya's pragmatic brotherly `とりあえず拭き` (Cue 230 `13:14`). Back upstairs, Grace's grand rhetorical posing (`こんな狭いところからは はやく 抜け出したいものだ`, Cue 244 `13:52`) immediately slips into soft mumbling self-contradiction (`暮らしづらくない でもない……`, Cue 246 `14:00`), then genuine shock (`……ん？……`, Cue 248 `14:09` — misattributed to `LARA` in CSV; `おい……何を`, Cue 251; `おい！ララ！！`, Cue 255) as Lara calmly announces her departure (`まりに 迷惑かけたくないもの`, Cue 254 `14:22`).
- **`14:30`–`16:48` (Cues 256–297, Sparring Match & Sensory-Overload Spiral)**:
  - Yoshiya's quiet `あ…` (Cue 256 `14:30`, blank in CSV) spots Lara leaving. Inside the gym, Coach Kusatsu checks `じゃあ 2人とも…… / ええな？` (Cues 257–258), and **only Nagahama answers `はい`** (Cue 259 `14:36`, verified solo in `diag_17`) — Mari's acoustic non-response contrasts sharply with their earlier Cue 94 unison, signaling her closed-off state.
  - Nagahama's sharp impact grunt `……ッ` (Cue 260 `14:51`, blank in CSV) and Mari's clipped `いけるっ!` (Cue 261 `14:55`) intercut with Yoshiya's bewildered roadside exchange with Lara (`何やその大荷物`, Cue 264; uncaptioned baffled `は？` at `15:13.0`, `diag_10`, overlapping Male Club Member A's ringside shout `そこ入れるでー！`, Cue 268).
  - **Acoustic Compression During Breakdown**: Interspersed with warm, echoing maternal praise (`かっこええなぁ！まり！`, Cue 270; Young Mari's ecstatic `はぁー!`, Cue 274 `15:37` — misattributed to `KEIKO` in CSV; `かっこええ姿 見せてこい まり!`, Cue 280), ringside cheers for Nagahama (`長浜!`, `たえろ たえろ`, `いけー！`, `行けっ`, `長浜ーーー`) crowd Mari's soundfield. Mari's own vocalization compresses from full-sentence anger (`みんな うるさい! / 私の邪魔 するなっ！`, Cues 284–286 `16:02`–`16:06`) down to strained, clipped, syllabically reduced Kansai **`うっさい……!` -> `うっさい!` -> `みんな うっさい……!` -> `うっさい！`** (Cues 291, 293–294, 297 `16:37`–`16:44`) after Nagahama's ferocious `どこ見てんねんッ!!` (Cue 287 `16:27`) breaks her rhythm.
- **`16:50`–`17:50` (Cues 298–314, Lara's Ring Intrusion & Breakthrough Laughter)**:
  - Lara bursts in with theatrical fairy-tale horror (`あなたたち……！何してるの！？ / やめなさい！！こ…んな殺し合いは！`, Cues 298–299 `16:50`–`16:53`, trembling `う…！！` Cue 300 `16:55`, heroic declamation `まりを傷つけるのは私が許さないわ！！` Cue 301 `16:57`).
  - Mari's frantic Stage-3 `あほっ！今入ってくんな！` (Cue 302 `17:07`) and `何しにきたんや！` (Cue 304 `17:10`) derail completely as Lara shifts gears into bright, earnest gift-giving (`よしやさんに買ってもらったんだけど…… / 私 家を出ることにしたの / だからお世話になったマリには お礼がしたくて……`, Cues 306, 308–309 `17:15`–`17:23`, Cue 309 misattributed to `SIGN` in CSV).
  - **The Comic-Cathartic Turning Point (`17:32`–`17:46`, Cues 311–314, `diag_11`)**: Sensing the frozen room, Lara drops into a hushed, utterly guileless downward query: `……でもなに……？ / この状況…… / あなた 嫌われてるの?` (Cues 311–313 `17:32`–`17:37`). Zero malice, total literal innocence. After a held beat of silence, **Mari erupts into genuine, breathless, slightly hoarse laughter: `ははっははは……!`** (Cue 314 `17:42`–`17:46`, blank in CSV). Acoustically, this is the exact pivot of E03: every trace of Mari's vocal constriction disappears in a single burst of unguarded laughter.

### 5.7 Apology, Rematch, Lakeside Walk & `あほで……おもろい奴はすきや` (`17:52`–`21:36`, Cues 315–380)
- **`17:52`–`18:45` (Cues 315–330, Gym Reconciliation, `diag_11`)**:
  - Compare Mari's apology here against her earlier Cue 77 (`すみません 気づきませんでした`): earlier she was clipped, tight, and monosyllabic; here (`先輩…… / 私 気使ったりするの 下手で…… / それで皆に迷惑かけて…… / でも……ボクシングには / まっすぐ / かっこよく 向き合っていたいんです / だから さっき 私…… / カッコ悪かったです / 目 そらして すいませんでした / もう1ラウンド お願いします`, Cues 315–324 `17:52`–`18:15`), her pacing is unhurried, breathy, candid, and blends natural Kansai (`気[きぃ]使ったりするの 下手で……`, `目[めー]そらして`) directly into sincere `desu/masu`.
  - Nagahama answers with a warm, amused smirk in her voice (`ほんま 可愛気ない 後輩や`, Cue 325 `18:18`), Coach Kusatsu approves curtly (`続けるで`, Cue 326 `18:22`), and Mari turns openly to Lara (`ララ！ / 昨日は……ピリピリしてて ごめん / 私から……目 そらすなよ`, Cues 327–329 `18:26`–`18:32`, drawing uncaptioned startled gasps `はっ！` from Lara at `18:27` and `18:37`). Kusatsu's quiet aside `......あの2人 似たもんどうしや` (Cue 330 `18:43`) confirms both girls' shared stubbornness.
- **`18:52`–`19:00` (Cues 331–335, Ringside Horror & School-Gate Scolding, `diag_12`)**: Lara whimpers `ううう……` ringside (Cue 331 `18:52` — misattributed to `MALE CLUB MEMBER D` in CSV) before cutting to the school gate where the glasses-wearing teacher scolds Yoshiya (`まったく` / `以後気をつけるように`, Cues 332, 334) and Yoshiya snaps crisp penitent `はい` (Cue 333 `18:57` — misattributed to `MALE TEACHER` in CSV) and clipped **`っさっせん！`** (Cue 335 `18:58`).
- **`19:00`–`20:56` (Cues 336–374, Lakeside Walk & Warmth)**:
  - Banter loosens markedly: Mari grumbles playfully (`２人とも合格って 何やねん…… / 絶対わたしが 勝ってたし……`, Cues 336–337 `19:00`–`19:04`), trades dry barbs with Lara (`……あなた…… / 本当に 何やってるのよ` -> `あんたに言われたくない`, Cues 338–340), and asks with an unguarded slight brag `かっこよかった やろ？` (Cue 345 `19:22`), only to be deadpan-deflated by Lara's honest `……よく 分からないわ` (Cue 346 `19:25`).
  - Mari's probing about Lara leaving (`あんた ほんまに出ていくん?`, Cue 347; skeptical amused `ふーん……`, Cue 353 `19:38`, blank in CSV; `なんとか ならんやろ`, Cue 354) softens into hushed seriousness when quoting Grace (`海でも 陸でも生きられない 人魚……`, Cue 355 `19:49`). Lara's voice drops to quiet, aching candor (`本当は まだこわいの…… / 人間にまた 醜いって 思われるのが / ……でも / 私 決めたの / この陸で 生きていくって……`, Cues 358–362 `20:01`–`20:13`).
  - Mari's response uses minimal, sturdy Kansai: `分かった` (Cue 363 `20:19`), eliciting Lara's soft tearful gasp `えっ……` (Cue 364 `20:21`, blank in CSV), followed by Kansai benefactive `何とかしたるわ / 何とかなるか わからんけど` (Cues 365–366 `20:22`–`20:25`) — a protective promise immediately grounded in realistic humor.
  - **Analytical Caution & Competing Readings on Cues 370–374 (`20:40`–`20:55`, `diag_13`)**:
    - Prompted by Lara's `どうして……?` (Cue 369 `20:36`), Mari pauses, smiles slightly, exhales softly, and answers: `たしかに なんでやろ` (Cue 370 `20:40`) -> `たぶん あほやから` (Cue 371 `20:45`) -> Lara's puzzled `……あほ……?` (Cue 372 `20:48`) -> Mari's warm, unhurried `あほで……おもろい奴はすきや` (Cue 373 `20:49`) -> Lara's breathy, startled soft `え……?` (Cue 374 `20:53`, blank in CSV; faint breathy onset approaching `へ……?`, immediately scored by a shimmering musical cue).
    - **Grammatical & Pragmatic Ambiguity Preserved**:
      1. *Zero-subject scope in Cue 371 (`たぶん あほやから`)*: Primarily refers to Lara (`[ララが]あほやから`, immediately glossed by Cue 373 `あほで……おもろい奴はすきや`), though a secondary self-referential nuance (`[私が]あほやから`, "maybe because I'm simple-minded myself") remains grammatically permissible before Cue 373 narrows the referent.
      2. *Non-romantic vs. heightened affective valence of `すきや`*: Literally and pragmatically in casual Kansai, `あほで……おもろい奴はすきや` expresses **warm liking / camaraderie / fondness for a goofy, entertaining person-type** (`奴`), NOT an explicit romantic declaration by Mari. At the same time, Lara's stunned breathy `え……?` (Cue 374) — paired with the lake light that prompts Lisa's subsequent `あの子の 心が…… / 私たちを救う 光になる` / `本当の 愛を` (Cues 376–380 `21:17`–`21:35`) — shows that Lara registers Mari's blunt, unconditional warmth with disproportionate emotional awe. Specialist B preserves this exact pragmatic asymmetry rather than collapsing `すきや` prematurely into a romantic confession.

### 5.8 Post-Credit Scene: Grace's Voice-Impersonation Scam & Final `……あほ` (`23:08`–`24:00`, Cues 381–399)
- **`23:08`–`23:30` (Cues 381–388, Telephone Con, `diag_14`)**:
  - **Acoustic Space & Voice-Acting Shift**: Cues 381–383 (`23:08`–`23:18`) present Grandma `江万` in clean room acoustics weeping into her handset in polite standard keigo (`お父様が……ええ 連絡もとれなくて / 他のご家族も 皆さん…… / [嗚咽]あ、そうですか……` — see §6 for the Cue 383 divergence). At Cue 384 (`23:18`), the scene cuts to Mari's bedroom and Grandma's voice (`ええ はい / お力になれることがありましたら……`, Cues 384–385) switches cleanly into a **band-limited speakerphone/telephone filter**. Then at Cue 386 (`23:22`–`23:26`), **`どうか どうか よろしくお願いします`** enters completely **unfiltered (direct room acoustic)** in a melodramatically trembling, tear-choked standard-keigo falsetto — immediately followed by the hang-up chime and **Grace (`グレイス` / Gon-chan)** dropping straight back into her dry, gruff bass-alto (`フン 終わったぞ`, Cue 387 `23:26`). This acoustic filter contrast proves conclusively that Grace herself performed the tearful-relative impersonation into the phone, earning Lara's warm `ありがとう ゴンちゃん` (Cue 388 `23:28`) and Grace's gruffly mercantile `高くつくからな` (Cue 389 `23:30`).
- **`23:40`–`24:00` (Cues 393–399, Cake & LINE Ending, `diag_15`)**:
  - Lara's uncaptioned delighted squeal (`23:40`) leads into enthusiastic sharing (`まり！これ食べて！これも！！`, Cue 393 `23:41`). Mari lets out a playful half-sigh (`あー……`) before teasing in authentic Kansai u-onbin: `これ あんたの金で買うたん[こうたん]ちゃうやろ` (Cue 394 `23:45`). While Lara raves ecstatically (`これ すごくおいしいわ…… 何て言うの……？ / 口の中で ほどけるっていうか……`, Cues 395–396 `23:48`–`23:54`), **Mari overlaps Cue 396 at `23:52` with her quietest, warmest, smiling `……あほ` (Cue 397)** as she reads Nagahama (`長浜千緒`)'s LINE message — both Cues 396 and 397 mislabeled `SIGN` in CSV — closing E03 on an open, joyful acoustic harmony between Lara's oceanic wonder (`海の中にはこんなものなかったわ！`, Cue 399 `23:57`) and Mari's newly relaxed domestic warmth.

---

## 6. ABEMA Japanese SRT Audit: `SUBTITLE_DIVERGENCE_SUSPECTED` vs. Valid Dialect Realizations

### 6.1 Flagged Divergences (`SUBTITLE_DIVERGENCE_SUSPECTED` — 8 Confirmed Items)

Every item below was verified via lossless `-vn` WAV spot-check from the source MKV. Primary caption text is never silently overwritten.

| # | Flag | Calibrated Time (`MM:SS`) | Cue Index | Speaker | ABEMA Japanese SRT Text | Audible Japanese Speech (WAV Verified) | Category & Analytical Significance |
|---|---|---|---|---|---|---|---|
| 1 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `07:26`–`07:28` | Cue 111 | `グレイス` | `悩んでいる暇などないはずだ` | **`悩んでる暇などないはずだ`** (`diag_03`) | **Colloquial `い`-deletion**: Minor morphological contraction standardized in captions; slightly softens Grace's otherwise rigid literary cadence. |
| 2 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `08:17`–`08:19` | Between Cues 130 & 131 | `女子部員` (`FEMALE CLUB MEMBER A`) | *(Omitted completely)* | **`ほんまに可愛気ない……`** (`diag_04`, overlapping Cues 130–131) | **Uncaptioned overlapping background dialogue (High significance)**: Forms the middle link of E03's 3-point `可愛気ない` lexical chain (Cue 22 -> `08:17` -> Cue 325), confirming Nagahama's earlier appraisal has spread among club members. |
| 3 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `09:44`–`09:45` | Cue 164 | `ララ` | `え？` | **`ん？` / `お？`** (`diag_06`, closed nasal/rounded hum) | **Interjection mismatch**: Audible realization is a closed puzzled hum, not an open-vowel `え？`. |
| 4 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `10:03`–`10:05` | Cue 170 | `幼少期の祥弥` | `かっこいいなぁ` | **`かっこええなぁ！`** (`diag_07`) | **Dialect standardization**: ABEMA SRT standardizes Young Yoshiya's authentic Kansai `かっこええなぁ！` into `かっこいいなぁ`, obscuring the clean childhood-Kansai (`かっこええ`, Cues 170, 270, 271, 280) vs. teenage-standard (`かっこいい`, Cues 281, 320, 322, 345) opposition. |
| 5 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `10:05`–`10:06` | Between Cues 170 & 171 | `幼少期の祥弥` | *(Omitted completely)* | **`すげー！`** (`diag_07`, immediately before Young Mari's Cue 171 `はぁ……`) | **Complete lexical omission**: Omitting Young Yoshiya's shout `すげー！` also caused downstream CSV alignment drift (`YOUNG YOSHIYA` mistakenly assigned to Young Mari's Cue 171 `はぁ……`). |
| 6 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `15:13`–`15:14` | Cue 268 | `男子部員` (`MALE CLUB MEMBER A`) | `入れるでー!` | **`そこ入れるでー！`** (`diag_10`) | **Partial lexical omission**: Deictic adverb `そこ` is clearly audible at onset but dropped from caption. |
| 7 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `18:58`–`18:59` | Cue 335 | `祥弥` | `すいません!!` | **`っさっせん！` / `っせん！`** (`diag_12`) | **Fast-speech athletic phonetic reduction**: Heavy colloquial contraction characteristic of apologizing to a school authority; documented as phonetic reduction rather than semantic error. |
| 8 | `SUBTITLE_DIVERGENCE_SUSPECTED` | `23:15`–`23:18` | Cue 383 | `江万` (`Ema [EN-META READING]`) | `あ～ はい そーですか～……` | **`（嗚咽）あ、そうですか……`** (`diag_14`, **no `はい`**) | **Lexical insertion + prosodic/orthographic mismatch**: Caption inserts an unspoken `はい` and uses casual drawn-out `あ～`/`そーですか～`, whereas Grandma is audibly choking back sobs (`ええ はい` occurs only in Cue 384 after the cut to speakerphone). |

### 6.2 Verified Non-Divergences (Valid Kanji-to-Dialect Phonological Realizations)
These items show authentic Shiga/Kansai spoken realizations of standard Japanese orthography and are **NOT** subtitle errors:
- **Cue 37 (`03:45`, `diag_01`, Mari)**: `家おっとって` -> audibly `いえ おっとって` (standard `いえ` reading + Kansai `おっとって`).
- **Cue 195 (`11:20`, `diag_16`, `江万`)**: `事情も何も分からん子を 置いとけへんで` -> audibly **`なんも`** (valid Kansai realization of `何も`).
- **Cue 222 (`12:31`, `diag_09`, Mari)**: `そんなに長く 家置いとけへんで` -> audibly **`うち おいとけへんで`** (valid Kansai realization of `家` as `うち`, contrasting tellingly with Mari's own `いえ` at Cue 37).
- **Cue 394 (`23:45`, `diag_15`, Mari)**: `これ あんたの金で買うたんちゃうやろ` -> audibly **`こうたんちゃうやろ`** (standard Kansai u-onbin of `買うた`).
- **Kansai 1-mora noun lengthening**: `目` -> **`めー`** (Cues 65, 74, 173, 187, 190, 323, 329) and `気` -> **`きぃ`** (Cues 83, 191, 316).

### 6.3 Notable Uncaptioned Expressive Vocalizations & Ambient Walla (Non-Divergence Inventory)
Tracked separately from hard caption divergences for vocal-performance completeness:
- `00:28` Lara resolute nod `うん`; `04:52` Keiko soft first sigh (`diag_02`); `05:18` Keiko warm chuckle; `05:34`–`05:36` Young Mari `うーん` / startled `わっ！`; `05:53` Mari startled `あっ`; `07:10` Lara shuddering sigh; `08:06` Lara tap-water gasp; `10:10`–`10:14` Father (`誠`) faint puzzled `おお？`/`ん？`/`あっ`; `10:41` Young Mari nod `うん`; `12:14` Mari sharp breath `はっ` + snatch grunt (`diag_09`); `12:25` Lara faint `ん？`; `15:13.0` Yoshiya baffled `は？` (`diag_10`); `15:12`–`16:40` ambient ringside boxing walla (`足！足！`, `休むな！`, crowd cheer `おおおお！` at `18:54` in `diag_12`); `17:00`, `18:27`, `18:37` Lara sharp gasps `はっ！`; `21:12` Lara awed lake gasp; `23:40` Lara delighted squeal; `23:45` Mari playful half-sigh `あー……` (`diag_15`).

---

## 7. Complete `dialogue_index.csv` Speaker Attribution Audit

All 399 rows of `dialogue_index.csv` were audited directly against primary audio/video and E03 ED cast credits.

### 7.1 Misattributed to `SIGN` (7 of 7 `SIGN` Rows — All 7 Are Spoken Dialogue)

| Cue | Time (`MM:SS`) | ABEMA SRT Text | CSV `paired_speaker` | Verified True Speaker | Verification Basis |
|---|---|---|---|---|---|
| 14 | `00:51` | `お兄ちゃんと一緒に始めて もう10年続けてる` | `SIGN` | **`茉里` (`MARI`)** | Continuous Mari VO over newspaper inset (`00:51`) |
| 15 | `00:55` | `誰よりも 強くなりたい` | `SIGN` | **`茉里` (`MARI`)** | Continuous Mari VO |
| 134 | `08:26` | `もうすぐ大会やな……` | `SIGN` | **`草津` (`KUSATSU [EN-META READING]`)** | Direct gruff baritone following Cue 132 `うーーん......` |
| 170 | `10:03` | `かっこいいなぁ` *(audible `かっこええなぁ！`)* | `SIGN` | **`幼少期の祥弥` (`YOUNG YOSHIYA`)** | Excited boy voice watching boxing on TV (`diag_07`) |
| 309 | `17:23` | `だからお世話になったマリには / お礼がしたくて……` | `SIGN` | **`ララ` (`LARA`)** | Continuous Lara speech holding out gift box |
| 396 | `23:51` | `口の中で ほどけるっていうか……` | `SIGN` | **`ララ` (`LARA`)** | Continuous Lara cake raving (`diag_15`) |
| 397 | `23:52` | `……あほ` | `SIGN` | **`茉里` (`MARI`)** | Soft smiling Mari overlap over Cue 396 (`diag_15`) |

### 7.2 Wrong Character Attributions (8 Rows)

| Cue | Time (`MM:SS`) | ABEMA SRT Text | CSV `paired_speaker` | Verified True Speaker | Verification Basis |
|---|---|---|---|---|---|
| 73 | `05:46` | `ハハハ` | `YOUNG MARI` | **`恵子` (`KEIKO [EN-META READING]`)** | Adult female laugh over Young Mari's `お母さんずるい！` |
| 88 | `06:24` | `でも そんなん中学の話です` | `KUSATSU` | **`長浜` (`NAGAHAMA`)** | Nagahama protesting, immediately cut off by Kusatsu's `長浜` (Cue 89) |
| 144 | `08:58` | `ただい……` | `EMA` | **`茉里` (`MARI`)** | Mari opening door, cut off by Grandma's `何やってんねん!` (`diag_05`) |
| 171 | `10:06` | `はぁ……` | `YOUNG YOSHIYA` | **`幼少期の茉里` (`YOUNG MARI`)** | Soft awe-struck girl exhale after Young Yoshiya's uncaptioned `すげー！` (`diag_07`) |
| 248 | `14:09` | `……ん？……` | `LARA` | **`グレイス` (`GON (GRACE)`)** | Low gruff reaction from fish tank as Lara declares she is leaving |
| 274 | `15:37` | `はぁー!` | `KEIKO` | **`幼少期の茉里` (`YOUNG MARI`)** | Delighted child gasp holding new embroidered `茉里` gloves |
| 331 | `18:52` | `ううう……` | `MALE CLUB MEMBER D` | **`ララ` (`LARA`)** | High female ringside whimper watching rematch (`diag_12`) |
| 333 | `18:57` | `はい` | `MALE TEACHER` | **`祥弥` (`YOSHIYA`)** | Crisp male youth reply sandwiched between teacher's Cues 332 & 334 (`diag_12`) |

### 7.3 Blank `paired_speaker` Rows Filled (17 of 17 Rows)

| Cue | Time (`MM:SS`) | ABEMA SRT Text | Verified True Speaker / Source |
|---|---|---|---|
| 17 | `01:04` | `ハァ......ハァ......ハァ......` | **`茉里` (`MARI`)** — running exertion breaths |
| 24 | `01:34` | `ハァ…ハァ…ハァ…` | **`ララ` (`LARA`)** — breathless jogging collapse |
| 53 | `04:54` | `はぁ......` | **`恵子` (`KEIKO [EN-META READING]`)** — weary amused sigh (`diag_02`) |
| 117 | `07:40` | `ん？` | **`グレイス` (`GON (GRACE)`)** — noticing Lara left mid-speech |
| 132 | `08:21` | `うーーん......` | **`草津` (`KUSATSU [EN-META READING]`)** — pensive low hum (`diag_04`) |
| 142 | `08:50` | `え…!?` | **`副部長` (`VICE CAPTAIN`)** — startled gasp at spar ultimatum |
| 179 | `10:30` | `ん……？` | **`恵子` (`KEIKO [EN-META READING]`)** — startled soft response (`diag_08`) |
| 192 | `11:13` | `キャーーッ` | **Off-screen animal / cat-like night screech** (non-human ambient vocalization) |
| 201 | `11:34` | `え？` | **`茉里` (`MARI`)** — caught off-guard by Grandma's `あんたは大丈夫か？` |
| 215 | `12:15` | `あっ` | **`ララ` (`LARA`)** — startled yelp as Mari snatches charm (`diag_09`) |
| 225 | `12:58` | `ふ〜ん` | **`祥弥` (`YOSHIYA`)** — relaxed hallway hum before bathroom shock |
| 256 | `14:30` | `あ…` | **`祥弥` (`YOSHIYA`)** — noticing Lara walking past with luggage |
| 260 | `14:51` | `……ッ` | **`長浜` (`NAGAHAMA`)** — clipped grunt taking jaw punch |
| 314 | `17:42` | `ははっははは……!` | **`茉里` (`MARI`)** — genuine tension-breaking laugh (`diag_11`) |
| 353 | `19:38` | `ふーん……` | **`茉里` (`MARI`)** — skeptical amused hum |
| 364 | `20:21` | `えっ……` | **`ララ` (`LARA`)** — stunned tearful gasp after Mari's `分かった` |
| 374 | `20:53` | `え……?` | **`ララ` (`LARA`)** — hushed breathy gasp after `おもろい奴はすきや` (`diag_13`) |

### 7.4 Notable Confirmed Tricky CSV Attributions
- **Cue 94 (`06:38`, `......はい`)**: Confirmed **`NAGAHAMA/MARI`** two-voice unison.
- **Cue 259 (`14:36`, `はい`)**: Confirmed **`NAGAHAMA` solo** (`diag_17`), underscoring Mari's silent tension before the spar.
- **Cues 332 & 334 (`18:56`–`18:57`, `まったく` / `以後気をつけるように`)**: Confirmed distinct glasses-wearing school-gate **`MALE TEACHER`** (visually distinct from Coach `草津` in `specB_check_18m58s.jpg`, though uncredited as a separate role in ED cast credits).
- **Cue 386 (`23:22`, `どうか どうか よろしくお願いします`)**: Confirmed **`グレイス` (`GON (GRACE)`)** via direct unfiltered room acoustics vs. speakerphone-filtered Grandma on Cues 384–385 (`diag_14`).
