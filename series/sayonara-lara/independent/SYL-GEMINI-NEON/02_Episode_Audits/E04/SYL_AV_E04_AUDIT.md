---
title: "Sayonara Lara Episode 04 — Integrated Independent Audiovisual Audit"
artifact_id: SYL_AV_E04_AUDIT
artifact_type: episode_audiovisual_audit
series: Sayonara Lara
episode: E04
episode_title_jp: "第4話 姫と王子"
repository_basis_commit: "0b4946733f1fafdf009e85b3d6b41b48ed8df615"
principal_analyst: "Gemini 4 Neon (XHigh)"
blind_order_achieved: true
stage_state: PROVISIONAL_EPISODE_COMPLETE
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# *Sayonara Lara* (`さよならララ`) — Episode 04 (`第4話 姫と王子`)
## Integrated Independent Audiovisual Audit

---

## 1. Source Identity, Calibration & Capability Receipt

- **Read-Only Source Video (`SYL-B04`):** `[external-primary-source-root]\source_media\[SubsPlease] Sayonara Lara - 04 (1080p) [FC189C9E].mkv` (`1440.078 s`, 1920×1080 H.264 23.976 fps, 44.1 kHz stereo AAC `jpn`, SHA-256 `5b1fa5957ebc58e172c397b5ec29ae86577e0bda31c7d2822b7910d63afd3101`).
- **Untouched ABEMA Japanese CC Witness (`SYL-D0003` Primary Text Layer):** `[external-primary-source-root]\japanese_subtitles\さよならララ.S01E04.姫と王子.WEBRip.ABEMA.ja[cc].srt` (416 cues, SHA-256 `ea582af23ee47b24f88ae867753988b54354457ba1f85670e6e985d3d7f08fde`, verified **0 normalized text diffs** against aligned derivative `721eb2b9...`).
- **Bundle & Index Witnesses:** `SL_ep04_screenshots\` (713 native 1080p stills, `manifest.csv`, `scene_index.csv` [10 mechanical blocks], `dialogue_index.csv` [416 rows; all 416 `speaker` cells blank; 28 `SIGN` collisions, 13 `<BLANK>` rows, 13 verified wrong-speaker swaps]).
- **Timeline Calibration (`timestamp_calibration_baseline.json`):** MKV/bundle aligned `0.000 s` citation clock (`abema_to_mkv` constant offset `-0.174 s`, onset MAD `0.017 s`, three-window offsets `[-0.148, -0.183, -0.208] s`, no drift correction required; navigation tolerance `±0.5 s`).
- **Verified Multi-Agent Topology & Capability Route:**
  - **Hardware Backend:** NVIDIA RTX 3080 Ti NVDEC (`-hwaccel cuda`) for all video decoding/frame strips; lossless `-vn -acodec pcm_s16le` extraction for targeted audio audition.
  - **Principal Analyst (`Gemini 4 Neon`):** Directly inspected all 4 continuous AV segments (`E04_seg1`–`E04_seg4`, `00:00`–`24:01`, `1.0 fps` video + continuous stereo audio), 6 GPU high-fps strips (`E04_diag1`–`E04_diag6`), 6 GPU 1080p stills (`E04_ref_*`), 6 lossless WAVs (`E04_wav1`–`E04_wav6`), untouched ABEMA SRT (416 cues), and post-review key `rev_check_` proof frames. Sealed `SYL_AV_E04_OBSERVATION_LOG_FROZEN.md` (`blind_order_achieved: true`) prior to reading any specialist report or canonical corpus artifact.
  - **Three Independent Blind Specialists (`Model: "inherit"`, `blind_order_achieved: true`):**
    - Specialist A (`av-specialist-character`, `SYL_AV_E04_SPEC_A_CHARACTER.md`): 4 segments + 39 native 1080p bundle stills + SRT + CSVs.
    - Specialist B (`av-specialist-language`, `SYL_AV_E04_SPEC_B_LANGUAGE.md`): 4 segments + 28 lossless MKV PCM WAVs (`specB_01`–`specB_15z2`) + 9 GPU 1080p stills + deterministic SRT/CSV audit.
    - Specialist C (`av-specialist-form`, `SYL_AV_E04_SPEC_C_FORM.md`): 4 segments + complete `manifest.csv`/`scene_index.csv` audit + 22 targeted 1080p stills + 17-cue music / 16-interval silence map.
  - **Independent Blind Critical Reviewer (`av-critical-reviewer`, `Model: "inherit"`, `blind_order_achieved: true`, `SYL_AV_E04_CRITICAL_REVIEW.md`):** Directly inspected all 4 segments, full untouched SRT, 14 lossless WAVs (`3` fresh `rev_check_` + `8` Spec B + `3` Principal), 6 new GPU high-fps strips up to `12 fps` (`rev_check_D2/D3/D5/D7/D8`), and 40+ native 1080p stills/crops (including 13 `rev_check_NF1`–`NF5` ordinary-life stills).
- **ED Cast & Naming Grounding (`20:56` `E04_ref_ed_cast_20m56.jpg` + primary JP audio; zero ear-ID of voice actors):**
  - **Voiced in E04 JP Audio:** `ララ`, `まり` (`茉里` ED), `リサ`, `コータ` (explicit alias `今はコータと名乗っています`), `よしや` (`祥弥` ED) + surname `大津` (`#151`), `米原ひめか` (`まいばら ひめか`, `#161`), `守山央士` (`もりやま おうじ`, `#144`/`#160` + phone furigana `09:07`), off-card father **`ローワン`** (`#369`).
  - **ED-Credited Roles Unvoiced by Personal Name in E04:** `グレイス` (referred to only as `魔女め` `#099`; CSV `GON (GRACE)` = `[EN-META]`), `王子` (CSV `NIKOLAI` = `[EN-META — NOT IN E04 JP]`), `大臣`, `教師` (CSV `MIZUGUCHI` = `[EN-META — NOT IN E04 JP]`), `女子学生` (×3), `テレビ俳優` (×4).

---

## 2. Verified Audiovisual Coverage & Resolution Boundaries

- **Full-Episode Continuous AV Coverage:** `00:00`–`24:01` (`100.0%`, `0.0 s` uninspected), encompassing Cold Open (`00:00`–`00:59`), OP (`01:00`–`02:29`, `[PROD/OP]`), Main Narrative (`02:30`–`20:49`), ED (`20:50`–`22:18`, `[PROD/ED]`), and Post-Credits Epilogue + Coda (`22:19`–`24:00`).
- **Targeted High-FPS (`2–12 fps`) & Native 1080p Escalations:** `00:06.5`–`00:08.8` (`FLMS Channel` UI & snoring), `02:29`–`02:40` (desk/calendar/windowsill), `03:58`–`04:06` (scissors & tongue suture), `04:19`–`04:37` (Keihan fare board & commuter glance), `05:07`–`05:13` (sky monolith), `06:04.5` (boxing whiteboard), `06:44` (Lisa rearview mirror eye), `08:52`–`09:00` (`#153`/`#156` lip-sync), `13:05.0`–`13:08.5` (`12 fps` jump-rope & Starlight #1), `13:13`–`13:51` (living room vs. night bedroom), `14:25`–`14:42` (underwater ring & molten finger-claws), `16:26`–`16:38` (Prince sword flashback & tongue suture), `18:14.0`–`18:17.0` (`12 fps` Starlight #2 tear-rim ignition), `18:45` (joyful 3-tick tongue suture), `18:56`–`19:43` (HEIWADO banners/tanuki/gachapon), `23:01` (Lisa phone ECU & chain-link fence), `23:21`–`23:26` (Mari eye-touch gesture), `23:36`–`23:58` (joyful grin suture, left-ring-finger olive-green ring, wing-mirror surveillance, horn slam).
- **Resolution Boundaries Preserved:** Outside escalated strips, continuous video was sampled at `1.0 fps` (sub-second `OP`/`ED` cuts, `02:57`–`03:10` whip-swish smears, `05:38`–`05:58` slapstick yank, and `19:36`–`19:52` wheel rotation cadence remain bounded at `1.0 fps` unless escalated).

---

## 3. Reconciled Observation Summary & Sealed Frozen-Log Errata

Per audit governance, `SYL_AV_E04_OBSERVATION_LOG_FROZEN.md` remains untouched and sealed as historical pre-review record. Direct Critical Review verification (`SYL_AV_E04_CRITICAL_REVIEW.md`, patches **`P1`–`P14`**) established the following mandatory corrections to Principal's frozen log and sibling drafts—all integrated into Sections 4–12 and Provisional Ledgers `01`–`07`:

1. **`P1` (`D1a`):** Cold-open streaming UI brand (`00:06.5`, `rev_check_D1_logo_crop.jpg`) is **`FLMS Channel`** (`F-L-M-S`), revising both Principal (`ELMS Channel`) and Spec C (`FILMS Channel`).
2. **`P2` (`D1b`):** Cue `#003` (`00:08` `ぐ〜〜〜`) is **祥弥 (Yoshiya) snoring on the sofa** (upholding Principal/Spec A; revising Spec B's *"Lara's stomach growl"*).
3. **`P3`–`P5` (`D2`):** Cue `#153` (`08:53`) is spoken by **守山央士 (Ōji)** as audible **`ほな 行くわ`** (HIGH-severity ABEMA SRT corruption `まな 行くわ`; revising Principal's *"girls wave goodbye"* & CSV `HIMEKA`). Cue `#156` (`08:58` `……あなた……`) is confirmed **米原ひめか (`HIMEKA`)** via 1080p lip-sync (`Lara's mouth stays shut` until `#157`; revising Spec B & lowering confirmed `dialogue_index.csv` wrong-speaker swaps from `14` → **`13`**). Cue `#339` (`18:44` `あぁ……！`) is **Lara** (revising CSV `HIMEKA`). Cue `#342` (`18:49` `ふふっ`) is **Lara & Himeka overlapping giggles** (upholding Spec A; revising Spec B solo Lara).
4. **`P6`–`P7` (`D3` & `D5`):** At `13:05.9`–`13:06.745` (`12 fps` `rev_check_D3_jumprope_star1_strip.jpg`), Mari's sneakers **clear the white jump rope cleanly and rise upward into mid-air**, hard-cutting to black at `13:06.745` while **still airborne** after an uncaptioned `あっ` (`~13:06.5`, speaker `RETAIN_OPEN`)—revising Principal (*"stumble/catch"*) AND Spec A/C (*"dead-stop landing"*). Starlight #1 (`13:06.745`–`13:07.83`) **does** contract through a **vivid pink/magenta core (`13:07.67`–`13:07.75`)** synced to a **heartbeat sub-bass thump (`ドクン`)** (revising Principal's *"no pink core"*). Starlight #2 (`18:15.220`–`18:16.42`, `12 fps` `rev_check_D5_star2_strip.jpg`) ignites directly on **Lara's glistening right lower tear-rim (`000963`)**, blooms to 8 points, and contracts through **cyan-blue (`18:16.17`) → emerald-green (`18:16.25`)** synced to a **crystalline chime (`シャラーン`)**.
5. **`P8` (`D4`):** `13:09`–`13:50` TV melodrama binge takes place during **bright daytime/afternoon in the Ōtsu living room on the green sofa** (sunlit dining room at `13:34.5`; night bedroom begins only at `13:51`), correcting Principal's *"Mari's room at night ... at her desk."* Sunlit wall clock (`13:31`, `~9:02`) retained as probable stopped background-art prop (`RETAIN_OPEN`).
6. **`P9` (`D6`):** Integrated `000865` (`16:26` Blonde Prince pointing a **drawn bell-guard sword** at Lara's exposed crimson mermaid tail), `000773` (`14:25` gold-banded oval red-stone ring on Lara's clasped left hand), verified **4 tongue-suture appearances** (`04:02` = **3** ticks, `16:38` = **2** visible ticks [revising Spec A's `3`], **`18:45` `001001` = 3 ticks** [proving permanent on-model anatomy], `23:36` = **3** ticks), webbed fin-ears on all 4 merfolk (**Lara, Sea Witch/Grace, Kōta `000371`, Lisa**), and corrected Principal's `06:44` mirror eye from *"right iris"* → **anatomical left eye**.
7. **`P10` (`D7`):** At `23:23`–`23:24` (`rev_check_D7_eyetouch_23m24s0.jpg`), Mari stands at arm's length and taps beneath **her own right eye** (`目 腫れてんで`), never touching Lara's cheek (revising Principal; upholding Spec A).
8. **`P11`–`P14` (`D8`–`D9`, `NF1`–`NF5`):** Verified `#396` (`23:01.51`) instantaneous telephone bandpass drop synced to Lisa ECU beside the **exact dark-purple chain-link fence** later surrounding her car; verified uncaptioned teeth-clenched distress vocalization (`~23:54.2`) before the sustained horn (`~23:54.9`–`~23:57.8`); nuanced lot ID to **small 3-space fenced roadside lot** beside the `石山商店街振興組合 平和堂` streetlamp across from the park; verified olive-green ring on Lisa's **left ring finger (`薬指`)**; stripped E01–E03 blind carry-overs from E04-internal observation wording (`1792`, E03 timestamps, unbranded `02:33` windowsill flower cup); corrected `18:56.5` HEIWADO banner to **`大謝恩祭 / HOP 会員様価格 / 6/7(月)まで`** (`+ 7月30 / 50 HOP ポイント`) and `19:42.5` gachapon to **`琵琶湖コレクション 400円`**; preserved `06:04.5` boxing whiteboard (**`めざせ 滋賀大会 優勝!!! / 明日 選抜テスト!!`**), `04:19.5` **`京阪電車 大津線運賃表`**, and `09:22.5` **`保健だより 5月`**.

---

## 4. Substantive Episode-Level Audiovisual Analytical Reading

Episode 04 (`第4話 姫と王子`, set across `2026 令和 5月13日 水曜` → `5月14日 木曜` → `5月15日 金曜`) shifts *Sayonara Lara* from survival-and-crisis plotting into **everyday Shiga teenage realism**, systematically contrasting mediated fairy-tale scripts (`FLMS Channel` romances, homophonic names `王子`/`央士` and `姫`/`ひめか`) against unglamorous, nuanced human relationships—only to rupture Lara's newly earned domestic peace with the series' sharpest acoustic-and-spatial betrayal in the final three minutes.

### 4.1 The Two Halves of Silence: Coerced Mutilation vs. Protective Avoidance
Audiovisual analysis reveals that E04 is structured around a deep somatic and acoustic parallel between **Lara's forcibly severed voice** and **Himeka's self-imposed silence**:
- Grace's opening threat (`03:55`–`04:05`, `舌をちょん切られたくなければな`) is not merely rhetorical: a molten-orange scissor-blade flash and crisp metallic snip (`E04_wav1`) drop Lara into a **`4.94 s` frozen paralysis (`#051`→`#052`)** as an intrusive ECU displays her **3-tick horizontal tongue suture (`04:02.5`)**. Later, the underwater nightmare (`14:15`–`14:40`) bathes Grace's patronizing `なあに 時が経てば……また返してやるさ / いつかな` in cavernous submerged reverb before Grace's own left fingers elongate into molten shear-blades that snap shut (`14:39.5`) straight into Lara's silent tear and aching solo piano (`M14`, `14:40`). Crucially, lossless audio in the carriage flashback (`15:25`–`15:32`) captures **`7.11 s` of uncaptioned voiceless air-only breath attempts** as Lara tries and fails to tell the Blonde Prince her name—followed by `16:26` (`000865`), where the Prince points a **drawn bell-guard sword** straight at Lara's exposed crimson mermaid tail.
- Himeka's silence (`ずっと今みたいに 仲良い関係でおれたらいいねん`) is voluntary but equally precarious—visualized by her **pink chin-mask (`顎マスク`)** pulled up over her nose and eyes as literal emotional armor the single moment she admits `やっぱり……央士のこと……好きやわ……` (`12:53`–`13:01`, `000701`), and scored solely by **56 seconds of Mari's rhythmic diegetic jump-rope thwacks (`U11`)**.
- Directing refuses melodrama at every real emotional hinge: whereas Lara's daytime living-room TV binge (`U12`, `13:09`–`13:50`) drowns in syrupy diegetic strings (while Mari deadpans `しょうもな`), Himeka's actual sunset rooftop rejection by Ōji (`17:22`–`17:36`, `U14`) plays in **stark, unscored evening wind**—followed `0.06 s` later by an ironic smash-cut into **Lara** bawling uncontrollably while tear-holding Himeka comforts her (`泣いてんの あんたやん`, `17:47`).

### 4.2 Paired Chromatic Starlights as Audiovisual Polarity (`13:07` vs. `18:15`)
High-fps `12 fps` GPU verification (`D3`, `D5`) uncovered a major structural pairing completely absent from static-caption analysis:
- **Starlight #1 (`13:06.745`–`13:07.83`):** Follows Himeka's masked confession of unrequited love (`好きやわ……`) and Mari's airborne jump-rope hard cut (`13:06.745`) → solid-black 4-point cyan spark → 8-point white chromatic star → **vivid pink/magenta contraction (`13:07.67`–`13:07.75`)** + **heartbeat sub-bass thump (`ドクン`)**.
- **Starlight #2 (`18:15.220`–`18:16.42`):** Follows Himeka's tearful forward-looking resilience (`あいつだけが王子さまちゃうしな / 新しい王子に出会えんのが今から楽しみやっ`) → sparks directly on **Lara's glistening right lower tear-rim (`000963`)** → 8-point white chromatic star → **cyan-blue (`18:16.17`) → emerald-green (`18:16.25`) contraction** + **radiant crystalline chime (`シャラーン`)**.
- Crucially, **both E04 Starlights trigger around Himeka's emotional honesty milestones witnessed by Lara**—proving longitudinally that Starlight punctuation responds to Lara's affective absorption of human emotional truth broadly, not solely to Lara–Mari interactions (while leaving exact metaphysical mechanics `GENUINELY_OPEN`).

### 4.3 From Mediated `姫`/`王子` to Named `友達`—and Lisa's Acoustic & Spatial Ambush
Mari's **`12.71 s` silence (`18:31`–`18:44`)** after Himeka's gentle nudge (`……友達 でしょ？`) resolves in a remarkably soft, non-clipped **`うん`** (`18:43.65`), unlocking Lara's radiant gasp (`#339`, visibly displaying her permanent on-model 3-tick tongue suture at `18:45`), collaborative HEIWADO shopping (`クマノミ`/`お好み`, `任せて!` redeemed from Grace's coercion into Mari's trusting `じゃ……たのもかな`), and Mari's warmest unguarded smile of the episode (`23:30`, `001248`). Yet the episode simultaneously constructs a chilling parallel thriller: three dark cuts of a **spinning alloy BMW wheel braking (`19:36`, `19:41`, `19:48`)** slice across Lara's joyful HEIWADO checkout, culminating in Kōta's courtly kneel (`今はコータと名乗っています`) and Lisa's phone call. At **`23:01.51` (`#396`)**, on the lone alienating katakana loanword **`特別なプリンセスである あなたに`**, the telephone bandpass EQ **vanishes instantaneously into dry close-mic presence** over an ECU of Lisa beside the **exact dark-purple chain-link fence** surrounding her parked car (`23:01.8`, `rev_check_D8_call_23m01s8.jpg`)—quietly exposing her `とても遠い所に居るの……` (`#392`) lie 37 seconds before the coda hard-cuts (`23:37.7`) from Lara's beaming sutured-tongue grin (`23:36`) into `M17b`'s dissonant tritone chill, passenger wing-mirror surveillance (`23:45`–`23:50`), a teeth-clenched uncaptioned distress sound (`~23:54.2`), and a **sustained piercing car-horn slam (`~23:54.9`–`~23:57.8`)** sheared dead onto flat cobalt-blue `つづく` (`23:58`).

---

## 5. Character & Relationship Findings

### 5.1 Lara (`ララ`)
- **Permanent Somatic Continuity:** Verified **four** tongue-suture sightings in E04 (`04:02` = 3 ticks, `16:38` = 2 visible ticks, **`18:45` `001001` = 3 ticks**, `23:36` = 3 ticks) proving the curved horizontal seam with 3 cross-ticks is permanent on-model anatomy rather than trauma-only imagery, alongside webbed fin-ears (`04:02`, `000963`, `23:36`) and bare present-day hands contrasting with her past-life oval red-stone ring (`000773`, `14:25`).
- **Practical Competence & Social Porosity:** After 3 weeks on land (`2026 令和 5月13日`), Lara learns through hyper-literal media absorption (`FLMS Channel` sobbing over absurd camp melodramas) and rule-lawyering (`で 出たのは窓からよ！`, `11:23`), yet shows genuine autonomy: authoritative oyster freshness judgment (`だめ`→`最高よ`), eager solo grocery checkout with Mari's green wallet and yellow `HOP` card (`19:37`–`19:40`), and adopting Kansai phrasing (`『あいつだけが王子様ちゃう』……`, `#343`).
- **Trauma Projection vs. Genuine Empathy:** Her rooftop dark drop (`……そんなの無理よ / いつか必ず終わりがくるの……絶対`, `11:04`–`11:10`) and boxing-porch plea (`あなたはまだ……それが……できるんだからっ`, `16:38`) interweave projection of her own silenced rupture (`000865` drawn sword) with unguarded empathy (`17:37` sympathetic bawling).

### 5.2 Mari Ōtsu (`大津 茉里`)
- **Independent Athletic Stakes (`NF3` Catch):** Boxing clubroom whiteboard (`06:04.5`, `rev_check_NF3_club_board_06m04s5.jpg`) reads **`めざせ 滋賀大会 優勝!!! / 明日 選抜テスト!!`**—placing Mari's competitive selection test on Friday, May 15 (`5月15日`), contextualizing both her disciplined Pomodoro Math II study (`02:29`) and her genuinely stunned, wide-eyed expression (`000900`, `17:09`) when her sincere boxing-club superstition (`しんきくさいカオせんといて / 縁起わるい…… / 明日から部活やねんで`) makes Himeka burst out laughing.
- **Care-Without-Performance Arc:** Refuses sentimental talk (`あかん`, `そんなもん探すな`) while enacting steady practical care—peeking past the green divider curtain at sleeping tear-streaked Lara (`14:08`, `000764`) and relenting off-screen on a second school visit; collaborating with a quiet smile at the fish counter (`19:11`, `001021`); carrying both heavy shopping bags past the `鯛めし` lantern (`19:14.5`); entrusting her full wallet (`19:31`); searching after dark (`23:12`); gently cueing `目 腫れてんで` by tapping beneath **her own right eye** at arm's length (`23:23`–`23:24`, `D7`); and offering her warmest unguarded smile (`23:30`, `001248`).
- **Hard Guardrail on `04:38` Train Blush (`NF2`):** `rev_check_NF2_train_glance_04m37s0.jpg` confirms Mari blushes while glaring stiffly sideways at a staring office-lady commuter beside her as Lara talks loudly about princes—making **public social embarrassment** the primary verified cause and keeping any secondary romantic sensitivity strictly **`GENUINELY_OPEN`**.

### 5.3 Lara–Mari Directional Relationship Analysis
- **Lara → Mari:** Openly dependent yet increasingly collaborative; waits anxiously across the `12.71 s` pause (`18:31`–`18:44`), gasps radiantly on Mari's `うん` (`#339`), celebrates Mari naming her a friend alongside okonomiyaki and Lisa being alive (`#405`–`#409`), while still explicitly searching for `"my own prince"` (`#347` `自分だけの 王子さま`).
- **Mari → Lara:** Shifts from reluctant boundary policing (`一生テレビ禁止`, `あかん`) to explicit peer acknowledgment (`うん` to `友達 でしょ？` after `12.71 s` deliberation) and concrete material trust (wallet delegation, nighttime retrieval, unguarded `23:30` smile)—while maintaining physical arm's-length composure (`D7`) and strict emotional economy (`遅いで / 目 腫れてんで`).
- **Classification Discipline:** **Explicit named friendship (`友達`) is now directly anchored text and performance**; zero E04 evidence establishes confirmed mutual romantic desire, while neither confirming nor foreclosing future relational evolution (`GENUINELY_OPEN`).

### 5.4 Himeka (`米原ひめか`) & Ōji (`守山央士`)
- **Himeka:** Pink chin-mask (`顎マスク`) serves as an extraordinary behavioral prop—worn down in every casual/resilient scene and pulled all the way over her nose and eyes **only** during her park-bench breakdown (`12:53`–`13:01`, `000701`). Combines generosity under pain (buying Lara chocolate bars right after seeing Ōji with another girl), sharp self-awareness (`好きって認めたら央士との関係が壊れる気がして`), dignity (`好き勝手……言わんといて……`), tear-strained resilience (`出会えんのがっ / 楽しみやっ`), and high relational perceptiveness (`……友達 でしょ？`).
- **Ōji:** Relaxed familial ease with Himeka (`ほな 行くわ`, `08:53`), warm rosy cheek-blush beside his unnamed short-haired classmate (`12:05`, `000656`, whose exact dating status remains `GENUINELY_OPEN`), and gentle, unambiguous sunset honesty (`ひめかは 家族みたいで…… 恋愛感情がなくても 大事なんは ほんまやから`, `17:27`–`17:34`).

### 5.5 Lisa (`リサ`), Kōta (`コータ`), Grace (`グレイス`), Yoshiya (`祥弥`), & Supporting Ensemble
- **Lisa:** Shares merfolk webbed fin-ears (`001251`/`001259`) and hatched-pupil red-rimmed eyes (`06:44` anatomical **left eye** in rearview mirror), wearing her **dark olive-green oval cabochon ring on her left ring finger (`薬指`, `23:39`)**. Swings sharply from trembling tearful relief (`06:22` `良かった……`) to hissed fury (`06:46` `……魔女め`) upon hearing of Lara's human legs; conducts a deceptive call claiming `とても遠い所に居るの……` (`#392`) while parked meters away beside the dark-purple chain-link fence (`23:01.8`, `23:37.7`), watching Lara and Mari pass in her passenger wing mirror (`23:45`–`23:50`) before breaking down on `でも……` with an uncaptioned teeth-clenched distress vocalization (`~23:54.2`) and sustained car-horn slam (`~23:54.9`–`~23:57.8`). Exact motive behind `でも……` strictly **`RETAIN_OPEN`**.
- **Kōta:** Shares webbed fin-ears (`000371`), hatched red-glint eyes (`001072`), black mask, and gold trident tracksuit crest (`001251`); self-identifies `コータ` as a current alias (`今はコータと名乗っています`, `#372`); executes deep single-knee courtly protocol and two-handed phone presentation (`20:00`, `20:35`) while quietly monitoring Lisa's volatility via sideways glances in both car scenes (`06:27`, `23:37`–`23:54`).
- **Yoshiya:** Sprawling local slacker (`HEIWADO` T-shirt snoring `#003`, mobile dragon-boss `-8487` wipe `#101`, `一生滋賀から出ーへんし`), yet unexpectedly praise-susceptible—flushing crimson and stammering rounded `お、お、おお……` (`#113`, `000409`) when Lara sincerely praises his `信念`.
- **Supporting Ensemble:** Three `女子学生` bench classmates model contemporary risk-averse *oshikatsu* (`推しを愛でるだけでええねん / ケンカとか裏切られるとか嫌やしな`, `08:14`–`08:22`), directly countering fairy-tale romance; smiling `HEIWADO` cashier (`19:37`, `001046`), stern `教師` (`08:51`), staring office-lady train commuter (`04:37`), and camp `テレビ俳優` (`13:09`–`13:49`) richly ground E04's everyday Shiga world.

---

## 6. Japanese Language, Dialect & Vocal Performance Findings

1. **Shiga/Kansai Local Grounding vs. Non-Human Registers:** Authentically layered Shiga/Kansai (`やねん`/`やねんで`, `しんきくさい`, `たのもかな`, `ほな 行くわ`/`ほなね`, `出ーへん`/`こーへん`, `目 腫れてんで`, `来とるやんけ！`, Shiga municipality surnames `大津`/`守山`/`米原`) contrasts sharply against Lara's storybook standard (`かしら`/`もの`), Grace's archaic imperatives (`お前`/`ぞ`/`さ`), Kōta's courtly vassal `keigo` (`あなた様`/`姉君`/`命により`/`伺いました`), and Lisa's poised feminine standard (`わ`/`のよ`) snapping into clipped contempt (`魔女め`) and stark gravity (`特別なプリンセスである あなたに`).
2. **Core Structural Lexical Chains:**
   - `王子`/`央士` & `姫`/`ひめか` homophone pluralization → shattered at `#396` (`23:01.51`) by Lisa's lone alienating loanword **`プリンセス`** at the exact millisecond the telephone bandpass filter drops out!
   - `-んといて` prohibitive triad: `#073` Mari (`私に言わんといて`) → `#301` Himeka (`好き勝手……言わんといて……`, after `7.01 s` tension silence) → `#305` Mari (`しんきくさいカオせんといて`, comic deflation unlocking Himeka's laughter `#310`).
   - `任せて!` trust-redemption arc: `#047`/`#049` anxious compliance under Grace's threat → `#361` joyful supermarket volunteerism answered by Mari's warm `#362` `じゃ……たのもかな`.
   - Lexical mirror monologues: Lara `#399`–`#400` (`間違いなくお姉ちゃんの声だった` → `#409` `お姉ちゃんが 生きてる!`) inverted by Lisa `#410`–`#416` (`まちがいなく ララの声だったわ……` → `でも……`).
   - Marine-domestic pun: `#355`–`#357` `お好み焼きや` / `クマノミ?` / `お好み`.
3. **High-Leverage Acoustic & Silence Architecture (Lossless WAV Verified):**
   - **`#396` (`23:01.51`) instantaneous telephone bandpass filter drop** to dry close-mic presence (`specB_14`) + call-disconnect click (`1.60 s` gap `#396`→`#397`).
   - **Key uncaptioned vocalizations:** Lara's **`7.11 s` voiceless air-only carriage breath attempts (`15:25`–`15:32`)**, uncaptioned `あっ` (`~13:06.5`, speaker `RETAIN_OPEN`) ahead of the airborne jump-rope cut, and Lisa's **teeth-clenched distress gasp-groan (`~23:54.2`)** cleaved by the horn (`~23:54.9`).
   - **Measured silent beats:** `12.71 s` friendship deliberation (`#337`→`#338`), `7.13 s` Kōta ambush freeze (`#364`→`#365`), `7.01 s` clubroom tension (`#300`→`#301`), `4.94 s` tongue-threat freeze (`#051`→`#052`), `0.06 s` whisper-to-bawling smash-cut (`#318`→`#319`).
4. **Confirmed `SUBTITLE_DIVERGENCE_SUSPECTED` (`5` Cues, Lossless WAV + CR Verified):**
   - **`SD-E04-001` (`#153`, `08:53`, Ōji — HIGH):** SRT **`まな 行くわ`** vs. audible Kansai **`ほな 行くわ`** (corrupts paired `#154` `ほなね` symmetry).
   - **`SD-E04-002` (`#035`, `03:11`, Grace — Low):** SRT `何もしていないじゃないか` vs. audible `なんにもしてないじゃないか`.
   - **`SD-E04-003` (`#101`, `06:52`, Yoshiya — Low):** SRT `あ～～～～クソッ` vs. audible clipped `ああ、クソッ`.
   - **`SD-E04-004` (`#113`, `07:22`, Yoshiya — Low–Moderate):** SRT `あ ああ……` vs. audible rounded `お、お、おお……`.
   - **`SD-E04-005` (`#238`, `12:56`, Himeka — Low):** SRT `私 さっき ウソついた……` vs. audible un-geminated `私、さき ウソついた……`.
5. **Reconciled `dialogue_index.csv` Speaker-Swap Count = `13`** (`#081`, `#120`, `#152`, `#153`, `#195`, `#204`, `#223`, `#245`, `#255`, `#310`, `#339`, `#402`, `#413`; restoring `#156` to `HIMEKA` per Critical Review `D2b`), alongside `416/416` blank JP `speaker` cells, `28` `SIGN` collisions, and `13` `<BLANK>` rows.

---

## 7. Cinematographic, Musical, Editing & Sound-Design Findings

- **True Audiovisual Structure vs. Bundle Index:** `scene_index.csv`'s 10 mechanical subtitle-gap blocks repeatedly split mid-beat (`00:54.8`, `05:48.2`, `12:04.5`, `18:31.1`, `20:55.6`) vs. **22 true audiovisual scenes**. `manifest.csv` captured ~331 hard cuts cleanly but missed dark dissolves (`14:14`–`14:15`, `22:17`–`22:19`) and skipped Lara's `23:36`–`23:37` sutured-tongue grin completely.
- **Music & Silence Architecture (`M1`–`M17` + `U1`–`U16`):** ~28% of non-OP/ED runtime is completely unscored—anchored by **`U8` (`06:16`–`07:38`, `83 s`)** across Lisa's idling lakeside BMW and Yoshiya's gym window; **`U11` (`12:13`–`13:08`, `56 s`)** paced purely by Mari's diegetic jump-rope thwacks during Himeka's masked confession; **`U14` (`17:08`–`17:46`, `39 s`)** leaving Himeka's real rooftop rejection in stark wind silence against **`U12` (`13:09`–`13:50`, `42 s`)** syrupy diegetic TV strings; and **`U15` (`18:53`–`20:15`, `83 s`)** pitting cheerful diegetic **HEIWADO PA jingle (`かけっこ とびっこ…`)** against roaring alloy wheels and twilight crickets.
- **State-Changing Score Pivots (`M3`):** `M11`→`M12` (`12:02` dark wind/harp shift on Ōji's companion), `M13`→metallic scissor-snip→`M14` (`14:40` trauma converted straight into tender solo piano bridging black into daytime school), `M16` (`20:16`–`20:45` live call-timer swell cut dead into `4 s` pitch-black silence `U16a`), and **`M17a`→`M17b` (`23:38`) chilling tritone harmonic inversion** obliterated by the sustained car horn (`23:55`–`23:57`) sheared dead onto flat cobalt-blue `つづく` (`23:58`).
- **Mirrors, Camera Rhymes & Production-Convention Checks:**
  - **10+ narrative reflections** culminating in the mirror-to-mirror graphic cut (`06:44` Lisa rearview glare → `06:47` Lara in gym mirror wearing red headgear) and Lisa's car-mirror bookends (`06:44` rearview eye ↔ `23:45` passenger wing-mirror surveillance).
  - **Exact architectural camera-angle rhymes:** Rooftop wide master (`10:48` noon vs. `17:30` crimson sunset) and lakeside twin-tree / rear slatted-bench framing (`12:21`–`12:43` midday unscored vs. `17:43`–`17:57` molten sunset reversed crying).
  - **Production-convention confounds explicitly flagged:** Sunlit `~9:02` pendulum wall clock (`13:31`, `000744`) and HEIWADO `6/7(月)まで` / `7月30` banners (`18:56.5`) are real-world photo-reference / background-art artifacts contradicting the verified `5月13日 水曜 → 5月14日 木曜 → 5月15日 金曜` calendar—do not over-interpret as hidden time jumps.

---

## 8. Independent Specialist Contributions & Provenance

All three specialists ran in strictly isolated blind contexts (`blind_order_achieved: true`, `Model: "inherit"`) prior to Principal reading their drafts:
- **Specialist A (`SYL_AV_E04_SPEC_A_CHARACTER.md`):** Discovered `000865` drawn bell-guard sword (`16:26`), `000773` underwater red-stone ring (`14:25`), `001001` (`18:45`) permanent 3-tick tongue suture during joy, Himeka's pink chin-mask emotional armor (`000701`), Mari's `04:37` commuter-woman social-embarrassment cue (`000262`), Mari's stunned `000900` (`17:09`) reaction, and Mari's self-eye-tap cue (`23:23`–`23:25`).
- **Specialist B (`SYL_AV_E04_SPEC_B_LANGUAGE.md`):** Discovered `#396` instantaneous telephone bandpass filter drop (`23:01.51`) on lone loanword `プリンセス`, `7.11 s` uncaptioned voiceless carriage breath attempts (`15:25`–`15:32`), Lisa's uncaptioned teeth-clenched distress vocalization (`~23:54.2`), all 5 confirmed `SUBTITLE_DIVERGENCE_SUSPECTED` cues (led by HIGH-severity `#153` `まな`→`ほな 行くわ`), exact cue-gap table (`12.71 s` `#337`→`#338`), `-んといて` triad, `任せて!` arc, and programmatic `dialogue_index.csv` audit.
- **Specialist C (`SYL_AV_E04_SPEC_C_FORM.md`):** Discovered Starlight #2 tear-rim ignition (`000963`, `18:15.220`), `13:07` heartbeat vs. `18:15` chime inversion, full `M1`–`M17` & `U1`–`U16` map, 22 true scenes vs. 10 `scene_index.csv` blocks, `manifest.csv` omissions (`23:36`–`23:37` grin), mirror-to-mirror graphic cut (`06:44`→`06:47`), exact rooftop & bench camera rhymes, `M17a`→`M17b` harmonic inversion, and sunlit `~9:02` wall-clock confound (`000744`).

---

## 9. Independent Critical Review & Material Disagreement Adjudications

Independent blind Critical Reviewer (`SYL_AV_E04_CRITICAL_REVIEW.md`, `blind_order_achieved: true`) issued **`CONDITIONAL PASS — READY FOR POST-FREEZE RECONCILIATION`**, resolving all 9 disagreement clusters (`D1`–`D9`), auditing 5 ordinary-life passages (`NF1`–`NF5`), and mandating patches **`P1`–`P14`** (all 14 applied in §3 above) plus **`8` mandatory `RETAIN_OPEN` items**:
- **Highest-Impact Reviewer Overrides:** `FLMS Channel` (`D1a`), `#003` = Yoshiya snoring (`D1b`), `#156` restored to **Himeka** via 1080p lip-sync (`D2b`, swaps `14`→`13`), `12 fps` airborne jump-rope + Starlight #1 **pink/magenta contraction** (`D3`), daytime living-room sofa vs. night bedroom (`D4`), Mari tapping **her own right eye** (`D7`), `#396` dark-purple chain-link fence match (`D8`), `06:04.5` boxing whiteboard `明日 選抜テスト!!` (`NF3`), and `04:37.0` commuter-woman glare counter-evidence (`NF2`).
- **8 Mandatory `RETAIN_OPEN` Items Preserved:** (1) Lisa's `でも……`/horn motive, (2) any secondary romantic layer beneath Mari's `04:38` social embarrassment, (3) Mari's exact interiority during the `12.71 s` pause, (4) speaker of uncaptioned `あっ` (`~13:06.5`), (5) `~9:02` sunlit living-room wall clock (`000744`), (6) Ōji/short-haired classmate dating status & Himeka/Ōji post-rejection future, (7) metaphysical mechanism of paired Starlights (`13:07` vs. `18:15`), and (8) selective visibility rule for the sky monolith (`05:07`–`05:12`).

---

## 10. Post-Freeze Claim-Level Reconciliation With the Existing Corpus

Opened strictly **after** E04 Critical Review completion via `extract_ep_corpus.py 4` (`SYL_EP04_DEEP_READING.md` + strictly episode-filtered `SYL_DEBTS_E04_FILTERED.md` from commit `0b4946733`).

### 10.1 Claim-by-Claim Reconciliation (`SYL-C0018` – `SYL-C0022`)

| Claim ID | Canonical Summary (`SYL_EP04`) | Transition | Obs IDs & Status | Route | Reconciled AV Formulation & Evidentiary Delta | Confidence |
|---|---|---|---|---|---|---|
| **`SYL-C0018`** | E04 pluralizes `"prince"` across romance, fandom, physical projection, & punning name; dating is not the only goal. | **`STRENGTHEN`** | `E04-OBS-001`, `006`, `007`, `011`, `015` (`ANCHORED`) | `CAV` + `AO` + `FRM` + `TXT` | Strengthened by zero-gap cold-open banter (`FLMS Channel`), Yoshiya's 3-beat Kansai `tsukkomi`, `M6`/`M9` romantic poster superimpositions punctured by slapstick (`05:58`), verbatim `SYL-D0003` verification of `推し`/`付き合うだけがゴールちゃうしな`, and the crucial **`#396` loanword rupture (`プリンセス`)** shattering 395 cues of `姫`/`王子` pluralization. | High |
| **`SYL-C0019`** | Lara turns coerced voicelessness & loss into an ethic of speaking before regret, though intrusive & non-guaranteeing. | **`STRENGTHEN`** | `E04-OBS-003`, `007`, `009`, `010`, `011` (`ANCHORED`) | `CAV` + `AO` + `FRM-HI` + `TXT` | Substantially enriched by explicit somatic/acoustic violence absent from static corpus: scissor flash/snip (`03:59`–`04:02`), `4.94 s` freeze, molten finger-claws (`14:33`–`14:39.5`) pivoting into solo piano `M14` (`14:40`), **`7.11 s` uncaptioned voiceless carriage breaths (`15:25`–`15:32`)**, Prince's **drawn bell-guard sword (`16:26`, `000865`)**, tongue suture (`16:38`, permanent on-model anatomy at `18:45`/`23:36`), `-んといて` triad, unscored rooftop rejection (`U14`) vs. syrupy TV (`U12`), and ironic `0.06 s` smash-cut into **Lara** bawling (correcting canonical E04-S13 *"Himeka cries"*). | High |
| **`SYL-C0020`** | Mari explicitly accepts `"friend"` after extended reaction sequence; friendship is text, further categories `OPEN`. | **`STRENGTHEN`** | `E04-OBS-004`, `009`, `010`, `011`, `015` (`ANCHORED`) | `CAV` + `AO` + `FRM-HI` + `TXT` | Exact silence calibrated at **`12.71 s`** (`#337`→`#338`, refining canonical's *"roughly fourteen seconds"*) over hushed solo guitar (`M15`), resolving in Mari's soft unguarded `うん` & **Lara's** radiant gasp (`#339`, fixing CSV `HIMEKA`). AV also supplies **hard counter-evidence** supporting canonical restraint against romantic inflation: `04:37.0` train blush occurs while glaring sideways at a staring commuter (`NF2`), and `23:23` is Mari tapping beneath **her own right eye** at arm's length (`D7`). | High |
| **`SYL-C0021`** | Lara's integration advances via small independent social & practical acts beyond rescue/destiny. | **`STRENGTHEN`** | `E04-OBS-006`, `012`, `015` (`ANCHORED`) | `CAV` + `AO` + `FRM` + `TXT` | Strengthened by `任せて!` trust redemption (`#047`/`#049` → `#361` + Mari's Kansai `じゃ……たのもかな`), Lara's brief Kansai adoption (`#343`), `クマノミ`/`お好み` pun, full green-wallet & `HOP` card checkout over diegetic HEIWADO PA jingle (`かけっこ とびっこ…`), and rich local Shiga texture (`京阪電車 大津線運賃表`, `鯛めし`/Shigaraki tanuki, `琵琶湖コレクション` gachapon). | High |
| **`SYL-C0022`** | Lisa confirms sisterly love, controls reunion timing/info, & reasserts exceptional princess status; motive `OPEN`. | **`REVISE`** | `E04-OBS-005`, `013`, `015`, `016` (`ANCHORED`) | `CAV` + `AO` + `FRM-HI` + `TXT` | **MAJOR CANONICAL CORRECTION:** Canonical static reading missed that Lisa **explicitly lies** (`とても遠い所に居るの……`) while parked mere meters away in a 3-space fenced lot beside the `石山商店街振興組合 平和堂` streetlamp watching Lara & Mari pass in her wing mirror (`23:45`–`23:50`), missed the **`#396` (`23:01.51`) instantaneous bandpass filter drop** synced to Lisa's ECU beside the exact dark-purple chain-link fence (`23:01.8`), missed Lisa's `06:22`→`06:44` relief-to-venom (`……魔女め`) flip upon hearing of Lara's human legs, and missed **`M17b`'s tritone inversion + uncaptioned teeth-clenched distress vocalization (`~23:54.2`) + sustained piercing car-horn slam (`~23:54.9`–`~23:57.8`)**. **Revised:** Spatial deception & acute emotional volatility are now `ANCHORED`; exact underlying motive behind `でも……` remains `GENUINELY_OPEN`. | High (Motive Open) |

### 10.2 Additional Canonical E04 Scene-Map Corrections Logged
1. **E04-S03 (`05:01`–`05:12`):** *"unidentified sighting... identity remains open"* → 1080p (`000291`) confirms the **exact floating concentric-ringed tapered monolith** from E03 (`21:06`), accompanied by hollow drone `U7` and invisible to Mari.
2. **E04-S04 (`05:14`–`06:24`):** Sequence inverted in canonical (*"wanders past Mari's waiting boundary until Mari threatens a lifelong television ban"*) → Mari sets the doorway tape & threatens `一生テレビ禁止` (`06:11`) **before** Lara leaves via the **window** (`07:38`, `11:23`). Canonical also missed `06:04.5` whiteboard **`めざせ 滋賀大会 優勝!!! / 明日 選抜テスト!!`**.
3. **E04-S08/S09 (`11:45`–`13:08`):** Canonical missed **Ōji blushing beside an unnamed short-haired female classmate (`11:59`–`12:09`, `M11`→`M12`)** as the immediate visual catalyst of Himeka's breakdown, AND missed **both paired Starlights** (`13:07` pink/magenta + heartbeat vs. `18:15` tear-rim → cyan/emerald + chime).
4. **E04-S13 (`17:37`–`18:13`):** Canonical (*"Himeka cries"*) missed the `0.06 s` ironic smash-cut into **Lara** bawling uncontrollably while tear-holding Himeka comforts her (`泣いてんの あんたやん`).
5. **E04-S15/S16 (`19:36`–`19:52`):** Canonical missed the three thriller parallel cuts of the **spinning silver BMW wheel braking** against Lara's grocery checkout.

### 10.3 Evidence-Debt Dispositions (`SYL-D0001` – `SYL-D0003`, E04 Slice)
- **`SYL-D0001` (E04 — all 6 intervals + full episode):** **PROVISIONALLY SATISFIED FOR E04** via full stereo AV audition + 40+ lossless MKV PCM WAVs (`E04_wav1`–`6`, `specB_01`–`15z2`, `rev_check_D1/D2`).
- **`SYL-D0002` (E04 — all 7 intervals + full episode):** **PROVISIONALLY SATISFIED FOR E04** via full `1.0 fps` continuous AV + 12 GPU high-fps strips (up to `12 fps`) + 90+ native 1080p stills.
- **`SYL-D0003` (E04 — Cues `117–140`, `180–199`, `264–300`, `315–342`, `364–416`):** **PROVISIONALLY SATISFIED FOR E04.** Untouched ABEMA JP CC SRT (`ea582af2...`, 416 cues) verified `0` text diffs vs. aligned derivative (`-0.174 s` constant offset). Every single queued phrase (`推し`, `付き合うだけがゴールちゃうしな`, `ずーーっと今のままでいいねん`, `好きやわ……`, voice/speech cues `264`–`300`, `恋愛感情`, `友達`, `今はコータと名乗っています`, `今この世界に目覚めているのは`, `特別なプリンセス`) confirmed verbatim in untouched ABEMA SRT—while exposing **5 new audio-vs-SRT divergences** (`SD-E04-001`–`005`, notably `#153` `まな`→`ほな 行くわ`).

---

## 11. Previously Undocumented Findings Register (E04 Summary)

Full structured entries synced to `03_Provisional_Ledgers\SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md`:
- **New Findings (`NF-E04-001` – `NF-E04-010`):** (1) Lisa's spatial lie (`とても遠い所`) directly falsified by 3-space fenced lot + wing-mirror surveillance + `M17b` tritone inversion + uncaptioned distress vocalization + piercing car-horn slam (`23:38`–`23:58`); (2) `#396` (`23:01.51`) instantaneous telephone bandpass filter drop on lone loanword `プリンセス` paired with dark-purple chain-link fence match (`23:01.8`); (3) Paired high-fps Starlight polarity (`13:07` pink/magenta + heartbeat thump vs. `18:15` Lara tear-rim spark → cyan/emerald + crystalline chime) triggered on **Himeka's** emotional honesty; (4) `000865` (`16:26`) Blonde Prince pointing drawn bell-guard sword at exposed crimson mermaid tail + `000773` (`14:25`) underwater red-stone ring; (5) Permanent on-model 3-tick tongue suture verified during joyful gasp (`18:45`, `001001`) & smile (`23:36`) alongside trauma ECUs (`04:02`, `16:38`); (6) `7.11 s` uncaptioned voiceless air-only carriage breath attempts (`15:25`–`15:32`) + molten finger-claw scissor-snip-to-piano pivot (`14:39.5`–`14:40`); (7) Mari's independent Friday May 15 selection test (`06:04.5` whiteboard `めざせ 滋賀大会 優勝!!! / 明日 選抜テスト!!`) + `04:37.0` office-lady commuter glare counter-evidence + `23:23` self-eye-tap cue; (8) Himeka's pink chin-mask emotional armor (`000701`), Ōji's blush beside unnamed short-haired classmate (`000656`), & unscored rooftop rejection (`U14`) smash-cut `0.06 s` into Lara bawling; (9) Skyborne concentric-ringed monolith (`05:07`–`05:12`) confirmed identical to E03 obelisk yet invisible to Mari; (10) `13` confirmed `dialogue_index.csv` wrong-speaker swaps + `EN-META` leaks (`NIKOLAI`, `MIZUGUCHI`, `GON`) + `12` mechanical `scene_index.csv`/`manifest.csv` failure modes.
- **Subtitle Divergences (`SD-E04-001` – `SD-E04-005`):** `#153` (`まな`→`ほな 行くわ`, HIGH), `#035`, `#101`, `#113`, `#238`.

---

## 12. Updated Longitudinal Ledger State

All 8 provisional ledger/register files under `03_Provisional_Ledgers\` synchronized cleanly for E04:
- `SYL_AV_LEDGER_01_OBSERVATION_AND_COVERAGE.md`: E04 coverage row marked `COMPLETE`; `E04-OBS-001`–`E04-OBS-016` appended.
- `SYL_AV_LEDGER_02_CHARACTER_STATE_AND_BEHAVIOR.md`: `CHAR-E04-001`–`CHAR-E04-008` appended.
- `SYL_AV_LEDGER_03_LANGUAGE_AND_VOCAL_PERFORMANCE.md`: `LANG-E04-001`–`LANG-E04-008` appended.
- `SYL_AV_LEDGER_04_RELATIONSHIP_TRAJECTORIES.md`: `REL-E04-001`–`REL-E04-006` appended.
- `SYL_AV_LEDGER_05_FORM_MOTIFS_AND_MUSIC.md`: `FORM-E04-001`–`FORM-E04-007` appended.
- `SYL_AV_LEDGER_06_CLAIMS_COUNTEREVIDENCE_AND_REVISIONS.md`: `REC-E04-001`–`REC-E04-008` appended.
- `SYL_AV_LEDGER_07_WORLD_RULES_AND_CAUSALITY.md`: `RULE-E04-001`–`RULE-E04-005` appended.
- `SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md`: `NF-E04-001`–`NF-E04-010` and `SD-E04-001`–`SD-E04-005` integrated.

---

## 13. Outstanding Evidence Obligations & Cross-Episode Questions

1. Preserve all **8 mandatory `RETAIN_OPEN` items** from §9 (especially Lisa's `でも……`/horn motive, Mari's `04:38` secondary sensitivity & `12.71 s` interiority, Starlight causal mechanics, and sky-monolith selective visibility tension between E03 `21:13`–`21:16` eruption crowds vs. E04 `05:07`–`05:12` Mari invisibility).
2. Track longitudinal follow-ups into E05–E12: Mari's Friday May 15 `選抜テスト`, Lisa's concealed proximity and three-ring configuration (olive-green ring on left ring finger `薬指` vs. E03 crimson rings on right hand), Kōta's true identity behind his alias, Grace's voice-return promise (`いつかな`), and permanent on-model tongue-suture continuity.
3. All E04 dispositions remain `active_provisional` pending authorized integrator adjudication.

---

## 14. Durable Completion & Recovery Checkpoint Receipt

- **Episode Verification Gate:** Principal full-episode AV & sealed frozen log (`DONE`), blind Specialists A/B/C (`DONE`), blind Critical Review (`DONE`, `P1`–`P14` applied), post-freeze corpus reconciliation (`DONE`), 8 ledger/register files (`SYNCED`), completed E04 subagents (`TERMINATED`).
- **Next Authorized Step:** Execute the **E04 Cumulative Longitudinal Reconciliation Checkpoint** (`02_Episode_Audits\CHECKPOINTS\SYL_AV_CHECKPOINT_E04.md`), then proceed automatically to **Episode 05 (`E05`)**.
