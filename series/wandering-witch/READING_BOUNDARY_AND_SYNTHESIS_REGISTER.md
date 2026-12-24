---
title: "Wandering Witch — Reading Boundary and Synthesis Register"
artifact_id: WW_BOUNDARY_REGISTER
artifact_type: reading_boundary_synthesis_register
version: "1.17"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Transaction, gate, dependency, role-gap and handoff records; literary findings live in the readings and other registers"
source_boundary: "Run WW-RUN-20261211-A active over Japanese main volumes 01–25; WW-TX-0001 closed at the end of WW-MAIN-V01; WW-TX-0002 closed at the end of WW-MAIN-V02; WW-TX-0003 closed at the end of WW-MAIN-V03; WW-TX-0004 closed at the end of WW-MAIN-V04; WW-TX-0005 closed at the end of WW-MAIN-V05; checkpoint WW-CP-01 recorded at that boundary; WW-TX-0006 closed at the end of WW-MAIN-V06; WW-TX-0007 closed at the end of WW-MAIN-V07; WW-TX-0008 closed at the end of WW-MAIN-V08; main volumes 09–25 not admitted in this publication; 2014 Upper and Lower editions unadmitted"
created: 2026-11-07
last_updated: 2026-12-23
---

# Reading boundary and synthesis register

## Responsibility

This surface records actual source-facing transactions, preserved local arguments, downstream roles and integration gates. It must not turn the count of read volumes into a claim of synthesis readiness. Lock, run and frontier state are recorded in the [current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md); this register records what each gate decision and transaction actually examined and did.

## Operational schemas

| Record / prefix | Required fields |
|---|---|
| Reading transaction `WW-TX-nnnn` | Authorized operation/run; exact witness/unit; entry/exit frontier; local-unit coverage; full output; source/atlas/persona/argument deltas or scoped no-change; retrieval/image/paratext debts; name/reference sample/results; reviewer/disposition; next authorized operation or NONE |
| Checkpoint `WW-CP-nn` | Selected admitted boundary; full input set/digests/authority; local arguments and open endpoints; recurrence candidates/counterinstances; persona/knowledge states; frozen forecasts; discrepancies; role gaps; full reconciliation output and remaining limits |
| Dependency `WW-DEP-nnnn` | Upstream witness/evidence/claim/edge; downstream local/global argument/state/study/model; revision trigger; required review; owner; OPEN/RESOLVED_WITH_ROUTE/ACCEPTED_LIMITATION and reason |
| Role gap `WW-RG-nnnn` | Responsibility; local/cross-unit coverage; missing evidence/context/voice/relationships; effect; targeted return or specialist assignment; independent-study rationale or justified no-specialist decision; acceptance evidence |
| Handoff `WW-HO-nnnn` | Base snapshot; complete input/output paths/digests; source/lane/admission/knowledge boundary; authority; role/owner; unresolved obligations; transfer receipt; full returned files; change/evidence manifest; base-candidate-current drift and acceptance |
| Gate decision `WW-GR-nnnn` | W0–W12 gate; exact boundary/input files; evidence examined; reviewer/independence; defects; pass/hold/bounded acceptance; next permitted operation |

In the `WW-TX` receipt, identify each context, assignment, exposure and actual inspection. Retain each material observation or argument with its locator, rival, critical finding and the principal’s reasoned disposition. Link the local reading and any affected atlas edge, persona or argument version. Identify unresolved obligations and their owner before accepting or holding the unit.

No source acceptance, hash, exposure status or model setting may be fabricated to fill a schema. An absent required value remains unresolved with an owner.

## Atomic closeout and full-output acceptance

A future reading closes only with its full text and synchronized registers. Verify actual source coverage, local-unit boundary rationale, central retrieval, modality debts, claim versions, recurrence identity and directed relationship state. Inspect the bounded name/reference sample required by method §9. A summary and a set of updated rows cannot replace a missing local argument.

*Amendment of 2026-12-11.* The `WW-TX` field "local-unit coverage" is a table in the transaction record: one row per local unit and one column per element of the full local argument in method section 9, each cell routing into the reading. Acceptance checks that table for empty cells, and the independent reviewer tests at least one low-salience unit in full, so that a unit every participant treated thinly is caught. Closeout also advances the entrypoint in the same commit: the committed high-water mark and both next-operation fields.

A checkpoint preserves full readings and a frozen state at the admitted boundary. It separately audits local integrity, recurrence/generalization, chronology/knowledge and character/voice coverage. Source-complete never bypasses role-gap review or specialist convergence.

*Amendment of 2026-12-11.* A scheduled checkpoint is a condition of admitting the next volume. A separately commissioned analyst writes it, an independent evaluator tests it, and it is recorded as a `WW-CP` row here and a frozen document under `checkpoints/`. Each full checkpoint also records monograph qualification under architecture section 8 and reviews the method and architecture.

A receiving synthesis session gets full governing documents, complete local/volume readings and relevant ledgers. The returning candidate provides full substantive outputs and limitations. Follow the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md): compare the base, candidate and live target; preserve concurrent changes; retrieve consequential evidence; reject loss of causal steps, ordinary material, language ambiguity or competing arguments. One owner mutates this register.

## Initialized gate state

| Gate | Current state | Separate completion criterion |
|---|---|---|
| W0 foundation | INITIAL_DOCUMENTS_PREPARED; semantic acceptance unclaimed | Independent source/scope/schema/depth review |
| W1 admission | CLOSED; NONE_AWAITING_RUN_AUTHORIZATION | Bounded owner run, verified selected witnesses/capabilities, OPEN precondition |
| W2 sequential completion | NOT_STARTED | Actual inspected units and full atomic closeout |
| W3 longitudinal reconciliation | NOT_STARTED | Local/recurrence, chronology, knowledge, persona, relationship and voice histories reconciled |
| W4 claim stabilization | NOT_STARTED | Retrievable central evidence, preserved alternatives and propagated revisions |
| W5 character/specialist readiness | NOT_STARTED | Role-gap and context-coverage audit with explicit study decisions |
| W6 specialist completion | NOT_STARTED | Full role-specific arguments and evidence returns |
| W7 convergence | NOT_STARTED | Conflicts/dependencies resolved or bounded; no-specialist route justified explicitly |
| W8 integrated synthesis readiness | NOT_STARTED | Complete full inputs and adequate scope-specific coverage |
| W9 synthesis acceptance | NOT_STARTED | Continuous argument preserving local differences and alternatives |
| W10 reconstruction evaluation | NOT_ASSESSED | Independent genuine held-out tests; exposed tests marked RETROSPECTIVE_CONSISTENCY_TEST |
| W11 final validation | NOT_ASSESSED | Actual-file source, authority, depth, name/reference and limitation checks |
| W12 release/freeze | NOT_ASSESSED | Defined immutable set, current routing, preserved history and integration acceptance |

The table above is the initialized state of 2026-11-07 and is kept as written. Gate state after the decisions of 2026-12-11; gates not listed are unchanged:

| Gate | State after 2026-12-11 | Record |
|---|---|---|
| W0 foundation | REVIEWED; bounded acceptance for run start; owner architecture approval unclaimed | `WW-GR-0001` |
| W1 admission | OPEN for run `WW-RUN-20261211-A` | `WW-GR-0002` |
| W2 sequential completion | NOT_STARTED; 0 of 25 units closed; no transaction opened | — |

*State after 2026-12-13.* W2 sequential completion: IN_PROGRESS; 1 of 25 units closed (`WW-TX-0001`, WW-MAIN-V01). Gates not named are unchanged.

## Open initialized dependencies

| ID | Upstream gap | Affected work | State / closure |
|---|---|---|---|
| WW-DEP-A001 | WW-SG-001 current-byte/spine identity | All readings and evidence routes | OPEN; exact verified receipts before admission |
| WW-DEP-A002 | WW-SG-002 contradictory audit notes | Integrity/completeness assertions | OPEN; retain discrepancy until authoritative correction/new bounded audit |
| WW-DEP-A003 | WW-SG-003 earlier/main relation unknown | Edition comparison, chronology and character claims | OPEN; separate authorized alignment; no cross-lane silent fill |
| WW-DEP-A004 | No narrative/ordinary/voice/recurrence coverage | Specialists, monographs, synthesis and models | OPEN; staged evidence, role-gap and readiness review |
| WW-DEP-A005 | WW-SG-004/005 variant and image limitations | Equivalence, visual and complete-source claims | OPEN; actual required witness/component inspection |

The table above is the initialized state and is kept as written. Dependency state after the 2026-12-11 verification:

| ID | State after 2026-12-11 | Reason |
|---|---|---|
| WW-DEP-A001 | RESOLVED_WITH_ROUTE for byte, spine and locator identity; OPEN per volume for component mapping | Witness versions `WW-WV-0001` to `WW-WV-0025` and `WW-WV-0901` to `WW-WV-0902`, and locator grammar WW-LOC-1, in the source register; each annex closes its own volume's component mapping |
| WW-DEP-A002 | ACCEPTED_LIMITATION | The inventory is confirmed by new verification; the manifest's stale notes stay unexplained and unrewritten |
| WW-DEP-A003 | OPEN | No edition comparison is authorized; the main lane proceeds without it |
| WW-DEP-A004 | OPEN | Closes progressively as volumes are read and reviewed |
| WW-DEP-A005 | OPEN | Text equivalence of archived copies shown; image inspection and completeness proceed per volume |

*State after 2026-12-13 (WW-TX-0001).* WW-DEP-A001: component mapping is complete for WW-MAIN-V01 in its annex, section A, with two members typed unresolved (s033, s034); open for volumes 02–25. WW-DEP-A004: V01 is read and reviewed; open for the rest. WW-DEP-A005: all 26 images of V01 were opened; no comparison with a print copy was made; open for the rest. Other rows are unchanged.

## Gate decisions

### WW-GR-0001 — W0 foundation review

| Field | Record |
|---|---|
| Gate and date | W0, 2026-12-11 |
| Boundary and inputs | The eight foundation documents and the routing descriptor as committed before this change, and the candidate change itself: method 1.3, architecture 1.4, entrypoint 1.2, source register 1.1, this register 1.2, the atlas, persona ledger and argument register at 1.1 each, and the new project changelog |
| Governing texts applied | Initiation policy sections 3, 5, 6, 7, 11 and 15; topology policy sections 4.1, 5, 8 and 9; continuation policy; handoff contract sections 3, 4, 11 and 15; archive authority policy; the generic novel method; the repository validator's lock and run-state checks |
| Reviewers and independence | Two reviews, of different standing. (1) The run's coordinating session read every input in full. It did not write the original foundation, but it wrote every amendment of 2026-12-11, so its review is not independent for those amendments. (2) A separately initialized reviewer, given only the task, the file list and the questions, examined the candidate against the governing texts. It read no narrative, was not given and did not open the coordinator's reasoning or working files, and edited nothing. Only the second review is independent for the amendments |
| What each pass examined | The independent review examined the candidate as it stood before the repairs. A confirmation pass by the same reviewer then examined the repaired files and recorded their digests. The five corrections that pass asked for (C-01 to C-05) and the confirmation record below were made after it and were not independently re-checked |
| Independent review record | Held in the run's private working files, 80,081 bytes, SHA-256 `11a4b6e9b001d634e292680598e4c31e820e52416e20258e856b3f7734b4cd99`. It is not committed because it cites local paths. Every finding and its disposition is reproduced below |
| Confirmation record | Held in the same place, 26,041 bytes, SHA-256 `aaa054cdd294a6aacb399edb055fe4b775bb205fd4fb8e03424462e83ac21410`. Its findings and their dispositions are reproduced below |
| Independent reviewer's verdict | Review: `OPEN_AFTER_LISTED_FIXES`, with 1 blocking finding, 27 to fix in this change and 9 notes. Confirmation: `OPEN_AFTER_LISTED_FIXES`, with no blocking finding, 5 to fix and 7 notes; no further pass requested if the changes are limited to those five |
| Decision | Bounded acceptance, made after every finding below was disposed of: adequate to begin the authorized run. Not owner approval of the architecture, and not promotion beyond INITIAL |
| Next permitted operation | W1 admission review |

**What the independent review found sound.** All sixteen initiation duties are discharged in substance. The edition firewall holds in every operative rule. The lock and run fields are consistent and pass the validator's admission check for an active run. Every figure in the witness table matches the verification output. The targeted-edit discipline was kept: unaffected prose, tables, identifiers and history are byte-identical.

**Findings of the independent review, with disposition.** Severity is the reviewer's. "Accepted" means the candidate was changed as the finding asked.

| ID | Severity | Finding in brief | Disposition and change |
|---|---|---|---|
| F-01 | BLOCKING | This record asserted a completed independent review and an acceptance before the review existed, and called the coordinating session a non-author although it wrote the amendments | Accepted. This record was rewritten after the review, lists every finding, binds the review by digest, and states who wrote what. The initialized W0 row is restored |
| F-02 | SHOULD_FIX | Three files gave three admission states for V01 | Accepted. `WW-TX-0001` is `NOT_OPENED`, W2 is `NOT_STARTED`, V01 is `AUTHORIZED_NOT_ADMITTED`. Opening the transaction is the first act of the reading. The entrypoint no longer says extraction happens only at admission |
| F-03 | SHOULD_FIX | Statements of what was not read were inaccurate or incomplete; the coordinator's role was unstated | Accepted. The source register now lists every pre-admission display by spine member and block, states that the coordinating session is not an analytical participant, and qualifies "no narrative was read" |
| F-04 | SHOULD_FIX | "Local commits verified" and "validator run to a passing baseline" said more than was done; probe scope was missing | Accepted. `WW-GR-0002` and the execution profile now state what was done and how each capability was probed |
| F-05 | SHOULD_FIX | Stale run-state text in the architecture ("absent now"; "nowhere else") | Accepted. Both corrected |
| F-06 | SHOULD_FIX | Archived copies described inconsistently; relation rows lacked schema fields | Accepted. Dated notes in method section 8 and architecture section 2; confidence, independent verification and admission state added to `WW-ER-0001` to `0005`; "cover" and "lower resolution" marked as inherited labels |
| F-07 | SHOULD_FIX | One sentence let a stated comparative claim backfill the main lane; other rules forbade only silent use | Accepted. The firewall is unconditional in architecture sections 2, 6 and 9 and method section 8 |
| F-08 | SHOULD_FIX | The 2014 editions were numbered directly after the main witnesses | Accepted. They are `WW-WV-0901` and `0902`; archived copies are `0911` to `0915`; witness numbers are declared allocation identifiers |
| F-09 | SHOULD_FIX | "Index every annex row" was contradicted by the mapping table for five families | Accepted. Routing is complete by rule: every subject with any annex row has an identity row and a route entry per volume |
| F-10 | SHOULD_FIX | "Current-state summary" had no schema, history or reload rule and would become a flattened portrait | Accepted. Replaced by the subject state route: append-only, routes and state boundaries only, no trait wording, with a rule to reopen the routed rows before writing about a subject again |
| F-11 | SHOULD_FIX | The mapping omitted five record families and left seven cases without a home | Accepted. Families added and the seven cases settled in architecture section 5.2 |
| F-12 | SHOULD_FIX | Three registers still told the writer to append full rows to themselves; "nothing changed" was overstated | Accepted. Each of the three carries a dated routing amendment; the claims now say that the physical home of rows changed and two record forms were added |
| F-13 | SHOULD_FIX | No rule governed the acts through which a false recurrence enters the record | Accepted. Five rules in architecture section 5.2: identifier reuse, edge promotion, scope widening, merge and split, and their extension to later gates |
| F-14 | SHOULD_FIX | The local-story and recurrence roles could be dropped for "a reason" | Accepted. Those two and the reviewer are never dropped for a full volume |
| F-15 | SHOULD_FIX | Identifier blocks overlapped, differed by family and had no overflow rule | Accepted. One formula for every family, 300 per volume, with foundation, overflow, non-volume and checkpoint ranges and a stop rule |
| F-16 | SHOULD_FIX | Artifact type and authority status of the new artifacts were unspecified | Accepted. Authority metadata table in architecture section 5.2; contributions are `draft_noncurrent`; committed artifacts carry no local paths |
| F-17 | SHOULD_FIX | Closeout omitted entrypoint advancement; checkpoints were not a condition of admission and had no performer or record | Accepted. Architecture section 5 and the entrypoint now state all three, and that monograph qualification is assessed at each full checkpoint |
| F-18 | SHOULD_FIX | No file said what is recorded when V25 closes | Accepted. The entrypoint states the terminal state and the publication-proof route |
| F-19 | SHOULD_FIX | The language amendment limited the ambiguity safeguard to English glosses | Accepted. The safeguard applies to Japanese paraphrase; "gloss alternatives" is defined for Japanese prose |
| F-20 | SHOULD_FIX | The quotation grammar could not be checked mechanically | Accepted. Quotation brackets are reserved for source quotations, terms use `〈…〉`, the outer pair is a wrapper, and both dash forms are accepted |
| F-21 | SHOULD_FIX | Two overstatements: "titles numbered 1 through 25" and "main-lane prose" | Accepted. Both corrected |
| F-22 | SHOULD_FIX | ZIP entry counts differed from the manifest for 25 files | Accepted, and explained. Checked: the manifest counts directory entries and the verification did not; on the same basis all thirty-two agree. Recorded as a note under the witness table, not as a discrepancy |
| F-23 | SHOULD_FIX | New witness and gate rows omitted required fields | Accepted. Publisher, language status, verifier and date added; `WW-GR-0002` has reviewer, independence and defects |
| F-24 | SHOULD_FIX | The owner's instruction was recorded only in paraphrase | Accepted. `WW-GR-0002` quotes it and marks the coordinator's own readings |
| F-25 | SHOULD_FIX | Some earlier text was overwritten without being preserved | Accepted. The initialized gate rows are restored with a dated state table beneath; earlier inventory values are recorded; every replaced sentence is in the project changelog |
| F-26 | SHOULD_FIX | "Owner architecture approval unclaimed" had been dropped | Accepted. Restored in the entrypoint and architecture section 1 |
| F-27 | SHOULD_FIX | Acceptance had no check that every local unit received a full argument | Accepted. The transaction record carries a local-unit coverage table, and the reviewer tests at least one low-salience unit in full |
| F-28 | SHOULD_FIX | The exposure declaration invited lists of recalled facts | Accepted. It is limited to the kind and extent of familiarity and forbids stating specific outside facts |
| F-29 | NOTE | Gate order differs slightly from initiation section 9; no later architecture review scheduled | Accepted in part. Every checkpoint, including the one after V25, reviews the method and architecture. The order of W4 and W5 is left as designed; no stage is missing |
| F-30 | NOTE | Several metadata facts unrecorded | Accepted. Notes added under the witness table |
| F-31 | NOTE | A long local-only run has no remote copy and no exact-head audit | Recorded for the owner. Author preflight runs before every local commit, and a local bundle is written after each volume. A remote copy needs owner authorization |
| F-32 | NOTE | Assignment files for V01 existed before the gate decisions | Confirmed harmless. They are assignment templates. No analytical participant was started and no reading was written before these decisions |
| F-33 | NOTE | No relation type for confirmed non-identity or for continuation | Deferred to the review after V02, as the reviewer proposed |
| F-34 | NOTE | Row-keeping load may crowd out prose depth | Deferred to the review after V02, with the ratio of reading prose to rows as evidence |
| F-35 | NOTE | The 2014 lane has no locator token, gate or reading rule | Left as is. The absence protects the firewall until a comparison is authorized |
| F-36 | NOTE | Revision rows incomplete; duty table did not cite section 5.2; changelog untracked | Accepted. Rows completed, citations added, the changelog is committed with the entrypoint. Older identifier forms are left as initialized |
| F-37 | NOTE | Four points to watch: confinement by instruction, quotation volume, digest prefixes, character specialist's remit | Accepted in part. Files given to each participant are recorded in the transaction record; a quotation limit is in section 5.2; the remit is extended. Publishing digest prefixes is flagged for the owner before any push |

**Findings of the confirmation pass, with disposition.** The pass confirmed twenty-six of the twenty-seven fixes as made, F-22 as made in another form, and F-08 as partly made (C-01 is what remained). It found the lock and run fields passing the validator's admission check, every link resolving, the identifier ranges free of overlap and every cell of the witness table matching the verification output.

| ID | Severity | Finding in brief | Disposition and change |
|---|---|---|---|
| C-01 | SHOULD_FIX | A witness range from before the renumbering remained in the `WW-DEP-A001` state row | Accepted. Corrected |
| C-02 | SHOULD_FIX | This record omitted three amended registers from its inputs, said the reviewer "had no access" to working files that were merely not given or opened, and did not say which candidate each pass examined | Accepted. All three corrected in the table above |
| C-03 | SHOULD_FIX | The terminal-boundary paragraph and the rule that every commit follows a passing preflight cannot both be followed at V25 | Accepted. The entrypoint now states both routes: publication while the run is active if the owner authorizes it first; otherwise one named commit that fails on one named message, followed by the proof commit |
| C-04 | SHOULD_FIX | "Exactly" was claimed for a list that contained an approximation | Accepted. The exact blocks are given and the word is no longer used loosely |
| C-05 | SHOULD_FIX | The changelog lacked one replaced architecture sentence, misdescribed front-matter changes for three files, and had no final newline | Accepted. All three corrected |
| C-06 | NOTE | The quoted instruction contains unbracketed ellipses and is a set of excerpts | Deferred to the review after V02. The blocks are excerpts, and the unbracketed ellipses in the second block join three separate lines of the instruction |
| C-07 | NOTE | Two older phrases in architecture sections 1 and 11 no longer fit | Deferred to the review after V02 |
| C-08 | NOTE | Seven small ambiguities inside architecture section 5.2 | Deferred to the review after V02. For V01 the coordinator applies two of them now by instruction: an edge to an earlier volume is copied into the later volume's annex, and overflow numbers are assigned only by the coordinator and recorded in the transaction record |
| C-09 | NOTE | Three statements in these records are slightly rounder than the facts | Deferred to the review after V02. Stated here plainly: the targeted-edit discipline was kept for unaffected text while some replaced passages needed restoring (F-25, F-26); the local bundle is the coordinator's practice, not a governed rule; and F-32 was confirmed, not repaired |
| C-10 | NOTE | The entry-count explanation had no readable receipt | Accepted outside the repository. The count of directory entries per file is now saved in the run's private validation files; all thirty-two agree with the manifest on that basis |
| C-11 | NOTE | The language rule does not name the transaction record or cumulative register rows; the creator string of the 2014 editions is unrecorded | Deferred to the review after V02. In practice both are written in Japanese, with identifiers and controlled vocabulary in their defined forms |
| C-12 | NOTE | The per-role assignment files were unchanged in size after the repairs | Confirmed. The amended rules are carried by the common brief and the output specification that every participant reads, and by the reviewer's second-phase instructions |

**Findings of the coordinating session, with disposition.** These were made before the independent review. Where the independent review corrected one, the correction is stated.

| # | Finding | Disposition |
|---|---|---|
| 1 | The sixteen duties are each discharged in substance. Duty 5.3 lacked a concrete, mechanically checkable locator grammar | Repaired: method section 3 amendment and locator grammar WW-LOC-1 in the source register, tightened by F-20 |
| 2 | The edition firewall is consistent in every document | Corrected by F-07: one architecture sentence and three "silently" qualifiers weakened it. They are now unconditional |
| 3 | Section 5.1 named the principal, an independent reader and a reviewer but not the standing specialist responsibilities that initiation section 3.7 asks a project to record | Repaired: architecture section 5.2 roles table |
| 4 | Measured scale would make the five cumulative registers too large to load whole long before V25, which would push later readers toward summaries | Repaired: volume register annex, corrected by F-09 to F-12 |
| 5 | No home was named for complete independent contributions | Repaired: transaction dossier |
| 6 | The project method relied on the generic method for exposure disclosure without stating it | Repaired: method section 11, corrected by F-28 |
| 7 | The analytical language was not stated | Repaired: Japanese analytical prose, following the owner's stated preference quoted in `WW-GR-0002`; corrected by F-19 |
| 8 | Lock statements were repeated in the method and the architecture, where they would go stale | Repaired: the entrypoint is the only authority for lock and run state; other files hold receipts (wording corrected by F-05) |
| 9 | Checkpoint cadence must be set in the run before reading | Set in the entrypoint, and bound to admission by F-17 |
| 10 | Recurrence rules and relation types are adequate as prohibitions | Corrected by F-13: rules were added for the acts that create recurrence |
| 11 | Monograph qualification is defined by W5 at the latest; nothing forbids earlier assessment | Stated in architecture section 5 and the entrypoint: assessed at each full checkpoint (F-17) |

### WW-GR-0002 — W1 admission and run authorization

| Field | Record |
|---|---|
| Gate and date | W1, 2026-12-11 |
| Boundary and inputs | The owner's instruction of 2026-12-11; witness versions `WW-WV-0001` to `WW-WV-0025`; the capability tests listed below; the foundation as accepted in `WW-GR-0001` |
| Reviewer and independence | The run's coordinating session. This gate decision is self-administered: no independent reviewer was commissioned for W1. The independent foundation review examined the lock and run-state fields, the truthfulness of the verification claims and the admission state, and its findings F-02, F-03, F-04, F-18, F-23, F-24 and F-32 bear on this gate |
| Defects found and their state | The defects in those seven findings, all repaired in this change as recorded under `WW-GR-0001` |
| Witnesses verified | `WW-WV-0001` to `WW-WV-0025`: bytes, package, spine, navigation and numbered order |
| Capabilities tested, and how | TEXT: Japanese text with ruby read from the real source by script and by the file-reading tool, in the coordinating context and in two independent contexts. STILL_IMAGE: two image members of `WW-MAIN-V01` opened and described, one in the coordinating context and one each in the two independent contexts. Independent execution contexts: two contexts started in parallel could see neither the coordinator's context nor each other's private token, and each read the source and wrote a file on its own. Git: an approved author and committer identity is configured; no commit existed before the gate commit. Validator: author preflight passed on the unmodified tree; the gate commit is made only if author preflight also passes on the exact staged candidate, so the existence of that commit records the pass |
| Initiation checklist | Root resolved; reconnaissance sufficient; canonical method and architecture present and identified by the entrypoint; day-one registers initialized; responsibility matrix present; character synthesis homes named; contradiction, extension and completion-gate rules present; reasoning classes assigned; multi-agent configuration recorded; lock OPEN |
| Work before this decision | Assignment templates for `WW-TX-0001` were prepared. No analytical participant was started and no reading was written |
| Decision | PASS. `SEQUENTIAL_ANALYSIS_LOCK = OPEN`; run `WW-RUN-20261211-A` active |
| Next permitted operation | `WW-MAIN-V01` |

**The owner's instruction, quoted.** Dated 2026-12-11. Square brackets mark an elision; the two elided clauses concern the owner's inference allowance.

> This is an authorized continuous sequential analytical campaign, not a single-volume assignment. Continue autonomously through successive volumes until the authorized corpus is complete, […] or a genuine blocker prevents further execution.

> Execution mode: `continuous_sequential` … Authorized main-series range: V01–V25 … Confirmation between volumes: false

> This instruction constitutes owner authorization to initiate a continuous main-series reading campaign through V25, conditional upon successful source admission, foundation verification and satisfaction of the governing initiation gate.

> Record the authorization and perform the required consistent transition of the sequential analysis lock to OPEN. Do not represent this authorization as acceptance of future analytical findings, reconstruction readiness or promotion of the architecture to STABILIZED.

> The 2014 original Upper and Lower editions remain separate witnesses. They must not be treated as main-series V01, substitute volumes, V26/V27 or automatically admitted supplementary material. Their substantive comparative reading is outside this main-series campaign.

> The authorized narrative sequence is the numbered Japanese main-series V01–V25, in verified order.

> Every substantive volume reading must involve genuine independent multi-agent participation under repository governance and Section 5.1 of the Wandering Witch synthesis architecture.

> Default to the repository's governing analytical language and artifact conventions. Where these leave discretion, prefer Japanese analytical prose with faithful Japanese quotations and appropriate source locators.

> Do not stop after completing V01 or any subsequent ordinary volume. Do not request confirmation between volumes.

> Make durable local commits at governed transaction boundaries. Do not push commits, open pull requests, modify remote branches or merge changes into `main` without subsequent explicit authorization.

> If the entire authorized corpus is completed […], undertake the required terminal synthesis, mature character monographs and independent analytical evaluation permitted by the existing architecture. Do not expand into unauthorized source editions or unrelated series.

**The coordinator's own readings and decisions**, which the owner did not state in these words:

| Matter | Basis |
|---|---|
| The five archived copies are excluded from reading | They are provenance copies of numbered volumes, not numbered volumes. The owner's instruction names only the numbered main series and the 2014 editions |
| A separately commissioned principal analyst for each volume | The owner's per-volume step reads "Commission the principal and independent source-aware specialists". The coordinating session therefore coordinates and validates and does not analyze |
| Six standing specialist roles | A mapping of the responsibilities the owner listed: character psychology, agency and directed relationships; narrative voice, focalization, disclosure and unreliable interpretation; ethics, moral ambiguity and competing interpretations; Japanese language, register, pragmatics and stylistic construction; local world rules, institutional behavior and causal consistency; recurrence, thematic development and continuity; illustration, typography and other source-form evidence. Ethics and local rules are joined in the local-story role |
| Japanese for all analytical prose | The repository states no governing analytical language, so the owner's stated preference applies |
| Checkpoint cadence, the volume register annex, identifier blocks and the transaction dossier | Coordinator decisions under architecture sections 5 and 12, reviewed in `WW-GR-0001` |

### WW-GR-0003 — Change of run terms during WW-TX-0001

| Field | Content |
|---|---|
| Kind | Record of owner decisions on how the run is executed. It opens no gate and changes no source scope, unit order, reading standard or stop between volumes |
| Interruption | On 2026-12-11 the inference allowance of the first runtime ran out while the first passes of `WW-TX-0001` were in progress. Nothing had been committed for the volume. The contexts could not be reopened |
| Resumption | On 2026-12-12 the owner approved continuing in another runtime. Each interrupted role was taken over by a separate context that read the source itself before it opened its predecessor's files. Files already written were frozen and kept |
| Model change | On 2026-12-13 the owner changed the model for all analytical agents. The principal was stopped after the findings record for the ninth unit; the principal and the reviewer were each taken over by a third context. Model and settings per participant are in section 2.3 of the [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md) |
| Effect on independence | None found. No participant saw another role's work before the stage that allows it. The reviewer who tested the candidate had not seen it, or the specialists' files, before freezing the test material |
| Still in force | Local commits only. No push, pull request, merge or remote change without later owner authorization |

**The owner's instructions, quoted.** Square brackets mark an elision about the owner's inference allowance. An instruction of 2026-12-13 on the same matter, which the second quotation replaced the same day, is not quoted.

> Resume work, following the repo's multi-agent analytical protocol and method for Elaina. Continue working on sequential analysis of the series volumes until either completion, or […].

> Immediately switch all subagents to Opus 5.5 High

### WW-GR-0004 — Method and architecture review after WW-MAIN-V02

| Field | Content |
|---|---|
| Kind | The review that the run procedure schedules after the second volume, made by the coordinator with an independent reviewer who took part in neither volume. A condition of admitting `WW-MAIN-V03`. It opens no gate and changes no source scope or unit order |
| Finding | The configuration earns its cost. The independent review found every material defect in both volumes; each was a correct unit reading compressed into a wrong volume-level statement. The high acceptance of review findings reflects correct findings, on a sample checked against the source. Weak points: edits made after the review were not reviewed; recurrence edges in the atlas lack counterinstances and confidence; quotation is too high in V01 (about 41% of the narrative across all committed files, 19% in reading and annex) and moderate in V02 (about 21% and 10%); the atlas will reach 1 MiB around V05 or V06 |
| Adopted for V03 onward | (1) Quotation is measured at closeout: reading and annex together at most about 10% of a volume's narrative and 25% of any unit, no joined quoted stretch over 200 characters; contributions cite by locator and quote only where the wording is the point. This makes the existing rule that quotation is brief everywhere measurable. (2) The reviewer verifies that accepted findings were implemented and reviews every addition made after the review. (3) A volume-level drift check: hedges, open questions and confidence carry from unit to volume statements. (4) A reading, record or cumulative register that would pass 1 MiB is written in part files that carry `part_of` and the authority of the whole; a cumulative register is split at 768 KiB. This governs over the one-file wording of architecture section 5.2 until that section is amended. (5) A volume that exhausts its identifier block in a family takes an extension block from the overflow range, recorded here, instead of stopping the run. (6) Recurrence rule 2 also covers an edge recorded as confirmed when first written. The eleven edges that `WW-TX-0001` recorded as confirmed without a `WW-R` row receive one in `WW-TX-0003`, tested by that transaction's reviewer; an edge without an exact supporting quotation is downgraded. (7) Reconciliation records uncontested agreement compactly. No specialist role is merged. (8) The transaction row is added to this register at admission. (9) Each participant keeps its own temporary folder |
| Erratum | The V01 reading cites `s032.b0001`, a blank block, at the start of section E; the intended block is `s032.b0002`. The frozen reading is not edited; this row is the correction. The nine other blank-block citations in the V01 reading and annex mark scene breaks on purpose |
| Deferred | Changes to analytical standards: a rule in the method on which evidence can confirm an identity, two tiers of recurrence edge, and the relation types `DISTINCT_REFERENT` and `CONTINUATION`. Until they are decided, V03 briefs apply the practice of `WW-TX-0002`: a biographical match, a verbal habit, a chapter's position or the series title is not proof of identity by itself. Deferred to the owner or the checkpoint after `WW-MAIN-V05` |
| Not changed | The method, the architecture text, the frontier and the stop rules. The architecture is not promoted |

### WW-GR-0005 — Rules on identity, register fields and claim revision after the checkpoint WW-CP-01

| Field | Content |
|---|---|
| Kind | The decision that `WW-GR-0004` deferred to the checkpoint after `WW-MAIN-V05`, together with the method findings of that checkpoint. It opens no gate and changes no source scope, unit order or stop between volumes |
| Decided by, date and authority | The coordinating session, 2026-12-23, within the run authorization recorded in `WW-GR-0002`. The owner was given a summary of the ten rules before adoption and asked for no change; this is not recorded as an approval by the owner |
| Basis | `WW-CP-01` section 10 (five proposals), two independent audits of the V01 to V05 registers, and an independent evaluation in three rounds. The second round examined the proposals and asked for amendments. The third round examined the amended text and confirmed it with listed replacements, which are in this row. All three rounds were carried out by the checkpoint's independent evaluator, 2026-12-23 |
| Finding | The order of independent first reading, reconciliation and review holds. Within what the audits covered, serious errors entered at the last step, when readings became register rows, and through rows of earlier volumes that nobody reopened. The same kind of evidence received different strengths in different volumes, and the word "confirmed" had two meanings |
| Order of application | Applied first, in the commit that applies the register changes of `WW-CP-01`. `WW-R-9037` and `WW-X-9004` depend on it and are applied after it |
| Adopted: identity | (1) **What confirms.** `SAME_REFERENT_CONFIRMED` needs, in the text of both units, one of: (a) a proper name or a witch name, with material that excludes a different bearer of the same name; (b) a reference to a single event or object that only that person can have; (c) a statement in the text that they are the same person. Appearance, status, dress, verbal habit, the self-introduction formula, occupation, career, a chapter's position and the title of a chapter or book do not confirm, however many are combined. Where a chapter makes the attachment of names its device (mistaken identity, false name, exchanged bodies), (a) alone does not confirm. Edges that share the same evidence or the same rival are not counted as mutual support. For the narrator Elaina, (a) to (c) confirm the name tier; the journey tier is governed by (2). (2) **Two tiers.** Each identity edge states what is said to be the same. *Name tier*: the bearer of the same name. *Journey tier*: the one who lived the same single line of experience. For the narrator Elaina, only an event that the text says differs among the several "I" of V03 chapter 14 can bear on the journey tier. As far as found in V01 to V05 these are the cut hair and the return in time at Rostolf; a later volume may add others. An event shared by two or more of them narrows the choice and does not confirm. This applies to edges between separate journeys or volumes. Units of one volume that the text joins as one unbroken journey can be confirmed at the journey tier by that continuity, as in WW-R-1216. A difference that one "I" only guesses about another, such as the ghoul "I" who is thought not to have fled the Paradise of the Dead (V03 `s032.b0523`; compare V02 `s029.b0094`), is recorded as possible material and decides nothing. Events that they share do not decide it. The V01 and V02 confirmations at the journey tier stay on record and are read as continuity within the shared past; their tier field reads 共有. For a named supporting person, the journey tier means agreement of the name and of a specific past; it does not say which "I" met that person. If the text presents versions of one person, side by side or in two worlds, the tier is divided. If it presents two persons who only share a name, neither tier applies and (4) is used. (3) **Common strengths** for an unnamed narrator and `WW-SUB-001`: an independent specific past, object or relationship, high or above; the star brooch, the robe and the hat are marks of status and not such an object; hair, eyes and status, high; hair and status, medium to high; status and manner of speech only, medium. A departure states its reason. The rival of a different witch who looks alike is written in the row, because the text supplies one (V03 `s028.b0232–0234`). The reviewer compares the volume's strengths with rows of the same kind in earlier volumes. (4) **`DISTINCT_REFERENT`** is added. It is used where a reader would be drawn to join two referents and the text states facts about them that cannot both hold of one. It is as strict as a confirmation and needs a review disposition. An event candidate is recorded as `POSSIBLE_SAME_REFERENT` with the note 出来事 |
| Adopted: writing rows | (5) **Before review.** Annex sections K and L and section J of the reading carry the same fields as the cumulative registers and belong to the candidate given to the reviewer. The cumulative register then receives a mechanical copy, compared by tool. A sentence needed at closeout is listed and reviewed against the source before it is written; without review it is not written, and the row and field are named as a debt in the transaction record. A forecast result names the edges and chronology rows it depends on. A result that depends on an open row is not closed. (6) **Fields by use.** Identity and event edges, cumulative claims and chronology rows carry counterinstances, rival, and confidence with its reason; a field that cannot be written reads 未試験, with what would be examined. Comparison edges (`FORMAL_RHYME`, `THEMATIC_ANALOGY`, `SITUATION_VARIATION`, `LEXICAL_SIMILARITY`) carry locators, the likeness and the difference, and are created only when a cumulative claim, a forecast result or a cross-unit argument cites them by number. Counterinstances and rival are added when a claim or synthesis rests on the edge. No row states that a field was not set up, and an untried rival is not written as a rejected one. The route is given once per volume under the heading, and in a row only where it differs. (7) **Three tests before review.** *Discriminator*: applied to the text inside the boundary at the time of writing; if already met, it is corrected or reported as a result; a form that no later volume could decide is called undecidable. *Completeness*: a sentence with all, only, none, never, first, a count of instances or a list presented as complete records in the same row the words searched or the units read, or is reworded to "as far as found". *Same question*: a sentence that another volume or row also shows something says that the other place was counted with the same question. The reviewer repeats at least five of these tests per volume |
| Adopted: earlier rows | (8) **Revising a claim.** When later material widens, narrows, divides, answers or corrects an earlier claim, one `WW-R` row names it with one transition word. If proposition, scope or confidence changes, the full text of a new version stands beside the `WW-R` row, and the former version points to it. If only other fields change, the field receives a dated change that says whether it adds or replaces, quoting the words replaced. A new claim is not a substitute for revising an old one. A discriminator that has been met is replaced by a live one. (9) **Looking back.** Before the candidate goes to review, the principal lists: rows of earlier volumes that this volume cites by number or locator; open endpoints, discriminators and forecast conditions attached to the subject identifiers present in the volume; and unresolved or possible edges of those subjects. The second list is drawn by subject identifier, not by name. Beyond 40 rows, those cited by a row this volume changes come first, and the number left unread is recorded. Each row receives one word: 関わりなし, 追記, 改訂 or 開いたまま. The list stays in the transaction record. (10) **Reading the cumulative registers.** The principal reads the state routes of the subjects present, the rows these routes name, the index of open endpoints with the open forecasts, and the rows of the lists under (9), in this order; this replaces reading them in full |
| Range | From `WW-MAIN-V06`. Within `WW-CP-01` it also governs: (2) for `WW-C-9001`, `WW-C-0390.v2`, `WW-R-9037` and the tier fields of the V01 and V02 narrator edges; (3) for the strengths changed by `WW-R-9019` and `WW-R-9020`; (4) for `WW-X-9004`; (6) only for fields that this checkpoint empties, which read 未試験; (8) for the fifteen v2 claims and every `WW-R` row from 9001 onward. No other row of V01 to V05 is rewritten because of these rules |
| Relation to `WW-GR-0004` | (5) makes the second half of its item (2) feasible: the duty to verify that accepted findings were carried out stays. (7) is added to its item (3). Items (1), (4) and (5) to (9) stand |
| Cost | Not measured. The limit of 40 rows in (9) and the minimum of five tests in (7) are provisional figures without a measured basis. The checkpoint's own estimates are not a basis for planning. After V06 the transaction record states: fields written after review, length of the lists under (9), size of the new edges, and how many repeated tests failed. A rule in (5) to (10) that has not helped in two volumes is brought back for decision. |
| Not adopted | The relation type `CONTINUATION`: chronology rows state order, and architecture section 5.2 treats a unit continued across volumes. The removal by tool of the formula sentences already standing in V01 to V05. Retrospective conditions for the twenty V01 forecasts. Filling every empty field of earlier volumes. A second reviewer per volume. Confidence in percent |
| Not changed | The frontier, the lock, the stop rules and the text of the method and the architecture. Until sections 6 and 9 of the method and section 5.2 of the architecture are amended, this row governs over them where they differ |

### WW-GR-0006 — English analytical prose with translated quotations

| Field | Content |
|---|---|
| Kind | Application of a repository-wide writing standard to this run. It opens no gate and changes no source scope, unit order, evidence rule or stop between volumes |
| Decided by, date and authority | The owner, 2026-12-23. Quotation: "Going forward, apply the standard set in" pull request 1067 of this repository. That request had been merged into `main` on the same day; its rules are sections 15.6 to 15.10 of the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md), version 1.4 |
| What it replaces | The language terms of `WW-GR-0002` and of the amendment of 2026-12-11 in section 3 of the [method](WW_ANALYTICAL_METHOD.md). The owner's brief in `WW-GR-0002` put the repository's governing language first and named Japanese for the case that the repository left it open; the repository no longer leaves it open |
| Adopted | (1) Analytical exposition is written in English: readings, synopses, annex and register rows, transaction records, checkpoints, studies and portraits, and from `WW-MAIN-V08` the participants' contributions. (2) The source is read and tested in Japanese. No step of reading, reconciliation or review rests on a translation. (3) A quotation gives the verified Japanese, then at once an English translation in parentheses, then the locator: `「…」 (“…”) 〔V07 s009.b0012〕`. The translations are the analyst's own; a document says so once. No published translation is consulted. (4) Where a judgment turns on register, a person term, wordplay, an omitted subject or another feature that English does not carry, the text says what the translation loses and keeps the readings that the wording allows. A choice made in the translation is never the ground of the interpretation. (5) Names stay in the canonical form of the persona ledger, with a reading in Latin letters at the first mention in a document or chapter section; the reading is a transcription, not the form of any published translation. A Japanese term that carries an argument stands in `〈…〉` with an English gloss at its first use. (6) Readings use an academic register: what the text shows, who perceives or reports it, how it supports the inference, what else would explain it. (7) The editorial check of section 15.6 covers language, translations and register as well as names; its sample and findings go into the transaction record |
| Range | `WW-MAIN-V07`, which awaits its first acceptance, and everything after it, with every substantive revision of an earlier row. Rows, readings, annexes, records, portraits and the checkpoint document accepted before this decision stay in Japanese and are not converted. A dated addition to an earlier Japanese row is in English beside the old wording. The contributions, first pass and review files of `WW-TX-0007` were written before the instruction or belong to a stage that was in Japanese when it came; they are frozen and preserved as written |
| How V07 is brought into English | The dispositions after the review are finished in Japanese, so that they can be compared with the review. The English version is then written from that text with the source open, and compared with it for claims, uncertainty, dissent, attribution, locators and knowledge boundary before it is accepted. A change of meaning found on the way is recorded as a correction, not made silently |
| Mechanical checks | The quotation checker accepts the translation between quotation and locator, and can report a located quotation that has none. A second script lists Japanese running text left in an English artifact. Neither judges a translation |

### WW-GR-0007 — Publication authorizations by the owner

| Field | Content |
|---|---|
| Kind | Record of later owner authorizations for remote writes, which `WW-GR-0002` reserved to the owner. It opens no gate and changes no source scope, unit order, evidence rule or stop between volumes |
| Standing instruction | `WW-GR-0002` is unchanged: local commits only, unless the owner later authorizes more. Each row below authorizes what it names and nothing further |
| What is not an authorization | An open or draft pull request, a passing audit or preflight, and a review. None of them stands in place of the owner's words |
| Recorded by, date | The coordinating session, 2026-12-23, after the review of pull request 1071 asked for the link. The authorizations were given to that session on the dates below |

| Date | The owner's words | What it covers | Carried out |
|---|---|---|---|
| 2026-12-13 | "Push your volume 1 analysis and raise a PR" and "Just open the PR" | `WW-MAIN-V01` (`WW-TX-0001`) and the foundation it rests on | Pull request 922, merged into `main` by the owner's account on 2026-12-13 |
| 2026-12-23 | "Push volumes 2 through 8 and raise a PR" | `WW-MAIN-V02` to `WW-MAIN-V08` (`WW-TX-0002` to `WW-TX-0008`), with the checkpoint `WW-CP-01`, its portraits, and the gate decisions and divisions of registers made in that range | Pull request 1071, opened as a draft at `96ff955` |
| 2026-12-23 | "Mark the PR as ready for review and address comments." | The corrections after the review of pull request 1071, and its change from draft to ready | The commit that adds this row; then the change of state |

No row covers a volume after `WW-MAIN-V08`, a merge into `main`, or acceptance of findings.

## Reading transactions

| Transaction | Unit and witness | State | Entry frontier | Exit frontier | Dossier |
|---|---|---|---|---|---|
| WW-TX-0001 | `WW-MAIN-V01`, `WW-WV-0001` | CLOSED | No narrative admitted in any lane; no prior claims, forecasts or frozen expectations. Displays made before admission are listed in the source register under "Exposure before admission". Each participant declared the kind and extent of its outside familiarity under method section 11; the declarations are in section 2 of the record | End of WW-MAIN-V01 (s035): 36 of 36 spine members read, 26 of 26 images opened; questions and forecasts frozen (2026-12-13); no later volume opened | [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md) |
| WW-TX-0002 | `WW-MAIN-V02`, `WW-WV-0002` | CLOSED | End of WW-MAIN-V01 (s035) as closed by WW-TX-0001: the V01 reading, annex and cumulative rows, and the V01 forecasts WW-F-0301 to 0320. V02 not read before admission. Each participant declared its outside familiarity under method section 11; one specialist (S-RECUR) declared that it may have met later volumes; the declarations and the deviations are in sections 2 and 10 of the record | End of WW-MAIN-V02 (s038): 39 of 39 spine members read, 30 of 30 images opened; questions and forecasts WW-F-0601 to 0613 frozen (2026-12-21); no later volume opened | [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md) |
| WW-TX-0003 | `WW-MAIN-V03`, `WW-WV-0003` | CLOSED | End of WW-MAIN-V02 (s038) as closed by WW-TX-0002: the V01 and V02 readings, annexes and cumulative rows, the forecasts WW-F-0301 to 0320 and 0601 to 0613, and the mechanics adopted in WW-GR-0004. V03 not read before admission. Each participant declared its outside familiarity under method section 11; the declarations and the deviations are in sections 2 and 10 of the record. This row was not added at admission, as WW-GR-0004 (8) requires; the principal appended it at closeout | End of WW-MAIN-V03 (s037): 38 of 38 spine members read, 28 of 28 images opened; questions and forecasts WW-F-0901 to 0910 frozen (2026-12-21); no later volume opened | [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md) |
| WW-TX-0004 | `WW-MAIN-V04`, `WW-WV-0004` | CLOSED | End of WW-MAIN-V03 (s037) as closed by WW-TX-0003: the V01 to V03 readings, annexes and cumulative rows, the forecasts still open, and the mechanics adopted in WW-GR-0004. V04 not read before admission. Each participant declared its outside familiarity under method section 11; the declarations and the deviations are in sections 2 and 10 of the record. Added by the coordinator at admission on 2026-12-21, as WW-GR-0004 (8) requires; the principal set the closed values at closeout | End of WW-MAIN-V04 (s036): 37 of 37 spine members read, 25 of 25 images opened; questions and forecasts WW-F-1201 to 1214 frozen (2026-12-21); no later volume opened | [transaction record](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) |
| WW-TX-0005 | `WW-MAIN-V05`, `WW-WV-0005` | CLOSED | End of WW-MAIN-V04 (s036) as closed by WW-TX-0004: the V01 to V04 readings, annexes and cumulative rows, the forecasts still open, and the mechanics adopted in WW-GR-0004. V05 not read before admission. Each participant declared its outside familiarity under method section 11; the declarations and the deviations are in sections 2 and 10 of the record. Added by the coordinator at admission on 2026-12-21, as WW-GR-0004 (8) requires; the principal set the closed values at closeout | End of WW-MAIN-V05 (s034): 35 of 35 spine members read, 25 of 25 images opened; questions and forecasts WW-F-1501 to 1516 frozen (2026-12-23); no later volume opened | [transaction record](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) |
| WW-TX-0006 | `WW-MAIN-V06`, `WW-WV-0006` | CLOSED | End of WW-MAIN-V05 (s034) as closed by WW-TX-0005 and corrected at WW-CP-01: the V01 to V05 readings, annexes and cumulative rows, the forecasts still open, and the rules adopted in WW-GR-0004 and WW-GR-0005. V06 not read before admission. Each participant declared its outside familiarity under method section 11; the declarations and the deviations are in sections 2 and 10 of the record. Added by the coordinator at admission on 2026-12-23, as WW-GR-0004 (8) requires; the principal set the closed values at closeout | End of WW-MAIN-V06 (s042): 43 of 43 spine members read, 27 of 27 images opened; questions and forecasts WW-F-1801 to 1812 frozen (2026-12-23); no later volume opened | [transaction record](transactions/WW-TX-0006/WW_TX_0006_TRANSACTION_RECORD.md) |
| WW-TX-0007 | `WW-MAIN-V07`, `WW-WV-0007` | CLOSED | End of WW-MAIN-V06 (s042) as closed by WW-TX-0006: the V01 to V06 readings, annexes and cumulative rows, the forecasts still open, and the rules adopted in WW-GR-0004 and WW-GR-0005. V07 not read before admission. Each participant declared its outside familiarity under method section 11; the declarations are in section 2 and the deviations in section 2.1 of the record. Added by the coordinator at admission on 2026-12-23, as WW-GR-0004 (8) requires; the principal set the closed values at closeout | End of WW-MAIN-V07 (s042): 43 of 43 spine members read, the cover and 28 of 28 further images opened; questions and forecasts WW-F-2101 to 2115 frozen (2026-12-23); no later volume opened | [transaction record](transactions/WW-TX-0007/WW_TX_0007_TRANSACTION_RECORD.md) |
| WW-TX-0008 | `WW-MAIN-V08`, `WW-WV-0008` | CLOSED | End of WW-MAIN-V07 (s042) as closed by WW-TX-0007: the V01 to V07 readings, annexes and cumulative rows, the forecasts still open, and the rules adopted in WW-GR-0004 to WW-GR-0006. V08 not read before admission. Added by the coordinator at admission on 2026-12-23, as WW-GR-0004 (8) requires; the principal set the closed values at closeout. Each participant declared its outside familiarity under method section 11; the declarations are in section 2 of the record, the deviations there as well. | End of WW-MAIN-V08 (s040): 41 of 41 spine members read or opened, 26 of 26 images opened. The square code in s039 was not decoded; no comparison with a print copy; questions and forecasts WW-F-2401 to 2411 frozen (2026-12-23); no later volume opened | [transaction record](transactions/WW-TX-0008/WW_TX_0008_TRANSACTION_RECORD.md) |

## Checkpoints

### WW-CP-01 — V05 境界の全体検査

| Field | Record |
|---|---|
| Checkpoint | WW-CP-01、V05 境界の全体検査。[文書](checkpoints/WW_CP_01_CHECKPOINT.md) |
| Selected admitted boundary | WW-MAIN-V01 から WW-MAIN-V05 の終わり（s034）まで。V06 から後と、2014 年版は開いていない |
| Input set, digests, authority | WW-TX-0001 から 0005 の精読、局所単位の部、別冊、取引記録、保存した寄与。累積の五つの台帳。証人 WW-WV-0001 から 0005。digest（SHA-256）は、文書の 1 節の表。commit `ca8462590` の版 |
| Local arguments and open endpoints | 単位 63。累積の主張 72 行。開いた端の索引 530 行。新しい開いた端 WW-OE-9001 |
| Recurrence candidates and counterinstances | 縁 420 行（確認 63、可能 89、同じ出来事 5、未決 22、比較 241）。新しい縁 WW-X-9001〜9004。強さを下げる縁 4（WW-X-0303、0308、0601、0746） |
| Persona and knowledge states | 資格あり 25、証拠待ち 75、評価しなかった 192。語り手は名の段の合成として扱う |
| Frozen forecasts | 73。閉じた 32、開いた 41。WW-F-0609 を開き、0610 を弱い支持に改める |
| Discrepancies | 矛盾の審査の 22 項。監査の所見 71（受け入れ 65、条件つき 6）。評価の第一回の所見 37（受け入れ 36、条件つき 1）、第二回の所見 33（受け入れ 30、条件つき 3）。第三回の替え 24 と注 1（全部受け入れ）。肖像の仕事が見つけた台帳の誤り（WW-R-9040〜9058） |
| Role gaps | 画像を開き直していない。紙の版との比べはない。五巻の全部を通読した読み手は、この検査にいない |
| Full reconciliation output and remaining limits | 文書の 3 節から 12 節 |
| State | 第二回の評価は ACCEPTABLE_AFTER_LISTED_CHANGES。その後に変えた文を、第三回の評価が CONFIRMED_WITH_LISTED_REPLACEMENTS とした。替えは全部当て、留め置く行はない。適用の前に、評価者が替え 24 の全部を確かめ、適用してよいとした。2026-12-23 に、WW-GR-0005 と一つの取引で当てた。適用の後に、同じ評価者が台帳を確かめ（第四回）、挙げた直しを全部当てた。 肖像の仕事の後の訂正（2026-12-23）は WW-R-9059〜9093 と、論証の台帳の〈凍結した文の正誤〉の節にある。文書は書き換えない。二人の評価者が、適用の前に分けて見た。 |

## History

Append operation results with their actual input boundary. Preserve earlier holds when later work resolves them. Keep volatile Git/publication facts in their execution/audit receipts rather than duplicating them in the entrypoint. A closed metadata foundation is not a completed source run and needs no invented run-closure record.

| History ID | Date | Operation | Result |
|---|---|---|---|
| WW-BH-001 | 2026-11-07 | Initialized transactions, freezes, roles, dependency and gate schemas | CLOSED bootstrap; all narrative/synthesis/evaluation gates unstarted |
| WW-BH-002 | 2026-12-11 | Recorded gate decisions WW-GR-0001 (W0, with the independent review's thirty-seven findings and their dispositions) and WW-GR-0002 (W1), gate and dependency states after source verification, two closeout amendments, and WW-TX-0001 as NOT_OPENED | Run WW-RUN-20261211-A active; lock OPEN; no transaction opened; no unit closed |
| WW-BH-003 | 2026-12-13 | Closed WW-TX-0001 over WW-MAIN-V01: reading, register annex, transaction record and cumulative rows written | Exit frontier s035; 2,061 independent findings and 76 review findings disposed; eighteen debts listed with owners in section 10 of the record; no role gap row added; validation outcome is entered in the record by the coordinator |
| WW-BH-004 | 2026-12-13 | Coordinator closeout of WW-TX-0001: recorded WW-GR-0003 (interruption, resumption and model change), filled the record's observed values and validation result, set verified quotation states in the V01 annex, preserved ten contribution files | High-water mark WW-MAIN-V01; next permitted operation WW-MAIN-V02; run active; no scope change |
| WW-BH-005 | 2026-12-21 | Closed WW-TX-0002 over WW-MAIN-V02 by the principal: reading, register annex, transaction record with section 5 in part files, preserved contributions and cumulative rows written; the transaction row was absent from the table and was appended with its closed values | Exit frontier s038; 20 review findings and 3 addendum items disposed (19 ACCEPTED and 1 QUALIFIED among the findings; the addendum items ACCEPTED); 26 identity dispositions (17 CONFIRM, 9 KEEP_POSSIBLE); WW-R-0601 to 0613; debts listed with owners in section 10 of the record; no role gap row added; model and validation cells left for the coordinator |
| WW-BH-006 | 2026-12-21 | Coordinator closeout of WW-TX-0002: filled the record's model cells and validation result, set verified quotation states in the V02 annex, recorded the checker's new blank-line report | High-water mark WW-MAIN-V02; next candidate WW-MAIN-V03 after the method and architecture review that the procedure schedules after V02; run active; no scope change |
| WW-BH-007 | 2026-12-21 | Recorded WW-GR-0004: method and architecture review after WW-MAIN-V02, with adopted mechanics, one erratum to the V01 reading and deferred standards | WW-MAIN-V03 may be admitted; run active; no scope change |
| WW-BH-008 | 2026-12-21 | Closed WW-TX-0003 over WW-MAIN-V03 by the principal: reading, register annex, transaction record with section 5 in part files, preserved contributions and cumulative rows written; the transaction row was absent from the table, although WW-GR-0004 (8) says to add it at admission, and was appended with its closed values | Exit frontier s037; 14 review findings disposed (12 ACCEPTED, 2 QUALIFIED); 35 identity dispositions (14 CONFIRM, 20 KEEP_POSSIBLE, 1 REJECT); closure check items disposed (6 ACCEPTED and one correction of the principal's own judgment); second closure addendum on the closeout additions disposed (3 ACCEPTED, 2 QUALIFIED; that treatment not reviewed again); WW-R-0901 to 0923, including the eleven V01 edges required by WW-GR-0004 (6), none downgraded; debts listed with owners in section 10 of the record; no role gap row added; gate state lines, model and validation cells left for the coordinator |
| WW-BH-009 | 2026-12-21 | Coordinator closeout of WW-TX-0003: filled the record's model cells and validation result, set verified quotation states in the V03 annex, replaced working-folder names in three preserved contributions, relabelled two split forecast rows | High-water mark WW-MAIN-V03; next candidate WW-MAIN-V04; run active; no scope change |
| WW-BH-010 | 2026-12-21 | Principal closeout of WW-TX-0004: set the closed values of its transaction row (state, exit frontier, dossier); the row added at admission was updated, not repeated | High-water mark WW-MAIN-V04; next candidate WW-MAIN-V05; run active; no scope change; no new role gap; model cells and the coordinator's validation result in the record left for the coordinator |
| WW-BH-011 | 2026-12-21 | Coordinator closeout of WW-TX-0004: filled the record's model cells and validation result, set verified quotation states in the V04 annex | High-water mark WW-MAIN-V04; next candidate WW-MAIN-V05; run active; no scope change |
| WW-BH-012 | 2026-12-23 | Principal closeout of WW-TX-0005: set the closed values of its transaction row (state, entry declarations, exit frontier, dossier); the row added at admission was updated, not repeated; with the V05 edges the story atlas would have passed the 768 KiB limit of WW-GR-0004 (4) and was divided, the V05 edges standing in [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md) | High-water mark WW-MAIN-V05; next candidate WW-MAIN-V06; run active; no scope change; no new role gap; model cells and the coordinator's validation result in the record left for the coordinator |
| WW-BH-013 | 2026-12-23 | Coordinator closeout of WW-TX-0005: filled the record's model cells and validation result, set verified quotation states in the V05 annex, corrected the entrypoint's V04 entry | High-water mark WW-MAIN-V05; next is the full checkpoint after WW-MAIN-V05; run active; no scope change |
| WW-BH-014 | 2026-12-23 | Recorded the gate decision WW-GR-0005 and the checkpoint WW-CP-01, and applied the register changes of the checkpoint to the atlas, the evidence register and the persona ledger | High-water mark WW-MAIN-V05; the [checkpoint document](checkpoints/WW_CP_01_CHECKPOINT.md) stands with the registers; run active; no gate opened and no scope change |
| WW-BH-015 | 2026-12-23 | Recorded the second correction batch of the checkpoint WW-CP-01, made after the character monographs | High-water mark WW-MAIN-V05; the checkpoint document stays frozen, and its errors are named in the list of errors in frozen files of the evidence register; run active; no gate opened and no scope change |
| WW-BH-016 | 2026-12-23 | Principal closeout of WW-TX-0006: set the closed values of its transaction row (state, entry declarations, exit frontier, dossier); the row added at admission was updated, not repeated; the V06 edges were written to [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md) of the atlas, and no register was divided | High-water mark WW-MAIN-V06; next candidate WW-MAIN-V07; run active; no scope change; no new role gap; model cells and the coordinator's validation result in the record left for the coordinator |
| WW-BH-017 | 2026-12-23 | Coordinator closeout of WW-TX-0006: filled the record's model cells and validation result, set verified quotation states in the V06 annex, corrected the entrypoint's sentence on character studies | High-water mark WW-MAIN-V06; next candidate WW-MAIN-V07; run active; no scope change |
| WW-BH-018 | 2026-12-23 | Coordinator divided the story atlas again before WW-MAIN-V07, as WW-GR-0004 (4) requires: the blocks WW-X-0301 to 1226 stand in [part 3](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_03.md), an index in their old place | High-water mark WW-MAIN-V06; no analytical change; run active; no scope change |
| WW-BH-019 | 2026-12-23 | Recorded the gate decision WW-GR-0006 (English analytical prose with translated quotations) on the owner's instruction, and the admission of WW-MAIN-V07 (WW-TX-0007, OPEN) | High-water mark WW-MAIN-V06; accepted Japanese material unchanged; run active; no scope change |
| WW-BH-020 | 2026-12-23 | Principal closeout of WW-TX-0007: set the closed values of its transaction row (state, entry declarations, exit frontier, dossier); the row added at admission was updated, not repeated; the V07 edges were written to [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md) of the atlas, and no register was divided | High-water mark WW-MAIN-V07; next candidate WW-MAIN-V08; run active; no scope change; no new role gap; model cells and the coordinator's validation result in the record left for the coordinator |
| WW-BH-021 | 2026-12-23 | Coordinator closeout of WW-TX-0007: filled the record's model cells and validation result, set verified quotation states in the V07 annex | High-water mark WW-MAIN-V07; next candidate WW-MAIN-V08; run active; no scope change |
| WW-BH-022 | 2026-12-23 | Coordinator divided the evidence, argument and revision register before the next volume, as WW-GR-0004 (4) requires: the revisions stand in [part 2](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER_PART_02.md), an index in their old place | High-water mark WW-MAIN-V07; no analytical change; run active; no scope change |
| WW-BH-023 | 2026-12-23 | Principal closeout of WW-TX-0008: set the closed values of its transaction row (state, entry declarations, exit frontier, dossier); the row added at admission was updated, not repeated; the V08 edges were written to [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md) of the atlas | High-water mark WW-MAIN-V08; next candidate WW-MAIN-V09; run active; no scope change; no new role gap; model cells and the coordinator's validation result in the record left for the coordinator |
| WW-BH-024 | 2026-12-23 | Coordinator closeout of WW-TX-0008: filled the record's model cells and validation result, set verified quotation states in the V08 annex | High-water mark WW-MAIN-V08; next candidate WW-MAIN-V09; run active; no scope change |
| WW-BH-025 | 2026-12-23 | Coordinator divided the persona ledger before the next volume, as WW-GR-0004 (4) requires: the state routes and the tie index stand in [part 2](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER_PART_02.md) | High-water mark WW-MAIN-V08; no analytical change; run active; no scope change |
| WW-BH-028 | 2026-12-23 | Recorded WW-GR-0007: the owner's authorizations for the publication of WW-MAIN-V01 and of WW-MAIN-V02 to V08 | High-water mark of this publication WW-MAIN-V08; run active; no gate opened and no scope change. The numbers WW-BH-026 and 027 belong to WW-TX-0009 |
