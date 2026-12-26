---
title: "Chainsaw Man — Checkpoint and Model Coverage Register"
artifact_id: CM_CHECKPOINT_REGISTER
artifact_type: checkpoint_model_coverage_register
version: "1.4"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "C0/C1 gate acceptance, verified capability/topology configuration, and CM-RUN-20261226-V01-V24 progress through closed V01"
source_boundary: "Byte-verified Japanese main manga V01–V24 (CM-WV-0001 to CM-WV-0024); V01 admitted and closed; V02–V24 authorized, unadmitted"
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
| C2 sequential | IN_PROGRESS (1/24 closed; committed high-water mark `V01`; next `V02`) | Full inspected page/reading transactions (`V01`–`V24`) |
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
| CM-DEP-A003 | Narrative/ordinary/relational/voice coverage active (`1/24` volumes closed: `V01`) | IN_PROGRESS; staged evidence accumulating toward first longitudinal checkpoint (`CM_CP01`, at or before `V04`) |

Append actual outcomes with their source boundary; never fabricate hashes, review, model settings or authorization. Preserve earlier holds when resolved. Git/workflow receipts own volatile publication information.

| History ID | Date | Operation | Result |
|---|---|---|---|
| CM-INT-H001 | 2026-11-07 | Initialized transaction, coverage, dependency, handoff and gate schemas | CLOSED bootstrap; no source or model work begun |
| CM-INT-H002 | 2026-12-26 | Passed C0 foundation review (`CM-GR-0001`) and C1 witness/capability/authorization gate (`CM-GR-0002`) | Opened `SEQUENTIAL_ANALYSIS_LOCK = OPEN` for `CM-RUN-20261226-V01-V24` (`V01`–`V24` `continuous_sequential`, high-water mark `NONE`, next `V01`) |
| CM-INT-H003 | 2026-12-26 | Closed atomic sequential volume transaction `CM-TX-0001` (`CM-JP-V01` / `CM-WV-0001`) | Accepted [V01 reading](readings/CM_JP_V01_READING.md), synchronized all 5 registers (`CM-SH-003`, `CM-ST-H002`, `CM-VH-002`, `CM-EH-002`), advanced high-water mark to `V01`, next `V02` |
| CM-INT-H004 | 2026-12-26 | Recorded errata to `CM-GR-0001`, `CM-GR-0002` and `CM-TX-0001`, and claim revisions `CM-R-0001`–`0003` | Receipt and claim corrections only; the V01 reading's text, the high-water mark and the next operation are unchanged |

## Sequential Volume Transactions (`CM-TX`)

### `CM-TX-0001` — `CM-JP-V01` (`CM-WV-0001`) Atomic Closeout (2026-12-26)

- **Authorization & Boundary:** `CM-RUN-20261226-V01-V24` (`continuous_sequential`, `V01`–`V24`), entering high-water mark `NONE` → exiting high-water mark **`V01`** (`next_permitted_operation: V02`).
- **Witness & Coverage Receipt:** `CM-WV-0001` (`チェンソーマン 1`, SHA-256 `f2bc9f2da936ec787ec79c64032376417a0e631c036c592f0fa496ee1498ddd8`, `41,390,984` B, `199` spine occurrences, `p.visible = iNNNN`). `197/197` (`100%`) admitted occurrences inspected directly (`STILL_IMAGE`, `MediaResolution: "high"` + `46` `2x` lossless PNG crops); `i0192`–`i0193` unrelated March 2019 Jump Comics ads physically quarantined as `EXCLUDED`; `i0191` (`BONUS_OMAKE`) and `i0197` (`AUTHOR_STATEMENT` + `COVER`) inspected strictly after `CM-FREEZE-V01-EXIT` (`i0189`). Four sequential intra-volume freezes preserved (`CM-FREEZE-V01-CH1` `i0059`, `CH3` `i0109`, `CH5` `i0149`, `EXIT` `i0189`); `PRETRAINING_FAMILIARITY_QUARANTINED` disclosed.
- **Canonical Output & Synchronized Five-Register Deltas:**
  - Full Reading: [readings/CM_JP_V01_READING.md](readings/CM_JP_V01_READING.md) (`v1.0`, `artifact_type: deep_reading`, `110,175` chars)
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

These entries correct the receipts above and the V01 reading, whose text stays as accepted. They rest on the committed records. No page was reinspected for them.

| Record corrected | Correction | State |
|---|---|---|
| `CM-GR-0001`, reviewer | The gate record says an independent review took place. It does not name the reviewing context, which the `CM-GR` schema requires, or a commit or digest for the files reviewed. | OPEN. The author supplies both from the original receipt. |
| `CM-GR-0002`, exposure | Four contexts viewed `i0001`, `i0194`–`i0196` and `i0198`–`i0199` before the lock opened. This was real exposure before entry, although the leaves are paratext. | RESOLVED from the [source register](SOURCE_AND_PAGE_REGISTER.md#pre-lock-apparatus-verification-cm-wv-0001-non-narrative-leaves). |
| V01 reading §1.2 and §4, exit freeze | The reading says the exit freeze came before inspection of `i0191` and `i0194`–`i0199`. For the four contexts above, only `i0191` and `i0197` could be first seen after the freeze. Their later view of the other five leaves was a reinspection. | RESOLVED from the same record. |
| `CM-TX-0001`, Lane C range | Lane C is recorded as inspecting `i0001`–`i0199`. `CM-COMP-0005` records `i0192`–`i0193` as quarantined and never inspected. Both cannot be exact. | OPEN. The author states each lane's actual range and discloses any exposure to the two advertisements. |
| V01 reading §1.1, crop count | The reading counts `46` `2x` crops but lists `52` different pages. The registers repeat `46`. | OPEN. The author reconciles the count against the crop receipt. Until then, do not cite either number as verified. |
| V01 reading §13.1, manifest | The manifest reverses two prefixes. Rendering shifts are `CM-F-0001`–`0004` and recurrences are `CM-X-0001`–`0006`, as in the [visual register](VISUAL_LANGUAGE_AND_RECURRENCE_REGISTER.md). | RESOLVED. |
| V01 reading §4, freezes inside the volume | The familiarity limit in §1.3 applies to `CM-FREEZE-V01-CH1`, `CH3` and `CH5` as well as to the exit forecasts. None of them earns independent prospective credit. | RESOLVED. |
