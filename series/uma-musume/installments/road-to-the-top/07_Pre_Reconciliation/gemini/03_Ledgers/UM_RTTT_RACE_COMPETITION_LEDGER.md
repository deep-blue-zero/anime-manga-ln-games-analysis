---
title: ROAD TO THE TOP Race and Competition Ledger
artifact_id: UM_RTTT_RACE_COMPETITION_LEDGER_GM
artifact_type: race_competition_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: gemini
team_namespace: GM
schema_only: false
version: "1.3"
status: draft_noncurrent
stage_state: FROZEN_PRE_RECONCILIATION
team_checkpoint: CKP05_STAGE_B_RECONCILED
freeze_state: FROZEN_PRE_RECONCILIATION
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
scope: Depicted competition, audiovisual staging and strict historical quarantine (Gemini independent film reading)
source_boundary: "Blu-ray theatrical film only (UM-RTTT-2024-FILM-BD-W01); zero historical 1999 JRA backfill; zero canonical acceptance claimed"
created: 2026-12-04
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: false
---

# Race and competition ledger (Gemini Pre-Reconciliation)

This is the Gemini team's noncurrent competition ledger under the [analytical method](../../../00_Method/UM_RTTT_ANALYTICAL_METHOD.md) and [independent-team contract](../../../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md). **Accepted canonical race records: 0. Team-local depicted race records allocated: 11 (`RTTT-BD-GM-RACE01`–`RTTT-BD-GM-RACE11`). Historical context facts allocated: 0 (strict quarantine enforced).** Read alongside the [Scene/Evidence Ledger](UM_RTTT_SCENE_EVIDENCE_LEDGER.md), [AV Motif/Performance Ledger](UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md), and [Claim Ledger](UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md).

## Shared Common Record Envelope

```yaml
source_unit: RTTT_FILM_BD
team_owner: gemini
team_namespace: GM
analytical_basis_commit: d0a35726dd0662b13cb68d8efc002166bec87afd
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f
edition: BLU_RAY_THEATRICAL_FILM
selected_streams: {video: 0, audio: 1, subtitle: 2}
source_clock: SOURCE_PRESENTATION_TIME_ZERO
capability_receipt_ref: "neutral_av_probe.mp4 (1.0 fps CONTINUOUS_AV) + 17 native-1080p SP4 strips (4–8 fps, 577 frames) + Principal/SP2 native-1080p finish strips + lossless Stream 1 FLAC audio"
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
later_reconciliation_mapping_ref: UNASSIGNED
```

## Strict Historical-Quarantine & Cross-Specialist Reconciliation Audit

1. **Zero real-world 1999 JRA backfilling (`OBJ003` IDs verified against Part I):** Proper race names for **`RACE02`** (`初重賞`), **`RACE06`** (TMO's 2nd win), and **`RACE10`** (`京都 11R` GII Kikuka Sho prep) are **not stated or shown** in `UM-RTTT-2024-FILM-BD-W01` and are strictly recorded as `UNDEPICTED / UNVERIFIED`. *(Integrator audit note: `SP1` and `SP2` informally used a real-world historical title for `RACE10` in their raw frozen field notes; the Integrator quarantined and removed that external title based on `Principal`, `SP4`, and `CR` Stage B reserve-segment direct verification of `京都 11R` / `GII` / `前哨戦` only.)*
2. **Zero backfilled distances, dates, odds, or unnamed runner names (`OBJ003` reconciled):** Distances for **`RACE01`–`RACE06`, `RACE08`, and `RACE10`** (`RACE07` Satsuki Sho has depicted `2,000m(内)`, `RACE09` Derby `2,400m`, `RACE11` Kikuka Sho `3,000m`), official going-grade words for **`RACE01`, `RACE07`, and `RACE09`** (plus flashback races `RACE02`, `04`, `06`), TMO's market favoritism ranks in **`RACE07` and `RACE09`**, and all market odds ranks in **`RACE10` and `RACE11`** are explicitly marked `UNDEPICTED / UNVERIFIED`.
3. **Kikuka Sho Blurred Background Scoreboard & Swan Post Audits (`OBJ007` hedged strictly):** Native 1080p inspection (`sp4_r8_kikuka_gate_start`, `sp4_r8_kikuka_finish`, `sp4_r8_kikuka_board`, `cr_stageA_strip05`, `p_kikuka_finish`, `p_kikuka_board`) proves (a) the Kyoto swan wings read **`11.7 SUN`** and **`菊花賞 GI`** with **no post time printed** (correcting Principal's initial `2 fps` misread of `15:40`), and (b) the heavily defocused shallow-DOF Kyoto board behind ADV has rows `I` and `II` cropped above the top edge (`UNDEPICTED ON BOARD`) and **illegible solid blue bokeh discs on the left** — assigning `IV: 2` and `V: 10` is a **wire-aligned ordinal inference** corroborated by `sp4_r8_kikuka_finish` (`4th Gate 2`, `5th Gate 10`), while row `III` (`3`/`9`), `クビ`, `タイム 3.07.6` (with `6` grazed by ADV's chin), and `芝 良` are **low-legibility bokeh silhouettes**, NOT crisp board typography (correcting `SP1`/`SP2`'s casual `I: 9 / II: 2 / III: 10` read).

---

## Part I — Complete Depicted Race Inventory (`RTTT-BD-GM-RACE01`–`RTTT-BD-GM-RACE11`, Presentation Order)

| Race ID | Checkpoint | Depiction Mode | Diegetic Race Name & Text Witness | Continuous Film Interval (`HH:MM:SS.mmm` / `[start_ms, end_ms)`) | Venue / Surface / Distance / Going | Field & Verified Gates / Bibs / Favoritism | Depicted Result & Native Witness | Linked Scenes / OBS / CS / CLM |
|---|---|---|---|---|---|---|---|---|
| `RTTT-BD-GM-RACE01` | `CKP01` | `PRESENT` (Cold Open, in medias res at 4th turn) | `弥生賞` (Yayoi Sho; spoken commentary & dialogue) | `[00:01:05.500, 00:02:27.939)` / `[65500, 147939)` | Nakayama (`NAKAYAMA` rail), clockwise wet turf; distance & official going grade `UNDEPICTED`; heavy rain/mud | ~12+ at wire; NTR `#12`, ADV `#6` (`1番人気`), Aback Blaze `#4` | **1st NTR (`#12`)**, **2nd ADV (`#6`)** (~0.5–0.75 lengths visually, `sp4_r1_yayoi_finish` 8 fps), **3rd Aback Blaze (`#4`)** (~2–3 lengths back). Official board `UNDEPICTED`. | `SC002`; `OBS0003`–`0005`; `CS0001`, `CS0009`; `CLM0001`, `CLM0018` |
| `RTTT-BD-GM-RACE02` | `CKP01` | `FLASHBACK` (NTR reminiscence) | Unnamed `初重賞` (spoken by NTR: "first graded race") | `[00:07:31.000, 00:07:39.000)` / `[451000, 459000)` | Unnamed sunny turf oval; distance & going `UNDEPICTED` | Field `UNDEPICTED`; ADV dark-green bib `#4`, `1番人気` | **1st ADV (`#4`)** (comfortable rail win; exact margin `UNDEPICTED`). | `SC005`; `OBS0010`; `CS0002`, `RS0001` |
| `RTTT-BD-GM-RACE03` | `CKP01` | `FLASHBACK` (Okita reminiscence) | `ちびっこクラブ 交流大会` (wooden arch sign) | `[00:10:01.000, 00:10:21.246)` / `[601000, 621246)` | Local youth dirt oval; sunny dry dirt; distance `UNDEPICTED` | ~6–8 children in tracksuits (no numbers/odds) | **1st young NTR** (clear multi-length rally win after peers cheer; right arm flung skyward). | `SC006`; `OBS0014`; `CS0001`, `CS0022`; `CLM0003` |
| `RTTT-BD-GM-RACE04` | `CKP01` | `BROADCAST_CLIP` (Street screen `TAKEYA`) | `毎日杯` (Mainichi Hai; magazine & Oguri dialogue) | `[00:12:01.846, 00:12:29.874)` / `[721846, 749874)` | Hanshin (`11R 阪神レース場` chyron), sunny turf; distance & going `UNDEPICTED` | Field & odds `UNDEPICTED`; TMO dark-green bib `#1` | **1st TMO (`#1`)** by **`3バ身から4バ身のリード`** (3–4 lengths, spoken commentary); 3rd consecutive win & 1st graded win. | `SC007`; `OBS0016`; `CS0017`; `CLM0012` |
| `RTTT-BD-GM-RACE05` | `CKP01` | `FLASHBACK` (`2ヶ月前` TMO montage) | `未勝利戦` (Maiden race; `sp1_pgs03` verified) | `[00:13:49.000, 00:13:58.755)` / `[829000, 838755)` | Unnamed sunny **dirt** track; distance `UNDEPICTED` | Field `UNDEPICTED`; TMO white bib `#1` | **1st TMO (`#1`)** (clear margin; exact distance/order `UNDEPICTED`). | `SC007`; `OBS0018`; `CS0017` |
| `RTTT-BD-GM-RACE06` | `CKP01` | `FLASHBACK` (`2ヶ月前` TMO montage) | Unnamed 2nd consecutive win (`2連勝`, spoken) | `[00:13:59.000, 00:14:02.500)` / `[839000, 842500)` | Hanshin (`HANSHIN` post), overcast turf; distance `UNDEPICTED` | Field `UNDEPICTED`; TMO black bib (numeral motion-blurred / `UNVERIFIED`) | **1st TMO** (exact title/margin `UNDEPICTED`). | `SC007`; `OBS0018`; `CS0017` |
| `RTTT-BD-GM-RACE07` | `CKP01` | `PRESENT` (Centerpiece GI #1) | `皐月賞 [GI]` (Satsuki Sho; banner `15:40発走`, desk calendar `4/18`) | `[00:18:11.000, 00:24:25.500)` / `[1091000, 1465500)` | Nakayama (`中山レース場` / `NAKAYAMA`), clockwise inner turf **`2,000m(内)`**; heavy rain / wet degraded turf (`芝の状態もよくなかった`; official label `UNDEPICTED`) | **`17名`** (18-stall block); `1番人気` ADV (gate `UNDEPICTED`), `2番人気` NTR (**`Gate 7`** verified `sp4_r5_satsuki_gate`), TMO dark horse `伏兵` (gate/odds `UNDEPICTED`) | **Wire verified (`sp4_r5_satsuki_finish` 8 fps, `sp2_03`, `p_satsuki_finish`):** **1st TMO** (~head–half-length outside), **2nd unnamed black-and-gold inside runner**, **3rd NTR** (~neck behind 2nd, confirmed `SEG09` `3着`), **6th ADV** (confirmed `SEG09` `6着`, sudden pre-race illness). Official board `UNDEPICTED`. | `SC010`–`SC011`; `OBS0024`–`0031`; `CS0003`, `CS0010`, `CS0018`; `CLM0002`, `CLM0018`, `CLM0020` |
| `RTTT-BD-GM-RACE08` | `CKP02` | `FLASHBACK` (ADV camp disclosure) | `ポニーカップ` (school banner) | `[00:30:26.074, 00:31:00.400)` / `[1826074, 1860400)` | School grass field; sunny; distance `UNDEPICTED` | ~6+ children in tracksuits | **1st child ADV** (dominant multi-length win; immediately overwhelmed by unexplained tears post-wire). | `SC014`; `OBS0036`; `CS0011`; `CLM0007` |
| `RTTT-BD-GM-RACE09` | `CKP02` | `PRESENT` (Centerpiece GI #2) | `日本ダービー・東京優駿 [GI]` (`6/6 SUN`) | `[00:39:46.000, 00:48:11.000)` / `[2386000, 2891000)` | Tokyo (`東京レース場` / `URA TOKYO RACE COURSE`), counter-clockwise turf **`2,400m`**; sunny dry turf (official going label `UNDEPICTED`) | **18 runners** (18 stalls loaded; `#16 ノーティカルツール` slow break); `1番人気` NTR (`#11`), `2番人気` ADV (`#2`), TMO (**`#14`** stall verified `sp4_r6_derby_gate`; odds `UNDEPICTED`) | **Official Board (`東京 11R`, 1080p verified `sp4_r6_derby_board`/`board2`):** **`I: 2` (ADV)**, **`II: 11` (NTR, `クビ`)**, **`III: 14` (TMO, `1 1/4`)**, **`IV: 9` (`2 1/2`)**, **`V: 1` (`1 3/4`)**, time **`2.25.3`**. Side-on wire confirmed (`sp4_r6_derby_prewire`, `p_derby_finish_exact`). | `SC017`–`SC018`; `OBS0043`–`0049`; `CS0004`, `CS0012`, `CS0019`; `CLM0004`, `CLM0008`, `CLM0019` |
| `RTTT-BD-GM-RACE10` | `CKP03` | `PRESENT` (Centerpiece Prep, in medias res at 4th turn) | **Unnamed Kyoto 11R GII Kikuka Sho Prep** (`京都 11R` / `GII` / `前哨戦`; proper title `UNDEPICTED`) | `[01:07:29.000, 01:08:53.004)` / `[4049000, 4133004)` | Kyoto (`KYOTO RACE COURSE` / `京都 11R`), clockwise turf; distance `UNDEPICTED`; partly cloudy / **`芝 良`** (`ダート 良`) | ~14 crossing wire (total `UNDEPICTED`); ADV `#11`, NTR `#8`, TMO absent; odds `UNDEPICTED` | **Official Board (`京都 11R`, 1080p verified `sp4_r7_g2prep_board`, `p_kyoto_g2_finish`):** **`I: 11` (ADV)**, **`II: 8` (NTR, `クビ`)**, **`III: 4` (`1 1/2`)**, **`IV: 1` (`1 1/4`)**, **`V: 5` (`ハナ`)**, time **`2.12.3`**, **`芝 良`**. Wire confirmed (`sp4_r7_g2prep_finish`). | `SC027`; `OBS0063`; `CS0006`, `CS0014`; `CLM0005`, `CLM0010` |
| `RTTT-BD-GM-RACE11` | `CKP05` | `PRESENT` (Centerpiece GI #3 Climax) | `菊花賞 [GI]` (Kikuka Sho; swan wings `11.7 SUN` / `菊花賞 GI`; post time `UNDEPICTED`) | `[01:18:53.500, 01:31:28.000)` / `[4733500, 5488000)` | Kyoto (`京都レース場` / `KYOTO`), clockwise 1.5-lap turf **`3,000m`**; clear blue sky / soft-bokeh `芝 良` | **`15人`** (15 stalls verified `sp4_r8_kikuka_gate_start`/`break`): **`Gate 1` NTR**, `Gate 2`, **`Gate 3` Rapid Builder**, **`Gate 4` TMO**, `Gate 10`, **`Gate 14` ADV**; market odds `UNDEPICTED` (jumbotron illegible) | **Wire Forensics (`sp4_r8_kikuka_finish` 8 fps, `p_kikuka_finish` 6 fps, `sp2_10` 4 fps, `cr_stageA_strip04`):** **1st NTR (`1`)**, **2nd TMO (`4`, ~neck visually)**, **3rd Rapid Builder (`3`, ~head/neck behind TMO)**, **4th Gate `2`**, **5th Gate `10`**, **6th ADV (`14`)**. **Heavy-Bokeh Board (`sp4_r8_kikuka_board`, `cr_stageA_strip05`, `OBJ007`):** `I`/`II` cropped above frame; blue left rank badges illegible discs (`IV: 2` / `V: 10` = wire-aligned ordinal inference); `III` bokeh `3`/`9`; low-legibility bokeh silhouettes `クビ`, `3.07.6` (`6` grazed by chin), `芝 良`. | `SC031`–`SC035`; `OBS0070`–`0080`; `CS0008`, `CS0016`, `CS0021`; `CLM0006`, `CLM0011`, `CLM0019`, `CLM0020` |

---

## Part II — Detailed Phase Capture for the Five Centerpiece Races

### 1. `RTTT-BD-GM-RACE01` — Yayoi Sho (`弥生賞`, `[00:01:05.500, 00:02:27.939)`)
- **Phase 1 (`00:01:05.5–00:01:38.2` — Storm Smash-Cut & Outward Anchor):** Heavy Dutch-tilt mud spray breaks the serene prologue; NTR (`#12`) stalks forward outside-center past the `4` marker, glances laterally to lock onto Okita in the rainy stands (`OBS0003`), converting spectator support into forward surge (`M02` electric guitar/strings).
- **Phase 2 (`00:01:38.2–00:02:03.5` — Closing-Speed Asymmetry & Wire):** 1st-favorite ADV (`#6`) rockets wide outside (`負けられない あの子のためにも！`) framed through worm's-eye grass blades (`OBS0003`), visually establishing the film's core biomechanical polarity: NTR's sustained forward drive vs. ADV's explosive late closing kick (`鋭く切れる末脚`), which falls ~0.5–0.75 lengths short at the `NAKAYAMA` wire (`OBS0004`).
- **Phase 3 (`00:02:08.5–00:02:27.9` — Post-Race Rack-Focus Polarity):** Open-armed radiant NTR blurs foreground while sharp focus isolates panting ADV alone in wet rain (`OBS0005`, continuous rain `>-38 dB` before `0.436 s` gap into OP). *Counterreading check:* Reduced crowd loudness on ADV could reflect spatial mic distance rather than purely subjective acoustic isolation (`SP3` rival logged).

### 2. `RTTT-BD-GM-RACE07` — Satsuki Sho (`皐月賞 [GI]`, `[00:18:11.000, 00:24:25.500)`)
- **Phase 1 (`00:18:11–00:20:32.8` — Tunnel Hierarchy, Misread Illness & Gate Anxiety):** TMO disrupts bilateral rivalry from the high tunnel parapet (`OBS0024`). Broadcast analyst misreads ADV's cold-sweating pre-race illness as veteran composure (`OBS0025`). NTR clutches her stomach inside `Gate 7` (`OBS0026`, recalling childhood dread `OBS0014`).
- **Phase 2 (`00:20:32.8–00:22:26.0` — Inner-Track Trap & ADV Stall):** NTR hugs Corner 1 tightly (paying off dawn cone drills `OBS0007`), then gets boxed behind tiring leaders on Nakayama's tight `2,000m(内)` backstretch (`OBS0027`, polite inner restraint costing decisive early initiative). ADV abruptly fades (`6着`) as camera pulls away into rain mist; NTR bursts through a dark-vignetted center seam.
- **Phase 3 (`00:22:37.8–00:23:05.0` — Droplet Vacuum, 180° Barrel Roll & Spotlight Wire):** `M17` cuts instantaneously into twin deep audio troughs (`1.391 s` & `2.665 s`) split solely by a `0.450 s` droplet plip turning purple into amber-gold (`OBS0028`). An unbroken `3.25 s` virtual-camera plunge & **180° upside-down barrel roll** (`sp2_02`) reveals TMO sweeping wide from the back despite hidden thigh taping (`OBS0020`). Across the wire (`OBS0029`), a non-naturalistic `1.0 s` golden spotlight illuminates TMO's ~head–half-length win over the unnamed black/gold 2nd-place runner and 3rd-place NTR (~neck behind 2nd) before snapping back to flat rain grey.
- **Phase 4 (`00:23:18–00:24:25.5` — Three-Way Aftermath):** Reversed rack-focus isolates stunned NTR (`OBS0030`, raw personal hunger `取りたかったな 私が` before supporter cheers + cheek-slap bring sunbreak); hard cut drops to ADV bent double collapsing into `1.998 s` silence (`OBS0031`). *Required verification / counterreading:* Satsuki Sho official printed margins & clock remain `UNDEPICTED`; droplet vacuum may combine theatrical suspense engineering with subjective shock.

### 3. `RTTT-BD-GM-RACE09` — Japanese Derby (`日本ダービー・東京優駿 [GI]`, `[00:39:46.000, 00:48:11.000)`)
- **Phase 1 (`00:39:46–00:41:55.5` — Clear Blue Sky, Collective Manifesto & Gate Calm):** Weather flips to brilliant Tokyo summer sun. TMO delivers an inclusive field-wide manifesto (`我がライバルたちよ`, `OBS0043`) from Gate `14`. Unlike Satsuki Sho, 1st-favorite NTR (`#11`) shows zero stomach-clutching anxiety, breathing calmly through a **`4.600 s` pre-start hush** (`SP3 #9`) into an 18-runner break (`#16` slow out).
- **Phase 2 (`00:42:07–00:45:13` — Orthodox Blueprint & ADV's Cognitive Flip):** Over even-paced `2,400m`, NTR marks mid-pack TMO cleanly (`いいマーク`, Rice Shower) while 2nd-favorite ADV (`#2`) settles 3rd-from-last. Entering Tokyo's long straight, TMO flashes crimson (`00:42:59`) swinging wide, NTR surges past her cleanly in orthodox sustained speed (`OBS0044`, appearing to validate Okita's blueprint), while far outside ADV shifts from guilt duty to living desire (**`勝たなきゃ / 勝ちたい！ この2人に`** flashing sunset outstretched palms `00:44:26`).
- **Phase 3 (`00:45:14.5–00:46:11` — Cyan Starburst Eclipse & Expanded Wire/Facial Dilation, `OBJ001`/`OBJ015` verified):** Invisible at `1.0 fps`, `sp2_05` uncovers ADV's `<0.25 s` **electric-cyan starburst eye-flare** launching a `3.5 s` super-slow-mo outside overtake (`外からアドマイヤ！`, `私だって！`, `OBS0045`). Okita loses stoicism shouting hoarsely (`行けーっ！`); zero-shift native-1080p wire forensics (`cr_stageB_strip04_derby_wire_exact` + `cr_stageA_strip07_derby_wire`, `OBS0046`) verify **`~2.25–2.50 s` side-on pink horseshoe wire slow-motion (`00:45:57.500–00:45:59.750+`)** as ADV (`#2`) edges NTR (`#11`) by a **neck (`クビ`)** in **`2.25.3`** with TMO (`#14`) 3rd (`1 1/4` lengths back), followed by **`~5.25–5.50 s` of screaming facial slow-motion (`00:46:00.0–00:46:05.25`)** (`~7.75–8.0 s` combined dilation) cutting to the high Tokyo aerial at **`00:46:05.500`**.
- **Phase 4 (`00:46:29–00:48:11` — Paradoxical Double Destabilization):** ADV briefly basks in vertical golden sunlight (`OBS0047`); TMO sheds one silent tear then applauds ADV; NTR collapses wailing in merciless clear blue sky before the giant `東京 11R` board (`OBS0048`, `OBS0049`) because flawless peak execution still fell a neck short — while ADV's brief enjoyment immediately triggers her `10.433 s` silence-void guilt nightmare (`OBS0050`).

### 4. `RTTT-BD-GM-RACE10` — Unnamed Kyoto 11R GII Prep (`京都 11R`, `[01:07:29.000, 01:08:53.004)`)
- **Phase 1 (`01:07:29–01:08:16.5` — Compressed Trauma Re-Enactment):** Entered at Corner 4 on firm (`芝 良`) clockwise Kyoto turf (TMO absent). NTR (`#8`) anticipates ADV's outside move, surges to the front, flashes a **1-second pitch-black shock freeze (`01:08:02`)** + kinetic first-person POV chasing ADV's `#11` sash, and battles back to lose by the exact same **neck (`クビ`)** in **`2.12.3`** (`OBS0063`).
- **Phase 2 (`01:08:16.5–01:08:53.0` — Opposite Psychological Trajectories):** While grandstand spectators wrongly pity NTR (`トップロード辛いだろうなー`), NTR immediately executes her **double cheek-slap reset** (`戻ってきたな ナリタトップロードが`), reversing her Derby collapse — whereas victorious ADV vanishes into the cold blue-flame tunnel chasm (`OBS0064`), revealing her fatalistic deterioration.

### 5. `RTTT-BD-GM-RACE11` — Kikuka Sho (`菊花賞 [GI]`, `[01:18:53.500, 01:31:28.000)`)
- **Phase 1 (`01:18:53.5–01:22:21.5` — Tunnel Triad Parity & Gate Poise):** All three leads walk out abreast in shared sunlight (`OBS0071`). Breaking from inside **`Gate 1`** (`15人`, `3,000m`, `11.7 SUN`, `芝 良`), serene smiling NTR breathes through poised symmetrical `1.37 s`/`1.36 s` troughs (`SP3 #18`, contrast Derby's tense `4.600 s`) into a synchronized 15-runner start.
- **Phase 2 (`01:22:21.5–01:24:59.0` — Slow-Pace Patience, Crimson Pain & Corner-4 Traffic Trap, `OBJ001` verified):** Rice Shower and commentary flag the slow Lap-1/backstretch pace (`OBS0072`). Defying crowd predictions (and rejecting Okita's earlier early-pace detour), NTR checks outside (`外を確かめている`) and holds calm 3rd on the inside rail through Kyoto's Corner-3 rise (`だがまだ動かない！`). At `01:23:11`, blood-crimson leg agony strikes ADV (noticed mid-race by TMO). At the `8` (800m) pole, desperate ADV commits early and wide (`Gate 14`); attempting to shadow her, **TMO (`Gate 4`) gets decisively boxed in behind Rapid Builder (`Gate 3`) and pack runners entering Corner 4 across `01:24:55.250–01:24:59.000`** (zero-shift verified `cr_stageB_strip07_kikuka_boxin_exact`, `身動きが取れない`), forfeiting decisive ground.
- **Phase 3 (`01:25:02–01:28:08` — Dual Climax: NTR's Breakaway & ADV's 2-Minute Diegetic Suspension):** NTR flashes her complete journey, takes the sunlit Corner-4 inside-center seam over the ensemble address chorus (`OBS0073`), and surges clear. Simultaneously, ADV's crimson collapse rips `M51` away into **`5.179 s` verified literal digital silence (`<-50 dB`)** after `まだ…走り…たい` (`OBS0074`), opening a 2-minute subjective sunrise/Milky Way water-mirror liberation with her twin sister and remembered NTR (`OBS0075`), before a **`0.75 s` runner-driven horizontal kinetic wipe** (`sp2_09`) hurls momentum directly back onto sunlit Kyoto grass.
- **Phase 4 (`01:28:08–01:29:24.5` — Sacred Suspension, OP Reprise & Wire Forensics):** Breaking wide late, TMO charges furiously (`追いすがる`, crimson eye-flare). Okita abandons his cap-brim shield to weep and roar `駆け抜けろ！頂点への道を！` over **relative damping** (`M54`, `0` intervals `<-38 dB`, `OBS0076`), launching a childhood-to-adult graphic match-cut straight into the **OP reprise `M55`**. Three independent native-1080p wire strips (`OBS0077`) confirm exact finish order past Kyoto's twin-swan pole in organic daylight: **1st NTR (`1`)**, **2nd TMO (`4`, ~neck)**, **3rd Rapid Builder (`3`, ~head/neck behind TMO)**, **4th Gate `2`**, **5th Gate `10`**, **6th ADV (`14`, unbroken joyful stride)**.
- **Phase 5 (`01:29:25–01:31:28` — Triadic Resolution, `OBJ007` hedged):** Announcer breaks into tearful jubilation; NTR's confetti sky-corner fist directly inverts her Derby collapse (`OBS0078`); ADV plants both boots evenly on sunlit grass with an upright ear-perk (`ありがとう / 見ていてね`, `OBS0079`, before the heavily blurred top-cropped Kyoto board whose illegible blue ordinal discs align by wire forensics to `IV: 2` / `V: 10` beside soft-bokeh `クビ`, `3.07.6`, `芝 良`); TMO serenely concedes (`今回は完敗だ`, `OBS0080`); Curren snaps the sunlit triad photo.

---

## Part III — Conditioning, Strain & Unreliable Diegetic Framing Summary (SP4 Synthesis Preserved)

1. **Physical Strain & Coaching Arc (`T1`–`T16`, `S1`–`S5`):** Links TMO's hidden thigh taping (`S1`, `OBS0020`), ADV's pre-Satsuki illness/ankle-taping (`S2`, `OBS0032`) -> promenade/midnight leg spasms (`S4`, `OBS0053`/`0056`/`0058`) -> medically unexplained bandaged shin (`S5`, `OBS0062`/`0067`: `病院で診てもらっても異常はなかった`), and NTR's pre-Derby appetite loss (`S3`, `OBS0039`) -> post-Derby stiff beach stride (`T12`, `OBS0052`) -> compulsive tire-pull (`T14`, `OBS0054`) -> kids' clinic recovery (`T15`, `OBS0059`) -> Okita's four-stage coaching evolution from diagnostic technician to collaborative mentor yielding final agency (`T16`, `OBS0070`).
2. **Non-Omniscient Diegetic Commentators & Crowd:** Across four major junctures (`RACE04` Derby projection, `RACE07` misread of sick ADV as calm, `RACE10` crowd pity during NTR's exact resilience bounce-back, `RACE11` crowd predicting an early jump NTR wisely declines), commentary and spectators operate as situated dramatic framers rather than omniscient narrators (`CLM0020`).

---

## Part IV — Historical-Context Records (`RTTT-BD-GM-CTX...`)

**None (`0` records allocated).** External 1999 JRA racing records are outside this phase's authorized source boundary and remain deferred to separately authorized optional context (`RTTT-HYP0018`).
