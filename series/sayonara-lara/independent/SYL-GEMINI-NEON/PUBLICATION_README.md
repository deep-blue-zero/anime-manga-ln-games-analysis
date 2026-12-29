---
title: "Sayonara Lara — SYL-GEMINI-NEON Independent Provisional Audiovisual Audit Publication Envelope"
artifact_id: SYL_GEMINI_NEON_PUBLICATION_README
artifact_type: publication_provenance_readme
series: sayonara-lara
run_id: SYL-GEMINI-NEON
source_boundary: "Japanese-language TV anime Sayonara Lara (さよならララ) E01–E12 (17,281.455 s, 100% full-episode continuous AV + lossless FLAC + untouched ABEMA JA CC SRT)"
git_basis_commit: "0b4946733f1fafdf009e85b3d6b41b48ed8df615"
published_branch_base: "6fb706ee3b5abb885409de0768e2ded7cde8b517"
version: "1.0-SYL-GEMINI-NEON"
status: draft_noncurrent
authority_generation: SYL-GEMINI-NEON
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
created: "2026-12-16"
---

# *Sayonara Lara* (`さよならララ`) — `SYL-GEMINI-NEON` Independent Provisional Audiovisual Audit Envelope

> **Noncurrent Provisional Authority Notice (`draft_noncurrent`):** Every artifact staged inside `series/sayonara-lara/independent/SYL-GEMINI-NEON/` is an independent provisional audiovisual audit candidate produced by Gemini Neon (`Extra High`) and its five-agent blind verification topology across Episodes `E01`–`E12`. Every Markdown file carries the complete noncurrent authority quartet (`status: draft_noncurrent`, `supersedes: []`, `superseded_by: []`, `do_not_use_as_current_authority: true`, `do_not_use_as_literary_evidence: true`). All canonical `V1_JP_AUDITED` files under `series/sayonara-lara/` (`CURRENT_STATE_AND_CORPUS_MAP.md`, `00_Method/` through `90_Legacy_and_Superseded/`, and `.repository/series-registry.json`) remain completely untouched byte-for-byte pending authorized comparative adjudication and repository reconciliation.

## 1. Envelope Layout (`102` Sanitized Text/JSON Files — Zero Raw Media, Zero Subtitles, Zero Binaries)

- **Start-Here & Operational Transfer (`4`):**
  - [PUBLICATION_README.md](PUBLICATION_README.md) — This noncurrent envelope provenance notice.
  - [PUBLICATION_MANIFEST.json](PUBLICATION_MANIFEST.json) — Complete SHA-256 mapping comparing the untouched local private freeze against every public-Git normalized file.
  - [STAGE_HANDOFF_PACKET.md](STAGE_HANDOFF_PACKET.md) — Contract v1.2 transfer packet (`stage_state: READY_FOR_HANDOFF`, coverage matrix, Section 15.6 Name-and-Reference Editorial Check, claim revision & debt disposition summary).
  - [MASTER_AUDIT_INDEX.md](MASTER_AUDIT_INDEX.md) — Complete workspace navigation map.
- **Governance, Capability & Cryptographic Baselines (`00_Governance_and_Capability/`, `5`):**
  - [AUDIT_EXECUTION_MANIFEST.md](00_Governance_and_Capability/AUDIT_EXECUTION_MANIFEST.md), [CAPABILITY_AND_CALIBRATION_RECEIPT.md](00_Governance_and_Capability/CAPABILITY_AND_CALIBRATION_RECEIPT.md), [PROGRESS_AND_RECOVERY_CHECKPOINT.md](00_Governance_and_Capability/PROGRESS_AND_RECOVERY_CHECKPOINT.md), [source_inventory_verified.json](00_Governance_and_Capability/source_inventory_verified.json), and [timestamp_calibration_baseline.json](00_Governance_and_Capability/timestamp_calibration_baseline.json).
- **Episode Audiovisual Audits & Checkpoints (`02_Episode_Audits/`, `75`):**
  - `E01/` through `E12/` (`72` files): `12` integrated episode audits (`SYL_AV_E01`–`E12_AUDIT.md`), `12` frozen Principal logs, `36` blind Specialist A/B/C frozen reports, and `12` two-phase Independent Critical Reviews.
  - `CHECKPOINTS/` (`3` files): Cumulative longitudinal reconciliation checkpoints at `E04`, `E08`, and `E12`.
- **Synchronized Longitudinal Ledgers (`03_Provisional_Ledgers/`, `8`):**
  - Seven longitudinal AV ledgers (`Observation/Coverage`, `Character State`, `Language & Vocal Performance`, `Relationship Trajectories`, `Form/Motifs/Music`, `Claims & Revisions`, `World Rules & Causality`) plus the `New Findings & Subtitle Divergence Register` (`849` coded rows: `100` `NF-*` + `80` `SD-*`).
- **Full-Series Provisional Synthesis Package (`04_Provisional_Synthesis/`, `10`):**
  - `6` synthesis studies (`01` Full-Series AV Analysis, `02` Lara–Mari Longitudinal Relationship Study, `03` Form & Performance Study, `04` Corpus Delta Assessment, `05` Evidence-Debt Disposition, `06` Provisional Reconstruction Implications — zero PACTRIH scores published).
  - `Character_Supplements/` (`4` files): AV-informed supplements for `Lara`, `Mari Ōtsu`, `Rowan / Lisa / Grace`, and the `Supporting Ensemble`.

## 2. Recorded Mechanical Public-Git Normalizations

The private local audit freeze was left completely untouched on local storage. Four strictly mechanical, non-substantive transformations were applied to produce public-safe Git files (every original-vs.-published SHA-256 digest is recorded in [PUBLICATION_MANIFEST.json](PUBLICATION_MANIFEST.json)):

1. **Public-Safe Path Sanitization:** Replaced all local absolute Windows paths and file-scheme local URIs with relative POSIX paths (for internal envelope links) or logical archive placeholders (`[external-primary-source-root]`, `[external-av-audit-workspace]`, `[repository-root]`), yielding `0` `PUBLICATION_PATTERNS` or `SECRET_PATTERNS` hits.
2. **Uniform `draft_noncurrent` Authority Quartet:** Standardized every staged Markdown document to carry byte-0 YAML frontmatter with `status: draft_noncurrent`, `supersedes: []`, `superseded_by: []`, `do_not_use_as_current_authority: true`, and `do_not_use_as_literary_evidence: true` so no draft can act as current canonical or character-discovery authority.
3. **Encoding & Whitespace Hygiene:** Normalized UTF-8 without BOM, LF (`\n`) line endings, stripped trailing spaces, and terminated every file with a single final newline.
4. **Exclusion of Non-Git Artifacts:** Strictly excluded all primary-source media, complete subtitle corpora, `01_Working_Media/` GPU segments/stills/strips/WAVs (`6,333` files), and extraction binaries.
