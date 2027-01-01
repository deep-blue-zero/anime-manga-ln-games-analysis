---
title: "Silver Palace, character and reconstruction contract"
artifact_id: SVP_CHARACTER_AND_RECONSTRUCTION_CONTRACT
artifact_type: character_and_reconstruction_contract
series: silver-palace
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Character mission: studies, qualification, monographs, models and tests"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only, with partial text; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/silver-palace/SVP_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Silver Palace, character and reconstruction contract

## 1. The mission and its limit

This contract governs the character mission described in the [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It does not wait for the story mission.

Its limit is specific to this source. A person is known here through lines that have both text and a speaker. Which lines have both may depend on the extraction and not on the person. Someone may look laconic because their lines lack text, or kind because the harsh scene was not matched. **Every finding about a person therefore says what share of that person's found material was usable, and what the unusable part could change.**

A **study or monograph** is literary analysis, an **operational model** a derived set of conditional expectations, and a **validation record** a report of what was tested. None reports story coverage, and none is canon. No person has been assessed, and none has priority, whatever the roster says.

## 2. Who can be studied

A person becomes eligible when the [context set](SVP_SOURCE_AND_INTAKE.md#admission-test) is `ACCEPTED`, the occurrences to be used are `RESOLVED` in the [identity crosswalk](SVP_IDENTITY_CROSSWALK.md), and the largest share of unresolved or textless lines the study will accept has been fixed before screening. The study then asks whether those lines, and the scenes withheld from the set, would overturn its thesis if they were adverse. If they might, it stops or narrows its question.

The source agent prepares the set. A source reviewer with no other part in the study accepts it by the [test for context sets](SVP_SOURCE_AND_INTAKE.md#admission-test) and records the result, scope and gaps in section 5 of that register. An existing collection, an accepted scope or a release lock is not an accepted set by itself.

A **template slot** is not a person and gets no study, portrait, model or registry lead. People without a playable role qualify on the same terms as anyone else.

## 3. Bounded study

A bounded study examines one person, or one pair with each direction apart, across a fixed horizon: the whole bound release or a stated point in the story, within a named list of accepted scopes.

**Permission.** The lock is OPEN, and the owner's instruction names the subject, the scopes and the surfaces. The study's front matter names that instruction and the accepted scopes, because the validator does not recognize a study as a reading. A principal, an independent screener and a critical reviewer work in separate contexts. If the scenes selected for full reading are most of a continuous stretch, or if the study would write one record per unit in order, it is a story reading and must be authorized as one.

**Attribution comes before selection.** The screener first goes through the whole context set and settles, or leaves open, each line's speaker and text status. Only then are occurrences marked for what they could show: ordinary conduct, choice under pressure, treatment of a named person, conduct beyond or below what a role requires, speech, self-description, another's report, or nothing. The selection is fixed before the principal drafts a thesis. Decisive conduct is read in its complete scene, with every option. Lines gathered by speaker are an index and never the evidence.

### Coverage record

One row for each source class in the horizon.

| Field | Content |
|---|---|
| Reach | `SEARCHED`, `SEARCHED_IN_PART` with the number of scenes whose text is missing, `ABSENT` or `NOT_EXTRACTED`; keys, labels and slots used |
| Found and usable | Lines attributed to the person, and those with text in each language used; lines that may be theirs; mentions; scenes where they are present but silent |
| Not usable | Lines without text; lines in slots or with unresolved speakers; withheld scenes. Each as a count and as a share |
| Pattern of the misses | Whether they cluster in one kind of scene, one recipient or one branch |
| Settings and occasion | Ordinary, at work, in crisis, public, private; with whom; whether the material could have shown the trait in question |
| Channel | Text, image, listening, recorded play |

If the person's lines to one recipient are mostly missing, the study says nothing about that relationship.

### What the study asks

- **Ordinary life.** What the person does when little is at stake and nobody instructs them. If the usable scenes contain none, this side is unknown.
- **Work and institutions.** What the role required and what the person added, softened, delayed or refused.
- **Relationships.** Each direction rests on that person's own conduct. One usable side gives a study of one side.
- **Speech.** Address, register, directness, humour and evasion by recipient, in the anchor language, with the number of lines examined. Brevity and silence need scenes with no missing line.

<a id="change"></a>

- **Change.** Both occasions read, an order between them that rests on more than `STORAGE_ORDER` or `UNKNOWN`, and a list of the missing main-story sequences between them. While one of those could explain the difference, the claim stays `OPEN`, which will be common here. An account of development needs every main-story sequence of that person in the horizon. An `UNPLACED` occurrence is never used for order or change, and an unlock or trust level is a condition, not a time.

### Opening and exposure

A study, monograph or model opens with one line: how many main-story scenes of this person were read, partly available or not available, and how many scenes could not be searched. A study also carries `reading_stance: FOCUSED_RETROSPECTIVE` and says:

> This study covers [person] in [scopes] of release [alias]. It was written with knowledge of its whole horizon. Of the lines found for this person, [n] had text and a resolved speaker, and [m] did not. It does not describe the person in the rest of the game, and it adds nothing to story coverage.

Each participant records story knowledge, earlier analysis seen and latent knowledge of the game, which is `CANNOT_BE_EXCLUDED` by default.

### Acceptance

The critical reviewer, not the principal, records acceptance. The principal then posts the study's rows and updates the state table of the entrypoint.

1. The coverage record is complete, and the reviewer has sampled excluded and unresolved material.
2. The reviewer has read the decisive scenes and at least one adverse case in the source.
3. Each trait rests on varied occasions and names its strongest rival, including the rival "this is an effect of missing text". The [missing-line test](SVP_ANALYTICAL_METHOD.md) has been applied to the thesis.
4. Ordinary conduct is covered, or its absence is stated as a limit. Conduct on an option is stated with that option. A claim about performance names an inspected channel.
5. The [transaction record](SVP_SYNTHESIS_ARCHITECTURE.md#transaction-record) is attached, the handoff section 15.6 check is recorded, and the study's rows carry its ID and horizon.

**Not permitted.** The [entrypoint table](CURRENT_STATE_AND_CORPUS_MAP.md#what-may-not-be-concluded) applies in full. A study also does not infer a relationship, or its lack, from who appears together; fill a missing scene from a profile; or claim that a story unit was read, a prediction succeeded or a capability was graded.

## 4. Qualification and monographs

A person qualifies when accepted evidence supports a differentiated portrait under [initiation section 5.5.1](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard): converging evidence, variation across contexts or recipients, and constraints that exclude a generic sketch. Here the evidence must also survive the assumption that the person's missing lines are unfavourable to the portrait.

| Person (identity row) | Scopes | Outcome | Usable and unusable share | Reason and largest gap | Next review | Monograph |
|---|---|---|---|---|---|---|
| *No person has been assessed* | | | | | | |

Outcomes are `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE` and `REASSESS_AFTER_REVISION`. Not being listed means not assessed. `DEFERRED_EVIDENCE` names the gap or the export that would change it, so that missing text does not turn into a verdict about the person. Decisions are due when a scope checkpoint is accepted, and again when its gaps change. A qualified person creates an obligation to write a monograph.

A monograph covers the fourteen responsibilities of section 5.5.1 and says where the scopes give nothing. Two reviews are recorded separately: **self-containment**, whether someone with only this document could form a faithful account; and **fidelity**, whether its claims hold against the source. The title and first paragraph name the scopes.

## 5. Operational model

A model (`artifact_type: character_reconstruction_model`) is written only when a use needs one, from accepted analysis, in the form of the [editorial standard](../../governance/analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md) and with the rule status and distance scale of the [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md). New interpretation goes into a study or claim row first. Three things are specific here:

- **State selector.** Scope, route, time if known, recipient and setting are fixed before a prediction, and each rule carries its gap exposure.
- **Scarce speech.** The model may cover judgment and leave expression out.
- **It abstains by default outside its scopes.** It distinguishes "the evidence shows the person would not" from "no evidence was available". The second answer is the usual one here and is not a refusal by the character.

## 6. Tests

Classes of test, exposure facts and judging follow section 10 of the [character pass protocol](../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#103-exposure). Outcomes are those listed in [architecture section 6](SVP_SYNTHESIS_ARCHITECTURE.md#reading-roles), reported as counts with every failure. The project adds:

- A line without text can neither support nor contradict an answer. A scene used for a test must be closed at the point tested, with a settled speaker. Otherwise the outcome is `UNRESOLVED`.
- Before the first study, a custodian who writes no model decides whether the accepted material is large enough to withhold whole scenes. If it is too small, the project has no withheld test, and says so.
- The source reviewer has seen the text, takes no other part in the run or the tests except checking packets, and is named in the exposure record. Such a test is `HELD_OUT`.
- Lines that gain text through better extraction may serve as a `PROSPECTIVE` test if answers were frozen before anyone opened that extraction. They test the model against the same release and not against new story.
- Tests cover ordinary exchanges as well as crises, and questions the model should decline. Each has a comparison with a generic sketch or no model.

Generated text is labelled synthetic and never becomes evidence.

**Models:** none. **Tests:** none. **Withheld material:** none.

<a id="the-player-character"></a>

## 7. The player character

If the game has a figure whose acts or words the player selects, four things are kept apart: what every route shares, what the player chooses, what others attribute, and what the game imposes. Only the first and the last can support a statement about disposition. A selected line is evidence about the option that was offered.

Missing text makes this stricter. If one option of a choice has no text, what all routes share cannot be established for that choice, and nothing is concluded from it. If the player character fills a template slot, the line belongs to the slot unless it exists only for that figure. A relationship with the player character is studied from the other person's side first.

## 8. Handover

A finding travels between the missions only by [reconciliation](SVP_SYNTHESIS_ARCHITECTURE.md#reconciliation). When a scope's acceptance is withdrawn, or a gap closes, the studies, qualification decisions, models and tests that used it are listed and marked `STALE_PENDING_REVIEW`. The discovery agent and the evaluator own their registries. This project supplies accepted documents and leads, always with their scopes.

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | First version. No person assessed |
