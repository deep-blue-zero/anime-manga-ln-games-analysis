---
title: "Genshin Impact: character and reconstruction contract"
artifact_id: GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT
artifact_type: project_character_and_reconstruction_contract
series: GENSHIN
version: "1.0"
generation: SERIES_INITIAL
status: canonical
scope: "Rules, qualification record and test classes of the series character mission; Furina V1 is listed, not governed"
authority_scope: source_bounded_initial_design_only
source_boundary: "No source accepted or admitted at series level; Furina V1 locked at 7.0.0; a later 7.2.0 extraction is reported only"
canonical_home: "series/genshin-impact/00 Frameworks and Methods/GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md"
created: 2026-12-31
last_updated: 2026-12-31
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Genshin Impact: character and reconstruction contract

## 1. The character mission

The character mission is one of the project's two primary missions. It does not wait until the whole story has been read. It does need a [horizon](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#61-two-kinds-of-deliverable) with accepted source, resolved identities for the lines it uses, whole scenes, and an account of every surface.

Three products stay separate.

- A **character study or monograph** is literary analysis.
- An **operational model** is a tool derived from accepted analysis. It never originates an interpretation.
- A **validation record** is an independent account of what was tested and what the testers already knew.

None of them is canon, none is evidence for another, and none claims that the story has been read.

This contract follows the [generic reconstruction method](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) and works with the [series architecture](GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md), which defines roles, reconciliation and gates.

## 2. Risks particular to this game

| Risk | Control |
|---|---|
| Furina's categories become the pattern for everyone | Categories developed for Furina stay with Furina V1. A new study finds its own in its own evidence |
| Profile lines written for the player are taken as the person's usual manner | Profile speech is recorded as its own context, with any unlock condition |
| An event version, outfit or game mode is merged with the person in the main story | Continuity is a claim that needs evidence |
| A person is judged by quests in which they are the featured guest | Scenes from other people's quests are screened too, and the balance of crisis and ordinary scenes is reported |

The method's rules on scenes stored twice, `GlobalDialog` and unconfirmed ties ([Section 3](GENSHIN_SERIES_ANALYTICAL_METHOD.md#3-three-rules-that-hold-for-every-reading)), hangout endings ([Section 4](GENSHIN_SERIES_ANALYTICAL_METHOD.md#4-the-story-reading-unit)) and absence ([Section 9](GENSHIN_SERIES_ANALYTICAL_METHOD.md#9-judging-evidence)) apply to studies too.

## 3. The Traveler and Paimon

This is a starting description, to be verified in native data.

**The Traveler** is the player character. Four things are kept apart.

| What the game shows | What it can support |
|---|---|
| What every route shares: words and acts that occur whatever the player chooses | A statement about the Traveler |
| What the player chooses | A statement about the range of options offered, not about the person who picked one |
| What others say about the Traveler | A statement about how that speaker sees the Traveler |
| What the game imposes: being present, accepting a quest, winning a fight in order to continue | A statement about the design. It supports a disposition only if the story itself treats the act as the Traveler's decision |

Whether options differ in meaning or only in tone is decided by comparing all of them with their responses.

**Paimon** has her own identity row and is not treated as part of the player character. She often speaks for the player character. Such a line is evidence about Paimon, and about how the game gives the Traveler a voice. It is not evidence of what the Traveler thinks, unless the Traveler's own fixed words or acts confirm it. A study of either one states how lines spoken by Paimon in the Traveler's name were handled.

## 4. Bounded studies

A bounded study analyzes one person, or how one person treats another, with knowledge of the whole of a fixed horizon.

### 4.1 Before it starts

| Condition | Test |
|---|---|
| Source | A context set for the person is `ACCEPTED` for the horizon. The source agent prepares it. A source reviewer with no other part in the study accepts it under the [register, Section 6.2](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#62-the-tests), and records the result, scope and gaps in its Section 5.2. A relationship study needs a set for each person, except where the register's rule on pairs applies |
| Identity | Each line used has a decided speaker. The share of unresolved lines that the question can bear is fixed by the critical reviewer **before** screening. If it is exceeded, the study stops |
| Withheld containers, and containers that support no claim | They are not used as evidence, and withheld ones are not quoted. The study says whether the lines lost with them could change its thesis |
| Authorization | The owner has [admitted the scope](GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#9-authorizing-work), naming the person, horizon and surfaces |
| Independence | A principal, a separate screener and a separate critical reviewer |

**Is it really a study?** If the scenes selected for full reading make up most units of a connected arc, or if the work would produce one record for each unit in sequence, it is a story reading and is authorized as one. The size of the context set does not decide this; the selection does. The critical reviewer decides this once the selection is fixed and before a thesis is drafted.

### 4.2 Screening

1. The screener receives the identity rows and the list of surfaces, but no thesis and no list of important scenes.
2. The screener goes through every surface and marks what each occurrence could show: ordinary conduct, choice under pressure, treatment of a named person, speech, self-description, reports by others, or nothing.
3. The selection is fixed before the principal drafts a thesis. Later additions are allowed if dated and explained.
4. The reviewer samples the **excluded** material, including every surface from which nothing was used.
5. Number of lines, popularity, playable status and existing analysis never rank a surface.

### 4.3 Coverage and exposure record

This is a section of the study. It has one row for each surface listed in the [register, Section 5.1](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#51-series-coverage-by-surface). The person's own story quests and those of other people get separate rows, and one more row covers what others report about the person.

| Field | Content |
|---|---|
| Inventory | Count, and how it was obtained. A search for a name is not a census |
| Mark | As accepted for the context set, with its line counts |
| Screened, used, excluded | By whom and when; scenes used; scenes excluded, with the reason |
| Condition | Unlock, prerequisite, ending, event window |
| Contexts | Ordinary or crisis, public or private, and with whom |
| Opportunity | Whether this surface could have shown the trait in question |
| Channel | Text, still, machine audio, listening, runtime |

For each participant the record states knowledge of the story (none, up to the horizon, or beyond it), earlier analysis seen, with Furina V1 named if it was read, and prior knowledge of the game, which is `CANNOT_BE_EXCLUDED` unless shown otherwise. The study ends with the [transaction record](GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#transaction-record).

**Front matter** carries `reading_stance: FOCUSED_RETROSPECTIVE`, the accepted scope, and the owner's instruction that authorized the study. The repository check does not recognize a character study as a sequential reading and will not test its authorization.

**Opening lines.** Every study, monograph and model written under this contract opens with one line on main-story coverage: whether the main-story scenes of this person were read, were partly available or were not available, with the number of containers that could not be searched. A study adds: "This study was written with knowledge of everything in its horizon and selected its scenes for their bearing on one person; it is not a sequential reading, and the story units it uses are not counted as read."

### 4.4 Relationships

The study of a relationship takes one direction at a time. How A treats B rests on A's own words and acts toward B, seen against how A treats others, and so on more than their shared scenes. Neither direction is filled in from the other. Knowledge, dependence, power, trust, disclosure, conflict, affection or care, what each expects of the other, and forms of address are described separately, because one can change while another does not. Others are added when the evidence calls for them.

### 4.5 Claims about change

A claim that someone changed needs three things:

1. both occasions were read;
2. the order between them rests on something other than `STORAGE_ORDER` or `UNKNOWN`; and
3. the main-story sequences between them that are missing are listed.

While a missing sequence could explain the difference, the claim stays `OPEN`. An account of how a person develops across a horizon needs every main-story sequence of that person in the horizon. An occurrence marked `UNPLACED` supports no claim about change. An unlock level is a condition and not a time: a warmer line behind a higher level does not show that the person became warmer later.

### 4.6 Acceptance

The integrator, who is not the study's principal, accepts a study when all of these hold, posts its ledger rows and updates the qualification record and the state table:

1. the coverage and transaction records are complete, and exclusions were sampled;
2. the reviewer returned to the source for the decisive scenes and for at least one contrary case;
3. each claim about a trait rests on varied situations and names its strongest rival;
4. ordinary conduct is covered, or its absence is explained;
5. for a relationship, each direction rests on that person's own conduct;
6. speech claims name the language, and claims about performance name an inspected channel;
7. the prose check of [handoff Section 15.6](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#15-named-subjects-and-referential-clarity-in-analytical-prose) is recorded;
8. if the study is the person's portrait, the two reviews in Section 5 are recorded separately; and
9. ledger rows carry the study's ID and horizon, so that they can be kept from story readers.

### 4.7 What a study may not claim

- that a story unit, act or release has been read;
- that anything was predicted;
- how the person develops after the horizon, or a final character;
- what happened in a missing scene, on the strength of a profile or item text;
- importance or frequency in the whole game;
- a capability grade, a registry entry or a validated model.

## 5. Qualification and monographs

A person qualifies for a monograph when accepted evidence supports a portrait that could not be mistaken for someone else's: converging evidence, real variation between situations or partners, and cases that limit the picture. Prominence, playable status and number of lines do not decide it. An unnamed role does not qualify until it is shown to be one person.

Every person who is assessed is recorded with one outcome from the [monograph standard](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard): `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE` or `REASSESS_AFTER_REVISION`. `COMPLETE_AT_BOUNDARY` needs two separate reviews. *Self-containment* asks whether a reader with only this document obtains a faithful portrait. *Fidelity* asks whether the portrait is true to the source, checked at decisive scenes, contrary cases and earlier states. A person who qualifies is owed a monograph, though it need not come before a model. The obligation stays in the record until it is met or the evidence changes.

**Qualification record**

| Person | Boundary | Portrait | Self-containment review | Fidelity review | Outcome | Reassess when |
|---|---|---|---|---|---|---|
| Furina | Furina V1, game version 7.0.0 | [Monograph](../05%20Character%20Monographs/GENSHIN_FURINA_CHARACTER_MONOGRAPH.md), current for its boundary | Not recorded | Not recorded | None recorded | The monograph is generally revised, or a V1 trigger condition for a new generation is met |

The two reviews were introduced after V1 was completed. They are owed only if the monograph is generally revised. V1's [completion audit](../08%20Audits%20and%20Manifests/GENSHIN_FURINA_CONTINUOUS_PASS_COMPLETION_AUDIT.md) names no independent reviewer and does not stand in for them.

**No other person has been assessed.** Their absence from this table says nothing about whether they qualify.

## 6. Operational models

A model answers one question: given what has been accepted about a person in a stated condition and period, what would that person be expected to do or say, and when should the model decline to answer?

1. New findings enter a study, the ledger or a portrait first. The model follows.
2. A model names its version, its horizon, the state of the person it describes, and the accepted documents it derives from.
3. It has the type `character_reconstruction_model` and uses the thirteen headings of the [editorial standard](../../../governance/analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md).
4. Each rule has a stable ID and states: when it applies, what triggers it, how the person appraises the situation, the expected behavior, exceptions, evidence and alternatives, what would count against it, and its status.
5. A rule is `OBSERVED` (one occasion or context), `CANDIDATE_POLICY` (recurring or explicitly stated, not tested) or `PROMOTED_POLICY` (recurring, and it survived a test).
6. A prediction states its distance from the evidence, from D0 (the source shows this situation) to D3 (another setting or a counterfactual).
7. The model says when it abstains. A refusal to answer where the evidence is sufficient is a failure too.
8. Expected speech is written register, in a named language. It is not voice.

### 6.1 The model inside Furina V1

Furina V1 contains a behavioral model, but as part of the monograph.

The fifteen situations in monograph Section 30 and the scenario table in Appendix B have the outcome class `NO_GROUND_TRUTH`: the source contains no answer to compare them with. V1's phrase "speech-model text readiness: READY at source layer" means that enough text was available to describe speech. It does not mean that a speech model was built or tested.

A separate Furina model would be `11 Character Mission/GENSHIN_CHARACTER_FURINA_<horizon>_MODEL.md`. It would need its own owner instruction, normally under the [multi-agent reconstruction protocol](../../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md).

## 7. Tests

A result always names its class. "Tested" without a class is not used.

| Class | What was done | Outcome exposure |
|---|---|---|
| Integrity check | IDs, counts and links were verified mechanically | Not applicable |
| Constraint probe | A reader checked that the model contains the limit a scenario needs. No answer was generated | `NO_GROUND_TRUTH` |
| Generated-answer probe | A separate respondent answered from the model alone, and a separate judge assessed the answer | `NO_GROUND_TRUTH` |
| Retrospective encounter | The model was compared with a scene its author knew | `SOURCE_KNOWN_RETROSPECTIVE` |
| Masked encounter | The respondent had not seen the outcome, but the model was built with it | `MASKED` |
| Withheld encounter | A whole scene was kept from the model, its authors and the respondent by a recorded design | `HELD_OUT` |
| Prospective prediction | The answer was frozen before anyone on the run, including the people who test the source, had read the material | `PROSPECTIVE` |

Only the last two give any evidence of prediction. Exposure facts, controls, judging and reporting follow [Section 10 of the reconstruction protocol](../../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#10-independent-review-and-reconstruction-testing). Comparisons with a source outcome end as `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED` or `UNRESOLVED`. A result belongs to the model version tested.

**No test of any class has been run on any model of any person in this project.**

## 8. What this contract does not do

It assigns no capability grade and edits no registry. Discovery and grading of characters belong to separate repository roles ([characters README](../../../characters/README.md)). The repository already holds an evaluator's record for Furina based on her monograph. Whether it is current is read from the repository's own tool.

## 9. History

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | Contract created. Furina V1 recorded as an existing portrait; nothing in V1 changed |
