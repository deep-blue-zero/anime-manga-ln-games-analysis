---
title: Maebashi Witches V2 Synthesis Architecture
series: MAEBASHI
artifact_type: synthesis_architecture
scope: Independent TV audiovisual rereading, V1 reconciliation, and evidence-bounded literary synthesis
generation: V2
version: "2.0"
status: canonical
architecture_lifecycle: INITIAL
governing_method: MAEBASHI_ANALYTICAL_METHOD_V2.md
source_boundary: "Planned Japanese TV E01–E12; no V2 primary-source admission or analytical findings at initialization"
recommended_reasoning_class: DEEP_SYNTHESIS
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Maebashi Witches — V2 synthesis architecture

## 1. Purpose and authority

V2 is designed to produce a complete audiovisual reading of the twelve TV episodes, test the earlier interpretations against that evidence, and preserve a retrievable account of characters, relationships, music, visual form, magical rules, and ethical questions. Its final corpus should explain how particular scenes support its conclusions, how interpretations change, and which questions remain unsettled.

This architecture pairs with the [analytical method](MAEBASHI_ANALYTICAL_METHOD_V2.md), [AV companion](MAEBASHI_CONTINUOUS_AV_COMPANION_METHOD_V2.md), and [reconciliation profile](MAEBASHI_AV_RECONCILIATION_PROFILE_V2.md). The single project entrypoint is [MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md](../../MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md). The repository's initiation, archive-authority, medium/inspection-lane, topology, reasoning, continuation, and handoff policies govern their respective responsibilities.

The foundation is canonical as procedure. It does not supersede V1 findings or certify new media inspection. Existing V1 files remain in their established locations and are not edited or relocated. V2 independent results begin as `draft_noncurrent`; accepted V2 conclusions become current only through evidence-supported reconciliation and explicit authority integration. A newer filename, provider, or generation is not an evidentiary advantage.

## 2. Source model and temporal state

| Source object | Intended use and boundary | Conflict rule |
|---|---|---|
| Japanese TV E01–E12 | Primary continuous AV, in a verified edition recorded in the source manifest | Preserve edition identity and actual inspected duration; do not merge different cuts silently |
| Japanese captions, subtitles, on-screen writing, or supplied transcript | Wording, lyrics, register, and locator support | Verify witness type and alignment; primary script or text is not automatically identical to performed speech |
| Episode bundle or partial derivative | Navigation, static detail, text and cross-modal retrieval | Classify by the global bundle specification; a partial derivative is not full AV coverage |
| Opening, ending, credits, and post-credit narrative within the episode | Whole-unit formal and narrative inspection | Repetition can be indexed, but each episode's actual variant must be checked |
| Next-episode preview | Separately bounded paratext | Do not import its future content into the current prospective narrative state |
| V1 readings and subsequent corrections | Withheld comparison corpus, released after the independent run freeze | Audit the latest explicit V1 correction and its dependencies, retaining earlier formulations as history |
| External profiles, reviews, creator commentary, adaptations, songs outside the episode, and other series | Outside this run unless separately admitted | No silent supplementation or factual reconciliation through unadmitted sources |

The [source manifest](../01%20Source%20Lock%20and%20Inventory/MAEBASHI_V2_SOURCE_MANIFEST.md) owns public source identities and clock bindings. Private transport/access details and raw media stay outside Git. The [source anomaly ledger](../01%20Source%20Lock%20and%20Inventory/MAEBASHI_SOURCE_ANOMALY_LEDGER.md) records unresolved edition, integrity, channel, and alignment problems.

For every observation distinguish the episode's depicted time, the moment of disclosure, character knowledge, analyst knowledge at E01…E12, and the final retrospective boundary. A future image, dream, hypothetical, reported memory, or character prediction is not a witnessed future event. Later explanation may revise a mature interpretation without rewriting an earlier prospective state. The architecture presumes one TV continuity for planning; evidence of a relevant alternative requires a recorded distinction, not harmonization.

## 3. Layout and artifact responsibilities

All paths below are relative to `V2 Analysis/` unless stated otherwise. Directories with no actual artifact are planned locations, not initialized deliverables.

| Home | Responsibility | Creation rule |
|---|---|---|
| `00 Frameworks/` | Four governing method/architecture documents | Initialized with this foundation |
| `01 Source Lock and Inventory/` | Source manifest and anomaly ledger | Initialized; no verified media records yet |
| `02 Sequential Episode Readings/Independent AV/` | Frozen independent unit readings | Create one only after actual source work |
| `02 Sequential Episode Readings/` | Accepted reconciled episode successors where produced | Explicit source/run authority, semantic acceptance, and current authority required |
| `03 Longitudinal Ledgers/` | Six current cumulative analytical homes | Initialized schemas; no accepted V2 records |
| `03 Longitudinal Ledgers/Independent AV/` | Isolated independent run-local state | Create with first real unit transaction; never expose V1 findings here |
| `04 Character and Specialist Analysis/` | Magic/customer/ethics cumulative home; later monographs and specialist arguments | Only the justified cumulative home exists at bootstrap |
| `06 Synthesis/` | Independent retrospective, eventual integrated full-series synthesis, and reader guide | Create when their respective gates pass |
| `07 Audits and Manifests/` | Execution, neutral packet, AV coverage/reconciliation, bootstrap; future unit/reconciliation/acceptance records | Prepared procedural artifacts now; actual receipts only when work occurs |

No second project root, parallel provider-specific corpus, or duplicate current portrait is created. One artifact owns each responsibility; links connect evidence rather than reproducing it everywhere.

## 4. Day-one responsibility matrix

Each named ledger is under `03 Longitudinal Ledgers/`. The AV index is under `07 Audits and Manifests/`; the magic/customer/ethics home is under `04 Character and Specialist Analysis/`.

| Analytical dimension | Sequential capture | Cumulative home | Synthesis destination |
|---|---|---|---|
| Character knowledge, goals, constraints, history, capacities, development | State changes and counterexamples; distinguish revelation from change | `MAEBASHI_CHARACTER_STATE_LEDGER.md` | Qualified individual monographs and ensemble synthesis |
| Ordinary conduct, decisions, tastes, humor, habits, coping | Concrete choices, available alternatives, interlocutor/context, failures, repairs | `MAEBASHI_CHARACTER_BEHAVIOR_AND_DECISION_LEDGER.md` | Person-level portraits and conditional behavioral profiles |
| Japanese wording, address, register, voice | Attributed text plus separately heard delivery and limits | `MAEBASHI_JAPANESE_VOICE_AND_REGISTER_LEDGER.md` | Character speech accounts and performance synthesis |
| Directed relationships | A toward B and B toward A; trust, disclosure, care, refusal, dependence, change | `MAEBASHI_DIRECTED_RELATIONSHIP_MATRIX.md` | Dyadic or ensemble argument when independently warranted |
| Songs, recurring cues, musical structure and performance | Internal segments, sonic change, staging, lyric/performer/listener identities, alternatives to causal claims | `MAEBASHI_MUSICAL_DRAMATURGY_LEDGER.md` | Musical and audiovisual specialist synthesis |
| Evidence, claims, predictions, revisions, dependencies | Stable IDs, actual locator/channel, inference, counterevidence, later disposition | `MAEBASHI_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md` | Every mature claim and its revision chain |
| Magic rules, customer encounters, institutional incentives, ethical appraisal | Stated versus demonstrated rules; request, interpretation, intervention, outcome, costs and uncertainty | `MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS.md` | Integrated system/ethics specialist argument |
| Visual form, editing, bodily motion, place, objects, photography | Diagnostic sequences and recurring patterns; ordinary settings as well as performances | `MAEBASHI_AV_COVERAGE_AND_RECONCILIATION_INDEX.md`, linking source-facing observations | Audiovisual form specialist; character and final synthesis where material |
| Score, ambience, silence, effects, sound bridges, sound perspective | Actual audible structure and image/speech interaction | AV index; use the music ledger for recurring musical cues | Audiovisual form specialist |
| Coverage, worker exposure, required evidence gaps and acceptance | Per-person actual inspection and contribution; pending obligations | AV index and unit transaction | Completion, role-gap, reconciliation and release audits |

This matrix initializes responsibilities, not conclusions. Local details without a cumulative implication remain in their episode reading, explicitly classified local-only. Do not manufacture a state change, preference, motif, musical effect, or moral judgment just to populate a table.

## 5. Independent-state separation and source-unit transaction

Two barriers protect independence: contributors first freeze their own observations before seeing colleagues' interpretations; the entire independent run then freezes before anyone in its analytical team receives V1. The coordinator may know V1 but supplies only neutral procedures, source routes, current-unit bounds, and the independent run's own accepted prior state. It cannot seed findings through selected issue lists, shared status boards, filenames, checkpoint prompts, or remedial instructions.

Future independent files use these exact patterns:

- `02 Sequential Episode Readings/Independent AV/MAEBASHI_V2_E01_INDEPENDENT_AV_READING.md` through E12: one complete source-facing reading per episode.
- `07 Audits and Manifests/Independent AV/MAEBASHI_V2_E01_UNIT_TRANSACTION.md` through E12: participants, exposure, coverage, observations, disputes, integration dispositions, and frozen deltas.
- `03 Longitudinal Ledgers/Independent AV/MAEBASHI_V2_INDEPENDENT_STATE.md`: one run-local cumulative state with distinct sections matching the six ledgers and magic/customer/ethics home; each unit's accepted delta and state digest are frozen in its transaction.
- `06 Synthesis/Independent AV/MAEBASHI_V2_INDEPENDENT_RETROSPECTIVE.md`: whole-run argument built only from the independently accumulated evidence, after its completion and role-gap audit.

All carry the complete `draft_noncurrent` quartet, empty supersession arrays, exact scope, and truthful inspection metadata. Their procedural acceptance within the run is separate from current corpus authority. A mutable run-local state may advance only after the current unit closes; frozen prior deltas remain recoverable. These candidate homes implement day-one schema responsibilities without contaminating or prematurely populating the current ledgers.

An episode transaction completes only when the principal has inspected the whole required episode, independent specialists and critic have delivered source-aware work, the integrator has resolved or explicitly carried disputes, and all material observations have a cumulative or local-only destination. Its output includes the method's current-unit story synopsis near the front, written after applicable prospective captures freeze. Keep source-facing observations, linguistic verification, interpretive argument, alternatives, and an exit state. Preserve substantive contributions rather than a bare approval checkbox.

Freeze E01 before E02, and so on. Do not parallelize later episodes within a purported prospective chronological run. The only mandatory whole-unit viewer is the principal; specialist and critic coverage is proportionate to assigned responsibilities, with the critic sampling beyond principal-selected issues. Source capability and inspection must be demonstrated independently for every worker. No ordinary TV episode is preapproved for a reduced configuration; even a justified reduction cannot substitute one context for genuine independent source-aware work.

## 6. Reconciliation and current authority

After all twelve independent transactions and the independent retrospective freeze, the coordinator may release the pinned V1 baseline. Compare faithful claims at matching temporal horizons, source witnesses, and granularity. The [reconciliation profile](MAEBASHI_AV_RECONCILIATION_PROFILE_V2.md) owns sampling and adjudication rules. The central claim ledger owns `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT`, and `OPEN`; new independent findings are labeled new before mapping rather than forced into a false V1 counterpart.

Use `07 Audits and Manifests/Reconciliation/MAEBASHI_V2_E01_V1_RECONCILIATION.md` through E12 for actual audit records (`artifact_type: episode_reconciliation`). The record identifies the baseline text and later corrections, independent claim IDs, source rechecks, material disagreement, disposition, affected downstream homes, and acceptance decision. A record can be complete for a bounded audit while retaining an unresolved claim; it must not certify unsupported V1 claims merely because no contradiction was found.

If the authorized program produces substantive current successor readings, their path is `02 Sequential Episode Readings/MAEBASHI_V2_E01_RECONCILED_DEEP_READING.md` through E12, with `artifact_type: deep_reading`. This is real successor analysis subject to the ordinary admission/authority rules, not a renamed audit used to evade them. Retain the frozen independent originals and V1. A compact reconciliation record alone does not replace a full episode reading's analytical responsibility.

Only the designated integrator updates the six current ledgers and accepted specialist state after semantic acceptance. Every imported record retains its independent evidence and reconciliation links. When V1 contains a demonstrated error, an attributable current erratum or claim revision qualifies it; changes to a frozen reading's historical bytes are not required. Whole-artifact supersession, if later justified, follows reciprocal archive metadata and preservation rules in a separately reviewed change. No blanket V1 demotion occurs at bootstrap or solely upon independent completion.

## 7. Evidence routing, contradictions, and revision propagation

Retrieve a mature claim through its stable claim ID, current revision, episode/transaction or specialist argument, source locator, manifest identity, and actual witness. The central ledger defines identifier grammar and minimum evidence fields. Domain ledgers refer to those IDs. The AV index owns coverage, exposure and formal-evidence retrieval; it does not become a second claim adjudicator. Text quotations remain brief, verified, and attributed; source-media assets and full transcripts are not Git deliverables.

Separate observation, character report, measurement, inference, hypothesis, value judgment, and unknown. Record evidentiary confidence separately from an event's assessed likelihood. A narrator, a character, lyrics, or a camera association cannot silently supply omniscient psychological access. Dialogue speaker, singing performer, lyric persona, depicted focal character, addressee, and perceiving listener may differ.

Before treating a discrepancy as a story inconsistency, test edition changes, derivative loss, mistranscription, uncertain attribution, temporal/reveal boundaries, perspective, deception, modality, and alternative interpretations. Source anomalies route to the anomaly ledger; analytical disagreements to claim revisions; ethics claims retain their stated normative premise. If the source cannot distinguish supported alternatives, retain `OPEN` rather than selecting the most confident agent.

Every material revision lists affected episode conclusions, ledger records, monographs, relationship studies, specialists, and final synthesis. Review those dependencies before reporting the correction propagated. A later discovery updates mature state or an erratum; it does not retroactively alter what an earlier reader or character knew.

## 8. Character and relationship synthesis

Person-level synthesis is in scope for the eventual V2 corpus. Ordinary behavior, attention, decisions, speech, preferences, directed relationships, capabilities and limits, and counterexamples must be captured during reading, alongside thematic or plot functions.

At the first specialist-readiness gate, assess every character for whom the cumulative corpus contains differentiated evidence, including supporting characters and adults. No fixed cast list or appearance quota decides eligibility. Record real decisions in `04 Character and Specialist Analysis/MAEBASHI_CHARACTER_MONOGRAPH_QUALIFICATION.md` when that assessment occurs; do not create placeholder qualification rows now. Each record states identity/continuity, evidence boundary, outcome, rationale and largest gaps, next review trigger, and actual monograph path when one exists.

Apply the initiation policy's outcomes: `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE`, `REASSESS_AFTER_REVISION`. A qualified person creates a production obligation. The character layer cannot be called complete while a qualified monograph remains unwritten. Unassessed characters are neither qualified nor rejected.

Monographs use `04 Character and Specialist Analysis/MAEBASHI_<CHARACTER_ID>_TV_E01-E12_CHARACTER_MONOGRAPH.md`, `artifact_type: character_monograph`, and one canonical portrait per subject and boundary. They are independently usable accounts of identity/history, psychology, cognition, ordinary and exceptional behavior, Japanese speech and performed communication, relationships, preferences, evidenced intimacy, capacities/limits, development, conditional behavioral profile, uncertainty, and source traceability. Unknown dimensions remain unknown; neither romance nor a full biography is presumed. Links verify the portrait instead of carrying information omitted from it.

Acceptance records **self-containment** and **source fidelity** separately. Review representative person-level questions with the monograph alone, then check load-bearing claims against source and current revisions. Central or suspect portraits benefit from an independent document-only retrieval probe. This does not confer simulation readiness or a reconstruction grade.

A relationship or ensemble receives a standalone study when it has a distinct causal or developmental question, convergent evidence, and a responsibility not adequately carried by individual portraits. Repeated pair appearances alone do not justify another document. Formal reconstruction models and capability assessment are later, separately scoped work; preserve enabling evidence now without inventing models or grades.

### Companion reconstruction models

Each accepted portrait contains a practical comparison under **Decisions in context**. Its corresponding `05 Reconstruction Models/MAEBASHI_<CHARACTER_ID>_RECONSTRUCTION_MODEL.md` records conditional decisions, interlocutor and state changes, counterexamples, confidence and where to abstain. Model files use `artifact_type: character_reconstruction_model`. They are current, mutable in place, versioned and limited to this title and source boundary. Use the model with the underlying scene and portrait. A hypothetical response has no standing as evidence.

The [qualification record](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_CHARACTER_MONOGRAPH_QUALIFICATION.md) owns eligibility. The [character directory](../../MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md#character-directory) owns navigation. The [run record](../07%20Audits%20and%20Manifests/MAEBASHI_MACRP_R_2026-12-A/MAEBASHI_MACRP_RUN_RECORD_2026-12-A.md) distinguishes frozen inputs, blind tests, repaired versions and acceptance. Scores attach to the stated input. A later rule or scope change requires its own evidence and version record. Discovery and capability grading belong to their separate workflows.

## 9. Specialist responsibilities and synthesis order

Three specialist responsibilities are mandatory at eventual release, although they may share a document if the completion audit justifies that consolidation:

1. **Character and relational development**, including qualified monographs and the ensemble's changing interaction patterns.
2. **Audiovisual form and musical dramaturgy**, integrating songs, voice, visual staging/editing, place/material representation, score, silence, ambience, and effects with dialogue and narrative. A song-only study cannot discharge this responsibility.
3. **Magic, customer encounters, and institutional ethics**, testing the distinction between asserted rules and demonstrated mechanisms, interpreted wishes and observed outcomes, incentives and responsibility, with competing readings and limits.

Independent studies of local space/photography, genre, labor, or another recurring dimension are anticipated only if source evidence earns them. Do not preassign a thesis or create empty specialist files. The existing cumulative magic/customer/ethics home becomes the specialist argument when ready, preserving evidence IDs; it is not already a completed synthesis.

Production order is:

1. Verified sources, capability, independence, and bounded run activation.
2. Chronological independent unit transactions and run-local state; E01 pilot closeout, midpoint review after E06, and E12 completion review.
3. Independent completion/role-gap audit, evidence stabilization, and independent specialist convergence sufficient for a whole-run retrospective; freeze all independent outputs before V1 release.
4. V1 baseline release, episode/claim reconciliation, diagnostic source revisits, dependency correction, and accepted current state.
5. Reconciled completion/role-gap audit and character qualification; substantive monographs and specialist syntheses.
6. Cross-specialist convergence: resolve conflicting source interpretations and duplication, verify load-bearing Japanese wording, and retain bounded unresolved questions.
7. `06 Synthesis/MAEBASHI_V2_FULL_SERIES_SYNTHESIS.md`, a continuous integrated argument, followed by source/authority/coverage and release audits and an optional reader guide.

The independent retrospective and reconciled full-series synthesis have different evidence/exposure boundaries; neither can stand in for the other. A final synthesis explains the work's interacting mechanisms and development rather than concatenating specialist summaries.

## 10. Completion, ownership, and handoff

| Gate | Evidence required |
|---|---|
| Unit complete within independent run | Whole-unit principal coverage; source-aware independent contributions and critic; disputes routed; run-local deltas and prospective state frozen |
| Independent sequence complete | All twelve unit contracts met; no concealed coverage gaps; completion/role-gap audit passed |
| Independent comparison baseline frozen | Own evidence stabilized; independent retrospective and material specialist contributions frozen; exposure log intact |
| Longitudinal reconciliation complete for declared scope | Required V1 claims audited; current ledger updates accepted; propagation checked; remaining `OPEN` questions and their consequences explicit |
| Specialist readiness | Evidence/role-gap audit; character qualification decisions; source/channel obligations assigned and load-bearing ones resolved |
| Full-series synthesis readiness | Required specialists converged; qualified portraits produced; no unresolved mandatory evidence disguised as optional. An explicitly partial, nonfinal synthesis may identify outstanding obligations, but cannot certify the character layer or final release complete |
| Release ready | Source and quote checks, named-subject review, authority/revision checks, preserved history, and repository publication checks pass; enumerate every qualified portrait obligation and do not declare the character layer complete with any still pending |

The repository-aware coordinator owns assignment, neutral packets, source routing, and exposure control. The principal owns whole-unit reading and analytical integration. Specialists own their evidence responsibilities; the critic owns independent challenge. A later reconciliation integrator owns current claim/ledger changes. A fresh synthesis session receives the complete accepted evidence state, not just a compressed summary. The execution plan gives the concrete responsibilities and adjustable worker configuration; the intended Gemini assignment is an operational choice subject to actual capability verification.

One writer owns a mutable artifact at a time. Use the handoff contract for cross-session responsibility transfers: exact base, source/knowledge boundary, delivered files and hashes, inspected versus inaccessible inputs, actual settings, unresolved mandatory work, preserving obligations, and receiver drift/acceptance. Routine in-unit contributions belong in the unit transaction rather than redundant handoff documents.

Stable reasoning classes are `BOUNDED_STANDARD` for inventories/established routing, `SUBSTANTIVE_ANALYSIS` for unit reading and source-aware review, and `DEEP_SYNTHESIS` for checkpoints, material reconciliation, monographs, and specialists. Full-series integration and propagation-sensitive disputes can justify `PREMIUM_QUALITY_FIRST` with a stated reliability rationale. Resolve provider and effort against actual tasks; no class supplies a missing perception channel.

## 11. Mutation, review, and architectural evolution

The current map, inventories, accepted ledgers, and qualification decisions remain mutable through attributable changes. Freeze independent observations before sharing, unit exit states before the next unit, and the entire independent baseline before comparison. Frozen readings, contributions, retrospective arguments, and prior release states remain discoverable; correct them through an erratum or successor rather than silently rewriting their knowledge boundary.

Review this architecture after the E01 pilot, after E06, at E12 completion, before reconciliation, before specialist synthesis, and before release. These are quality checkpoints, not new per-unit permission gates. For each matrix responsibility record `SATISFIED`, `PARTIALLY_SATISFIED`, `MISSING`, `MISROUTED`, `TOO_THIN`, or `NOT_APPLICABLE`, the supporting artifact, and any repair.

Add a new home when an analytically material responsibility cannot be represented adequately here: recurring evidence, consequences for later interpretation, or a concentrated issue needing independent retrieval can justify it. These are proportionality considerations, not a requirement that every criterion apply. Consolidate anticipated specialists when evidence does not justify a separate question. Record material changes in the method/architecture revision history and current map. Backfill only a material evidence gap; a new template does not justify rereading everything or rewriting V1.

The current map alone records the live lock and next operation. An OPEN architecture lock is a precondition, never run authorization. A completed authorized run records no next candidate; do not create a terminal closure seal unless separately required. Publication, exact-head repository audit, semantic acceptance, and integration into `main` remain distinct.

## Governing references

- [Project initiation and architecture](../../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), including self-contained monographs and source/run state.
- [Medium and inspection lanes](../../../../governance/source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md) and [episode bundle specification](../../../../governance/source-policies/MANGA_ANIME_EPISODE_BUNDLE_SPECIFICATION.md).
- [Execution topology](../../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [reasoning/model routing](../../../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md).
- [Sequential continuation](../../../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md) and [handoff/integration](../../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md).
- [Archive authority](../../../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md) and [change integration checklist](../../../../governance/policies/CHANGE_INTEGRATION_CHECKLIST.md).

## Revision history

- **2.0 — 2026-12-04:** Establish the V2 foundation, six analytical ledgers, consolidated magic/customer/ethics home, AV evidence/coverage routing, independent whole-run freeze and V1 reconciliation, and synthesis/monograph responsibilities. No source reading or analytical promotion accompanies this initialization.
- **2026-12-13** Added stable locations for the companion models and linked portrait, version and review responsibilities in §8. The separate registration and evaluation processes are unchanged.
