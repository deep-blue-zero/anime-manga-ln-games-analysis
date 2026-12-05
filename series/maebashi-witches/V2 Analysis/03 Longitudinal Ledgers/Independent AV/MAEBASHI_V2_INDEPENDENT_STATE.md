---
title: "Maebashi Witches — V2 Independent Run Cumulative State Ledger (High-Water Mark: E01)"
series: MAEBASHI
high_water_mark: MAEBASHI-E01
artifact_id: MAEBASHI_V2_INDEPENDENT_STATE
artifact_type: independent_run_state
generation: V2
run_id: MAEBASHI-V2-IND-AV-01
analysis_mode: independent_continuous_av_sequential_pilot
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "TV Episode 01 (MAEBASHI-E01-RAW-WEBRIP, 00:00:00.000–00:23:34.950; next-episode preview quarantined); independent blind V2 run with zero V1 exposure"
---

# Maebashi Witches — Independent Run Cumulative State Ledger (`MAEBASHI-V2-IND-AV-01`)

- **Active High-Water Mark:** `MAEBASHI-E01` (`00:00:00.000`–`00:23:34.950`; E01 next-episode preview `00:23:34.950`–`00:23:41.010` strictly quarantined & uninspected; zero exposure to V1 corpus, external commentary, or `E02+`).
- **Authorized Reading Authority:** Run-local candidate state ONLY (`draft_noncurrent`, `do_not_use_as_current_authority: true`). Feeds strictly forward into `MAEBASHI-E02` as the verified entering knowledge frontier.
- **Reconciliation Status:** Incorporates all 11 Critical Reviewer adjudications (`CRIT-FIND-E01-001`–`011`, all `ACCEPT_IN_FULL`) and Handoff §15.6 referential-clarity repairs verified in `MAEBASHI_V2_E01_UNIT_TRANSACTION.md`.

---

## 1. Primary-Source Locators, Material Claims (`CLM`) & Frozen Prospective Hypotheses (`HYP`)

### 1.1 Primary-Source Locators (`MAEBASHI-V2-LOC-E01_0001` – `0009`)
*Calibration: `source_time_sec = source_start_sec + clip_time_sec`, `0.000 s` drift verified against `MAEBASHI-E01-RAW-WEBRIP`, `E01_ja_cues.tsv` (`518` cues), `E01_frames_index.tsv` (`923` rows `< 1414.8 s`), and `E01_audio_no_preview.wav` (`1414.951 s`).*

| Locator ID | Calibrated Interval | Segment(s) & `cue_seq` | Dramatic Movement Summary |
|---|---|---|---|
| `MAEBASHI-V2-LOC-E01_0001` | `00:00`–`01:30` | `seg01`, `cues 1`–`19` | Cold open: blue rose handoff, mechanical counter split, gold-leaf *fusuma*, aborted solo, Azu tackle (`00:50.900`), dress-wrinkle slap, Keroppe `魔女ガチャ失敗`, VHS rewind |
| `MAEBASHI-V2-LOC-E01_0002` | `01:30`–`02:26` | `seg01`, `cues 20`–`34` | Everyday Maebashi/Ogo: Gunma map, Jomo commuter pass (`赤城ユイナ 15才`), Neighborhood Grandma back check, `赤城や、まんじゅう`/`写真館`, `SHE-IS` dress, empty-center corkboard |
| `MAEBASHI-V2-LOC-E01_0003` | `02:26`–`04:10` | `seg01`, `cues 35`–`75` | Ceiling-fixture zippered frog recruitment, unsubtitled greeting exchange, subdued `普通にまあ` baseline drop, tatami sneaker cloth, closet portal into monochrome void |
| `MAEBASHI-V2-LOC-E01_0004` | `04:10`–`08:10` | `seg02`, `cues 76`–`179` | Choko/Mai/Kyoka meet, donut-manju litmus test & Mai *anko* masking, Keroppe cosmic parody flop, Kyoka's rules & Maebashi shutter tour, naming `ケロッペ`, Azu arrival & motive clash |
| `MAEBASHI-V2-LOC-E01_0005` | `08:10`–`10:36` | `seg03`, `cues 180`–`239` | Yuina's laughing `ウザい` self-report, 5-witch weak-magic disclosure, `21.5 s` unscored hand-holding circle, Escher flower shop manifestation, spent camera roll, pre-open set |
| `MAEBASHI-V2-LOC-E01_0006` | `10:36`–`12:02` | `seg03`, `cues 240`–`263` | Zen Eiko holographic dossier (`第一回進路希望調査`, `群馬県中央病院`, `関東医科大学 医学部` mirrored Mother/Teacher spotlights), dusk `Rue Orion` `貴方が望むなら OPEN` shutter, title & Ogo eyecatch |
| `MAEBASHI-V2-LOC-E01_0007` | `12:02`–`17:42` | `seg04`–`seg05`, `cues 264`–`402` | Attempt 1 crowding/privacy breach, blue rose -> `▶▶` fast-forward brawl -> Eiko exit & purple-rose cut, Hirose River council (Azu seniority cry, Kyoka mediation, status-quo debate, `時を戻そう`) |
| `MAEBASHI-V2-LOC-E01_0008` | `17:42`–`21:09` | `seg05`–`seg06`, `cues 403`–`443` | Rewound Attempt 2: graduated apology bow (`18:07.8`), `不可能はない`, 4-of-5 chant (`18:22`), Neo-Japanese transformation, `「夢よ、咲け！」` in Eiko's Maebashi-Loop train, vine climb, starry photo, bookstore return |
| `MAEBASHI-V2-LOC-E01_0009` | `21:09`–`23:34.950` | `seg06`, `cues 444`–`518` | Lounge stamina drain (all 4 veterans slumped vs. Yuina upright), Mai's `cue 455` manju delight, Azu walking past untouched custard box into `田舎者嫌い / 顔がムカつく`, `4.0 s` L-cut into OP-as-ED |

### 1.2 Material Analytical Claims (`MAEBASHI-V2-CLM-0001` – `0010`)
- **`MAEBASHI-V2-CLM-0001` (`[INF]`, High):** E01 operates as a two-attempt failure-and-repair engine where Attempt 1 fails on two distinct bottlenecks—internal seniority/agency equity (Azu) and undefined ethical purpose toward Eiko—both of which must be worked through verbally on the canal stage before Attempt 2 succeeds.
- **`MAEBASHI-V2-CLM-0002` (`[INF]`, High):** E01 deliberately decouples customer mission completion (`「夢よ、咲け！」` -> Eiko's bookstore smile) from ensemble reconciliation (Azu walking past Yuina's untouched custard box into icy rejection), preserving team conflict entering E02.
- **`MAEBASHI-V2-CLM-0003` (`[INF]`, High):** Episode title `現状維持で何が悪いっ!!` operates symmetrically across Eiko's externalized `前橋 ← 前橋 → 前橋` entrapment and the witches' internal tension between Yuina's `普通にまあ` baseline and Azu's defensive status-quo cynicism.
- **`MAEBASHI-V2-CLM-0004` – `0007` (Production-Economy + Expressive Dual-Function Claims, High):** Desk-photo cutaway (`03:54.2`–`03:55.5`, `CLM-0004`), Eiko's held frontal cel inside mirrored spotlights (`11:05`–`11:13`, `CLM-0005`), VHS fast-forward clip reuse (`13:18`–`13:20`, `CLM-0006`), and 3DCG wide dances / 2D emotional close-ups (`19:19`–`20:36`, `CLM-0007`) each simultaneously satisfy TV production economy and intentional narrative direction.
- **`MAEBASHI-V2-CLM-0008` (Competing Accounts of Azu's Closing Rejection — `OPEN`):** Account A (defensive barrier after fleeting softening: `14:10` breakdown, `16:32.5` eyelid drop, `18:07.8` minimal chin-dip, `20:54.5` neutral train gaze) vs. Account B (genuine urban/status disdain: `10:07`, `10:59`–`11:01`, `22:32` uniform, refusing even to touch the custard box `21:56`–`21:58`).
- **`MAEBASHI-V2-CLM-0009` (Competing Accounts of Yuina's Laughing `ウザい` Disclosure — `OPEN`):** Account A (practiced social armor masking mild hurt) vs. Account B (genuine thick-skinned optimism absent concrete material slights).
- **`MAEBASHI-V2-CLM-0010` (Preserved Anti-Overreach Boundaries):** Strict OP-as-ED paratext wall (`22:10.6`–`23:34.95`); `OPEN` status on antiphonal `キラキラ/ギラギラ` echo splits, rapid ED vocal splits, `00:18`–`00:23` breaths, exact musical keys, sub-second dance-beat sync, and Azu's three-way rival motivation for singing (`19:40`–`19:42`); zero lore speculation on Keroppe's zipper or the unnamed camera man.

### 1.3 Frozen Prospective Hypotheses (`MAEBASHI-V2-HYP-0001` – `0006`, Frozen at E01 Close)
| ID | Hypothesis (`[HYP]`) | Status | Falsification / Test Trigger in E02+ |
|---|---|---|---|
| `MAEBASHI-V2-HYP-0001` | Each of the four original apprentices (Azu, Kyoka, Mai, Choko) entered witchcraft to solve a specific urgent personal wish/wound (`08:02`, `14:10`, `14:52`, `16:31`). | `OPEN` (frozen E01) | Disclosure of teammates' personal wishes/motives |
| `MAEBASHI-V2-HYP-0002` | Azu's hostility toward Yuina (`田舎者嫌い`, `現状維持`, `16:32.5` eyelid drop, `20:54.5` neutral gaze, `21:58` walking past untouched custard box) stems from unresolved personal status/effort anxiety rather than one-note cruelty. | `OPEN` (frozen E01) | Reveal of Azu's home/school life & magical wish |
| `MAEBASHI-V2-HYP-0003` | Keroppe's unexplained blue back zipper (`02:31`–`21:24`), selective omission of stamina costs, and opaque powers reflect an undisclosed stake or hidden nature behind the 99,999-point contract. | `OPEN` (frozen E01) | Plot engagement (or confirmed purely cosmetic status) of zipper/contract |
| `MAEBASHI-V2-HYP-0004` | Once Keroppe's "pre-open support" (`最初はサポート`, `17:47`) ends, future performances will lose seamless automation (`体が勝手に動いたよ`) and expose point-economy rules. | `OPEN` (frozen E01) | Performance friction, point counter increments, or withdrawn Keroppe rescue |
| `MAEBASHI-V2-HYP-0005` | Yuina keeps her bedroom corkboard's empty center open for a later group milestone rather than filling it immediately with Eiko's starry photo (`20:53.50`, cf. `21:45`–`21:48`). | `OPEN` (frozen E01) | Next view of Yuina's corkboard / developed film prints |
| `MAEBASHI-V2-HYP-0006` | The five witches attend different local schools (`22:22`–`22:33` paratext uniforms) and future customers generate bespoke heart-space arenas analogous to Eiko's Maebashi-Loop crater. | `OPEN` (frozen E01) | Depiction of teammates' schools & Customer #2 arena |

---

## 2. Character State (`STATE`) & Canonical Subject Register

### 2.1 E01-Verified Subject Register (Zero External Imports)
| Canonical Name | Japanese & Credit Basis (`22:15`–`22:18`, `001282`/`001287`) | In-Universe Naming Boundary at E01 Close |
|---|---|---|
| **Akagi Yuina** | `赤城ユイナ` (CV: 春日さくら; age 15 on commuter pass `000126`) | Full name spoken aloud (`cue 159`) |
| **Niisato Azu** | `新里アズ` (CV: 咲川ひなの) | Only `アズ` / `アズアズ` / `アズちゃん` spoken; surname credit-only |
| **Kitahara Kyoka** | `北原キョウカ` (CV: 本村玲奈) | Only `キョウカさん` / `キョウカリオン` spoken; surname credit-only |
| **Mitsumata Choko** | `三俣チョコ` (CV: 三波春香) | Only `チョコちゃん` / `チョコ` spoken; surname credit-only |
| **Kamiizumi Mai** | `上泉マイ` (CV: 百瀬帆南) | Only `マイ` / `マイティン` spoken; surname credit-only |
| **Keroppe** | `ケロッペ` (CV: 杉田智和) | Named by Yuina at `07:08` (`cue 151`); invisible to non-witches |
| **Zen Eiko** | `膳 栄子` (CV: 芹澤 優) | Full name spoken by Keroppe (`cue 244`); Customer #1 |
| **Supporting Credited Roles** | `ユイナの母` (竹内恵美子), `近所のおばあちゃん` (八百屋 杏), `栄子の母` (寺西はる), `クラスメイト` (小熊礼美), `先生` (時村拓哉) | Role-credited only; no personal names established in E01 |
| **Unnamed Camera Man (`UNKNOWN`)** | Appears in duplicate portrait (`01:51.32` `000147` & `03:54.20` `diag02`) | Smiling older bearded man in straw hat & glasses with camera + young Yuina; identity/status strictly **`UNKNOWN`** |

### 2.2 Character Exit States at E01 High-Water Mark (`MAEBASHI-V2-STATE-E01_0001` – `0007`)
- **`MAEBASHI-V2-STATE-E01_0001` (Akagi Yuina):** Shifted from situational compliance on witchhood (`cue 172`) to energized enjoyment (`魔女っていいね`, `cue 458`), uniquely standing upright post-magic (`21:10`–`21:12`), then shocked holding the untouched custard box after Azu's icy rejection (`21:58`–`22:07`).
- **`MAEBASHI-V2-STATE-E01_0002` (Niisato Azu):** First scout (`cue 314`), structurally locked into 5-girl pool; physically slumped/eyes-shut (`21:11.5`) and visibly sweating (`21:21.5`) post-magic; walks straight past Yuina's untouched custard box (`21:56`–`21:58`, `post-review` verified) to declare `あんたとは絶対無理 / 田舎者嫌い / 顔がムカつく`. Undisclosed wish (`[UNK]`).
- **`MAEBASHI-V2-STATE-E01_0003` (Kitahara Kyoka):** De facto organizer and fair mediator; disclosed shared urgent desire (`早く魔女になりたい`, `cue 333`); physically exhausted (`しんどい`, `21:19`), warmly appreciative of Yuina (`21:30`). Undisclosed wish (`[UNK]`).
- **`MAEBASHI-V2-STATE-E01_0004` (Kamiizumi Mai):** Candid majority-aligning pragmatist (`長いものに巻かれろタイプ`, `cue 398`); slumped exhausted (`21:13`), genuinely surprised and delighted by Yuina's manju despite earlier *anko* dislike (`cue 455`). Undisclosed wish (`[UNK]`).
- **`MAEBASHI-V2-STATE-E01_0005` (Mitsumata Choko):** Warm nickname-giver and dream defender; showed brief subdued crack on things outside one's own power (`cue 372`, `16:31`–`16:35`); collapsed exhausted (`ヘロヘロチョコちゃん`), warmly bonded with Yuina (`ユイナッチョリン`). Cause of `cue 372` (`[UNK]`).
- **`MAEBASHI-V2-STATE-E01_0006` (Keroppe):** Theatrical, manipulative recruiter withholding stamina costs and point-tally mechanics while granting pre-open rescues (rewind, trivia, choreography assist, film refill); ends flat on his back eating manju (`やっぱり魔女ガチャ失敗か`). Zipper/agenda (`[UNK]`).
- **`MAEBASHI-V2-STATE-E01_0007` (Zen Eiko):** Emotionally unblocked from situational school compliance (`cue 243`) via self-initiated train climb (`20:16`–`20:30`), waking in sunlit bookstore smiling calmly over a physical blue rose (`21:03`–`21:08`). Real-world family/teacher/exam outcome (`UNTESTED`).

---

## 3. Character Behavior, Ordinary Life & Decisions (`MAEBASHI-V2-BEH-E01_0001` – `0007`)

- **`MAEBASHI-V2-BEH-E01_0001` (Yuina):** Jomo Electric Railway Ogo commuter (`大胡 ⇄ 中央前橋`), checks on neighbor's back (`01:43`), family hybrid sweet shop + photo studio (`赤城や、まんじゅう` / `写真館`), invented donut-shaped manju (`cue 88`), fast-fashion `SHE-IS` joy (`02:01`), obsessive photography (`パシャるんです` + rangefinder + Instax + corkboard), lays cloth under sneakers on tatami (`03:58`), automatic shop greeting (`11:55`), remembers Azu's *anko* dislike (`21:50`), yet crowds Eiko's privacy (`12:23`–`12:38`) and slaps Azu when her brand-new dress is crumpled (`01:15`).
- **`MAEBASHI-V2-BEH-E01_0002` (Azu):** Habitually late (`cue 99`), twists twin-tail lock when irritated/tired (`08:09`, `21:21`), dislikes *anko* (`cue 163`), tracks looks/school specs (`顔面強っ / 前橋学園？ / スペック強っ`), cites medical-admissions gender bias (`cue 353`), refuses full collective gestures (`09:05.4` limp hand, `18:07.8` arms-crossed minimal closed-eye chin-dip, `18:22` non-extension), mortified by stage magic (`19:06`), slumped/sweating post-magic (`21:11.5`/`21:21.5`), walks past untouched custard box (`21:56`–`21:58`), complicated by `14:10` breakdown, `16:32.5` eyelid drop, and `20:54.5` un-furrowed neutral train gaze.
- **`MAEBASHI-V2-BEH-E01_0003` (Kyoka):** Hands in teal denim pockets (`04:11`), silent forehead rub (`01:08`), zero nicknames/slang (`エモエモ？` `21:39`), poised retail courtesy (`12:12`), lateral mediation (`14:31`–`14:59`), restrained head-dip apology (`18:07.8`), quiet `しんどい` exhaustion (`21:19`).
- **`MAEBASHI-V2-BEH-E01_0004` (Mai):** Cyan smartphone shield (`04:12`, texting mid-cosmos `05:29`), `-すぎ` hyperbole & `無理ゲー` realism, masks *anko* dislike for politeness (`04:44`, `07:34`), conflict-averse whisper (`14:43`), candid majority flip (`17:29`), unguarded delight eating Yuina's manju (`21:34`).
- **`MAEBASHI-V2-BEH-E01_0005` (Choko):** Enthusiastic eater (`04:28`, `21:31`), invents nicknames (`マイティン`, `キョウカリオン`, `アズアズ`, `ユイナッチョリン`), forgets names (`07:22`), defends dreaming (`15:58`), countered by sober pitch-drop caveat (`cue 372`, `16:31`–`16:35`) and poised earnest solo (`19:47`–`19:49`).
- **`MAEBASHI-V2-BEH-E01_0006` (Keroppe & Eiko):** Keroppe toggles booming cosmic showmanship with back-lounging detachment; Eiko maintains deferential politeness even fleeing chaos (`13:31`) while physically authoring every step of her own liberation (`11:37`, `19:21`, `20:16`–`20:30`).
- **`MAEBASHI-V2-BEH-E01_0007` (Paratext Uniform Note):** OP-as-ED (`22:22`–`22:33`, paratext ONLY) shows five distinct school uniforms across the five witches (including Azu's navy `M` sailor uniform distinct from Eiko's grey sailor uniform).

---

## 4. Japanese Language, Voice, Register (`VOI`) & Divergence Register

### 4.1 Core Linguistic Signatures (`MAEBASHI-V2-VOI-E01_0001` – `0014`)
- **Self-reference & address system:** Yuina `うち`/`うちら` + instant `-ちゃん` + rapid polite-to-casual flip (`カエルさん` -> `ケロッペ`); Azu third-person `アズ` + harsh `あんた`/`そいつ`/`こいつ`; Kyoka `自分`/`自分たち`/`私たち` + polite `あなた`/`彼女` (zero nicknames); Choko `チョコちゃん`/`チョコ` + nicknames + reduplicated catchphrases; Mai `私` + sole peer `-さん` (`キョウカさん`) + `-すぎ`; Keroppe `ケロッペ` + `君`/`君ら` + archaic toggle; Eiko `私` + deferential `-ます/-です`.
- **Attribution-basis discipline (audited):** `OFFSCREEN_TIMBRE` on Azu `cue 8` (`うるさい黙れ`, `01:02`), `cue 273` (`バカ`, `12:25`), `cue 246` (`顔面強っ`, `10:55`), unsubtitled `黙れー！` (`13:30.5`), and Yuina/Choko `cues 136`–`137` (`レジ？/レジ`, `06:33`); `TIMBRE_ONLY_REAR_OR_OVERHEAD` on Mai `cue 80` (`まあまあじゃん`, rear-shoulder `04:20.50`) and Mai/Choko `cues 354`–`356` (bird's-eye overhead `15:44`–`15:48`); `ONSCREEN_LIP` + WAV on Azu `cue 248` (`000629`) & `cue 249` (`11:01.30`–`11:01.60`).
- **Deterministic acoustic pauses (`E01_audio_no_preview.wav`):** `~0.5 s` beat (`16:55.70`–`16:56.10 s`, `-31.4` to `-34.8 dB`) between Yuina's `悪くない` and `けど　現状維持って…`; `~2.5–2.7 s` tension beat (`1316.35`–`1318.90 s`, `-27.9` to `-32.0 dB`, tiny `あ…` at `1317.40 s`) as Azu walks past Yuina's untouched custard box before `あんたとは絶対無理`.

### 4.2 Consolidated `SUBTITLE_DIVERGENCE_SUSPECTED` & Witness Audit (`DIV-E01-001` – `007`)
| Flag ID | Calibrated Interval | `E01_ja_cues.tsv` Witness | Verified Audio / Onscreen Reality | Status |
|---|---|---|---|---|
| `DIV-E01-001` | `20:06.69`–`20:11.11` (`cues 432`–`433`) | `キラキラ` / `キラキラ光ってる` | Voiced hard /g/ **`ギラギラ (ギラギラ) 光ってる`** after `キラキラ` (`cues 430`–`431`) | `SUBTITLE_DIVERGENCE_SUSPECTED` (WAV confirmed `post-release` & `POST-CHK-02`) |
| `DIV-E01-002` | `02:35`–`02:39` (btwn `cues 37` & `38`) | *(Omitted)* | Keroppe 「やあ！」 -> Yuina 「う…やあ！」 (referenced by `cue 38`) | `SUBTITLE_DIVERGENCE_SUSPECTED` (WAV confirmed `post-release` & `POST-CHK-08`) |
| `DIV-E01-003` | `07:13`–`07:15` (`cue 154`) | `ケロッペもおまんじゅういる` | Audible opening vocative 「なあ／ねえ」 omitted | `SUBTITLE_DIVERGENCE_SUSPECTED` (minor vocative omission) |
| `DIV-E01-004` | `01:57`, `22:06`, `00:33`–`00:46`, `12:00.6`, `18:42`–`18:55` | *(Omitted)* | Interjections (`おっと`, `えええーっ?!`) & vocal layers (`前橋ウィッチーズ` loop, eyecatch call, festival cheers) | Uncaptioned non-lexical / vocal-layer omissions |
| `DIV-E01-005` | `06:09.18` (`124`), `06:17.23` (`129`) | `Rose Avenue`, `Green Dome` (`Dial_JP`) | Spoken strictly in Japanese katakana (`cues 123, 128`) | Fansub sign-gloss artifact in TSV |
| `DIV-E01-006` | `~13:30.5`–`13:31.5` (overlapping `cue 301`) | *(Omitted)* | Loud offscreen Azu shout **`黙れー！`** overlapping Eiko's exit | `SUBTITLE_DIVERGENCE_SUSPECTED` (WAV confirmed `POST-CHK-08` & `post-review`) |
| `DIV-E01-007` | `22:10.60`–`23:32.42` (`cues 472`–`518`) | `ED_JP_EP01` / `ED_JP2_EP01` | Onscreen credits (`22:47`–`22:49`) bill song as **`オープニングテーマ`** | Fansub style-tag slot artifact vs. onscreen credit |

---

## 5. Directed Relationship Matrix (`MAEBASHI-V2-REL-0001` – `0011`) & Interactions (`INT`)

| ID | Directed Edge (`A -> B` vs. `B -> A`) | Current E01 Asymmetric State |
|---|---|---|
| `MAEBASHI-V2-REL-0001` | **Yuina -> Azu** (persistent care: manju, hand-hold, apology, custard box; 1 dress-wrinkle slap) vs. **Azu -> Yuina** (hostility, tackle, seniority burst, walks past untouched custard box -> `田舎者嫌い / 顔がムカつく`, brief `20:54.5` neutral gaze) | **Fractured / high asymmetry** (primary active engine entering E02) |
| `MAEBASHI-V2-REL-0002` | **Yuina -> Kyoka** (eager polite trust) vs. **Kyoka -> Yuina** (objective sponsorship, defends concrete thinking, endorses first) | **Stable mentorial alliance** |
| `MAEBASHI-V2-REL-0003` | **Yuina -> Mai** (proud sharing, oblivious to masking) vs. **Mai -> Yuina** (cool detachment + tactful *anko* masking -> genuine manju delight `cue 455`) | **Warming polite distance** |
| `MAEBASHI-V2-REL-0004` | **Yuina -> Choko** (happy responsiveness) vs. **Choko -> Yuina** (interrupts/forgets name once, warm `ユイナッチョリン` praise) | **Warm mutual rapport** |
| `MAEBASHI-V2-REL-0005` | **Yuina -> Keroppe** (humanizing naming & manju) vs. **Keroppe -> Yuina** (manipulative recruiter showing playful favoritism) | **Asymmetric fondness / strategic opacity** |
| `MAEBASHI-V2-REL-0006` | **Kyoka -> Azu** (fair lateral mediation `自分もあなたと同じで`) vs. **Azu -> Kyoka** (withholds insults, yields to truce) | **Credible peer authority (Kyoka over Azu)** |
| `MAEBASHI-V2-REL-0007` | **Azu -> Choko** (mocks `バカ枠`, seeks quiet shop cues) vs. **Choko -> Azu** (`アズアズ`, awkward defense, resilient pushback) | **Verbal punch-down / absorbed familiarity** |
| `MAEBASHI-V2-REL-0008` | **Mai -> Kyoka** (sole `-さん` honorific, conflict-averse whispers) vs. **Kyoka -> Mai** (even peer replies, checks assumptions) | **Social deference (Mai -> Kyoka)** |
| `MAEBASHI-V2-REL-0009` | **Mai -> Azu** (chides brawling, allies on realism then flips) vs. **Azu -> Mai** (agrees briefly, amused exasperation at flip) | **Tactical overlap without loyalty** |
| `MAEBASHI-V2-REL-0010` | **Witches -> Eiko** (Yuina blunder->repair/photo; Kyoka courtesy; Mai/Choko bow+solos; Azu aloof+solo) vs. **Eiko -> Witches** (polite retreat -> self-climb/peace sign/rose smile) | **Completed pre-open; unilateral epistemic asymmetry** |
| `MAEBASHI-V2-REL-0011` | **Untested / Sparse Edges:** `Choko <-> Kyoka`, `Choko <-> Mai`, Keroppe's recruitment histories with Kyoka/Mai/Choko | **Explicitly `OPEN` / untested in E01** |

- **Indexed Multi-Party Interactions (`MAEBASHI-V2-INT-E01_0001` – `0008`):** `0001` bedroom recruitment (`02:26`–`03:43`), `0002` manju litmus test (`04:23`/`07:29`), `0003` cosmic lecture flop (`05:22`–`05:49`), `0004` unscored hand-holding circle (`08:55`–`09:09`), `0005` botched Attempt 1 (`12:02`–`13:38`), `0006` Hirose River two-stage council (`13:51`–`17:42`), `0007` Attempt 2 repair & concert (`17:58`–`20:56`), `0008` lounge recovery & untouched custard-box rejection (`21:26`–`22:10`).

---

## 6. Musical Dramaturgy (`MAEBASHI-V2-MUS-E01_0001` – `0041`)

- **Screening Distribution (`0001`–`0025`):** `0` `M0`, `19` `M1` supportive, `5` `M2` diagnostic (`0002` aborted solo `00:33.2`–`00:50.9` peak `-1.18 dBFS`; `0008` parodic cosmic fanfare `05:22.0`–`05:37.8` mean `-21.42 dBFS`; `0013` Eiko spotlight void & `Rue Orion` drone `10:36.2`–`11:40.5`; `0021` 5-girl Neo-Japanese transformation `18:24.4`–`19:03.2` mean `-18.75 dBFS`, peak `-0.40 dBFS`; `0025` OP-as-ED `「スゴすぎ前橋ウィッチーズ！」` `22:06.6` `4.0 s` L-cut / `22:10.6`–`23:34.95`, `~164.1–166.7 BPM`, `r = 0.674`, stripped spoken/rap bridge min `-42.92 dBFS`), and `1` bounded **`M3`** (`0022` `「夢よ、咲け！」` `19:08.3`–`20:36.15`, `87.85 s` total / `60.87 s` vocal, `~134.2–136.0 BPM` `r = 0.620`, Verse 1 Yuina -> Pre-Chorus `+3.47 dB` 4-voice relay Azu/Kyoka/Choko/Mai -> Chorus w/ confirmed `ギラギラ光ってる` -> hard cutoff `20:36.15` + `1.49 s` trough `-69.30 dBFS`).
- **Bounded `M3` Causal Verdict & Null Result:** Jointly enacts Eiko's shift alongside prior verbal reframing, `不可能はない`, and visual climb (revising Yuina's miracle speech via `奇跡など起こらなくたっていいの`), while preserving (a) the **three-way rival explanation** for Azu's solo (magical assist vs. pragmatic ambition vs. buy-in) and (b) a **null result** on Azu–Yuina reconciliation.
- **Non-Song Soundscape (`0026`–`0041`):** Exactly **5 digital-zero (`-240.00 dBFS`) structural seams** (`00:00.00`–`00:00.53`, `11:59.56`–`12:00.54`, `13:17.93`–`13:19.12`, `21:25.44`–`21:25.71`, `23:34.50`–`23:34.951`) contrasted with 8 dramatically loaded unscored near-silence spans (`-48` to `-74 dBFS`, notably `21.5 s` hand-joining `08:46.5`–`09:09.0`, `19 s` Eiko entry `12:01.89`–`12:21.00`, and `~32 s` Attempt 2 apology `17:52.05`–`18:24.4`). Methodological caveat: `0.7066` 12-bin chroma cosine negative control between unrelated E01 songs rules out raw chroma for recurrence proof.

---

## 7. Magic Rules (`RULE`), Customer Encounters (`ENC`) & Institutional Ethics (`ETH`)

- **Magic Rules (`MAEBASHI-V2-RULE-0001` – `0009`):**
  - *Stated + Demonstrated:* 5-witch pooled opening (`0001`); shop/stage shaped by clearest concrete imagination + song affinity (`0002`, causal claim `REPORTED`); shifting Maebashi shutter (`0003`); witch-only Keroppe visibility & telepathy (`0006`); heavy stamina drain hitting all four veterans (`0008`, upright Yuina unexplained `[UNK]`).
  - *Stated Only / Partially Tested:* `99,999` register points -> full witchhood anywhere (`0004`, **UNTESTED — zero point increment shown after Eiko**); shop-only apprentice magic (`0005`, Keroppe exempt in bedroom).
  - *Demonstrated, Limits/Visibility Untested:* Keroppe's surveillance projection, time rewind, auto-choreography assist, and film refill (`0007`, limits `UNKNOWN`); physical blue rose persisting into real bookstore (`0009`, public visibility `UNTESTED`).
- **Customer Encounter (`MAEBASHI-V2-ENC-E01_0001` — Zen Eiko):** Voluntary shutter entry (`11:37`), unspoken career wish debated across handout/fatalism/encouragement, Attempt 1 failed via crowding + brawl (`12:02`–`13:38`), Attempt 2 succeeded emotionally after rewind via `不可能はない` + `「夢よ、咲け！」` + Eiko's self-authored vine climb (`17:42`–`21:08`). Real-world family/teacher/exam follow-up `UNTESTED`.
- **Ethical Appraisals (`MAEBASHI-V2-ETH-0001` – `0004`, `[VAL]`):** Unconsented dossier surveillance & privacy leak (`0001`), unilateral rewind & narrowed consent `歌ってもいいかな` -> `歌います` (`0002`), positive autonomy-preserving restraint rejecting both handout and fatalism (`0003`), and open ethical tension between enabling self-authorization vs. leaving material tuition/gender/family barriers untouched (`0004`).

---

## 8. Formal Visual & Non-Song Sound Retrieval Index (`MAEBASHI-V2-OBS-E01_0001` – `0018`)

| Canonical ID | Frozen Worker Cross-Links | High-Precision Verified Evidence |
|---|---|---|
| `OBS-0001`–`0002` | `VA-FORM-E01-001`–`002`, `MS-SND-002`/`013` | VHS rewind/FF bookends (`diag01`); 409 `shot_change` cadence bands (`~4.82 s/cut` canal debate -> `~2.04 s/cut` insert song) |
| `OBS-0003`–`0004` | `VA-FORM-E01-003`–`004`, `diag01`/`diag05`/`diag07` | 10 fps mechanical center-split stage-flat counter (`00:28.10`–`00:28.30`, `18:21.60`); gold-leaf sakura *fusuma* (`00:30.10`, 5 panels `18:47`); 2.0 s luminescent costume dissolution |
| `OBS-0005`–`0006` | `VA-FORM-E01-005`–`006`, `diag02`, `000147` | Domestic prism jars, mirror two-plane, empty corkboard behind head, duplicate desk/shop portrait cutaway (`03:54.2`), color panels & cosmic collapse (`05:38`) |
| `OBS-0007`–`0010` | `VA-FORM-E01-007`–`011`, `diag03`/`diag04` | Overhead pentagon (`09:08`) vs. fractured periphery (`15:44`); mirrored Eiko spotlights (`11:05`–`11:13`) & book-push reversal; 2-step ankle crowding (`12:35.0`–`12:35.8`); 3DCG wide / 2D close-up pipeline split |
| `OBS-0011`–`0013` | `VA-ACT-E01-001`–`006`, `diag02`/`05`/`06`, `POST-CHK-01/05/06/07` | Yuina 3-point brooding (`15:26`, `15:44`, `16:07`, `~34 s` offscreen gap); Azu graduated bow (`18:07.8`), `16:32.5` eyelid drop, `20:54.5` neutral gaze, slumped/sweating lounge (`21:11.5`/`21:21.5`), empty-handed walk past untouched custard box (`21:56.8`–`21:58.2`); Eiko's self-climb (`19:21`–`20:30`) |
| `OBS-0014`–`0018` | `VA-SPACE-E01-001`–`005`, `000126`/`000147`/`000198`/`000412`/`000632`/`001041`/`001048` | Represented Maebashi spaces (`大胡⇄中央前橋`, `赤城や、まんじゅう`, `I LOVE ♥ GUNMA`, `ローズアベニュー`, `県庁前`, `グリーンドーム`, `Rue Orion`, `群馬県中央病院`, `関東医科大学 医学部`), 4 Witch-Verse spatial states, Eiko's living-fossil Maebashi-Loop (`リスク[の]ない人生` -> `未来`), demonstrated motifs vs. unresolved zipper/camera man, 4 production-economy tests |

---

## 9. Recoverable Frozen Per-Unit Deltas Appendix

### E01 Frozen Delta (`MAEBASHI-E01` -> Entering Frontier for `MAEBASHI-E02`)
- **Added World/Setting Facts:** Spring 2025 Maebashi/Ogo (Reiwa 7); hybrid family sweet shop & photo studio (`赤城や、まんじゅう` / `写真館`); mobile shuttered-arcade Witch-Verse requiring 5 pooled weak witches (`99,999` register-point goal stated, untested); 4 Witch-Verse spatial states + bespoke customer inner-heart arenas.
- **Added Subjects:** Akagi Yuina (15), Niisato Azu, Kitahara Kyoka, Mitsumata Choko, Kamiizumi Mai (surnames credit-only except Yuina), Keroppe (zippered frog, invisible to non-witches), Zen Eiko (Customer #1), plus role-credited supporting figures and unnamed straw-hatted camera man (`UNKNOWN`).
- **Added Narrative/Relational Deltas:** Five-girl flower shop opened via Yuina's concrete image; Pre-open Encounter #1 (Zen Eiko) failed then repaired via Keroppe's rewind, blue-rose `不可能はない`, and `「夢よ、咲け！」` (bounded `M3`, Eiko wakes holding blue rose in bookstore); zero register points shown; all four veterans physically drained post-magic vs. upright Yuina; Azu walks past Yuina's untouched custard box declaring `あんたとは絶対無理 / 田舎者嫌い / 顔がムカつく`, leaving ensemble cohesion unresolved entering `MAEBASHI-E02`.
- **Frozen Hypotheses Locked Pre-E02:** `MAEBASHI-V2-HYP-0001` through `0006` (see §1.3).
- **Mandatory Procedural Upgrades Carried Into E02–E12:** (1) Multi-frame `0.2–0.3 s` burst rule for `post-release` physical-action reconciliations; (2) mandatory attribution-basis tags on non-frontal shots; (3) mandatory isolated-WAV lyric/overlap spot-checks before declaring zero divergence; (4) strict endpoint-vs-continuous-path offscreen-gap reporting; (5) centralized full-resolution still verification for closing credits and dense props before Stage 1 freeze.
