---
title: ROAD TO THE TOP Audiovisual Motif and Performance Ledger
artifact_id: UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER
artifact_type: audiovisual_motif_performance_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
version: "2.0"
status: canonical
scope: Recurring visual, musical and performed details with explicit inspection capabilities
source_boundary: "Blu-ray theatrical film UM-RTTT-2024-FILM-BD-W01 only ([0, 5948485) ms); cross-model reconciled and blind-verified canonical AV ledger"
created: 2026-11-22
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
---

# Audiovisual motif and performance ledger

This is a cumulative view over [observation IDs](UM_RTTT_SCENE_EVIDENCE_LEDGER.md), not a second copy of the primary evidence. It preserves recurrence and change in composition, lighting, imagery, animation, voice, music and silence. **Accepted AV motif chains: 8 (`AV-M1`–`AV-M8`). Accepted vocal profiles: 11. Accepted vocal sequences: 3 (`OP`, `Winning Live`, `ED`). Audited 10-bit BT.709 colorimetry anchors: 5 (+1 HSV turf audit). Deterministic lossless 24-bit FLAC silence audit: full film `[0, 5948485)` ms.** Reconciled via the [Cross-Model Reconciliation Record](../05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md).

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

## Entry schema

Use an existing observation ID as the entry key. A new recurrence receives a new observation ID and links its predecessors; it does not reuse their source intervals. Allocate no separate competing observation namespace. Copy this **unallocated template** only after admission.

```yaml
observation_id: TEMPLATE_UNALLOCATED_IN_SCENE_LEDGER
source_unit: RTTT_FILM_BD
source_id: UM-RTTT-2024-FILM-BD-W01
sequence_checkpoint_ids: []
source_interval: {start: TEMPLATE, end: TEMPLATE}
channel_tags: []
motif_group_label: TEMPLATE_WORKING_DESCRIPTOR_OR_NONE
prior_observation_ids: []
visible_or_audible_recurrence: TEMPLATE_OR_FIRST_INSTANCE
material_difference_from_prior_instance: TEMPLATE_OR_NOT_COMPARABLE
shot_frame_cue_audio_refs: []
inspection_lane_and_capability_receipt: TEMPLATE
effective_visual_sampling_rate: TEMPLATE_KNOWN_OR_UNKNOWN
timing_measurement_and_uncertainty: TEMPLATE_OR_NOT_MEASURED
text_witness_for_wording_or_lyrics: TEMPLATE_OR_UNAVAILABLE
speaker_singer_attribution_basis: TEMPLATE_OR_UNRESOLVED
observed_detail: TEMPLATE
claim_ids_for_function_or_meaning: []
alternative_formal_or_narrative_explanations: []
channel_gaps_and_required_followup: []
critical_review_and_reconciliation_ref: TEMPLATE
record_state: DRAFT
```

Suggested tags are `COMPOSITION`, `LIGHT_COLOR`, `IMAGERY`, `ANIMATION_GESTURE`, `CAMERA`, `EDITING`, `VOICE_EXERTION`, `ENVIRONMENT`, `CROWD_COMMENTARY`, `MUSIC_CUE`, `VOCAL_MUSIC`, `RELATIVE_SILENCE`, `OPENING` and `AFTERMATH`. Tags route retrieval; they do not establish a motif or interpretation. A first instance may be worth preserving without claiming recurrence. Use a plain descriptive working label and revise through the claim ledger if its significance changes.

## Channel contract

| Proposed statement | Minimum supporting route and necessary limit |
|---|---|
| Static composition, isolated expression, lighting or visible imagery | Inspected clean frame with source clock and frame ID; no inferred movement between samples |
| Repeated or changed composition | Inspected comparable frames with differences in framing/edition retained; significance is a linked interpretation |
| Shot boundary and duration | Reproducible shot index or measured interval with uncertainty; a contact sheet alone is insufficient |
| Motion, gaze path, camera movement or animation microperformance | Verified continuous AV inspection, bounded by effective visual sampling; targeted higher-rate inspection/measurement for shorter events |
| Breath, exertion, vocal texture or prosodic shape | Verified audio-content inspection or continuous AV; retain track, interval and uncertainty; ASR text alone cannot support delivery |
| Music cue against a cut, gesture or spoken line | Synchronized inspected AV; exact timing remains measurement-backed and clock-calibrated |
| Quiet, silence or sound bridge | Differentiate low measured energy, perceived quiet and literal absence; sound source/bridge claims need adequate listening or AV inspection |
| Japanese dialogue or lyrics | Primary-language text witness with cue/reference; flag transcript/OCR/ASR derivatives and translation issues |
| Speaker or singer identity | Corroborated source evidence; camera focus or voice-actor recognition alone is insufficient |
| Motive, memory, grief, intimacy or competitive philosophy | Grounded interpretation with observation support, alternatives and counterevidence; no lane directly perceives an inner state |

Extraction success is not perceptual inspection. Continuous AV capability does not guarantee frame-complete vision; report the effective visual sample rate or `UNKNOWN`. A claim about a shorter event remains bounded or requires an appropriate targeted check. A screen capture cannot certify synchronized listening.

## Comparative capture responsibilities

For a recurrence, name what is actually comparable: subject, scale, angle, palette, direction, sound layer, cue material or position in the dramatic sequence. Record confounds such as different locations, editorial ellipsis or edition changes. Distinguish repeated music from a presumed identical recording, and a heard cue from an authenticated soundtrack title. Do not infer soundtrack credit or singer identity from resemblance.

Track the temporal relation between restraint, anticipation, release and aftermath only when observed. For opening, ending and other vocal sequences, preserve film-specific placement and timing, any within-film recurrence, image/lyric alignment and the inspected checkpoint boundary before interpreting relation to character trajectories. Study the complete feature's dramatic and musical organization rather than assuming episodic openings or recaps. Brief Japanese anchors can resolve a relevant wording issue; full lyrics and subtitle dumps remain outside Git.

## Reconciliation and revision

Continuous AV is the preferred principal lane only where actual synchronized perception is verified; bundle-mediated, still-image, Japanese text, verified audio-only and deterministic findings retain their own inspection route. Authorized OpenAI audio-model observations carry model/request and source-interval provenance plus capability limitations; audio-only output does not establish synchronized visual perception. Preserve independent specialist notes before exposing the principal's interpretations. Record any cross-lane dispute in the film transaction record, with the exact source interval, the channel each observer could inspect, and the integrator's evidence-based disposition. Queue unsupported claims for the appropriate route; do not settle them by confidence or majority vote.

Append new instances chronologically. Keep observation IDs and original evidence records recoverable; update a motif grouping only through an attributable revision naming affected observations and claims. Use `DRAFT`, `ACCEPTED`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`. A later interpretation can explain an earlier instance without rewriting the earlier analyst's prospective knowledge.

## AV entries

**Common Envelope:** Witness `UM-RTTT-2024-FILM-BD-W01` (`sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f`, streams `v0/a1/s2`, continuous MKV clock `[0, 5948485)` ms), verified via `CONTINUOUS_AV` (`1.0 fps` + stereo audio), zero-shift `4–24 fps` native 1080p strips, native Stream 2 PGS overlays, 24-bit lossless FLAC DSP, and audited 10-bit BT.709->16-bit sRGB colorimetry (`canonical_acceptance: ACCEPTED_CANONICAL_RECONCILED`).

### Part I — Reconciled Visual Motif Chains and Negative Cases (`AV-M1`–`AV-M8`)

| Motif ID | Working Descriptor | Chronological Verified Occurrences (`OBS` & Continuous PTS) | Material Variation Across Film | Preserved Negative Cases & Boundaries | Linked Claims |
|---|---|---|---|---|---|
| `AV-M1` | Water-mirrors, ripples & reflective surfaces | `OBS0035` Satsuki violet->gold droplet (`1360.7–1363.5 s`); `OBS0043` camp mirror lake (`1996–2018 s`); `OBS0059` midnight surf (`3334–3383 s`); `OBS0061` twilight rose-magenta tidal sand (`3665–3815 s`); `OBS0075` Kikuka mirror-sky course -> `3–4` frame boot wipe (`5194–5288.2 s`) | Shifts from disorienting Satsuki rupture and solitary camp grief, through shared shore self-recognition (`NTR`/`OKT`), to `ADV`'s release and seamless `0.125–0.167 s` return to sunlit turf | `OBS0035` Satsuki violet droplet is **bracketed on both sides by `NTR`** (refuting exclusive `ADV` assignment); OP gilded mirror (`SC003`) never recurs diegetically | `CLM0020` |
| `AV-M2` | Stars, lunar phases & sky washes | `OBS0029` `ADV` dorm star chart; `OBS0042` twin star camp mugs; `OBS0047` blue star over night monologue (`2373 s`); `OBS0053` **100% full moon washing out stars** (`2948.5–2953.5 s`); `OBS0062` starry BBQ balcony (`3950–3969 s`); `OBS0067` `星が見えなくなってしまう`; `OBS0075` Milky Way + shooting star (`5241–5266 s`); `OBS0082` closing 3-star LED backdrop (`5679–5688 s`) | Astronomical visibility tracks `ADV`'s psychological state—full moon washes out stars during guilt crisis (`OBS0053`), Milky Way re-emerges after forgiveness (`OBS0075`), culminating in triad starlight (`OBS0082`) | Closing 3-star LED backdrop remains bounded by `MODERATE` idol-stage franchise convention rival (`CLM0024`) | `CLM0020`, `CLM0024` |
| `AV-M3` | Hands, contact, restraint & refusal | `OBS0015` corridor recoil/wrap (`481.7–490.2 s`); `OBS0016` ribbon-clutch (`503.5 s`); `OBS0038`/`064` `NTR` double cheek slaps (`1445.1`, `4113.0 s`); `OBS0046` sunset paired palms + audible bottle crinkle (**no visible crease**) (`2333.7–2345.7 s`); `OBS0051` asymmetric gloved/bare palms (`2790.8 s`); `OBS0053` heart shirt-crumple (`2928–2946 s`); `OBS0057` banner sudden left-hand clench (**no tremor**) (`3176.2 s`); `OBS0061` `OKT` shoulder hold/left-thumb tear wipe/head rest (`3768–3806.5 s`); `OBS0067`–`068` courtyard Contact #1 violent slap (`4602.9 s`) & Contact #2 `72.4 s` two-on-one passive clasp -> `NTR` release (`4710.1 s`); `OBS0075` `15.5 s` **open fingertip tent** (`5225.3–5240.8 s`); `OBS0081` `7.83 s` 3-way fist bump (`5556.2–5564.0 s`) | Tracks tactile evolution from unilateral reach, defensive recoil, and unresolved courtyard persistence-after-refusal to open non-grasping fingertip release and voluntary triad fist contact | `OBS0066` TV clenched lap hands (`V0056-V`) and `OBS0070` `OKT` lap-clasped hands (`V0062-V`) are local tension postures; `OBS0080` confirms **no onscreen turf hug** and `ADV` folded arms in triad photo | `CLM0014`, `CLM0021` |
| `AV-M4` | Footwear, laces & grounded footing (`Eyecatches #1–#4`) | `OBS0021` Eyecatch #1 (`NTR` purple heeled boots `750–753 s`); `OBS0044` Eyecatch #2 (`ADV` **untied pale-blue laces & unfastened burgundy straps** `2063.2–2066.0 s`); `OBS0060` Eyecatch #3 (`TMO` gold/emerald cuffs `3501–3504 s`); `OBS0069` `3.00 s` loafer shadow-boundary hold -> Eyecatch #4 (**all 3 pairs left-facing; `ADV` center now crisp white taut laces through gold eyelets & fastened burgundy straps** `4730.8–4733.7 s`); `OBS0072` tunnel 3-boot stride (`4891–4896 s`); `OBS0078` `ADV` `5.0 s` sunlit confetti boot hold (`5428.3–5433.3 s`); `OBS0081` backstage 3-boot huddle (`5551.5–5556.0 s`) | Materially encodes `ADV`'s shift from unfastened disarray (`SC016`) through shadow threshold (`SC033`) to grounded calm (`SC036`) and shared alignment | Four-eyecatch spacing retains `MODERATE` ceiling on possible episodic compilation origins (`RTTT-HYP0020`) | `CLM0017`, `CLM0021` |
| `AV-M5` | Cap-brim emotional shield (`OKT`) | `OBS0011` dawn left-crown tip + right knuckles shielding eye (`319.8–322.8 s`); `OBS0052` Derby **two-handed deep cap pull over eyes** (`2865.5–2868.5 s`); `OBS0061` twilight shore left-hand brim pinch with **eyes/face fully visible** (`3741.5–3752.0 s`); `OBS0076`–`077` Kikuka cap stays ON while visible tears pool at closed eyes (`5331 s`) and right fist covers mouth (`5406.5–5408 s`) | Maps `OKT`'s restrained paternal shielding across defeat, care, and cathartic victory without sentimental collapse | Cap is never dramatically thrown off; restraint stays consistent even in Kikuka tears | `CLM0005` |
| `AV-M6` | Ordinary-life & somatic props | `OBS0012` left-thigh dressing; `OBS0022` 2:10 AM clock & 4-date red-circled calendar; `OBS0028` 3 thigh `湿布`; `OBS0029` weights/protein; `OBS0042` 2 filled star camp mugs -> closed lids at sunrise; `OBS0045` 1 carrot + 1 pea plate; `OBS0047` half-full PET bottle carried into night; `OBS0058` chocolate-dipped carrot skewer; `OBS0060`/`063` left-leg bandage; `OBS0062` grilled whole carrot; `OBS0068` bag white mascot + orange carrot charm; `OBS0080` `OGU` 5 visible skewers; `OBS0081` backstage named baskets (`omamori`, `COCOA`/`PROTEIN`/`ENERGY`, red roses & mirror) | Grounds psychological stakes in concrete athletic routines, nourishment, and physical care | `OBS0045` (`OBS0012-R`) & `OBS0080` (`L-REC12`/`V-D19`) guard against over-clinicalizing appetite or reading food comedy as win prophecy | `CLM0015` |
| `AV-M7` | Chromatic washes, eye graphics & lighting | `OBS0035` Satsuki violet->gold droplet + `OBS0036` `1.33 s` golden wire bokeh; `OBS0049` Derby cyan eye flare (`2714.5 s`); `OBS0065` Kyoto tunnel cyan-blue right-eye flame (`4157.5 s`) + 3 deep tunnel holds (`3.67/4.00/4.50 s`); `OBS0073` Kikuka Corner-4 **neon yellow-green/chartreuse turf glow (`HSV 67.1°`)**; `OBS0074` crimson panic wash (`5168 s`); `OBS0076` `TMO` crimson eye trails (`5345–5350.8 s`); `OBS0077` `NTR` backlit natural sunlight + rainbow lens flare (no artificial spotlight) | Contrasts artificial/subjective flare states (`TMO` Satsuki bokeh, `ADV` cyan/crimson) against `NTR`'s organic backlit Kikuka daylight | Sunlit corridor (`OBS0016`), ordinary fluorescent Kikuka hallway (`OBS0070`), and comic steam puffs (`OBS0072`) prove visual exaggeration is selective, not literal physiology | `CLM0018`, `CLM0020` |
| `AV-M8` | Race climax temporal dilation & transitions | `OBS0035`–`036` Satsuki `3.50 s` unbroken 180° inversion + `1.33 s` wire freeze; `OBS0049`–`050` Derby `3.67 s` slow-mo overtake + 4-cut sakuga + `2.33 s` side wire + `5.50 s` facial dilation -> aerial `2765.5 s`; `OBS0064` Kyoto black-void shock + 1st-person chase; `OBS0073`/`075`/`077` Kikuka 7 memory flashes (`5110.3–5118.2 s`), **`0.125–0.167 s` (`3–4` frame) boot directional wipe** (`5288.04–5288.17 s`), `8 fps` homestretch sakuga | Escalates formal complexity across the Classic season without repeating a single climax template | Zero-shift `-copyts` strips eliminate `av_tools.py` tile-shift drift and correct Gemini's `0.75 s` wipe overestimate to `0.125–0.167 s` | `CLM0018` |

### Part II — Reconciled Silence & Acoustic-Perspective Architecture (Lossless 24-Bit FLAC Audit)

- **Global Master Finding (`DET-01`, `OBS0001`, `OBS0089`):** Across all `285,527,280` 24-bit stereo samples (`[0, 5948485)` ms), there are **`0` intervals `>= 300 ms` of literal digital zero (`max_abs_int24 == 0`)** due to `-115` to `-125 dBFS` Blu-ray mastering dither. Full-film scan counts: **`56`** intervals `<-50 dBFS` (`>= 1.0 s`), **`46`** `<-60 dBFS` (`>= 0.5 s`), **`30`** `<-80 dBFS` (`>= 0.5 s`), and **`32`** `<-100 dBFS` (`>= 0.3 s`).
- **Key Verified Deep-Quiet (`<-100 dBFS` / `<-80 dBFS`) Anchors:**
  1. Opening master leader: `[0, 11011)` (`11.011 s` `<-100 dB`, `rms -133.92 dBFS`).
  2. Prologue beat: `[20983, 26443)` (`5.460 s` `<-100 dB`).
  3. `TMO` dark bedroom: `[764768, 769437)` (`4.669 s` `<-100 dB`, `rms -124.94 dBFS`).
  4. `ADV` camp dream entry: `[1998383, 2002866)` (`4.483 s` `<-100 dB`, `6.430 s` `<-50 dB`).
  5. `ADV` post-Derby nightmare: `[2891948, 2900704)` (`8.756 s` `<-80 dB`, `9.984 s` `<-50 dB`).
  6. `ADV` foggy dream: 4 segmented `<-100 dB` drops across `[3972317, 3980380)` (`1.85/1.63/0.86/1.61 s`).
  7. Eyecatch #4 / post-courtyard: `[4732138, 4733808)` (`1.670 s` `<-100 dB`).
  8. Delayed unscored office flashback: `[4780758, 4784030)` (`3.273 s` `<-100 dB`) + 8 interior `<-100 dB` pauses.
  9. **Kikuka Sho pre-start stillness:** `[4925652, 4930484)` (**`4.833 s` `<-100 dB`**, `rms -121.10 dBFS`).
  10. **Kikuka Sho mirror-sky blackout (`OBS0074`):** `[5189846, 5195025)` (`5.179 s` `<-50 dB`, `3.686 s` `<-80 dB`, **`2.659 s` `<-100 dB`**, `rms -118.95 dBFS`, `max_i24=82`) — **uniquely the sole multi-second mastering-dither-floor dropout mid-race inside a GI competition** (revising Gemini's global uniqueness & literal-zero phrasing).
  11. Pre-ED black gap: `[5691108, 5691767)` (`0.659 s` `<-100 dB`).
  12. End-of-film tail: `[5942820, 5948485)` (`5.665 s` `<-100 dB`, `peak -110.87 dBFS`, `rms -123.83 dBFS`).
- **Three-Classic Pre-Start Escalation (`DET-03`):** Satsuki Sho (`[1215, 1236]` s: `0` intervals `<-45 dB`, rain bed, clang `-6.84 dBFS`) -> Derby (`[2495, 2518]` s: `4.359 s` `<-50 dB`, `0` `<-80 dB`, clang `-6.0 dBFS`) -> Kikuka Sho (`[4920, 4944]` s: `5.115 s` `<-50 dB`, `4.985 s` `<-80 dB`, **`4.833 s` `<-100 dB`**, clang `-6.0 dBFS`).
- **Tier C Perceptual Damping (`DET-03`, `OBS0076`):** Okita's Kikuka roar (`[5325, 5350]` s) exhibits **`0` intervals `<-38 dB`** (`rms -18.40 dBFS`, `peak -6.0 dBFS`) — perceptual hush created strictly by low-pass crowd attenuation + warm strings swell.
- **Preserved `SP3` Section 7 Rival Acoustic Explanations (`GM-CR-OBJ009`):** (1) Yayoi rack-focus crowd drop = spatial camera/mic perspective (`OBS0005`); (2) Satsuki droplet dip = dynamic transient-headroom engineering (`OBS0035`); (3) Foggy dream gentle voice = psychic self-softening (`OBS0063`); (4) Kikuka announcer voice break = Japanese horse-racing broadcast tradition homage (`OBS0077`).

### Part III — Musical Dramaturgy, 11 Character Vocal Profiles, Vocal Sequences & Verified Credits

- **Key Adjudicated Musical Findings (`CLM0022`):**
  - **Withheld OP reprise (`OBS0007`, `OBS0076`):** `「Glorious Moment!」` exits at `237.500 s`, is verified **absent from all four earlier races** (`RACE01`, `07`, `09`, `10`), and returns instrumentally at **`~5343.3 s`** through `5462.5 s`.
  - **Kikuka mirror-sky score distinctness (`OBS0075`):** `[5202.6, 5288.1]` s (piano -> strings -> acoustic guitar -> solo French horn -> heroic orchestra; **zero wordless choir**) is **musically distinct** from `[497.5]` hallway, `[2003]` choir camp dream, `[2322]` sunset, `[3357]` surf, and `[4516–4716]` courtyard (rejecting Gemini's unverified `M52` melodic-transformation claim).
  - **Reused courtyard vocal stems (`OBS0075`):** Phase-locked FLAC cross-correlation (`raw_wave_corr 0.43–0.56`; `env_corr 0.54–0.85`) confirms `NTR`'s remembered Kikuka lines (`5261–5279 s`) are **reverb-processed reused vocal stems** from `4640–4695 s`.
  - **Mid-phrase severance & unscored restraint:** Abrupt hard music cutoff at `4157.5 s` (Kyoto tunnel blue eye flame -> sub-bass boom + drone); clean cadence stop on `私には関係ない` (`2347.5–2348.0 s`); completely unscored office flashback (`4785.5–4824.5 s`), post-race comedy (`5462.5–5483.4 s`), and backstage (`5492.0–5568.0 s`), with only a `6.5 s` piano/strings coda over the captured triad photo (`5483.5–5490.0 s`).
  - **Gemini `M01`–`M58` audit boundary:** Because `6` cue numbers (`M03, 04, 08, 14, 16, 41`) were absent from committed Gemini Git artifacts and no standalone `音楽` BGM credit exists onscreen (`OBS0086`), canonical analysis relies strictly on verified timestamps, instrumentation, and blind A/B comparisons rather than unverified cue-sheet titles.
- **11 Verified Vocal Performance Profiles:**
  1. `NTR` (`中村カンナ`): 3-stage crying arc (solitary Derby wail -> cathartic shore sobs -> tearful Kikuka gratitude), over-bright forced masking snapping to hushed dread (`OBS0057`), escalating `頑張ります` x3 (`OBS0062`), plain `取りたかったな` / `走りたい`.
  2. `ADV` (`咲々木 瞳`): dry guarded restraint -> spontaneous Derby cry (`私だって！`) -> onscreen lip-synced guilty **`撮らないから`** (`OBS0056`) -> brittle hollow waking laugh (`OBS0063`) -> voice-cracking `やめてっ！！` (`OBS0067`) -> ragged `まだ…走り…たい` (`OBS0074`) -> serene sunlit `ありがとう` (`OBS0078`).
  3. `TMO` (`徳井青空`): operatic vibrato strategically dropped into sweaty dark-bedroom panting (`OBS0022`), candid cafeteria fatigue (`OBS0028`), shrine sincerity (`OBS0040`), grave lifeguard warning (`OBS0060`), tender vending-machine question (`OBS0066`), Kikuka roaring exertion (`5299.6 s`), and dignified onscreen `今回は完敗だ` (`OBS0079`).
  4. `OKT` (`土田 大`): grounded baritone restraint (`お前さん` -> singular `お前`), warm shore overlap (`応援するさ！`), full-lung Derby and Kikuka (`駆け抜けろ！ 頂点への道を！`) roars (`OBS0052`, `061`, `076`).
  5. `CRN` (`篠原 侑`): bubbly `ウマスタ` soprano dropping to hushed dread (`壊れちゃう…`, `OBS0059`).
  6. `DOT` (`和多田美咲`): stammering panic (`おケガが治ったばかりなのに`, `ラムネ王`) shifting to stammer-free earnest whisper (`私も… いつかは…`, `OBS0040`).
  7. `RIC` (`石見舞菜香`): shy breathy timbre carrying acute emotional radar (`プレッシャー… だよね`, `OBS0045`, `058`).
  8. `URA` (`首藤志奈`): sunny literal energy (`うえっ！？ ふがいあったよ！`, `OBS0058`).
  9. `OGU` (`高柳知葉`): cheek-stuffed comedy shifting to clear calm senior alto (`毎日杯`, `OBS0027`, `080`).
  10. `SIS_REP` (**UNCREDITED**): bright youthful soprano with centered hall reverb shifting across 4 affective registers (joyful camp -> accusatory cavern nightmare -> warm interrupted surf -> breezy casual fog -> comforting Kikuka release; zero camp-to-nightmare audio reuse).
  11. Broadcast Announcer (`実況 本泉莉奈`) & Commentator (`解説 山本昌広`): situated non-omniscient public commentary breaking into tear-strained jubilant shouting (`うれしい！ うれしい！ トップロード やったぞ！`, `OBS0077`) answered by calm baritone praise.
- **3 Verified Vocal Sequences & Verbatim Credits (`OBS0007`–`0008`, `OBS0082`–`0086`):**
  1. **OP `「Glorious Moment!」`** (`[148300, 237529)` ms; `作詞 松井洋平`, `作曲・編曲 三好啓太`, trio singers): unison hook -> V1 solos (`NTR`/`ADV`/`TMO`) -> unison -> pre-chorus English calls (`Dream`/`Pride`/`Yell`) + solos (`NTR`/`TMO`/`ADV`) -> full 3-voice chorus.
  2. **Winning Live `「イチバン星が駆ける空」`** (`[5573300, 5688000)` ms; `作詞 真崎エリカ`, `作曲・編曲 本多友紀 (Arte Refact)`, trio singers): studio-polished arena mix; solos `NTR` (`5599.7–5612.8 s`), `TMO` (`5612.9–5626.0 s`), `ADV` (`5626.9–5640.4 s`) with 2-voice backing calls -> full 3-voice chorus (`5640.5–5667.9 s`); inline hyphenated PGS readings matching audio (`夢 -きたい-` -> `きたい` vs. `いつかの夢が` -> `ゆめ`; `歌劇 -うた-` -> `うた`; `導 -しるべ-` -> `しるべ`); `胸あるから` omits `に` in **both** PGS & audio; `諦めないハート` verified; `NTR` center ~75–80% of group shots with balanced solo verses (`13–14`/`13`/`11–12 s`); 2D close-ups interleaved with 3DCG wide cuts; 3-star LED exit `5688.000 s`.
  3. **ED `「うまぴょい伝説」`** (`[5691800, 5937500)` ms; `作詞・作曲・編曲 本田晃弘`, **8 credited singers**: `NTR, ADV, TMO, DOT, CRN, URA, RIC, OGU`): multi-voice unison ensemble opening call `位置について / よーいどん` (`5691.8–5696.2 s`) -> gate clang -> 8-singer call-and-response & choruses; zero calendar dates in PGS; credits confirm `音響監督 金崎貴臣`, `音響効果 小山恭正`, `音楽プロデューサー 内田哲也`, **no standalone `音楽` BGM credit**, **no separate twin-sister VA credit**.

### Part IV — Audited 10-Bit BT.709 -> 16-Bit sRGB Colorimetry Records (`C01`–`C05` + Corner-4 HSV)

| Check ID | Exact Source PTS (`s`) | Scene / Subject | Mean 8-bit sRGB | Saturated Pixel Frac | Top Dominant Hue Bins (HSV) | Verified Colorimetric Verdict |
|---|---|---|---|---|---|---|
| `C01` | `1362.027` | `SC012` Satsuki droplet column | `[26.24, 17.62, 35.24]` | `0.2908` | `270–300°`, `240–270°` | Deep violet/magenta water & beam (shifting to golden-amber at `1363.0 s`) |
| `C02` | `2715.004` | `SC020` Derby `ADV` eye flare | `[26.87, 73.96, 99.33]` | `0.8450` | `180–210°`, `210–240°` | Electric cyan-blue twin-eye flare & comet trails |
| `C03` | `3670.000` | `SC028` Twilight shore reflection | `[174.52, 116.30, 146.78]` | `0.8715` | `300–330°`, `330–360°` | Luminous rose-magenta / violet-pink tidal mirror sky |
| `C04` | `4731.018` | `SC033` Eyecatch #4 3-boot lineup | `[117.06, 93.42, 78.83]` | `0.4938` | `0–30°`, `30–60°` | `TMO` gold/emerald left; `ADV` center black/white/cobalt with **gold eyelets, crisp taut white laces, fastened burgundy straps**; `NTR` purple/white/gold right |
| `C05` | `5168.038` | `SC035` Kikuka `ADV` panic close-up | `[76.60, 17.24, 15.54]` | `0.9101` | `330–360°`, `0–30°` | Saturated blood-crimson claustrophobic lighting wash |
| `C06-HSV` | `5095.333` | `SC035` Kikuka Corner-4 `TMO` turf streaks | `median (220, 238, 86)` | — | `67.1°` (`S 63.9%`, `V 93.3%`) | **Neon yellow-green / chartreuse-lime** turf energy streaks (validating `CX V0069-V`; no crimson eye flame at Corner 4) |
