---
title: "Makeine — Character reconstruction specification"
artifact_id: MAKEINE_CHARACTER_RECONSTRUCTION_SPEC
artifact_type: character_reconstruction_specification
series: makeine
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-INITIAL
source_boundary: "NONE; bootstrap architecture and metadata reconnaissance only"
canonical_home: series/makeine/framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md
created: 2026-12-01
last_updated: 2026-12-01
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Character reconstruction specification

## 1. Responsibility and prerequisites

This specification governs future conditional models of character decisions and Japanese speech, derived from accepted evidence. It creates no portrait, model, readiness finding, validation result or global capability grade. The [current map](../CURRENT_STATE_AND_CORPUS_MAP.md), [analytical method](MAKEINE_ANALYTICAL_METHOD.md), [architecture](MAKEINE_SYNTHESIS_ARCHITECTURE.md), source frontier and current claim state control all use. The [generic reconstruction method](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) supplies the evidence/model/testing distinctions adapted here.

The [initiation policy](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard) governs literary portrait qualification and acceptance. The [topology policy](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md), [reasoning policy](../../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [inspection-lane policy](../../../governance/source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md), [continuation policy](../../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md), [handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) and [archive policy](../../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md) govern their respective responsibilities.

A reconstruction assignment declares its use, such as explaining a source-attested decision, predicting a comparable interpersonal response or generating bounded Japanese dialogue. A convincing invented scene is not a validation result. Generated dialogue, simulations and previous model outputs never become evidence about the source character.

## 2. Subject, continuity and temporal contract

Each actual model binds:

- a stable subject key and an existing curated subject ID if one exists; otherwise no invented global ID;
- `NOVEL` or `ANIME` continuity, exact language/edition/witnesses, admitted works and developmental boundary;
- what the person knows, believes, can do and can perceive at that boundary;
- story time, disclosure order, aliases and any unresolved identity or attribution;
- the immutable evidence-basis revision, current claim IDs, excluded material and unresolved gaps;
- declared use, actual inspection lanes, confidence limits and conditions for abstention.

The proposed prose scope is only a preparation target until `PREPARE_NOVEL_RUN` locks it. No model may treat held V01–V09, V08.5, SSS or bonus packages as already read. Manga is excluded. ARTWORKS or other paratext does not supply private psychology unless the relevant component is separately identified, admitted and correctly attributed.

Novel and anime incarnations retain separate source boundaries. Anime modeling follows the novel-first sequencing and independent anime-native observation requirements in the architecture. Written novel interiority cannot silently fill an anime character's unexpressed motive; anime performance cannot establish how a novel line sounded. Comparative or deliberately composite construction must declare its basis and limitations after the whole anime-native freeze.

## 3. Evidence-to-model discipline

Retrieve observations through the [character-state ledger](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md), [relationship ledger](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md), [narrative and language ledger](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md) and stable evidence/claim IDs. Preserve distinctions among observed action, explicit thought, self-report, narrator presentation, other-person report, analytical inference and unknown state.

A presented thought is evidence of that thought at its source boundary, not proof that the character's causal account is complete or correct. An external description supports a more limited inference about interiority. Confident narration, embarrassment, silence or a repeated joke is not a universal diagnostic of motive. Record the alternative explanation that would most weaken a consequential interpretation.

| Model layer | Required content |
| --- | --- |
| Dispositions | Recurrent tendencies across contexts, variation, strongest counterexamples and limits of generalization |
| Current state | Knowledge, beliefs, goals, bodily/emotional condition, resources, roles and active relationships |
| Appraisal | What the person notices, perceived stakes, competing priorities, likely errors and information constraints |
| Conditional policy | Trigger + perceived stakes + current state → likely response family; inhibitors, overrides, alternatives and disconfirming observations |
| Directed relationships | Interlocutor-specific trust, candor, attention, dependence, boundaries, conflict and repair |
| Ordinary life | Source-supported habits, tastes, interests, humor, competence and low-stakes interaction, with real opportunities and counterexamples |
| Japanese speech | Speech acts, self-reference, address, register, discourse habits and public/private or ordinary/stress variation |
| Performed voice | Anime-only auditory/AV observations with verified sources, locators, sampling and attribution limits |
| Counter-structure | Tempting stereotypes, decoy responses, unsupported extrapolations, uncertainty and abstention conditions |

Keep stable disposition, development, temporary state and situational constraints distinct. Useful change tags include `DISPOSITION`, `KNOWLEDGE`, `RELATIONSHIP`, `CONTEXT`, `ROLE`, `RESOURCE`, `REVEALED_NOT_NEW` and `UNRESOLVED`. A new disclosure does not itself prove a new personality.

Each behavioral rule has support and counterevidence, applicability conditions, an alternative explanation and a possible falsifier. Use `OBSERVED` for an attested instance, `CANDIDATE_POLICY` for a supported but untested pattern, and `PROMOTED_POLICY` only after actual validation. A description compatible with every possible action is not a useful predictive rule.

Test whether an interpretation survives ordinary-life scenes, different interlocutors and changed incentives. Distinguish willingness from capacity and self-description from conduct. Negative evidence requires a genuine opportunity; a source that never tests a preference does not establish its absence.

Source-supported romantic psychology is a legitimate subject, with rival explanations and directed asymmetry retained. A relationship label, genre convention or analyst preference does not establish reciprocal attachment, a future pairing or private intimate preferences. The specification prescribes no preferred ending, partner or diagnostic label.

## 4. Japanese written and performed voice

Generate dialogue through appraisal → objective → speech act → relationship filter → register → wording. Preserve attested linguistic patterns separately from plausible but unattested phrasing. Evaluate whether the character would choose that speech act before evaluating how closely the wording resembles a familiar line.

Written voice requires verified Japanese textual anchors with speaker, recipient, situation and disclosure boundary. Internal narration, inner speech and spoken dialogue remain separate. A translation-only witness supports analysis of that translation; it does not validate Japanese diction. Quotations, imitation and deliberate role performance must not be mistaken for baseline speech.

Evaluate decision fidelity and surface/register fidelity separately. Catchphrases and familiar sentence endings cannot compensate for the wrong motive, conversational purpose or relationship stance. Variation across ordinary conversation, conflict, privacy and public presentation matters more than a flat list of verbal tics.

Performed voice becomes available only through later verified anime auditory/AV observation. Breath, timing, pitch, accent, vocal tension, overlap and silence are not derivable from prose punctuation. Exact wording uses the verified Japanese text layer; exact timing requires adequate measurement. Distinguish the observed performance from an inference about emotion or intention, and do not identify performers by ear.

## 5. Literary portraits and model readiness

Monograph qualification belongs to the character-state ledger. Review every character with differentiated evidence, including supporting characters and adults, no later than specialist readiness and after material revisions. A fixed lead roster, popularity or appearance count cannot decide eligibility.

Use `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE` and `REASSESS_AFTER_REVISION` with source-grounded reasons, major gaps, next review trigger and a real portrait path only when one exists. No qualification or rejection is asserted at bootstrap. Qualified characters create portrait-production obligations; that layer cannot be called complete while obligations remain.

A portrait at `characters/<subject>/MAKEINE_<SUBJECT>_<STREAM>_<BOUNDARY>_CHARACTER_MONOGRAPH.md` must independently satisfy all fourteen responsibilities in initiation §5.5.1: identity and circumstances, personal history, psychology, cognition, behavior, communication, directed relationships, ordinary life, source-supported romantic psychology, capabilities and limits, development, conditional operational profile, uncertainty and traceability. Unknown dimensions remain explicitly unknown. Links verify the account rather than carrying it.

Accept self-containment and source fidelity separately. A portrait's compact operational profile does not establish that a reconstruction model exists, has passed tests or has earned a grade. Conversely, a tested conditional model does not replace the independently readable literary portrait.

Model readiness is use- and boundary-specific. Record available evidence, unsupported contexts/channels, confidence limits and the next meaningful test. Use the architecture's `reconstruction/MAKEINE_<SUBJECT>_<BOUNDARY>_<ROLE>.md` naming contract only for real model or validation work. Do not create empty models or placeholder readiness decisions. Novel monograph completion is not a universal prerequisite for the separately gated anime phase.

## 6. Tests, distance and uncertainty

| Distance | Meaning and permitted claim |
| --- | --- |
| `D0` | Attested situation; retrieval or reconstruction, not independent prediction |
| `D1` | Close variation of an observed situation |
| `D2` | New situation within the same world and developmental boundary |
| `D3` | Cross-scenario, altered-world or other material counterfactual |

At greater distance, declare the changed conditions and reduce unsupported certainty. A D3 scenario specifies age/time, resources, institutions, interlocutor familiarity and altered biography as assumptions. It cannot invent intervening maturation, healed vulnerabilities or relationship history and then treat them as source-grounded character facts. Abstain or give bounded alternatives when the scenario requires unsupported knowledge or an untested priority conflict.

For a genuine prospective test, freeze the model/rules, prediction, credible alternatives, confidence, distance, diagnostic criteria and actual exposure boundary before observing the test. Preserve that freeze and adjudicate separately. Known outcomes are retrospective fit. A fresh context is useful only when its actual exposure and authorized source horizon support the claimed independence; no later unit is admitted merely to manufacture a test.

Validation uses independent critical assessment and, where actually available, held-out source evidence. Include ordinary-life controls, interlocutor substitutions, one-condition perturbations, misleading genre or personality stereotypes, decoy responses, negative controls and voice falsification. Compare against simple baselines when meaningful; a fluent or plausible response alone proves little.

Record each outcome as `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED` or `UNRESOLVED`, with evidence and implications. Qualitative confidence such as HIGH, MODERATE, LOW or OPEN describes support; it is distinct from the assessed likelihood of a particular future choice. Do not invent percentages, calibration or performance statistics.

An independent model audit may conclude `PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW` or `INSUFFICIENT_EVIDENCE` for its declared use and boundary. Series agents do not self-assign global A–E reconstruction capability or scenario grades; the designated evaluator owns those outputs.

## 7. Revision, handoff and synthetic-output boundary

Preserve the model's evidence basis, rule revisions, frozen predictions, test records and counterexamples. A failed test can reveal a wrong rule, a missing state variable, a source-attribution error or a non-diagnostic situation; distinguish these possibilities before rewriting the character account.

Return genuine source corrections through the claim and evidence ledgers, then identify affected portraits, models and specialist work. Generated counterfactuals never travel backward into those ledgers as primary evidence. Later anime comparison may motivate a source-checked retrospective novel revision, but cannot silently overwrite the frozen novel-only boundary or retroactively validate a prospective forecast.

Each handoff carries exact source/temporal scope, actual capability and exposure limits, immutable evidence reference, accepted versus candidate rules, independent test history, known failure modes and permitted use. Preserve earlier-boundary portraits and model versions through attributable revision or explicit supersession. Clear separation between literary understanding, conditional modeling and demonstrated validation remains a completion requirement throughout.
