---
title: "Makeine — Reading transaction protocol"
artifact_id: MAKEINE_READING_TRANSACTION_PROTOCOL
artifact_type: reading_transaction_protocol
series: makeine
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-INITIAL
source_boundary: "NONE; bootstrap architecture and metadata reconnaissance only"
canonical_home: series/makeine/integration/MAKEINE_READING_TRANSACTION_PROTOCOL.md
created: 2026-12-01
last_updated: 2026-12-20
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Reading transaction protocol

## 1. Purpose and current state

A reading transaction turns one authorized, source-bounded unit into accepted analysis, cumulative state and a recoverable next boundary. It includes substantive independent work and critical review before closeout. A complete-looking reading file alone does not establish an accepted unit.

The [current map](../CURRENT_STATE_AND_CORPUS_MAP.md) is the sole entrypoint. The [architecture](../framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md) fixes corpus scope and homes; the [method](../framework/MAKEINE_ANALYTICAL_METHOD.md) fixes evidence discipline. The [topology policy](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md), [continuation policy](../../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md), [handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md), [inspection-lane policy](../../../governance/source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md), [AV reconciliation protocol](../../../governance/source-policies/MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md), [reasoning policy](../../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md) and [archive policy](../../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md) govern their respective responsibilities.

At bootstrap the architecture lock is `CLOSED`, source admission and run authorization are `NONE`, and source/capability readiness remains unverified. This protocol creates no active sequential execution, source receipt, accepted reading or run-closure artifact.

## 2. Participants and independence

| Responsibility | Default assignment and contribution |
| --- | --- |
| Principal/integrator | Inspects the complete admitted unit in its assigned lane, maintains causal and disclosure continuity, writes the reading, adjudicates findings and owns shared-file integration |
| Independent source-aware specialist | Examines a declared responsibility directly from the admitted source; normally Japanese narration/register, character/relationship/ordinary-life evidence or another unit-specific dimension; returns substantive observations, counterexamples and locators |
| Independent critical reviewer | Normally a distinct context; challenges claims, attribution, alternatives, coverage and completion; directly checks diagnostic source material and samples beyond the principal's selected issue list |
| Later continuous AV specialist | For the planned whole-episode performance, pacing, editing and sound-development inquiry, independently inspects its full required extent through a verified Japanese audiovisual route and freezes native observations before reconciliation |
| Repository author | Persists accepted artifacts and synchronized state under repository controls; may be the principal, but its successful write does not substitute for analytical acceptance |

For a full novel volume, the principal, specialist and critical reviewer are the default minimum independent contexts. A very short, low-complexity standalone bonus story may use a principal plus one independent context combining substantive specialist and critical-review work when its transaction records why the reduced topology is adequate and what was inspected. V08.5 and SSS collections do not inherit this reduction merely because their constituents are short.

Only the principal must independently cover the entire unit by default. Specialist scope is proportionate to its responsibility, with access to surrounding context and authority to expand inspection when diagnostic material requires it. The anime's planned whole-episode continuous-structure inquiry is a separate responsibility; preparation records why its extent requires full-episode AV rather than selected intervals. Other tasks select `VIDEO_NOT_REQUIRED`, `VIDEO_TARGETED_ESCALATION` or `VIDEO_FULL_EPISODE_ESCALATION` by their actual temporal-evidence need under the method and bundle specification. No participant may treat the principal's index as the complete universe of relevant passages.

Separate role labels inside one context do not establish independence. Record actual participant/context identity, assigned responsibility, exposed material, evidence delivery and observed capabilities. Resolve reasoning class, actual model/effort, context boundary and inspection route separately. Do not invent a provider, model setting or verified tool capability.

## 3. Source and knowledge packets

Before each assignment, provide a bounded packet containing:

- the authorized run and unit, source stream, exact work/witness/component IDs, source routes and checksum or retained-source reference;
- admitted disclosure horizon, event-time conventions, previous accepted checkpoint and relevant neutral state;
- responsibility, required coverage and inspection lane, expected result fields and return boundary;
- actual prior exposure, excluded sources and known capability limitations;
- evidence and claim ID conventions, where observations will be frozen, and the integration owner.

Keep inherited claims separate from neutral source-navigation information. An observer who must first form independent observations receives the neutral packet before the principal's interpretation; a later critical reviewer can receive the draft after its assigned source checks. A shared board may carry source routes, neutral questions and coverage state during observation, but not conclusions that defeat the agreed independence.

For future anime-native observers, the packet excludes novel findings, comparative conclusions, the Official Anime Guide and loaded requests to confirm novel-based motives. The coordinator's novel knowledge does not make that coordinator blind. Record any prior or accidental exposure; affected work can retain bounded analytical value but loses the affected independent or prospective credit. No agent's latent knowledge is guaranteed absent merely by starting a new context.

## 4. Atomic unit procedure

1. **Bind the entry state.** Read the current map and last accepted checkpoint. Confirm owner authorization, execution mode, finite run manifest, exact next unit, witnesses, required capabilities and independent participants. Resolve source/version confusion before inspection. Opening a new unit is governed by the active run, not by a filename's existence.
2. **Freeze entering expectations.** Retain active `MK-CL-000001`-style claims and any `MK-PRED-0001`-style prospective predictions with alternatives, observable tests, confidence and exposure boundary. Internal novel checkpoints preserve genuine pre-disclosure judgments. Do not backdate a prediction.
3. **Inspect and record.** The principal traverses the complete admitted unit; specialists perform their declared source-aware work. Use stable `MK-EV-000001`-style locators, distinguish observation from inference and preserve ordinary-life as well as dramatic evidence. Record actual coverage, extraction defects, accidental disclosure and uninspected channels.
4. **Freeze independent contributions.** Preserve each participant's substantive findings, diagnostic locators, strongest counterreading and limitations before reconciliation. Retain enough content to reconstruct the contribution; an agreement count or role roster is insufficient.
5. **Critically review and reconcile.** The reviewer tests the draft's load-bearing propositions, attribution and coverage against the source, including off-list material. The principal records each consequential finding as adopted, revised, rejected with reasons, or unresolved. Source evidence and explanatory strength decide; seniority and majority vote do not.
6. **Produce the unit-end reading.** Finalize the current-unit story synopsis after prospective captures, then the causal, literary, character, relationship and language account. Include counterevidence, unresolved questions and the implications of inspection limits. Keep names, pronouns, thought/speech attribution and referents clear throughout.
7. **Synchronize and accept.** Update all applicable cumulative homes, source/component coverage, claim dispositions, qualification triggers and accepted high-water state. When a ledger first contains accepted literary evidence, update its source boundary and evidence-eligibility metadata truthfully from the bootstrap `NONE` / `do_not_use_as_literary_evidence: true` state; governance-only method and protocol files retain their evidence exclusion. Record semantic acceptance and persistence separately. Required missing coverage or independent participation prevents the affected unit from being counted complete.
8. **Persist and continue or stop.** Save a coherent accepted transaction under repository controls, verify the durable state and resume only from that state. Continue within the authorized bounded run without unnecessary renewed permission. Stop at its declared boundary, a material blocker or another actual policy gate; an ordinary unresolved interpretation is not by itself a reason to abandon an authorized run.

The cumulative homes are `ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md`, `MAKEINE_CHARACTER_STATE_LEDGER.md`, `MAKEINE_RELATIONSHIP_LEDGER.md`, `MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md` and `MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md`, all under `ledgers/`. Each applicable home receives a material delta or an explicit no-change disposition. Maintain `NOVEL`, `ANIME`, `DRAMA_CD`, `PARATEXT` and `COMPARATIVE` attribution even when records share a file.

## 5. Durable transaction and acceptance record

Store the real unit transaction with its reading and, where checkpointing is due, `checkpoints/MAKEINE_<STREAM>_<BOUNDARY>_CHECKPOINT.md`. Keep one recoverable account of acceptance rather than inconsistent duplicate status tables. No empty unit checkpoint is created at bootstrap.

The durable record contains:

| Record | Required content |
| --- | --- |
| Identity and authorization | Run/unit IDs, owner-authorized boundary, actual execution mode, stream, entry and exit horizons |
| Source seal | Work, package and witness identities; admitted components; source version/checksum; retained source and derivative provenance; exclusions and duplicates |
| Participation | Actual independent contexts, responsibilities, reasoning/capability resolutions, exposure limits, reduced-topology rationale if applicable |
| Coverage | Inspected units/intervals/components by channel; successful and failed routes; mandatory versus optional open work |
| Contributions and review | Material specialist findings and locators; reviewer challenges and off-list checks; principal dispositions and remaining disputes |
| Analytical delta | Evidence/claim/prediction IDs added or changed, affected ledgers and downstream artifacts, character qualification/reassessment triggers |
| Acceptance and persistence | Semantic decision with reasons; actual artifact paths and saved revision/reference; high-water mark; exact next action or blocker |
| Recovery | What was already accepted, what remains partial, and which future context may receive which frozen material |

Semantic acceptance asks whether the authorized unit and required channels were adequately inspected, independent contribution and critical review actually occurred, consequential claims remain within evidence, and cumulative state is coherent. Persistence acceptance asks whether the actual accepted files and state were saved and can be recovered. A write failure is not evidence that analytical work never occurred, but the next unit must not rely on an imaginary durable checkpoint.

Readings live at `readings/novel/MAKEINE_<UNIT>_DEEP_READING.md` or the architecture's corresponding anime or Drama CD path. Sample the introduction, middle and conclusion for clear named subjects and source attribution. Preserve source-required anonymity; avoid replacing established identities with generic archetypes or confusing narrator, thinker, speaker and recipient.

## 6. Novel boundary and later anime preparation

The initial proposed prose set is the held Japanese V01–V09, V08.5, SSS and distinct narrative works in the held BOOKWALKER bonuses. `PREPARE_NOVEL_RUN` fixes its finite work-level manifest, witness versions, de-duplication and disclosure order. A completed V09 alone does not prove the supplements in that manifest were accepted.

Close that declared novel run only after its included units have accepted transactions, material discrepancies and coverage debt are reconciled, and the source/claim state is coherent. Preserve the initial handoff at `checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` with exact included/deferred works, evidence basis, accepted high-water mark and unresolved limitations.

The frozen checkpoint makes `PREPARE_ANIME_RUN` eligible. It does not require every possible novel monograph, relationship study or specialist essay to be complete. Those assignments may continue against the frozen novel boundary without supplying findings to anime-native observers.

Anime preparation verifies a separately authorized finite episode run, its edition and Japanese audio/text layers, synchronized bundle/text locators, independent context plan and each required AV capability. Record the concrete whole-episode continuous-structure question and full-route rationale for the planned specialist inquiry; select the appropriate escalation extent for other tasks. Initialize `ledgers/MAKEINE_ANIME_PERFORMANCE_LEDGER.md` before its first reading. All those statuses remain `UNVERIFIED` or `NONE` now; a planned route is not a successful probe.

## 7. Audiovisual reconciliation and whole-run comparison barrier

For each future anime unit, retain native observation records before interpretive exchange. Use verified source clocks, beginning/middle/end calibration where appropriate, effective sampling information, actual inspected intervals and evidence classes. A timestamp without a verified witness is not a complete locator. Exact Japanese wording, measured timing and perceived performance have different evidentiary routes.

When a material AV finding conflicts with the principal's text/frame account:

1. State the precise disagreement with claim/evidence IDs, interval, source versions and consequence.
2. Check locator, clock, edition, transcription and channel mismatches before treating it as an interpretive dispute.
3. Request one bounded source return addressing a neutral question; preserve its observation before adjudication.
4. If the load-bearing conflict persists, obtain one independent verification through an adequate channel.
5. Record `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN` with reasons and downstream effects. Do not continue repeated inspection merely until a preferred answer appears.

A remaining interpretive ambiguity may stay `OPEN` after adequate evidence review. Missing required continuous AV inspection or another mandatory capability is a completion blocker for that responsibility. Narrowing a claim is legitimate only when it truthfully removes the unsupported claim and respects the authorized source/coverage contract; it cannot silently waive the full Japanese AV coverage required by the declared whole-episode inquiry. A capability failure does not by itself justify selecting a lesser escalation state.

Per-episode observation freezes and native reconciliation do not open the comparative phase. Keep novel findings, guide commentary and adaptation-comparison feedback outside every subsequent anime observer packet until the **whole declared anime-native run** is accepted and frozen. Only then initialize/use the planned `ledgers/MAKEINE_ADAPTATION_CROSSWALK.md` for comparative conclusions. Preserve the novel checkpoint and anime-native freeze as independently retrievable baselines.

## 8. Handoff, recovery and completion limits

The integration owner controls shared canonical files. Contributors return complete bounded artifacts or substantive evidence packets with scope, source seal, limitations and exact paths; they do not overwrite another worker's ledger rows. Shared-file integration preserves independent provenance and reconciles IDs.

At a context handoff, carry the current map, authorized boundary and mode, actual source/capability state, accepted checkpoint, unresolved blockers, frozen predictions and precise next action. Do not resume from an unsaved narrative summary when a contradictory durable state exists. Reconcile partial work before repeating source inspection, advancing the frontier or reporting completion.

Retain earlier accepted readings, predictions and boundary checkpoints under their freeze contracts. Amend through attributable errata, claim transitions or explicit supersession rather than silent replacement. Current-eligible metadata is a governance status, not proof of source fidelity.

A unit can be accepted with clearly bounded interpretive uncertainty; it cannot be accepted through invented evidence, absent required inspection or simulated independence. A finite source run, the character-monograph layer, integrated synthesis and reconstruction validation each have their own completion test. Completing one does not silently complete the others, and bootstrap completion completes none of them.
