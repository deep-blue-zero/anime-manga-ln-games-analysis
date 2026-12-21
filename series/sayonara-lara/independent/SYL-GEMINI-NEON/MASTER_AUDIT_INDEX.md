---
artifact_id: MASTER_AUDIT_INDEX
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara (さよならララ) — Gemini Neon Independent Audiovisual Audit Master Index

- **Workspace root:** `[external-av-audit-workspace]`
- **Primary source media (read-only):** `[external-primary-source-root]`
- **Analytical repository:** `deep-blue-zero/anime-manga-ln-games-analysis` (basis commit `0b4946733f1fafdf009e85b3d6b41b48ed8df615`)
- **Registered series root:** `series/sayonara-lara/`
- **Authority status:** `draft_noncurrent` in this published Git envelope (archived local workspace producer status: `active_provisional`; pending authorized review and repository reconciliation)
- **Stage state:** `READY_FOR_HANDOFF` (All 12 Episode Audits `E01`–`E12`, 8 Longitudinal Ledgers, 3 Cumulative Checkpoints, 10 Provisional Synthesis Documents, Section 15.6 Editorial Check, and Sanitized Repository-Ready Handoff Package with SHA-256 Manifest COMPLETE; stopped at authorized E12 boundary)

## Directory Map

1. **Governance, Capability, and Recovery (`00_Governance_and_Capability/`)**
   - [AUDIT_EXECUTION_MANIFEST.md](00_Governance_and_Capability/AUDIT_EXECUTION_MANIFEST.md) — Repository basis commit, acquired policies, multi-agent topology, operational exposure ledger, freeze barrier.
   - [CAPABILITY_AND_CALIBRATION_RECEIPT.md](00_Governance_and_Capability/CAPABILITY_AND_CALIBRATION_RECEIPT.md) — Verified native `CONTINUOUS_AV` (1.0 fps video + stereo audio) & `audio/wav` probes, GPU NVDEC/NVENC receipt, 12-episode SHA-256 & ABEMA text identity audit, clock calibration.
   - [PROGRESS_AND_RECOVERY_CHECKPOINT.md](00_Governance_and_Capability/PROGRESS_AND_RECOVERY_CHECKPOINT.md) — Live durable checkpoint & recovery instructions.
   - `source_inventory_verified.json` & `timestamp_calibration_baseline.json` — Machine-verified cryptographic and timing baselines.
2. **Episode Audiovisual Audits (`02_Episode_Audits/`)**
   - `E01/` through `E12/`: Per-episode frozen observation log, independent Specialist A/B/C contributions, independent Critical Review, and integrated `SYL_AV_Enn_AUDIT.md`.
   - `CHECKPOINTS/`: Cumulative longitudinal reconciliation checkpoints at `E04`, `E08`, and `E12`.
3. **Provisional Longitudinal Ledgers (`03_Provisional_Ledgers/`)**
   - [Ledger 01: Observation & Coverage](03_Provisional_Ledgers/SYL_AV_LEDGER_01_OBSERVATION_AND_COVERAGE.md)
   - [Ledger 02: Character State & Behavior](03_Provisional_Ledgers/SYL_AV_LEDGER_02_CHARACTER_STATE_AND_BEHAVIOR.md)
   - [Ledger 03: Language & Vocal Performance](03_Provisional_Ledgers/SYL_AV_LEDGER_03_LANGUAGE_AND_VOCAL_PERFORMANCE.md)
   - [Ledger 04: Relationship Trajectories](03_Provisional_Ledgers/SYL_AV_LEDGER_04_RELATIONSHIP_TRAJECTORIES.md)
   - [Ledger 05: Form, Motifs & Music](03_Provisional_Ledgers/SYL_AV_LEDGER_05_FORM_MOTIFS_AND_MUSIC.md)
   - [Ledger 06: Claims, Counterevidence & Revisions](03_Provisional_Ledgers/SYL_AV_LEDGER_06_CLAIMS_COUNTEREVIDENCE_AND_REVISIONS.md)
   - [Ledger 07: World Rules & Causality](03_Provisional_Ledgers/SYL_AV_LEDGER_07_WORLD_RULES_AND_CAUSALITY.md)
   - [New Findings & Subtitle-Divergence Register](03_Provisional_Ledgers/SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md)
4. **Provisional Series Synthesis (`04_Provisional_Synthesis/`, 10 Documents Complete):**
   - [Synthesis 01: Full-Series Audiovisual Analysis](04_Provisional_Synthesis/SYL_AV_SYNTHESIS_01_FULL_SERIES_AUDIOVISUAL_ANALYSIS.md)
   - [Synthesis 02: Lara–Mari Longitudinal AV Relationship Study](04_Provisional_Synthesis/SYL_AV_SYNTHESIS_02_LARA_MARI_RELATIONSHIP_STUDY.md)
   - [Synthesis 03: Audiovisual Form, Direction, Music & Performance Study](04_Provisional_Synthesis/SYL_AV_SYNTHESIS_03_AUDIOVISUAL_FORM_AND_PERFORMANCE_STUDY.md)
   - [Synthesis 04: Corpus Delta Assessment (AV Audit vs. V1 Text/Static Corpus)](04_Provisional_Synthesis/SYL_AV_SYNTHESIS_04_CORPUS_DELTA_ASSESSMENT.md)
   - [Synthesis 05: Claim-Linked Evidence-Debt Disposition (`SYL-D0001`–`D0004`)](04_Provisional_Synthesis/SYL_AV_SYNTHESIS_05_EVIDENCE_DEBT_DISPOSITION.md)
   - [Synthesis 06: Provisional Character Reconstruction Implications (No PACTRIH Grades)](04_Provisional_Synthesis/SYL_AV_SYNTHESIS_06_RECONSTRUCTION_IMPLICATIONS.md)
   - Character Monograph Supplements (`04_Provisional_Synthesis/Character_Supplements/`): [Lara](04_Provisional_Synthesis/Character_Supplements/SYL_AV_SUPP_01_LARA.md), [Mari Ōtsu](04_Provisional_Synthesis/Character_Supplements/SYL_AV_SUPP_02_MARI.md), [Rowan, Lisa & Grace](04_Provisional_Synthesis/Character_Supplements/SYL_AV_SUPP_03_ROWAN_LISA_GRACE.md), and [Supporting Ensemble](04_Provisional_Synthesis/Character_Supplements/SYL_AV_SUPP_04_SUPPORTING_ENSEMBLE.md).
5. **Repository-Ready Sanitized Handoff & Publication Envelope (envelope root):**
   - [STAGE_HANDOFF_PACKET.md](STAGE_HANDOFF_PACKET.md) — Start-here operational transfer packet (`stage_state: READY_FOR_HANDOFF`, Section 15.6 editorial check, claim transition registry, debt disposition, non-redoing rules; `published_commit: null`).
   - [PUBLICATION_MANIFEST.json](PUBLICATION_MANIFEST.json) — Complete SHA-256 cryptographic manifest comparing the private local freeze (`SHA256SUMS.txt`) against all sanitized Git-published files (zero raw media, zero subtitles, zero extraction binaries).
6. **Working Media Cache (`01_Working_Media/`):** Local GPU-encoded overlapping MP4 working segments, 1080p stills, multi-fps contact strips, and surgical lossless PCM WAVs (`6,333` files across E01–E12; strictly excluded from sanitized handoff).
