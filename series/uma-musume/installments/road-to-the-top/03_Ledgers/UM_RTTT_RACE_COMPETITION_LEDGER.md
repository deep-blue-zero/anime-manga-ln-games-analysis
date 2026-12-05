---
title: ROAD TO THE TOP Race and Competition Ledger
artifact_id: UM_RTTT_RACE_COMPETITION_LEDGER
artifact_type: race_competition_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
version: "2.0"
status: canonical
scope: Depicted competition, audiovisual staging and separately sourced historical comparison
source_boundary: "Blu-ray theatrical film UM-RTTT-2024-FILM-BD-W01 only ([0, 5948485) ms); 11 depicted races accepted; 0 external historical context records"
created: 2026-11-22
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
---

# Race and competition ledger

This ledger asks how a competition is staged and experienced, and how it affects particular characters. **Depicted races allocated: 11 (`RTTT-BD-RACE01`–`RACE11`). Historical context facts allocated: 0 (strictly quarantined outside authorized film boundary).** Read alongside the [AV ledger](UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md), [Cross-Model Reconciliation Record](../05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md), and [method](../00_Method/UM_RTTT_ANALYTICAL_METHOD.md).

## Film scope and independent-team record envelope

The sole intended primary narrative corpus is the supplied Blu-ray theatrical film, source unit `RTTT_FILM_BD`, witness `UM-RTTT-2024-FILM-BD-W01`. The complete film is one substantive unit. Sequence checkpoints preserve chronological knowledge and resumability; they do not create independently admitted episodes. The original episodic schemas are historical; no episodic witness is presumed available or admitted.

During the independent readings, this canonical ledger retains **zero accepted records**. Each team writes only its own counterpart under `07_Pre_Reconciliation/codex/03_Ledgers/` or `07_Pre_Reconciliation/gemini/03_Ledgers/`, relative to the installment root. The [independent-team contract](../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) owns the common schema, namespace rules and later reconciliation mappings. Team-internal adoption is not canonical acceptance; no team observation or claim enters this accepted ledger before a separately authorized cross-model reconciliation and acceptance transaction.

Every film record carries this envelope in addition to the responsibility-specific schema below:

```yaml
source_unit: RTTT_FILM_BD
team_owner: TEMPLATE_CODEX_GEMINI_OR_LATER_CANONICAL_INTEGRATOR
team_namespace: TEMPLATE_CX_GM_OR_LATER_CANONICAL
analytical_basis_commit: TEMPLATE_VERIFIED_INTEGRATED_ARCHITECTURE_COMMIT
sequence_checkpoint_ids: []
contributor_and_contribution_ref: TEMPLATE
observation_freeze_ref: TEMPLATE
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: TEMPLATE_VERIFIED_MANIFEST_HASH
selected_streams: {video: TEMPLATE_ABSOLUTE_INDEX, audio: TEMPLATE_ABSOLUTE_INDEX, subtitle: TEMPLATE_ABSOLUTE_INDEX}
japanese_language_witness_ref: TEMPLATE
source_interval_ms: {start: TEMPLATE_INTEGER, end: TEMPLATE_INTEGER}
cue_or_frame_ref: TEMPLATE_OR_NOT_APPLICABLE
source_clock: SOURCE_PRESENTATION_TIME_ZERO
neutral_source_anchor: TEMPLATE_HASH_STREAMS_HALF_OPEN_MS_AND_CUE_OR_FRAME
inspection_coverage_ref: TEMPLATE_ACTUAL_CHANNELS_AND_INTERVALS
epistemic_basis: TEMPLATE_OBSERVATION_EXPLICIT_STATEMENT_INFERRED_STATE_INTERPRETATION_HYPOTHESIS
team_review_state: TEMPLATE_PENDING_ADOPTED_QUALIFIED_REJECTED_OPEN
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
later_reconciliation_mapping_ref: UNASSIGNED
```

Use continuous `HH:MM:SS.mmm` source presentation time and half-open integer-millisecond intervals throughout; retain original PTS/time-base or sample positions for finer measurements. A neutral interval anchor identifies source material, not an agreed scene, observation or interpretation. Team IDs carry `RTTT-BD-CX-` or `RTTT-BD-GM-` before the object kind and monotonic counter. Never erase the team namespace or equate different observations merely because their intervals overlap. The common contract supplies stable later mappings without changing frozen IDs.

## Depicted-race schema

Allocate `RTTT-BD-CX-RACE01` or `RTTT-BD-GM-RACE01` for an actual inspected film depiction; do not allocate an ID from an external race list. A repeated or remembered depiction links the original race ID and retains its own observed source interval. The following is an **unallocated template**.

```yaml
race_id: TEMPLATE_UNALLOCATED
source_unit: RTTT_FILM_BD
sequence_checkpoint_ids: []
source_id: TEMPLATE_MANIFEST_ID
edition: TEMPLATE
source_interval: {start: TEMPLATE, end: TEMPLATE}
diegetic_race_name_and_text_witness: TEMPLATE_OR_UNNAMED
depiction_mode: TEMPLATE_PRESENT_MEMORY_REPORT_MONTAGE_UNCERTAIN
participants_identified_in_source: []
participant_identity_uncertainties: []
pre_race_stakes_by_character: TEMPLATE_WITH_CS_AND_CLM_REFS
scene_and_observation_ids: []
staging_phase_refs: []
depicted_result_and_witness: TEMPLATE_OR_NOT_ESTABLISHED
aftermath_and_character_state_refs: []
historical_context_ids: []
adaptation_claim_ids: []
independent_contribution_and_review_refs: []
record_state: DRAFT
```

## Phase capture

Within each race, add a phase row for analytically consequential changes. Phases follow observed action rather than a predetermined start/middle/finish formula. Source intervals and observation IDs are mandatory; every interpretation uses a claim ID.

| Field | Capture responsibility |
|---|---|
| Spatial staging | Runner positions, depth, lateral relations, visibility and what establishes identity; leave unseen positions unknown |
| Pace and movement | Perceived acceleration/deceleration, gait and camera trajectory only through an adequate continuous route; separate an editorial impression from physical measurement |
| Camera and composition | Angle, framing, scale, objective/subjective viewpoint cues and their uncertainty |
| Shot/edit timing | Shot IDs, boundaries, measured durations, cuts and transitions; distinguish measured time from perceived rhythm |
| Body and expression | Animation, gaze, effort, strain or other visible details; emotional meaning remains an interpretation |
| Audio layers | Breathing/exertion, voice, footsteps/environment, crowd and commentary, with track/channel and inspected-route references |
| Music and silence | Cue entry/exit, development, energy change, relative silence and relation to image or dialogue, with timing evidence |
| Emotional and competitive stakes | Which character's stakes are expressed, inferred or withheld; rivalry/support/disclosure changes linked to CS/RS/CLM IDs |
| Perceptual effect | The argued viewer experience and why, including an alternative explanation and limits |

A finishing position alone does not explain the dramatic construction of a race. Do not infer unseen athletic mechanics from a cut, treat simulated camera movement as physical camera metadata, or treat commentary as omniscient narration without examining its status. A crowd reaction must be observed before its meaning is inferred.

## Historical-context schema

Allocate team-local `RTTT-BD-CX-CTX0001` or `RTTT-BD-GM-CTX0001` only for an externally verified fact. The present film reading does not authorize historical source acquisition; preserve this schema for separately authorized optional context. Prefer JRA records and other authoritative race archives, with original Japanese naming and date. Store history separately from fictional characterization. The template below contains no race result.

```yaml
context_id: TEMPLATE_UNALLOCATED
epistemic_state: EXTERNAL_CONTEXTUAL_FACT
historical_subject_and_date: TEMPLATE
fact: TEMPLATE_PRECISE_BOUNDED
authoritative_reference: TEMPLATE_URL_RECORD_IDENTIFIER
retrieval_date: TEMPLATE
reference_locator: TEMPLATE_TABLE_RACE_OR_SECTION
translation_or_name_variants: []
uncertainty_or_conflicting_records: []
related_depicted_race_ids: []
anime_observation_ids: []
adaptation_claim_ids: []
```

For a later historical-adaptation claim, compare the external fact with separately observed anime evidence: what is preserved, omitted, rearranged, personified or transformed, and what remains uncertain. An apparent parallel does not prove authorial intention. Never backfill an anime winner, participant, date, emotion or relationship from a historical result.

## Revision and acceptance

Keep depicted-race facts, performance observations and adaptation interpretations distinct. A new source edition receives a new source binding; the film account never overwrites historical episodic provenance, and no edition comparison is authorized by this ledger. Correct a misidentified runner or mistaken locator with a dated revision preserving the old record and review affected state and claim links. Record `DRAFT`, `ACCEPTED`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`, with independent reviewer and integrator dispositions in the film transaction record. All accepted race interpretations require the actual inspected channel; no sampled still set certifies motion, performance or musical timing.

## Race and context records

**Common Envelope:** Witness `UM-RTTT-2024-FILM-BD-W01` (`sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f`, streams `v0/a1/s2`, continuous MKV clock `[0, 5948485)` ms), `analytical_basis_commit: d0a35726dd0662b13cb68d8efc002166bec87afd`, `canonical_acceptance: ACCEPTED_CANONICAL_RECONCILED`. All `7/7` Codex and `11/11` Gemini race records reconcile cleanly into `11` presentation-order events (`RTTT-BD-RACE01`–`RACE11`) with **zero historical 1999 JRA backfill** (`CTX: 0`).

### 1. Accepted Depicted Race Records (`RTTT-BD-RACE01`–`RACE11`)

| Race ID | Interval `[start_ms, end_ms)` | Diegetic Name & Witness | Mode | Participants & Verified Bibs/Gates | Depicted Result & Witness | Spatial, Temporal & AV Staging Phases | Stakes, Aftermath & Links | Originating IDs & Disposition |
|---|---|---|---|---|---|---|---|---|
| `RTTT-BD-RACE01` | `[65607, 148300)` | `弥生賞` / `NAKAYAMA` (rain; no board/distance/going graphic) | Present | `#12 NTR`, `#6 ADV` (`1番人気`), `#4` bib prints `アベックドリーム`, `#5`, `#8`, `#11`; commentary names `アベックブレイズ` (`67.5 s`, no bib) | **1st `#12 NTR`**, **2nd `#6 ADV`** (~0.5–0.75L), **3rd unnamed burgundy-ponytail** (~1.5–2L behind `#6`), **4th `#4 アベックドリーム`** (`6 fps` wire `121.17 s`) | Depth inversion `#4` foreground -> `#12`/`#6` foreground (`OBS0006`); aftermath rack-focus drops crowd to rain + `ADV` 3 vapor breaths (`OBS0004`–`0005`) | Establishes `NTR` public joy vs. `ADV` private strain; `SC002`, `OBS0003`–`0006`, `CLM0001/18` | `CX-RACE01` / `GM-RACE01` / `BF1-B01` (`REVISE`) |
| `RTTT-BD-RACE02` | `[451250, 457250)` | `初重賞` (unnamed proper title & grade) | Flashback | `ADV` green bib `#4` + 7+ runners (sunny turf) | `ADV` pulls decisively clear in 1st (no wire shown; narrated as win) | Brief `6.0 s` white-framed memory inside corridor dialogue (`SC005`) | Establishes `NTR`'s admiration of `ADV`'s prior favorite status; `OBS0013` | `GM-RACE02` / `BF1-B02` (`STRENGTHEN`) |
| `RTTT-BD-RACE03` | `[601167, 621333)` | `ちびっこクラブ ★★★ 交流大会` (dirt) | Flashback | Young `NTR` + 3 runners (4 total, maroon/white tracksuits) | Young `NTR` wins by several lengths, waving right arm overhead | Daylight dirt cut inside `OKT`'s scouting memory (`SC006`) | Grounds `NTR`'s earnest clumsy beginnings & `OKT`'s bond; `OBS0018` | `CX-RACE02` / `GM-RACE03` / `BF1-B03` (`STRENGTHEN`) |
| `RTTT-BD-RACE04` | `[720000, 750000)` | `毎日杯` (`週刊トゥインクル` cover & `OGU` speech) / `URA 阪神レース場` | Broadcast | `TMO` green bib `#1` (turf) | `TMO` wins by **`3バ身から4バ身のリード`**, `3連勝で 重賞初制覇` | Street-screen broadcast (`TAKEYA`) with non-omniscient commentary speculating Derby next (`SC007`) | Introduces `TMO`'s public rise immediately undercut by 2:10 AM bedroom & thigh patches; `OBS0020`, `CLM0012` | `CX-RACE03` / `GM-RACE04` / `BF1-B03` (`REVISE`) |
| `RTTT-BD-RACE05` | `[832000, 836000)` | `未勝利戦` (dirt maiden) | Flashback | `TMO` white bib (dirt; plain finish post) | `TMO` wins (`勝ちました`), `DOT` cheers in stands | `4.0 s` white-flashed clip following `2ヶ月前` ankle unwrap & `おケガ` dialogue (`SC008`) | First leg of `TMO`'s post-injury comeback schedule; `OBS0023`–`0024` | `GM-RACE05` / `BF1-B03` (`STRENGTHEN`) |
| `RTTT-BD-RACE06` | `[838839, 842759)` | Unnamed 2nd win / `HANSHIN` (overcast turf) | Flashback | `TMO` **black bib `#13`** (crisply legible `839.047 s`) ahead of `#9` | `TMO` wins (`2連勝です！`) | `3.92 s` 2-shot turf flashback (`SC008`); resolves `GM-Q0002` #1 | Second leg of `過酷なローテ` rotation; `OBS0025` | `GM-RACE06` / `BF1-B03` (`REVISE`) |
| `RTTT-BD-RACE07` | `[1233000, 1396000)` | `皐月賞 [GⅠ] 4.18.sun` / `中山レース場` (Turf 2000m, rain, 17 runners; no post time/board) | Present | `ADV` (`1番人気`), `NTR` (`2番人気`, Gate `#7`), `TMO`, 14 others | **1st `TMO`**, **2nd unnamed black-and-gold inside runner**, **3rd `NTR`** (~neck behind 2nd, ~0.75–1L behind `TMO`); `ADV` stalls entering stretch | Rain prevents deep pre-start quiet (`0` `<-45 dB`); `NTR` visibly pinned on inside rail + chooses not to burn legs (`1274–1292 s`); `NTR`-bracketed violet->gold droplet (`1360.7–1363.5 s`) + 180° inversion (`1365.2–1368.7 s`); `1.33 s` golden bokeh slow-mo wire (`1380.7–1382.0 s`) | Overturns 2-horse forecast; triggers `NTR`'s tears & cheek-slap reset, `OKT`'s stride diagnosis, `TMO`'s first Classic crown; `SC011`–`013`, `OBS0031`–`0038`, `CLM0018/20` | `CX-RACE04` / `GM-RACE07` / `BF1-B04` (`STRENGTHEN`) |
| `RTTT-BD-RACE08` | `[1828000, 1860000)` | `ポニーカップ` (schoolyard grass) | Flashback | Young `ADV` + >=3 trailing children | Young `ADV` wins easily by wide margin | Slow silent weeping under cheering adults + forearm eye-wipe over piano/strings (`SC016`) | Establishes victory-induced grief predating Tracen rivalry; `OBS0041` | `CX-V0028-V` / `GM-RACE08` / `BF1-B06` (`STRENGTHEN`) |
| `RTTT-BD-RACE09` | `[2515000, 2765500)` | `日本ダービー GⅠ 6/6 SUN` / `URA TOKYO RACE COURSE` (`東京 11R`, 18 stalls) | Present | `#2 ADV`, `#11 NTR`, `#14 TMO`, `#16 ノーティカルツール` (slow break), `#9`, `#1`, 12 others | Official `東京 11R` board: **1st `#2 ADV` (`クビ`)**, **2nd `#11 NTR` (`1 ¼`)**, **3rd `#14 TMO` (`2 ½`)**, **4th `#9`**, **5th `#1`** (~`2:25.3` grass-occluded) | Sunlit pre-start hush (`4.359 s` `<-50 dB`, `0` `<-80 dB`); `ADV` `勝ちたい！この2人に` + cyan flare (`2714.5 s`) + `3.67 s` slow-mo overtake (`私だって！`); 4 sweeping sakuga cuts (`2747.5–2757.5 s`); side-on wire `[2757.667, 2760.000)` + `5.50 s` backlit facial slow-mo -> aerial cut `2765.5 s` | `ADV`'s ecstatic win immediately curdles into full-moon nightmare; `NTR`'s perfect run (`完璧にできた`) yields breakdown; `OKT` pulls cap with 2 hands; `TMO` gracious applause; `SC019`–`022`, `OBS0048`–`0053` | `CX-RACE05` / `GM-RACE09` / `BF1-B08` (`STRENGTHEN`) |
| `RTTT-BD-RACE10` | `[4049000, 4102333)` | **Unnamed `GⅡ`** / `京都 11R` (`KYOTO RACE COURSE`; `先日のGⅡ`) | Present | `#11 ADV`, `#8 NTR`, `#4`, `#1`, `#5` (zero external historical title imported) | Official `京都 11R` board: **1st `#11 ADV` (`クビ`)**, **2nd `#8 NTR` (`1 1/2`)**, **3rd `#4` (`1 1/4`)**, **4th `#1` (`ハナ`)**, **5th `#5`**, `タイム 2.12.3`, `芝 良` | Black-void shock close-up (`4082–4084.3 s`) -> 1st-person chase POV (`4084.5–4086.8 s`); `NTR` double cheek slap (`4113 s`); tunnel `あなた` challenge vs. cyan-blue eye flame & hard music cutoff (`4157.5 s`) | Proves `NTR`'s beach recovery survives another loss; triggers `OKT`'s `最善` tactic & `ADV`'s icy tunnel rejection; `SC031`, `OBS0064`–`0065` | `CX-RACE06` / `GM-RACE10` / `BF2-B15` (`STRENGTHEN`) |
| `RTTT-BD-RACE11` | `[4938350, 5365000)` | `菊花賞 GI 11.7 SUN [芝3,000m]` / `URA 京都レース場` (`シンザンゲート`, no post time; 18 stalls, 15 runners) | Present | `#1 NTR`, `#4 TMO`, **`#5 ラピッドビルダー`** (only named non-lead; Gate `#3` unnamed), `#14 ADV`, `#2`, `#10`, `#12`, `#15`, `#6–9`, `#11`, `#13` | Verified `8 fps` native 1080p wire order: **1st `#1 NTR`**, **2nd `#4 TMO`**, **3rd `#5 Rapid Builder`**, **4th `#2`**, **5th `#10`**, **6th `#14 ADV` (unbroken full stride)**, **7th `#12`**, **8th `#15`**; bokeh board locked `UNVERIFIED_SOURCE_BLURRED` | Deepest pre-start vacuum (`4.833 s` `<-100 dB`); `NTR` rail patience through slow pace -> Corner-4 surge; `TMO` Corner-4 box-in `[5095.167, 5096.667)` (`#5`, foreground runner, `#14`) with neon chartreuse turf glow (`HSV 67.1°`); 7 memory flashes; `ADV` crimson panic -> sole mid-race `<-100 dB` blackout -> distinct mirror-sky score + `15.5 s` fingertip tent + reused courtyard stems + `3–4` frame boot wipe; `TMO` roar (`5299.6 s`) & crimson eyes (`5345–5350.8 s`); `OKT` `頂点への道を！` (`Tier C`) + sole OP reprise (`5343.3 s`); backlit solar wire; tearful announcer (`SP3` rival #4 preserved) | Synthesizes all three arcs without erasing loss or limits (`NTR` self-authored triumph, `TMO` dignified concession, `ADV` unbroken 6th-place release); `SC034`–`036`, `OBS0070`–`0080` | `CX-RACE07` / `GM-RACE11` / `BF3-B17–20` (`REVISE`) |

### 2. Reconciled Athletic Conditioning (`T1`–`T16`) and Physical Strain (`S1`–`S5`) Taxonomies

*(Recovered from Gemini `SP4` and verified against Codex still records and blind Act I–III inspections.)*

- **Conditioning Progression (`T1`–`T16`):** `T1` `NTR` dawn cone-drift agility (`SC004`); `T2` `ADV` metronomic dawn solo laps (`SC004`); `T3` `TMO` post-injury ankle unwrapping & stopwatch speed drills (`SC008`); `T4` `NTR` post-Satsuki laptop replay study & orthodox-stride refinement (`SC014`); `T5` `TMO` shrine-steps hill-climbing endurance with `DOT` (`SC015`); `T6` `ADV` dorm weights/whey-protein conditioning (`SC010`); `T7` `ADV` solo camp physical/mental isolation (`SC016`); `T8` sunset triad track practice (`SC018`); `T9` `NTR` stiff summer-beach sprints (`力んでる`, `SC023`); `T10` `OKT` mandatory rest-order load management (`SC023`); `T11` `NTR` midnight compulsive tractor-tire hauling (`SC023`); `T12` `ADV` solo midnight surf running (`SC026`); `T13` `OKT` youth-club running clinic play-reset (`SC028`); `T14` `OKT` autumn mountain-road car-paced stamina build (`SC032`); `T15` `OKT` `最善` long-spurt strategy formulation vs. `NTR`'s self-authored `私らしい走り` choice (`SC032`/`034`); `T16` `NTR` patient inside-rail pacing executing a forthright Corner-4 surge (`SC035`).
- **Physical Strain Progression (`S1`–`S5`):** `S1` `NTR` left anterior thigh scrape (`SC005`); `S2` `TMO` `2ヶ月前` left-ankle injury recovery (`SC008`) followed by three white thigh `湿布` patches from `過酷なローテ` schedule fatigue (`SC009`); `S3` `NTR` pre-Derby appetite/pressure tension (nearly eaten plate leaving 1 carrot + 1 pea, `SC017`); `S4` `ADV` abrupt mid-walk coastal wince (`SC024`, hands at shorts hem, no leg grab) and tree-shadow outer-left-calf touch immediately above visible white left-ankle bandage (`SC027`); `S5` `ADV` medically unexplained left-leg bandage (`病院…異常はなかった`, exclusively left leg verified 3 angles, `SC030`) followed by an unbroken full-extension 6th-place Kikuka stride and upright post-race stance (`SC035`–`036`; establishes unimpaired visible running form during the finish without proving permanent disappearance of pain or medical recovery, `CLM0010`).

### 3. Historical Context Records (`CTX`)

**Allocated records: 0.** External 1999 Japanese Classic racing records remain strictly outside the authorized film boundary (`RTTT-HYP0018: DEFERRED_CONTEXT`).
