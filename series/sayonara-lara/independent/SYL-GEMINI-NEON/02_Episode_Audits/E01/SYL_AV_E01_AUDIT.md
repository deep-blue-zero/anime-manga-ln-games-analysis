---
title: "Sayonara Lara — Episode 01 Complete Independent Audiovisual Audit"
artifact_id: SYL_AV_E01_AUDIT
artifact_type: episode_audiovisual_audit
series: Sayonara Lara
episode: E01
episode_title_jp: "第1話 人魚姫ララ"
generation: AV_AUDIT_GEMINI_NEON_V1
status: draft_noncurrent
stage_state: EPISODE_AUDIT_COMPLETE
audit_date: "2026-12-15 America/New_York"
repository_basis_commit: "0b4946733f1fafdf009e85b3d6b41b48ed8df615"
principal_analyst: "Gemini 4 Neon (XHigh)"
source_mkv: "[SubsPlease] Sayonara Lara - 01 (1080p) [B35CE9B2].mkv"
source_mkv_sha256: "f4bc51d0e46b"
source_duration_s: 1439.985
coverage_status: "COMPLETE_100PCT_CONTINUOUS_AV_PLUS_TARGETED_HIGH_FPS_AND_LOSSLESS_AUDIO"
blind_order_achieved_principal: true
blind_order_achieved_specialists: true
blind_order_achieved_critical_reviewer: true
reconciled_against:
  - "series/sayonara-lara/02_Episode_Readings/SYL_EP01_DEEP_READING.md (v1.0, V1_JP_AUDITED)"
  - "series/sayonara-lara/08_Validation/SYL_BLOCKERS_AND_EVIDENCE_DEBTS.md (v1.13, E01 slice)"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara (さよならララ) — Episode 01 Complete Independent Audiovisual Audit (`第1話 人魚姫ララ`)

---

## 1. Source Identity and Capability Receipt

- **Primary Source Video (Read-Only):** `[SubsPlease] Sayonara Lara - 01 (1080p) [B35CE9B2].mkv` (`1439.985 s`, `1920x1080 H.264 @ 23.976 fps`, `AAC 44100 Hz stereo`, SHA-256 prefix `f4bc51d0e46b`, verified exact match to canonical `SYL_SOURCE_REGISTER.md`).
- **Primary Source Audio & Text Witnesses (Read-Only):**
  - Lossless audio: `audio_lossless/ep01.complete-audio.flac` (`1439.985 s`, `44100 Hz stereo`, byte-identical SHA-256 lock).
  - Untouched ABEMA Japanese CC witness: `japanese_subtitles/さよならララ.S01E01.人魚姫ララ.WEBRip.ABEMA.ja[cc].srt` (323 cues; automated full-cue diff confirmed **0 character wording diffs** against aligned `.srt`, aligned `.ass`, and bundle `selected_subtitles.ass`; pure `-0.153 s` constant timing offset, onset MAD `0.0180 s`).
  - Extraction bundle `SL_ep01_screenshots`: `dialogue_index.csv` (323 cues), `scene_index.csv` (15 scenes, 347 detected shots), `manifest.csv` (311 unique `shot_change` timestamps), and 1080p clean stills.
- **GPU Media Processing Backend:** NVIDIA GeForce RTX 3080 Ti (`12288 MiB`, driver `617.14`), FFmpeg `8.1.1-essentials_build` with verified NVDEC (`-hwaccel cuda`) and NVENC (`h264_nvenc`). Zero silent CPU fallback occurred.
- **Verified Inspection Route & Sampling Profile:**
  - **Principal Analyst (`Gemini 4 Neon (XHigh)`):** Verified native `CONTINUOUS_AV` (`video/mp4` at **`1.0 fps` video + uninterrupted full-rate stereo audio**) and native `audio/wav` inspection via `read_file`, escalated via GPU-decoded `4–6 fps` diagnostic strips (`E01_diag1`–`E01_diag7`) and native 1080p stills.
  - **Four Isolated Per-Episode Subagents (`Model: "inherit"`, reasoning control `UNKNOWN`, `blind_order_achieved: true`):** Each independently verified direct `video/mp4` (`1.0 fps`) + continuous stereo audio perception via `read_file`, with the Independent Critical Reviewer further escalating to GPU-decoded `24 fps` (`15:07.30–15:08.55`) and `6 fps` zoomed (`22:18.00–22:22.67`) strips, 1:1 native crops, 35 clean 1080p frames, and 14 lossless-derived audio verification clips.
- **Clock Calibration (Source MKV & Aligned Bundle Timeline, `0.000 s` origin):**
  - `mkv_to_bundle_clock_offset_s = 0.0 s`. Verified live across 3 distributed anchors: Beginning (`00:18`–`00:19`, Cue 1 `ほんと？` aligned `18.57 s`), Middle (`12:19`–`12:25`, title overlay `さよならララ / Goodbye, Lara`), Late (`22:28`–`22:30`, Cue 323 `これが…… 出会い` aligned `1348.27 s`). All timestamps below use the calibrated master clock (`MM:SS`).

---

## 2. Verified Audiovisual Coverage

| Segment / Media Artifact | Calibrated Master Clock | Formula / Resolution | SHA-256 Prefix | Inspected By |
|---|---|---|---|---|
| `E01_seg1_00m00s_06m10s.mp4` | `00:00`–`06:10` | `+0 s` (`1.0 fps` + stereo audio) | `abc77952c1` | Principal, Spec A, Spec B, Spec C, Critical Reviewer |
| `E01_seg2_06m00s_12m10s.mp4` | `06:00`–`12:10` | `+360 s` (`1.0 fps` + stereo audio) | `c027334c91` | Principal, Spec A, Spec B, Spec C, Critical Reviewer |
| `E01_seg3_12m00s_18m10s.mp4` | `12:00`–`18:10` | `+720 s` (`1.0 fps` + stereo audio) | `4d9a6e1d61` | Principal, Spec A, Spec B, Spec C, Critical Reviewer |
| `E01_seg4_18m00s_24m01s.mp4` | `18:00`–`24:00` | `+1080 s` (`1.0 fps` + stereo audio) | `d0fd4aac8b` | Principal, Spec A, Spec B, Spec C, Critical Reviewer |
| `diag/E01_diag1_kiss_recoil_13m59_14m06.jpg` | `13:59`–`14:06` | `5 fps` GPU tile strip | — | Principal, Critical Reviewer |
| `diag/E01_diag2_blade_dissolve_15m43_15m49.jpg` | `15:43`–`15:49` | `5 fps` GPU tile strip | — | Principal, Critical Reviewer |
| `diag/E01_diag3_mari_punch_22m15_22m25.jpg` | `22:15`–`22:25` | `4 fps` GPU tile strip (+ CR `6 fps` zoom) | — | Principal, Critical Reviewer |
| `diag/E01_diag4_stab_elision_15m04_15m12.jpg` | `15:04`–`15:12` | `5 fps` GPU strip (+ CR `24 fps` strip + lossless audio) | — | Principal, Critical Reviewer |
| `diag/E01_diag5_mirror_flash_10m19_10m22.jpg` | `10:19`–`10:22.5` | `6 fps` GPU tile strip | — | Principal, Critical Reviewer |
| `diag/E01_diag6_sisters_07m25_07m32.jpg` | `07:25`–`07:32` | `2 fps` GPU tile strip (+ lossless audio) | — | Principal, Critical Reviewer |
| `diag/E01_diag7_2026_watcher_21m54_21m59.jpg` | `21:54`–`21:59` | `3 fps` GPU tile strip | — | Principal, Critical Reviewer |
| `diag/E01_ref_coldopen_photo_00m06.jpg` + 35 bundle clean stills + 14 lossless audio clips | Distributed across `00:04`–`23:59` | Native 1080p stills & FLAC-derived audio | — | Principal, Spec A, Critical Reviewer |

- **Uninspected Intervals:** **None (`0.0 s`)**. Cold open (`00:00`–`00:13`), title/sigil (`00:12`–`00:16`), all main narrative acts (`00:17`–`22:30`), and OP-as-ED credits (`22:31`–`24:00`) were 100% inspected audiovisually across five independent analytical passes.

---

## 3. Independent Observation Log (Frozen Basis & Pass 6 Forensic Corrections)

Principal's pre-specialist, pre-corpus independent observation log is preserved untouched at [SYL_AV_E01_OBSERVATION_LOG_FROZEN.md](SYL_AV_E01_OBSERVATION_LOG_FROZEN.md) (`E01-OBS-001` through `E01-OBS-018`).

In strict adherence to Pass 6 verification and the Critical Review adjudication (`SYL_AV_E01_CRITICAL_REVIEW.md`), the following forensic corrections supersede preliminary wording inside the frozen Principal log (which itself remains untouched as an immutable audit record):
1. **Cold open (`E01-OBS-001`, `00:04`–`00:11`):** Trophy plaque reads **`第22回 全国U18 ジュニアボクシング大会 / 女子最優秀選手賞 / 2026(令和8)年8月23日`** (not `第20回`); the certificate names **`大津茉里`** (`女子バンタム級 優勝`); the red-haired girl beside Mari Otsu is **Lara** (matched via three-lined mermaid fin-ear anatomy and matching cream/gold-collar trident-belted dress) laughing with eyes squeezed shut, a joy-tear, and an open laughing mouth (not sticking her tongue out).
2. **Rowan's age-10 hum (`E01-OBS-006`, `04:50`):** Confirmed captioned in untouched ABEMA SRT as **Cue 77 (`ん`)**, not uncaptioned.
3. **Tower collapse (`E01-OBS-012`, `15:06`–`15:08` & `15:47`):** Verified via `24 fps` strip + lossless audio: Lara slumps sideways screen-left (`15:06.2`–`15:06.8`), Starlight Sigil #5 elides `~0.65 s`, and her torso and right ringed hand slap **dry and bloodless** onto stone (`15:07.6`–`15:08.3`, anime motion-smear resolving to intact flesh; foam starts only at `15:12`) accompanied by a **dry body-collapse thud + metallic dagger drop/clatter** (zero slash/wet pierce SFX). Her remaining tower earrings at `15:47` are **red-gem gold-rimmed oval drop earrings**, not pearl earrings.
4. **Ruined palace elders & Rowan's cradle (`E01-OBS-014`, `17:48`–`19:22`):** The lamenting elder at `17:48`–`17:55` is the **genuine elderly wet nurse (`老婆`)**, distinct from Grace's Act I disguise; the unconscious daughter scarred Rowan cradles at `18:41`–`19:18` is **Laura** (bone/feather hairpin + ring, `000989`), with a second collapsed red-tailed sister lying behind Rowan at far left.
5. **2026 arrival details (`E01-OBS-016`–`017`, `21:43`–`22:25`):** (a) Cue 316 (`まり！急げ！`) is **NOT verified as Gon-chan speaking** (wide shot shows Mari alone, Gon-chan's mouth never animates speaking, uncredited in E01 cast roll -> `GENUINELY_OPEN`); (b) the 2026 blue-haired smartphone watcher (`21:55`–`21:58`) is strictly **`[INF]` Lisa** (unnamed in E01), whose dark navy-blue royal ring (`21:56.0`) **actively ignites and flares brilliant glowing crimson-red (`21:56.2`–`21:56.9`)** as Lara streaks overhead; (c) Mari Otsu's boxing interception (`22:18`–`22:25`) is a **two-punch left-handed sequence**—a rising **left uppercut** (`22:18.5`) held across a `~3 s` pullback (`22:18.5`–`22:21.5`, no flurry), followed by a crisp **horizontal straight left** (`~22:21.67`) knocking Rowan's ring loose in slow motion.

---

## 4. Substantive Episode-Level Analytical Reading

Episode 01 (*The Mermaid Princess Lara*) constructs a **249-year gothic fairy-tale tragedy (`1777`–`1792`) deliberately bracketed by contemporary 2026 Lake Biwa modernity (`00:04`–`00:11` and `21:26`–`22:30`)**, using synchronized audiovisual counterpoint to refuse a sentimental or monolithic reading of *The Little Mermaid* archetype.

### 4.1 Tonal Double-Coding: Tactile Slapstick as Antidote to Ceremonial Dogma
From minute one, continuous audiovisual inspection reveals a tonal architecture largely muted in static-text reading: **Lara's bodily appetite repeatedly ruptures royal solemnity**. While King Rowan frames Lara's birth (`00:41`–`00:54`) with stately baritone gravity and regal orchestral swell (`M-01`), newborn Lara calmly chomps a live silver fish's head off with crisp bone-crunch foley (`01:00`–`01:02`) over fragile celesta minimalism and clamps Young Luna's poking finger (`01:11`), unleashing an echoing comic wail across the palace (`01:13`–`01:16`). At age 3 (`01:45`–`01:58`), Laura's reverent tribute to Lara as a "noble princess of light" is literally sailed across by toddler Lara deadpan-gnawing the severed stone head of King Rowan's statue. Crucially, this carnivorous/tactile directness is *not* shed after Lara's tragic death: waking groggily in the dark resurrection clam (`16:05`–`16:07`) after 79 seconds of desolate silence, half-asleep 15-year-old Lara reflexively bites another passing fish cleanly in half. This unbroken physical vitality prepares Episode 01's explosive closing reversal (`21:26`–`22:30`), where 21 minutes of 18th-century archaic *yakuwarigo* and crescent-moon gothic tragedy shatter in three seconds under Mari Otsu's Shiga/Kansai dialect (`もー！どうしてん ゴンちゃん……`), a towering golden full moon, modern rhythmic vocalise (`M-16`), and a grounded two-punch left-handed boxing interception.

### 4.2 Epistemic Orthodoxy vs. Empirical Curiosity: Rowan, the Sisters, and the `醜い` Mirror
Direct listening sharpens the ideological symmetry binding both worlds. Inside the underwater kingdom, the prohibition against humans is not sustained solely by sovereign decree; it is reproduced laterally through **fearful affection**. Adolescent Lisa (`リサ`)—demonstrably Lara's gentlest, most emotionally attuned childhood ally (`01:58`–`02:12`) and a sister who blissfully strokes a terrifying toothy deep-sea anglerfish (`07:28`–`07:30`)—nonetheless fractures into stammering, eye-squeezing panic at the sight of a wooden human doll (`03:56`–`04:13`), reciting the orthodoxy `醜く 呪われた存在` ("ugly, cursed beings"). Rowan himself is audibly and visually split: he welcomes Lara warmly (`00:41`–`00:45`), grants her a rare paternal smile and approving `ん` (`04:50`, Cue 77), quietly tolerates years of salvaged human relics (`07:51`–`07:56`), and flickers with stunned, wounded hurt (`08:21`–`08:23`, low `ん？`) when Lara asks—in soft, clear, unaggressive perplexity rather than angry rebellion—`本当に 人間って 醜い生き物なの？` (`08:29`–`08:34`). Only after an icy uncaptioned exhale (`08:41`) does Rowan lock into judicial stone behind translucent leaf-veined glass (`08:43`–`08:47`), condemning her *question* as far more sinful than her boundary crossing.

When Lara reaches the human realm, the audiovisual mise-en-scène exposes the exact mirror image of Rowan's purity regime. Stripped of her voice (`12:12`–`15:47`, honored with strict acoustic fidelity—only voiceless breaths and panting diegetically), Lara charms the weary Human Prince solely while legible as a fragile, mute human girl. Under the monochrome crescent moon atop the spiral tower (`13:55`–`14:37`), Lara closes her eyes trustingly while the Prince keeps his eyes open (`13:59`–`14:02`), violently shoves her (`14:03`–`14:04`, snapping romantic waltz `M-11` dead), and—when crimson scales erupt across her ankles (`14:09`–`14:14`)—levels his dagger at her face using Rowan's exact lexical stigma: **`その醜くおぞましい姿で`** (`14:32`, Cue 219). Lara's tragic response (`14:51`–`15:39`) is magnified devastatingly by silence and vocal fragility: offering a heartbroken, forgiving smile (`15:01`–`15:06`), she collapses bloodlessly onto the tiles (`15:06.8`–`15:08.3`, accompanied by a dry thud and metallic dagger clatter rather than stabbing), and—after `M-12` cuts out completely on Starlight Sigil #7 (`15:33`)—whispers in frail, non-accusatory devastation: **`……わたしって…… 醜かったんだ……`** (`15:34`–`15:39`).

### 4.3 Grace's Unscripted Reversal, Rowan's Dying Conversion, and the 2026 Red-Ring Anomaly
Audiovisual inspection uncovers three pivotal dramatic turns obscured in static reading:
1. **Grace's genuine reversal (`14:23`–`15:19`):** Grace does *not* orchestrate Lara's tower collapse smugly from start to finish. At `14:23`–`14:29`, Grace crosses her arms and dismisses the betrayal in flat, deadpan boredom (`フン つまらん結末だった`). Only *after* Lara whispers enduring love (`15:04`) and slumps onto the stone (`15:07`) does magenta light whip Grace's head around (`15:11`), shattering Grace's cool composure into uncaptioned startled gasps, rapid awed panting, and an electrified triumphant smile (`15:11`–`15:19`) as her mirror explodes.
2. **Rowan's lexical and vocal breakdown (`18:38`–`19:22`):** Cradling unconscious Laura (`000989`) amid ruin, Rowan's commanding baritone collapses into a hoarse, broken rattle. Linguistically, Rowan abandons his lifelong aristocratic title `姫君` and adopts Grace's previously scorned katakana prophecy-term **`プリンセス`** (`19:08`, Cue 276) before cracking into `愛している` (`19:21`)—yet never revokes calling Lara `罪深く` ("sinful") or binding her to royal duty (`受け取らねばならない`).
3. **Lara's moral self-ownership & the 2026 anomaly (`20:17`–`22:25`):** After 55 seconds of raw, unscored fetal sobbing (`19:30`–`20:25`), Lara answers Grace's blame-reversal (`全部お前が始めたんじゃないか`) not with denial, but with a fierce tear-streaked **`そうよっ！`** (`20:17`), driving her ringed arm straight through Grace's face (where Lara's own determined reflection replaces Grace's at `20:59`) and emerging in 2026 Otsu **with her voice intact** (`21:38`–`21:42`). Meanwhile, exclusively for the audience (`21:55`–`21:58`), an unnamed dark-blue-haired woman matching **Lisa (`[INF]`)** stands in modern Shiga clothes holding a smartphone while her **dark navy-blue royal ring ignites into a brilliant glowing crimson flare (`21:56.2`–`21:56.9`)**—creating an acute narrative tension with Grace's unverified claim (`20:22`–`20:36`) that the royal family sleeps inside clamshells. Seconds later, Mari Otsu's grounded two-punch left-handed interception (`22:18`–`22:25`) knocks Rowan's royal ring flying loose between Mari and unconscious Lara against the golden full moon, inverting 1792's fatal romance into the candid companionship already previewed in the cold open's August 23, 2026 boxing championship photograph (`00:04`–`00:11`).

---

## 5. Character and Relationship Findings

### 5.1 Lara (`ララ`)
- **Developmental Trajectory Across Five Embodied States:**
  1. *Age 0 (`00:53`–`01:12`):* Pre-social, unperturbed sensory/oral appetite (fish-head chomp, Luna finger-bite; zero crying).
  2. *Age 3 (`01:24`–`04:31`):* High resistance to scolding (gnawing turtle and Rowan's statue head), immediate responsiveness to empathetic eye-level attunement (Lisa at `01:58`–`02:04`), and **earliest covert interiority** (silently hiding the severed human doll head inside her cheek to inspect tenderly in the dark: `へんなの`, `04:25`–`04:31`).
  3. *Age 10 (`04:35`–`06:11`):* Outward ceremonial compliance (`04:59` clasped hands) coexisting with persistent private curiosity (secret human-artifact grotto) and quiet emotional vulnerability absorbing Luna's `大バカ` (`05:45`–`06:07`).
  4. *Age 15 Mermaid -> Mute Human (`06:14`–`15:48`):* First crisis instinct is dutifully communal (`皆に知らせないと`, `06:31`) before catching the sinking Prince (`06:43`). Empirical contact breaks compliance: she questions dogma plainly without hostility (`08:29`–`08:34`), rejects `"coward"` while reclaiming `"total fool"` (`11:08`–`11:23`), endures voiceless assimilation clumsiness (`13:07`–`13:18`), meets betrayal with heartbreaking forgiveness (`15:01`–`15:06`), and fatally internalizes the `醜い` binary (`15:34`–`15:39`).
  5. *Reborn Mermaid -> 2026 Arrival (`15:58`–`22:25` + Cold Open `00:04`–`00:11`):* Retains primal tactile reflex (`16:05` fish-chomp callback), experiences full vocal collapse in grief (`19:30`–`20:04`), steps into fierce moral self-accountability (`そうよっ！`, `20:17`), acts courageously *for her family* rather than romantic idealization (`20:56`–`21:05`), arrives in 2026 with her voice intact (`21:38`), and appears in the August 23, 2026 cold-open photograph celebrating Mari Otsu's boxing victory with uninhibited joy (`00:09`).

### 5.2 King Rowan (`ローワン`)
- **Audiovisual Profile:** Measured, resonant sovereign baritone (`00:41`, `04:35`) punctuated by concrete paternal tenderness (birth reassurance `00:41`–`00:45`; rare age-10 smile + `ん` `04:50`; quiet prior tolerance of Lara's land-relics `07:51`–`07:56`; 2-second wounded brow furrow + `ん？` at `08:21`–`08:23`), locked inside ruthless doctrinal enforcement (lethal order against Grace `03:22`; physically holding Lara by both shoulders `08:01`–`08:18`; chilling exhale `08:41` before condemning thought-crime behind frosted glass `08:43`–`08:47`). In ruin (`17:16`–`19:22`), his voice degrades from guttural fury (`17:16`) through humiliated pleading before Grace (`18:05`–`18:11`) to a hoarse dying rattle cradling unconscious **Laura** beside a second collapsed red-tailed sister (`000989`), confessing love (`19:21`) while still preserving sin-and-duty framing (`罪深くとも` / `受け取らねばならない`).
- **Preserved Competing Readings:** Fear-driven protective authoritarianism trying to avert predicted ruin **vs.** deeply institutionalized ideological rigidity that never recognizes Lara's interpretive freedom even in death.

### 5.3 Grace (`グレイス`)
- **Audiovisual Profile:** Virtuosic vocal and physical shapeshifter (aged sage/courtly crone morphing seamlessly mid-sentence into dark theatrical contralto at `02:48`–`02:55`, Cue 44), routine boundary-breaker (biting live glowing jellyfish `09:13`, reaching inside familiar's jaws `09:33`, clawed hand on Lara's shoulder `09:20`, melting iron bars `10:51`), wearing a **white star-flower hair ornament** visually mirroring Lara's (`11:06`, `18:01`). Combines mocking maiden ventriloquism (`09:50`–`09:58`), flat boredom (`10:47`, `14:23`), sudden grave philosophical dignity (`11:25`–`11:45` Rousseau aphorism), and unscripted breathless exhilaration when Lara's heart cracks the mirror (`15:11`–`15:19`).
- **Epistemic Guardrail:** Grace's statement that Rowan and the family sleep in clamshells (`20:22`–`20:36`, grammatically subjectless `貝殻の中に集めた`) remains strictly `CHARACTER_ASSERTION`, NOT verified proof of benevolent preservation. Competing readings (predatory theatrical experimenter vs. antinomian banished aunt testing authentic love) remain explicitly open.

### 5.4 The Five Elder Sisters (`リサ`, `ルナ`, `ラウラ`, `レア`, `ローザ`)
- **Lisa (`リサ` — blue hair, layered bangs + feathered cheek-locks, yellow-green irises):** Calm/stubborn child (`00:29`–`00:37`, Cue 7 `え？`); uniquely empathetic eye-level caretaker to toddler Lara (`01:58`–`02:12`, `03:39`–`03:42`); yet violently conditioned by anti-human dread (`03:56`–`04:13` doll panic); blissfully affectionate toward a glowing deep-sea anglerfish while speaking Cue 110 (`07:28`–`07:30`, `元気なら元気で うるさいけどね`, refuting CSV `LUNA` and Spec B `LEA`); steadies weeping Luna in the ruin mirror (`17:30`–`17:37`). Strong anatomical **`[INF]` match** to the silent 2026 blue-haired smartphone watcher (`21:55`–`21:58`, fin-ear lines + glowing crimson-flaring royal ring).
- **Luna (`ルナ` — red hair with ahoge, yellow-green irises):** High-energy, physically affectionate sister (`01:07`–`01:16` bite scream, `01:25` chase, `05:22` spire visit, `07:20`–`07:36` poking pink dumbo octopus while teasing Lara), yet reproduces palace orthodoxy laterally through teasing dismissal (`大バカよ`, `05:47`, mimicking Lea's cool hands-behind-head float) and collapses in fearful blame during the catastrophe (`17:31`–`17:37`).
- **Laura (`ラウラ` — curled red hair, bone/feather hairpin, magenta-red eyes):** Aristocratic decorum keeper who regulates younger sisters via Rowan's gaze (`00:38`–`00:41`), panics comically over Rowan's statue head (`01:51`–`01:57`), covers her mouth in horror during Lara's tribunal (`08:34`–`08:35`), prays tearfully in crisis (`17:30`–`17:37`), and is the unconscious sister cradled in dying Rowan's arms (`18:41`–`19:18`, `000989`).
- **Lea (`レア` — dark blue hair swept back without bangs, amber-gold eyes, angular white earrings):** Relaxed, husky-alto, tomboyish observer (`00:38`, `01:27`–`01:30` `小さいときのあんたみたいだな ルナ`, `01:55`), playfully hugging/carrying squirming Luna at the palace gate (`02:27`–`02:31`, `000129`), breaking composure only during the palace disaster (`17:31`, `000948`).
- **Rosa (`ローザ` — pinkish-red hair, white headband):** Sleepy, wryly amused observer (audibly yawning at Lara's birth `00:38`–`00:39`; smirking finger-to-cheek watching Laura wrestle toddler Lara `01:55`–`01:57`; warm bedtime `ララ おやすみ` `04:18`).

### 5.5 Human Prince (`王子`), Mari Otsu (`大津茉里`), & Supporting Ensemble
- **Human Prince (`王子`):** Visibly bored in his carriage (`12:32`–`12:34`), genuinely gentle and amused during mute courtship (`12:53`–`13:43`), yet keeps his eyes open during the kiss (`13:59`–`14:02`), violently shoves Lara (`14:03`–`14:04`, exact `14:02` sensory trigger visually unshown -> `GENUINELY_OPEN`), draws his dagger calling her `醜くおぞましい` (`14:16`–`14:37`), and recoils in stunned shock at her bloodless collapse (`15:08`, `000821`) and in a 3-frame horror flash as the eye-inscribed dagger levitates (`15:46.4`, `E01_diag2`).
- **Mari Otsu (`大津茉里`):** Named in the cold-open August 23, 2026 U18 National Junior Boxing championship certificate (`女子バンタム級 優勝`, `女子最優秀選手賞`). Grounded, athletic, protective of her agitated goldfish **Gon-chan** (`21:45` `もー！どうしてん ゴンちゃん……` in natural Shiga/Kansai dialect; carefully sets bowl upright between her planted feet at `22:18`), deadpan tracking Lara (`……ん？` x3, `22:00`–`22:08`), biting her red boxing-glove laces tight (`22:17.57`), snapping gloves (`22:18.17`), executing a crisp **left uppercut + horizontal straight left** (`22:18.5`–`22:25`) that knocks Rowan's ring loose, and delivering the calm deadpan retrospective VO `これが…… 出会い` (`22:28`–`22:30`).
- **Preserved Minor & Ordinary-Life Ensemble:** Genuine **Elderly Wet Nurse (`老婆`, `17:48`–`17:55`, `000959`)** distinct from Grace's Act I impersonation; nervous blond-bob **Royal Attendant (`従者`)** & masked **Palace Guards**; loyal **Human Sailors (`船員`, `06:23`–`06:58`)**; genial uncaptioned **Carriage Minister (`大臣`, `12:31`–`12:39`, `12:54`)**; tight-lipped **Banquet Noblewoman (`13:15`–`13:18`, `000711`/`000714`)** & court staff illustrating surface social policing; **2026 Otsu street life** (unidentified Cue 316 caller, *Tobita-kun* traffic cutout, barking Shiba Inu, lit **HEIWADO** supermarket, cropped third boxer in cold-open photo).

### 5.6 Lara–Mari Dyad Baseline (Strictly E01-Bounded)
E01 pairs two deliberately asymmetric moments: (1) the **nighttime arrival (`21:59`–`22:30`)**, where blunt athletic reflexes replace 1792's fragile courtly idealization and physically knock Rowan's royal ring free between their faces, named strictly as `出会い` ("meeting"); and (2) the **cold-open flash-forward photograph (`00:04`–`00:11`)**, showing Mari's modest athletic pride beside Lara's ecstatic celebration of Mari's championship. Consistent with methodological discipline, E01 confirms warm future companionship and tonal inversion without yet authorizing romantic, platonic, or familial classification.

---

## 6. Japanese Language and Vocal Performance Findings

### 6.1 Linguistic Architecture & Register Contrast
- **00:00–21:42 (1777–1792):** 100% Standard Japanese / stylized literary *yakuwarigo* (Rowan's archaic sovereign `われわれ`/`わが〜`/`〜てはならん`/`禁ずる`; Grace's rakish gothic `〜のさ`/`〜ぞ`/`案ずるな` disrupted by modern loanwords `プレゼント`/`プリンセス`; Lara's princess-feminine `〜わ`/`〜のよ`/`お父さま`/`仰った`; Lea's casual tomboyish `〜だな`; Carriage Minister's deferential courtier keigo `〜ですなあ`/`〜ておりますと`).
- **21:45 (`西暦2026年 滋賀県大津市近辺`):** Instantaneous sociolinguistic whiplash via Mari Otsu's **`もー！どうしてん ゴンちゃん……`** (Cue 317)—authentic **Shiga/Kansai dialect (`どうしてん` = Standard `どうしたの？`)** with natural Kansai pitch cadence collapsing 21 minutes of fairy-tale archaism in a single utterance.
- **Core Lexical Motifs Verified Across Audio & Text:**
  1. **`醜い` Cross-Species Symmetry:** Merfolk indoctrination (Lisa `04:07`, Rowan `05:07`/`08:15`) -> Lara's quiet interrogation (`08:31`) -> Human Prince's verbatim mirror (`14:32` `その醜くおぞましい姿で`) -> Lara's fatal self-application (`15:34`–`15:39` `わたしって…… 醜かったんだ……`) -> answered paratextually by OP-as-ED chorus lyric `醜さも私` (`23:17`).
  2. **Rowan's Dying Lexical Conversion (`姫君` -> `プリンセス`):** Rowan and Laura use native `姫君` exclusively (`00:50`, `01:46`, `04:41`) while Rowan mocks Grace's `プリンセス` (`02:33`, `02:39`). Dying at `19:08` (Cue 276), Rowan adopts **`プリンセスであるお前が`** himself, linguistically marking his orthodoxy's collapse.
  3. **Strict Acoustic Continuity of Lara's Stolen Voice (`12:12`–`16:16`):** Zero diegetic voiced speech or screams while human (only aspirated breaths/panting), contrasted with reverberant internal monologue (`14:51`–`15:39`), restored audible speech upon mermaid rebirth (`16:07`–`16:19`), and preserved voice in 2026 (`21:38`–`21:42`).
  4. **Signature Vocal Performances:** Seamless mid-sentence vocal morph from raspy crone to dark velvety contralto (`02:48`–`02:54`, Cue 44); Grace's mocking high-pitched maiden ventriloquism snapping to predatory contralto (`09:50`–`10:02`); sudden grave philosophical sincerity on the Rousseau aphorism (`11:25`–`11:45`); Grace's uncaptioned breathless epiphany (`15:11`–`15:19`); Rowan's frayed dying `愛している` (`19:21`); Lara's unfiltered choking sobs snapping to defiant `そうよっ！` (`19:30`–`20:17`); Mari's 3-beat `……ん？` + kiai + deadpan `これが…… 出会い` (`22:00`–`22:30`).

### 6.2 Verified `SUBTITLE_DIVERGENCE_SUSPECTED` & Speaker-Attribution Corrections
*(Primary ABEMA Japanese `TXT` preserved verbatim; divergences verified via Principal + Spec B + Critical Reviewer lossless FLAC clips.)*

| Calibrated Time | Cue ID | ABEMA `TXT` (Preserved) | Verified Audible Japanese / Correction | Critical Review Status |
|---|---|---|---|---|
| `00:49`–`00:50` | Cue 15 | `わあーー` | Aspirated breathy awe gasp **`はぁーー`** (Young Luna/Lisa, NOT Rowan) | `SUBTITLE_DIVERGENCE_SUSPECTED` (Confirmed) |
| `02:14`–`02:19` | Cue 35 | `貴殿の娘ララは` | Clearly pronounced **`あなたの娘ララは`** (`anata no`, likely unglossed script *gikun* or booth change) | `SUBTITLE_DIVERGENCE_SUSPECTED` (**CONFIRMED**) |
| `04:00`–`04:04` | Cue 66 | `……捨てちゃいなさい！` | Clearly audible trailing exclamation **`もうー！`** at `04:04` omitted from ABEMA CC | `SUBTITLE_DIVERGENCE_SUSPECTED` (**CONFIRMED**) |
| `06:23`–`06:25` | Cue 100 | `消せー！` | Clearly audible **`火を消せー！`** amid overlapping crew yells | `SUBTITLE_DIVERGENCE_SUSPECTED` (**CONFIRMED**) |
| `09:13`–`09:15` | Cue 138 | `ハッ…ん……` | Conflates two speakers: **Lara's gasp `はっ！`** (`09:13`) + **Grace's jellyfish-chewing hum `ん〜`** (`09:14`–`09:15`) | `SUBTITLE_DIVERGENCE_SUSPECTED` (Confirmed) |
| `11:59`–`12:02` | Cue 188 | `さようなら ララ` | Whispered `sa—yo-o—na—ra` with audible `/oː/` sustain — phonetically ambiguous between whispered 5-mora `さようなら` and drawn-out 4-mora `さよ〜なら` | `PARTIALLY_SUPPORTED` / **`GENUINELY_OPEN`** (Downgraded by CR) |
| `12:31`–`12:39` | Adj. Cue 190 | *(Completely omitted)* | Entire speaking turn of credited **Carriage Minister (`大臣`)** audible under Grace's VO: **`実に見事な青空ですなあ……`** / **`こう晴れておりますと、城の外に出たくなるもので……`** | `SUBTITLE_DIVERGENCE_SUSPECTED` (**CONFIRMED — Major Omission**) |
| `13:30`–`13:34` | Cue 206 | `アッハハハ` | Lara voiceless breath-giggle + Prince quiet soft chuckle (`ふっ…あはは`) + uncaptioned soft voiced **`うん`** | `SUBTITLE_DIVERGENCE_SUSPECTED` (**CONFIRMED**) |
| Multiple windows | Nonverbal | *(Uncaptioned)* | Key dramatic/comic nonverbals omitted from CC: Luna's palace scream (`01:13`–`01:16`), Crone's slit-eye wheeze (`02:05`), Lara's enchanted breaths (`06:51`–`06:53`), Rowan's `ん？` (`08:23`) & pre-verdict exhale (`08:41`), Grace's breathless mirror epiphany (`15:11`–`15:19`), and **17 s comic climax (`22:05`–`22:22`: Lara Doppler scream + Mari stammers + 2 boxing kiai)**. | `SUBTITLE_DIVERGENCE_SUSPECTED` (Nonverbal Omissions) |

- **Verified Speaker-Attribution Corrections to Secondary CSV Index (`dialogue_index.csv`):** 13 cues corrected, most critically **Cue 7 (`00:31`, `え？`) -> Young Lisa** (not Luna), **Cue 110 (`07:28`, `元気なら元気で うるさいけどね`) -> Lisa** (not CSV's `LUNA` and not Spec B's `LEA`), **Cue 114 (`07:43`, `お父さま！？`) -> Lara** (not Laura), **Cue 190 (`12:32`) -> Grace VO** (not Minister), and **Cue 316 (`21:43`, `まり！急げ！`) -> `GENUINELY_OPEN`** (not CSV's `SIGN`). Verified 3 intentional intra-episode flashback wording variations confirmed in both audio and `TXT` (Cues 81 vs 221, 96 vs 222, 159 vs 246).

---

## 7. Cinematographic, Musical, Editing, and Sound-Design Findings

- **Chromatic & Lighting Architecture:** Warm amber cold-open wood/photo frame (`00:04`–`00:11`, blue wavy photo border prefiguring water) -> partitioned bioluminescent palace -> bold **chromatic bifurcation in the Tribunal (`07:50`–`08:47`)** bathing Rowan and Lara in icy monochrome cobalt-cyan blue while the watching sisters stand in warm rosy magenta-pink (punctured by Lara's golden sunlit Prince memory flash at `08:19`–`08:20`, then veiled behind translucent leaf-veined glass at `08:43`–`08:47`) -> murky slate-teal dungeon/ruins punctuated by electric cyan potion, underwater fiery orange embers (`10:52`), and hot magenta mirror energy -> sunlit rococo pastels collapsing into desaturated silver-black crescent-moon nocturne (`13:47`–`15:48`) -> royal-cobalt 2026 Otsu beneath a giant golden full moon, dropping to flat graphic crimson on Mari's combat lock (`22:16`) and ultramarine-cobalt on credits (`22:30`–`24:00`).
- **Music Dramaturgy (`M-01`–`M-17`, 100% Nondiegetic):** Complete 17-cue map verified by Specialist C (`SYL_AV_E01_SPEC_C_FORM.md` §6.1). Key state-changing (`M3`) pivots: `M-02` collapsing into low ominous drone on the Crone's golden slit-eye (`02:05`); `M-07` entering on the sinking Prince (`06:35`) and continuing in hypnotic counterpoint over the burning ship and screaming sailors (`06:55`–`06:58`); `M-09` snapping dead on the dungeon mirror shatter (`10:21`); lush romantic waltz `M-11` snapping violently dead on the Prince's shove (`14:04`); `M-12` dropping abruptly to silence on Starlight Sigil #7 (`15:33`) right before Lara's `醜かったんだ……`; `M-14` vacating the mix after Rowan's final mirror explodes (`19:31`); `M-16` launching modern vocalise/pop-orchestral energy on the water-lotus eruption (`21:26`), exploding on Mari's punches (`22:18`–`22:25`) and cutting dead on black (`22:26`); closing with on-screen designated `オープニングテーマ「さよならララ」` (`M-17`, `22:31`–`24:00`, E01 OP-as-ED convention).
- **Strategic Absence of Music:** Deliberate unscored stretches expose vulnerability and shock: `35 s` silent beach stumble + title overlay (`12:03`–`12:38`); `25 s` brutal post-shove reversion & dagger standoff (`14:04`–`14:29`); **`79 s` unscored stretch** spanning Lara's self-condemnation, foam dissolution, clam rebirth, fish-bite gag, and whale-bone ruins (`15:34`–`16:53`); **`55 s` raw weeping breakdown** (`19:30`–`20:25`); deadpan coda (`22:26`–`22:30`).
- **Editing, Sound-Image Counterpoint, & Signature Motifs:**
  - *Pacing Curve:* Overall `347` detected shots (`4.15 s` mean ASL; noting `scene_threshold=0.3` dark-scene undercounting at `10:54`–`11:41`), peaking in S14's 2026 Otsu arrival (`25.2 CPM`, `2.38 s` ASL) and sub-second boxing cuts (`22:16`–`22:21`).
  - *Sound Bridges:* Rising motorboat/watercraft engine J-cut over cold open (`00:01`–`00:11`); Grace's echoing laughter L-cutting from dark throne room into sunlit reef (`03:33`–`03:35`); acoustic membrane filter consistently switching between low-pass underwater resonance and crisp high-frequency surface air.
  - *8-Pointed Chromatic Starlight Sigil:* Appears 8× as a non-diegetic black-card sigil (`00:14`, `04:14`, `06:54`, `13:54`, `15:07`, `15:09`, `15:33`, `21:23`) before **erupting diegetically from Lara's glowing chest at death (`15:41`–`15:44`)**.
  - *Celestial & Craft Signatures:* Incomplete monochrome crescent moon (`1792` inverted balcony symmetry `13:55` vs `14:20`) vs. towering golden full moon (`2026`); distinctive stylized 2D liquid animation (water-lotus/white water-roses `21:14`–`21:31`, corroborated by on-screen `ウォーターアーティスト` credit at `22:34`), cleanly distinguished from TV production economy (held dialogue poses, recycled flashbacks, typographic premiere credits).

---

## 8. Independent Specialist Contributions

All three specialists ran in isolated conversations (`blind_order_achieved: true`, zero access to Principal notes, sibling drafts, or canonical corpus) and verified direct `CONTINUOUS_AV` perception across all 4 segments (`00:00`–`24:00`):
- **Specialist A — Characterization & Interpersonal Behavior** ([SYL_AV_E01_SPEC_A_CHARACTER.md](SYL_AV_E01_SPEC_A_CHARACTER.md)): Identified `大津茉里`, `第22回`, `2026(令和8)年8月23日`, and Lara's identity in the cold-open photo via clean stills; preserved all five elder sisters' distinct kinetic baselines (including the `02:27`–`02:31` gate cutaway); identified **Laura** + second collapsed sister in Rowan's final mirror (`000989`); spotted Lara's fin-ears and mid-flight tail-to-legs transition (`21:35`–`21:51`); kept the `15:06`–`15:08` elision disciplined.
- **Specialist B — Japanese Language & Vocal Performance** ([SYL_AV_E01_SPEC_B_LANGUAGE.md](SYL_AV_E01_SPEC_B_LANGUAGE.md)): Discovered Rowan's dying lexical conversion (`姫君` -> `プリンセス`, `19:08`), the `醜い` cross-species mirror, strict acoustic continuity of Lara's stolen voice, Mari's `どうしてん` Shiga/Kansai whiplash, Grace's mid-sentence vocal morph and maiden ventriloquism, **8 audible-vs-ABEMA divergences** (including the completely uncaptioned Carriage Minister dialogue `12:31`–`12:39` and Cue 35 `貴殿` vs `あなた`), and 13 CSV attribution corrections.
- **Specialist C — Audiovisual Form & Directorial Construction** ([SYL_AV_E01_SPEC_C_FORM.md](SYL_AV_E01_SPEC_C_FORM.md)): Produced the complete calibrated 17-cue musical map (`M-01`–`M-17`) and 10 strategic-silence catalog (highlighting the `79 s` and `55 s` unscored peaks), mapped the chromatic blue-vs-pink tribunal lighting, traced all 9 appearances of the 8-pointed starlight sigil (non-diegetic -> diegetic chest eruption), identified Grace's matching white star-flower ornament (`11:06`, `18:01`), caught `manifest.csv` dark-scene cut undercounting, and systematically flagged high-priority `>1.0 fps` escalation windows.

---

## 9. Critical Review and Material Disagreements

The **Independent Critical Reviewer** ([SYL_AV_E01_CRITICAL_REVIEW.md](SYL_AV_E01_CRITICAL_REVIEW.md), `blind_order_achieved: true`) independently inspected all 4 MP4 segments, 35 clean 1080p stills, all 8 diagnostic strips, plus freshly GPU-decoded **`24 fps` (`15:07.30`–`15:08.55`)** and **`6 fps` zoomed (`22:18.00`–`22:22.67`)** strips, 1:1 trophy/certificate crops, and 14 lossless FLAC-derived audio clips.

### 9.1 Adjudicated Disagreements (`D1`–`D7`)
- **`D1` (`15:04`–`15:12` Collapse vs. Stabbing) — `CORRECTED` + `GENUINELY_OPEN`:** Refuted Spec B's `"Prince stabs Lara"`, Spec C's `"Lara leans into dagger"` / `"wet pierce SFX"`, Principal's `"slash SFX"`, and preliminary reading of `15:07.8` motion-smear as sea-foam. Verified: dry sideways collapse (`15:06.2`–`15:06.8`), `~0.65 s` Starlight #5 blackout, dry bloodless hand/torso slap on stone + dry thud & metallic dagger clatter (`15:07.6`–`15:08.3`), foam starting only at `15:12`. Exact causal mechanism inside the `~0.65 s` blackout stays `GENUINELY_OPEN`.
- **`D2` (`07:28` Sister & `21:55` Watcher) — `CORRECTED` + `PARTIALLY_SUPPORTED`:** Definitively proved **Lisa** pets the anglerfish AND speaks Cue 110 (`07:28`, refuting CSV/Spec A `LUNA` and Spec B `LEA`). Confirmed `21:55`–`21:58` watcher as strong **`[INF]` Lisa** (bangs/cheek-locks/yellow-green eyes/fin-ear lines), revealed the **active crimson glow ignition of her royal ring across `21:56.2`–`21:56.9`** missed by all four blind drafts, and removed Spec C's unsupported `"filming"`.
- **`D3` (`21:43` Cue 316 `まり！急げ！`) — `CORRECTED` + `GENUINELY_OPEN`:** Retracted Principal's premature `"talking goldfish"` assertion; wide shot shows Mari alone, Gon-chan's mouth never animates speaking, and neither Gon-chan nor a 2026 caller is credited in E01 -> `GENUINELY_OPEN`.
- **`D4` (`22:15`–`22:25` Mari's Punches) — `CORRECTED` (All 4 Drafts):** Replaced Principal's `"flurry + straight right"` AND Specialists A/B/C's `"single rising uppercut"` with the verified **2-punch left-handed sequence** (`22:18.5` held rising left uppercut across `~3 s` pullback -> `~22:21.67` horizontal straight left knocking Rowan's ring loose).
- **`D5` (`00:04`–`00:11` Cold Open) — `CORRECTED` (Principal) / `CONFIRMED` with nuance (Spec A):** Confirmed `第22回`, `2026(令和8)年8月23日`, `大津茉里`, Lara's identity, and joyful open-mouthed laugh with happy tear (retracting `第20回` and `"sticking tongue out"`).
- **`D6` (Audible vs. ABEMA Divergences) — `CONFIRMED` on Cues 35, 66, 100, 206, & uncaptioned Minister (`12:31`–`12:39`); `GENUINELY_OPEN` on Cue 188 (`11:59`–`12:02`):** Isolated lossless audio showed audible sustained `/oː/` on Grace's whispered `さよーなら`, downgrading Spec B's 4-mora claim to genuine phonetic ambiguity.
- **`D7` (Rowan's Cradle, `14:02` Trigger, Grace's Clams) — `CONFIRMED` on Laura + 2nd sister (`000989`); `GENUINELY_OPEN` on `14:02` recoil trigger & Grace's veracity:** Corrected Spec A's `"detects her non-human shift"` at `14:02`, kept Grace's clam claim strictly `CHARACTER_ASSERTION`, and moderated Principal's `"directly undermines"` to unresolved tension.
- **Four Reviewer-Selected Non-Focal Passages Audited (`NF-1`–`NF-4`):** Restored ordinary-life sisterhood (`00:18`–`01:15`), `02:27`–`02:31` 4-sister gate cutaway (Lea carrying Luna, correcting Spec C's `"Lara"`), human court minor actors & disapproving banquet noblewoman (`12:31`–`13:26`), genuine `老婆` (`17:48`–`17:55`, `000959`), and 2026 Otsu street fixtures (*Tobita-kun*, Shiba Inu, **HEIWADO**).

---

## 10. Claim-Level Reconciliation with Existing Canonical Corpus (Post-Freeze)

*Consulted strictly AFTER Principal observation freeze, independent Specialists A/B/C completion, and blind Critical Review completion.*
*Target canonical documents: `SYL_EP01_DEEP_READING.md` (v1.0, `V1_JP_AUDITED`) and `SYL_BLOCKERS_AND_EVIDENCE_DEBTS.md` (v1.13, E01 slice).*

### 10.1 Reconciliation of Provisional Canonical Claims (`SYL-C0001`–`SYL-C0006`) & Factual Narrative Statements

| Existing Claim / Locator | Transition | Inspected Interval & Route | Observation Status | Reconciliation Analysis & Proposed Revised Formulation | Confidence & Justification |
|---|---|---|---|---|---|
| **`SYL-C0001`** *(Curiosity precedes the prince; wider appetite older than romantic investment)* | **`STRENGTHEN`** | `00:53`–`07:20` (`CAV` + `FRM` + `TXT`) | `ANCHORED` | Strongly reinforced and deepened by audiovisual performance: newborn Lara's deadpan tactile appetite (`01:00`), toddler Lara's flat bored expression in the reef (`03:37`) flipping instantly to radiant wonder at the human doll (`03:46`–`04:13`), quiet bedtime smuggling of the doll head (`04:25`–`04:31`, fond `へんなの`), wistful solo piano in her secret grotto (`05:53`–`06:11`), and dutiful first instinct at the burning ship (`06:31`) all confirm exploratory appetite precedes and exceeds romantic fixation. | **High** — Convergent across all 5 passes. |
| **`SYL-C0002`** *(Rowan fuses genuine paternal love with doctrinal violence; last-light sacrifice complicates without retracting regime)* | **`STRENGTHEN`** | `00:40`–`00:45`, `02:14`–`03:32`, `04:35`–`05:21`, `07:39`–`08:56`, `17:16`–`19:22` (`CAV` + `AO` + `FRM`) | `ANCHORED` | Existing static reading performed exceptionally well here and receives major vocal/visual strengthening: Rowan's rare warm micro-smile + Cue 77 `ん` (`04:50`), 2-second wounded brow furrow + `ん？` (`08:21`–`08:23`), icy monochrome blue tribunal lighting + chilling uncaptioned exhale (`08:41`) before freezing behind veined glass (`08:43`), and finally his hoarse, broken rattle cradling unconscious **Laura** (`000989`) while undergoing the **lexical conversion `姫君` -> `プリンセス` (`19:08`)** yet retaining `罪深くとも` and `受け取らねばならない`. | **High** — Acoustic decay + lexical swap decisively anchor both competing readings. |
| **`SYL-C0003`** *(Grace enables Lara's self-authorship through choices whose information, costs, voice, and success conditions Grace controls)* | **`STRENGTHEN`** + **`REVISE`** *(nuance on Grace's non-omniscience)* | `02:05`–`03:35`, `09:04`–`12:03`, `13:35`–`15:19`, `17:16`–`21:25` (`CAV` + `AO` + `FRM-HI`) | `ANCHORED` | Strongly corroborated by Grace's seamless crone-to-witch vocal morph (`02:48`–`02:54`), mocking maiden ventriloquism (`09:50`–`09:58`), sudden dignified Rousseau register (`11:25`–`11:45`), and matching white star-flower ornament (`11:06`, `18:01`). **Material AV nuance added:** Grace is *genuinely caught off guard* at `15:10`–`15:19`—pivoting from flat boredom (`14:23` `つまらん結末`) to uncaptioned gasps, rapid awed panting, and an exhilarated grin when Lara's heart breaks the mirror. Also note Grace's shell-preservation account (`20:22`–`20:36`) must remain tagged `CHARACTER_ASSERTION`. | **High** — Directly observed vocal and facial reversal at `15:10`–`15:19`. |
| **`SYL-C0004`** *(Distinguishes `本当の愛` from `恋心` while establishing sincere male-directed love; failed prince cannot decide later taxonomy)* | **`PRESERVE`** + **`STRENGTHEN`** | `12:26`–`15:48` (`CAV` + `AO` + `TXT` untouched ABEMA) | `ANCHORED` | Untouched ABEMA verification confirms verbatim wording of `恋心`, `本当の愛`, and `声ならぬ光` (0 diffs). Continuous AV deepens the asymmetry: Lara's strictly enforced voicelessness (`12:12`–`15:47`, pure voiceless breath vs. Prince's speech), open-eyed Prince vs. closed-eyed Lara at kiss (`13:59`–`14:02`), and Lara's serene forgiving smile (`15:01`–`15:06`) triggering the mirror shatter despite romantic rejection. | **High** — Verified across untouched ABEMA witness and continuous AV. |
| **`SYL-C0005`** *(Lara's self-condemnation internalizes the kingdom's beauty/ugliness binary)* | **`STRENGTHEN`** | `04:07`, `05:07`, `08:15`–`08:34`, `14:30`–`15:39`, `23:17` (`CAV` + `AO` + `TXT`) | `ANCHORED` | Dramatically amplified by sound design and vocal delivery: `M-12` cuts to total silence on Starlight Sigil #7 (`15:33`), leaving Lara's childlike `ねえ お父さま……` and frail, hollowed, non-accusatory `わたしって…… 醜かったんだ……` (`15:34`–`15:39`) completely exposed inside the `79 s` unscored void—and directly answered paratextually by OP-as-ED lyric `醜さも私` (`23:17`). | **High** — Direct acoustic/silence corroboration. |
| **`SYL-C0006`** *(2026 Lara/Mari contact designated a meeting and staged as rescue/collision; emotional category not yet established)* | **`REVISE`** + **`PRESERVE`** *(caution)* | `00:00`–`00:13`, `21:25`–`22:30` (`CAV` + `FRM-HI` `4–6 fps` + 1:1 crops) | `ANCHORED` | **Materially revised in staging & framing, while preserving relational caution:** (1) E01 does NOT stage Mari's interception as a gentle "rescue/collision"—Mari sets Gon-chan's goldfish bowl upright, laces red boxing gloves with her teeth, and executes a **2-punch left-handed boxing interception** (held rising left uppercut + horizontal straight left, `22:18.5`–`22:25`) knocking Rowan's ring loose in slow motion; (2) the existing reading missed the **cold-open flash-forward (`00:04`–`00:11`)** naming **`大津茉里`** on her August 23, 2026 boxing certificate alongside joyfully laughing **Lara**—previewing warm future companionship while still leaving specific relational classification (`romantic`/`platonic`/`familial`) rightly **`OPEN`** at E01. | **High** — Forensic `6 fps` strip + 1:1 native crops. |
| **Factual Error #1:** `SYL_EP01_DEEP_READING.md` L33, L55 (`SYL-E01-S03`), L125 *(Attributes the reef human-doll outing and anti-human panic to **Luna**)* | **`REJECT`** / **`REVISE`** | `01:58`–`04:13`, `07:25`–`07:36` (`CAV` + `E01_diag6` + `000205`, `000415`) | `ANCHORED` | **Definitive sister-identity correction:** The blue-haired sister who empathically takes toddler Lara outside (`01:58`–`02:12`), panics over the human doll (`03:56`–`04:13`), and later affectionately pets the glowing anglerfish while speaking Cue 110 (`07:28`–`07:30`) is **Lisa (`リサ`)**, NOT Luna (`ルナ`)! Luna (red hair + ahoge) is the teasing companion on the age-10 spire (`05:22`) and bedroom dumbo-octopus beat (`07:25`). Reassigning `SYL-E01-S03` to **Lisa** establishes Lisa's foundational duality (deepest empathetic ally + deeply conditioned anti-human dread) right in E01. | **High** — Verified visually and vocally across Principal, Spec A, and Critical Reviewer. |
| **Factual Error #2:** `SYL_EP01_DEEP_READING.md` L45, L65, L113 *(Calls Gon-chan Mari's **"dog Gon"**)* | **`REJECT`** / **`REVISE`** | `21:43`–`21:54`, `22:18` (`CAV` + `001176`, `001177`, `E01_diag7`) | `ANCHORED` | **Definitive pet-species correction:** **Gon-chan (`ゴンちゃん`) is a black-and-orange goldfish** carried in Mari's red-rimmed glass bowl (`21:45`–`21:48`, set safely between Mari's feet at `22:18`). The barking Shiba Inu (`21:53`, Cue 319) is a separate neighborhood dog beside a *Tobita-kun* traffic cutout. (Also note Cue 316 `まり！急げ！` speaker remains `GENUINELY_OPEN` in E01.) | **High** — Unmistakable visual proof in `001176`–`001177`. |
| **Factual Error #3:** `SYL_EP01_DEEP_READING.md` L41, L61 (`SYL-E01-S09`) *(Places betrayal/reversion on a **"later voyage / ship"** and gives Prince a **"sword"**)* | **`REVISE`** | `13:41`–`15:48` (`CAV` + `E01_diag1`, `E01_diag2`, `E01_diag4` + `24 fps`) | `ANCHORED` | The riverboat row (`13:41`–`13:43`) ends peacefully; the betrayal occurs at night atop a **monochrome black spiral castle tower balcony beneath a crescent moon** (`13:47`–`15:48`) during an interrupted kiss (`13:59`–`14:04`), and the Prince draws an ornate **dagger** (not a sword), which drops cleanly on stone (`15:08`) and later levitates manifesting an opening eye-sigil (`15:45`–`15:46`) that horrifies the Prince (`3-frame` flash). | **High** — Verified at 5 fps & 24 fps. |
| **Major Omission #1:** Cold open (`00:04`–`00:11`) & 2026 blue-haired watcher (`21:55`–`21:58`) | **`REVISE`** *(additions)* | `00:04`–`00:11`, `21:55`–`21:58` (`CAV` + `000006`, `001192`, `001193`, `E01_diag7`) | `ANCHORED` | Existing reading omits both bookend mysteries: (a) the cold-open August 23, 2026 U18 boxing trophy/certificate naming **`大津茉里`** beside laughing **Lara**, and (b) the audience-only `21:55`–`21:58` 2026 blue-haired smartphone watcher (`[INF]` **Lisa**) whose dark navy-blue royal ring **actively flares bright glowing crimson-red (`21:56.2`–`21:56.9`)** as Lara streaks across Otsu. | **High** — Direct 1080p & `3 fps` strip verification. |

### 10.2 Disposition of E01 Evidence Debts (`SYL-D0001`, `SYL-D0002`, `SYL-D0003` — E01 Slice)

| Debt ID | E01 Assigned Scope | Verification Route & Evidence Anchors | Acceptance Condition Met for E01? | E01 Slice Disposition |
|---|---|---|---|---|
| **`SYL-D0001`** | E01: `08:21`–`08:53`, `11:08`–`11:46`, `14:23`–`15:39`, `18:57`–`19:22`, `21:25`–`22:32` | Direct native stereo audio (`CAV` across `E01_seg1`–`seg4` by Principal + Specs A/B/C + CR) + 14 lossless FLAC-derived verification clips audited by CR; full vocal baselines, music (`M-01`–`M-17`), strategic silences, comic timing, uncertainties, and counterreadings documented. | **YES** (all 5 E01 intervals + full episode `00:00`–`24:00` covered with route, source ID, uncertainty, and counterreadings). | **E01 Slice: `PROVISIONALLY_SATISFIED`** *(Series-wide debt remains `OPEN` pending E02–E12)* |
| **`SYL-D0002`** | E01: `05:57`–`07:02`, `11:46`–`16:23`, `20:44`–`22:32` | Continuous `1.0 fps` video (`CAV`) across `100%` of E01 + GPU high-fps (`4–24 fps`) escalation strips on every load-bearing rapid motion/sync window (`10:19`–`10:22`, `13:59`–`14:06`, `15:04`–`15:12` at 5 & 24 fps, `15:43`–`15:49`, `21:54`–`21:59`, `22:15`–`22:25` at 4 & 6 fps); sub-second events outside escalated strips kept strictly bounded. | **YES** (all 3 E01 intervals inspected continuously + escalated to high-fps wherever motion/timing is load-bearing). | **E01 Slice: `PROVISIONALLY_SATISFIED`** *(Series-wide debt remains `OPEN` pending E02–E12)* |
| **`SYL-D0003`** | E01 cues `191`–`195`, `199`–`211`, `273`–`279`; high-impact terms `恋心`, `本当の愛`, `声ならぬ光`, `罪深い` | Untouched ABEMA `.srt` recovered & hashed (`source_inventory_verified.json`); automated full-cue diff proved **0 text changes** vs. aligned derivatives (`-0.153 s` constant shift); direct audio listening confirmed verbatim match for `恋心`, `本当の愛`, `声ならぬ光`, `罪深い` and cues `191`–`195`, `199`–`205`, `207`–`211`, `273`–`279` (while flagging Cue 206 `アッハハハ` over-normalization and 5 additional E01 audible-vs-ABEMA divergences separately). | **YES** (untouched witness recovered, derivative history proved lossless in text, and audible speech checked against text). | **E01 Slice: `PROVISIONALLY_SATISFIED`** *(Series-wide debt remains `OPEN` pending E02–E12; non-target E01 audible divergences routed to New Findings Register)* |

---

## 11. Previously Undocumented Findings (Summary Linked to New Findings Register)

Logged as `NF-E01-001` through `NF-E01-012` in `03_Provisional_Ledgers/SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md`:
1. **`NF-E01-001`:** Cold open flash-forward (`00:04`–`00:11`) proving Mari Otsu's full name (`大津茉里`), U18 boxing MVP date (`2026-08-23`), and Lara's exuberant celebration photo.
2. **`NF-E01-002`:** Carnivorous/tactile comic continuity of Lara across infancy (`01:00`, `01:11`), toddlerhood (`01:48`, `04:26`), and post-death rebirth (`16:05` sleepy fish-chomp callback).
3. **`NF-E01-003`:** Lisa vs. Luna correction across reef doll panic (`01:58`–`04:13`), anglerfish petting + Cue 110 (`07:28`), and `02:27`–`02:31` 4-sister gate cutaway (Lea carrying Luna).
4. **`NF-E01-004`:** Active glowing crimson-red ring ignition (`21:56.2`–`21:56.9`) on the unnamed 2026 blue-haired smartphone watcher (`[INF]` Lisa, fin-ear lines visible).
5. **`NF-E01-005`:** Forensic `24 fps` + lossless audio resolution of `15:06`–`15:08` (bloodless sideways collapse + dry thud & metallic dagger drop, zero stabbing) + `3-frame` horrified Prince reaction to the waking eye-sigil on the levitating dagger (`15:45`–`15:46`).
6. **`NF-E01-006`:** Grace's unscripted breathless epiphany (`15:10`–`15:19`) reversing bored dismissal (`14:23`) when Lara's love shatters her mirror, plus Grace's matching white star-flower ornament (`11:06`, `18:01`).
7. **`NF-E01-007`:** Rowan's dying lexical conversion (`姫君` -> `プリンセス`, `19:08`), cradling unconscious **Laura** (`000989`) + second collapsed red-tailed sister, and age-10 micro-smile (`04:50`).
8. **`NF-E01-008`:** Abrupt 2026 Shiga/Kansai dialect whiplash (`21:45` `もー！どうしてん ゴンちゃん……`), Gon-chan confirmed as goldfish (not dog), and verified 2-punch left-handed boxing choreography (`22:18.5`–`22:25`) knocking Rowan's ring loose.
9. **`NF-E01-009`:** Confirmed audible-vs-ABEMA divergences (`SD-E01-001` through `SD-E01-007`, headed by uncaptioned Carriage Minister keigo `12:31`–`12:39` and Cue 35 `貴殿` vs. audible `あなた`).
10. **`NF-E01-010`:** Chromatic blue-vs-pink tribunal architecture (`07:50`–`08:47`), `79 s` and `55 s` strategic unscored voids, 8-pointed starlight sigil evolving from non-diegetic cut card (8×) to diegetic chest eruption (`15:41`–`15:44`), and crescent-moon vs. full-moon celestial polarity.
11. **`NF-E01-011`:** Genuine elderly wet nurse (`老婆`, `17:48`–`17:55`, `000959`) distinct from Grace's Act I vocal-morph disguise (`02:48`–`02:54`).
12. **`NF-E01-012`:** 13 verified speaker-attribution corrections to secondary `dialogue_index.csv` and exact acoustic continuity of Lara's stolen voice (`12:12`–`16:16`).

---

## 12. Updated Longitudinal Ledger State

All 7 provisional longitudinal ledgers plus the New Findings / Subtitle-Divergence Register in `03_Provisional_Ledgers/` are updated concurrently with E01 closeout:
- `SYL_AV_OBSERVATION_AND_COVERAGE_LEDGER.md` (+18 anchored E01 observation intervals + 100% coverage row)
- `SYL_AV_CHARACTER_STATE_AND_BEHAVIOR_LEDGER.md` (+12 E01 character-state entries preserving Lara, Rowan, Grace, all 5 elder sisters, Human Prince, Mari Otsu, and minor/ordinary-life ensemble)
- `SYL_AV_LANGUAGE_AND_VOCAL_PERFORMANCE_LEDGER.md` (+10 E01 linguistic/vocal entries covering `醜い` symmetry, `姫君`->`プリンセス`, Shiga/Kansai `どうしてん`, vocal morph, voicelessness, and audible divergences)
- `SYL_AV_RELATIONSHIP_TRAJECTORY_LEDGER.md` (+6 directional dyads: Rowan↔Lara, Grace↔Lara, Lisa↔Lara, Luna↔Lara, Prince↔Lara, Mari↔Lara)
- `SYL_AV_FORM_MOTIFS_AND_MUSIC_LEDGER.md` (+9 E01 formal/motif/cue-architecture rows covering `M-01`–`M-17`, strategic silences, starlight sigil, chromatic lighting, rings, and celestial polarity)
- `SYL_AV_CLAIMS_COUNTEREVIDENCE_AND_REVISIONS_LEDGER.md` (+10 E01 reconciliation/revision rows covering `SYL-C0001`–`SYL-C0006` + 4 factual corrections/omissions)
- `SYL_AV_WORLD_RULES_AND_CAUSAL_EVIDENCE_LEDGER.md` (+6 E01 supernatural/causal evidence rows keeping `CHARACTER_ASSERTION` strictly separated from verified world law)
- `SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md` (+12 New Findings `NF-E01-001`–`012` & +7 Subtitle-Divergence rows `SD-E01-001`–`007`)

---

## 13. Outstanding Evidence Obligations & Open Questions Carried Forward

1. **Prince's `14:02` Recoil Trigger (`GENUINELY_OPEN`):** Unshown sensory cue triggering shove 6 s prior to visible ankle scaling (`14:09`).
2. **`15:06.95`–`15:07.60` Starlight Elision & Waking Dagger Eye-Sigil (`15:46`) (`GENUINELY_OPEN`):** Exact supernatural link between Lara's bloodless collapse, chest-light mirror shatter, and the blade's opening eye that horrifies the Prince.
3. **2026 Ring-Bearing Watcher (`21:55`–`21:58`) (`[INF]` Lisa, `GENUINELY_OPEN`):** Unconfirmed by name in E01; mechanism behind her modern freedom and actively glowing crimson ring remains open for E02+.
4. **Cue 316 (`21:43`, `まり！急げ！`) Speaker (`GENUINELY_OPEN`):** Visually unconfirmed and uncredited in E01 (off-screen caller vs. talking goldfish Gon-chan).
5. **Grace's Clam-Preservation Veracity & True Alignment (`CHARACTER_ASSERTION` / `GENUINELY_OPEN`):** Unverified whether Rowan and the sisters are genuinely alive in clams or who placed them there.
6. **Cold-Open Chronology (`2026-08-23`) & Cue 188 Whisper Mora (`11:59`) (`GENUINELY_OPEN`):** Relationship of August 23, 2026 trophy photo to arrival night; phonetic ambiguity between whispered `さようなら` and drawn-out `さよ〜なら`.
7. **Series-Wide Debts:** `SYL-D0001`, `SYL-D0002`, and `SYL-D0003` remain `OPEN` across `E02`–`E12`.

---

## 14. Durable Completion and Recovery Checkpoint (E01 Closeout)

- [x] Principal full-episode continuous AV inspection complete (`00:00`–`24:00`, 4 segments + 7 GPU diagnostic strips + frozen log).
- [x] Genuine independent multi-agent participation completed (`blind_order_achieved: true` across Specialists A, B, C and Critical Reviewer).
- [x] All specialist drafts and critical review preserved untouched on disk.
- [x] All material disagreements (`D1`–`D7`) adjudicated forensically; genuinely open questions explicitly preserved.
- [x] Post-freeze claim-level reconciliation against `SYL_EP01_DEEP_READING.md` and E01 debt slice complete.
- [x] All 7 provisional ledgers + New Findings / Subtitle-Divergence Register updated for E01.
- [x] Coverage claims match actual verified inspection; recovery checkpoint updated for E02 entry.
- **Next Authorized Operation:** Episode 02 (`E02`) full-episode blind multi-agent audiovisual audit (`01_Working_Media/E02/` pre-segmented and ready).
