---
artifact_id: SYL_AV_E08_OBSERVATION_LOG_FROZEN
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — E08 Independent Principal Audiovisual Observation Log

> **Freeze State:** `FROZEN` (Parts 1–4 `00:00`–`24:01`, `E08-OBS-001`–`E08-OBS-019`, logged directly from continuous AV segments prior to reading any specialist draft or canonical E08 corpus artifact; Section 6 diagnostic 1080p still & lossless WAV verification sealed below prior to reading Specialist B/C drafts, Critical Review, or canonical E08 corpus)
> **Episode:** E08 — 第8話「決勝戦の夜」 (*Kesshōsen no Yoru*)
> **Principal Analyst:** Gemini Neon (`gemini-4-neon-xhigh`, local Antigravity inspection route)
> **Repository Basis Commit:** `0b4946733f1fafdf009e85b3d6b41b48ed8df615` (`origin/main`)

---

## 1. Source Identity, Verification & Calibration Lock

- **Video Source (Read-Only):** `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 08 (1080p) [B6C8BA30].mkv`
  - **Size / Duration:** `1,461,992,856` bytes (`1440.125 s`, `24:00.125`), H.264 1920x1080 `yuv420p` `23.976 fps`, AAC stereo 44.1 kHz (`jpn`), embedded ASS (`eng`)
  - **SHA-256:** `85f9a8dcb0c73bbbe0cf1d1275a4f136ba595b596986c8fa2009721de6b7de0b`
- **Complete Lossless Audio Source:** `[external-primary-source-root]\03_ai_analysis\audio\ep08.complete-audio.flac` (`1440.124807 s`)
  - **SHA-256:** `e87d3f7ed201d0f4adecbf136a02b1f1a5348dc4228f3a1b33e2f458c5178c76` (`register_lock_match: true`)
- **Untouched ABEMA Japanese SRT:** `[external-primary-source-root]\japanese_subtitles\さよならララ.S01E08.決勝戦の夜.WEBRip.ABEMA.ja[cc].srt` (`336` cues, `23,273` bytes)
  - **SHA-256:** `f4686f25f4afb17df001cda4ee239d09f0ddc3f84fee0fd87a653b5efb586c89`
  - **Aligned Derivative Witness Lock:** Aligned SRT SHA-256 `69129c6637fe949c4b7fee74dc9f16edc20481646ff56889280d701ce952f020`; Aligned ASS SHA-256 `6d1640c1798a7c9f9b7002bcd636cddfac162f4facbd702977c838165c0599c1` (`register_lock_match: true`); `abema_vs_aligned_text_identical: true` (`0` text diffs across `336` cues).
- **Bundle & Index Locks (Verified Match Against `SYL_SOURCE_REGISTER.md`):**
  - Bundle ZIP SHA-256: `0d5f753ec390dfcbaddf5b9d0fb5bdd5fa6e7abf1f6413f861718eba22e6d69b` (`register_lock_match: true`)
  - Dialogue Index CSV SHA-256: `87861e6236d0a0a3fea49a4bd89f21e7a07e5cc99c5e1b58681064bbdcd2eb73` (`register_lock_match: true`)
  - Manifest CSV SHA-256: `bc095a21fac6960a197077d54c49a8ad340c0c80b5c1f0c95cfd1aa343b04825` (`register_lock_match: true`)
- **Timestamp Calibration (MKV vs. ABEMA):** Constant offset `-0.121 s` (`MKV = ABEMA - 0.121 s`; MAD `0.017 s`, local windows `[-0.098, -0.104, -0.114]`, activity F1 `0.878903`, `drift_correction: "none required"`). Video timestamps below follow MKV stream time (`0.000 s` origin).
- **Working Media (GPU NVDEC/NVENC):** 4 overlapping 720p MP4 segments (`E08_seg1` `00:00`–`06:10`, `E08_seg2` `06:00`–`12:10`, `E08_seg3` `12:00`–`18:10`, `E08_seg4` `18:00`–`24:01`; RTX 3080 Ti `-hwaccel cuda` + `h264_nvenc`), `14` 1080p diagnostic stills (`diag/`), and `6` lossless PCM WAV clips (`E08_wav1`–`E08_wav6`).

### Exposure & Isolation Attestation (Pre-Freeze — Honest Provenance Disclosure)
- **Canonical E08 analytical corpus exposure:** `NONE` (zero canonical E08 deep reading, character monographs, or E08 evidence-debt records opened prior to observation freeze; documented pre-E01 governance metadata disclosures `EXP-001`–`EXP-005` remain logged in `AUDIT_EXECUTION_MANIFEST.md`).
- **Parts 1–4 (`E08-OBS-001`–`E08-OBS-019`) specialist exposure:** `NONE` (`blind_order_achieved: true` — written completely during direct continuous AV viewing prior to context compaction and prior to reading any Specialist A/B/C output).
- **Section 6 (Post-compaction diagnostic still & lossless WAV verification) specialist exposure:** `PARTIAL_SPEC_A_EXPOSURE_DURING_RECOVERY` (`blind_order_achieved: false` for Section 6 only — during context recovery, lines 1–150 of `SYL_AV_E08_SPEC_A_CHARACTER.md` were read in parallel before discovering the stale `DRAFT_IN_PROGRESS_PARTS_1_2` header on this file despite Parts 1–4 already being written). Zero exposure to Specialist B (`SYL_AV_E08_SPEC_B_LANGUAGE.md`), Specialist C (`SYL_AV_E08_SPEC_C_FORM.md`), or canonical E08 artifacts occurred prior to sealing Section 6. All Section 6 entries below reflect direct Principal inspection of the 14 1080p stills and 6 lossless PCM WAV files; Parts 1–4 are preserved completely unaltered above so the independent blind record remains intact, and Specialist A/B/C + Critical Reviewer remain 100% blind (`blind_order_achieved: true`).
- **Chronological discipline:** Zero E09–E12 source files, subtitle files, or downstream canonical artifacts inspected prior to freeze.

---

## 2. Principal Direct Observation Log — Part 1 (`00:00`–`06:10`, `E08_seg1`)

### `E08-OBS-001` | `00:00`–`00:51` | Cold Open — Starry Night Walk Home After Luka Date, Bridge Stumble & Foam Bubbles in Lara's Shoes (`CAV`, `TXT` Cues 1–19)
- **Visual (`CAV`):**
  - `00:00`–`00:03`: Nighttime lakeside park; yukata-clad festival/summer-evening passersby stroll in the foreground and distance under dark trees.
  - `00:04`–`00:29`: Mari (white planet-motif T-shirt, holding phone) walks beneath a deep star-filled sky, glancing back to ask `どやった？`. Wide shot across the lakeside fence (`00:08`–`00:15`, passing dark van briefly crossing foreground `00:11`–`00:12`) shows Lara catching up from left in her sailor-collar dress. Close profile on Lara (`00:16`–`00:18`): bright, wondering gaze (`温かさみたいなものを感じるの`). Mari smiles softly facing forward (`よかったやん`), then asks about `本当の 愛?` (`00:23`–`00:29`). Cut to Lara (`00:24`–`00:29`): her smile fades into startled, wide-eyed stillness as she stares at Mari.
  - `00:30`–`00:39`: On a concrete footbridge, Mari hears sudden gasping behind her and stops (`00:32`). High-angle shot (`00:33`–`00:35`): Lara is hunched over clutching the right-hand railing while gripping a small gift bag in her left hand, visibly winded and unsteady. When Mari asks `大丈夫?`, Lara lifts her head rapidly with an over-bright, tightly controlled smile (`大丈夫！転びそうになっちゃった！`, `00:36`–`00:39`).
  - `00:40`–`00:51`: Warm yellow light glows through the geometric transom above the Ōtsu sliding front door (`00:40`–`00:43`); door slides open (`ただいま!`), Shōya leans out in a yellow T-shirt (`あ ララちゃん / おそかったやん`). **Critical physical-symptom reveal (`00:47`–`00:50`):** Close-up on Lara's dark-blue pointed-toe mules resting on the grey genkan tiles—**glistening translucent white foam bubbles cling to the insoles, sides, and inner heel rims of both shoes**, establishing physical foaming onset before any character speaks of the deadline.
- **Audio & Performance (`CAV`, `TXT` Cues 1–19):**
  - Gentle acoustic fingerpicked guitar enters at `00:04` and stops sharply when Lara stumbles (`00:30`–`00:32`).
  - **Uncaptioned nonverbal vocalizations (`00:29`–`00:35`):** Startled quiet intake (`はっ`) at `00:29` when Mari says `本当の 愛?`, followed by strained, ragged, breathless panting (`はぁ……はぁ……`) on the footbridge (`00:30`–`00:35`)—absent from the ABEMA SRT.
  - Mari's delivery on `よかったやん` and `本当の 愛?` is notably quiet, restrained, and non-teasing—a marked softness contrasted with her dry `何やねん` (`00:15`) and casual `まだ慣れてへんちゃう その脚` (`00:40`–`00:42`).
  - Lara's `大丈夫！転びそうになっちゃった！` (`00:36`–`00:39`) carries an audible bright effortful breath-hitch masking acute distress. At `00:47`–`00:50`, warm overlapping family voices (`遅かったやん`, Makoto's `心配したで`, and faint overlapping male voice—verify on `E08_wav1`) play ironically over the silent foam bubbles in the shoes.

### `E08-OBS-002` | `00:51`–`02:20` | Opening Sequence `[PROD/OP]` (`CAV`)
- **Visual & Audio (`CAV`):** Standard 90-second OP theme `さよならララ` (`いきものがかり`), closing on title card (`02:15`–`02:20`). No episode-specific visual or musical deviations observed.

### `E08-OBS-003` | `02:21`–`03:45` | Gym Countdown, Handmade `近江の稲妻` Banner, Opponent Study & First Visibly Observed Deterioration Beat (`CAV`, `TXT` Cues 20–45)
- **Visual (`CAV`):**
  - `02:21`–`02:30`: Boxing gym banners (`近畿制覇！全国制覇！！`), bulletin board poster `大会まであと1日！！` above tournament brackets (`第22回 全国 U-18 ジュニアボクシング大会` `[男子フライ級]`, `[女子フライ級]`, `[女子バンタム級]`; 1080p still verification pending). Coach dismisses the gym after morning practice; Mari stands composed in red gloves.
  - `02:30`–`02:46`: Exterior of Ōtsu home (cat/figurine peering through second-floor balcony railing). Mari parts the blue noren (`02:32`) and freezes. Lara kneels over spread-out newspaper painting a colorful cloth banner (`近江の稲妻` decorated with hand-painted red and blue coral branches and yellow/red/green fish, using a coral photo on a propped-up tablet as reference). Lara beams (`どう? 素敵でしょ!`); after a deadpan hold, Mari blinks and answers `……嬉しいわ`.
  - `02:46`–`03:18`: Mari sits curled up on the green sofa watching match footage on her phone (`明日からの大会で当たる 人` — a tanned, undercut-blond boxer in blue tank/headgear having her hand raised beneath arena spotlights, `03:02`–`03:05`). Lara sits beside Mari on the sofa (`03:06`–`03:18`) asking sequentially what Mari will do after winning (`もっと強いやつと戦う` -> `さらに強いやつと……`) and whether she is afraid (`こわくないの?` -> Mari: `何が?`).
  - `03:19`–`03:45`: **Critical symptom & emotional beat:** Lara falls completely silent and bows her head (`03:23`–`03:25`). In tight profile (`03:26`–`03:35`), a **single glistening translucent droplet/cold sweat bead forms at her temple/hairline and slides slowly down her cheek** as her eyes stay wide and fixed. Mari notices with sudden alarm (`ララ……?` -> `ララ?`). Lara closes her eyes, inhales shakily, forces a polite smile (`大丈夫よ ごめんなさい / ちょっと 眠くなっちゃった……`), stands up stiffly, and exits through the sliding fusuma door, leaving Mari seated alone exhaling an anxious, unsettled breath (`03:43`–`03:45`).
- **Audio & Performance (`CAV`, `TXT` Cues 20–45):**
  - Playful pizzicato strings/woodwinds underscore the banner reveal and rival-footage conversation, then **cut abruptly to dead room silence** at `03:22`–`03:23` the moment Mari detects something wrong with Lara.
  - Mari's `……嬉しいわ` (`02:44`–`02:46`) lands dry deadpan comedy while conveying genuine unguarded appreciation. Her `それでも私が勝つけどな` (`03:03`–`03:05`) is calm, unboastful certainty—not bravado.
  - Lara's `こわくないの?` (`03:15`–`03:17`) shifts abruptly from curious chat into quiet, vulnerable dread, foreshadowing her later breakdown (`こわいに決まってるでしょ!!`). Her `ちょっと 眠くなっちゃった……` is noticeably drained, thin, and breathy.

### `E08-OBS-004` | `03:46`–`06:10` | Roadside Intercept by Lisa, Sunset Villa Confrontation, Gachapon Irony & Bedroom Confrontation with Grace (`CAV`, `TXT` Cues 46–80)
- **Visual (`CAV`):**
  - `03:46`–`04:14`: Mari jogs along the lakeside avenue in ponytail and wireless earbuds. A dark-blue vintage sedan (`滋賀305 ん・・99`) pulls up and double-honks (`03:52`–`03:53`). Mari removes her earbuds as the window descends, revealing **Lisa** (long royal-blue hair, sharp amber-green eyes) in the front passenger seat and a masked young male driver (black face mask, green-and-white track jacket) who exits silently to open the rear door (`04:08`). Lisa introduces herself (`初めまして 大津茉里 / 私はリサ ララの 姉よ`).
  - `04:15`–`05:43`: Cut to overgrown lakeside hillside path (`04:15`) -> two-story modern hillside villa bathed in deep sunset amber (`04:17`–`04:19`) -> wall pendulum clock ticking steadily (`04:20`–`04:22`). Inside (`04:24`–`04:44`), Mari and Lisa face each other across a round table centered by an ornate **golden samovar**, while the masked aide stands guard hands clasped behind his back near the glass terrace doors (an `アイスクリーム` freezer chest sits against the left wall).
  - `04:45`–`05:01`: As Lisa explains Lara's "mission" (`特別なプリンセスよ / その光で私たち人魚を救う使命がある`), exterior shots reveal the **vertical dark fish/monolith hovering motionless above sunset Lake Biwa** (`04:45`–`04:55`).
  - `05:05`–`05:23`: As Lisa reveals the potion's expiration and fatal foaming consequence (`期限を過ぎると……あの子はたちまち泡となり / 死んで しまう……`), the film **juxtaposes bright daytime fluorescent gachapon machines** (`05:10`–`05:19`) where Lara and Luka crouch warmly shoulder-to-shoulder retrieving a red-and-clear capsule containing a grey **ancient fish / coelacanth figurine** (`05:17`–`05:19`).
  - `05:24`–`05:42`: Back in fiery crimson sunset backlight (`05:20`–`05:31`), Mari gasps silently (`05:27`) when Lisa asks `ララの身体に……異変はない?`. The masked aide brings a gold-trimmed tray holding **three blue-liquid glass vials**, folded white cloth, and a **business card** (`潮見 リサ`; 1080p still verification pending).
  - `05:43`–`05:57`: Night drive home in the backseat of the sedan; intercut with half-moon (`05:47`) and Lara walking a bicycle happily beside Luka past the church next to the Ōtsu house (`05:48`–`05:54`), dissolving to Mari's somber reflection in the car window.
  - `05:58`–`06:10`: Mari yanks the bedroom pull-cord (`05:58`–`05:59`), rushes to Grace's tank (`ゴンちゃん! / ララが……ララが泡になるって……そんなんうそやんな`). Grace lifts off the blue whale figurine inside the tank (`06:09`–`06:10`), confirming the truth by asking only `……誰から 聞いた`.
- **Audio & Performance (`CAV`, `TXT` Cues 46–80):**
  - Rhythmic dry **pendulum clock tick-tock** (`04:15`–`04:44`) establishes austere, suffocating formality in Lisa's villa before giving way to outdoor evening cicadas (`04:45`–`05:01`) and tense percussive/plucked string underscore (`05:05`–`05:57`).
  - **Vocal portrait of Lisa:** Low, polished, unhurried, regal alto—virtually devoid of raised volume yet exerting intense social authority; her slight quiet breath before `死んで しまう……` (`05:17`–`05:19`) and `一時しのぎでしかないわ……` (`05:44`–`05:47`) gives her fatalism a grave, almost mournful heaviness rather than cartoonish cruelty.
  - Mari addresses Lisa with guarded polite Kansai (`ホンマにララのお姉さんなんですか？`), refuses to hand Lara over (`別に……ララに直接言ったらどうですか?`), and loses all athletic composure once the mortality deadline lands—her voice cracking with ragged, breathless panic at Grace's tank (`05:59`–`06:08`).

---

## 3. Principal Direct Observation Log — Part 2 (`06:00`–`12:10`, `E08_seg2`)

- **Overlap Handoff Verification (`06:00`–`06:10`):** Verified continuous frame/audio alignment across `E08_seg1` (`06:00`–`06:10`) and `E08_seg2` (`00:00`–`00:10`) at Grace's aquarium (`ゴンちゃん!` -> `……誰から 聞いた`, with Mari's sharp choked gasp at `06:11`–`06:13`).

### `E08-OBS-005` | `06:14`–`06:40` | Balcony Ladybug Messages & Lara Following Mari (`CAV`, `TXT` Cue 81)
- **Visual (`CAV`):**
  - `06:14`–`06:33`: Night balcony lit by warm table lantern; Lara sits inspecting her smartphone. Chat log with `ルカ` displays prior exchange (`たぬきが見えるわ` `12:05` / `どのたぬき？` `12:07` / `音声通話 3:24` `12:11`), new text `アトリエにてんとう虫が出た！` (`19:23`), photo of a red ladybug on a wall (`19:23`), and `てんとう虫ってわかる？` (`19:24`). Lara types `今度私にも見せて` (`19:25`) slowly one character/kana at a time.
  - `06:33`–`06:38`: Hearing the front door downstairs, Lara leans over the balcony and watches Mari walk out into the night street.
- **Audio (`CAV`, `TXT` Cue 81):**
  - Sparse ambient underscore; **smartphone screen-reader / text-to-speech accessibility voice** reads Luka's incoming chat messages aloud (`アトリエにてんとう虫が出た`, `てんとう虫ってわかる？`, `06:19`–`06:24`)—a notable everyday-literacy accommodation detail for Lara (uncaptioned in ABEMA SRT; 1080p chat text verification pending). Lara murmurs `……今度 私にも見せて` softly as she sends her reply (`06:28`–`06:31`).

### `E08-OBS-006` | `06:38`–`10:03` | Night Lakeside Embankment — Confrontation, Collapse, Lap-Care, Forced Dismissal & Mutual Breakdown (`CAV`, `TXT` Cues 82–140)
- **Visual (`CAV`):**
  - `06:38`–`07:14`: Rippling purple, pink, and green light streaks across dark Lake Biwa. Mari stands facing the water with her back turned; Lara walks up behind her under a warm overhead light cone (`ねえ まり / 明日の試合 ルカも見に行きたいって言っててね……`). Mari keeps her back turned while confronting Lara (`あんたのお姉ちゃんに 会ったで / もうすぐ泡になって消えるって……ゴンちゃんも そう言ってた / ……なんで……言ってくれへんかったん`). Lara stammers (`だっ……`), sways, clutches at air/chest, and **collapses out of frame (`07:11`–`07:13`)**; Mari spins around (`07:12`) as the screen cuts to black on Mari's scream `ララ！`.
  - `07:15`–`07:36`: **Flashback insert (`07:15`–`07:36`):** Warm wall lantern above Lisa's villa doors; Lisa faces Mari outside at dusk/night (`ララはきっと……まだ地上の世界をおそれている…… / あの子が人間と本当の愛を見つけることなんてできるわけがないの…… / だから お願い / ララを 私たちの元へ 返して……`), eyes locked intensely on Mari (`07:30`–`07:32`).
  - `07:37`–`08:15`: Dissolve back to the concrete bridge underpass (`07:38`–`07:45`): **Lara lies stretched on the stone embankment wall with her head cradled directly in Mari's lap**, Mari's left hand gently steadying Lara's crown and right hand resting protectively beside Lara's red braid. Lara wakes (`……ララ` / `……まり……`), sits up breathing hard; beside Mari's knee rests the unfolded white cloth holding **three blue vials—one uncapped and emptied** (`07:54`–`08:00`). Mari apologizes softly (`ごめん……あんたにこれ 飲ませた……`), and Lara offers a warm, relieved smile (`すごく 楽になったみたい ありがとう……`).
  - `08:08`–`08:47`: Brief flashback still of Lisa's villa table (`ただし これは一時しのぎでしかないわ……`, `08:09`–`08:12`). Mari hardens her jaw in profile (`……本当の 愛…… / あんたは見つかるって……思う……?`). Cut to a **malfunctioning flickering square streetlamp** (`08:25`–`08:33`) as Lara quietly answers `……思っているわ` and Mari presses `人間と結ばれた人魚なんて いないって聞いた……それでも?`. Lara puts on a tight, over-cheerful closed-eye smile (`私 大丈夫 / 明日にはもっと元気になるわっ`, `08:40`–`08:45`).
  - `08:48`–`10:03`: **Climax of the lakeside confrontation:**
    - Mari turns away, clenches her expression, and tells Lara: `あんた……もう……お姉のとこ 帰りっ` (`08:48`–`08:51`).
    - **Key compositional blocking (`08:53`–`09:02`):** High wide shot bisected vertically by a rust-toned lamp pole—Mari stands in the bright circular pool of streetlamp light facing away toward the dark lake, while Lara sits isolated in cool shadow on the concrete ledge behind her (`……どうして！？` / `このままじゃ あかん` / `何言ってるの そんなのムリよ!`).
    - When Lara asks if Lisa said something (`お姉ちゃんに何か 言われた?`), Mari cuts across (`関係ない`). Lara pleads (`確かに たくさん迷惑かけてるかもしれないけど / ここにいさせて`). Mari snaps around shouting (`何で……平気なフリすんねん！`), triggering an escalating overlapping shouting match (`フリなんてしてない！` / `ウソ……` / `ウソじゃないっ` / `じゃあ 何やねん / その顔っ`) punctuated by **matching extreme eye-only close-ups (`09:17`–`09:24`)** showing Mari's blazing fury and Lara's wide eyes with a bead of sweat trembling at her cheek.
    - Cut back to the **rapidly flickering streetlamp** (`09:25`–`09:40`) while Lara desperately catalogues her mundane daily plans (`私は明日もここにいるのっ / お布団をたたんで着替えたら あなたの試合を見に行くっ！ / アンデケンでもまた 働くし…… / 洗濯だって 手伝うわ……！ / ルカとももっともっと 仲良くっ……なって…… / そして……それで…… / 私には……いつかっ……本当の 愛が……!!`).
    - Profile close-up (`09:41`–`09:47`): Lara's bravado collapses completely—flushed, jaw quivering, breath breaking—until she hunches forward in the wide dark lakeside frame and **screams out her repressed terror (`09:47`–`09:50`):** `こわいに決まってるでしょ!!`.
    - Close-up on Mari (`09:51`–`09:55`): lips trembling, eyes lowered and shining with held-back tears. Cut to the half-moon (`09:56`–`09:58`), fading to black (`09:59`–`10:02`), as Mari confesses in a cracked, tearful whisper: `私……あんたに 死んでほしく…… / ない` (`09:56`–`10:01`).
- **Audio & Performance (`CAV`, `TXT` Cues 82–140; targeted lossless inspection pending on `E08_wav2`):**
  - Sparse somber piano enters under the flashback (`07:15`) and builds into pulsing low-register strings/piano ostinato through the argument (`08:15`–`09:49`), stopping cleanly on Lara's shriek (`09:50`) to leave solitary sparse piano notes beneath Mari's tearful confession (`09:51`–`10:02`).
  - **Electrical lamp flicker hum/click** (`08:25`–`08:33`, `09:25`–`09:40`) punctuates Lara's fragile self-persuasion.
  - **Extraordinary vocal performances by both leads:** Lara's escalation from forced brightness (`明日にはもっと元気になるわっ`) through breathless, accelerating, tear-choked recitation of ordinary chores (`お布団をたたんで……洗濯だって……`) to the raw, hoarse, breaking scream `こわいに決まってるでしょ!!` demolishes her own cheerful facade. Mari's shift from clenched anger (`平気なフリすんねん！`) to the broken, sob-hitched `ない` (`10:00`–`10:01`) explicitly reveals that her dismissal (`お姉のとこ 帰りっ`) was driven by panic over losing Lara to death, not rejection or irritation.

### `E08-OBS-007` | `10:03`–`12:10` | Morning After — Folded Futon & Farewell Note, Lara Taken to Lisa's Villa, Tournament Day 1 & Day 2 Victories (`CAV`, `TXT` Cues 141–165)
- **Visual (`CAV`):**
  - `10:03`–`10:14`: Blue dawn bedroom; Grace's aquarium filter bubbles audibly. Mari sits up alone in bed and sees Lara's neatly folded futon stack topped with **a folded paper letter and Lara's smartphone** (exact inspection pending on `E08_ref_futon_note_10m12.jpg`).
  - `10:15`–`10:23`: Daytime lakeside road; Lara sits silent in the backseat of Lisa's dark-blue sedan gazing up at the **dark floating fish/monolith** suspended in the blue sky (`10:18`) as the masked aide shuts the car door (`10:19`–`10:22`).
  - `10:24`–`10:37`: Exterior of **`東近江市能登川アリーナ`** (Higashiōmi City Notogawa Arena) with poster `第22回 全国 U-18 ジュニアボクシング大会` (`8月21・22・23日`). Bell sounds (`10:26`); on-screen title **`8月21日 大会一日目`** (`10:27`–`10:30`). Mari fights sharply in red headgear/gloves; in the stands, Shōya and Makoto display **Lara's handmade `近江の稲妻` coral-and-fish banner** (`10:35`–`10:37`).
  - `10:37`–`10:48`: Quiet cicada afternoon at Lisa's villa; Lara stands expressionless beside Lisa at the glass window. Cut to Luka alone on a lakeside park bench (`10:43`–`10:48`, beverage carton beside him), sighing deeply while looking at his phone chat with `ララ` (`しばらく会えない` `7:21`; his unanswered replies `てんとう虫見にこーへんの！？` `9:03` and `また連絡して😎` `12:20`; 1080p still verification pending).
  - `10:49`–`11:11`: Evening dinner at the Ōtsu kitchen table; Lara's unfolded handwritten farewell letter lies on the table (`10:51`–`10:54`; verbatim transcription pending on `E08_ref_letter_10m53.jpg`). Makoto, Shōya, Kōta, and Mari discuss Lara's sudden departure; Mari answers Kōta and Makoto curtly (`ムリ スマホ置いてった`, `……知らん`) while staring down at her grilled fish plate.
  - `11:11`–`11:29`: **Formal match-cut meal contrast (`11:10` -> `11:12`):** From the homey, half-eaten grilled fish dinner at the Ōtsu family table directly to an untouched luxury lacquer tray at Lisa's villa (whole red sea bream sashimi, bamboo-leaf wrap, miso soup, and a `スーパーバニラ` ice-cream cup). Wide symmetrical shot (`11:25`–`11:28`) places Lisa and Lara at opposite ends of a cold, sparse table; Lara answers Lisa's reassurance (`これでしばらくは持つ……`) in a small, compliant, joyless whisper (`うん…… / ありがとう……`).
  - `11:29`–`11:57`: Fade to black -> **`8月22日 大会二日目`** (`11:30`–`11:32`), scoreboard `HIGASHI IZUMO / Hiratsuka Chiharu` (blue) vs `ZEZE MINAMI / Otsu Mari` (red). Referee calls `ボックス!`. Dynamic punch exchange; coach and corner teammate yell encouragement (`相手の動き よう見ろ！ / いけ！前へ前へ！`); Shōya shoots photos beside Makoto above Lara's banner (`11:38`–`11:39`). Mari lands a clean strike, white flash, referee raises Mari's hand (`赤コーナー 大津茉里 滋賀県膳所南`, `11:45`–`11:51`). **Crucial facial beat (`11:48`–`11:50`):** Mari's expression as her victory is announced is completely blank and unsmiling—mechanically winning while emotionally hollowed out. Bracket board (`11:51`–`11:52`; verbatim check pending on `E08_ref_bracket2_11m51.jpg`) shows `大津 茉里` advancing to face `福知山 誉` in the final. Shōya beams (`明日 決勝やで……!`); in the backlit arena doorway (`11:56`–`11:57`), the tanned undercut-blond finalist drinks silently, sizing up the hall.
  - `11:58`–`12:10`: Night terrace at Lisa's villa overlooking Lake Biwa and the dark island (`11:58`–`12:10`): Lisa stands beside Lara speaking solemnly of their sleeping father (`お父さまたちは まだ眠り続けている / 忌まわしき魔女が作り上げた あの棲家で……`).
- **Audio (`CAV`, `TXT` Cues 141–165):**
  - Gentle acoustic guitar/strings underscore the post-departure loneliness across Luka's bench, the Ōtsu dinner, and Lisa's villa meal, contrasted with crisp ring bell, punch thuds, crowd roar, and PA announcement (`10:26`–`10:36`, `11:30`–`11:51`).
  - Mari's vocal flatness at dinner (`ムリ スマホ置いてった`, `……知らん`) contrasts sharply with her tearful warmth the previous night, signaling emotional shutdown after letting Lara go.

---

## 4. Principal Direct Observation Log — Part 3 (`12:00`–`18:10`, `E08_seg3`)

- **Overlap Handoff Verification (`12:00`–`12:10`):** Verified continuous alignment across `E08_seg2` (`06:00`–`06:10`) and `E08_seg3` (`00:00`–`00:10`) on the night island panorama and Lisa's balcony monologue (`お父さまたちは まだ眠り続けている / 忌まわしき魔女が作り上げた あの棲家で……`).

### `E08-OBS-008` | `12:00`–`12:51` | Villa Balcony Interrogation, Cracked Mirror Dissolve & Mari–Grace Bedroom Exchange (`CAV`, `TXT` Cues 164–174)
- **Visual (`CAV`):**
  - `12:00`–`12:27`: Dark Lake Biwa island view -> Lisa and Lara side-by-side on the villa balcony. Lisa probes sharply (`魔女と居たのね / ……言えない理由があるのかしら?`); Lara stays rigid and silent in side profile. Lisa steps back inside the glass door and turns with icy determination (`ララ / 安心して…… / もう邪魔は させない!`, `12:21`–`12:27`).
  - `12:25`–`12:34`: **Visual transition:** Cut to a **cracked arched mirror** (radial impact spiderweb at upper center, `12:25`–`12:27`) dissolving into Mari's bedroom mirror reflecting framed certificates and curtains, panning to Grace's tank with the purple amethyst crystal standing directly beside it (`12:32`–`12:34`).
  - `12:34`–`12:47`: Grace mutters grimly (`……リサめ……`). Mari lies flat on her back on bed next to her blue catfish plushie staring up at the ceiling (`いつもみたいに 連れ戻せとか 言わんのやな`). When Grace asks `……そう 言ってほしいのか?`, Mari flips abruptly onto her stomach burying her face into the pillow (`……ちゃう`, `12:44`–`12:46`).
  - `12:47`–`12:51`: Exterior cut to Lara standing isolated on a small upper balcony of Lisa's villa clutching her chest in the dark.
- **Audio & Performance (`CAV`, `TXT` Cues 164–174):**
  - Delicate, melancholy harp/piano arpeggio underscores both households in parallel. Grace's `……リサめ……` carries sharp, dry irritation; her gently probing `……そう 言ってほしいのか?` shows perceptive restraint toward Mari's hurt. Mari's `……ちゃう` drops abruptly into muffled embarrassment and frustration as she rolls face-down into the pillow.

### `E08-OBS-009` | `12:52`–`13:29` | Tournament Day 3 (Finals) Ferry Crossing, Subterranean Giant-Clam Sanctum & Graphic-Match Hand Dissolve (`CAV`, `TXT` Cues 175–180)
- **Visual (`CAV`):**
  - `12:52`–`12:57`: Bright daytime Lake Biwa; white sightseeing ferry crosses toward an island under title **`8月23日 大会三日目 決勝`**. Lisa, Lara, and the masked aide sit quietly inside the cabin.
  - `12:58`–`13:27`: Overgrown wooded island path -> concrete underground hatch partially draped in blue tarp (`12:58`–`12:59`) -> cavernous blue-green subterranean dome lined with **dozens of huge closed ribbed green giant-clam shells**. Lara kneels and rests her bare right palm gently on a closed clam (`13:00`–`13:02`) beside a central glowing open pearl-lined clam (`13:04`–`13:10`). Lisa stands over her reciting royal orthodoxy (`プリンセスたちは 古くから……わたしたち海の世界への深い愛によって光を生んできた……例外は 無いわ` -> brief dark-screen vision of the glowing underwater palace spire `13:11`–`13:16` -> `その光さえ芽生えれば お父さま達は救われる / そして あなた自身も 泡にならずに済むの……`), then withdraws (`好きなだけ 居ていいわ`).
  - **Key formal graphic match (`13:24` -> `13:29`):** Close-up of Lara's right palm pressed against the ribbed green clam shell **dissolves directly into Mari's right palm resting on the green-painted character `の` of Lara's `近江の稲妻` banner** folded inside the back of the Ōtsu minivan—visually linking the two separated protagonists across touch and color.
- **Audio (`CAV`, `TXT` Cues 175–180):**
  - Low diesel ferry hum -> outdoor cicadas -> cavernous echoing subterranean resonance. Lisa's voice takes on solemn ceremonial resonance inside the dome, emphasizing inherited duty (`例外は 無いわ`) while subtly softening on `好きなだけ 居ていいわ`.

### `E08-OBS-010` | `13:30`–`14:15` | Morning Departure & Luka Confronts Mari Under the Bridge (`CAV`, `TXT` Cues 181–200)
- **Visual (`CAV`):**
  - `13:31`–`13:37`: Outside the Ōtsu home, Shōya loads the yellow minivan (`今日も はりきって応援するで!` -> Mari: flat `うん……`). Luka pedals up hurriedly on his bicycle, winded (`13:36`–`13:37`).
  - `13:38`–`14:15`: Walking under the concrete lakeside bridge (`花火、たき火等 火の使用禁止` sign on pillar), Luka questions Mari repeatedly (`え！ここにもいーひんの？ で 今はどこにおるん?` / `連絡は？` / `突然すぎるわ 心配やないの?`). Mari keeps walking stiffly (`……知らん` / `取ってへん` / `とにかく……ララはもう帰ってこーへん` / `うっさい`). At a lakeside park bench (`14:00`–`14:14`), Luka steps squarely in front of her (`ケンカでもしたん? 何も知らんなんて 絶対おかしいやん`). Mari snaps loudly (`知らん…… / 知らんねん 人魚のことなんか 分からん！`, `14:04`–`14:11`) and strides away as Luka calls after her (`ちょ / 冷たない？`). Tight close-up on Mari (`14:13`–`14:15`): eyes narrowed and taut with self-directed distress after her harsh deflection.
- **Audio & Performance (`CAV`, `TXT` Cues 181–200):**
  - Dry daytime ambient sound (footsteps on stone/gravel, faint lake air) with zero music—making Mari's defensive outburst (`知らんねん 人魚のことなんか 分からん！`) feel exposed and raw. Luka's vocal delivery departs significantly from his earlier placid softness, rising into genuine alarmed urgency (`えー？`, `絶対おかしいやん`, `冷たない？`)—confirming deep active concern for Lara rather than passive detachment.

### `E08-OBS-011` | `14:16`–`15:00` | Lara's Existential Crisis in the Clam Dome & Masked Aide's Quiet Watch (`CAV`, `TXT` Cues 201–206)
- **Visual (`CAV`):**
  - `14:16`–`14:52`: Alone in the dark dome, Lara curls up hugging her knees inside the glowing open central clam shell (`14:16`–`14:24`). Over rapid overlapping memory flashes (`14:25`–`14:43`)—Rowan's underwater throne/moon-crest forehead (`14:26`–`14:28`), the E01 balcony dagger scene with the Prince (`14:29`–`14:30`), sunset lakeside monolith with Lisa (`14:31`–`14:33`), E07 fireworks beside Luka (`14:34`–`14:36`), and Grace's dark witch lips with glowing blue neck runes (`14:40`–`14:42`)—Lara drops her bangs over her eyes in tight close-up (`14:37`–`14:46`).
  - Overhead vertical shot (`14:47`–`14:52`) isolates tiny curled-up Lara inside the glowing circular shell ringed by sleeping clams (`私って……なんなの?`).
  - `14:53`–`14:57`: Cut to a violet-lit underground security corridor with an iron grille gate: the **masked young aide** stands outside hands clasped behind his back, looks up quietly, and closes his eyes (`14:55`–`14:57`).
- **Audio & Performance (`CAV`, `TXT` Cues 201–206; lossless re-inspection pending on `E08_wav3`):**
  - Mournful solo cello/strings (`14:16`–`15:00`) weave underneath a **layered polyphonic echo-montage** of competing voices (Rowan's deep disdain, Lara's own past confession & warmth line, Lisa's disbelief, Grace's imperative `本当の愛を探せ ララ`), culminating in Lara's tiny, hollow, defeated whisper `私って……なんなの?` (`14:49`–`14:52`).

### `E08-OBS-012` | `14:58`–`17:22` | Sunset Finals Opening, Coach's Challenge & Ferry-to-Arena Video Call with Luka (`CAV`, `TXT` Cues 207–253)
- **Visual (`CAV`):**
  - `14:58`–`15:04`: Sunset exterior of `東近江市能登川アリーナ`; scoreboard **`Round 1 | BUNEI / Fukuchiyama Homare | ZEZE MINAMI / Otsu Mari`**; PA announces the high school girls' bantamweight final (`高校女子バンタム級決勝戦を行います`).
  - `15:04`–`15:25`: Return ferry crossing golden-orange sunset Lake Biwa (`15:04`–`15:09`). While Lisa and the masked aide sit inside the cabin, Lara stands on the open rear deck staring across the water (`15:10`–`15:14`). Beside her, an older fisherman (`SAKANA` cap, tackle box & rod case) shouts into his smartphone (`ええなに！？風の音でなんも聞こえへんわ！ おう いま船乗って帰ってるところやで！`). Watching him sparks an urgent idea on Lara's face (`15:23`–`15:25`).
  - `15:26`–`15:48`: Arena backstage tunnel (`15:26`–`15:48`): Mari in red headgear stands distracted while Homare warms up in blue. The coach challenges her (`……大津 / ……リングは 戦うって決めた奴が 上がるもんや / ……お前 今 全然そんな顔ちゃうで`). Mari immediately snaps into fierce combat focus (`気のせいです / ボコボコに してきます`, `15:41`–`15:44`), drawing an exasperated reprimand from the ponytail teammate (`一年に何言うてるんですか!`) and an approving smirk from the coach (`やる気なったやないか`).
  - `15:49`–`17:22`: In the upper balcony of Notogawa Arena, **Luka** checks his phone (`15:51`–`15:55`) and answers a call from **Lara using the fisherman's borrowed smartphone** on the ferry stern (`15:59`–`16:07`, holding Luka's handwritten paper slip `秋月 ルカ / 080-6851-...` over her pouch; verification pending on `E08_ref_slip_16m03.jpg`, while the fisherman walks smiling past Lisa & the masked aide inside).
  - Over howling wind and ferry engine roar, Lara shouts through tears (`私 今 船の上にいるの / 私 ルカともう会えないかもしれない / だから……もう会えないって！ / 何も分からなくなっちゃった……私……何の ために……私は……`, `16:10`–`16:43`, clear tears sliding off her chin at `16:31`–`16:45`).
  - **Crucial audio bridge (`16:42`–`16:57`):** Through Luka's phone line, the arena PA rings out (`続きまして高校女子バンタム級決勝戦を始めます / 赤コーナー膳所南高等学校大津茉里 / 青コーナー文英高等学校福知山誉`). Lara gasps (`茉里の……試合……?`). Luka admits softly (`ララがくる思って来てもうた`) and **switches to split-screen video call (`16:57`–`17:02`)** aiming his camera at the illuminated boxing ring (`ほら 画面みて！なんか はじまりそうやで！`).
  - Watching Mari receive center-ring instructions from the female referee (`17:03`–`17:11`), Lara leans over the railing weeping as Luka shouts earnestly (`ララ！ こーへんの！？ / どうしたいん！？ほんまは！`, `17:08`–`17:14`). Lisa spots Lara through the cabin window (`17:16`–`17:17`). The finals bell rings (`17:19`) as Mari launches forward, and Lara raises her streaming face crying out **`私は……！`** (`17:20`–`17:21`).
- **Audio & Performance (`CAV`, `TXT` Cues 207–253; lossless re-inspection pending on `E08_wav4`):**
  - Masterful acoustic layering: telephone-filtered speech cuts alternately between Lara's noisy wind-swept stern perspective and Luka's echoing arena perspective, with the distant PA announcement bleeding through the call to trigger Lara's pivot from despair to action.
  - Luka's delivery shifts to ardent, direct emotional honesty (`心配したんやで`, `ララがくる思って来てもうた`, `どうしたいん！？ほんまは！`), pressing Lara to voice her own authentic desire rather than anyone else's script.

### `E08-OBS-013` | `17:22`–`18:10` | Starlight Flash, Monolith Plunge & Ferry-Grounding Surge Wave (`CAV`, `TXT` Cues 254–261)
- **Visual (`CAV`):**
  - `17:21`–`17:22`: Instantaneous blinding prismatic 8-point starlight flash on solid black (`17:21`–`17:22`) right on Lara's cry `私は……！`.
  - `17:22`–`17:44`: High in the crimson sunset sky, the giant dark **fish-shaped monolith** shifts/cracks open its central orb/seam and plunges vertically downward toward Lake Biwa, carving a massive concentric whirlpool (`17:28`–`17:29`, 1080p still verification pending on `E08_ref_monolith_wave_17m28.jpg`). Lisa stumbles inside the lurching cabin (`17:30`–`17:31`) as a colossal **golden sunset wave** lifts the ferry (`17:32`–`17:36`) and washes it smoothly onto the sandy lakeshore (`17:41`–`17:45`).
  - `17:45`–`18:10`: Lisa bursts onto the stern deck yelling `ララ!` while the masked aide stands behind her. Intercut with Mari trading ferocious punches with Homare in the ring (`17:48`–`17:51`), Lara faces the shore calmly and announces `私は……地上の世界へ 戻る……`. Lisa loses her aristocratic composure for the first time, snapping angrily (`……何も分かってない……人間なんかと愛を結ぶなんて……無理なの!`, `17:54`–`18:00`, green jewel ring prominent on her hand bracing the bulkhead).
- **Audio (`CAV`, `TXT` Cues 254–261; lossless re-inspection pending on `E08_wav4`):**
  - Crystalline chime/flash impact (`17:21`–`17:22`) -> cavernous bass roar, rushing wind, crashing surge wave, hull creaks, and lapping surf as the ferry grounds (`17:22`–`17:44`). Lisa's vocal composure fractures completely on `無理なの!` (`17:58`–`17:59`), revealing sharp desperation beneath her polished authority.

---

## 5. Principal Direct Observation Log — Part 4 (`18:00`–`24:01`, `E08_seg4`)

- **Overlap Handoff Verification (`18:00`–`18:10`):** Verified continuous frame/audio alignment across `E08_seg3` (`06:00`–`06:10`) and `E08_seg4` (`00:00`–`00:10`) during Lara's sunset ferry-deck manifesto (`無理 かもしれない……それが…… / わたしもこわかった / でも……こわくても……`).

### `E08-OBS-014` | `18:00`–`18:46` | Lara's Manifesto of Terrestrial Light, Luka's Sprint & Cross-Cut Championship Bout (`CAV`, `TXT` Cues 259–271)
- **Visual (`CAV`):**
  - `18:00`–`18:46`: Golden sunset rays flare behind Lara on the stern deck as she answers Lisa (`無理 かもしれない……それが…… / わたしもこわかった / でも……こわくても…… / 私の手を 引いてくれる人が いて……`), while Lisa glares shaken (`18:07`, `18:33`–`18:34`).
  - Cross-cut with Mari trading heavy close-quarters punches with Homare in the arena (`18:14`–`18:19`, `18:35`–`18:40`), **Luka bolting out of the arena entrance running along the sunset road phone still at his ear** (`18:20`–`18:23`, `18:41`–`18:42`), and a brief three-shot memory montage (`18:27`–`18:30`): Mari & friends by the riverside bench, Makoto/colleague teasing Lara with a fork-held sausage at the café, and the five-person Ōtsu family dinner table.
  - Close-up on Lara's star-shaped hair ornament (`18:31`–`18:32`) -> blazing tearful eyes turning back toward Lisa (`18:43`–`18:45`): `この 地上に……この地上にこそ 光を感じるの……! / だから こわくても……！ / 私……止まらない！！`.
- **Audio & Performance (`CAV`, `TXT` Cues 259–271):**
  - Sweeping emotional orchestral/choral-pad theme enters right at `18:00` and builds steadily across the cross-cut speeches, boxing blows, and running footsteps. Lara's voice moves from soft, unguarded honesty (`わたしもこわかった`) to resonant, unwavering self-authorship (`この地上にこそ 光を感じるの……! / 私……止まらない！！`)—directly echoing Mari's ethos without denying her own fear.

### `E08-OBS-015` | `18:46`–`20:09` | Round 3 Crisis, Lara's Arrival in the Arena & Mari's Tearful Victory Comeback (`CAV`, `TXT` Cues 272–291)
- **Visual (`CAV`):**
  - `18:46`–`19:22`: Round 3 bell rings (`18:46`). Homare pressures Mari relentlessly with sharp hooks and jabs (`18:48`–`19:03`), pushing Mari into tight defensive shell (`あかん！ / 嫌や！！ / ……負けたくない！`) intercut with teammates cheering (`負けんなー`), Lara's `近江の稲妻` banner (`18:59`–`19:01`), and a brief flash of Lara's tear-stained profile (`19:02`).
  - At `19:04`, Homare lands a devastating clean punch snapping Mari's head back in a spray of sweat; blinding white flash (`19:06`) -> dizzy, blurred low-angle POV of Homare advancing beneath glaring overhead spotlights (`19:07`–`19:15`) -> Mari swaying half-conscious (`……あ あかん……`, `19:16`–`19:18`) and slumping heavily against the red corner turnbuckle (`19:21`–`19:22`) as Shōya & Kōta shout `まりっ` (`19:24`).
  - `19:19`–`19:40`: **Turning point:** At `19:19`, a hand slides open the arena door! Looking up through the ropes (`19:28`–`19:30`), Mari spots a distant figure standing in the bright doorway—**Lara**, doubled over panting (`19:31`–`19:35`, scoreboard confirms `Round 3`), sweat rolling off her chin before she lifts her flushed face and beams a radiant, tear-bright smile straight at Mari (`19:36`–`19:40`).
  - `19:40`–`19:50`: Cut to Mari's red boxing boots on the blue ring canvas (`19:40`–`19:42`)—**tears splash down onto the canvas between her feet**. Mari raises her streaming, scrunched face (`なんで…… / 言うこと 聞かんねん……`, `19:43`–`19:47`). Homare snaps bewildered/furious (`なんやねん その顔っ`, `19:48`–`19:50`) and swings.
  - `19:51`–`20:09`: Mari explodes off the corner in an unstoppable counter-combination (`シュ シュ シュ`, `19:51`–`19:54`), Kōta/Shōya/Makoto erupt cheering behind Lara's banner (`そうやマリー / マリー`), coach & teammate stare stunned (`19:56`–`19:58`), and on the upper balcony (`19:59`–`20:00`) **Luka arrives breathless leaning on his knees right beside smiling Lara**. Mari drives forward weeping and smiling fiercely (`20:01`–`20:05`, `あっ！！`), throwing a decisive finishing blow as glowing sweat/tear droplets hang suspended in midair (`20:06`–`20:08`) and dissolve into blinding white light (`20:09`).
- **Audio & Performance (`CAV`, `TXT` Cues 272–291; lossless re-inspection pending on `E08_wav5`):**
  - Muffled underwater/ring-out acoustic filter drops over the soundtrack right after Homare's knockdown blow (`19:06`–`19:22`), placing the viewer directly inside Mari's concussed, fading sensory world.
  - When Lara appears panting in the doorway (`19:25`–`19:39`), the arena roars recede to pure heavy breathing and the crystalline splash of a single sweat/tear drop (`19:36`–`19:37`).
  - Mari's `なんで…… / 言うこと 聞かんねん……` (`19:43`–`19:47`) is delivered in a raw, sob-choked Kansai shout—turning her night-embankment command (`お姉のとこ 帰りっ`) inside out into overwhelmed gratitude and release that Lara defied her to come back. Homare's `なんやねん その顔っ` (`19:48`–`19:50`) delivers sharp gritty Kansai-ben intensity, establishing her as a vivid, proud rival even in brief screen time.

### `E08-OBS-016` | `20:10`–`20:46` | Snowfall Hospital Flashback — Mari's Dying Mother & Shōya (`CAV`, `TXT` Cues 292–301)
- **Visual (`CAV`):**
  - `20:10`–`20:14`: White light dissolves seamlessly into quiet falling snow against a pale winter sky.
  - `20:15`–`20:46`: Cool-toned hospital room; young Mari (in dark track jacket) sleeps face-down across the hospital bed beside a pair of **small silver scissors** resting on the white sheet (`20:15`–`20:19`). Mari's mother (short-cropped hair, blue hospital yukata/gown) sits propped against pillows smiling gently toward Shōya seated at her bedside (`茉里は強いわ / そういう風に 育てすぎたんかな / 茉里はきっと……一人でも生きていけるくらい強い子になるな / でも / それでも…… / 横に並んで同じ方を見てくれる人が…… / きっといる`).
  - At `20:40`–`20:45`, Shōya stands quietly and wraps his arms around her head and shoulders, pulling her gently against his chest (`ああ……`) as snow continues falling outside the window and the scene fades to black.
- **Audio & Performance (`CAV`, `TXT` Cues 292–301; lossless re-inspection pending on `E08_wav6`):**
  - Gentle, intimate solo piano accompanies the entire hospital memory. Mari's mother speaks in warm, unhurried, tenderly weakened Kansai-ben; Shōya's soft `うん` and quietly trembling `ああ……` (`20:42`–`20:44`) reveal profound restrained grief beneath his usual jovial domestic demeanor. Directly anchors the thematic bridge between Mari's self-sufficient toughness and Lara standing beside her.

### `E08-OBS-017` | `20:47`–`21:06` | Sunset Van Ride Home — Identical Sleeping Faces (`CAV`, `TXT` Cues 302–305)
- **Visual (`CAV`):**
  - `20:47`–`21:06`: Golden-orange sunset drive along Lake Biwa in the Ōtsu yellow minivan; Shōya drives smiling subtly. Rearview mirror (`20:50`–`20:51`) frames Kōta (wearing sunglasses), Lara, and Mari asleep in the backseat—**Mari cradling her brand-new gold-and-red championship trophy against her sailor uniform** (`20:52`–`20:53`).
  - Makoto announces sternly (`2人とも…… / 帰ったら説教やで！`), twists around (`20:57`), and cuts to matching close-ups of **Lara sleeping mouth-open with a tiny bead of drool (`20:58`–`20:59`)** followed immediately by **Mari in the exact identical mouth-open drooling pose (`21:00`–`21:01`)**! Makoto smiles warmly (`……寝とる…… / よう似てるわ……この寝顔`) as the minivan glides past glowing orange sunset ripples.
- **Audio (`CAV`, `TXT` Cues 302–305):**
  - Gentle guitar/piano continuation over warm road hum and soft rhythmic sleeping breaths; Makoto's affectionate shift from mock-stern `説教やで！` to amused tenderness (`よう似てるわ……この寝顔`) highlights how completely the Ōtsu household has embraced Lara as family.

### `E08-OBS-018` | `21:07`–`22:29` | Moonlit Balcony Promise, Bedroom Trophy Shelf & Championship Photo Coda (`CAV`, `TXT` Cues 306–336)
- **Visual (`CAV`):**
  - `21:07`–`21:25`: Bright half-moon over starry sky -> Grace resting quietly atop the blue whale figurine in her aquarium (`21:20`–`21:25`, blinking calmly as she listens to the balcony conversation outside).
  - `21:26`–`22:13`: Warmly lit second-floor balcony at night; Mari (sitting in `SIGA` planet T-shirt holding phone) and Lara (standing in pastel loungewear leaning on the railing) hold an easy, intimate dialogue mirroring and transforming their sofa conversation from Part 1:
    - Lara affirms her self-authored stance (`地上の世界で 愛を探すわ / そうよ でも……私はもう 恐れない / たとえ こわくても……`).
    - When Lara asks what Mari will do (`まりは 一体どうするの？ / これから`), Mari echoes her earlier reply (`もっと強い奴とたたかう` -> `それが 私の生き様 かっこいいやろ？`), laughs softly when Lara deadpans `……わかんない`, sets her phone down (`21:52`), and declares a new concrete dream: **`だったら プロになろかな / 世界一になったら ララにも分かるかも`**.
    - Lara steps over and sits directly across the warm table lantern facing Mari (`22:02`–`22:06`): **`じゃあ世界一になったら / ケーキ作ってあげる / 私もう カスタードだって作れるの`**. Mari blinks surprised (`え……?`), then breaks into a quiet, luminous, unguarded smile (`22:12`–`22:13`).
  - `22:14`–`22:29`: **Trophy Shelf & Championship Photo Coda (1080p verbatim still verification pending on `E08_ref_shelf_trophy_22m18.jpg` & `E08_ref_champion_photo_22m25.jpg`):**
    - White dissolve to sunlit bedroom wooden arched shelf beside Grace's tank (`22:15`–`22:22`): gold boxing-glove trophy, **new red-globe victory trophy**, and a blue-framed photograph of Mari and Lara smiling side-by-side (`ほんまかな` / `ほんまよ` / `……絶対 やで / 絶対……約束な`).
    - Full-frame championship victory photo (`22:23`–`22:27`): Mari in red singlet raising her gold medal and holding her trophy beside beaming Lara holding up Mari's championship certificate (`賞状`) against a Shiga/BIWAKO backdrop (`うん…… / 約束`).
    - Bright cobalt-blue card `つづく` (`22:28`–`22:29`).
- **Audio & Performance (`CAV`, `TXT` Cues 306–336):**
  - Warm acoustic-piano underscore sustains gentle nocturnal intimacy. Both girls playfully echo each other's `ふうん……` (`ふうんって何よ` / `ふうんって何や`), establishing symmetrical banter.
  - **Notable linguistic convergence (`22:15`–`22:18`):** When Mari murmurs `ほんまかな`, **Lara answers in Mari's own Kansai-ben lexical item (`ほんまよ`, `22:16`–`22:18`)**—an organic, affectionate linguistic accommodation! Mari's quiet, unhurried, deeply earnest `……絶対 やで / 絶対……約束な` (`22:19`–`22:24`) and Lara's tender `うん…… / 約束` (`22:24`–`22:27`) carry poignant future-facing gravity given both girls know Lara's potion deadline still hangs over them.

### `E08-OBS-019` | `22:30`–`24:01` | Ending Sequence `[PROD/ED]` & Episode Staff/Cast Credits (`CAV`)
- **Visual & Audio (`CAV`):** Standard ED sequence with `Hearts Glow` (`Hana Hope`, `22:30`–`24:01`); fades cleanly to black at `23:58` with no post-credit scene. Full 1080p verbatim staff and cast verification pending on `E08_ref_ed_staff_22m33.jpg` and `E08_ref_ed_cast_22m37.jpg`.

---

## 6. Diagnostic 1080p Still & Lossless PCM Audio Verification (`E08_ref_*`, `E08_wav1`–`E08_wav6`) & Pre-Freeze Errata

*(All 14 native 1080p stills and 6 lossless PCM WAV excerpts extracted directly from the read-only MKV/FLAC witnesses into `01_Working_Media/E08/diag/` and inspected directly by the Principal via `read_file`. Provenance note: `partial_spec_a_exposure_during_recovery: true` applies to this post-compaction section only; Parts 1–4 above remain untouched.)*

### 6.1 Native 1080p Diagnostic Stills (`FRM`)

1. **`E08_ref_bracket1_02m24.jpg` (`02:24` — Gym Bulletin Board & Brackets):**
   - Left poster: `大会まで あと 1 日!!` (`1` in large bold red).
   - Center/right posted tournament brackets: `第22回 全国 U-18 ジュニアボクシング大会` (`【男子フライ級】` on left, `【女子フライ級】` on right with visible entries including `川口 愛莉 (埼玉県 大石学園高校)` and `佐渡 愛音 (新潟県 赤城東高校)`).
2. **`E08_ref_banner_02m36.jpg` (`02:36` — Lara's Handmade `近江の稲妻` Banner):**
   - Spread across newspaper on the tatami/floor: hand-painted cloth banner reading `近江[の]稲妻` in multicolored lettering (`近` red/blue, `江` yellow/orange, `の` green, `稲` blue, `妻` orange-red), bordered by painted red and blue coral branches and four colorful fish (green, red, yellow, blue). A propped tablet beside Lara displays a reference image of red branching coral against a bright blue background; paint pots/cups and palette sit beside her knee.
3. **`E08_ref_vials_card_05m35.jpg` (`05:35` — Lisa's Potion Vials & Business Card):**
   - Bare hands (the masked aide indoors) hold an ornate gold-scrolled white tray displaying: three cork-stoppered glass vials filled with luminous cyan-blue liquid, a neatly folded white handkerchief/cloth, and a white business card reading `琵琶湖博物館` (smaller top line) / `潮見 リサ` (`Lisa Shiomi`, larger centered name).
4. **`E08_ref_chat_ladybug_06m18.jpg` (`06:18` — Lara's Smartphone Chat with Luka):**
   - Header: `ルカ`.
   - Visible messages: Lara (`12:05`) `たぬきが見えるわ` -> Luka (`12:07`) `どのたぬき？` -> call log (`12:11`) `音声通話 3:24` -> Luka (`19:23`) `アトリエに てんとう虫が出た！` (followed by ladybug photo at `19:23` and `てんとう虫ってわかる？` at `19:24` seen in `E08_seg2`).
5. **`E08_ref_futon_note_10m12.jpg` (`10:12` — Dawn Bedroom Wake-Up):**
   - Dim blue-grey dawn bedroom; Mari (wearing `SIGA` planet-motif T-shirt) sits upright on her bed staring silently across the room with heavy-lidded, shadowed eyes. On the low bedside table beside her stands the boxer-figurine alarm clock reading **`6:15`** next to a small daisy/flower placed in a red cocoa/snack tin.
6. **`E08_ref_luka_chat_10m47.jpg` (`10:47` — Luka's Smartphone Chat on Park Bench):**
   - Header: `ララ`.
   - Messages: Lara (`7:21`) `しばらく会えない` -> Luka (`9:03`) `てんとう虫見に こーへんの！？` (unread/unanswered) -> Luka (`12:20`) `また連絡して 😎✨`.
7. **`E08_ref_letter_10m53.jpg` (`10:53` — Lara's Handwritten Farewell Letter on Ōtsu Dinner Table):**
   - Accordion-folded plain white lined/unlined paper written in slightly uneven beginner Japanese handwriting:
     - Top lines clearly legible: `急にいなくなってしまって、ごめん なさい。` / `この家で過ごした時間は、今でも大切に思っています。`
     - Partially obscured across deep horizontal fold creases: `毎日のことや……すごく……に残っています。迷惑をかけてしまったこともあった……`
     - Bottom closing line clearly legible: `本当に、ありがとう。`
8. **`E08_ref_bracket2_11m51.jpg` (`11:51` — Complete `【女子バンタム級】` 8-Boxer Tournament Bracket):**
   - **Left half (Mari's path to the final):**
     - `大津 茉里 (滋賀県 膳所南高校)` defeated `高岡 葵 (富山県 三之宮高校)` (Round 1), then defeated `平塚 千春 (神奈川県 東出雲高校)` (Semifinal; Hiratsuka had defeated `早川 芽生 (山梨県 坂東高校)` in Round 1).
   - **Right half (Homare's path to the final — major newly documented detail):**
     - **`福知山 誉 (京都府 文英高校)`** defeated `浜田 李夏 (島根県 天海高校)` (Round 1), then defeated **Mari's own Zeze Minami teammate `長浜 千緒 (滋賀県 膳所南高校)`** in the Semifinal (Nagahama had defeated `浅口 花帆 (岡山県 大塚女子高校)` in Round 1). This directly grounds the team-rivalry stakes and explains why Zeze Minami's Nagahama (`長浜`) is credited in the ED cast.
9. **`E08_ref_slip_16m03.jpg` (`16:03` — Luka's Handwritten Phone-Number Slip):**
   - Lara holds a small white paper slip handwritten `秋月 ルカ` / `080-6851-` (last digits obscured by thumb/curl) directly above her blue stitched fish-motif pouch on the windy ferry stern.
10. **`E08_ref_monolith_wave_17m28.jpg` (`17:28` — Descending Monolith Over Sunset Lake Biwa):**
    - Massive dark pointed fish/monolith silhouette plunges vertically straight down toward the crimson-orange lake surface directly above the tiny white ferry, casting a vast dark vertical shadow across the water.
11. **`E08_ref_shelf_trophy_22m18.jpg` (`22:18` — Mari's Sunlit Bedroom Shelf Beside Grace's Tank):**
    - Arched wooden wall shelf beside the corner of Grace's tank displays: older golden boxing-glove trophy (`第1位`), new tall red-sphere national championship trophy, blue-framed victory photograph of Mari and Lara, manga/boxing volumes `チャンプ 21` and `チャンプ 22`, book spine `勝ちフラグ`, a small green striped oval object, and a hanging brass star-and-moon-phase mobile below.
12. **`E08_ref_champion_photo_22m25.jpg` (`22:25` — Full-Frame Championship Victory Photograph):**
    - Backdrop banners: `滋賀県` / `公益社団法人 全国ボクシング連盟` / `BIWAKO`.
    - Mari (red competition singlet, gold medal ribbon around neck) holds up her gold medal with her right hand and the red-sphere trophy with her left, wearing a soft, unforced, proud smile.
    - Lara (smiling radiantly with a **single glistening joyful tear at the outer corner of her left eye**) stands close at Mari's side holding Mari's framed/paper championship certificate, verbatim legible:
      - `賞状` / `女子バンタム級 優勝` / `大津 茉里 殿` / `貴方は第二十二回全国U-18ジュニアボクシング大会において頭書の成績を収めたのでその栄誉を讃えこれを賞します` / `令和八年八月二十三日` (`August 23, Reiwa 8 / 2026`).
13. **`E08_ref_ed_staff_22m33.jpg` (`22:33` — Episode Staff Credits):**
    - `脚本`: 青瀬宥介
    - `絵コンテ・演出`: 吉邉尚希
    - `作画監督`: 蓑島綾香
    - `ゲストキャラクターデザイン`: 蓑島綾香
    - `プロップ協力`: 高倉武史
14. **`E08_ref_ed_cast_22m37.jpg` (`22:37` — Episode Cast Credits):**
    - **Left column:** `ララ` (菱川花菜), `茉里` (川石奈奈), `グレイス` (深見梨加), `ルカ` (村瀬 歩), `リサ` (津田美波), `コータ` (山本和臣), `ローワン` (てらそままさき), `祥弥` (大野智敬), `誠` (真殿光昭), `江万` (住友七絵), `恵子` (相川奈都姫).
    - **Right column:** `福知山` (生田 輝), `草津` (武蔵真之介), `長浜` (相羽あいな), `三好` (有坂涼香), `副部長` (長谷川 禄), `女子部員` (小畑穂奈美, 岡本美歌, 小林 都), `男子部員` (田村僚佑), `釣り人` (土井正昭).

### 6.2 Lossless PCM Audio Verification (`AO`, `E08_wav1`–`E08_wav6` from `ep08.complete-audio.flac`)

1. **`E08_wav1_00m32_00m52.wav` (`00:32`–`00:52` — Bridge Stumble & Ōtsu Genkan Welcome):**
   - `00:32`–`00:35`: Uncaptioned heavy, ragged gasping/panting from Lara (`はぁ……はぁ……`) before Mari's concerned `大丈夫？`. Lara's `大丈夫！転びそうになっちゃった！` carries a perceptible upward breath-hitch masking exhaustion.
   - `00:47`–`00:50` (`SUBTITLE_DIVERGENCE_SUSPECTED` / Uncaptioned Overlap): Overlapping warm family greeting over the foam-in-shoes shot consists of **four** audible lines rather than the three in the ABEMA SRT:
     - **Makoto (father, 真殿光昭, deep warm male voice):** `ああ、ララちゃん`
     - **Shōya (older brother, 大野智敬, lighter young male voice):** `遅かったやん`
     - **Ema (grandmother, 住友七絵, older female voice):** `心配したで`
     - **Makoto (father, overlapping 4th line, ABSENT from ABEMA SRT):** `安心したで` (warm relieved cadence).
2. **`E08_wav2_09m08_10m02.wav` (`09:08`–`10:02` — Night Embankment Climax & Mutual Breakdown):**
   - Sharp vocal rasp on Mari's furious `何で……平気なフリすんねん！` (`09:08`–`09:11`), triggering rapid overlapping interruption (`フリなんてしてない！` / `ウソ……` / `ウソじゃないっ` / `じゃあ何やねん その顔っ`).
   - Lara's domestic litany (`09:25`–`09:41`) accelerates with shallow, gasping breath intakes between clauses (`お布団をたたんで……`, `洗濯だって……`, `ルカとも……`) before collapsing into ~1.5 s of tense, pulsing quiet broken by a sharp panicked gasp (`ひっ`) and an explosive, hoarse chest-voice peak scream: `こわいに決まってるでしょ!!` (`09:47`–`09:50`).
   - Underscore halts on a single decaying piano chord; Mari swallows audibly and delivers `私……あんたに 死んでほしく…… / ない` (`09:56`–`10:01`) with a broken, sob-hitched whisper on `ない`.
3. **`E08_wav3_14m16_14m58.wav` (`14:16`–`14:58` — Clam Dome Existential Echo-Montage):**
   - Solo mournful cello and low sustained strings anchor a reverberant, spatially layered polyphonic memory montage: Rowan's deep contempt (`人間どもは 醜く忌むべき存在だ`), Lara's E01 confession (`私 愛してしまったの`), Lisa's clipped dismissal (`人魚と人間が愛し合うなんて`), Lara's E08 cold-open reflection (`温かさみたいなものを感じるの`), and Grace's echoing mandate (`本当の愛を探せ ララ`). All echoes dissolve into Lara's hollow, fragile `私って……なんなの？` (`14:49`–`14:52`) followed by a quiet descending cello sigh.
4. **`E08_wav4_17m08_17m48.wav` (`17:08`–`17:48` — Ferry Video Call, Finals Bell & Monolith Surge):**
   - Bandpass phone-filtered Luka (`ララ！こーへんの！？ / どうしたいん！？ほんまは！`) battles howling open-deck wind and diesel drone. Lara's choked first `私は……` yields to crisp intercut arena bell + hard leather glove impacts, then her impassioned cry `私は……！` (`17:20`–`17:21`) triggers a shimmering crystalline flash chime (`17:21`–`17:22`), massive bass-heavy monolith descent roar, surging rush of displaced water, and a sudden serene orchestral swell as the ferry grounds smoothly onto sand, broken by Lisa's alarmed shout `ララ！` (`17:45`).
5. **`E08_wav5_19m24_20m10.wav` (`19:24`–`20:10` — Lara's Doorway Arrival & Mari's Round 3 Comeback):**
   - Makoto's desperate shout `マリ！` (`19:24`) drops away into a hushed, subjective soundscape dominated by rhythmic panting (`はぁ、はぁ`) from both Lara and Mari and a delicate droplet splash (`19:36`–`19:37`). Mari's raw sobbing `なんで……言うこと 聞かんねん……` (`19:43`–`19:47`) meets Homare's fiercely incredulous Kansai retort `なんやねん その顔っ！` (`19:48`–`19:50`). Mari's barrage launches crisp rapid-fire combination thuds (`シュ シュ シュ`) over rising family cheers (`そうやマリー！ マリー！`) and swelling arena roar, peaking in a sharp decisive strike (`あっ！！`) that dissolves into a shimmering high-frequency ringing whiteout (`20:06`–`20:09`).
6. **`E08_wav6_20m14_20m48.wav` (`20:14`–`20:48` — Snowfall Hospital Flashback):**
   - Intimate solo piano throughout. **Keiko** (Mari's mother, 相川奈都姫) speaks in tender, unhurried, breath-light Kansai-ben (`茉里は強いわ……`, `横に並んで同じ方を見てくれる人が……きっといる`). **Makoto** (Mari's father, 真殿光昭 — *not* Shōya; see errata below) answers with soft quiet hums (`うん`) and, as he embraces her at `20:42`–`20:44`, a softly trembling, grief-choked `ああ……`.

### 6.3 Pre-Freeze Principal Name-Attribution Errata (Preserving Parts 1–4 Unmodified)

Direct verification of `E08_ref_ed_cast_22m37.jpg` and lossless voice continuity across `E08_wav1`, `E08_wav5`, and `E08_wav6` confirms **family-member name swaps in the pre-compaction Parts 1–4 continuous-viewing log (`E08-OBS-001`, `007`, `010`, `014`, `015`, `016`, `017`)**. In accordance with non-overwrite freeze rules, Parts 1–4 are preserved exactly as logged, and the verified family speaker/character attributions are locked here for all downstream E08 synthesis, reconciliation, and ledger entries:
- **`誠` (Makoto Ōtsu, voiced by 真殿光昭):** Mari's **father** (glasses; speaks `ああ、ララちゃん` and uncaptioned `安心したで` in `E08-OBS-001`; cheers at the arena, loads the yellow minivan in `E08-OBS-010`, shouts `マリ！` in `E08-OBS-015`, comforts Keiko in the hospital flashback in `E08-OBS-016`, and drives the minivan home in `E08-OBS-017`).
- **`祥弥` (Shōya Ōtsu, voiced by 大野智敬):** Mari's **older brother** (blond hair; greets Lara at the genkan with `遅かったやん` in `E08-OBS-001` and sits at the dinner table in `E08-OBS-007`).
- **`江万` (Ema Ōtsu, voiced by 住友七絵):** Mari's **grandmother** (speaks `心配したで` in `E08-OBS-001`, discusses Lara's departure at dinner in `E08-OBS-007`, cheers at the arena, and delivers `2人とも……帰ったら説教やで！` / `よう似てるわ……この寝顔` in the minivan in `E08-OBS-017`).
- **`恵子` (Keiko Ōtsu, voiced by 相川奈都姫):** Mari's **mother** in the snowfall hospital flashback (`E08-OBS-016`, `20:15`–`20:45`).
- **`福知山 誉` (Homare Fukuchiyama, 文英高校, voiced by 生田 輝)** & **`長浜 千緒` (Chio Nagahama, 膳所南高校, voiced by 相羽あいな):** Verified via `E08_ref_bracket2_11m51.jpg` and `E08_ref_ed_cast_22m37.jpg`.
- **Coach (`草津`, voiced by 武蔵真之介) & Zeze Minami teammates (`三好`, 有坂涼香; `副部長`, 長谷川 禄):** Verified via `E08_ref_ed_cast_22m37.jpg`.

---

*Principal E08 Observation Log officially sealed `FROZEN` prior to inspecting Specialist B, Specialist C, Critical Review, or canonical E08 corpus artifacts.*
