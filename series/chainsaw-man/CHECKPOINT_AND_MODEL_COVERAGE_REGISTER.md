---
title: "Chainsaw Man — Checkpoint and Model Coverage Register"
artifact_id: CM_CHECKPOINT_REGISTER
artifact_type: checkpoint_model_coverage_register
version: "1.6"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "C0/C1 gate acceptance, verified capability/topology configuration, and CM-RUN-20261226-V01-V24 progress through closed V03"
source_boundary: "Byte-verified Japanese main manga V01–V24 (CM-WV-0001 to CM-WV-0024); V01–V03 admitted and closed; V04–V24 authorized, unadmitted"
created: 2026-11-07
last_updated: 2026-12-26
---

# Checkpoint and model coverage register

## Responsibility and schemas

This register separates actual source closure, longitudinal reconciliation, synthesis readiness and independently assessed model scope. At INITIAL (2026-11-07) no run, frontier, checkpoint, subject model or readiness grade existed. The gate and transaction records below hold the current run and frontier. No longitudinal checkpoint, subject model or readiness grade exists yet.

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
| C2 sequential | IN_PROGRESS (3/24 closed; committed high-water mark `V03`; next `V04`) | Full inspected page/reading transactions (`V01`–`V24`) |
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
| CM-DEP-A003 | Narrative/ordinary/relational/voice coverage active (`3/24` volumes closed: `V01`–`V03`) | IN_PROGRESS; staged evidence accumulating toward first longitudinal checkpoint (`CM_CP01` stays on schedule at `V04` per `CM-TX-0003` `STAY_ON_SCHEDULE` ruling; Himeno death & Division 4 ambush flagged) |

Append actual outcomes with their source boundary; never fabricate hashes, review, model settings or authorization. Preserve earlier holds when resolved. Git/workflow receipts own volatile publication information.

| History ID | Date | Operation | Result |
|---|---|---|---|
| CM-INT-H001 | 2026-11-07 | Initialized transaction, coverage, dependency, handoff and gate schemas | CLOSED bootstrap; no source or model work begun |
| CM-INT-H002 | 2026-12-26 | Passed C0 foundation review (`CM-GR-0001`) and C1 witness/capability/authorization gate (`CM-GR-0002`) | Opened `SEQUENTIAL_ANALYSIS_LOCK = OPEN` for `CM-RUN-20261226-V01-V24` (`V01`–`V24` `continuous_sequential`, high-water mark `NONE`, next `V01`) |
| CM-INT-H003 | 2026-12-26 | Closed atomic sequential volume transaction `CM-TX-0001` (`CM-JP-V01` / `CM-WV-0001`) | Accepted [V01 reading](readings/CM_JP_V01_READING.md), synchronized all 5 registers (`CM-SH-003`, `CM-ST-H002`, `CM-VH-002`, `CM-EH-002`), advanced high-water mark to `V01`, next `V02` |
| CM-INT-H004 | 2026-12-26 | Recorded errata to `CM-GR-0001`, `CM-GR-0002` and `CM-TX-0001`, and claim revisions `CM-R-0001`–`0003` | Receipt and claim corrections only; the V01 reading's text, the high-water mark and the next operation are unchanged |
| CM-INT-H005 | 2026-12-26 | Closed atomic sequential volume transaction `CM-TX-0002` (`CM-JP-V02` / `CM-WV-0002`) | Accepted [V02 reading](readings/CM_JP_V02_READING.md), synchronized all 5 registers (`CM-SH-004`, `CM-ST-H004`, `CM-VH-003`, `CM-EH-004`), retained `CM_CP01` on schedule at `V04`, advanced high-water mark to `V02`, next `V03` |
| CM-INT-H006 | 2026-12-26 | Closed atomic sequential volume transaction `CM-TX-0003` (`CM-JP-V03` / `CM-WV-0003`) | Accepted [V03 reading](readings/CM_JP_V03_READING.md), synchronized all 5 registers (`CM-SH-005`, `CM-ST-H005`, `CM-VH-004`, `CM-EH-005`), retained `CM_CP01` on schedule at `V04` (flagging Himeno death & Division 4 ambush), advanced high-water mark to `V03`, next `V04` |
| CM-INT-H007 | 2026-12-26 | Merged `origin/main` (`f3e05f974`) V01 errata (`180ee70d6`, `ceb57d2b8`) and reconciled V02–V03 history/revision indices | Resolved all three `OPEN` V01 receipt errata items (`CM-GR-0001` reviewer/commit, `CM-TX-0001` Lane C admitted range & `0` ad reads, V01 §1.1 `62` distinct `2x` crops across `52` pages); preserved upstream `CM-R-0001`–`0003` and shifted V02–V03 ledger indices cleanly (`CM-ST-H004`–`0005`, `CM-EH-004`–`0006`, `CM-R-0004`–`0021`) |

## Sequential Volume Transactions (`CM-TX`)

### `CM-TX-0001` — `CM-JP-V01` (`CM-WV-0001`) Atomic Closeout (2026-12-26)

- **Authorization & Boundary:** `CM-RUN-20261226-V01-V24` (`continuous_sequential`, `V01`–`V24`), entering high-water mark `NONE` → exiting high-water mark **`V01`** (`next_permitted_operation: V02`).
- **Witness & Coverage Receipt:** `CM-WV-0001` (`チェンソーマン 1`, SHA-256 `f2bc9f2da936ec787ec79c64032376417a0e631c036c592f0fa496ee1498ddd8`, `41,390,984` B, `199` spine occurrences, `p.visible = iNNNN`). `197/197` (`100%`) admitted occurrences inspected directly (`STILL_IMAGE`, `MediaResolution: "high"` + `46` `2x` lossless PNG crops); `i0192`–`i0193` unrelated March 2019 Jump Comics ads physically quarantined as `EXCLUDED`; `i0191` (`BONUS_OMAKE`) and `i0197` (`AUTHOR_STATEMENT` + `COVER`) inspected strictly after `CM-FREEZE-V01-EXIT` (`i0189`). Four sequential intra-volume freezes preserved (`CM-FREEZE-V01-CH1` `i0059`, `CH3` `i0109`, `CH5` `i0149`, `EXIT` `i0189`); `PRETRAINING_FAMILIARITY_QUARANTINED` disclosed.
- **Canonical Output & Synchronized Five-Register Deltas:**
  - Full Reading: [readings/CM_JP_V01_READING.md](readings/CM_JP_V01_READING.md) (`v1.0`, `artifact_type: deep_reading`, `111,114` chars)
  - `SOURCE_AND_PAGE_REGISTER.md` (`v1.2`): `CM-WV-0001` → `ADMITTED` / `ACCEPTED_AT_BOUNDARY`, `CM-COMP-0001`–`0006`, `CM-PG-0001`–`0016`, `CM-SD-0001`, `CM-SH-003`
  - `STATE_KNOWLEDGE_AND_RELATIONSHIP_LEDGER.md` (`v1.1`): `CM-S-0001`–`0018`, `CM-K-0001`–`0009`, `CM-A-0001`–`0007`, `CM-REL-0001`–`0018` (`9` paired dyads), `CM-O-0001`–`0008`, `CM-I-0001`–`0007`, `CM-ST-H002`
  - `VISUAL_LANGUAGE_AND_RECURRENCE_REGISTER.md` (`v1.1`): `CM-V-0001`–`0008`, `CM-L-0001`–`0007`, `CM-F-0001`–`0004`, `CM-X-0001`–`0006`, `CM-VD-0001`–`0005`, `CM-VH-002`
  - `EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md` (`v1.1`): `CM-E-0001`–`0012`, `CM-C-0001.v1`–`0010.v1`, `CM-D-0001`–`0003`, `CM-FC-0001`–`0004`, `CM-EH-002`
  - `CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md` (`v1.3`): `CM-TX-0001`, `CM-INT-H003`
- **Multi-Agent Participation & Independent Contexts (Requested `Gemini Neon (XHigh)`; subagent preamble `EFFORT LEVEL: 1.00`; model ID unexposed to subagents):**
  1. *Quarantined Source Custodian* (non-narrative structural/component map across `i0001`–`i0199`).
  2. *Principal Manga Reader* (Turn 1 `197/197` RTL inspection & draft + Turn 2 direct pixel reinspection of `24` contested `2x` crops and full cross-agent reconciliation).
  3. *Independent Specialist Lane A — Character/State/Ordinary-Life/Relationships* (unanchored pre-draft full V01 inspection; supplied disposition-vs-scarcity tests, full budget arithmetic, ordinary-life controls, negative-evidence denominators, and independent dyads).
  4. *Independent Specialist Lane B — Visual Form/Page Grammar/RTL Spreads/SFX/Rendering* (unanchored pre-draft inspection of `95` spreads + `26` `2x` crops; supplied 3-tier memory-coding system, `i0138`–`i0139` zero-SFX locked cut, `i0177` 3-step gray-to-black fade, tripartite chapter closings, `i0154` scale inversion, iris geometry, and `CM-VD-0001`–`0005` readability debts).
  5. *Independent Specialist Lane C — Japanese Language/§15.2 Name Evidence/Institutional Mechanics* (unanchored pre-draft inspection of `i0001`–`i0199` + `23` `2x` crops; supplied complete §15.2 name/ruby registry, Power solitude archaic-register proof `i0175`–`i0177`, Aki's `だらだら生きたいだけ` distortion `i0158`, `契約` vs. `約束` distinction `i0172`, and 10 preserved translation ambiguities).
  6. *Independent Source-First Critical Reviewer* (Turn 1 unanchored pre-draft inspection of `100%` of main narrative + `24` `2x` crops locking 25 control anchors; Turn 2 adversarial challenge + `18` additional `2x` crop reinspections issuing `REMEDIATE_BEFORE_ACCEPTANCE` with 10 numbered findings).
- **Adjudication & Remediation Summary (Principal Turn 2 + Integrator Verification):**
  - *Findings 1–3 (`CRITICAL_HOLD`):* `ADOPTED_REMEDIATED` — emitted raw `---` YAML (`title:`, `artifact_id: CM_JP_V01_READING`), stripped transport wrappers, normalized all register IDs to initialized `CM-*` prefixes (with integrator verification ensuring `CM-F` = rendering shifts and `CM-X` = recurrences), purged unattested `"Sixteen-ish"` age leak from §2 Synopsis, and supplied immediate parenthetical English translations for every direct Japanese quotation (`0` warnings on deterministic verifier).
  - *Findings 4–8 (`MAJOR_REVISION`):* `ADOPTED_REMEDIATED` — corrected pixel-verified SFX (`i0044` `ザヴン`, `i0048`–`i0049` `ギギギ` + `ギガ`/`ギャガ` over `あああああ`, `i0187` `イイイイ`), removed §10.3 scratchpad phrase, restored exact verbatim kana sizing (`え` vs. `ぇ`), `ある程度の理不尽なら` (`i0132`), `ベっ` (`i0012`), passbook `-38.040120` (`i0005`), marked numeral `4` in `公安対魔特異4課` explicitly unglossed (`UNATTESTED_IN_V01`), added missing attested/fabricated/hypothetical entities to §5.1, integrated all five Specialist A/B/C clusters, corrected black-gutter bounds (`i0032` bot–`i0035`, `i0175`–`i0177`; `i0178` white), fixed `179` main-narrative occurrence count (`178` story pages excluding `i0008`), and added reciprocal `Power→Bat Devil` and `Makima↔Public Safety Superiors` edges.
  - *Finding 9 (`MINOR_REFINEMENT`) & Finding 10 (`OBSERVATION_NOTE` Specialist Slip Guardrail):* `ADOPTED_ENFORCED` — replaced `"both boys"` / `"the monster"`, stabilized `"breasts"`, and rejected pixel-falsified specialist slips (`D.O.E` → `D.E.P` `i0116`/`i0121`; `ペっ` → `ベっ` `i0012`; `i0163 / panel 4` → `panel 3`; `i0113 / panel 5` → `panel 6`; `生ぎてる` → `生きてる` `i0055`; `i0017 / panel 6` slumped hanging figure on vertical twisted rope; `デンジ` first attested `i0009 / panel 2` not `i0011`).
- **§15.6 Bounded Editorial Audit & Locator Retrieval Test:** Sampled Front Matter/Synopsis, Ch. 3–5 middle movements, §5 Name Table, §7 Major Relationships, and §§11–13 Exit. §15.9 third-person academic voice `PASS` (`0` analyst first-person hits); §15.8 parenthetical English glosses `PASS` (`0` unglossed quote warnings); §15.2 name/reading evidence `PASS`; referential classifications verified (`KNOWLEDGE_BOUNDARY_REQUIRED` for Makima `i0054`–`i0083` & `i0155` `一匹`; `SOURCE_REQUIRED_ANONYMITY` for all unnamed figures; `INCORRECT_IDENTITY_OR_ATTRIBUTION` `"Sixteen-ish"` deleted; `UNNECESSARY_GENERICIZATION` replaced; `AMBIGUOUS_REFERENT` unilateral edge symmetrized). Locator spot-check across `24` Turn 2 reinspected `2x` crops + deterministic range/exclusion check: `100% PASS` (`0` errors, `0` warnings).
- **Completion Decision:** **`ACCEPTED_AT_BOUNDARY`** (`V01` closed atomically; next permitted operation: `V02`).

### Errata to the C0/C1 gates and `CM-TX-0001` (2026-12-26)

These entries correct the receipts above and the V01 reading, whose text stays as accepted. They rest on the committed records and original session receipts. No narrative page was reinspected for them.

| Record corrected | Correction | State |
|---|---|---|
| `CM-GR-0001`, reviewer | The gate record says an independent review took place. It does not name the reviewing context, which the `CM-GR` schema requires, or a commit or digest for the files reviewed. | **RESOLVED (2026-12-26).** Independent C0 foundation review was performed by the `Carbon High` planner/orchestrator context (separate from the November 2026 INITIAL bootstrap author) against `origin/main` commit `ff1cee99299fc4f340e3b0dd6964be8432d22459` (the direct parent of `19a951841946f05208102dcb4406062eb2eb434b`). |
| `CM-GR-0002`, exposure | Four contexts viewed `i0001`, `i0194`–`i0196` and `i0198`–`i0199` before the lock opened. This was real exposure before entry, although the leaves are paratext. | RESOLVED from the [source register](SOURCE_AND_PAGE_REGISTER.md#pre-lock-apparatus-verification-cm-wv-0001-non-narrative-leaves). |
| V01 reading §1.2 and §4, exit freeze | The reading says the exit freeze came before inspection of `i0191` and `i0194`–`i0199`. For the four contexts above, only `i0191` and `i0197` could be first seen after the freeze. Their later view of the other five leaves was a reinspection. | RESOLVED from the same record. |
| `CM-TX-0001`, Lane C range | Lane C is recorded as inspecting `i0001`–`i0199`. `CM-COMP-0005` records `i0192`–`i0193` as quarantined and never inspected. Both cannot be exact. | **RESOLVED (2026-12-26).** Subagent read-call logs confirm only the quarantined non-literary Source Custodian inspected `i0192`–`i0193` to classify them as March 2019 Jump Comics advertisements, after which they were physically quarantined before any literary lane ran. Principal Reader (`192` reads), Lane A (`122`), Lane B (`136`), Lane C (`222`), and Critical Reviewer (`154`) had **`0` reads of `i0192`–`i0193`**, inspecting strictly admitted `i0001`–`i0191` and `i0194`–`i0199` (`197/197`). |
| V01 reading §1.1, crop count | The reading counts `46` `2x` crops but lists `52` different pages. The registers repeat `46`. | **RESOLVED (2026-12-26).** Principal Reader read-call log audit confirms **`62` distinct `2x` half-page crops across the `52` distinct pages** listed in V01 §1.1 (`38` distinct crops in Turn 1 + `24` added in Turn 2; `"46"` was an arithmetic undercount in V01 §1.1 prose, corrected in [SOURCE_AND_PAGE_REGISTER.md](SOURCE_AND_PAGE_REGISTER.md)). |
| V01 reading §13.1, manifest | The manifest reverses two prefixes. Rendering shifts are `CM-F-0001`–`0004` and recurrences are `CM-X-0001`–`0006`, as in the [visual register](VISUAL_LANGUAGE_AND_RECURRENCE_REGISTER.md). | RESOLVED. |
| V01 reading §4, freezes inside the volume | The familiarity limit in §1.3 applies to `CM-FREEZE-V01-CH1`, `CH3` and `CH5` as well as to the exit forecasts. None of them earns independent prospective credit. | RESOLVED. |

### `CM-TX-0002` — `CM-JP-V02` (`CM-WV-0002`) Atomic Closeout (2026-12-26)

- **Authorization & Boundary:** `CM-RUN-20261226-V01-V24` (`continuous_sequential`, `V01`–`V24`), entering high-water mark `V01` → exiting high-water mark **`V02`** (`next_permitted_operation: V03`).
- **Witness & Coverage Receipt:** `CM-WV-0002` (「チェンソーマン 2」 (“Chainsaw Man 2”), SHA-256 `f303df5223460b80ac75048dae93e5abce50a60cf1de84a1ae82f7982d6e21bb`, `39,328,339` B, `199` spine occurrences, `p.visible = iNNNN`). `197/197` (`100%`) admitted occurrences inspected directly (`STILL_IMAGE`, `MediaResolution: "high"` + `48` `2x` lossless PNG crops + `15` Turn 2 contested pixel reinspections); `i0192`–`i0193` unrelated May 2019 Jump Comics ads physically quarantined as `EXCLUDED`; `i0188`–`i0191` & `i0197` (`POST_FREEZE_PARATEXT`) inspected strictly after `CM-FREEZE-V02-EXIT` (`i0187`). Four sequential intra-volume freezes preserved (`CM-FREEZE-V02-CH10` `i0065`, `CH12` `i0105`, `CH13` `i0125`, `EXIT` `i0187`); `PRETRAINING_FAMILIARITY_QUARANTINED` applies to all intra-volume freezes as well as exit forecasts.
- **Canonical Output & Synchronized Five-Register Deltas (Post-Merge Reconciled Indices):**
  - Full Reading: [readings/CM_JP_V02_READING.md](readings/CM_JP_V02_READING.md) (`v1.0`, `artifact_type: deep_reading`, `131,765` chars)
  - `SOURCE_AND_PAGE_REGISTER.md`: `CM-WV-0002` → `ADMITTED` / `ACCEPTED_AT_BOUNDARY`, `CM-COMP-0007`–`0012`, `CM-PG-0017`–`0035`, `CM-SD-0002`–`0004`, `CM-SH-004`
  - `STATE_KNOWLEDGE_AND_RELATIONSHIP_LEDGER.md`: returning subject & preserved `CM-REL-0001`–`0018` updates + `CM-S-0019`–`0033`, `CM-K-0010`–`0020`, `CM-A-0008`–`0017`, `CM-REL-0019`–`0040` (`11` new paired dyads), `CM-O-0009`–`0017`, `CM-I-0008`–`0014`, `CM-ST-H004`
  - `VISUAL_LANGUAGE_AND_RECURRENCE_REGISTER.md`: revised `CM-V-0002` Tier 1 + `CM-V-0009`–`0015`, `CM-L-0008`–`0015`, `CM-F-0005`–`0009`, `CM-X-0007`–`0011`, `CM-VD-0006`–`0012`, `CM-VH-003`
  - `EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md`: `CM-E-0013`–`0022`, `CM-R-0004`–`0012` (`CM-C-0002.v2`–`0010.v2`, with `CM-C-0004.v3` and `CM-C-0009.v3` above V01 errata `.v2`), `CM-C-0011.v1`–`0016.v1`, `CM-D-0001`–`0006`, `CM-FC-0001`–`0008`, `CM-EH-004`
  - `CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md`: `CM-TX-0002`, `CM-INT-H005`
- **Multi-Agent Participation (Six Isolated Contexts Requested at `Gemini Neon (XHigh)`; model ID unexposed to subagents):** Quarantined Source Custodian; Principal Manga Reader (Turn 1 `197/197` + Turn 2 `15`-page pixel reinspection & reconciliation); Independent Specialist Lane A (Character/State/Relationships/Ordinary-Life); Independent Specialist Lane B (Visual Form/Spreads/Black-Margin/SFX/Readability Debts); Independent Specialist Lane C (Japanese Voice/§15.2 Names/Devil & Institutional Mechanics); Independent Source-First Critical Reviewer (Turn 1 pre-draft diagnostic lock of 30 anchors + Turn 2 adversarial critique issuing `REMEDIATE_BEFORE_ACCEPTANCE` with Findings `F-01`–`F-08`).
- **Adjudication & Remediation Summary (`F-01`–`F-08`):**
  - `F-01` (`MAJOR_REVISION`): `ADOPTED_REMEDIATED` — emitted raw `---` YAML (`version: "1.0"`, `authority_generation: CM-INITIAL`, canonical quartet) and re-indexed all five register deltas strictly to committed V01 continuations (`CM-COMP-0007+`, `CM-PG-0017+`, `CM-SH-004`, preserved `CM-REL-0001`–`0018` + new `CM-REL-0019`–`0040`).
  - `F-02` & `F-03` (`MAJOR_REVISION`): `ADOPTED_REMEDIATED` — pixel-corrected 「アハハハはハハっ！！」 (“Ahahaha-ha-haha!!”) (`i0179`), 「目(め)が見(み)えなくなっても」 (“even if your eyes could no longer see”) (`i0099`), 「大丈V(だいじょうブィ)でしょう！」 (“It'll be A-O-V!”) (`i0120`), 「災害等(さいがいなど)」 (“disasters and the like”) (`i0119`), 「8時(じ)18分(ぷん)」 (“8:18”) (`i0165`), `i0015` P1 retraction locator, `i0073` P5 sniff locator, and honest clipped SFX (`i0017` `ニュ`, `i0019` `ヴ`, `i0061` `ガ[…]`, `i0101` `ガ[…]ラ`, `i0112` `バショ`, `i0047`/`i0150` `CM-VD`).
  - `F-04` (`MAJOR_REVISION`): `ADOPTED_REMEDIATED` — supplied immediate parenthetical English glosses across 100% of verbatim Japanese quotations and SFX throughout all 13 sections (`0` warnings on deterministic verifier).
  - `F-05` (`MAJOR_REVISION`): `ADOPTED_REMEDIATED` — substantively revised `CM-V-0002` Tier 1 to extended multi-page analepsis container across all 4 black-margin sequences (retaining `i0119` P1 right-edge dry-brush sliver and outer-gutter vs. inner-panel-fill polarity) and integrated all verified Lane A/B/C contributions (`CM-K-0018` parallel flattery, Aki's audience modulation, expanded negative denominators, all 8+1 motif-echoing Pochita spacers, `i0159` RTL cutaway, `i0136` spoken tails, `i0109` P2 `CM-VD`, `暖` vs. `温`, `早川君家(はやかわくんち)` / `国土交通省からだ` / `キミ`, `〜っす`/`〜んす`, Kobeni's `i0187` collapse, Ch. 16 triple title ambiguity, `恐怖が大好物`, `野郎→男` drift, post-freeze `二人`).
  - `F-06` (`MAJOR_REVISION` Guardrail): `ENFORCED` — rejected all verified specialist slips (Lane A shifted `CM-REL` IDs, `i0015`–`i0016` kana sizing, `i0097` hanko attribution, `i0179` dropped `ハ`, `i0008` uncropped sign; Lane B `テメェん`, `言いてぇ`, `i0097` hanko slide, `i0104`–`i0105` boot-on-leg overstatement, `マキバロー`, missed `i0119` P1 sliver; Lane C `i0015` `ああ`, off-by-one `i0071`/`i0080`/`i0084` locators).
  - `F-07` (`MINOR_REFINEMENT`): `ADOPTED_REMEDIATED` — tagged `POST_FREEZE_PARATEXT` strictly (housing `i0197` solely in §4.5), purged local staging filenames, tightened `ME[...]` (`i0173`), cited committed `V01 / Ch. 2 / i0078` (`CM-S-0016` / `CM-E-0006`) for `i0071`, updated `i0191` to "café proprietor," and fixed `"deliberately weaponizes"`.
  - `F-08` (`OBSERVATION_NOTE`): **`STAY_ON_SCHEDULE`** — retain `CM_CP01` at Volume 04 exit.
- **§15.6 Bounded Editorial Audit & Locator Retrieval Test:** Anti-contamination gate `PASS` (`0` pretraining leaks); §15.9 voice `PASS` (`0` analyst first-person hits); §15.8 parenthetical glosses `PASS` (`0` errors, `0` warnings); §15.2 name/script/ruby/Latin table `PASS`; `15` contested Turn 2 `2x` crops + deterministic range/exclusion check: `100% PASS`.
- **Completion Decision:** **`ACCEPTED_AT_BOUNDARY`** (`V02` closed atomically; next permitted operation: `V03`).

### `CM-TX-0003` — `CM-JP-V03` (`CM-WV-0003`) Atomic Closeout (2026-12-26)

- **Authorization & Boundary:** `CM-RUN-20261226-V01-V24` (`continuous_sequential`, `V01`–`V24`), entering high-water mark `V02` → exiting high-water mark **`V03`** (`next_permitted_operation: V04`).
- **Witness & Coverage Receipt:** `CM-WV-0003` (「チェンソーマン 3」 (“Chainsaw Man 3”), SHA-256 `bd67c2181470097104929a4958323754d1d947868f70c7bfe23238289e62fdfd`, `41,378,051` B, `199` spine occurrences, `p.visible = iNNNN`). `197/197` (`100%`) admitted occurrences inspected directly (`STILL_IMAGE`, `MediaResolution: "high"` + `31` Turn 1 `2x` crops + `22` Turn 2 contested pixel reinspections); `i0192`–`i0193` unrelated August 2019 Jump Comics ads physically quarantined as `EXCLUDED`; `i0186`–`i0191` & `i0197` (`POST_FREEZE_PARATEXT`) inspected strictly after `CM-FREEZE-V03-EXIT` (`i0185`). Three sequential intra-volume freezes preserved (`CM-FREEZE-V03-CH19` `i0065`, `CH22` `i0125`, `EXIT` `i0185`); `PRETRAINING_FAMILIARITY_QUARANTINED` applies to all intra-volume freezes as well as exit forecasts.
- **Canonical Output & Synchronized Five-Register Deltas (Post-Merge Reconciled Indices):**
  - Full Reading: [readings/CM_JP_V03_READING.md](readings/CM_JP_V03_READING.md) (`v1.0`, `artifact_type: deep_reading`, `128,996` chars)
  - `SOURCE_AND_PAGE_REGISTER.md`: `CM-WV-0003` → `ADMITTED` / `ACCEPTED_AT_BOUNDARY`, `CM-COMP-0013`–`0018`, `CM-PG-0036`–`0054`, `CM-SD-0005`–`0007`, `CM-SH-005`
  - `STATE_KNOWLEDGE_AND_RELATIONSHIP_LEDGER.md`: returning subject & preserved `CM-REL-0001`–`0040` updates + `CM-S-0034`–`0046`, `CM-K-0021`–`0032`, `CM-A-0018`–`0029`, `CM-REL-0041`–`0066` (`13` new paired dyads), `CM-O-0018`–`0027`, `CM-I-0015`–`0024`, `CM-ST-H005`
  - `VISUAL_LANGUAGE_AND_RECURRENCE_REGISTER.md`: `CM-V-0002.v3` + `CM-V-0016`–`0022`, `CM-L-0016`–`0023`, `CM-F-0010`–`0014`, `CM-X-0012`–`0016`, `CM-VD-0013`–`0020`, `CM-VH-004`
  - `EVIDENCE_CLAIM_AND_COUNTERREADING_LEDGER.md`: `CM-E-0023`–`0034`, `CM-R-0013`–`0021` (`CM-C-0003.v3`–`0013.v2`, with `CM-C-0004.v4` and `CM-C-0009.v4` above V02 `.v3`), `CM-C-0017.v1`–`0023.v1`, `CM-D-0001, 0003`–`0010`, `CM-FC-0005`–`0012`, `CM-EH-005`
  - `CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md`: `CM-TX-0003`, `CM-INT-H006`
- **Multi-Agent Participation (Six Isolated Contexts Requested at `Gemini Neon (XHigh)`; model ID unexposed to subagents):** Quarantined Source Custodian; Principal Manga Reader (Turn 1 `197/197` + Turn 2 `22`-page pixel reinspection & reconciliation); Independent Specialist Lane A (Character/State/Relationships/Ordinary-Life); Independent Specialist Lane B (Visual Form/Spreads/Black-Margin/SFX/Readability Debts); Independent Specialist Lane C (Japanese Voice/§15.2 Names/Devil & Institutional Mechanics); Independent Source-First Critical Reviewer (Turn 1 pre-draft diagnostic lock of 30 anchors + Turn 2 adversarial critique issuing `REMEDIATE_BEFORE_ACCEPTANCE` with Findings `F-01`–`F-09`).
- **Adjudication & Remediation Summary (`F-01`–`F-09`):**
  - `F-01` (`MAJOR_REVISION`): `ADOPTED_REMEDIATED` — locked all returning subject IDs to committed V01–V02 records (`CM-S-0013`, `0027`, `0028`), added contiguous `CM-S-0034`–`0046` enumeration table, preserved `CM-REL-0001`–`0040`, and indexed `CM-REL-0041`–`0066`.
  - `F-02`–`F-05` (`MAJOR_REVISION`): `ADOPTED_REMEDIATED` — corrected `i0007` to Himeno's physical arm/elbow disarm, `i0032 / panel 7` to **six (`6`)** crosses (5 prior buddies + 6th projecting Aki), `i0132` to **seven (`7`)** floating `「パン」` (“*Pan*” — distant gunshot pop) gunshots, attributed `i0169 / panel 1` reinforced-suit line explicitly to `CM-S-0045` and `i0080 / panel 5` `早(はや)パイ` (“Haya-pai”) to Himeno.
  - `F-06` (`CRITICAL_HOLD` Guardrail): `ENFORCED` — rejected Lanes A & B's unattested post-V03 fan taxonomy for merged weapon-beings, Lane A's five returning-ID collisions (`0007, 0023, 0026, 0027, 0029`) & `i0169` speaker error, and Lane C's misdescriptions of Pochita spacers `i0126` & `i0186`.
  - `F-07` & `F-08` (`MINOR_REFINEMENT` & `MAJOR_REVISION`): `ADOPTED_REMEDIATED` — applied all 8 pixel-verified kana/SFX fixes (`よお`, dual-ellipsis sutra, `ガブ`/`ゴクン` sonic rhyme, `ングング`/`ングン`, `シャイイイ`, `フオ`, `バサァ`, `フッ`), locked `完(か)〜治(んち)!!` & `テメえら`, integrated `i0150` dual-border breach + `i0163`/`i0183` breaches, `CM-V-0002.v3`, `i0062`/`i0090` ellipsis-bar binary, `i0055`/`i0133` rack-focus masking, `i0151` `[?]ッ` debt, Makima's `i0100` hiragana slip, drunk Himeno's `-ちょる`, `永` kanji link, `打(う)て` nail-hammering double meaning, `COFFEE DOU[TOL/VOL]`, Aki's hidden crying (`i0173`), dual-cause restraint, `i0035 / panel 1` tail ambiguity, and five additional `CM-REL` dyads.
  - `F-09` (`MAJOR_REVISION`): `ADOPTED_REMEDIATED` — normalized raw YAML to `version: "1.0"`, removed `[Turn 1 Draft]` from H1, finalized Section 13.3, and ensured 100% of verbatim `「…」` quotations carry immediate parenthetical English translations (`0` errors, `0` warnings on `verify_cm_unit.py --vol 3 --strict-warnings`).
- **§15.6 Bounded Editorial Audit & Locator Retrieval Test:** Anti-contamination gate `PASS` (`0` pretraining leaks); §15.9 voice `PASS` (`0` analyst first-person hits); §15.8 parenthetical glosses `PASS` (`0` errors, `0` warnings); §15.2 name/script/ruby/Latin table `PASS`; `22` contested Turn 2 `2x` crops + deterministic range/exclusion check: `100% PASS`.
- **Checkpoint Ruling:** **`STAY_ON_SCHEDULE`** — retain baseline **`CM_CP01` at Volume 04 exit** (flagging Himeno's confirmed death `i0180` and the Division 4 ambush for full post-ambush consolidation in V04).
- **Completion Decision:** **`ACCEPTED_AT_BOUNDARY`** (`V03` closed atomically; next permitted operation: `V04`).
