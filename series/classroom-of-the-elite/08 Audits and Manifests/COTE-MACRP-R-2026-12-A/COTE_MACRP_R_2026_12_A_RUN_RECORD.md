---
title: Classroom of the Elite MACRP run COTE-MACRP-R-2026-12-A
artifact_id: COTE-MACRP-R-2026-12-A
artifact_type: macrp_run_record
series: Classroom of the Elite
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_protocol_version: "1.1"
---

# Classroom of the Elite MACRP run COTE-MACRP-R-2026-12-A

## 1. Start here

**Current stage and state:** 3 Independent findings and portrait drafting / IN_PROGRESS

**Next authorized action:** finish the drafts, independent reviews and sealed-probe validation, then promote accepted portraits. Drafts are held outside the repository until reviewed.

**Open blockers and holds:** none.

```yaml
macrp_run:
  run_id: COTE-MACRP-R-2026-12-A
  modes: {all_subjects: MACRP-R, named_deficiencies_found_by_validation: MACRP-T}
  pass_state: active
  accepted_subjects: []
  next_stage: independent findings
  project_root: series/classroom-of-the-elite
  canonical_entrypoint: series/classroom-of-the-elite/COTE_CURRENT_STATE_AND_CORPUS_MAP.md
  governing_method: 00 Frameworks and Methods/COTE_Y3_ANALYTICAL_METHOD_V2.md
  governing_architecture: 00 Frameworks and Methods/COTE_MACRP_INTEGRATION_AND_RECONSTRUCTION_CONTRACT_V1.md
  reconstruction_method: 00 Frameworks and Methods/COTE_BEHAVIORAL_RECONSTRUCTION_PROTOCOL_THROUGH_Y2.md
  baseline_commit: 45642414b07ceb59f5589574c2fbaf844e2caae2
  publication_branch: series/classroom-of-the-elite
  pull_request: null
  last_audited_head: null
```

## 2. Authorization and scope

| Item | Value |
|---|---|
| Owner instruction | 2026-12-22 execution brief, "Y3V05 Analytical Extension, Architecture Modernization, and MACRP-R Character Reconstruction". It authorizes architecture amendment, a frozen Y3V04 forecast, the Y3V05 reading, MACRP-R with bounded MACRP-T escalation, monographs, models, validation and publication for review |
| Configure or execute | Execute |
| Subjects | Selection rule: every character the eligibility review records as qualified |
| States | `@Y1`, `@Y2`, `@Y3V04`, `@Y3V05` |
| Source boundary | Admitted Japanese corpus through Y3V04 at baseline. Y3V05 entered only through its own sequential reading and is an unintegrated delta until that reading is on `main` |
| Workstreams | All twelve |
| Write paths | `00 Frameworks and Methods/` (one new amendment), `04 Year 3 Rolling Second Pass/` (new Y3V05 successors), `05 Character Monographs/`, `06 Character Reconstruction/`, this directory and the entrypoint |
| Stop conditions | Protocol Section 15; the owner's standing pause at 95 percent of weekly model usage |

MACRP-F is outside this authorization.

## 3. Baseline and eligibility

**Baseline:** `45642414b07ceb59f5589574c2fbaf844e2caae2`. The character layer at baseline has rolling ledgers and specialist syntheses, no monograph, no operational model and no qualification record.

**Eligibility outcome:** `ELIGIBLE`. The registry row is `PRESENT_VERIFIED`; the method and architecture are canonical; the admitted boundary is recorded with source hashes; substantial distributed character analysis exists; no other active owner holds a target artifact; independent contexts, Japanese text access and still-image inspection are available.

**Diagnosis:** see the [gap analysis](COTE_ARCHITECTURE_GAP_ANALYSIS_MACRP_2026-12-22.md). The principal limitations are evidence extracted but not integrated at the person level, and missing operational artifacts. Both call for MACRP-R.

## 4. Participants so far

| Role | Context | Material inspected | Latent knowledge |
|---|---|---|---|
| Coordinator and integrator | Main session | Governance, COTE methods, corpus maps, Y3V04 audits; no Y3V05 content | Recognized the work; no recall after Y3V04 |
| Forecasters 1 and 2 | Two separate packet-only contexts | The Y3V04 packet described in the [prediction register](../../06%20Character%20Reconstruction/Prospective%20Validation/COTE_PREDICTION_REGISTER_Y3V05_FROM_Y3V04.md) | Recognized the work; no recall after Y3V04 |
| Architecture reviewer | Separate context | Governance and COTE architecture | Not material to its task |

## 5. Checkpoints

| Stage | State | Next action |
|---|---|---|
| 1 Configuration, amendment and forecast freeze | COMPLETE | Commit `b9391c6adc72339a0b5961ce4ae000646668a673`, pushed before Y3V05 was opened |
| 2 Separate Y3V05 sequential reading | COMPLETE_LOCALLY | [Delivery audit](../../04%20Year%203%20Rolling%20Second%20Pass/00%20Corpus%20Administration/COTE_Y3_V05_DELIVERY_AUDIT.md); an unintegrated delta until merged |
| 3 Eligibility and drafting | IN_PROGRESS | 85 characters assessed: 49 qualified, 36 deferred |
