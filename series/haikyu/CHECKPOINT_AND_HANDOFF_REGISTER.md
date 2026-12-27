---
title: "Haikyu!! — Checkpoint and Handoff Register"
artifact_id: HQ_CHECKPOINT_REGISTER
artifact_type: checkpoint_handoff_register
version: "1.6"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: HQ-INITIAL
authority_scope: "INITIAL-generation register rules and current view, plus the rows accepted through the frontier recorded in CURRENT_STATE_AND_CORPUS_MAP.md"
source_boundary: "Japanese colour-edition main V01–V45 in accepted order; the admitted frontier is stated in CURRENT_STATE_AND_CORPUS_MAP.md. 10th Chronicle and Final Guidebook are a separately admitted lane"
created: 2026-11-07
last_updated: 2026-12-27
---

# Checkpoint and handoff register

## Responsibility and schemas

Run `HQ-RUN-20261226-COL-V01-V45` is active; the accepted frontier is stated in the [current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). This register prevents a long source sequence from being mistaken for a completed analytical corpus.

| Record / key | Required fields |
|---|---|
| Unit transaction `HQ-TX-nnnn` | Actual authorization; exact unit/witness; entry/exit frontier; full reading; all six register deltas or scoped no-change; page/retrieval/modality debt; name/reference sample/findings; reviewer/disposition; next permitted operation |
| Checkpoint `HQ-CP-nn` | Authorized tranche; full input paths/digests/authority; frozen individual/collective/relationship/knowledge/visual states; prospective claims/forecasts; reconciliation report; contradictions and role gaps; remaining limits |
| Dependency `HQ-DEP-nnnn` | Upstream witness/page/evidence/claim; downstream argument/state/study/model; change trigger; review owner; OPEN/RESOLVED_WITH_ROUTE/ACCEPTED_LIMITATION; exact resolution |
| Role gap `HQ-RG-nnnn` | Required analytical dimension; actual coverage and missing ordinary/relationship/linguistic/visual contexts; synthesis effect; targeted source return or specialist; justification if no independent specialist; acceptance criterion |
| Handoff `HQ-HO-nnnn` | Base snapshot; complete input/output paths/digests; witness/admission/knowledge boundary; role and mutable owner; full transfer receipt; returned change/evidence manifest; base/candidate/current drift; acceptance and remaining obligations |
| Gate review `HQ-GR-nnnn` | H0–H12; actual input boundary and reviewed evidence; reviewer/independence; defects; pass/hold/bounded acceptance; next permitted action |

## Closeout and anti-compression review

`HQ-TX` carries the [independent reading receipt](HQ_SYNTHESIS_ARCHITECTURE.md#independent-source-reading). Record each person's assignment, independent context, actual exposure, inspected material and precise locators. Preserve the material observations, rival explanations, counterexamples, challenges and remaining debts, with the principal's grounds for adopting, qualifying, rejecting or leaving each finding open. Link the full argument and any affected claim revisions. Record observed settings only when known.

Accept a future full reading and synchronized registers atomically. Verify actual page coverage, central retrieval, action-time inference, ordinary controls, language/form arguments, serious rivals and the bounded name/reference check. Missing pages or unresolved required modality stay explicit debts.

An authorized run sets checkpoint cadence and a restart boundary; architecture's five-volume ceiling proposal does not create a run. Each checkpoint preserves full readings and state histories. Source completion, longitudinal reconciliation, role readiness and convergence remain independent.

A handoff carries full files, not only conclusions. Under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md), the receiver verifies exact inputs and limits; the integrator compares handed-off base, candidate and current target before acceptance. Check that causal steps, ordinary-life evidence, linguistic ambiguity, directed relationships and counterarguments survived. One owner updates this mutable register.

## Run authorization and gate reviews

**HQ-GR-0001, H0 foundation, 2026-12-26. Result: pass with amendments.** An independent auditor in a separate context read the governing policies and all foundation files and judged each of the sixteen duties. All are discharged, and the standing reading team satisfies the topology policy. The auditor required wording that no longer describes the project as metadata-only, 47 source receipts, a rule against unmanageable register growth, coverage rows by page range, and name evidence in the identity schema. These amendments were made in the opening transaction. The auditor did not examine legibility beyond two pages, any volume's completeness, or the companions.

**HQ-GR-0002, H1 admission, 2026-12-26. Result: pass for the main volumes.**

| Item | Record |
|---|---|
| Owner authorization | Instruction of 2026-12-26 to execute the full sequential analysis: `continuous_sequential`, HQ-COL-V01 to HQ-COL-V45, one volume per unit, no confirmation between volumes. It also accepts the verified foundation for use and authorizes narrow series-local amendments |
| Later phase | Chronicle and Final Guidebook after V45 and a frozen main-only checkpoint, with their own admission record and run state. No companion content is opened before that |
| Outside the run | MACRP, PACTRIH, capability grading, adaptation comparison, anime, monochrome edition, translations and external sources |
| Checkpoints | At most five volumes apart; earlier when the evidence calls for it. Interim synthesis belongs in the checkpoint documents |
| Restart point | Last accepted `HQ-TX` record and the committed high-water mark |
| Participants per volume | A principal who inspects every page, writes the reading and owns the registers; an independent collective-action specialist; a distinct critical reviewer who records observations before seeing the draft, reviews the draft, and gives a verdict on the final. Separate execution contexts, each with direct access to the page images. The run coordinator commits and advances the frontier only after an accepting verdict. Main volumes are not eligible for the reduced configuration |
| Image capability | STILL_IMAGE inspection verified in the coordinating context and in a separate agent context on V01 pages, including furigana and small balloons. At 760x1200 (V01–V20) drawn sound words can be misread at page size, so they are checked on an enlarged crop before quotation. The larger page size of V21–V45 is to be tested when V21 is admitted |
| Prior exposure | The participants' models have general prior familiarity with this well-known series. Forecasts therefore carry limited prospective credit, and remembered facts are not evidence |

**HQ-GR-0003, H3 longitudinal and H4 claims, partial at the end of V05, 2026-12-26. Result: ACCEPTED.**

| Item | Record |
|---|---|
| Boundary and evidence | HQ-COL-V01 to HQ-COL-V05; five readings, six partitions, six root registers; 198 images reopened, 20 of them after the review; [checkpoint 01](checkpoints/HQ_CP01.md) |
| H3 at this boundary | Team, persons, ties, knowledge, language and form reconciled across the five volumes; one supposed contradiction cleared |
| H4 at this boundary | All thirty live claims judged; ten changed, four new; revisions propagated to the root views |
| Defects found | Two slips in the V05 reading, corrected; one over-general negative each in the V04 and V05 readings, qualified in HQ-R-0042 and HQ-R-0044; four claims whose subject had drifted |
| Limits | Partial by construction: 5 of 45 volumes. No claim of role readiness; author and reviewer are contexts of related models |
| Next permitted action | After an accepting verdict, HQ-COL-V06 |

**HQ-GR-0004, H3 longitudinal and H4 claims, partial at the end of V10, 2026-12-27. Result: ACCEPTED.**

| Item | Record |
|---|---|
| Boundary and evidence | HQ-COL-V06 to HQ-COL-V10 with the state of checkpoint 01; five readings, six partitions, six root registers; 186 images reopened; [checkpoint 02](checkpoints/HQ_CP02.md) |
| H3 at this boundary | Team, persons, ties, knowledge, language and form reconciled across V06 to V10 and compared with checkpoint 01; the conflict of printed dates stays open |
| H4 at this boundary | All thirty-two live claims judged; nine revised, one downgraded, one strengthened, one open, twenty preserved, three new, one proposal not admitted; revisions propagated to the root views |
| Defects found | No plain slip in a reading; three qualifications (HQ-R-0107 to HQ-R-0109); one claim preserved although its own test was nearly met (HQ-C-0021); two pairs of claims that reported the same facts |
| Limits | Partial by construction: 10 of 45 volumes. Of V01 to V05 only twelve images reopened, by the reviewer, four of them also by the author after the review. Readiness outcomes are interim; author and reviewer are contexts of related models |
| Next permitted action | After an accepting verdict, HQ-COL-V11 |

**HQ-GR-0005, H3 longitudinal and H4 claims, partial at the end of V15, 2026-12-27. Result: ACCEPTED.**

| Item | Record |
|---|---|
| Boundary and evidence | HQ-COL-V11 to HQ-COL-V15 with the state of checkpoints 01 and 02; five readings, six partitions, six root registers; 196 images reopened; [checkpoint 03](checkpoints/HQ_CP03.md) |
| H3 at this boundary | Team, persons, ties, knowledge, language and form reconciled across V11 to V15 and compared with checkpoint 02; the conflict of printed dates stays open |
| H4 at this boundary | All thirty-two live claims judged: twelve revised, one merged, five downgraded, one open, thirteen preserved; one new; revisions propagated to the root views |
| Defects found | One plain slip in a reading, corrected (HQ-R-0181); four qualifications (HQ-R-0182 to HQ-R-0185); two claims whose own test had already been met in an earlier accepted volume; long claims that had become lists |
| Limits | Partial by construction: 15 of 45 volumes. 190 of the block's 1,037 images and six of V01 to V10 reopened. Readiness outcomes are interim; author and reviewer are contexts of related models |
| Next permitted action | After an accepting verdict, HQ-COL-V16 |

**HQ-GR-0006, H3 longitudinal and H4 claims, partial at the end of V20, 2026-12-27. Result: ACCEPTED.**

| Item | Record |
|---|---|
| Boundary and evidence | HQ-COL-V16 to HQ-COL-V20 with the state of checkpoints 01 to 03; five readings, six partitions, six root registers; 188 images reopened; [checkpoint 04](checkpoints/HQ_CP04.md) |
| H3 at this boundary | Team, persons, ties, knowledge, language and form reconciled across V16 to V20 and compared with checkpoint 03; the conflict of printed dates stays open |
| H4 at this boundary | All twenty-two live claims judged: eleven revised, one downgraded, one merged, one closed, eight preserved, four of these as dormant; none new; revisions propagated to the root views |
| Defects found | No plain slip in a reading; six qualifications (HQ-R-0283 to HQ-R-0288), among them a count that lacked a case, a test already met in its own volume, and a readiness row unreviewed since V02 |
| Limits | Partial by construction: 20 of 45 volumes. 166 of the block's 1,001 images and 22 of V01 to V15 reopened. The block ends inside a match. Readiness outcomes are interim; author and reviewer are contexts of related models |
| Next permitted action | After an accepting verdict, HQ-COL-V21 |

## Current view

| Item | State |
|---|---|
| Last transaction | `HQ-TX-0025`, HQ-COL-V25; rows in the [V21–V25 partition](ledgers/HQ_TRANSACTIONS_V21_V25.md), earlier ones in the [V16–V20](ledgers/HQ_TRANSACTIONS_V16_V20.md), [V11–V15](ledgers/HQ_TRANSACTIONS_V11_V15.md), [V06–V10](ledgers/HQ_TRANSACTIONS_V06_V10.md) and [V01–V05](ledgers/HQ_TRANSACTIONS_V01_V05.md) partitions |
| Last checkpoint | [`HQ-CP-04`](checkpoints/HQ_CP04.md), V16 to V20, ACCEPTED; before it [`HQ-CP-03`](checkpoints/HQ_CP03.md), V11 to V15, [`HQ-CP-02`](checkpoints/HQ_CP02.md), V06 to V10, and [`HQ-CP-01`](checkpoints/HQ_CP01.md), V01 to V05, ACCEPTED |
| Readings | [Volume 01](readings/HQ_COL_V01_READING.md), 1.0; [Volume 02](readings/HQ_COL_V02_READING.md), 1.0; [Volume 03](readings/HQ_COL_V03_READING.md), 1.0; [Volume 04](readings/HQ_COL_V04_READING.md), 1.0; [Volume 05](readings/HQ_COL_V05_READING.md), 1.1; [Volume 06](readings/HQ_COL_V06_READING.md), 1.0; [Volume 07](readings/HQ_COL_V07_READING.md), 1.0; [Volume 08](readings/HQ_COL_V08_READING.md), 1.0; [Volume 09](readings/HQ_COL_V09_READING.md), 1.0; [Volume 10](readings/HQ_COL_V10_READING.md), 1.0; [Volume 11](readings/HQ_COL_V11_READING.md), 1.0; [Volume 12](readings/HQ_COL_V12_READING.md), 1.0; [Volume 13](readings/HQ_COL_V13_READING.md), 1.0; [Volume 14](readings/HQ_COL_V14_READING.md), 1.1; [Volume 15](readings/HQ_COL_V15_READING.md), 1.0; [Volume 16](readings/HQ_COL_V16_READING.md), 1.0; [Volume 17](readings/HQ_COL_V17_READING.md), 1.0; [Volume 18](readings/HQ_COL_V18_READING.md), 1.0; [Volume 19](readings/HQ_COL_V19_READING.md), 1.0; [Volume 20](readings/HQ_COL_V20_READING.md), 1.0; [Volume 21](readings/HQ_COL_V21_READING.md), 1.0; [Volume 22](readings/HQ_COL_V22_READING.md), 1.1; [Volume 23](readings/HQ_COL_V23_READING.md), 1.0; [Volume 24](readings/HQ_COL_V24_READING.md), 1.0; [Volume 25](readings/HQ_COL_V25_READING.md), 1.0 |
| Character qualification | QUALIFIED_PENDING: Hinata, Kageyama, Sugawara, Azumane, Sawamura, Ikejiri, Oikawa, Yachi, Tsukishima, Yamaguchi, Ukai Keishin, Ennoshita, Akiteru, Nakashima, Iwaizumi, and since checkpoint 04 Ushijima, Tendō, Tashiro and Nishinoya (HQ-RG-0089, 0090, 0082, 0083). DEFERRED_EVIDENCE: all other subjects with a row; nearest to a change are Washijō with Saitō (HQ-RG-0107), Shirabu (0092), Kyōtani (0081), Tanaka (0084), Yahaba (0068), Takeda (0047), Bokuto with Akaashi (0094), Lev with Shibayama (0098) and Misaki (0056); evidence has grown for Daishō with Numai and Kuguri (0099), Kuroo with Yaku (0100) and Yamamoto with Akane (0101), Goshiki (0105), Anabara (0104), and in V25 for Hyakuzawa (0106), the players of the youth camp, above all Miya (0108), Koganegawa with Futakuchi and Aone (0109) and Kindaichi with Kunimi (0110). No portrait written |
| Specialist question | What a call does within a rally, and how a setter is read: earned (HQ-RG-0087). Relationship study of Hinata and Kageyama: earned; that the quarrel be discussed is no longer a condition (HQ-RG-0088). By decision of the coordinator both are commissioned after the main corpus is closed and frozen, with the monographs, because a study at one third of the corpus would have to be redone; both are reassessed at each checkpoint, next at checkpoint 05 |
| Debts carried forward | HQ-D-0001 to HQ-D-0003, HQ-D-0005, HQ-D-0006, HQ-D-0008; minor score and paratext debts in the partitions; HQ-DEP-0014, which takes the place of HQ-DEP-0013 |
| Next | Checkpoint 05, then HQ-COL-V26 |

## Current gates

| Gate | Current state | Required completion evidence |
|---|---|---|
| H0 foundation | PASSED WITH AMENDMENTS 2026-12-26 (`HQ-GR-0001`) | Independent sixteen-duty/source/schema/depth review |
| H1 admission | PASSED 2026-12-26 for the main volumes (`HQ-GR-0002`); companions not admitted | Owner-bounded scope, verified source/capability, OPEN precondition |
| H2 sequential | IN PROGRESS: 25 of 45 volumes accepted (5009 of 8,975 images) | Actual page inspection/full transactions |
| H3 longitudinal | PARTIAL at V01–V05 (`HQ-GR-0003`), ACCEPTED, and at V06–V10 (`HQ-GR-0004`), ACCEPTED; at V11–V15 (`HQ-GR-0005`), ACCEPTED; at V16–V20 (`HQ-GR-0006`), ACCEPTED | Individual/collective/relationship, time/knowledge and form reconciliation |
| H4 claims | PARTIAL at V01–V05 (`HQ-GR-0003`), ACCEPTED, and at V06–V10 (`HQ-GR-0004`), ACCEPTED; at V11–V15 (`HQ-GR-0005`), ACCEPTED; at V16–V20 (`HQ-GR-0006`), ACCEPTED | Central retrieval and propagated revisions |
| H5 role readiness | NOT_STARTED as a gate; interim outcomes in HQ-RG-0001 to HQ-RG-0110 | Character/specialist coverage and explicit gap decisions |
| H6 specialists | NOT_STARTED | Full scoped outputs |
| H7 convergence | NOT_STARTED | Conflicts/dependencies addressed; justified no-specialist route if applicable |
| H8 synthesis readiness | NOT_STARTED | Full adequate inputs and stable boundary |
| H9 synthesis acceptance | NOT_STARTED | Sustained integrated interpretation |
| H10 reconstruction | NOT_ASSESSED | Independent exposure-controlled tests; retrospective exercises correctly labeled |
| H11 final validation | NOT_ASSESSED | Actual-file source/authority/depth/name/reference checks |
| H12 release/freeze | NOT_ASSESSED | Defined immutable set, limits, routes and designated integration acceptance |

## Initialized dependencies and history

| ID | Upstream limitation | Affected responsibilities | State / closure |
|---|---|---|---|
| HQ-DEP-A001 | HQ-SG-004 per-volume legibility and component mapping (bytes and page order verified 2026-12-26) | Every evidence and coverage claim | OPEN for volumes not yet accepted; closed volume by volume in `HQ-TX` |
| HQ-DEP-A002 | HQ-SG-002 colour provenance/equivalence unknown | Visual/edition arguments and derivatives | OPEN; bound to supplied colour witness until comparative verification |
| HQ-DEP-A003 | HQ-SG-003 companion boundary unknown | Prospective knowledge and character facts | OPEN; component classification and separate admission |
| HQ-DEP-A004 | Narrative, ordinary, ensemble and voice evidence complete for V01 to V25 only | All studies/synthesis/models | OPEN; reconciled in checkpoints 01 to 04; school life first seen at length in V08, home life in V09 |

Append actual results with their input boundary. Never fabricate hashes, run authorization, model settings or review outcomes. Preserve past holds and displaced reasoning. Git/workflow receipts own volatile publication state; the current entrypoint remains a present router.

| History ID | Date | Operation | Result |
|---|---|---|---|
| HQ-INT-H001 | 2026-11-07 | Initialized transactions, checkpoints, dependencies, roles and transfer | CLOSED bootstrap; all substantive source/synthesis/evaluation work unstarted |
| HQ-INT-H002 | 2026-12-26 | Opened for run HQ-RUN-20261226-COL-V01-V45 | Accepted rows go to five-volume partitions `ledgers/HQ_TRANSACTIONS_Vaa_Vbb.md`; this file keeps schemas, rules and the compact current view |
| HQ-INT-H003 | 2026-12-26 | Volume 01 reading and register changes prepared as `HQ-TX-0001` | ACCEPTED; frontier advanced to HQ-COL-V01 |
| HQ-INT-H004 | 2026-12-26 | Volume 02 reading and register changes prepared as `HQ-TX-0002` | Volume 02 integrated under `HQ-TX-0002`; its disposition is kept in the transaction partition |
| HQ-INT-H005 | 2026-12-26 | Volume 03 reading and register changes prepared as `HQ-TX-0003` | Volume 03 integrated under `HQ-TX-0003`; its disposition is kept in the transaction partition |
| HQ-INT-H006 | 2026-12-26 | Volume 04 reading and register changes prepared as `HQ-TX-0004` | Volume 04 integrated under `HQ-TX-0004`; its disposition is kept in the transaction partition |
| HQ-INT-H007 | 2026-12-26 | Volume 05 reading and register changes prepared as `HQ-TX-0005` | Volume 05 integrated under `HQ-TX-0005`; its disposition is kept in the transaction partition |
| HQ-INT-H008 | 2026-12-26 | Checkpoint 01 prepared as `HQ-CP-01` with gate row `HQ-GR-0003` | ACCEPTED; the frontier stays at HQ-COL-V05 |
| HQ-INT-H009 | 2026-12-26 | Volume 06 reading and register changes prepared as `HQ-TX-0006` | Volume 06 integrated under `HQ-TX-0006`; its disposition is kept in the transaction partition |
| HQ-INT-H010 | 2026-12-26 | Volume 07 reading and register changes prepared as `HQ-TX-0007` | Volume 07 integrated under `HQ-TX-0007`; its disposition is kept in the transaction partition |
| HQ-INT-H011 | 2026-12-27 | Volume 08 reading and register changes prepared as `HQ-TX-0008` | Volume 08 integrated under `HQ-TX-0008`; its disposition is kept in the transaction partition |
| HQ-INT-H012 | 2026-12-27 | Volume 09 reading and register changes prepared as `HQ-TX-0009` | Volume 09 integrated under `HQ-TX-0009`; its disposition is kept in the transaction partition |
| HQ-INT-H013 | 2026-12-27 | Volume 10 reading and register changes prepared as `HQ-TX-0010` | Volume 10 integrated under `HQ-TX-0010`; its disposition is kept in the transaction partition |
| HQ-INT-H014 | 2026-12-27 | Checkpoint 02 prepared as `HQ-CP-02` with gate row `HQ-GR-0004` | ACCEPTED; the frontier stays at HQ-COL-V10 |
| HQ-INT-H015 | 2026-12-27 | Volume 11 reading and register changes prepared as `HQ-TX-0011` | Volume 11 integrated under `HQ-TX-0011`; its disposition is kept in the transaction partition |
| HQ-INT-H016 | 2026-12-27 | Volume 12 reading and register changes prepared as `HQ-TX-0012` | Volume 12 integrated under `HQ-TX-0012`; its disposition is kept in the transaction partition |
| HQ-INT-H017 | 2026-12-27 | Volume 13 reading and register changes prepared as `HQ-TX-0013` | Volume 13 integrated under `HQ-TX-0013`; its disposition is kept in the transaction partition |
| HQ-INT-H018 | 2026-12-27 | Volume 14 reading and register changes prepared as `HQ-TX-0014` | Volume 14 integrated under `HQ-TX-0014`; its disposition is kept in the transaction partition |
| HQ-INT-H019 | 2026-12-27 | Volume 15 reading and register changes prepared as `HQ-TX-0015` | Volume 15 integrated under `HQ-TX-0015`; its disposition is kept in the transaction partition |
| HQ-INT-H020 | 2026-12-27 | Checkpoint 03 prepared as `HQ-CP-03` with gate row `HQ-GR-0005` | ACCEPTED; the frontier stays at HQ-COL-V15 |
| HQ-INT-H021 | 2026-12-27 | Volume 16 reading and register changes prepared as `HQ-TX-0016` | Volume 16 integrated under `HQ-TX-0016`; its disposition is kept in the transaction partition |
| HQ-INT-H022 | 2026-12-27 | Volume 17 reading and register changes prepared as `HQ-TX-0017` | Volume 17 integrated under `HQ-TX-0017`; its disposition is kept in the transaction partition |
| HQ-INT-H023 | 2026-12-27 | Volume 18 reading and register changes prepared as `HQ-TX-0018` | Volume 18 integrated under `HQ-TX-0018`; its disposition is kept in the transaction partition |
| HQ-INT-H024 | 2026-12-27 | Volume 19 reading and register changes prepared as `HQ-TX-0019` | Volume 19 integrated under `HQ-TX-0019`; its disposition is kept in the transaction partition |
| HQ-INT-H025 | 2026-12-27 | Volume 20 reading and register changes prepared as `HQ-TX-0020` | Volume 20 integrated under `HQ-TX-0020`; its disposition is kept in the transaction partition |
| HQ-INT-H026 | 2026-12-27 | Checkpoint 04 prepared as `HQ-CP-04` with gate row `HQ-GR-0006` | ACCEPTED; the frontier stays at HQ-COL-V20 |
| HQ-INT-H027 | 2026-12-27 | Volume 21 reading and register changes prepared as `HQ-TX-0021` | Volume 21 integrated under `HQ-TX-0021`; its disposition is kept in the transaction partition |
| HQ-INT-H028 | 2026-12-27 | Volume 22 reading and register changes prepared as `HQ-TX-0022` | Volume 22 integrated under `HQ-TX-0022`; its disposition is kept in the transaction partition |
| HQ-INT-H029 | 2026-12-27 | Volume 23 reading and register changes prepared as `HQ-TX-0023` | Volume 23 integrated under `HQ-TX-0023`; its disposition is kept in the transaction partition |
| HQ-INT-H030 | 2026-12-27 | Volume 24 reading and register changes prepared as `HQ-TX-0024` | Volume 24 integrated under `HQ-TX-0024`; its disposition is kept in the transaction partition |
| HQ-INT-H031 | 2026-12-27 | Volume 25 reading and register changes prepared as `HQ-TX-0025` | Volume 25 integrated under `HQ-TX-0025`; its disposition is kept in the transaction partition |
