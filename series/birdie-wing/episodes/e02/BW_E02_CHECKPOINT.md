---
title: "Birdie Wing — BW-E02 Checkpoint"
artifact_id: BW_E02_CHECKPOINT
artifact_type: episode_checkpoint
series: birdie-wing
episode: BW-E02
season_alias: S01E02
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Verification, multi-agent reconciliation, forecast adjudication and exit state for BW-E02"
source_boundary: "BW-E01–BW-E02 (S01E01–S01E02) admitted"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E02 Checkpoint

## 1. Witness, Derivative, and Clock Receipt

- **Canonical episode / alias:** `BW-E02` / `S01E02` (`『無邪気な暴君』`, delayed title card `00:05:09`–`00:05:11.5`)
- **Admitted primary witness (`BW-E02-W01`):** IrizaRaws Blu-ray-derived stream-copied softsubbed MKV (`Birdie Wing - S01E02.mkv`, `1421.090 s`, `1,409,919,259` bytes; H.264 **High 10 / 10-bit** `yuv420p10le`, `1920x1080`, `23.976 fps`, video packet `SHA256=425d83908f3bd829ea6dfda62b1aaf3e1a5427899233fa4ba14b704dcf088489`; Japanese `Main FLAC 2.0` stereo `48000 Hz`, audio packet `SHA256=0b0385cc85f27ab2e3c016e1f57e09a75b7dfd8730b1e6dd564ed5d20f845987`; commentary excluded).
- **Admitted bundle derivative (`BW-E02-B01`):** `587` kept clean `1920x1080` JPG frames (`818` pre-dedupe, `231` removed, `shot_change_count: 0`), `30` contact sheets (`contact_sheet_001`–`030`), `341`-cue Japanese `dialogue_index` (`C0001`–`C0341`, Jimaku SRT entry `6978`, piecewise aligned `0.0 s` `< 165.632 s` and `-10.0 s` `>= 165.632 s`, verified across 7 Whisper windows), heuristic 2-segment `scene_index`, and stream-copied complete Japanese stereo FLAC.
- **Shared source clock & exclusions:** Locked MKV main timeline `00:00:00.000`–`00:23:41.090`. Cold open `00:00:00`–`~00:01:02`; quarantined OP (`Venus Line`) `~00:01:02`–`~00:02:32`; Part A/B narrative `00:02:35`–`~00:20:53`; quarantined ED (`ヨダカ`, 8 credited roles across 2 cards, copyright slate `~00:22:18`–`00:22:22`) `~00:20:53`–`~00:22:22`; post-ED canonical coda `~00:22:22`–`~00:23:40`; pure black `~00:23:40`–`00:23:41.090`. **Verified directly: zero `次回予告` preview exists in `BW-E02-W01`.**
- **Witness text-layer defects recorded:** Zero `BW-E01` `ヴ`→`ェ` OCR corruptions (`イヴ` 7/7 clean). Confirmed defects: erroneous `＜＞` silent-thought brackets on aloud shouts (`C0110, C0173, C0224`); omitted audible utterances including Eve's verbal promise consent **`うん`** (`00:19:57`, `00:23:15`), Lily's Hole 2 shout (`00:03:49`), and Aoi's `えへっ` (`00:13:35`); `21` unmarked or partially marked multi-speaker single cues (`C0311, C0233, C0234` [missing `＜＞` on Aoi's thought], `C0216, C0169, C0315` + 15 minor cues); SRT/credits-only speaker tag `（アンリ）` (`7×`, never spoken aloud); verbatim audio phrasing `2位との差は7アンダー` (`セブンアンダー`, `C0329`).

## 2. Inspection Coverage, Capabilities, and Hardware Disclosure

- **Standing lane & escalation tier:** `BUNDLE_MEDIATED` standing pass upgraded to `VIDEO_TARGETED_ESCALATION` with direct multimodal frame inspection, lossless Japanese stereo WAV listening, MP4 playback, and high-rate 4–12 fps frame bursts across all sub-second physical interactions (`Blue Bullet` tree-branch shear, `Green Bullet` flagstick impact/climb/non-holed drop, and Anri's rigged putting mat 4-rail bank & pin snap).
- **Hardware decode disclosure (`RULE[user_global]` compliance, `CH-07`):** Live `ffprobe` and `ffmpeg -v warning -hwaccel cuda` directly confirmed `Birdie Wing - S01E02.mkv` is encoded as **H.264 High 10 (`yuv420p10le`, 10-bit)**. RTX 3080 Ti NVDEC supports HEVC 10-bit, AV1, and H.264 8-bit, **not** H.264 10-bit (`Hi10P`); consequently, `-hwaccel cuda` emits `[h264] Hardware is lacking required capabilities / Failed setup for format cuda` and falls back to CPU decode for frame/clip extraction while `h264_nvenc` still encodes MP4 previews on GPU. The helper script `bw_inspect.py` masked this warning via `-v error` and hardcoded `"decode": "cuda_nvdec"` on `RC=0`—explicitly disclosed here and queued for script instrumentation correction before `BW-E03`.
- **Runtime capability & subagent recovery note:** Principal analyst & integrator ran on `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). Initial `BW-E02` Specialist context (`a786f2b0-30f2-4d95-89f0-efc943ff0fee`) encountered a context-summarization token-budget overflow after loading multiple long MP4s; a fresh isolated retry Specialist (`be50ad84-8b89-4382-b158-3d175dce37fb`, `Model: inherit`) executed cleanly with a lean high-fps-grid + WAV/MP3 media budget and zero exposure to Principal or Reviewer drafts. Independent Critical Reviewer (`89b45243-dc8f-4802-8852-3d5d7cf53227`, `Model: inherit`) completed full two-stage blind-first review (`blind_order_achieved: true`).

## 3. Multi-Agent Participation and Reconciliation Ledger (Topology §4.1)

| Role | Prior Exposure & Boundary | Actually Inspected Channels & Locators | Material Contributions |
| --- | --- | --- | --- |
| **Principal & Integrator** | Committed `BW-E01` frontier only; pre-exposure freeze in [BW_E02_ENTERING_FREEZE.md](BW_E02_ENTERING_FREEZE.md); zero exposure to `BW-E03`–`BW-E25`, historical E01 review, or Reviewer Stage 1 blind log prior to candidate freeze | `341/341` cues, targeted contact sheets (`CS001, 003, 008, 012, 016, 020, 024, 026`–`030`), 35+ full-res bundle frames, 10 narrative MP4 clips, targeted bursts (`prin_b_blue_trees, prin_b_green_bullet, prin_b_anri_putt`), lossless WAVs (`w04_rose_seira_hodaka.wav`, `prin_aud_promise_un.wav`), plus direct eyes-on/ears-on verification of all Stage 2 `CH-01`–`CH-08` frames & audio | Reconstructed full narrative, verified Hole 14 geometry & Aoi's right-handed left-to-right slice, Day 1 `-7` scorecard arithmetic, `ARBA` bios, `セイラ・アマワシ` & `うん` audio, Rachel/Victoria Group 6 match, and canonical reconciliation across reading & ledgers. |
| **Independent Specialist** (`Golf, Access & AV`, Retry Context) | Fresh context; committed `BW-E01` frontier + `BW-E02-W01`/`B01` only; zero exposure to `BW-E03`–`BW-E25`, Principal draft, or Reviewer files | `341/341` cues, 6 targeted contact sheets, 26 full-res `1920x1080` frames, 4 lossless stereo WAVs (`w01`–`w04`), 13 stereo MP3 slices (`100%` spoken narrative), 14 high-fps burst grids (`b01`–`b14`, incl. 6 fps `Green Bullet` pin hit `b06 #044`, 4 fps landing `b09`, 8 fps Anri counter `b12`, `352 yd` `b14 #012`, `Ἀθηνᾶ` shaft `b13`) | Uncovered `352 yd` (`138 yd` left), Hélène's `[lion crest] Arios` bag (`F:000110`) & Anri's `[lion crest] Arios` rigged ball (`F:000585`), Rachel Anderson & Victoria Mendes Group 6 match (`F:000794`), exact Par-5 & Day 1 `-7` scorecard math, `ARBA` verbatim bios, `セイラ・アマワシ` reading, `C0110/C0173/C0224` aloud-shout `＜＞` defects, `C0311` split, and H.264 High 10 NVDEC fallback. |
| **Independent Critical Reviewer** (`Two-Stage Blind-First Review`) | Fresh context; `blind_order_achieved: true` (Stage 1 log `reviewer_blind_obs.md` frozen before viewing candidates); zero exposure to `BW-E03`–`BW-E25` or historical E01 review | Stage 1: `341/341` cues, `30/30` contact sheets, 24 full-res frames, 11 GPU MP4 + lossless WAV pairs (`100%` narrative), 7 bursts (10–12 fps). Stage 2: 5 targeted bursts (`rev_aoi_smile_drop`, `rev_amane_c0189`, `rev_anri_pay_check`, `rev_red_club_check`, `rev_ed_cast_check`), 12 fps `rev_anri_putt_burst`, live `ffprobe`/`ffmpeg -v warning -hwaccel cuda` | Issued `0 BLOCKING`, `6 MATERIAL` (`CH-01`–`CH-06`), `2 MINOR` (`CH-07`–`CH-08`), catching 12 fps 4-rail `L→R→L→R` Anri bank, Aoi's Hole 14 smile-drop (`00:10:47.5`–`00:10:49.0`) & Final Day flatness, Eve's unsubtitled verbal consent `うん` (`00:19:57`/`00:23:15`), 20 additional multi-speaker cues, concession-posture & `JACKBUNNY` tote-bag drops, C-Part exit knowledge bounds, partial `BW-CL-0010` scope, and `bw_inspect.py` decode logging bug. |

### 3.1 Challenge and Specialist-Claim Adjudication Table

| Item ID | Source Role / Target | Material Finding or Challenge | Disposition | Principal Reconciliation Rationale & Anchor |
| --- | --- | --- | --- | --- |
| `CH-01` | Reviewer → Specialist & Principal (`MATERIAL`) | Anri mat counter-putt is a 12 fps-verified **4-rail zigzag (`L→R→L→R`, Bank #1 Left `17:20.00`)**, not Specialist's 3-rail `R→L→R` (`b12` 8 fps skipped Bank #1). | `ADOPTED` | Principal verified `rev_anri_putt_burst_019` (`17:20.00`) + `prin_b_anri_putt_035` + `b12 #014–#028` (`BW-E02-EV-009`). Specialist 3-rail count `REJECTED`; Principal `L→R→L→R` anchored cleanly to 12 fps burst. |
| `CH-02` | Reviewer → Principal (`MATERIAL`) | Fix two §1 synopsis errors: (a) grammatical subject of *"fails to appear on Amane's tablet"* attached to Aoi instead of **Eve**; (b) `BW-E02` *does* depict Aoi's `48`-inch Hole 2 drive (`00:04:49`–`00:04:58`), skipping only **Eve's** `BW-E01` cliffhanger swing (`00:22:13.5`). | `ADOPTED` | Corrected both clauses in [BW_E02_DEEP_READING.md](BW_E02_DEEP_READING.md) §2 & §4.1 (`BW-E02-EV-002`, `EV-003`). |
| `CH-03` | Reviewer → Specialist (`MATERIAL`) | Do not mark `BW-CL-0010` fully `RESOLVED/CLOSED`—Leo Millafoden's current status (`BW_EVIDENCE_AND_CLAIM_LEDGER.md` line 63) remains `OPEN`. | `ADOPTED` | Recorded `BW-CL-0010` as `REVISE` (partially resolved: `セイラ・アマワシ` & Hole 14 duel outcome closed; Leo Millafoden remains `OPEN`). Specialist full-closure tag `REJECTED`. |
| `CH-04` | Reviewer → Both (`MATERIAL`) | Incorporate decisive Aoi-side counterevidence against Amane's `"無邪気な暴君"` / zero-pressure thesis: **Aoi's smile visibly collapses** (`00:10:47.5`–`00:10:49.0`) on Amane's championship-mandate line (`C0157`–`C0158`), rhyming with her flat `うん、そうだね` in the Final Day lounge (`00:22:40`, `C0327`). | `ADOPTED` | Directly verified on `rev_aoi_smile_drop_012` → `_015` (`BW-E02-EV-005`, `EV-012`). Integrated into Reading §6.2 and Character/Claim ledgers (`BW-CL-0002`). |
| `CH-05` | Reviewer → Both (`MATERIAL`) | Log Eve's unsubtitled verbal promise acceptance **`うん`** (`00:19:57`, `00:23:15`), Lily's omitted shout (`00:03:49`), Aoi's `えへっ` (`00:13:35`), and 20 additional multi-speaker cues (`C0233`, `C0234` [missing `＜＞`], `C0216`, `C0169`, `C0315` + 15 minor); confirm `C0189`–`C0190` closed-mouth silent thought. | `ADOPTED` | Principal verified Eve's `うん` directly on `prin_aud_promise_un.wav` (`BW-E02-EV-011`) and expanded canonical SRT audit in Reading §7.2 & Source Register. |
| `CH-06` | Reviewer → Both (`MATERIAL`) | Fix concession posture (Eve **sprawled flat on her back** at `00:19:28`–`00:19:33` before sitting cross-legged at `00:19:52`), replace *"cup/bag poise"* with dropping her **`JACKBUNNY` tote bag** (`00:22:52`), and log C-Part exit bounds (Eve not depicted seeing Aoi; Amane has not seen Eve on TV). | `ADOPTED` | Directly verified on `F:000687`, `CS026`, `F:000792`, `CS029` (`BW-E02-EV-011`, `EV-012`). All three fixes integrated into Reading §2, §6.3, and Ledgers. |
| `CH-07` | Reviewer → Both (`MINOR`) | Preserve High 10 NVDEC fallback + `h264_nvenc` disclosure, disclose `bw_inspect.py`'s `-v error` / hardcoded `cuda_nvdec` bug, and correct MKV filename to **`Birdie Wing - S01E02.mkv`**. | `ADOPTED` | Verified via `ffprobe` & `load_meta(2)` (`BW-E02-EV-013`). Witness receipt updated and `bw_inspect.py` queued for fix before `BW-E03`. |
| `CH-08` | Reviewer → Both (`MINOR`) | Tag Cold Open as recalled prior in-person briefing (not simultaneous "Tokyo VO"), tag Shot 2 `7`-iron as derived from kit + `00:14:38` bag stamp, refine Shot 3 left-edge topspin pin climb & unrendered Aoi ball note, and log Kate Gilbert/Sheryl Wild, Rose's giant tortoises, eye-reflection motif, and complete 8-role / 2-card ED cast. | `ADOPTED` | Directly verified on `rev_gb_pin_hit_015, 022, 025` and `rev_ed_cast_check_006, 012` (`BW-E02-EV-001`, `EV-006`, `EV-008`, `EV-010`, `EV-013`). |
| `SP-PRES` | Specialist → Principal | `352 yd` (`138 yd` left), Hélène & Anri `[lion crest] Arios` recurrences (`F:000110, 000585`), `Rachel Anderson` / `Victoria Mendes` Group 6 TV match (`F:000794`), exact Day 1 `-7` scorecard arithmetic (`F:000637`), verbatim `ARBA` bios, `セイラ・アマワシ` / `カズヒコ・ホダカ` WAV confirmation, `Ἀθηνᾶ` shaft logo, `C0110/C0173/C0224` `＜＞` defects, `C0311` split, and H.264 High 10 NVDEC fallback. | `ADOPTED` / `QUALIFIED` | All surviving Specialist discoveries verified directly on frames/WAVs and preserved with `CH-01` & `CH-03` corrections. |

## 4. Audiovisual Escalation Dispositions

| Escalation Target | Interval (`BW-E02-W01`) | Channels Inspected | Disposition |
| --- | --- | --- | --- |
| Hole 14 Shot 1 `Blue Bullet` pine-branch shear & `352 yd` graphic | `00:07:15`–`00:09:58` | 4–10 fps bursts + `b14 #012` + MP4/WAV | `CLOSED` (`BW-E02-EV-004`, `EV-005`) |
| Aoi Hole 14 smile-drop beat & Amane `C0189`–`C0190` lip check | `00:10:42`–`00:10:51`; `00:13:05`–`00:13:11` | 2 fps bursts (`rev_aoi_smile_drop`, `rev_amane_c0189`) + MP4/WAV | `CLOSED` (`BW-E02-EV-005`, `EV-007`) |
| Hole 14 Shot 3 `Green Bullet` pin-strike, left-edge topspin climb & non-holed rest | `00:15:37`–`00:16:13` | 6–12 fps impact bursts (`b06 #044`, `rev_gb_pin_hit`) + 4 fps landing (`b09 p2`) + lossless WAV (`w02`) | `CLOSED` (`BW-E02-EV-008`) |
| Anri rigged mat 4-rail bank (`L→R→L→R`) & pin-shearing drop | `00:17:08`–`00:17:27` | 12 fps (`rev_anri_putt_burst`), 8 fps (`b12`), `prin_b_anri_putt`, lossless WAV (`w03`) | `CLOSED` (`BW-E02-EV-009`) |
| Spoken proper nouns (`セイラ・アマワシ`, `カズヒコ・ホダカ`), Eve's unsubtitled `うん`, & Coda `7アンダー`/zero-preview verification | `00:00:24`–`00:00:42`; `00:18:22`–`00:20:03`; `00:22:22`–`00:23:41.090` | Lossless WAVs (`w01`, `w04`, `prin_aud_promise_un.wav`, `rev_cpart_end.wav`) + 2 fps coda bursts (`b08`, `rev_final_seconds`) | `CLOSED` (`BW-E02-EV-001`, `EV-010`–`EV-013`) |

No unresolved `BLOCKING` audiovisual obligation remains at `BW-E02`.

## 5. Prospective Forecast Adjudication (Frozen in `BW_E02_ENTERING_FREEZE.md`)

| Forecast ID | Entering Confidence | Adjudication | Basis (`BW-E02` Evidence Only) |
| --- | --- | --- | --- |
| `BW-E02-FC-01` | High | `CONFIRMED` | Full Par-5 Hole 14 duel played to mathematical elimination and flashback concession (`BW-CT-005`); Aoi demonstrates green-reading/putting (`BW-E02-EV-001`), controlled `352 yd` slice (`EV-005`), and `9`-iron precision inches from albatross (`EV-007`). |
| `BW-E02-FC-02` | Medium | `CONFIRMED` | Eve unveils two new named variants—`天空のレッド・バレット` (`EV-006`) and `強欲のグリーン・バレット` (`EV-008`)—and demonstrates concrete tactical/physical limits for `Blue` (blind woods entrapment), `Red` (blind lateral pull), and `Green` (rigid flagstick kinetic rejection). |
| `BW-E02-FC-03` | High | `CONFIRMED` | Major knowledge gaps close on both sides: Aoi learns Eve's given name (`イヴ`, surname-less, `EV-007`) and Eve learns Aoi's Day 1 `-7` lead, `セイラ・アマワシ`/`カズヒコ・ホダカ` parentage, and `Athena` backing (`EV-010`); Amane verifies Eve's U15 roster absence (`EV-002`), compresses the match via CEO threat (`EV-003`), bans Aoi's `48`-inch driver (`EV-005`), and taunts Eve aloud (`EV-006`). |
| `BW-E02-FC-04` | Medium | `CONFIRMED` | Off-course corporate and underground constraints directly govern the rivalry: Amane's CEO/schedule veto cuts an 18-hole match to 1 hole (`EV-003`), and Rose Aleon / patron Catherine's U15 main-sponsor leverage and undisclosed debt (`EV-011`) mediate Eve's Final Day Group 6 entry (`EV-012`). |

## 6. Bounded Name-and-Reference Audit (§15.6)

- **Named-subject discipline verified:** Spoken names (`イヴ`, `アオイ・アマワシ`, `雨音`, `ロベール・エレーヌ`, `ローズ・アレオン`, `カトリーヌ`, `セイラ・アマワシ`, `カズヒコ・ホダカ`) are separated cleanly from credits/SRT-only (`アンリ`, `若者`) and tablet-display-only names (`Victoria Mendes`, `Rachel Anderson`, `Kate Gilbert`, `Sheryl Wild`). Grammatical attachment bug (`CH-02`) corrected.
- **Disclosure-boundary & physical-posture discipline verified:** `BW-CL-0010` marked partially resolved (Leo Millafoden remains `OPEN`, `CH-03`); Hole 2 continuity seam accurately separates Aoi's depicted `48`-inch drive from Eve's skipped `BW-E01` cliffhanger (`CH-02`); Eve's flat-on-back concession (`F:000687`), Aoi's dropped `JACKBUNNY` tote bag (`F:000792`), and C-Part exit knowledge limits (`CH-06`) verified directly.
- **Paratext & preview quarantine verified:** OP (`Venus Line`) and ED (`ヨダカ`) quarantined strictly as paratext; verified zero `次回予告` exists on `BW-E02-W01`.

## 7. Accepted Exit State

- **Committed frontier upon transaction acceptance:** `BW-E02` (`S01E02`) admitted; next permitted and candidate operation advances to `BW-E03` (`S01E03`).
- **Synchronized ledgers updated in this transaction:** [Competitive State Ledger](../../BW_COMPETITIVE_STATE_LEDGER.md), [Character and Relationship Ledger](../../BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md), [Evidence and Claim Ledger](../../BW_EVIDENCE_AND_CLAIM_LEDGER.md), [Source Register](../../BW_SOURCE_REGISTER.md), and [Current State and Corpus Map](../../CURRENT_STATE_AND_CORPUS_MAP.md).
- **Top unresolved questions entering `BW-E03`:** Mechanism of Eve's U15 Final Day Group 6 entry after Day 1 night and how Group 6 vs. Group 9 reconciles with Aoi's 1-round promise; exact cost/terms of Eve's debt to Rose Aleon & Catherine (`この借りは高くつくぜ`); provenance of Eve's formal uniform, full bag, red-shafted driver, and visor emblem; meaning of Aoi's nostalgia (`C0205`) and Kazuhiko Hodaka's current status; commercial vs. personal significance of `[lion crest] Arios` (`BW-CL-0006`); and carryover `BW-E01` open items (Eve's legal status/lack of surname, children's parentage `BW-CL-0009`, Leo Millafoden's status `BW-CL-0010`, and Hélène Robert's U15 status).
