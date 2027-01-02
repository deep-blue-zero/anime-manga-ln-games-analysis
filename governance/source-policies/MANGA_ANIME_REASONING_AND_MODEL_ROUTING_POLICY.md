---
title: Manga / Anime Reasoning and Model Routing Policy
artifact_id: MANGA_ANIME_REASONING_MODEL_ROUTING_POLICY
artifact_type: reasoning_model_routing_policy
version: "2.6"
status: canonical
scope: corpus-wide cognitive workload classification and model resolution
created: 2026-08-27
last_updated: 2027-01-01
maintainer: ChatGPT + user
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
provider_snapshots:
  OpenAI:
    model_families: [GPT-5.6, GPT-6]
    product_mapping_verified: 2026-09-13
    pricing_verified: 2026-09-13
    av_example_models: [GPT-6.3 Astra]
    av_product_mapping_verified: 2026-12-13
  Google:
    product_surface: Antigravity
    example_models: [Gemini 4 Neon, Gemini 4 Carbon]
    product_mapping_verified: 2026-11-26
    pricing_verified: null
  Meta:
    product_surface: Muse Code
    example_models: [Muse Wonder Full]
    product_mapping_verified: 2026-12-13
    pricing_verified: null
provider_verification_scope: public documentation; not the owner's live account settings
project_mapping_status: PROPOSED_DEFAULTS_PENDING_PROJECT_CALIBRATION
drafted_against_commit: 05c6712afc42bbb14000485d89eb72e68a57c197
canonical_home: governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md
supersedes: null
superseded_by: null
---

# Manga / Anime Reasoning and Model Routing Policy

> **Classify the intellectual workload first. Resolve its model and reasoning effort separately from execution environment, source access, handoff structure, and publication authority.**

This is an in-place revision of the existing policy, not a second canonical policy. Repository integration controls determine when the revision becomes current authority on main.

The five established reasoning-class identifiers remain stable. Model names, reasoning controls, availability, account allowances, and prices are replaceable provider snapshots. A higher class, newer model, premium product label, or cloud/local execution site does not confer literary or repository authority.

## 1. Scope, boundaries, and precedence

This policy covers sequential readings, checkpoints, longitudinal and claim-revision ledgers, evidence indexes, monographs, relationship and specialist studies, continuous syntheses, reconstruction models, prediction adjudication, audits, and analytical administration.

It owns cognitive workload classification and model/effort resolution. Related documents own different responsibilities:

| Responsibility | Governing document |
|---|---|
| Environment capabilities, stage ownership, multi-environment arrangements, and multi-agent participation in source readings | [Execution topology policy](MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) |
| Preferred lifecycle for long-series work | [Long-series hybrid execution protocol](MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) |
| Cross-session transfer and acceptance requirements | [Analytical handoff contract](MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) |
| Infrastructure required before sequential analysis | [Project initiation policy](MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md) |
| Authorized run extent, checkpoints, recovery, and stops | [Sequential continuation policy](MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md) |
| Evidence objects and continuous-video escalation | [Episode bundle specification](MANGA_ANIME_EPISODE_BUNDLE_SPECIFICATION.md) |
| Current versus historical analytical authority | [Archive authority policy](ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md) |
| Mutation, staging, validation, and publication | [Pre-commit checklist](../policies/CHANGE_INTEGRATION_CHECKLIST.md) |

For workload selection, follow the current explicit user instruction, then the current eligible series architecture/method, then this policy, then platform defaults. These preferences cannot override source restrictions, repository controls, or permissions. A new session does not reset the applicable rules.

## 2. Stable reasoning classes

| Stable class | Intellectual responsibility |
|---|---|
| `ROUTINE_FAST` | Deterministic, clerical, low-ambiguity administration. |
| `BOUNDED_STANDARD` | Narrow extraction, normalization, indexing, and readily auditable reasoning. |
| `SUBSTANTIVE_ANALYSIS` | Serious, evidence-grounded analysis with a defined scope and manageable interactions. |
| `DEEP_SYNTHESIS` | High-dimensional interpretation, cross-source integration, contradiction handling, and difficult retrospective reconstruction. |
| `PREMIUM_QUALITY_FIRST` | Exceptionally difficult or propagation-sensitive work warranting additional model work and/or verification for a plausible material reliability gain. |

These classes describe workloads, not a universal ladder of product controls. `PREMIUM_QUALITY_FIRST` does not require a product literally named Pro. Conversely, a `DEEP_SYNTHESIS` task may run in a Pro product under the owner's preferred execution arrangement without being relabeled.

## 3. Meaning of each class

### 3.1 ROUTINE_FAST

Use for known-value copying, checksum generation, unambiguous routing metadata, and mechanical formatting explicitly permitted by the change contract. Prefer deterministic tools when they solve the task. A short claim adjudication is not routine merely because its answer fits in a paragraph.

Escalate when interpretation, conflicting evidence, ambiguous identity, or authority adjudication is involved. A cheap cognitive task can still require strict publication checks.

### 3.2 BOUNDED_STANDARD

Use for source inventory reconciliation, locator construction after boundaries are stable, schema-driven extraction, and low-ambiguity crosswalks. Errors should be local and readily auditable. A ledger update that merely routes already-established findings can qualify; an update that changes the interpretation of earlier evidence cannot be classified as clerical simply because it edits a table.

### 3.3 SUBSTANTIVE_ANALYSIS

Use for mature-method sequential readings, interpretive ledger updates, bounded character or relationship work, narrow specialist sections, and explicit-criteria readiness assessments. This is normal serious analytical work, not a low-quality tier.

A unit with unusual formal density, linguistic ambiguity, or retrospective significance may need escalation even when neighboring units do not.

### 3.4 DEEP_SYNTHESIS

Use when many evidence routes interact, later material recontextualizes earlier readings, multiple interpretations remain plausible, or a character's states, masks, relationships, and self-reports require sustained reconciliation.

Typical difficulties include distinguishing explanation from justification, integrating linguistic and performance evidence, maintaining narrator/character/analyst knowledge boundaries, and evaluating adversarial counterreadings. Mature monographs and specialist syntheses normally begin here.

### 3.5 PREMIUM_QUALITY_FIRST

Use when additional model work or review has a plausible meaningful marginal reliability advantage. Strong indicators are propagation sensitivity, integration breadth, contradiction density, epistemic fragility, non-local validation, explicit adversarial requirements, and high downstream repair cost.

Candidates include load-bearing architecture design, corpus-wide claim reconciliation, especially difficult central-character monographs, ending/causality syntheses, adversarial contradiction matrices, continuous full-series synthesis after specialist convergence, and cross-model consistency audits.

Record the expected improvement and how it will be assessed. Popularity, prestige, word count, or available credits alone are insufficient justification.

## 4. Decision factors

Consider error propagation, evidence breadth, interpretive ambiguity, temporal/state complexity, source-perspective burden, reversibility, and evaluation clarity. Large input size is not automatically deep synthesis: a large deterministic index can remain bounded, while a short judgment can be highly consequential.

Apparent contradiction may arise from chronology, unreliable narration, ignorance, propaganda, translation, paratext, adaptation divergence, continuity branches, performance versus transcript evidence, or genuine inconsistency. Preserve those possibilities before escalating a dispute into a definitive conclusion.

No amount of reasoning substitutes for a missing source, an inaccessible file, or a perception channel that was never inspected.

### 4.1 Allocate five dimensions separately

Allocate compute to the actual responsibility, uncertainty and consequences of error. Do not automatically inherit the strongest model and deepest effort for every worker. Preserve an established adequate configuration until a justified prospective change is supported under Sections 8 and 17.

| Dimension | Allocation question | Governing boundary |
|---|---|---|
| Model capability | Can this model perform the assigned language, perception and analytical work? | Verify the required capability; a tier label is insufficient |
| Reasoning effort | How much weighing of interacting evidence does the responsibility require? | Resolve the actual exposed control, independently of model choice |
| Evidence delivery | Which resolution, crop, clip, text layer and surrounding context preserve the necessary evidence? | The inspection-lane policy governs fidelity and claim permissions |
| Context scope | Which source state and analytical records must this participant retain or retrieve? | Preserve knowledge boundaries, material detail and recoverable evidence |
| Verification arrangement | Which independent specialist, reviewer and adjudication responsibilities are needed? | Existing method and topology acceptance requirements remain binding |

A change in one dimension does not establish adequacy in another. Lower effort does not repair oversized context, a larger model does not inspect omitted pages, and a high-resolution still does not supply motion or audio. Use the [compute-allocation guide](templates/MANGA_ANIME_COMPUTE_ALLOCATION_GUIDE.md) to apply these decisions through existing project records.

## 5. Current provider snapshot and proposed resolutions

**Snapshot scope.** Sections 5.1–5.2 retain the OpenAI snapshot last checked on 2026-09-13; its review prompt (Section 9) has passed, so recheck a product fact there before relying on it. Section 5.3 retains the Google Antigravity subset checked on 2026-11-26. Section 5.4 adds a narrowly scoped OpenAI AV and Meta Muse Code snapshot checked on 2026-12-13; it does not refresh earlier product or pricing facts or establish the owner's live settings. Each provider resolves reasoning classes to configurations documented for its own environment and records actual model and effort at operation level (Section 12). No equivalence across providers is assumed. Further provider facts join only with dated official sources.

### 5.1 Officially documented product facts, checked 2026-09-13

Eligible Chat accounts expose GPT-5.6 Sol reasoning choices and Pro-model options including GPT-5.6 Sol Pro and GPT-6 Pro. GPT-6 Pro is powered by Astra. Availability and the exposed controls depend on plan and workspace. [O1]

Work/Codex model selection and reasoning level are separate controls. Work and Codex share usage. GPT-6 Pro Chat has separately described product limits; this does not establish a separate billing-credit pool for every plan or agreement. Increasing effort does not provide absent files or permissions, and does not guarantee better results. [O2, O5]

Distinguish product usage limits from billing credits. For eligible credit-based workspace agreements, combined Chat and Work usage is measured against a shared workspace credit allocation. Verify the applicable plan or agreement before treating a move between Chat and Work/Codex as access to a financially independent pool. [O5]

These statements do not verify the owner's current account, chosen model, remaining allowance, or tool configuration. Do not infer those from a subscription name or from a model's self-description.

### 5.2 Project routing candidates, not published literary benchmarks

| Class | Chat candidate | Work/Codex candidate |
|---|---|---|
| `ROUTINE_FAST` | Instant, where an LLM is needed | Deterministic tools; an available economical model for bounded supervision |
| `BOUNDED_STANDARD` | Sol Medium | Calibrated economical model or Sol at a suitable lower/medium effort |
| `SUBSTANTIVE_ANALYSIS` | Sol High, unless the owner selects another adequate option | Established sequential-reading model/effort; Sol High is a historical baseline, not a mandate |
| `DEEP_SYNTHESIS` | Sol Extra High; preferably fresh Pro Chat for substantial long-series synthesis under the owner's workflow | Calibrated Sol or Astra configuration when source/tool needs favor this surface |
| `PREMIUM_QUALITY_FIRST` | Available Pro model, with rationale | Strongest justified configuration plus appropriate review; no assumed equivalence to Chat Pro |

The default long-series arrangement selects a fresh cloud Pro session for substantial monographs, specialist syntheses, and continuous synthesis, and preferentially for architecture. It does not establish that Astra always outperforms Sol at literary analysis. Keep successful sequential configurations unless evidence supports change. Test Astra lower/medium effort against established configurations before assuming the highest setting is required.

Exact exposed effort names must be verified on the chosen surface. No numeric conversion between Chat, Work, Codex, API, or third-party reasoning controls is asserted here.

<a id="google-antigravity-snapshot"></a>

### 5.3 Google Antigravity snapshot, checked 2026-11-26

**Documented controls.** Google lists Gemini 4 Neon and Gemini 4 Carbon. Neon exposes Low, Medium, High and Extra; its App Extra setting maps to Antigravity CLI `xhigh`, including `gemini-4-neon-xhigh`. This is a product-specific mapping, not a cross-provider effort equivalence. Availability must be checked in the actual account. [G1]

Custom subagent configuration documents `model: inherit` as the default, with `flash` and `pro` tiers. It does not document an arbitrary named-model override or a separate effort field; do not translate those tiers into Neon/Carbon settings by assumption. [G2]

`/swarm` is documented as a preview for the App and CLI. Workers default to the conversation's model; requested overrides must be picker-available. The App Members roster displays model IDs, and the CLI board roster displays models. Workers have clean conversations but public briefs, a shared board and, by default, a shared workspace; the coordinator delegates technical work. A waiting worker can change model while keeping its context. [G3]

The CLI `/effort` command and status line describe the active session's effort. These documents do not establish separate Swarm-worker effort control or its inheritance. A parent setting or successful model override therefore does not verify a worker's effort. [G4]

**Dated routing example, not a benchmark result or permanent default:**

| Responsibility | Requested model example | Requested effort |
|---|---|---|
| Principal audiovisual analyst | Gemini 4 Neon | Extra |
| Independent critical reviewer | Gemini 4 Carbon | High |
| Source-language and character/performance specialists | An available, adequate model resolved for each assignment; the principal's model may qualify | Resolve from the assignment and exposed controls |

These are candidates for an owner-authorized AV run, conditional on each participant's verified source capabilities. They do not establish that Neon is a better literary analyst or Carbon a better critic. Use the [AV reconciliation protocol's Swarm route](MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md#21-antigravity-swarm-execution-route) for ownership, independent observations and integration.

Resolve labels against the current picker and official documentation when a freshness trigger fires. Preserve analytical roles and stable reasoning classes when names change; record any replacement and its reason prospectively under Sections 8–10. If a requested configuration cannot be established, disclose the mismatch and use an adequate already-authorized route, including separate sessions when needed. Do not silently substitute a model or promote requested effort into observed provenance. Ordinary inherited subagents remain valid when they meet the same independence and capability requirements.

### 5.4 Provider-neutral audiovisual model resolution, checked 2026-12-13

**Official documentation.** OpenAI's December 11 release describes GPT-6.3 Astra audio/video understanding in eligible Work and Codex configurations; availability differs by account and surface. Its Responses API documents targeted video reinspection and direct audio input. Persistent reasoning is a separate execution mode, not an inspection capability or mandatory reasoning level. The Work/Codex reasoning picker documents model-dependent controls; Ultra can distribute work among agents, which does not establish independent review or per-worker perception. [O6–O8]

Meta documents audio and video inputs for Muse Wonder and distinguishes Muse Wonder Full as a higher-capability Muse Code subscription variant. Selecting API effort `max` does not select Full. The family-level input documentation does not establish the actual media representation, sampling, worker effort or synchronized audio/video capability of a particular Muse Code Full session. Resolve these in the chosen runtime. [M1–M2]

**Owner-authorized routing candidates, provisional pending role-specific calibration:**

| Model | Product surface | Requested effort example | Candidate responsibilities |
|---|---|---|---|
| Gemini 4 Neon | Antigravity | Extra | Principal AV inspection, performance, musical dramaturgy, specialist or independent review |
| Gemini 4 Carbon | Antigravity | High | Independent source-aware review, targeted verification; principal if adequate |
| GPT-6.3 Astra | Work / Codex | High–Ultra, where exposed | Principal AV inspection, targeted scene verification, independent review and corpus reconciliation |
| Muse Wonder Full | Muse Code | High–Ultra, subject to actual picker and worker controls | Principal AV inspection, specialist analysis, independent review and corpus reconciliation |

These are alternative configurations, not a ranked hierarchy or a new permanent default. Any adequate model may serve as principal, specialist, reviewer or integrator in an owner-authorized run. Same-provider independent sessions and cross-provider assignments are both valid when they meet the existing topology and reconciliation requirements. Neither provider diversity nor a premium label substitutes for independence or source-grounded review.

Before assigning a `CONTINUOUS_AV` responsibility, verify each participant's actual access to synchronized moving images and audio, source-clock calibration, effective visual sampling (or record `UNKNOWN` and limit claims accordingly), and task-appropriate Japanese-language comprehension. Opening a media file, inspecting extracted frames or receiving ASR text alone does not qualify. Apply the [inspection-lane policy](MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md), [AV reconciliation protocol](MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md), and topology capability checks. No model owns the lane exclusively. If the required evidence is unavailable, use an authorized adequate route or retain the debt; do not relax the lane requirements.

Record the actual model variant, surface, reasoning control, execution mode, evidence delivery and worker-specific capability separately under Section 12. Treat the effort examples as requests, not verified controls or cross-provider equivalents. Adopt configurations prospectively under Sections 8–10 and 17; preserve established adequate workflows and historical provenance. Check applicable source-disclosure permissions and data-use settings before transmitting source material, including Muse Code's Standard versus Contributor mode; this amendment grants no new permission to disclose media, train provider models, or spend money. [M1]

## 6. Provider guidance versus project judgment

Official documentation establishes product names, availability, control semantics, and applicable billing rules. It does not establish this project's ideal literary methodology or prove the optimality of the owner's topology.

Keep three evidence categories distinct: `OFFICIAL_DOCUMENTATION`, `OWNER_REPORTED_WORKFLOW`, and `PROJECT_CALIBRATION_RESULT`. A proposed default based on the first two is not a completed calibration result. Fresh-context synthesis and phase specialization are adopted operational preferences subject to review, not guaranteed cognitive advantages.

## 7. Cost and allowance rule

Optimize usage only among routes adequate for the required evidence and quality. Include transfer, verification, retry, and rework costs; a cheap first pass that forces a full reread may not be cheaper overall.

The checked Business/Enterprise/Edu credit rate card lists Sol Chat messages at approximately 10 credits and Sol Pro/GPT-6 Pro at approximately 50. This is a rate-card-specific relationship, not a universal five-times multiplier. Work/Codex token metering and Enterprise agreement-based rates require their own applicable schedules. [O3, O4]

Personal subscriptions, workspace seats, API keys, and independently hosted models must not be conflated. Record the applicable account/surface allowance only when known. Unknown values stay unknown. Separately metered services are not automatically included in a Chat subscription. No paid API invocation, new service, or purchase is authorized by this policy.

Routing across separately available product limits is permitted within legitimate access and stated allowances, but it does not imply separate billing credits or additional workspace budget. A second Work/Codex session does not create another shared allowance. Record the relevant product limit and billing-credit pool separately when known. Product facts belong in the dated snapshot; the durable principle is efficient routing without weakened evidence, provenance, or review.

### 7.1 Optimize through accepted output

Evaluate total resource use through an accepted result: source ingestion and reinspection, repeated context, coordination, inference, independent review, transfer, integration, retries and corrective rework. Raw token totals, first-pass speed and agent count are incomplete measures. A cheaper first pass is useful only when the complete route remains adequate and economical.

For an expensive run, use available observations to make a rough resource estimate, reserve capacity for required review and rework, and reassess at coherent unit or stage boundaries. State when the estimate or remaining allowance is unknown. Use the existing run or execution record; this is not a separate budget document or approval gate.

When resources tighten, first remove unnecessary coordination turns and repeated context loading, script mechanical work, and eliminate overlapping general summaries. Then improve retrieval and faithful evidence delivery, and apply calibrated lower-effort or lower-cost configurations to comparable future assignments. Preserve required source coverage, analytical depth, independent participation, unit-close review and consequential source checks. Give readers clear coverage and quality contracts rather than instructions to be terse or omit evidence to save tokens. If adequate completion will not fit, checkpoint and pause under the existing continuation rules; do not manufacture completion by lowering acceptance standards.

## 8. Escalation and downgrade

Escalate when a pilot or live operation repeatedly loses state distinctions, cannot reconcile strong evidence routes, misses consequential counterevidence, or demonstrably improves under a stronger configuration. First determine whether the actual problem is source access, poor task definition, context management, or transfer loss.

Downgrade future comparable tasks when representative review demonstrates equivalent quality at lower cost. Do not silently downgrade an active sequential run, rewrite its historical model records, or weaken architecture-defined standards. Record material configuration changes and their reasons at the operation or project-profile level.

A safety refusal or unresolved possible safety restriction is not an inadequate reasoning class, low-effort answer or routine capability shortfall to remedy through model substitution. Apply [topology Section 9.1](MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#91-explicit-refusals-and-orchestration): do not escalate, downgrade, migrate, reroute or replay a refused operation to obtain its result. Independent diagnosis of analytical defects must rely on permissible evidence. Unaffected future assignments retain ordinary routing.

Diagnose the failure before selecting a remedy:

1. Improve missing or inadequate evidence: recover the original, a legible crop or clip, the correct language layer, or surrounding source context.
2. Obtain a fresh independent source reading when anchoring, context overload or a disputed observation remains material.
3. Change the model or inspection route when perception or capability is inadequate. Raise reasoning effort when the unresolved work is weighing adequate but interacting evidence. These changes may be combined when both problems exist.
4. If the source still does not settle the question, retain supported alternatives or an `OPEN` finding with its evidence limitation.

Agreement among agents does not establish truth. A final checker needs adequate capability for the claim it tests; neither the word "final" nor a presumed global ranking above the author requires Maximum effort. A reconciler must not silently replace a source ruling, but material contrary evidence reopens it through the existing correction and reconciliation route. No model has an epistemic veto.

## 9. Freshness rules

Recheck official documentation at model/feature releases, control renames, availability/pricing changes, observed regressions, and before a major new phase or expensive tranche when the snapshot may be stale. Roughly 30 days is a review prompt, not a guarantee of validity.

Do not require a fresh product search before every ordinary unit. Reuse a verified snapshot until a relevant trigger fires. Account access and run-specific capabilities still require operational verification.

Use official product help, model-specific developer documentation, release notes, and applicable rate cards. Community reports can suggest tests but cannot define canonical product semantics. Mark a failed verification as unresolved; do not refresh a verified date without actually checking the relevant claim.

## 10. Model-family migration

Preserve stable class identifiers, historical execution records, frozen releases, and bespoke architectures. Update the current provider resolution, verification date, and changelog in this same file. Do not perform corpus-wide model-name substitutions.

Update the live Git routing surface when needed. Historical references to the Drive master index do not authorize editing a frozen migration binding or using Drive as fallback analytical write authority. Apply the live Git/Drive authority contract to any separately required Drive change.

## 11. Product surface, runtime, and perception are separate

An execution record may distinguish model provider, model label, exposed reasoning effort, Chat/Work/Codex/API surface, tool-runtime location, evidence access, and publication role. This policy owns only the cognitive resolution.

Do not equate `Extra High` with API `xhigh`, Pro with API `max`, or an execution mode with a particular model. API parameters must be verified for the specific model and endpoint; this revision does not certify any universal API Pro/effort pairing.

Local Work/Codex refers here to local tool and filesystem access, not necessarily local model inference. Opening a video file or running ffmpeg does not establish that a model inspected continuous audiovisual content. The capability policy governs that distinction.

## 12. Metadata and inheritance

Preserve existing authority metadata. The following fields describe recommendations and actual execution, not truth or authority:

```yaml
recommended_reasoning_class: DEEP_SYNTHESIS
reasoning_policy: governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md
reasoning_policy_version: "2.5"
recommended_reasoning_at_design_time: "fresh Pro Chat for substantial synthesis"
execution_profile_ref: "<project entrypoint or handoff section>"
```

At stage level, record actual choices only when observed:

```yaml
execution_record:
  stage_id: "<stable stage ID>"
  participant_id: "<worker or session ID>"
  analytical_role: "<assigned responsibility>"
  provider: "<observed provider or UNKNOWN>"
  surface: "<observed product surface>"
  model_label_requested: null
  reasoning_control_requested: null
  model_label_observed: null
  model_id_observed: null
  reasoning_control_observed: null
  configuration_basis: "<observed inheritance, override, or UNKNOWN>"
  observation_basis: "not exposed in this session"
  settings_observed_at: null
  model_guidance_verified_date: "<date applicable to this provider and surface>"
```

Requested settings and observed settings are separate. Record a worker's UI/roster or runtime evidence as the observation basis; a prompt, coordinator assertion or model self-description alone does not verify execution. Unexposed values remain null or `UNKNOWN`, with the reason. Reusing a project recommendation is not proof that a runtime inherited it. Record material configuration changes at their actual stage boundary; a model switch in a retained conversation does not create a fresh independent context. These are documentation fields in existing execution records, not a new executable schema or a requirement to backfill historical artifacts.

The legacy `resolved_reasoning_option` remains readable as a historical combined label. Do not reinterpret it as evidence of unobserved settings. Retain `pro_justification`, `reasoning_override`, and `reasoning_override_reason` where already used; new profiles may use a more general `quality_first_rationale`.

Store shared routing once in a project profile or handoff and inherit it where practical. Sidecars need not embed YAML. A multi-stage artifact must not imply that its last model produced every earlier stage, and a multi-agent reading must not imply that one agent or configuration produced every contribution.

### 12.1 Resource observations

For calibration and expensive runs, record available resource observations in the existing stage record at a useful granularity. Separate requested settings from observed settings, estimates from measurements, and the following quantities:

- unique source objects inspected, repeated inspections, and the scope of each participant's coverage;
- cumulative processed input, active context, cached input, output and reasoning tokens, only where separately exposed;
- submitted image dimensions or delivery settings versus effective resolution or sampling actually exposed by the runtime;
- elapsed time, retries and integration/rework effort;
- metered API cost, subscription allowance changes and other account limits, with the applicable surface, observation interval and measurement basis.

Keep the harness's metric name and counting definition when known. State whether a parent total includes children and whether cached or reasoning tokens are already included before summing categories. A cumulative subagent token count is not an active context measurement; a subscription percentage is not an API bill. Do not infer a universal tokens-per-page rate, cache discount, context-replay behavior or savings multiplier from an unverified postmortem. Report mixed-activity allowance changes as such. Unexposed values remain unknown, not zero.

These are optional documentation dimensions, not a new schema, a requirement to collect unavailable telemetry, or permission to publish private raw logs. Reuse a shared profile and record material exceptions instead of repeating identical boilerplate for every tool call or artifact.

## 13. Defaults by artifact role

| Role | Default class | Escalation or limitation |
|---|---|---|
| Checksums and mechanical manifests | `ROUTINE_FAST` | Authority adjudication is not mechanical |
| Source inventory, lock audit, locator crosswalk | `BOUNDED_STANDARD` | Escalate ambiguous source identity or semantic routing |
| Sequential deep reading; interpretive ledger update | `SUBSTANTIVE_ANALYSIS` | Escalate dense units and retrospective reclassification |
| Checkpoint; ordinary claim-revision work | `DEEP_SYNTHESIS` | Quality-first for propagation-sensitive freezes or global rerouting |
| Major monograph; relationship/thematic/institutional specialist | `DEEP_SYNTHESIS` | Quality-first for unusually difficult or load-bearing cases |
| Continuous full-series synthesis | `PREMIUM_QUALITY_FIRST` | Normally after specialist convergence; bounded exceptions require rationale |
| Reconstruction model; prospective prediction/adjudication | `DEEP_SYNTHESIS` | Classify actual state/behavior problem, not character fame |
| Adversarial contradiction or cross-model consistency audit | `PREMIUM_QUALITY_FIRST` | Scope can justify a lower class when truly bounded |
| Release/admin audit | `SUBSTANTIVE_ANALYSIS` | Mechanical checks can use tools/lower classes; semantic checks cannot |
| Initial framework, architecture, or architecture-gap repair | `DEEP_SYNTHESIS` or `PREMIUM_QUALITY_FIRST` | Prefer fresh cloud Pro for long-series architecture; integration risk determines class |

A small supporting-character study is not automatically a premium monograph. The owner's preference for substantial cloud-Pro synthesis remains the default; exceptions should be task-specific, not silent broad substitutions.

### 13.1 Provisional allocation by responsibility

The following configurations are starting candidates for prospective assignment and calibration, not measured equivalences or mandatory product labels. They supplement the stable classes above. Resolve each against the actual workload, required perception capability, current official documentation, exposed controls and owner-selected arrangement. They do not silently replace a successful established configuration.

**Model vocabulary:** Frontier means the provider's most capable generally available tier for complex work; Balanced means its general-purpose tier below Frontier; Small means its economical tier; Script means deterministic code. These are convenience labels, not a universal ranking of task competence. If a named tier is absent, select an available adequate configuration rather than inventing one. A model looking at source pages must support and pass the required image-inspection check.

**Effort vocabulary:** Low, Medium, High and Maximum describe relative depth within the chosen model and surface. Map them only through its documented controls. Record adaptive behavior or a missing exact match honestly; do not invent numeric budget equivalences. Maximum means the deepest documented setting available within the authorized arrangement, not permission for another paid mode or parallel run. A mismatch is resolved from task adequacy, with a recorded reason for consequential changes.

| Responsibility | Starting class | Candidate model | Candidate effort / qualification |
|---|---|---|---|
| Hashes, extraction orchestration, manifests and exact approved transformations | `ROUTINE_FAST` | Script; Small only for bounded supervision | None for code; Low for supervision. Source interpretation and authority decisions are separate |
| Routine dispatch, logging and pacing | `BOUNDED_STANDARD` | Small or Balanced | Low; escalate substantive decisions to the analytical owner |
| Structural page, chapter, spread or time index | `BOUNDED_STANDARD` | Script or Balanced with required inspection | Low–Medium; semantic identities, dialogue and inferred relevance are separate work |
| Architecture, audit design, briefs and acceptance criteria | `DEEP_SYNTHESIS` | Frontier | High; consider Maximum for load-bearing integration problems |
| Principal sequential reader | `SUBSTANTIVE_ANALYSIS` | Frontier; Balanced only after relevant calibration | Medium–High; preserve complete required inspection; escalate dense language, chronology or state distinctions |
| Source-language, speaker or attribution specialist | `SUBSTANTIVE_ANALYSIS` | Frontier | High candidate; test perception as well as reasoning |
| Character and relationship specialist during reading | `SUBSTANTIVE_ANALYSIS` | Frontier | High candidate; retain ordinary-life evidence and counterexamples |
| Visual form or performance specialist | `SUBSTANTIVE_ANALYSIS` | Frontier with the required lane | Medium–High; added effort cannot supply an absent perception channel |
| Material, place, travel or bounded technical specialist | `SUBSTANTIVE_ANALYSIS` | Calibrated Balanced or Frontier | Medium–High; escalate interacting routes, dates or causal claims |
| Independent source-first reviewer | `SUBSTANTIVE_ANALYSIS` | Adequate source-capable Frontier candidate | High candidate; competence follows the evidence and claim, not a global rank relative to the author |
| Bounded final source check on a claimed error | `SUBSTANTIVE_ANALYSIS` | Model demonstrated adequate for that source task | Medium–High; escalate propagation-sensitive or interacting disputes under Sections 3–4 |
| Batch integration, difficult cross-document reconciliation or comparison of interacting claims | `DEEP_SYNTHESIS` | Frontier with adequate context management | High; compare claims and their witnesses, not summaries alone |
| Major monograph, behavior model and independent validation | `DEEP_SYNTHESIS` | Frontier | High; consider Maximum for unusually difficult or load-bearing cases |
| Continuous full-series synthesis or corpus-wide contradiction audit | `PREMIUM_QUALITY_FIRST` | Frontier | Maximum candidate with the marginal-reliability rationale required by Section 3.5 |
| Repository integration of already adjudicated changes | `BOUNDED_STANDARD` | Script or Balanced | Low–Medium; semantic conflicts return to the analytical owner; publication checks remain required |

Ordinary reconciliation within a source unit remains part of the principal's reading responsibility and inherits its actual workload class; it does not automatically become `DEEP_SYNTHESIS` at closeout. Escalate interacting or propagation-sensitive disputes under Sections 3–4.

A monograph's document-only self-containment test uses the intended reader's model tier at a suitable ordinary effort, with only the document as evidence. A separate source-aware reviewer grades both correctness and whether the document supports each answer; latent knowledge of a well-known work must not conceal missing evidence. Builders and independent validators use separate contexts. Such tests complement the governing monograph and reconstruction standards and do not confer capability grades.

## 14. Sequential-reading rule

Preserve a successful method, reasoning class, source order, and transaction discipline. Continuity belongs in committed readings, ledgers, checkpoints, and the current entrypoint, not in one indefinitely growing chat.

Reset or hand off a session when context quality deteriorates, while retaining the same authorized run and verified high-water mark. Do not assign extended conversational endurance as a model-quality criterion. Follow the sequential continuation policy for atomic closeout and recovery.

A substantive reading's multi-agent workflow ([topology Section 4.1](MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)) is an execution and acceptance requirement, not a reasoning-class escalation. The principal, each specialist and the reviewer resolve a class from their actual responsibility. Reading-stage specialists and reviewers start from Section 13's sequential deep reading row and escalate under Sections 3.3 and 8 only when the unit warrants it; that table's specialist and adversarial-audit rows describe synthesis-layer and corpus-level work. A specialist or reviewer is not assigned a lower class merely because its output is shorter. Adding agents does not substitute for adequate source access or reasoning, and model or provider diversity is not required.

## 15. Monograph, synthesis, and reconstruction remain distinct

A monograph integrates development, psychology, language, relationships, form, and thematic function. A reconstruction model formalizes time-indexed behavior, speech, relationship-conditioned responses, repertoire, negative constraints, and prediction validity. A continuous synthesis integrates the work rather than concatenating specialist summaries.

Route each responsibility independently. Neither a premium reconstruction nor a polished monograph supersedes its supporting evidence merely because of its model or prose quality. Their source boundaries and authority states remain explicit.

## 16. When not to increase reasoning

Do not escalate solely because an artifact is long, a series matters personally, unused allowance remains, an unrelated project used Pro, or an underspecified task feels difficult.

Repair the question, source boundary, capability route, stopping condition, or bootstrap first. More reasoning can elaborate a defective premise. Better source access or a fresh evidence-grounded session may be the needed change rather than a higher effort setting.

## 17. Empirical calibration

Use a mature sequential unit, claim-revision sample, difficult character-state problem, adversarial audit, and bounded index task. Add a multimodal case when evaluating an AV route.

Hold the authorized source snapshot and acceptance criteria constant. Where practical use independent review or blinded comparison. Compare factual accuracy, locator validity, temporal/epistemic boundaries, counterevidence, contradiction detection, coverage, cross-document consistency, unsupported elaboration, and preservation of analytical depth. Also record latency, allowance use, and integration/rework cost.

Neither elegance nor word count alone establishes quality. A long-series role can warrant extensive prose; brevity is not automatically better. Product benchmarks are not a substitute for domain calibration.

For a proposed cheaper or lower-effort configuration, define the tested responsibility and acceptance criteria before seeing its answers. Use the real source language, reading direction, image or AV delivery pipeline and runtime. Include known failures, correctly handled controls and previously unseen representative material; a set containing only known errors cannot measure false corrections or ordinary coverage. Verify the reference rulings against the source, preserve genuine ambiguity, and keep candidate answers and published corrections out of blind inputs. The incumbent model's answer is not ground truth.

Score perception separately from interpretation: speaker and actor attribution, event type such as present action, memory or dream, source wording and locators, as well as inference quality, uncertainty, counterevidence, omissions, ordinary-life detail and longitudinal consistency. Compare the complete route through acceptance, including review and rework. Change one allocation dimension at a time where practical; if several change together, report the result for the combined route rather than attributing it to model or effort alone.

Scope a result to the tested role, source characteristics, model/control and delivery conditions. A transcription pass does not qualify a principal reader or character analyst. A small successful sample does not establish broad equivalence. Use independent source-grounded review to decide whether observed differences are acceptable, and revalidate affected configurations when a material model, runtime, evidence pipeline or workload change makes the prior comparison inapplicable.

An execution profile may describe a configuration as `PROVISIONAL`, `CALIBRATED` within a named test scope, or `REVALIDATION_REQUIRED`. These are optional routing notes, not artifact authority states, reconstruction grades or a new initiation gate. Apply verified improvements prospectively and retain an adequate fallback; no corpus-wide calibration campaign or historical backfill is required to adopt this policy's allocation principles.

## 18. Memory and fresh-context synthesis

The repository's current eligible state is durable project memory. Conversation history is a working aid. Fresh context means initialization from the authorized canonical snapshot, not an empty context and not reliance on a short handoff summary alone.

The long-series protocol owns synthesis readiness and return-to-evidence requirements. A new session must not recreate a root or restart completed source work just to obtain familiarity.

Keep routine coordination context limited to assignments, status, artifact references and blockers. Retrieve source records for actual analytical decisions rather than appending every image and specialist response to a permanent scheduler conversation. A coordinator that performs intellectual integration still needs the evidence and reasoning appropriate to that responsibility. These are separable responsibilities, not a requirement to create another agent.

Use coherent unit or stage boundaries for fresh contexts when this improves attention, independence or resource use. Preserve relevant canonical state, evidence routes, unresolved questions and material findings; a short summary alone is insufficient. Do not impose resets after every small operation or universal page/token caps. Account for the retrieval, transfer and continuity costs of resetting as well as the cost of carrying context.

## 19. Existing artifacts and backfill

This revision is prospective. Existing class assignments and historical labels remain valid at their recorded boundary. Backfill only during a legitimate architecture revision, when materially useful to execution, or under explicit owner authorization.

Do not alter frozen findings, fabricate previously unrecorded model settings, add boilerplate everywhere, or reclassify an entire series based solely on model release dates.

## 20. Maintenance and integration

Revise this file in place. Preserve its artifact ID and canonical home. Update snapshot claims and their verification scope truthfully, increment versions for material changes, and record changes below.

Use live repository controls for routing, curation, checksums, focused/full checks, and publication. This policy does not authorize new workflows, validators, account access, source uploads, or changes to authority-scope records.

## 21. Before generating an artifact

Resolve the canonical root and current entrypoint; read the applicable method and architecture; confirm scope and source boundary; assign or inherit the class; resolve an available model/effort using the dated snapshot; verify required capabilities; identify stage and repository owners; state any quality-first rationale; and record the outcome at the appropriate shared or artifact level.

For multi-agent work, also resolve each responsibility's evidence packet, coverage and independence contract, escalation triggers and acceptance criteria. For expensive runs, include the estimate, review/rework reserve and checkpoint plan of Section 7.1, with unknowns stated. The [compute-allocation guide](templates/MANGA_ANIME_COMPUTE_ALLOCATION_GUIDE.md) collects these decisions in a practical checklist; reuse existing architecture and execution records rather than adding a new lock or approval step.

Generation completes only the assigned responsibility. The handoff and integration contracts determine whether additional stages, review, or promotion remain.

## 22. Summary rule

> **Preserve stable workload classes. Resolve models and effort deliberately. Prefer the owner's long-series division of labor where adequate, and verify evidence access before optimizing allowance use. Model choice, stage completion, and analytical authority are different facts.**

## Official-source references

These are dated product references, not literary evidence or permanent product guarantees. OpenAI [O1–O5] were checked on 2026-09-13; Google [G1–G4] on 2026-11-26; OpenAI AV/control references [O6–O8] and Meta [M1–M2] on 2026-12-13. No set verifies a live account or run.

- [O1] OpenAI Help Center, *GPT-5.6 and GPT-6 Pro in ChatGPT*: `https://help.openai.com/en/articles/20001354-gpt-56-in-chatgpt`
- [O2] OpenAI Help Center, *Managing usage with GPT-6 Astra in Work and Codex*: `https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex`
- [O3] OpenAI Help Center, *ChatGPT Rate Card (Business, Enterprise/Edu credit-based pricing)*: `https://help.openai.com/en/articles/11481834`
- [O4] OpenAI Help Center, *ChatGPT Rate Card (Enterprise token-based pricing)*: `https://help.openai.com/en/articles/20001415`
- [O5] OpenAI, [ChatGPT Work admin FAQ - Usage and cost](https://learn.chatgpt.com/docs/enterprise/work-admin-faq#usage-and-cost), checked 2026-09-13. Distinguishes shared Work/Codex usage and the shared workspace credit allocation applicable to eligible credit-based agreements.

- [O6] OpenAI Help Center, [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes), December 11, 2026 entries on GPT-6.3 Astra and uploaded audio/video.
- [O7] OpenAI, [API changelog](https://developers.openai.com/api/docs/changelog), December 11, 2026 entries on direct audio, video understanding and persistent reasoning.
- [O8] OpenAI Help Center, [Choosing a model in ChatGPT](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt), model-specific Work/Codex reasoning controls.

- [G1] Google Antigravity, [Choose a model](https://antigravity.google/docs/models): current labels and product-specific effort controls.
- [G2] Google Antigravity, [Custom subagents](https://antigravity.google/docs/subagents): documented model tiers and context behavior.
- [G3] Google Antigravity, [Swarm](https://antigravity.google/docs/swarm): worker models, shared communications, ownership and roster inspection.
- [G4] Google Antigravity, [Effort command](https://antigravity.google/docs/cli/commands/effort/): active-session effort inspection and controls.

- [M1] Meta, [Muse Wonder](https://dev.meta.ai/docs/muse-wonder), model inputs, Full variant availability and data-use modes.
- [M2] Meta, [Muse Code changelog](https://dev.meta.ai/docs/muse-code/changelog), evidence that effort availability and effective settings can differ.

## Changelog

### v2.6 - 2027-01-01 - Refusal is not model escalation

Section 8 distinguishes evidence and capability escalation from attempts to obtain a refused result; topology Section 9.1 owns refusal disposition.

### v2.5 - 2026-12-13 - Provider-neutral audiovisual routing

Adds GPT-6.3 Astra and Muse Wonder Full as provisional AV candidates alongside Neon and Carbon; documents a narrowly scoped, dated provider update, per-worker capability verification, requested versus actual effort, separate execution mode and independent review. Preserves the five reasoning classes, older verification dates, accepted workflows, source controls and historical records. No new source, publication, spending or control authority is created.

### v2.4 - 2026-11-28 - Role-based compute allocation

Separates model, effort, evidence delivery, context scope and verification decisions; adds provisional responsibility-level configurations, total cost through accepted output, failure-specific escalation, scoped calibration and optional resource observations. Links a reusable execution guide and limits coordination context without reducing required coverage, analytical depth or independent review. Preserves the five classes, dated provider snapshots, current owner arrangements and historical provenance. No new spending authority, schema, validator or initiation gate is added.

### v2.3 - 2026-11-26 - Google Antigravity snapshot and worker provenance

Adds a dated Google snapshot with Neon/Carbon routing examples, distinguishes ordinary subagent tiers from Swarm worker model selection, and separates requested settings from observed per-participant model and effort. Replaces single-provider snapshot metadata with provider-scoped dates while preserving the older OpenAI verification boundary. Keeps model renames prospective, capability checks mandatory and historical execution records intact; no model ranking, new reasoning class or universal effort mapping is adopted.

### v2.2 - 2026-11-15 - Multi-agent source reading

Routes multi-agent participation in source readings to topology Section 4.1. Section 14 states that it is not a class escalation, that each participant's class follows its own responsibility starting from the sequential deep reading row, and that model diversity is not required; Section 12 keeps contributions attributable without invented settings. No class, routing default or product fact changed.

### v2.1 - 2026-10-15 - Snapshot scope

States that the provider snapshot covers OpenAI products only and is past its review prompt, and how work on other providers records its configuration until a reviewed snapshot covers them. No class, routing default or product fact changed.

### Proposal revision 2 - 2026-09-13

Distinguishes product usage limits from billing-credit pools in the provider snapshot and routing rule. Adds official workspace usage guidance; this clarification does not reverify the other dated product claims or the owner's account configuration.

### v2.0 - 2026-09-13 - Proposed multidimensional routing revision

Retains all five stable class identifiers and the established distinction between workload and authority. Separates model from effort, distinguishes product facts from owner preferences and calibration, refreshes the dated provider snapshot, removes universal five-times pricing and cross-surface control equivalences, adds stage-level provenance and links to execution/handoff governance, and routes maintenance through current Git controls. This is an in-place version revision, not supersession by a second policy file.

Historical v1.0 provider mapping, retained for provenance: `ROUTINE_FAST` -> Sol Instant; `BOUNDED_STANDARD` -> Sol Medium; `SUBSTANTIVE_ANALYSIS` -> Sol High; `DEEP_SYNTHESIS` -> Sol Extra High; `PREMIUM_QUALITY_FIRST` -> Sol Pro. Verified date recorded by that version: 2026-08-27. Its 10/50-credit assumption was tied to the cited credit-based Chat rate card and must not govern unrelated surfaces.

### v1.0 - 2026-08-27 - Corpus-wide reasoning/model routing policy established

- Established five stable project reasoning classes: `ROUTINE_FAST`, `BOUNDED_STANDARD`, `SUBSTANTIVE_ANALYSIS`, `DEEP_SYNTHESIS`, and `PREMIUM_QUALITY_FIRST`.
- Mapped the classes to the current ChatGPT GPT-5.6 Sol/Pro reasoning options after checking current official OpenAI documentation.
- Established explicit Pro value, downgrade, and escalation rules.
- Established model-release/documentation-freshness triggers and a provider-migration procedure.
- Distinguished ChatGPT UI tiers from API reasoning effort and Pro-mode controls.
- Established prospective front-matter guidance for future project artifacts.
- Designated this file, rather than memory, as the canonical durable home for corpus-wide reasoning/model routing.
