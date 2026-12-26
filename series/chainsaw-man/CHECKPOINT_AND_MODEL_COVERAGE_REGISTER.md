---
title: "Chainsaw Man — Checkpoint and Model Coverage Register"
artifact_id: CM_CHECKPOINT_REGISTER
artifact_type: checkpoint_model_coverage_register
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "C0/C1 gate acceptance, verified capability/topology configuration, and active CM-RUN-20261226-V01-V24 tracking; zero narrative units closed yet"
source_boundary: "Byte-verified Japanese main manga V01–V24 (CM-WV-0001 to CM-WV-0024); narrative admission opens sequentially at V01"
created: 2026-11-07
last_updated: 2026-12-26
---

# Checkpoint and model coverage register

## Responsibility and schemas

This register separates actual source closure, longitudinal reconciliation, synthesis readiness and independently assessed model scope. No run, frontier, checkpoint, subject model or readiness grade exists.

| Record / key | Required fields |
|---|---|
| Transaction `CM-TX-nnnn` | Actual authorization; unit/witness; entry/exit frontier; full reading; all five register deltas or scoped no-change; coverage/retrieval/modality debt; name/reference sample/findings; reviewer; next authorized operation |
| Checkpoint `CM-CP-nn` | Authorized tranche; full files/digests/authority; frozen states/claims/forecasts; complete reconciliation; conflicts; role gaps; remaining limits |
| Dependency `CM-DEP-nnnn` | Upstream witness/evidence/claim/state; downstream study/model/synthesis; trigger; required review/owner; OPEN/RESOLVED_WITH_ROUTE/ACCEPTED_LIMITATION and evidence |
| Role gap `CM-RG-nnnn` | Analytical responsibility; actual time/context/ordinary/relationship/language/form coverage; missing evidence; effect; targeted return or specialist; justified no-specialist alternative; acceptance criterion. A character-qualification record also gives stable subject identity; assessment frontier; outcome; source grounds and largest gaps; reassessment trigger; monograph path once a real document exists; separate self-containment and fidelity review references |
| Model coverage `CM-MC-nnnn` | Source-established subject@witness/frontier/state; twelve architecture dimensions and six scenarios; evidence channels; missing/contrary evidence; exclusions; confidence/evidence-distance/abstention limits; prospective holdout/exposure; independent evaluator disposition |
| Handoff `CM-HO-nnnn` | Base snapshot; complete inputs/outputs/digests; authority; source/knowledge/admission boundary; owners; full transfer receipt; returned changes/evidence; base-candidate-current drift; acceptance/remaining obligations |
| Gate `CM-GR-nnnn` | C0–C12; exact input boundary; evidence and reviewer/independence; defects; pass/hold/bounded acceptance; next permitted operation |

## Operational model obligation

Future model artifacts must contain conditional trigger/stakes/state → response-family rules, inhibitors, exceptions, rivals, falsifiers and evidence routes. Separate disposition from temporary condition; trace appraisal → decision → recipient-conditioned speech/graphic expression. Each projection states confidence, distance from observed contexts and an abstention or multiple-response rule. This descriptive schema is not a model itself.

Freeze true held-out predictions before source exposure. Independent evaluators compare outcomes with diagnostic baselines, decoys or controls where appropriate, preserving opportunity denominators and confounds. Exposed work is RETROSPECTIVE_CONSISTENCY_TEST. Synthetic outputs cannot become canonical evidence. Monographs and global readiness registries have distinct owners/responsibilities.

## Closeout and full-output handoff

`CM-TX` carries the [independent reading receipt](CM_SYNTHESIS_ARCHITECTURE.md#independent-source-reading). Record each person's assignment, independent context, actual exposure, inspected material and precise locators. Preserve the material observations, rival explanations, counterexamples, challenges and remaining debts, with the principal's grounds for adopting, qualifying, rejecting or leaving each finding open. Link the full argument and any affected claim revisions. Record observed settings only when known.

Accept complete readings and synchronized registers atomically. Verify page coverage, retrieval, prospective boundaries, state/relationship specificity, ordinary controls, language/form reasoning and bounded name/reference review. Missing required evidence remains a hold.

An authorized run sets actual checkpoint cadence; the architecture's four-volume proposal is not authorization or an arc claim. Freeze full inputs and complete state histories. A checkpoint summary cannot replace extensive earlier arguments.

Follow the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md): transfer complete files, inspect them, and compare base/candidate/current before mutation. Check for lost counterevidence, causal steps, language ambiguity and ordinary-life detail. One owner updates this register; parallel specialists own distinct artifacts against frozen inputs.

## Current gates

| Gate | State | Separate completion criterion |
|---|---|---|
| C0 foundation | **ACCEPTED (2026-12-26, `CM-GR-0001`)** | Independent review confirmed all sixteen initiation duties, synopsis & monograph contracts, topology §4.1 setup, and five operational registers; no rebuild required |
| C1 admission | **PASSED / OPEN (2026-12-26, `CM-GR-0002`)** | 24 witnesses byte/CRC/spine locked (`CM-WV-0001`–`CM-WV-0024`), `STILL_IMAGE` verified across four isolated `Gemini Neon (XHigh)` subagent contexts, owner `continuous_sequential` authorization `V01`–`V24` recorded (`CM-RUN-20261226-V01-V24`), `SEQUENTIAL_ANALYSIS_LOCK = OPEN` |
| C2 sequential | IN_PROGRESS (0/24 closed; next `V01`) | Full inspected page/reading transactions (`V01`–`V24`) |
| C3 longitudinal | NOT_STARTED (cadence `<= 4` volumes, shortened on evidence triggers) | State/knowledge/relationship/causal/form reconciliation (`checkpoints/CM_CPnn.md`) |
| C4 claims | NOT_STARTED | Retrieval, counterreadings and propagated revisions |
| C5 role readiness | NOT_STARTED | Context and specialist gap audit (`CM-RG` / `CM-MC`) |
| C6 specialists | NOT_STARTED | Complete scoped prose and evidence |
| C7 convergence | NOT_STARTED | Conflicts/dependencies addressed; justified no-specialist path if applicable |
| C8 synthesis readiness | NOT_STARTED | Full adequate inputs and stable scope |
| C9 synthesis acceptance | NOT_STARTED | Sustained integrated argument |
| C10 reconstruction | NOT_ASSESSED | Independent exposure-controlled evaluation |
| C11 final validation | NOT_ASSESSED | Actual-file routes/authority/depth/name-reference checks |
| C12 release/freeze | NOT_ASSESSED | Defined immutable set, limits, routes and integration acceptance |

## Gate records (`CM-GR`)

| Gate ID | Gate | Input boundary | Evidence & independence | Defects / limits | Disposition | Next permitted operation |
|---|---|---|---|---|---|---|
| CM-GR-0001 | C0 Foundation | `CM_ANALYTICAL_METHOD.md` v1.2, `CM_SYNTHESIS_ARCHITECTURE.md` v1.2, `CURRENT_STATE_AND_CORPUS_MAP.md` v1.1, all 5 day-one registers, `.repository/series-registry.json` | Reviewed all 16 duties (5.1–5.16), front-of-reading synopsis contract (§5.3), self-contained character monograph standard (§5.5.1), topology §4.1 multi-agent reading contract, and handoff contract §15 (v1.6: third-person academic prose, parenthetical English glosses for Japanese quotes, verified §15.2 Japanese name readings) against live `main`. | Zero structural defects; existing method and architecture retained verbatim without rebuild. | **PASSED** | C1 admission verification |
| CM-GR-0002 | C1 Admission / Run Unlock | Live `CM-WV-0001`–`CM-WV-0024` (`1,549,479,064` B, `4,714` spine imgs), owner-authorized bounded `continuous_sequential` assignment (`V01`–`V24`, `confirmation_between_units: false`), `CM-WV-0001` non-narrative apparatus (`i0001`, `i0194`–`i0196`, `i0198`–`i0199`) | Independent `STILL_IMAGE` visual capability probe passed across four isolated read-only subagent contexts requested at `Gemini Neon (XHigh)` (`cm_source_custodian`, `cm_principal_reader`, `cm_specialist_analyst`, `cm_critical_reviewer`; runtime preamble exposed `EFFORT LEVEL: 1.00`, model ID not exposed to subagents). Verified GPU device (`NVIDIA GeForce RTX 3080 Ti`, `ffmpeg -hwaccel cuda` exit `0`) and lossless ZIP stream + 4:4:4 spread + `2x` PNG crop pipeline. Execution ID: `CM-RUN-20261226-V01-V24`; Orchestrator/integrator: Carbon High; Principal/Specialists/Reviewer/Checkpoint: Neon XHigh; committed high-water mark: `NONE`; checkpoint cadence: max 4 completed volumes (shortened on major disclosure, contested identity, or claim-revision triggers). | `V01`–`V12` native pages are `764x1200` (small furigana/dense lettering requires `2x` lossless PNG diagnostic crops); narrative page inspection (`CM-SG-002`) advances strictly at each volume's sequential frontier. | **PASSED (`SEQUENTIAL_ANALYSIS_LOCK = OPEN`)** | `V01` (`CM-JP-V01`) atomic sequential volume transaction |

| Initial dependency | Upstream gap | Effect / resolution |
|---|---|---|
| CM-DEP-A001 | `CM-SG-001` resolved (2026-12-26); `CM-SG-002` progressive at frontier | PARTIALLY_RESOLVED / OPEN_AT_FRONTIER; immutable byte/spine locks verified for `V01`–`V24`, while chapter/component/readability verification remains mandatory per volume |
| CM-DEP-A002 | `CM-SG-003` bounded for `V01`–`V24`; `CM-SG-004` retained exclusion | BOUNDED; numeric order `V01`–`V24` verified with zero arc/ending assumption; adaptations/translations/other works excluded |
| CM-DEP-A003 | No narrative/ordinary/relational/voice coverage yet (`0/24` volumes) | OPEN; monographs, specialists and models require staged evidence/readiness as `V01`–`V24` close |

Append actual outcomes with their source boundary; never fabricate hashes, review, model settings or authorization. Preserve earlier holds when resolved. Git/workflow receipts own volatile publication information.

| History ID | Date | Operation | Result |
|---|---|---|---|
| CM-INT-H001 | 2026-11-07 | Initialized transaction, coverage, dependency, handoff and gate schemas | CLOSED bootstrap; no source or model work begun |
| CM-INT-H002 | 2026-12-26 | Passed C0 foundation review (`CM-GR-0001`) and C1 witness/capability/authorization gate (`CM-GR-0002`) | Opened `SEQUENTIAL_ANALYSIS_LOCK = OPEN` for `CM-RUN-20261226-V01-V24` (`V01`–`V24` `continuous_sequential`, high-water mark `NONE`, next `V01`) |
