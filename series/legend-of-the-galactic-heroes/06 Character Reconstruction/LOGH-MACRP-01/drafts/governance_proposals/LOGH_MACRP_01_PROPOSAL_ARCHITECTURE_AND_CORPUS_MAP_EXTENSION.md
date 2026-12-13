---
title: "LOGH MACRP-01 governance proposal: homes for reconstruction outputs and a claim-revision route (not applied)"
artifact_id: "LOGH-MACRP-01-PROPOSAL-ARCHITECTURE-EXTENSION"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: proposal for an architecture and corpus-map extension

**This is a proposal. The run has not applied it and will not apply it.** It sets out what the owner would need to decide and change to resolve hold H2 in the run record (Section 1). Nothing here is current, and nothing here creates a home.

## 1. The gap

The project's governing architecture is `00 Frameworks/LOGH_Multi_Document_Synthesis_Architecture_v1.md` (v1.0, blob `bbe88ea80901d1ef65918d17f61ba8ac161ad320`, SHA-256 `7046ef226b5d739775e4be42aff1123b7d58f1f7bd766690bd8551b027b5f02d`). Its document map (Part III), primary-home map (Part IV) and package structure (Part X) define sixteen numbered documents and nothing else. The entrypoint's document map (`05 Final Release/00_README.md`, Section 7) mirrors them. Both are frozen with the release.

This run has drafted five kinds of output that have no home in that architecture:

| Output | Draft path in the run folder | Count |
|---|---|---|
| Per-subject reconstruction models | `drafts/models/LOGH_MACRP_01_MODEL_*.md` (full) and `LOGH_MACRP_01_COMPACT_*.md` (compact) | 21 full, 31 compact |
| Cross-character tables | `drafts/LOGH_MACRP_01_DISCRIMINATION_MATRIX.md`, `drafts/LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md`, `drafts/LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md` | 3 |
| Monograph qualification record | `drafts/LOGH_MACRP_01_MONOGRAPH_QUALIFICATION_RECORD.md` | 1 |
| Corrections to the frozen documents | `drafts/LOGH_MACRP_01_LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER.md` (48 locator, 19 attribution or characterization errata) | 1 |
| Claim dispositions against the baseline | `registers/LOGH_MACRP_01_RECONCILIATION_REGISTER.md` (95 rows, numbered R-001 to R-128 in per-section blocks) | 1 |

The reconciliation register and the occurrence register are run-record content under protocol Section 13.2 and need no project home. The other four kinds do, because:

- **Models.** Protocol Section 16 places models in "their existing canonical homes, or successors". The project has no existing model home, and a model is not a successor to any of documents 02–07: those are literary portraits and ensemble studies, while a model is derived-use operational material (protocol Section 9.3).
- **Qualification.** Protocol Section 9.4 requires a pass to record qualification outcomes "in the project's qualification home". The project has none.
- **Corrections.** Protocol Section 8.2 requires errata, claim revisions or successors that keep the original recoverable. An erratum cannot be applied in place as administrative maintenance: AGENT_ROUTING Section 8.2 permits only routing metadata that alters no claim or evidence interpretation, and a corrected locator or attribution changes the evidence a frozen claim rests on.
- **Order of acceptance.** Protocol Section 9.3 requires a new substantive interpretation to be accepted first in its canonical analytical home (ledger, claim register, reading erratum or monograph), with the model following. So a correction route is needed before any model that relies on a correction can be promoted.

**The corpus inventory and locator map** (`CORPUS_INVENTORY_AND_LOCATOR_MAP.md`, named in the entrypoint's Section 6) is not in the repository; the pre-migration Drive mirror status places it in the Drive "02 Source Audits" folder. The run used its locator scheme unchanged (`Mxx-Cyy §`, `Gxx`, `G05-*`), and the errata concern locators cited in documents 00–15, not the scheme. This proposal therefore asks for no change to the locator map. "Corpus map" below means the entrypoint's document map and reading paths.

## 2. Options

### Option B (recommended): a separate current routing record adopted by the entrypoint

The owner creates one new current routing record in the project, outside the frozen release, and the entrypoint gains one administrative pointer to it. The architecture v1.0 keeps its bytes.

- **Why recommended.** It follows AGENT_ROUTING Section 8.2's instruction to use "a separate current routing wrapper, manifest, registry record, or successor artifact" rather than altering frozen analytical content. No frozen document changes beyond one front-matter line in the entrypoint, which the owner can combine with the run registration (companion proposal, form A).
- **Cost.** Readers of the architecture alone will not see the new layer. The entrypoint pointer is what makes it discoverable.

### Option A: an architecture successor (v1.1)

The owner issues `LOGH_Multi_Document_Synthesis_Architecture_v1.1.md` with a new part for the reconstruction layer, new rows in the primary-home map and an extended package structure, and marks v1.0 superseded in the same commit (protocol Section 9.5).

- **Why not recommended.** It duplicates 2,600 lines of a frozen framework to add one layer, and makes the frozen release's paired method and architecture diverge in version.

### Option C: keep everything as run provenance

No home is created. The run's outputs remain noncurrent drafts permanently, usable as provenance only.

- **Consequence.** No model, matrix or qualification outcome ever becomes current, and the errata never reach readers of documents 00–15 except through the run folder. The project still has no qualification home.

## 3. Proposed text of the routing record (option B)

The text below is a proposal for the owner to adopt, edit or reject. It is shown in a code block so that it carries no authority here. Proposed path: `series/legend-of-the-galactic-heroes/06 Character Reconstruction/00_CHARACTER_RECONSTRUCTION_LAYER.md`.

```markdown
---
title: "Legend of the Galactic Heroes — character reconstruction layer and claim-revision route"
artifact_type: project_routing_record
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Character reconstruction layer and claim-revision route

This record extends the routing of the frozen v1 synthesis (`05 Final Release/00_README.md`)
without changing it. The architecture v1.0 remains the governing architecture for documents 00–15.

## 1. Layering

1. Japanese prose (M01–M10, G01–G05) is the evidentiary authority.
2. Documents 00–15 are the canonical analytical homes, read together with the current
   claim-revision ledger (Section 3).
3. Reconstruction models and cross-character tables are derived use. They follow accepted
   analysis and never outrank or originate it. Where a model and a frozen document disagree,
   the disagreement is resolved in the claim-revision ledger, not by the model.

## 2. Homes

| Subject | Home | Notes |
|---|---|---|
| Literary portrait and psychology of Reinhard; of Yang | 02; 03 | Unchanged. One current portrait per subject and boundary. |
| Supporting-cast and relationship analysis | 04–07 | Unchanged. |
| Operational reconstruction model of one character (states, decision rules, voice, directed relationships, limits) | `06 Character Reconstruction/models/` | One current model per subject and boundary; compact models for subjects whose evidence supports only a bounded model. |
| Cross-character discrimination, directed-relationship and Japanese register tables | `06 Character Reconstruction/` | Derived from the current models; no new claims. |
| Monograph qualification outcomes (initiation policy Section 5.5.1) | `06 Character Reconstruction/` qualification record | The project's qualification home. |
| Corrections to locators, attributions and claims in documents 00–15 | claim-revision ledger, Section 3 | Keeps every original recoverable. |
| Run provenance (receipts, findings, registers, probes, results) | the run folder named in the entrypoint's run record | Never character evidence. |

## 3. Claim-revision ledger

The ledger lists each accepted correction to documents 00–15 with: the document and section,
the claim as frozen, the correction, the verifying evidence, and the run that found it.
Readers apply it when citing a frozen document (entrypoint Section 12, step 5). The frozen
text is never edited to match it.
```

**Matching entrypoint pointer** (one front-matter line, combinable with the run registration key):

```diff
+character_reconstruction_layer: series/legend-of-the-galactic-heroes/06 Character Reconstruction/00_CHARACTER_RECONSTRUCTION_LAYER.md
```

**Artifact types at promotion.** The run's drafts use run-local types (`macrp_reconstruction_model_draft`, `macrp_erratum_register_draft`, `macrp_run_record_appendix`). At promotion the owner assigns current types consistent with the generic character-reconstruction method. This proposal does not choose them.

## 4. Promotion sequence once a route is adopted

Promotion follows acceptance. At this proposal's date the run's `accepted_subjects` list is empty; acceptance is decided at Stage 4.

1. **Adopt the route** (once): create the routing record and the entrypoint pointer in one owner-reviewed governance change.
2. **Accept corrections first** (protocol Section 9.3): move the accepted rows of the erratum register into the claim-revision ledger. Only rows graded `PRINC-GREP`, `PRINC-WINDOW` or `SPEC-2` are proposed for direct acceptance; `SPEC-1` rows need a check first.
3. **Promote accepted models**, subject by subject: copy each accepted draft to the model home with the current authority quartet. No baseline model exists, so no supersession is needed.
4. **Regenerate the cross-character tables** from the promoted models only. Two of the three tables are generated mechanically from the models, so a table must not list a subject whose model was not promoted.
5. **Adopt the qualification record** as the project's qualification home, with outcomes updated for any subject whose acceptance changed.
6. **Successor monographs.** None is proposed. Reinhard and Yang are `REASSESS_AFTER_REVISION` in the draft qualification record, whose Section 1 explains why no successor to 02 or 03 is warranted from this run.

Each step leaves the run folder unchanged; the run record stays the provenance of what was promoted.

## 5. Owner decisions requested

| ID | Decision | Run's recommendation |
|---|---|---|
| D1 | Route: option A, B or C | B |
| D2 | Path and name of the routing record and the model home | As proposed in Section 3, or the owner's choice |
| D3 | Whether compact models are promoted as current bounded models or kept as provenance | Promote only those whose subject is accepted at Stage 4 |
| D4 | Whether the claim-revision ledger accepts `SPEC-1` errata without a further check | No |
| D5 | Whether the draft qualification record becomes the project's qualification home | Yes, after Stage 4 review |

## 6. What this proposal does not do

- It edits no frozen document, registry, generated index or repository control.
- It creates no current artifact and no competing authority; the proposed routing record exists only as text in this draft.
- It assigns and predicts no reconstruction capability grade.
- It admits no source and reopens no sequential analysis.

## 7. Owner decisions (2026-12-06) and how they are applied

Added in tranche 9. The owner decided D1–D5 in the session executing this run, replying to a recap of this proposal. Sections 1–6 above are left as written. Where they recommend something the owner decided otherwise, this section governs.

| ID | Owner's decision | How it is applied |
|---|---|---|
| D1 | "I choose Option A, 1.1 architecture" | Route A. The draft successor is `LOGH_Multi_Document_Synthesis_Architecture_v1.1_DRAFT.md` in this folder. Apart from its front matter, and one relative link rebased so that it resolves from the draft's folder, it is v1.0's text, byte for byte, with targeted additions: a version note, four rows in Part IV, the project layer in Part X, Part XII (the layer and the claim-revision route) and Part XIII (the extension rule and revision history). It is `draft_noncurrent`. The option B routing record in Section 3 is not used; its content is carried into Part XII. |
| D2 | "I go with your proposal" | The model home is `06 Character Reconstruction/models/`, and the tables and the qualification record go in `06 Character Reconstruction/`, as proposed. Route A has no separate routing record, so the claim-revision ledger needs its own file. The draft puts it at `03 Evidence and Crosswalk/LOGH_CLAIM_REVISION_LEDGER.md`, beside documents 14 and 15, because the ledger corrects documents 00–15 for every reader, not only for reconstruction. The owner may move it when reviewing the draft. |
| D3 | "Promote every model" | Every model is eligible for promotion, full and compact alike; none is kept back as provenance because of its kind. Each is promoted once its subject is accepted. See the protocol limit below. |
| D4 | "No. Check them first." | The 27 rows that rest on one specialist, and the single-specialist parts of LE-36 and AE-15, are checked in the Japanese text before any of them enters the ledger. The check and its results are in run record Section 13. |
| D5 | "Yes, after it is updated for the acceptance results" | The qualification record becomes the project's qualification home once it is updated for the acceptance results, including those of U6. |

**D3 and the protocol.** The MACRP protocol lets a subject's drafts be promoted only once the subject is accepted. Section 12.2 says "A subject with an unmet item keeps its drafts noncurrent", and Section 9.2 says the same of drafts generally. The run follows that policy and cannot change it. So a subject that is still not accepted after U6 keeps its drafts noncurrent. Promoting it anyway would need either an owner amendment to the protocol, made as a separate governance change outside this run, or a new owner decision.

**Landed (recorded in tranche 18).** The change described below was made outside this branch, as commit `c881ce40387a9bf722c9c9b5c44b1c0f06a9e836` (pull request 864, merged to `main` on 2026-12-11, UTC). It includes the optional entrypoint pointer. The promotion sequence after it has not started.

**The route A promotion change.** This is for the owner, or an agent the owner authorizes. It is not a commit on the run's branch (protocol Section 9.5). One owner-reviewed governance change does the following in a single commit:
1. Adds `00 Frameworks/LOGH_Multi_Document_Synthesis_Architecture_v1.1.md`. Its body is the draft's body, with the Part V link to Document 10 restored to v1.0's form (`../04 Specialist Synthesis/…`). Its front matter has `status: canonical`, `supersedes` listing the v1.0 path, `superseded_by: []` and `do_not_use_as_current_authority: false`, and drops the draft-only keys (`artifact_type`, `do_not_use_as_literary_evidence`, `macrp_run_id`, `draft_note`).
2. Changes only the front matter of v1.0: `status: superseded`, `superseded_by` listing the v1.1 path, and `do_not_use_as_current_authority: true` (AGENT_ROUTING Section 8.2).
   - v1.0 is not byte-locked. The release's checksum sidecar records the release ZIP, not this file, and a recorded hash is not a lock (protocol Section 9.5).
3. Optionally, because the entrypoint's document map is frozen, adds one front-matter pointer to the entrypoint: `governing_architecture: series/legend-of-the-galactic-heroes/00 Frameworks/LOGH_Multi_Document_Synthesis_Architecture_v1.1.md`.

The promotion sequence in Section 4 then follows, in order: the claim-revision ledger with the accepted corrections; the models of accepted subjects; the tables regenerated from the promoted models; and the qualification record.
