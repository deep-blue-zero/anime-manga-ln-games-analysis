---
document_id: SYL_AV_E12_SPEC_B_LANGUAGE
episode: "Episode 12 — 第12話「さよならララ」"
specialist_role: "Independent Blind Specialist B (Japanese Language & Vocal Performance)"
freeze_state: FROZEN
blind_order_achieved: true
calibration_clock: "MKV = ABEMA - 0.137 s (verified deterministically across all 376/376 cues)"
primary_text_witness: "さよならララ.S01E12.さよならララ.WEBRip.ABEMA.ja[cc].srt (376 cues, untouched)"
primary_audio_witness: "ep12.complete-audio.flac (44.1 kHz, 2 ch, 16-bit, 1440.125 s; 21 surgical PCM WAV clips <= 30 s)"
primary_av_witness: "E12_seg1..seg4 MP4s (00:00–24:01) + 12 batched NVDEC 1080p MKV verification stills"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Independent Blind Specialist B Audit: Japanese Language & Vocal Performance — Episode 12 (第12話「さよならララ」)

---

## 1. Empirical Capability Verification, Subtitle Witness Parity & 1080p Cast/Staff Credits

### 1.1 Direct Media Perception Verification
Direct audiovisual and lossless audio perception was verified empirically via `read_file` across:
1. **Four continuous AV MP4 segments** covering the complete runtime `00:00–24:01` (`E12_seg1_00m00s_06m10s.mp4`, `E12_seg2_06m00s_12m10s.mp4`, `E12_seg3_12m00s_18m10s.mp4`, `E12_seg4_18m00s_24m01s.mp4`).
2. **Twelve batched `-hwaccel cuda` 1080p MKV stills** stored in `01_Working_Media\E12\spec_b\stills\` verifying OP/ED cast & sound/translation credits, TV news telops, boxing trophy plaque, smartphone moving-company chat, Seta Station platform sign, gallery painting viewer (`C330`), and Ōtsu residence exterior (`C331`).
3. **Twenty-one short lossless 16-bit PCM WAV clips** (`wav01`–`wav21`, each `12–30 s`, `2.02–5.05 MB`) extracted directly from `ep12.complete-audio.flac` into `01_Working_Media\E12\spec_b\wav\`, enabling micro-level verification of Japanese articulation, Kansai pitch/morphology, uncaptioned breaths/gasps/sobs/backchannels, background PA announcements, and audible-vs.-caption divergences.

### 1.2 Untouched ABEMA CC SRT vs. Aligned Derivative Witness Parity
Note on file location: the assignment path `03_ai_analysis\subtitles\SL_ep12_ja.aligned.srt` did not exist on disk; the actual aligned derivative Japanese witnesses located in `01_subtitles\japanese_aligned_ass\` (`ep12.ja.aligned.srt` and `ep12.ja.aligned.ass`) were deterministically compared against the untouched primary ABEMA Japanese CC SRT (`さよならララ.S01E12.さよならララ.WEBRip.ABEMA.ja[cc].srt`):

| Check | Untouched ABEMA CC SRT | `ep12.ja.aligned.srt` | `ep12.ja.aligned.ass` | Result |
|---|---:|---:|---:|---|
| Cue count | 376 | 376 | 376 | **Exact parity (376/376)** |
| Index / verbatim text diffs | baseline | **0 diffs** | **0 diffs** | **100% verbatim text match** |
| Start-time delta (`aligned - ABEMA`) | — | min `-0.137 s`, max `-0.137 s` (1 unique value) | — | **Uniform `-0.137 s` shift verified** |
| End-time delta (`aligned - ABEMA`) | — | min `-0.137 s`, max `-0.137 s` (1 unique value) | — | **Uniform `-0.137 s` shift verified** |

All timestamps below report the **calibrated MKV episode clock (`MM:SS.ss = ABEMA - 0.137 s`)**, alongside exact ABEMA cue indices (`C001`–`C376`) and verbatim untouched ABEMA Japanese text.

### 1.3 Verified 1080p Cast, Sound, Music & Translation Staff Credits (E12 Only)
All 20 cast credits and sound/music/translation credits were read directly from 1080p MKV frames (`stills\02_op_music_05m31s.png`, `03_op_sound_05m36s.png`, `05_cast_card1_18m41s.png`, `06_cast_card2_18m44s.png`, `07_ed_sound_19m52s.png`, `08_ed_trans_20m38s.png`). No voice actors are identified by ear; cast-to-character bindings unspoken in E12 dialogue are isolated in Section 7 (`[GENUINELY_OPEN]`).

- **OP Music & Sound Credits (`05:31`, `05:36`)**:
  - 音楽: yuma yamaguchi / 音楽プロデューサー: 水鳥智栄子 / 音楽制作: KADOKAWA
  - 音響監督: 山田 陽 / 音響効果: 鋤柄 務
- **ED Cast Card 1 (`18:41`, 11 roles)**:
  1. ララ — 菱川花菜
  2. 茉里 — 川石奈奈
  3. グレイス — 深見梨加
  4. ルカ — 村瀬歩
  5. リサ — 津田美波
  6. コータ — 山本和臣
  7. ローワン — てらそままさき
  8. ルナ — 井上ほの花
  9. ラウラ — 庄司宇芽香
  10. レア — 鈴木みのり
  11. ローザ — 高木美佑
- **ED Cast Card 2 (`18:44`, 9 roles; 20 total)**:
  12. 祥弥 — 大野智敬
  13. 誠 — 真殿光昭
  14. 江万 — 住友七絵
  15. ひめか — 倉丸莉子
  16. 瀬田 — 福田賢二
  17. レオ — 伊藤彩沙
  18. リグモア — 石原夏織
  19. TVアナウンサー — 喜多有里子
  20. 電車アナウンス — 世戸さおり
- **ED Sound & Support/Translation Credits (`19:52`, `20:38`)**:
  - 整音: 鶴巻慶典 / 音響制作: サウンドチーム・ドンファン / 音響制作担当: 有馬加奈子 / 録音スタジオ: studio Don Juan
  - 制作支援: 幸田遼太朗・薛 松・内田晴仁 / 車両協力: 小松通商株式会社 / 英語翻訳協力: 長谷川博美

### 1.4 Diegetic Onscreen Japanese Text Verified in 1080p
- **TV News Telop (`01:53`, `01_tv_telop_01m53s.png`)**: Badge `困惑`; headline `大津市で異常現象 / 空が赤く変色、原因は不明 / "原因不明のガス"発生か？`; chyron `滋賀・大津市 / きょう`.
- **Boxing Trophy Plaque & Photo (`10:06`, `04_trophy_photo_10m06s.png`)**: `第22回 全国U18 / ジュニアボクシング大会 / 女子最優秀選手賞 / 2026(令和8)年8月23日 / 琵琶湖アリーナ / 公益社団法人日本ボクシング連盟 / 会長 中村 […]`; photo backdrop checkered `滋賀県`.
- **Lara's Smartphone Moving-Company Chat (`21:35`, `09_phone_chat_21m35s.png`, clock `10:44`)**:
  - Mover (`10:30`, business keigo): `本日のご引越しについて / 確認のご連絡です` / `現在のところ到着は / 15:00～16:00ごろを / 予定しております`
  - Lara (`10:43`, polite *desu* + hiragana): `はい！だいじょうぶです` (compose field holds `よ` as she begins typing `よろしく…`).
- **JR Biwako Line Station Sign (`21:39`, `10_seta_sign_21m39s.png`)**: Platform 2 sign `瀬田 / せた Seta` (`みなみくさつ` left / `いしやま →` right, westbound).

---

## 2. Complete Chronological Audit of Japanese Dialogue, Vocal Performance & Nonverbal Vocalizations (`00:00–24:01`)

> **Speaker-labeling discipline (blind E12 scope):** Only four personal names are spoken aloud in E12 (`ララ`, `まり/茉里` [surname `大津`], `コータ`, `ルナ`) plus three kinship forms (`お父さま`, `お父ん`, `お兄`). Characters whose credited names are unspoken in E12 are cited by visual/relational role (e.g., *Merfolk Father*, *Blue-Haired Sister*, *Hooded Witch*, *Blond Painter*, *Mari's Older Brother*, *Ōtsu Father*, *Ōtsu Grandmother*, *Gallery Girl*), with candidate cast-card bindings quarantined in Section 7.

### 2.1 Cold Open: Address-Form Chorus & Unidentified Interior/Reverbed Question (`00:00–00:30` | `C001–C011` | `wav01`)
- **Acoustic staging (`wav01`, `00:00–00:30`)**: Over solo piano and long hall reverb, ten consecutive vocatives of `ララ` map Lara's entire social ecosystem across merfolk vs. human worlds through address suffixes and vocal texture alone:
  1. **Merfolk Father** (`00:03.37`, `C001`: `ララ……`): deep, solemn, reverbed baritone-bass; bare name.
  2. **Four Mermaid Sisters** (`00:08.07–00:14.51`, `C002–C005`: `ララ……` ×4): distinct feminine timbres layered with soft hall reverb — rising warm `ラーラー` (`C002`) → crisp composed (`C003`) → melodic (`C004`) → poised (`C005`); all bare name.
  3. **Human Address Spectrum** (`00:15.31–00:21.18`, `C006–C009`):
     - `C006` (`00:15.31`, `ララちゃん……`): Mari's Older Brother — casual, upbeat Kansai-laced drawl (`ラーラちゃーん`), familial diminutive `-ちゃん`.
     - `C007` (`00:17.01`, `ララさん`): Older male kitchen/chef figure — calm, respectful workplace `-さん` (the episode's *only* occurrence of `ララさん`).
     - `C008` (`00:18.25`, `ララちゃん……`): Soft-spoken older female/masked figure — tender `-ちゃん`.
     - `C009` (`00:19.85`, `ララ……`): Blond Painter — earnest, close-mic bare `ララ`.
  4. **Reverbed Ethereal Question** (`00:22.99–00:28.02`, `C010–C011`: `ララ……` / `本当は……何が 欲しかったの……？`): Clear, light, reverbed Standard feminine voice ending in soft questioning `の`. Acoustically distinct from Mari's Kansai timbre and later repeated verbatim in `C221` (`13:36.05`, `wav10`) immediately before the Hooded Witch's contralto echo (`C222–C223`). Alternative interpretations of speaker identity (Lara's own interior echo vs. an unpictured merfolk/spectral interlocutor) are logged in Section 7.

### 2.2 Submerged Throne Confrontation & Palace Collapse (`00:36–01:46` | `C012–C033` | `wav02`)
- **Merfolk Father's archaic royal diction (`00:37–01:31`, `C012–C030`, `wav02`)**: Slow, labored, echoing patriarchal register marked by archaic possessive `わが` (`C017`: `わが......王家の槍の 力で......`), disparaging plural `醜い人間ども` (`C019`, `C026`), blunt superior-to-subordinate `おまえ/お前` (`C013`, `C020`, `C024`), imperative `果たせ` (`C023`: `プリンセスのさだめを果たせ`), and literary `良い` pronounced explicitly as archaic **`よい`** rather than colloquial `いい` (`01:28.62`, `C030`: `わからなくて 良い……`). Notably, `C019` (`01:05.89`) uses the kanji **`脚`** (`醜い人間どもの脚は......`), establishing the curse motif redeemed in `C376`.
- **Lara's vocal breakdown & overlap (`wav02`, `01:04–01:34`)**:
  - `C014–C016` (`00:44.77–00:50.01`): Three escalating deferential calls of `お父さま！` shifting from disbelief to desperation.
  - `C021` (`01:13.17`, `......なに を......`): Barely voiced, stunned breath immediately overridden by the Father's `今こそ......` (`C022`, `01:13.94`).
  - **`SUBTITLE_DIVERGENCE_SUSPECTED` (`C027–C028`, `01:23.88–01:26.15`, `wav02`)**: ABEMA CC SRT renders `わっ……` / `わ` as a consonant stutter anticipating `わからないっ！` (`C029`, `01:26.15`). Lossless PCM (`wav02`, `00:20–00:22`) reveals **two choked, breathy sobbing gasps (`はっ……はっ……`)** overlapping the Father's `清め……そして…醜い人間どもを……` (`C026`) before Lara breaks into a sharp, high-pitched refusal `わからないっ！` (`C029`). (Alternative hypothesis: an extremely breathy/devoiced bilabial onset `[ɸa/wa]` swallowed by sobbing breath; flagged transparently without overriding ABEMA text.)
  - **Uncaptioned nonverbal (`01:31–01:33`, `wav02`)**: Alarmed sharp gasp from the Blue-Haired Sister as the throne destabilizes, leading into her urgent Standard Japanese warnings `だめ 崩れはじめた……！ / ララ！お父さまを！` (`C031–C032`, `01:35–01:41`).

### 2.3 TV Broadcast, Ōtsu Emergency Phone Call & Misty Shoreline Flight (`01:50–02:26` | `C034–C049` | `wav03`)
- **Institutional broadcast vs. panicked Shiga/Kansai household (`01:50–02:10`, `C034–C044`, `wav03`)**:
  - TV Announcer (`C034–C036`, `01:50.81–01:59.85`): Neutral Standard news cadence (`滋賀県・琵琶湖では今月…`). `C037` (`01:59.25`, `……な……`) is `[CC-NORM]` trailing TV audio (`生態系の乱れなど`) + faint toothbrush-in-mouth murmur from Ōtsu Father as his phone rings.
  - **Mari's Older Brother (telephone-filtered, frantic Kansai, `C038–C042, C044`)**: Immediate regional immersion — kinship `お父ん！` (`C038`), Kansai negative existential `いーひんねん` (`C040`), plural `俺ら` + contracted past `探してんけど` + `あかんねん！` (`C042`), `電話してんけど` (`C044`).
  - **CONFIRMED `SUBTITLE_DIVERGENCE_SUSPECTED` (`C040`, `02:02.92`, `wav03`)**: Brother audibly shouts **`まりがいーひんねん！`** with a clear nominative particle `が`, whereas ABEMA CC SRT omits `が` (`茉里いーひんねん！`).
  - **Uncaptioned nonverbals (`wav03`, `02:07–02:09`)**: Sharp stunned gasp as Ōtsu Father pulls the toothbrush from his mouth right before `茉里……！` (`C043`, `02:08.29`), while low-level uncaptioned TV news speech continues beneath the phone call.
- **Shoreline flight (`02:10–02:26`, `C045–C049`, `wav03`)**: Blue-Haired Sister shouts `コータ！` (`C045`, `02:10.26` — the episode's only spoken naming of `コータ`) in ragged, winded, running-breath phrasing across `C046–C049`, punctuated by an **uncaptioned startled gasp (`02:23`)** and **Kōta's faint cloth-muffled exhale (`02:24–02:25`)**.

### 2.4 Entombed Sisters' Clam-Shell Chorus: Lullaby-to-Indictment Pivot (`02:41–04:24` | `C050–C085` | `wav04`, `wav05`)
- **Lara's solitary despair & plea (`02:41–03:13`, `C050–C060`)**: Hollow whispered hopelessness (`もう どこにも 帰れない......`, `C050–C052`) escalates into tear-strained defense of humans (`人間たちは……醜くなんか ないっ` / `できるわけないのっ！ / 愛する者を…… / 刺し貫くっ……なんて…！`, `C055–C060`), retaining formal `お父さま` and soft feminine `のっ`.
- **Chorus Part 1 — Ethereal longing (`03:13–03:44`, `C061–C071`, `wav04`)**: Multiple reverbed feminine voices weave overlapping calls over hollow cavern ambience:
  - `C061` (`03:13.56`): Breathy `……ララ……` followed by an uncaptioned long airy sigh (`03:16–03:18`).
  - `C062–C065` (`03:18.33–03:25.30`): Soft `ララの声が…… / きこえる……` interrupted by **Lara's close-mic whispered recognition `ル…ナ……` (`C064`, `03:22.63`)** — verifying `ルナ` as one of the entombed mermaid sisters in E12 dialogue — immediately overlapped by another sister's `きこえる` (`C065`) + airy gasp (`03:24.8`).
  - `C066–C071` (`03:25.94–03:44.45`): Reverent, pleading voices (`光ある……プリンセスの 声 が……` / `愛 する / 妹の 声が……`, deep warm alto followed by sharp echoed breath intake at `03:33.6`; `ララ……光を与えて…… / 私たちに……あなたなら…… / それが 出来る……` with gentle voice layering on `C070–C071`).
- **Chorus Part 2 — Acoustic fracture into vengeance (`03:46–04:24`, `C072–C085`, `wav05`)**:
  - `C072–C075` (`03:46.16–03:56.70`): Pleading softens into coercion (`だから 今度こそ…… / さし つらぬいて / 人間の 魂を…… / 醜い人間たちの 心 を……`).
  - `C076–C081` (`03:56.77–04:10.38`): Sharp ice-cold vocal pivot as a low raspy `憎い……` (`C076`) overlaps a trembling younger voice (`人間たちが 憎い……`, `C077`), a steady low accusation (`私たちから 光を奪った……`, `C078`), and a tight strained `愛する貴方の気持ちを裏切った…… / 人間たちが……` (`C079–C080` — note sole kanji **`貴方`** in the entire SRT!). At `04:08.2` (`wav05` `00:14.2`), a **metallic blade-unsheathing SFX** literally bisects `人間たちが……` from the stinging hiss `憎い……` (`C081`).
  - `C082–C085` (`04:11.15–04:23.89`): After watery sloshing beneath `今も……あの憎しみが消えないから.....` (`C083`), **all water SFX and cavern reverb abruptly cut to dry vacuum at `04:19.8`**, leaving an eerily intimate close-mic whisper: `ずっと / 泣いてるんでしょ……？` (`C084–C085`). Stripping acoustic distance turns external choral pressure into an invasive interior accusation.
- *(OP Song & Credits `04:25–05:55`; zero spoken dialogue.)*

### 2.5 Misty Shoreline Confrontation: Mari's Three-Part Register Sandwich & Pragmatic Inversion (`06:10–08:49` | `C086–C132` | `wav06`)
- **Guarded initial exchange (`06:10–07:00`, `C086–C100`)**: Blue-Haired Sister speaks in crisp, cool Standard Japanese (`なぜ……あなたが ここに……`, `何しに来たの`, `C086–C090`). Notably, Mari—whose natural baseline everywhere else is unguarded Kansai—switches into **Standard Japanese and polite *masu* forms** when addressing this unfamiliar merfolk elder: `私はララに……会わなきゃいけない` (`C091`, Standard `-なきゃ`), `ララには来るなって言われました` (`C093`), `ありがとう ございます` (`C100`).
- **Blue-Haired Sister's escalating tirade (`07:11–08:12`, `C101–C122`)**: Begins in cool aristocratic feminine Standard (`死ぬわよ`, `見えないでしょう……？`, `見えないわ`, `C101–C108`) before cracking into high-strung emotional fury (`ただの人間がっ / ララを / ……私たちを理解することなんてできないっ！ / 私たちは……光ある気高き者なの！`, `C117–C122`).
- **Mari's Pragmatic Register Sandwich (`08:15–08:26`, `C123–C125`, `wav06`)**:
  1. `C123` (`08:15.36`): **Standard polite *masu***, flat and composed: `私には見えません ララの 心なんて……`
  2. *~1-second wind-swept pause (`08:19.3–08:20.4`)* → `C124` (`08:20.66`): **Drops straight into unguarded Kansai vernacular**, softer and more intimate: `……近づかんと 分からへんから……` (authentic Kansai `-んと` + `-へん` downward cadence).
  3. `C125` (`08:24.03`): Gravel footsteps crunch forward as she snaps back to **decisive Standard polite *masu***: `だから 行きます`
  - **Sociolinguistic force**: Mari encloses her personal emotional truth (Kansai core) inside a respectful social boundary (Standard *masu* frame), declining to match the elder's rage while refusing to yield.
- **Kōta's confession & Blue-Haired Sister's pragmatic inversion (`08:29–08:49`, `C126–C132`, `wav06`)**:
  - `C126–C130` (`08:29.00–08:41.72`): Kōta speaks in a fragile, breathy, trembling boyish voice muffled slightly by his cloth wrap, combining humble `僕` (`C127`, `C130`) with reverential **`ララさま`** (`C128` — sole occurrence in E12): `愛する者を刺しつらぬく なんて…… / 僕も / ララさまに させたくない / 愛する人が…… / 僕にも 居る から……`.
  - **Uncaptioned nonverbals (`wav06`, `08:38–08:43`)**: Precisely on `愛する人が……` (`08:38.0`), the Blue-Haired Sister lets out a **sharp, startled, tear-choked gasp (`はっ…`)**, followed by shaky wet sobbing breaths directly under `僕にも居るから` (`08:39–08:42`) and a choked catch (`っ…`, `08:43.0`).
  - `C131–C132` (`08:44.25–08:48.96`): Her voice breaks high and wet with tears on `……大 嫌い…… / 人間……なんて……！！`. **Pragmatic inversion**: literally "I hate humans!", yet prosodically (cracking sob, blushing posture in `seg2`, vocal surrender) it operates as overwhelmed reluctance admitting she is moved by Kōta's devotion.

### 2.6 Okishima Rescue Call: Kansai Multi-Party Banter & Accountability (`08:55–09:51` | `C133–C158` | `wav07`)
- **Full Kansai immersion (`08:55–09:16`, `C133–C143`)**: Back on the phone with family, Mari's Standard politeness vanishes completely: kinship `お兄 聞こえる？` (`C135`), Kansai `沖島` (`C138`), `ごめんな 全然電波つながらへんくて……` (`C140`), `ごめん……でも 大丈夫やで` (`C143`). Her brother fires back in rapid Shiga/Kansai (`何や訳わからへん……今どこにおんねん`, `C137`; `あほ！ / とにかくな 今 大騒ぎや！`, `C141–C142`).
- **Acoustic perspective switching & multi-speaker dynamics (`09:16–09:51`, `C143–C158`, `wav07`)**:
  - At `09:18.1` (`C144`), Mari's voice shifts from direct open-air audio to **telephone-filtered** on authentic Kansai u-onbin `ララにおうたら戻る` (会う → おうたら) as visuals cut to the pier.
  - Brother's stunned `は！？ララちゃん……？` (`C145`) is immediately cut across by the Blond Painter shouting `ララ！？ / 大津さん！ララおるん！？` (`C146–C147`) — revealing a striking **asymmetric address pair**: respectful surname+`-さん` (`大津さん`, also `C158`) for Mari alongside bare given name `ララ` and casual Kansai `おるん！？` + 1p `俺` (`C149`, `C154`).
  - Rapid turn-taking (`C148–C154`): Mari's deadpan `おるみたい` (`C148`) → Painter's rushing `良かった……！俺もそっち行く！` (`C149`) → Mari's clipped instant veto `無理や` (`C150`) → Brother's gruff Kansai reprimand **`何言うてんねん おまえ`** (`C151`, pronounced `なにゆうてんねん おまえ`) → Painter's gravel-pacing, breathless, voice-cracking confession `だって…… / 分からん……でも / 俺が……ララを傷つけた……` (`C152–C154`, sharp choked inhale at `09:32.5` + shaky uncaptioned exhale at `09:37.0`).
  - **Mari's pragmatic masterpiece (`09:40–09:47`, `C155–C157`, `wav07`)**: After 3 seconds of wave-lapped silence, Mari replies deadpan: `知らん` (`C155`) → triggering an **uncaptioned startled `あっ…` from the Painter (`09:41.3`)** → Mari follows without hesitation: `知らんから 直接言い` (`C156`, pronounced authentic Kansai imperative **`ちょくせつゆい`**) → acoustic perspective switches back to clear direct shore audio as Mari's tone softens into quiet resolve: `ララのこと 連れて 帰るから……` (`C157`). Pragmatically, `知らん` refuses to absolve him by proxy while `直接言い` demands face-to-face accountability once she brings Lara safely home.

### 2.7 Shell-Shore Climax, Autonomous Strike & Rotor-Drowned Horror (`09:55–13:08` | `C159–C215` | `wav08`, `wav09`)
- **Register collision: Mythic Standard Tragedy vs. Grounded Kansai Everyday (`09:55–12:18`, `C159–C206`)**:
  - Lara (`C160–C192`): Speaks in fragile, formal-leaning Standard Japanese saturated with mythic fatalism (`本当の愛`, `200年の眠り`, `喰らい合う さだめだけ`, `プリンセスが……消えれば いい……`, `私とあなたは ちがう……`, `来ないでっ！`), addressing Mari as `まり` (`C160`) and `あなた` (`C164`, `C168`, `C186`, `C191`).
  - Mari (`C181–C206`, `wav08` from `11:54`): Counters Lara's myth with concrete memory and Kansai warmth — `約束したやろ / 私がプロボクサー / あんたは特大ケーキ 作るんやって` (`C182–C184`). Crucially, Mari **agrees with Lara's premise (`私とあんたは 違う`, `C194`)**—translating Lara's distant `あなた` into intimate Kansai `あんた`—and reframes difference through affectionate blunt insults (`あんたはアホで / 迷惑で / いつも私の邪魔 してきて……`, `C195–C197`).
  - **Climactic Kansai argument (`11:54–12:18`, `C198–C206`, `wav08`)**:
    - `C198–C200`: `だから…… / あんたとおると…… / 一人じゃないって思えた` (Kansai `おると` vs. Standard `いると`; soft audible breath catch at `12:00.1`).
    - `C201` (`12:02.32`): Calm, unraised dismissal of Lara's entire destiny framework: `……さだめなんて 知らん……`.
    - `C202–C206` (`12:06.39–12:17.53`): Tender `ララ……` followed by an **explicit pronoun-scope self-repair**: singular `あんたは……` (`C203`) → inclusive plural **`私たちは……`** (`C204`) → aching, rising, open-handed Kansai rhetorical tag `誰かを愛するために / 生まれてきたんちゃうん？` (`C205–C206`). Prosodically this `ちゃうん？` is vulnerable and inviting, not argumentative.
- **Silent violence (`12:18–12:45`, `wav08` tail)**: Score drops out completely to eerie quiet/wind; at **`12:20.1`** (`wav08` `00:26.1`) the autonomous blade cracks violently into Mari with **zero vocalization**—Mari is denied even a gasp or scream, maximizing shock.
- **Horror escalation under helicopter rotors (`12:45–13:08`, `C207–C215`, `wav09`)**: Continuous harsh mechanical helicopter rotor blades threaten to swamp speech. Across `C207–C214`, Lara repeats the single disyllabic name `まり` across a **five-stage vocal disintegration curve**:
  1. `C207` (`12:46.73`, `……まり……`): hollow, stunned, barely voiced whisper.
  2. `C208` (`12:48.43`, `まり……`): tighter, quivering urgency.
  3. `C209` (`12:49.70`, `まりっ`): sharp high glottal break.
  4. `C210–C213` (`12:53.74–13:01.71`, `まり！ / まり！ / だめ！起きて！ / まり！`): distant, wind-buffeted, voice-shredding screams fighting loud rotor wash.
  5. `C214–C215` (`13:01.78–13:05.72`, `ねぇ まり！ / 待って……！`): sudden return to close-mic choked weeping on `待って……！`, voice collapsing on `って`.

### 2.8 Void Awakening, Witch Rejection, Five-Fold `いたいっ` & Self-Authored Metamorphosis (`13:19–16:28` | `C216–C268` | `wav10`, `wav11`, `wav12`)
- **Void voices (`13:19–13:45`, `C216–C223`, `wav10`)**:
  - `C216–C220` (`13:19–13:35`): Whispered awestruck reverbed voices marveling at `愛する人 の……光……`.
  - `C221` (`13:36.05`, `本当は……何が欲しかったの……？`): **Acoustically identical voice/timbre/reverb to cold-open `C010–C011` (`wav01`)**—light, ethereal Standard feminine with soft `-の`.
  - `C222–C223` (`13:40.75–13:44.82`, `何が……欲しかった……？ / ララ`): **Sharp timbre contrast**—the Hooded Witch enters in a deep, smoky, velvety contralto with cavernous echo, stripping away the gentle `-の` particle into a bare, ominous interrogation.
- **Lara's violent refusal (`13:46–14:01`, `C224–C227`, `wav10`)**: Preceded by **uncaptioned raw effort grunts (`っ！/ くっ！/ うっ！`, `13:46.6–13:48.7`)** shattering crystalline blades, Lara rips into full chest-to-head-voice screaming (`みんな うるさいっ！ / 何も要らないっ！ / 私は……消えたってよかったの……！ / でもあなたは この世界に / ここにいなきゃ 駄目っ！`), with ragged gasping inhales (`13:52.5`) and a sustained raw shriek on `駄目っ！` colliding directly into an impact boom (`14:00.1`).
- **Agony sequence — Five-fold `いたいっ` ("it hurts", `14:20–14:36`, `C232–C236`, `wav11`)**:
  - Preceded by uncaptioned shocked gasp (`はっ…`, `14:20.2`) and three crunching impacts with choked cries (`あっ！/ っ！`).
  - Five iterations of `いたいっ` (adjective `痛い`, nakadaka pitch drive high on `-ta-`): `#1` (`C232`, `14:22.69`) sharp shriek cut by crunch + whimper `うっ…`; **`#2` (`C233`, `14:25.16`) drops into a hollow, deflated, breathless whisper-moan** (showing `[CC-NORM]` leveling in ABEMA SRT, which prints `いたいっ` identically across all five); `#3` (`C234`, `14:27.96`) rising strained cry; `#4` (`C235`, `14:30.57`) higher cracking tearful scream; `#5` (`C236`, `14:32.07`) stretched tearing shriek `いたーいっ！` severed into silence at `14:33.4`.
- **Self-reclaiming monologue & lexical echoing of Mari (`14:40–16:00`, `C237–C259`)**:
  - After despondent `動け ない...... / あなたを……救え ない…… / よみがえらなければ……よかった……` (`C237–C242`), a soft voice calls `ララ……` (`C243`, `15:08.30`).
  - Lara flips into tearful defiant self-affirmation (`ちがう…ちがう！ / よみがえってよかったのっ...！`, `C244–C245`), **explicitly quoting Mari's Kansai insults from `C195–C196` and absorbing them into her own mythic register**: `卑しくてっ……矮小でっ…… / アホで……迷惑でっ…… / 大馬鹿者のっ……人魚っ` (`C250–C252`). Note the striking **orthographic pronoun shift** in ABEMA SRT from kanji `私` (`C247`, `C256`) to bare hiragana **`わたし`** (`C248`: `それが……わたし……`, `C249`: `わたしはっ`, `C260–C262`: `わたし……` ×3) during stripped-down identity claims.
- **Metamorphosis scream & `/itai/` homophonic redemption (`15:59–16:28`, `C259` tail–`C268`, `wav12`)**:
  - Triadic `わたし……` ×3 (`C260–C262`, `16:01–16:06`) climbs step-by-step from breathy tearful whisper → pressed cry → cracking shout as crystalline shell fractures (`16:06.0`) and vocal score blooms (`16:07.5`).
  - Defiant roaring rejection of the merfolk dogma: `本当の愛なんかっ / 要らないっ` (`C263–C264`, `16:08–16:12`, tearing vocal strain on `要らないっ`).
  - Two surging cries of `明日もっ！` (`C265`, `16:13.90` → louder/higher `C266`, `16:18.68`, detonating directly into a metamorphosis sonic boom at `16:19.6`).
  - Climactic full-throated belt (`16:23.48–16:27.35`, `C267–C268`): `あなたがいる世界にっ` → micro-catch (`16:25.7`) → **`いたいっ！`** ("I want to stay/be [here]!").
  - **Phonological/Pragmatic Peak**: Exactly 1 minute 53 seconds after `C232–C236` (`いたいっ` = physical agony `痛い`), Lara screams the **exact same three-mora phonological sequence and identical ABEMA hiragana spelling `いたいっ！`** (`C268` = existential desire `居たい`), acoustically converting bodily torment into chosen presence.

### 2.9 Post-Crisis Deflation & Lake Biwa Floating Banter (`17:15–18:09` | `C269–C285` | `wav13`)
- **Comic release on the shore (`17:15–17:29`, `C269–C273`)**: Mari's Older Brother lets out an exhausted sigh `はあーー` (`C269`) and morbid Kansai joke `おれ 今日……お父んに殺されるかな……` (`C270`, sole hiragana `おれ` in E12!), before snapping `何 見てんねん` (`C271`) at the Blond Painter's dreamy Standard-leaning `今 空……光ったような……？` (`C272`) → deadpan `……は？` (`C273`).
- **Lake Biwa floating banter (`17:35–18:09`, `C274–C285`, `wav13`)**:
  - Over warm guitar/piano and gentle water lapping, Mari floats casually and asks in light upward curiosity: `私……ひょっとして 死んでた？` (`C274`, `17:36.29`). Lara answers with serene matter-of-fact warmth: `うん` (`C275`).
  - **Deadpan comic beat**: Mari draws out an understated, falling-level **`……ふーん……`** (`C276`)—as if hearing tomorrow's weather rather than her own resurrection—prompting Lara's amused Standard feminine retort `ふうんって 何よ` (`C277`, smile audible in tone). Mari pivots straight into smug Kansai boxer bravado: `死んでも生き返るんやから / やっぱり私は最強やんな` (`C278–C279`), met by Lara's fond sigh-smile `……そうね` (`C280`).
  - **Uncaptioned intimate backchannel (`17:55.4`, `wav13` `00:20.4`)**: Immediately after Lara's hushed `……まり……` (`C281`, `17:53.94`), Mari emits a soft, relaxed, uncaptioned nasal acknowledgement **`ん？`** (`[CC-NORM]`), opening space for Lara's healed, gentle reprise of `いたい`: `私……きっと ただ…… / ずっと 探してたのね…… / 私がいたいと 思う世界を…… / ずっと……` (`C282–C285`, gentle audible inhale at `17:59.3`).

### 2.10 Six-Month Epilogue: TV News, Sakura Bench & Ring Return (`18:14–19:44` | `C286–C311` | `wav20`, `wav14`)
- **TV News six-month framing (`18:14–18:31`, `C286–C291`)**: Standard polite broadcast Japanese (`現在はほとんど確認されていません`, `"何もなかった"とは言えません`), framing the supernatural crisis through clinical ecological prose (`微細藻類`).
- **Sakura-bench reconciliation (`18:30–19:17`, `C292–C305`, `wav20`)**:
  - Blue-Haired Sister speaks in serene, reflective Standard feminine Japanese—notably deploying E12's sole **`-かしら`** (`C292`: `あなたは…本当の愛を 見つけたのかしら？`) and gentle polite conjecture `目覚めるでしょうね` (`C298`), contrasting dramatically with her rigid anger on the shoreline (`C117–C122`).
  - **`SUBTITLE_DIVERGENCE_SUSPECTED` (`C296`, `18:42.68`, `wav20`)**: ABEMA CC SRT transcribes `お父さまたちは再び 力を取り戻しはじめたわっ` with a trailing small `っ`. Lossless PCM (`wav20`, `00:02.6–00:06.8`) verifies a **completely smooth, serene, unclipped downward release on `はじめたわ`** with zero glottal stop or cutoff; the `っ` is an orthographic artifact contradicting the audible prosody.
  - Lara answers with calm maturity (`C301–C305`): `お父さまたちと話すの 何度でも……何度でも / 人魚と人間の……未来について / きっとそれが…… / 私が見つけた"光"だから`. Note ABEMA's first introduction of quotation marks around **`"光"`** (`C305`), marking its re-signification from mythic radiance into patient dialogue.
- **Ring return (`19:19–19:44`, `C306–C311`, `wav14`)**:
  - Blue-Haired Sister lowers her guard completely (`ずっと 返せなかったの……`, `C306`), triggering an **uncaptioned soft breathy gasp from Lara (`はっ……`, `19:24.0`)**.
  - `C307–C310`: Vulnerable, slightly trembling confession (`私……あなたが 本当はこわかった…… / 変わっていってしまう あなたが…… / でも……今の…… / これからの あなたに……持っていて ほしい……`), maintaining formal `私/あなた` yet emptied of defensive pride.
  - **Uncaptioned warm smile-exhale from Lara (`ふっ…… / はぁ……`, `19:40.4`)** precedes luminous, airy `ありがとう……` (`C311`, `19:41.95`).

### 2.11 Overpass Farewell, Gallery Deflation & Ōtsu Household Send-Off (`19:51–21:12` | `C312–C342` | `wav15`, `wav21`)
- **Overpass banter with Blond Painter (`19:51–20:45`, `C312–C329`, `wav15` from `20:25`)**:
  - Painter's lively comic Kansai complaints (`……ララって……いーっつも 急やわ`, `C312` [male Kansai `-やわ`]; `行くねんもん`, `C314`; Kansai u-onbin `急に付き合うたり / 急に別れたい言うたり……何回やった？`, `C316–C317`; `……ほんま俺の身にもなって`, `C319`) meet Lara's deadpan, earnest Standard Japanese (`……たしかにね`, `C315`; polite `……ごめんなさい`, `C318`; terse `反省 してる`, `C320`).
  - **Subtle register drop on a serious question (`C321`, `20:14.21`)**: Painter momentarily drops dialectal endings into softer Standard-leaning phrasing (`……それで次はどこに行くの？`), receiving Lara's poised second quoted **`"光"`** declaration (`新しい"光"が……待っている 場所 まで`, `C323`).
  - **Energetic open-air Kansai rebound (`20:25–20:45`, `C324–C329`, `wav15`)**: Painter calls across the overpass in vibrant Kansai (`ララ！ / ララの絵 やっと完成してん！ / また 見に来てな！`, `C324–C326`), drawing an **uncaptioned breathy chuckle-exhale from Lara (`20:33.5`)** before her teasing `じゃあ もう描き直さない？` (`C327`). He shoots back with affectionate Kansai bravado: `あほ！見たら びっくりすんで……！ / 最高傑作 なんやから……` (`C328–C329`).
- **Comic gallery punchline (`20:44.27`, `C330`, `wav15` & `11_c330_gallery_20m44s.png`)**: Right over the tail of `最高傑作 なんやから……`, **`おー……` (`C330`)** enters in a **strikingly low-pitched, deadpan, resonant bass/baritone vocalization** while the 1080p frame (`11_c330_gallery_20m44s.png`) holds on the small curly-blond girl staring intently at Lara's wild red-haired portrait with slightly parted mouth. Whether performed as an intentionally incongruous deadpan low reaction from the child or an overlapping offscreen adult viewer (flagged openly in Section 7), the abrupt sonic deflation undercuts the painter's boast with dry comedy.
- **Ōtsu Household Kansai Send-Off Chorus (`20:48–21:12`, `C331–C342`, `wav15` tail & `wav21`)**:
  - Peak regional density of E12—three generations of authentic Shiga/Kansai domestic speech:
    - Ōtsu Father (gruff sulking bass): `さみしなるなあ……` (`C331`, Kansai ku-stem contraction of `寂しくなる`, slightly lengthened `さみしーなる`) → defensive `スネてへんし……` (`C333`, `-てへん` + `し`) → terse warm parting `ほなな` (`C339`).
    - Ōtsu Grandmother (brisk, affectionate elder Kansai): `あんたいつまでスネてんの` (`C332`) → scolding `あんたも今からバイトやろ！` (`C338`, exact same `あんた + やろ` grammar Mari uses!) → deeply welcoming `また 帰ってきたらええわ` (`C340`, gentle breathy warmth, Kansai `ええわ`).
    - Older Brother (bright, big-hearted Kansai): `ララちゃん！駅まで送ろか！` (`C334`, Kansai shortened volitional `送ろか`) → comical deflated whine `えー？` (`C337`) when Lara gently declines (`ありがとう / でもまりと買い物して行くから……`, `C335–C336`) → enthusiastic shout `せやで！いつでも帰ってきーや！` (`C341`, `せやで` + Kansai lengthened soft imperative `-きーや！`).
    - **`C342` (`21:10.00`, `ララちゃん……`, `wav21` `00:16.0`)**: Audibly delivered in the **Older Brother's bright, open-aired calling voice (`ララちゃん！`)** trailing over footsteps/door transition, rather than a mournful/hesitant whisper as ABEMA's trailing ellipsis `……` might suggest on paper (`[CC-NORM]` punctuation).

### 2.12 Seta Station Farewell, Uncaptioned JR PA, Mari's Breakdown, `足`→`脚` Coda & Wordless Sprint (`21:18–24:01` | `C343–C376` | `wav16`, `wav17`, `wav18`, `wav19`)
- **Platform banter & Lara's sole Kansai code-switch (`21:18–21:55`, `C343–C356`, `wav16` from `21:34`)**:
  - Everyday Kansai-vs.-Standard sparring (`もうお腹すいてもうた`, `C343` [Kansai `-てもうた`]; `最近 練習メニュー増やしたからな / 今日も この後ハードや`, `C345`, `C347`; `……あんたに一人暮らしなんて できるかな`, `C350`; Lara's bright Standard feminine `できるわよ`, `C351`).
  - **Affectionate Linguistic Accommodation (`21:39–21:42`, `C352–C353`, `wav16`)**: Mari teases `ほんまかな` (`C352`); **Lara echoes back `ほんま` (`C353`)**—her **only Kansai lexical adoption in E12**—delivered in earnest, playful deadpan mirroring Mari's intonation! Then 5 seconds later, when Mari predicts `絶対何かやらかすわ` (`C354`), Lara immediately undercuts her own boast with smiling dry honesty: `そう思う` (`C355`). After Mari's wistful `すぐ帰ってくるんちゃう` (`C356`), `wav16` captures a soft **uncaptioned amused breath-chuckle from Lara (`21:51.9`)**.
- **Uncaptioned Diegetic JR Biwako Line PA (`21:42–22:02`, `wav16` `00:08–00:21` → `wav17` `00:01–00:06`)**:
  - Completely omitted from ABEMA CC SRT while foreground dialogue holds the caption track (`[CC-NORM]`), yet audibly crisp in lossless PCM (credited `電車アナウンス: 世戸さおり`):
    - `21:42.1–21:55.0`: `「1番乗り場に、10時50分発、普通・神戸方面、加古川行きが、8両で参ります。危ないですから、黄色い点字ブロックまで［お下がりください］…」` — matching Lara's smartphone clock `10:44` (`09_phone_chat_21m35s.png`, 6 minutes before departure) and Seta Station's westbound sign toward Ishiyama (`10_seta_sign_21m39s.png`)!
    - `21:57.5–22:01.7`: `「1番乗り場に、電車が参ります。ご注意ください。」`
- **Mari's paraphrase & sole vocal collapse (`21:57–22:26`, `C357–C364`, `wav17`)**:
  - `C357–C359` (`21:57.05–22:03.45`): Mari's teasing drops into defensive hurt (`あんた…… / 私と生きたいとか 何とか…… / 恥ずかしいこと 言うてたのに`, Kansai `ゆうてたのに`). **Lexical paraphrase distortion**: Mari compresses Lara's climactic `あなたがいる世界にっ / いたいっ！` (`C267–C268`, "stay in the world where you are") into **`私と生きたい`** ("live with me", slipping phonetically from `いたい` to `生きたい` and reframing it as `恥ずかしいこと` to guard her pride).
  - `C360–C361` (`22:03.49–22:07.39`): Lara gently affirms `......それ 本当よ` (`C360`) over the platform arrival chime; Mari's voice cracks upward in raw bewildered Kansai `じゃあ 何で行くん？` (`C361`), eliciting an **uncaptioned stung exhale from Lara (`22:07.6`)**.
  - **`C362–C363` (`22:10.93–22:14.33`, `wav17`) — Mari's dam breaks**: ABEMA shifts Mari from kanji `私` to **hiragana `わたしっ……` / `さびしいわっ……`**. Compared against her episode-long stoic/dry Kansai baseline (even under fatal threat at `C194–C206`), her voice fractures completely here—fragile, shaking, cracking right through Kansai intimate `-わ`.
  - **Extended uncaptioned suppressed weeping (`22:15.0–22:25.5`, `wav17`)**: Beneath the screeching train brakes, Mari tries to hide crying with sharp tearful sniffs (`22:15.0`), a strangled wet sobbing inhale (`22:18.1`), and a long shuddering recovery sniff-exhale (`22:21.5`) before Lara softly calls `まり……` (`C364`, `22:26.24`).
- **Threshold stumble, PA overlap & `足`→`脚` redemption (`22:33–23:09`, `C365–C376`, `wav18`)**:
  - Once platform speech pauses, the JR PA enters ABEMA captions (`C365–C367, C369`: `1番乗り場から 普通神戸方面 / 加古川行きが発車します / ドアが閉まります / ご注意ください`).
  - **Uncaptioned physical pain & alarm (`22:41.7–22:42.6`, `wav18`)**: Over quick boarding footsteps, Lara lets out a **sharp, startled pain gasp (`っはっ！/ っくっ！`, `22:41.7`)** as her leg buckles across the train gap, followed instantly by **Mari's alarmed catch-breath (`あっ！`, `22:42.4`)** and rising urgent cry `大丈夫！` (`C368`, `22:42.62` — prosodically an urgent question `大丈夫！？` despite ABEMA's `!`-only `[CC-NORM]` punctuation) colliding with `ご注意ください` (`C369`) and the pneumatic door-close clunk (`22:44.2–22:45.5`).
  - **Final window exchange (`22:46–23:09`, `C370–C376`, `wav18`)**:
    - Mari (`C370`, `22:46.10`): Soft, intimate, stripped of Kansai endings: `まだ 痛む……？その 足……` (everyday kanji **`足`**).
    - Lara (`C371–C376`, `22:51.30–23:08.52`): Gentle honest `うん…… / でも……` + uncaptioned soft affirmative breath (`22:54.5`) and firm planted footsteps inside the car (`22:55.2`), then calm, clear, completely resolved final declaration over rising electric traction hum (warm steady exhales at `23:01.5`, `23:03.8`):
      - `このキズが私なの……` (`C373`, katakana `キズ`, kanji `私`)
      - `だから…… / これからも……` (`C374–C375`)
      - **`この脚で 歩いていく……`** (`C376`, `23:05.18` — reclaiming the exact kanji **`脚`** from the Merfolk Father's opening curse `C019`!).
- **Wordless athletic sprint coda (`23:09–24:01`, 0 SRT cues | `wav19`)**:
  - After Mari's resolute exhale (`23:14–23:15` in `seg4`), `wav19` (`23:20–23:49`) captures **29 seconds of uncaptioned full-lung athletic breathing**: quick starting breaths (`23:22`) → rhythmic sprinting pants accelerating alongside the roaring train crescendo (`23:22.5–23:31.0`) → maximum strain-peak breaths (`23:31.5–23:36.0`) → exhausted, raspy, cathartic post-sprint panting (`23:37.2–23:42.5`) → three slow, deep, steady recovery inhales/exhales (`23:43.0–23:48.5`). Within Mari's episode vocal arc, wordless boxer exertion physically metabolizes the choked tears of `22:10–22:25`.

---

## 3. Dedicated Registers, Dialect & Sociolinguistic Pragmatics Audit

### 3.1 Shiga/Kansai Dialect vs. Standard Japanese Code-Switching Matrix
Episode 12 builds an unmistakable sociolinguistic boundary between **Merfolk/Mythic Standard Japanese** (and institutional Japanese: TV news, JR PA, moving-company chat) versus **Shiga/Kansai vernacular** (Ōtsu family, Mari, Blond Painter). Crucially, speakers *cross* that boundary at key emotional pivots:

| Speaker | Baseline Register | Verified Kansai Features (ABEMA Cues) | Verified Code-Switches & Pragmatic Trigger |
|---|---|---|---|
| **Mari (茉里)** | Grounded Shiga/Kansai (`あんた`, `-へん`, `-や/-やで/-やろ/-やんな`, `おうたら`, `直接言い`, `おると`, `ちゃうん`, `知らん`, `言うてた`, `-てもうた`, `さびしいわ`) | `C124`, `C135`, `C140`, `C143–C144`, `C148`, `C150`, `C155–C156`, `C182`, `C184`, `C194–C206`, `C278–C279`, `C343`, `C345`, `C347`, `C350`, `C352`, `C354`, `C356–C359`, `C361`, `C363` | **1) Shoreline Standard + polite *masu* armor** (`C091`, `C093`, `C100`, `C123`, `C125`) toward the alien Blue-Haired Sister, broken *precisely* on her emotional truth `……近づかんと 分からへんから……` (`C124`)!<br>**2) Bare/softened Standard-neutral tenderness** on final train-window query `まだ 痛む……？その 足……` (`C370`). |
| **Blond Painter** | Expressive Kansai (`おるん`, `分からん`, `いーっつも急やわ`, `行くねんもん`, `付き合うたり`, `別れたい言うたり`, `ほんま`, `完成してん`, `見に来てな`, `あほ`, `びっくりすんで`, `なんやから`) | `C147`, `C153`, `C312`, `C314`, `C316–C317`, `C319`, `C325–C326`, `C328–C329` | **Brief Standard-leaning softening** on sincere, unguarded questions/wonder: `今 空……光ったような……？` (`C272`), `……それで次はどこに行くの？` (`C321`). Combines formal `大津さん` (`C147`, `C158`) with Kansai syntax. |
| **Ōtsu Household** (Older Brother, Father, Grandmother) | Unmixed domestic Shiga/Kansai (`お父ん`, `いーひんねん`, `俺ら`, `探してんけど`, `あかんねん`, `訳わからへん`, `おんねん`, `言うてんねん`, `見てんねん`, `さみしなるなあ`, `スネてへんし`, `送ろか`, `ほなな`, `ええわ`, `せやで`, `帰ってきーや`) | `C038–C042`, `C044`, `C137`, `C141–C142`, `C151`, `C270–C271`, `C331–C334`, `C338–C341` | Zero switching into Standard Japanese—establishing the Ōtsu home as E12's warm, grounded linguistic hearth. |
| **Lara (ララ)** | Clear, slightly formal-feminine Standard Japanese (`私/わたし`, `あなた`, `-の`, `-わよ`, `-よ`, `-ね`, `ごめんなさい`) | — | **1) Lexical echoing of Mari's Kansai bluntness** (`アホで……迷惑でっ……`, `C251` echoing `C195–C196`).<br>**2) Affectionate single-word Kansai convergence**: `ほんま` (`C353`, echoing Mari's `ほんまかな`, `C352`)—her sole dialect adoption in E12.<br>**3) Polite written *desu*** exclusively in moving-company text (`はい！だいじょうぶです`, `21:35`). |
| **Merfolk Royal/Sisters, Witch & Kōta** | Standard / archaic literary Japanese (`わが`, `おまえ`, `良い[よい]`, `貴方`, `かしら`, `わよ`, `でしょう`, `僕`, `ララさま`) | None (`0` cues) | Zero Kansai intrusion—preserving an airtight regional contrast between mythic sea/lake heritage and contemporary Shiga life. |

### 3.2 Pronouns, Address Forms, Honorifics & Sentence-Final Particles (Deterministic Inventory across `376` Cues)
- **First-person pronouns (`40` total occurrences)**:
  - `私` (kanji, `27` cues): default for Lara, Mari, Blue-Haired Sister, and clam-shell sisters (`私たち`).
  - `わたし` (hiragana, `6` cues): strictly restricted to moments of stripped-down emotional vulnerability/identity—Lara's self-claiming (`C248–C249`, `C260–C262`) and Mari's tearful confession (`C362`: `わたしっ……`).
  - `俺` (`4` cues: `C042` Brother `俺ら`, `C149`/`C154`/`C319` Blond Painter) + `おれ` (`1` cue: `C270` Brother's comic dread `おれ 今日……お父んに殺されるかな……`).
  - `僕` (`2` cues: `C127`, `C130`) — exclusively Kōta's gentle, humble self-reference.
- **Second-person pronouns (`35` total occurrences)**:
  - `あなた` (`21` cues) + `貴方` (`1` cue, `C079` clam-shell accusation): exclusively Merfolk/Lara register (never used by Mari or Ōtsu family).
  - `あんた` (`9` cues): shared between Mari (`C184`, `C194–C195`, `C199`, `C203`, `C350`, `C357` → Lara) and Ōtsu Grandmother (`C332` → Father; `C338` → Brother), signaling gruff familial intimacy.
  - `おまえ/お前` (`4` cues): asymmetrical authority/scolding—Merfolk Father → Lara (`C013`, `C020`, `C024`) and Older Brother → Mari (`C151`: `何言うてんねん おまえ`).
- **Address & kinship spectrum**:
  - `ララ` (`39` cues total): bare `ララ` (`32`×: Merfolk Father, Sisters, Mari, Blond Painter, Witch) vs. `ララちゃん` (`5`×: Brother `C006`, `C145`, `C334`, `C342`; gentle older woman `C008`) vs. `ララさん` (`1`×: chef `C007`) vs. `ララさま` (`1`×: Kōta `C128`).
  - `まり/茉里` (`20` actual name cues, excluding false substring `閉まります` in `C367`): **100% orthographic split**—Mari's human family always gets **kanji `茉里`** (`5`×: `C039–C040`, `C043`, `C133–C134`), whereas Lara always gets **hiragana `まり`** (`15`×: `C160`, `C207–C211`, `C213–C214`, `C228–C231`, `C281`, `C336`, `C364`).
  - `大津さん` (`2`×: `C147`, `C158`): Blond Painter's respectful surname+`-さん` toward Mari.
  - Kinship contrast: Merfolk deferential `お父さま` (`10`×: `C014–C016`, `C032`, `C048`, `C053–C054`, `C296`, `C299`, `C302`) vs. Shiga/Kansai colloquial `お父ん` (`2`×: `C038`, `C270`) and `お兄` (`1`×: `C135`).
- **Dual sociolinguistic function of sentence-final `-わ`**:
  - *Standard feminine elegance*: Blue-Haired Sister (`死ぬわよ` `C101`, `見えないわ` `C108`, `取り戻しはじめたわ[っ]` `C296`) and Lara (`できるわよ` `C351`).
  - *Gender-neutral Shiga/Kansai subjective `-わ`*: Blond Painter (`いーっつも 急やわ` `C312`, male speaker!), Grandmother (`帰ってきたらええわ` `C340`), Mari (`絶対何かやらかすわ` `C354`, `さびしいわっ……` `C363`).
- **Polite `です・ます` scarcity (`12/376` cues)**: Outside institutional voices (TV news `C289–C291`, JR PA `C366–C367, C369`) and the Blue-Haired Sister's polite epistemic `でしょう` (`C103`, `C298`), **all four interpersonal *masu/gozaimasu* cues belong to Mari addressing the Blue-Haired Sister (`C093`, `C100`, `C123`, `C125`)**.

### 3.3 Exact Lexical, Orthographic & Semantic-Shift Audit
1. **The `脚` / `足` / `キズ` Triptych (`C019` → `C370` → `C373` → `C376`)**:
   - `C019` (`01:05.89`, Merfolk Father): `醜い人間どもの脚は......` — anatomical/limb kanji **`脚`** cast as polluting human taint.
   - `C370` (`22:46.10`, Mari): `まだ 痛む……？その 足……` — everyday human **`足`** expressing practical tender care.
   - `C373` (`22:58.74`, Lara): `このキズが私なの……` — katakana **`キズ`** foregrounding visible bodily scar/mark as selfhood (contrasting with verb-kanji `傷つけた`/`傷つかない` in `C154`, `C179`).
   - `C376` (`23:05.18`, Lara): `この脚で 歩いていく……` — ABEMA restores **`脚`**, closing the episode by reclaiming the exact kanji of her Father's curse as her self-chosen vehicle forward.
2. **Homophonic & Paronymic Trajectory of `/itai/` (`C232–C236` → `C257` → `C268` → `C284` → `C358`)**:
   - `C232–C236` (`14:22–14:33`): 5× hiragana `いたいっ` = bodily agony (`痛い`).
   - `C257` (`15:51.28`), `C268` (`16:26.02`), `C284` (`18:03.58`): hiragana `いたい` / `いたいっ！` = existential staying (`居たい`), turning pain into resolve via identical segmental phonology and identical hiragana orthography.
   - `C358` (`21:58.78`, Mari): `私と生きたいとか 何とか……` — Mari's emotionally charged paraphrase shifts Lara's `あなたがいる世界にっ / いたいっ！` (`C267–C268`) from `いたい` (stay in your world) to **`生きたい`** (live with me), revealing what Lara's scream meant to Mari's heart even while masking it as `恥ずかしいこと` (`C359`).
3. **Mythic Dogma Dismantled (`本当の愛`, `さだめ`, `光` → `"光"`)**:
   - `本当の愛` (`3` cues): Lara's defeat (`C166`: `本当の愛は……結局見つからなかった……`) → violent rejection (`C263–C264`: `本当の愛なんかっ / 要らないっ`) → Sister's quiet question (`C292`: `あなたは…本当の愛を 見つけたのかしら？`).
   - `さだめ` (`5` cues): Father's command (`C023`) → Lara's fatalism (`C177`, `C180`, `C240`) → punctured cleanly by Mari's Kansai `……さだめなんて 知らん……` (`C201`).
   - `光` (`15` cues): Bare unquoted `光` in `C020–C293` (mythic royal radiance) shifts into double-quoted **`"光"`** exclusively in Lara's two epilogue self-definitions (`C305`: `私が見つけた"光"だから`; `C323`: `新しい"光"が……待っている 場所 まで`).

---

## 4. Audible Speech vs. ABEMA Japanese CC SRT Divergence Audit

Every discrepancy below was directly verified on lossless 16-bit PCM (`wav01`–`wav21`). The primary ABEMA text layer is never silently overridden; genuine lexical/phonetic/prosodic contradictions are tagged **`SUBTITLE_DIVERGENCE_SUSPECTED`**, strictly separated from standard Japanese closed-captioning conventions (**`[CC-NORM]`**).

| MKV Clock | Cue(s) | WAV Witness | ABEMA CC SRT Text | Verified Lossless PCM Audio | Classification & Rationale |
|---|---|---|---|---|---|
| `01:23.88–01:26.15` | `C027–C028` | `wav02` | `わっ……` / `わ` | Two choked, breathy sobbing gasps (`はっ……はっ……`) overlapping Father's `C026` before `わからないっ！` (`C029`) | **`SUBTITLE_DIVERGENCE_SUSPECTED`** — SRT encodes a lexical `わ` stutter anticipating `C029`, whereas audio presents breathy sobbing inhales (alt.: heavily devoiced bilabial onset swallowed by sobbing). |
| `02:02.92–02:04.62` | `C040` | `wav03` | `茉里いーひんねん！` | Audibly **`まりがいーひんねん！`** (clear voiced nominative particle `が` between `まり` and `いーひんねん`) | **`SUBTITLE_DIVERGENCE_SUSPECTED` (Confirmed Lexical Omission)** — SRT drops audible particle `が`. |
| `18:42.68–18:46.96` | `C296` | `wav20` | `お父さまたちは再び 力を取り戻しはじめたわっ` | Smooth, serene, unclipped downward release `はじめたわ` (zero glottal stop, zero sharp cutoff) | **`SUBTITLE_DIVERGENCE_SUSPECTED` (Orthographic/Prosodic Artifact)** — Trailing small `っ` contradicts calm audible release. |
| `01:59.25–01:59.85` | `C037` | `wav03` | `……な……` | Trailing TV audio (`生態系の乱れなど`) + faint toothbrush-in-mouth murmur | **`[CC-NORM]`** — Standard fragmentary CC capture of overlapping broadcast/murmur. |
| `14:25.16–14:26.50` | `C233` | `wav11` | `いたいっ` | Weak, deflated, hollow breathy moan `いたい……` (no clipped glottal burst unlike `C232`, `C234–C236`) | **`[CC-NORM]`** — Orthographic uniformity across a 5-cue repetition leveling dynamic vocal contrast. |
| `21:10.00–21:11.27` | `C342` | `wav21` | `ララちゃん……` | Older Brother's bright, open-aired parting call (`ララちゃん！`) over door/footsteps | **`[CC-NORM]`** — Trailing ellipsis reflects scene fade/wipe rather than mournful/hesitant prosody. |
| `21:42.10–22:01.70` | *(none; overlaps `C354–C359`)* | `wav16`, `wav17` | *(uncaptioned)* | Full JR Biwako Line PA: `1番乗り場に、10時50分発、普通・神戸方面、加古川行きが、8両で参ります。危ないですから、黄色い点字ブロックまで…` + `1番乗り場に、電車が参ります。ご注意ください。` | **`[CC-NORM]`** — Background diegetic PA omitted while foreground character dialogue holds the caption track (captions resume for PA at `C365–C369` once banter pauses). |
| `22:42.62–22:45.06` | `C368` | `wav18` | `大丈夫！` | Rising alarmed interrogative cry (`大丈夫！？`) immediately after Lara's threshold stumble gasp | **`[CC-NORM]`** — Punctuation omits `?` on a clearly interrogative panicked exclamation. |
| Multiple timestamps | *(uncaptioned)* | `wav02–wav21` | *(uncaptioned)* | Key nonverbals/backchannels: Blue-Haired Sister alarmed gasps (`01:31`, `02:23`, `08:38` sob-gasp); Ōtsu Father toothbrush gasp (`02:07`); Painter startled `あっ…` (`09:41.3`); Lara effort grunts (`13:46.6–13:48.7`); Mari soft `ん？` (`17:55.4`); Lara gasps/chuckles (`19:24.0`, `19:40.4`, `20:33.5`, `21:51.9`, `22:07.6`); Mari suppressed platform sobs (`22:15.0–22:25.5`); Lara threshold pain gasp (`22:41.7`) & Mari catch-breath (`22:42.4`); Mari's 29-second athletic sprint & recovery panting (`23:20–23:49`). | **`[CC-NORM]`** — Routine Japanese CC omission of nonverbal vocalizations and minimal backchannels; essential to vocal-performance analysis. |

*(Zero unverified guesswork; ABEMA's 18 cues containing ASCII dot ellipses `......` / `...` vs. standard `……` are likewise pure `[CC-NORM]` typographical variance.)*

---

## 5. Comic Delivery, Turn-Taking Timing & Speech-vs.-Prosody Contrasts

1. **Post-Resurrection Deadpan Deflation (`17:36–17:53`, `C274–C280`, `wav13`)**: Directly after a supernatural climax, Mari treats her own temporary death with a casual rising question (`死んでた？`) and a hilariously flat, elongated `……ふーん……` (`C276`). Tight turn-taking latency (`~0.1 s` before Lara's smiling `ふうんって何よ`) and Mari's deadpan Kansai pivot (`死んでも生き返るんやから / やっぱり私は最強やんな`) compress cosmic trauma back into everyday teen bravado.
2. **Self-Undercutting Platform Banter (`21:34–21:47`, `C350–C355`, `wav16`)**: Lara defends her independence (`できるわよ`, `ほんま`), then—without skipping a beat—deflates herself with flat smiling sincerity (`そう思う`, `C355`) the instant Mari says `絶対何かやらかすわ`. The comic timing establishes emotional safety precisely seconds before Mari breaks down at `C362–C363`.
3. **Gallery Punchline Contrast (`20:42–20:45`, `C329–C330`, `wav15`)**: Overlapping the Blond Painter's exuberant Kansai boast (`最高傑作 なんやから……`) with an abruptly deep, deadpan, flat `おー……` over a cut to the intense small viewer (`11_c330_gallery_20m44s.png`) delivers a textbook audio-visual comic puncture.
4. **Pragmatic Inversion (`08:44–08:49`, `C131–C132`, `wav06`)**: Blue-Haired Sister's `……大 嫌い…… / 人間……なんて……！！` pairs maximal lexical hostility with maximal prosodic vulnerability (tear-choked sobbing crack), inverting literal hatred into emotional surrender.
5. **Gruff Dismissal as Care (`09:40–09:47`, `C155–C157`, `wav07`)**: Mari's clipped phone-filtered `知らん / 知らんから 直接言い` sounds curt on the page, yet her immediate acoustic-space shift and softening into `ララのこと 連れて 帰るから……` exposes protective loyalty beneath Kansai bluntness.
6. **Silent Shock vs. Wordless Catharsis (`12:20` vs. `23:20–23:49`, `wav08`, `wav19`)**: At the episode's two physical extremes for Mari, language vanishes entirely—first stripped away violently (zero scream on blade impact at `12:20.1`), then voluntarily transcended into 29 seconds of rhythmic, athletic sprinting breaths (`23:20–23:49`).

---

## 6. Within-Character Vocal Baselines & Alternative Explanations

- **Mari (Baseline: dry, stoic, mid-low Kansai)**:
  - *Shift 1 (`C091–C125`, Shoreline)*: Crisp, guarded Standard *masu*. *Alternative explanations*: formal register toward a formidable stranger/elder OR deliberate emotional distancing so she won't escalate the sister's hostility—both compatible with her Kansai slip at `C124`.
  - *Shift 2 (`C362–C363`, `22:10–22:25`, Seta Station)*: High, shaking vocal crack + suppressed sniffs. *Alternative explanations*: delayed emotional release after surviving the crisis six months earlier OR specific grief over everyday domestic separation (which physical danger never triggered because she could fight danger, whereas she cannot punch a departing train).
- **Lara (Baseline: clear, gentle, poised Standard feminine)**:
  - *Shift 1 (`C207–C215`, `C224–C236`, `C260–C268`)*: Raw chest-to-head tearing screams, glottal fractures, ragged gasps. Represents total dissolution of royal/mermaid poise under acute loss and bodily metamorphosis.
  - *Shift 2 (`C353`, `C373–C376`)*: Playful deadpan Kansai mimicry (`ほんま`) followed by unhurried, breath-anchored quiet certainty (`この脚で 歩いていく……`), marking stable integration between her merfolk voice and lived human rhythm.
- **Blue-Haired Sister (Baseline: cool, formal, slightly guarded Standard feminine)**:
  - *Shift 1 (`C117–C122` → `C131–C132`)*: Tight, sharp ideological rage collapsing instantaneously into wet sobbing upon Kōta's confession (`C126–C130`).
  - *Shift 2 (`C292–C310`, Sakura bench)*: Warm, unguarded, softly hesitant timbre—reflecting six months of reflection without abandoning her aristocratic lexical register (`かしら`, `あなた`).

---

## 7. `[GENUINELY_OPEN]` Register (Blind E12 Scope)

Because this audit operates strictly blind to prior episodes E01–E11 and outside sources, every character-name or speaker mapping not explicitly voiced or printed in E12 is recorded honestly here:

1. **Unspoken Cast-Card-to-Character Bindings (`14` of `20` credited roles)**:
   - Spoken/verified in E12 dialogue/telop only: **`ララ`**, **`茉里/まり`** (surname **`大津`** via `C147`/`C158`), **`コータ`** (`C045`), **`ルナ`** (`C064`), plus institutional roles **`TVアナウンサー`** and **`電車アナウンス`**.
   - Unspoken in E12 dialogue (`[GENUINELY_OPEN]` for blind E12 binding without importing E01–E11 or external VA identification):
     - Which credited role maps to the **Hooded Witch** (`グレイス`?), the **Blond Painter** (`ルカ`?), the **Blue-Haired Mermaid Sister** (`リサ`?), and the **Merfolk Father/King** (`ローワン`?).
     - Which credited roles map individually to **Mari's Older Brother**, **Ōtsu Father**, and **Ōtsu Grandmother** among `祥弥`, `誠`, `江万`.
     - Which credited roles map individually to the **clam-shell chorus sisters** (`ラウラ`, `レア`, `ローザ`, `レオ`, `リグモア`, alongside spoken `ルナ`) and the cold-open **chef (`C007`) / older woman (`C008`)** vs. the gallery viewer (`C330`) among `ひめか` and `瀬田`.
2. **Speaker Identity of Cold-Open `C010–C011` (`00:23–00:28`) & Void `C221` (`13:36`)**:
   - Lossless PCM (`wav01` vs. `wav10`) confirms `C010–C011` and `C221` share the exact same light, reverbed Standard feminine timbre and phrasing (`本当は……何が欲しかったの……？`), clearly distinct from both Mari and the deep contralto Hooded Witch (`C222–C223`). Within blind E12 evidence alone, whether this voice represents Lara's own interior echo, a specific mermaid sister, or a dual-voiced manifestation of the witch remains `[GENUINELY_OPEN]`.
3. **Speaker Attribution of `C330` (`20:44.27`, `おー……`)**:
   - Visually `11_c330_gallery_20m44s.png` frames the small curly-blond girl staring at the easel with slightly parted lips, while `wav15` delivers a notably deep, low-pitched, deadpan `おー……`. Within E12 alone, whether this is an intentionally stylized low deadpan utterance from the child or an offscreen adult male viewer reacting simultaneously remains `[GENUINELY_OPEN]`.
4. **Speaker of `C243` (`15:08.30`, `ララ……`)**:
   - Soft, gentle calling voice breaking Lara's void despair (`C242` → `C244`); visually unpictured in the dark void, leaving exact interlocutor (Mari's memory echo vs. another voice) `[GENUINELY_OPEN]` within strict blind E12 bounds.

---

## 8. Working Media Index (Derived Artifacts in `01_Working_Media\E12\spec_b\`)
- **Calibrated Cue Table**: `spec_b\abema_cues_calibrated.txt` (all `376` cues, calibrated MKV + ABEMA clocks, exact untouched text).
- **1080p NVDEC Stills (`12` PNGs)**: `spec_b\stills\01_tv_telop_01m53s.png` through `12_otsu_family_20m50s.png`.
- **Lossless 16-bit PCM WAV Clips (`21` WAVs, `12–30 s`, `2.02–5.05 MB` each)**: `spec_b\wav\wav01_cold_open_00m00s_00m30s.wav` through `wav21_otsu_sendoff_20m54s_21m12s.wav`.
