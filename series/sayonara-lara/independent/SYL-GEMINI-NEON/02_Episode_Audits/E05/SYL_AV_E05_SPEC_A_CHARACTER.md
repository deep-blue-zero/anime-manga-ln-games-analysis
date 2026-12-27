---
artifact_id: SYL_AV_E05_SPEC_A_CHARACTER
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — Episode 05 Audiovisual Audit (Specialist A: Characterization & Interpersonal Behavior)

- **Episode:** `第5話 ケーキのためなら死ねます！` (*Sayonara Lara* / `さよならララ` E05)
- **Role:** Independent Blind Specialist A — Characterization & Interpersonal Behavior (`av-specialist-character`)
- **Blind Isolation Status:** `blind_order_achieved: true` (inspected ONLY E05 primary continuous AV segments, E05 untouched ABEMA JP CC SRT, and E05 native `1080p` bundle stills/CSVs; zero prior/later episodes or sibling drafts consulted)
- **Output Path:** `[external-av-audit-workspace]\02_Episode_Audits\E05\SYL_AV_E05_SPEC_A_CHARACTER.md`

---

## 1. Audiovisual Inspection Receipt & Methodological Bounds

### 1.1 Primary Media Directly Inspected
1. **Continuous AV Segments (all 4 watched/listened end-to-end via `read_file`):**
   - `E05_seg1_00m00s_06m10s.mp4` (`00:00`–`06:10`; 1.0 fps video + stereo JP audio)
   - `E05_seg2_06m00s_12m10s.mp4` (`06:00`–`12:10`; 1.0 fps video + stereo JP audio)
   - `E05_seg3_12m00s_18m10s.mp4` (`12:00`–`18:10`; 1.0 fps video + stereo JP audio)
   - `E05_seg4_18m00s_24m01s.mp4` (`18:00`–`24:01`; 1.0 fps video + stereo JP audio)
   - **Perceptual sampling limits recorded:** Video streams in the working MP4 segments are sampled at `1.0 fps`, which can miss sub-second blinks, rapid lip-sync transitions, and fine text/stitching details. All critical expressions, somatic markers, props, diegetic JP signage, and ED cast credits were therefore cross-verified on native `1080p` `.jpg` stills from `SL_ep05_screenshots/`. Stereo Japanese dialogue, breath cues, overlaps, and ambient audio were directly audited from the MP4 tracks.
2. **Primary Japanese Text Witness:**
   - `さよならララ.S01E05.ケーキのためなら死ねます！.WEBRip.ABEMA.ja[cc].srt` (lines 1–1356; 338 cues; runs `~0.12s` behind the working MP4/bundle video clock, e.g., cue 1 at `00:01:37.931` vs `00:01:37.810` in `dialogue_index.csv`). All episode clock citations below use calibrated `MM:SS` video clock time.
3. **Bundle Metadata & Native `1080p` Stills Directly Inspected (35 native `1080p` frames verified via `read_file`):**
   - CSVs read/audited: `scene_index.csv`, `dialogue_index.csv` (all 338 rows), `manifest.csv` (808 frames).
   - Native `1080p` stills inspected: `000117` (`01:50`), `000118` (`01:51`), `000160` (`02:36`), `000163` (`02:40`), `000182` (`02:57`), `000237` (`03:46`), `000283` (`04:34`), `000331` (`05:38`), `000361` (`06:03`), `000525` (`09:02`), `000536` (`09:10`), `000551` (`09:22`), `000589` (`09:50`), `000636` (`10:28`), `000646` (`10:42`), `000658` (`11:04`), `000660` (`11:12`), `000665` (`11:28`), `000793` (`14:04`), `000806` (`14:24`), `000811` (`14:36`), `000871` (`15:47`), `000909` (`16:22`), `000928` (`16:38`), `000945` (`16:51`), `000964` (`17:10`), `000967` (`17:12`), `001000` (`18:07`), `001010` (`18:22`), `001014` (`18:29`), `001043` (`18:54`), `001044` (`18:56`), `001048` (`18:58`), `001094` (`20:11`), `001145` (`20:54`), `001148` (`20:57`), `001173` (`21:18`), `001185` (`21:27`), `001202` (`21:42`), `001307` (`23:17`), `001308` (`23:18`), `001319` (`23:32`), `001321` (`23:34`), `001338` (`23:53`).
   - No new `ffmpeg` extractions were required because the native `1080p` bundle stills already covered every target somatic marker, prop, credit card, and expression beat cleanly.

### 1.2 E05 Primary JP Name & Cast Credit Verification (`001202_auto-visual-interval_00-21-42.000.jpg`)
Verified directly from native `1080p` E05 ED cast credit frame (`21:42`, `001202`), spoken E05 JP audio, and on-screen JP props (no voice-actor identification by ear):

| Role (E05 ED JP) | Printed ED Cast Credit | Spoken in E05 JP Audio? | On-Screen E05 JP Text Witness | `dialogue_index.csv` Label Audit |
| :--- | :--- | :--- | :--- | :--- |
| `ララ` | `菱川花菜` | Yes (`ララ`, `ララちゃん`, `ララさん`) | Resume `大津ララ` (`02:36`, `000160`), locker `ララ` (`06:03`, `000361`), badge `大津ララ` (`15:47`, `000871`), timecard `ララ` (`10:42`, `000646`) | `LARA` (verified) |
| `茉里` | `川石奈奈` | Yes (`まり`, `大津 茉里` cue 32) | Locker `大津茉里` (`06:03`, `000361`) | `MARI` (verified) |
| `グレイス` | `深見梨加` | **No** (never named aloud) | ED credit only (`21:42`, `001202`) | `GON (GRACE)` — **`GON` is `[EN-META ONLY — NOT IN E05 JP WITNESSES]`** |
| `リサ` | `津田美波` | Yes (`リサ` cue 294 at `18:53`; earlier `お姉ちゃん` cue 175 at `11:05`) | ED credit (`21:42`, `001202`) | `LISA` (verified; note cue 175 EN text leaks `Lisa` where JP says `お姉ちゃん`) |
| `コータ` | `山本和臣` | Yes (`コータ` cues 319, 328 at `20:23`, `21:26`) | ED credit (`21:42`, `001202`) | `KOTA` (verified) |
| `祥弥` | `大野智敬` | **No** (unvoiced name in E05) | ED credit only (`21:42`, `001202`) | `YOSHIYA` (ED-verified; unvoiced in dialogue) |
| `誠` | `真殿光昭` | Yes (`誠さん` cue 46 at `03:35`) | ED credit (`21:42`, `001202`) | `MAKOTO` (verified) |
| `江万` | `住友七絵` | Yes (`江万さん` cues 183, 220; `おばあちゃん` cue 234) | ED credit (`21:42`, `001202`) | `EMA` (verified) |
| `瀬田` | `福田賢二` | **No** (always called `店長` in E05) | ED credit only (`21:42`, `001202`) | `SETA` (ED-verified; addressed only as `店長` in dialogue) |
| `篠原` | `小林 都` | Yes (`しのはらさん` cue 267 at `17:25`) | Timecard rack `篠原` (`09:02`, `000525`), ED credit | `SHINOHARA` (verified) |
| `石山` | `海渡 翼` | Yes (`石山` cue 251 at `16:27`) | Timecard rack `石山` (`09:02`, `000525`), ED credit | `ISHIYAMA` (verified) |
| `市辺` | `岡本美歌` | **No** | Locker `市辺響子` (`06:03`, `000361`), timecard rack `市辺` (`09:02`, `000525`), ED credit | `ICHIBE` (prop + ED verified; full name `市辺響子` on locker) |
| `武佐` | `長谷川 禄` | **No** | Timecard rack `武佐` (`09:02`, `000525`), ED credit | `MUSA` (prop + ED verified) |
| `平田` | `吉川りり` | **No** | Timecard rack `平田` (`09:22`, `000551`), ED credit | `HIRATA` (prop + ED verified) |
| *(Uncredited)* | *(None)* | Taiyaki vendor (`はーい`, cue 290 at `18:40`) | Food truck banner `たいやき` (`18:38`) | Collided with `SIGN` (`Taiyaki`) |

---

## 2. Somatic Markers & Prop Verification Ledger (Native `1080p` Verified)

- **Tongue sutures (`OBSERVED [FRM]/[CAV]`):**
  - **Lara:** Consistently drawn as a curved horizontal line with small vertical cross-stitches across her tongue whenever her mouth opens wide (`01:50` `000117`, `02:34`, `02:57` `000182`, `03:13`, `04:34` `000283`, `06:38`, `07:20`, `08:40`, `17:10` `000964`, `18:30` `001014`).
  - **Lisa:** **Confirmed ABSENT** on native `1080p` close-up when Lisa screams `コータ!` with her mouth wide open (`21:27`, `001185`) — her tongue is completely smooth and un-sutured.
  - **Kōta:** Tongue never visible because his mouth/nose are covered by a black surgical-style pleated face mask in every shot (`11:15`–`11:17`, `20:56`–`21:29`), **HOWEVER**, native `1080p` close-up (`20:57`, `001148`) reveals a **pink stitched suture scar with dark cross-stitches extending out from under the left edge of his black mask across his left cheek**, alongside small dark moles near his eye and neck.
- **Fin-ears (`OBSERVED [FRM]/[CAV]`):**
  - **Lara:** Scalloped/pointed ears with three radiating fin-ray lines visible throughout (`01:50` `000117`, `02:57` `000182`, `04:34` `000283`, `05:38` `000331`, `09:50` `000589`, `14:36` `000811`, `17:10` `000964`, `18:29` `001014`, `23:34` `001321`).
  - **Kōta:** Clearly visible notched fin-ears with three radiating fin lines (`11:15`–`11:17`, `21:18` `001173`).
  - **Lisa:** Clearly visible fin-ears peeking beneath her blue hair in profile and frontal close-up (`21:21`, `21:27` `001185`).
- **Eye Iris Detail (`OBSERVED [FRM]`):** Both **Lisa** (`11:28` `000665`, `18:56` `001044`, `21:27` `001185`) and **Kōta** (`21:18` `001173`) share a distinctive **red-outlined wedge/crescent highlight** inside their irises (Lisa: chartreuse-yellow iris; Kōta: pale grey-white iris). Lara has deep blue irises with white highlights (`04:34` `000283`).
- **Masks (`OBSERVED [FRM]/[CAV]`):**
  - **Kōta:** Black pleated surgical-style face mask worn continuously (`11:15`–`11:17`, `20:56`–`21:29`, `001148`, `001173`), plus **black snap-wrist driving gloves** (`20:54`, `001145`).
  - **Mari:** White cloth **sleep eye-mask** worn in bed during both night bedroom scenes (`07:50`–`07:53`, `14:45`–`15:14`).
- **Rings (`OBSERVED [FRM]/[CAV]`):**
  - **Diegetic E05 scenes:** **ZERO rings observed** on Lara's hands across all close-ups (`01:38`, `01:50` `000117`, `04:03`, `09:10` `000536`, `10:29`, `12:30`, `14:04` `000793`, `16:51` `000945`, `20:15`), nor on Mari (`03:46` `000237`), Seta (`08:00`, `10:28` `000636`), or Lisa (`19:27`, `21:19`).
  - **Non-diegetic OP only:** A dark oval stone ring appears on a hand in the standard OP sequence (`00:03`, `01:00`, `01:10`) — not present in E05 story footage.
- **Cross pendant (`OBSERVED [FRM]/[CAV]`):**
  - **Diegetic E05 scenes:** **NOT present** in any E05 diegetic shot (absent from Lara's cream/red outfit, sleepwear, patissier uniform, and 200-years-ago moonlit flash at `20:11` `001094`; absent from Lisa and Mari). A church-roof cross silhouette appears only in the standard OP (`00:22`).
- **Boxing conduct / cues (`OBSERVED [FRM]/[CAV]/[TXT]`):**
  - No gym scene or boxing clubmates appear in E05, but Mari's boxing/athletic routine is directly anchored by three cues: (1) a **red boxing glove** hanging by the shared bedroom's floral curtain (`01:50`, `000117`); (2) Mari explicitly prioritizing club over shift availability during job interviews (`03:00`–`03:03`, cue 34: `部活優先なんで 週一だけのかんじで......`); and (3) Mari doing **barefoot sit-ups on a red floor cushion** in the living room at night (`23:13`–`23:18`, `001307`).

---

## 3. Character-by-Character Behavioral Analysis

### 3.1 Lara (`ララ` / `大津ララ`)
- **Initial Domestic Habits & Preferences (`OBSERVED [CAV]/[FRM]/[TXT]`):**
  - Before working, Lara displays unselfconscious, childlike leisure habits centered on **sweet snacks and marine life**: sprawled barefoot on a futon reading a sea-creature picture book while eating `いちご大福` (strawberry daifuku) with a smudge on her cheek (`01:49`–`01:50`, `000117`); eating a blue popsicle at the low table while chatting idly with Yoshiya (`01:51`–`01:52`, `000118`); and lying on the wooden hallway floor humming (`フンフンフンフン...`, cue 10) while scrolling marine videos on a tablet (`海の生き物`, jellyfish `TIME TO HEAL`, and a shark video, `01:53`–`01:56`).
  - **Literacy baseline (`OBSERVED [FRM]/[TXT]`):** Mari explicitly reports that filling out the job resume was Lara's very first time writing Japanese characters (`02:41`–`02:46`, cues 28–29). Native `1080p` inspection of the resume (`02:36`–`02:40`, `000160`, `000163`) shows shaky, oversized strokes (`大津ララ (満 15 歳)`, broken stroke order in `働`/`接`/`以上`), and at `06:04`–`06:08` (cues 94–95) Lara points at the taped memo on her locker (`ケーキのためなら死ねます！`, `000361`) and asks Mari to read it aloud.
- **Emotional Expressivity & Regulation (`OBSERVED [CAV]/[FRM]`):**
  - Lara's affect is highly visible, volatile, and immediately legible in posture, fists, sweat drops, and eyes: springing out of her seat with clasped hands at Makoto's mention of meeting his wife at work (`02:26`–`02:29`, cue 23); pumping both fists in determination (`02:34`–`02:35`, `06:00`, `06:38`); spiraling into breathless, sweating verbal panic when cornered in Seta's interview, recycling memorized textbook phrases (`御社の企業理念`, `スルメのような潤滑油`, `05:16`–`05:38`, `000331`) until she blurts out `ケーキのためなら死ねます!` (`05:41`–`05:44`, cue 85).
  - **Bodily cost of sustained labor & persistence (`OBSERVED [CAV]/[FRM]`):** During kitchen work she groans, hunches, pants, sweats, develops reddened/chafed palms (`09:10`, `000536`), gets splattered with batter (`09:33`–`09:35`), and wells up with tears when Seta repeatedly rejects her cream batches (`09:19`–`09:22`). Yet her timecard (`10:42`, `000646`) documents remarkable punctuality and endurance across nearly two weeks (`1月` through `13土`, consistently clocking in `08:54`–`08:58` before 9:00 AM shifts).
  - **Keepsake/attachment habits (`OBSERVED [FRM]/[CAV]`):** She carefully preserves the teasing yellow `ケーキのためなら死ねます！` note by relocating it to the inside wall of her locker alongside candies and shift notes (`15:47`, `000871`). When believing she is quitting (`15:22`, cue 236), she quietly photographs the empty display floor, kitchen counter, and dishwashing sink with Makoto's `写ルンです` disposable camera (`15:27`–`15:44`) — preserving the ordinary spaces of her labor rather than just grand sights.
- **Crisis, Deflation, & Accountability (`OBSERVED [CAV]/[FRM]/[TXT]`):**
  - **Pressure source:** After nearly two weeks, Lara sits alone at night eating Seta's gifted sweet (`11:02`–`11:05`, `000658`), torn between her growing routine and her mission/longing (`早く本当の愛を 見つけなきゃ いけないのに… / お姉ちゃん…どうして会いに来てくれないの…`, cues 174–175).
  - **Impatience -> Oven mishap (`11:48`–`13:34`):** Seeking to hit Ema's 100,000-yen figure quickly, Lara misinterprets Seta's advice about building up to `大きい仕事` (cues 184–188) and tries to jump straight to the oven and cake decoration (`12:14`–`12:48`). Crucially, when the oven alarm sounds in the empty kitchen (`13:15`–`13:30`), her posture (bracing both hands on the oven, sweating, hesitating before pulling the lever) and immediate explanation (`止めなきゃいけないと思って……`, cue 207) show frantic crisis-aversion rather than defiance or sabotage.
  - **Nonverbal deflation (`14:02`–`14:05`, `000793`):** When Ishiyama takes shared responsibility and gently redirects her back to "support," Lara's clenched right fist slowly uncurls into an open, limp hand against her apron — a quiet physical register of helplessness.
  - **Turning point (`16:05`–`16:17`):** Arriving early in street clothes prepared to resign (`15:54`–`16:10`), Lara pivots mid-sentence (`私……` -> `皆さんっ / 昨日は迷惑かけて ごめんなさい!!`, cues 244–246), planting both hands firmly down at her sides with flushed cheeks and choosing accountability over flight.
- **Articulated Shift Toward Humans & Confrontation with Lisa (`OBSERVED [CAV]/[TXT]` vs `CHARACTER_ASSERTION`):**
  - On the train home (`17:47`–`18:21`, cues 274–283), Lara verbalizes a major self-reflection (`CHARACTER_ASSERTION`): she believes she has long wanted to understand humans, that knowing them reveals new sides and makes her want to know more, and that this curiosity may itself connect to the `本当の愛` (true love) she seeks.
  - **Ordinary generosity (`18:35`–`18:49`):** Using her own earned money (having earlier offered to buy Mari cocoa every day at `16:56`, cue 264), Lara spontaneously buys taiyaki outside Friend Mart, hugging the warm bag to her chest and smiling as she wonders how many Mari will eat (`まり / いくつ食べるかな......`, cues 291–292).
  - **Standing her ground against Lisa (`19:38`–`20:20`):** Despite trembling shock at seeing Lisa on human legs, Lara grips the taiyaki bag tight (`20:15`–`20:16`) and quietly counters Lisa's absolutist 200-year precedent with open-ended hope: `でも…… / 明日は 違うかもしれない` (cues 317–318).
  - **Protective instinct over self-interest (`20:46`–`23:38`):** The instant Lara decodes Lisa's threat (`あの家も……あの娘も`, cue 322), a memory flash of the Andeken group photo (`20:46`) triggers immediate action: she drops the taiyaki bag (`20:49`), sprints straight past Lisa in tears calling `みんな` and `まりっ` (`20:59`–`21:13`), and upon finding everyone safe at home collapses into a tearful, clinging hug around Mari's shoulders (`23:30`–`23:37`, `001319`, `001321`), blaming herself (`私…… 大バカ者ね / 早とちり したみたい……`, cues 336–338 — a **dramatically ironic `CHARACTER_ASSERTION`** contradicted by the final bridge wreckage reveal at `23:52`–`23:57`, `001338`).

### 3.2 Mari (`大津茉里`)
- **Baseline Demeanor & Emotional Regulation (`OBSERVED [CAV]/[FRM]`):**
  - Mari operates with minimal facial animation, flat vocal delivery, and upright stillness — contrasting starkly with Lara's kinetic expressiveness. Even when scolded alongside Lara (`02:02`–`02:05`), she only pauses mid-chew with a tiny sweat drop; in job interviews she states unvarnished dealbreakers deadpan (`部活優先なんで 週一だけのかんじで......`, `時給は 高ければ高いほど 良くて......`, cues 34, 36) and genuinely wonders why she wasn't hired (`私は受かると思ってたのに......`, cue 41).
  - At Seta's interview (`05:46`–`05:49`), she answers `……君は?` without blinking or flinching: `私は 死ねません` (cue 87).
- **Quiet Caretaking & Unspoken Attentiveness (`OBSERVED [CAV]/[FRM]/[TXT]`):**
  - Despite her gruff, minimalist surface, Mari consistently invests labor and attention in Lara: staying up until dawn coaching Lara stroke-by-stroke through her first written resume until she is bleary-eyed and yawning in the car (`02:41`–`02:49`, cues 28–29); leaning cheek-to-cheek with Lara at the car window (`04:24`–`04:26`); discreetly covering her mouth as she reads Lara's embarrassing locker memo aloud (`06:08`–`06:09`); watching over an exhausted, dozing Lara on the night train (`07:26`–`07:28`); and offering deadpan practical reality-checks paired with understated affirmation in the dark bedroom (`お客さんの中にいるかもしれんで …… 知らんけど……`, `07:47`–`07:53`; `あんた がんばってた 思うけど……`, `15:09`–`15:13`, cue 235).
- **Workplace Competence & Social Ease (`OBSERVED [CAV]/[FRM]`):**
  - On the Andeken sales floor, Mari adapts effortlessly without visible friction — operating the register calmly (`07:24`–`07:25`), interacting steadily with customers (`09:50`, `000589`), and appearing naturally integrated in Lara's developed candid photos (`18:07` `001000`, `18:29` `001014`).
- **Rare Affective Openings & Physical Boundaries (`OBSERVED [CAV]/[FRM]`):**
  - Mari displays two rare, unmistakable smiles in E05: a warm open smile looking directly at Lara laughing at the yakiniku welcome party (`17:12`–`17:15`, `000967`), and a soft, quiet closed-mouth smile visible in the dark train window reflection right after Lara finishes her speech about wanting to understand humans (`18:22`, `001010`).
  - **Post-ED hug boundary (`23:30`–`23:33`, `001319`):** When Lara lunges into a desperate neck-and-shoulder hug while Mari is mid-sit-up, Mari's posture transitions from wide-eyed surprise (`23:30`–`23:31`) to half-lidded deadpan tolerance (`23:32`, `001319`) to patient closed-eye acceptance (`23:33`) — **keeping both arms straight down at her sides without hugging back, yet neither pulling away nor pushing Lara off.**
  - *INTERPRETATION (competing explanations):* Mari's non-reciprocated yet tolerant hug posture fits (a) her general stoic/physically reserved temperament and mild bewilderment at Lara's unexplained sudden burst through the door, OR (b) affectionate exasperation/protective comfort toward a live-in friend/pseudo-sibling. E05 provides **no direct proof of romantic reciprocity**; Mari's smiles (`17:12`, `18:22`) and bedtime reassurance (`15:09`) equally support deep platonic friendship, roommate solidarity, or nascent unspoken fondness (`GENUINELY_OPEN`).

### 3.3 Seta (`瀬田` / `店長` — Andeken Manager)
- **Physical Conduct & Habitual Tells (`OBSERVED [CAV]/[FRM]`):**
  - Heavy-lidded, low-energy gaze, slight nasolabial lines, hands frequently crossed over his chest (`06:34`, `08:06`–`08:32`) or **touching his chin/lower lip thoughtfully** while evaluating someone (`06:56`–`07:09`).
- **Pedagogical Style & Emotional Restraint (`OBSERVED [CAV]/[FRM]/[TXT]`):**
  - Deadpan, unsentimental, and occasionally teasingly dry: hires Lara and Mari after their wildly mismatched "die/won't die" answers with a single calm `……よし` (`05:51`, cue 88); tells a complaining Lara `仕事っちゅうのは拷問や` (`07:09`–`07:12`, cue 115), then playfully reverses it to `仕事は拷問やない 楽しいもんや / 今日はな` (`08:24`–`08:29`, cues 136–137) before drafting her into grueling peach-tart R&D.
  - **Exacting craft vs. quiet recognition:** Shows zero sugarcoating during tasting (`ちがうなあ……`, `全然ちゃう`, cues 154, 156; `喜んどる場合か 商品にせなな`, cue 164), yet privately steps out the back door at dusk to hand Lara a wrapped confection (`10:26`–`10:32`, `000636` — respectful palm-to-palm handoff, no lingering touch) and offers rare, quiet praise with his eyes gently closed (`助かってんで ララさんが しっかり 働いてくれてて`, `10:33`–`10:38`, cues 171–172).
  - **Non-punitive crisis management (`14:07`–`14:40`, `000806`, `000811`):** After the burned muffins, Seta neither yells nor lectures; he diagnoses the root emotional state (`何 焦ってるんや`, cue 217), listens without interrupting to Lara's talk of Ema and "meeting a prince," and gives her pressure-free agency (`辞めたかったら 辞めてええんやで`, cue 225). The next morning, when she stands in the kitchen in street clothes, he smoothly re-grounds her in routine hygiene rules (`着替えんとキッチン入ったらあかん`, `はよ着替えてき`, cues 240, 256), avoiding melodrama.
  - **Hierarchy inversion at yakiniku (`17:10`–`17:11`, `000964`):** Outside the kitchen, the imposing manager visibly sweats and looks sheepish when finger-wagged and called without honorifics by his senior, Shinohara (confirmed in cues 267–268: `あっちが先輩やったんやな`).

### 3.4 Lisa (`リサ` / `お姉ちゃん`) & Kōta (`コータ`)
- **Lisa (`OBSERVED [CAV]/[FRM]/[TXT]`):**
  - **Posture & affective split:** Rigidly upright, unsmiling, intensely controlled. Outside the Ōtsu house at night (`11:18`–`11:31`), her bangs completely mask her eyes until a sharp, watchful chartreuse eye with a red crescent wedge flashes in the rearview mirror (`000665`). At the sunset reunion (`18:54`–`20:53`), she approaches Lara slowly across the embankment (`19:19`–`19:29`) yet **stops several meters away without touching or embracing her**, even while calling her `愛する ララ……` (`19:22`, cue 302).
  - **Self-loathing & ideological rigidity (`CHARACTER_ASSERTION`):** Calls her own human-legged body `この醜い姿` ("this hideous form," `19:16`, cue 301), elevates Lara into a messianic savior role (`あなたは特別なプリンセス / その光によって私たちを救う者`, cues 303–304), reacts with clenched-jaw fury at the mention of the witch (`19:50`–`19:55`, cue 311), and asserts as absolute law that merfolk and humans can never love each other (`二百年前 あなたは知ったはず / できるわけ ないの…… 絶対に`, cues 313–316).
  - **Unilateral coercion & hidden vulnerability (`20:20`–`21:28`):** The moment Lara counters (`明日は 違うかもしれない`), Lisa's eyes flare sharply (`20:21`), then she calmly confirms she already dispatched Kōta to eliminate Lara's human attachments (`コータを行かせて 正解だった / あなたには 必要ない / あの家も……あの娘も`, cues 319–322). Crucially, however, two counterexamples break her icy omnipotent facade: (1) she reacts in genuine shock when the floating monolith awakens (`動き……出した……!?`, `21:20`–`21:23`, cue 327), showing she did **not** command it; and (2) as it plunges onto the bridge toward Kōta's car, she loses all composure and screams `コータ!` (`21:26`–`21:27`, `001185`) in raw terror/grief.
- **Kōta (`OBSERVED [CAV]/[FRM]/[TXT]`):**
  - **Deferential enforcer demeanor:** Uses polite `です/ます` speech to Lisa (`会いに 行かないんですか？`, `11:12`–`11:15`, cue 176), glancing sideways at her from the passenger seat with a quiet, slightly searching gaze — showing he is perceptive of her hesitation rather than purely robotic.
  - **Operational conduct (`20:54`–`21:29`):** Wears black snap-wrist driving gloves (`001145`), follows GPS directions (`西に進む`), keeps his black surgical mask on (concealing all but the edge of his **left-cheek suture scar**, `001148`), and displays sudden wide-eyed shock (`21:18`, `001173`) and a bracing flinch (`21:28`–`21:29`) when the monolith splits open above his sedan (`滋賀 305 ん 99-99`) and strikes the bridge.
  - *INTERPRETATION:* Lisa's panicked scream (`コータ!`) and Kōta's quiet questioning (`会いに 行かないんですか？`) indicate a bond that exceeds cold commander-tool instrumentality — though the exact hierarchy, origin of Kōta's cheek sutures, and Kōta's post-impact fate remain `GENUINELY_OPEN` within E05.

### 3.5 Grace (`グレイス` — Goldfish in Bedroom Tank)
- **Conduct (`OBSERVED [CAV]/[TXT]`):** Appears visually as a large orange/charcoal/blue-accented fancy goldfish swimming in the bedroom aquarium (`01:50` `000117`, `07:29`, `14:45`, `23:38`–`23:43`). Speaks only during quiet night bedroom moments (`07:33`–`07:40`, cues 122–123; `14:42`–`14:49`, cues 226–227) in a stern, deep, admonishing tone focused exclusively on Lara's "trial," finding the prince, and not forgetting her family (`成すべき試練を忘れるな`, `家族の事を忘れたわけじゃあるまいな?`).
- **Post-ED silence (`23:38`–`23:43`):** While Lara cries and hugs Mari downstairs, Grace floats silently near the front glass of the lit tank — an unspoken visual reminder of the unresolved supernatural duty suspended above domestic warmth.

### 3.6 Ōtsu Household (`江万` Ema, `誠` Makoto, `祥弥` Yoshiya)
- **Ema (`江万`):** Brisk, sharply expressive matriarch with cropped blonde-dyed undercut, red-rimmed glasses, stud earrings, and dark turtleneck. Uses deadpan comic intimidation — standing silently behind Lara with a vacuum cleaner (`01:49`–`01:50`, `000117`), towering with a fixed closed-eye smile over Lara scrolling a tablet (`01:55`–`01:56`), inventing a "house rule" on the spot (`今 できたんや`, cue 13), and firmly shutting down Mari's Earpods Pro request (`知りません！欲しかったら 自分で稼いでき！`, cue 19). **Counterexample to pure harshness:** On payday (`16:43`–`17:00`), despite demanding repayment for the 100,000-yen window, she takes only a small share and hands Lara **six 10,000-yen bills (`6万円`)** (`000945`), acknowledging her effort (`一生懸命働いたんやろ`, cue 262) and watching Lara's jubilation with a warm, fond grandmotherly smile and quiet chuckle (`ウフフフ…`, `16:58`–`17:00`, cue 266).
- **Makoto (`誠`):** Warm, soft-spoken, mildly scruffy photographer (curly dark hair, round glasses, light stubble; yellow `HOP:` T-shirt drinking `DRY Shiga` beer with edamame at home at `23:18`, `001308`). Acts as steady emotional buffer and enabler: drives Lara and Mari to ~20 failed interviews without exasperation (`02:44`–`03:35`), gently reframes work via personal warmth (`僕は働いてる時に妻と出会うたんや`, cue 22), shares his `SIGA 5D` DSLR humbly (`そのボタン押すだけの仕事`, cue 50), and gifts Lara a green `写ルンです SIMPLE ACE` disposable camera with a quiet ethic of embracing un-erasable moments (`失敗してもスマホみたいには消せへんけどな`, cue 57). In his home darkroom (`17:16`–`17:59`), he develops Lara's film with nitrile gloves and watches her candid photos appear with a tender, quiet smile (`17:56`–`17:59`).
- **Yoshiya (`祥弥`):** Relaxed, affable, casual household figure (parted blonde hair, ear piercing, turquoise open-collar shirt/socks at `01:51`, `000118`; black T-shirt & shorts slouching over the dining table complaining `えーまた鍋なん!?` at `23:18`–`23:23`, `001308`). Engages Lara easily as an ordinary hangout partner with zero awkwardness.

### 3.7 Andeken Bakery Coworkers (`篠原`, `石山`, `市辺響子`, `武佐`, `平田`)
- **Workplace culture (`OBSERVED [CAV]/[FRM]`):** Timecard rack color-coding (`09:02` `000525`, `09:22` `000551`) visually distinguishes pink-top cards (`篠原`, `石山`, `武佐`) from blue-top cards (`市辺`, `平田`, `ララ` — likely full-time vs. part-time, though unstated verbally). Over two weeks, the staff's address toward Lara subtly professionalizes (`ララちゃん` -> `ララさん` by Ichibe, Hirata, Musa, Ishiyama, Shinohara during cues 157–161) while warming emotionally.
- **Shinohara (`篠原`):** Short cropped brown hair, white dangle earrings (`05:52`, `16:38` `000928`, `17:10` `000964`). Handles onboarding cleanly (`05:52`–`06:01`), calls Manager Seta without honorifics as his senior (`先輩`, cues 267–268), playfully teases him at yakiniku (`17:10`), and proactively proposes the welcome party right after Lara's apology (`そろそろ歓迎会 せんとね……`, cue 259) to seal her inclusion.
- **Ishiyama (`石山`):** Parted brown hair, tall toque (`06:26`, `09:09` `000909`). Cheerful buffer translating Seta's gruffness (`店長 愛想ないやろ`, cue 116). Displays **strict, non-lingering safety touch** when lunging to grab Lara's hand away from the oven controls (`12:29`–`12:33`, releasing immediately upon warning her) and **mature senior accountability** after the burned muffins (`俺にも責任あるから`, cue 214). Easily flustered when teased about his own past kitchen disasters (`16:30`–`16:37`).
- **Ichibe Kyōko (`市辺響子`):** Petite brunette in green beret with orange hairclip (`08:06`, `09:26`, `16:38` `000928`); tanuki sticker on her locker (`06:03`, `000361`). Expressive enthusiast (`めっちゃうまいです!`, cue 129), patient peer trainer (peach peeling & egg shells, `08:56`, `09:26`), dutifully reports the oven mishap without malice (`13:44`–`13:48`).
- **Musa (`武佐`):** Tall, deadpan dark-haired baker in tall toque (`08:06`, `09:37`, `12:39`, `16:22` `000909`). Economical speech (`天才です`, cue 130), polite busy boundary (`今はあかん 今度な`, cue 200), deadpan comedic zinger (`よう焦がしてた…`, cue 253).
- **Hirata (`平田`):** Short wavy dark hair under green beret (`06:21`, `09:31`, `16:22` `000909`). Warm, protective peer who physically nudges Ishiyama to stop teasing Lara after her earnest apology (`16:24`) and deliberately normalizes workplace mistakes (`あんなんよくあるし 大丈夫よ / 石山なんか もっとひどいミスするしな…`, cues 250–251).

---

## 4. Relationship-Specific Behavioral Matrix

| Dyad / Group | Proximity, Touch & Posture | Emotional Regulation & Register | E05 Behavioral Shift / Key Counterexample |
| :--- | :--- | :--- | :--- |
| **Lara – Mari** | High domestic/commute closeness (cheek-to-cheek at car window `04:24`, side-by-side train seats `07:26`, `17:34`, `18:23`, bedroom divided by green curtain `07:29`). One high-intensity physical contact: Lara clings around Mari's neck/shoulders crying (`23:30`–`23:37`, `001319`); **Mari keeps arms down, does not reciprocate physically, yet stays still and lets her hold on.** | Complementary contrast: Lara effusive/impulsive; Mari flat/deadpan yet persistently supportive (all-night resume tutoring `02:41`, bedtime praise `15:09`, buying/sharing treats `16:56`, `18:45`). | Deepens from reluctant co-job-hunters into spontaneous mutual care (Lara buying taiyaki thinking of Mari; Mari's rare smiles at `17:12` & `18:22`; Lara sprinting past Lisa specifically on hearing `あの娘`). Romantic vs. close platonic/sisterly nature remains `GENUINELY_OPEN`. |
| **Lara – Lisa** | **Zero physical contact despite 200-year longing.** Lisa halts several meters short on the sunset embankment (`19:27`–`19:29`); rigid facing standoff; Lara bolts right past Lisa (`20:50`) while Lisa stays rooted. | Fractured devotion: Lisa oscillates between tender reverence (`愛する ララ`) and absolute ideological coercion (`許さない……`); Lara shifts from starry-eyed yearning (`お姉ちゃん…`, `11:05`; hopeful smile `18:52`) to firm verbal dissent (`明日は 違うかもしれない`, `20:18`) and terrified flight. | First direct reunion in E05 immediately turns into an ideological rupture over whether human connection is possible/permissible. |
| **Lisa – Kōta** | Shared confined car space (`11:15`–`11:31`), then separated across the river/bridge during mission (`20:54`–`21:32`). | Formal surface (`会いに 行かないんですか？`, polite keigo from Kōta) + unilateral mission delegation from Lisa (`コータを行かせて 正解だった`). | **Major counterexample to coldness:** Lisa's mask cracks completely into panicked anguish (`コータ!`, `21:26`, `001185`) when the monolith threatens him — proving genuine emotional investment in his survival. |
| **Lara – Grace** | Strictly spatial separation (futon vs. glass aquarium); zero touch. | Asymmetric authority: Grace issues stern reminders of trial/family (`07:33`, `14:42`); Lara answers apologetically/defensively (`よく分からないわ`, `心配しないで`). | Lara initially yields (`明日辞めるって……言うから`, `14:52`), then quietly disobeys Grace's premise by staying at the bakery and embracing curiosity about humans (`17:47`–`18:31`). |
| **Lara – Seta** | Maintained workplace distance; brief, respectful palm-to-palm object transfer of wrapped confection (`10:29`, `000636`); desk/window reflection separation in office (`14:19`–`14:36`, `000806`). | Mentor/novice friction evolving into understated mutual respect. Seta avoids coddling yet never punishes; Lara moves from whining (`とってもしんどいわ`) to proud quiet gratitude (`10:36`–`10:42`) and sincere accountability (`16:12`). | **Zero romantic coding:** Seta's care is consistently grounded as veteran craftsman mentorship (reinforced by Shinohara's senior dynamic at `17:10`). |
| **Lara – Ishiyama & Kitchen Staff** | One urgent safety touch: Ishiyama grabs Lara's hand away from oven buttons (`12:29`–`12:32`) and releases immediately (`12:33`). Shoulder-to-shoulder camaraderie in group photo (`18:29`, `001014`) and yakiniku (`17:07`–`17:15`). | Teasing, collaborative, forgiving. Shift from casual rookie handling (`ララちゃん`) to coworker parity (`ララさん`) plus collective protection after mistake (`16:24`–`16:41`). | Provides Lara's first non-familial human community, directly fueling her train monologue (`17:47`–`18:21`). |
| **Lara – Ōtsu Elders (Ema & Makoto)** | Ema: looming comedic authority (`01:49`, `01:56`) -> warm seated payday approval (`16:46`–`17:00`). Makoto: gentle rearview-mirror rapport (`03:36`), camera gift handoff (`03:58`), silent darkroom pride (`17:56`). | Classic strict-exterior/soft-core grandmother (Ema) paired with encouraging, craft-sharing fatherly mentor (Makoto). | Ema's financial demand (`10万`) acts as the episode's catalyst, yet her refund of `6万円` reveals her real aim was socializing/motivating Lara rather than extracting debt. |

---

## 5. Competing Explanations & `GENUINELY_OPEN` Register

1. **Does Mari hear Grace (`グレイス`) speaking from the fish tank (`07:47`–`07:53`, `14:42`–`14:57`)?** — `GENUINELY_OPEN`
   - *Evidence [CAV]/[TXT]:* At `07:37` Grace asks `どうだ 王子は見つかりそうか?`; Lara replies aloud `よく分からないわ……`; Mari (wearing her eye mask behind the curtain) immediately chimes in `お客さんの中にいるかもしれんで …… 知らんけど……`. At `14:46` Grace mentions `家族の事`; Lara replies aloud `心配しないで 私…明日辞めるって……言うから`; Mari responds `失敗したから 辞めるん?`.
   - *Competing explanations:* (a) Mari **can** hear Grace's voice (making her `お客さんの中にいるかもしれんで` a direct response to Grace's prince question); OR (b) Mari **cannot** hear Grace (or treats it as Lara muttering to herself/her pet fish) and already knows from earlier household conversation (e.g., `02:29`: `王子さまとも出会える！？`) that Lara is hunting for a prince at work, responding only to Lara's spoken remarks. E05 does not definitively decide between (a) and (b).
2. **Lara's wide-eyed glance at Mari talking with a young male customer (`09:49`–`09:50`, `000589`)** — `GENUINELY_OPEN`
   - *Competing explanations:* (a) Lara remembers Mari's earlier remark about customers (`07:47`) and momentarily wonders if a male customer could be a "prince" candidate; (b) Lara is briefly struck by how smoothly Mari handles front-of-house customer interaction while Lara is stuck sweating at the dish sink; (c) simple momentary distraction during a fatigued sigh (`……フゥ……`).
3. **Pink flash in the upstairs Ōtsu bedroom window while Lisa watches from her sedan (`11:25`)** — `GENUINELY_OPEN`
   - *Evidence [CAV]:* Right as Lisa whispers `ララ...... 私が......あなたを守るわ`, the second-floor window briefly flashes pink (`11:25`), followed by Lisa's eye narrowing in the rearview mirror (`11:28`, `000665`).
   - *Competing explanations:* (a) A camera flash (e.g., Lara snapping an indoor flash photo with the `写ルンです` upon returning home, or Makoto testing equipment — though `11:05` just showed Lara still out by the lake, suggesting possible time compression); (b) a TV/screen color shift or lighting cue; (c) a supernatural/mermaid-related shimmer inside the bedroom (e.g., involving Grace). Unexplained within E05.
4. **What awakened the giant floating monolith on the bridge (`21:02`–`21:32`)?** — `GENUINELY_OPEN`
   - *Evidence [CAV]:* Two prismatic multi-pointed star-flashes occur (`21:02` immediately after Lara calls out `……みんな……`, and `21:13` immediately after Lara screams `まりっ` with tears streaming), directly preceding the monolith descending, splitting open vertically along jagged teeth/ribs, and smashing down onto Kōta's green car (`21:14`–`21:32`). Lisa reacts with shocked `動き……出した……!?` (`21:20`–`21:23`).
   - *Competing explanations:* (a) Lara's acute emotional/protective outcry for Mari and the Ōtsu family unintentionally triggered/summoned the monolith's intervention; (b) an independent third-party entity/curse mechanism activated when Kōta neared the bridge/target, and the star-flashes represent Lara's unconscious sympathetic resonance with it.
5. **Kōta's fate & the white rose in the bridge crater (`23:52`–`23:57`, `001338`)** — `GENUINELY_OPEN`
   - Only the mangled license plate (`滋賀 305 ん 99-99`) and an intact white rose are shown in the crater rubble; neither Kōta's body nor an escape is depicted in E05.

---

## 6. Complete `dialogue_index.csv` Audit (Speaker Errors, Blank Rows, `SIGN` Collisions, `[EN-META]` Leaks)

Audited all **338 rows** of `SL_ep05_screenshots/dialogue_index.csv` directly against E05 stereo JP audio, visual lip-sync/framing, untouched ABEMA JP CC SRT, and native `1080p` ED credits (`001202`).

### 6.1 Confirmed Direct Speaker Misattributions (Non-`SIGN`, Non-Blank Rows — 19 Cues)
| Cue | Calibrated Clock | Primary JP Text (`ABEMA SRT`) | CSV `paired_speaker` (WRONG) | Verified Actual Speaker (`[CAV]/[FRM]`) | Root Cause / Notes |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **9** | `01:51` | `うん` | `YOSHIYA` | **`LARA`** | Overlap bleed from Yoshiya's cue 8 (`ほんでな ゆうとったんや`); Lara's voice responds casually while eating popsicle. |
| **42** | `03:24` | `ハァ......` | `MAKOTO` | **`LARA + MARI` (unison sigh)** | Both girls visibly exhale together with eyes shut in the back seat; EN pair jumped ahead to Makoto's cue 43. |
| **97** | `06:09` | `え……` | `MARI` | **`LARA`** | Overlap bleed from Mari's cue 96; Lara's startled voice + wide-eyed reaction on screen (`06:10`). |
| **120** | `07:20` | `うう…うあ〜` | `ISHIYAMA` | **`LARA`** | Overlap bleed from Ishiyama's cue 119; Lara's anguished wail on screen (`07:21`–`07:23`). |
| **140** | `08:32` | `えっ` | `ICHIBE` | **`LARA`** | Overlap with Ichibe's cue 141 (`店長……`); Lara's startled gasp on screen (`08:33`). |
| **143** | `08:36` | `えっ えっ………` | `SETA` | **`LARA`** | Overlap bleed from Seta's cue 144; Lara's panicked stammer on screen (`08:37`–`08:38`). |
| **145** | `08:40` | `え〜〜〜` | `SETA` | **`LARA`** | Overlap bleed from Seta's cue 144; Lara's terrified groan on screen (`08:40`–`08:41`). |
| **150** | `08:57` | `... んん... ハァハァ...` | `SETA` | **`LARA`** | Overlap bleed from Seta's cue 151; Lara straining/panting while peeling peach (`08:57`–`09:00`). |
| **153** | `09:13` | `あ……あああ……` | `SETA` | **`LARA`** | Overlap bleed from Seta's cue 154 (`ちがうなあ……`); Lara groaning over sore hands (`09:12`–`09:14`). |
| **155** | `09:18` | `ああ…くう…う！！` | `SETA` | **`LARA`** | Overlap bleed from Seta's cue 156 (`全然ちゃう`); Lara whimpering tearfully (`09:19`–`09:22`). |
| **193** | `12:24` | `え？え？？` | `LARA` | **`ISHIYAMA`** | Overlap bleed from Lara's cue 192; Ishiyama's alarmed stammer as Lara walks toward the oven (`12:25`). |
| **196** | `12:30` | `えっ......` | `ISHIYAMA` | **`LARA`** | Overlap bleed from Ishiyama's cue 197; Lara's startled squeak as he grabs her hand (`12:30`). |
| **252** | `16:30` | `え?` | `MUSA` | **`ISHIYAMA`** | Overlap bleed from Musa's cue 253; Ishiyama's defensive `え?` reacting to Hirata's jab. |
| **256** | `16:34` | `はよ着替えてき` | `ISHIYAMA` (`Overlap Top`) | **`SETA`** | Seta speaks directly on screen (`16:34`–`16:36`) while Ishiyama protests in background (`Overlap Top` collision). |
| **258** | `16:37` | `はい!` | `ISHIYAMA` (`Overlap Top`) | **`LARA`** | Lara responds brightly on screen (`16:37`) to Seta's instruction; mis-tagged via `Overlap Top` collision. |
| **259** | `16:38` | `そろそろ歓迎会 せんとね……` | `ISHIYAMA` (`Overlap Top`) | **`SHINOHARA`** | Shinohara speaks directly on screen in chef toque (`16:38`–`16:41`, `000928`) while Ishiyama babbles in background mix. |
| **261** | `16:47` | `え！？` | `EMA` | **`LARA`** | Lara gasps in surprise as Ema pushes the cash back (`16:47`–`16:48`); EN line split shifted Ema's text onto cue 261. |
| **266** | `16:58` | `ウフフフ…` | `MARI` | **`EMA`** | Overlap bleed from Mari's cue 265 (`ムダ遣いすんな`); soft grandmotherly chuckle belongs to Ema smiling in profile (`16:58`–`17:00`). |
| **330** | `23:10` | `ハァハァ` | `LARA` (text mismatch: `Mari!`) | **`LARA`** (panting only) | Speaker is right, but `paired_text` prematurely duplicated `Mari!` from cue 331 onto panting cue 330. |

### 6.2 `SIGN` Collisions (15 Cues — Real Spoken Dialogue Overwritten by Sign Metadata)
| Cue | Clock | JP Spoken Dialogue | CSV `paired_speaker` / `paired_text` | Verified Actual Speaker (`[CAV]/[FRM]`) |
| :---: | :---: | :--- | :--- | :--- |
| **1** | `01:37` | `ララちゃん……あんた` | `SIGN` / `Lara Otsu` | **`EMA`** (flashback voiceover over resume) |
| **7** | `01:50` | `あぅっ` | `SIGN` / `Strawberry Daifuku` | **`LARA`** (startled drop of daifuku) |
| **10** | `01:53` | `フンフンフンフン...` | `SIGN` / `Ocean Creatures... #SHARKS` | **`LARA`** (humming while scrolling tablet) |
| **26** | `02:35` | `私！！働く！！` | `SIGN` / vector drawing path (`m 0 0 l 230...`) | **`LARA`** (pumping fists at table) |
| **28** | `02:41` | `文字書くんはじめてやって……` | `SIGN` / vector drawing path (`m 0 0 l 230...`) | **`MARI`** (explaining resume to Makoto in car) |
| **66** | `04:37` | `へえ……2人で応募` | `SIGN` / `Office` | **`SETA`** (reading resumes in office) |
| **67** | `04:40` | `はい!` | `SIGN` / `Office` | **`LARA + MARI`** (unison answer in office) |
| **94** | `06:04` | `まり……` | `SIGN` / `Lara` | **`LARA`** (pointing at locker memo) |
| **127** | `07:54` | `おはようございます！今日は……` | `SIGN` / `Andeken` | **`LARA`** (entering kitchen) |
| **147** | `08:45` | `うっ……` | `SIGN` / `Peach` | **`LARA`** (lifting peach crate) |
| **148** | `08:49` | `うっ……！！` | `SIGN` / `Peach` | **`LARA`** (setting down peach crate) |
| **216** | `14:07` | `めんどくさいこと 言いたないけどな` | `SIGN` / `Office` | **`SETA`** (opening night office talk) |
| **236** | `15:21` | `今日で……最後` | `SIGN` / `Andeken` | **`LARA`** (monologue outside bakery) |
| **289** | `18:38` | `これ ください!!` | `SIGN` / `Taiyaki` | **`LARA`** (ordering at taiyaki truck) |
| **290** | `18:40` | `はーい` | `SIGN` / `Taiyaki` | **`TAIYAKI VENDOR`** (uncredited minor speaker) |

### 6.3 Blank `paired_speaker` Rows (15 Cues — Resolved Directly via AV)
- **Cue 3 (`01:43`, `え……?`):** `LARA`
- **Cue 39 (`03:17`, `ハア......`):** `LARA + MARI` (unison sigh in car)
- **Cue 59 (`04:18`, `ふぅん……`):** `LARA` (peering into disposable camera)
- **Cues 105–107 (`06:45`–`06:51`, `う〜〜〜`, `う〜〜〜！！`, `…ハァハァ`):** `LARA` (dishwashing exertion)
- **Cue 128 (`07:57`, `しっ!`):** `ISHIYAMA` (finger to lips in kitchen)
- **Cue 162 (`09:48`, `……フゥ……`):** `LARA` (wiping sweat at sink)
- **Cue 163 (`09:58`, `おーーー`):** `KITCHEN STAFF CHORUS` (`ISHIYAMA + ICHIBE + MUSA + LARA` admiring peach tart)
- **Cue 191 (`12:21`, `ええ……`):** `ISHIYAMA` (reluctant groan when Lara begs to use oven)
- **Cue 284 (`18:22`, `ふうん`):** `MARI` (soft response reflected in train window, `001010`)
- **Cue 288 (`18:37`, `うん`):** `LARA` (deciding to buy taiyaki)
- **Cue 324 (`20:59`, `ハァ…ハァ…ハァ…`):** `LARA` (sprinting along sunset embankment)
- **Cue 329 (`23:05`, `ハァ…ハァ…ハァ…`):** `LARA` (sprinting through night underpass)
- **Cue 335 (`23:29`, `……ハァ〜`):** `LARA` (trembling sigh of relief in Ōtsu living room)

### 6.4 `[EN-META ONLY]` & Semantic Drift Flags
- **`GON (GRACE)` (cues 122, 123, 226, 227):** The token `GON` is **`[EN-META ONLY — NOT IN E05 JP WITNESSES]`**. E05 ED credits (`21:42`, `001202`) identify the goldfish strictly as `グレイス` (Grace).
- **Cue 175 (`11:05`, `お姉ちゃん…どうして会いに来てくれないの…`):** CSV `paired_text` renders `お姉ちゃん` as `Lisa... Why won't she come see me?`, injecting the proper name `Lisa` nearly 8 minutes before Lara speaks `リサ` aloud at `18:53` (cue 294).
- **Unvoiced in E05 dialogue (ED/prop-verified only):** `祥弥` (`YOSHIYA`, ED only), `瀬田` (`SETA`, ED only — spoken as `店長`), `市辺` (`ICHIBE`, locker `市辺響子` + timecard + ED), `武佐` (`MUSA`, timecard + ED), `平田` (`HIRATA`, timecard + ED).
