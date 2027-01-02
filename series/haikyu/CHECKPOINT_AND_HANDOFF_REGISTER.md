---
title: "Haikyu!! — Checkpoint and Handoff Register"
artifact_id: HQ_CHECKPOINT_REGISTER
artifact_type: checkpoint_handoff_register
version: "1.11"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: HQ-INITIAL
authority_scope: "INITIAL-generation register rules and current view, plus the rows accepted through the frontier recorded in CURRENT_STATE_AND_CORPUS_MAP.md"
source_boundary: "Japanese colour-edition main V01–V45 in accepted order; the admitted frontier is stated in CURRENT_STATE_AND_CORPUS_MAP.md. 10th Chronicle and Final Guidebook are a separately admitted lane"
created: 2026-11-07
last_updated: 2027-01-02
---

# Checkpoint and handoff register

## Responsibility and schemas

Run `HQ-RUN-20261226-COL-V01-V45` is completed at its boundary, HQ-COL-V45, with the acceptance of `HQ-CP-09`; the accepted frontier is stated in the [current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). This register prevents a long source sequence from being mistaken for a completed analytical corpus.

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

**HQ-GR-0003 to HQ-GR-0007, H3 longitudinal and H4 claims, partial, at the ends of V05, V10, V15, V20 and V25. Result of each: ACCEPTED.** The full blocks are in the [V31–V35 partition](ledgers/HQ_TRANSACTIONS_V31_V35.md#moved-out-of-the-root-view-at-checkpoint-07).

| ID | Boundary | Images reopened | Claims judged | Slips found in readings |
|---|---|---|---|---|
| HQ-GR-0003, 2026-12-26 | V01 to V05, [checkpoint 01](checkpoints/HQ_CP01.md) | 198 | Thirty | Two, corrected; two qualifications (HQ-R-0042, HQ-R-0044) |
| HQ-GR-0004, 2026-12-27 | V06 to V10, [checkpoint 02](checkpoints/HQ_CP02.md) | 186 | Thirty-two | None; three qualifications (HQ-R-0107 to HQ-R-0109) |
| HQ-GR-0005, 2026-12-27 | V11 to V15, [checkpoint 03](checkpoints/HQ_CP03.md) | 196 | Thirty-two | One, corrected (HQ-R-0181); four qualifications (HQ-R-0182 to HQ-R-0185) |
| HQ-GR-0006, 2026-12-27 | V16 to V20, [checkpoint 04](checkpoints/HQ_CP04.md) | 188 | Twenty-two | None; six qualifications (HQ-R-0283 to HQ-R-0288) |
| HQ-GR-0007, 2026-12-27 | V21 to V25, [checkpoint 05](checkpoints/HQ_CP05.md) | 768 | Twenty-one | One, corrected (HQ-R-0380) |

**HQ-GR-0008, H3 longitudinal and H4 claims, partial at the end of V30, 2026-12-28. Result: ACCEPTED.**

| Item | Record |
|---|---|
| Boundary and evidence | HQ-COL-V26 to HQ-COL-V30 with the state of checkpoints 01 to 05; five readings, six partitions, six root registers; 370 images reopened; [checkpoint 06](checkpoints/HQ_CP06.md) |
| H3 at this boundary | Team, persons, ties, knowledge, language and form reconciled across V26 to V30 and compared with checkpoint 05, whose limit is lifted in part; no single development found across the block; the conflict of printed dates stays open |
| H4 at this boundary | All nineteen live claims judged: three revised, thirteen preserved, three set dormant; four dormant preserved; none new; revisions propagated to the root views |
| Defects found | No plain slip in a reading; one claim contradicted by a page of its own block (HQ-R-0442), one with a wording overtaken by later cases (HQ-R-0443), one settled claim treated as live (HQ-R-0448) |
| Limits | Partial by construction: 30 of 45 volumes. 627 of the block's 981 images not reopened; the block ends inside a match. Rows of V01 to V21 never compared with their pages (HQ-DEP-0016). Readiness outcomes are interim; author and reviewer are contexts of related models |
| Next permitted action | After an accepting verdict, HQ-COL-V31 |

**HQ-GR-0009, H3 longitudinal and H4 claims, partial at the end of V35, 2026-12-28. Result: ACCEPTED.**

| Item | Record |
|---|---|
| Boundary and evidence | HQ-COL-V31 to HQ-COL-V35 with the state of checkpoints 01 to 06; five readings, six partitions, six root registers; 194 images reopened; [checkpoint 07](checkpoints/HQ_CP07.md) |
| H3 at this boundary | Team, persons, ties, knowledge, language and form reconciled across V31 to V35 and compared with checkpoint 06; one printed thread, time and run-up, found from V33 to V35, no single development of the block; the conflict of printed dates stays open |
| H4 at this boundary | All sixteen live claims judged: two revised, one of them set dormant, one downgraded, one settled, twelve preserved, one of them set dormant; seven dormant preserved; one new; revisions propagated to the root views |
| Defects found | No plain slip in a reading; one test met in its words by the opposite of what it meant (HQ-R-0516), one claim swollen by a tally that decided nothing (HQ-R-0519), one reason no longer borne out (HQ-R-0518) |
| Limits | Partial by construction: 35 of 45 volumes. 797 of the block's 985 images not reopened; the block ends inside a rally. HQ-DEP-0016 is open. Readiness outcomes are interim; author and reviewer are contexts of related models |
| Next permitted action | After an accepting verdict, HQ-COL-V36 |

**HQ-GR-0010, H3 longitudinal and H4 claims, partial at the end of V40, 2027-01-02. Result: ACCEPTED.**

| Item | Record |
|---|---|
| Boundary and evidence | HQ-COL-V36 to HQ-COL-V40 with the state of checkpoints 01 to 07; five readings, six partitions, six root registers; 308 images reopened, 292 of them in the block; [checkpoint 08](checkpoints/HQ_CP08.md) |
| H3 at this boundary | Team, persons, ties, knowledge, language and form reconciled across V36 to V40 and compared with checkpoint 07, whose account of time did not hold beyond the match with Nekoma; two stories of what a player takes upon himself, which no page joins; the conflict of printed dates stays open |
| H4 at this boundary | All thirteen live claims judged: two revised, eleven preserved, one of them set dormant; ten dormant preserved; none new, one proposal refused; revisions propagated to the root views |
| Defects found | Two plain slips, in the readings of V38 and V39 (HQ-R-0603) and of V40 (HQ-R-0608), two forecasts graded too high (HQ-R-0601, HQ-R-0602), one page range (HQ-R-0604); one claim whose two-part test hid that its wording had become false (HQ-R-0591), one with a case missing and a test that measured success and not choice (HQ-R-0592) |
| Limits | Partial by construction: 40 of 45 volumes. 679 of the block's 971 images not reopened; the block ends between two sets. HQ-DEP-0016 is open, with a worklist. Readiness outcomes are interim; author and reviewer are contexts of related models |
| Next permitted action | After an accepting verdict, HQ-COL-V41 |

**HQ-GR-0011, H3 longitudinal, H4 claims and H5 role readiness at the end of V45, 2027-01-02. Result: ACCEPTED.**

| Item | Record |
|---|---|
| Boundary and evidence | HQ-COL-V41 to HQ-COL-V45 with the state of checkpoints 01 to 08, and the frozen set of V01 to V45; 184 images reopened, 166 of them in the block; [checkpoint 09](checkpoints/HQ_CP09.md) |
| H3 at this boundary | Team, persons, ties, knowledge, language and form reconciled across V41 to V45 and compared with checkpoint 08, whose account of what a player takes upon himself was put to its own test and not borne out as a movement of the block; a limited argument for all main volumes with its strongest rival; the conflict of printed dates stays open |
| H4 at this boundary | All eleven live and thirteen dormant claims judged: one revised in its limit (HQ-C-0040.v17), all others preserved, two of them with a test that is met as worded and decides nothing (HQ-C-0043, HQ-C-0065); two proposals to change a test refused; a state given for each of the 74 numbers |
| H5 at this boundary | Census of ninety-one persons by one criterion: 34 qualified in 33 portraits, five of them new; 45 deferred; twelve not eligible; two studies earned, two further titles not |
| Defects found | One plain slip in a reading (HQ-R-0688); one leftover row in the record of `HQ-TX-0044` |
| Limits | 863 of the block's 1,029 images not reopened; HQ-DEP-0016 and HQ-DEP-0034 open and due before any portrait; the census rests mostly on rows and readings; author and reviewer are contexts of related models |
| Next permitted action | After an accepting verdict the main run ends. No companion work without an admission of its own |

## Current view

| Item | State |
|---|---|
| Last transaction | `HQ-TX-0045`, HQ-COL-V45; rows in the [V41–V45 partition](ledgers/HQ_TRANSACTIONS_V41_V45.md), earlier ones in the [V36–V40](ledgers/HQ_TRANSACTIONS_V36_V40.md), [V31–V35](ledgers/HQ_TRANSACTIONS_V31_V35.md), [V26–V30](ledgers/HQ_TRANSACTIONS_V26_V30.md), [V21–V25](ledgers/HQ_TRANSACTIONS_V21_V25.md), [V16–V20](ledgers/HQ_TRANSACTIONS_V16_V20.md), [V11–V15](ledgers/HQ_TRANSACTIONS_V11_V15.md), [V06–V10](ledgers/HQ_TRANSACTIONS_V06_V10.md) and [V01–V05](ledgers/HQ_TRANSACTIONS_V01_V05.md) partitions |
| Last checkpoint | [`HQ-CP-09`](checkpoints/HQ_CP09.md), V41 to V45, with the frozen state of all main volumes, ACCEPTED; before it, all ACCEPTED, [`HQ-CP-08`](checkpoints/HQ_CP08.md), V36 to V40, [`HQ-CP-07`](checkpoints/HQ_CP07.md), V31 to V35, [`HQ-CP-06`](checkpoints/HQ_CP06.md), V26 to V30, [`HQ-CP-05`](checkpoints/HQ_CP05.md), V21 to V25, [`HQ-CP-04`](checkpoints/HQ_CP04.md), V16 to V20, [`HQ-CP-03`](checkpoints/HQ_CP03.md), V11 to V15, [`HQ-CP-02`](checkpoints/HQ_CP02.md), V06 to V10, and [`HQ-CP-01`](checkpoints/HQ_CP01.md), V01 to V05 |
| Readings | [Volume 01](readings/HQ_COL_V01_READING.md), 1.0; [Volume 02](readings/HQ_COL_V02_READING.md), 1.0; [Volume 03](readings/HQ_COL_V03_READING.md), 1.0; [Volume 04](readings/HQ_COL_V04_READING.md), 1.0; [Volume 05](readings/HQ_COL_V05_READING.md), 1.1; [Volume 06](readings/HQ_COL_V06_READING.md), 1.1; [Volume 07](readings/HQ_COL_V07_READING.md), 1.0; [Volume 08](readings/HQ_COL_V08_READING.md), 1.0; [Volume 09](readings/HQ_COL_V09_READING.md), 1.1; [Volume 10](readings/HQ_COL_V10_READING.md), 1.0; [Volume 11](readings/HQ_COL_V11_READING.md), 1.0; [Volume 12](readings/HQ_COL_V12_READING.md), 1.0; [Volume 13](readings/HQ_COL_V13_READING.md), 1.0; [Volume 14](readings/HQ_COL_V14_READING.md), 1.1; [Volume 15](readings/HQ_COL_V15_READING.md), 1.0; [Volume 16](readings/HQ_COL_V16_READING.md), 1.0; [Volume 17](readings/HQ_COL_V17_READING.md), 1.0; [Volume 18](readings/HQ_COL_V18_READING.md), 1.0; [Volume 19](readings/HQ_COL_V19_READING.md), 1.1; [Volume 20](readings/HQ_COL_V20_READING.md), 1.1; [Volume 21](readings/HQ_COL_V21_READING.md), 1.2; [Volume 22](readings/HQ_COL_V22_READING.md), 1.1; [Volume 23](readings/HQ_COL_V23_READING.md), 1.2; [Volume 24](readings/HQ_COL_V24_READING.md), 1.0; [Volume 25](readings/HQ_COL_V25_READING.md), 1.0; [Volume 26](readings/HQ_COL_V26_READING.md), 1.1; [Volume 27](readings/HQ_COL_V27_READING.md), 1.0; [Volume 28](readings/HQ_COL_V28_READING.md), 1.0; [Volume 29](readings/HQ_COL_V29_READING.md), 1.0; [Volume 30](readings/HQ_COL_V30_READING.md), 1.0; [Volume 31](readings/HQ_COL_V31_READING.md), 1.0; [Volume 32](readings/HQ_COL_V32_READING.md), 1.0; [Volume 33](readings/HQ_COL_V33_READING.md), 1.0; [Volume 34](readings/HQ_COL_V34_READING.md), 1.0; [Volume 35](readings/HQ_COL_V35_READING.md), 1.0; [Volume 36](readings/HQ_COL_V36_READING.md), 1.0; [Volume 37](readings/HQ_COL_V37_READING.md), 1.0; [Volume 38](readings/HQ_COL_V38_READING.md), 1.1; [Volume 39](readings/HQ_COL_V39_READING.md), 1.1; [Volume 40](readings/HQ_COL_V40_READING.md), 1.1; [Volume 41](readings/HQ_COL_V41_READING.md), 1.0; [Volume 42](readings/HQ_COL_V42_READING.md), 1.0; [Volume 43](readings/HQ_COL_V43_READING.md), 1.0; [Volume 44](readings/HQ_COL_V44_READING.md), 1.0; [Volume 45](readings/HQ_COL_V45_READING.md), 1.1 |
| Character qualification | Final census for the main volumes, with the gaps of each subject, in [section 8 of checkpoint 09](checkpoints/HQ_CP09.md#8-character-and-specialist-readiness), awaiting its verdict: ninety-one persons. QUALIFIED_PENDING, 34 persons in 33 portraits: Hinata, Kageyama, Tsukishima (HQ-RG-0184 to 0186), Sugawara, Sawamura, Ikejiri (0028, 0030, 0031), Oikawa (0033), Yachi (0036), Yamaguchi (0045), Ukai Keishin (0046), Ennoshita (0063), Akiteru (0064), Nakashima (0065), Iwaizumi (0069), Tashiro (0082), Ushijima (0089), Tendō (0090), Washijō (0114), Daishō (0120), Shimizu (0127), Tanaka (0142), Nishinoya (0149), the Miya twins (0153), Kita (0154), Azumane (0171), Bokuto (0174), Kenma (0177), Kuroo (0178), and new Hirugami, Hoshiumi, Akaashi, Sakusa and Udai (0189 to 0193). DEFERRED_EVIDENCE, 45 persons (0198), and NOT_ELIGIBLE, 12 persons (0199); no main volume can supply what they lack. No portrait written |
| Specialist question | What a call does within a rally, and how a setter is read: earned (HQ-RG-0194). Hinata and Kageyama, partner or instrument: earned (HQ-RG-0195). Two further titles not earned (HQ-RG-0196). By decision of the coordinator the two studies are commissioned after the main corpus is closed and frozen |
| Debts carried forward | HQ-D-0001 to HQ-D-0003, HQ-D-0005, HQ-D-0006, HQ-D-0008; minor score and paratext debts in the partitions; HQ-DEP-0033, in which HQ-C-0040.v17 now stands for v16; HQ-DEP-0034, the parts of V33 to V45 that their reviews name as not compared; HQ-DEP-0016, the comparison of the rows of V01 to V21, of section 4 of the readings V01 to V31, sentence by sentence, and of the sentences corrected late in V32, with their pages, due before any monograph ([worklist](ledgers/HQ_TRANSACTIONS_V36_V40.md#worklist-for-hq-dep-0016)); the comparison of names with official spellings: check deferred; the main volumes are finished, sources to be settled; the questions that the main volumes leave open ([section 9.3 of checkpoint 09](checkpoints/HQ_CP09.md#93-questions-that-the-main-volumes-leave-open)) |
| Next | No operation of the main run is left. Afterwards HQ-DEP-0016 and HQ-DEP-0034, the two studies, the portraits, and then the synthesis; the companions need an admission of their own |

## Current gates

| Gate | Current state | Required completion evidence |
|---|---|---|
| H0 foundation | PASSED WITH AMENDMENTS 2026-12-26 (`HQ-GR-0001`) | Independent sixteen-duty/source/schema/depth review |
| H1 admission | PASSED 2026-12-26 for the main volumes (`HQ-GR-0002`); companions not admitted | Owner-bounded scope, verified source/capability, OPEN precondition |
| H2 sequential | PASSED 2027-01-02: 45 of 45 volumes accepted (8,975 of 8,975 images), nine checkpoints; run completed | Actual page inspection/full transactions |
| H3 longitudinal | PARTIAL at V01–V05 (`HQ-GR-0003`), V06–V10 (`HQ-GR-0004`), V11–V15 (`HQ-GR-0005`), V16–V20 (`HQ-GR-0006`) and V21–V25 (`HQ-GR-0007`), all ACCEPTED; at V26–V30 (`HQ-GR-0008`), ACCEPTED; at V31–V35 (`HQ-GR-0009`), ACCEPTED; at V36–V40 (`HQ-GR-0010`), ACCEPTED; at V41–V45 and for V01–V45 (`HQ-GR-0011`), ACCEPTED | Individual/collective/relationship, time/knowledge and form reconciliation |
| H4 claims | PARTIAL at V01–V05 (`HQ-GR-0003`), V06–V10 (`HQ-GR-0004`), V11–V15 (`HQ-GR-0005`), V16–V20 (`HQ-GR-0006`) and V21–V25 (`HQ-GR-0007`), all ACCEPTED; at V26–V30 (`HQ-GR-0008`), ACCEPTED; at V31–V35 (`HQ-GR-0009`), ACCEPTED; at V36–V40 (`HQ-GR-0010`), ACCEPTED; at V41–V45 and for V01–V45 (`HQ-GR-0011`), ACCEPTED | Central retrieval and propagated revisions |
| H5 role readiness | Final census for the main volumes in HQ-RG-0189 to HQ-RG-0199, ACCEPTED with checkpoint 09; interim outcomes in HQ-RG-0001 to HQ-RG-0188 | Character/specialist coverage and explicit gap decisions |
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
| HQ-DEP-A001 | HQ-SG-004 per-volume legibility and component mapping (bytes and page order verified 2026-12-26) | Every evidence and coverage claim | Closed volume by volume in `HQ-TX`, for the main volumes up to `HQ-TX-0045`; OPEN for the companions |
| HQ-DEP-A002 | HQ-SG-002 colour provenance/equivalence unknown | Visual/edition arguments and derivatives | OPEN; bound to supplied colour witness until comparative verification |
| HQ-DEP-A003 | HQ-SG-003 companion boundary unknown | Prospective knowledge and character facts | OPEN; component classification and separate admission |
| HQ-DEP-A004 | Narrative, ordinary, ensemble and voice evidence complete for V01 to V45 only | All studies/synthesis/models | OPEN; reconciled in checkpoints 01 to 08, and in checkpoint 09, which awaits its verdict; school life first seen at length in V08, home life in V09 |

Append actual results with their input boundary. Never fabricate hashes, run authorization, model settings or review outcomes. Preserve past holds and displaced reasoning. Git/workflow receipts own volatile publication state; the current entrypoint remains a present router.

| History ID | Date | Operation | Result |
|---|---|---|---|
| HQ-INT-H001 | 2026-11-07 | Initialized transactions, checkpoints, dependencies, roles and transfer | CLOSED bootstrap; all substantive source/synthesis/evaluation work unstarted |
| HQ-INT-H002 | 2026-12-26 | Opened for run HQ-RUN-20261226-COL-V01-V45 | Accepted rows go to five-volume partitions `ledgers/HQ_TRANSACTIONS_Vaa_Vbb.md`; this file keeps schemas, rules and the compact current view |
| HQ-INT-H003 to H037 | 2026-12-26 to 2026-12-28 | Volume 01 to 30 readings and register changes prepared as `HQ-TX-0001` to `HQ-TX-0030`; checkpoints 01 to 05 prepared as `HQ-CP-01` to `HQ-CP-05` with gate rows `HQ-GR-0003` to `HQ-GR-0007` | Integrated; the dispositions and the single rows are kept in the transaction partitions |
| HQ-INT-H038 to H043 | 2026-12-28 | Checkpoint 06 prepared as `HQ-CP-06` with gate row `HQ-GR-0008`; volume 31 to 35 readings and register changes prepared as `HQ-TX-0031` to `HQ-TX-0035` | Integrated; the dispositions and the single rows are kept in the transaction partitions |
| HQ-INT-H044 | 2026-12-28 | Checkpoint 07 prepared as `HQ-CP-07` with gate row `HQ-GR-0009` | ACCEPTED |
| HQ-INT-H045 to H049 | 2026-12-28 | Volume 36 to 40 readings and register changes prepared as `HQ-TX-0036` to `HQ-TX-0040` | Dispositions in the V36–V40 transaction partition |
| HQ-INT-H050 | 2027-01-02 | Checkpoint 08 prepared as `HQ-CP-08` with gate row `HQ-GR-0010` | ACCEPTED |
| HQ-INT-H051 to H055 | 2027-01-02 | Volume 41 to 45 readings and register changes prepared as `HQ-TX-0041` to `HQ-TX-0045` | Dispositions in the V41–V45 transaction partition |
| HQ-INT-H056 | 2027-01-02 | Checkpoint 09 prepared as `HQ-CP-09` with gate row `HQ-GR-0011` | ACCEPTED |
