---
title: "Birdie Wing — BW-E01 Checkpoint"
artifact_id: BW_E01_CHECKPOINT
artifact_type: episode_checkpoint
series: birdie-wing
episode: BW-E01
season_alias: S01E01
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Verification, multi-agent reconciliation, forecast adjudication and exit state for BW-E01"
source_boundary: "BW-E01 (S01E01) admitted"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E01 Checkpoint

## 1. Witness, Derivative, and Clock Receipt

- **Canonical episode / alias:** `BW-E01` / `S01E01` (`『レインボー・バレット』`)
- **Admitted primary witness (`BW-E01-W01`):** IrizaRaws Blu-ray-derived stream-copied softsubbed MKV (`1431.055 s`, `1,363,587,682` bytes; H.264 `1920x1080` `23.976 fps`, video packet `SHA256=75ef21c451ec61ca4198adf9f3028618cfcf3476f26d5bfc32edeb63db1c3a06`; Japanese `Main FLAC 2.0` stereo `48000 Hz`, audio packet `SHA256=1af58d9e87e1fdd07ca4b453284b47b28b359b0a8332c8bc076d19a99efe62a5`; commentary excluded).
- **Admitted bundle derivative (`BW-E01-B01`):** `605` kept clean `1920x1080` JPG frames (`825` pre-dedupe, `shot_change_count: 0`), `31` contact sheets (`contact_sheet_001`–`031`), `322`-cue Japanese `dialogue_index` (`C0001`–`C0322`, Jimaku SRT entry `6978`, `0.0 s` clock offset verified across 5 distributed Whisper check windows), heuristic 10-segment `scene_index`, and stream-copied complete Japanese stereo FLAC.
- **Shared source clock & exclusions:** Locked MKV main timeline `00:00:00.000`–`00:23:51.055`. Narrative footage ends at `~00:22:13.5`; ED credits over `Venus Line` (`00:22:13.5`–`00:23:36`) and copyright slate (`00:23:37`–`00:23:39`) are paratext-quarantined; next-episode preview `次回予告` (`00:23:40`–`00:23:51.055`) is strictly excluded.
- **Witness text-layer defects recorded:** Jimaku SRT contains systematic `ヴ` → `ェ` OCR corruption (`イヴ` → `イェ` 10/10; `ケヴィン` → `ケェィン` 4/4), dropped kanji (`C0114` `装し` vs. audio `装填し`), erroneous `《》` inner-thought brackets on aloud technique shouts (`C0117, C0243`), space-after-comma artifacts (`C0072, C0073, C0142, C0169`), and minor interjection mismatches (`C0186, C0207`). All decisive wording and attributions were cross-verified directly against Japanese stereo audio and rendered on-screen credits/graphics.

## 2. Inspection Coverage, Capabilities, and Sampling Limits

- **Standing lane & escalation tier:** `BUNDLE_MEDIATED` standing pass upgraded to `VIDEO_TARGETED_ESCALATION` with verified direct multimodal frame inspection, lossless Japanese stereo WAV listening, GPU-decoded (`-hwaccel cuda`, `h264_nvenc`; zero CUDA failures, zero CPU fallback) MP4 playback, and high-rate 4–12 fps frame bursts.
- **Observed effective sampling limit (critical lesson recorded):** Direct multimodal MP4 inspection provides continuous synchronized Japanese audio paired with ~`1.0 fps` sampled visual frames. While sufficient for speech, music, speaker attribution, and macro shot progression, ~`1.0 fps` MP4 proved **insufficient for sub-second ball trajectory physics**, initially causing both Principal and Specialist to misread Eve's night-match boxcar-gap clearance as a train ricochet (`CH-01`). Escalation to 4 fps (`00:08:08`–`00:08:30`) and 12 fps (`00:08:10`–`00:08:17.5`) GPU-decoded frame bursts plus lossless stereo WAV (`00:08:08`–`00:08:37`) conclusively resolved the motion and audio evidence.
- **Runtime capability record:** Principal analyst & integrator ran on `Gemini 4 Neon with Extra High reasoning` (observed Antigravity session setting `Gemini 4 Neon (XHigh)`). Independent Specialist and Independent Critical Reviewer ran in fresh isolated subagent contexts with `Model: inherit` (per-subagent reasoning effort not separately exposed by the runtime).

## 3. Multi-Agent Participation and Reconciliation Ledger (Topology §4.1)

| Role | Prior Exposure & Boundary | Actually Inspected Channels & Locators | Material Contributions |
| --- | --- | --- | --- |
| **Principal & Integrator** | Zero exposure to historical E01 review or `BW-E02`–`BW-E25`; pre-exposure freeze recorded in [BW_E01_ENTERING_FREEZE.md](BW_E01_ENTERING_FREEZE.md) | 322/322 SRT cues, 31/31 contact sheets, 27+ full-res frames (`BW-E01-B01`), 6 GPU MP4/WAV clips (`00:00:00`–`00:00:12`, `00:07:45`–`00:08:38`, `00:10:08`–`00:10:38`, `00:11:18`–`00:12:44`, `00:15:52`–`00:17:02`, `00:20:38`–`00:22:15`), plus direct re-verification of all Stage 2 12 fps / 4 fps frames & WAVs on `CH-01`–`CH-13` | Reconstructed full narrative, self-report vs. behavioral counterexamples for Eve & Aoi, verified `C0311` (Amane) & `C0313` (Lily), police baton-under-chin action, Eve ↔ Aoi exit asymmetry, and canonical reconciliation into reading & ledgers. |
| **Independent Specialist** (`Golf Mechanics, Competitive Access & Japanese AV`) | Fresh context; zero exposure to historical E01 review, `BW-E02`–`BW-E25`, or Principal draft prior to completing report | 322/322 cues, 31/31 contact sheets, 29 full-res frames, 5 GPU MP4 clips (`589.0 s`, 100% of active golf sequences), 7 lossless WAV clips (`718.9 s`, ~97% of spoken dialogue) | Verified `Euru` (`ユール`) currency, opening `5`-iron rejection, Rule 13.2a pin-in putt legality, `C0114` `装填し` audio correction, `あたし` vs. `わたし` audio shift, 6/6 `にじいろのだんがん` vs. `レインボー・バレット` split, `Arios` ball/bag recurrence, Gunpla/ordinary-life counterexamples, and rival explanations. |
| **Independent Critical Reviewer** (`Two-Stage Blind-First Review`) | Fresh context; `blind_order_achieved: true` (Stage 1 blind log frozen before seeing Principal or Specialist outputs); zero exposure to historical E01 review or `BW-E02`–`BW-E25` | Stage 1: 322/322 cues, 31/31 contact sheets, 10 full-res frames, 14 GPU MP4 clips (near-complete episode narrative), 1 WAV, 3 frame bursts (incl. 4 fps night impacts). Stage 2: 7 additional full-res frames, 8 GPU frame bursts (incl. 12 fps train passage `00:08:10`–`00:08:17.5`), 10 lossless stereo WAV clips, full lexical audit | Raised 13 forensically grounded challenges (`CH-01`–`CH-13`), catching the blocking false train-ricochet claim, `Euro` → `Euru`, `C0049`–`C0051` & `C0311` misattributions, inverted Aoi climax musical arc, unverified `Seira` reading, fabricated `000013`/`000045`/`000053` citations, `"undocumented"`/`"orphans"` overclaims, post-extortion daylight 3-beat arc, missed `C0117`/`C0243` `《》` defect, and Aoi `Blue Bullet` knowledge leak. |

### 3.1 Challenge and Specialist-Claim Adjudication Table

| Item ID | Source Role / Target | Material Finding or Challenge | Disposition | Principal Reconciliation Rationale & Anchor |
| --- | --- | --- | --- | --- |
| `CH-01` | Reviewer → Both (`BLOCKING`) | Night-match `Blue Bullet` threads cleanly between boxcars with zero contact (`00:08:11`–`00:08:16`); only 1 ricochet (bunker rake `~00:08:25`). | `ADOPTED` | Principal directly verified 4 fps (`rev_pB_impacts_028–033, 067, 070`) + 12 fps + WAV (`BW-E01-EV-007`). Removed train-ricochet claim and retracted ~1 fps adequacy claim. |
| `CH-02` | Reviewer → Principal (`BLOCKING`) | Currency is `Euru` (`ユール`, `Bank of Nafrece` `100 Euru` / `10 Euru`), never `Euro`. | `ADOPTED` | Directly verified on `F:000355`, `F:000380` (`BW-E01-EV-009`, `EV-010`). Specialist's `Euru` preserved. |
| `CH-03` | Reviewer → Both (`BLOCKING`/`MATERIAL`) | `C0049`–`C0051` midnight call is answered by Klein Clara (attempting refusal), before Eve physically takes receiver (`00:03:30`); NOT Lily. | `ADOPTED` | Directly verified in lossless WAV (`00:03:20`–`00:03:54`, `BW-E01-EV-004`). Specialist attribution to Lily `REJECTED`; Principal compressed beat expanded. |
| `CH-04` | Reviewer → Specialist (`BLOCKING`) | `C0311` (`負けず嫌い…`) is spoken by **Amane** about Aoi, NOT Aoi about Eve (`C0310` Aoi; `C0312`–`C0313` Lily). | `ADOPTED` | Directly verified in lossless WAV (`00:20:45`–`00:22:12`, `BW-E01-EV-017`). Specialist attribution `REJECTED`; Principal attribution preserved. |
| `CH-05` | Reviewer → Principal (`MATERIAL`) | Aoi's drive musical arc: pre-swing hush → warm strings → **loud triumphant jazzy brass/sax/handclap peak** through overtake & Eve's shock → abrupt drop to tense strings at `C0312`–`C0313`. | `ADOPTED` | Directly verified in lossless WAV (`BW-E01-EV-017`). Principal's inverted "silent tension on overtake" wording corrected. |
| `CH-06` | Reviewer → Both (`MATERIAL`) | Separate spoken vs. credits-only names; **`天鷲世良`** (`F:000804`) has zero furigana/audio attestation in E01 — do NOT assert `Seira`. | `ADOPTED` | Directly verified on `F:000804` (`BW-E01-EV-018`). Spoken-vs.-credits registry added; given-name reading of `天鷲世良` kept `OPEN`. |
| `CH-07` | Reviewer → Specialist (`MATERIAL`) | Reject Specialist's fabricated text on `F:000013` (`-10/-8/-7`, `EMILIA`), `F:000045` (`Arios` TV overlay), & `F:000053` (`Arios` on phone card); preserve verified `Arios` bag-to-ball motif. | `ADOPTED` | Directly verified on `F:000012, 000013, 000045, 000053, 000430` (`BW-E01-EV-001`, `EV-002`, `EV-011`). Bad citations `REJECTED`; physical bag-to-ball `Arios` motif preserved. |
| `CH-08` | Reviewer → Both (`MATERIAL`) | Replace `"undocumented"` (Principal) with illegal squatting / unlicensed bar (`C0156`); replace `"orphans"` (Specialist) with three dependent children (`C0159`–`C0160`). | `ADOPTED` | Lexical audit (`0` occurrences) + `C0156`–`C0160` audio verified (`BW-E01-EV-010`). Legal-ID status and parentage recorded `OPEN`. |
| `CH-09` | Reviewer → Both (`MATERIAL`) | Post-extortion sequence (`00:11:11`–`00:12:52`) has 3 distinct beats starting with hard cut to bright daylight (`00:11:11`) soup-can pitching, then `HONEY DAYS` sepia montage + Klein VO, then tree-smashing outburst. | `ADOPTED` | Verified via `F:000430` and Reviewer daylight frames (`BW-E01-EV-011`). Both candidates' nighttime/conflated summaries corrected. |
| `CH-10` | Reviewer → Both (`MATERIAL`) | Jimaku SRT erroneously wraps shouted `C0117` & `C0243` (`Blue Bullet`) in silent-thought `《》` brackets. | `ADOPTED` | Verified in audio (`BW-E01-EV-006`, `EV-015`). Added to canonical Jimaku SRT defect log and Source Register. |
| `CH-11` | Reviewer → Principal (`MATERIAL`) | Integrate verified Specialist & Reviewer findings: `5`-iron rejection (`F:000019`), prosthetic mask+contacts, Chris age `25`/`242.14Y`, `あたし`/`わたし` & `にじいろのだんがん`/`レインボー・バレット` splits, unlabeled cue splits (`C0064, C0084, C0200`–`0201, C0226`), Rule 13.2a, `10 Euru` bills, officer/Robert cash elisions, `The White Hart` tequila beat, Amane's curt hang-up, white-marker final tee box, ED paratext quarantine & exact `00:23:37`–`00:23:39` copyright slate. | `ADOPTED` | Directly verified on `F:000019`, `rev2_open_lb_club_049`, `rev_pA_phone_004`, WAVs (`BW-E01-EV-001`–`EV-018`). All items integrated cleanly. |
| `CH-12` | Reviewer → Specialist (`MINOR`) | Correct Specialist physical descriptions: single silver underarm crutch (`F:000070`), `7`-iron rubber grip end unmask (`00:08:57`–`00:08:59`), single officer baton jab under chin (`00:10:18`–`00:10:21`), ED cut `~00:22:13.5`. | `ADOPTED` | Directly verified on `rev2_rake_unmask_149` and `F:000070` (`BW-E01-EV-003`, `EV-008`, `EV-010`, `EV-018`). Specialist slips `REJECTED`. |
| `CH-13` | Reviewer → Both (`MINOR`/`MATERIAL`) | Remove Aoi knowing `Blue Bullet` leak; distinguish `レインボー・バレット` vs. `C0322` aloud `虹色の弾丸`; preserve rival explanations for rake shot and Aoi's drive; hedge `あたし`/`わたし` (1-vs.-3 sample) and thematic OP gloss. | `ADOPTED` | Directly verified timeline (`C0243` 2+ min before Aoi arrives; `C0307` silent thought; `BW-E01-EV-016`, `EV-017`). All qualifiers applied. |
| `SP-PRES` | Specialist → Principal | `5`-iron rejection, `Euru`, Rule 13.2a, `C0114` `装填し`, `にじいろのだんがん` vs. `レインボー・バレット` (6/6), `あたし`/`わたし` shift (hedged), `Arios` bag-to-ball motif (without bad citations), ordinary-life counterexamples & 3-club rival explanations. | `ADOPTED` / `QUALIFIED` | All surviving Specialist discoveries verified directly and integrated with Reviewer hedges (`CH-07`, `CH-11`, `CH-13`). |

## 4. Audiovisual Escalation Dispositions

| Escalation Target | Interval (`BW-E01-W01`) | Channels Inspected | Disposition |
| --- | --- | --- | --- |
| Opening leaderboard pan & `5`-iron rejection | `00:00:14`–`00:00:32` | 4 fps burst + `F:000012, 000013, 000019` + MP4 | `CLOSED` (`BW-E01-EV-001`) |
| Midnight call speaker & Eve `あたし` | `00:03:20`–`00:03:54` | Lossless WAV + MP4 | `CLOSED` (`BW-E01-EV-004`) |
| Night-match `Blue Bullet` train clearance, rake ricochet & `7`-iron grip unmask | `00:08:08`–`00:09:02` | 12 fps burst + 4 fps bursts + lossless WAV | `CLOSED` (`BW-E01-EV-007`, `EV-008`) |
| Police baton shakedown, tequila beat & daylight cut | `00:10:08`–`00:11:22` | MP4 + 1 fps burst + lossless WAV | `CLOSED` (`BW-E01-EV-010`, `EV-011`) |
| Resort Hole 1–2 shots, `C0226` speaker & Hélène breakdown | `00:15:24`–`00:19:03` | MP4 + lossless WAV + `F:000538, 000590` | `CLOSED` (`BW-E01-EV-014`, `EV-015`) |
| Aoi `48`-inch drive overtake, brass musical arc, `C0310`–`C0313` speakers & closing cut | `00:20:35`–`00:22:17` | MP4 + 2 fps bursts + lossless WAV + `F:000765, 000799` | `CLOSED` (`BW-E01-EV-017`, `EV-018`) |

No unresolved `BLOCKING` audiovisual obligation remains at `BW-E01`.

## 5. Prospective Forecast Adjudication (Frozen in `BW_E01_ENTERING_FREEZE.md`)

| Forecast ID | Entering Confidence | Adjudication | Basis (`BW-E01` Evidence Only) |
| --- | --- | --- | --- |
| `BW-E01-FC-01` | Medium | `CONFIRMED` | Both Eve and Aoi appear in starkly contrasted golf worlds—unlicensed squatter-bar / industrial gambling / illicit tour ghost-playing (`BW-E01-EV-001`, `EV-004`, `EV-005`, `EV-010`) vs. Amawashi/Athena Golf corporate transnational U15 junior circuit (`BW-E01-EV-002`, `EV-009`, `EV-012`). |
| `BW-E01-FC-02` | High | `CONFIRMED` | Four distinct depicted golf turns establish Eve's high-power, minimal-kit, rule-defying risk profile (`7`-iron pro charge, rail-yard `Blue Bullet` + rake deflection, tree-shearing/hooded `7`-iron/pin-in birdie) and Aoi's serene `48`-inch driver distance (`BW-E01-EV-001`, `EV-007`, `EV-014`, `EV-017`). |
| `BW-E01-FC-03` | Medium | `CONFIRMED` | Parallel tracks converge directly on the U15 resort Hole 2 tee (`00:19:49`–`00:22:13.5`, `BW-E01-EV-016`, `EV-017`), creating immediate competitive and knowledge asymmetry without any prior personal acquaintance. |
| `BW-E01-FC-04` | Medium | `CONFIRMED` | Gatekeepers and handlers visibly mediate access, funds, and obligations on every front: Lily (wires/brokerage/Gunpla collateral), Klein (household obligation/call pushback), Kevin (underground backing), Robert (resort course access/proxy substitution), and Amane & `天鷲世良` (corporate travel/scouting/expectation) (`BW-E01-EV-003`–`EV-005`, `EV-010`, `EV-012`, `EV-013`). |

## 6. Bounded Name-and-Reference Audit (§15.6)

- **Named-subject discipline verified:** All subjects named in [BW_E01_DEEP_READING.md](BW_E01_DEEP_READING.md) and the updated ledgers use canonical `BW-E01` identities with explicit separation of spoken dialogue names vs. ED-credits-only names (`新庄`, `リップマン`, `クライン・クラーラ`, `シャーロット`/`エミリィ`/`ジェシカ`, `レオ・ミラフォーデン`, `天鷲世良`).
- **Disclosure-boundary separation verified:** `"CC"` is maintained distinct from Chris Christina prior to the `00:08:57`–`00:08:59` unmasking; the opening pro golfer is tracked through the `00:01:33`–`00:02:02` prosthetic-mask reveal; `天鷲世良` carries no unattested `Seira`/`Sera` romanization; `"undocumented"` and `"orphans"` are absent; currency is uniformly `Euru` (`ユール`).
- **Paratext & preview quarantine verified:** Zero `次回予告` content (`00:23:40`–`00:23:51.055`) and zero non-E01 OP/series character shots from the `Venus Line` ED montage entered narrative claims or ledgers.

## 7. Accepted Exit State

- **Committed frontier upon transaction acceptance:** `BW-E01` (`S01E01`) admitted; next permitted and candidate operation advances to `BW-E02` (`S01E02`).
- **Synchronized ledgers updated in this transaction:** [Competitive State Ledger](../../BW_COMPETITIVE_STATE_LEDGER.md), [Character and Relationship Ledger](../../BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md), [Evidence and Claim Ledger](../../BW_EVIDENCE_AND_CLAIM_LEDGER.md), [Source Register](../../BW_SOURCE_REGISTER.md), and [Current State and Corpus Map](../../CURRENT_STATE_AND_CORPUS_MAP.md).
- **Top unresolved questions entering `BW-E02`:** Format and outcome of the agreed zero-Euru Eve–Aoi duel; identity/whereabouts of Leo Millafoden and provenance of the `[lion crest] Arios` motif; unseen colors of `虹色の弾丸`; Aoi's non-recognition of Eve as the airplane-broadcast golfer; Eve's legal status, the children's parentage, and the spoken given-name reading of `天鷲世良`.
