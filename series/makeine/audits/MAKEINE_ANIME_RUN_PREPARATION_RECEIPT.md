---
title: "Makeine — Anime run preparation and capability verification receipt (MK-ANIME-S01-RUN-01)"
artifact_id: MAKEINE_ANIME_RUN_PREPARATION_RECEIPT
artifact_type: preparation_audit
series: makeine
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-ANIME-S01-RUN-01
run_id: MK-ANIME-S01-RUN-01
source_stream: ANIME
source_boundary: "LOCKED FINITE ANIME S01 BOUNDARY: 12 sequential television episodes (S01E01 through S01E12) from Blu-ray 1080p HEVC masters + audited synchronized bundles + AT-X Japanese closed captions; reconciled V2 novel baseline preserved separately; Official Anime Guide withheld until whole-run anime-native freeze; manga excluded"
canonical_home: series/makeine/audits/MAKEINE_ANIME_RUN_PREPARATION_RECEIPT.md
created: 2026-12-09
last_updated: 2026-12-09
recommended_reasoning_class: BOUNDED_STANDARD
---

# Makeine — Anime run preparation and capability verification receipt (`MK-ANIME-S01-RUN-01`)

## 1. Authorization, prerequisite gate, and scope

On 2026-12-09, explicit owner authorization opened `PREPARE_ANIME_RUN` and, conditional upon satisfying all preparation and capability gates, a bounded `continuous_sequential` multi-agent anime-native analytical run (`MK-ANIME-S01-RUN-01`) covering the complete first television anime season of **負けヒロインが多すぎる！ (*Makeine: Too Many Losing Heroines!*)** under `series/makeine/`.

- **Prerequisite satisfied:** The finite novel boundary (`MK-NOVEL-RUN-01`, `V01`–`BW_V09`, 16/16 units) was frozen in [MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md](../checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md) on 2026-12-03 and reconciled on 2026-12-06 ([MAKEINE_PR777_RECONCILIATION/README.md](MAKEINE_PR777_RECONCILIATION/README.md)). All existing novel readings, monographs, syntheses, reconstruction models, errata, and ledgers remain preserved untouched as the retained novel-only baseline.
- **Continuing branch & workspace discipline:** Working branch `series/makeine` was reconciled via clean fast-forward onto `origin/main` (`30a786a38`) in an isolated local worktree before any preparation edit. Baseline repository validation passed (`tools/validate_repository.py --phase current --snapshot index --routing-preflight series/makeine`, `PASS: phase=current snapshot=INDEX paths=13292`).
- **Authorized finite manifest:** 12 television anime episodes, `S01E01` through `S01E12`, strictly in verified disclosure order.
- **Explicit exclusions and freezes:**
  - `MK-REF-ANIME-GUIDE`: **`WITHHELD_UNTIL_ANIME_NATIVE_FREEZE`** (unopened throughout `MK-ANIME-S01-RUN-01`).
  - Adaptation comparison and `ledgers/MAKEINE_ADAPTATION_CROSSWALK.md`: **`DEFERRED_UNTIL_ANIME_NATIVE_FREEZE`** (separate post-freeze authorization required; a comparative reconciliation proposal will be drafted only after whole-run closeout).
  - Manga adaptation: **`EXCLUDED`** permanently by owner instruction.
  - Novel volumes `V10+`, unverified promotional narratives, drama CDs, and unapproved audiovisual installments: **`OUT_OF_SCOPE`**.
- **Publication boundary:** Local semantic acceptance and commits on `series/makeine` only. No remote push, PR creation, PR merge, or claim of integration into `main` is authorized in this run.

## 2. Source inventory, integrity, deduplication, and synchronization audit

Programmatic verification over `MAKEINE_ANIME_SOURCE_COLLECTION_01` (private local path mapping retained outside Git) verified all 12 episodes, their original Blu-ray masters, synchronized episode bundles, Japanese audio tracks, subtitle layers, and secondary directories:

1. **Exact installment inventory (`12 / 12` episodes):** Television anime Season 1 (`S01E01`–`S01E12`), Blu-ray `1920x1080` `HEVC` 10-bit (`yuv420p10le`, `24000/1001 fps`) dual-audio `MKV` containers totaling `3,749,741,259` bytes across 12 verified files (hashes and durations recorded in [MAKEINE_SOURCE_REGISTER.md](../source-inventory/MAKEINE_SOURCE_REGISTER.md)).
2. **Stream map & audio verification (`12 / 12`):** Every Blu-ray `MKV` carries identical track topology: video stream `#0` (`HEVC 1080p 10-bit`), English `AAC` audio stream `#1` (`44.1 kHz` stereo, unused for primary analysis), **Japanese `Opus` audio stream `#2` (`48 kHz` stereo, primary audio witness)**, English Signs & Songs `ASS` stream `#3`, and English Dialogue `ASS` stream `#4` (secondary cross-language reference only). Paired bundle `48 kHz 16-bit` stereo Japanese `FLAC` files (`1,175,683,955` bytes total) passed PCM integrity validation (`12 / 12` `valid: true`).
3. **Japanese subtitle authenticity & clock calibration (`12 / 12`):** All 12 primary Japanese subtitle files (`ep01.ja.srt`–`ep12.ja.srt`, `4,287` cues total) are **byte-identical (`12 / 12` SHA-256 match)** to the supplied original Japanese AT-X broadcast closed-caption `.srt` files (`source_srt_byte_identical: true`). They are authentic Japanese closed captions (not ASR), preserving speaker prefixes (`和彦：`), voiceover/internal monologue brackets (`＜...＞`), and offscreen/embedded dialogue markers (`((...))`). Three-window onset timing verification across beginning, middle, and ending windows yielded peak offsets between `-0.1 s` and `+0.2 s` across all 12 episodes (`0.000 s` shift applied; `12 / 12` `timing_valid: true`).
4. **Synchronized bundle integrity (`12 / 12`):** Independent bundle audits passed on all 12 episodes (`12 / 12` `valid: true`, `0` corrupt or unreadable frames), yielding `8,480` clean unoverlaid `1920x1080` JPEG frames and `429` contact sheets across Season 1.
5. **Audited source anomalies and edge cases (documented, non-blocking):**
   - **Container-header duration padding (`S01E03`–`S01E06`):** Container tags report `1441.750 s` (`E03`), `1502.020 s` (`E04`, extended 25-minute episode), `1442.960 s` (`E05`), and `1443.000 s` (`E06`) due to MKV mux/subtitle tail padding; actual video stream `#0` and Japanese audio stream `#2` durations agree within `0.008–0.012 s` across all 12 episodes (`1441.107 s`/`1441.118 s` standard; `1501.000 s`/`1501.008 s` on `E04`; `1440.981 s`/`1440.993 s` on `E11`). Zero AV clock drift exists.
   - **Trailing-frame extraction fallback (`S01E04`–`S01E06`):** Because of that container tail padding, initial single-pass frame extraction logged 1–2 trailing-frame count mismatches (`1163→1162`, `1272→1270`, `1157→1155`) and automatically completed via `cuda` `seek-per-frame`, leaving `0` bad images and passing all bundle checks.
   - **Late cues on `S01E08`:** Eight Japanese subtitle cues appear at `>= 00:23:30` (ending `00:23:56.035`); flagged for careful inspection at `S01E08` to distinguish post-credits narrative scenes from any next-episode preview.
6. **Duplicate and archive reconciliation:** A local single-audio Japanese remux mirror directory (`12` `MKV` files containing video `#0`, Japanese `Opus` `#1`, and English dialogue `ASS` `#2`) and an original subtitle ZIP archive (`12` AT-X Japanese `.srt` files) were audited and classified as secondary mirrors/archives of the primary 12-episode masters — zero hidden OVAs, specials, or duplicate episodes exist, and mirrors are never double-counted.

## 3. Verified GPU backend and continuous-AV working derivatives

- **Hardware & encoder verification:** `NVIDIA GeForce RTX 3080 Ti` (`12,288 MiB` VRAM, driver `617.14`), verified via `nvidia-smi` and live `ffmpeg` runs using `-hwaccel cuda` (NVDEC hardware decode of 10-bit HEVC) and `h264_nvenc` / `hevc_nvenc` / `av1_nvenc` (NVENC hardware encode), capped at `<= 2` parallel GPU jobs per machine-wide workstation policy.
- **Continuous-AV working derivative specification:** Single-audio Japanese `960x540` `H.264` (`h264_nvenc`, `yuv420p`, `-cq 28`, `+faststart`) + `AAC 128 kbps 48 kHz` stereo (`-map 0:v:0 -map 0:a:1`) derivatives retained strictly in the private local evidence plane (outside Git), enabling direct full-episode `24–25 minute` synchronized audiovisual playback in a single read call without English dub contamination:

| Episode | Continuous-AV Working Copy Bytes | Duration (`s`) | `SHA-256[:12]` | Derived From Primary Witness |
| :--- | ---: | ---: | :--- | :--- |
| `S01E01` | 104,532,054 | `1441.118` | `9d70bc418a8b` | `MK-WIT-AN-S01E01-BD-JA@5edf23ff597f` |
| `S01E02` | 89,162,687 | `1441.118` | `729da57f8285` | `MK-WIT-AN-S01E02-BD-JA@1c20ce1811c6` |
| `S01E03` | 104,459,650 | `1441.750` | `3686816af45b` | `MK-WIT-AN-S01E03-BD-JA@1295b5ca81a3` |
| `S01E04` | 96,190,113 | `1501.000` | `3d2c35aa448d` | `MK-WIT-AN-S01E04-BD-JA@d53080499764` |
| `S01E05` | 93,272,460 | `1441.110` | `6c2014303ece` | `MK-WIT-AN-S01E05-BD-JA@0fbbeb1c669b` |
| `S01E06` | 99,720,793 | `1441.110` | `0805d5df3fd7` | `MK-WIT-AN-S01E06-BD-JA@91d7b4efaeb8` |
| `S01E07` | 87,735,985 | `1441.118` | `22fd44fafe4d` | `MK-WIT-AN-S01E07-BD-JA@6f7e03021a40` |
| `S01E08` | 89,202,755 | `1441.118` | `b50819e7bde1` | `MK-WIT-AN-S01E08-BD-JA@0b8c6f846df5` |
| `S01E09` | 89,930,593 | `1441.118` | `6d47aedbf4b9` | `MK-WIT-AN-S01E09-BD-JA@c8a7ee9b7a2e` |
| `S01E10` | 91,623,167 | `1441.118` | `bef4df61015f` | `MK-WIT-AN-S01E10-BD-JA@b48826326fe8` |
| `S01E11` | 73,640,162 | `1440.993` | `66b1ab531555` | `MK-WIT-AN-S01E11-BD-JA@6a2131ec5e2f` |
| `S01E12` | 100,187,617 | `1441.118` | `0c2cae803091` | `MK-WIT-AN-S01E12-BD-JA@983dfc5b5ad8` |

## 4. Empirical multimodal capability probes (2026-12-09)

Readiness was established through live blind and cross-verified perception probes rather than inferred from file existence:

| Capability | Status | Observed Empirical Probe Evidence |
| :--- | :--- | :--- |
| `source_transport` & `complete_episode_bundles` | `VERIFIED` | All 12 BD MKVs (`3.75 GB`), 12 FLACs, 12 AT-X Japanese SRTs, `8,480` clean frames, and `429` contact sheets hashed and validated (`12 / 12` `valid: true`) |
| `continuous_av_inspection` (Principal) | `VERIFIED` | Direct `read_file` playback on blind 45-second clip AND complete 24-minute `S01E01` Japanese working copy (`9d70bc418a8b`, `104.5 MB`, `00:00`–`24:00`) delivered **full-episode synchronized video (`1.0 fps` timestamped frames across the entire episode) AND continuous Japanese voice acting, prosody, SFX, and BGM** in one pass |
| `audio_content_inspection` (`AO`) | `VERIFIED` | Direct `read_file` playback of 30-second Japanese `48 kHz 16-bit` stereo `FLAC` probe confirmed crystal-clear vocal prosody, ambient café acoustics, and BGM perception matching spoken Japanese dialogue verbatim prior to opening `ep01.ja.srt` |
| `image_inspection` (`FRM`) | `VERIFIED` | Direct `read_file` inspection of unoverlaid `1920x1080` bundle frame (`000012_shot-change_00-00-11.220.jpg`) confirmed fine facial expression, gaze, spatial staging, and prop detail beyond `1.0 fps` video |
| `text_content_inspection` (`TXT`) | `VERIFIED` | Direct inspection of `ep01.ja.srt` and `dialogue_index.json` confirmed exact verbatim match between blind heard Japanese audio and AT-X closed-caption lines (`0.0 s` alignment at Cue 1 `00:00:09,509`) |
| `independent_subagent_contexts` (Continuous AV + `FRM` + `TXT`) | `VERIFIED` | Fresh read-only subagent (`makeine-av-specialist`, separate `conversationId: 959c120f-bea3-49e6-a2a3-0c4c43b2fac4`) probed on `ep01` 45s continuous AV clip, `1920x1080` frame `000012`, and `ep01.ja.srt` lines 1–45; independently verified `1.0 fps` video + continuous Japanese spoken audio/BGM, `0.0 s` clock sync (`00:00:09.5` vs `C001`), exact frame match, and zero unauthorized reads |
| `repository_validation` | `VERIFIED` | Offline validation environment (`jsonschema 4.26.0`) passed `tools/validate_repository.py --phase current --snapshot index --routing-preflight series/makeine --repo .` (`PASS: phase=current snapshot=INDEX paths=13292`) |

**Known inspection boundary:** Continuous AV working playback delivers **`1.0 fps` effective visual sampling** alongside continuous `48 kHz` stereo Japanese audio. Accordingly, no participant may claim sub-second visual cuts, brief reaction glances, or rapid motion beats solely from `CAV` without verifying against full-resolution `1920x1080` bundle `FRM` stills or deterministic `AM` cut/silence measurements. Voice actors are never identified by ear, and heard audio never overrides primary Japanese `TXT` without an explicitly logged divergence.

## 5. Multi-agent execution topology, reasoning classes, and epistemic firewall

- **Execution arrangement:** `LOCAL_ONLY` with **6 genuine independent agent execution contexts per episode** (never one context simulating specialists):
  1. **Principal Reader & Integrator (`SUBSTANTIVE_ANALYSIS` / `DEEP_SYNTHESIS`):** Independently inspects the complete admitted episode via full-episode `CAV` + `TXT` + diagnostic `1920x1080` `FRM` + `AM`; maintains cumulative causal continuity, disclosure boundaries, and ledger integration; adjudicates specialist/reviewer disagreements on primary evidence.
  2. **Continuous Audiovisual Observation Specialist (`makeine-av-specialist`, `SUBSTANTIVE_ANALYSIS`, `VIDEO_FULL_EPISODE_ESCALATION`):** Fresh read-only context per episode. Independently inspects the entire episode via verified full-episode `CAV` (`00:00`–end) + full-res diagnostic `FRM` + `AM` (with targeted re-viewing of load-bearing beats) because the assigned inquiry concerns continuous episode-level vocal characterization, prosody, microacting, blocking, editing rhythm, silence, sound design, and `M0`–`M3` musical dramaturgy (including OP/ED form).
  3. **Character & Interpersonal Psychology Specialist (`makeine-psych-specialist`, `SUBSTANTIVE_ANALYSIS`):** Fresh read-only context per episode. Independently inspects the episode's `CAV`, `TXT`, and diagnostic `FRM` to track character cognition, emotional regulation, self-presentation vs. observable conduct, directed relationships (`A -> B` separately from `B -> A`), supporting characters and adults, and competing `H1` (non-romantic/situational) vs. `H2` (romantic/deeper) hypotheses.
  4. **Japanese Language, Narration & Comedy Specialist (`makeine-lang-specialist`, `SUBSTANTIVE_ANALYSIS`):** Fresh read-only context per episode. Verifies exact Japanese wording in `TXT` alongside audible `CAV`/`AO` and onscreen `FRM` text (plus secondary `EN_REF` contrast), tracking pronouns, address terms, register, spoken vs. voiceover (`＜...＞`) vs. offscreen (`((...))`) layers, Kazuhiko's focalizing irony, and verbal comedy.
  5. **Ordinary Life & Social Ecology Specialist (`makeine-ecology-specialist`, `SUBSTANTIVE_ANALYSIS`):** Fresh read-only context per episode. Inspects everyday conduct — food, appetite, pricing, school/club institutions, family/domestic life, friendship rituals, Toyohashi geography/signage, and reconstruction-relevant mundane behavior across settings — without treating single behaviors as universal dispositions or assigning capability grades.
  6. **Independent Critical Reviewer (`makeine-anime-reviewer`, `SUBSTANTIVE_ANALYSIS` / `DEEP_SYNTHESIS`):** Distinct fresh read-only context launched after independent specialist observations are frozen and the candidate reading is drafted. Directly checks diagnostic `CAV`/`FRM`/`TXT` evidence AND independently samples off-list intervals/cues/frames beyond the principal's selection, auditing attribution, Japanese quotations, overinterpretation, missing counterexamples, clock/channel errors, and novel-to-anime contamination.
- **Model & reasoning allocation:**
  - Observed coordinator model: **Gemini 4 Neon**. Subagents invoked with `model: inherit` run in genuinely isolated fresh contexts on the inherited Frontier model; unexposed child effort telemetry is recorded honestly as `inherited/unexposed`.
  - `ROUTINE_FAST`: Deterministic Python scripts for hashing, GPU transcoding, per-episode packet assembly, `AM` shot/silence extraction, LF/forbidden-string/cue verification, and repository validation.
  - `BOUNDED_STANDARD`: Source register updates, preparation receipt, locator administration.
  - `SUBSTANTIVE_ANALYSIS`: All per-episode principal inspections, 4 independent specialists, and independent critical reviews.
  - `DEEP_SYNTHESIS`: `S01E01` architecture pilot review, difficult AV adjudications, longitudinal character/relationship reconciliation, provisional anime-native specialist syntheses, and adaptation-reconciliation work package proposal.
  - `PREMIUM_QUALITY_FIRST`: Whole-run integrated anime-native synthesis and final independent coverage/independence/semantic completion audit (`S01E01`–`S01E12`).
- **Freeze barrier & epistemic separation:**
  - All four episode specialists inspect ONLY the admitted episode's isolated files and a neutral anime-native entering-state packet (containing zero novel monographs, zero novel romantic conclusions, zero novel predictions, zero `MK-REF-ANIME-GUIDE` material, zero later-episode data, and zero adaptation-comparison framing).
  - Specialist responses are frozen verbatim (and hashed in local working storage, with sanitized durable observation/review records retained under `series/makeine/audits/MAKEINE_ANIME_S01_RUN_01/`) **before** interpretive reconciliation or drafting.
  - The comparison barrier remains locked across all 12 episodes until whole-run anime-native freeze.
- **Honest exposure disclosure:**
  - The principal coordinator possesses inherited knowledge of the completed novel corpus (`MK-NOVEL-RUN-01` / `MAKEINE-NOVEL-RECONCILIATION-01`) and is explicitly NOT certified epistemically blind.
  - During `PREPARE_ANIME_RUN` empirical verification on 2026-12-09, the principal viewed `ep01_full_jpn_960p.mp4` (`S01E01`, `00:00`–`24:00`) in full to verify continuous 24-minute audiovisual capability. This preparation-probe exposure for `S01E01` is logged transparently here and in `S01E01`'s transaction record (accordingly, coordinator `S01E01` entering expectations carry zero blind-prospective credit). Probe context `959c120f` (45-second clip only) is retired and never reused; all `S01E01` specialists and reviewer run in fresh contexts.
  - Episodes `S01E02`–`S01E12` have NOT been opened or inspected (metadata/hashing/GPU transcoding only) prior to their respective sequential admission turns.

## 6. Infrastructure initialization and gate decision

1. `ledgers/MAKEINE_ANIME_PERFORMANCE_LEDGER.md` has been initialized (`do_not_use_as_literary_evidence: true` until `S01E01` semantic acceptance).
2. `source-inventory/MAKEINE_SOURCE_REGISTER.md` has been updated (`v4.1`) with the locked 12-episode anime witness table, hashes, timing peaks, anomaly notes, and reproducible locator contract while preserving all novel records untouched.
3. `CURRENT_STATE_AND_CORPUS_MAP.md` has been updated (`v2.9`) to register `MK-ANIME-S01-RUN-01` (`S01E01`–`S01E12`, `continuous_sequential`, `run_state: active`, `committed_high_water_mark: NONE`, `next_permitted_operation: S01E01`, `next_candidate_operation: S01E01`) and verified anime capability profile while preserving `MK-NOVEL-RUN-01` (`completed`).

**Gate decision (`PASS`):** All preparation, source-integrity, GPU-backend, empirical multimodal capability, independent-context, and infrastructure prerequisites of `PREPARE_ANIME_RUN` are satisfied. Sequential multi-agent anime-native execution of `MK-ANIME-S01-RUN-01` is cleared to open at `S01E01`.
