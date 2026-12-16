---
document_id: SYL_AV_E10_SPEC_A_CHARACTER
series: さよならララ (Sayonara Lara)
episode: E10
episode_title_ja: 第10話「刃を持ったプリンセス」
specialist_role: Independent Blind Specialist A (Characterization & Interpersonal Behavior)
blind_order_achieved: true
freeze_state: FROZEN
primary_sources:
  working_av_segments:
    - E10_seg1_00m00s_06m10s.mp4 (720p, 1 fps video + continuous stereo audio)
    - E10_seg2_06m00s_12m10s.mp4 (720p, 1 fps video + continuous stereo audio)
    - E10_seg3_12m00s_18m10s.mp4 (720p, 1 fps video + continuous stereo audio)
    - E10_seg4_18m00s_24m01s.mp4 (720p, 1 fps video + continuous stereo audio)
  primary_mkv: "[SubsPlease] Sayonara Lara - 10 (1080p) [4D5D30D1].mkv (1440.125 s, 23.976 fps)"
  primary_ja_cc_srt: "さよならララ.S01E10.刃を持ったプリンセス.WEBRip.ABEMA.ja[cc].srt (341 cues)"
clock_calibration: "MKV = ABEMA - 0.139 s (verified across 5 early/mid/late lip-sync anchors)"
derived_assets_dir: "[external-av-audit-workspace]\\01_Working_Media\\E10\\spec_a"
derived_assets_count:
  native_1080p_stills: 28
  gpu_high_fps_contact_strips: 12
  total_inspected: 40
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Episode 10 Characterization & Interpersonal Behavior Audit (Specialist A)

## Epistemic Tag Legend
- **`CAV`**: Directly perceived continuous audiovisual observation (1 fps video + continuous stereo audio in `E10_seg1`–`E10_seg4`).
- **`AO`**: Directly perceived audio-only observation (vocal cadence, tremor, sighs, sobs, ambient sounds, tone/volume shifts; voice actors are never identified by ear).
- **`FRM`**: Directly observed native `1080p` single-frame still extracted via GPU NVDEC from the primary MKV.
- **`FRM-HI`**: Directly observed high-fps (`2.0`–`2.5 fps`) GPU contact-strip sequence capturing sub-second facial/postural/gaze transitions.
- **`TXT`**: Directly verified primary Japanese text (ABEMA CC SRT cues, ED credits, or onscreen diegetic Japanese text).
- **`INF`**: Grounded low-level inference directly supported by multiple primary cues.
- **`INT`**: Higher-order characterization or psychological interpretation; paired with competing explanations and counterexamples.
- **`CONV`**: Production convention guardrail (limited animation held cels, anime facial shorthand such as shadowed eyes/bangs/sweat drops/blush lines, static crowd cels) that must not be over-read as psychological proof.
- **`GENUINELY_OPEN`**: Ambiguity unresolved by E10's primary audiovisual evidence alone.

---

## 1. Perception Verification, Clock Calibration & Primary Grounding

### 1.1 Direct Perception & Sampling Limits
All four working segments (`E10_seg1`–`E10_seg4`) were viewed and heard chronologically once via `read_file`, and all 341 cues of the untouched ABEMA Japanese CC SRT were read in full (`TXT`). Because the working MP4 segments sample video at `1 fps` while retaining continuous stereo audio (`CAV`/`AO`), rapid sub-second eye shifts, blink beats, mouth onsets, hand clenches, and blocking changes were verified through 28 native `1080p` stills (`FRM`) and 12 GPU-decoded `2.0`–`2.5 fps` contact strips (`FRM-HI`), every one inspected directly via `read_file`.

### 1.2 Calibrated Clock & Lip-Sync Anchor Verification (`MKV = ABEMA - 0.139 s`)
All timestamps in this audit use the calibrated MKV episode clock (`MM:SS`). Five anchors spanning opening, mid-episode, and climax confirm the `-0.139 s` offset within strip sampling resolution (`0.4`–`0.5 s/panel`):

| Phase | ABEMA Cue & Start | Calibrated MKV | Spoken Line (`TXT`) | Observed Visual Mouth Onset (`FRM-HI`) |
|---|---|---|---|---|
| Early | Cue 8 (`00:00:24,224`) | `00:24.09` | 「大丈夫よ あなたを 迎えに来たの」 (Lisa) | `strip_01` Panel 17 (`00:24.0`) lips closed → Panel 18 (`00:24.5`) lips open mid-phrase. |
| Mid | Cue 119 (`00:10:38,405`) | `10:38.27` | 「……光……？」 (Lara) | `strip_05` Panel 9 (`10:38.0`) lips barely parted → Panel 10 (`10:38.5`) mouth open articulating. |
| Mid-Late | Cue 237 (`00:17:02,689`) | `17:02.55` | 「だれだ」 (Rowan) | `strip_07` Panel 9 (`17:02.2`) lips closed → Panel 10 (`17:02.6`) mouth open speaking. |
| Late | Cue 297 (`00:20:22,555`) | `20:22.42` | 「もう これっきりに して頂戴」 (Lisa) | `strip_10` Panel 15 (`20:22.0`) lips shut → Panel 16 (`20:22.5`) jaw open mid-line. |
| Climax | Cue 310 (`00:21:25,285`) | `21:25.15` | 「大津さん ごめん！」 (Luka) | `strip_11` Panel 22 (`21:24.5`) eyes shut/lips closed → Panel 23 (`21:25.0`) mouth wide open calling out. |

### 1.3 Episode 10 Credits & Strictly Grounded Naming (`TXT` / `FRM`)
- **Staff (`still_27_22m32s_ed_staff.jpg`)**: 脚本 いぬいまい; 絵コンテ 小出卓史; 演出 伊藤慎之助・森慶彦・小里明花・飯野慎也; 作画監督 小柏奈弓・秋竹斉一・谷紫織・角田有希・廣江啓輔・永作友克; 作画監督協力 長友かれん.
- **Cast (`still_28_22m38s_ed_cast.jpg`)**:
  - Left column: **ララ** (Lara / 菱川花菜), **茉里** (Mari / 川石奈奈), **グレイス** (Grace / 深見梨加), **ルカ** (Luka / 村瀬歩), **リサ** (Lisa / 津田美波), **コータ** (Kōta / 山本和臣), **ローワン** (Rowan / てらそままさき), **ラウラ** (Laura / 庄司宇芽香), **祥弥** (Shōya / 大野智敬), **誠** (Makoto / 真殿光昭), **江万** (Ema / 住友七絵).
  - Right column: **ウミヘビ** (Umihebi / 勝杏里), **アナウンサー** (Announcer / 上田佳耶), **オペレーター** (Operator / 土井正昭), **運転士** (Driver/Captain / 野瀬育二), **市役所職員** (City Hall Staff / 新田京助), **釣り人** (Angler/Fisherman / 長谷川禄).
- **Diegetic Onscreen Name & Date Witnesses (`TXT` / `FRM`)**:
  - `still_08_05m00s_lisa_badge.jpg`: Museum ID lanyard reads 「滋賀県 / 琵琶湖博物館 / 潮見 リサ (しおみ) / この紙は琵琶湖のヨシを利用してつくられています」.
  - `still_24_18m43s_trophy_photo.jpg`: Mari's boxing trophy plaque reads 「第22回 全国U18 ジュニアボクシング大会 / 女子最優秀選手賞 / 2026(令和8)年8月23日 / [アリーナ名] / 公益社団法人日本ボクシング連盟」; Luka addresses Mari as 「大津さん」 (Cues 187, 310), and the certificate held by Lara in the photo (`20:48`, `CAV`) bears 「大津茉里殿」.
  - `still_13_07m13s_bakery_schedule.jpg`: Shift chart lists `武佐`, `ララ`, `石山`, `平田` across `9/28(月)`–`10/3(土)`, aligning E10's date cards (`三日後 9月30日` at `04:50`, `10月1日` at `07:10`, `10月2日` at `07:29`, `10月3日` at `07:49`, `七日後 10月4日` at `21:04`) with calendar year 2026 (`9/27` Sun = bridge collapse night).
- **Unconfirmed Attributions within E10-Only Scope (`GENUINELY_OPEN`)**:
  - **ラウラ (Laura)**: Credited in E10's ED cast list (`still_28`), but no character is named "Laura" in E10 dialogue or onscreen text. A sleeping red-haired mermaid inside a giant shell breathes softly at `14:59`–`15:16` (`CAV`/`AO`), and Rigmor (`リグモア`) appears silently in flashback (`09:23`–`09:28`), while no confirmed speech in E10 is explicitly assigned to Laura.
  - **江万 (Ema)**: Never addressed by kinship title (`おばあちゃん` / `お母さん`) in E10; her facial age lines and Mari's contrasting address of Makoto as `お父` (`14:47`, Cue 198) suggest an elder household matriarch (`INF`), while exact biological relation remains `GENUINELY_OPEN` within E10 alone.

### 1.4 Production Convention (`CONV`) Guardrails
Throughout E10, several recurring anime stylistic conventions must be distinguished from naturalistic micro-expression:
1. **Bangs-over-eyes / heavy face shadow (`CONV`)**: Frequently applied to Lara (`00:41`, `06:03`, `08:21`, `10:42`, `16:59`, `19:58`), Mari (`05:24`, `17:33`, `18:20`), and Luka (`14:33`). While reliably deployed to cue emotional withdrawal, concealment, or overwhelm, it is a stylized directorial device rather than literal anatomical posture.
2. **Held cels & limited lip-flap (`CONV`)**: Still frames held 2–4 seconds (e.g., Lara curled in shell `00:16`–`00:18` in `strip_01`; Mari kneeling frozen in alley `14:23`–`14:32`; bakery coworkers `07:16`–`07:18`) reflect TV anime timing economy and must not be over-interpreted as catatonia unless corroborated by posture, audio, or contrast with adjacent motion.
3. **Sweat-drop & blush-hatch markers (`CONV`)**: Single anime sweat drops on Mari (`02:43`, `13:35`, `19:19`), Luka (`12:23`, `22:26`), Lara (`00:32`, `01:12`, `09:54`), and Shōya (`22:26`), plus cheek hatch lines on Luka (`21:16`–`21:26`), act as conventionalized shorthand for acute stress, embarrassment, or shock.
4. **Obscured/minimalist bystander faces (`CONV`)**: Police officers (`still_06`) and commuters (`still_21`) have shadowed or simplified features to preserve visual hierarchy, not necessarily to indicate personal coldness.

---

## 2. Chronological Behavioral & Interpersonal Beat Log

| Time (`MKV`) | Cues / Assets | Primary Characters & Observed Conduct (`CAV` / `AO` / `FRM` / `FRM-HI` / `TXT`) |
|---|---|---|
| `00:00`–`00:46` | Cues 1–12; `still_01`–`03`, `strip_01` | Lara wakes gasping inside a glowing clam (`00:14`–`00:17`, fetal prayer-like curl). Lisa drops to both knees beside the shell (`00:19`, `strip_01` P7–8) with grave, steady gaze (`still_02`); Kōta stands motionless at attention on left (`still_01`). Lara remembers the giant jaw over Luka (`00:34`–`00:38`), drops into harsh shadow with trembling breath and bitten-lip guilt (`still_03`). |
| `00:47`–`02:36` | Cues 13–32; `still_04`–`05` | Lisa stands up, distancing slightly while warning Grace is coming (`00:53`–`00:58`). Kōta hears Grace first (`01:15`, sweat drop). Grace breaches the dome in flames (`01:20`); Lisa physically steps in front of Lara raising her ringed arm to shield her (`01:25`, `still_04`), then tackles/pins Grace alongside Kōta (`01:38`–`01:50`). Pink slash severs Grace; Grace collapses directly over Lisa, aged face crying 「ローー……ワン……！！」 (`01:55`, `still_05`). Umihebi peeks and hisses at Grace's purple incineration (`02:23`–`02:25`). Rowan's disembodied voice murmurs from another shell (`02:31`–`02:36`). |
| `02:37`–`02:48` | Cue 33; `still_06` | Night at collapsed bridge. Luka hunches on phone with clenched right fist and strained face while two Shiga police officers observe calmly (`still_06`). Mari sprints up breathless, lowers phone, sweat drop appearing as eyes widen at the broken span (`02:41`–`02:45`). *(OP `02:53`–`04:22`.)* |
| `04:24`–`04:46` | Cues 34–40 | Rowan whispers blindly inside a shell calling 「ララ……！」 (`04:31`–`04:43`); Lara's pupils widen in breathless awe 「お父様……！！」 (`04:44`). |
| `04:49`–`05:34` | Cues 41–52; `still_07`–`09` | **3 days later (`9月30日`)**. Overturned samovar at Lisa's empty house (`still_07`); Lisa's Biwa Lake Museum ID badge abandoned beside foil and vials (`still_08`). On phone (`05:07`–`05:30`), Luka urges going to police for Lara's safety; Mari sharply refuses (`あかん！`), concealing Lara's lack of identity/origin and abruptly pivoting to searching on her own. After Mari hangs up, Luka gently touches the thin red scratch beneath his left eye, brow furrowed (`still_09`). |
| `05:35`–`06:31` | Cues 53–63; `still_10`–`11`, `strip_02` | Rowan lies pale in conch pool (`05:43`–`05:52`). Lara sits folded inward facing marine skeletons in dark study (`still_10`), crying silently (`06:13`) and flashing back to Mari's room (`06:16`), involuntarily whispering 「……まり……」 (`06:20`). Lisa freezes wide-eyed in unguarded shock for 2 seconds (`strip_02` P7–11), then drops lids, clenches jaw (`strip_02` P12–13), and commands Lara to forget humans (`06:26`–`06:31`). Lara's phone lights at `18:00` with fireworks wallpaper, no service, low battery (`still_11`). |
| `06:32`–`07:07` | Cues 64–71; `still_12`, `strip_03` | At home stairs, Makoto cheerfully holds up two peaches to send Lara (`06:33`). Mari freezes half-behind the wall, lowers eyes, and slides completely out of sight before muttering 「連絡してみるわ」 (`strip_03` P4–16). Ema leans in sharply beside worried Makoto: 「やっぱりおかしいな」 (`still_12`). Alone in dark bedroom, Mari sits curled on bed gazing at Gon-chan's draped enclosure, softly pleading 「帰ってくるやんな……」 (`06:50`–`07:06`). |
| `07:09`–`07:50` | `still_13`–`15` | **Montage (`10月1日`–`10月3日`)**: Lara's `9/28`–`9/30` bakery shifts slashed in red (`still_13`); bakery manager phones anxiously while female coworker clutches chest (`still_14`). Mari searches woods by phone (`07:19`); Luka stares at his phone by Lake Biwa at dusk (`07:25`). On `10月2日`, Lara kneels in glowing water gripping weakened Rowan's hand (`07:35`). At night, freshly bathed Shōya pauses in hallway glancing back toward Mari's closed room (`still_15`). |
| `07:51`–`08:35` | Cues 72–82; `still_16`, `strip_04` | **10月3日**. Kōta urgently summons Lisa (`07:51`). In pool (`still_16`), Lara kneels clasping Rowan's hand with both hands while Lisa stands stiffly knee-deep at distance. Rowan rejoices at regaining sight, then looks down at Lisa's bare human legs and calls them 「醜い脚」 (`08:12`–`08:19`). Lara drops her head in choked shame (`strip_04` P3–8). Star-pulse hits (`08:23`); Lisa stands rigidly attentive while Lara jerks her head up startled (`strip_04` P19–20). Rowan asks a favor (`08:33`). |
| `08:36`–`11:42` | Cues 83–135; `still_17`–`19`, `strip_05` | Forest walk: Lara pushes Rowan's wheelchair while Kōta escorts calmly (`08:44`, `still_19`). Rowan forbids Lara's apologies, recounting Rigmor's killing by humans (`still_17`) with swelling hatred; intercut shows Lisa sitting solitary by an empty shell gazing at her blue-stone ring and a single gleaming droplet on her fingertip (`still_18`). Reaching the bluff, Rowan smiles proudly at the giant floating blade as 「プリンセスの光」 (`10:30`–`10:38`); camera tilts up to Lara's dismayed recoil (`strip_05`), and she rejects it as a cursed power meant to hurt someone (`10:42`–`10:50`). Rowan serenely reframes the blade's blooming flowers as infinite life incomprehensible to humans (`10:51`–`11:42`). |
| `11:43`–`12:54` | Cues 136–161; `still_20`–`21` | Morning TV (`10:45`) reports mysterious white flowers around Okishima; interviewed mother holding toddler expresses cheerful wonder (`still_20`); Makoto frowns watching (`11:53`). On JR train to Kusatsu (`still_21`), Luka recognizes the bridge-night flowers; Mari vows silently to go see Lara (`12:12`). At harbor, water turns abnormal green; water-monitor staff, anglers, and ferry captain register alarm as a sudden navigation ban halts ferries (`12:28`–`12:53`). |
| `12:55`–`14:55` | Cues 162–199; `still_22`, `strip_06` | Mari pleads desperately by phone and bows deeply to a dismissive harbor angler (`strip_06` P3–16); Luka stands upright pleading politely with an apologetic boatman (`strip_06` P17–24) and boat-center clerk (`13:56`). Mari runs at dusk screaming 「なんで！」 (`13:59`–`14:04`). Luka discovers an eerie eye/amphibian emerging inside a shoreline flower and gasps (`14:06`–`14:15`). Under a solitary nocturnal streetlight (`still_22`), Luka breaks down asking what Lara is and resolves to go to the police tomorrow (`14:19`–`14:44`). Mari bursts into her family dining room demanding if Makoto knows anyone with a boat, stopping short as Makoto and Ema look back in heavy silence (`14:47`–`14:55`). |
| `14:56`–`17:11` | Cues 200–239; `strip_07` | In shell vault, Lisa urges Lara to restore light before waking merfolk perish (`15:05`–`15:20`). Lara breaks down sobbing that the power won't obey her (`15:24`–`15:35`). Rowan arrives in silhouette with Kōta (`15:38`) and commands Lara to pierce 「愛する者」 with her blade to purify it (`15:38`–`16:45`). Lisa gasps softly (`16:46`). As Rowan presses 「だれだ」 (`17:02`), a 1.2 s red-backed image of Mari smiling flashes (`strip_07` P14–16), followed by Lara's shocked, tear-rimmed, wide-eyed gasp (`strip_07` P17–25). |
| `17:12`–`18:33` | Cues 240–264; `still_23`, `strip_08` | Domestic confrontation (`8:04`–`8:06` on TV): Makoto gently questions Mari's 4-day school absence (`17:12`–`17:32`); Ema sharply challenges Mari's lies over the smashed window and silent "aunt" (`still_23`), while Shōya leans in the dark hall eating chips (`17:39`). Makoto softly calls out Mari's lie (`17:54`–`18:03`). Mari clenches her fist (`strip_08` P1–5), lunges forward screaming the entire secret (`ララは人魚なんやからっ！`) to Ema's shocked horror (`strip_08` P6–21), and sprints past a frozen, jaw-dropped Shōya (`strip_08` P23–25). Makoto whispers 「……今 何て言うた……？」 (`18:30`). |
| `18:34`–`20:59` | Cues 265–303; `still_24`–`26`, `strip_09`–`10` | Mari lies collapsed in uniform beside her boxing trophy & shared photo with Lara (`still_24`). Lara calls; Mari eagerly leans in (`strip_09` P1–6) until Lara screams 「来ないでっ」 (`19:17`), making Mari recoil upright in hurt (`strip_09` P7–16). Lara weeps in the woods (`still_25`), thanking Mari and shouting Grace is dead (`19:33`–`20:03`). Call cuts; Lara's phone sinks in the lake (`20:12`). On shore, Lisa grips Lara's wrist, gazes down silently for 4 s, issues 「もう これっきりに して頂戴」, and turns away into shadow while Lara sobs uncontrollably (`strip_10`). In her dark room, Mari drips tears on the broken sill, clutches her phone (`still_26`), recalls their trophy photo (`20:48`), and sobs 「わたしっ さびしがりなんやからっ」 (`20:41`–`20:59`). |
| `21:00`–`22:29` | Cues 304–341; `strip_11`–`12` | **7 days later (`10月4日`)**. Mari sits waiting at the dark genkan, eyes snapping open in resolve (`21:07`–`21:10`). Opening the door, she finds Shōya holding a flustered Luka in a casual headlock (`strip_11` P1–17). After two eye-shut self-steeling beats, Luka earnestly apologizes to Mari for yesterday (`strip_11` P18–25). Shōya invites Luka along; Mari rides pillion behind Shōya's motorcycle while Luka furiously pedals behind (`21:42`–`21:53`). At the shore, Shōya reveals a borrowed no-license red motorboat (`21:56`–`22:02`). While Luka protests safety and Shōya teases him, Mari silently walks straight onto the boat (`22:07`–`22:13`). Umihebi rises beside Mari; Mari watches it calmly without panic (`strip_12` P1–8) before Umihebi swiftly coils around her torso and drags her overboard with a splash (`strip_12` P9–16). Luka snaps 「行く」 right into Shōya's face (`strip_12` P18), then both boys freeze in synchronized terror as they realize Mari is gone (`strip_12` P21–25), ending on Shōya's scream 「まり！！」 (`22:28`). |

---

## 3. Character Behavioral Profiles

### 3.1 Lara (ララ)
- **Observed Bodily & Facial Performance (`CAV`/`AO`/`FRM`/`FRM-HI`)**:
  - Lara's physicality across E10 is overwhelmingly **inward, compressed, and reactive**, marked by curled/kneeling postures (`00:15` fetal shell curl in `strip_01`; `06:03` knees-together downward slump in `still_10`; `08:02` waist-deep kneeling beside Rowan in `still_16`; `16:47` kneeling motionless in vault) and rapid somatic flinching (jaw clenched/chin tucked under bangs at `08:20`–`08:22` in `strip_04`; sharp tear-spattered phone grip at `19:58` in `still_25`; shaking hiccupping sobs at `20:25`–`20:27` in `strip_10`).
  - Only twice does Lara physically initiate forward agency: tending to Rowan (clasping his hand tenderly with both hands at `07:35`, `08:02`; pushing his wheelchair carefully at `08:44`, `10:17`) and sneaking away to the shoreline at night to call Mari (`19:08`–`20:03`).
- **Emotional Regulation & Vocal Conduct (`AO`/`TXT`)**:
  - Lara's default regulatory pattern under authority is **deferential self-blame and collapse**: she begins to apologize to Rowan (`わたし……`, `08:53`, Cue 85), cries in helplessness before Lisa (`あの力は……私の自由にはならないの……`, `15:24`, Cues 207–210), and apologizes to Mari for causing trouble (`たくさん迷惑かけたけど`, `19:36`, Cue 281).
  - Crucially, she breaks passive compliance on **two moral/relational lines**: (1) when Rowan glorifies her giant blade as "light," Lara flatly contradicts her father (`あれは……光なんかじゃない……だれかを 傷つけようとする……呪われたっ……力だわ……`, `10:42`–`10:50`, Cues 120–122), her jaw tightening in profile (`strip_05` P16–20); and (2) despite Lisa's explicit command to forget humans (`06:26`), Lara secretly retrieves/uses her phone to warn Mari away (`19:08`–`20:03`).
- **Attachment & Ordinary-Life Traces (`FRM`/`TXT`)**:
  - Lara's smartphone lock screen (`still_11`, `06:28`) displays summer fireworks (`18:00`), and Mari's framed photo (`still_24`, `18:43`; `20:48`) captures Lara grinning ecstatically with closed laughing eyes while holding Mari's boxing certificate—an intense contrast to Lara's pallid, downcast demeanor underwater.
  - Her bakery shift sheet (`still_13`, `07:13`) shows regular 3–5 hour shifts (`10:00〜15:00` / `12:00〜15:00`), establishing that Lara had built a dependable ordinary-life routine before her sudden disappearance.
- **Competing Interpretations & Counterexamples (`INT`)**:
  - *Reading A (Protective Self-Sacrificing Love)*: After the red-backed Mari flash at `17:04` (`strip_07` P14–16), Lara realizes Mari is the person her heart truly loves and therefore the target Rowan wants her blade to pierce; her frantic 「来ないでっ / 絶対に 来ちゃだめ……」(Cues 271–273) is an urgent protective firewall to keep Mari out of lethal danger.
  - *Reading B (Overwhelmed Despair & Fatalistic Severance)*: Lara also cries 「魔女さまだってもう死んじゃったんだからっ！」 (Cues 294–295) and 「これが 最後になるかもしれないっ」(Cue 287); her panic may equally reflect feeling trapped between her dying kin (`15:10`–`15:17`), Grace's death, and a belief that returning to human life is now impossible regardless of Rowan's specific demand.
  - *Counterexample to pure passivity*: Even when shattered and weeping, Lara actively resists Rowan's reframing of violence (`10:42`) and defies Lisa's quarantine to reach Mari (`19:08`).

### 3.2 Mari (茉里 / 大津茉里)
- **Observed Bodily & Facial Performance (`CAV`/`AO`/`FRM`/`FRM-HI`)**:
  - Mari oscillates sharply between **outward kinetic determination** (sprinting to the bridge `02:41`; biking/searching woods `05:12`, `07:19`; deep 45° formal bow to a harbor angler `13:32` in `strip_06`; lunging forward with clenched boxer fists during her family outburst `18:13`–`18:22` in `strip_08`; striding cleanly past arguing boys onto the boat `22:07`–`22:13`) and **private physical deflation/evasion** (sliding behind the stairwell wall to avoid Makoto's gaze `06:36`–`06:42` in `strip_03`; curled motionless on bed in full uniform `06:50`, `18:38`–`18:54`; hunched clutching her phone in the dark `20:54` in `still_26`).
  - Note her athletic bodily discipline (confirmed by `still_24` U18 boxing MVP trophy): even when crying uncontrollably at `20:34`–`20:59`, she does not lash out physically; by dawn (`21:07`–`21:10`) she sits composed at the genkan, eyes snapping open straight into action.
- **Emotional Regulation & Attachment Behavior (`CAV`/`AO`/`TXT`)**:
  - Mari consistently **withholds vulnerability behind stubborn action and secrecy** until cornered. She blocks Luka from calling police (`05:09`–`05:19`), lies reflexively to Makoto (`06:41`, `17:34`, `17:52`), and keeps running through rejection after rejection (`13:11`–`14:04`).
  - Only in total solitude after Lara's farewell call does Mari articulate her core attachment wound aloud: 「ちゃうねん……ララ……迷惑で……いいねん……迷惑なあんたらに……ずっと 居て欲しかってん……！わたしっ さびしがりなんやからっ」 (`20:41`–`20:59`, Cues 298–303), paired visually with Gon-chan's draped table (`20:42`) and the trophy photo (`20:48`).
  - Notice Mari's striking **calmness toward the supernatural**: she does not scream or recoil when Umihebi rises eye-to-eye beside her on the boat (`22:17`–`22:21`, `strip_12` P1–8).
- **Competing Interpretations & Counterexamples (`INT`)**:
  - *Reading A (Fierce Protective Loyalty & Loneliness)*: Mari's refusal to call police and her reckless boat plan stem from honoring Lara's fragile human sanctuary (`ここで生きていけへんくなったら…ララは……！`, Cue 49) fused with acute separation anxiety (`さびしがり`) after losing both Gon-chan and Lara simultaneously.
  - *Reading B (Avoidant Control & Tunnel Vision)*: Mari's secrecy actively alienates Luka (`14:19`–`14:44`), worries her family into confrontation (`17:12`–`18:03`), and leads her to board an unsafe boat without a life jacket (`22:14`–`22:16`), showing how her single-minded loyalty also functions as stubborn avoidance of outside reality-testing.
  - *Counterexample to stoic self-containment*: Under Ema and Makoto's combined pressure (`18:08`–`18:22`), Mari's composure snaps completely, blurting out every secret she spent days hiding.

### 3.3 Luka (ルカ)
- **Observed Bodily & Facial Performance (`CAV`/`AO`/`FRM`/`FRM-HI`)**:
  - Luka carries visible physical tension throughout E10: hunched posture and clenched fist beside the bridge police (`still_06`), tender self-touching of the thin red cut beneath his left eye after Mari hangs up (`still_09`, `05:33`), tense downward clenched hand on the train (`still_21`, `11:58`), upright restrained bowing-free posture when asking boatmen for help (`strip_06` P17–24), and slumped wall-leaning exhaustion under the nocturnal streetlight (`still_22`, `14:39`).
  - His most revealing micro-performance occurs during his apology at `21:22`–`21:26` (`strip_11` P18–25): flushed cheek lines (`CONV`), eyes averted down, **two distinct eye-clenching beats** (`21:23.0` and `21:24.5`) to steel himself before lifting his eyes directly to Mari and blurting 「大津さん ごめん！俺……昨日……なんかダサかった……」 (Cues 310–311).
- **Emotional Regulation & Interpersonal Conduct (`CAV`/`AO`/`TXT`)**:
  - Luka acts as E10's **pragmatic realist who still refuses to abandon his allies**. Unlike Mari, he repeatedly prioritizes immediate physical safety (`安否の方が大事やろ`, Cue 47; `明日もう……おれ……警察 行く……`, Cues 193–195; `こんなちっちゃいボートやと危ない言うてるんです！`, Cue 329).
  - Yet despite his fear—sharpened by the uncanny amphibian-eye flower (`14:13`–`14:15`) and his bridge wound (`still_09`)—he returns to Mari's doorstep the next morning, endures Shōya's headlock without hostility, pedals fiercely to keep up with Shōya's motorcycle (`21:42`–`21:48`), and snaps 「行く」 straight into Shōya's face (`22:24`, `strip_12` P18) once challenged.
- **Competing Interpretations & Counterexamples (`INT`)**:
  - *Reading A (Conscientious Courage Overriding Fear)*: Luka's alley breakdown (`14:19`–`14:44`) is a rational response to terrifying unexplained phenomena coupled with Mari withholding information; returning to apologize and declaring 「行く」 reflects moral accountability and genuine care for Lara and Mari.
  - *Reading B (Pride & Peer Sensitivity)*: Calling himself 「ダサかった」 ("lame/uncool", Cue 311) and finally committing 「行く」 right after Shōya needles him (`なんや ビビってんのか`, Cue 328) suggests injured adolescent pride also accelerates his jump from cautious objection to action.

### 3.4 Rowan (ローワン)
- **Observed Bodily & Facial Performance (`CAV`/`AO`/`FRM`/`FRM-HI`)**:
  - Visually framed as physically diminished yet imperiously composed: blind and frail in the conch pool (`04:31`, `05:44`–`05:52`), dependent on a wooden wheelchair (`05:41`, `08:44`, `still_19`), and resting hands firmly on the armrests while speaking in slow, resonant, deliberate cadence (`AO`).
  - His facial expressions shift cleanly across three registers: (1) **pained disgust** lowering eyes toward Lisa's bare human legs (`08:10`–`08:19`); (2) **hardened wrath** speaking of Rigmor and humanity (`09:10`–`10:14`); and (3) **serene, unwavering half-smile** gazing upon Lara's massive blade (`10:31`–`10:49`, `strip_05` P1–9), remaining completely calm even while Lara calls the blade cursed.
- **Interpersonal Conduct & Authority (`CAV`/`TXT`)**:
  - Rowan consistently relates to Lara through **patriarchal grandeur combined with conditional reframing**: he softens momentarily (`すまない……ララ……`, `08:42`, Cues 83–84), immediately shuts down her remorse as beneath royal status (`プリンセスは……誇り高い存在でなければならん……`, Cues 89–90), redirects all guilt onto humans, and finally instructs her to kill the one she loves (`お前の刃で 刺し貫けば良い 愛する者を`, Cues 212–213) to restore her light.
- **Competing Interpretations & Counterexamples (`INT`)**:
  - *Reading A (Grief-Warped Ideological Father)*: Rowan genuinely believes he is restoring his daughter's royal dignity and saving his dying people (`お前の刃は……正しき光の姿に……戻るはずだ`, Cues 231–232), his moral compass permanently distorted by Rigmor's killing by humans.
  - *Reading B (Instrumentalist Sovereign)*: Rowan treats Lara's emotional agony and bodily form (repulsion at her human legs; dismissal of her revulsion toward the blade) as obstacles to be overruled in service of kingdom restoration and anti-human vengeance; his calm smile during Lara's distress (`10:48`) underscores emotional detachment from Lara's lived subjectivity.
  - *Counterexample to pure coldness*: His first waking words in blindness are searching desperately for Lara (`どこだ……ララ……ララ……！`, Cues 37–39), and he briefly apologizes to her (`すまない……`, Cue 83) for burdening her during the forest walk.

### 3.5 Lisa (リサ / 潮見リサ)
- **Observed Bodily & Facial Performance (`CAV`/`AO`/`FRM`/`FRM-HI`)**:
  - Lisa projects **rigid vertical composure and decisive physical guardianship**, repeatedly contrasting with Lara's curled/kneeling fragility: she kneels swiftly to reach Lara in the shell (`00:19`, `strip_01`), lunges immediately in front of Lara raising her arm against fire (`01:25`, `still_04`), grapples Grace directly (`01:38`–`01:55`, `still_05`), and stands ramrod upright knee-deep in the pool (`still_16`, `strip_04` P19–20).
  - Three sub-second micro-moments fracture her stoic armor:
    1. **`06:22`–`06:25` (`strip_02` P7–13)**: Hearing Lara whisper 「……まり……」, Lisa freezes wide-eyed and slack-mouthed for 2 full seconds before dropping her lids and clamping her jaw to forbid human attachments.
    2. **`09:43`–`09:50` (`still_18`)**: Seated solitary beside an empty shell, half-lidded eyes resting quietly on her ornate blue-stone ring as a glistening droplet clings to her fingertip (`FRM`; water vs tear `GENUINELY_OPEN`).
    3. **`20:15`–`20:24` (`strip_10` P1–19)**: After throwing Lara's phone into the lake and holding Lara's wrist on the dark shore, Lisa looks down silently at her sobbing sister for ~4 seconds before speaking 「もう これっきりに して頂戴」 and snapping her head away into darkness.
- **Ordinary-Life Trace (`FRM`/`TXT`)**:
  - The abandoned tea table (`still_07`, two cups and overturned samovar) and Biwa Lake Museum staff ID (`still_08`, `潮見 リサ`) alongside sample vials containing red/pink petal-or-scale objects show Lisa had integrated deeply into Shiga's institutional/scientific world—and dropped everything instantaneously upon seeing Lara's blade move (`00:27`–`00:31`).
- **Competing Interpretations & Counterexamples (`INT`)**:
  - *Reading A (Hardened Self-Sacrificing Guardian)*: Lisa enforces ruthless separation from humans not out of malice, but because she believes the sleeping merfolk will soon vanish without Lara's light (`15:12`–`15:17`); her 2-second shock (`06:22`), silent ring contemplation (`09:47`), gasp at Rowan's blood-purification doctrine (`16:46`), and 4-second pause on the shore (`20:18`–`20:22`) show suppressed compassion and doubt.
  - *Reading B (Possessive/Authoritarian Enforcer)*: Lisa physically seizes Lara, destroys her sole link to Mari (`20:12`), never challenges Rowan even when he calls their legs ugly (`08:12`) or demands murder (`15:40`–`17:10`), and subordinates Lara's autonomy entirely to clan survival.

### 3.6 Kōta (コータ)
- **Observed Performance & Conduct (`CAV`/`AO`/`FRM`)**:
  - Kōta operates as a **disciplined, alert, low-ego attendant/guard**. Because his black mask covers nose and mouth throughout E10 (`CONV`/costume constraint), expression concentrates in brow angle, eye tracking, and strict posture: vertical attention beside Lara's shell (`still_01`), immediate sensory vigilance detecting Grace (`01:15`, Cue 21), coordinated physical combat flanking Grace with Lisa (`01:34`–`02:04`), brisk formal reporting (`リサさま！ローワン王が！`, `07:51`, Cues 72–73), and formal hands-behind-back attendant stance in the woods (`still_19`, `10:17`–`10:22`).
  - Subtle non-speaking reactions (`09:07`–`09:09`, `10:10`–`10:12`, `CAV`): twice during Rowan's harsh lecture and anti-human vow, Kōta silently glances sideways behind/toward Lara and Rowan without interrupting—quiet attentiveness whose exact sympathy or vigilance remains `GENUINELY_OPEN`.

### 3.7 Grace (グレイス / 魔女)
- **Observed Performance & Conduct (`CAV`/`AO`/`FRM`)**:
  - Appears briefly but viscerally (`00:48`–`00:51`, `01:17`–`02:28`): massive, blazing, predatory aggression smashing into the shell dome screaming 「ララ……！！」 (`01:29`) and binding Lara in dark tendrils (`01:36`–`01:37`).
  - Immediately upon being severed by the pink slash (`01:51`), her monstrous frame collapses to expose a deeply lined, wizened face (`still_05`), her final dying gaze and cracked shriek fixed solely on 「ローー……ワン……！！」 (`01:54`–`01:57`, Cue 25).
  - **Competing Interpretations (`INT`)**: Lisa attributes Grace's raid purely to utilitarian desperation to stave off aging (`01:00`–`01:13`, `02:13`–`02:19`), yet Grace's dying cry of Rowan's name (`still_05`) plus Lara's continued reverent honorific (`魔女さま`) and grief-stricken mention of Grace's death (`19:59`–`20:03`) hint at a tangled personal/relational history with Rowan and Lara not fully unpacked in E10 (`GENUINELY_OPEN`).

### 3.8 Shōya (祥弥)
- **Observed Performance & Conduct (`CAV`/`AO`/`FRM`/`FRM-HI`)**:
  - Shōya exemplifies **low-key, unsentimental sibling perceptiveness backed by concrete action**. Early scenes frame him as casually observant rather than intrusive: pausing post-bath with dripping bleached hair and an onsen towel over his tee to glance toward Mari's room (`still_15`, `07:46`), and lounging against the dark hallway wall eating `ポテトチップス` while listening to the family confrontation (`17:39`–`17:44`).
  - His detachment vanishes in real time when Mari screams and sprints past him: his hand freezes inside the chip bag and his jaw drops open (`18:24`–`18:29`, `strip_08` P24–25).
  - By morning (`21:11`–`22:28`), without ever delivering an earnest speech, Shōya has independently borrowed a no-license motorboat from a friend (`21:56`–`22:01`), catches Luka loitering outside in a rough-playful headlock (`strip_11` P1–17) before generously pulling him along (`しゃーない……お前も着いてくるか？`, Cues 314–315), jokes warmly with Mari on his motorcycle (`マリはサボんのへたくそやからな`, Cue 320), insists on coming along and putting Mari in a life jacket (`22:01`, `22:14`), and ends in raw panic screaming 「まり！！」 (`22:27`–`22:28`, `strip_12` P24–25).
  - **Competing Interpretations (`INT`)**: Shōya's boat acquisition can be read as (a) unconditional brotherly faith trying to keep his reckless little sister safe (`危ないから俺も一緒やで`), or (b) pragmatic harm reduction—knowing Mari will run off to Okishima regardless, so ensuring he supervises her with a motorboat and life jacket rather than letting her go alone.

### 3.9 Makoto (誠) & Ema (江万)
- **Observed Domestic Contrast (`CAV`/`AO`/`FRM`/`FRM-HI`)**:
  - **Makoto**: Gentle, accommodating, emotionally transparent (`still_12`, `still_23`). He reaches out through everyday domestic warmth—offering two peaches to share with Lara (`06:33`–`06:44`)—and approaches Mari's 4-day school absence with soft, pleading patience (`お父さんかて ララちゃんのこと心配やで`, `17:27`; leaning gently to ask `それ ウソやないな？ / ちゃんと教えて まり`, `17:54`–`18:03`). His stunned quiet 「……今 何て言うた……？」 (`18:30`) shows bewilderment rather than anger.
  - **Ema**: Vigilant, incisive, unfooled by polite evasion (`still_12`, `still_23`). She spots Mari's behavioral shift immediately (`やっぱりおかしいな`, `06:46`) and rises behind Makoto in the kitchen to dismantle Mari's cover story point by point (the smashed window, the phantom sister, the silent "aunt", `17:35`–`17:49`). Yet `strip_08` P6–9 (`18:15`–`18:17`) captures her sharp authority collapsing instantly into wide-eyed, open-mouthed shock when Mari explodes.

### 3.10 Umihebi (ウミヘビ)
- **Observed Conduct (`CAV`/`AO`/`FRM-HI`)**:
  - Appears briefly witnessing Grace's purple flames with an arched hiss (`02:23`–`02:25`), then rises silently beside Mari on the red boat (`22:17`–`22:20`, `strip_12` P1–8), speaking in a low, knowing register 「待ちくたびれたぞ……」 (`Cue 336`, `22:20`) before whipping rapidly around Mari's torso and yanking her straight off the boat into the water (`22:21`–`22:23`, `strip_12` P9–16).
  - Whether Umihebi is coercively abducting Mari as an agent of Rowan/the underwater realm or forcibly transporting Mari to Lara because she wants to go remains `GENUINELY_OPEN` (`INT`).

### 3.11 Rigmor (flashback), Bakery Coworkers & Supporting Civic Figures
- **Rigmor (`still_17`, `09:23`–`09:28`)**: Appears solely as a brief silent memory silhouette with veiled blue bangs and a calm closed-mouth smile; because she has no direct dialogue or agency in E10, her characterization exists only as the emotional fulcrum of Rowan's grief/hatred.
- **Bakery Coworkers (`still_13`–`14`, `07:13`–`07:18`)**: Purely visual mime performance—manager with furrowed brows and hand-on-hip phone stance, green-cap female coworker clutching her chest anxiously, male chef watching silently beside the `チーズケーキ` tray—demonstrating genuine ordinary-world care and ripple effects from Lara's three missed shifts (`9/28`–`9/30`).
- **Civic & Public Background Figures (`CAV`/`FRM`/`FRM-HI`)**:
  - *Police (`still_06`, `02:39`)*: Calm hands-on-hips routine watch contrasting with Luka's urgency.
  - *Water-monitor operators (`12:28`–`12:32`) & anglers (`12:33`–`12:36`)*: Quiet procedural/casual bafflement as the lake shifts green.
  - *Ferry captain (`12:38`–`12:53`)*: Blunt yet open local frankness turning to genuine surprise (`ええ〜〜？ほんまかい……`) upon receiving the navigation ban.
  - *Harbor locals & officials (`13:13`–`13:58`, `strip_06`)*: Graded spectrum of ordinary adult boundary-setting—formal institutional refusal on phone (`13:13`), irritated hand-waving dismissal toward Mari's deep bow (`13:32`–`13:37`), gentle apologetic refusal toward Luka (`13:38`–`13:43`), and polite arms-crossed refusal at the boat center (`13:56`).
  - *TV interviewee mother & toddler (`still_20`, `11:50`) & train commuters (`still_21`, `11:58`)*: Serene curiosity and mundane absorption (showing phone/memo, toddler sucking thumb), underscoring how completely decoupled ordinary Shiga daily life is from the teens' crisis.

---

## 4. Relationship-Specific Behavioral Contrasts & Geometry

| Dyad / Triad | Dominant Spatial & Physical Pattern | Behavioral Shift / Contrast Across E10 | Diagnostic Episode Evidence |
|---|---|---|---|
| **Lara ↔ Mari** | Physically separated all episode; bridged only by memory flashes, shared photo (`still_24`), and one tearful phone call (`19:08`–`20:04`). | Both display fierce mutual protectiveness that paradoxically pushes them into opposition: Lara tries to drive Mari away to keep her safe (`来ないでっ`), while Mari refuses to accept severance (`絶対会いに行くからな！`) and risks the lake to reach her. | `still_24` (shoulder-to-shoulder joy) vs `strip_07` P14–25 (red Mari flash → Lara's shocked tears) vs `strip_09` & `still_25`–`26`. |
| **Lara ↔ Lisa** | Tight physical guardianship (`00:19`, `01:25`, `20:15`) paired with asymmetrical emotional authority. | Lisa shields Lara's body from fire (`still_04`) yet polices Lara's heart (`06:26`) and physically seizes/destroys her human link (`20:12`–`20:24`). Lara obeys passively until secretly phoning Mari. | `still_01`, `still_04`, `strip_02` (Lisa's 2 s shock before hardening), `strip_10` (wrist-grip + 4 s pause + turn-away). |
| **Lara ↔ Rowan** | Caregiver proximity (double-handed clasp `still_16`; pushing wheelchair `still_19`) undercut by moral/bodily alienation. | Lara seeks paternal warmth and apologizes eagerly, yet recoils in shame at his disgust for human legs (`strip_04`) and verbally defies his praise of the blade (`strip_05`). Rowan stays serenely impervious to her terror. | `still_16`, `strip_04` P3–8, `strip_05` P1–20, `strip_07`. |
| **Lisa ↔ Rowan** | Vertical distance (`still_16`: Lisa standing several paces off in glowing water while Lara kneels beside him). | Unlike Lara's tactile closeness, Lisa maintains formal distance, absorbs Rowan's `醜い脚` remark without a word or visible flinch (`strip_04` P19–20), and only breaks composure with a solitary ring/droplet pause (`still_18`) and brief gasp (`16:46`). | `still_16`, `still_18`, `strip_04` P19–20, `16:46`. |
| **Mari ↔ Luka** | Side-by-side search partners (`still_21`, `12:19`–`12:24`) who split across a cold streetlight gap (`still_22`) before reuniting via apology. | Mari bows deeply (`strip_06` P3–8), conceals secrets, and acts impulsively; Luka stays upright (`strip_06` P17–24), pushes for police/safety, cracks under opacity (`14:19`–`14:44`), then actively repairs trust (`strip_11` P18–25) and commits (`行く`, `strip_12` P18). | `still_09`, `still_21`–`22`, `strip_06`, `strip_11`, `strip_12`. |
| **Mari ↔ Family (Makoto, Ema, Shōya)** | Stairwell partition (`strip_03`), dining-room confrontation (`still_23`), hallway eavesdropping (`strip_08`), dawn motorcycle solidarity (`21:42`). | Makoto appeals through gentle warmth; Ema confronts through forensic logic; Shōya skips interrogation altogether and delivers practical backup (a boat + physical escort) disguised in dry teasing. | `still_12`, `still_15`, `still_23`, `strip_03`, `strip_08`, `21:42`–`22:16`. |
| **Shōya ↔ Luka** | Close territorial headlock (`strip_11` P1–17) → nose-to-nose bickering (`strip_12` P18–23) → synchronized horror (`strip_12` P24–25). | Shōya immediately vets Luka with rough big-brother teasing yet smoothly brings him into the mission; Luka absorbs the teasing defensively without retreating and stands his ground face-to-face. | `strip_11`, `22:01`–`22:12`, `strip_12` P18–25. |

---

## 5. Competing Interpretations & `GENUINELY_OPEN` Ambiguities

1. **Meaning of the Red-Backed Mari Flash (`17:04`–`17:08`, `strip_07` P14–25) — `GENUINELY_OPEN` / `INT`**:
   - *Directly observed (`FRM-HI`/`AO`)*: Rowan asks 「だれだ」 → 1.2 s bright-red-background image of Mari smiling → Lara's eyes snap wide open shimmering with tears and a breathless gasp; Lara never speaks an answer aloud.
   - *Competing readings*: (a) Lara explicitly recognizes that Mari—not the historical prince or Luka—is the person she truly loves, explaining both her tears and her immediate midnight warning to Mari; (b) Lara's subconscious produces Mari as her deepest attachment figure without Lara herself clearly categorizing the bond as romantic vs familial/devotional, generating acute dread that Rowan's blade logic could target Mari.
2. **Lisa's Inner Conflict (`06:22`, `09:47`, `16:46`, `20:18`) — `GENUINELY_OPEN` / `INT`**:
   - *Directly observed (`FRM`/`FRM-HI`)*: 2 s unguarded shock at Mari's name (`strip_02`), solitary gazing at her blue-stone ring with a clear droplet on her fingertip (`still_18`), brief startled gasp when Rowan instructs Lara to pierce her beloved (`16:46`), and 4 s silent downward gaze on the beach before turning away (`strip_10`).
   - *Competing readings*: (a) Lisa personally grieves abandoning her own human ties/museum life (or pities Lara's heartbreak) while forcing herself to enforce Rowan's survival imperative; (b) Lisa is alarmed less by emotional sympathy than by fear that Lara's human attachment will doom the waking merfolk. The physical droplet on her finger (`still_18`) is also `GENUINELY_OPEN` (cavern water vs tear).
3. **Mari's Lack of Panic Toward Umihebi & Umihebi's Intent (`22:17`–`22:24`, `strip_12`) — `GENUINELY_OPEN` / `INT`**:
   - *Directly observed (`FRM-HI`/`AO`)*: Mari watches Umihebi calmly face-to-face (`strip_12` P1–8) without fleeing or calling out, until Umihebi abruptly coils around her and pulls her overboard (`strip_12` P9–16), synchronous with an exclamation 「おおっ！！」 (`22:22.2`, Cue 338, overlapped speaker timing).
   - *Competing readings*: (a) Mari recognizes Umihebi as linked to Lara/the sea and stands willing to follow it—only surprised by its sudden forceful grab; (b) Mari is momentarily stunned/frozen by its sudden emergence and speech before it ambushes her. Likewise, whether Umihebi acts as hostile captor or impatient guide to Lara is unresolved in E10.
4. **Grace's Dying Call of 「ローー……ワン……！！」 (`01:54`–`01:57`, `still_05`) — `GENUINELY_OPEN`**:
   - Visually and vocally reveals intense personal fixation on Rowan at death, challenging Lisa's purely transactional account of Grace (`01:00`–`01:13`), but E10 supplies no direct backstory to disambiguate hatred, betrayal, or lost intimacy.
5. **Unattributed Cast Credit (`ラウラ`, `still_28`) & Ema's Exact Kinship Role — `GENUINELY_OPEN`**:
   - Strictly within E10, `ラウラ` has no onscreen name label (possibly the softly breathing sleeping mermaid at `14:59`–`15:16`, unconfirmed), and Ema is never explicitly called grandmother vs mother in dialogue.

---

## 6. Derived Asset Verification Index (`spec_a/`)

All 40 assets below were extracted via GPU NVDEC (`-hwaccel cuda`) from the primary 1080p MKV into `[external-av-audit-workspace]\01_Working_Media\E10\spec_a\` and directly inspected via `read_file`.

### 6.1 Native `1080p` Stills (28)
| Filename | Calibrated Time | Primary Characterization / Text Evidence Verified (`FRM` / `TXT`) |
|---|---|---|
| `still_01_00m19s_shell_waking.jpg` | `00:19.2` | Wide dome triad: Lara turning in clam, Lisa kneeling beside rim, Kōta standing rigid in trident uniform & black mask. |
| `still_02_00m25s_lisa_close.jpg` | `00:25.0` | Lisa's direct severe eye lock over Lara's red-haired shoulder (Lara's gill-slit ear detail visible). |
| `still_03_00m41s_lara_guilt_shadow.jpg` | `00:41.5` | Lara in diagonal face shadow, upturned distressed inner brows, bitten lower lip after bridge flashback. |
| `still_04_01m25s_lisa_shielding_lara.jpg` | `01:25.5` | Lisa stepping in front of Lara raising ringed right arm against flaming debris while Lara shields her eyes. |
| `still_05_01m55s_grace_rowan_dying.jpg` | `01:55.0` | Dying aged Grace calling Rowan's name directly above stunned Lisa, whose ringed hand grips Grace's cloak. |
| `still_06_02m39s_luka_police_bridge.jpg` | `02:39.0` | Luka hunched/clenched on phone beside two calm `滋賀県警察 / POLICE` officers at night. |
| `still_07_04m54s_date_sep30_table.jpg` | `04:54.5` | `三日後 / 9月30日` card over overturned gold-and-blue samovar and two untouched teacups in Lisa's house. |
| `still_08_05m00s_lisa_badge.jpg` | `05:00.5` | Biwa Lake Museum badge (`滋賀県 / 琵琶湖博物館 / 潮見 リサ`), crushed foil, vials with green and red/pink contents. |
| `still_09_05m33s_luka_face_touch.jpg` | `05:33.2` | Luka alone gingerly touching thin red scratch beneath left eye after Mari ends call. |
| `still_10_06m03s_lara_study_slump.jpg` | `06:03.0` | Lara seated slumped inward facing marine specimens/fish skeleton, hands folded in lap, eyes hidden. |
| `still_11_06m28s_phone_lockscreen.jpg` | `06:28.2` | Lara's phone on dresser beside bag: `18:00`, fireworks wallpaper, small notification banner (low battery/no service). |
| `still_12_06m46s_makoto_ema_peaches.jpg` | `06:46.5` | Makoto cradling two peaches in soft worry beside sharp-eyed, skeptical Ema (`やっぱりおかしいな`). |
| `still_13_07m13s_bakery_schedule.jpg` | `07:13.5` | Bakery shift grid (`武佐・ララ・石山・平田`, `9/28 月`–`10/3 土`) with Lara's `9/28`–`9/30` shifts crossed in red. |
| `still_14_07m16s_bakery_coworkers.jpg` | `07:16.5` | Manager phoning with furrowed concern, green-cap female coworker clutching chest anxiously beside `チーズケーキ` tray. |
| `still_15_07m46s_shoya_hallway.jpg` | `07:46.5` | Freshly bathed Shōya (wet hair, onsen towel, left earring) pausing in dark hall to glance back attentively. |
| `still_16_08m02s_pool_reunion.jpg` | `08:02.5` | Pool spatial geometry: Lara kneeling double-handing Rowan's hand vs Lisa standing stiffly knee-deep at distance. |
| `still_17_09m26s_rigmor_flashback.jpg` | `09:26.5` | Rigmor flashback: veiled dark blue bangs, serene closed-mouth smile, rib-motif bodice. |
| `still_18_09m47s_lisa_ring_shell.jpg` | `09:47.5` | Lisa alone gazing down at ornate blue-stone ring with clear droplet clinging to extended fingertip. |
| `still_19_10m17s_forest_trio.jpg` | `10:17.5` | Forest triad: Rowan upright in wheelchair, Lara directly behind handles, Kōta standing right with hands clasped behind back. |
| `still_20_11m50s_tv_news_interview.jpg` | `11:50.0` | TV `10:45` news: red-hat mother holding thumb-sucking toddler smiling in wonder at Lake Biwa flowers. |
| `still_21_11m58s_train_mari_luka.jpg` | `11:58.0` | JR local train (`米原ゆき / つぎは草津`): Mari facing door, Luka (cheek cut visible) tense beside her, oblivious commuters right. |
| `still_22_14m39s_alley_luka_mari.jpg` | `14:39.5` | Wide nocturnal alley under solitary blue streetlight cone isolating Luka and Mari across ~1.5 m gap. |
| `still_23_17m37s_kitchen_confrontation.jpg` | `17:37.0` | Ema leaning sternly over seated, saddened Makoto toward Mari's back during domestic questioning. |
| `still_24_18m43s_trophy_photo.jpg` | `18:43.5` | Mari's `2026(令和8)年8月23日` U18 boxing MVP trophy plaque beside framed photo of smiling Mari & laughing Lara holding certificate. |
| `still_25_19m58s_lara_crying_phone.jpg` | `19:58.5` | Lara gripping white phone in dark woods, tear streak on shadowed cheek and glossy tear droplets spattered on collar. |
| `still_26_20m54s_mari_gripping_phone.jpg` | `20:54.5` | Mari's uniformed hand clutching blue smartphone tightly on dark bed during her sobbing confession of loneliness. |
| `still_27_22m32s_ed_staff.jpg` | `22:32.5` | Native 1080p ED staff credits (Script, Storyboard, Episode Directors, Animation Directors). |
| `still_28_22m38s_ed_cast.jpg` | `22:38.5` | Native 1080p ED cast credits grounding all character names and flagging `ラウラ`. |

### 6.2 GPU High-FPS Contact Strips (12)
| Filename | Window (`MKV`) | Sampling & Grid | Sub-Second Behavioral Findings (`FRM-HI`) |
|---|---|---|---|
| `strip_01_00m16s_00m26s_shell_waking_lisa.jpg` | `00:16.0`–`00:25.5` | `2.0 fps`, `5x4` (20) | Lara's shell awakening, Lisa dropping swiftly to knees while Kōta stays motionless; early lip-sync anchor (`00:24.1`). |
| `strip_02_06m19s_06m27s_lara_mari_lisa_snap.jpg` | `06:19.0`–`06:26.5` | `2.0 fps`, `4x4` (16) | Lara whispers Mari's name → Lisa freezes wide-eyed 2 s (`06:22`–`06:24`), then drops lids & clenches jaw before command. |
| `strip_03_06m35s_06m43s_mari_stairs_evasion.jpg` | `06:35.0`–`06:42.5` | `2.0 fps`, `4x4` (16) | Mari averts gaze and slides completely behind stairwell wall before giving Makoto a deceptive promise. |
| `strip_04_08m19s_08m29s_rowan_legs_lara_flinch.jpg` | `08:19.0`–`08:28.5` | `2.0 fps`, `5x4` (20) | Lara drops chin in choked shame at Rowan's leg-disgust → star pulse → rigid Lisa vs startled head-raising Lara. |
| `strip_05_10m34s_10m44s_rowan_smile_lara_recoil.jpg` | `10:34.0`–`10:43.5` | `2.0 fps`, `5x4` (20) | Tilt from Rowan's proud smile to Lara's dismayed brow & mouth opening (`10:38.3` lip-sync anchor) → jaw-clenched refusal. |
| `strip_06_13m31s_13m43s_harbor_pleas_rejections.jpg` | `13:31.0`–`13:42.5` | `2.0 fps`, `6x4` (24) | Mari's sustained deep bow to walk-away angler & sweat-drop frustration vs Luka's upright plea to apologetic boatman. |
| `strip_07_16m59s_17m09s_who_do_you_love_mari_flash.jpg` | `16:59.0`–`17:08.6` | `2.5 fps`, `5x5` (25) | Rowan mouth open `だれだ` (`17:02.6` anchor) → 1.2 s red-backed Mari smile flash (`17:04.2`–`17:05.0`) → Lara's tear-rimmed shock gasp. |
| `strip_08_18m13s_18m25s_mari_outburst_shoya.jpg` | `18:13.0`–`18:25.0` | `2.0 fps`, `5x5` (25) | Mari's boxer fist clench → Ema's sharp shock drop → Mari's forward-lunging scream → Shōya freezing mid-chip in dark hall. |
| `strip_09_19m15s_19m23s_phone_dont_come_mari.jpg` | `19:15.0`–`19:22.5` | `2.0 fps`, `4x4` (16) | Mari leans eagerly forward on bed → Lara screams `来ないでっ` → Mari freezes then physically recoils upright in bewildered hurt. |
| `strip_10_20m15s_20m27s_lisa_shore_seizure_lara_sobs.jpg` | `20:15.0`–`20:27.0` | `2.0 fps`, `5x5` (25) | Lisa grips Lara's wrist on moonlit shore, gazes down silently ~4 s, delivers ultimatum (`20:22.4` anchor), turns away into dark; Lara breaks down weeping. |
| `strip_11_21m14s_21m26s_shoya_headlock_luka_apology.jpg` | `21:14.0`–`21:26.0` | `2.0 fps`, `5x5` (25) | Shōya's casual headlock on squirming flushed Luka → two eye-clenching self-steeling beats → Luka's earnest apology (`21:25.1` anchor). |
| `strip_12_22m18s_22m28s_umihebi_abduction_reaction.jpg` | `22:18.0`–`22:27.6` | `2.5 fps`, `5x5` (25) | Mari calmly faces Umihebi → swift 1.2 s torso coiling & overboard yank → Luka snaps `行く` (`22:24.8`) to Shōya (`は？`) → dual shadowed horror. |
