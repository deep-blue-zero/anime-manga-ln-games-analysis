---
title: "Universal Century — Character reconstruction specification"
artifact_id: UC_CHARACTER_RECONSTRUCTION_SPEC
artifact_type: character_reconstruction_specification
series: gundam-universal-century
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: UC-INITIAL
source_boundary: "NONE; bootstrap foundation, no admitted narrative evidence"
canonical_home: series/gundam-universal-century/framework/UC_CHARACTER_RECONSTRUCTION_SPEC.md
created: 2026-11-29
last_updated: 2026-11-29
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Universal Century — Character reconstruction specification

## 1. Responsibility and present state

This specification defines how later evidence can support time-bounded character models, their tests and their limitations. It creates no portrait, rule, readiness result or capability grade. The [current map](../CURRENT_STATE_AND_CORPUS_MAP.md), [method](UC_ANALYTICAL_METHOD.md), [architecture](UC_SYNTHESIS_ARCHITECTURE.md) and admitted evidence govern every application. The corpus [reconstruction reference](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) supplies the model/evidence/testing distinctions adapted here.

The initial project includes person-level literary synthesis. Therefore, a validated behavioral model cannot discharge the monograph obligation of an evidence-qualified person. Conversely, an independently usable monograph does not prove that the model can predict decisions or sustain a faithful unfamiliar conversation. A compact portrait profile, operational model and independent validation record retain separate responsibilities.

## 2. Subject and temporal contract

Every model declares the following before making a behavioral prediction:

| Field | Required scope |
| --- | --- |
| Identity | Stable project person key, source-established aliases and curated analysis-subject ID when one exists; otherwise the curated ID remains null |
| Source | Exact work and locked edition/witness, admitted units and actual inspected channels |
| Continuity | Source-specific incarnation and any explicitly justified cross-work continuity relation; no implicit franchise-wide composite |
| Developmental state | Named unit/end boundary, valid-from/valid-until limits, relevant story-time uncertainty and immediate situational delta |
| Knowledge | What this person knows, believes, misperceives and can perceive at the selected moment |
| Relationships and role | Specific interlocutor histories, institutional position, resources, obligations and material constraints |
| Evidence basis | Immutable analytical commit, current claim state, evidence IDs and excluded or unavailable material |
| Intended use | Decision, interaction, speech/register or other bounded scenario class; known abstention conditions |

A person's later office, beliefs, relationships or memories cannot be projected into an earlier state merely because the same name recurs. Preserve alias/persona changes without assuming either a new person or an unchanged behavioral policy. Similar faces, roles, names, performances or technological associations do not independently resolve identity.

For a recurring character, construct state transitions from the selected source sequence. A gap between installments is an evidence gap until an admitted source addresses it. Later manga or prose can produce a separately scoped model or a justified comparison; it cannot silently provide the anime subject's missing biography or inner thoughts.

## 3. Evidence intake

Retrieve the relevant local state rows, [longitudinal character ledger](../ledgers/UC_LONGITUDINAL_CHARACTER_LEDGER.md), [relationship ledger](../ledgers/UC_RELATIONSHIP_LEDGER.md), [form/performance ledger](../ledgers/UC_FORM_AND_PERFORMANCE_LEDGER.md) and their underlying evidence. The ledger is a retrieval surface, not a replacement for load-bearing scenes or disputed locators.

Keep directly presented speech and action, framed interiority, self-report, another person's report, institutional labeling, performed presentation and analyst inference distinct. The [method's evidence vocabulary](UC_ANALYTICAL_METHOD.md#3-knowledge-identity-and-evidence-discipline) applies. Repeated references to the same scene or repeated footage are not independent corroboration. A remembered event may inform the remembering person's current state without establishing the memory's accuracy.

Deliberately retain ordinary-life evidence where the source supplies it. Military competence, ideological commitment or a crisis decision does not establish how a person jokes, accepts hospitality, admits embarrassment or responds to a low-stakes disagreement. Record when ordinary contexts are unavailable. Likewise, an absence becomes negative evidence only if the source gave the person a diagnostic opportunity to act.

The evidence set must include meaningful variation in audience and pressure. A rule derived only from a rival confrontation remains rival-specific until supported elsewhere. Written manga or prose dialogue supports written register; performed voice requires admitted and verified audio/AV inspection. Prose interiority belongs to its own witness and narrative perspective.

## 4. Conditional model structure

| Layer | Required content |
| --- | --- |
| Stable tendencies | Convergent support, strongest counterexamples and boundaries of recurrence |
| Developmental state | Knowledge, goals, role, resources, relationship commitments and reasons for changes |
| Situational delta | Temporary bodily/emotional condition, immediate constraints and perceived stakes |
| Appraisal | What attracts attention, what is prioritized, likely errors and uncertainty handling |
| Conditional behavior | Trigger + perceived stakes + state → response family; inhibitors, overrides, alternatives and a falsifier |
| Directed relationships | Changes in trust, candor, attachment, rivalry, formality, cooperation and repair toward particular people |
| Speech and performance | Intent-to-speech process, Japanese register and attested performance distinctions under actual lane permissions |
| Counter-structure | Misleading stereotypes, decoy responses, counterexamples, evidence gaps and abstention conditions |

Use change tags `DISPOSITION`, `KNOWLEDGE`, `RELATIONSHIP`, `CONTEXT`, `ROLE`, `RESOURCE`, `REVEALED_NOT_NEW` or `UNRESOLVED`. Late disclosure is not automatically development. A person can act differently because circumstances changed while a disposition persisted; a model must allow that hypothesis.

Each behavioral rule carries evidence, counterevidence, an alternative explanation, applicable contexts, disconfirming observation and status. `OBSERVED` describes an attested instance; `CANDIDATE_POLICY` is a supported but unvalidated pattern; `PROMOTED_POLICY` requires actual validation. A rule compatible with every possible action predicts nothing.

Test coercive power and political behavior at the relevant level: ability, intent, available alternatives, audience, constraints and responsibility. Neither a faction stereotype nor a memorable speech is a complete person model. A hypothetical quip is a creative extrapolation to be assessed against a state and interlocutor, never a source quotation.

## 5. Voice and social modeling

Model speech through appraisal → objective → speech act → relationship filter → register → wording. Preserve attested Japanese self-reference, forms of address, sentence endings, discourse habits, rhetorical strategies, humor, avoidance and silence, with audience and pressure conditions. Plausible Japanese phrasing must remain distinguishable from attested phrasing.

Assess **decision fidelity** and **surface/register fidelity** separately. Fluent or memorable language fails if the person would not choose that speech act. A catchphrase or vocal imitation cannot substitute for the underlying relationship and purpose. An English adaptation of a Japanese model is labeled as adaptation; localization-specific traits require their own witness.

For ordinary or crossover scenarios, state setting assumptions, developmental state, known participants, familiarity, stakes and which facts are counterfactual. Do not grant a character knowledge of the host world or future installments. Familiar habits may transfer cautiously; abilities, legal authority and institutional status require an explicit scenario premise.

Use qualitative support and distance: `D0` attested situation; `D1` close variant; `D2` novel but within the source world and modeled state; `D3` materially new or crossover setting. Greater distance usually weakens confidence unless a tested rule covers it. Distinguish uncertainty about likely behavior from confidence in the evidence. Unsupported preferences, intimate history, psychology or moral beliefs remain unknown.

## 6. Monograph qualification and acceptance

The [longitudinal character ledger](../ledgers/UC_LONGITUDINAL_CHARACTER_LEDGER.md) owns qualification decisions and routes real monographs. Assess every person for whom the admitted evidence supports a differentiated portrait; prominence, popularity, supporting status and an initial shortlist do not decide eligibility. Convergent evidence, meaningful contextual variation and constraints that defeat a generic sketch matter more than an appearance count.

Record the subject, assessed boundary, rationale, largest gaps, next review trigger and eventual real monograph path. Outcomes follow the initiation standard: `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE` or `REASSESS_AFTER_REVISION`. No outcome is assigned during bootstrap. Once qualified, production is an outstanding obligation until the portrait is completed at its stated boundary; distributed ledger coverage is insufficient.

Every substantive portrait satisfies [initiation Section 5.5.1](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard). Its fourteen coverage responsibilities are identity/circumstances; personal history; personality/psychology; cognition/decision-making; behavioral patterns; speech/communication; relationships; preferences/ordinary life; source-supported romantic/intimate psychology where relevant; capabilities/limitations; longitudinal development; a conditional operational profile; interpretive uncertainty; and source traceability. Unknown dimensions are stated, not invented to fill a template.

The portrait must be independently usable prose. Links permit verification and deeper inquiry; they cannot carry its account of a person's relationships, behavior or speech. A person at one subject/boundary has one canonical current portrait. A new state or different incarnation must be named rather than silently folded into that portrait.

Before acceptance, record **self-containment** and **fidelity** separately. A reviewer reading only the portrait tests representative questions about motives, decisions, speech, relationships, ordinary habits, development and uncertainty. A source-aware reviewer checks consequential answers against current evidence. Latent familiarity must not conceal missing explanation. Neither test certifies simulation readiness or a global reconstruction grade.

## 7. Validation design

Model construction and validation use separate contexts. Freeze the model, evidence basis, predictions, support and disclosure boundary before the evaluator receives diagnostic outcomes. No scene generated from the model is an independent test of that model.

A genuinely prospective test uses as-yet-unseen, subsequently authorized material and preserves its pre-exposure record. A test of already-known scenes is retrospective and labeled accordingly. If a famous scene is recognized, disclose that exposure; fresh context and masked names cannot guarantee a blind test. Do not acquire or admit a new source merely to complete a validation exercise.

Choose tests that bear on the declared use:

- held-out source decisions and relationship contrasts, where legitimately available;
- changes to one situational condition, testing whether only justified responses change;
- plausible decoy responses that violate a named rule or register constraint;
- ordinary-life cases and negative controls where the correct response is abstention;
- dialogue tests separating decision fidelity from fluent surface resemblance;
- competing models tested against the same evidence boundary, when a real comparison is warranted.

Adjudicate `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED` or `UNRESOLVED`, with the relevant evidence and scope. A scene without a real opportunity is not a successful prediction. Report qualitative results, denominators and exclusions without unsupported accuracy percentages.

A rule-level fidelity audit records `PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW` or `INSUFFICIENT_EVIDENCE`. Preserve failed tests and revise claims/models through the existing history. Builder confidence, agreement among agents or a polished monograph never substitutes for these results.

## 8. Readiness, publication and revision

Readiness is scenario- and channel-specific. A model may support military decision comparisons while remaining weak for ordinary social speech, or support written register while lacking performed-voice evidence. State those limits alongside the usable scope. A person with insufficient evidence for one use is not categorically unreconstructable.

The architecture names future model, validation and monograph homes. Create documents only when there is substantive work to preserve. The project author supplies evidence and local readiness judgments; global character enrollment and reconstruction capability assessment remain with their designated agents. No anticipated A/B/C grade, formal capability status or currentness assertion is created here.

When new evidence changes a source identity, causal premise, temporal state or rule, flag affected portraits, models and tests. Reassess the dependent scope before claiming current readiness. Preserve historical boundary versions and independent tests; do not rewrite earlier forecasts as though they contained the revision.

Major portraits, models and independent validation normally use `DEEP_SYNTHESIS`; bounded evidence checks inherit their actual workload. An unusually difficult cross-state contradiction may justify `PREMIUM_QUALITY_FIRST` under the live reasoning policy. Neither character fame nor document length decides the setting.
