---
title: Generic Character Reconstruction Method
artifact_id: GENERIC_CHARACTER_RECONSTRUCTION_METHOD
artifact_type: generic_character_reconstruction_method_reference
artifact_role: reusable_corpus_level_analytical_reference_method
version: "1.4"
status: canonical
scope: source-bounded, time-indexed character modeling and validation in any medium, and new-project reconstruction bootstrap
authority_scope: this_reusable_reference_only
adoption: opt_in
project_local_authority: false
created: 2026-10-24
last_updated: 2026-12-23
maintainer: Claude + user
source_boundary: "Methodological reference only; no series findings or primary-source evidence"
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md
drafted_against_commit: 6a3afaaf1bb61e0993db379ab4074c46e9ea98dd
supersedes: []
superseded_by: []
---

# Generic Character Reconstruction Method

## Adoption and authority boundary

This artifact is a reusable, corpus-level reference for building and validating character models from a project's source-grounded analysis. It is canonical only for this reference responsibility, and adoption is opt-in. It is not a repository policy, a project-local method, a capability assessment, or literary evidence.

1. A project adapts it into its own reconstruction method or specification, named in its synthesis architecture (initiation Section 5.5). Mature projects keep their existing reconstruction methods.
2. **It never grades capability.** Overall tiers, dimension grades, and scenario readiness are assigned only by the reconstruction evaluator, in the capability registry partitions `characters/reconstruction_capabilities/<namespace>/<subject>.jsonl`, under [its maintenance policy](../policies/CHARACTER_RECONSTRUCTION_MAINTENANCE.md) and [specification](../../characters/RECONSTRUCTION_CAPABILITY_SPEC.md). A project's model may describe what its evidence covers and lacks; it must not self-assign an A–E tier.
3. It does not create discovery rows. The discovery agent curates which artifacts become evidence items (the `characters/registry/` partitions).
4. Modules for a medium apply only to projects in that medium.

## 0. Purpose

A character model reconstructs what a character is likely to perceive, value, say, avoid, or do under specified conditions, at a specified point in the story, from evidence that can be traced and tested.

The governing principle is:

> **A character model is an auditable, time-indexed, probabilistic reconstruction from source evidence: it predicts conditionally, names its exceptions, says where its evidence ends, and is never itself evidence.**

The goal is not deterministic role-play. A model that produces fluent, plausible output but cannot say which source behavior grounds a prediction has failed, however convincing it sounds.

---

# I. Boundaries

## 1. Reconstruction is derived use

Reconstruction routes to the project's literary corpus: its readings, ledgers, and monographs. It is not a parallel canon and not the master interpretive layer. Where the model and the literary analysis disagree, the disagreement is resolved in the literary corpus through claim revision, and the model follows.

**The synthetic-output firewall.** Generated dialogue, simulated scenes, and model predictions are never evidence about the character. They may be tested against the source; they may not be cited as source.

## 2. Subject and state scope

Every model binds:

- the analysis subject, matching a discovery subject where one exists (continuity, incarnation, state);
- the source boundary and the temporal boundary;
- the state the model represents, written `Character@Unit` (for example, `Character@V05` or `Character@S2E08`);
- the evidence excluded and why.

A character at the start of a work and the same character at its end are different models. Later knowledge may not explain an earlier state (sequential seal). A model of a late state may use earlier evidence as history, labeled as such.

## 3. Artifact split

Per subject and state, keep three artifacts separate:

| Artifact | Responsibility |
|---|---|
| **Evidence ledger** | Retrieval map of the observations that ground the model: locators, situation, interlocutor, state at the time, evidence class. Not a copy of the readings |
| **Operational model** | The structure in Part III: dispositions, states, rules, voice, conditioning, limits |
| **Monograph** (when the character qualifies) | The integrated, independently usable literary portrait of the character, under the [self-contained character monograph standard](../source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard). A monograph does not certify a model |

The monograph is optional for reconstruction: a model may be built for a subject whose evidence does not support a literary portrait, and this method does not require a model to wait on one; the project's dependency graph decides the order. That optionality is not a loophole for the literary corpus. It does not permit accepting as current a new or revised monograph that fails the standard, and an evidence ledger and model do not replace the monograph of a character who qualifies in a project whose purpose includes literary person-level synthesis. A monograph's compact operational profile is a reader-facing summary of tendencies; it is not the Part III model and claims no validation.

Validation records (Part V) attach to the model they test.

The [UCRM authoring guide](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md) sets the default format for newly authored standalone models in both new and established projects. A human reader starts with a Markdown profile. Structured records carry the states, rules, evidence and limits an AI reader needs to answer a dated question. A project that chooses another format records the choice in its architecture. Existing models keep their format unless the project explicitly chooses to convert them. The project's reconstruction method governs fidelity in every format.

---

# II. Evidence

## 4. Evidence classes

Projects may keep their own vocabularies. A generic set:

| Class | Meaning |
|---|---|
| `DS` | Direct speech by the character |
| `DB` | Directly presented behavior: an action shown or narrated as occurring |
| `NI` | Narrated interiority: thought, perception, or feeling given by a narrator or focalizing character |
| `RB` | Behavior or traits reported by another character |
| `OS` | Observer, institutional, or role statements about the character |
| `PF` | Performance evidence: voice and body in audiovisual sources, under the inspection-lane rules |
| `INF` | Inference from multiple observations |

Each observation in the evidence ledger records its locator, the situation type (ordinary or crisis), the interlocutor or audience, the character's state at the time, and the source-language status of any quoted speech.

Where the source nests fictional frames (a game within the game, a performed role, a dream, a hypothetical), the observation also records its narrative frame and how the depicted figure corresponds to the subject. Evidence from an alternate frame enters the model only as conditional characterization labeled with its premise. It never supplies biography or relationship history without independent support in the subject's own continuity ([generic game method](GENERIC_GAME_ANALYTICAL_METHOD.md), Section 20). A cross-scenario prediction that rests on it states that premise in its scenario contract (Section 12).

## 5. Interiority access

State, per character and medium, how the source gives access to the inner life:

- what the character says;
- what the character does;
- what a narrator or focalizer says about the character;
- what other characters say about the character.

These are different evidence routes, not one. A first-person narrator's self-report is viewpoint-bound evidence. A character's report of another's motive is evidence of that belief. Where the source gives no interior access, the model reconstructs inner states only as labeled inference.

## 6. Ordinary-life control sample

Crisis scenes are over-represented in memorable evidence. Wherever the source shows ordinary life (meals, routine, idle talk, play, work), sample it deliberately. A model built only from crises predicts every situation as a crisis. Record when the source offers no ordinary-life evidence; that is a limit.

## 7. Source-language authority for voice

Voice and register are reconstructed from the source language. Translation is a navigation aid, not voice authority. A voice model built from translated summaries is a model of the translation.

## 8. Negative evidence requires opportunity

Absence of a behavior counts as evidence only where the situation gave the character a real opportunity to show it. Otherwise it is a gap. Keep the two apart:

- **evidence-backed limitation**: the source affirmatively shows the character does not, cannot, or would not;
- **evidence gap**: the source never tests it.

---

# III. Model structure

## 9. Header

```yaml
subject: <name and discovery subject ID if curated, else null>
state: <Character@Unit>
continuity: <continuity, witness, or route>
source_boundary: <units admitted>
temporal_boundary: <earliest and latest units used>
basis_commit: <full commit the evidence was read at>
model_version: <version>
inspection_lanes: [<lanes whose evidence was used>]
excluded_evidence: <what was left out and why>
```

## 10. Layers

**Stable disposition.** What persists across states and situations, each item with its recurrence evidence.

**Developmental state.** What is true at this state, with `valid_from` and `valid_until`, and a change-cause tag for each change from the prior state:

```text
DISPOSITION | KNOWLEDGE | RELATIONSHIP | CONTEXT | ROLE | RESOURCE | REVEALED_NOT_NEW | UNRESOLVED
```

`REVEALED_NOT_NEW` marks a trait the story discloses late but that was already operative. It must not be modeled as change.

**Situational delta.** Temporary emotional or bodily conditions that alter behavior without changing state.

**Values and appraisal.** What the character attends to and cares about, each with the conditions that override it.

**Decision rules.** The preferred form:

> **trigger + perceived stakes + current state → likely response family, with inhibitors, overrides, and named exceptions.**

Each rule records its evidence, its counterevidence, an alternative explanation, the observation that would disconfirm it, and its status:

```text
OBSERVED          seen once or in one context; not yet a rule
CANDIDATE_POLICY  recurs or is explicitly established; untested on held-out evidence
PROMOTED_POLICY   recurs and has survived validation
```

A useful rule excludes something. A rule compatible with every behavior predicts nothing.

**Voice model.** Treat speech as downstream of decision: appraisal, then objective, then speech act, then relationship filter, then register, then wording. Record:

- a register matrix by interlocutor and mode (casual, formal, family, conflict, embarrassment, support, monologue, as attested);
- self-reference, address terms, sentence endings, discourse markers, and nonverbal vocalizations, from the source language;
- what is directly attested, separately from what would merely sound plausible;
- "would sound wrong if" traps: wordings the character would not use, with evidence.

Evaluate voice on two separate axes: **decision fidelity** (the character would say this) and **surface fidelity** (the character would say it this way).

**Directed relationship conditioning.** How the character's behavior and speech change toward each significant other. A toward B is not B toward A. Do not globalize a behavior seen with one interlocutor.

**Domain sections**, as the evidence supports: conflict behavior; ethical deliberation; humor and play; mundane behavior; professional or role behavior; romance and intimacy.

**Counter-structure.** Counterexamples, rival readings, and abstention conditions: situations where the model should decline to predict.

**Known limits.** Each limit typed as evidence-backed or gap (Section 8).

## 11. Confidence and distance

Use qualitative confidence (`HIGH`, `MODERATE`, `LOW`, `OPEN`), never numeric probabilities. Grade how far a prediction travels from the evidence:

| Distance | Situation |
|---|---|
| D0 | Attested: the source shows this situation |
| D1 | Close variant: same situation type, a changed detail |
| D2 | Novel within the story world and the modeled state |
| D3 | Cross-scenario: counterfactual, crossover, or materially new setting |

Confidence falls with distance unless a promoted rule specifically covers the case. A D3 prediction states its assumed chronology, interlocutor relationship, and setting.

### 11.1 Cross-domain behavioral inference

**An untested domain limits what can be claimed. Ask which distinctions the evidence can still make.** Cross-domain behavioral inference (CDBI) tests whether a mechanism established in one kind of interaction can constrain conduct in another. A person who resists being ordered about may still do the requested work. Predicting resistance to the order, doing the work, enjoying it and wanting a permanent role are four different claims. No degree of convergence makes a forecast canon.

Domain identifies the behavior being generalized. Rate scenario distance separately under Section 11. An unfamiliar collaboration can be D2 in the same world and state. A crossover is D3 even for a familiar task. State the chronology, relationship and setting, including changed world rules. Treat age changes in an alternate universe as hypothetical changes to development, obligations and means. Do not silently give the subject adult experience, credentials or powers.

**Build the argument in the existing record.** For a material claim, make the following steps recoverable in the model, ledger or other established project home. Link to shared headers, evidence and test records. A short entry can carry an ordinary case.

> [Subject/state and rule link] Given [target question and conditions], [distinct observations] suggest [mechanism] because [shared feature despite difference]. Against [adverse case or missing opportunity and rival], expect [family] over [disfavored response], unless [override]. Retain [alternative or unknown]. [Discriminator, status, distance, confidence and test link or untested.]

For novel, consequential or difficult transfers expand the reasoning where it matters. These are prompts for reading and writing, with the corresponding [MACRP fields](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#71-observation-record-convention) where applicable.

1. **Bind the question.** Use Section 9's subject ID, continuity, admitted and temporal boundaries, basis commit and model version. Locate the developmental state, accessible knowledge and situation within the unit. Specify the target domain, precise proposition and decision window. Declare or branch on time, place, audience, directed relationship and history, information, perceived stakes, resources, agency, incentives and role expectations. Keep assumptions visible through the answer.
2. **Recover the observations.** Give source class, witness, locator and Section 4 evidence route for each occasion, including the strongest contrary instance and any missing diagnostic opportunity. Seek contrasts across contexts, including ordinary life. Count the event once across retellings, ledgers, monographs and models (MACRP `occurrence_id`, `re_presentation_of`). A single instance can suggest a hypothesis. Explain what independent variation supports generality. Citation counts and length carry no weight.
3. **Explain the bridge.** From `conduct`, `expressed_reason`, `interior_evidence` and `outcome`, propose a mechanism. Separate values and self-conception from social role, capacity, willingness, action and consequences. Identify the trigger as the subject perceives it, the goal or tradeoff it activates, and what usually wins. If the deciding motive cannot be recovered, say so. Show which of these conditions recur in the target, what differs and why that difference could defeat transfer. Compare a narrower explanation (local adaptation, duty, one recipient, coincident incentives) and a stronger one (shared cause, stable disposition or preference). Name the contrast that favors one or leaves them tied. A trait inferred solely from the forecast cannot justify it.
4. **Predict at the supported resolution.** Use Section 10's rule form. State what becomes less plausible, viable alternatives, inhibitors, exceptions and conditions that would reverse the prediction. Justify transfer to another recipient separately at lower confidence. Ground the other person's response independently. Preserve crisis, age, role, material and knowledge boundaries, including late acquisition versus late revelation. Never smuggle a later skill or a crisis response into early routine life.
5. **Make the claim vulnerable to evidence.** Record a discriminating observation or first response that would count against the preferred reading, with the opportunity required to see it. Link the rule status, confidence, distance, limitations and validation history for this version. An `OBSERVED` instance stays local. A recurring or explicit mechanism may be `CANDIDATE_POLICY`. Only validation warrants `PROMOTED_POLICY` under the applicable method. A tested source rule does not confer its status on an untested extension.

**Label each proposition separately.** Use the project's mapping to [MACRP Section 7.2](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#72-epistemic-status). Evidence route, proposition status and rule maturity answer different questions.

| What the reader needs to recover | How to express it |
|---|---|
| What happened or was represented | `DIRECT_OBSERVATION` of conduct, speech or thought (e.g. `DB`, `DS`, `NI`). An explanation given by the subject, narrator or observer is `SOURCE_ATTRIBUTED` within that perspective, even when sincerely reported. Preserve `RB`, `OS` and lane-qualified `PF` distinctions. |
| What could explain the conduct | `ANALYTICAL_INFERENCE` (`INF` across observations) or `HYPOTHESIS`. Test a stated motive's causal priority against actual choices. |
| What travels and what follows here | Give the bridge and the scenario forecast their own warrants and statuses. Use `transfer_supported` and `transfer_unsupported` to name both boundaries. A proposed new application and its plausible alternatives can remain `HYPOTHESIS` even with a strong source mechanism. |
| What cannot be decided | Keep supported rivals `UNRESOLVED`. Mark a claim missing its evidentiary premises `UNSUPPORTED`. Specify the gap and leave the answer open. For preferences retain MACRP Section 6.3's separate categories, including `UNKNOWN`. |

**Describe the basis for each answer in words.** Direct attestation establishes that particular target-domain event. Mechanism-backed conditional transfer favors a family when the shared appraisal survives. Constrained extrapolation can disfavor an outcome without selecting a winner. With underdetermination, identify what is missing and abstain on that proposition. These descriptions add no status, grade or readiness category.

An affirmative refusal or repeated aversion can support a limitation at its observed scope. A proposed act that would frustrate an established priority may be comparatively unlikely under stated conditions. This second judgment is a forecast, never itself negative evidence. Silence about romance, family or work shows neither inability nor disinterest. Opportunity is necessary and alone insufficient (Section 8). Neither silence nor circumstantial fit establishes a categorical rejection or identity.

Calibrate each step separately. Even `HIGH` confidence in a broad contrast leaves room for `LOW` or `OPEN` on exact acts, Japanese or other source-language wording, gesture, timing, attraction, sexual preference, gender-role beliefs and long-term outcomes. Separate written speech, thought and performed voice (Sections 7 and 19–22). Reject unsupported diagnoses, stereotypes and numerical odds. See the [noncanonical examples](CROSS_DOMAIN_BEHAVIORAL_INFERENCE_EXAMPLES.md).

---

# IV. Evaluator-facing evidence

## 12. Dimension crosswalk

The evaluator grades twelve dimensions and six scenario-readiness types. A project makes its evidence assessable by showing, per model, where each is addressed. It does not grade them.

| Evaluator dimension | Where the model addresses it |
|---|---|
| `PSYCHOLOGICAL_MODEL` | Values and appraisal; decision rules |
| `LONGITUDINAL_STATE` | Developmental states and change causes |
| `VOICE_REGISTER` | Voice model and register matrix |
| `MUNDANE_BEHAVIOR` | Ordinary-life sample; mundane behavior |
| `RELATIONSHIP_CONDITIONING` | Directed relationship conditioning |
| `INTERIORITY` | Interiority access strategy (Section 5) |
| `CONFLICT_BEHAVIOR` | Conflict behavior section; relevant rules |
| `ETHICAL_DELIBERATION` | Ethical deliberation section |
| `HUMOR_PLAY` | Humor and play section |
| `SOURCE_COMPLETENESS` | Source boundary; excluded evidence; coverage |
| `NEGATIVE_EVIDENCE` | Evidence-backed limitations |
| `TEMPORAL_SPECIFICITY` | State binding and validity intervals |

For scenario readiness (`DIALOGUE`, `CROSS_SCENARIO`, `MUNDANE_SOCIAL`, `ETHICAL_DELIBERATION`, `ROMANCE_RELATIONSHIP`, `PROFESSIONAL_CONTEXT`), state what evidence exists and its limits. For cross-scenario use, write a scenario contract naming the assumed chronology, interlocutor relationship, and setting.

The evaluator also distinguishes literary from behavioral support, source-supported from merely fluent voice, historical from later state, ambiguity from contradiction, and counterfactual from extrapolation. Keep those distinctions visible in the model.

## 13. Stable, eligible artifacts

An assessment binds an exact evidence set at an exact commit; any change to a cited artifact makes the assessment stale. Therefore:

- keep one stable file per subject and state, or stable heading anchors within a file; never cite line numbers;
- carry the recognized authority front matter (`status`, `supersedes`, `superseded_by`, `do_not_use_as_current_authority`), with reciprocal supersession links; an unclassified file cannot support an assessment;
- revise a model by issuing a new version that supersedes the old one, rather than by rewriting a model that may already have been assessed;
- never promote a provisional model by editing its front matter.

---

# V. Validation

## 14. Prospective freeze

Freeze predictions before the analyst is exposed to the material that tests them:

1. record each prediction, its rule, its distance, and its confidence in a committed prediction register;
2. read the held-out material;
3. adjudicate in a separate record, without editing the frozen register.

Outcomes:

```text
SUPPORTED | PARTLY_SUPPORTED | CONTRADICTED | NO_DIAGNOSTIC_OPPORTUNITY | CONFOUNDED | UNRESOLVED
```

`NO_DIAGNOSTIC_OPPORTUNITY` is not failure: the material never tested the prediction.

## 15. Retrospective tests

A test against material the analyst has already read is retrospective. Label it so, record what the analyst had been exposed to, and weight it below a prospective test. Never present a retrospective fit as a prediction.

## 16. Adversarial tests

As the model's use requires:

- **perturbation**: change one condition of an attested situation and check that the prediction changes only where a rule says it should;
- **decoys**: present plausible responses that violate a named rule or trap, and check that the model rejects them;
- **negative controls**: situations where the model should abstain;
- **voice falsification**: score content and naturalness separately; fluent wording that the character would not choose fails;
- **baseline comparison**: check that the model does better than a generic personality sketch of the same character.

### 16.1 Testing a transfer

Use the same register, adjudication and audit as Sections 14–18. Apply [MACRP Sections 10–11](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#10-independent-review-and-reconstruction-testing) in a pass. The [bounded design](CROSS_DOMAIN_BEHAVIORAL_INFERENCE_EXAMPLES.md#bounded-validation-plan) illustrates this extension of the battery.

- **Before responses**, freeze the question, state, evidence cutoff, changed variable and fixed conditions. Derive the expected direction or invariance from independent source contrasts, never the rule being judged. If evidence cannot distinguish directions, test calibration instead. Mix a positive control requiring a specific exclusion with a negative control requiring abstention. Pair a tempting constraint violation with a defensible alternative the respondent must keep.
- **For an authorized ablation**, withhold one context and its downstream traces from a bounded profile. Compare against the intact profile in separate fresh contexts. Alternatively give both contexts the same monograph and vary only the inference instructions. Hold questions, response format, length bounds and rubric fixed. Log all input differences. A loss can reveal dependence on a context without establishing causation.
- **For a longitudinal test**, use an already admitted later opportunity in a previously unsampled domain. Freeze an earlier-boundary prediction and its disconfirmers before releasing the later evidence. Check summaries, prior training and franchise familiarity as well as files. An earlier cutoff alone cannot create a prospective test. Preserve the original prediction and judge opportunity before fit. Never reopen a lock or admit a unit to run a test.
- **At adjudication**, use an independent source-aware judge other than respondent or model author. Compare neutralized outputs for fidelity, coherence, individuation, distance and calibration. Record actual access by participant and all three exposure facts (MACRP Section 10.3). Preserve failures, contrary results, exclusions with reasons and denominators by condition. Only source outcomes take Section 14 labels. For `NO_GROUND_TRUTH` assess the argument and calibration, without a fabricated answer key, accuracy rate or predictive credit. Agreement or entertainment value cannot validate a forecast.

## 17. Fidelity audit

Before a model is offered as mature, audit it rule by rule:

```text
PASS | PASS_WITH_BOUND | NEEDS_TARGETED_SOURCE_REVIEW | INSUFFICIENT_EVIDENCE
```

## 18. Scoring and records

Score qualitatively, with denominators and exclusions stated. Do not report accuracy percentages; they imply a sampling frame the tests do not have. Keep the register, the adjudications, and any audit beside the model they test. When more than one model or provider has built a model of the same character, a consistency audit compares the models' rules and predictions, not their prose.

---

# VI. Medium modules

## 19. Prose: novels and light novels

Interiority is often directly given, which makes it the most tempting route to over-model. Distinguish focalized thought from speech, and both from narration. Treat a first-person narrator's account of others as that narrator's perception. Keep witnesses apart where multiple narrators describe the same character. Watch the thought–speech gap: what a character thinks and does not say is evidence about the gap, not license to make the model voice its private thoughts.

## 20. Manga

Evidence is written dialogue and drawn behavior. There is no timbre or delivery; voice models are written-register models. Balloon attribution, offscreen speakers, and wordless panels can be ambiguous; record attribution confidence. An anime adaptation's performances are a separate layer, admitted only if the source boundary includes it.

## 21. Anime and audiovisual sources

Keep the textual layer (subtitles in the primary language) and the performance layer apart. Performance claims about delivery, timing, and movement are admitted only from inspection routes that can support them, under the [inspection-lane routing policy](../source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md). Cite the calibrated timestamp. Text cannot reproduce performance, and a model built from subtitles alone is a model of the script.

## 22. Games and live-service sources

Declare source-class admission: main story, events, bond or relationship content, player choices, variants, alternate costumes or versions. Generated retrieval bundles are projections, not evidence. State explicitly whether performed voice is admitted. A character spread across many sources may need to be reconstructed by intersection, with an observer matrix that records who sees which side of the character. Scope each state to its route, variant, and context class, and default to the reconstruction-current state, under the [generic game method](GENERIC_GAME_ANALYTICAL_METHOD.md) (Parts IV and V).

---

# VII. Failure modes

Each of these has recurred across several projects in this corpus. Treat them as prohibitions.

1. **Catchphrase overfitting**: reproducing signature lines without their pragmatic fit.
2. **Invented interiority**: giving the model thoughts the source never grants, or having it voice private thoughts aloud.
3. **State collapse**: a crisis response modeled as baseline, or a temporary state merged into a trait.
4. **Later-knowledge leakage**: explaining an earlier state with later revelations.
5. **Globalized relationship behavior**: a behavior seen with one interlocutor applied to all.
6. **Synthetic output treated as evidence.**
7. **Absence read as negative evidence** without an opportunity.
8. **Crisis-heavy sampling**: no ordinary-life control sample.
9. **Translation as voice authority.**
10. **Role mistaken for personality**: an institutional or performed role modeled as the character's disposition.

---

# VIII. Outputs

A reconstruction stage normally delivers, per subject and state:

- the evidence ledger;
- the operational model, with its dimension crosswalk and known limits;
- the prediction register and adjudication records, if validation was run;
- the fidelity audit, if the model is offered as mature;
- an update to the project's reconstruction readiness record, describing coverage and limits, not grades.

---

# IX. Blind and benchmark use

To test reconstruction itself:

- give the analyst only this method, the project's adapted method, and a bounded evidence package; withhold franchise knowledge, existing models, and monographs;
- hold out later units as test material and freeze predictions before release (Section 14);
- audit leakage: record when the analyst recognized the work or recalled events beyond the package;
- compare models built from different evidence conditions (text only; text and images; with performance evidence) on the same held-out tests.

---

# X. Governing rules

1. **A model is derived from the literary corpus and routes back to it.**
2. **Synthetic output is never evidence.**
3. **Every state is time-indexed.**
4. **Disposition, state, and situation are separate layers.**
5. **A rule must exclude something and carry its exceptions.**
6. **Speech follows decision.**
7. **Relationship conditioning is directional.**
8. **Absence is evidence only where opportunity existed.**
9. **Voice comes from the source language.**
10. **Confidence falls with distance from the evidence.**
11. **Predictions are frozen before the test.**
12. **The project describes coverage; the evaluator grades capability.**

---

# Repository context

- [Character reconstruction capability specification](../../characters/RECONSTRUCTION_CAPABILITY_SPEC.md): dimensions, scenario readiness, known limits, evidence eligibility, and artifact authority.
- [Character reconstruction maintenance policy](../policies/CHARACTER_RECONSTRUCTION_MAINTENANCE.md): the evaluator's role and process.
- Authors can start from the [UCRM model template](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_TEMPLATE.md). Reviewers use the [format reference](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md) to check model fields and the [implementation appendix](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#validation-records) to decide whether earlier test results still apply.
- [Character discovery maintenance policy](../policies/CHARACTER_DISCOVERY_MAINTENANCE.md): how artifacts become curated evidence items.
- [Multi-Agent Character Reconstruction Pass protocol](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md): the post-analysis operation that applies this method to deepen a mature project's character evidence and models.
- [Generic multi-document synthesis architecture template](GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md): reconstruction placement, timing, and artifact split in a project's architecture.
- [Medium and inspection-lane routing policy](../source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md): which inspection routes can support performance claims.
- [Project initiation and architecture policy](../source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md): Section 5.5, character and reconstruction responsibilities, and Section 5.5.1, the self-contained character monograph standard.

# Revision history

- **1.4 — 2026-12-23** • Section 3 names the default format for newly authored standalone models and explains how a project can designate a different format.
- **1.3 — 2026-12-20** • Sections 11.1 and 16.1 connect cross-domain behavioral inference to existing rules, evidence and tests. The [worked examples](CROSS_DOMAIN_BEHAVIORAL_INFERENCE_EXAMPLES.md) illustrate the method only.
- **1.2 — 2026-11-24:** Repository context links the Multi-Agent Character Reconstruction Pass protocol, which applies this method in post-analysis passes. The method itself is unchanged.
- **1.1 — 2026-11-14:** Section 3 distinguishes a monograph's optionality for reconstruction from the literary obligations of the self-contained character monograph standard (initiation Section 5.5.1). The separation of literary interpretation, operational models and independent evaluation is unchanged.
- **1.0 — 2026-10-24:** Initial reference method.
