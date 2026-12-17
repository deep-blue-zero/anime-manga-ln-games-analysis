---
title: "Sayonara Lara Episode 02 — Full Independent Audiovisual Audit"
artifact_id: SYL_AV_E02_AUDIT
artifact_type: episode_audiovisual_audit
series: Sayonara Lara
episode: E02
episode_title_jp: "第2話 滋賀を走る"
audit_workspace: "[external-av-audit-workspace]"
canonical_basis_commit: "0b4946733f1fafdf009e85b3d6b41b48ed8df615"
principal_analyst: "Gemini 4 Neon (XHigh)"
blind_order_achieved: true
review_status: "CRITICAL_REVIEW_COMPLETED_AND_ADJUDICATED"
reconciliation_status: "POST_FREEZE_RECONCILED_PROVISIONAL"
stage_state: "PROVISIONAL_COMPLETE"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara — Episode 02 (`第2話 滋賀を走る`)
## Integrated Independent Audiovisual Audit (Provisional)

---

## 1. Source Identity & Capability Receipt

- **Series & Episode:** *Sayonara Lara* (`さよならララ`), Episode 02 — `第2話 滋賀を走る` (`24:00` runtime / `1440.125 s`).
- **Primary Source Video (Read-Only):** `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 02 (1080p) [6BA90D3E].mkv` (H.264 1920×1080 23.976 fps, original Japanese stereo audio track `0:a:0`, SHA-256 verified against canonical `SYL-B02` lock in `00_Governance_and_Capability\source_inventory_verified.json`).
- **Untouched Japanese Caption Witness (Read-Only):** `[external-primary-source-root]\japanese_subtitles\さよならララ.S01E02.滋賀を走る.WEBRip.ABEMA.ja[cc].srt` (327 cues; verified **0 textual differences** against `SL_ep02_screenshots\dialogue_index.csv` across all 327 cues; pure constant timing offset calibrated in `00_Governance_and_Capability\timestamp_calibration_baseline.json`).
- **Bundle & Index Witnesses:** `SL_ep02_screenshots\` (`dialogue_index.csv`, `scene_index.csv`, `manifest.csv`, and targeted 1080p clean `.jpg` stills).
- **Working Media Route (RTX 3080 Ti NVDEC + NVENC):**
  - Four overlapping `1280x720` working segments with stereo AAC audio under `01_Working_Media\E02\` (`E02_seg1_00m00s_06m10s.mp4`, `E02_seg2_06m00s_12m10s.mp4`, `E02_seg3_12m00s_18m10s.mp4`, `E02_seg4_18m00s_24m01s.mp4`; manifest SHA-256 locked).
  - Twelve GPU-extracted high-fps diagnostic contact sheets (`2–12 fps`, `E02_diag1`–`E02_diag10`, `E02_rev_d1`, `E02_rev_d2`), two valid reference stills (`E02_ref_scaly_legs_10m00.jpg`, `E02_ref_kota_scar_23m45.jpg`; note `E02_ref_tongue_stitches_12m12.jpg` landed on `12:12.00` exterior SUV and is superseded by `000741` and `E02_diag5`), and fifteen lossless MKV audio WAV extracts (`0:a:0`) under `01_Working_Media\E02\diag\`.
- **Verified Inspection Route:** Native `CONTINUOUS_AV` via `read_file` (`1.0 fps` video stream + continuous stereo audio), escalated to `2–12 fps` GPU contact sheets, 1080p clean `.jpg` stills, and lossless WAV (`audio/wav`) inspection on all high-leverage, rapid-motion, micro-expression, and subtitle-divergence windows. Subagent reasoning configs remain `UNKNOWN` (not inferred). Voice actors are never identified by ear; cast names follow on-screen E02 Japanese ED credits (`22:01`–`22:02`: `ララ`, `茉里`, `グレイス`, `リサ`, `コータ`, `ローワン`, `ルナ`, `ラウラ`, `レア`, `ローザ`, `王子`, `祥弥`, `誠`, `江万`, `HAL`, `操縦士`, `主婦`, `バイト`, `店員`, `市民`), explicitly marking unvoiced kanji romanizations (`Yoshiya` / `Makoto` / `Ema`) as `[EN-META READING]` and excluding English-only aid names (`NIKOLAI`) from primary evidence.
- **Isolation & Post-Freeze Barrier Integrity:** `blind_order_achieved: true` across the Principal Frozen Observation Log (`SYL_AV_E02_OBSERVATION_LOG_FROZEN.md`), all three independent specialists (`SPEC_A`, `SPEC_B`, `SPEC_C`), and the Independent Critical Reviewer (`SYL_AV_E02_CRITICAL_REVIEW.md`). Canonical `SYL_EP02_DEEP_READING.md` and the leak-free `SYL_DEBTS_E02_FILTERED.md` were extracted and consulted **strictly after** E02 Critical Review closed.

---

## 2. Verified Audiovisual Coverage

| Interval (`MM:SS`) | Segment / Source | Content Covered | Verification Channels | Coverage Status & Resolution Limits |
| :--- | :--- | :--- | :--- | :--- |
| `00:00`–`00:55` | `E02_seg1` (`+0s`) | Cold open: age-10 mermaid sisterhood ring blessing, moonlit punch/plunge dissolve, Starlight #1 | Principal, Spec A/B/C, Reviewer (`CAV` + `000004`, `000005`) | **COMPLETE (`ANCHORED`)**; right-middle-finger ring verified via `000004` |
| `00:56`–`02:25` | `E02_seg1` (`+0s`) | Full OP (`「さよならララ」`, debut); graphic photo-mattes, water reflections, ensemble hand-holding, title card | Principal, Spec A/B/C, Reviewer (`CAV`) | **COMPLETE (`ANCHORED`)**; paratextual `[PROD/OP]`; 11 `<1.0s` chorus cuts remain bounded by `1.0 fps` |
| `02:26`–`06:03` | `E02_seg1` (`+0s`) | Awakening with legs, involuntary potion #2 recall, HAL window smash, standoff, roof tumble, church grief/Grace-as-fish reveal, dual overload & faint, `祥弥` breakfast call | Principal, Spec A/B/C, Reviewer (`CAV`, `diag1`, `diag2`, `diag9`, `wav1`, `rev_wav_flag1`) | **COMPLETE (`ANCHORED`)**; slapstick roof/pavement bounce (`04:13`–`04:17`) remains bounded by `1.0 fps` |
| `06:04`–`10:18` | `E02_seg2` (`+360s`) | Ōtsu family breakfast (`江万`/`祥弥`/`誠`/Mari), Grace's tank indictment, HAL repair, smart-speaker cake cancellation, liquid tears & `~0.6s` ring flash-cut, second window jump, Mari's scaly-legs flashback & refusal | Principal, Spec A/B/C, Reviewer (`CAV`, `diag4`, `diag7`, `rev_d1`, `ref_scaly_legs`, `wav2`, `wav3`, `rev_wav_f3`, `000403`, `000548`, `000551`, `000580`) | **COMPLETE (`ANCHORED`)**; tear-vs-pearl dispute decisively resolved at `6 fps` + 1080p + WAV |
| `10:19`–`11:04` | `E02_seg2` (`+360s`) | `1.1s` midpoint black break (`10:19`); Okishima (`沖島`) ferry, local `-haru` ferryman vs. frosty Lisa, wire-trap sign, underground bunker elevator, Lisa's glowing magenta ring | Principal, Spec A/B/C, Reviewer (`CAV`, `000623`, `000632`, `000635`, `000639`, `000640`, `000660`) | **COMPLETE (`ANCHORED`)**; dry daytime eye baseline `000632` verified |
| `11:05`–`14:11` | `E02_seg2`/`seg3` | Shiga street hazards (`シロ` white dog + Shiba Inu, train, bollard flip), carpentry vestibule & Shigaraki tanuki, 5-door blue SUV & tongue-stitch remark, Heiwado mascot/HOP card counter, elevator mother & mermaid doll, rooftop despair & twin-pillar sighting | Principal, Spec A/B/C, Reviewer (`CAV`, `diag5`, `wav4`, `rev_wav_dogs`, `rev_wav_f7_f8`, `000741`, `000767`, `000811`, `000817`) | **COMPLETE (`ANCHORED`)**; sub-second bollard hedge-flip (`11:19`–`11:20`) bounded by `1.0 fps` |
| `14:12`–`17:38` | `E02_seg3` (`+720s`) | Sunset ring search, Lisa/Luna Mother-Light doctrine flashbacks (`CHARACTER_ASSERTION`), Lake Biwa drowning, Mari's underwater grab & haul, shouting confrontation, sudden downpour silence, wrist-pull sprint | Principal, Spec A/B/C, Reviewer (`CAV`, `diag3`, `diag6`, `diag10`, `rev_wav_flag9`, `000923`, `001003`) | **COMPLETE (`ANCHORED`)**; dark-scene automated threshold miss (`16:25`–`17:45`) verified & corrected |
| `17:39`–`21:53` | `E02_seg3`/`seg4` | Lakeside waiting room, `38.29s` pillar-bisected master take, dropped Cheerio cocoa can, pull-tab & sipping demo, `M-18` piano thaw (`18:57.0`), `27s` glass-reflection talk, Mari's wry `ふっ` (`19:47`), full-name reveal, bath, bare-handed fish dinner, childhood Gon-chan sepia flashback, bedroom futon & empty cocoa can, `うっさい！` (`21:50`) & `つづく` | Principal, Spec A/B/C, Reviewer (`CAV`, `wav5`, `rev_wav_cue273`, `rev_wav_m18`, `rev_wav_chuckle`, `rev_wav_flag10`, `001051`–`001215`) | **COMPLETE (`ANCHORED`)** |
| `21:54`–`23:23` | `E02_seg4` (`+1080s`) | Full ED (`「Hearts Glow」` by Hana Hope, debut); gouache brushwork, `15.70s` mirror gallery track, shattered sky-well, neon-coral rebirth, sealed clam shell | Principal, Spec A/B/C, Reviewer (`CAV`) | **COMPLETE (`ANCHORED`)**; paratextual `[PROD/ED]`; `0.26s` fall flash (`22:43`) bounded by `1.0 fps` |
| `23:24`–`24:00` | `E02_seg4` (`+1080s`) | Post-credit coda: `沖島` / `その湖底`, thorny lakebed palace, crimson ring opening sluices, lone glowing open clam shell, Kōta's cheek stitches, Lisa's pooling lower-lid tears & smile, black-screen vow, stationary star engulfed by dark marbled plume + double heartbeat thump | Principal, Spec A/B/C, Reviewer (`CAV`, `diag8`, `rev_d2`, `ref_kota_scar`, `wav6`, `001331`, `001345`, `001351`) | **COMPLETE (`ANCHORED`)** at `12 fps` + 1080p + lossless WAV |

---

## 3. Independent Observation Log Reference

The sealed, pre-specialist, pre-corpus Principal observation record is preserved untouched at:
- [SYL_AV_E02_OBSERVATION_LOG_FROZEN.md](SYL_AV_E02_OBSERVATION_LOG_FROZEN.md) (`E02-OBS-001` through `E02-OBS-015`).

Per strict audit integrity, the frozen log is **not** retroactively edited; all seven corrections caught during Independent Critical Review (`000580` dark pewter/charcoal matte-metallic cross rather than `"silver"`, left-wrist red string omission, `000741` curved/diagonal right-edge tongue seam rather than `"horizontal"`, Cue 62 `あれ どうしてくれんねん` missing `れ`, `~09:20.5`–`09:21.1` sub-second ring flash-cut, `001351` Lisa's pooling lower-lid tears, and `23:58` stationary star + dark marbled plume + double heartbeat thump) are transparently recorded in Section 9 below and propagated into this integrated audit and the provisional ledgers.

---

## 4. Substantive Episode-Level Analytical Reading

Episode 02 (`第2話 滋賀を走る`) executes a remarkable structural **macro-deceleration**: it opens in high-velocity fairytale-meets-suburban slapstick (`~17–18.4 cuts/min`) and progressively strips away editing velocity, comedic score, and defensive rhetoric until the episode's climax unfolds inside **149 continuous seconds of zero nondiegetic music (`16:28`–`18:56`)**, a **38.29-second locked architectural wide take (`17:56.49`–`18:34.78`)**, and a **27-second glass-reflection dialogue (`19:19`–`19:45`)** before snapping violently back to mythic dread in the Okishima lakebed post-credit coda (`23:24`–`24:00`).

Three audiovisual architectures govern the episode:

1. **Colliding Worlds Rendered Through Acoustic and Visual Grammar, Not Mere Plot:** Lara's dislocation in Shiga is felt physically before it is reasoned out. Five Japanese linguistic strata—mermaid royal archaism, sea-witch declamation, multigenerational Shiga/Kansai vernacular, warm local `-haru` honorifics, and dialect-erasing corporate/synthetic standard Japanese—crash across suburban Otsu. Crucially, modern Shiga is never depicted as monolithically cruel: the carpentry couple (`市民` & `主婦`) move smoothly from brief caution to unforced local warmth (`駅まで車で連れてったげる？`), and the Heiwado HOP Card staff (`バイト` & `店員`) are relentlessly polite while inadvertently trapping panicked Lara in corporate paperwork. It is precisely this **everyday legibility gap**—sharpened by Lara's hilarious lexical mismatch on `車！` (imagining the Prince's horse-drawn carriage before shrieking in the backseat of a 5-door blue SUV) and by the painful acoustic irony of the Heiwado elevator's tinny plastic mermaid doll (`私と一緒に海の世界で遊びましょう！`)—that strips Lara of her brittle royal armor (`王家のプリンセスよ……！`).
2. **Mundane Reciprocity Answering Sacrificial Exceptionalism:** Grace/Gon-chan's tank exposition (`07:09`–`08:18`)—shot *from inside the aquarium* through rising bubbles so kneeling Lara is visually re-submerged in the Witch's oceanic authority—and the age-10 sisterhood flashbacks (`00:04`–`00:41`, `14:25`–`15:35`, strictly `CHARACTER_ASSERTION`) frame Lara's inner emotional life as a public utility: only the `"chosen princess"` feeling `"true love"` produces the palace's sustaining light. Against that crushing cosmic burden (`お前のせいで`), Mari Otsu (`大津茉里`) introduces an utterly non-sentimental, bounded human scale. Mari refuses to play savior on command (`そろそろ練習行かなあかんねん`), scolds Grace when Lara cries (`デリカシーないよな`), fights Lara on equal emotional footing after hauling her out of Lake Biwa (`私の部屋のもんだって大事や！`), and then dismantles their spatial separation without a single comforting speech—crossing past the terminal's central blue pillar **only after Lara fumbles the tossed Cheerio cocoa can (`18:17`–`18:18`)**, popping the pull-tab (`18:33`), and sipping silently to model how to drink (`18:46`–`18:49`). Solo piano (`M-18`) enters not on Mari's dramatic dive, but on the exact second (`18:57.0`) warm canned cocoa touches Lara's lips.
3. **Unresolved Shadow Architecture Beneath Warm Domesticity:** While Episode 02 ends its main act on domestic coexistence—wet shoes drying side-by-side (`20:19`), Lara eating a whole grilled fish upright with bare hands (`20:33`, `001164`), Lara clasping the **empty** cocoa can over her chest while recalling Mari's `帰るで` (`21:39`–`21:44`, `001208`), and Mari ripping open the green divider curtain to yell `うっさい！` (`21:50`)—three verified audiovisual anomalies undercut simple slice-of-life comfort: (a) the **somatic stitch-mark parallel** uniting Lara's curved right-edge stitched tongue (`000741`, flatly confirmed by the carpentry husband at Cue 193) with three perpendicular black cross-stitches beneath Kōta's mask (`001345`, `23:46`); (b) **Lisa's severe temporal vocal split** paired with **verified tears pooling along both lower eyelids (`001351`)** during her serene red-glinted smile; and (c) the **coda inversion of the 8-pointed star (`23:58`)**, stationary yet engulfed from above by a descending dark marbled plume as a heavy double heartbeat thump replaces the earlier crystalline bell chimes.

---

## 5. Character & Relationship Findings

### 5.1 Lara (`ララ`)
- **Embodied Vulnerability & Somatic Cost:** Unsteady on newly formed human legs (`02:43`–`02:50`), tumbling repeatedly out windows and over bollards (`04:13`, `09:41`, `11:19`), unable to swim or breathe in Lake Biwa (`15:59`–`16:27`), and bearing a **curved/diagonal black stitched seam along the right anterior edge of her tongue** (`03:13`, `04:09`, `12:12` `000741` / `E02_diag5`).
- **Four Audible Performance Modes:** (1) Soft, rounded childlike innocence in age-10 flashbacks (`15:05` `……よくわかんない`); (2) brittle, trembling royal bluff under panic (`05:09`–`05:16` `た 立ち去りなさい！`); (3) hollow, unsupported whispers at emotional nadir (`13:35`–`13:55` rooftop; `16:18`–`16:27` drowning); and (4) unshielded adolescent rawness (`17:01` `あなたのせいでしょ！？`) transitioning into warm, unadorned candor (`19:14` `……おいしい……`; `19:26` `わたし大バカ者ね`).
- **Comfort-Object Pivot (Guarded Against Premature Romance):** Lara initially compresses family and belonging onto her lost **right-middle-finger** royal ring (`000004`, `000923`; `私の指輪……私の家族……私の帰る場所……！！`, `15:46`–`15:55`). Crucially, when her liquid tears fall onto her bare right hand (`09:20.5`–`09:21.1`, `E02_diag7` / `E02_rev_d1`), a `~0.6s` flash-cut to the prologue ring triggers her panic. After Lake Biwa proves her human body cannot return to the sea, she clasps the warm Cheerio cocoa can in both hands while praising Mari's name (`20:08`, `001134`) and later hugs the **empty** can against her chest in her floor futon while recalling Mari's blunt `帰るで` (`21:39`–`21:44`, `001208`). Per Critical Review (`INT-1`), this marks an **emergent terrestrial comfort/safety anchor** (`帰るで` answering drowning `帰れないの……？`), **not** established romance.
- **Ordinary-Life Texture:** Gently pats a ceramic Shigaraki tanuki's belly amid misery (`11:34`); eats a whole grilled fish upright with both bare hands (`20:33`, `001164`) beside chopstick-using Mari.

### 5.2 Mari Otsu (`大津茉里`)
- **Independent Athletic & Domestic Identity:** Disciplined 6:00 AM automated HAL training (`02:36`), balcony stretching (`03:39`), bedroom stocked with boxing headgear, grip strengtheners, *Champ* boxing magazines, and red gloves worn since childhood (`09:51`, `20:41` `001172`), sturdy enough to haul drowning Lara out of Lake Biwa (`16:28`–`16:33`), and unpretentious athletic appetite (`わたしが食べる`, `06:36`).
- **Unexplained Personal Continuity Motifs (`GENUINELY_OPEN`):** Wears an identical **dark pewter/charcoal matte-metallic cross pendant** on a black cord in childhood (`20:41` `001172`) and the present (`09:49` `000580`, `18:45`), wears a thin **red string bracelet** on her left wrist (`000580`, `001164`), displays **`25`** on her bedroom wall calendar (`E02_diag4`), and lives immediately next door to the wooden chapel (`06:03`). Zero E02 dialogue attributes Christian belief or church affiliation; these remain unexplained continuity motifs.
- **Deadpan Contralto Baseline & Gradual Thaw:** Underplays crises (`03:54` deadpan `なに してんねん！`; `08:20` `暗っ`), reveals soft mundane care toward her own belongings (`08:32` `……よかったー……生きてた……` for HAL; `20:50` `ただのかわいい魚` for Gon-chan), maintains firm boundaries (`08:37` window compensation; `09:49` refusing Grace to attend practice; `21:50` `うっさい！`), yet demonstrates grounded decency when pressed (scolding Grace at `09:11`–`09:21`; diving in at `16:28`; silent fumble recovery, pull-tab opening, and sipping demonstration at `18:17`–`18:49`). Her off-screen hours (`10:08`–`16:27`) remain **`GENUINELY_OPEN`** between deliberate search and routine training-route proximity (she still carries gym bag and gloves in her sailor uniform at the same promenade). Her **10:00 scaly-legs flashback** (`E02_ref_scaly_legs_10m00.jpg`) proves she already saw Lara's viscous red mermaid tail transitioning on the night of E01—explaining why she calls Lara a mermaid (`人魚やのに`) at `16:58`.
- **Social Baseline:** `祥弥` (`[EN-META READING: Yoshiya]`) teasing (`茉里の友達なんて初めて見たわ`) and `誠` (`[EN-META READING: Makoto]`) freezing in stunned, quiet awe (`茉里に友達……？`, `000403`)—answered by Mari's clamped-shut eyes and uncaptioned `はぁ…` (`06:28`)—establish long-standing peer solitude inside an affectionate home.

### 5.3 Lara–Mari Directional Matrix (Provisional E02 State)
- **Lara → Mari:** Catastrophic projection (`おそろしい人間` / witch's servant + purple horror filter) → equal-footing tearful accusation (`あなたのせいでしょ！？`, `17:01`) → stunned receptivity to wordless physical care (`18:17`–`19:14`) → candid gratitude (`わたし大バカ者ね`, `19:26`) → unprompted bare-name yobisute (`茉里……ステキな名前ね……`, `20:06`) & affectionate teasing (`茉里って変ね`, `20:52`) → hugging the empty cocoa can while recalling `帰るで` (`21:39`–`21:44`).
- **Mari → Lara:** Flat homeowner grievance (`03:54`, `05:36`) → involuntary protective annoyance at Grace's cruelty (`09:11`–`09:21`) → explicit refusal of obligation (`09:49`, `10:05`) → decisive rescue & reciprocal anger (`16:28`–`17:15`) → stepped non-verbal care after Lara's fumble forces her past the pillar (`18:17`–`18:49`) → modest deflection (`……別に`, `19:25`), subtle wry chuckle (`ふっ`, `19:47`), dialect-stripped full-name sincerity (`私は茉里。大津茉里`, `19:57`), warm teasing (`あんたも変な人魚やろ`, `20:54`), and blunt roommate limit (`うっさい！`, `21:50`).
- **Relational Classification Boundary at E02:** Provisional domestic refuge, mutual curiosity, and reciprocal peer parity—**not** yet established friendship or romance.

### 5.4 Grace / Gon-chan (`グレイス` / `ゴンちゃん`), Lisa (`リサ`), Kōta (`コータ`), & Supporting Ensemble
- **Grace / Gon-chan:** Collapses instantaneously across interlocutors—gothic reverb-swelled accuser to Lara (`お前のせいで`, `07:38`; `ほとんど死んでいるようなものだ`, `07:34`), petulant domesticated fish to Mari (ordering cake via HAL at `08:44`, instantly canceled by Mari at `08:45`), genuinely panicked petitioner (`頼む！茉里！この滋賀を崩壊させかねない……`, `09:54`–`10:00`), and subdued nocturnal rumble from inside the ceramic whale (`フン……私は逃げたままでもよかったがな`, `21:23`–`21:27`). Moral valence remains **`GENUINELY_OPEN`**.
- **Lisa (`リサ`):** Exhibits E02's sharpest temporal split—tactile, warm, melodic older sister in age-10 flashbacks (`00:28`–`00:37`, `14:25`–`15:35`) vs. frosty, dry-eyed (`000632`), socially non-accommodating visitor on Okishima (`10:33` `別に……` stonewalling the warm ferryman who knows her from prior visits `久々ですね`). In the post-credit close-up (`23:51.6`, `001351`), **verified tears pool along both lower eyelid rims** beneath red-glinted smiling eyes as she vows `選ばれし特別なプリンセス…… 必ず見つけ出すわ…… 愛する ララ` (`23:49`–`23:58`)—deliberately holding grieving sisterly love and obsessive/instrumental retrieval in unresolved tension (`GENUINELY_OPEN`). All royal rings worn by Lara and Lisa sit on the **right middle finger** (`000004`, `000660`, `000923`, `001331`).
- **Kōta (`コータ`):** Soft-spoken, formally deferential attendant (`リサさま`, hands clasped behind back `10:50`/`11:00`) concealing **three perpendicular black cross-stitches along a neat diagonal seam on his left cheek beneath his black mask** (`23:46`, `001345` / `E02_ref_kota_scar_23m45.jpg`), visually echoing Lara's tongue seam.
- **Unflattened Ordinary-Life Ensemble:**
  - **Ōtsu Family (`江万`, `祥弥`, `誠` — `[EN-META READING: Ema, Yoshiya, Makoto]`):** Energetic, warmly supervisory grandmother (`江万`), breezy teasing brother (`祥弥`, unaware Gon-chan talks `魚が何でしゃべんねん`), and soft-spoken, gently moved father (`誠`, `000403`).
  - **Okishima Ferry Operator (`操縦士`):** Courteous Shiga `-haru` elder recognizing Lisa as a returning guest (`10:27`–`10:33`) at inhabited fishing pier `沖島漁業会館` (`000623`).
  - **Carpentry Office Couple (`市民` & `主婦`):** Grounded Shiga kindness moving from two seconds of caution (`お客さん……やなさそうやな`) to offering a ride in their **5-door blue SUV/wagon** (`駅まで車で連れてったげる？`), where the husband flatly observes `舌に縫い目あったで` (`12:10`–`12:13`).
  - **Heiwado Staff (`バイト` & `店員`) & Elevator Mother/Daughter:** Bright, dialect-erasing corporate keigo (`HOPアプリ` / `はとっぴー`) contrasting sharply with the elevator mother's realistic silent vigilance (`000811` → scooping her beaming mermaid-doll-holding child onto her hip at `13:29`).
  - **Mermaid Sisters & Past Figures:** Distinct temperaments even in brief flashbacks—lounging tomboyish **Lea** (`レア`, `連れてってやろうか？`), buoyant **Luna** (`ルナ`), regal **Laura** (`ラウラ`), duty-bound **Rosa** (`ローザ`), solemn baritone **Rowan** (`ローワン`, `ララ……愛している`), and dual-register **Prince** (`王子`, gentle carriage guide `04:36`/`12:04` vs. moonlit dagger-pointing betrayer `21:17` `001195`).

---

## 6. Japanese Language & Vocal Performance Findings

1. **Five Colliding Japanese Strata:** (a) Mermaid royal/storybook diction (`お父さま`, `姫君`, `選ばれし`, `立ち去りなさい`); (b) Sea-witch declamation (`お前`, `人魚ども`, `奴ら`); (c) Multigenerational Shiga/Kansai vernacular (`なに してんねん`, `投げてまうし`, `行かなあかんねん`, `思て` [`おもて`], `つれてきいや` [kanji `連れて来いや` Cue 81], `なくしもん？` [kanji `失くし物？` Cue 149], `うっさい！`); (d) Warm local Shiga `-haru` honorifics (`来てくれはんのも`, `どうしはったんですか？`, `迷いはったんやろか`); and (e) Dialect-erasing corporate/synthetic standard Japanese (HAL, Heiwado double-humble `進呈させていただいております`, tinny mermaid doll).
2. **Pragmatic Force Overriding Literal Text:**
   - `03:53` Cue 37 `なに してんねん！` (Mari): Delivered flat, low-volume, and deadpan despite ABEMA's `!`.
   - `10:33` Cue 168 (Lisa `別に……`) vs. `19:25` Cue 282 (Mari `……別に`): Identical minimal lexemes inverted completely by vocal prosody—icy conversational shutout vs. shy, modest warm deflection.
   - `12:03` Cue 191 `車！` (Lara): Sparkling joyous gasp reflecting fairytale lexical mapping (`馬車` carriage), snapped into backseat SUV panic two seconds later.
   - `12:10`–`12:13` Cue 193 `舌に縫い目？ あったで` (Carpentry Husband): Voiced in **flat declarative Kansai prosody** (`舌に縫い目あったで`) rather than uncertain questioning, making the anatomical observation chillingly matter-of-fact.
   - `19:57`–`20:02` Cues 295–296 `私は茉里。大津 茉里` (Mari): Deliberately drops Kansai final particles into clean, direct standard syntax after her subtle wry chuckle (`ふっ`, `19:47`).
   - Address-form arcs: Lara (`おそろしい人間` → `あなた` → yobisute `茉里……`); Mari's `あんた` (`05:37` accusatory → `16:50` breathless panic → `20:54` warm teasing `あんたも変な人魚やろ`); Lara's triple re-voicing of `滋賀` (`11:24` comic dread → `13:39` hollow despair → `21:32` quiet hope).
3. **Adjudicated Audible-vs-ABEMA Subtitle Audit (7 Confirmed Divergences + 1 Borderline Open + 1 Valid Kanji Realization):**
   - **Confirmed (`SUBTITLE_DIVERGENCE_SUSPECTED`, logged in Register):**
     1. Cue 35 (`03:38`, HAL): `TXT` `朝のトレーニング` vs. audible `朝のトレーニングのじ—` (cut off by glass smash).
     2. Over Cues 60–61 (`05:38`–`05:42`, Grace): Uncaptioned `おい！` × 3 overlapping Mari.
     3. Cue 178 (`11:07`, Male Dog Owner): `TXT` `どうしたの！シロー！` vs. audible Kansai `どうしたん！` / `どうした！`.
     4. Cue 185 (`11:48`, Husband A): `TXT` `じゃなさそうやな` vs. audible Kansai `やなさそうやな`.
     5. Cue 190 (`12:00`, Wife A): `TXT` `連れてってあげる？` vs. audible coalesced `連れてったげる？` (minor elision).
     6. Over Cue 195 (`12:16`, Husband A): Uncaptioned male shout `おい！` overlapping Wife A.
     7. Cue 302 (`20:43`, Mari): `TXT` `ペットにしよ思て……` vs. audible prolonged `ペットにしよう思て` (minor vowel-length nuance).
   - **Borderline (`GENUINELY_OPEN`):** Cue 80 (`06:18`, `江万`) `食べへんのー？` vs. slightly nasalized `食べへんのん？`.
   - **Reclassified / Downgraded by Critical Review:** Cue 149 (`09:31`, Mari `失くし物？` voiced `なくしもん？`) = valid kanji reading of Kansai phonology (like Cue 81 `連れて来いや` → `つれてきいや`), not an error; Cue 262 (`17:01`, Mari `何者な—`) downgraded because Lara's interrupting scream masks the final syllable.
   - **Secondary `dialogue_index.csv` Speaker Corrections:** All **13 direct misattributions** (Cues 62, 65, 68, 71, 72, 76, 129, 153, 176, 177, 178, 197, 242 — including `シロ` owned by the Male Dog Owner on screen right!) and **19 blank speakers** (including Cue 273 = Mari, Cues 274–276 = Mari/Lara/Lara) verified and anchored.

---

## 7. Cinematographic, Musical, Editing, & Sound-Design Findings

1. **Five-Tier Lighting & Color Grammar:** Saturated pastel-realist Shiga daylight (`03:40`, `11:05`–`14:07`); subjective purple horror filter (brief stepped cross-fade overlay at `04:06`–`04:07` per `E02_diag9`; instantaneous hard snaps in the church at `05:03`/`05:17`/`05:41`/`05:56`); four distinct flashback color palettes (teal caustic for human/waking past, hot-magenta wash for Rowan's `愛している`, warm bioluminescent pink-indigo for underwater sisters, sepia-gold for Mari's childhood Gon-chan rescue); chiaroscuro + magenta ring-lattice for Okishima (`10:50`, `23:34`); and continuous real-time twilight descent (`14:08`–`20:14`).
2. **Signature Setpieces & Editing:**
   - **Through-the-Aquarium Subjectivity (`07:38`–`08:18`):** Camera moves inside Grace's tank looking down at kneeling Lara through green tint and rising bubbles, visually re-submerging her.
   - **Persistent Broken-Window Continuity (`03:44`, `06:03`, `06:44`, `08:58`, `09:42`, `20:16`):** Jagged shards stay consistently rendered all episode.
   - **149-Second Unbroken Music Silence (`16:28`–`18:56`) & Solo-Piano Thaw (`M-18` at `18:57.0`):** Total score-free runtime `~305 s` (`21.2%`); withholding all music across rescue, wet-lens close-ups, shouting fight, 12-second downpour silence (`17:16`–`17:27`), storm sprint, and lobby cocoa choreography gives `M-18` extraordinary warmth when triggered by warm cocoa.
   - **`38.29s` Locked Pillar-Bisected Master Take (`17:56.49`–`18:34.78`) & `27s` Glass-Reflection Dialogue (`19:19`–`19:45`):** Offscreen vending-machine foley (`18:02`–`18:08`) narrates Mari's purchase; Mari stops **at/left of the central blue pillar (`18:14`–`18:15`) to toss the can** and crosses past the architectural barrier (`18:17`–`18:18`) **only after Lara fumbles**, then completes their first honest dialogue strictly via translucent window reflections until passing car headlights sweep gold across the floor as Mari gives her full name (`19:57`–`20:07`).
   - **Automated `scene_threshold=0.3` Dark-Scene Under-Detection:** Verified in `manifest.csv`/`scene_index.csv` — misses `~22–25` real cuts in `16:25.15`–`17:45.48` (`80.33s` logged as `0` cuts) and `~10–12` real cuts in `20:46.91`–`21:39.51`.
   - **Musical Motifs & OP/ED Polarity:** Twenty-one calibrated cues (`M-01`–`M-21`, `音楽 yuma yamaguchi`), featuring the whimsical wordless female **"la-la-la-la"** chorus (`M-13`/`M-15`, doubling ironically as Heiwado muzak before cutting dead for the mermaid doll at `13:16`–`13:28`), ethereal English-lyric insert ballad (`M-19`, `20:15`–`21:48`), clean photo-matte/analog-film OP (`小出卓史`, `00:56`–`02:25`), impasto gouache ED with a `15.70s` unbroken mirror-gallery tracking shot (`もああん`, `21:54`–`23:23`), and the **coda inversion of the 8-pointed star (`23:58`)** from luminous bell-chime promise (`00:54`, `08:10`, `08:17`, `15:16`) to stationary star engulfed by a descending dark marbled plume + heavy double heartbeat thump (`E02_rev_d2`, `E02_wav6`).
   - **Production-Economy Discipline:** High-craft water/rain/slapstick animation and analog OP work are balanced cleanly with static architectural holds, Ozu-style terminal pillow shots (`18:57`–`19:10`), and held storybook flashback cels.

---

## 8. Independent Specialist Contributions

All three blind specialist reports are preserved intact under `02_Episode_Audits\E02\`:
- **Specialist A — Characterization & Interpersonal Behavior:** [SYL_AV_E02_SPEC_A_CHARACTER.md](SYL_AV_E02_SPEC_A_CHARACTER.md) (`blind_order_achieved: true`; 27 clean 1080p stills; spotted `001351` Lisa's pooling tears, `000580` dark cross + red wrist string, `001164` bare-handed fish eating, exact `18:15`–`18:18` lobby fumble-before-crossing choreography, and elevator mother vigilance).
- **Specialist B — Japanese Language & Vocal Performance:** [SYL_AV_E02_SPEC_B_LANGUAGE.md](SYL_AV_E02_SPEC_B_LANGUAGE.md) (`blind_order_achieved: true`; 10 isolated WAV checks; mapped five colliding Japanese strata, Lisa's temporal vocal split, `別に……` polarity, `19:47` Mari wry chuckle, complete 13-misattribution + 19-blank CSV repair, and subtitle-divergence audit).
- **Specialist C — Audiovisual Form & Directorial Construction:** [SYL_AV_E02_SPEC_C_FORM.md](SYL_AV_E02_SPEC_C_FORM.md) (`blind_order_achieved: true`; full 21-cue music inventory, `149s` centerpiece silence, `38.29s` lobby take, dark-scene `scene_threshold=0.3` audit, through-the-aquarium cinematography, OP/ED formal polarity, and `23:58` star + double heartbeat inversion).

---

## 9. Critical Review & Material Disagreements Adjudication

Full independent adversarial review: [SYL_AV_E02_CRITICAL_REVIEW.md](SYL_AV_E02_CRITICAL_REVIEW.md) (`blind_order_achieved: true`; verified all 4 MP4s, 12 GPU high-fps strips, 15 lossless MKV WAVs, 22 clean 1080p stills, untouched ABEMA SRT, and 4 independently selected non-focal ordinary-life passages).

| Adjudication ID | Disagreement / Error Audited | Involved Drafts | Decisive Primary Evidence | Final Disposition |
| :--- | :--- | :--- | :--- | :--- |
| **E02-ADJ-01 (`D1-A/B`)** | Liquid tears vs. solidifying pearls (`09:14`–`09:24`) + missed `~0.6s` ring flash-cut (`~09:20.5`–`09:21.1`) | Spec B & C (`pearls`) vs. Principal & Spec A (`liquid`); all 4 missed flash-cut | `000548`, `000551`, `E02_diag7`, `E02_rev_d1` (`6 fps`), `E02_wav3` | **`CORRECTED`:** Drops are transparent liquid tears elongating off Lara's wrist (zero clink SFX); `0.63s` cut is a prologue royal-ring flash-cut. |
| **E02-ADJ-02 (`D2`)** | Coda 8-pointed star motion, dark plume, & heartbeat (`23:57`–`24:00`) | Principal & Spec A (`downward streak`) vs. Spec C (`dark tendril + heartbeat`) | `E02_diag8`, `E02_rev_d2` (`12 fps`), `E02_wav6` | **`CONFIRMED` (Spec C) / `CORRECTED` (Princ./Spec A):** Stationary star engulfed from above by dark marbled plume + deep double heartbeat thump. |
| **E02-ADJ-03 (`D3`)** | Lisa's lower-eyelid pooling tears (`23:51.6`) | Spec A (`tears`) vs. Principal & Spec C (`omitted`) | `001351` vs. dry baseline `000632` | **`CONFIRMED` (Visual) / `GENUINELY_OPEN` (Motive):** Clear pooling tears verified; inner motive (sisterly grief vs. obsessive retrieval) kept open. |
| **E02-ADJ-04 (`D4`)** | Cue 273 speaker, `19:47` chuckle, 10 Spec B divergence flags, & Cue 193 prosody | Spec B + all drafts on Cue 193 | `E02_wav1`–`wav5`, 9 reviewer WAVs | **Cue 273 = Mari & `19:47` wry `ふっ` `CONFIRMED`;** Flags 1/2/5/6/7/8/10 `CONFIRMED`; Flag 3 `GENUINELY_OPEN`; Flag 4 `REVISED` (valid kanji reading); Flag 9 `DOWNGRADED` (masked); Cue 193 = flat declarative prosody. |
| **E02-ADJ-05 (`D5` / `ERR-1`)** | CSV speaker fixes, `シロ` ID, royal-ring hand, & English-aid leaks (`NIKOLAI`, `祥弥`/`誠`/`江万`) | Spec A (`left hand`, `シロ`, missed Cues 176–178), Spec B (`Nikolai`), all drafts (unvoiced kanji readings) | `000004`, `000548`, `000660`, `000923`, `001331`, ED credits `22:01`–`22:02`, `E02_rev_wav_dogs` | **`CORRECTED` / `REVISED`:** All 13+19 Spec B speaker fixes adopted; `シロ` = small white dog (older man right); **all royal rings sit on RIGHT middle finger**; purge bare `Nikolai` (use `王子`); tag `Yoshiya`/`Makoto`/`Ema` as `[EN-META READING]`. |
| **E02-ADJ-06 (`D6` / `ERR-2/3`)** | Concrete visual/prop/text slips across drafts | Principal (`silver` cross, `horizontal` stitch, `どうしてくんねん`), Spec A/C (`sedan`), Spec C (`06:03` stitch, `18:14` pillar cross, pure on/off horror switch) | `000580`, `000741`, `001051`, `E02_diag5`, `E02_diag9`, ABEMA Cue 62 | **`CORRECTED`:** Dark matte-metallic cross + left-wrist red string; curved right-edge tongue seam; 5-door blue SUV; Cue 62 `あれ どうしてくれんねん`; Mari crosses pillar at `18:17`–`18:18` *after* fumble; `04:06`–`04:07` uses brief overlay dissolve. |
| **E02-ADJ-07 (`INT-1/2`)** | Premature romantic/motivational/thematic overclaims | Spec B (`romantic reflection`), Principal (`Hyp 2`), Spec C (`spiritual resonance`, Mother-Light tag) | `001208`, `06:03`, `09:49`–`10:07`, `14:25`–`15:29`, `16:28`–`17:45`, `21:50` | **`DOWNGRADED` / `GENUINELY_OPEN`:** Downgrade `"romantic reflection"` to comfort/safety anchor; keep Mari's `10:08`–`16:27` off-screen hours, cross/church meaning, Grace's morality, and Lisa's motive strictly open; tag Mother-Light `CHARACTER_ASSERTION`. |

---

## 10. Claim-Level Reconciliation With the Existing Canonical Corpus (`SYL_EP02_DEEP_READING.md`)

Consulted strictly **post-freeze** (`origin/main` `0b4946733`). Notably, canonical `SYL_EP02_DEEP_READING.md` performed **exceptionally well** on its core structural and character theses despite lacking audio and continuous video—its central framing ("Care Before Comprehension") and all six numbered E02 claims survive intact and are **strengthened** by AV evidence. However, direct audiovisual inspection caught **four concrete factual/chronological errors** in the canonical reading alongside major previously invisible behavioral and formal evidence.

### 10.1 Numbered Claim Reconciliation (`SYL-C0007` – `SYL-C0012`)

| Existing Claim ID | Canonical Formulation Summary | Transition | Calibrated Inspected Interval & Route | Status | AV Evidence Impact, Counterevidence & Proposed Formulation Refinement |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **`SYL-C0007`** | Mari's care is first established as costly practical action with boundaries, before either girl names friendship or another emotional category. | **`STRENGTHEN`** | `03:54`–`10:08`, `16:28`–`21:52` (`CAV` + `001051`–`001134` + `wav5`) | `ANCHORED` | Strongly reinforced by `149s` music-free centerpiece, `38.29s` pillar-bisected master take (Mari crossing *only after* fumble), silent pull-tab & sipping demo, modest `……別に`, wry `ふっ`, dialect-stripped `大津茉里`, and `うっさい！` boundary. **Refine supporting prose:** remove claim that Mari "chases after Lara only after resisting Grace's order" (off-screen `10:08`–`16:27` motive remains `GENUINELY_OPEN`). |
| **`SYL-C0008`** | Lara experiences modern Shiga primarily as illegible rather than uniformly hostile; comedy arises when local procedures cannot recognize radical dislocation. | **`STRENGTHEN`** | `11:05`–`13:34` (`CAV` + `wav4` + `000741`–`000817`) | `ANCHORED` | Powerfully reinforced by the five colliding Japanese strata (warm local Shiga `-haru` hospitality of carpentry couple vs. dialect-erasing corporate double-humble Heiwado HOP keigo + `"la-la-la"` muzak dropping dead for the tinny plastic mermaid doll + `車！` carriage-vs-SUV mismatch + elevator mother's quiet realistic vigilance). **Refine detail:** remove `"a police box"` from Lara's physical encounters (`交番` is only mentioned verbally by the carpentry wife at `12:07`). |
| **`SYL-C0009`** | The royal search for true love is dynastic labor: a chosen princess is expected to generate the light that sustains the castle (`CHARACTER_ASSERTION`). | **`STRENGTHEN`** | `00:00`–`00:45`, `14:25`–`15:35` (`CAV` + `000004`, `000005`, `000923`) | `ANCHORED` | Vocal warmth and gentle tactile intimacy (Lisa placing her palm on young Lara's chest, clasping right-hand rings, cheek-to-cheek laughter braided against Lara's frantic `ない！`) dramatically heighten the tension between genuine familial warmth and imposed collective utility. Strictly retain `CHARACTER_ASSERTION` (mechanism unverified). |
| **`SYL-C0010`** | Grace intensifies Lara's self-blame by asserting a contested causal chain and making family rescue an exclusive princess duty (strengthens `SYL-C0003`). | **`STRENGTHEN`** | `06:38`–`10:08`, `21:05`–`21:27` (`CAV` + `wav3`) | `ANCHORED` | Through-the-aquarium inside-tank POV (`07:38`–`08:18`) visually re-submerges kneeling Lara under Grace's oceanic authority, while zero-beat smart-speaker cancellation (`ヘイ ハル 取消`) and panicked begging (`頼む！茉里！`) expose Grace's fragile power asymmetry on land. Preserve nocturnal softened `フン……私は逃げたままでもよかったがな` as counterevidence against flat villainization. |
| **`SYL-C0011`** | Lara's ring functions as portable identity, family, and imagined route home; its loss exposes the new body's inability to return to the sea. | **`STRENGTHEN`** | `00:04`–`00:08`, `09:14`–`09:42`, `14:15`–`16:27`, `20:08`, `21:42` (`CAV` + `diag7`/`rev_d1` + `000004`/`000548`/`001208`) | `ANCHORED` | Deepened by verified right-middle-finger ring continuity, the newly discovered `~0.6s` prologue ring flash-cut (`~09:20.5`–`09:21.1`) when liquid tears strike Lara's bare right hand, tragic ringed-vs-bare hand match cuts (`14:45`→`14:46`, `15:29`→`15:30`), underwater low-pass pressurization, and Lara's comfort-object transfer onto the **empty Cheerio cocoa can** (`001208`). |
| **`SYL-C0012`** | Lisa is a loving but politically unreadable seeker whose ring responds to Lara and who identifies her as the chosen special princess. | **`STRENGTHEN`** | `10:19`–`11:04`, `14:25`–`15:35`, `23:24`–`24:00` (`CAV` + `diag8`/`rev_d2` + `wav6` + `000632`/`000660`/`001331`/`001351`) | `ANCHORED` | Substantially sharpened by Lisa's chilling vocal split (velvety flashback sister vs. icy non-accommodating `別に……` on Okishima), **verified pooling lower-lid tears (`001351` vs. dry `000632`)**, and the **coda dark-plume star + heavy double heartbeat thump (`23:58`)**. Keep political/moral valence `GENUINELY_OPEN`. |

### 10.2 Concrete Canonical Reconstruction & Scene-Map Corrections (`REVISE`)

| Locator in `SYL_EP02_DEEP_READING.md` | Canonical Text (Erroneous / Imprecise) | Transition | Verified Primary AV Correction |
| :--- | :--- | :---: | :--- |
| Lines 35, 43, 56 | Calls the Lake Biwa island **`Okinoshima`** | **`REVISE`** | Actual real-world Lake Biwa island shown onscreen (`10:26`, `23:25` `沖島`; `000623` `沖島漁業会館`; ferry `おきしま`) is **`Okishima`** (`沖島`). |
| Line 43 | *"Lara asks whether true love can be found in Shiga. **Mari calls them home and cuts off Lara's renewed question.**"* | **`REVISE`** | Chronological/spatial misreading from text-only lane: they are **already home in bed**. Cue 320 (`帰るで`, `21:39`–`21:41`) is **Lara's silent memory flashback** of wet-haired Mari at the waiting room while Lara hugs the empty cocoa can (`001208`, `21:42`); Mari cuts off Lara's renewed `ねえ 魔女さま` (`21:48`) by yanking open the green privacy curtain and shouting **`うっさい！`** (`21:50`, Cue 322). |
| Line 73 | *"She chases after Lara only after resisting Grace's order"* | **`REVISE`** | Unwarranted off-screen causal claim: E02 omits `10:08`–`16:27`; Mari arrives at the lakeside promenade in uniform carrying gym bag and gloves, so deliberate search vs. routine training-route proximity is strictly **`GENUINELY_OPEN`**. |
| Line 37 | *"frightened by dogs, traffic, cars, strangers, **a police box**, automated retail..."* | **`REVISE`** | Lara never physically visits or sees a police box; the carpentry wife only *mentions* `駅前の交番聞いてみよか` (`12:07`, Cue 192) inside the SUV before Lara bolts. |
| Scene Map lines 50–53, 62–63 | `S02` `00:48–02:36`, `S04` `03:56–05:04` (claims Grace fish reveal), `S05` `05:04–06:00` (claims household), `S14` `21:53–23:42` | **`REVISE`** | Calibrated true AV boundaries: OP `00:56`–`02:25`; Grace fish reveal `05:16`–`05:35`; Ōtsu household breakfast `06:04`–`06:37`; ED `21:54`–`23:23`; Post-Credit Coda `23:24`–`24:00` (including `沖島`/`その湖底`/sunken palace/floodgates `23:24`–`23:41`). |

---

## 11. Previously Undocumented Findings (New Findings Summary — E02)

*(Full entries mirrored in `03_Provisional_Ledgers\SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md` as `SYL-AV-NF-011` through `SYL-AV-NF-020`.)*

1. **`SYL-AV-NF-011` — Somatic Stitch-Mark Parallel (`000741` ↔ `001345`):** Lara's curved/diagonal black-stitched right tongue margin (`03:13`, `04:09`, `12:12`, flatly remarked on by the carpentry husband at Cue 193 — omitted from EN aid) visually parallels three perpendicular black cross-stitches peeking beneath Kōta's black mask on his left cheek (`23:46`).
2. **`SYL-AV-NF-012` — 149-Second Music-Free Centerpiece (`16:28`–`18:56`), `38.29s` Pillar-Bisected Master Take (`17:56.49`–`18:34.78`), & Step-by-Step Wordless Cocoa Ritual:** Mari stops at the left edge of the central pillar to toss the can (`18:15`), crosses the architectural barrier *only after* Lara fumbles (`18:17`–`18:18`), opens the pull-tab, and models sipping; solo piano `M-18` enters on the exact second (`18:57.0`) Lara tastes warm cocoa, followed by `27s` of window-reflection dialogue (`19:19`–`19:45`), Mari's wry uncaptioned `ふっ` chuckle (`19:47`), and headlight-lit full-name sincerity (`19:57`).
3. **`SYL-AV-NF-013` — Empty Cheerio Cocoa Can Comfort Object (`21:42`, `001208`) & Bare-Handed Whole-Fish Eating (`20:33`, `001164`):** Unmentioned in canonical E02; marks Lara's tactile pivot from lost ring to warm terrestrial refuge alongside her endearing surface-world table naiveté.
4. **`SYL-AV-NF-014` — Lisa's Pooling Lower-Eyelid Tears (`23:51.6`, `001351`) & Stationary Coda Star Engulfed by Dark Marbled Plume + Heavy Double Heartbeat Thump (`23:58`):** Verified against dry daytime baseline `000632` and `12 fps` + lossless WAV (`E02_rev_d2`, `E02_wav6`), inverting the episode's central starlight-and-bell motif.
5. **`SYL-AV-NF-015` — Sub-Second Prologue Royal-Ring Flash-Cut (`~09:20.5`–`09:21.1`) & Right-Middle-Finger Ring Rule:** Verified `~0.6s` cut linking liquid tears on Lara's bare right hand to her missing ring (also refuting the mermaid-pearl folklore trap); all royal rings worn by Lara and Lisa sit on the **right middle finger**.
6. **`SYL-AV-NF-016` — Mari's Scaly-Legs Flashback (`10:00`, `E02_ref_scaly_legs_10m00.jpg`):** Directly shows Mari saw Lara's viscous red scaly legs transitioning on the pavement the night before, accounting for Mari's `人魚やのに` knowledge at `16:58`.
7. **`SYL-AV-NF-017` — Mari's Unexplained Personal Continuity Motifs (`000580`, `001164`, `001172`, `06:03`, `E02_diag4`):** Identical dark pewter/charcoal matte-metallic cross pendant worn since childhood, left-wrist thin red string bracelet, bedroom wall calendar showing `25`, and Ōtsu house situated immediately next door to the wooden chapel (`GENUINELY_OPEN`).
8. **`SYL-AV-NF-018` — Five-Strata Japanese Sociolinguistic Architecture, `別に……` Prosodic Polarity, & `Cue 193` Flat Declarative Delivery:** Acoustic proof that local Shiga `-haru` hospitality, corporate dialect-erasing HOP keigo, and identical lexemes (`10:33` icy Lisa vs. `19:25` modest warm Mari) carry structural characterization invisible to text alone.
9. **`SYL-AV-NF-019` — Seven Confirmed Audible-vs-ABEMA Subtitle Divergences + 13 CSV Speaker Misattributions + 19 Blank Resolutions + Unvoiced Kanji `[EN-META READING]` Discipline (`祥弥`/`誠`/`江万`).**
10. **`SYL-AV-NF-020` — Automated `scene_threshold=0.3` Dark-Scene Blindspot (`16:25`–`17:45`, `80.33s` / `0` logged cuts vs. `~22–25` real cuts) & OP/ED Formal Polarity + "La-La-La" Leitmotif.**

---

## 12. Updated Longitudinal Ledger State

All seven provisional longitudinal ledgers (`SYL_AV_LEDGER_01` through `SYL_AV_LEDGER_07`) and `SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md` under `03_Provisional_Ledgers\` are synchronized with E02 adjudicated findings immediately upon closing this audit.

---

## 13. Outstanding Evidence Obligations & E02 Debt Disposition

| Debt ID | E02 Assigned Scope (`SYL_DEBTS_E02_FILTERED.md`) | E02 Audit Disposition | Justification & Residual Scope |
| :--- | :--- | :---: | :--- |
| **`SYL-D0001`** | `05:04`–`06:00`, `07:37`–`09:24`, `16:34`–`20:18`, `21:05`–`21:53` | **`PROVISIONALLY_SATISFIED` (E02 Slice)** | All four intervals + full `00:00`–`24:01` directly audited across Principal, Spec A/B/C, and Critical Reviewer via stereo `CONTINUOUS_AV` + 15 lossless MKV WAV extracts, preserving uncertainties and counterreadings. Series-wide debt remains `OPEN` pending E03–E12. |
| **`SYL-D0002`** | Window escape `03:10`–`03:56`, city hazards `11:29`–`14:12`, lake entry/rescue `15:59`–`17:42`, ring/light `10:39`–`11:29` & `23:42`–`24:00` | **`PROVISIONALLY_SATISFIED` (E02 Slice)** | All five intervals inspected via `1.0 fps` `CONTINUOUS_AV` + 12 high-fps (`2–12 fps`) GPU diagnostic strips + 22 clean 1080p stills. Remaining sub-second `1.0 fps` bounds on slapstick roof/hedge impacts (`04:13`–`04:17`, `11:19`–`11:20`) and rapid OP/ED flashes (`01:21`–`01:55`, `22:43`) are explicitly documented and non-load-bearing for E02 claims. Series-wide debt remains `OPEN` pending E03–E12. |
| **`SYL-D0003`** | Cues `1–15` (`役目`), `108–118` (`お前のせい`), `221–239` (`使命`), `279–298` (`別に`), `323–327` (`愛するララ`) | **`PROVISIONALLY_SATISFIED` (E02 Slice)** | Untouched ABEMA Japanese caption witness recovered and SHA-256 verified (**0 text diffs** vs. aligned derivative across all 327 cues; constant offset only), and all five disputed cue ranges directly auditioned against stereo/lossless audio. Seven minor/overlapping audible divergences + one borderline nasal particle (`Cue 80`) are routed in `SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md` for integrator disposition. Series-wide debt remains `OPEN` pending E03–E12. |

**Open E02 Tracking Questions Carried Forward to E03+:**
1. Origin and mechanism of the shared somatic stitch motif (Lara's right-edge tongue seam `000741` ↔ Kōta's left-cheek seam `001345`).
2. Origin and meaning of Mari's dark matte-metallic cross pendant (`000580`/`001172`), left-wrist red string bracelet (`000580`/`001164`), and adjacent wooden chapel (`06:03`).
3. Objective validity vs. doctrinal framing of Lisa/Luna's Mother-Light myth (`CHARACTER_ASSERTION`) and the cause of the sea palace's loss of light.
4. Political/emotional valence of Lisa's tear-rimmed smile (`001351`) and the dark marbled plume engulfing the coda star (`23:58`).
5. Resolution of whether Mari's E02 lakeside rescue (`16:28`) was deliberate search or routine proximity, and how the newly established household refuge evolves in E03.

---

## 14. Durable Completion & Recovery Checkpoint Receipt

- **Episode 02 Gate Checklist:**
  - [x] Principal full-episode continuous AV inspection complete (`00:00`–`24:01`) and frozen prior to specialist/corpus reads (`SYL_AV_E02_OBSERVATION_LOG_FROZEN.md`).
  - [x] Independent blind Specialists A, B, and C completed and preserved (`SYL_AV_E02_SPEC_{A,B,C}_*.md`); all specialist subagents cleanly terminated.
  - [x] Independent blind Critical Reviewer completed (`SYL_AV_E02_CRITICAL_REVIEW.md`, 4 non-focal passages + 15 WAVs + 12 high-fps strips + 22 clean stills); reviewer cleanly terminated.
  - [x] Post-freeze claim-level reconciliation against `SYL_EP02_DEEP_READING.md` and `SYL_DEBTS_E02_FILTERED.md` complete without mutating canonical Git files.
  - [x] Ready for immediate ledger sync (`LEDGER_01`–`07`, Register, `PROGRESS_AND_RECOVERY_CHECKPOINT.md`) and chronological transition to **Episode 03 (`第3話 目、そらしたら負け`)**.
