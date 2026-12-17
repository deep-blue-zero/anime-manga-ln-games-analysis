---
artifact_id: SYL_AV_E07_OBSERVATION_LOG_FROZEN
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — E07 Independent Principal Audiovisual Observation Log

> **Freeze State:** `FROZEN` (Complete Principal Coverage `00:00`–`24:00.124`: Parts 1–4 sealed prior to reading Specialist A/B/C files or any canonical E07 corpus artifacts)
> **Episode:** E07 — 第7話「土曜の10時、びわ湖テラスで」 (*Doyō no Jūji, Biwako Terasu de*)
> **Principal Analyst:** Gemini Neon (`gemini-4-neon-xhigh`, local Antigravity inspection route)
> **Repository Basis Commit:** `0b4946733f1fafdf009e85b3d6b41b48ed8df615` (`origin/main`)

---

## 1. Source Identity, Verification & Calibration Lock

| Field | Verified Value |
|---|---|
| **Video Source (Read-Only)** | `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 07 (1080p) [584CBF7E].mkv` |
| **Video Size / SHA-256** | `1,467,944,932` bytes / `6ea96fb0a56a5591aa4f3e6d6e3a7bc2c674bcb77a07269d2d746bf4cfddae27` |
| **Streams & Duration** | `1440.124 s` (`24:00.124`), H.264 1080p `23.976 fps`, AAC `44100 Hz` stereo `jpn` |
| **Complete Lossless Audio Source** | `[external-primary-source-root]\03_ai_analysis\audio\ep07.complete-audio.flac` (`84,668,858` bytes, SHA-256 `ea43ca74c14a3d12c9105101f4957405361e1eb9110d505fc8f61a0da5bca329`) |
| **Untouched ABEMA Japanese SRT** | `[external-primary-source-root]\japanese_subtitles\さよならララ.S01E07.土曜の10時、びわ湖テラスで.WEBRip.ABEMA.ja[cc].srt` (`323` cues, `22,039` bytes, SHA-256 `b9ab25e8164b6083df30fa29437eff9c13a38b435a61bbd0ab0bc546cb80c361`) |
| **Untouched vs. Aligned Text Diff** | `0` text diffs across all `328` payload text lines (`323` cues) between untouched ABEMA SRT and `01_subtitles\japanese_aligned_ass\ep07.ja.aligned.srt` (SHA-256 `2aed6064f2c1247e801199fcda4eca9337652a0f9d25dd876fca50cb76c85ee0`) |
| **Timestamp Calibration (MKV vs. ABEMA)** | Constant offset `-0.287 s` (`MKV = ABEMA - 0.287 s`; `115` matched onsets, MAD `0.019 s`, local windows `[-0.286, -0.342, -0.277]`, activity F1 `0.864187 -> 0.906243`, `drift_correction: "none required"`). Video timestamps below follow MKV stream time unless noted. |
| **Working Media (GPU NVDEC/NVENC)** | 4 overlapping 720p MP4 segments (`E07_seg1` `00:00`–`06:10`, `E07_seg2` `06:00`–`12:10`, `E07_seg3` `12:00`–`18:10`, `E07_seg4` `18:00`–`24:01`; `1280:-2`, AAC 160k stereo; RTX 3080 Ti `-hwaccel cuda` + `h264_nvenc`), `13` native 1080p diagnostic stills/strips (`diag/`), and `8` lossless PCM WAV clips (`E07_wav1`–`E07_wav8`) |
| **Principal Inspection Channels** | `CAV` (continuous overlapping MP4 segments with stereo audio), `FRM` / `FRM-HI` (1080p reference stills & multi-frame diagnostic strips), `AO` (lossless stereo WAV clips from primary FLAC), `TXT` (untouched ABEMA Japanese SRT) |

### Exposure & Isolation Attestation (Pre-Freeze)
- **Canonical E07 analytical corpus exposure:** `NONE` (no canonical E07 deep reading, character monographs, or E07 evidence-debt records read prior to observation freeze).
- **Specialist A / Specialist B / Specialist C exposure:** `NONE` (zero specialist drafts, transcripts, or completion receipts read prior to observation freeze; `blind_order_achieved: true`).
- **Chronological discipline:** Zero E08–E12 source files or downstream artifacts inspected prior to freeze.

---

## 2. Principal Direct Observation Log — Part 1 (`00:00`–`06:10`, `E07_seg1`)

### `E07-OBS-001` | `00:00`–`00:42` | Cold Open — Overpass Yeet into Lake Biwa & Underwater Flash (`CAV`, `FRM-HI` `E07_diag1_yeet_00m09_00m25.jpg`, `AO` `E07_wav1`, `TXT` Cue 1)
- **Visual (`CAV`, `FRM-HI` `E07_diag1_yeet_00m09_00m25.jpg`):**
  - Immediate pickup from E06's overpass cliffhanger (`00:00`–`00:08`): Mari sweeps up mermaid-tailed Lara in both arms and sprints toward the pedestrian overpass railing while the blonde boy (Luka) stands frozen on the walkway staring wide-eyed.
  - High-rate strip (`E07_diag1_yeet_00m09_00m25.jpg`, `00:09`–`00:25`): Mari heaves Lara cleanly over the pedestrian railing (`00:10`–`00:12`); as Lara sails over the road/shoreline toward Lake Biwa, **glistening pink/red mermaid scales detach midair** (`00:12`–`00:14`, one fluttering past Luka's line of sight—planting the physical object later revealed in Luka's atelier). Lara plunges headlong into Lake Biwa with a huge sunlit splash (`00:16`–`00:19`).
  - Underwater (`00:22`–`00:42`): Bubbles swirl around submerged mermaid-Lara drifting downward beneath blinding shafts of surface sunlight. Luka's silhouette/face momentarily blurs against the bright water surface (`00:34`–`00:36`) as Lara's eyes widen and she mouths a breathless whisper (`……王子……？`, `00:36`–`00:38`), fading to white into the OP.
- **Audio (`AO` `E07_wav1`, `TXT` Cue 1):** Urgent athletic footsteps, frantic cloth rustle and Mari's uncaptioned effort grunt as she throws Lara, whistling air rush, massive water plunge and muffled subaquatic bubble resonance. Beneath the muffled water bed, Lara delivers `……王子……？` (`00:36`–`00:38`, Cue 1) in a fragile, stunned, breathy whisper with faint underwater reverb.

### `E07-OBS-002` | `00:43`–`02:11` | Opening Sequence `[PROD/OP]` (`CAV`)
- **Visual & Audio (`CAV`):** Standard 90-second OP theme `さよならララ` (`いきものがかり`), concluding on the title card (`02:06`–`02:11`). No structural variants or episode-specific visual inserts observed.

### `E07-OBS-003` | `02:11`–`03:19` | Bedroom Debrief — Wall Calendar Date, Mermaid Reversion Rule & Lara's Denial (`CAV`, `FRM` `E07_ref_bedroom_cal_02m29.jpg`, `AO` `E07_wav2`, `TXT` Cues 2–22)
- **Visual & Diegetic Text (`CAV`, `FRM` `E07_ref_bedroom_cal_02m29.jpg`):**
  - Mari's bedroom (`02:11`–`03:19`): Lara sits wrapped in a towel/robe beside Mari while Grace floats inside her rectangular bedside tank.
  - **`E07_ref_bedroom_cal_02m29.jpg` (`02:29`) verified verbatim:** Wall calendar hangs beside the window displaying **`2026 / 7月 / 4 / 土曜`** (Saturday, July 4, 2026 — anchoring the episode's initial post-overpass date). On the desk beside the calendar: Grace's aquarium (holding a miniature blue whale figure), two seashells, an amethyst crystal cluster, and a small glass jar.
  - Lara flinches defensively when Mari asks `王子みたいな人やっけ?` (`02:27`–`02:30`), hastily averting her gaze (`ちょっと似てただけよ`, `02:31`–`02:33`). When Grace connects the reversion to her heart moving strongly (`お前の心が大きく動いたからだろう` / `本当の愛を見つける相手だという可能性もある`, `02:36`–`03:05`), Lara clutches her knees/chest, eyes widening in sharp defensive alarm before snapping out her denial (`あの人を思い出して怖くなっただけ！ 運命の相手なんかじゃ ないわ！`, `03:07`–`03:14`).
- **Audio & Performance (`AO` `E07_wav2`, `TXT` Cues 2–22):**
  - Minimal atmospheric underscore gives way to silence around Grace's hypothesis. Mari's Kansai-ben is crisp and matter-of-fact (`1人だけ見られてん ごまかしたけど……`, `王子みたいな人やっけ?`, Cues 4, 7)—revealing she improvised an excuse to the bystander without panic.
  - Grace's deep, dry alto (`お前の心が大きく動いたからだろう`, `二百年前もそうだったはずだ……`, `何にせよ大きな理由があるはずだ`, Cues 11, 13, 18) is notably analytical rather than triumphant—explicitly conceding uncertainty (`もちろん動揺しただけかもしれん`, Cue 16) while proposing a causal hypothesis (`可能性もある`, Cue 20).
  - Lara's vocal delivery spikes from bewildered distress (`人魚に戻るってどういうこと!?`, Cue 2) to clipped, over-emphatic, high-tension self-persuasion on Cues 21–22 (`怖くなっただけ！`, `運命の相手なんかじゃ ないわ！`), betraying lingering agitation rather than calm dismissal.

### `E07-OBS-004` | `03:20`–`04:55` | Patisserie Visit — Luka Returns Clothes & Leaves Contact Slip (`CAV`, `FRM` `E07_ref_luka_slip_04m26.jpg`, `TXT` Cues 23–50)
- **Visual & Diegetic Text (`CAV`, `FRM` `E07_ref_luka_slip_04m26.jpg`):**
  - Daytime at the Ōtsu family patisserie (`03:20`–`04:55`): Luka stands awkwardly holding a neatly folded/bagged bundle of Lara's dry clothes (`これ`, `03:22`–`03:24`). Shōya looks on baffled from behind the counter (`びわ湖にダイブ！？`, `っていうか この方は……？`, Cues 29–30) as Lara freezes wide-eyed.
  - Seated across a cafe table (`03:43`–`04:45`), Luka introduces himself softly, then repeats slightly louder when Lara fails to hear (`……おれ ルカ` -> `俺 ルカ`, Cues 33–34). When Luka casually asks whether everyone knows Lara is a mermaid (`ララが人魚って みんな知ってんの？`, Cue 40), Lara leans over the table frantically shushing him (`絶対！言わないで！`, Cue 41); Luka blinks placidly and replies with deadpan Kansai practicality (`言わんわ / 俺がおかしいと思われる`, Cues 42–43).
  - Learning Lara has no phone/contact info (`私 それ持ってないの`, Cue 46), Luka tears/writes a paper slip and slides it across the table (`これ俺の / 何とか連絡して`, Cues 49–50).
  - **`E07_ref_luka_slip_04m26.jpg` (`04:26`) verified verbatim:** Small white handwritten paper note resting on the wooden table next to a pen reading **`秋月 ルカ`** (Akizuki Luka) above a mobile phone number **`080-685...-..01`** (middle/late digits partially occluded by the pen barrel).
- **Audio & Performance (`CAV`, `TXT` Cues 23–50):**
  - **Baseline Vocal Portrait of Luka (CV Ayumu Murase):** Soft, breathy, lightly trailing, unhurried Kansai-ben with modest volume and zero theatrical polish—strikingly different from the resonant, declamatory Prince voice of E01. His flat pragmatic delivery on `言わんわ / 俺がおかしいと思われる` lands dry deadpan comedy without malice.
  - Lara's responses oscillate between guarded stammering (`……あ……ありがとう……`, `……ララ`, Cues 32, 38) and reflex panic (`絶対！言わないで！`, Cue 41).

### `E07-OBS-005` | `04:56`–`06:22` | Smartphone Setup, Lisa's Threat Echo & Voice-Input Date Comedy (`CAV`, `FRM` `E07_ref_sns_list_05m19.jpg`, `E07_ref_luka_acct_05m33.jpg`, `E07_ref_chat_date_06m14.jpg`, `TXT` Cues 51–82)
- **Visual & Diegetic Text (`CAV`, `FRM`):**
  - Mari examines Luka's slip (`変な イケメン......`, Cue 51) and hands Lara a spare smartphone (`これ使ってええで / おとうの古いスマホやけど`, Cues 54–55).
  - Momentary darkening (`05:11`–`05:16`): Lara recalls Lisa's stern warning (`人魚と人間が愛し合うなんて 許さない……`, Cue 57) and voices genuine doubt (`このまま王子様探しを続けていていいのかしら……`, Cues 58–59). Grace scoffs (`フン……`, Cue 60) and reiterates her transactional imperative: if Lara wants to restore light to her family, she has no choice but to find true love with a human (`家族たちに光を取り戻したいなら / 本当の愛を見つけるしかない…… / 人間との間に……`, Cues 61–64).
  - **`E07_ref_sns_list_05m19.jpg` (`05:19`) verified verbatim:** Smartphone app recommendation screen `フォローする人を見つけよう` listing accounts: `陸 @RED_Bird`, `だいち @Ichigo_2025`, `下沢俊 @S_Shimozawa`, `やっ... @Yama...` (partially scrolled).
  - **`E07_ref_luka_acct_05m33.jpg` (`05:33`) verified verbatim:** `< フォロー中 (2)` showing **`ルカ @LUCA_0515`** with a circular profile avatar depicting **Luka hugging a Shigaraki tanuki figurine**.
  - **Voice-Input Slapstick (`05:37`–`06:22`):** Mari teaches Lara press-and-hold voice-to-text (`ここ押してしゃべったら入力されるから`, Cue 67). Lara successfully sends `ララ`, then forgets to release the mic button so every panicked utterance (`次はどうすればいいの？`, `あれ……？`, `ゆびゆび！`, `指離すねん！はよ！`, `貸して！`) streams straight into the chat as Luka instantaneously replies with an invitation.
  - **`E07_ref_chat_date_06m14.jpg` (`06:14`) verified verbatim:** Chat window showing Luka's message **`今週土曜日の10時 / びわ湖テラスで`** timestamped **`20:48`**. The pair shriek in unison (`うええ！！？ / えええ！？`, `06:20`–`06:22`, Cue 82) after Mari accidentally sends confirmation / sees the chaotic log.
- **Audio & Performance (`CAV`, `TXT` Cues 51–82):**
  - Rapid tonal pivot from anxious emotional interiority (`05:11`–`05:36`, muted room tone + Grace's low snort) to snappy, overlapping domestic comedy (`05:37`–`06:22`). Notice Mari's easy generosity and teasing cheer (`デートやん`, Cue 77) with zero detectable hostility or possessive friction at this stage, plus tight vocal overlap between Kawaiishi Nana and Hishikawa Hana during the voice-input meltdown (Cues 71–82).

---

## 3. Principal Direct Observation Log — Part 2 (`06:23`–`12:10`, `E07_seg2`)

### `E07-OBS-006` | `06:27`–`08:45` | Biwako Terrace Fog, Mari's Boxing Countdown & Chairlift Trauma Flash (`CAV`, `FRM` `E07_ref_gym_banner_07m06.jpg`, `AO` `E07_wav7`, `TXT` Cues 83–120)
- **Visual & Diegetic Text (`CAV`, `FRM` `E07_ref_gym_banner_07m06.jpg`):**
  - `06:27`–`07:05`: Saturday 10:00 at the Biwako Valley ropeway/terrace. Lara greets Luka formally and nervously (`……あ あの / こんにちは！`, Cues 83–84); Luka gives a terse `うん / こっち` and leads her up the mountain ropeway amid excited tourists (`すごーい！ / いい景色だね〜`, Cues 90–91) while acrophobic Lara clings to the handrail panting (`ハァ……ハァ……どうしてこんな高い所に……`, Cues 94–95). At the upper terrace, thick white fog completely obscures Lake Biwa (`今日晴れるって言うてたのに……`, Cue 96); Luka suggests riding the chairlift higher (`もっと上行こか`, Cue 97).
  - **Parallel Cut to Boxing Gym (`07:05`–`07:15`, `E07_ref_gym_banner_07m06.jpg`):** Mari sits wiping sweat between rounds in her gym. Wall banners verified verbatim at 1080p: **`昨日の自分に勝て`**, **`最大集中！`**, **`大会まであと8日`** (8 days until the tournament), and **`全国制覇`**. She pauses staring outward muttering `大丈夫かな……` (`07:10`–`07:12`, Cue 99) before snapping back to training (`そろそろ再開〜` / `はいっ`, Cues 100–101).
  - **Chairlift Conversation & Trauma Flash (`07:16`–`08:45`):** Riding side by side through misty air, Lara interrogates Luka (`……あなた何者なの？`, Cue 103); Luka replies plainly `高校一年` / `色々……かな……` (Cues 104, 106). When Luka quietly confides `『美しいもの』が......すき` (`07:47`–`07:49`, Cue 114), Lara echoes `美しい......` (`07:51`–`07:53`, Cue 115).
  - **Sudden Trauma Intrusion (`07:54`–`07:59`):** A jagged flash slams in showing the 1793 Prince's disgusted face glaring down at mermaid-Lara (`その醜くおぞましい 姿で！`, Cue 116); Lara recoils clutching her chest and hyperventilating (`07:59`–`08:03`). Luka gently diffuses the tension (`美しい……って言っても 色々 あるけど…… / 今度 また 話すわ`, Cues 117–118). Reaching the summit deck (`08:25`–`08:45`), impenetrable fog blankets everything (`天気予報と全然ちがうやん……`, Cue 120).
- **Audio & Performance (`CAV`, `AO` `E07_wav7`, `TXT` Cues 83–120):**
  - **Key Acoustic Proof (`E07_wav7`, `07:48`–`08:02`):** Direct lossless comparison confirms a **sharp vocal-timbre separation between Luka and the 1793 Prince**. Luka's `すき` (`07:48`) is Ayumu Murase's soft, airy, youthful high-school register; immediately after Lara's delicate whisper `美しい……`, a harsh metallic trauma-cut triggers the Prince's echoing shout (`その醜くおぞましい 姿で！`, `07:54`–`07:58`), delivered in a **markedly deeper, sharper, aristocratic adult male voice** (consistent with E01's Prince voice; note the Prince is **not** separately credited in E07's ED cast roll). Lara's uncaptioned choked panic gasps (`はっ…はぁっ…`, `07:59`–`08:02`) register genuine somatic distress.

### `E07-OBS-007` | `08:46`–`10:53` | Cafe Stand Curry-Bread Gag, Nightly `おやすみ` Montage & Lara's Reassessment (`CAV`, `FRM` `E07_ref_cafemenu_08m51.jpg`, `TXT` Cues 121–148)
- **Visual & Diegetic Text (`CAV`, `FRM` `E07_ref_cafemenu_08m51.jpg`):**
  - **`E07_ref_cafemenu_08m51.jpg` (`08:51`) verified verbatim:** Counter menu board `CAFE STAND / THE BIWAKO TERRACE`: `テラスカレーパン ¥400`, `テラスチーズカレーパン ¥450`, `テラスブレンドコーヒー ¥500`, `近江和紅茶 ¥500`, `テラスソーダ ¥500`, `ライムトニック ¥500`, `ロイヤルオレンジ ¥500`, `生ビール ¥700`, `ノンアルコールビール ¥500`, `テラスブルーラテ ¥600`, `テラスアイスキャンディー ¥500`.
  - Lara quietly tries to ask `本当に……あの人じゃないの……？` (`09:01`–`09:03`, Cue 127), only for Luka to trip and drop the tray (`09:04`–`09:07`), executing an acrobatic/awkward save so the two curry breads survive (`パンは無事だわ`, Cue 133). Watching eagerly (`私もうお腹ペコペコ……`, Cue 134), Lara watches in disbelief as oblivious Luka eats **both** curry breads himself (`えっ2つとも！？私にくれないの！？ / なんで1人で食べちゃうの！？ねえ！！`, Cues 135–136).
  - **Montage (`09:21`–`10:25`):** Lara's narration (`こういうのをデートっていうらしい / なぜかその日を境に ルカから連絡が来るようになった──`, Cues 137–140) runs over a sequence of nightly phone exchanges (`おやすみ` texts and stamps arriving night after night as Lara smiles warmly in bed, intercut with Mari's training and household routines).
  - **Bedroom Reflection (`10:26`–`10:53`):** Lara muses `言わないと寝られないのかしら` (Cue 141). Mari asks casually `ララはどうなん？ルカって人` (Cue 142). Lara pauses thoughtfully (`うーん…… / ……はじめは こわかったの…… / でも / あの人と ルカは…… / なんだか違う気がする……`, Cues 143–147); Mari listens evenly (`ふうん……`, Cue 148).
- **Audio & Performance (`CAV`, `TXT` Cues 121–148):**
  - Sharp comic deflation breaks the Prince trauma mood: Lara's indignant comic outrage over the stolen curry bread (Cues 135–136) contrasts with her hushed, relaxed narration (Cues 137–140) over gentle guitar/piano montage music.
  - Notice Mari's `ふうん……` (Cue 148) is calm and mildly attentive/observant rather than jealous or hostile.

### `E07-OBS-008` | `10:54`–`12:10` | Secret Atelier Arrival & Younger Brother Leo (`CAV`, `TXT` Cues 149–174)
- **Visual (`CAV`):**
  - Daytime residential neighborhood (`10:54`–`11:12`): Luka leads Lara up a quiet path/stairs announcing this is a secret place nobody—not even friends—has ever visited (`ここに連れてきたんは ララが初めてなんや / 友達も来たことない ヒミツの場所やから / ララには特別に見せるんやからな`, Cues 149, 151–152).
  - `11:13`–`11:48`: Immediately undercut as a lively young boy (**Leo / `レオ`**, blonde hair matching Luka's, casual shorts/T-shirt) bursts in shouting `すげーっ! / やっぱり女の子やん！` (`11:14`–`11:20`, Cues 155, 158). Leo eagerly introduces himself (`ぼく レオ！お姉ちゃんの名前は？`, Cue 159), compliments Lara (`めっちゃ可愛いやん！お兄ちゃんには勿体ないわ`, Cue 161), and mercilessly roasts his older brother (`顔は僕に似てかっこいいけど / 結構どんくさいやろ？ / 見て！絵も下手くそやし / ララちゃん 遠慮せんと下手くそって言うてな！ / 本人のためやで！`, Cues 163–168) before running off.
  - `11:48`–`12:10`: Flustered Luka grumbles `下手くそちゃうし……` (Cue 169) and pulls back a hanging white cloth/curtain to unveil an attic studio (`ララに見せたいのは これ`, Cue 173).
- **Audio & Performance (`CAV`, `TXT` Cues 149–174):**
  - Leo (CV Ayasa Itō) injects bright, rapid-fire Kansai sibling mischief that punctures Luka's attempted romantic mystique. Luka's exasperated older-brother snap (`レオ…… / お前来んなって言うたやろ！`, Cues 156–157) and pouting mutter (`下手くそちゃうし……`, Cue 169) ground him unmistakably as an awkward modern teenager—not a fairytale aristocrat.

---

## 4. Principal Direct Observation Log — Part 3 (`12:11`–`18:16`, `E07_seg3`)

### `E07-OBS-009` | `12:11`–`14:04` | Attic Studio — Abstract Paintings, Crimson Roses, Mermaid Scale & Unrestrained Laughter (`CAV`, `AO` `E07_wav3`, `TXT` Cues 175–211)
- **Visual (`CAV`):**
  - `12:11`–`12:38`: Sunlit white-draped attic atelier filled with stacked canvases, paint tubes, brushes, a **Shigaraki tanuki ceramic statue**, and a vase of **white roses**. Lara inspects three wildly abstract, childlike/expressionist canvases (`何を描いたの？`): Luka answers solemnly `青空` (Cue 178), `濡れた犬` (Cue 180), and `ほんまの俺` (Cue 182), leaving Lara genuinely perplexed (`…一体 何を見て描いたの？`, Cue 183).
  - `12:39`–`13:23`: Luka delivers an earnest aesthetic credo (`俺は…美しいもんが好きで…でもそれは 目に見えるもんだけじゃない / 本当に美しいもんは…… 心で 見つけて感じて そして…… 絵に描いて 残したくなる……`, Cues 184–188). As he recalls seeing mermaid-Lara diving off the bridge (`あの日……初めて見た時から ララのことを 描きたくなった`, Cues 189–190), **visual metaphor blooms across the studio**: the vase of white roses **turns crimson and explodes into swirling red petals** framing his memory of Lara's shimmering dive. Luka holds out a **glistening red mermaid scale** he retrieved from the overpass (`13:14`–`13:18`: `ララを……美しいって 思った......`, Cue 194).
  - `13:24`–`14:04`: Luka solemnly removes the cloth from his centerpiece easel (`ララやで / 今日はこれを見て欲しくて......`, Cues 196–197), revealing a wildly goofy, garishly colorful abstract portrait. After a beat of stunned silence (`13:30`–`13:35`), Lara snorts (`……プッ`, Cue 198) and **collapses rolling on the studio floor howling with helpless tears-of-laughter** (`アハハハハハ`, `ウフフフフ`, `ハハハハハ！！`, `ヒ〜〜ッヒ〜〜ッ`, Cues 199–203), while mortified Luka blushes furiously (`な 何やねん! / 何笑ってんねん……！！ / まだ 完成してへんだけ！`, Cues 204, 206, 209). Catching her breath, Lara smiles sincerely (`ご……ごめんなさい…… / だって……全然ちがうんだもの…… / いい絵だと思うわよ`, Cues 205, 207–208, 210).
- **Audio & Performance (`AO` `E07_wav3`, `TXT` Cues 175–211):**
  - **Key Lossless Performance Contrast (`E07_wav3`, `13:12`–`14:22`):** Romantic lyrical strings swell tenderly through Luka's mermaid-scale declaration (`13:12`–`13:26`), then **cut dead into awkward comic silence** on the canvas unveil (`13:27`–`13:35`). Hishikawa Hana's laughter sequence (`13:36`–`13:47`, Cues 198–203) is extraordinarily physical and unguarded—progressing from stifled nose-snort (`プッ`) to breathless wheezing (`ヒ〜〜ッヒ〜〜ッ`), representing the freest, least performative joy Lara has expressed across E01–E07.
  - Notice the thematic inversion: whereas the 1793 Prince condemned Lara's mermaid form as `醜くおぞましい` (ugly and loathsome), Luka explicitly calls her mermaid form `美しい` (Cue 194) and locates beauty beyond surface appearance (`目に見えるもんだけじゃない`).

### `E07-OBS-010` | `14:05`–`15:01` | Palette-Knife Trigger, Dagger Hallucination, Sky Monolith & Bridge Cutoff (`CAV`, `AO` `E07_wav3`, `TXT` Cues 212–222)
- **Visual (`CAV`):**
  - `14:05`–`14:21`: Enthusiastic Luka gestures (`まだまだ 試したい色が……`, Cue 211) and accidentally knocks his easel/tray (`14:05`). A **metal palette knife clatters onto the wooden floorboards** (`14:07`–`14:09`). On Lara's fixed downward stare, the palette knife **visually morphs into the 200-year-old golden-hilted dagger** (`14:10`–`14:12`), and looking up at Luka leaning forward in concern, **Luka's face flashes instantaneously into the 1793 Prince** (`14:13`–`14:18`).
  - `14:22`–`15:01`: Hard jump-cut to fiery orange sunset along the river/bridge. Lara sprints away gasping heavily (`ハァ……ハァ……`, Cues 212–215), stumbles to a halt looking skyward, and sees the **dark, massive wooden/stone monolith hovering silently in the orange twilight sky** (`14:27`, `14:36`, `14:44`). Breathless Luka catches up on the bridge (`……いきなりどうしたん……`, Cue 216). Trembling as she stares at the floating monolith (`あれは…あの短剣は…`, Cue 217 — notably Luka does **not** react visually to the monolith in the sky `[OBSERVED]`, raising whether he can see it `[INFERRED/OPEN]`), Lara apologizes and cuts him off (`ごめんなさい…… / もう私に関わらないで……`, Cues 219–220) before fleeing. Left behind on the sunset bridge, Luka calls after her softly (`ララ またきてな！ / 絵 完成させたいから……！`, Cues 221–222).
- **Audio & Performance (`AO` `E07_wav3` tail + `CAV`, `TXT` Cues 212–222):**
  - At `14:05`–`14:21` (`E07_wav3`): Sharp metallic clatter of the palette knife echoes with sudden unnatural resonance; warm room ambience strips out into a piercing tinnitus/low horror thrum and Lara's choked intake of breath before cutting sharply to evening cicadas/wind and prolonged hyperventilation (Cues 212–215).
  - Lara's `もう私に関わらないで……` (Cue 220) is shaky, hushed, and guilt-ridden rather than angry; Luka's parting `ララ またきてな！ / 絵 完成させたいから……！` (Cues 221–222) stays gentle, stubborn, and completely devoid of wounded ego or hostility.

### `E07-OBS-011` | `15:02`–`16:26` | Domestic Withdrawal, Lisa & Kōta's Plan, Karahashimae Station & Unread Messages (`CAV`, `FRM` `E07_ref_msglist_16m24.jpg`, `TXT` Cues 223–242)
- **Visual & Diegetic Text (`CAV`, `FRM` `E07_ref_msglist_16m24.jpg`):**
  - `15:02`–`15:30`: Lara returns to the Ōtsu house silently, walking straight past Mari's friendly greeting (`おかえり / 遅かったやん / ……今日はどうやった`, Cues 223–225) with Mari glancing back puzzled (`ん？`, Cue 226). In her room, Lara stares bleakly at her mirror reflection while translucent blue chat bubbles from Luka drift across the visual field (`元気？`, `また会いたい`, `ごめん`, `おやすみ`).
  - **Lisa & Kōta Intercut (`15:31`–`15:51`):** Dim interior room showing the **cracked vanity mirror** (continuing directly from E06's flashlight smash) and an open pearl-shell box. Lisa warns Kōta (`……魔女はもう 私たちの存在に気づいている / ララに近づこうとしても きっと排除されてしまうわ`, Cues 227–228). Kōta tries to volunteer (`それでも僕に`, Cue 229), but Lisa shuts him down softly and firmly (`だめ…… / 手段は まだある / 絶対に ララを取り戻すわ / 間に合わなく なる前に……`, Cues 230–233).
  - `15:52`–`16:01`: Kitchen/dining table: Mari slides a plate with baumkuchen toward Lara (`減量中やから 私の分も食べといて`, Cue 234 — referencing her boxing weight-cut); listless Lara declines (`今日はいい……`, Cue 235), visibly unusual for food-loving Lara.
  - `16:02`–`16:20`: Platform at **`唐橋前` (Karahashimae) station** (Keihan Ishiyama-Sakamoto Line). Two male classmates tease Luka about next week's fireworks (`あ 来週花火やん / ルカはやっぱ 女子と行くん? / 何人目やったっけ？彼女`, Cues 236–240). Luka replies flatly `行かんわ` / `ゼロ人目や` (Cues 239, 241), then pauses quietly when teased `でも 好きな子はおるんやろ？` (Cue 242).
  - **`E07_ref_msglist_16m24.jpg` (`16:24`) verified verbatim:** Lara's smartphone message inbox displays two active threads:
    1. **`ルカ @LUCA_0515`** — preview `今晩電話できる？`, timestamp **`18:34`**, green unread badge **`新着18件`** (confirming Lara has ignored 18 consecutive messages from Luka).
    2. **`大津まり @mari_boxing`** — avatar of **Grace the goldfish**, preview `スタンプを送信しました`, status **`既読`** (confirming Lara still opens Mari's messages even while avoiding Luka's).
- **Audio & Performance (`CAV`, `TXT` Cues 223–242):**
  - Lisa's voice (`15:31`–`15:51`) is low, controlled, and protective toward Kōta on `だめ……` (Cue 230)—she explicitly forbids risking him against Grace—before hardening into steely desperation on `間に合わなく なる前に……` (Cue 233).
  - Mari's baumkuchen offer (`減量中やから 私の分も食べといて`, Cue 234) disguises quiet caretaking behind pragmatic boxing-diet framing.

### `E07-OBS-012` | `16:27`–`18:16` | 1793 Monolith Origin Flashback — Prismatic Star, Fanged Dagger Monster & Layered Vocal Proof (`CAV`, `FRM-HI` `E07_diag2_monolith_16m48_17m40.jpg`, `AO` `E07_wav8`, `AO` `E07_wav4`, `TXT` Cues 243–267)
- **Visual (`CAV`, `FRM-HI` `E07_diag2_monolith_16m48_17m40.jpg`):**
  - `16:27`–`16:47`: Sunset riverbank; Lara stares upward before flashing back to 1793. Dying mermaid-Lara lies collapsing beside the dropped golden-hilted dagger on the stone terrace/deck (`人間を……あなたを…… / 愛してしまったの……`, Cues 246–247).
  - **High-Rate Verification (`E07_diag2_monolith_16m48_17m40.jpg`, `16:48`–`17:40`):**
    - `16:48`–`16:56`: As Lara's body begins dissolving into bright seafoam beside the dagger, a **radiant prismatic starburst erupts from Lara's chest** (`16:52`–`16:54`) and plunges directly into the fallen golden-hilted dagger (`16:55`–`16:56`).
    - `16:57`–`17:33`: The palette shifts abruptly to stark **cobalt/ultramarine and black-and-white expressionist shadows** (`17:05`). The dagger swells into a dark floating blade/slab sprouting an **engraved concentric circular eye** (`17:11`–`17:17`) and **gaping, drooling, fanged jaws** (`17:20`–`17:32`) that writhe hungrily toward the castle/balcony.
    - `17:34`–`17:46`: Dying Lara screams `だめっ` (`17:34`, Cue 259) reaching futilely as the monstrous blade rockets outward, **shattering the stone/iron balcony railing** (`17:38`–`17:42`) and vanishing into the sea/darkness (`17:45`).
  - `17:47`–`18:16`: Return to 2026 twilight river. Tight close-up on the dark monolith floating over Lake Biwa confirms the **exact same concentric engraved eye-ring** on its surface (`17:51`–`18:01`). Over pale shaken close-ups, Lara concludes that her chest's light transformed into that blade and is her own heart (`ずっと忘れていた あの日...... / 私の胸の中の 光が 刃へと形を変えた…… / 愛から生まれるはずの 私の光が……どうして...? / 分からない…… でも…… / あれは 私の心 そのもの…… / 今度は…誰かを傷つけてしまうかもしれない……`, Cues 260–267).
- **Audio & Performance (`AO` `E07_wav8` & `AO` `E07_wav4`, `TXT` Cues 243–267) — MAJOR LOSSLESS AUDIO FINDINGS:**
  - **`E07_wav8` (`16:25`–`16:48`, Cues 243–247):** The lore voiceover (`選ばれしプリンセスが / "本当の愛"を感じたときだけ / その胸の奥から みなぎる光が生まれる……`, Cues 243–245) is spoken by a **cool, poised, mature female voice** (timbre close to Lisa / Minami Tsuda or Grace / Rika Fukami; uncredited lore voiceover — explicitly flagged for Specialist B & Critical Reviewer baseline comparison against E01/E06 rather than assuming attribution). Following a crystalline high shimmer, dying Lara whispers Cues 246–247 (`人間を……あなたを……愛してしまったの……`) with tremulous fading breath, ending on a sharp dying gasp (`うっ…あっ…`) and the bright metallic clatter/spin of the fallen dagger (`16:45`–`16:48`).
  - **`E07_wav4` (`16:30`–`18:30`, Cues 248–267) — Acoustic Proof of Dual-Layer Self-Voice:**
    - Every line spoken by the monstrous dagger (`どうして……私を拒絶するの……？`, `どうして……私を 愛してくれないの……？`, `……食べたい……`, `あの 魂を……`, `刺しつらぬきたい……`, `王子の 心を……！`, `食べたい…… / 食べたい…… / 食べたいっ！`, Cues 248, 250, 252–258) is **Hana Hishikawa's (Lara's) own voice processed with cavernous reverb, multi-voice chorus layering, and guttural distortion**, escalating from plaintive echoing grief (`16:57`–`17:08`) to predatory whispering (`17:14`–`17:24`) and culminating in a **raw, ragged feral shriek** on the third `食べたいっ！` (`17:31`–`17:32`, Cue 258).
    - Simultaneously, dying Lara's reactive interjections (`何……？`, `あれは……短剣……？`, `だめっ`, Cues 249, 251, 259) are mixed **completely dry, close-mic, unprocessed, and trembling** — establishing an unmistakable acoustic split between Lara's conscious terror/refusal to harm the Prince and the disowned, monstrously amplified rage/longing crystallized inside the dagger-monolith!
    - Returning to 2026 (`17:47`–`18:16`), a chilling, sustained **high metallic ringing/harmonic resonance** hangs over Lara's quiet, haunted realization (`あれは 私の心 そのもの……`, Cue 266), dropping cleanly into ordinary outdoor cricket ambience at `18:17`.

---

## 5. Principal Direct Observation Log — Part 4 (`18:17`–`24:00.124`, `E07_seg4`)

### `E07-OBS-013` | `18:17`–`19:05` | Unscored Mari/Grace Window Talk, Fireworks Webpage Date & Balcony Invitation (`CAV`, `FRM` `E07_ref_fireworks_web_18m30.jpg`, `AO` `E07_wav4` tail, `TXT` Cues 268–281)
- **Visual & Diegetic Text (`CAV`, `FRM` `E07_ref_fireworks_web_18m30.jpg`):**
  - `18:17`–`18:29`: Twilight room interior; Mari leans near the window watching the sky beside Grace's tank. Grace asks `気になるか？` (Cue 268); Mari answers gently with a wry sidelong glance at Grace (`ゴンちゃんも やろ…… / ずっと言うてた王子 に…… / 出会えたんかと思ったけどな……`, Cues 269–271).
  - **`E07_ref_fireworks_web_18m30.jpg` (`18:30`) verified verbatim:** Mari's smartphone screen (carrier **`SIGA`**, time `20:51`) showing webpage header **`びわ湖大花火大会 2026`** with event date **`2026年8月6日(木)`** (Thursday, August 6, 2026) and location **`滋賀県大津市の県営大津港沖一帯`**.
  - `18:30`–`18:55`: Night balcony. Mari shows Lara the fireworks page (`花火大会 / 見たことないやろ / 毎年ここで 家族と見てんねん`, Cues 273–275), adds casually `友達とか 仲良い人と見る人もいるけど` (Cue 277), waits a beat, and asks softly `誰か行きたい人 いる？` (`18:46`–`18:49`, Cue 278). Receiving only Lara's quiet downcast silence, Mari nods lightly and smiles (`じゃあ / 今年はララも一緒やな`, Cues 279–280).
  - `18:56`–`19:05`: Brief nighttime cut to Luka sitting morosely at home while Leo leans in teasing (`……最近元気ないやん ララちゃんにでもフラれ[たん？]`, Cue 281, cut off by Luka shoving/hushing him).
- **Audio & Performance (`AO` `E07_wav4` `18:17`–`18:30` + `CAV`, `TXT` Cues 268–281):**
  - **Completely unscored (`NO MUSIC`)** throughout `18:17`–`18:30` (`E07_wav4`): evening room quiet + faint distant crickets. Grace's `気になるか？` is flatly deadpan yet observantly tuned to Mari's mood; Mari's response (`ゴンちゃんも やろ……`, Cue 269) is notably warm, soft, and wistful—showing **genuine disinterested goodwill toward Lara's happiness** (`ずっと言うてた王子に出会えたんかと思ったけどな……`, Cues 270–271) rather than competitive jealousy, while also delicately testing whether Lara wants to invite Luka (`誰か行きたい人 いる？`, Cue 278) before warmly folding her into the family plan (`今年はララも一緒やな`, Cue 280).

### `E07-OBS-014` | `19:06`–`19:58` | Mari's Jogging Intervention & Potted Daisy in `ココア` Tin (`CAV`, `TXT` Cues 282–290)
- **Visual (`CAV`):**
  - `19:06`–`19:24`: Golden sunset jogging route along the river/bridge. Jogging Mari spots Luka standing alone staring down from the pedestrian overpass (`19:12`–`19:20`), visibly waiting for Lara.
  - `19:25`–`19:58`: Mari rushes home (`ララ！`, Cue 282) and tells Lara Luka has been waiting on the overpass the whole time (`あの人 なんかずーっと歩道橋におったで`, Cue 284). Framed beside the window sits a **single potted white daisy/flower bud growing inside a reused brown `ココア` (cocoa) tin** on the sill (`19:33`–`19:55`). When Lara insists `……もう会っちゃダメなの / こうするしか ないの` (Cues 285, 287), Mari lowers her brow and pushes back directly with quiet moral seriousness (`……相手の気持ちも聞かんと 一方的に離れるん?`, Cue 288). After a heavy pause, Lara accepts (`まりの 言う通りだわ / ……ちゃんと 終わらせる`, Cues 289–290) and runs out.
- **Audio & Performance (`CAV`, `TXT` Cues 282–290):**
  - Mari's breathless sprint gives way to calm, steady directness on Cue 288 (`相手の気持ちも聞かんと 一方的に離れるん?`)—articulating a clear relational ethic of reciprocity and facing another person honestly rather than unilateral withdrawal. Note that Mari actively facilitates Lara going back to confront Luka rather than keeping Lara isolated at home.

### `E07-OBS-015` | `19:59`–`22:10` | Overpass Confrontation, Face-Down Collapse, Tearful Kansai Confession & Sudden Silence (`CAV`, `AO` `E07_wav5`, `TXT` Cues 291–315)
- **Visual (`CAV`):**
  - `19:59`–`20:59`: Twilight overpass. Lara runs up calling `ルカ！` (Cue 291); startled Luka turns (`……ララ……！？`, Cue 292). Standing separated across the concrete walkway, Lara asks why he waited and whether it is only because she is a mermaid (`そんなに私を絵に描きたかった？ / 私が 人魚だから？`, Cues 296–297), stating that approaching her is not like humans approaching one another (`私に近づくことは 人間同士が近付くことと違う……`, Cue 298) before forcing out `ごめんなさい…… / もう…… / 会いたくないの` (Cues 299–301).
  - `20:50`–`21:14`: Luka absorbs the blow in quiet silence, replies softly `そうか...... / わかった......` (Cues 302–303), turns away, takes a few heavy steps, and **abruptly collapses straight face-down onto the overpass asphalt** (`21:01`–`21:09`, completely unheroic and defeated). Alarmed Lara steps forward (`ルカ……？`, Cue 304).
  - `21:15`–`22:10`: Remaining face-down on the pavement, shoulders shaking, Luka pours out his unfiltered confession (`……はじめは 人魚やから興味持ってん…… / でも……今は ちゃう…… / ……ララは…… / 俺が人間やから 嫌なん？ / 会いたくないって言ってるのに ごめん…… / 俺は…ララが……ララやから / 一緒に いたい……`, Cues 305–311). Lara stands frozen in twilight glow, tears welling and rolling down her cheeks as she murmurs `……私は…… / その言葉を…… / ずっと 待っていたのかも しれない…… / ありがとう……` (Cues 312–315). At `22:02`–`22:09`, a symbolic cut shows the **white daisy inside the brown `ココア` tin opening into full bloom from an overhead top-down angle** (`22:04`–`22:08`).
- **Audio & Performance (`AO` `E07_wav5`, `21:12`–`22:10`, `TXT` Cues 304–315) — MAJOR LOSSLESS AUDIO FINDING:**
  - **Acoustic Guitar & Raw Unpolished Vulnerability (`21:15`–`21:44`):** Warm, delicate fingerpicked acoustic guitar enters beneath Luka's face-down confession. Ayumu Murase delivers Cues 305–311 with extraordinary raw imperfection—audible wet sniffles, muffled asphalt acoustics, halting breaths, and vocal cracking on `でも……今は ちゃう……` and `俺は…ララが……ララやから / 一緒に いたい……`. Acoustically and behaviorally, this is the polar opposite of the haughty 1793 Prince: Luka neither commands nor idealizes her species, directly acknowledging his initial curiosity (`はじめは 人魚やから興味持ってん`) before centering her individual personhood (`ララが……ララやから`).
  - **Abrupt Music Dropout into Raw Ambient Silence (`21:45`–`22:10`):** Immediately after Luka's `一緒に いたい……` (`21:44`), the **fingerpicked guitar drops out completely (`NO MUSIC`)**, leaving **~25 seconds of stark outdoor twilight wind and silence** broken only by Lara's shaky inhales and tear-choked, barely audible whispers (`……私は…… / その言葉を…… / ずっと 待っていたのかも しれない…… / ありがとう……`, Cues 312–315). Stripping the score away forces total perceptual focus onto Hishikawa Hana's trembling breath control as Lara receives the exact anti-rejection words she never received 200 years earlier.

### `E07-OBS-016` | `22:11`–`23:44` | Special Integrated ED — Biwako Fireworks Date, Mari & Shōya, Empty Lisa Studio & Monolith Amid Fireworks `[PROD/ED-VARIANT]` (`CAV`, `FRM` `E07_ref_ed_staff_22m24.jpg`, `E07_ref_ed_cast_22m30.jpg`, `E07_ref_lisa_room_23m02.jpg`, `TXT` Cues 316–317)
- **Visual & Diegetic Text (`CAV`, `FRM`):**
  - **Variant ED Structure (`22:11`–`23:44`):** Instead of the standard animated ED footage, `Hearts Glow` (`Hana Hope`) plays over **continuous new narrative montage footage** with white scrolling/overlaid credits:
    - Nighttime Biwako fireworks bloom over Lake Biwa landmarks (including Ukimidō floating hall and the tall curved Biwako Otsu Prince Hotel silhouette).
    - Lara and Luka watch the fireworks together under a lakeside wooden pavilion/arbor, illuminated in shifting gold, pink, and blue reflections.
    - `22:52`–`22:59`: Cut to the Ōtsu home balcony where **Mari and Shōya** watch the fireworks side by side smiling warmly.
    - **`E07_ref_lisa_room_23m02.jpg` (`23:02`):** Silent, empty wide shot of **Lisa's darkened studio bedroom**—double bed unmade/empty, standing LED tube light rigs flanking the bed (unlit or dim), gold floor mirror, distant fireworks bursting silently across Lake Biwa outside the panoramic window (`[OBSERVED]`: Lisa is absent from her own house during the fireworks!).
    - `23:18`–`23:25`: Close-up on Lara gazing tenderly at Luka's fireworks-lit profile (`私......この人に...... / もっと 近づきたい......`, Cues 316–317).
    - `23:23`–`23:35`: **Ominous hard juxtaposition:** directly as Lara voices her wish to draw closer, the camera cuts to the **dark monolith hovering silently in the night sky amid bursting fireworks**, its engraved concentric eye-ring catching orange/gold firework sparks (`23:26`–`23:32`).
- **Audio (`CAV`, `TXT` Cues 316–317):** Distant muffled firework booms mingle softly under `Hearts Glow`, while Lara's interior monologue (`私......この人に...... / もっと 近づきたい......`) is delivered warm, quiet, and resolute over the song's late chorus—creating deliberate audiovisual irony against the immediately juxtaposed monolith shot.
- **Verbatim On-Screen Episode Staff (`E07_ref_ed_staff_22m24.jpg`, `22:24`):**
  - 脚本: `いぬいまい`
  - 絵コンテ・演出: `河浪栄作`
  - 作画監督: `川瀬 蛍`, `谷 紫織`
- **Verbatim On-Screen Cast (`E07_ref_ed_cast_22m30.jpg`, `22:30`):**
  - `ララ` (`菱川花菜`), `茉里` (`川石奈奈`), `グレイス` (`深見梨加`), `ルカ` (`村瀬 歩`), `リサ` (`津田美波`), `コータ` (`山本和臣`), `祥弥` (`大野智敬`), `誠` (`真殿光昭`), `草津` (`武蔵真之介`), `石山` (`海渡 翼`), `篠原` (`小林 都`), `レオ` (`伊藤彩沙`), `アナウンス` (`白浜灯奈乃`), `子供` (`吉川りり`), `母親` (`柚木尚子`), `店員` (`山元聖也`), `男子学生` (`土井正昭`, `長谷川 禄`). *(Note: 1793 Prince flashback voice and unattributed lore narrator voiceover are NOT separately credited in the E07 cast roll.)*

### `E07-OBS-017` | `23:45`–`24:00.124` | Post-Credits Stinger — Genkan Homecoming & Wet Dark-Blue Heeled Mules (`CAV`, `FRM` `E07_ref_genkan_heels_23m55.jpg`, `AO` `E07_wav6`, `TXT` Cues 318–323)
- **Visual (`CAV`, `FRM` `E07_ref_genkan_heels_23m55.jpg`):**
  - `23:45`–`23:57`: Dimly lit residential entryway (`genkan`) of the Ōtsu house; warm hallway light spills down onto beige floor tiles while voices echo happily from inside the home. Camera slowly tilts/holds down on a **pair of pointed dark-blue/navy heeled mules/pumps** sitting neatly aligned on the entryway tiles (`E07_ref_genkan_heels_23m55.jpg`, `23:55`), **covered in glistening water/seafoam droplets with wet sheen pooling faintly around the soles** (`[OBSERVED]`; note footwear attribution to Lisa vs. another aquatic visitor must be checked strictly against E05/E06 footwear continuity and Lisa's empty room at `23:02` `[INFERRED/FLAGGED FOR REVIEW]`).
  - `23:58`–`24:00.124`: Hard cut to solid cobalt-blue **`つづく`** end card.
- **Audio & Performance (`AO` `E07_wav6`, `23:44`–`24:00`, `TXT` Cues 318–323) — MAJOR AUDIO-DRAMATURGICAL FINDING:**
  - Bright, exuberant overlapping domestic dialogue fills the offscreen hallway: Lara calls `ただいまー！` (Cue 318), immediately overlapped by Mari's flatter Kansai `ただいまー` (Cue 319 — confirming Mari also just re-entered/greeted at the entryway), Makoto's warm `ああ、ララちゃん、遅かったやん` (Cues 320–321), Lara's excited `花火すごかったわよね！` (Cue 322), Makoto's hearty `おー、すごかったなあ` (Cue 323), and **uncaptioned cheerful ad-lib fireworks chatter/laughter** (`パーン！` imitation) continuing through `23:57`.
  - **Subtle Horror Undercurrent (`23:51`–`23:57`):** Beneath the lively, oblivious family laughter, an **ominous low bowed string / synth-cello dissonant drone** swells gradually in the low register as the camera locks onto the dripping wet dark-blue heeled mules, cutting **dead to silence** precisely on the `23:58` `つづく` card.

---

## 6. Principal Observation Freeze Attestation

- **Coverage Verified:** `100%` of primary E07 MKV runtime (`00:00`–`24:00.124`; `E07-OBS-001` through `E07-OBS-017`), all `323 / 323` untouched ABEMA Japanese SRT cues (`0` text diffs vs. aligned SRT), `11` native `1080p` reference stills, `2` high-rate diagnostic strips, and `8` lossless PCM WAV clips directly inspected by Principal (`Gemini Neon`).
- **Pre-Freeze Isolation Lock:** Sealed cleanly with `blind_order_achieved: true` prior to reading `SYL_AV_E07_SPEC_A_CHARACTER.md`, `SYL_AV_E07_SPEC_B_LANGUAGE.md`, `SYL_AV_E07_SPEC_C_FORM.md`, or any canonical E07 corpus artifacts.
- **Status:** `FROZEN` (Immutable Principal Pre-Reconciliation Witness).
