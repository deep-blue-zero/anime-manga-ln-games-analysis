---
title: "Sayonara Lara E01 — Principal Independent Audiovisual Observation Log (Frozen)"
artifact_id: SYL_AV_E01_OBSERVATION_LOG_FROZEN
artifact_type: principal_observation_log_frozen
series: Sayonara Lara
episode: E01
episode_title_jp: "第1話 人魚姫ララ"
principal_analyst: "Gemini 4 Neon (XHigh)"
freeze_timestamp: "2026-12-14T23:20:00-05:00"
source_mkv: "[SubsPlease] Sayonara Lara - 01 (1080p) [B35CE9B2].mkv"
source_mkv_sha256_prefix: "f4bc51d0e46b"
source_duration_s: 1439.985
inspection_lanes_used: [CONTINUOUS_AV, STILL_IMAGE, TEXT]
effective_visual_sampling_rate: "1.0 fps continuous video + 4–5 fps GPU high-fps diagnostic tile strips on 3 escalated passages"
existing_corpus_consulted: false
specialist_drafts_consulted: false
blind_observation_status: "FROZEN_BEFORE_SPECIALISTS_AND_PRIOR_CORPUS"
prior_governance_exposure_note: "Mandatory governance reads only (EXP-001 through EXP-004); zero E01 deep reading, character monographs, ledgers, or debt files consulted prior to this freeze."
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — E01 Principal Independent Audiovisual Observation Log (Frozen)

## 1. Source Identity, Coverage, & Live Calibration Anchors

- **Source MKV (Read-Only):** `[SubsPlease] Sayonara Lara - 01 (1080p) [B35CE9B2].mkv` (`1439.985 s`, `1920x1080 H.264 @ 23.976 fps`, `AAC 44100 Hz stereo`).
- **Inspected Continuous AV Working Segments (`01_Working_Media/E01/`, NVDEC `-hwaccel cuda` + NVENC `h264_nvenc`):**
  1. `E01_seg1_00m00s_06m10s.mp4` (`00:00`–`06:10`, offset `+0 s`, SHA-256 `abc77952c1c61301...`) — **100% inspected (`CAV`)**
  2. `E01_seg2_06m00s_12m10s.mp4` (`06:00`–`12:10`, offset `+360 s`, SHA-256 `c027334c91807050...`) — **100% inspected (`CAV`)**
  3. `E01_seg3_12m00s_18m10s.mp4` (`12:00`–`18:10`, offset `+720 s`, SHA-256 `4d9a6e1d61c8cdef...`) — **100% inspected (`CAV`)**
  4. `E01_seg4_18m00s_24m01s.mp4` (`18:00`–`24:00`, offset `+1080 s`, SHA-256 `d0fd4aac8b09585a...`) — **100% inspected (`CAV`)**
- **Escalated High-FPS Visual Strips (`01_Working_Media/E01/diag/`, NVDEC `-hwaccel cuda`):**
  - `E01_diag1_kiss_recoil_13m59_14m06.jpg` (`13:59`–`14:06`, 5 fps) — balcony kiss interruption and Prince recoil.
  - `E01_diag2_blade_dissolve_15m43_15m49.jpg` (`15:43`–`15:49`, 5 fps) — levitating eye-dagger, Prince reaction flash, and Lara's foam dissolution.
  - `E01_diag3_mari_punch_22m15_22m25.jpg` (`22:15`–`22:25`, 4 fps) — Mari glove-donning, airborne combo, and ring-knocking straight punch.
- **Primary Japanese Text Witness Consulted for Timing & Wording Cross-Check:** `SL_ep01_screenshots/dialogue_index.csv` (323 cues, verified 0 text diffs against untouched ABEMA SRT) and `SL_ep01_screenshots/scene_index.csv`.
- **Total Episode Coverage:** `00:00`–`24:00` (`100%`, zero skipped intervals; cold open, title card, all narrative acts, transition, epilogue, and scrolling OP-as-ED credits inspected).
- **Live Calibration Anchors Verified Across Viewed MP4 Segments:**
  - **Beginning Anchor (`00:18`–`00:19`):** Spoken Cue 1 「ほんと？」 lands at `00:18`–`00:19` in `seg1` (aligned CSV `18.57 s`; offset `0.0 s` within `±0.5 s`).
  - **Middle Anchor (`12:19`–`12:25`):** Full series title logo 「さよならララ / Goodbye, Lara」 appears over sunlit sandy beach as Lara wobbles and falls in `seg3` at clip `00:19`–`00:25` (`+720 s` = `12:19`–`12:25`; `0.0 s` drift).
  - **Late Anchor (`22:28`–`22:30`):** Mari's quiet line 「これが……出会い」 lands at clip `04:28`–`04:30` in `seg4` (`+1080 s` = `22:28`–`22:30`, aligned CSV `1348.27 s`; `0.0 s` drift), followed immediately by `つづく` card (`22:30`) and OP-as-ED theme onset (`22:31`).

---

## 2. Chronological Multi-Pass Audiovisual Observation Log

*Evidence tags: `CAV` = Continuous Audio-Video (`1.0 fps` visual + stereo audio); `FRM-HI` = GPU-extracted high-fps (`4–5 fps`) tile strip; `TXT` = verified ABEMA/aligned Japanese caption witness; `INTERP` = bounded analytical interpretation clearly separated from direct observation.*

### Act I: Modern Frame & Merfolk Childhood (`00:00`–`06:13`)

- **`E01-OBS-001` (`00:00`–`00:13`, `CAV` — Cold Open Frame & Title Card):**
  - `00:00`–`00:03`: Kinema Citrus 15th Anniversary card (「キネマシトラス 15周年記念作品」), near-silence.
  - `00:04`–`00:11`: Camera holds on a warm domestic wooden shelf displaying a boxing trophy (`第20回 全国U18 ジュニアボクシング大会 女子最優秀選手賞 … 滋賀県`) alongside a framed photograph of two girls: a black-haired boxer wearing a medal and holding the trophy, and a red-haired girl holding the award certificate while sticking her tongue out playfully. **Audio (`CAV`):** Zero dialogue, zero musical score; only an offscreen rising motorboat / watercraft engine sound and water wash.
  - `00:12`–`00:13`: Hard audio cut to silence on black episode title card 「第1話 人魚姫ララ」.
  - *`INTERP`:* The cold open silently plants a contemporary Shiga boxing context (identifying the black-haired girl later introduced as Mari and an unidentified red-haired companion) 21 minutes before the narrative jumps to 2026 Shiga, establishing structural anticipation without narration.

- **`E01-OBS-002` (`00:14`–`01:20`, `CAV` — `西暦1777年`, `ララ 0歳`: Birth in the Clam & Biting Beat):**
  - `00:14`–`00:16`: Eight-pointed starlight flash accompanied by a crystalline chime; underwater bioluminescent palace architecture appears beneath gentle celesta/harp nursery underscore.
  - `00:18`–`00:40`: Young red-haired Luna and blue-haired Lisa hover excitedly over a giant pink clam, bickering energetically over whether the newborn's hair/color will be red or blue (`赤！` / `青！`), including playful cheek-squishing at `00:37`. Older sister Laura admonishes them in a calm, warm, mature register.
  - `00:41`–`00:45`: King Rowan enters in a deep, warm, resonant baritone (`どんな色であっても美しいわが娘だ`), with no harshness or authoritarian edge in this birth scene.
  - `00:46`–`01:05`: The clam opens in luminous glow; newborn baby Lara opens large blue eyes (`00:56`) to awed breaths. As a small live fish drifts past her face (`01:00`–`01:03`), baby Lara calmly **bites the fish's head cleanly off** with an unmistakable crisp crunch SFX, smiling contentedly as red fish blood drifts upward in the water.
  - `01:06`–`01:20`: Young Luna approaches and gently pokes baby Lara's cheek (`01:07`–`01:10`). Baby Lara turns and **bites Luna's finger** (`01:11`, crisp biting SFX). Luna's eyes well up (`01:12`), followed by an echoing comic shriek (`01:13`–`01:16`) that ripples across the exterior palace while jellyfish scatter in alarm.
  - *`INTERP`:* From literally zero years old, Lara is constructed audiovisually not as a delicate porcelain fairy-tale infant, but as an uninhibited, sensory-driven, cheerfully carnivorous/tactile creature whose impulses rupture fairy-tale solemnity into slapstick horror-comedy.

- **`E01-OBS-003` (`01:21`–`02:13`, `CAV` — `西暦1780年`, `ララ 3歳`: Toddler Havoc, Statue Head, & Hooded Crone Eye):**
  - `01:21`–`01:36`: Toddler Lara (age 3) swims joyfully past chewing on a live sea turtle while Luna chases her scolding (`こら！ララ！`). Elder sisters Lea (blue hair) and Laura (red hair) speak politely with a hunched, hooded elderly figure (referred to as a wet nurse / elder crone, raspy aged vocal texture: `千年を生きるわしから見れば…`).
  - `01:45`–`01:58`: While Laura praises Lara earnestly as a noble princess of light, toddler Lara drifts straight across the foreground holding the **severed stone head of Rowan's statue clamped in her jaws**, emitting muffled stubborn vocalizations (`ん…んー`) as Laura gasps in flustered panic.
  - `01:59`–`02:04`: Lisa steps in with bright, nurturing vocal warmth (`お城に飽きちゃったのよね、今日は一緒に外の世界に行きましょう！`); toddler Lara immediately brightens and chirps `うん！` (`02:04`), releasing the tension effortlessly.
  - `02:05`–`02:08`: Hard insert close-up on the hooded crone's **golden slit-pupiled eye** narrowing under the hood, punctuated by a sudden low ominous bass sting (`CAV`), before cutting back to Lisa happily carrying giggling toddler Lara out the palace gates (`02:09`–`02:12`).
  - *`INTERP`:* Visual-verbal irony (Laura's solemn praise undercut by Lara chewing Rowan's stone head) recurs as a signature comic grammar. Simultaneously, Lisa is established as Lara's most indulgent, emotionally attuned elder caretaker at age 3—making Lisa's violent tonal snap two minutes later (`04:00`) far sharper.

- **`E01-OBS-004` (`02:14`–`03:36`, `CAV` — Throne Room Confrontation & Grace's Vocal Morph):**
  - `02:14`–`02:37`: In the cavernous throne room, the hooded crone addresses Rowan in her hunched, raspy voice, claiming she sensed in Lara something akin to the late Queen (`亡き女王陛下と同じものを感じました`) and probing whether Rowan secretly hopes for "the princess's resurrection" (`プリンセスの復活を`, `02:33`–`02:37`).
  - `02:38`–`02:47`: Rowan lets out a sharp controlled breath, raises a hand to halt his bristling attendant, states coldly that prophecies are forbidden in the palace, and exposes the impostor (`お前、乳母ではないな`, `02:46`–`02:47`).
  - `02:48`–`02:56`: **Load-bearing vocal transformation (`CAV`):** Mid-sentence, the raspy elderly voice drops and widens seamlessly into Grace's poised, resonant, velvet contralto (`やあ、ローワン`, `02:54`–`02:55`) as stone floor tiles crack and her face morphs into a sharp-featured witch. The attendant gasps `魔女！`; Rowan growls `グレイス！` with tight fury.
  - `03:00`–`03:26`: Banded sea snakes writhe out of Grace's cloak with wet layered hissing SFX (`03:11`–`03:17`) as Grace speaks with cool amused provocation, warning that Lara's light could become a blade destroying the palace (`03:14`–`03:19`). Rowan barks the execution order `刺し貫け！` (`03:22`–`03:24`); guards lunge forward with tridents (`03:24`–`03:26`).
  - `03:27`–`03:36`: Grace dissolves into a burst of marine crustaceans and fish while her **reverberant, mocking laughter extends as a prominent audio L-cut (`03:27`–`03:35`) directly over the `03:32`→`03:33` visual hard cut** from the dark throne room into a bright sunlit turquoise coral reef.
  - *`INTERP`:* The auditory bridge denies Rowan visual or tonal containment: even after physical expulsion, Grace's voice literally invades the sunny outdoor reef where Lisa and Lara are swimming. Note that "the princess's resurrection" and Grace's warning are `CHARACTER_ASSERTION`s, not yet verified world law.

- **`E01-OBS-005` (`03:36`–`04:31`, `CAV` — Sunlit Reef, Human Doll, Lisa's Panic, & Secret Bedtime Spit-Out):**
  - `03:36`–`03:53`: Toddler Lara drapes limp and bored against Lisa (`つまんない？`), then perks up instantly (`あっち！`, `03:47`) and darts toward a half-buried human doll (`03:54`–`03:59`).
  - `04:00`–`04:14`: The instant Lisa recognizes the doll, her warm caretaker register snaps without transition into trembling, shrill, near-hysterical urgency (`に、人間のものよ！はやく捨てちゃいなさい！`, `04:00`–`04:04`, `醜く 呪われた存在…… 触れるだけでも大きな罪よ！`, `04:07`–`04:13`). Lisa grips and shakes toddler Lara while the visual cuts tightly between the doll's painted staring face and Lara's wide, glistening blue eye (`04:10`–`04:13`), capped by a bright starlight flash (`04:14`).
  - `04:15`–`04:31`: Nighttime clam bed under a glowing jellyfish blanket. Elder sisters (Rosa and Luna) gently wish Lara goodnight (`おやすみ`) and dim the luminescent sea-flower lamps. Once alone in dim cyan darkness, toddler Lara puffs her cheeks and **spits out the severed head of the human doll she had concealed inside her mouth** (`04:25`–`04:26`, comic wet exhale/pop SFX `ぷはっ`). She gazes at the doll head with a soft, fascinated smile and murmurs fondly `へんなの` (`04:30`).
  - *`INTERP`:* Lisa's fear is audibly genuine panic rather than cold ideological lecturing—suggesting deep generational trauma or dread surrounding humans. Conversely, Lara's clandestine smuggling of the doll head inside her mouth combines her earlier oral-tactile gag with her first act of quiet, self-directed defiance: prohibition amplifies curiosity rather than instilling disgust.

- **`E01-OBS-006` (`04:32`–`06:13`, `CAV` — `西暦1787年`, `ララ 10歳`: Royal Ring Ceremony, Spire Talk with Luna, & Secret Treasure Grotto):**
  - `04:32`–`04:58`: Rising bubble wipe (`04:32`–`04:34`) opens onto a sunlit red-coral hall where Rowan bestows the royal ring on 10-year-old Lara (`04:35`–`04:46`). As Lara gazes at the ring with an awed breath (`はあ…`, `04:47`–`04:48`), **Rowan visibly softens into a gentle paternal micro-smile and emits a quiet, warm approving `うん` (`04:49`–`04:51`)** (non-captioned or minimal vocalization).
  - `04:59`–`05:21`: Rowan's tone immediately tightens back into solemn royal injunction as he strictly forbids approaching humans or the surface.
  - `05:22`–`05:52`: Night atop the castle spire. Luna floats relaxed beside Lara and teases her knowingly (`お父さまはなんでもお見通しね`), winking warmly (`05:31`). Lara exhales a soft sigh, then voices sparkling, yearning wonder (`一度でいいから見てみたいわ`, `05:35`–`05:41`). Luna drifts on her back beside a small red crab, dismissing the refrain affectionately (`百回だって聞いたわ…ばかね`). Lara softens with vulnerable self-doubt (`ばかかなあ……`, `05:45`–`05:46`). Luna's vocal delivery abruptly drops all playfulness offscreen (`大バカよ。人間に会ったからってそれでどうなるの？`, `05:47`–`05:52`).
  - `05:53`–`06:13`: Slow visual dissolve from Lara's downcast eye into a dark abyssal cave (`05:53`–`06:00`) scored by wistful solo piano and sparse strings. The grotto holds Lara's secret hoard of salvaged human artifacts (straw hat, hourglass, glass bottle, book, die, parasol, birdcage, cracked classical male marble bust). Lara hugs her arms/grotto gloom and murmurs in a small, quietly wounded voice `大バカ……だって……` (`06:04`–`06:07`).
  - *`INTERP`:* Rowan's `04:49`–`04:51` paternal micro-smile and soft `うん` is crucial counter-evidence against reducing Rowan to a one-note tyrant: his authority coexists with genuine paternal tenderness. Likewise, Luna's sudden pragmatic frost (`大バカよ`) visibly bruises Lara, showing how deeply Lara internalizes her sisters' dismissals (later echoed directly in her `11:18` confession to Grace).

### Act II: Shipwreck, Trial, & Grace's Bargain (`06:14`–`12:03`)

- **`E01-OBS-007` (`06:14`–`07:20`, `CAV` — `西暦1792年`, `ララ 15歳`: Burning Shipwreck & Rescuing the Prince):**
  - `06:14`–`06:34`: Chaotic crackling fire, shouting sailors muffled through water (`水をかけろ！` / `王子はどこだ！`), and sinking luxury artifacts (cross, goblet, jewelry) drifting down into the ocean. Teenage Lara (age 15) trembles with urgent empathy (`みんなに知らせないと…！`).
  - `06:35`–`06:54`: An underwater explosion propels an unconscious blond young man with a red ponytail ribbon downward through golden firelight (`06:35`–`06:40`). Shimmering harp and glockenspiel swell cleanly into the mix (`CAV`) as Lara gasps (`はっ`, `06:41`), catches him gently, and gazes closely at his face (`06:47`–`06:53`) with trembling, awestruck breaths (`はあ…はあ…`). Bright starlight flash (`06:54`).
  - `06:55`–`07:20`: Cut to the burning vessel (`王子！王子ーー！`), then quiet pensive strings in Lara's palace room where she silently twists the royal ring around her finger (`07:09`–`07:11`), intercut with a brief bright memory flash of the sunrise beach where she placed the Prince safely beside a rowboat (`07:14`–`07:20`).
  - *`INTERP`:* Turning the royal ring (`07:09`–`07:11`) visually binds Rowan's token of merfolk belonging to Lara's unspoken transgression and longing.

- **`E01-OBS-008` (`07:21`–`08:51`, `CAV` — Domestic Sisters Beat & Rowan's Interrogation/Trial):**
  - `07:21`–`07:38`: Ordinary-life detail: Luna snaps Lara out of her reverie (`ララ！`) while petting a tiny red dumbo octopus, and Lisa affectionately cradles a glowing sharp-toothed anglerfish (`07:25`–`07:30`). Lara hesitantly tests the waters in a quiet, vulnerable tone: `お姉ちゃん……人間って——` (`07:35`–`07:38`).
  - `07:39`–`08:10`: Her sentence is severed by a violent door blast (`07:39`–`07:42`, heavy booming SFX). Rowan strides in with armed guards. Crucially, Rowan states he **already knew she had previously brought human objects into the palace** (`07:51`–`07:56`), implying prior tolerated restraint, before citing the decisive trigger: land sand discovered in her room (`08:00`–`08:04`).
  - `08:11`–`08:38`: Framed under an icy blue vertical shaft of light, Rowan grips Lara's shoulders firmly (`08:12`–`08:18`), reiterating that humans are vile and cursed. Lara lowers her eyes and replies softly, not screaming: `わからない……` (`08:22`). **Vocal nuance (`CAV`):** Rowan does not immediately explode; his brow furrows and he emits a tight, stunned, low `ん？` while the sisters gasp. Lara lifts her gaze and asks steadily, trembling yet clear: `本当に……人間って、醜い生き物なの？` (`08:28`–`08:33`).
  - `08:39`–`08:51`: Framed behind dark sea-vein glass/bars (`08:43`–`08:47`), Rowan delivers his sentence in stony, low authority: **her spoken question is far more sinful than her physical deed** (`今の言葉は、お前のしでかしたことよりもはるかに罪深い`), condemning her to 100 mornings of dungeon confinement.
  - *`INTERP`:* Rowan's own words confirm that what triggers institutional severity is doctrinal doubt (epistemic disobedience) even more than smuggling artifacts—which Rowan had quietly overlooked until sand proved surface contact and Lara openly questioned the dogma. Also note the subtle world-building humor/characterization of Lisa tenderly nursing a terrifying deep-sea anglerfish (`07:25`–`07:30`), illustrating merfolk aesthetic norms versus human ones.

- **`E01-OBS-009` (`08:52`–`12:03`, `CAV` — Dungeon Confinement, Grace's Bargain, Mirror Shatter, & Rousseau Dictum):**
  - `08:52`–`09:05`: Lara sits dejected behind dark dungeon bars, murmuring self-reproachfully (`どうしてあんなこと言っちゃったんだろう`).
  - `09:06`–`09:36`: Grace glides in accompanied by hissing sea snakes and casually **bites a bioluminescent jellyfish in half** (`09:13`–`09:14`, crisp crunch/squelch SFX—mirroring baby Lara's candid marine appetite!). Grace introduces herself as a witch and **Lara's aunt** (`お前の叔母でもある`, `09:20`–`09:24`); Lara reacts with genuine shock (`初めて聞いたわ！`). Grace retrieves a glowing turquoise potion phial from the toothed mouth of a grotesque familiar (`09:33`–`09:36`).
  - `09:37`–`10:28`: Grace speaks in smooth, diagnostic, rhetorically probing cadence, naming Lara's suffocation inside palace rules. At `10:04`–`10:06`, Grace produces an ornate dark-framed **magic mirror**. As Lara looks into it, the glass flares vivid magenta showing the Prince's back and red ponytail ribbon (`10:20`), then **violently shatters** (`10:21`–`10:22`, sharp glass-break SFX). Grace declares the mirror reflects and tests the viewer's heart (`CHARACTER_ASSERTION`).
  - `10:29`–`11:08`: When Lara stays silent and immobilized, Grace turns dismissive (`つまらん`), casually melts the iron prison bars with glowing fiery fingertip heat (`10:51`–`10:55`, sizzling metallic SFX), mocks Lara as a coward (`臆病者`), and begins walking away (`さらばだ`).
  - `11:09`–`11:25`: Lara breaks her silence in a quiet, trembling, resolute voice, repurposing Luna's earlier insult (`05:47`) into self-definition: `私は臆病者なんかじゃないわ。でも大馬鹿者なの…` (`11:09`–`11:23`).
  - `11:26`–`11:46`: Grace halts, intrigued, and delivers the thematic dictum (echoing Rousseau's *Émile*): `私たちは二度生まれる。一度目は存在するため、二度目は生きるために… 決めるのはローワンでも掟でもない、お前自身だ、ララ` (`11:26`–`11:44`).
  - `11:47`–`12:03`: Over heavy, close-miked trembling breaths from Lara (`11:48`–`11:51`), Lara's ringed hand reaches deliberately through the melted bars toward the turquoise potion (`11:54`–`11:56`). Blinding cyan flash (`11:57`) cuts to black screen as Grace's echoing voice delivers `勇気あるプリンセスに祝福を` and `さようなら、ララ` (`11:59`–`12:02`).
  - *`INTERP`:* Grace's rhetorical style is not crude brute coercion; she removes physical bars (`10:51`–`10:55`), withdraws under feigned boredom, and frames transformation as Lara's self-authored choice—while carefully omitting the catastrophic collective cost later revealed in the mirror gallery (`17:16`–`19:22`).

### Act III: Surface Courtship, Balcony Betrayal, & Sea-Foam Dissolution (`12:04`–`15:52`)

- **`E01-OBS-010` (`12:04`–`13:49`, `CAV` — Surface Awakening, Title Card, Voice-Removal VO, & Silent Courtship Montage):**
  - `12:04`–`12:25`: Surf wash and gull/coastal ambiance as Lara wakes on a sunlit beach discovering human legs (`12:09`–`12:18`). She stands unsteadily and topples onto the sand under the full series title card 「さよならララ / Goodbye, Lara」 (`12:19`–`12:25`).
  - `12:26`–`13:18`: Carriage ride along a green river with the Prince and an older minister. Overlaid in flashback VO (`CAV`), Grace stipulates the contract terms: the human form is temporary; Lara must obtain **"true love" (`本当の愛`)**—explicitly contrasted against mere romantic infatuation (`恋心`)—or dissolve into sea foam; and Grace **takes Lara's voice** (`13:10`–`13:14`), ironically rationalizing that a single spoken word already got her ostracized by Rowan (`CHARACTER_ASSERTION`).
  - `12:52`–`13:49`: Wordless courtship montage scored by bright pastoral/waltz-like strings and woodwinds: Lara hugging the Prince in a daisy meadow (`12:52`–`13:03`, blushing joy); stumbling over noble dress/fan etiquette; accidentally spilling red wine at a formal banquet while a stern aristocratic woman glares coldly; reading quietly beside the Prince; masquerade ball; spinning together in a sunlit rose-petal garden (Lara smiling radiantly in silence while the Prince laughs brightly `アッハハハ`); rowing on a sunlit stream. Intercut at `13:35`–`13:54`: Grace peers through her cracked magenta mirror, voicing her experiment's thesis (`本当の愛とは声ならぬ光そのものだ…愚かな人魚の物語の結末を…愛の真価を！`).
  - *`INTERP`:* Removing Lara's voice forces Act III's entire romance into silent bodily pantomime for Lara while the Prince retains full speech and social fluency—highlighting the extreme asymmetry of a courtship in which Lara cannot ask questions or define herself verbally.

- **`E01-OBS-011` (`13:47`–`14:07`, `CAV` + `FRM-HI` — Spiral Tower Balcony & Interrupted Kiss [HIGH-FPS ESCALATED]):**
  - `13:47`–`13:57`: Night atop a tall dark spiral tower beneath a crescent moon; wind and hushed suspenseful strings. The Prince and Lara stand face-to-face on the balcony.
  - `13:58`–`14:06` (**Verified via `E01_diag1_kiss_recoil_13m59_14m06.jpg` at 5 fps**): As they lean in (`13:59`–`14:01`), Lara closes her eyes trustingly while **the Prince keeps his eyes wide open**. Right before lip contact (`14:02`–`14:03`), the Prince's pupils contract sharply; he emits a clipped startled `ん？` followed by a disgusted/recoiling `うっ！` (`14:03`–`14:04`) and **shoves Lara violently backward** (`14:04`–`14:05`).
  - **Evidentiary Discipline Note (`OPEN`):** On the 5 fps strip, the Prince's sudden flinch and shove occur *prior* to the close-up reveal of red scales erupting on Lara's legs at `14:09`. No explicit visible flash of scales, gills, or transformation appears on Lara's face/neck at `14:02`–`14:03` in the viewed frames; therefore the exact sensory cue (visual, tactile, or olfactory) triggering his `14:02` recoil remains visually unshown in E01 and must NOT be fabricated.

- **`E01-OBS-012` (`14:08`–`15:52`, `CAV` + `FRM-HI` — Tail Reversion, Dagger Rejection, Mirror Shatter, & Dissolution [HIGH-FPS ESCALATED]):**
  - `14:08`–`14:22`: Wet snapping/cracking SFX as red scales tear across Lara's ankles (`14:09`) and burst into a full crimson mermaid tail (`14:11`–`14:14`). The Prince scrambles backward in revulsion and levels an ornate dagger directly at Lara's face (`14:16`–`14:21`).
  - `14:23`–`14:37`: Grace watches via her mirror and dismisses the collapse with bored disdain (`悲劇の主人公…か。フン、つまらん結末だった`, `14:23`–`14:30`). The Prince snarls in furious contempt: `まさか人魚だとは…その醜くおぞましい姿で私をかどわかせると思うか！` (`14:30`–`14:37`).
  - `14:38`–`15:06`: Brief memory flashes of Rowan's and Luna's warnings. Lara weeps silently on the stone floor; her internal voice (restored solely as inner monologue) trembles with grief rather than hatred: `やっぱり皆が正しかったのかもしれない…でも、人間を、あなたを、私…愛してしまったの` (`14:51`–`15:05`), culminating in a devastating, fragile tearful smile (`15:01`–`15:05`).
  - `15:07`–`15:19`: **Crucial AV Sequence (`CAV`):** Starlight flash + crisp metallic drop/slash SFX (`15:07`–`15:08`) as the Prince flinches back. Simultaneously at `15:10`–`15:11`, Grace jolts upright in genuine shock as her dark mirror glows intense magenta and **shatters violently (`15:15`–`15:18`)**—shifting Grace from bored dismissal (`14:28`) into a fierce, captivated, triumphant smirk (`15:19`)!
  - `15:20`–`15:42`: Curled inside an expanding pool of white sea foam with her chest glowing pale pink, Lara whispers in a fragile, fading breath: `ねえお父さま…人魚は美しく人間は醜い…そうじゃなかったみたい…わたしって、醜かったんだ……`.
  - `15:43`–`15:49` (**Verified via `E01_diag2_blade_dissolve_15m43_15m49.jpg` at 5 fps**): A rainbow starlight spark rises from Lara's glowing chest (`15:43`–`15:44`); the Prince's dagger levitates vertically in blackness (`15:45`); close-up on the blade tip reveals an **engraved staring eye motif** (`15:45.6`–`15:46.2`); immediately followed by an **extremely brief (~3-frame) flash of the Prince's horrified lower face** (`15:46.4`–`15:46.6`, completely invisible at 1.0 fps!); Lara lets out a tiny quiet gasp (`あっ`) and disintegrates swiftly into white sea foam leaving only her empty collar and pearl earrings (`15:47`–`15:48`), sealed by a single deep resonant heartbeat thump (`15:49`) into total blackness.
  - *`INTERP`:* The 5 fps strip confirms that the Prince's own reaction at `15:46` is terror/horror as the eye-inscribed blade levitates—and Grace's abrupt pivot from `つまらん結末` (`14:28`) to electrified smirk (`15:19`) happens *specifically* after Lara declares enduring love (`15:01`–`15:05`) and shatters the mirror (`15:15`–`15:18`), establishing that Lara's unreciprocated love produced an unexpected supernatural anomaly rather than an ordinary failure.

### Act IV: Rebirth, Ruined Palace, Mirror Visions, & Grace's Trial (`15:53`–`21:25`)

- **`E01-OBS-013` (`15:53`–`16:52`, `CAV` — Dark Clam Chamber Rebirth & Ruined Palace):**
  - `15:53`–`16:04`: Vast shadowed seabed dome packed with giant dark closed clam shells. A central clam slowly cracks open with an eerie chime and creaking shell SFX (`15:56`–`16:00`), revealing Lara asleep in mermaid form surrounded by pearls.
  - `16:05`–`16:23`: A tiny fish swims right up to Lara's lips; still groggy, Lara **reflexively snaps it cleanly in half** (`16:05`–`16:07`, crisp bite SFX—direct visual-auditory callback to her 0-year-old birth at `01:00`!). Red fish blood curls through the dark water (`16:18`–`16:22`) as Lara blinks in dazed confusion and whispers `なんで？私、死んだんじゃなかったっけ……？` (`16:16`–`16:22`, vocal quality restored and natural).
  - `16:24`–`16:52`: Lara swims out into a desolate, collapsed palace littered with massive aquatic skulls and dim murky blue silence (sparse hollow underwater ambience, zero comforting music). She finds Rowan's abandoned trident resting in the rubble (`16:35`–`16:40`) and calls out with rising raw panic and echo: `お父さま！お姉ちゃん！どこ！！` (`16:42`–`16:50`).

- **`E01-OBS-014` (`16:53`–`20:03`, `CAV` — Mirror Chamber Visions & Rowan's Final Message):**
  - `16:53`–`17:15`: Lara pushes open an ornate purple door into Grace's vast hall of towering dark mirrors. Touching the central mirror (`17:10`–`17:15`, desperate plea `教えて、一体何が起こったの！`), successive magenta visions ignite and shatter:
    1. `17:16`–`17:24`: Furious Rowan confronting Grace (`私の娘に何をした！`), answered coolly by Grace (`お前の娘が自分で選んだんだ`).
    2. `17:30`–`17:37`: Sisters weeping in panic (`災いが訪れるわ！`).
    3. `17:40`–`17:46`: The underwater palace visibly darkening as its bioluminescent light fails (`城の光が！`).
    4. `17:48`–`17:55`: An aged merfolk voice declaring the royal bloodline cursed.
    5. `17:58`–`18:36`: A visibly strained, desperate Rowan entering a whale-skeleton lair to seek Grace's aid in abandoning the dying palace for a new dwelling, while Grace laughs maniacally over silhouettes of merfolk fleeing into blackness.
    6. `18:38`–`19:22`: **Major Vocal Performance Peak (`CAV`):** Exhausted, visibly scarred Rowan cradles a collapsed daughter in dimness. His regal baritone is stripped to a hoarse, ragged, trembling whisper/rasp: `どれだけの月日が失われたのだ…われわれはもう消えゆくしかないのか…ララ、お前はいつかよみがえる。私に残った最後の光をお前に…お前がどれだけ罪深くとも、それでも、私は、お前を、愛している`. At the final word, the mirror shatters (`19:22`).
  - `19:24`–`20:03`: Lara curls into a tight fetal ball amid shattered frames, sobbing with raw, broken gasps and full vocal collapse (`わたしが願ったから…この身だって命だって捧げる…だから、返して！お父さまを！みんなを！！`).
  - *`INTERP`:* Rowan's `18:38`–`19:22` delivery profoundly complicates his earlier doctrinal severity (`08:43`): even while still naming Lara "sinful" (`どれだけ罪深くとも`), he spends his final light to revive her and ends in unconditional paternal love—a devastating collision of authoritarian orthodoxy and genuine devotion.

- **`E01-OBS-015` (`20:04`–`21:25`, `CAV` — Grace's Conditional Revelation & Trial):**
  - `20:04`–`20:21`: Grace's hand-mirror flares magenta above Lara (`それは本当か、ララ？`), baiting Lara's guilt (`全部お前が始めたんじゃないか`), which Lara owns with a raw scream (`そうよっ！`, `20:17`).
  - `20:22`–`20:43`: Grace reveals (`CHARACTER_ASSERTION`) that Rowan and the family are **not dead**, but sleeping with faint light sealed inside the giant clam shells, and only Lara can awaken them.
  - `20:44`–`21:25`: Escalating percussive/orchestral surge (`CAV`) as Grace imposes a fierce trial: `試練を与えてやろう…その手でこの私を貫け！お前の物語をもう一度見せてみろ、ララ！` (`20:44`–`21:05`). Without hesitation, Lara thrusts her ringed hand straight through the glowing magenta glass (`21:00`–`21:09`) and pulls forth a fresh glowing **turquoise potion phial** (`21:11`–`21:13`). An explosive water geyser erupts upward out of the mirror (`21:14`–`21:23`) as Grace cries `勇気あるプリンセスに祝福を！`, culminating in a white starlight flash (`21:23`).

### Act V: 2026 Shiga Arrival, Mari's Introduction, & OP-as-ED (`21:24`–`24:00`)

- **`E01-OBS-016` (`21:24`–`22:14`, `CAV` — 2026 Lake Biwa Skyline, Mari & Gon-chan, & Lisa Cameo):**
  - `21:24`–`21:48`: Lara rockets out of dark waters atop a colossal lotus-shaped water geyser framed against an enormous yellow full moon (`21:26`–`21:28`), now wearing human legs and a sailor-style blouse with a red ribbon. A sweeping, luminous choral/orchestral theme enters (`CAV`) over sweeping night panoramas of modern lit highways, shops, and Lake Biwa's shore, stamped `西暦2026年 滋賀県大津市近辺` (`21:42`–`21:46`).
  - `21:43`–`21:48`: Down on a lakeside walkway, a black-haired high school girl (**Mari** — matching the cold open's boxing trophy photograph!) walks in a sailor uniform with red boxing gloves slung over her back, carrying a red-rimmed glass bowl holding a goldfish. A gruff, urgent voice calls out from the fish (`まり！急げ！`, `21:43`–`21:45`); Mari replies in warm, casual, exasperated Shiga/Kansai intonation: `もー！どうしてん ゴンちゃん……` (`21:45`–`21:48`).
  - `21:50`–`22:14`: High overhead, Lara loses her footing on the water column (`21:50`) and plummets screaming across the starry night sky like a streaking comet (`21:51`–`21:58`). Rapid modern-Shiga reaction cuts: a Shiba Inu barking beside a roadside *Tobita-kun* traffic cutout; Lara streaking past a glowing **HEIWADO** sign; and **at `21:55`–`21:58`, blue-haired Lisa standing calmly in modern night attire holding a smartphone and wearing a red-gem ring**, silently tracking the streak overhead without speaking! Below, Mari spots the falling speck (`……ん？` repeated three times, escalating smoothly from mild curiosity into panicked staccato gasps `おっ、おっ！`).
  - *`INTERP`:* Lisa's silent 2026 cameo (`21:55`–`21:58`) wearing a red-gem ring directly undermines Grace's sweeping claim (`20:22`–`20:43`) that the entire family is merely asleep in clams—establishing an immediate visual mystery exclusively for the audience before Lara knows anything. Meanwhile, Mari's very first lines showcase casual Kansai/Shiga dialect, everyday practicality (carrying a talking goldfish in a bowl!), and unhurried warmth before the kinetic switch.

- **`E01-OBS-017` (`22:15`–`22:30`, `CAV` + `FRM-HI` — Mari's Boxing Interception & Ring-Knockout [HIGH-FPS ESCALATED]):**
  - `22:15`–`22:25` (**Verified via `E01_diag3_mari_punch_22m15_22m25.jpg` at 4 fps**): Mari snaps instantly into fierce athletic focus against a stylized crimson backdrop (`22:16`), plants her school loafer decisively on wet pavement, **bites the red boxing-glove strap with her teeth to pull the gloves onto her hands (`22:17`–`22:18`)**, sets Gon-chan's goldfish bowl carefully between her planted feet (protecting the fish even in an emergency!), leaps/unleashes a blistering flurry of punches keeping falling Lara airborne against the giant full moon (`22:18`–`22:21`, punch impact SFX), and finishes with a crisp straight right (`22:22`–`22:25`) that sends **Lara's royal ring flying off her finger in suspended slow motion**, hanging right between Mari's fierce focused eyes and Lara's stunned, knocked-out face!
  - `22:26`–`22:30`: Hard slam to black silence (`22:26`). After a beat, Mari speaks quietly in deadpan/reflective Kansai cadence: `これが……出会い` (`22:28`–`22:30`), followed by cobalt-blue card `つづく` (`22:30`).
  - *`INTERP`:* Mari's reflex is simultaneously absurd slapstick and sharp character exposition: even facing an unexplained human missile from the night sky, she protects the goldfish bowl first, straps her gloves via practiced muscle memory, and reacts with disciplined boxing mechanics rather than freezing—instantly flipping E01's 21-minute gothic fairy-tale tragedy into kinetic modern Shiga comedy while physically separating Lara from Rowan's royal ring at the exact instant of first contact.

- **`E01-OBS-018` (`22:31`–`24:00`, `CAV` — OP-as-ED Credits Sequence):**
  - `22:31`–`23:59`: Full bright pop-rock theme song 「さよならララ」 (performed by いきものがかり, credited onscreen) plays over clean white-and-cobalt scrolling staff and cast credits (no animated OP/ED visuals in E01), closing with `In tribute to Hans Christian Andersen`. Note: vocal cast credits appear onscreen here (`TXT`/onscreen credits), and per analytical rules, external voice-actor identity is NOT treated as diegetic character evidence.

---

## 3. Initial Independent Hypotheses & Open Questions (Pre-Specialist / Pre-Corpus)

1. **Tonal Architecture (Gothic Tragedy vs. Tactile Slapstick):** E01 deliberately fractures high-solemnity fairy-tale presentation from minute 1 (baby Lara crunching live fish and biting Luna; toddler Lara chewing Rowan's stone head; reborn Lara biting another fish; Mari boxing Lara out of the sky). The comedy is not mere relief—it anchors Lara's uninhibited bodily appetite and Mari's grounded physical agency against ceremonial dogma.
2. **Rowan's Split Characterization:** Auditory and facial evidence (`00:41`, `04:49` paternal micro-smile/soft `うん`, `07:51` prior leniency, `08:22` quiet `ん？` before sentencing, `18:38`–`19:22` hoarse unconditional farewell) refutes a flat authoritarian-villain model; Rowan embodies tragic fusion of genuine paternal love and rigid ideological absolutism.
3. **Grace's Ambiguous Motivation:** Grace shifts from cool contempt (`14:28` `つまらん結末`) to electrified fascination (`15:19` smirk after mirror shatter). Her trial (`20:44`–`21:05`) treats Lara's capacity to love despite rejection as an unprecedented force, yet Grace's selective omissions (especially juxtaposed with Lisa's 2026 smartphone cameo at `21:55`) keep Grace's honesty deeply suspect.
4. **Candidate Non-Captioned Vocalizations / Auditory Nuances to Cross-Check with Specialist B:**
   - Rowan's soft paternal `うん` (`04:49`–`04:51`).
   - Toddler Lara's muffled `ん…んー` while clamping Rowan's stone head (`01:49`–`01:57`) and wet spit-out `ぷはっ` (`04:25`–`04:26`).
   - Rowan's quiet stunned `ん？` (`08:23`) reacting to Lara's `わからない……`.
   - Prince's `ん？`/`うっ！` (`14:03`–`14:04`) and Lara's micro-gasp `あっ` (`15:47`) immediately before full foam dissolution.
   - Verify whether any audible Japanese lines in E01 diverge materially from the verified ABEMA text layer (`SUBTITLE_DIVERGENCE_SUSPECTED` check pending Specialist B comparison).

---
*FREEZE SEAL: Completed and written by Principal Audiovisual Analyst (`Gemini 4 Neon (XHigh)`) before opening any E01 Specialist draft (`SPEC_A`/`B`/`C`), Critical Review, or existing canonical corpus document (`SYL_EP01_DEEP_READING.md` / `SYL_BLOCKERS_AND_EVIDENCE_DEBTS.md`).*
