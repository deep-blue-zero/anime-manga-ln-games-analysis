---
artifact_id: SYL_AV_E11_OBSERVATION_LOG_FROZEN
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — E11 Independent Principal Audiovisual Observation Log

> **Freeze State:** `FROZEN` (Principal blind continuous AV inspection of Parts 1–4 `00:00`–`24:01` and Section 6 targeted native-1080p stills, high-fps strips, and 7 lossless PCM WAV verifications sealed on disk; zero Specialist, Critical Review, or canonical E11 corpus exposure prior to seal; `blind_order_achieved: true`)
> **Episode:** E11 — 第11話「魔女グレイス」 (*Majo Gureisu*)
> **Principal Analyst:** Gemini Neon (`gemini-4-neon-xhigh`, local Antigravity inspection route)
> **Repository Basis Commit:** `0b4946733f1fafdf009e85b3d6b41b48ed8df615` (`origin/main`)

---

## 1. Source Identity, Verification & Calibration Lock

- **Video Source (Read-Only):** `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 11 (1080p) [D783C7EA].mkv`
  - **Size / Duration:** `1,466,359,434` bytes (`1440.250 s`, `24:00.250`), H.264 1920×1080 `yuv420p` `23.976 fps`, AAC stereo 44.1 kHz (`jpn`), embedded ASS (`eng`)
  - **SHA-256:** `0a73016906b2e89ea50fb712b39d4bdb6585e7ecd1aca64a9fd771a9ace34607`
- **Complete Lossless Audio Source:** `[external-primary-source-root]\03_ai_analysis\audio\ep11.complete-audio.flac` (`1440.124807 s`)
  - **SHA-256:** `2e629ce2c72c8582e879b3efaa16c81738b6920201f7deb143b08827e8290be5` (`register_lock_match: true`)
- **Untouched ABEMA Japanese SRT:** `[external-primary-source-root]\japanese_subtitles\さよならララ.S01E11.魔女グレイス.WEBRip.ABEMA.ja[cc].srt` (`330` cues, `24,449` bytes)
  - **SHA-256:** `d2103c9eda157f34ad74a6cf16831380d0b3a4558468618e702c49422f570f08`
  - **Aligned Derivative Witness Lock:** Aligned SRT `feb1bac2...`, Aligned ASS `7472a853...` (`register_lock_match: true`), `abema_vs_aligned_text_identical: true` (`0` text diffs across `330` cues).
- **Bundle & Index Locks (Verified Match Against `SYL_SOURCE_REGISTER.md`):**
  - Bundle ZIP `0620ef21...`, `dialogue_index.csv` `d15f1306...`, `manifest.csv` `06f771ff...` (`all_register_locks_match: true`, `699` frames, `00-00-01.880` to `00-24-00.000`).
- **Timestamp Calibration (MKV vs. ABEMA):** Constant offset **`-0.123 s`** (`MKV = ABEMA - 0.123 s`; onset MAD `0.014 s`, local windows `[-0.129, -0.123, -0.106]`, activity F1 `0.911559`, `drift_correction: "none required"`). Video timestamps below follow MKV stream time (`0.000 s` origin).
- **Working Media (GPU NVDEC/NVENC):** 4 overlapping 720p MP4 segments (`E11_seg1` `00:00`–`06:10`, `E11_seg2` `06:00`–`12:10`, `E11_seg3` `12:00`–`18:10`, `E11_seg4` `18:00`–`24:01`; RTX 3080 Ti `-hwaccel cuda` + `h264_nvenc`), plus 1080p diagnostic stills and lossless PCM WAV clips in `01_Working_Media\E11\diag\`.

### Exposure & Isolation Attestation (Pre-Freeze)
- **Canonical E11 analytical corpus exposure:** `NONE` (zero canonical E11 deep reading, monographs, ledgers, or E11 evidence-debt records opened prior to observation freeze).
- **Specialist A/B/C exposure:** `NONE` (`blind_order_achieved: true` — Principal inspection written strictly prior to receiving or inspecting any Specialist A/B/C output or Critical Review).
- **Chronological discipline:** Zero E12 source files, subtitle files, or downstream canonical artifacts inspected.

---

## 2. Principal Direct Observation Log — Part 1 (`00:00`–`06:10`, `E11_seg1`)

### `E11-OBS-001` | `00:00`–`00:54` | Cold Open — Young Grace & Rigmor on the Skeletal Graveyard (`CAV`)
- **Visual (`CAV`):**
  - `00:00`–`00:10`: Black frame opening into a silhouetted hand raised toward the towering dark-blue castle spires (`00:02`–`00:09`), wearing a **large oval dark-stone ring framed in gold/red on the middle finger**.
  - `00:10`–`00:21`: Slow lateral pan across a massive underwater skeletal ribcage graveyard, revealing **two young blue-haired mermaid princesses** seated side by side atop a giant skull (`00:15`–`00:21`).
  - `00:22`–`00:47`: Close-ups distinguish the twins sharply: **Young Grace** (wavy parted blue hair tied with a red bow/clip, **yellow-amber eyes with vertical slit pupils**, bold brows, blue chevron chest emblem) speaks boldly (`もう、こんな窮屈な城にはうんざりだ。私はここから抜け出して、新たな世界が見たい。だから、地上へ行く / そうだ、そこでは人間という奴らが我々よりもずっと自由な暮らしをしている……人間はおかしな足を持っていてな……`). **Young Rigmor** (straight bangs, blue hair with yellow serrated clip, **luminous silver-white eyes**, rib-motif chest tunic) listens with gentle wonder (`地上？ / じゃあ、どうやってそこに行くの？ / でも新しい世界、それって美しい夢だわ。私もこの目で見てみたい。その世界を、あなたの夢を、グレイス`).
  - `00:44`–`00:54`: Grace flushes faintly and breaks into a radiant smile (`ああ、リグモア！いつか地上へ！私たちの新たな夢だ！`). Camera tilts up from the twins' backs past the spires straight into blinding blue-white sunlit surface rays (`00:48`–`00:53`), snapping into a **prismatic 8-pointed star chime flash (`00:54`)**.
- **Audio & Performance (`CAV`):**
  - Delicate, wistful solo piano/strings underscore (`00:01`–`00:53`). Striking linguistic polarity between the identical-generation twins: Young Grace uses assertive, masculine-inflected/royal diction (`うんざりだ`, `そうだ`, `奴らが`, `我々よりも`, `な`), whereas Young Rigmor uses soft, polite feminine cadence (`〜の？`, `〜わ`, `あなたの夢を`), yet both share genuine, unforced sisterly intimacy.

### `E11-OBS-002` | `00:55`–`01:06` | Underwater Descent — Mari Inside Umihebi's Bubble (`CAV`)
- **Visual (`CAV`):**
  - `00:55`–`01:06`: Rising bubble -> dark underwater swirl (`00:55`–`00:56`) -> **Mari** in sailor uniform suspended inside a translucent air bubble, blue-and-black banded white-skulled **`ウミヘビ`** coiled around her arms/shoulders (`00:57`–`01:06`) descending past the purple-windowed palace spires (`00:59`–`01:01`).
  - Crucially, Mari's facial expression inside the bubble (`00:57`–`00:58`, `01:02`–`01:06`) is wide-eyed, composed, and attentive—not drowning or thrashing.
- **Audio & Performance (`CAV`):**
  - Muffled underwater bubble turbulence and deep cavern resonance; Umihebi speaks in a calm, grave baritone (`進むぞ。もっと深い、深い底まで`).

### `E11-OBS-003` | `01:07`–`02:36` | Opening Sequence (`さよならララ`, 90 s Standard OP) (`CAV`)
- **Visual & Audio (`CAV`):**
  - Standard 90 s OP (`01:07`–`02:36`). Retrospective visual pay-off inside the recurring OP montage (`02:02`–`02:07`): young Rowan & Rigmor, Grace & the human nobleman, baby blue-haired twins, and the white/yellow daffodil now lock directly onto E11's flashback cast.

### `E11-OBS-004` | `02:37`–`03:19` | Grace's Hidden Chamber & The Magic Mirror (`CAV`)
- **Visual (`CAV`):**
  - `02:37`–`02:51`: **No episode title card.** Concentric water ripples in pitch black framed by red coral (`02:37`–`02:39`). Mari wakes lying in shallow dark water (`02:41`–`02:44`), rising to follow Umihebi (`02:45`–`02:50`) toward a triangular gap of pale light between draped curtains (`02:48`–`02:51`).
  - `02:52`–`03:18`: Vast shadowy curtained chamber lit by glowing turquoise patterns (`02:52`–`02:59`), centered on an islet supporting an oval gilded mirror held by white coral branches (`02:52`–`02:58`). Mari steps before the mirror (`03:02`–`03:08`); its glass ignites into radiant magenta-pink glow (`03:09`–`03:17`), swallowing the screen in pale pink-white light (`03:17`–`03:19`).
- **Audio & Performance (`CAV`):**
  - Water drips, quiet wading splashes, zero BGM until ethereal shimmering chimes swell as the mirror activates (`03:08`–`03:18`). Mari speaks softly in breathless wonder (`何、ここ…… / これは……`). Umihebi identifies the chamber (`グレイス様の隠し部屋だ`) and reveals his own blindness (`魔法の鏡。目の見えない私には無用のものだが、お前には見えるはずだ。お前が今、見たいと願う世界が`).

### `E11-OBS-005` | `03:19`–`04:04` | Mirror Vision I — The Elder Crone & Young Rowan Defending Grace (`CAV`)
- **Visual (`CAV`):**
  - `03:19`–`03:41`: Transition from white light into the vast dark-violet underwater castle (`03:22`–`03:33`). On an upper colonnade balcony (`03:33`–`04:03`), a **hunched elder mermaid crone** in a dark shark-fanged hood marked with a pale crescent moon walks flanked by a bob-haired brown-haired attendant (`03:48`–`03:54`), a grey-haired courtier, and **Young Rowan** (long wavy red hair tied in a bun, unscarred youthful face, gentle teal eyes, blue-grey tunic with red chest flap).
  - `03:42`–`03:47`: Two inserts illustrating Grace's transgression: a barred glass-vaulted treasury chamber (`03:42`–`03:44`) and an orange-lit subterranean forbidden relic chamber hung with chains and giant skulls (`03:45`–`03:47`).
  - `03:50`–`04:03`: Young Rowan steps forward smiling mildly to defend Grace (`グレイスはあれで、とても思慮深いんです。彼女のような姫君も、この城には必要かと`), then turns calmly away with hands clasped behind his back as the crone snaps `ローワン、くだらぬことを！良からぬ考えは光を遠ざけるだけだ`.
- **Audio & Performance (`CAV`):**
  - Raspy, imperious elder voice (`どこだ！グレイスとリグモアはどこ行った！ / まったくあの双子は…… / 特にグレイス！`) contrasts sharply with **Young Rowan's warm, courteous, deferential tenor** (`です`/`かと` polite speech)—a stunning vocal departure from present-day Rowan's broken authoritarian bass.

### `E11-OBS-006` | `04:04`–`05:27` | Mirror Vision II — Sunken Galleon, Annunciation Triptych & "Crybaby Rowan" (`CAV`)
- **Visual (`CAV`):**
  - `04:04`–`04:10`: Camera descends a dark abyssal trench to a **sunken European wooden galleon** wedged among giant ocean-floor bones.
  - `04:11`–`04:19`: Inside the cabin, Grace and Rigmor inspect a waterlogged **three-panel Renaissance Annunciation triptych** (winged kneeling angel left, blue-cloaked Virgin Mary right, flanking saints on side panels). Grace points to Mary/legs (`二本の棒が股ぐらから生えているだろう？おそらくこれが人間だ`); Rigmor points to the angel's wings (`どうして背びれが二つもあるの？これじゃあ泳ぐなんてできないわ`).
  - `04:20`–`04:40`: Grace lounges back onto a sunken cabin bunk, hands interlaced behind her head (`04:20`–`04:36`), extolling human curiosity (`こうした探究心を我々人魚も持たねばならん！`), then sits up grinning excitedly (`実はな、その手立てが見つかった`).
  - `04:41`–`05:17`: **Young Rowan leans casually through the cabin window** (`興味深い話だ、グレイス`). Rigmor brightens warmly (`ローワン！`); Grace scowls, crosses her arms, and turns her face away (`ふん、お前か、泣き虫ローワン / お前はババアに告げ口をする`). Rigmor defends him (`ローワンはあなたの味方よ。この城を憂いているのはローワンも同じ`). Rowan speaks gravely over the fading palace (`日に日に光を失い、冷たく変わっていく我らの城は、このままでは存続しえないだろう`) before praising Grace warmly (`城の外に世界を見出すお前に感心しているんだ`).
  - `05:11`–`05:28`: Grace stills, murmuring quietly `気に入らん`, then her gaze dissolves into the shipwreck mast pointing up toward dazzling surface sunlight (`05:17`–`05:27`) over her inner monologue (`城のためなんかじゃない。私が……私自身が、地上に光を、夢を感じているんだ`). Star chime flash (`05:28`).
- **Audio & Performance (`CAV`):**
  - Tender melancholic piano theme swells under Rowan's concern and Grace's private declaration. Grace's pet name `泣き虫ローワン` ("crybaby Rowan") and irritable `ババア` establish deep childhood familiarity and chafing against courtly conformity—she explicitly rejects instrumentalizing her dream "for the castle."

### `E11-OBS-007` | `05:28`–`06:10` | Mirror Vision III — Death of the Red-Haired King & Funeral Mandate (`CAV`)
- **Visual (`CAV`):**
  - `05:29`–`05:35`: Silent beat of Rigmor gazing fondly after Rowan (`05:29`–`05:30`) -> panicked courtiers swimming down a palace hall (`05:31`–`05:32`) -> black -> shocked gasp **`王が……！`** (`05:33`–`05:35`).
  - `05:36`–`05:55`: Overhead close-up of the **deceased King's hands** clasped on his chest wearing the **oval dark-blue/gold royal ring**, ringed by red coral, starfish, shells, and pearls (`05:36`–`05:38`). Black-veiled twin princesses stand before a vast glowing radial sea-floor funeral basin (`05:39`–`05:46`) where the **large red-haired/red-bearded dead King** lies in state (`05:47`–`05:49`), then ascends slowly upward into dazzling blue-white ocean rays (`05:50`–`05:55`).
  - `05:56`–`06:09`: The elder crone charges the veiled twins (`急がねばならぬ。空白となった王位、長く失われたプリンセスの力……すべてはお前たちに託されている。本当の愛の光を、一刻も早く見出すのだ！`). Close-ups contrast Rigmor's solemn downcast silver eyes (`06:04`–`06:06`) against Grace's shadowed, hard-set yellow stare (`06:07`–`06:08`).
- **Audio & Performance (`CAV`):**
  - Low funereal organ/bass drone and muffled water rumble under the crone's urgent decree.

---

## 3. Principal Direct Observation Log — Part 2 (`06:00`–`12:10`, `E11_seg2`)

### `E11-OBS-008` | `06:09`–`08:14` | Mirror Vision IV — The Forbidden Transformation Phial & Twin Rupture (`CAV`)
- **Visual (`CAV`):**
  - `06:09`–`06:35`: Deep ocean trench with long-tentacled squids outside the sunken ship (`06:12`–`06:17`). Grace sits astride the galleon's bowsprit railing venting against the castle (`息苦しくてたまらない。ババアも、城の者どもも、私たちにばかり定めを押し付ける`); Rigmor stands further back on deck hesitantly (`グレイス、あの……`).
  - `06:32`–`06:58`: Grace unveils a **glowing cyan coral-latticed phial** (`我々人魚を人間へと変える薬だ。ようやく見つけたんだ、城の奥深く、その禁域で。命の形をも変える劇薬だが、これを使えば地上への夢を叶えられる`), beaming as she urges `行こう、共に！私たちの夢を叶えに！`.
  - `06:59`–`07:29`: **Rigmor lowers her eyes in agonized silence (`06:59`–`07:05`).** Grace's joy hardens into stunned hurt (`なぜだ？プリンセスの定めのためか？`). Close-up on **Rigmor's hand gripping the deck rail wearing a gold-set oval blue ring (`07:16`–`07:17`)** as Rigmor confesses softly: **`違う。私……私、愛してしまったの。あの人を。ローワンのことを。だから私は、この城と共に生き続ける`**.
  - `07:22`–`08:14`: Grace's face collapses in shock and betrayal (`嘘……だったのか？地上への夢を分かち合えたと思ったのは……私だけ、だったのか？`). Cutting off Rigmor's frantic plea (`違う、違うわグレイス！`), **Grace tilts her head back and swallows the glowing cyan elixir straight from the phial (`07:42`)**, hurling the darkened empty vessel behind her (`07:45`–`07:48`): `私は行く`. Rigmor forces a tear-filled, radiant smile (`グレイス、忘れないで。あなたの夢は、あなたの求める光は、美しい`, `07:53`–`08:02`). Grace pauses facing away (`そうだ。しかしもう……私だけの夢だ`, `08:03`–`08:10`) and swims off alone away from the dark castle (`08:11`–`08:14`).
- **Audio & Performance (`CAV`):**
  - Sparse, aching solo piano builds under Rigmor's confession and swells into mournful strings as Grace drinks the elixir (`07:42`) and swims away. Grace's line `私だけ、だったのか？` breaks with devastating quiet vulnerability—completely stripping away her earlier bravado.

### `E11-OBS-009` | `08:15`–`08:56` | Childhood Montage & Cross-Century Dissolve to Present-Day Rowan, Lisa & Lara (`CAV`)
- **Visual (`CAV`):**
  - `08:15`–`08:28`: Three poignant childhood flashes intercut with Grace swimming upward:
    1. Infant twins Grace & Rigmor asleep side by side in a double clamshell with pink pearls (`08:15`–`08:16`).
    2. Baby twins climbing onto the red-haired King's throne and beard amid flustered courtiers and the crone (`08:17`–`08:18`).
    3. Young Grace and Rigmor joyfully crowding and nuzzling a **tiny crying red-haired toddler Rowan (`08:21`–`08:24`)**.
  - `08:25`–`08:35`: Grace whispers `私は……どこへ行くんだ`. Cut to Young Rowan watching from a castle balcony (`08:29`–`08:34`), **dissolving directly into scarred, blind present-day Rowan seated in his conch throne (`08:35`–`08:40`)**.
  - `08:36`–`08:56`: In the glowing turquoise pool, **Lisa** kneels facing Rowan (`お父様、どうすればよかったの？地上での暮らしはララの心を汚してしまった。魔女がララに足を与えさえしなければ……`). Present-day Rowan replies gravely `ララは、定めを知らねばならん` (`08:51`–`08:55`) over a daylight cut to the Okishima bluff (`08:53`–`08:56`) where **Kōta** stands watch behind **Lara** gazing silently at the giant monolith above Lake Biwa.
- **Audio & Performance (`CAV`):**
  - Swelling melancholic strings bridge centuries cleanly across the Rowan match-dissolve (`08:34`–`08:36`), shifting seamlessly into quiet underwater cavern reverb for Lisa's anguished blame of "the Witch."

### `E11-OBS-010` | `08:57`–`10:03` | Mirror Vision V — Parallel Awakenings: Grace Meets the Nobleman vs. Rigmor & Rowan's True-Love Kiss (`CAV`)
- **Visual (`CAV`):**
  - `08:57`–`09:28`: Lush lakeside field of **white-and-yellow daffodils (`スイセン`)** (`08:57`–`09:04`). **Human-legged Grace** lies exhausted on the grass wearing her blue-accented tunic (`09:01`–`09:11`). A white swan glides across blue sky dropping a feather (`09:05`–`09:13`). A **grey-haired young human nobleman** walks through the daffodils leading a white horse (`09:14`–`09:17`), wearing green doublet, red cloak, and a **gold sunburst necklace set with a blue gem (`09:18`–`09:20`)**. Grace's slit-pupiled yellow eye widens -> **prismatic 8-pointed star flash (`09:22`)** -> sunlit wide tableau of nobleman, white horse, and kneeling Grace among daffodils (`美しい……`, `09:23`–`09:28`).
  - `09:29`–`10:03`: Hard cut to black (`09:29`–`09:33`): Rigmor breathes `ローワン、あなたを……愛してる` -> **prismatic star flash (`09:34`)** -> dead dark coral explodes into blazing crimson-gold life (`09:35`–`09:38`) -> second star flash (`09:39`) -> merfolk flood out of the castle spires celebrating (`光だ！ / プリンセスの光！`, `09:40`–`09:53`) as rainbow light radiates across the kingdom. **Rigmor and Rowan share a luminous mid-water kiss (`09:54`–`09:59`)** above golden coral (`リグモア様がローワン様と本当の愛を結ばれたのだ！新たなプリンセスの誕生だ！`), ending on Rigmor's serene silver gaze (`10:00`–`10:03`).
- **Audio & Performance (`CAV`):**
  - Birdsong, breeze, swan cry, and soft footsteps on grass ground Grace's surface awakening in luminous pastoral realism (`08:57`–`09:28`), contrasted with triumphant choral-orchestral swell and cheering crowds for Rigmor and Rowan's institutional light restoration (`09:34`–`10:03`).

### `E11-OBS-011` | `10:04`–`11:34` | Mirror Vision VI — Grace's Courtship, Six Clamshells & The Crone's Ontology of Light vs. Words (`CAV`)
- **Visual (`CAV`):**
  - `10:04`–`10:28`: European lakeside estate ringed by white daisies (`10:07`–`10:09`). The nobleman walks beside Grace (`可愛い人。咲き誇る花のようなお前に、大きな喜びを与えたい`); Grace gazes at him softly (`美しい人。私がここへ来たのは、眩しい光を追い求めたから`), golden reflection glimmering in her yellow eye -> **star flash (`10:22`)** -> white daisies -> Grace wearing a white floral hair-tie (`胸の中の奥深くにのみ感じる、愛の光を`, `10:23`–`10:28`).
  - `10:29`–`10:58`: Brightly restored underwater palace (`今や光は城の隅々まで満ちて輝き、新たな姫君たちの命も芽吹いた`). **Key count (`10:36`–`10:39`):** Inside a radiant orange-gold bubble ringed by red coral rest **SIX glowing princess clamshells**! On a balcony, **Rowan (now holding a silver trident)** and Rigmor gaze out over the glittering towers (`見ろ、この光景を / ええ、本当に美しい。この光がずっと満ち続けてほしいわ。すべての……人魚たちに`).
  - `10:59`–`11:34`: From an archway below, the brown-haired attendant murmurs `リグモア様は、グレイス様が出て行ったのは自分のせいだと……`. The elder crone replies darkly over Rigmor's shadowed side profile (`11:07`–`11:10`) and an extreme close-up of the **crone's own yellow vertical-slit eyes (`11:11`–`11:15`)**: **`我々は光によって生きるもの。そして人間は、言葉によって生きるものだ。人間たちは語り得ぬものを拒絶する。地上に上がった人魚に待つ定めは、ひとつ。`**
  - Simultaneously (`11:16`–`11:34`), a hauntingly ornate courtship montage plays: carved twin-tailed siren capital (`11:16`–`11:19`); candlelit room (`11:20`–`11:21`); riding the white horse together (`11:22`–`11:23`); sitting by swans and irises (`11:24`–`11:26`); embracing on a moonlit balcony (`11:27`–`11:30`); leaning in to kiss (`11:31`–`11:34`).
- **Audio & Performance (`CAV`):**
  - Warm pastoral strings for Grace's daisy walk gradually darken under the crone's chilling, matter-of-fact philosophical verdict (`光によって生きるもの` vs. `言葉によって生きるもの`), creating dramatic irony right over the lovers' balcony kiss.

### `E11-OBS-012` | `11:35`–`12:10` | Mirror Vision VII — The Balcony Kiss, Tail Reversion & Drawn Sword (`CAV`)
- **Visual (`CAV`):**
  - `11:35`–`11:42`: **Prismatic star flash (`11:35`)** -> sudden black -> tearing white fabric (`11:37`–`11:38`) as **blue scaled mermaid tail erupts through Grace's skirt!** Wide balcony shot under a full moon (`11:39`–`11:42`): the **nobleman recoils with a drawn steel sword aimed directly at Grace**.
  - `11:43`–`12:10`: Close-ups alternate between the nobleman's enraged, shadowed face (`その姿は何だ！お前は私を騙していたのか？そのおぞましい姿を隠して！ / 黙れ!! / 甘い言葉で我らを誑かすのが人魚という化け物だ！`) and Grace's terrified, pleading eyes (`だ、騙したりなど…… / 違う、違う！私はお前を心から……`). As he spits `人の心など持たぬくせに`, Grace's fist (bearing the dark-oval royal ring, `12:02`–`12:03`) trembles against her torn skirt, reflected in the sword tip (`12:04`). Tears streaming, Grace screams: **`違う！違う！私は人間だ!!` (`12:03`–`12:07`)** — met by his furious snarl **`ふざけるな！人の言葉を……` (`12:08`–`12:10`)**.
- **Audio & Performance (`CAV`):**
  - Sharp tearing sound + metallic blade unsheathing shatter the romantic swell into stark, menacing percussion and low tremolos. Grace's desperate shriek `私は人間だ!!` (`12:05`–`12:07`)—denying her own mermaid nature to hold onto love—marks the exact tragic hinge of her fall.

---

## 4. Principal Direct Observation Log — Part 3 (`12:00`–`18:10`, `E11_seg3`)

### `E11-OBS-013` | `12:08`–`12:55` | Mirror Vision VIII — The Tear-Forged Blade, The Nobleman's Death & Birth of the Eye-Dagger (`CAV`)
- **Visual (`CAV`):**
  - `12:08`–`12:14`: Shadowed nobleman snarls **`ふざけるな！人の言葉を使うな！醜い化け物め！`** as the sky behind the dark balcony arches shifts to **flat cobalt blue (`12:13`–`12:14`)**.
  - `12:15`–`12:22`: **Prismatic 8-pointed star flash on cobalt (`12:15`)** -> nobleman lunging behind his silver sword (`12:16`–`12:17`) -> **a single tear rolls off Grace's chin (`12:18`–`12:20`)** -> **the steel sword blade splits open lengthwise into glistening black serrated fanged jaws with a fleshy pink tongue snapping shut (`12:21`)!**
  - `12:22`–`12:31`: Instant cut underwater (`12:22`–`12:23`): **Rigmor gasps clutching her chest** (`グレイス……`). Cut back to the empty moonlit manor balcony (`12:24`–`12:27`), showing only **dark crimson blood spatter across the stone floor**; wide shot of the lit riverside manor (`12:28`–`12:31`) erupts with shouting men (`こっちだ！ / そっち行け！ / 人を集めろ！`).
  - `12:32`–`12:54`: Beneath an arched stone bridge (`12:32`–`12:54`), Grace kneels weeping hysterically while holding the **blood-streaked living eye-blade (`12:32`–`12:36`)**, its split toothed jaws clutching a glowing yellow orb of light (`私は……何を……何を……何を……何てことをしてしまったんだ!!`). At `12:51`–`12:54`, **the serrated jaws snap shut**, sealing the orb inside the ominous single-eyed dagger.
- **Audio & Performance (`CAV`):**
  - Deep low-frequency thump on the cobalt star flash (`12:15`) -> eerie wet tearing/metallic snap (`12:21`) as the sword transforms and bites -> soft delicate music-box motif over Rigmor's distant pang and the bloody balcony (`12:23`–`12:27`). Young Grace's hysterical sobbing escalation (`私は……何を……何てことをしてしまったんだ!!`, `12:40`–`12:50`) is shattering—the blade was NOT forged in premeditated hatred, but born involuntarily from her tear of devastated humiliation!

### `E11-OBS-014` | `12:55`–`13:37` | Mirror Vision IX — Witch Transformation, Armed Human Mob & Rigmor's Fatal Shield (`CAV`)
- **Visual (`CAV`):**
  - `12:55`–`13:09`: Kneeling in despair, Grace's chest erupts with a **red-edged white starburst (`12:56`–`12:57`)**; white and crimson energy ribbons whip around her (`12:58`–`13:04`), lengthening her fingers into **black claws (`13:01`–`13:02`)**, shrouding her body in black feathers, and turning her front locks **crimson-red (`13:03`–`13:06`)** as she hunches beneath the bridge as the dark Witch (`13:07`–`13:09`).
  - `13:10`–`13:26`: Lantern-bearing armed men with halberds and spears gather on the ridge (`おい、いたぞ！ / なんだ、この化け物は！ / 禍々しい…… / 殺せ！ / やっちまえ！`, `13:10`–`13:24`), lunging forward with thrusting blades (`13:20`–`13:24`) while monstrous Grace stays motionless in shock (`13:25`).
  - `13:26`–`13:37`: **Water droplets splash across Grace's stunned yellow eye (`13:26`–`13:28`)** -> **Rigmor's hand wearing the glowing magenta-lit oval ring (`13:29`–`13:30`)** -> **Rigmor leaps from the river wrapped in her speckled dark royal cloak (`13:31`–`13:36`), throwing herself bodily across monstrous Grace to block the human halberds—absorbing the lethal thrusts herself (`13:31`–`13:36`)** before pulling Grace under the water (`13:37`–`13:39`).
- **Audio & Performance (`CAV`):**
  - Swirling dissonant strings & mob roars (`13:10`–`13:25`) drop abruptly into luminous, poignant piano/string arpeggios the exact instant water splashes onto Grace's face and Rigmor intercepts the blades (`13:26`–`13:36`), turning violence into tragic grace.

### `E11-OBS-015` | `13:38`–`15:11` | Mirror Vision X — Rigmor's Dying Farewell at Dawn (`CAV`)
- **Visual (`CAV`):**
  - `13:40`–`14:02`: Suspended underwater, fatally wounded Rigmor holds monstrous Grace wrapped inside her speckled dark cloak (`リグモア……これは夢か？ / ううん、夢じゃない。あなたの心の声を聞いて、指輪の光を辿ったの`), red blood streaming into the dark water as Grace chokes out `私は……私は……`.
  - `14:03`–`15:10`: Cut to vast pre-dawn sky where white seabirds cross indigo-to-gold twilight (`14:03`–`14:15`) as Grace screams offscreen **`私は大馬鹿者だ!!` (`14:12`–`14:14`)**. On a lone ocean rock surrounded by glassy horizon water (`14:16`–`15:10`), Grace cradles bleeding Rigmor (`グレイス……私だって大馬鹿者よ。何も考えず、たった一人で飛び出してきてしまった`), weeping (`叶わぬ願いだったんだ。こんなところまで来たって、何の意味もなかったんだ!!`).
  - `14:35`–`15:10`: Rigmor softly denies her despair (`違う……私の目にはまだ、美しいあなたの、美しい夢が見える`), lifting her blood-scratched hand to touch Grace's tear-streaked cheek (`14:44`–`14:46`). Extreme close-ups alternate between **Rigmor's tear-brimmed silver eye reflecting pinpoint stars (`14:47`–`14:51`)** and **Grace's stunned golden eye (`14:52`–`14:57`)** as Rigmor delivers her dying credo: **`地上だって、海だって関係ない。愛のために生きることができさえすれば……きっと、どんな場所にだって、光はある`**. Rigmor's hand wearing the **dark-oval royal ring** falls limp atop Grace's blue-feathered cloak (`14:58`–`15:02`); over the wide silent sunrise silhouette (`15:03`–`15:10`), Rigmor breathes her unfinished last words **`私たちの……夢は……`** -> black (`15:11`).
- **Audio & Performance (`CAV`):**
  - **Zero BGM throughout the entire dawn shoal death scene (`14:03`–`15:10`)**—only gentle lapping waves, seabird cries, Grace's ragged sobbing, and Rigmor's faint, serene, fading breath. One of the purest emotional performances in the series.

### `E11-OBS-016` | `15:12`–`16:15` | Mirror Vision XI — Grace Returns Rigmor's Corpse, Rowan's Trauma & Present-Day Rowan's Decree (`CAV`)
- **Visual (`CAV`):**
  - `15:12`–`15:39`: Dark underwater palace (`15:12`–`15:15`). **Young Rowan** (red-and-white finned royal mantle, silver trident) stands before armed mermaid guards (`15:16`–`15:22`). Descending from above, **monstrous red-streaked Witch Grace carries dead Rigmor tenderly in her arms (`15:23`–`15:28`)**. Rowan's eyes widen in absolute devastation (`15:29`–`15:31`); lifeless Rigmor (`15:32`–`15:33`) reflects directly inside **Rowan's wide teal eye (`15:34`–`15:39`)**!
  - `15:40`–`16:15`: Match-cut straight to **present-day scarred King Rowan** seated in his conch throne (`15:40`–`15:44`), addressing **Lara** and **Lisa** across the turquoise pool (`15:45`–`16:15`): **`私は忘れない。あの光景を。魔女への、そして人間どもへの、絶えることのない憎悪を。私は掟を作った。二度と人間に近づいてはならないと、厳しく定め、魔女を追放した。地上への憧れこそが、魔女を、悲劇を生んだからだ。ゆえに、お前の心の囚われも、取り除かねばならん。それが人魚として生きる者の掟だ。`**
  - `16:08`–`16:15`: Rowan raises his **cracked, broken-pronged silver trident (`16:09`–`16:13`)** flaring coral-pink, barks **`ララ！` (`16:14`)**, and swings forcefully downward (`16:15`)!
- **Audio & Performance (`CAV`):**
  - Eerie high-pitched plucked ostinato ticks like a suspended clock (`15:13`–`15:39`) during the corpse return, shifting to heavy resonant bass strings as present-day Rowan codifies grief into totalitarian law (`15:40`–`16:15`). Crucially, Rowan saw Grace bring back Rigmor's corpse as a monster and forged his entire misanthropic doctrine from misreading/weaponizing that trauma!

### `E11-OBS-017` | `16:16`–`16:30` | Mirror Chamber Intercut — Mari Flinches, Umihebi Tests Her Resolve (`CAV`)
- **Visual (`CAV`):**
  - `16:16`–`16:30`: Hard cut back to the magenta-lit mirror chamber (`16:16`–`16:17`): **Mari gasps (`はっ……`)** with a drop of sweat sliding down her cheek. **Umihebi** rises through magenta ripples (`16:18`–`16:19`): **`目を逸らすな。その鏡は見る者の心を試す。見届けろ、最後まで……すべてを`**. Mari closes her eyes (`16:28`), hardens her brows (`16:29`–`16:30`), and faces the mirror squarely.
- **Audio & Performance (`CAV`):**
  - Metallic slash sound cuts cleanly into quiet chamber ripples and Umihebi's solemn resonant baritone.

### `E11-OBS-018` | `16:31`–`18:10` | Mirror Vision XII — Exiled Grace's Spying Mirrors, 1792 Lara's Dissolution & The Shattered Mirror (`CAV`)
- **Visual (`CAV`):**
  - `16:31`–`16:59`: Exiled **Witch Grace** stands in darkness ringed by glowing violet rectangular **spying mirrors (`16:33`–`16:48`)** relaying castle murmurs (`魔女さえいなければ！ / ローワン様に従うのだ！ / 娘たちを見よ、我が六人目の娘、ララの誕生だ！`). Then **1792 Lara's voice** echoes from a mirror (`分からない……人間って、本当に醜い生き物なの？`, `16:50`–`16:55`), revealing **1792 Lara glancing back in pink light (`16:56`–`16:59`)**.
  - `17:00`–`17:12`: Grace displays another **glowing cyan transformation phial (`17:01`–`17:03`)**; Umihebi asks `グレイス様、その薬は？`. Grace smirks darkly (`何、私は見たいだけだ。愚かな人魚の物語の結末を`, `17:04`–`17:11`) -> **star flash (`17:12`)**.
  - `17:13`–`17:38`: **1792 Tower Foam Dissolution (`17:13`–`17:23`)**: Sea foam spreads across stone tiles -> **Lara's hand wearing the dark-oval royal ring (`17:16`–`17:17`)** -> lone human prince atop the starry tower (`17:18`–`17:19`) -> **Lara's red-haired head dissolves completely into white foam (`17:20`–`17:22`)** leaving only her collar and gold buttons. Suddenly **Grace's pink spying mirror cracks and SHATTERS (`17:24`–`17:25`)**, shards suspending mid-air before Grace's shaken wide yellow eyes (`17:25`–`17:31`), whispering hoarsely **`なぜだ……` (`17:36`–`17:38`)**!
  - `17:39`–`18:10`: Amid floating shards (`17:39`–`17:52`), Grace commands Umihebi urgently: **`おい！地上へ赴き、あの泡を集めてこい。一滴残らずだ、すべてかき集めろ！`**. Over the **royal ring resting amid Lara's foam (`17:53`–`18:00`)** and Grace's reflected eyes (`18:01`–`18:07`), Grace wrestles with Lara's impossible refusal of vengeance: **`ララ……お前は自分の命を捨ててでも愛する者を守った。傷ついた心の代償を求める、あの刃を拒絶できた。なぜだ……`**.
- **Audio & Performance (`CAV`):**
  - Overlapping disembodied voices in the mirror chamber build to crisp glass-shattering chimes (`17:24`–`17:25`) followed by stark quiet and brooding cello/piano as Grace's cynical experiment backfires into profound moral self-interrogation.

---

## 5. Principal Direct Observation Log — Part 4 (`18:00`–`24:01`, `E11_seg4`)

### `E11-OBS-019` | `18:08`–`18:36` | Mirror Vision XIII — Abyssal Face-Off: Lara's Star-Lit Eye & Rigmor's Echo (`CAV`)
- **Visual (`CAV`):**
  - `18:08`–`18:17`: Bloodied eye-blade (`18:08`–`18:13`) -> dark mirror-water void where **1792 Lara** (left) and **Young Grace** (right, gripping the dagger) face each other silently across black water (`18:14`–`18:17`): **`愛する者を涙で殺めた私とお前の、何が違うというんだ!!`**
  - `18:18`–`18:36`: Grace trembles fighting back tears (`18:18`–`18:23`) -> **prismatic star chime (`18:24`)** -> **extreme close-up on Lara's blue eye containing an 8-pointed star cosmos and a rolling tear (`18:24`–`18:26`)** -> Grace freezes in awe (`18:27`–`18:30`) as **Rigmor's voice** echoes `愛のために生きることさえできれば……` over **Rigmor's tearful silver eye (`18:31`–`18:32`)** -> **star flash (`18:33`)** -> `グレイス……` (`18:34`–`18:36`).
- **Audio & Performance (`CAV`):**
  - Swelling strings peak on Grace's agonized question (`18:15`–`18:17`), dissolving cleanly on the star chime (`18:24`) into Rigmor's haunting gentle voice bridging niece and twin.

### `E11-OBS-020` | `18:37`–`19:22` | Mirror Vision XIV — The Clam Dome, Rowan's Drained Light & The "Gospel to Destroy Humanity" (`CAV`)
- **Visual (`CAV`):**
  - `18:37`–`18:54`: Dark exterior of Grace's purple bone-spire lair (`18:37`–`18:42`) -> inside the clam dome (`18:43`–`18:54`), Grace kneels before the open central clamshell filled with glowing swirling sea foam and the **royal ring resting at center (`18:46`–`18:50`)**: **`まだだ。終わらせはしない。まだ、物語の続きを見せてもらうぞ。何としても！`**
  - `18:54`–`19:22`: From an adjacent web-draped clamshell (`18:54`–`18:59`), **King Rowan** speaks rasply (`魔女……ララは本当に蘇るのだな？`). Grace confirms coldly (`19:00`–`19:06`): **`ああ。父であるお前の光を吸い尽くし、与えたからな`**. Close-up on gaunt, drained Rowan peering through pale webs (`19:07`–`19:09`) as his shell closes in darkness (`19:10`–`19:22`), muttering with chilling fanaticism: **`ララ……ララさえいれば……ララのプリンセスの光があれば……その力は人を滅ぼすための福音にさえ……`**!
- **Audio & Performance (`CAV`):**
  - Stark pizzicato/cello tension deepens into ominous sustained low chords as Rowan unveils his hidden genocidal design—reframing his E10 praise of Lara's "light" as a weapon ("a gospel to destroy humanity")!

### `E11-OBS-021` | `19:23`–`21:06` | Mirror Vision XV — Grace Sleeps the Merfolk, Discards Her Body into a Tiny Betta Fish & Leaps into Lake Biwa (`CAV`)
- **Visual (`CAV`):**
  - `19:23`–`19:59`: Heavy collapse thud (`19:23`–`19:24`) inside a purple-lit study lined with books and mounted skeletons (`19:25`–`19:31`). **Grace collapses face-down** while Umihebi protests (`力を使いすぎです！あんなに多くの人魚たちを眠らせるなんて！`). Clutching a glowing cyan potion phial (`19:33`–`19:36`) and slumping against the stone wall (`19:37`–`19:45`), Grace explains: **`ララはいずれ新たな試練に挑む。奴らを、ローワンを眠らせねば、その邪魔となる`**. When Umihebi warns `このままではあなた様が！`, Grace vows grimly over Lara's sealed clamshell (`19:46`–`19:59`): **`ならばこの体を捨てるだけだ。小さな器であれば、私の力も少しは持つ。待ち続けてやる、ララが蘇るその日まで！`**
  - `20:00`–`20:17`: **Fish Metamorphosis (`20:00`–`20:17`)**: Dark scales crack across Grace's cheek (`20:00`), surging black mass tears up through the bone corridors (`20:01`–`20:04`), and a **stream of black particles rockets into daylight sky (`20:05`–`20:07`), coalescing mid-air into a sleek black-orange-blue betta fish (`20:08`–`20:13`)** that plunges straight into **Lake Biwa (`20:14`–`20:17`)**!
  - `20:18`–`21:06`: Pan across modern Lake Biwa and Ōtsu skyline (`20:18`–`20:27`) as Fish-Grace swims underwater, intercut with Grace's dying shadowy hulk beside the **eye-blade lying in black water (`20:33`–`20:41`)** and **Lara standing above prismatic starlight on cobalt water (`20:42`–`20:49`)**. Grace's voiceover escalates from urgent yearning to raw existential anguish: **`早く……早く蘇れ、ララ。お前の物語がまだ見たいんだ。お前は私に残った最後の光……愛する者を殺め、光を失ってしまった私にも見える、ただ一つの光……お前なら、汚れなき心を持つお前なら、叶えられるはずだ、地上への夢を……でなければ……この地上に光がないとしたら……私はなぜ……なぜここまで来たんだ……!!`** (`20:18`–`21:05`) -> black (`21:06`).
- **Audio & Performance (`CAV`):**
  - Driving percussion/strings surge during the tunnel breakout and soaring fish leap (`20:01`–`20:17`), softening to aching orchestral swells as Grace's voice cracks with vulnerable desperation on `私はなぜ……なぜここまで来たんだ` (`20:54`–`21:05`).

### `E11-OBS-022` | `21:07`–`21:54` | Mirror Vision XVI — Autumn Sunset Rescue: Child Mari Saves Dying Fish-Grace (`こんちゃん`) (`CAV`)
- **Visual (`CAV`):**
  - `21:07`–`21:16`: Flash to Mari's wide startled eyes in the mirror chamber (`21:07`) -> pink dissolve (`21:08`) -> **golden autumn pampas grass (`ススキ`) at sunset (`21:09`–`21:11`)**. On a concrete path beside a harvested paddy, the **black-orange-blue betta fish lies gasping near death (`21:12`–`21:16`)**.
  - `21:17`–`21:37`: **Child Mari** (elementary-school age, short ponytail, **orange zip hoodie, teal shoulder bag, red boxing gloves tied to backpack, silver cross pendant on her chest**, holding two wooden twigs) stops beside the fish (`動いた……あ、生きてた……また目閉じた……あかん、あかん！`). Fish-Grace snaps weakly (`うるさい……最後くらい静かにさせろ……`); Child Mari gasps (`喋った……！`) and cups the fish gently in her hands (`21:33`–`21:38`).
  - `21:38`–`21:54`: As Fish-Grace barks `おい、やめろ！どういうつもりだ！このガキ、さっさと離せ！`, **Child Mari smiles softly in warm sunset light**: **`口悪い奴。大丈夫……まだ死なんでいいで`** (`21:44`–`21:53`), intercutting Grace's stunned shadowy eye (`21:47`–`21:49`) and lingering on a **close-up of the silver cross pendant against Child Mari's orange hoodie (`21:50`–`21:54`)** as **`Hearts Glow`** begins (`21:54`).
- **Audio & Performance (`CAV`):**
  - Quiet autumn dusk ambience, crisp Kansai child cadence (`あかん、あかん！ / 喋った……！ / 口悪い奴。大丈夫……まだ死なんでいいで`), and **no BGM** until Hana Hope's warm vocal enters seamlessly on the cross close-up (`21:54`).

### `E11-OBS-023` | `21:54`–`23:44` | Special Story-Integrated ED (`Hearts Glow` + Mari & Kon-chan Growing Up + Mirror Shattering + Grace's Benediction) (`CAV`)
- **Visual (`CAV`):**
  - `21:54`–`22:45`: **Non-standard story-integrated ED** over **`Hearts Glow`** (`21:54`–`23:25`) showing years of Mari & Fish-Grace ("Kon-chan") living together:
    - `22:00`–`22:05`: Sunset Ōtsu house (`脚本：青瀬宥介 / 絵コンテ・演出：佐藤陽将 / 作画監督・ゲストキャラクターデザイン：中村真由美`).
    - `22:06`–`22:13`: Kon-chan in the rectangular tank; Child Mari peering intently while Makoto smiles from the doorway.
    - `22:14`–`22:19`: Child Mari eating **taiyaki** on the balcony beside Kon-chan's small goldfish bowl.
    - `22:20`–`22:25`: Child Mari in a `TANUTANU` t-shirt proudly displaying her **1st-place boxing glove trophy (`1位`)** to Kon-chan.
    - `22:26`–`22:31`: Older Mari reading a magazine (`JAH`) behind the tank -> high-school Mari in sailor uniform pausing by the tank before school.
    - `22:32`–`22:45`: Rapid callbacks to **E01–E06 with Lara** witnessed by Kon-chan—Mari & Lara under the giant moon, Mari's bedroom, bread, whale toy in tank, balcony twilight, Kon-chan resting quietly on the blue rock (`22:41`–`22:42`), and **Lara & Mari smiling under the stars (`22:43`–`22:45`)**.
  - `22:46`–`23:44`: White dissolve to **Grace's profile in purple mist wearing the white daisy hair clip (`22:47`–`22:50`)**. The magic mirror **cracks across Grace's face (`22:51`–`22:53`)**, revealing **tears streaming down Mari's devastated eyes (`22:54`–`22:57`)** inside the fragments. Grace whispers over a brief flashback to **Young Grace & Rigmor on the bone graveyard (`22:58`–`23:00`)**: **`見える……光が……私にもまだ、美しい光が……まだ……光は……夢は……きっとまだ……ここに……`**. Mari clings weeping to the gilded mirror frame (`23:01`–`23:28`) as shards scatter around her loafers (`23:08`–`23:18`).
  - `23:25`–`23:44`: Music ends cleanly (`23:25`). In hushed silence, Grace speaks both names: **`ララ……マリ……`**. Mari gasps (`23:31`–`23:32`). Grace turns slightly in violet mist (`23:33`–`23:36`, white floral clip visible at her nape) as a single glowing mirror shard on the ground voices her final benediction: **`掟ではなく、愛のために生きろ` (`23:37`–`23:41`)** — and the shard **cracks in two and goes dark (`23:42`–`23:44`)**.
- **Audio & Performance (`CAV`):**
  - Seamless fusion of `Hearts Glow`, glass-cracking foley, Mari's choked sobs (`23:19`–`23:32`), and Grace's serene, unburdened final words (`掟ではなく、愛のために生きろ`) echoing Rigmor's dying credo.

### `E11-OBS-024` | `23:45`–`24:01` | Post-Credit Cliffhanger — Rowan's Horizontal Beam Strips Lara's Human Legs into a Mermaid Tail (`CAV`)
- **Visual (`CAV`):**
  - `23:45`–`24:01`: Blinding flash and shattering crack (`23:45`). Horizontal crimson-pink energy beams slice across Lara's white skirt, **stripping away her human legs and forcing her pink-scaled mermaid tail back (`23:46`–`23:48`, `23:52`–`23:56`)**!
  - `23:49`–`23:51`: **King Rowan remains seated inside his shattering purple conch throne**, right arm extended horizontally from executing the sweeping trident/spear beam as **Lisa** watches from foreground-left.
  - `23:52`–`24:00`: Slow upward tilt from Lara's newly revealed pink scaly tail across her suspended pale torso to **Lara's shocked wide-eyed face (`23:52`–`23:57`)**, snapping hard to solid cobalt blue with white **`つづく`** (`23:58`–`24:00`).
- **Audio & Performance (`CAV`):**
  - Sudden violent impact crack (`23:45`) shattering the post-benediction silence, followed by a sharp reverberant high metallic ring/whine (`23:46`–`23:57`) cutting abruptly to dead silence on `つづく` (`23:58`).

---

## 6. Principal Blind Diagnostic Verifications (`1080p` Stills, High-FPS Strips & Lossless PCM WAVs)

All diagnostic artifacts below reside in `01_Working_Media\E11\diag\` and were directly inspected by Principal under strict blindness (`blind_order_achieved: true`, zero Specialist / Critical Review / canonical E11 corpus exposure). Video stills and strips were decoded via RTX 3080 Ti NVDEC (`-hwaccel cuda`); WAV clips were decoded losslessly from `ep11.complete-audio.flac` (44.1 kHz, 16-bit PCM stereo).

### 6.1 Explicit Principal Self-Corrections Against Initial 1.0 fps Continuous AV Log
1. **`12:21` Eye-Dagger Birth (`E11_ref_08_sword_jaws_12m21s.jpg`, `E11_strip_sword_jaws_12m20s_12m23s.jpg`):** Corrects the initial 1 fps impression that the blade snapped shut at `12:21`. Against flat cobalt blue, a clear tear gathers on Grace's chin and falls (accompanied by a tiny satellite droplet). At `12:21`, the silver sword blade **splits vertically wide open** from the tip into serrated black metallic jaws lined with fine needle teeth, exposing a cracked pale-flesh tongue bridged by glistening clear saliva/mucus strands (with a tear clinging to the right jaw tip). It hard-cuts to Rigmor squeezing her eyes shut -> snapping open to wide sparkling silver-white irises with pink-red inner rim highlights -> Rigmor clutching her chest in a palace hall flanked by trident-bearing guards. The metallic/bone jaw-snapping occurs later (`12:51`–`12:54`, verified in `E11_wav3`).
2. **Present-Day Rowan's Eyes (`E11_ref_11_cracked_trident_16m11s.jpg`):** Corrects `E11-OBS-009` ("blind"): present-day scarred King Rowan is **not blind** — he has visible dark-pupilled purple/grey eyes staring straight ahead beneath a heavy shadowed brow (scar on right cheek, grim furrowed mouth), flanking a glowing pink **two-pronged/broken-pronged** weapon.
3. **Child Mari's Prop (`E11_ref_14_child_mari_21m29s.jpg`):** Corrects `E11-OBS-022` ("holding two wooden twigs"): Child Mari holds **one single thin wooden twig** in her right hand (wearing an orange zip hoodie over a white turtleneck, teal backpack strap, red boxing gloves visible behind her left shoulder, and a **silver cross pendant on a black cord** resting on her chest, standing beside a chain-link fence and corrugated shed at sunset).
4. **Post-Credit Cliffhanger Outfit & Beam (`E11_ref_18_rowan_beam_23m50s.jpg`, `E11_ref_19_lara_tail_23m56s.jpg`, `E11_strip_cliffhanger_23m44s_23m58s.jpg`):** Corrects `E11-OBS-024` ("white skirt"): Lara is already wearing her **white-and-crimson W-chevron mermaid royal tunic with puffed white sleeves** and purple-and-crimson braided hair with a blue star-flower clip. Seated inside his shattering purple conch throne, Rowan extends his right arm horizontally holding a glowing crimson rod/spear emitting horizontal salmon-pink slash beams while Lisa's dark-purple braided ponytail (with matching blue star-flower clip) whips across foreground-left. Pink-red coral scales erupt directly below Lara's crimson W-chevron tunic into a curving mermaid tail as copyright credits (`製作 「さよならララ」製作委員会` / `©キネマシトラス／「さよならララ」製作委員会`) overlay (`23:52`–`23:55`), tilting up to Lara's wide-eyed, open-mouthed shock.

### 6.2 Native-1080p Visual Stills Verification (`E11_ref_01`–`E11_ref_19`)
- **`E11_ref_01_twins_00m22s.jpg` (`00:22`):** Young Grace and Rigmor sit atop a giant fanged leviathan/plesiosaur skull ringed by whale-like ribs.
- **`E11_ref_02_mari_umihebi_01m02s.jpg` (`01:02`):** Umihebi displays two pale fangs on its white skull snout and **hollow dark eye sockets** (visually foreshadowing its blindness prior to `03:07`); Mari inside the bubble shows calm, wide-eyed wonder.
- **`E11_ref_03_young_rowan_03m55s.jpg` (`03:55`):** Young Rowan wears a crimson-accented white-and-black tunic with gold cuffs; the bob-haired brown-haired attendant (left) has pale yellow eyes and an orange/teal collar; the hunched elder crone (`老婆`, right) wears a dark hood marked with a pale crescent moon.
- **`E11_ref_04_triptych_04m12s.jpg` (`04:12`):** Algae-draped 3-panel Renaissance Annunciation triptych (left: barefoot saint in salmon robe holding a staff; center: kneeling winged Gabriel in rose robe addressing seated blue-cloaked Virgin Mary with open book; right: cloaked bearded saint holding a small cross and palm/branch); Grace's index finger points at the lower edge of Mary's blue cloak.
- **`E11_ref_05_king_funeral_05m45s.jpg` (`05:45`):** Overhead glowing radial jellyfish-like funeral basin; the two veiled twins stand side-by-side at center with one solitary kneeling/hooded figure directly behind them, surrounded by dark-robed courtiers outside curved bone arches.
- **`E11_ref_06_rigmor_ring_07m16s.jpg` (`07:16`):** Rigmor's ring sits on her **right hand's ring finger (fourth finger)** — a gold twisted-rope bezel framing a glossy deep-blue oval cabochon stone.
- **`E11_ref_07_six_clams_10m36s.jpg` (`10:36`):** Confirmed **exactly 6 glowing clamshells** inside the golden nursery bubble ringed by dark-red coral.
- **`E11_ref_08_sword_jaws_12m21s.jpg` (`12:21`) & `E11_strip_sword_jaws_12m20s_12m23s.jpg` (`12:20`–`12:23`):** Verified vertical blade-splitting metamorphosis into toothed metallic jaws with cracked pale tongue and saliva strands (Self-Correction #1 above).
- **`E11_ref_09_rigmor_shield_13m34s.jpg` (`13:34`):** Rigmor's **right hand** (glowing magenta-lit oval ring on ring finger) grips monstrous Grace's left shoulder/collar; a spearpoint enters from left, a curved halberd swings behind Rigmor's head at upper-right, and a **steel spear tip visibly pierces through Rigmor's lower back / orange-spotted dark-purple cloak** (lower-right foreground).
- **`E11_ref_10_rowan_eye_15m35s.jpg` (`15:35`):** Inside Young Rowan's wide teal iris, **both** monstrous red-streaked Witch Grace (centered frontally in blue-chevron armor) **and** lifeless blue-haired Rigmor cradled at the lower-left edge of his pupil are visibly reflected.
- **`E11_ref_11_cracked_trident_16m11s.jpg` (`16:11`):** Verified present-day Rowan's sighted eyes and broken/two-pronged glowing pink weapon (Self-Correction #2 above).
- **`E11_ref_12_lara_star_eye_18m24s.jpg` (`18:24`):** Crisp 8-pointed white prismatic star with RGB chromatic fringe tips on pure black (`18:24.0`, preceding Lara's cosmos eye).
- **`E11_ref_13_fish_leap_20m09s.jpg` (`20:09`):** Mid-air betta fish metamorphosis: black body, red-orange ventral/caudal fins, royal-blue dorsal rim, **three red-orange oval spots along the nape**, trailing dark ink/scale particles.
- **`E11_ref_14_child_mari_21m29s.jpg` (`21:29`):** Verified single thin twig, silver cross pendant on black cord, orange zip hoodie, red boxing gloves, chain-link fence and shed (Self-Correction #3 above).
- **`E11_ref_15_ed_staff_22m02s.jpg` (`22:02`), `E11_ref_16_ed_cast_22m07s.jpg` (`22:07`), `E11_ref_17_ed_coop_23m12s.jpg` (`23:12`) — Exact Staff, Cast & Credits Lock:**
  - **Staff (`22:02`, tiny tanuki figurine visible on Mari's balcony):** `脚本 青瀬宥介` / `絵コンテ・演出 佐藤陽将` / `作画監督・ゲストキャラクターデザイン 中村真由美`.
  - **Cast (`22:07`, over Kon-chan's tank beside bookshelf containing `英和辞典`):** `ララ` 菱川花菜, `茉里` 川石奈奈, `グレイス` 深見梨加, `リサ` 津田美波, `ローワン` てらそままさき, `ルナ` 井上ほの花, `ラウラ` 庄司宇芽香, **`グレイス(若い頃)` 小倉 唯**, **`ローワン(若い頃)` 土屋神葉**, **`リグモア` 石原夏織**, **`老婆` 斉藤貴美子**, **`ウミヘビ` 勝 杏里**, **`騎士` 山元聖也** (credited role is **`騎士` [Knight]**, overriding any informal "nobleman" gloss), `人魚たち` 田中啓太郎 / 岡本美歌 / 結川あさき / 虎島貴明 / 末安廣平.
  - **Production Cooperation (`23:12`, mirror shards scattered around Mari's brown loafers):** `滋賀ロケーションオフィス`, `株式会社チェリオジャパン`, `株式会社クラブハリエ`.
- **`E11_ref_18_rowan_beam_23m50s.jpg` (`23:50`), `E11_ref_19_lara_tail_23m56s.jpg` (`23:56`), `E11_strip_cliffhanger_23m44s_23m58s.jpg` (`23:44`–`23:58`):** Verified royal W-chevron tunic, Rowan's horizontal rod/beam, Lisa's braid whip, scale eruption, copyright overlay, and Lara's wide-eyed shock (Self-Correction #4 above).

### 6.3 Direct Lossless PCM Audio Verifications (`E11_wav1`–`E11_wav7`)
- **`E11_wav1_mirror_intro.wav` (`02:40`–`03:23`):** Cavern water drips and wading splashes frame Umihebi's solemn echoing baritone and Mari's soft waking groans / breathy wonder (`何、ここ… / はっ…これは…`); shimmering crystalline choir/pad swells on `魔法の鏡`, shattered by the elder crone's piercing bark `どこ—!` at clip end.
- **`E11_wav2_twin_rupture.wav` (`07:03`–`08:13`):** Lonely solo piano underscores Young Grace's stunned `なぜだ…`; Rigmor's breath-broken confession (`愛してしまったの…ローワンのことを`) draws an audible sharp gasp (`はっ…`) from Grace, collapsing into Grace's shattered whisper (`嘘…だったのか？…私だけ…だったのか？`). Rigmor's plea is cut off by an audible gulp/swallow + Rigmor's shocked gasp + glassy thud of the discarded phial; Grace answers with flat, stony finality (`私は行く`), mournful strings enter beneath Rigmor's tearful blessing, and Grace seals the rupture with cold hardness (`私だけの夢だ`).
- **`E11_wav3_balcony_blade.wav` (`11:55`–`12:55`):** Tense orchestral strings and percussion back the Knight's (`騎士`, 山元聖也) contemptuous roar (`人魚という化け物だ！ / 人の言葉を使うな！醜い化け物め！`) against Grace's sobbing shriek (`違う！違う！私は人間だ!!`). Total orchestral cutoff occurs around `~12:14`, replaced by a sub-bass thump + rising whoosh (`12:15`–`12:20`) -> visceral wet crunch/bite tear (`~12:21`) -> Rigmor's sharp gasp (`はっ！`) -> eerie delicate music-box motif under Rigmor's `グレイス…` -> distant shouting mob -> Grace's hyperventilating hysterical sobs escalating into `何てことをしてしまったんだ!!` -> rapid metallic/bone clattering snap (`~12:51`–`12:54`).
- **`E11_wav4_rigmor_death.wav` (`14:22`–`15:28`):** **Zero BGM — strictly diegetic rhythmic ocean surf/waves throughout.** Young Grace's wracking sobs and broken gasps peak in a raw agonizing scream (`私は……私は大馬鹿者だ！`). Rigmor (Kaori Ishihara) replies in a fragile, breath-starved, tender dying whisper (`グレイス……私だって大馬鹿者よ。何も考えず、たった一人で……飛び出してきてしまった`), pausing between every clause for shallow ragged breaths. Grace sobs through `叶わぬ願いだったんだ。こんなところまで来たって、何の意味もなかったんだ！`. Rigmor gently negates (`違う……私の目にはまだ、美しいあなたの、美しい夢が見える`), her voice thinning into airy serenity over cresting surf (`地上だって、海だって、関係ない。愛のために生きることができさえすれば、きっと……どんな場所にだって、光はある……私たちの、夢は……`), trailing off cleanly into ocean surf without a melodramatic death rattle — her final breath dissolves directly into the tide.
- **`E11_wav5_rowan_fukuin.wav` (`18:52`–`19:24`):** Opens on the tail of Grace's `としてでも` over tense staccato/pizzicato strings and brooding low cello. Present-day Rowan (Masaki Terasoma) murmurs in a dry, hollowed, breath-parched rasp (`魔女……ララは本当に蘇るのだな？`). Grace (Rika Fukami) answers with cool, slightly reverberant detachment (`ああ。父であるお前の光を吸い尽くし、与えたからな`) accompanied by a sinister low whooshing pulse/crystal chime. Rowan's voice shifts from hushed obsession (`ララ……ララさえいれば……ララの、プリンセスの光があれば……`) into an eerie, reverent, almost choked whisper over a sustained ominous orchestral drone (`その力は人を滅ぼすための福音にさえ……`), **abruptly severed by a heavy solid thud/crash** (Grace collapsing in the study at `19:23`).
- **`E11_wav6_child_mari.wav` (`21:14`–`21:58`):** Opens with **zero BGM** — quiet autumn dusk ambience, faint wind/reeds, and tiny dry twig taps/rustling grass as Child Mari (Nana Kawaishi in a noticeably higher, lighter, slightly rougher/innocent childhood Kansai register) mutters matter-of-factly: `動いた……あ、生きてた……また目閉じた……あかん、あかん！`. Fish-Grace (Rika Fukami, hoarse and drained) snaps weakly (`うるさい……最後くらい静かにさせろ……`). Child Mari lets out a tiny sharp gasp (`あ……喋った……！`), followed by soft shuffling/cupping foley and Fish-Grace's startled grunt (`んっ…おい、やめろ！どういうつもりだ！このガキ、さっさと離せ！`) layered with Child Mari's quiet determined exertion (`はぁ…`). Child Mari answers gently, warmly, and without a trace of fear in soft Kansai cadence: `口悪い奴。大丈夫……まだ、死なんでいいで`. Immediately upon the final syllable (`で`), Hana Hope's warm vocal (`私は私のままで…`) enters seamlessly (`~21:54`) with zero jarring cut.
- **`E11_wav7_benediction_cliff.wav` (`22:47`–`23:58`):** Opens mid-chorus of `Hearts Glow` as sharp crystalline glass cracks (`~22:49`–`22:55`, `~23:03`–`23:06`) interleave with Grace's soft, reverent, awe-struck whispers (Rika Fukami dropping all witch harshness into warm luminous relief: `見える……光が……私にもまだ、美しい光が……まだ……光は……夢は……きっとまだ……ここに……`), underscored by Mari's quiet trembling sniffles and choked gasps (`23:18`–`23:25`). At `~23:25`, `Hearts Glow` resolves cleanly to a bare cavern hush with Mari's soft tearful breaths (`23:26`–`23:29`). Grace speaks gently in the resonant silence: `ララ……` (pause) `マリ……` — eliciting a sharp caught gasp from Mari (`はっ…`). After a solemn ~3-second cavern silence (`23:33`–`23:36`), Grace delivers her final benediction with calm, unburdened elder authority and subtle cavernous echo (`掟ではなく、愛のために生きろ`, `23:37`–`23:41`), immediately followed by a crisp delicate tinkling/shattering of the final mirror shard (`23:41`–`23:44`). At `~23:44.5`, a **violent explosive crack/metallic clash** obliterates the hush, launching a fierce sustained dissonant **metallic screech/ringing whine** (tinnitus-like reverberant energy/weapon resonance, zero dialogue, zero BGM) that persists continuously for ~12 seconds until snapping to **abrupt dead silence** at `~23:57` (`つづく`).

---

## 7. Pre-Reconciliation Observation Freeze Seal

- **Freeze Timestamp:** Sealed immediately following Principal inspection of Parts 1–4 (`E11_seg1`–`E11_seg4`, `00:00`–`24:01`), all 19 native-1080p diagnostic stills (`E11_ref_01`–`E11_ref_19`), both high-fps diagnostic strips, and all 7 lossless PCM WAV clips (`E11_wav1`–`E11_wav7`).
- **Coverage Status:** `100.0%` continuous AV coverage (`00:00`–`24:01`), zero skipped scenes, including cold open, title card, all 16 mirror visions, special story-integrated ED (`Hearts Glow`), final benediction, and post-credit cliffhanger.
- **Blind-Order Attestation:** `blind_order_achieved: true` — Principal inspection and freeze completed with zero exposure to `SYL_AV_E11_SPEC_A_CHARACTER.md`, `SYL_AV_E11_SPEC_B_LANGUAGE.md`, `SYL_AV_E11_SPEC_C_FORM.md`, `SYL_AV_E11_CRITICAL_REVIEW.md`, or canonical E11 corpus files (`SYL_EP11_DEEP_READING.md` and E11 debt entries).
- **Next Authorized Action:** Launch blind E11 Independent Critical Reviewer (`av-critical-reviewer`), unseal Specialist A/B/C drafts for Principal synthesis, and extract E11 canonical corpus / debt baseline strictly post-freeze.
