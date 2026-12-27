---
artifact_id: SYL_AV_E12_OBSERVATION_LOG_FROZEN
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — E12 Independent Principal Audiovisual Observation Log

> **Freeze State:** `FROZEN` (Parts 1–4 `E12-OBS-001`–`E12-OBS-018` completed and written to disk under strict pre-receipt blindness `blind_order_achieved: true`; Section 6 lossless PCM wrap-up appended after Specialist A's compact completion receipt arrived in system notifications — `partial_spec_a_receipt_exposure_prior_to_sec6_seal: true`, zero specialist files opened, all Specialist A receipt items strictly excluded from Section 6; zero Specialist B/C, Critical Review, or canonical E12 corpus exposure)
> **Episode:** E12 — 第12話「さよならララ」 (*Sayonara Rara*) [Series Finale]
> **Principal Analyst:** Gemini Neon (`gemini-4-neon-xhigh`, local Antigravity inspection route)
> **Repository Basis Commit:** `0b4946733f1fafdf009e85b3d6b41b48ed8df615` (`origin/main`)

---

## 1. Source Identity, Verification & Calibration Lock

- **Video Source (Read-Only):** `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 12 (1080p) [47938DD3].mkv`
  - **Size / Duration:** `1,468,460,943` bytes (`1440.125 s`, `24:00.125`), H.264 1920×1080 `yuv420p` `23.976 fps`, AAC stereo 44.1 kHz (`jpn`), embedded ASS (`eng`)
  - **SHA-256:** `1826d544f556931f5b59a45b531f639b201d396ae91a719ec565d3d5ca81832b`
- **Complete Lossless Audio Source:** `[external-primary-source-root]\03_ai_analysis\audio\ep12.complete-audio.flac` (`1440.124807 s`, `mkv_minus_flac_dur_s: 0.0002`)
  - **SHA-256:** `171f209316e069ec0743d8b1de829d553204b0b9c6ae4101f09fea24d6c56fc3` (`register_lock_match: true`)
- **Untouched ABEMA Japanese SRT:** `[external-primary-source-root]\japanese_subtitles\さよならララ.S01E12.さよならララ.WEBRip.ABEMA.ja[cc].srt` (`376` cues, `25,790` bytes)
  - **SHA-256:** `6b627aa81448778527ff194a27cd3532ff28a236afe6d4006f2ac816b7c0a2e6`
  - **Aligned Derivative Witness Lock:** Aligned SRT `99af5a75...`, Aligned ASS `ad1dd27e...` (`register_lock_match: true`), `abema_vs_aligned_text_identical: true` (`0` text diffs across `376` cues).
- **Bundle & Index Locks (Verified Match Against `SYL_SOURCE_REGISTER.md`):**
  - Bundle ZIP `24290a64...`, `dialogue_index.csv` `3dd21286...`, `manifest.csv` `c1a17bbe...` (`all_register_locks_match: true`, `757` frames, `0.000 s` to `1439.094 s`).
- **Timestamp Calibration (MKV vs. ABEMA):** Constant offset **`-0.137 s`** (`MKV = ABEMA - 0.137 s`; onset MAD `0.0165 s`, three-window local offsets `[-0.133, -0.163, -0.141]`, activity F1 `0.917284`, `drift_correction: "none required"`). Video timestamps below follow MKV stream time (`0.000 s` origin).
- **Working Media (GPU NVDEC/NVENC):** 4 overlapping 720p MP4 segments (`E12_seg1` `00:00`–`06:10`, `E12_seg2` `06:00`–`12:10`, `E12_seg3` `12:00`–`18:10`, `E12_seg4` `18:00`–`24:01`; RTX 3080 Ti `-hwaccel cuda` + `h264_nvenc`), plus 18 native-1080p diagnostic stills, 2 high-fps motion strips, and targeted lossless PCM WAV excerpts in `01_Working_Media\E12\diag\`.

### Exposure & Isolation Attestation (Pre-Freeze)
- **Canonical E12 analytical corpus exposure:** `NONE` (zero canonical E12 deep reading, E12 checkpoint, monographs, ledgers, or E12 evidence-debt records opened prior to observation freeze). Note: Principal carries prior operational governance disclosures `EXP-001`–`EXP-005` recorded in `AUDIT_EXECUTION_MANIFEST.md` (which remain strictly excluded from supporting direct observations); Specialists A/B/C and Critical Reviewer remain `100%` blind (`blind_order_achieved: true`).
- **Specialist A/B/C exposure:**
  - **Parts 1–4 (`E12-OBS-001`–`E12-OBS-018`):** `NONE` (`blind_order_achieved: true` — all four continuous-AV segment passes, 18 native-1080p still inspections, and both high-fps motion strips were written to disk before any Specialist A/B/C receipt arrived).
  - **Section 6 (Lossless PCM wrap-up & preliminary Pass 2–5 synthesis):** `partial_spec_a_receipt_exposure_prior_to_sec6_seal: true` — Specialist A's compact completion receipt arrived asynchronously prior to appending Section 6. Principal did NOT open `SYL_AV_E12_SPEC_A_CHARACTER.md` (nor any Specialist B/C or Critical Review file) before sealing this document, and strictly excluded every detail noted in Specialist A's receipt from Section 6; all Section 6 statements derive solely from Principal's direct playback of `E12_pcm_01`–`07` and already-frozen Parts 1–4.

---

## 2. Principal Direct Observation Log — Part 1 (`00:00`–`06:10`, `E12_seg1`)

### `E12-OBS-001` | `00:00`–`00:34` | Cold Open — Rowan's Broken Royal Spear, Chorus of Voices & Blade Flashback (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_01_rowan_spear_00m05s.jpg`):**
  - `00:00`–`00:04`: Blinding white impact flash fades to Lara's shocked side profile as glassy/crystalline shards drift past her (`00:01`–`00:04`).
  - `00:05`–`00:07` (`E12_ref_01` at `00:05.5`): Rowan stands before his spiky violet conch throne extending his right hand gripping a **short snapped wooden/brown haft** (the broken handle of the royal spear), while a bright white horizontal energy slash cuts across the lower foreground and a **broken U-shaped metallic spear/trident prong** spins away toward upper-left.
  - `00:08`–`00:21`: Rapid soft-lit memory montage intercut with rose-red light wisps dissolving across Lara's chest (`00:12`–`00:14`):
    - `00:08`–`00:11`: Three smiling mermaid sisters (pink-haired, blue-haired, red-haired) calling `ララ`.
    - `00:15`–`00:20`: Surface-world connections calling Lara's name: a smiling blond youth with hoop earrings (`ララちゃん`, `00:15`–`00:16`), brown-haired bakery chef (`ララさん`, `00:17`), dark-haired masked female coworker with a blue floral stud earring (`ララちゃん`, `00:18`), and Luka holding his paintbrush (`ララ`, `00:19`–`00:20`).
  - `00:21`–`00:27`: Wide shot of Grace's curtained mirror chamber with Mari standing on the central islet (`00:21`–`00:22`), cutting to Mari's steady close-up (`00:23`) and then an extreme macro close-up of Lara's blue iris (`00:24`–`00:27`).
  - `00:28`–`00:32`: Flashback to the 18th-century deck: the silver dagger with wrapped hilt hangs horizontally before a blue-coated figure (`00:28`–`00:30`); Lara's terrified blue eye gleams reflected in the blade (`00:31`–`00:32`).
  - `00:33`–`00:34`: Solid cobalt-blue impact frame paired with a heavy wet thump.
- **Audio & Performance (`CAV`):**
  - Sharp metallic ring/shatter at `00:00`–`00:03`, followed by sparse, aching solo piano under layered voices calling `ララ` / `ララちゃん` / `ララさん`. Mari's quiet, probing question over Lara's iris — **`ララ、本当は……何が欲しかったの？`** (`00:23`–`00:27`) — cuts directly into the cold metallic chime of the 18th-century dagger (`00:28`–`00:30`).

### `E12-OBS-002` | `00:35`–`01:41` | Throne Chamber — Forced Reversion to Mermaid Form, Rowan's Decree & Structural Rupture (`CAV`)
- **Visual (`CAV`):**
  - `00:35`–`00:43`: Lara's hands slap onto the stone floor; her crimson-and-pink scaled mermaid tail curls beneath her (`00:35`–`00:39`). Rowan gazes down weakly before slumping back against his conch throne (`00:40`–`00:43`).
  - `00:44`–`00:54`: A crackling magenta energy fissure splits the chamber wall behind Lisa; Lisa gasps and rushes to Rowan (`00:44`–`00:45`), while Lara stares in trembling disbelief (`00:46`–`00:49`). A wide shot frames Lara from behind in full crimson mermaid tail facing Lisa tending Rowan across the glowing pool (`00:50`–`00:52`). The magenta fissure cracks a sculpted stone mermaid face cleanly across the bridge of its nose (`00:53`–`00:54`).
  - `00:55`–`01:04`: Cut to black (`00:55`) -> the snapped blue-black **U-shaped royal spear prong** sinks slowly beneath the cyan-pink pool surface (`00:56`–`01:00`). Rowan drops the remaining broken wooden spear handle into the pool from Lisa's arms (`01:01`–`01:04`).
  - `01:05`–`01:27`: The magenta glow extinguishes, leaving a deep raw structural crack (`01:05`–`01:07`). Camera tilts down to Lara slumped on hands and tail (`01:08`–`01:16`). Lisa glares fixedly beside Rowan (`01:17`–`01:21`). Tears drip from Lara's nose and eyes onto the stone floor (`01:22`–`01:26`).
  - `01:28`–`01:41`: Close-up on Rowan's lower jaw (`01:28`–`01:29`) -> Lisa turning alarmed as jets of seawater burst through the cracked wall (`01:31`–`01:38`) -> wide shot of the flooding chamber (`01:36`–`01:38`) and Lara staring wide-eyed (`01:39`–`01:41`).
- **Audio & Performance (`CAV`):**
  - **Rowan** speaks with breathless, failing physical strength yet unyielding ideological certainty: `美しい……お前のあるべき姿だ` (`00:37`–`00:43`), `我が王家の槍の力で、薬の呪いを払った` (`00:58`–`01:04`), `醜い人間どもの足は、光を汚し、お前の瞳を曇らせる` (`01:06`–`01:13`), `今こそ、プリンセスの定めを果たせ。お前の刃で愛する者を刺し貫き、その光を清め、そして醜い人間どもを……` (`01:14`–`01:26`).
  - **Lara** whispers a stunned `何を……` (`01:13`–`01:14`), then bursts out crying **`わからない！`** (`01:26`–`01:27`), cutting Rowan off. Rowan answers with icy dismissal: `わからなくてよい` (`01:28`–`01:30`).
  - **Lisa** shifts from terrified daughter (`お父様！お父様！`, `00:45`–`00:49`) to urgent crisis command (`だめ、崩れ始めた！ララ、お父様を！`, `01:36`–`01:40`) over roaring water breach SFX. Zero musical underscore throughout `00:35`–`01:41`.

### `E12-OBS-003` | `01:41`–`02:26` | Surface Crisis — Mari Exits the Tunnel, Otsu TV Broadcast, Sōta's Panic Call & Kōta's Collapse (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_02_tv_news_01m53s.jpg`, `E12_ref_03_kota_blisters_02m25s.jpg`):**
  - `01:41`–`01:47`: Mari emerges from a stone tunnel mouth into green island forest daylight, soaking wet and panting (`01:41`–`01:43`); wide high-angle shot frames her tiny on mossy steps amid dense trees (`01:44`–`01:47`).
  - `01:48`: Prismatic 8-pointed star chime flash.
  - `01:49`–`01:59` (`E12_ref_02` at `01:53.5`): Magenta-red abnormal sky hangs over Lake Biwa littered with white roses. News broadcast graphics read: round badge **`困惑`**, headline **`大津市で異常現象 / 空が赤く変色、原因は不明`**, subhead **`"原因不明のガス"発生か？`**, left chyron **`滋賀・大津市 / きょう`**. Cut (`01:55`–`01:59`) to **Mari's father** in their tatami living room wearing a yellow `HOP:` T-shirt, brushing his teeth while watching TV as his phone vibrates in his hand.
  - `02:00`–`02:09`: On the rose-covered shoreline beside the red motorboat, **Sōta** (teal shirt with strawberry patch) yells into his smartphone while **Himeka** bends over breathless beside him (`02:00`–`02:04`). Cut to Mari's father freezing mid-brush as **Mari's grandmother** (short silver-blonde hair, glasses, dark turtleneck) steps into the doorway behind him (`02:05`–`02:09`).
  - `02:10`–`02:26` (`E12_ref_03` at `02:25.0`): On Okishima's shore beneath the pink sky and the towering black vertical monolith rising out of Lake Biwa (`02:10`–`02:11`), **Kōta** stands watching the water while **Lisa** approaches hurriedly (`02:12`–`02:22`). Lisa gasps (`02:23`): macro close-up of **Kōta** (`02:24`–`02:26`, `E12_ref_03`) reveals heavy-lidded, exhausted eyes above his black mask and **pale foaming/bubbling blister patches spreading visibly along the side of his neck** as he buckles forward.
- **Audio & Performance (`CAV`):**
  - Distant helicopter rotor beats (`01:44`–`01:47`) ground Mari's return to the surface world. Neutral female TV anchor reports ecological anomalies (`滋賀県琵琶湖では今月、新種の水生植物が確認されて以降、未確認の微生物の発見や生態系の乱れなど……`, `01:51`–`01:59`).
  - **Sōta** delivers urgent Kansai-dialect panic over phone-filtered audio (`おとん、聞こえる？マリが……マリがいぃひんねん！ボートが……俺らも探してんけど、あかんねん！どこにも電話してんけど……`, `02:00`–`02:09`), eliciting Mari's father's stunned `ん？マリ？`.
  - **Lisa** reports briskly and anxiously to Kōta (`コウタ！屋敷が崩れ始めた。魔女の力が解け始めている。お父様も力をどんどん失って……もう時間がない！`, `02:10`–`02:23`), breaking off in horror as Kōta wheezes and collapses (`02:24`–`02:26`).

### `E12-OBS-004` | `02:27`–`04:31` | The Collapsing Clamshell Vault — Lara's Refusal & The Sleeping Sisters' Hateful Inversion (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_04_sisters_vault_03m27s.jpg`):**
  - `02:27`–`02:39`: Violet-lit crumbling underwater palace (`02:27`–`02:30`) cuts into the fracturing dome of the giant-clamshell vault (`02:31`–`02:39`). Lara swims down cradling unconscious Rowan and settles him inside an open luminous shell (`02:35`–`02:39`).
  - `02:40`–`03:13`: Warm amber shafts fall through dust and rockfall. Lara bows her head (`02:40`–`02:44`), gazes at unconscious Rowan (`02:45`–`02:49`), then weeps as her protest mounts (`02:50`–`03:07`), shown wide amid dozens of dark shells (with one small pink-haired sister visible in a lower-left shell at `02:58`–`03:07`). At **`03:08`**, a stark 1-second cobalt-blue/black subliminal flash cuts in: **Mari's silhouette standing centered inside massive jagged jaws, a bright star-glowing cross at her chest**. Cut back (`03:09`–`03:13`) to Lara's bowed, shadowed face.
  - `03:14`–`03:45` (`E12_ref_04` at `03:27.5`): Glowing shells open around Lara as sleeping mermaid sisters whisper with eyes closed and serene smiles: pink-haired sister **`ルナ`** (`03:18`–`03:21`), red-haired sister (`03:27`–`03:29`, `E12_ref_04`, delicate cross-hatched marks on cheek/shoulder), and purple-haired sister wearing white shell earrings (`03:30`–`03:31`). Lara turns wide-eyed and tearful (`03:22`–`03:26`, `03:32`–`03:34`), surrounded by glowing open shells (`03:35`–`03:41`).
  - `03:42`–`04:23`: Extreme close-up of Lara's trembling tear-filled violet eye (`03:42`–`03:51`) as the red-haired sleeping sister begins weeping from closed eyes (`03:52`–`03:55`). At `04:03`–`04:07`, a **blood-crimson visual takeover** floods the vault as black silhouettes of dozens of merfolk (tridents raised, red palace spires behind) loom before Lara. Flash (`04:08`–`04:10`) of the 18th-century dagger reflecting Lara's frightened eye; red-lit wide shot of Lara huddled on the shells (`04:11`–`04:13`); **at `04:14`–`04:17`, the silver dagger's blade morphs organically into an elongated pale fish-head with a concentric eye whose needle-toothed jaws hinge wide open around a vivid cobalt-blue interior!** Extreme close-up of Lara's dilated eye (`04:18`–`04:19`) snaps to **solid black (`04:20`–`04:23`)**.
  - `04:24`–`04:31`: The purple palace crumbles further (`04:24`–`04:29`); cut to Lara underwater gritting her teeth with large tear bubbles rising off her cheeks (`04:30`–`04:31`).
- **Audio & Performance (`CAV`):**
  - Deep underwater rumble and drifting debris throughout. Lara's voice drops to hollow defeat (`もう……どこにも帰れない。陸の世界にも、どこにも`, `02:42`–`02:49`), then breaks upward in raw, tear-choked defiance: **`お父様……お父様！人間たちは醜くなんかない！人間たちと過ごした日々は、私にかけがえのないものをくれた！できるわけないの！愛する者を……刺し貫く……なんて……`** (`02:51`–`03:13`), severed mid-sentence by the heavy sub-bass thump of the `03:08` jaws/Mari flash.
  - The sleeping sisters' whispered chorus (`ルナ` named by Lara at `03:23`) enters with eerie, breathy tenderness (`ララの声が聞こえる……光あるプリンセスの声が……愛する妹の声が……ララ、光を与えて。私たちに。あなたならそれができる`, `03:13`–`03:44`), then turns without pause into collective hatred (`だから今度こそ、刺し貫いて。人間の魂を。醜い人間たちの心を……憎い、人間たちが憎い……私たちから光を奪った、愛するあなたの気持ちを裏切った人間たちが……憎い！`, `03:46`–`04:09`).
  - Over the morphing fish-jaw dagger (accompanied by wet, organic squelching SFX, `04:15`–`04:17`), a chill accusatory voice whispers into pitch black: **`あなただって本当は……今も、あの憎しみが消えないから……ずっと……泣いてるんでしょ？`** (`04:11`–`04:23`).

### `E12-OBS-005` | `04:32`–`05:54` | Special E12 Opening Credit Sequence — Lara's Weeping Ascent & Crisis Montage (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_05_empty_bowl_05m46s.jpg`):**
  - **No standard upbeat OP.** Instead, `04:32`–`05:54` runs an `82 s` bespoke credit sequence over continuous narrative/environmental imagery:
    - `04:32`–`04:58`: Lara swims frantically upward weeping in deep blue water (`04:32`–`04:40`) past blooming white roses and drifting petals (`04:41`–`04:58`, `原作 キネマシトラス`).
    - `04:59`–`05:12`: Series title **`さよならララ / Goodbye, Lara`** appears over Lara drifting suspended in light shafts (`04:59`–`05:09`); at `05:10`–`05:12`, the **white star-blossom ornament detaches from the tip of Lara's red braid and drifts loose into the water**.
    - `05:13`–`05:54`: Staff credit montage across the pink-sky crisis zone: the towering black monolith radiating red coral tendrils across Lake Biwa (`05:13`–`05:24`), a lone white daisy under falling petals (`05:25`–`05:29`), lakeside concrete sluice structures (`05:30`–`05:33`), Otsu cityscape (`05:34`–`05:38`), a plastic mermaid doll adrift among white roses and a red bottle cap (`05:39`–`05:40`), Mari's father driving intently (eyes in rearview mirror) with Mari's grandmother phoning beside him (`05:41`–`05:44`), **Mari's bedroom desk (`05:45`–`05:49`, `E12_ref_05`, `アニメーション制作 Kinema citrus`)** showing red boxing headgear top-left, the **empty red-rimmed glass fishbowl holding a blue aquarium net and blue clip**, rumpled black cat bedding, and the green-roofed church steeple with white cross outside the window, and finally an extreme close-up of the **black monolith's concentric eye-ring and vertical toothed fissure** (`05:50`–`05:54`, `監督 小出卓史`).
- **Audio & Performance (`CAV`):**
  - Sparse, mournful **solo piano + ethereal wordless female vocalise** (`yuma yamaguchi`) replaces the regular theme song completely, maintaining unbroken tragic momentum into the Okishima shore transition (`05:55`–`05:59`).

### `E12-OBS-006` | `05:55`–`06:10` | Okishima Shore Transition — Mari Finds Lisa Cradling Kōta (`CAV`)
- **Visual (`CAV`):**
  - `05:55`–`05:59`: A single white pink-tipped rose petal flutters down onto damp earth between wet brown school loafers (Mari).
  - `06:00`–`06:10`: Framed between dark shoreline trees, Lisa sits alone on the sand cradling unconscious, foaming/blistered **Kōta** (`06:03`–`06:04`), shoulders shaking with tears dripping down her chin (`06:05`–`06:07`). Mari emerges from the woods catching her breath (`06:08`), and Lisa whips her gaze toward Mari (`06:09`).
- **Audio & Performance (`CAV`):**
  - Final piano cadence decays into quiet lakeside breeze, Lisa's soft choked sobs (`06:03`–`06:07`), and Mari's sharp surprised gasp (`06:08`).

---

## 3. Principal Direct Observation Log — Part 2 (`06:00`–`12:10`, `E12_seg2`)

### `E12-OBS-007` | `06:10`–`08:48` | Okishima Shore — Lisa's Ideology vs. Mari's Embodied Epistemology & Kōta's Confession (`CAV`)
- **Visual (`CAV`):**
  - `06:10`–`06:28`: Wide shoreline framing places Lisa kneeling with Kōta at left and Mari standing motionless at right beneath the pink sky. Mari steps slightly in concern before stopping at Lisa's warning (`06:14`–`06:16`).
  - `06:30`–`06:35`: Brief 2-second memory flash of the dark lakeside night and Lara weeping (`06:31`–`06:32`), cutting back to Mari's resolved gaze (`06:33`–`06:35`).
  - `06:36`–`07:05`: Lisa looks down, exhales heavily (`06:39`–`06:40`), and points Mari toward the distant towering monolith veiled in mist (`06:42`–`06:51`). Mari bows her gaze politely and walks past Lisa and Kōta into the shore path (`06:57`–`07:05`).
  - `07:06`–`07:32`: Rear medium shot of Mari marching steadily toward the giant monolith (`07:06`–`07:12`). At Lisa's warning, Mari stops and looks back (`07:13`–`07:16`). Kōta blinks weakly open in Lisa's lap (`07:17`–`07:18`). Mari gazes up at the monolith (`07:27`–`07:31`) before answering calmly over her shoulder.
  - `07:33`–`08:12`: Extreme close-up of Lisa's green slit-pupiled eye behind blue bangs (`07:33`–`07:36`, `07:48`–`07:55`) intercut with Mari's attentive, steady eyes (`07:37`–`07:47`) and a tranquil insert of a single white rose floating among green lakeside reeds (`08:04`–`08:07`) as Lisa's composure shatters into screaming grief.
  - `08:13`–`08:27`: Mari turns her head calmly toward Lisa (`08:13`–`08:14`), then stands framed directly in front of the colossal blade-monolith (`08:19`–`08:22`) before walking off toward the mist (`08:23`–`08:27`).
  - `08:28`–`08:48`: On the quiet shore, Kōta lies in Lisa's arms gazing up at her (`08:33`–`08:42`) as a single tear falls from Lisa's face onto his chest (`08:37`–`08:39`). Close-up of Lisa flushed red with streaming tears (`08:43`–`08:48`), biting her lip in anguish.
- **Audio & Performance (`CAV`):**
  - Helicopter rotor blades thrum faintly during `06:22`–`06:42`, then drop out to wind, water lapping, and crisp footsteps (`06:58`–`07:12`). Zero BGM throughout the entire confrontation (`06:10`–`08:48`), heightening raw vocal contrast.
  - **Lisa** shifts from icy territorial dismissal (`なぜあなたがここに？ / 来ないで！何しに来たの？`, `06:11`–`06:19`) to exhausted surrender (`ララはすぐ向こう、霧深いあの場所にいるはず……行って`, `06:41`–`06:55`), to solemn warning (`死ぬわよ。あの場所に行けば、あなたは死ぬ`, `07:12`–`07:17`), to philosophical indictment (`本当の光は人間には見えない。人魚も人間もかつては同じ海からやって来た。でもあなたたちは目を閉ざすことを選んだの`, `07:34`–`07:50`), and finally into a jagged, choking breakdown (`ただの人間が！ララを……私たちを理解することなんてできない！光から、本当の愛から目を背けたあなたたちに……ララがわかるわけない！`, `07:55`–`08:11`).
  - **Mari** maintains disciplined, formal politeness (`ララには来るなって言われました`, `ありがとうございます`, `私には見えません。ララの心なんて`), pivoting for one decisive Kansai line that rejects mystical omniscience in favor of direct physical presence — **`近づかんとわからへんから`** — before closing politely **`だから行きます`** (`08:15`–`08:26`).
  - **Kōta** whispers weakly yet unmistakably to Lisa: **`愛する者を……刺し貫くなんて……僕もララ様にさせたくない。愛する人が……僕にもいるから……`** (`08:29`–`08:41`). Lisa answers in a tear-broken whisper that collapses her own anti-human posture under love and grief: **`大っ嫌い……人間なんて……`** (`08:44`–`08:48`).

### `E12-OBS-008` | `08:49`–`09:51` | Fire Rescue Arrival & Sōta–Himeka–Mari Phone Call (`CAV`)
- **Visual (`CAV`):**
  - `08:49`–`08:54`: Mist swirls around the lower tip of the monolith hovering above red coral and pale shallows.
  - `08:55`–`09:00`: Red emergency truck marked **`広域消防局`** parks by the lakeside; two uniformed firefighters (`広域消防` jacket, helmet in hand) stand behind **Sōta** and **Himeka** as Sōta answers his phone.
  - `09:01`–`09:51`: Mari walks through mist (`09:01`–`09:04`) onto a **shoreline carpeted completely in pale-violet and white clamshells (`09:05`–`09:06`)** directly beneath the giant floating blade (`09:07`–`09:17`), speaking on her phone. Himeka leans urgently into Sōta's handset (`09:21`), then stands beside Sōta gazing out across Lake Biwa toward Okishima and the monolith (`09:35`–`09:36`) with downcast guilt (`09:40`–`09:42`). Mari smiles gently (`09:43`–`09:48`), ends the call, and looks steadily ahead (`09:49`–`09:51`).
- **Audio & Performance (`CAV`):**
  - Crisp crunching footsteps over shells (`09:05`–`09:06`, `09:33`–`09:45`) under phone-filtered audio. Warm, reassuring piano chords enter softly at `09:34`–`09:51`.
  - **Sōta** swings from panicked brotherly scolding (`お兄聞こえる？` -> `なんやわけわからへん！今どこにおんねん！ / アホ！とにかく今大騒ぎや！`, `08:56`–`09:15`) to relief (`よかった！俺もそっち行く！`).
  - **Himeka** breaks in breathlessly (`ララ！大津さん、ララおる！？`, `09:21`–`09:24`) and confesses guilt in raw first-person `俺` (`だって……わからん……でも……俺が……ララを傷つけた……`, `09:30`–`09:37`).
  - **Mari** anchors both of them with calm Kansai affection (`ごめんな、全然電波つながらへんくて / でも大丈夫やで。ララに会うたら戻る / 知らん。知らんから直接言い。ララのこと、連れて帰るから`, `09:08`–`09:46`), drawing Himeka's soft, tearful `ありがとう……大津さん` (`09:47`–`09:49`).

### `E12-OBS-009` | `09:52`–`12:10` | Shell Mound Confrontation — Lara's Despair, MVP Photo Callback, Autonomous Blade & Mari's Declaration (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_06_mvp_photo_10m05s.jpg`):**
  - `09:52`–`10:04`: Amid towering red coral branches and drifting white roses beneath the monolith, Lara sits curled atop a mound of pale shells facing away, tears sliding down her cheek (`09:57`–`09:58`), as Mari steps into the shell clearing (`09:59`–`10:00`).
  - `10:05`–`10:07` (`E12_ref_06` at `10:05.5`): **2-second memory insert of Mari's trophy shelf.** The brass plaque at left reads in crisp 1080p: **`第22回 全国U18 ジュニアボクシング大会 / 女子最優秀選手賞 / 2026(令和8)年8月23日 / 琵琶湖アリーナ / 公益社団法人日本ボクシング連盟 / 会長 中村……`**. In the blue wavy-edged frame at right, **Mari** in her red boxing singlet holds up her gold medal (`1位`) and trophy alongside a radiant **Lara** holding the official award certificate in front of a `滋賀県` checkered backdrop.
  - `10:08`–`10:17`: Mari's eyes widen sharply (`10:08`), revealing Lara seated amid the shells in tattered dark scales/shawl (`10:09`–`10:14`) looking back over her shoulder with fin-ears exposed and huge shimmering tears (`10:15`–`10:17`).
  - `10:18`–`11:08`: Camera tilts up (`10:35`–`10:42`) showing the **giant sky-suspended monolith with a detached wrapped dagger hilt hovering directly above its blade (`10:39`–`10:42`)**, confirming the monolith's identity as Lara's magnified dagger/hatred. After a crimson flash of the clamshell vault (`10:47`–`10:52`), Lara turns the **fish-blade dagger inward toward her own throat/chest (`10:56`–`11:03`)**; at `11:04`–`11:08`, the blade's jaws gape open directly beneath her chin revealing a vivid cobalt-blue toothed maw.
  - `11:09`–`11:41`: Mari stands centered on a **huge dark X/cross shadow cast across the white shells (`11:09`–`11:10`)**. At **`11:11`–`11:13`**, the **blade's finned tail detaches visibly from the wrapped wooden hilt clutched in Lara's hands**, hovering independently as Mari marches step by step across the shells (`11:14`–`11:18`, `11:33`–`11:41`). A brief cross-cut (`11:21`–`11:27`) shows **Lisa embracing Kōta on the shore** underneath Lara's line `私とあなたは違う。見えているものも、生きている世界も……`. The disembodied fish-blade snaps open toward Mari (`11:32`).
  - `11:41`–`12:10`: Mari halts (`11:40`–`11:41`). Slow vertical tilt down Mari's sailor uniform rests on her right fist clenching softly (`11:47`–`12:00`). Side profile of Mari blushing slightly as a **single tear rolls off her jaw (`12:01`–`12:04`)** -> Lara gasping (`12:05`–`12:06`) -> brief insert of a **shattered mirror slab on the ground (`12:07`–`12:08`)** -> Mari's tear-streaked profile beginning her final address (`12:09`–`12:10`).
- **Audio & Performance (`CAV`):**
  - Sparse solo piano + sustained cello/strings (`10:18`–`11:08`) shift to tense rhythmic pulse + wet jaw-snapping SFX (`11:09`–`11:41`) before giving way to an expansive, luminous piano-and-strings swell (`11:42`–`12:10`).
  - **Lara** moves from panicked warning (`来ないで！来たら、あなたを殺してしまう！`, `10:01`–`10:08`) to hollow fatalism (`本当の愛は結局見つからなかった……200年の眠りの中で育ってしまった震えるような憎しみ……なら、プリンセスが消えればいい。誰も傷つかないために、定めを終わらせる……昔、そうしたみたいに`, `10:20`–`11:11`), and then into terrified pleading (`やめて！来ないで！もう近づかないで！私とあなたは、人魚と人間は違う存在なんだから！`, `11:20`–`11:39`).
  - **Mari** counters first with concrete shared-future memory (`約束したやろ！私がプロボクサー、あんたは特大ケーキ作るんやって！`, `11:12`–`11:18`) and then concedes difference while redefining its meaning in aching Kansai candor: **`うん。私とあんたは違う。あんたはアホで、迷惑で、いつも私の邪魔してきて……だから、あんたとおると、一人じゃないって思えた。定めなんて知らん。ララ、あんたは……`** (`11:43`–`12:10`).

---

## 4. Principal Direct Observation Log — Part 3 (`12:00`–`18:10`, `E12_seg3`)

### `E12-OBS-010` | `12:00`–`13:07` | Mari's Smile, Autonomous Fish-Blade Strike, Shattered Silver Cross & Apparent Death (`CAV` + `1080p` + `High-FPS Strip`)
- **Visual (`CAV` + `E12_strip_blade_strike_12m18s_12m30s.jpg`, `E12_ref_07_cross_in_jaws_12m27s.jpg`, `E12_ref_08_mari_blood_12m58s.jpg`):**
  - `12:00`–`12:18`: Mari stands calmly with tear-rimmed eyes and a soft, luminous smile (`12:13`–`12:18`), framed directly facing Lara across the shell clearing after a 2-second insert of the shattered mirror slab (`12:07`–`12:08`).
  - `12:19`–`12:26` (**Verified via high-fps strip `E12_strip_blade_strike_12m18s_12m30s.jpg`**): Without Lara thrusting or throwing any weapon, the disembodied fish-blade blasts through Mari's left chest (`12:19`–`12:20`, tearing a jagged horizontal slash across her navy sailor tunic). Mari is knocked violently backward off her feet (`12:21`), while the fish-blade rockets up and right across the pink sky **clamping Mari's silver cross pendant and black neck cord in its jaws (`12:22`–`12:24`)**, trailing black fabric scraps. Cut immediately (`12:25`–`12:26`) to **Lara clutching ONLY the empty, detached wooden dagger hilt against her chest**, establishing beyond doubt that the strike was an autonomous attack by the detached blade-creature rather than an intentional thrust by Lara.
  - `12:27`–`12:30` (`E12_ref_07` at `12:27.5`): Macro close-up of the **pointed silver Latin cross pendant (knotted to its black cord) gripped inside the fish-blade's needle-toothed jaws**, blazing with blinding yellow-white light before snapping cleanly (`12:29`), its burst reflected inside Lara's dilated blue eye (`12:29`–`12:30`).
  - `12:31`–`12:55`: Floating white roses fade away; the weapon reverts into a **plain silver-steel dagger with dark red blood staining its tip**, clattering onto the clamshells (`12:36`–`12:40`). Overhead shot (`12:41`–`12:45`) reveals **Mari lying limp and motionless on her back** with the bloodied dagger resting above her head. Suddenly, the abnormal pink sky clears instantaneously into vivid cerulean daytime blue (`12:46`–`12:55`) as sunlight flares across the sky.
  - `12:56`–`13:07` (`E12_ref_08` at `12:58.0`): Close-up of **Mari lying inert on the shells — lifeless, highlightless eyes, parted lips, and crimson blood visibly pooling beneath the right side of her navy sailor collar**. Wide shot (`13:00`–`13:01`) shows Lara throwing herself over Mari on the shell shoal, intercut (`13:02`) with a 1-second flash of the **August 23, 2026 U18 Boxing MVP trophy photo**, before returning to Lara's streaming eyes (`13:03`–`13:05`) and the blood-tipped dagger on the shells (`13:06`–`13:07`).
- **Audio & Performance (`CAV`):**
  - Warm piano-and-strings swell peaks behind Mari's tender Kansai question — **`ララ、あんたは……私たちは……誰かを愛するために……生まれてきたんちゃうん？`** (`12:07`–`12:18`) — then cuts brutally to an explosive wet-slash/impact crunch (`12:20`), low ominous drone (`12:21`–`12:28`), crisp metallic/crystal snap of the cross (`12:29`), and ringing steel clatter of the dagger (`12:36`–`12:38`).
  - Distant helicopter blades return (`12:41`–`13:05`) as Lara moves from breathless disbelief (`マリ……マリ……`) into raw, agonized screaming (`マリィッ！！ / マリ！マリ！だめ！起きて！マリ！マリ！マリ！待って！`, `12:47`–`13:06`).

### `E12-OBS-011` | `13:08`–`14:04` | The Crimson Star of "True Love" Light & Lara's Violent Rejection (`CAV`)
- **Visual (`CAV`):**
  - `13:08`–`13:35`: Red-white flash opens onto a pitch-black void where a **blazing crimson-white 8-pointed star orb** descends toward Lara kneeling on dark water (`13:13`–`13:17`). Lara lifts both hands to cradle the radiant star (`13:24`–`13:31`), tears spilling along her lower lashes (`13:32`–`13:35`).
  - `13:36`–`13:45`: Solid cobalt-blue screen (`13:36`–`13:38`) cuts back to Lara cradling the star (`13:39`–`13:42`), interrupted by a brief smiling close-up of **Grace's dark-lipped lower face (`13:43`)**.
  - `13:45`–`14:02`: Lara lifts the crimson star high in both clenched fists and **hurls/smashes it violently downward (`13:46`)**. Cut to daylight clamshells (`13:47`–`13:48`) struck by flying red shards and violent impacts as Lara glares furiously (`13:49`–`13:50`). The snapped metallic blade tip (`13:51`–`13:53`) splits open organically along its blue core into a **gigantic toothed shark-like fish maw (`13:54`–`14:01`)** that surges directly over Lara and swallows her whole into blackness (`13:59`–`14:02`).
- **Audio & Performance (`CAV`):**
  - Eerie, resonant crystal-chime hum accompanies the star orb (`13:09`–`13:46`). Lara whispers in dazed, hollowed awe: `光……愛する人の……光。ずっと、ずっと欲しかった……この光が……` (`13:20`–`13:35`).
  - Two disembodied prompts trigger Lara's revolt: Mari's soft `本当は、何が欲しかったの？` (`13:36`–`13:39`) and Grace's cool, knowing contralto `何が、欲しかった？ララ` (`13:41`–`13:44`).
  - After furious grunts and smashing/metallic shatter SFX (`13:46`–`13:49`), Lara screams in blazing, tear-choked defiance: **`みんな、うるさい！！何もいらない！私は、消えたってよかったの！でもあなたは……この世界に……ここにいなきゃだめ！！`** (`13:49`–`13:59`), cut off by the monstrous jaw-clamp thunderclap (`14:00`–`14:02`).

### `E12-OBS-012` | `14:03`–`16:30` | Inside the Blue Toothed Abyss — Self-Authored Metamorphosis & Rejection of "True Love" (`CAV` + `High-FPS Strip`)
- **Visual (`CAV` + `E12_strip_transformation_16m10s_16m32s.jpg`):**
  - `14:05`–`14:08`: Pitch black interrupted by a 1-second golden-sunset memory flash of **Mari smiling over her shoulder with red boxing gloves slung over her shoulder (`14:07`)**.
  - `14:10`–`14:34`: Lara awakens inside an immense **cobalt-blue cavern bristling with thousands of razor-sharp dark teeth/spines**, a tiny pinprick of golden light glimmering far ahead (`14:12`). The spiked walls contract repeatedly (`14:20`–`14:33`), flaying bright **crimson mermaid scales/petals** off Lara's body until blackness swallows the screen (`14:34`–`14:35`).
  - `14:36`–`15:09`: Red scales drift dimly in darkness (`14:36`–`15:06`); at `15:07`–`15:08`, a bright cyan-lit memory flash shows **Mari smiling warmly downward in her sailor uniform (`ララ`)**.
  - `15:10`–`16:07`: Lara's trembling fingers clench amidst the blue spines (`15:13`–`15:16`); she reaches upward toward the distant light (`15:20`–`15:29`) and begins shattering the piercing blue spikes around her tail into white star-sparks (`15:50`, `15:54`, `15:56`, `16:00`), intercut with two fleeting mundane memory flashes — the **quiet community hall/library lobby at night (`15:51`)** and **Mari and Lara seated together at night on Mari's flower-lined balcony (`15:58`)** — as the entire toothed chasm ignites crimson-pink (`16:01`–`16:07`).
  - `16:08`–`16:30` (**Verified via high-fps strip `E12_strip_transformation_16m10s_16m32s.jpg`**): **Self-authored physical transformation WITHOUT any witch potion!** As Lara rejects "true love," prismatic star flashes (`16:11`, `16:17`, `16:21`) mark her crimson scales peeling off violently while her glowing mermaid tail **splits and reshapes through agonizing fleshy luminescence into two bare human legs laced with bleeding cuts and crimson lacerations (`16:13`–`16:19`, `16:25`)**. Lara kicks explosively through the dark jaws, lunges into the blinding pink-white orb (`16:27`), and **pulls Mari directly out of the light into a tight mid-air embrace (`16:28`–`16:29`)**, her shredded grey-white hem trailing above her visibly scarred bare legs.
- **Audio & Performance (`CAV`):**
  - Brutal percussive slash/crunch SFX accompany Lara's raw agony (`痛い！痛い！痛い！痛い！痛い！！`, `14:23`–`14:33`), falling into near-catatonic whispered defeat (`動けない……あなたを救えない……これが、人魚と人間に待つ……定めなの……？もう、ここに……蘇らなければよかった……`, `14:40`–`15:05`).
  - Mari's single soft vocal recall `ララ` (`15:08`) triggers Lara's complete vocal rebirth over a rising **ethereal soprano choral theme (`yuma yamaguchi`, `15:20`+)**:
    - **`違う……違う！！蘇ってよかったの！！また地上へ来れてよかった！！私、今だってまだそんなこと思ってる！！それが私！`** (`15:14`–`15:29`)
    - Reclaiming Mari's exact teasing vocabulary (`アホで、迷惑で`) as fierce self-ownership: **`私は卑しくて、矮小で、アホで、迷惑で、大馬鹿者の人魚！！でも、それが何！？バカにしないで！！自分が消えればいいなんて嘘！！`** (`15:30`–`15:46`)
    - **`私、こんな姿になっても……まだこの世界にいたい！！だってこの世界には……あなたがいる！！`** (`15:47`–`16:00`)
    - **`私！私！私！！本当の愛なんか……いらない！！明日も……明日も！！あなたがいる世界に……いたい！！`** (`16:01`–`16:26`) — delivered at peak vocal strain with crystalline emotional clarity, explicitly rejecting the royal/fairy-tale test of "true love" in favor of continuing to live tomorrow in the world where Mari exists.

### `E12-OBS-013` | `16:30`–`17:33` | Skyburst Over Lake Biwa, Mari's Awakening & Regional Meteor Witnesses (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_09_fall_hand_17m11s.jpg`):**
  - `16:30`–`16:40`: White blast opens into a **brilliant prismatic burst high over Lake Biwa (`16:32`–`16:34`)**, raining dozens of luminous turquoise-white meteor streaks across the bright blue daytime sky (`16:36`–`16:40`).
  - `16:39`–`16:53`: Falling through the sky in Lara's arms, **Mari flutters her eyes open (`16:43`–`16:44`)**—alive and breathing! Lara rotates mid-air to wrap herself protectively around Mari (`16:47`–`16:53`).
  - `16:54`–`17:28`: Prismatic star flashes intercut witnesses around Lake Biwa watching the daytime meteor shower:
    - `16:55`–`16:58`: **Lisa** holding Kōta on the forest shore looks up in wide-eyed awe as light washes over her face (`16:57`–`16:58`).
    - `17:00`–`17:02`: Three white egrets perched on Lake Biwa pilings below streaking meteors.
    - `17:03`–`17:04`: The red-brick **bakery (`Pain`)** beneath the bright blue meteor sky.
    - `17:05`–`17:07`: A dark-haired girl in a white hoodie sitting inside a brick-wall bedroom window holding her phone beside a boxing/comic magazine.
    - `17:08`–`17:09`: **Mari's grandmother** gazing thoughtfully at the streaking meteors reflected in the car's yellow side mirror.
    - `17:10`–`17:12` (`E12_ref_09` at `17:11.0`): Close-up of Lara clinging fiercely to Mari's back mid-fall; **a thin crimson line/band wraps around the base of Lara's ring finger** (matching scratch marks across her cheek/wrist; verify whether cut/wound line or band during Part 4 continuity check).
    - `17:16`–`17:28`: **Sōta and Himeka** sitting side by side on a lakeside pergola bench holding canned drinks (`17:20`–`17:22`), looking out over the vast blue expanse of Lake Biwa (`17:23`–`17:28`).
  - `17:29`–`17:33`: Brilliant sunlit water splash as Lara and Mari plunge into Lake Biwa.
- **Audio & Performance (`CAV`):**
  - Soaring lyrical choral/vocal ballad (`16:32`–`17:33`, non-Japanese/French-inflected vocal lyrics) swells gloriously over the skyburst, punctuated only by Lisa's quiet breathless gasp (`あっ……`, `16:58`) and Sōta/Himeka's grounded mundane banter (`俺、今日おとんに殺されるかな……何見てんねん？` / `今、空……光ったよな？` / `はあ？`, `17:17`–`17:28`) before the refreshing splash (`17:29`).

### `E12-OBS-014` | `17:34`–`18:09` | Floating on Lake Biwa & Starlight Descending to Rowan's Clamshell (`CAV`)
- **Visual (`CAV`):**
  - `17:34`–`18:00`: Shimmering sunlit turquoise lake surface (`17:34`–`17:44`). **Mari** floats serenely on her back beside a white rose (`17:45`–`17:55`); **Lara** floats calmly nearby (`17:56`–`18:00`).
  - `18:01`–`18:02`: Underwater shot of **Lara's bare human feet drifting weightlessly in clear blue sunlit water** (no tail!).
  - `18:03`–`18:09`: Dissolve down into the **dim, cracked underwater clamshell vault (`18:03`–`18:06`)**, closing in on **Rowan resting peacefully inside his open giant clamshell (`18:07`–`18:08`) as luminous iridescent star droplets drift gently down over him**, ending on a **prismatic 8-pointed star chime flash (`18:09`)**.
- **Audio & Performance (`CAV`):**
  - Delicate solo piano + gentle lake lapping (`17:34`–`18:03`). Mari and Lara trade understated, deadpan post-crisis banter (`私、ひょっとして死んでた？` / `うん` / `ふーん` / `「ふーん」って何よ！` / `死んでも生き返るんやから……やっぱり私は最強やんな` / `そうね`, `17:36`–`17:53`), transitioning into Lara's quiet, luminous realization: **`マリ……私、きっとただ……ずっと探してたのね。私がいたいと思う世界を……ずっと。`** (`17:54`–`18:09`).

---

## 5. Principal Direct Observation Log — Part 4 (`18:00`–`24:01`, `E12_seg4`)

### `E12-OBS-015` | `18:10`–`19:48` | Six Months Later (`半年後`) — Normalization, Official Credits & Lisa–Lara Cherry-Blossom Reconciliation (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_10_ed_staff_18m37s.jpg`, `E12_ref_11_ed_cast1_18m41s.jpg`, `E12_ref_12_ed_cast2_18m44s.jpg`, `E12_ref_13_ring_return_19m24s.jpg`):**
  - `18:14`–`18:27`: Aerial view of clear blue Lake Biwa and Okishima titled **`半年後`** (`18:15`–`18:20`), cutting across sunlit Otsu skyline, city streets, and Lake Biwa bridge.
  - `18:28`–`18:35`: Stylized epilogue chapter motif — blue jeans and tan low-top sneakers with red foxing stripe walking steadily left-to-right behind foreground **white-and-yellow daisies** (`18:28`–`18:30`, recurring as a rhythmic visual refrain at `19:49`, `20:45`, and pausing mid-stride at `21:10`–`21:14`), followed by a hand plucking a white daisy (`18:33`–`18:35`).
  - `18:36`–`18:45` (**1080p Credit Verification**): Convex orange roadside mirror framed by spring sakura displays official episode credits:
    - **Key Staff (`E12_ref_10`):** `脚本 川原杏奈`, **`絵コンテ・演出 小出卓史`** (series director Takushi Koide), **`作画監督 谷紫織`** (character designer Shiori Tani), `作画監督協力 辻彩夏`.
    - **Cast Page 1 (`E12_ref_11`):** `ララ 菱川花菜`, `茉里 川石奈々`, `グレイス 深見梨加`, `ルカ 村瀬歩`, `リサ 津田美波`, `コータ 山本和臣`, `ローワン てらそままさき`, `ルナ 井上ほのか`, `ラウラ 庄司宇芽香`, `レア 鈴木みのり`, `ローザ 高木美佑` (naming all four mermaid sisters in the vault: Luna, Laura, Rea, Rosa).
    - **Cast Page 2 (`E12_ref_12`):** `祥弥 大野智敬` (Mari's brother, Shōya), `誠 真殿光昭` (Mari's father, Makoto), `江万 住友七絵` (Mari's grandmother, Ema), `ひめか 倉丸莉子` (Himeka), `瀬田 福田賢二` (bakery chef, Seta), `レオ 伊藤彩沙` (Leo), `リグモア 石原夏織` (Rigmor), `TVアナウンサー 喜多有里子`, `電車アナウンス 世戸さおり`.
  - `18:47`–`19:48`: Wide lakeside park shot beneath full pink sakura trees (`18:47`–`19:07`): **Lara** (navy jacket, white top, cuffed trousers, tan red-stripe sneakers, braided hair) and **Lisa** (green tunic, red belt) sit side by side on a bench as credits roll cleanly over the epilogue (`18:47`–`21:02`).
  - `19:21`–`19:44` (`E12_ref_13` at `19:24.5`): Lisa opens her right palm revealing the **ornate gold-and-blue-stone royal heirloom ring** while wearing a **separate plain gold band on her middle finger**. Lara lifts the royal ring carefully with both hands (`19:33`–`19:40`), smiles softly, and departs (`19:44`–`19:48`), leaving Lisa sitting quietly alone beneath the sakura canopy.
- **Audio & Performance (`CAV`):**
  - TV anchor reports normalized water chemistry and vanished algal blooms (`琵琶湖の異常現象から半年……徐々に落ち着きを取り戻しつつある琵琶湖ですが、何もなかったとは言えません`, `18:14`–`18:30`).
  - Tender solo piano and warm strings underscore the entire sakura–overpass–household epilogue (`18:47`–`21:09`).
  - **Lisa** acknowledges Lara's unprecedented light (`あなたが見つけた光は、今までのプリンセスのものとは違う。でもお父様たちは再び力を取り戻し始めたわ……目覚めても、お父様たちの憎しみは消えない。絶対に`, `18:36`–`19:01`) and confesses personal fear with rare vulnerability (`ずっと返せなかったの。私、あなたが本当は怖かった。変わっていってしまうあなたが。でも、今の、これからのあなたに持っていてほしい`, `19:21`–`19:39`).
  - **Lara** answers with quiet, unshakeable resolve (`だとしても、お父様たちと話すの。何度でも、何度でも。人魚と人間の未来について。きっとそれが、私が見つけた光だから`, `19:02`–`19:16`) and heartfelt gratitude (`ありがとう`, `19:41`–`19:43`).

### `E12-OBS-016` | `19:49`–`20:44` | Overpass Farewell With Luka & The Completed Masterpiece Painting (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_14_luka_painting_20m43s.jpg`):**
  - `19:49`–`20:41`: Second daisy-walk transition (`19:49`–`19:50`) cuts to the blue pedestrian overpass beside **近江大橋** (`大津湖岸なぎさ公園 8.5 km`). **Luka** leans casually on the railing (`20:02`–`20:12`), then watches warmly as Lara walks away down the sunlit bridge (`20:13`–`20:25`, wearing white top, blue jeans, tan sneakers, shoulder bag). Calling back to him, Lara blushes softly as a **single quiet tear drops off her chin (`20:32`–`20:36`)**; Luka grins proudly in profile (`20:37`–`20:41`).
  - `20:42`–`20:44` (`E12_ref_14` at `20:43.0`): Inside Luka's sunlit studio, a **little blonde girl with a pink hair-ribbon** looks up in wonder at Luka's completed painting on the easel: **a blazing golden-yellow, crimson, and blue-green impasto portrait depicting Lara standing on TWO BARE HUMAN LEGS (not a mermaid tail) with luminous red hair radiating outward**.
- **Audio & Performance (`CAV`):**
  - **Luka** teases Lara in affectionate, candid Kansai (`ララっていっつも急やわ……急に付き合うたり急に別れたい言うたり、なんか嫌やった / ほんま俺の身にもなって`, `19:52`–`20:11`), elicits Lara's earnest `ごめんなさい / 反省してる`, asks where she is headed (`新しい光が待っている場所まで`), and announces proudly (`ララの絵、やっと完成してん。また見に来てな / アホ！見たらびっくりすんで。最高傑作なんやから`, `20:26`–`20:44`), punctuated by Lara's fond teasing (`じゃあ、もう描き直さない？`) and the blonde girl's hushed `おぉ〜` (`20:43`).

### `E12-OBS-017` | `20:45`–`21:14` | Household Send-Off, Memorial Fishbowl & End of Epilogue Score (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_15_memorial_bowl_21m00s.jpg`):**
  - `20:45`–`21:02`: Third daisy-walk transition (`20:45`–`20:47`) leads through sunlit quiet shots of the Ōtsu family home: cat seated on the flower-lined balcony (`20:48`–`20:50`), tidy entrance hall (`玄関`, `20:51`–`20:53`), sunlit bedroom (`20:54`–`20:58`), and a close-up on Mari's desk (`20:59`–`21:02`, `E12_ref_15`, final production credit `製作 「さよならララ」製作委員会`) displaying the **dark smiling stone figure**, a blue-and-white bud vase with **fresh sakura sprigs**, and the **red-rimmed glass fishbowl now filled with dry shells in place of water and aquarium net**.
  - `21:03`–`21:09`: Outdoor farewell on the sunny neighborhood street: Lara (carrying a shopping bag and wearing a black backpack with a white-and-red rectangular flag-like patch) and Mari (wearing sailor uniform with red boxing gloves slung over her left shoulder) face **Shōya**, **Makoto**, and **Ema** smiling warmly side by side (`21:05`–`21:09`).
  - `21:10`–`21:14`: Fourth daisy-walk transition — the tan sneakers **come to a deliberate stop mid-frame (`21:12`–`21:14`)** as the epilogue piano/strings score concludes cleanly into complete musical silence.
- **Audio & Performance (`CAV`):**
  - Warm Kansai household comedy grounds Lara's departure as an accepted family member: Makoto (`寂しなるなあ` / `ほなな`), Ema teasing Makoto (`あんたいつまで拗ねてんの` -> `拗ねてへんし` / `また帰ってきたらええわ`), Shōya (`ララちゃん、駅まで送ろか？` / `せやで！いつでも帰ってきいや、ララちゃん！`), and Lara declining gently (`ありがとう、でも茉里と買い物して行くから`).

### `E12-OBS-018` | `21:15`–`24:00` | Score-Free Seta Station Farewell (`瀬田駅`), Moving Logistics, Painful-Legs Declaration & Mari's Final Sprint (`CAV` + `1080p`)
- **Visual (`CAV` + `E12_ref_16_phone_chat_21m35s.jpg`, `E12_ref_17_seta_sign_21m40s.jpg`, `E12_ref_18_mari_final_smile_23m55s.jpg`):**
  - `21:15`–`21:31`: Sunlit exterior of **Seta Station** (with `ハツバーガー` across the plaza, `21:15`–`21:17`) -> Platform 1 (`1` hanging sign, station clock reading **`10:44`**, LED departure display showing `普通 神戸方面 加古川 10:50`) -> sunlit long shot of Mari and Lara standing on the platform (`21:25`–`21:31`).
  - `21:32`–`21:37` (`E12_ref_16` at `21:35.0`): Close-up of Mari glancing playfully at Lara's lavender phone (`21:32`–`21:33`): **Lara wears the ornate gold-and-blue-stone royal ring on her right middle finger**, and the **August 2026 U18 Boxing Championship victory photo of Mari & Lara** is tucked inside her transparent phone case! Smartphone screen (`10:44`, `E12_ref_16`) shows moving-company messages (`10:30`: `本日のご引越しについて確認のご連絡です / 現在のところ到着は15:00〜16:00ごろを予定しております`) and Lara's polite reply (`10:43`: **`はい！だいじょうぶです`**) as her thumb begins typing **`よろ[しくお願いします]`**.
  - `21:38`–`22:32` (`E12_ref_17` at `21:40.0`): Extended static wide rear shot (`21:38`–`22:06`) placing Lara and Mari shoulder-to-shoulder beneath the **`瀬田 (せた Seta)`** sign (`みなみくさつ` left / `いしやま →` right, westbound Biwako Line) while commuters pass in the background. At `22:07`–`22:17`, close-ups isolate Lara holding her phone (now showing her sent `よろしくお願いします！`) and the **back of Mari's head and red boxing gloves** as Mari admits her loneliness. The JR West commuter train glides into Platform 1 (`22:18`–`22:24`); side close-up (`22:25`–`22:32`) captures **a single clear tear sliding down Mari's flushed cheek** beside Lara's gaze.
  - `22:33`–`23:14`: Doors open (`22:33`–`22:39`). Stepping aboard, **Lara's right sneaker visibly catches/stumbles on the train threshold (`22:41`)**, prompting Mari to lean forward urgently (`22:42`–`22:49`). Wide exterior of the JR train (`普通 加古川`, `22:50`–`22:51`). Lara turns around firmly inside the doorway (`22:55`–`22:56`, sneakers planted solidly) and looks straight into Mari's eyes with a **bright, tear-rimmed, serene smile (`23:04`–`23:09`)**. Cut to overhead catenary wires against bright blue sky (`23:10`–`23:14`) as the doors chime and close.
  - `23:15`–`24:00` (`E12_ref_18` at `23:55.0`): As the train pulls out (`23:15`–`23:20`), **Mari suddenly breaks into an all-out sprint down Platform 1 alongside the accelerating train (`23:21`–`23:43`)**, red boxing gloves bouncing across her back, loafers pounding the concrete. Two brief glimpses through the gliding glass doors (`23:28`–`23:30`, `23:33`–`23:36`) show **Lara smiling softly, eyes bright with tears**, before sunlit glare washes over the glass (`23:37`). Mari runs all the way to the platform end-fence (`23:38`–`23:43`), standing alone catching her breath (`23:43`–`23:50`) as the train recedes down the tracks. Final close-up (`23:51`–`23:57`, `E12_ref_18`): **Mari against clear blue spring sky, hair blowing across her face, boxing gloves on her shoulder, completely tear-free, lifting into a calm, open, radiant smile** — followed by a **clean hard cut to pure black silence (`23:58`–`24:00`)** with no closing card.
- **Audio & Performance (`CAV`):**
  - **100% score-free for the entire `165 s` finale (`21:15`–`24:00`).** Every emotional turn rides purely on diegetic railway acoustics (JR West arrival melody/bell, crisp station PA announcements by `世戸さおり`, rail whine, pneumatic doors, concrete footsteps, wind) and naturalistic vocal acting:
    - Casual teasing (`もうお腹空いてもうた / こっちのセリフ / あんたに一人暮らしなんてできるかなあ / できるわよ / ほんまかな / ほんま / 絶対なんかやらかすわ。すぐ帰ってくるんちゃう？`, `21:18`–`21:51`). Notice Lara playfully echoing Mari's Kansai **`ほんま`** (`21:40`)!
    - Emotional breakthrough (`あんた、私と生きたいとか、なんか恥ずかしいこと言うてたのに` / `それ、本当よ` / `じゃあ、なんで行くん？` / **`私……寂しいわ`** / `茉里……`, `21:57`–`22:27`), where Mari's voice drops to a trembling, unguarded whisper beneath the rising train arrival chime.
    - Threshold declaration (`大丈夫？……まだ痛む？その足` / `うん……でも……` / **`この傷が私なの。だから、これからも、この足で歩いていく`**`, `22:42`–`23:08`) — calm, unstrained, completely self-possessed.
    - Breathless running gasps and heavy recovery breaths (`23:21`–`23:50`) giving way to quiet spring breeze over Mari's final smile (`23:51`–`23:57`) and total silence on black (`23:58`–`24:00`).

---

## 6. Targeted Lossless PCM Verification (`E12_pcm_01`–`07`) & Preliminary Independent Synthesis (Passes 2–5)

All seven surgical lossless 44.1 kHz / 16-bit PCM WAV excerpts below were extracted from `ep12.complete-audio.flac` (`SHA-256 171f2093...`) and directly audited via `audio/wav` inspection (`E12_pcm_01`–`04` and `E12_pcm_05`–`07`) prior to reading any Specialist draft, Critical Review, or canonical E12 corpus document.

### 6.1 Surgical Lossless PCM Audit Table

| Clip ID | MKV Interval | Channel | Directly Observed Acoustic, Vocal & Sound-Design Findings |
| :--- | :--- | :--- | :--- |
| `E12_pcm_01_cold_open_voices.wav` | `00:07`–`00:28` | `LOSSLESS_PCM` | Sparse solo piano underpins layered calls of `ララ`: multiple soft feminine mermaid-sister voices (`ララ`), followed by four distinctly timbered human voices — cheerful youthful male (`ララちゃーん！`, Shōya), warm mature male baker (`ララさん`, Seta), bright female coworker (`ララちゃん`, Leo), relaxed Kansai male (`ララ`, Luka) — culminating in Mari's intimate, close-mic, softly probing `ララ、本当は……何が欲しかったの？` before the sharp cold metallic ring of the 18th-century dagger cuts in at `00:28`. |
| `E12_pcm_02_lisa_mari_kota.wav` | `08:13`–`08:49` | `LOSSLESS_PCM` | `100%` score-free Okishima shoreline soundscape (gentle lake lap, breeze). Mari executes a deliberate three-part register pivot in a single unbroken exchange: calm polite standard Japanese (`私には見えません。ララの心なんて`) -> grounded, unhurried Kansai dialect for her core relational ethic (`近づかんとわからへんから`) -> polite closing commitment (`だから行きます`), with steady breath control and zero aggressive shouting. Kōta responds in a dry, depleted, shallow-breathed whisper (`愛する人が……僕にもいるから……`), triggering Lisa's choked, tear-heavy break (`大っ嫌い……人間なんて……`) in which anger and grief visibly/audibly fracture simultaneously. |
| `E12_pcm_03_mari_confess_strike.wav` | `11:55`–`12:33` | `LOSSLESS_PCM` | Over low subterranean water/cavern resonance, Mari delivers `私たちは……誰かを愛するために……生まれてきたんちゃうん？` (`11:58`–`12:08`) with gentle, tear-warmed vocal fragility and a soft upward Kansai rhetorical lift (`ちゃうん？`) rather than pleading despair. At `12:25`–`12:29`, a fast wet-lunge/snap SFX precedes a crisp high-frequency crystalline/metallic shatter as the autonomous fish-blade snaps Mari's silver cross pendant, immediately followed by Lara's raw, strangled horror gasp (`12:30`–`12:33`). |
| `E12_pcm_04_climax_reject_transform.wav` | `16:00`–`16:30` | `LOSSLESS_PCM` | Against full surging orchestral strings/piano, Lara pushes her voice past lyrical control into genuine rasped, lungs-emptied vocal strain on **`本当の愛なんか……いらない！！`** and rhythmic breathless desperation on **`明日も……明日も！！あなたがいる世界に……いたい！！`** (`16:08`–`16:26`). Shimmering crystalline shearing/tearing textures accompany the manual tearing away of her scales (`16:22`–`16:28`), blooming into an expansive radiant chime chord as she pulls Mari free (`16:28`–`16:30`). |
| `E12_pcm_05_luka_girl_leo.wav` | `20:35`–`20:45` | `LOSSLESS_PCM` | Over gentle wind and fading epilogue piano/strings, Lara asks lightly `もう描き直さない？` (`20:35`–`20:36`); Luka answers with an amused breath-chuckle and warm Kansai pride (`アホ。見たらびっくりすんで。最高傑作なんやから`, `20:38`–`20:43`). At `20:43`–`20:44.5`, the admiring `おぉ〜` over the gallery reveal is a genuine, round, childlike exclamation of wonder matching the little blonde gallery visitor (no adult irony). |
| `E12_pcm_06_seta_sabishii.wav` | `22:01`–`22:17` | `LOSSLESS_PCM` | `100%` score-free Seta Station platform ambience. Mari's guarded Kansai complaint (`……言うてたのに`) meets Lara's quiet, unhesitating, warmly sincere confirmation (`それ、本当よ`, with a slight breath pause before `本当よ`). Mari's follow-up (`じゃあ、なんで行くん？`) drops markedly lower and flatter in vocal energy than her usual banter. Lara lets out a small, quiet involuntary breath catch (`22:06`), followed by **~4 seconds of unbroken musical silence filled only by rising-falling JR station arrival chimes** (`22:06`–`22:10`). Mari then speaks **`私……寂しいわ`** (`22:09.5`–`22:12.5`) in a thin, trembling half-whisper with a ~0.7 s hesitation after `私` and an audible vocal catch/tremor on `さび-`, releasing a small breath-sob (`22:13`) as the incoming train's low metallic rumble swells underneath. |
| `E12_pcm_07_kizu_declaration.wav` | `22:40`–`23:10` | `LOSSLESS_PCM` | `100%` score-free train-door threshold. Female JR PA announcement (`ドアが閉まります…ご注意ください`) overlaps Lara's sharp involuntary pain gasp (`っ…！`, `22:41.5`) and foot-scuff stepping across the gap; Mari immediately reacts with brisk protective reflex (`あっ、大丈夫？`, `22:42.5`). After a 2 s ambient lull, Mari drops into hushed, careful tenderness (`まだ痛む？……その足`, `22:46`–`22:49`). Lara responds with a quiet honest hum (`うん`, `22:51`) and gentle resolve (`でも……`, `22:52.5`), takes audible footsteps on the car floor, and delivers **`この傷が私なの。だから……これからも……この足で……歩いていく。`** (`22:58.5`–`23:08.1`) in a clear, steady, moist-eyed declarative cadence segmented by three deliberate steadying breaths (no theatrical shouting, strong rhythmic anchoring on `この足で`), leaving only the faint mechanical hum of the waiting train. |

### 6.2 Preliminary Principal Pass 2–5 Synthesis (Pre-Specialist & Pre-Corpus)

1. **Causal Mechanics & Agency (`Pass 2 / Pass 4`):**
   - **Autonomous Blade Strike (`11:11`–`12:39`):** High-fps inspection (`E12_strip_blade_strike`) + 1080p verification (`E12_ref_07`) establish that Lara does NOT stab Mari voluntarily or physically drive the blade forward: the fish-headed blade detaches from its wrapped hilt at `11:11`–`11:13`, strikes Mari's chest autonomously at `12:25`–`12:26` while Lara clutches only the empty hilt to her own chest, and deliberately snatches and shatters Mari's silver Latin cross pendant (`12:29`) before reverting to a blood-tipped metal dagger (`12:36`–`12:39`).
   - **Self-Authored Metamorphosis Without Witch Potion (`16:08`–`16:29`):** High-fps verification (`E12_strip_transformation`) establishes that Lara's final human legs are NOT granted by Grace's potion or royal magic; after shattering the crimson star of "true love" (`13:46`) and explicitly rejecting the fairy-tale premise (`本当の愛なんか……いらない！！`), Lara manually tears off her own mermaid scales to form bleeding, scarred legs — explaining why those legs still physically ache six months later at Seta Station (`22:41`–`23:08`) and why she claims **`この傷が私なの`** as constitutive of self-authored identity rather than a curse to be erased.
   - **Persistent Supernatural Continuity (`18:07`–`18:09`):** Even after the sky clears and Mari revives, iridescent luminous star droplets still descend into the underwater vault onto sleeping Rowan, indicating unresolved merfolk/royal continuity rather than total magical extinction — corroborated by Lara's epilogue commitment to talk endlessly (`何度でも、何度でも`) with Rowan and the merfolk once they awaken (`18:47`–`19:12`).
2. **Vocal, Linguistic & Relational Trajectory (`Pass 3 / Pass 5`):**
   - **Register Control as Ethical Architecture:** Mari's Okishima confrontation (`E12_pcm_02`) uses code-switching between polite standard Japanese (acknowledging Lisa's distinct subjectivity and boundary) and Kansai dialect (`近づかんとわからへんから`) to articulate relational empiricism against Rowan's and Lisa's essentialism. At Seta Station (`E12_pcm_06`), Mari drops all athletic bravado and comedic defense to whisper **`私……寂しいわ`** directly beneath station chimes, then channels her grief into physical sprint-pursuit (`23:21`–`23:43`) and finally achieves dry-eyed, proud acceptance (`23:51`–`23:57`, `E12_ref_18`).
   - **Lara's Linguistic & Social Maturity:** Six months post-climax, Lara writes polite ordinary-life Japanese texts to a moving company (`15:00〜16:00`, `はい！だいじょうぶです` / `よろしくお願いします！`), retains her physical memories without clinging to dependency (royal ring worn on right middle finger; Aug 2026 U18 MVP photo in clear phone case; Mari's fishbowl repopulated with dry shells beside sakura), and separates from Mari voluntarily to live independently (`この足で歩いていく`) while maintaining reciprocal warmth (`それ、本当よ`).
   - **Relational Classification Precision:** E12 actively complicates binary romantic-versus-platonic labels. Lara explicitly rejects fairy-tale "true love" (`本当の愛なんか……いらない`) in favor of wanting **tomorrow in a world where Mari exists** (`明日も……あなたがいる世界に……いたい`); Mari explicitly frames human existence around loving someone (`誰かを愛するために……生まれてきたんちゃうん？`), admits raw separation grief (`私……寂しいわ`), and sprints desperately after Lara's train — yet the series ends with chosen geographic separation, mutual respect for independent adulthood, and zero explicit romantic confession or kiss, sustaining profound, non-possessive, multi-layered devotion that resists reductive single-label closure.
3. **Directorial & Musical Architecture (`Pass 4`):**
   - Episode 12 (Script: `川原杏奈`; Storyboard & Direction: `小出卓史`; Animation Director: `谷紫織`) weaponizes **strategic musical withdrawal** at its three highest emotional thresholds: (i) the flooding throne-room confrontation (`00:35`–`01:41`), (ii) the Okishima shore confrontation between Mari, Lisa, and Kōta (`06:10`–`09:51`), and (iii) the entire **2 minute 45 second Seta Station farewell (`21:15`–`24:00`)**, allowing ambient JR chimes, train doors, footsteps, gasps, and spring breeze to carry the series' final emotional weight, ending on an instantaneous hard cut to silent black (`23:58`–`24:00`).
   - Replacing the standard OP with an 82 s solo-piano/vocalise sequence (`04:32`–`05:54`) and ending the epilogue score cleanly at `21:14` structurally bifurcates E12 into mythic-catastrophic crisis (`00:00`–`18:09`) vs. grounded, everyday human continuance (`18:14`–`24:00`).

---

**Principal E12 Observation Log Freeze Confirmed.**
*(Ready for independent Specialist A/B/C collection and independent E12 Critical Reviewer interrogation; canonical E12 corpus barrier remains strictly intact.)*
