---
title: "Honkai: Star Rail — Character and reconstruction contract"
artifact_id: HSR_RECONSTRUCTION_CONTRACT
artifact_type: character_reconstruction_design
series: honkai-star-rail
version: "1.1"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Character mission: bounded studies, monographs, operational models and their evaluation"
authority_scope: source_bounded_initial_design_only
source_boundary: "Historical target-projection metadata, plus an unverified report of a later 4.7.0 extraction; native source lock unbound; no narrative or AV inspection and no admitted units"
canonical_home: series/honkai-star-rail/HSR_RECONSTRUCTION_CONTRACT.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Honkai: Star Rail — character and reconstruction contract

This contract governs the [character mission](HSR_SYNTHESIS_ARCHITECTURE.md#two-missions). It needs an accepted context set at a stated [horizon](HSR_SOURCE_AND_INTAKE.md#acceptance-tests): identities resolved for the occurrences used, scenes whole and every surface accounted for.

Three products stay separate. A character study or monograph is literary analysis. An operational model is a derived use of accepted analysis and never originates an interpretation. A validation record is an independent account of what was tested and under what exposure. None of them is a new canon, evidence for another, a claim that the story has been read, or an automatic purpose of a character-oriented source bundle. The historical target-profile label `PARTIAL` and its line counts are ingestion metadata. This project's state is **NOT_ASSESSED**; no evidence dossier, operational model, simulation, capability grade or subject readiness finding exists.

Adapt the [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md). Source evidence must first resolve the identities, the whole scenes and the contexts within the horizon a study or model covers; source counts cannot satisfy that gate. A form-family identity crosswalk and separate character/relationship/epistemic states are mandatory from the first admitted unit. Claims about change follow the [architecture's rule](HSR_SYNTHESIS_ARCHITECTURE.md#claims-about-change). The targeted relationship projection remains a retrieval lead; a directional relationship synthesis needs independently inspected contributions from both participants and the relevant story horizon. Profile/voice-text coverage cannot close mission or visitor gaps. A form-specific model may never borrow another form’s biography or register merely because both share a family key.

## Bounded character and relationship studies

A bounded study is a literary analysis of one person, or of one directed pair, over a fixed horizon. A pair study uses the [context sets for a pair](HSR_SOURCE_AND_INTAKE.md#acceptance-tests). Where forms are separate subjects, "person" here means one form.

### Before a study starts

| Condition | Test |
|---|---|
| Horizon | Release, regions and languages are named, and whether the horizon is the whole release or a stated point. |
| Accepted scenes | The source agent prepares the context set. A source reviewer with no other part in the study repeats the [tests for a context set](HSR_SOURCE_AND_INTAKE.md#acceptance-tests) and accepts it for that scope. The result, the scope and the missing, withheld and unplaced scenes stand in the set's row in the [source register](HSR_SOURCE_AND_INTAKE.md#lock-coverage-and-source-delta-contracts). An existing collection, such as the March 7th and Dan Heng projections, or a bound release is not an accepted set by itself |
| Identity | Each occurrence used has a decision in the crosswalk. The share of unresolved speakers the study can bear is fixed before screening. If it is exceeded, the study stops. A speaker the game presents as hidden, compound or generic is resolved as that |
| Whole scenes | Decisive conduct is read in its complete scene, with options and conditions, never as extracted lines |
| Authorization | Before any screening, the lock is OPEN and an owner instruction names the subject, horizon and surfaces. The validator does not check this for a study, so the front matter names the instruction and the accepted scope |
| Independence | A principal, an independent screener and a critical reviewer work in separate contexts. The principal posts the study's rows. The reviewer, not the principal, records acceptance |

If a study would read most units of a continuous arc in full, or would produce one record per unit in sequence, it is a story reading and is authorized as one. The test counts the scenes selected for full reading, not the size of the context set.

### Screening and coverage record

The screener receives the crosswalk and the surface inventory, not a thesis or a list of important scenes, and marks what each occurrence could show: ordinary conduct, choice under pressure, treatment of a named person, speech, self-description, other people's reports, or nothing. The selection is fixed before the principal drafts a thesis; later additions are dated and explained. The reviewer samples the excluded material, including every surface from which nothing was used.

The coverage record is a section of the study, with one row for each surface of the [entrypoint's list](CURRENT_STATE_AND_CORPUS_MAP.md#story-coverage-by-surface) and one for other people's reports.

| Field | Content |
|---|---|
| Inventory and basis | Count and how it was obtained, with the keys and forms searched. A name match is not a census |
| Reached and not reached | The surface's mark in the context set, and the reason for each shortfall: missing text or join, unresolved speaker, unreachable branch, unreleased, unplaced, not extracted |
| Screened, used, excluded | By whom and when; scenes used; scenes excluded with the reason |
| Condition | Form, archive unlock, mission progress, route, option or event window |
| Contexts | Ordinary, crisis, public or private, and with whom |
| Opportunity | Whether the surface *could* have shown the trait in question |
| Channel | Text, still image, machine audio, listening or runtime viewing |

Line count, popularity and an existing dossier never rank a surface. Absence is a finding only where the opportunity was present and screened.

### Exposure

For each participant the study records story knowledge (none before this study, to the horizon, or beyond it), prior analysis seen, and latent knowledge of the title, which defaults to `CANNOT_BE_EXCLUDED`. Its front matter carries `reading_stance: FOCUSED_RETROSPECTIVE`, and it opens with two statements:

> This study was written with knowledge of everything in its horizon and selected its scenes for their bearing on one person; it is not a sequential reading, and the story units it uses are not counted as read.
>
> Main-story scenes of this person: [read / partly available / not available]. Scenes or steps that could not be searched: [count].

A monograph or model built on the study opens with the second statement, at its own boundary. No setting makes a focused study prospective, because its selection depends on knowing where the person appears.

### Hazards of this title

| Hazard | Control |
|---|---|
| A form family read as one person, or as unrelated people | Each form is its own subject until the [identity crosswalk](HSR_IDENTITY_CROSSWALK.md) records a relation |
| March 7th and Dan Heng read through the paired projection | The projection chose scenes because both appear. Each direction needs that person's own scenes from an independent screen of all surfaces, including scenes without the other |
| Local English and mirror Chinese or Japanese treated as equal witnesses | Name the witness and its provenance with every quotation. A claim about speech carries `mirror anchor` until [`HSR-3`](HSR_SOURCE_AND_INTAKE.md#source-tasks) has passed for its source class. A habit found in the English alone is a localization finding |
| Archive and voice text outweighing missions while timeline dialogue is missing | State which mission scenes are missing for this person. An archive entry is a statement by its narrator or speaker, made visible at an unlock. It is not conduct |
| Companion missions, messages and visitors weighted by volume | Report occasions and opportunities, not lines |

The player character follows the rule in the [identity crosswalk](HSR_IDENTITY_CROSSWALK.md).

### Acceptance

A study is accepted at its stated horizon when:

1. the coverage record and the opening statements are complete, and the reviewer has sampled the exclusions;
2. the reviewer returned to the source for the decisive scenes and at least one adverse case;
3. each trait claim rests on varied occasions and names its strongest rival;
4. ordinary conduct is covered, or its absence is explained;
5. in a pair, each direction rests on that person's own conduct;
6. speech claims name the language witness, and performance claims name an inspected channel;
7. the editorial check of [handoff §15.6](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#156-editorial-verification-before-semantic-acceptance-authority-promotion-or-integration) is recorded;
8. its state and claim rows carry the study's ID and horizon; and
9. it ends with the [transaction record](HSR_SYNTHESIS_ARCHITECTURE.md#reading-a-causal-block-with-independent-analysts) a block reading carries: each participant's assignment, source inspected and exposure, and each material finding with its locators and the decision to adopt, qualify, reject or leave it open.

### What a study may not claim

A study does not claim that a story unit, arc or release has been read; that anything was predicted; development beyond the horizon or a final character; absence of a trait on a surface nobody screened; what happened in a missing scene, on the strength of a profile or archive entry; importance or frequency across the title; a quality of performance from text or acoustic measurement; or a capability grade. A later prospective reader of the same horizon does not see the study or its rows.

## Evidence, model and monograph are separate

A dossier is an index of evidence. It is neither the portrait nor the model. It serves one subject and state, routes directly to full readings and native locators, and covers the evidence, ordinary-life and opportunity duties of the [generic method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md#ii-evidence), with contradictions and uncertainty explicit. No diagnostic or universal psychological label is inferred from a normalized data field.

An operational model formalizes only the supported state and use conditions, and abstains outside them. A literary monograph integrates development, form and meaning; it does not certify operational accuracy. It is one person's self-contained portrait at one boundary. The [architecture](HSR_SYNTHESIS_ARCHITECTURE.md#2-homes-and-initialization) names each home. Do not create empty per-character folders now.

## Operational model contract

A future model must be more than a personality summary. It names its exact source and valid state, separates relatively stable dispositions from developmental state, current knowledge, relationship context and temporary conditions, and expresses conditional rules: given this situation and information, these goals or appraisals make this response plausible; these exceptions, rival motives and falsifying observations limit the rule. Every rule routes to specific evidence and counterevidence. Preserve the evidence's original scope instead of treating a repeated phrase as a universal law.

The [generic method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md#iii-model-structure) governs the rest: decision kept apart from expression (§10), the status of each rule and its distance from the evidence (§§10 and 11), and freezing, adjudication and a simpler baseline for tests (§§14 to 18). Three points are specific to this project. A speech rule carries native examples and never imitates an adaptation's uninspected performance. The model abstains outside supported identity, time, knowledge, relationship, continuity or modality. And testing a revised model on the answer that motivated its revision is retrospective consistency, not fresh confirmation.

The model is a readable document. It follows the thirteen headings of the [editorial standard](../../governance/analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md), or its shorter outline where coverage is limited. Interpretation is accepted in the study, monograph or claims register first, and the model follows. A structured package such as JSON is compiled from the readable model only when a consumer needs one. It keeps the same rule IDs and adds nothing. No model or prediction is created by defining this contract.

## Evaluation and synthetic boundary

Before model construction, the independent evaluator controls a held-out split by source/context with identity and state boundaries, leakage audit and exposure log. Preserve complete evaluation answers outside the model's construction packet. Test ordinary conduct as well as crises, register/addressee shifts, motive conflicts, counterexamples, historical-state selection and impossible-information temptations. Record qualitative failure and coverage limits; do not invent precision percentages from intuition.

Material already consumed in construction may support `RETROSPECTIVE_CONSISTENCY_TEST` only. It cannot be renamed held-out validation. If genuinely independent contexts are unavailable, record the evaluation gap and retain provisional or unusable scope. A separate session does not itself erase source exposure.

Generated dialogue, predicted scenarios and simulations are labeled synthetic and kept outside source evidence and literary observation stores. They cannot train later literary claims or validate themselves. A model revision follows actual new evidence, with changed states and affected tests named; new source release alone does not advance reconstruction-current. Only the designated evaluator writes capability grades in its governed registry. This project never assigns a tier or edits global character/reconstruction discovery outputs. Its studies and models are leads for the discovery and evaluation roles, which act on their own.

### What a test can show

Every result names the model version tested and records the three exposure facts of [MACRP §10.3](../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#103-exposure), which defines the classes. The label `RETROSPECTIVE_CONSISTENCY_TEST` above means the class `SOURCE_KNOWN_RETROSPECTIVE`. A check that the model contains a needed limit is `NO_GROUND_TRUTH` and never a prediction result. An integrity check of IDs, counts and joins is not a test of the model.

In this title one scene exists in several languages, and forms may share lines. A scene is not withheld if any language version of it, or the same text under another form, was read while the model was built. Needless abstention is a failure as well as unjustified certainty. Changing a rule because of a result makes that result retrospective for the new version.

## Readiness record contract

### Qualification record

**Row unit:** one assessed person at one boundary, under [initiation policy §5.5.1](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard). Fields: identity and crosswalk row; source and state boundary; outcome (`QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE` or `REASSESS_AFTER_REVISION`); rationale with the largest gaps; next review trigger; study, monograph and model paths once they exist; results of the self-containment and fidelity reviews, recorded separately. Anyone for whom the ledgers hold differentiated evidence is considered, including supporting participants and people seen in one concentrated sequence. The self-containment review asks what a reader can learn from the portrait alone; the fidelity review checks it against diagnostic sources, counterexamples and earlier states.

Current qualification rows: **none**. No person has been assessed.

### Readiness row

**Row unit:** one named subject and source/state boundary after appropriate evidence exists. Fields: identity/crosswalk; continuity, form, unlock and valid period; admitted source lock; evidence coverage by domain/context/relationship, using the fields of the coverage record; missing versus negative evidence; contradictions; dossier/model routes; held-out membership/exposure record; evaluator, test class and model version tested; failure/abstention limits; independent assessment disposition; predecessor; next operation. Update only when inspected evidence, a corrected join or independent evaluation materially changes scope; preserve previous decisions.

Current readiness rows: **none**. All modeling and testing here is a future design, not an executed analysis.

## Document history

- 2026-12-31, version 1.1: widened from the reconstruction design to the whole character mission. Narrowed on purpose: "identity, narrative foundation and contexts" now means the identities, whole scenes and contexts within the horizon of the study or model; the sentence that a main-story foundation must come "before target-focused retrieval can justify longitudinal claims" is replaced by the rule for claims about change; and readiness is blocked by named gaps, not by an unscoped "narrative foundation". Shortened: the lists for dossiers, expression, confidence and prediction tests, which restated the generic method's Parts II, III and V. The file name and `artifact_id` are unchanged, and `RETROSPECTIVE_CONSISTENCY_TEST` stays valid. No study, model or assessment existed to migrate.
