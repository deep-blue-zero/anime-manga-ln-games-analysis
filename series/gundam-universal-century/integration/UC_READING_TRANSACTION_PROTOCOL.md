---
title: "Universal Century — Reading transaction and integration protocol"
artifact_id: UC_READING_TRANSACTION_PROTOCOL
artifact_type: reading_transaction_protocol
series: gundam-universal-century
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: UC-INITIAL
source_boundary: "NONE; bootstrap foundation, no admitted narrative evidence"
canonical_home: series/gundam-universal-century/integration/UC_READING_TRANSACTION_PROTOCOL.md
created: 2026-11-29
last_updated: 2026-11-29
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Universal Century — Reading transaction and integration protocol

## 1. Purpose and present boundary

This protocol defines the atomic closeout of a future authorized source reading and the transfer of its evidence into the UC corpus. It implements the [method](../framework/UC_ANALYTICAL_METHOD.md) and [architecture](../framework/UC_SYNTHESIS_ARCHITECTURE.md), with the corpus [topology](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md), [continuation](../../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md), [handoff](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) and [AV reconciliation](../../../governance/source-policies/MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md) policies retaining authority over their responsibilities.

The bootstrap records no active run, source receipt, accepted reading, independent episode observation or AV inspection. Its lock is CLOSED. The protocol is a designed workflow, not evidence that any worker has passed a capability probe or that a source unit has been read.

## 2. Standing reading configuration

| Role | Responsibility and source access |
| --- | --- |
| Principal analyst and analytical integrator | Complete required inspection of the whole admitted unit; integrated causal, character and formal reading; reconciliation of contributions; sole mutable owner of shared analytical state |
| Independent character/language specialist | Direct inspection proportionate to the assigned Japanese language, cognition, relationships and ordinary-life questions; independently formed observations with access to surrounding source context |
| Independent critical reviewer | A third context, normally distinct from the specialist; direct diagnostic source checks, counterexamples, attribution/frontier checks and review of material omissions and proposed acceptance |
| AV specialist/reviewer when required | Verified auditory or continuous-AV inspection of assigned channels/intervals, clock calibration, independent observation freeze and claim-level adjudication |
| Repository author | Exact-path editing, validation and publication of the reconciled series change; may be the principal, but does not turn structural validation into analytical acceptance |

Every substantive TV unit and the CCA film use the default principal/specialist/distinct-reviewer arrangement. **No reduced unit class is preauthorized.** If a later admitted unit is unusually bounded, a reduced configuration is permissible only under topology Section 4.1.2 with a recorded unit-specific reason; it still requires an independent source-aware contribution and critical review. An introductory or recap classification does not itself waive its applicable reading responsibilities.

An AV worker may also fill a specialist or review responsibility when actual independence, source coverage and capability suffice. Combining those functions cannot eliminate the independent critical-review context required by the standing configuration. A reviewer need not reread the whole source unless its assignment requires it; only the principal has that universal coverage duty.

Routine coordination carries assignments, references, status and blockers. Intellectual integration retrieves the actual findings and evidence needed to decide. Split these responsibilities when useful without manufacturing extra agents or duplicated general summaries. Resolve cognitive class and evidence capability per role under the live reasoning policy.

## 3. Assignment and independence

Before dispatch, bind each assignment to the owner-authorized mode, source range, work/witness/unit, entering frontier, permitted outputs and stop boundary. Provide a neutral source question, the relevant structural index and access to sufficient surrounding material. The specialist may expand inspection to test attribution or missed evidence; the principal's semantic tags are not an exhaustive relevance filter.

The independent participant works in a separate context and forms its own observations before receiving principal conclusions to the extent its role allows. The critical reviewer should inspect decisive evidence before reading the candidate interpretation where practical, and select some evidence outside the principal's initial issue list when testing coverage. A single context performing several named roles is not independence.

Do not expose independent first-pass workers to the earlier chat's character hypotheses, prospective ratings, a later-horizon synopsis, unadmitted novels or future installment summaries. Record actual prior knowledge and accidental exposure. Model/provider diversity is optional; independent context and adequate evidence access are necessary.

On a shared board or swarm surface, keep traffic neutral until all observations required to be independent are frozen. Preserve actual file/message exposure and freeze references. An instruction to avoid others' files is not proof that isolation occurred. If it cannot be established, record the limitation and replace the affected independent responsibility through a verifiably separate route before acceptance; do not discard valid work or invent independent credit.

All substantive contributions remain within the same authorized frontier. Parallelizing future episodes to accelerate the run is not permitted when their findings would contaminate the current prospective reading. Retrospective specialist synthesis may run in parallel against one frozen admitted snapshot with distinct output paths.

## 4. Source and capability gate

Before the first unit, and again when the route or source changes materially:

1. Recover the actual owner authorization and named terminal boundary. A proposed reading list, an available file or an OPEN architecture lock alone is insufficient.
2. Verify work, edition/witness, unit mapping, Japanese track and source provenance under the [source register](../source-inventory/UC_SOURCE_AND_CONTINUITY_REGISTER.md).
3. Verify transport, processing and actual inspection separately. Each worker's relevant image/audio/continuous-AV route needs its own adequate probe; a principal's successful probe does not certify a specialist.
4. Resolve required versus optional channels and record the actual capabilities as `VERIFIED`, `UNVERIFIED` or `UNAVAILABLE`, with scope and limitations.
5. Confirm the method/architecture and day-one infrastructure are current-eligible and adequate; only a truthful gate verification can change the lock.
6. Record an authorized active run through the existing continuation fields before admitting its first unit. Preserve start, terminal boundary, mode, accepted high-water mark and next candidate as distinct facts.

No new authorization mechanism is created by this protocol. A blocker is recorded in the existing current map and appropriate source/transaction record; the author must not invent a completion or exception to satisfy a machine check.

## 5. Unit transaction and durable receipt

Create a real unit receipt only when work occurs. Its canonical filename is `<unit>_TRANSACTION.md` under that installment's `checkpoints/` home, using the stable unit key exactly: for example, `UC0079-E001_TRANSACTION.md`. The corresponding reading uses `UC0079-E001_DEEP_READING.md` in the architecture's reading home; preserve the hyphen inside every unit ID. A receipt has `artifact_type: reading_transaction`, complete authority metadata and the same source boundary as the work it accounts for. It does not become another project entrypoint.

The receipt preserves these responsibilities without requiring one permanent public file per worker:

| Record | Minimum recoverable content |
| --- | --- |
| Entry | Authorization reference; mode/start/terminal; work/witness/unit; entering accepted state; actual exposure |
| Inspection | Required channels; capability basis; actual intervals inspected; unavailable or partial layers; source/derivative and clock identity |
| Participation | Separate context and participant/role; assignment; settings requested versus actually observed; unknown settings left unknown |
| Independent findings | Significant observations, evidence locators, interpretations, rival explanations, corrections, counterexamples and gaps |
| Reconciliation | Material finding or claim; integrator disposition; reason and evidence; disagreement retained where unresolved |
| Cumulative delta | Exact reading, local-state, evidence, claim and shared-ledger changes, including justified no-change decisions |
| Acceptance | Independent critical-review result; channel obligations; named-subject check; semantic decision and remaining limits |
| Exit/recovery | Frozen unit-end expectations; accepted high-water change or its absence; next operation allowed by the existing run; unfinished responsibilities |

Dispositions are adopted, qualified, rejected with evidence or left open; an existing claim uses `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN` with its `UC-CL-` and `UC-RV-` records. “Three agents agreed” or “review passed” cannot replace the material findings and their reasons.

The public receipt contains substantive sanitized contributions, not raw chat logs, source media, extensive transcripts, private acquisition paths or credentials. Retained working observations can remain in their authorized evidence/working plane, but public analysis must not depend on an inaccessible transcript to explain why a significant correction was adopted.

Record requested model/effort separately from observed execution facts. Runtime settings, token totals, sampling and costs remain unknown when not exposed. Several workers using the same model may be independent; several model names do not prove independence.

## 6. CCA film handling

`UCCCA-F001` remains one atomic film transaction. The principal may divide inspection into meaningful movements and retain interim working checkpoints, each mapped to the master film clock and actual exposure frontier. Those checkpoints do not certify the film as accepted or become separately counted episodes.

Any genuinely prospective movement-level prediction freezes before the participant sees the later movement. The full-film synopsis and retrospective argument are finalized only after those freezes. A participant already aware of the film's resolution supplies a retrospective reading and discloses that fact.

The independent specialist and reviewer can be assigned diagnostic movement sets with access to surrounding context; their coverage and remaining limits must be recoverable. Cross-movement causality, recurrence and ending claims receive film-level reconciliation before the one film high-water advance.

## 7. AV reconciliation

Use a per-unit queue for claims about movement, action causality, evolving performance, editing or music-image relations that exceed the available bundle's support. The [method's AV companion](../framework/UC_ANALYTICAL_METHOD.md#8-continuous-av-companion) defines the evidence need and clock. The corpus protocol also governs an explicitly adopted AV-primary mirror route.

1. **Observation packet:** give a neutral observable question, source object/interval, channel, escalation state, `REQUIRED`/`OPTIONAL` status and clock anchors. Withhold the claim, expected answer and disconfirmation formulation.
2. **Capability and calibration:** verify combined perception and effective visual sampling; align the supplied source/clip to the unit clock with enough anchors for the question. Record offset, drift and precision. Block timing-dependent items whose mapping is unreliable.
3. **Independent observation:** inspect assigned intervals with surrounding context, record what occurred before interpretation, answer neutral questions, and freeze the observation log.
4. **Release and adjudication:** expose the claim packet only after the freeze. Record every claim transition, including preservation, and separately record unprompted new findings.
5. **Source-aware integration:** assess lane permissions, anchoring, counterevidence and interpretive alternatives. A perceptual report deserves serious consideration, but neither model nor lane has automatic authority.
6. **Write-through:** apply accepted changes to mutable claims and cumulative homes, with attributable errata for frozen readings. Do not silently rewrite a prospective account.

An observation is `ANCHORED` only when its supporting interval is calibrated, tied to a cue/frame or other verified anchor, re-viewed, within effective sampling resolution and supplied with required corroboration. Otherwise preserve it as `REPORTED` with its limits. `ANCHORED` does not make the resulting interpretation certain.

The integrator may contradict an observation using accessible evidence of a locator failure, internal inconsistency, source conflict or an exceeded lane permission. A concrete reliability concern on an inaccessible channel is a verification request, not disproof. Return a disputed item once with a specific question; if it remains load-bearing, use one adequate independent verification route when available. Continued disagreement remains `OPEN`; do not iterate toward consensus.

Preserve suspected subtitle divergence for Japanese verification, and separate a dispute about what was perceptible from a disagreement about what it means. Measurements may settle timing without settling motive. No AV claim gains support merely because a remaining queue item was omitted from the report.

## 8. Local and shared state

The installment's state ledger owns its source-bounded local observations and accepted unit history. The shared evidence index owns retrievable source coordinates; shared claims own revision history; other shared ledgers reconcile recurring subjects, relations, institutions and form through links to local rows and evidence IDs. The [architecture](../framework/UC_SYNTHESIS_ARCHITECTURE.md) defines these responsibilities.

The principal/integrator alone applies shared-state changes for a transaction. Specialists return scoped findings and do not concurrently edit the current map, common ledger or another worker's reading. An unchanged shared dimension is recorded as unchanged, not padded with a duplicate row.

Do not overwrite a local historical state with a later interpretation, treat catalogue metadata as a source observation, or count multiple derivative references to the same event as independent evidence. A later installment changes shared current interpretation through a visible transition while preserving earlier source and disclosure states.

## 9. Semantic closeout

A unit may advance the accepted frontier only when:

- its required principal coverage is complete and reproducible within the declared lanes;
- genuine independent specialist participation and critical source review are recoverable;
- significant contributions, counterexamples and disagreements survive integration;
- mandatory evidence obligations are resolved, or the affected responsibility has been legitimately and explicitly bounded;
- the current-unit story synopsis appears near the front and respects the source frontier;
- identities, actions, speakers, recipients and belief attributions pass the bounded named-subject/reference check;
- local state, shared deltas, claim history, locators and coverage agree;
- the actual next candidate remains inside the authorized run, or the run stops with no further candidate.

The reference check samples the synopsis, a substantial middle passage and the exit account, extending to major relationships and ambiguous attribution. Record supported repairs and unresolved issues. A scanner can find candidate ambiguities; it cannot certify identity correctness.

Required unresolved work blocks its corresponding completion claim. Optional enrichment can remain visible without blocking otherwise adequate scoped work. Reviewers cannot silently downgrade a required channel or grant themselves an extra source range to close the receipt. Completion of a prose draft alone is insufficient.

## 10. Interrupted work and handoff

On interruption, preserve the last accepted high-water mark. Record inspected intervals, partial findings, pending independent work, unresolved evidence and uncommitted deltas. Resume from the exact verified checkpoint and current authorization; do not restart accepted units just to regain familiarity or infer completion from a conversational statement.

At an accepted tranche, a substantial synthesis transfer uses the corpus handoff contract: immutable evidence basis, complete target artifacts, source/witness/frontier, relevant ledgers and readings, current claim revisions, competing accounts, required debts, exact output homes and role-specific acceptance conditions. A summary is navigation, not the complete input.

The receiving integrator verifies delivered bytes, scope, actual coverage and base/current drift before adoption. Preserve substantive prose and evidence unless a demonstrated defect requires change. If later AV verification alters a central premise, reopen the affected synthesis and its dependents before semantic acceptance; appending a note does not settle that change.

## 11. Repository publication and bootstrap status

The repository author follows the live [pre-commit checklist](../../../governance/policies/CHANGE_INTEGRATION_CHECKLIST.md): changes remain inside this series root and its descriptor, exact paths are staged, author preflight and approved-identity checks pass, full candidate changes are reviewed, and publication uses a non-forced push with an open series PR and a successful exact-head Repository integration audit. Housekeeping owns generated routing; discovery and capability outputs retain their designated owners. The CI agent or owner controls integration into main.

Semantic acceptance, branch publication and integration are separately reported. Workflow status belongs to Git/PR records, not stale prose in the current map. A passing validator does not certify source fidelity.

At bootstrap, all unit receipts, accepted reading counts, model/test records and source-specific capability results are absent. These documents establish the foundation's workflow; its review and publication are recorded separately. Subsequent source preparation and reading require the truthful gates above.
