---
title: "Re:Creators — RC-GEMINI-NEON Independent Provisional Publication Envelope"
artifact_id: RC_GEMINI_NEON_PUBLICATION_README
artifact_type: publication_provenance_readme
series: re-creators
run_id: RC-GEMINI-NEON
source_boundary: "RC-BD-ENC01 E01-E22 (Full 22-Episode Admitted Sequence)"
git_basis_commit: "f0aed5a293686257a0773fbf2c09a249b73cd7de"
version: "1.0-RC-GEMINI-NEON"
status: draft_noncurrent
authority_generation: RC-GEMINI-NEON
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
prior_knowledge_status: PRIOR_KNOWLEDGE_QUARANTINED
created: 2026-12-11
---

# Re:Creators (`レクリエイターズ`) — `RC-GEMINI-NEON` Independent Provisional Publication Envelope

> **Noncurrent Provisional Authority Notice (`draft_noncurrent`):** Every artifact in `series/re-creators/independent/RC-GEMINI-NEON/` is an independent provisional analytical candidate produced under run **`RC-GEMINI-NEON`** (`RC-BD-ENC01 E01–E22`, canonical Git basis `f0aed5a293686257a0773fbf2c09a249b73cd7de`) and published strictly with **`status: draft_noncurrent`**, **`do_not_use_as_current_authority: true`**, **`do_not_use_as_literary_evidence: true`**, and **`PRIOR_KNOWLEDGE_QUARANTINED`** pending comparative evaluation. All six `RC-INITIAL` foundation documents in `series/re-creators/` (`RC_ANALYTICAL_METHOD.md`, `RC_SYNTHESIS_ARCHITECTURE.md`, `RC_SOURCE_REGISTER.md`, `RC_CHARACTER_AND_WORLD_LEDGER.md`, `RC_EVIDENCE_AND_CLAIM_LEDGER.md`, `RC_AV_EXECUTION_AND_RECONCILIATION_PLAN.md`) remain completely untouched.

## 1. Envelope Contents (`106` Files Total)

- **Run Entrypoint & Independent Ledgers (`5`):**
  - [RC_GEMINI_NEON_CURRENT_STATE_AND_CORPUS_MAP.md](RC_GEMINI_NEON_CURRENT_STATE_AND_CORPUS_MAP.md)
  - [RC_SOURCE_REGISTER.md](RC_SOURCE_REGISTER.md)
  - [RC_CHARACTER_AND_WORLD_LEDGER.md](RC_CHARACTER_AND_WORLD_LEDGER.md) (`36` `RC-CHAR`, `256` `RC-STATE`, `269` `RC-REL`, `126` `RC-WORLD`, `163` `RC-KNOW`, `§6` Terminal Qualification: `22` `COMPLETE_AT_BOUNDARY`, `14` `DEFERRED_EVIDENCE`)
  - [RC_EVIDENCE_AND_CLAIM_LEDGER.md](RC_EVIDENCE_AND_CLAIM_LEDGER.md) (`253` `RC-EV`, `238` `RC-CL`, `109` `RC-FC` -> `71/71` terminal `E22` adjudications: `37` `STRENGTHEN`, `25` `REVISE`, `9` `OPEN`)
  - [RC_AV_EXECUTION_AND_RECONCILIATION_PLAN.md](RC_AV_EXECUTION_AND_RECONCILIATION_PLAN.md)
- **Sequential Episode Corpus (`44`):** `22/22` episode deep readings (`02 Sequential Readings/RC_E01_DEEP_READING.md` through `RC_E22_DEEP_READING.md`) and `22/22` atomic transaction checkpoints (`checkpoints/RC_E01_TRANSACTION.md` through `RC_E22_TRANSACTION.md`).
- **Post-`E22` Character Monographs (`22`):** `22/22` fresh-context standalone portraits under `03 Character Analyses/` (`22/22` Source Fidelity `PASS`; `13` Usability `PASS`, `9` Usability `PASS_WITH_MINOR_NOTES`).
- **Post-`E22` Specialist Syntheses (`4`):** `4/4` fresh-context specialist studies under `04 Specialist Syntheses/` (`4/4` Usability `PASS` & Source Fidelity `PASS`).
- **Flagship Integrated Full-Series Synthesis (`1`):** [RC_FULL_SERIES_INTEGRATED_SYNTHESIS_E22.md](05%20Integrated%20Synthesis/RC_FULL_SERIES_INTEGRATED_SYNTHESIS_E22.md) (Usability **`PASS`**, Source Fidelity **`PASS`**, `521/521` reconciled index IDs).
- **Independent Dual-Finding Reviews (`27`):** All `27` Initiation §5.5.1 independent review reports (`audits/post_e22_reviews/REVIEW_*.md`).
- **Publication Provenance & Hashed Manifest (`3`):** This README, [RC_GEMINI_NEON_ARTIFACT_MANIFEST.md](RC_GEMINI_NEON_ARTIFACT_MANIFEST.md), and [PUBLICATION_MANIFEST.json](PUBLICATION_MANIFEST.json).

## 2. Recorded Technical Publication Normalizations

Consistent with repository publication-safety rules and the analytical handoff contract, the original local freeze (`H`-drive private run copy) was left untouched and **strictly mechanical, non-substantive public-Git normalizations** were applied to `60` of the `103` staged deliverables (`43` files remain byte-identical to the private freeze), with every original-vs-published SHA-256 pair recorded in [PUBLICATION_MANIFEST.json](PUBLICATION_MANIFEST.json):

1. **Public-Safe Path Sanitization:** Replaced all local absolute Windows paths (`private-freeze/...` and `[external-primary-source-archive]`) with repository-relative POSIX paths or logical external-archive placeholders (`0` `PUBLICATION_PATTERNS` or `SECRET_PATTERNS` hits).
2. **Line Endings & Encoding:** Normalized CRLF (`\r\n`) to LF (`\n`) and ensured UTF-8 without BOM across all staged files.
3. **Complete `draft_noncurrent` Authority Quartet:** Added missing empty `supersedes: []` / `superseded_by: []` fields and standardized `do_not_use_as_literary_evidence: true` on the `5` earliest `E01`–`E03` sequential files so all `106/106` Markdown artifacts carry the complete valid `draft_noncurrent` quartet.
4. **Relative Link Relocation:** Adjusted relative Markdown links inside the independent candidate lane (`../../RC_ANALYTICAL_METHOD.md`, `../../../../governance/...`, `audits/post_e22_reviews/...`) so every internal link resolves cleanly in Git without altering any analytical wording, evidence record, or locator.
