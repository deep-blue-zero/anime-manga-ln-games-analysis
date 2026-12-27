---
title: "ROAD TO THE TOP — Gemini Pre-Reconciliation Analytical Freeze Manifest"
artifact_id: UM_RTTT_GM_FREEZE_MANIFEST
artifact_type: analytical_freeze_manifest
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: gemini
team_namespace: GM
version: "1.0"
status: draft_noncurrent
stage_state: FROZEN_PRE_RECONCILIATION
team_checkpoint: CKP05_STAGE_B_RECONCILED
freeze_state: FROZEN_PRE_RECONCILIATION
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
scope: Authoritative cryptographic lock of the complete, Stage-B-audited independent Gemini Blu-ray film package prior to cross-model exposure
source_boundary: "Supplied Blu-ray theatrical edition only (UM-RTTT-2024-FILM-BD-W01); zero ONA, zero 1999 historical JRA backfill, zero Codex exposure, zero canonical acceptance claimed"
created: 2026-12-04
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Analytical Freeze Manifest — Independent Gemini *ROAD TO THE TOP* Film Package (`RTTT-BD-GM`)

> **Immutability & Authority Notice:** This manifest locks the exact paths, byte lengths, and SHA-256 cryptographic digests of all `12` sibling files in `series/uma-musume/installments/road-to-the-top/07_Pre_Reconciliation/gemini/` (every deliverable except this manifest itself, whose own SHA-256 digest is recorded externally in the non-Git freeze receipt and final publication report per the [independent-team contract](../../../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md)). Any subsequent correction requires an attributable addendum or manifest revision preserving frozen bytes. This manifest creates **no second `sequential_execution` declaration** and claims **zero canonical acceptance**.

---

## 1. Freeze Identity, Basis Commit & Primary Source Lock

```yaml
freeze_manifest_id: RTTT-BD-GM-FREEZE-001
freeze_timestamp: "2026-12-04T14:43:00-05:00"
freeze_state: FROZEN_PRE_RECONCILIATION
stage_state: FROZEN_PRE_RECONCILIATION
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
team_owner: gemini
team_namespace: GM
analytical_basis_commit: d0a35726dd0662b13cb68d8efc002166bec87afd
analytical_basis_origin: "PR #785 integrated on origin/main (2026-12-04 01:44:14 -0500)"
source_unit: RTTT_FILM_BD
source_id: UM-RTTT-2024-FILM-BD-W01
edition: BLU_RAY_THEATRICAL_FILM
source_bytes: 4834160408
source_sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f
source_clock: SOURCE_PRESENTATION_TIME_ZERO
segmented_clock_extent_ms: "[0, 5948568)"
other_team_exposure: ZERO_EXPOSURE
isolation_basis: "Detached-HEAD analytical worktree pinned strictly to d0a35726dd0662b13cb68d8efc002166bec87afd; zero access to 07_Pre_Reconciliation/codex/, commits from 1f8bd90a / PR #787 onward, PR comments, openai_audio_harness/, or vision_responses/"
```

---

## 2. Cryptographic Lock of All Frozen Package Deliverables (`12` Sibling Files; Manifest Self-Digest Recorded Externally)

*(All paths relative to `series/uma-musume/installments/road-to-the-top/07_Pre_Reconciliation/gemini/`. All files verified UTF-8 without BOM, Unix LF `\n` line endings, zero trailing spaces, valid noncurrent authority quartet, and zero broken relative links.)*

| Deliverable Path | Artifact ID | Role | Bytes | SHA-256 Digest |
|---|---|---|---:|---|
| `README.md` | `UM_RTTT_GM_WORKSPACE` | Workspace deliverable index | 6,738 | `2969e43b1be9e2a746148366b6f76963aaa596c546b20a967a96f222e5aeb674` |
| `UM_RTTT_GM_FILM_DEEP_READING.md` | `UM_RTTT_GM_FILM_DEEP_READING` | Complete integrated `deep_reading` | 55,077 | `f63f6574845bbc6aace917e09a488f0cbd5d18586688cb2f4d4a1293158a6ac1` |
| `03_Ledgers/UM_RTTT_SCENE_EVIDENCE_LEDGER.md` | `UM_RTTT_SCENE_EVIDENCE_LEDGER_GM` | Scene (`SC001`–`036`) & observation (`OBS0001`–`0084`) ledger | 98,598 | `7fc336f4c331987e47a8dc18da753f0615261c919873414e283f95e65d37e847` |
| `03_Ledgers/UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER.md` | `UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER_GM` | Character (`CS0001`–`0032`) & directed relationship (`RS0001`–`0023`) ledger | 53,212 | `cb862bf54d1418cabef1117300eb3e1520b91eeaa4adf3b3bd1430fd55f14e60` |
| `03_Ledgers/UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md` | `UM_RTTT_CLAIM_INTERPRETATION_LEDGER_GM` | Claim & interpretation ledger (`CLM0001`–`0026`) | 41,357 | `5e159e6699ad189679943ae7557bbb24d08513e94bff454f3244f95d4c40d1d8` |
| `03_Ledgers/UM_RTTT_RACE_COMPETITION_LEDGER.md` | `UM_RTTT_RACE_COMPETITION_LEDGER_GM` | Depicted race ledger (`RACE01`–`11`, `0` JRA facts) | 23,884 | `35c9b49089f2da9925b8812de7df2ec486ac6a25fdad6a582cf064348518f13f` |
| `03_Ledgers/UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md` | `UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER_GM` | Visual motifs (`AV-M1`–`M8`), music (`M01`–`M58`), 3 silence tiers | 22,894 | `9c0a8f5aa72c2d4ba124b41b2d3c19c1fb0d38f663836c8487dfbd5df2ade2c5` |
| `04_Research/UM_RTTT_GM_RESEARCH_QUESTIONS_AND_HYPOTHESES.md` | `UM_RTTT_GM_RESEARCH_QUESTIONS_AND_HYPOTHESES` | Shared `RTTT-HYP0001`–`0023` + prospective `HYP001`–`015` | 19,282 | `61eac1fa1dff2184f5a6e8776620d52b0917a3c4f5438356f381c889ea9f75db` |
| `05_Specialist_And_Review/UM_RTTT_GM_SPECIALIST_CONTRIBUTIONS.md` | `UM_RTTT_GM_SPECIALIST_CONTRIBUTIONS` | Durable `SP1`–`SP4` specialist preservation & reconciliation audit | 22,171 | `0f640ce69aac6f4c2694c14f0032d4c48d7b644a380c9a33724c12ccd899f81d` |
| `05_Specialist_And_Review/UM_RTTT_GM_CRITICAL_REVIEW_AND_RECONCILIATION.md` | `UM_RTTT_GM_CRITICAL_REVIEW_AND_RECONCILIATION` | `CR` Stage A/B audit & `OBJ001`–`016` + `XSP001`–`004` dispositions | 17,897 | `217c9e2c972fdaa148303d42bbc03b663441502a3912b8ae2acbe4c622fcad5d` |
| `06_Checkpoints_And_Provenance/UM_RTTT_GM_CHECKPOINTS_COVERAGE_AND_CAPABILITIES.md` | `UM_RTTT_GM_CHECKPOINTS_COVERAGE_AND_CAPABILITIES` | `CKP00`–`05`, dual `av_tools.py` audit, `neutral_av_probe.mp4`, OCR/PGS, `Q0001`–`0005` | 19,670 | `3dd8e0cac076f1a0a5bc4830e86df6c1cb65a1bb101d7290ba61803d1ec56181` |
| `06_Checkpoints_And_Provenance/UM_RTTT_GM_CROSS_MODEL_HANDOFF.md` | `UM_RTTT_GM_CROSS_MODEL_HANDOFF` | Structured cross-model handoff packet & Sec 15.6 closeout | 37,608 | `f06a0d65e6e9af76e2bbaf80f56f15b7aca55fdb8e7957b6da515daa5da6e1ab` |

- **Total Locked Size (12 Sibling Files):** `418,388` bytes.
- **Self-Digest Policy:** `06_Checkpoints_And_Provenance/UM_RTTT_GM_FREEZE_MANIFEST.md` cannot contain its own SHA-256 hash; its exact byte length and SHA-256 digest are recorded externally in the post-freeze receipt and final publication report.

---

## 3. External Pre-Barrier Observation Freezes & Stage B Review Provenance (Retained Outside Git)

*(All six pre-barrier files were cryptographically verified on disk at Observation-Release Barrier crossing `2026-12-04T13:50:08-05:00` prior to any cross-participant interpretive exposure; `CR` Stage A remained unread by Integrator until Stage B review completed.)*

| Participant / Stage | External Frozen Record | Exposure Before Freeze | Bytes | SHA-256 Digest | Freeze Timestamp |
|---|---|---|---:|---|---|
| **Principal & Integrator** | `RTTT-BD-GM-PRINCIPAL_obs_frozen.md` *(plus `CKP00` `9ce8e29b`, `CKP01` `a43bfe76`, `CKP02` `d6112f55`, `CKP03` `84a2f3a5`, `CKP04` `726f81d5`, `CKP05` `7188fc27`)* | Zero peers, zero CR, zero Codex | 13,349 | `3f42f8f012f153d6b254df4b44f4af81bd8b8645eb890657f16c3af5101c3dc3` | `2026-12-04T13:30:03-05:00` |
| **`CR` Stage A (Blind)** | `RTTT-BD-GM-CR_stageA_blind_frozen.md` | Zero Principal, zero specialists, zero Codex | 86,334 | `511c714a169f492ad96e5d5bee62f05030cbe63789556e2b53f3682c31ff710c` | `2026-12-04T13:31:24-05:00` |
| **`SP1` Language & Character** | `RTTT-BD-GM-SP1_lang_char_frozen.md` | Zero Principal, zero peers, zero Codex | 153,414 | `057814b13b1ffa38a623b06f767eb620f40cf79638619a556db8028e3230c32d` | `2026-12-04T13:38:45-05:00` |
| **`SP3` Music, Voice & Sound** | `RTTT-BD-GM-SP3_music_sound_frozen.md` | Zero Principal, zero peers, zero Codex | 143,637 | `259d51ac7473165cb249499cf94dc1b3171895d23d9ea6c8274b3f61608e8c86` | `2026-12-04T13:40:16-05:00` |
| **`SP4` Racing & Competition** | `RTTT-BD-GM-SP4_racing_frozen.md` | Zero Principal, zero peers, zero Codex | 111,294 | `2e8e96adfe9fadffff9dbf34b6381b3fad2c8e11229a28e98f345d029c8bc99a` | `2026-12-04T13:44:30-05:00` |
| **`SP2` Visual Direction & Form** | `RTTT-BD-GM-SP2_visual_form_frozen.md` | Zero Principal, zero peers, zero Codex | 134,354 | `d691fa37875ca4b2027fb0195a6f7dec8e625c48625ff0a8385c95e436f0a9fc` | `2026-12-04T13:48:59-05:00` |
| **`CR` Stage B (Adversarial)** | `RTTT-BD-GM-CR_stageB_review.md` | Candidate package + `SP1`–`SP4` frozen records + 6 clean reserve MP4s (zero Codex) | 55,537 | `7625a8eeb3a6301444d29006af9642f0016a6fc052de73865ec16b3d903abb0b` | `2026-12-04T14:27:00-05:00` |

- **Pre-Barrier Observation Corpus Total (6 Participants):** `642,382` bytes.

---

## 4. Verified Channel Coverage Summary

- **Synthetic Capability Probe:** All 6 participants independently verified `neutral_av_probe.mp4` (`sha256: 5512920b7fb30d87438b451060b11d8b4c9753584449a87b1ae124efa7bfa213`) at empirically measured **`1.0 fps` visual sampling + continuous synchronized stereo audio (`CONTINUOUS_AV` VERIFIED)**.
- **Full-Film Continuous AV Coverage:** `20/20` segments (`[0, 5948568) ms`, `100%`) independently inspected by all 6 participants (`Principal`, `SP1`, `SP2`, `SP3`, `SP4`, and `CR` across Stage A 14 + Stage B 6 clean reserves).
- **Targeted Forensic Escalations:** `50` native-1080p dense visual strips (`4.0–8.0 fps`, incl. `7` zero-shift `5.0 s` Stage B ambush strips), `41` native Blu-ray Stream 2 PGS bitmap checks (`18+` OCR errors repaired + `2` native BD PGS-vs-audio divergences preserved), and `32` lossless Stream 1 FLAC `48 kHz 24-bit` `silencedetect`/`volumedetect` windows.
- **Internal Critical Review Closure:** `16/16` Stage B objections (`RTTT-BD-GM-CR-OBJ001`–`OBJ016`) + `4/4` pre-Stage B cross-specialist catches (`XSP001`–`XSP004`) adjudicated and written through (`0` unresolved blocking, major, moderate, or minor defects).

---

## 5. Unresolved Queue, Preserved Open Claims & Completion Limitations

- **Unresolved / Bounded Queue (`RTTT-BD-GM-Q0001`–`Q0005`):**
  - `RTTT-BD-GM-Q0001` (`OPTIONAL`): Ultra-fast sakuga intervals & Winning Live 3DCG/2D handoffs bounded to `1.0 fps` (no unsupported sub-second frame mechanics asserted).
  - `RTTT-BD-GM-Q0002` (`REQUIRED_LIMIT_PRESERVED`): Kikuka Sho top-cropped defocused background result board (`I`/`II` off-screen; illegible blue `IV`/`V` rank discs flagged as wire-aligned ordinal inferences; soft-bokeh `クビ`/`3.07.6`/`芝 良`), Kikuka jumbotron odds (`01:21:44`), and T.M. Opera O's 2nd-win black bib (`00:13:59`) remain explicitly `UNVERIFIED` / hedged.
  - `RTTT-BD-GM-Q0003` (`OPTIONAL`): Two verified native BD PGS-vs-audio divergences (`00:20:07.0`, `01:33:54.0`) preserved without silent normalization.
  - `RTTT-BD-GM-Q0004` (`OPTIONAL`): Crossfading BGM boundaries carry `~0.5 s` tolerance; theatrical credits omit standalone BGM composer and twin-sister VA lines (`UNVERIFIED_UNCREDITED`).
  - `RTTT-BD-GM-Q0005` (`OUT_OF_SCOPE_DEFERRED`): Historical 1999 JRA comparison (`RTTT-HYP0018`) and 2023 four-episode ONA comparison (`RTTT-HYP0020`) remain strictly deferred outside this primary film phase.
- **Preserved Intentional Dualities (Carried Open to Cross-Model Reconciliation):** `CLM0009` (psychosomatic vs. gentle spiritual framing), `CLM0015` (explicit `一番のライバル` vs. plausible shōjo-confession / romantic-coded subtext), `CLM0005` (spoken anti-conditional worth vs. GI victory catharsis), `CLM0006` (NTR inside-rail composure vs. co-equal TMO Corner-4 box-in & ADV leg crisis), and `CLM0002`/`0024` (held `MODERATE` pending deferred ONA comparison).
- **Completion Limitations:** This freeze completes ONLY the independent Gemini pre-reconciliation package. Shared canonical ledgers (`03_Ledgers/`), canonical acceptance, `committed_high_water_mark` advancement, cross-model adjudication against Codex, character monographs, and final synthesis remain strictly unstarted and outside current authorization.
