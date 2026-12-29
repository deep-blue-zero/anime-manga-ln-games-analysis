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

**Current stage and state:** 6 Validation and acceptance / COMPLETE_LOCALLY, awaiting repository review

**Next authorized action:** review and merge the pull request. After that, only the next authorized volume or an item of the [open evidence queue](COTE_MACRP_T_TARGETED_EVIDENCE_RECORD.md) reopens this work.

**Open blockers and holds:** none.

```yaml
macrp_run:
  run_id: COTE-MACRP-R-2026-12-A
  modes: {all_subjects: MACRP-R, named_deficiencies_found_by_validation: MACRP-T}
  pass_state: active
  accepted_subjects: all 49 characters recorded COMPLETE_AT_BOUNDARY in 05 Character Monographs/COTE_CHARACTER_MONOGRAPH_INDEX.md
  next_stage: repository review
  project_root: series/classroom-of-the-elite
  canonical_entrypoint: series/classroom-of-the-elite/COTE_CURRENT_STATE_AND_CORPUS_MAP.md
  governing_method: 00 Frameworks and Methods/COTE_Y3_ANALYTICAL_METHOD_V2.md
  governing_architecture: 00 Frameworks and Methods/COTE_MACRP_INTEGRATION_AND_RECONSTRUCTION_CONTRACT_V1.md
  reconstruction_method: 00 Frameworks and Methods/COTE_BEHAVIORAL_RECONSTRUCTION_PROTOCOL_THROUGH_Y2.md
  baseline_commit: 45642414b07ceb59f5589574c2fbaf844e2caae2
  publication_branch: series/classroom-of-the-elite
  pull_request: 1053
  last_audited_head: null
```

## 2. Authorization and scope

| Item | Value |
|---|---|
| Owner instruction | 2026-12-22 execution brief, "Y3V05 Analytical Extension, Architecture Modernization, and MACRP-R Character Reconstruction". It authorizes architecture amendment, a frozen Y3V04 forecast, the Y3V05 reading, MACRP-R with bounded MACRP-T escalation, monographs, models, validation and publication for review |
| Configure or execute | Execute |
| Subjects | Selection rule: every character the eligibility review records as qualified |
| States | `@Y1`, `@Y2`, `@Y3V04`, `@Y3V05` |
| Source boundary | Admitted Japanese corpus through Y3V04 at baseline. Y3V05 entered only through its own sequential reading, which reached `main` on 2026-12-23 (UTC) |
| Workstreams | All twelve |
| Write paths | `00 Frameworks and Methods/` (one new amendment), `04 Year 3 Rolling Second Pass/` (new Y3V05 successors), `05 Character Monographs/`, `06 Character Reconstruction/`, this directory and the entrypoint |
| Stop conditions | Protocol Section 15; the owner's standing pause at 95 percent of weekly model usage |

MACRP-F is outside this authorization.

## 3. Baseline and eligibility

**Baseline:** `45642414b07ceb59f5589574c2fbaf844e2caae2`. The character layer at baseline has rolling ledgers and specialist syntheses, no monograph, no operational model and no qualification record.

**Eligibility outcome:** `ELIGIBLE`. The registry row is `PRESENT_VERIFIED`; the method and architecture are canonical; the admitted boundary is recorded with source hashes; substantial distributed character analysis exists; no other active owner holds a target artifact; independent contexts, Japanese text access and still-image inspection are available.

**Diagnosis:** see the [gap analysis](COTE_ARCHITECTURE_GAP_ANALYSIS_MACRP_2026-12-22.md). The principal limitations are evidence extracted but not integrated at the person level, and missing operational artifacts. Both call for MACRP-R.

## 4. Participants

| Role | Context | Material inspected | Latent knowledge |
|---|---|---|---|
| Coordinator and integrator | Main session | Governance, COTE methods, corpus maps, Y3V04 audits; no Y3V05 content before the forecast freeze (`b9391c6a`). *Update, 2026-12-22, after the reading:* inspected the disputed passages and six images of Volume 5 listed in the [delivery audit](../../04%20Year%203%20Rolling%20Second%20Pass/00%20Corpus%20Administration/COTE_Y3_V05_DELIVERY_AUDIT.md), and later single passages to check corrections. Wrote and scored no test question | Recognized the work; no recall after Y3V04 |
| Forecasters 1 and 2 | Two separate packet-only contexts | The Y3V04 packet described in the [prediction register](../../06%20Character%20Reconstruction/Prospective%20Validation/COTE_PREDICTION_REGISTER_Y3V05_FROM_Y3V04.md) | Recognized the work; no recall after Y3V04 |
| Architecture reviewer | Separate context | Governance and COTE architecture | Not material to its task |
| Y3V05 readers, ledger writers, adjudicator and acceptance reviewer | Separate contexts, listed in the [adjudication](../COTE-Y3V05-READING-TRANSACTION/COTE_Y3_V05_ADJUDICATION.md) | The complete Japanese volume or their assigned parts | Not shown the forecasts |
| Eligibility reviewer | Separate context | Corpus through Y3V04, then Y3V05 | Cannot be excluded |
| Portrait and model authors | One to three characters per context | Japanese passages through Y3V05, with the evidence router as a map | Cannot be excluded |
| Portrait reviewers (Reviewer B) | Contexts that wrote none of the documents they reviewed | Portrait alone, then source | Cannot be excluded |
| Rule auditors (Reviewer A) | Ten contexts, no access to the first reviews or test results | Model and source | Cannot be excluded |
| Question designer, readers and judges | Separate contexts, none of them an author | See the [validation record](COTE_CHARACTER_VALIDATION_RECORD.md) | Cannot be excluded; measured with an unaided reader |
| Targeted evidence checker | Separate context | 71 disputed points against the source | Cannot be excluded |
| Prepublication auditor | Separate context that wrote none of the release | The assembled release, six portraits read whole, four models read whole, all locators by script | Cannot be excluded |

## 5. Checkpoints

| Stage | State | Next action |
|---|---|---|
| 1 Configuration, amendment and forecast freeze | COMPLETE | Commit `b9391c6adc72339a0b5961ce4ae000646668a673`, pushed before Y3V05 was opened |
| 2 Separate Y3V05 sequential reading | COMPLETE, on `main` | [Delivery audit](../../04%20Year%203%20Rolling%20Second%20Pass/00%20Corpus%20Administration/COTE_Y3_V05_DELIVERY_AUDIT.md). Merged as `c5a3916c` through [pull request 1050](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1050), which the repository's CI steward opened. Its review findings are answered in the follow-up |
| 3 Eligibility and drafting | COMPLETE | 85 characters assessed: 49 qualified, 36 deferred |
| 4 Independent review | COMPLETE | [Reviews](Character%20Reviews/) of all 49, corrections applied |
| 5 Sealed test, rule audit and earlier-point test | COMPLETE | [Validation record](COTE_CHARACTER_VALIDATION_RECORD.md), [rule audits](Rule%20Audits/) |
| 6 Targeted evidence (MACRP-T) | COMPLETE for the queue; open items listed | [Targeted evidence record](COTE_MACRP_T_TARGETED_EVIDENCE_RECORD.md) |
| 7 Prepublication audit | COMPLETE | 32 findings, none blocking; accepted and applied, except two where the audit was already met or the date proved right on rereading. 43 portraits had only mechanical checks in this audit |
| 8 Publication | COMPLETE, on `main` | [Pull request 1053](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1053), merged as `ab318658` |
| 9 Correction of the Ayanokōji Kiyotaka model | IN_REVIEW | [Version 1.1](../../06%20Character%20Reconstruction/Operational%20Models/COTE_CHAR_MODEL_AYANOKOJI_KIYOTAKA_THROUGH_Y3V05_V1_1.md) replaces 1.0 at the same boundary after its citations were checked wording by wording; its change table lists every correction, and the [check by a non-author](Character%20Reviews/REVIEW_AYANOKOJI_KIYOTAKA_MODEL_V1_1.md) is beside the first review. The sealed questions have not been rerun on it. The other 48 models have not had this check |
