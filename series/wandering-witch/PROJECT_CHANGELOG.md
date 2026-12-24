---
title: "Wandering Witch — Project Changelog"
artifact_id: WW_PROJECT_CHANGELOG
artifact_type: project_changelog
version: "1.15"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Dated history moved verbatim from the current entrypoint, and dated records of foundation changes; no literary findings"
source_boundary: "Administrative history only"
created: 2026-12-11
last_updated: 2026-12-23
do_not_use_as_literary_evidence: true
---

# Project changelog

The [current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md) describes the present. This file keeps dated history that the entrypoint no longer carries. Entries are appended; earlier entries are not rewritten. Git history owns commit identities and publication facts.

## 2026-12-11 — Run authorization, source verification and lock transition

- The owner authorized a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, with no confirmation between volumes and local commits only. The authorization is conditional on source admission, foundation verification and the initiation gate. It is not acceptance of future findings, not reconstruction readiness, and not promotion of the architecture beyond INITIAL.
- A fresh bounded verification hashed and package-inspected all thirty-two EPUB files and mapped the structure of the twenty-five main volumes. Results are in the [source register](SOURCE_AND_EDITION_REGISTER.md#fresh-bounded-verification-2026-12-11).
- Foundation review (gate W0) and admission review (gate W1) were recorded in the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions). An independent reviewer examined the candidate change before it was committed; its thirty-seven findings and their dispositions are in `WW-GR-0001`.
- The method moved to version 1.3 and the architecture to version 1.4. The changes add a concrete locator grammar, Japanese as the analytical language, the exposure declaration, the standing multi-agent reading configuration, the per-volume register annex, subject state routes, rules for the acts that create recurrence, uniform identifier blocks, authority metadata for run artifacts, the transaction dossier and the checkpoint cadence. They make the edition firewall unconditional. The registers' responsibilities and the fields of their record schemas are unchanged; the physical home of unit-local rows changed, and two record forms were added to the cumulative registers (the index line and the subject state route). The atlas, the persona ledger and the argument register each carry a dated routing amendment.
- `SEQUENTIAL_ANALYSIS_LOCK` moved from CLOSED to OPEN and run `WW-RUN-20261211-A` was recorded as active with next operation `WW-MAIN-V01`. Transaction `WW-TX-0001` was registered as NOT_OPENED.

## Entrypoint text displaced on 2026-12-11

The following paragraphs stood in the entrypoint at version 1.1 (last updated 2026-11-17). They describe the bootstrap state before any run was authorized. They are preserved verbatim; they are not current state.

> The canonical project is **Wandering Witch: The Journey of Elaina / 魔女の旅々**, also routed from the evidence-library alias **Elaina**, at `series/wandering-witch/`. The manifest attributes the work to **白石 定規 / Jougi Shiraishi**. This INITIAL foundation establishes prospective method and routing, not findings about the story or its characters.
>
> **SEQUENTIAL_ANALYSIS_LOCK = CLOSED.** No narrative run, owner architecture approval, literary synthesis acceptance or reconstruction readiness is claimed. The next permitted narrative operation is **NONE_AWAITING_RUN_AUTHORIZATION**. Metadata reconciliation and foundation review may proceed while closed.

> There are no sequential readings, character studies, specialist outputs, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

> ## Reconnaissance actually achieved
>
> Current campaign metadata reconciliation supports **main Japanese V01–25 plus separate 2014 original Upper and Lower editions**, twenty-seven current EPUB witnesses. The historical manifest is dated **2026-08-31**. It reports twenty-seven primary files, thirty-two audited files including five archived lower-resolution-cover alternatives, and the supplied main range with no listed gaps. These facts describe evidence inventory, not official publication completeness or narrative equivalence.
>
> The same manifest retains stale `audit_notes` describing **nineteen** EPUBs, missing V01/V12/V13/V14 in a 1–17 range, and a missing original Upper part. Other notes and summary fields disagree. Current listing and summary support the twenty-seven-witness inventory; they do **not** erase or resolve the inconsistent historical audit text. The discrepancy remains open in the source register. No complete fresh audit is claimed.
>
> The 2014 Upper/Lower parts are separate edition witnesses. In particular, original Lower is not main GA Novel V01. They are neither substitute main volumes nor extra V26/V27, and no prose equivalence, narrative ordering relation or shared continuity has been established.
>
> `source_reconnaissance_complete: true` means the metadata is sufficient to design a scoped foundation. Live-byte identity, exact chapter/spine mapping, source lock, narrative/illustration inspection and publication completeness remain unverified. No primary narrative was read for this bootstrap. Japanese metadata and a historical quick scan are not full language/content certification by this project.
>
> For a future authorized main-lane reading, [architecture section 5.1](WW_SYNTHESIS_ARCHITECTURE.md#51-reading-the-local-story-before-comparing-it) assigns independent Japanese source work on local narrative and review of candidate recurrence claims. The reading boundary register carries the principal’s reconciliation.
>
> ## Required next work
>
> Foundation review should test the local-story/series distinction, edition firewall, source discrepancy handling, all sixteen architecture duties and avoidance of analytical compression. No authority promotion or run authorization is inferred from document existence.
>
> Before any reading run, bind selected main witnesses to exact immutable receipts, verify language/spine/illustration access, map the actual chapter structure, confirm the intended numbered order and establish a bounded owner-authorized start/terminal scope under the [continuation policy](../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md). Original-edition comparison requires its own scope and alignment work. Source gaps WW-SG-001 through WW-SG-005 remain open.
>
> Architecture review and high-impact synthesis use `PREMIUM_QUALITY_FIRST` to reduce propagation of false recurrence, merged edition identities and erased local arguments. Future sequential interpretation uses `SUBSTANTIVE_ANALYSIS`; checkpoints, specialists, monographs and reconstruction use `DEEP_SYNTHESIS`; stable mapping uses `BOUNDED_STANDARD`; hashes use `ROUTINE_FAST`. Actual model settings are recorded only if observed.
>
> Preferred execution is source-capable local readings and synchronized state, fresh fully supplied synthesis sessions, independent evaluation, and designated integration. This bootstrap has metadata/local document access only; source transport, extraction, TEXT and STILL_IMAGE inspection remain task-specific requirements. Written voice is not vocal performance. Resume from the complete linked corpus and register state, never a summary alone. Git holds analysis and sanitized routing; private evidence identifiers, primary EPUBs and extraction caches stay in their governed planes. The [local registry descriptor](.repository/series-registry.json) supplies routing identity; housekeeping owns global indexes.

## Text replaced in other foundation documents on 2026-12-11

Each line below was current text before 2026-12-11 and was replaced in place. It is preserved verbatim; it is not current state.

Entrypoint, artifact table, source register row:

> | [Source and edition register](SOURCE_AND_EDITION_REGISTER.md) | Twenty-seven reported primary witnesses; contradictory audit history; main/original/archived-copy partition |

Method, section 1, last sentence:

> No narrative work is authorized now.

Method, section 8, on a future comparison:

> It does not silently repair or reinterpret the main prospective reading with earlier-edition material.

Method, section 9, end of the synopsis amendment:

> Acceptance requires both; no existing frozen reading is rewritten and the CLOSED analysis lock remains governing.

Architecture, section 1:

> No prose has been admitted. The [current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md) is the single present authority route; the [method](WW_ANALYTICAL_METHOD.md) governs source-facing reading.

> Owner acceptance, sequential authorization and literary/model readiness remain unclaimed.

Architecture, section 2:

> It cannot backfill the main lane without an explicit comparative claim.

Architecture, section 3:

> Only foundation files and the local descriptor exist now. Future homes below are explicit designs, not empty directories or claimed completed work.

Architecture, section 5:

> The INITIAL lock is CLOSED, with no run record or next source candidate.

Architecture, section 6:

> Publication/edition order never silently substitutes for travel chronology.

Architecture, section 9:

> Earlier-edition evidence cannot silently train a main-lane model.

Architecture, section 10, row W1:

> | W1 Admission/run authorization | Selected witnesses/capabilities verified, bounded owner scope and OPEN precondition; absent now |

Architecture, section 12, duty rows 5.3, 5.4, 5.7 and 5.15:

> | 5.3 Sequential contract | §5 and method §§2,4–9; future plot-bearing reading output includes the [current-unit story synopsis](WW_ANALYTICAL_METHOD.md#current-unit-story-synopsis), respecting actual local-unit sequence, the declared volume/local boundary and independent edition horizons |

> | 5.4 Cumulative infrastructure | §§3–4 and five initialized operational registers |

> | 5.7 Deterministic retrieval | Method §3 and argument evidence schema |

> | 5.15 Mutable/frozen/archive behavior | §§7,12 |

Boundary register, "Responsibility":

> No run or source frontier exists at INITIAL; no source admission is authorized.

Source register, "Current reported witness inventory", introduction and the cells that changed in all twenty-seven rows:

> Presence for every row is `METADATA_REPORTED_PRESENT`.

> | Main candidate | NOT_VERIFIED | NOT_ADMITTED / NOT_INSPECTED |

> | Separate earlier edition | NOT_VERIFIED | NOT_ADMITTED / NOT_INSPECTED |

> | Separate earlier edition, not main V01 | NOT_VERIFIED | NOT_ADMITTED / NOT_INSPECTED |

Front matter changed in every amended document: `version` and `last_updated` in all eight, and `authority_scope` and `source_boundary` in the entrypoint, the method, the architecture, the source register and the boundary register. Git history holds the earlier values.

## 2026-12-13 — WW-MAIN-V01 committed

- `WW-TX-0001` closed. The first volume reading, its register annex, the transaction record and the preserved contributions were added, and the five registers were extended. The high-water mark moved from NONE to `WW-MAIN-V01` and the next operation to `WW-MAIN-V02`.
- The work was interrupted once and the model for all analytical agents was changed once. Both are recorded in `WW-GR-0003` of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions). Method and architecture are unchanged.
- Author preflight admits no file over 1 MiB. Section D of the V01 reading and section 5 of the transaction record therefore stand in part files that carry `part_of` and the same authority as the whole. Architecture section 5.2 names one file for each; whether to amend it is on the agenda of the review after `WW-MAIN-V02`.

The following entrypoint paragraphs stood at version 1.2. They are preserved verbatim; they are not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **NONE**. The next permitted operation is **WW-MAIN-V01**. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

> No volume reading has been committed yet. There are no character studies, specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## 2026-12-21 — WW-MAIN-V02 committed

- `WW-TX-0002` closed. The second volume reading (main file and local-unit part), its register annex, the transaction record (section 5 in two part files) and nine preserved contributions were added, and the five registers were extended. The high-water mark moved to `WW-MAIN-V02`; the next candidate is `WW-MAIN-V03`, after the method and architecture review scheduled after this volume.
- Every role was held by one context on Claude Opus 5.5 (high) for the whole volume. Edges the reviewer confirmed became `SAME_REFERENT_CONFIRMED` or `SAME_EVENT_RETOLD`, recorded in `WW-R-0601` to `WW-R-0613`; the other proposed identities stay possible.
- Method and architecture are unchanged.

The following entrypoint paragraphs stood at version 1.3. They are preserved verbatim; they are not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V01**. The next permitted operation is **WW-MAIN-V02**. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

> Committed volume readings: `WW-MAIN-V01` ([reading](readings/WW_MAIN_V01_READING.md), [its local-unit readings](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V01_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md)). There are no character studies, specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## 2026-12-21 — Review after WW-MAIN-V02

- The scheduled method and architecture review is recorded as `WW-GR-0004` in the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions). It adopts measured quotation limits, a check of post-review edits, a volume-level drift check, part files for large documents, identifier extension blocks and `WW-R` rows for V01's confirmed edges; corrects one V01 locator; and defers three changes to analytical standards. Method and architecture text are unchanged.

## 2026-12-21 — WW-MAIN-V03 committed

- `WW-TX-0003` closed under the rules of `WW-GR-0004`. The third volume reading (main file and local-unit part), its register annex, the transaction record (section 5 in two part files) and nine preserved contributions were added, and the five registers were extended. The high-water mark moved to `WW-MAIN-V03`; the next operation is `WW-MAIN-V04`.
- The volume's last chapter shows many Elainas who share name, teacher and earlier encounters. Narrator identity is therefore recorded at two levels: a name level, confirmed where the unit's own text names her, and a journey level, left open across chapters.
- `WW-R-0902` to `WW-R-0912` give the eleven edges that `WW-TX-0001` recorded as confirmed their revision rows with exact quotations, as `WW-GR-0004` required. None was downgraded.
- Method and architecture are unchanged.

The following entrypoint paragraphs stood at version 1.4. They are preserved verbatim; they are not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V02**. The next permitted operation is **WW-MAIN-V03**, now that the review after `WW-MAIN-V02` is recorded as `WW-GR-0004`. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

> Committed volume readings: `WW-MAIN-V01` ([reading](readings/WW_MAIN_V01_READING.md), [its local-unit readings](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V01_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md)); `WW-MAIN-V02` ([reading](readings/WW_MAIN_V02_READING.md), [its local-unit readings](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V02_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md)). There are no character studies, specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## 2026-12-21 — WW-MAIN-V04 committed

- `WW-TX-0004` closed under the rules of `WW-GR-0004`. The fourth volume reading (main file and local-unit part), its register annex, the transaction record (section 5 in two part files) and nine preserved contributions were added, and the five registers were extended. The high-water mark moved to `WW-MAIN-V04`; the next operation is `WW-MAIN-V05`, after which the run procedure schedules a full checkpoint.
- Narrator identity was confirmed at the name level for nine chapters and at the journey level for the chain from chapter 6 to chapter 10 and chapter 1 (`WW-R-1206` to `WW-R-1218`).
- Method and architecture are unchanged.

The following entrypoint paragraphs stood at version 1.5. They are preserved verbatim; they are not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V03**. The next permitted operation is **WW-MAIN-V04**. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

> Committed volume readings: `WW-MAIN-V01` ([reading](readings/WW_MAIN_V01_READING.md), [its local-unit readings](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V01_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md)); `WW-MAIN-V02` ([reading](readings/WW_MAIN_V02_READING.md), [its local-unit readings](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V02_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md)); `WW-MAIN-V03` ([reading](readings/WW_MAIN_V03_READING.md), [its local-unit readings](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V03_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md)). There are no character studies, specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## 2026-12-23 — WW-MAIN-V05 committed

- `WW-TX-0005` closed under the rules of `WW-GR-0004`. The fifth volume reading (main file and local-unit part), its register annex, the transaction record with its section 5 in part files, and the preserved contributions were added, and the five registers were extended. The high-water mark moved to `WW-MAIN-V05`. The full checkpoint after `WW-MAIN-V05` comes next, before `WW-MAIN-V06` is admitted.
- Nineteen confirmation rows were added (`WW-R-1507` to `WW-R-1525`).
- Correction: the entrypoint at version 1.6 listed `WW-MAIN-V03` twice, once with the annex and transaction record of `WW-MAIN-V04`, and had no entry for `WW-MAIN-V04`. The coordinator's closeout script caused this. The list is rebuilt in version 1.7 with one entry per volume. No analytical content was affected.
- The atlas passed the split point set by `WW-GR-0004` (4): the V05 recurrence edges are in `STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md`, and the entrypoint's table links to it.
- Method and architecture are unchanged.

The following entrypoint paragraphs stood at version 1.6. They are preserved verbatim, including the error corrected above; they are not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V04**. The next permitted operation is **WW-MAIN-V05**, followed by the full checkpoint that the run procedure schedules after `WW-MAIN-V05`. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

> Committed volume readings: `WW-MAIN-V01` ([reading](readings/WW_MAIN_V01_READING.md), [its local-unit readings](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V01_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md)); `WW-MAIN-V02` ([reading](readings/WW_MAIN_V02_READING.md), [its local-unit readings](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V02_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md)); `WW-MAIN-V03` ([reading](readings/WW_MAIN_V03_READING.md), [its local-unit readings](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V04_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md)); `WW-MAIN-V03` ([reading](readings/WW_MAIN_V03_READING.md), [its local-unit readings](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V03_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md)). There are no character studies, specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## 2026-12-23 — Full checkpoint WW-CP-01 after WW-MAIN-V05

- The scheduled full checkpoint is committed as a [frozen document](checkpoints/WW_CP_01_CHECKPOINT.md), written by a separately commissioned analyst. Two independent audits of the V01 to V05 registers (71 findings) preceded it, and an independent evaluator tested it in three rounds before its changes were applied and read the registers once more afterwards. Its row is `WW-CP-01` in the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md).
- `WW-GR-0005`, the decision that `WW-GR-0004` deferred, is adopted by the coordinating session. It sets rules on identity, register fields and the revision of claims, and governs from `WW-MAIN-V06` on. Method and architecture text are unchanged; where they differ from it, `WW-GR-0005` governs until they are amended.
- The changes the checkpoint led to stand in the five registers as `WW-R-9001` to `WW-R-9058`: fifteen claims received a second version, five claims, four edges and one open endpoint are new, four edges were lowered in strength, and two forecast results of `WW-MAIN-V05` were corrected (`WW-F-0609` is open again, `WW-F-0610` has weak support). Errors in frozen files are named there; the frozen files themselves are unchanged.
- Twenty-five subjects are qualified for a character monograph and seventy-five are deferred for want of evidence. The monographs are written and reviewed next. `WW-MAIN-V06` is admitted after they are committed.

The following entrypoint paragraph stood at version 1.7. It is preserved verbatim; it is not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V05**. The next permitted operation is **WW-MAIN-V06**, after the full checkpoint that the run procedure schedules after `WW-MAIN-V05` has been committed. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

## 2026-12-23 — Character portraits and second correction batch at WW-CP-01

- The twenty-five subjects that the checkpoint qualified each have an individual portrait under `studies/subjects/`. Each was written from the source and the registers, then reviewed twice in separate contexts: once from the portrait alone for self-containment, and once against the source for fidelity. The finished portraits were then compared with each other. The [acceptance record](checkpoints/WW_CP_01_PORTRAIT_ACCEPTANCE.md) gives the counts and the limits, among them that most of the last small changes were put in with the reviewers' wording and not read by them again. The persona ledger's table `Monograph qualification` has a new row for each, and a corrected row for `WW-SUB-213`, which stays deferred.
- The portrait work found errors in the registers. `WW-R-9059` to `WW-R-9093` correct them: seven claims have a new version (two of them, `WW-C-1502` and `WW-C-1524`, lower in strength), twelve state and knowledge rows are new, three recurrence edges are lowered (`WW-X-1517`, `WW-X-1518`, `WW-X-1560`), and one open endpoint is closed (`WW-OE-1554`). The most consequential correction is `WW-R-9059`: it is エリーゼ who offers to travel together and イレイナ who refuses. Two independent evaluators tested the batch before it was applied and looked at the applied state afterwards.
- The checkpoint document, the volume annexes and the readings are frozen and unchanged. Their errors are named in the errata tables of the [argument register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md).
- With this, the condition for admitting `WW-MAIN-V06` is met.

The following entrypoint paragraph stood at version 1.8. It is preserved verbatim; it is not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V05**. The full checkpoint after that volume, `WW-CP-01`, is committed as a [frozen document](checkpoints/WW_CP_01_CHECKPOINT.md), and its changes stand in the registers. Rules it led to are in gate decision `WW-GR-0005` of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions) and govern from `WW-MAIN-V06` on. The checkpoint qualified twenty-five subjects for a character monograph (table `Monograph qualification` in the [persona ledger](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER.md)). The next permitted operation is **WW-MAIN-V06**, after the monographs of these subjects have been accepted and committed. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

## 2026-12-23 — WW-MAIN-V06 committed

- `WW-TX-0006` closed under the rules of `WW-GR-0004` and, for the first time, `WW-GR-0005`. The sixth volume reading (main file and local-unit part), its register annex, the transaction record and the preserved contributions were added, and the cumulative registers were extended. The high-water mark moved to `WW-MAIN-V06`.
- Three name-tier edges were confirmed (`WW-R-1803` to `WW-R-1805`); `WW-R-1802` was withdrawn before the commit and its number stays unused. `WW-C-9002` has a second version in the annex (`WW-C-9002.v2`, `WW-R-1801`). Five earlier forecasts failed (`WW-F-1202`, `1203`, `1214`, `1508`, `1509`) and two were supported (`WW-F-1506`, `1507`).
- Correction: at version 1.9 the entrypoint still said that there are no character studies, although twenty-five portraits had been committed with it. The coordinator overlooked the sentence. No analytical content was affected.
- Method and architecture are unchanged.

The following entrypoint paragraphs stood at version 1.9. They are preserved verbatim, including the error corrected above; they are not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V05**. The full checkpoint after that volume, `WW-CP-01`, is committed as a [frozen document](checkpoints/WW_CP_01_CHECKPOINT.md), and its changes stand in the registers, with later corrections in `WW-R-9059` and the rows after it. Rules it led to are in gate decision `WW-GR-0005` of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions) and govern from `WW-MAIN-V06` on. The checkpoint qualified twenty-five subjects for a character monograph. All twenty-five are written, reviewed and committed under `studies/subjects/`; the table `Monograph qualification` in the [persona ledger](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER.md) links each one, and the [acceptance record](checkpoints/WW_CP_01_PORTRAIT_ACCEPTANCE.md) states how it was reviewed. The next permitted operation is **WW-MAIN-V06**. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

> Committed volume readings: `WW-MAIN-V01` ([reading](readings/WW_MAIN_V01_READING.md), [its local-unit readings](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V01_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md)); `WW-MAIN-V02` ([reading](readings/WW_MAIN_V02_READING.md), [its local-unit readings](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V02_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md)); `WW-MAIN-V03` ([reading](readings/WW_MAIN_V03_READING.md), [its local-unit readings](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V03_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md)); `WW-MAIN-V04` ([reading](readings/WW_MAIN_V04_READING.md), [its local-unit readings](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V04_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md)); `WW-MAIN-V05` ([reading](readings/WW_MAIN_V05_READING.md), [its local-unit readings](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V05_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md)). There are no character studies, specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## 2026-12-23 — Second division of the story atlas

- The main file of the story atlas was near the split point of `WW-GR-0004` (4). The full blocks of the recurrence edges `WW-X-0301` to `WW-X-1226` (WW-MAIN-V01 to V04) moved without a change of wording to `STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_03.md`; an index of them stands in their old place. The entrypoint's table links to the new part (entrypoint version 1.11).
- No analytical content, method or architecture changed.

## 2026-12-23 — English analytical prose with translated quotations

- On the owner's instruction the run applies sections 15.6 to 15.10 of the handoff contract (version 1.4). `WW-GR-0006` in the boundary register records the decision; section 3 of the method (version 1.4) and the locator grammar of the source register carry it.
- It applies from `WW-MAIN-V07`, which was in review when the instruction came. Material accepted before stays in Japanese and unchanged.
- `WW-MAIN-V07` was admitted as `WW-TX-0007` (OPEN).

## 2026-12-23 — WW-MAIN-V07 committed

- `WW-TX-0007` closed. The reading (main file and local-unit part), its register annex, the transaction record and the preserved contributions were added, and the cumulative registers were extended. The high-water mark moved to `WW-MAIN-V07`.
- First volume published in English, with translated quotations (`WW-GR-0006`). The reading was reviewed in Japanese (66 findings), written in English from the reviewed text, and reviewed again (34 findings, none material, and a last check of the sentences written at closeout).
- Fourteen edges were confirmed: ten of the same person or place, with the tier stated in each row, and four of the same event told again. `WW-X-1818` of `WW-MAIN-V06` was confirmed at the name tier (`WW-R-2109`). `WW-C-9002` has a third version, and `WW-C-1824` and `WW-C-1825` have second versions, in the evidence register. `WW-R-2104` stays unused.
- Of the forecasts still open, eighteen were closed by this volume: five supported, thirteen failed.
- Method and architecture are unchanged by this volume.

The following entrypoint paragraphs stood at version 1.11. They are preserved verbatim; they are not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V06**. The full checkpoint after `WW-MAIN-V05`, `WW-CP-01`, is committed as a [frozen document](checkpoints/WW_CP_01_CHECKPOINT.md), and its changes stand in the registers, with later corrections in `WW-R-9059` and the rows after it. Rules it led to are in gate decision `WW-GR-0005` of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions) and govern from `WW-MAIN-V06` on. The checkpoint qualified twenty-five subjects for a character monograph. All twenty-five are written, reviewed and committed under `studies/subjects/`; the table `Monograph qualification` in the [persona ledger](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER.md) links each one, and the [acceptance record](checkpoints/WW_CP_01_PORTRAIT_ACCEPTANCE.md) states how it was reviewed. The next permitted operation is **WW-MAIN-V07**. The next full checkpoint follows `WW-MAIN-V10`. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

> Committed volume readings: `WW-MAIN-V01` ([reading](readings/WW_MAIN_V01_READING.md), [its local-unit readings](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V01_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md)); `WW-MAIN-V02` ([reading](readings/WW_MAIN_V02_READING.md), [its local-unit readings](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V02_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md)); `WW-MAIN-V03` ([reading](readings/WW_MAIN_V03_READING.md), [its local-unit readings](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V03_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md)); `WW-MAIN-V04` ([reading](readings/WW_MAIN_V04_READING.md), [its local-unit readings](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V04_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md)); `WW-MAIN-V05` ([reading](readings/WW_MAIN_V05_READING.md), [its local-unit readings](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V05_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md)); `WW-MAIN-V06` ([reading](readings/WW_MAIN_V06_READING.md), [its local-unit readings](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V06_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0006/WW_TX_0006_TRANSACTION_RECORD.md)). Twenty-five character portraits at the boundary of `WW-MAIN-V05` stand under `studies/subjects/`, listed in the persona ledger's table `Monograph qualification`. There are no specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## 2026-12-23 — Division of the evidence, argument and revision register

- The register was near the split point of `WW-GR-0004` (4). All full revision blocks (`WW-R`) moved without a change of wording to `EVIDENCE_ARGUMENT_AND_REVISION_REGISTER_PART_02.md`; an index of them stands in their old place. The entrypoint's table links to the new part.
- No analytical content, method or architecture changed.

## 2026-12-23 — WW-MAIN-V08 committed

- `WW-TX-0008` closed. The reading (main file and local-unit part), its register annex, the transaction record and the preserved contributions were added, and the cumulative registers were extended. The high-water mark moved to `WW-MAIN-V08`.
- First volume written in English from the first file. It was read by the critical reviewer (63 findings) and by a separate consistency reader (63 findings); the changed text was checked again by both before the commit.
- Nineteen of forty-five edges were confirmed, none of them joining narrators of different volumes at the journey tier: persons at the name tier or through an event, one line of experience between chapters 2 and 5, one event told again and the comet as an object. Each has its revision row.
- Two open endpoints of earlier volumes close at the name tier: `WW-OE-0489`, the promise to meet again (`WW-R-2426`), and `WW-OE-0696`, the reaction to cats (`WW-R-2406`). `WW-C-9002` has a fourth version, `WW-C-1824` and `WW-C-1825` have third versions.
- Of the forecasts still open, twelve were closed by this volume: six came true or were borne out, six failed. Eleven new ones are frozen, `WW-F-2401` to `WW-F-2411`.
- Two accounts of how フラン became a disciple, in `WW-MAIN-V05` and in this volume, do not agree. The conflict is recorded as unresolved (`WW-X-2442`).
- Method and architecture are unchanged by this volume.

The following entrypoint paragraphs stood at version 1.13. They are preserved verbatim; they are not current state.

> **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Run `WW-RUN-20261211-A` is **active**: a continuous sequential reading of the Japanese main volumes `WW-MAIN-V01` through `WW-MAIN-V25`, one volume per transaction. The committed high-water mark is **WW-MAIN-V07**. The full checkpoint after `WW-MAIN-V05`, `WW-CP-01`, is committed as a [frozen document](checkpoints/WW_CP_01_CHECKPOINT.md), and its changes stand in the registers, with later corrections in `WW-R-9059` and the rows after it. Rules it led to are in gate decision `WW-GR-0005` of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions) and govern from `WW-MAIN-V06` on. From `WW-MAIN-V07` the analysis is written in English with translated quotations (`WW-GR-0006`); what was accepted before stands in Japanese. The checkpoint qualified twenty-five subjects for a character monograph. All twenty-five are written, reviewed and committed under `studies/subjects/`; the table `Monograph qualification` in the [persona ledger](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER.md) links each one, and the [acceptance record](checkpoints/WW_CP_01_PORTRAIT_ACCEPTANCE.md) states how it was reviewed. The next permitted operation is **WW-MAIN-V08**. The next full checkpoint follows `WW-MAIN-V10`. The open lock is a precondition for the authorized run and admits nothing by itself. No owner architecture approval, owner acceptance of findings, literary synthesis acceptance, reconstruction readiness or promotion of the architecture beyond INITIAL is claimed. Earlier entrypoint text is kept verbatim in the [project changelog](PROJECT_CHANGELOG.md).

> Committed volume readings: `WW-MAIN-V01` ([reading](readings/WW_MAIN_V01_READING.md), [its local-unit readings](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V01_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md)); `WW-MAIN-V02` ([reading](readings/WW_MAIN_V02_READING.md), [its local-unit readings](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V02_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md)); `WW-MAIN-V03` ([reading](readings/WW_MAIN_V03_READING.md), [its local-unit readings](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V03_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md)); `WW-MAIN-V04` ([reading](readings/WW_MAIN_V04_READING.md), [its local-unit readings](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V04_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md)); `WW-MAIN-V05` ([reading](readings/WW_MAIN_V05_READING.md), [its local-unit readings](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V05_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md)); `WW-MAIN-V06` ([reading](readings/WW_MAIN_V06_READING.md), [its local-unit readings](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V06_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0006/WW_TX_0006_TRANSACTION_RECORD.md)); `WW-MAIN-V07` ([reading](readings/WW_MAIN_V07_READING.md), [its local-unit readings](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md), [register annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md), [transaction record](transactions/WW-TX-0007/WW_TX_0007_TRANSACTION_RECORD.md)). Twenty-five character portraits at the boundary of `WW-MAIN-V05` stand under `studies/subjects/`, listed in the persona ledger's table `Monograph qualification`. There are no specialist studies, synthetic reconstructions or prior analytical generations. A later topical search must return through this authority route before using any derived output.

## 2026-12-23 — Division of the persona ledger

- The ledger was near the split point of `WW-GR-0004` (4). The subject state routes and the directed tie index moved without a change of wording to `PERSONA_RELATIONSHIP_AND_VOICE_LEDGER_PART_02.md`; a note stands in the place of each. The entrypoint's table links to the new part.
- No analytical content, method or architecture changed.

## 2026-12-23 — Corrections after the review of pull request 1071

- `WW-F-2109` and `WW-F-2113`: a note in the evidence register sets out the cases that neither the prediction nor its printed condition for failing covers, and calls them indeterminate; the same reading is named for five more forecasts with a term. The frozen words are unchanged. The note was written after the run had read `WW-MAIN-V09` locally and says so.
- `WW-OE-0655`, whether サヤ and イレイナ meet again, is closed at the name tier (`WW-R-2701`). The journey tier stays open (`WW-X-1551`). The row was decided in `WW-TX-0009` on passages of V02, V03 and V05 and is brought forward word for word; nothing else of that transaction is published here.
- `WW-GR-0007` records the owner's authorizations for publication, and the entrypoint links to it. The instruction of 2026-12-11 is kept as given.
- No reading, annex, portrait or other frozen artifact changed. Method and architecture are unchanged.
