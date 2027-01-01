---
title: "Honkai: Star Rail — Governing synthesis architecture"
artifact_id: HSR_SYNTHESIS_ARCHITECTURE
artifact_type: project_synthesis_architecture
series: honkai-star-rail
version: "1.3"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Governing synthesis architecture"
authority_scope: source_bounded_initial_design_only
source_boundary: "Historical target-projection metadata, plus an unverified report of a later 4.7.0 extraction; native source lock unbound; no narrative or AV inspection and no admitted units"
canonical_home: series/honkai-star-rail/HSR_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Honkai: Star Rail — synthesis architecture

## 1. Scope, design and limits

This `INITIAL` design supports a versioned game corpus while acknowledging that only narrow derivative-package metadata is currently observed; a later 4.7.0 extraction is reported and unverified. It adopts the sixteen duties of the [architecture template](../../governance/analytical-methods/GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md). No full-game reading, frozen release, character dossier or model exists. Canonical authority concerns the current bootstrap design, never an asserted literary conclusion or run approval.

### Two missions

The project has two primary missions. They share one source lock, identity crosswalk, state ledger and claims register. Neither is a by-product of the other, and neither waits for the other to cover the title.

| | Story mission | Character mission |
|---|---|---|
| Question | What does the work do and argue? | Who are these people, how do they judge, act, speak and treat one another, and what bounded expectations follow? |
| Unit | A [causal block](HSR_ANALYTICAL_METHOD.md#causal-blocks-membership-and-closure), chosen from story structure | A [context set](HSR_SOURCE_AND_INTAKE.md#acceptance-tests): the occurrences of one person or one form found in the named source classes within an accepted horizon |
| Evidence duty | The whole block with every option, and a disposition for each optional surface | Whole scenes from every surface, screened without knowledge of a thesis |
| Stance | Prospective only for a reader who receives the block in stages | Focused and retrospective |
| Products | Reading, checkpoint, story specialist study, chapter or release-bounded story synthesis | Study, monograph, relationship study, operational model, independent test |

### Story questions

The story mission reads in order to answer questions about the work, not to confirm findings.

- *Causality:* what makes each consequential turn happen, and which explanations are later contradicted?
- *Disclosure:* in what order is the player told things, how does that differ from the order of events, and to what effect? Which disclosures wait behind a mission, an archive unlock or a later form?
- *World and power:* what does the world permit, forbid and cost, who holds authority and on what basis, which choices are real, and who bears the cost?
- *Form:* How do missions, timeline scenes, choices, messages, visitors, readables, game modes and combat framing carry meaning? What is lost if the text is read as a script?
- *Theme and rivals:* what recurs, what does each recurrence change, what resists the pattern, and which rival reading is strongest?
- *Edges:* how does the story look to minor, unnamed or losing participants, and what did a later release add or reframe?

Three to five questions specific to this title are added from the verified structure of a first block, not from memory.

## 2. Homes and initialization

| Home | Distinct responsibility | Day one / later |
|---|---|---|
| `HSR_SOURCE_AND_INTAKE.md` | Native lock candidates, per-class coverage/gaps, source deltas, intake relevance/impact and AV queue | Required now: reported metadata, blockers and schemas |
| `HSR_IDENTITY_CROSSWALK.md` | Technical-to-analytical identities, joins, deduplication and ambiguity decisions | Required now: unresolved identity obligations, no fictional conclusions |
| `HSR_STATE_LEDGER.md` | Time/continuity/branch-qualified character, directional relationship, epistemic, institution and world-rule state transitions | Required now: schema only |
| `HSR_CLAIMS_AND_FORM.md` | Claim versions/counterreadings, themes, linguistic and formal evidence retrieval, reconciliation between missions | Required now: schema only |
| `HSR_RECONSTRUCTION_CONTRACT.md` | The character mission: bounded studies, coverage and qualification records, models, tests and the synthetic-evidence boundary | Required design now; no person assessed, no model or capability grade |
| `readings/HSR_<locked-unit>_DEEP_READING.md` | Complete source-facing causal and interpretive argument for one causal block (`story_block_deep_reading`) | Only with a bounded authorized reading; no empty folder |
| `readings/HSR_<locked-unit>_PROSPECTIVE_RECORD.md` | Launch packet contents, exposure of each participant, freezes and adjudicated forecasts (`story_block_prospective_record`) | Only where a prospective reader takes part |
| `checkpoints/HSR_<lock-boundary>_CHECKPOINT.md` | Frozen interpretation and source/state horizons at a real release/arc/causal boundary (`story_checkpoint`) | Created when the admitted source earns the boundary |
| `studies/HSR_<subject>_<horizon>_CHARACTER_STUDY.md` | Bounded literary analysis of one person at an accepted horizon (`bounded_character_study`) | When a context set is admitted |
| `studies/HSR_<A>_AND_<B>_<horizon>_RELATIONSHIP_STUDY.md` | One directed pair, each direction argued from that person's own conduct (`bounded_relationship_study`) | Conditional; needs the [context sets for a pair](HSR_SOURCE_AND_INTAKE.md#acceptance-tests) |
| `studies/HSR_<subject>_<state>_MONOGRAPH.md` | One person's self-contained portrait at one boundary (initiation §5.5.1; `character_monograph`) | Required for every qualified person; distinct from reconstruction |
| `studies/HSR_<subject>_<state>_OPERATIONAL_MODEL.md` | Conditional rules for how the person is likely to judge, act and speak (`character_reconstruction_model`) | Conditional; derived from accepted analysis |
| `studies/HSR_<question>_STUDY.md` | One specialist question not owned elsewhere | Conditional and anticipated specialists in §4 |
| `synthesis/HSR_STORY_SYNTHESIS_THROUGH_<boundary>.md` | The story's causal, institutional, formal and thematic argument through an exact boundary | After the story gate in §5 |
| `synthesis/HSR_<locked-scope>_SYNTHESIS.md` | Continuous integration of both missions over an exact admitted scope | After coverage, reconciliation and specialist convergence; never named all-current-game without a locked inventory |
| `audits/HSR_<boundary>_AUDIT.md` | Coverage, role gaps, source fidelity, convergence, retrieval and release decisions | Actual milestones and handoffs only |
| `audits/HSR_<subject>_<model-version>_VALIDATION_RECORD.md` | What was tested on one model version, under which exposure, with failures (`model_validation_record`) | Only when a test is judged |

The source/intake register has distinct sections rather than making a technical lock stand for analytical readiness. Game-wide relevance screening is a future once-per-release operation, not a claim about current target packages. As datasets grow, split a section only when independent accumulation and retrieval justify it, preserving full rows and stable IDs.

## 3. Responsibility matrix

| Dimension | Full sequential capture | Cumulative home | Destination |
|---|---|---|---|
| Causal narrative and order of disclosure | Every admitted causal block | State + Claims, exact event/knowledge references, `disclosed_at` on every row | Checkpoint; release-bounded story synthesis |
| Character and ordinary-life behavior | Named action, context, motive hypothesis, alternatives, and the opportunity in which a trait could have shown | State; coverage and qualification records in the contract | Monograph for every qualified person; separate operational model; synthesis retains ordinary-life constraints |
| Directional relationships and epistemic asymmetry | A→B, B→A and knowledge acquisition separately | State | Relationship study or direct integrated argument |
| Forms, technical identities, nested roles | Every ambiguous attribution and source join | Identity; State selectors | Conditional identity/frame study, never automatic cross-form biography |
| Route, choice, unlock and continuity | Exhaustive branch membership; entering/exiting states | Source coverage + State | Branch-scoped synthesis; invariants only when demonstrated |
| CHS register and localization differences | Wording, attribution, addressee, translation alternatives | Claims/Form | Character/linguistic or continuous synthesis |
| Presentation, voice, music, gameplay relation | Only actually inspected and bound channels | Source AV queue + Claims/Form | Form/performance study if evidence-earned; explicit channel limits otherwise |
| Institutions, factions and groups | Roles, incentives, membership and the fields of institution rows | State: institution rows | Story synthesis; specialist when the question recurs independently |
| World rules | The fields of world-rule rows | State: world-rule rows | Story synthesis; specialist when the question recurs independently |
| Theme, motif and genre form | A proposition, its instances, what each changes, and a counter-instance | Claims: theme rows | Story synthesis; specialist when the question recurs independently |
| Contradictions, predictions and ethical judgment | Full reasoning/counterevidence | Claims; `HSR-Xnnn` rows where the two missions disagree | Reconciliation and competing interpretations retained in synthesis |
| Release changes and source freshness | New source, changed joins, affected claims | Source intake/deltas; Claims retests | Scoped current-state update, not automatic whole-corpus rewrite |
| Isolated texture without later consequences | Preserve in local full reading | `LOCAL_ONLY` disposition linked from transaction | Promote only if later evidence creates a recurring question |

Every recurring dimension routes to a cumulative home or named direct-synthesis duty. A count table or target excerpt cannot satisfy a row's analytical responsibility.

## 4. State, specialists and dependency order

Publication/release, depicted time, player disclosure, character knowledge and unlock order remain independent axes. Preserve old state IDs after change, and independent horizons for continuities/eras. A single person can have different relationship, knowledge and operational-role states without a psychological change. Branch possibilities and nested-role biographies do not silently enter mainline biography. Cross-game references have no shared-canon authority without independently admitted evidence and an explicit comparative scope.

Conditional specialist: **Form/identity continuity and archive-unlock disclosure**. Trigger: Source-bound identity or knowledge claims differ materially across resolved forms or unlock states and cannot be adequately handled by the crosswalk/state records. It draws on full readings, the Identity crosswalk and State/Claims records. Its job is one sustained argument, not duplicating all evidence tables. No specialist file exists yet. Three more are anticipated, not mandatory: institutions and world rules; form and play, or how mission, timeline, message and mode framing shape the account; and the order of disclosure. Every specialist requires the same proportionality test: recurrence, independent accumulation, later interpretive consequence, no adequate existing home and retrieval need.

**Order of work.** Each mission starts from an accepted scope with its gaps named and from explicit admission, then runs in its own lane.

- *Story:* admitted causal block → accepted reading with its ledger transaction → checkpoint at a real boundary → story specialist study, or a chapter or release-bounded story synthesis.
- *Character:* admitted context set → screened coverage record → character or relationship study → monograph when the person qualifies → operational model from accepted analysis → independent test.

If the owner has authorized a prospective reading of the same material, a character study of it waits until that reading is frozen. The reason is blindness, not rank. Otherwise the study may proceed, and it joins the withheld list below, which protects a later reader. Material from one lane never fills missing coverage in the other. A model may rest on an accepted study without a monograph, and a monograph never certifies a model.

Some work needs both lanes accepted at the same horizon: an integrated synthesis; a story specialist study centred on a relationship or on one person's change; and a claim that a character's development explains the work's argument, or that the causal account depends on a contested motive. Integrated work then continues through longitudinal and identity reconciliation → role-gap and readiness review → convergence → integrated scope synthesis → final validation → release or freeze.

Analyst retrieval starts with the current entrypoint/source horizons and relevant full readings; a future reader guide starts from accepted synthesis and is written last. A synopsis remains navigation, never the only input to serious synthesis.

### Reading a causal block with independent analysts

For each newly authorized substantive block or reread, the principal inspects the entire admitted block, including all in-scope paths and shared nodes, and owns the single integrated reading. Give a separate specialist the native graph and text at the same build, language and disclosure horizon. Before seeing the principal's interpretation, the specialist traces a consequential choice or information transfer from prerequisite through outcome, and for a main-story block also follows cause, authority and world rule through it. Identify which actor or player can know what, which responses are shared across paths, and where an unlock, technical form or change of addressee limits a claim. Where voice or staging matters, assign that evidence only to a participant who can inspect its bound witness. A missing timeline stays a source gap.

A third, independent reviewer reopens decisive nodes and challenges the reading against them, inspecting the evidence before seeing the interpretation where practicable. Test a proposed form or speaker join, an alternative route or translation, and any ordinary interaction or counterexample that materially changes the characterization. Select tests from the evidence in the block. Give each participant a separate context and source access within their assignment.

Use the sequential reading class for interpretive work and escalate the particular role when a disputed identity, chronology or branching state warrants deeper synthesis. For an unusually bounded unit the specialist may also review in the separate context if the principal records why both jobs can be performed independently and with direct verification. If adequate source access or independent participation is unavailable, record the blocker at the entrypoint and hold acceptance and frontier advance under [the source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading).

In the block reading's existing transaction, identify each participant, role, context separation, exposure boundary and material actually inspected. Preserve material observations with native coordinates and route/state selectors, rival explanations, the reviewer's challenges, and the principal's reason for adopting, qualifying, rejecting or leaving each finding open. Link resulting `HSR-Snnn` states, `HSR-Cnnn` claim revisions and outstanding intake/channel obligations. The integrator alone reconciles shared records, and the principal checks that the accepted reading still carries diagnostic evidence, including minor participants' actions. Close the block after source coverage, review, adjudication and synchronized state are evidenced. Later specialist studies, reconstruction evaluation and repository publication retain their separate gates.

### Prospective readers and exposure

A reading earns the label *prospective* only through a prospective reader, who receives the block in stages, as a separately attributable account under [topology §4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading). Without one a block may still be read and accepted. It is then labelled retrospective throughout.

| Role | What it may see | What it does |
|---|---|---|
| Prospective reader | The packet, then the block in stages | Freezes forecasts and its own account. Posts no ledger row and adjudicates nothing |
| Principal, specialist and reviewer | A packet with the whole block, but no withheld material. Anyone who already knows the outcome says so | Write and test the integrated reading |
| Integrator, a separate person for the whole block | Everything | Prepares the packets, releases the [reading copy](HSR_SOURCE_AND_INTAKE.md#acceptance-tests), enters every freeze, posts ledger rows at acceptance, and writes every comparison with character findings as reconciliation rows |

Topology section 4.1 normally makes the principal the integrator. Here they are separate, because the integrator must see withheld material. The principal still writes the reading and decides on every finding.

**Packet.** The prospective reader, principal, specialist and reviewer all work from packets, as detached participants under [Agent Routing §6](../../governance/AGENT_ROUTING.md#6-mandatory-first-read-order). The integrator is the principal in the sense of that rule: it reads the repository in full and commits their text. Someone outside the reading team, such as the source reviewer, checks each packet. A packet holds the governing rules, the block ID, the locator form, languages, the position of each gap and an entering state [selected row by row](HSR_STATE_LEDGER.md). The packets of the principal, specialist and reviewer also hold the whole block and its manifest, with stored links, conditions, speaker status and provenance. The prospective reader receives the member list only after the last part. For a later block a packet also carries the accepted readings of earlier blocks, or in a long run their synopses and exit states with the last checkpoint, and the theme and claim rows. A reading may cite those readings. "Earlier" means earlier by position in the story, not accepted earlier. For the story's first block the entering state is empty. For a block read before its predecessors it lists the ones nobody has read.

**Withheld.** Withheld material includes the names and archive entries of forms that appear later, voice-atlas, profile, message and visitor text unlocked later, any character study of the material, any context set for the whole release, readings of later blocks, and native titles or keys that reveal the story. A form label alone can disclose an outcome. Withheld material stays closed to the whole reading team for as long as that person still has a block to read inside the same boundary; freezing one block does not open it. A comparison with character findings is never written into the reading, because later readers of the arc open that file. The packet of anyone who drafts or reviews carries the ledgers' row contracts and handoff contract section 15. Nobody on the team opens the ledger files for them, because later rows stand in the same files.

**Stages.** The integrator sets the stopping points at native boundaries before the source agent prepares the reading copy. They are never placed "before the reveal", because the placement would announce it. A freeze is a commit, recorded before the next stage is released. Nobody on the team opens the attached record before their own findings are frozen. Forecasts state a proposition, a reason, what would refute it and where it should be decided; refuted forecasts stay in the record.

**Acceptance.** The order is: draft; the reviewer tests the draft and its locators, and the principal decides on each finding from the block alone; the integrator checks that every finding has a decision, and may return one only on grounds found inside the block; the principal adjudicates the forecasts and drafts the rows; one commit accepts the reading and posts its rows; then the integrator writes reconciliation rows.

Each participant's exposure is recorded with the classes of [MACRP §10.3](../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#103-exposure). A prospective reader is `HELD_OUT`, because the source reviewer and the integrator have read the material; `PROSPECTIVE` would mean that nobody on the run had. "Prospective" remains the name of the stance. Anyone who sees later material, or a colleague's findings too early, reports it and loses prospective or independent credit for what it touched.

### Claims about change

A claim that someone changed between two occasions, made in either mission, needs both occasions read, an order between them that rests on something other than `STORAGE_ORDER` or `UNKNOWN`, and a list of the main-story sequences between them that are missing. While a missing sequence could explain the difference, the claim stays `OPEN`. An account of a person's development across a horizon needs every main-story sequence of that person in the horizon, but not the rest of the main story. An archive unlock or a form is a condition, not a time. No finding about change uses an `UNPLACED` occurrence.

## 5. Distinct completion gates

| Gate | Acceptance evidence |
|---|---|
| Bootstrap | Current method/architecture and five required homes exist, source uncertainty remains explicit, lock closed |
| Source/run admission | Native identity and transform lineage verified; the story block or context set accepted, with exact membership, every branch and channel gap accounted for and, for a block, its closure state; explicit bounded authorization recorded. [Only the owner opens the lock](CURRENT_STATE_AND_CORPUS_MAP.md#next-bootstrap-operation-and-future-admission) |
| Block coverage | Block closed under the method; complete admitted pages/nodes/choices/context read with full interpretation and all state/claim/coverage updates accepted; the [transaction record](#reading-a-causal-block-with-independent-analysts) of participants, exposure, findings and decisions complete |
| Story checkpoint | Accepted and missing blocks listed; state at the boundary and causal argument so far in prose; live rival explanations; forecast results; surfaces read, deferred or unplaced |
| Story synthesis readiness | The conditions under [release-bounded story synthesis](#release-bounded-story-synthesis) |
| Study acceptance | The [acceptance list](HSR_RECONSTRUCTION_CONTRACT.md#acceptance) of the contract, at the study's stated horizon |
| Character portrait and model | A qualified person's monograph passes separate self-containment and fidelity reviews. A model derives from accepted analysis and names its state and limits |
| Longitudinal reconciliation | Source, identity, state, claims, form and reconstruction evidence routes agree; contradictions and stale claims have dispositions |
| Character/specialist readiness for an integrated synthesis | Role-gap review accounts for peripheral perspectives, ordinary-life contexts, counterpart directions and missing channels; independent questions justified |
| Specialist convergence | Required studies complete and mutually reconciled; an explicit evidence-backed no-independent-study decision is allowed when direct synthesis can discharge the responsibility |
| Integrated-synthesis readiness | Both missions accepted within the declared scope; exact input lock/horizons frozen; no omitted role or source-earned dimension; unresolved alternatives visible; full readings available |
| Final validation | Independent return to decisive sources; counterreading, attribution, state-contamination and deterministic retrieval tests; bounded defects repaired or stated as limitations |
| Release/freeze | Exact source/analysis scope and artifact inventory, review outcome, authority transitions, remaining gaps and next operation recorded; frozen bytes preserved |
| Reconstruction assessment | Separate evidence/model/held-out requirements met within a named state; evaluator alone assigns capability, not literary completion |

No gate implies the next. A pipeline exit, nonzero line count, source update or final unit reached is not analytical completion.

The contract's [qualification record](HSR_RECONSTRUCTION_CONTRACT.md#qualification-record) holds every decision about a monograph, and boundary audits cite it. A person is assessed as soon as accepted evidence supports a decision, no later than character/specialist readiness, and again when a source or identity revision changes the evidence. Qualified portraits stay production obligations through synthesis readiness and release.

### Release-bounded story synthesis

A *chapter story synthesis* may follow an accepted checkpoint. A *release story synthesis* is named by its exact boundary, an independently verified lock with a complete list of main-story members. Neither needs complete character coverage, a monograph or a model.

A release story synthesis needs every main-story block accepted. A block the source cannot supply may be a named gap only if the source reviewer finds it peripheral. A block that is available but unread is not a gap. If a gap is load-bearing, the product is a chapter or arc synthesis up to it, and profiles, archives and character studies cannot bridge it.

It also needs a disposition for every optional surface, with the claims a `DEFERRED` one could change; story rows reconciled to the boundary, with pending reconciliations resolved or both accounts shown; forecasts reported with their failures; an answer, a dispute or a statement of insufficient evidence for every story question; a role-gap review of world, institutions, form and peripheral participants as well as leads; an inspected channel for any claim about voice or staging; and the strongest contrary account, written from the source by an independent reader.

The synthesis opens by naming its boundary, the number of accepted blocks, the characters who lack an accepted study there and the propositions that depend on them. It is never called an integrated or character-complete synthesis.

## 6. Revision, intake and freezing

Source changes append a new lock alias/version and an added/removed/changed identity crosswalk before locator movement. Relevance routing records which scopes a release concerns; impact triage uses `DEFERRED_PENDING_FOUNDATION` for a scope until that scope has an accepted baseline, then `I0 RECORD_ONLY`, `I1 CHARACTERIZATION_INCREMENT`, `I2 INTERPRETIVE_REFINEMENT`, `I3 STATE_CHANGING`. I2/I3 obligations must be closed before affected claims advance their validated-through boundary. Retest all affected open/conflicting claims on substantial story additions; no field in the entrypoint's [currentness table](CURRENT_STATE_AND_CORPUS_MAP.md#two-missions-and-their-current-state) advances another. A new mirror revision is a source change of its own, even when the client build has not changed.

Patch correction, rerun, removal and retcon remain separate events. Reuse without change adds no corroboration. Historical states remain valid for their original period. Mutable pointers update only after append-only history; frozen readings/checkpoints receive errata or superseding generations with reciprocal authority metadata. An error that the block itself shows gets a dated erratum beside the reading at once. An erratum that rests on later material stays in the reconciliation row, because later readers of the arc open the reading. Release freshness is per scope, not one universal latest label.

An architectural amendment records motivating evidence, changed responsibility, dependency effects, source/ledger backfill and review. Move `INITIAL`→`EVOLVING` only through actual reviewed use. Stabilization or freeze reflects a real corpus milestone, not merely publication of these files.

### Reconciliation between the missions

When an accepted artifact in one mission disagrees with, narrows or adds to a claim in the other, one `HSR-Xnnn` row in the [claims register](HSR_CLAIMS_AND_FORM.md#reconciliation-between-missions) carries the transaction. An integrator who may see both sides decides, never a prospective reader or someone still reading the arc.

1. Read the decisive scene and the strongest adverse case again. Two documents that agree are not evidence, and neither is a scene the claim already cites.
2. Classify the cause: source revision, identity or join error, chronology, branch or unlock, perspective, localization, or real disagreement. For this title, first check whether two forms were merged, whether timeline dialogue was missing from one account, and whether the two sides read different language witnesses.
3. Decide with the values of the claims register. `OPEN` keeps both readings, each with the observation that would decide between them. Neither a newer date nor a higher authority label settles the question.
4. Revise claims, states, portrait and model by their own routes, and mark what became stale. A frozen reading is never edited; errata follow the rule above.
5. Keep the outcome from any reader whose horizon it exceeds. A reviewer who did not decide checks the source and the affected files, and closes the row.

## 7. Sixteen-duty crosswalk and execution

The duties are those of initiation policy §§5.1 to 5.16. All sixteen apply, and none is marked inapplicable.

| Duty | Home |
|---|---|
| 5.1 Purpose/scope/authority | §1 and entrypoint |
| 5.2 Source model | Source register; method §§1–4 |
| 5.3 Reading contract | Method §§5–7; §4 reading team; §5 block gate; future plot-bearing blocks include the [current-unit story synopsis](HSR_ANALYTICAL_METHOD.md#current-unit-story-synopsis), bound to verified native membership and build/route/unlock horizons; reasoned N/A is confined to non-narrative audits |
| 5.4 Longitudinal infrastructure | §2 and each required record's schema/update/history contract |
| 5.5 Character/relationship synthesis | Reconstruction contract; §2 homes; §§3–5 |
| 5.6 Specialists | §4 conditional and anticipated questions and amendment test |
| 5.7 Evidence routing | Method §7; source alias/native coordinate and identity crosswalk |
| 5.8 Revision/supersession | §6; append-only Claims |
| 5.9 Temporal/developmental/epistemic/continuity | §4 and State schema |
| 5.10 Cross-source contradiction | Method §§3–7; Claims conflict classification |
| 5.11 Dependencies | §4 order of work; §5 gates |
| 5.12 Extension | §6 amendment/backfill |
| 5.13 Completion | §5 distinct decisions |
| 5.14 Reasoning classes | Entrypoint, and the dispatch paragraph below |
| 5.15 Mutable/archive/freeze | §6 and full-output handoff |
| 5.16 Entrypoint/retrieval | Single current entrypoint; §2 routes |

Substantial synthesis normally uses a fresh synthesis context and receives complete full readings, historic/current states, claims, source lock and omissions, not a curated summary of favored evidence.

A future run owner controls scope, source admission and publication; readers perform complete transactions; independent reviewers test semantic fidelity and compression; reconstruction evaluators retain their exclusive registry authority. A handoff names immutable input/output identities, full artifact inventory, target branch/root, source/knowledge boundary, drift, limitations and next owner. Verify complete returned files before acceptance. Do not replace maintained full artifacts with partial previews or summaries.

## 8. Revision history

| Date | Version | Change |
|---|---|---|
| 2026-11-07 | 1.0 | Initial bootstrap |
| 2026-11-13 | 1.1 | Current-unit story synopsis added to the reading contract |
| 2026-11-17 | 1.2 | Standing configuration for independent reading |
| 2026-12-31 | 1.3 | Two missions with separate gates, and the homes and rules they need. Reason: the earlier design placed character studies before every synthesis, tied character work to an unscoped story foundation, and gave world, institutions and theme no home of their own. Narrowed on purpose: "source lock and gap resolution" before admission is now an accepted scope with its gaps named and a reviewed closure state; character studies no longer follow every checkpoint and precede every synthesis; the sentence that a main-story foundation must come before longitudinal claims is replaced by the rule for claims about change; and qualification decisions are recorded in the contract, not in the boundary audit. "Monograph/model only if earned" is strengthened: every qualified person receives a monograph. The block gate now also requires closure. An erratum that rests on later material no longer stands beside a frozen reading. No reading or ledger row exists, so there is no backfill |
