---
artifact_id: SYL_AV_E10_OBSERVATION_LOG_FROZEN
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — E10 Independent Principal Audiovisual Observation Log

> **Freeze State:** `FROZEN` (Principal blind continuous AV inspection of Parts 1–4 `00:00`–`24:01` plus Section 6 targeted native-1080p stills, 4 fps motion strip, and lossless FLAC WAV verifications sealed prior to reading any E10 Specialist output, Critical Review, or canonical E10 corpus; `blind_order_achieved: true`)
> **Episode:** E10 — 第10話「刃を持ったプリンセス」 (*Yaiba o Motta Purinsesu*)
> **Principal Analyst:** Gemini Neon (`gemini-4-neon-xhigh`, local Antigravity inspection route)
> **Repository Basis Commit:** `0b4946733f1fafdf009e85b3d6b41b48ed8df615` (`origin/main`)

---

## 1. Source Identity, Verification & Calibration Lock

- **Video Source (Read-Only):** `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 10 (1080p) [4D5D30D1].mkv`
  - **Size / Duration:** `1,462,036,532` bytes (`1440.125 s`, `24:00.125`), H.264 1920×1080 `yuv420p` `23.976 fps`, AAC stereo 44.1 kHz (`jpn`), embedded ASS (`eng`)
  - **SHA-256:** `6a8ac4b059a5b2b510fb2152a313335c27032dc0deda42dcc390e9f76682aede`
- **Complete Lossless Audio Source:** `[external-primary-source-root]\03_ai_analysis\audio\ep10.complete-audio.flac` (`1440.124807 s`)
  - **SHA-256:** `cabe2420e0718de1c24ee869dd89ac76f1e43534db84e32cf3c963401e865acb` (`register_lock_match: true`)
- **Untouched ABEMA Japanese SRT:** `[external-primary-source-root]\japanese_subtitles\さよならララ.S01E10.刃を持ったプリンセス.WEBRip.ABEMA.ja[cc].srt` (`341` cues, `24,531` bytes)
  - **SHA-256:** `948ce693a19fafc9c0adabd9e964883fe89399a0b00e49d0c528e9881a022b76`
  - **Aligned Derivative Witness Lock:** Aligned SRT `9fc2b60e...`, Aligned ASS `62788856...` (`register_lock_match: true`), `abema_vs_aligned_text_identical: true` (`0` text diffs across `341` cues).
- **Bundle & Index Locks (Verified Match Against `SYL_SOURCE_REGISTER.md`):**
  - Bundle ZIP `df74d01d...`, `dialogue_index.csv` `34b2a8d9...`, `manifest.csv` `0139923e...` (`all_register_locks_match: true`).
- **Timestamp Calibration (MKV vs. ABEMA):** Constant offset **`-0.139 s`** (`MKV = ABEMA - 0.139 s`; MAD `0.0175 s`, local windows `[-0.173, -0.161, -0.141]`, activity F1 `0.911977`, `drift_correction: "none required"`). Video timestamps below follow MKV stream time (`0.000 s` origin).
- **Working Media (GPU NVDEC/NVENC):** 4 overlapping 720p MP4 segments (`E10_seg1` `00:00`–`06:10`, `E10_seg2` `06:00`–`12:10`, `E10_seg3` `12:00`–`18:10`, `E10_seg4` `18:00`–`24:01`; RTX 3080 Ti `-hwaccel cuda` + `h264_nvenc`), plus 1080p diagnostic stills and lossless PCM WAV clips in `01_Working_Media\E10\diag\`.

### Exposure & Isolation Attestation (Pre-Freeze)
- **Canonical E10 analytical corpus exposure:** `NONE` (zero canonical E10 deep reading, monographs, ledgers, or E10 evidence-debt records opened prior to observation freeze).
- **Specialist A/B/C exposure:** `NONE` (`blind_order_achieved: true` — Parts 1–4 written immediately upon finishing Principal's blind continuous AV pass while Specialists A/B/C are still initializing/running in isolated subagent contexts).
- **Chronological discipline:** Zero E11–E12 source files, subtitle files, or downstream canonical artifacts inspected.

---

## 2. Principal Direct Observation Log — Part 1 (`00:00`–`06:10`, `E10_seg1`)

### `E10-OBS-001` | `00:00`–`00:46` | Cold Open — Starlight Nightmare, Awakening Inside Central Clamshell & Lisa's Warning (`CAV`)
- **Visual (`CAV`):**
  - `00:00`–`00:14`: Pulsing prismatic 8-pointed white/RGB star growing across black (`00:01`–`00:04`) and cobalt-blue fields (`00:07`–`00:12`), intercut with flashes of Lara & Luka on the sunset bridge (`00:05`) and the split toothed maw surrounded by white roses (`00:08`), snapping to white (`00:13`) and Lara's wide startled blue eyes (`00:14`).
  - `00:15`–`00:26`: Overhead shot of Lara curled inside the bioluminescent green central clamshell (`00:15`–`00:17`); wide shot of the cavernous Okishima clam dome (`00:18`–`00:22`) with masked **Kōta** standing screen-left and **Lisa** kneeling beside the shell (`00:19`–`00:22`). Lara sits up crying `お姉ちゃん……どうして、私……`; Lisa calms her (`大丈夫よ。あなたを迎えに来たの`).
  - `00:27`–`00:46`: Brief sunset flashback (`00:27`–`00:31`) showing the floating copper-brown monolith from inside Kōta's parked blue sedan as Lisa watches through the window (`あれが動き始めたのを見て、あなたのもとへ向かった`). Lara flashes back (`00:34`–`00:38`) to the colossal fanged jaws hovering above Luka on the cobalt bridge, breathing heavily in guilt/horror (`00:39`–`00:43`). Lisa leans close with stern eyes (`00:44`–`00:46`): `ララ、よく聞いて。魔女がここへ来る`.
- **Audio & Performance (`CAV`):**
  - Low heartbeat thumps synchronize with each pulsing star (`00:01`–`00:12`), climaxing in a crystalline star chime as Lara cries `私……私……私っ!!` (`00:05`–`00:14`) and gasps awake. Quiet resonant cavern acoustics under Lisa's composed, firm standard Japanese (`大丈夫よ`).

### `E10-OBS-002` | `00:47`–`02:36` | Monstrous Grace's Assault, Lisa's Lethal Slash, Rowan's Clamshell & Grace's Death in Magenta Flames (`CAV`)
- **Visual (`CAV`):**
  - `00:47`–`01:28`: Cut to exterior bioluminescent purple bone-spire palace (`00:47`–`00:48`): monstrous black-feathered, crimson-spotted **Grace** approaches heavily, eyes glowing yellow under red-rimmed hood (`00:49`–`00:51`). Inside the dome (`00:52`–`01:14`), Lisa explains coldly (`おそらくあなたが願いを叶えられなかったから。魔女はあなたの生み出す光を利用したかっただけ。それが叶えられないと分かったら、あなたも、そして私たちもいる必要はない`) over flashbacks to 1792 dead Lara (`00:59`), Grace smirking over starlight (`01:03`), Lara suspended in dark roots (`01:04`–`01:05`), and Rowan/guards confronting monstrous Grace (`01:06`–`01:07`). Kōta hears rumbling (`01:15`–`01:16`, `この音……`).
  - `01:17`–`01:51`: Giant webbed monstrous hand slams into a glowing orange-lit wall (`01:17`–`01:18`); **Grace explodes straight through the brick/stone chamber wall in roaring orange fire (`01:19`–`01:22`)**, tusks flaring, roaring **`ララ……!!` (`01:29`)**. Black tendrils shoot out (`01:36`–`01:37`) wrapping around Lara (`魔女さま!!`); **Lisa and Kōta leap into physical combat against monstrous Grace (`01:38`–`01:41`)**. Grace stretches her massive webbed arm desperately toward an elevated giant clamshell (`01:43`–`01:48`)—**a swift strike severs/slashes Grace's arm in a burst of dark blood (`01:49`), followed by a diagonal magenta-purple energy beam slicing across black (`01:51`)!**
  - `01:52`–`02:36`: **REVEAL (`01:52`–`01:53`):** The cracked elevated clamshell exposes **King Rowan lying unconscious inside** (gaunt, scars/cracks on cheek and throat). Grace stares directly up at Rowan (`01:54`–`01:58`), exposing her aged human-crone profile beneath the melting red-rimmed hood as she breathes his name **`ローワン……` (`01:55`)**! Black liquid drips down across Lara's shocked view (`01:59`–`02:03`) as Grace's monstrous bulk collapses onto the clamshells (`02:04`–`02:05`) and **ignites into blazing magenta-violet flames (`02:06`–`02:28`)**. Lisa watches coldly (`こんなに老いていたのね。だからララの光が必要だった。でももう終わり。これで魔女は消えた`). Blue-banded pale-skulled **`ウミヘビ`** rises briefly over the shells hissing/weeping (`02:23`–`02:24`) and vanishes (`02:25`). Grace's aged face burns away in magenta light (`02:26`–`02:28`). Cut to Lara's wide purple-lit eyes (`02:29`–`02:32`) as a **deep, raspy male voice resonates from the open shell (`02:32`–`02:36`)**: **`聞こえる……誰だ……`**!
- **Audio & Performance (`CAV`):**
  - Tense ominous strings build during Lisa's monologue, erupting into thunderous percussion/brass combat score on Grace's wall breach (`01:19`–`01:51`). Grace's `ローワン……` (`01:55`) is guttural, ragged, devastated—not rage, but raw longing/recognition—dropping into eerie flickering flame crackles and stark stillness for Lisa's clinical pronouncement (`これで魔女は消えた`) and Rowan's haunting disembodied awakening (`聞こえる……誰だ……`).

### `E10-OBS-003` | `02:37`–`04:22` | Night Police Cordoned Zeze Bridge, Aerial Monolith & Opening Sequence (`CAV`)
- **Visual (`CAV`):**
  - `02:37`–`02:47`: Nighttime outside the collapsed Zeze footbridge: two uniformed **`OHTSU POLICE`** officers stand beside lighted red-white traffic cones blocking the shattered concrete gap (`02:45`–`02:47`). **Luka** (white bandage under left eye) speaks on his phone (`そう、橋の前おって`) as **Mari** sprints up breathless in sailor uniform (`02:41`–`02:44`), halting in shock at the collapsed bridge.
  - `02:48`–`02:52`: Slow nocturnal aerial panorama across Lake Biwa: the **colossal smooth vertical monolith stands planted right beside Okishima island** amid glowing foam rings.
  - `02:53`–`04:22`: Standard 90 s OP (`さよならララ`), hard-cutting cleanly out at `04:22` into black.
- **Audio & Performance (`CAV`):**
  - Low siren/wind ambience, Mari's rapid running footsteps and ragged panting (`02:41`–`02:44`), ominous low bass hum beneath the aerial monolith (`02:48`–`02:52`).

### `E10-OBS-004` | `04:23`–`06:10` | Rowan's Blind Awakening, `三日後 9月30日` Search, `潮見リサ` Badge & Underwater Bone-Palace (`CAV`)
- **Visual (`CAV`):**
  - `04:23`–`04:47`: **No episode title card.** Dark blue-lit clam dome with glowing pink embers drifting upward (`04:24`–`04:27`). Rowan lies in the open shell muttering hoarsely (`何も……何も見えない……どこだ……ララ……ララ`) while Grace's charred dark remains smoke (`04:34`–`04:35`). Cut to Lara's shocked tear-bright eyes (`04:42`–`04:43`) -> black (`04:44`–`04:47`): `お父様……!!`.
  - `04:48`–`05:34`: Sunlit dirt path -> crisp white onscreen date title: **`三日後 / 9月30日`** (`September 30, 2026`, `04:50`–`04:55`). Deserted hillside villa (`04:52`–`04:56`, overturned blue-gold urn/samovar on white table). Underwater museum tunnel (`04:57`–`04:59`) cutting to a desk holding a blue lanyard ID badge: **`滋賀県 / 琵琶湖博物館 / 潮見リサ`** (`05:00`–`05:01` — revealing Lisa's human-world alias surname **`潮見`**, verify 1080p still!) beside vials and crumpled foil. Brief flashback to bridge blast & Lisa's cold glare (`05:02`–`05:06`). Telephone split between **Luka** outside the Lake Biwa Museum (`05:07`–`05:11`, `やっぱりちゃんと警察に……`) and **Mari** astride her bicycle outside a `そば・うどん` shop (`05:12`–`05:29`, `あかん！言ったってララには身分も何もない……ここで生きていけへんくなったら……`, flashing to E03/E04 balcony Lara `この地上で本当の愛を見つけるの`). Luka hangs up touching his left-cheek bandage with grim resolve (`05:30`–`05:34`).
  - `05:35`–`06:10`: Purple bone-spire underwater palace (`05:35`–`05:37`), upside-down carved mermaid stone arch (`05:38`–`05:40`), empty antique wooden wheelchair beside a glowing turquoise pool (`05:41`–`05:43`), and gaunt **Rowan** seated inside a huge dark spiral conch shell (`05:44`–`05:53`, dim pale eyes, scarred cheeks) as Lisa's V.O. states `お父様は魔女の力が解けて一時的に眠りから覚めただけ。まだ光は失われたままよ。一刻も早く光を与えなければならない。あなたの力で`. Cut through ribbed bone corridor (`05:54`–`06:00`) to Lara sitting hunched in a wooden study chair beside a giant mounted fish skeleton (`06:01`–`06:05`, whispering `なぜ……`) -> flashes of sunset bridge & toothed maw (`06:06`–`06:07`) -> Lisa silhouetted at purple window behind red coral (`06:08`–`06:10`).
- **Audio & Performance (`CAV`):**
  - Haunting quiet strings under Rowan's blind awakening; bright outdoor cicadas & phone-filtered dialogue for `9/30` Mari/Luka search (`Mari` fiercely protective yet cornered by Lara's lack of legal identity); cavernous underwater drip/resonance in the palace.

---

## 3. Principal Direct Observation Log — Part 2 (`06:00`–`12:10`, `E10_seg2`)

### `E10-OBS-005` | `06:05`–`07:08` | Lara's Whispered `"マリ……"`, Lisa's Rejection & Mari's Dark-Cloth Aquarium (`こんちゃん`) (`CAV`)
- **Visual (`CAV`):**
  - `06:05`–`06:31`: Lara breaks into silent streaming tears (`なぜ……なぜ……なぜ……`), flashing back to Grace burning (`06:12`) and **Mari smiling warmly beside the goldfish bowl on `9/26` (`06:16`–`06:17`)**, then whispering **`マリ……` (`06:20`)** framed behind the red coral branches. **Lisa's eyes snap wide and her brow furrows into a sharp, visibly stung glare (`06:22`–`06:25`)**, biting out `人間とのことなんて、もう忘れなさい`. Cut to dresser (`06:26`–`06:31`): Lara's phone screen lights up (fireworks wallpaper) showing **red `×` no cellular service, Wi-Fi `!`, and low battery (`06:29`–`06:31`)**.
  - `06:32`–`07:08`: Ōtsu house staircase (`06:32`–`06:49`): Makoto stands downstairs holding fresh peaches (`おいしい桃もろたで / ララちゃん、お姉さんとこおるんやろ？送ってあげてほしいんやけど`). Mari hides half-behind the stair wall, eyes downcast, answering flatly `連絡……してみるわ`. Makoto and **Ema (`江万`)** exchange worried looks (`やっぱりおかしいな / うん……`). Inside Mari's dim bedroom (`06:50`–`07:07`), Mari sits motionless on her bed edge in sailor uniform; brief flashing memory of monstrous Grace's slit eye (`06:54`–`06:55`) cuts to **Grace's wrecked aquarium covered by a dark patterned cloth (`06:56`–`06:58`)**. Mari whispers softly in darkness: **`こんちゃん……ララ……帰ってくるやんな`** (`06:58`–`07:07`, verify `こんちゃん` vs `ごんちゃん` on lossless WAV & SRT!) before fading to black (`07:08`).
- **Audio & Performance (`CAV`):**
  - Zero music inside Mari's dark room (`06:50`–`07:07`), punctuated only by a sharp high-pitched tinnitus ring on Grace's eye flash (`06:54`–`06:55`), magnifying the raw emptiness of Mari's hushed `こんちゃん……ララ……帰ってくるやんな`.

### `E10-OBS-006` | `07:09`–`07:54` | Three-Day Calendar Montage (`10月1日` -> `10月2日` -> `10月3日`) (`CAV`)
- **Visual (`CAV`):**
  - **`10月1日` (`07:09`–`07:27`):** Bright blue aerial view of Lake Biwa with the giant monolith towering over Okishima (`07:09`–`07:12`). Bakery shift sheet (`武佐 / ララ / 石山 / 平田`, `07:13`–`07:15`) shows **red diagonal strike-through lines crossing out Lara's `9/28`, `9/29`, and `9/30` shifts**; bakery manager phones Mari while staff look worried (`07:16`–`07:18`); Mari listens on phone walking through twilight woods (`07:19`–`07:21`); Luka's mermaid canvas stands lit by sunset window light with drifting white petals (`07:22`–`07:24`); Luka stands alone by the lake bridge lowering his phone (`07:25`–`07:27`).
  - **`10月2日` (`07:28`–`07:48`):** Aerial monolith reprise (`07:28`–`07:31`) -> underwater spire windows (`07:32`–`07:34`) -> Lara gently holding gaunt Rowan's hand helping him step through the glowing pool (`07:35`–`07:40`). Cut to dark Ōtsu house hallway (`07:41`–`07:48`): **Shōya** emerges from the bath with an onsen towel draped over his shoulders, pausing with quiet concern outside Mari's dark bedroom door (`07:45`–`07:48`).
  - **`10月3日` (`07:49`–`07:54`):** Low-angle daylight close-up on the smooth towering monolith (`07:49`–`07:51`), cutting to Lisa by her study window as Kōta bursts in (`リサ様！ローワン王が……`).
- **Audio & Performance (`CAV`):**
  - Unbroken haunting solo violin/piano waltz-like ostinato (`07:09`–`07:51`) stitches all three calendar days into a single mounting vigil, dropping cleanly when Kōta interrupts (`07:52`).

### `E10-OBS-007` | `07:55`–`11:42` | Rowan's Recovery, Forest Walk, Rigmor's Murder & The Blade-as-Light Sermon (`CAV`)
- **Visual (`CAV`):**
  - `07:55`–`08:35`: In the glowing pool, Rowan holds Lara's hands gently (`嬉しいぞ。魔女の力が解け、少しずつお前たちの姿が見えるようになった`), bringing tearful relief to Lara (`08:05`–`08:09`). Then Rowan's gaze drops to **Lisa's bare human legs standing in the water (`08:12`–`08:15`)** juxtaposed with his own dark mermaid tail (`08:16`–`08:19`), grimacing in revulsion: **`しかし……その醜い足を見るのは、引き裂かれるように辛い`**. Lara bows her head shivering (`08:20`–`08:22`) -> sudden **cobalt 8-pointed star flash (`08:23`)** -> Rowan senses it sharply (`これは……頼みがある`).
  - `08:36`–`10:15`: Sunlit Okishima forest path (`08:36`–`08:43`): **Lara pushes Rowan in his wooden wheelchair** with masked Kōta walking beside them (`すまない、ララ`). When Lara begins apologizing (`私……`), Rowan cuts her off firmly (`もうやめろ。後悔の言葉などお前にふさわしくない。プリンセスは誇り高い存在でなければならん`), then declares **`全ては人間どものせいだ` (`09:11`–`09:12`)**.
  - **Rigmor & Human-Pollution Flashback (`09:16`–`09:56`):** Glowing underwater kingdom (`09:16`–`09:21`, dimming) -> luminous white bloom unveiling **Queen Rigmor (`リグモア`, `09:24`–`09:28`)**—long dark blue hair, bangs veiling her eyes, gentle smile, rib-patterned royal mermaid attire—as Rowan says **`お前の母リグモアが、人間どもに殺されたために`**. Cut to underwater view of **human ships overhead dumping bombs/debris/oil into the ocean (`09:32`–`09:37`)** and Rowan leading fleeing merfolk clutching tridents (`09:38`–`09:41`, dissolving into Lisa alone holding a ring beside the closed clamshells `09:42`–`09:50`). Rowan vows fiercely (`奴らが忘れても、我々は忘れない。絶対に忘れない`, `10:05`–`10:14`).
  - `10:16`–`11:42`: They emerge onto a sunlit green bluff overlooking Lake Biwa—directly facing the **colossal monolith hovering upright over the water (`10:19`–`10:22`)**. Rowan gasps in awe (`これを感じていたのだ……`) -> **Star flash (`10:26`–`10:27`)** -> **Rowan smiles warmly (`あれがお前のプリンセスの光なのだな`, `10:31`–`10:37`)**! Lara recoils in horror (`あれは光なんかじゃない！誰かを傷つけようとする呪われた力だわ！`, flashing to the dripping eye-blade & fanged maw `10:40`–`10:41`). Rowan calmly counters: **`あの刃はただの形態でしかない。お前の光が仮初めの形を持ったに過ぎないのだ。見ろ！`** -> **Star flash (`11:05`) -> dazzling fluid animation (`11:07`–`11:18`) of water splashes morphing into giant radiant white roses with golden stamens blooming across the water surface around the monolith!** As prismatic starlight pulses across Lara's chest (`11:20`–`11:30`), Rowan proclaims triumphantly: **`あの力こそがお前の光の本質だ……行き場のない力が無限の命を与えている……あの光は我々人魚にしか見えぬものだ！`** (`11:37`–`11:41`, extreme close-up on Rowan's luminous cyan-green eye!).
- **Audio & Performance (`CAV`):**
  - Rowan's delivery (`てらそままさき`) is majestic, grieving, paternal yet chillingly absolutist—never cartoonishly villainous, making his grief over Rigmor and his hatred of human despoliation feel authentically felt before twisting into grandiose doctrine. A rhythmic, eerie woodwind/strings pulse rises during the flower-bloom revelation (`10:30`–`11:41`), carrying straight across the `11:42` star flash into human reality!

### `E10-OBS-008` | `11:43`–`12:10` | Ironic Counterpoint — TV News Broadcast & Mari/Luka Riding Train to Okishima (`CAV`)
- **Visual (`CAV`):**
  - `11:43`–`11:55`: **Immediate ironic refutation of Rowan's `"invisible to humans"` claim!** The sunlit Okishima harbor filled with floating white roses pulls back into a **live morning TV broadcast (`10:45`, `滋賀・近江八幡市`, `沖島周辺に異常現象 / 湖を覆う“謎の花” / 生態系を脅かす事態に？`)** interviewing an astonished local mother & child (`11:50`–`11:51`) while **Makoto** stares stunned in his living room (`なんや……このニュース`, `11:52`–`11:55`).
  - `11:56`–`12:10`: Inside a local JR train (`草津` route display + live news monitor on screen, `11:56`–`12:00`), **Mari** and **Luka** stand side-by-side by the doors (`沖島…… / ニュースで見たあの花、ララとあの日あの場所に現れた花と一緒やねん`, flashing to the orange bridge `12:04`–`12:07`). Mari gazes ahead with steely determination (`12:08`–`12:10`): `ララ……会いに行くからな`.
- **Audio & Performance (`CAV`):**
  - Seamless musical bridge carries the pulsing woodwind/strings cue straight from Rowan's sermon over the TV news and onto the JR train, audibly exposing the irony between Rowan's closed worldview and human reality.

---

## 4. Principal Direct Observation Log — Part 3 (`12:00`–`18:10`, `E10_seg3`)

### `E10-OBS-009` | `12:11`–`14:15` | Lake Biwa Ecological Crisis, Navigation Ban, Boat-Search Montage & Mutated Rose Creature (`CAV`)
- **Visual (`CAV`):**
  - `12:11`–`12:26`: Aerial shot of Okishima (`12:11`–`12:14`); Mari and Luka walk down to the lakeshore seeing white roses bobbing in green-tinted water (`12:15`–`12:25`: `ララがおるなら沖島行くだけや`).
  - `12:27`–`12:37`: **Star flash (`12:27`) -> `水質監視水槽` (Water Quality Monitoring Tank, `12:28`–`12:29`)** alarms blare as test fish roll belly-up inside the control center (`なんかおかしきで`, `12:30`–`12:32`); two fishermen by the Ukimi-dō pavilion stare at murky green discolored water (`なんやこの色`, `12:33`–`12:37`).
  - `12:38`–`14:04`: At the Okishima ferry pier (`12:38`–`12:53`), the ferryman refuses passage (`漁協から連絡来ててな……藻がえろう張ってるみたいで……えっ、航行禁止！？`). TV news bulletins intercut (`12:55`–`13:08`, `13:25`–`13:29`, `13:48`–`13:51`) reporting prefecture-wide discoloration, foul odor, algae/plant blooms, and emergency navigation bans. Mari and Luka bow and beg multiple boatmen and marina workers from bright midday (`13:12`–`13:47`) into vivid fiery-orange-to-cobalt dusk (`13:52`–`14:04`) under circling news helicopters (`誰も乗せてくれへん！なんで……なんで……なんでっ！！`, monolith towering directly behind sprinting Mari at `14:01`–`14:02`).
  - `14:05`–`14:15`: Thick brownish-green bubbles burst (`14:05`); Luka halts under a concrete overpass (`14:06`–`14:07`) staring down at a white rose amid foam (`14:08`–`14:09`). Extreme close-up into the rose's golden stamens (`14:10`–`14:14`): **a grotesque brown-blue frog/fish-like mutant creature with tiny limbs and a sharp yellow slit-eye swells out of the pollen and lunges toward Luka's face (`14:13`–`14:14`)** -> **Star flash (`14:15`)** -> black!
- **Audio & Performance (`CAV`):**
  - Driving urgent strings/percussion underscore the entire desperate boat hunt, layering helicopter rotors (`13:52`–`14:05`) and Mari's raw frustrated screams (`なんでっ！！`) up to the sudden horror-sting shriek of the mutated rose creature (`14:13`–`14:15`) cut dead into total silence!

### `E10-OBS-010` | `14:16`–`14:55` | Luka's Streetlamp Breakdown & Mari's Helplessness (`CAV`)
- **Visual (`CAV`):**
  - `14:16`–`14:44`: Pitch black (`14:16`–`14:22`) as Luka's voice cracks in quiet devastation: `大津さん……ララって何なん……`. Cut to Mari standing wide-eyed and speechless in cool bamboo-shadowed moonlight (`14:23`–`14:32`), then Luka in profile beneath the bangs (`14:33`–`14:38`, `なんでこんなことになってんねん！明日もう、俺、警察行く`) and wide overhead shot of the two small figures under a solitary blue-cone streetlamp (`14:39`–`14:43`, `だって俺らにできること……もうないやん……`) -> black (`14:44`–`14:45`).
  - `14:46`–`14:55`: Exterior of the Ōtsu house showing **Mari's jagged broken second-floor bedroom window (`14:46`–`14:47`)**; Mari bursts through the dining room sliding door (`お父！ボート持ってる知り合いおらん！？`) and freezes seeing Makoto sitting solemnly at the table with Ema standing beside him (`14:52`–`14:55`).
- **Audio & Performance (`CAV`):**
  - Completely **unscored** under the blue streetlamp (`14:16`–`14:44`)—only cicadas and Luka's breaking Kansai despair (`もうないやん……`).

### `E10-OBS-011` | `14:56`–`17:12` | Sleeping Sisters, Rowan's Lethal Command ("Stab the One You Love") & The Mari Flash (`CAV`)
- **Visual (`CAV`):**
  - `14:56`–`15:36`: Cross-dissolve from the Ōtsu dining room straight into the underwater clam dome (`14:55`–`14:57`)! Lisa leads Lara past open clamshells revealing their **gaunt, unconscious mermaid sisters** (`14:59`–`15:17`: red-haired sister `ラウラ` [credited] & blue-haired sister), warning `このまま目覚めても光を失ったままではみんなすぐに消えてしまうわ。早く、あなたの光を！`. Lara collapses vocally (`あの力は私の自由にはならないの！あの人と本当の愛を手に入れられなかった……私にはもう何も……`, `15:23`–`15:35`).
  - `15:37`–`16:45`: **Silhouette of Rowan in his wheelchair + Kōta backlit in the glaring cyan cavern entrance (`15:38`–`15:42`)**: **`できることはある。お前の刃で刺し貫けばよい。愛する者を。`** (`15:37`–`15:46`). Rowan pushes relentlessly: `お前は自分の心から目を背け続けている……お前のあの光が鋭い刃を持つのはなぜだ？ 獰猛に飢えた牙を持つのはなぜだ？` (cut to hands drawing a pale dagger with the **exact eye-slit blade pattern** `16:00`–`16:06`!).
  - **1792 Climax Re-contextualized (`16:12`–`16:44`):** Flashback shows mermaid Lara's scaled feet transforming (`16:16`), the **1792 Prince aiming the dagger at kneeling Lara (`16:17`)**, Lara smiling sorrowfully (`16:19`), **starlight transforming the floating dagger into the glowing eye-marked blade that pierces the Prince's chest (`16:21`–`16:25`)**, and flashbacks of Luka (`16:27`–`16:34`) under the fanged bridge maw (`16:31`–`16:34`), cutting to **close-up on the colossal monolith's jagged teeth stained with red blood (`16:35`–`16:44`)** as Rowan declares: `お前の心は刃となり、今も愛する者の血を、魂を求め彷徨っている！求めるものさえ得られれば、お前の刃は正しき光の姿に戻るはずだ！`.
  - `16:46`–`17:12`: Kneeling before the glowing clam with a **pulsing 8-pointed star glowing on her own chest (`16:50`–`16:56`, synchronized with the monolith gleaming over night Lake Biwa `16:57`–`16:59`)**, Lara freezes as Rowan demands: **`迷いを捨てろ！……お前の心がまだ確信を持てないからだ！ 誰だ！！`** -> **AT `17:04`, HARD CUT TO A CRIMSON-LIT FLASH CLOSE-UP OF MARI'S SMILING PROFILE LOOKING UPWARD (`17:04`), IMMEDIATELY CUTTING TO LARA'S SHOCKED TEAR-FILLED BLUE EYES (`17:05`–`17:08`)** as Rowan finishes **`お前が本当に愛する者は……誰だ！！` (`17:06`–`17:10`)**!
- **Audio & Performance (`CAV`):**
  - Solemn, tragic orchestral strings swell from `15:48` across Rowan's relentless interrogation (`刺し貫けばよい……誰だ！！`), synchronized with metallic blade-ring chimes (`16:06`, `16:11`, `16:21`, `16:35` crunch, `16:45`), building to an unbearable emotional crescendo right on the `17:04` Mari flash!

---

## 5. Principal Direct Observation Log — Part 4 (`18:00`–`24:01`, `E10_seg4`)

### `E10-OBS-012` | `17:12`–`18:33` | Ōtsu Living-Room Confrontation & Mari's Truth Explosion (`CAV`)
- **Visual (`CAV`):**
  - `17:12`–`18:08`: Cross-dissolve from Lara kneeling in the clam dome directly into the warm Ōtsu living room (`17:11`–`17:13`), where **Makoto** sits worriedly holding the school-call phone (`学校、もう4日も休んでるって / ララちゃんのことやろ / どないしてんねん`) and **Ema** steps up sternly (`じゃあなんで窓むちゃくちゃなん！お姉さんだってどこにいはんの！前電話くれたおばさんからも一向に連絡来えへんやないの！`). Brief cutaway (`17:39`–`17:44`): **Shōya** leans casually in the dark hallway eating `ポテトチップス` (`のりしお`) listening intently. Makoto sees through Mari's evasion (`それ嘘やないな / ボートって何や？ちゃんと教えて、茉里！`, `17:54`–`18:03`), while TV news (`8:04`, `滋賀・近江八幡市`) plays softly on the right (`18:04`–`18:06`).
  - `18:09`–`18:33`: Mari's fist clenches violently at her side (`18:13`–`18:15`) as she snaps screaming through tears (`言うわけないやろ！全部嘘なんやから！全部嘘なんやから！！おばさんはごんちゃんやし、ごんちゃんは窓から出て行ったし……ララは人魚なんやから！！`), bolting past stunned Shōya in the hallway (`18:24`–`18:29`). Makoto whispers bewildered over the `8:06` TV press conference (`臨時の航行制限を実施`): `今……なんて言うた……`.
- **Audio & Performance (`CAV`):**
  - Tender piano/strings swell gently behind Makoto's paternal pleading (`17:13`–`18:22`), snapping abruptly into dead stillness when Mari screams `ララは人魚なんやから！！` (`18:20`–`18:22`, raw tearing vocal strain—highest emotional rupture Mari has displayed all series) and flees upstairs!

### `E10-OBS-013` | `18:34`–`20:59` | Midnight Farewell Phone Call, Submerged Phone & Mari's Raw Private Sobbing (`CAV`)
- **Visual (`CAV`):**
  - `18:34`–`19:00`: Yellow half-moon beside the church cross (`18:34`–`18:37`); dark blue bedroom (`18:38`–`18:42`, Mari curled face-down in sailor uniform on her bed; cloth-covered ruined aquarium beside her). Cutaway (`18:43`–`18:45`) to the **framed E08 trophy photo of Mari & Lara** directly beside the `女子最優秀選手賞 2026(令和8)年8月23日` plaque. Phone lights up vibrating on the pillow (`18:50`–`18:58`): **`着信 / ララ`**! Mari gasps (`18:59`).
  - `19:00`–`20:11`: **Midnight Phone Call:** Mari desperately calls `ララ！ララ！なあ聞こえてる？今どこ？沖島おるん？私そっち行こうと思って……`. Panting and running through dark moonlit Okishima woods (`19:05`, `19:29`, `19:44`, `19:56`), **Lara** cries back frantically through the phone: **`来ないで！絶対に来ちゃダメ！！私、あなたにもう会えないって伝えたくて電話したの……お願い、時間がないの……でもあなたにありがとうって伝えたくて……たくさん迷惑かけたけど、私、マリがいたから……お願い、これが最後になるかもしれない……`**. Mari shouts fiercely refusing farewell (`なんやねん！あんたもごんちゃんも、私絶対会いに行くからな！ララ！！`) -> **Lara screams brokenly (`19:58`–`20:03`): `もう会えないの！！魔女さまだってもう死んじゃったんだから！！`** -> abrupt disconnect beeps (`ツーツーツー`, `20:04`–`20:11`) leaving Mari frozen alone on her bed (`20:07`–`20:11`).
  - `20:12`–`20:28`: On Okishima's dark shoreline, **Lara's smartphone sinks slowly beneath black lake water (`20:12`–`20:14`)** as **Lisa** grips weeping Lara by the arm (`誰と電話をしていたの……もうこれっきりにして頂戴`, `20:15`–`20:24`), while Lara sobs uncontrollably (`20:25`–`20:28`).
  - `20:29`–`20:59`: Moon beside church cross (`20:29`–`20:32`) -> Mari's jagged broken window beside dried flowers in the blue tin can (`20:33`–`20:41`, single bright teardrop falling at `20:40`) -> cloth-draped broken aquarium (`20:42`–`20:46`) -> dimmed framed E08 photo of Mari & Lara (`20:47`–`20:52`) -> Mari's hand clutching her phone (`20:53`–`20:55`) -> black (`20:56`–`20:59`), over **Mari's utterly shattered, raw, tear-choked confession (`ちゃうねん、ララ……迷惑でいいねん……迷惑なあんたらに……ずっといてほしかってん……私……寂しがりなんやから！！`)**!
- **Audio & Performance (`CAV`):**
  - **ZERO musical score across the entire `2m25s` sequence (`18:34`–`20:59`)!!** Pure silence, phone buzz, telephone-filtered desperate shouting, harsh disconnect tone (`ツーツーツー`), water splash of the sunken phone, and **two raw, devastating vocal performances** (`菱川花菜` screaming through sobs `魔女さまだってもう死んじゃったんだから！！` and `川石奈奈` cracking completely open in private weeping `私……寂しがりなんやから！！`—stripping away Mari's entire 10-episode stoic armor!).

### `E10-OBS-014` | `21:00`–`22:29` | `七日後 10月4日` — Shōya & Luka Rally, Borrowed Red Boat & Umihebi Ambush Cliffhanger (`CAV`)
- **Visual (`CAV`):**
  - `21:00`–`21:40`: Bright morning sky -> Ōtsu house exterior with onscreen date **`七日後 / 10月4日`** (`October 4, 2026`, `21:04`–`21:07`). Mari ties her shoes in the dark hallway, steadies her gaze (`21:09`–`21:10`), slides open the door—and spots **Shōya playfully headlocking Luka** (`こいつ家ん前うろちょろしとったぞ！`). Luka apologizes sincerely (`大津さん、ごめん！俺昨日なんかダサかった……どうしたらいいかはまだわからへんけど……`); Shōya cracks a reluctant grin inviting Luka along (`しゃあない、お前もついてくるか？`).
  - `21:41`–`22:11`: Crisp lakeside transit (`21:41`–`21:53`): Shōya drives his blue motorcycle with Mari riding pillion in a red helmet (`サボんの下手くそやからなあ`) while Luka pedals madly behind on his road bike! At a golden sunset cove dotted with white roses (`21:54`–`22:11`), Shōya unveils a small red license-free outboard boat borrowed from a friend (`友達に借りたんや。免許なしでも乗れるやつ`) and puts on a life jacket (`危ないから俺も一緒やで`), bickering comically with cautious Luka (`ビビってんのか？`).
  - `22:12`–`22:29`: While Shōya & Luka argue, Mari steps quietly straight into the red boat alone (`22:12`–`22:16`). **Suddenly `ウミヘビ` (Umihebi, the blue-banded skull-headed sea serpent) rises smoothly right beside Mari (`22:17`–`22:20`)**, speaks **`待ちくたびれたぞ` (`22:20`)**, **coils tight around Mari's neck/torso (`22:22`), and yanks her straight overboard underwater in a huge white splash (`22:23`–`22:24`)!** Shōya & Luka freeze wide-eyed turning toward the splash (`22:25`–`22:27`) -> **hard cut to electric cobalt `つづく` card (`22:28`–`22:29`)** over Shōya's terrified scream **`茉里ーー！！`**!
- **Audio & Performance (`CAV`):**
  - Warm acoustic guitar/folk theme (`21:16`–`22:21`) provides brief, desperately needed sibling/allyship warmth and comedic relief—cutting DEAD on Umihebi's chilling low baritone **`待ちくたびれたぞ`** (`22:20`), sudden violent splash (`22:23`), and Shōya's raw scream **`茉里ーー！！`** slamming straight over the silent cobalt `つづく` card!

### `E10-OBS-015` | `22:30`–`24:00` | Ending Sequence ("Hearts Glow") & Verified Staff/Cast Credits (`CAV`)
- **Visual & Credits (`CAV`):**
  - `22:30`–`24:00`: Standard 90-second ED (`Hearts Glow` by Hana Hope, zero post-credits scene). Visible on-screen E10 credits (to be 1080p-zoom verified in Section 6):
    - **Script (`脚本`):** `いぬいまい`
    - **Storyboard (`絵コンテ`):** `小出卓史`
    - **Episode Directors (`演出`):** `伊藤慎之助 / 森 慶彦 / 小里明花 / 飯野慎也`
    - **Animation Directors (`作画監督`):** `小柏奈弓 / 秋竹斉一 / 谷 紫織 / 角田有希 / 廣江啓輔 / 永作友克`
    - **Cast (`22:37`–`22:40`, 17 roles):** `ララ (菱川花菜)`, `茉里 (川石奈奈)`, `グレイス (深見梨加)`, `ルカ (村瀬歩)`, `リサ (津田美波)`, `コータ (山本和臣)`, `ローワン (てらそままさき)`, `ラウラ (庄司宇芽香)`, `祥弥 (大野智敬)`, `誠 (真殿光昭)`, `江万 (住友七絵)`, `ウミヘビ (勝杏里)`, `アナウンサー (上田佳耶)`, `オペレーター (土井正昭)`, `運転士 (野瀬育二)`, `市役所職員 (新田京助)`, `釣り人 (長谷川 禄)`.

---

## 6. Targeted 1080p Still, 4 fps Strip & Lossless FLAC Verification (`FRM-HI` & `WAV`, Blind Pre-Freeze)

All targeted visual and lossless-audio extractions below were generated locally from primary read-only MKV (`RTX 3080 Ti` `-hwaccel cuda` NVDEC) and lossless `ep10.complete-audio.flac` (with explicit `-map N:a:0`) and inspected completely blind prior to opening any Specialist draft, Critical Review, or canonical E10 document.

### 6.1 Native 1080p Diagnostic Stills (`E10_ref_01`–`E10_ref_14`) & `4 fps` Strip (`E10_strip_mari_flash_17m03s.jpg`)
- **`E10_ref_01_rowan_shell_01m52s.jpg` (`01:52`, `FRM-HI`):** Confirms the cracked elevated giant clamshell revealing gaunt, unconscious **King Rowan** with cracked/scarred cheek and throat inside bioluminescent purple-cyan chamber light immediately after Grace's severed arm and the diagonal magenta beam (`01:49`–`01:51`).
- **`E10_ref_02_grace_face_01m56s.jpg` (`01:56`, `FRM-HI`):** Confirms **Grace's aged human-crone face** revealed under the melting red-rimmed hood as she gazes upward toward Rowan; a **dark-stone royal-style ring** is visible on the hand at the lower frame edge as violet-magenta flames begin consuming her body.
- **`E10_ref_03_lisa_badge_05m01s.jpg` (`05:01`, `FRM-HI`):** Confirms Lisa's human-world alias blue lanyard badge lying on the desk beside vials of cyan powder and a pink petal/scale: **`滋賀県 / 琵琶湖博物館 / 潮見 リサ (しおみ)`**, with small bottom ecological print reading **`この紙は琵琶湖のヨシを利用してつくられています`**.
- **`E10_ref_04_phone_nosig_06m29s.jpg` (`06:29`, `FRM-HI`):** Confirms Lara's smartphone screen (fireworks wallpaper) showing dead cellular reception (`×`), Wi-Fi warning (`!`), and depleted battery bar inside the underwater bone-spire chamber.
- **`E10_ref_05_shifts_07m14s.jpg` (`07:14`, `FRM-HI`):** Confirms the Baobab bakery shift roster columns **`武佐 / ララ / 石山 / 平田`**, with red diagonal strike-through lines crossing out Lara's **`9/28 月`, `9/29 火`, and `9/30 水`** shifts.
- **`E10_ref_06_rigmor_09m26s.jpg` (`09:26`, `FRM-HI`):** Confirms **Queen Rigmor (`リグモア`)** framed within a luminous white bloom—long dark blue hair, bangs veiling her eyes, serene closed-mouth smile, pale rib-patterned royal mermaid attire.
- **`E10_ref_07_tv_news_11m45s.jpg` (`11:45`, `FRM-HI`):** Confirms the morning broadcast chyron directly following Rowan's `"invisible to humans"` claim (`10:45`, `滋賀・近江八幡市`, **`沖島周辺に異常現象 / 湖を覆う“謎の花” / 生態系を脅かす事態に？`**) over floating white roses in Okishima harbor.
- **`E10_ref_08_rose_mutant_14m12s.jpg` (`14:12`, `FRM-HI`):** Confirms the grotesque brownish-blue amphibian/fish-like mutant creature emerging from the white rose's golden stamens with tiny limbs and sharp yellow slit-eye before lunging toward Luka (`14:13`–`14:14`).
- **`E10_ref_09_1792_dagger_16m17s.jpg` (`16:17`, `FRM-HI`) & `E10_ref_10_blade_blood_16m39s.jpg` (`16:39`, `FRM-HI`):** Confirms the 1792 climax flashback framing (the 1792 Prince aiming the dagger toward kneeling Lara before starlight transforms the blade into the eye-slit form piercing him) and the colossal monolith's blood-stained jagged teeth/blade iconography accompanying Rowan's blood-hunger doctrine.
- **`E10_ref_11_mari_flash_17m04s.jpg` (`17:04.00`, `FRM-HI`) -> Resolved by `E10_strip_mari_flash_17m03s.jpg` (`17:03.00`–`17:05.25`, `4 fps` contact strip, `FRM-HI`):**
  - Single-frame grab at `17:04.00` caught only the motion-blurred transition edge; the `4 fps` strip resolves the exact visual architecture:
  - Frames 1–4 (`17:03.00`–`17:03.75`): Lara facing forward against the glowing cyan dome, upper eyes veiled in shadow (`目隠れ`).
  - Frame 5 (`17:04.00`): Motion-blurred crimson/pink profile entry of Mari.
  - Frames 6–9 (`17:04.25`–`17:05.00`): Crystal-clear **`~1.25 s` crimson-lit close-up of Mari smiling warmly upward in left three-quarter profile** (subtle zoom/tilt-in—deliberately sustained visual beat, NOT a subliminal 2-frame blink).
  - Frame 10 (`17:05.25`): Hard cut to extreme close-up of Lara's huge starry blue eyes snapping open out of shadow with tear-bright lower lids and parted lips in stunned realization.
- **`E10_ref_12_trophy_photo_18m44s.jpg` (`18:44`, `FRM-HI`):** Confirms Mari's bedside display placing the framed E08 victory photo of Mari & Lara directly beside the `女子最優秀選手賞 2026(令和8)年8月23日` plaque.
- **`E10_ref_13_ed_staff_22m33s.jpg` (`22:33`, `FRM-HI`) & `E10_ref_14_ed_cast_22m38s.jpg` (`22:38`, `FRM-HI`):** Verifies 100% of E10 staff & cast credits at native 1080p, including Animation Director cooperation (`作画監督協力: 長友かれん`), `ラウラ (庄司宇芽香)`, and `ウミヘビ (勝 杏里)`.

### 6.2 Lossless FLAC Audio Verification (`E10_wav1`–`E10_wav6`, `WAV`)
- **`E10_wav1_grace_death.wav` (`01:50`–`02:36`, `WAV`):** Confirms Grace's guttural, ragged, devastated **`ローワン……`** (`01:55`) delivered in raw longing/recognition rather than rage; crackling violet-magenta flames; Lisa's cold clinical detachment (`これで魔女は消えた`); brief `ウミヘビ` rise (`02:23`); and Rowan's hollow, raspy disembodied awakening (`聞こえる……誰だ……`, `02:32`–`02:36`).
- **`E10_wav2_mari_konchan.wav` (`06:55`–`07:08`, `WAV` — Principal Self-Correction Logged):** Confirms the glassy transition ringout (`06:55`–`06:56`) dying into complete unscored bedroom silence, followed by Mari's fragile, broken whisper **`ゴンちゃん……`**, long silent pause, **`ララ……`**, pause, and pleading Kansai **`帰ってくるやんな`**. **Explicit Self-Correction:** In initial continuous-AV notes (`E10-OBS-005`), Principal tentatively transcribed `こんちゃん`; lossless FLAC inspection (`E10_wav2`, `E10_wav4`, `E10_wav5`) confirms a clearly voiced initial **`ゴ` (`ゴンちゃん`)** across all four spoken occurrences (consistent with untouched ABEMA Japanese SRT Cues `69`, `261`, `262`, and `289`).
- **`E10_wav3_rowan_dareda.wav` (`15:36`–`17:12`, `WAV`):** Confirms unscored cavern echo for Rowan's lethal opening command (`できることはある / お前の刃で刺し貫けばよい。愛する者を`, `15:36`–`15:46`) and Lara's tiny stunned `えっ……`, followed by somber tragic orchestral strings entering at `15:47`, sharp metallic unsheathing (`16:06`), crystalline blade ring (`16:11`), wet slash/blood SFX (`16:35`), crystalline chime (`16:44`), pulsing heartbeat + rising strings into Rowan's thunderous **`誰だ！！`** (`17:02`–`17:03`, Lara sharp gasp `はっ`), bridging the `~1.25 s` crimson Mari insert (`17:04.00`–`17:05.00`) straight into reverberant **`お前が本当に愛する者は……誰だ！！`** (`17:06`–`17:11`).
- **`E10_wav4_mari_outburst.wav` (`17:55`–`18:33`, `WAV`):** Confirms rising tense strings under Makoto (`それ、嘘やないな…`) plus soft background TV news (`滋賀県は今夜、緊急の対応本部を設置し……`), escalating into Mari's raw, vocal-cracking Kansai scream **`おばさんはゴンちゃんやし！！ ゴンちゃんは窓から出ていったし！！ ララは人魚なんやからーー！！`** (voiced `ゴンちゃん` both times). **Score hard-cuts to total musical silence at `18:22`** right on the scream peak, exposing clattering fleeing footsteps + choked sobs (`18:23`–`18:25`), stunned `えっ……`, 5 s silence over distant TV broadcast (`かつてないこの湖上の異変は……`), and Makoto's quiet dazed `今……なんて言うた？` (`18:30`–`18:32`).
- **`E10_wav5_midnight_call.wav` (`18:34`–`20:59`, `145.0 s`, `WAV`):** Confirms **`100%` unscored acoustic purity across the entire `2m25s` sequence**:
  - `18:34`–`19:00`: Deep night room silence + faint bedding rustle -> five phone vibration pulses on pillow (`18:50`–`18:59`) -> Mari's stunned gasp (`18:59`) -> pickup click (`19:00`).
  - `19:00`–`20:03`: Dual vocal breakdown—telephone-filtered Lara panting and sprinting (`マリ……マリ……`), shrieking **`来ないで！！絶対に……来ちゃダメ！！`** (`19:17`–`19:21`), sobbing gratitude (`お願い、時間がないの……でもあなたにありがとうって伝えたくて……たくさん迷惑かけたけど、私、マリがいたから……`, `19:31`–`19:40`), and pleading (`お願い……これが最後になるかもしれない`, `19:47`–`19:50`). Mari refuses fiercely (`なんやねん！あんたも、ゴンちゃんも、私絶対会いに行くからな！ララ！！`, `19:51`–`19:58`, confirming voiced `ゴンちゃん` a fourth time). Climax (`19:58`–`20:03`): Lara shrieks at full vocal fracture **`もう会えないの！！魔女さまだってもう……死んじゃったんだから！！`**, instantly cut dead on Mari's breathless `はっ` (`20:03`).
  - `20:04`–`20:11`: Stark repeating electronic disconnect beeps (`ツーツーツー`) over dead silence + Mari's tiny stunned gasp (`20:06`).
  - `20:12`–`20:28`: Shoreline cut—Lara's trembling hyperventilation + Lisa's icy, tightly controlled menace (`誰と……電話をしていたの` `20:12`–`20:15`, long breathy silence, `もうこれっきりにして頂戴` `20:22`–`20:24`), quiet water sink/splash, Lara collapsing into helpless weeping (`20:25`–`20:28`).
  - `20:29`–`20:59`: 5 s total stillness (`20:29`–`20:34`), then Mari's private, unperformed hiccupping sniffles (`20:34`–`20:41`) cracking open into devastated Kansai confession: **`ちゃうねん……ララ……迷惑でいいねん……迷惑なあんたらに……ずっといてほしかってん……私……寂しがりなんやから！！`** (`20:41`–`20:58`; note plural **`あんたら`** encompassing BOTH Lara and Grace/Gon-chan!).
- **`E10_wav6_umihebi_cliff.wav` (`22:14`–`22:31`, `17.0 s`, `WAV`):** Confirms warm acoustic guitar/folk cue under Shōya (`あ、茉里！ライフジャケットは着な！`) and Luka (`聞いてもうあかん！` / Shōya `うるさいやつやな、あかんあかん言うて……`), which **hard-cuts dead at `22:20`** on **`ウミヘビ`**'s deep, resonant, subtly flanged baritone (`勝 杏里`, **`待ちくたびれたぞ`**) overlapping the tail of distant banter (`何が終わるん？`) over an ominous low hum -> Mari's sharp muffled gasp/grunt (`うっ！`, `22:22`) -> immediate violent water plunge/splash (`22:23`–`22:24`) -> Shōya/Luka's stunned `いく… / あ、え？ / え？` -> sharp horrified breath + rushing water/wind swell (`22:26`–`22:27`) -> Shōya's full-throated unscored scream **`茉里ーー！！`** (`22:28`–`22:29`) over the `つづく` card, slamming straight into Hana Hope's ED opening breath (`わた—`) at `22:30`.

---

## 7. Principal Blind Provisional Analytical Takeaways (Pre-Specialist / Pre-Corpus)

1. **The `17:04` Crimson Mari Flash + `19:17`–`20:03` Panic Warning as Causally Linked Structural Hinge:** Directly paired with Rowan's command to *"pierce the one you truly love"* (`愛する者を刺し貫け` / `お前が本当に愛する者は……誰だ！！`), the sustained `~1.25 s` crimson-lit smiling insert of Mari (`17:04.00`–`17:05.00`) snaps Lara's eyes out of shadow (`17:05.25`) into horrified recognition—immediately explaining why Lara risks Lisa's surveillance to flee into the woods at midnight and scream **`来ないで！！絶対に……来ちゃダメ！！`** (`19:17`–`19:21`). The audiovisual editing binds Lara's awakening love for Mari directly to mortal dread that her own light/blade will turn against Mari if Mari approaches Okishima.
2. **Silence as E10's Defining Formal Instrument:** E10 weaponizes abrupt score drop-outs (`18:22` living-room outburst; `22:20` Umihebi ambush) and sustained zero-score stretches (`06:50`–`07:07` dark bedroom; `14:16`–`14:44` Luka's blue-streetlamp breakdown; and especially the **`2m25s` completely unscored midnight phone call & private crying confession `18:34`–`20:59`**). Stripping all orchestral insulation exposes Mari's total emotional dismantling (`私……寂しがりなんやから！！`, plural `あんたら` binding Lara and Grace/Gon-chan into one lost makeshift family) and Lisa's chillingly calm domestic terror (`もうこれっきりにして頂戴`).
3. **Rowan's Tragic Sincerity vs. Epistemic Blindness (Immediate Formal Irony):** `てらそままさき`'s majestic, grief-laden delivery over Rigmor's flashback renders Rowan's hatred of human despoliation deeply felt rather than cartoonish—yet the direction immediately refutes his claim of merfolk exclusivism (`あの光は我々人魚にしか見えぬものだ！`, `11:37`–`11:41`) by carrying the exact musical ostinato straight across the cut into a `10:45` terrestrial TV broadcast (`沖島周辺に異常現象`) and toxic ecological fallout (`12:28`–`14:14`), exposing Rowan's closed royal ideology against visible catastrophic reality.
4. **Grace's Death & Umihebi's Continuity:** Grace's ragged dying **`ローワン……`** (`01:55`) framed against her revealed aged human-crone face and dark-stone ring (`E10_ref_02`) reframes her final breach not simply as monstrous vengeance against Lara, while Umihebi's silent witness at `02:23` and sudden voiced abduction of Mari at `22:20` (`待ちくたびれたぞ`) open a major third-faction causal thread entering E11.
5. **Supporting Ensemble Weight (Shōya, Makoto, Ema, Luka):** E10 grants crucial grounded domesticity—Makoto's gentle peach-offering (`06:32`) and quiet perception (`それ、嘘やないな`), Shōya's silent hallway vigil (`07:45`, `17:39`) culminating in his protective morning boat-rescue rally (`21:14`–`22:29`), and Luka's honest adolescent collapse (`14:16`–`14:43`) followed by morning accountability (`俺昨日なんかダサかった`).

> **Seal Confirmation:** Sealed `FROZEN` at `blind_order_achieved: true` prior to opening any E10 Specialist draft, Critical Review, or canonical E10 corpus artifact.
