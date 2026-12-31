---
title: "Arknights: Endfield, character and reconstruction contract"
artifact_id: END_CHARACTER_AND_RECONSTRUCTION_CONTRACT
artifact_type: character_and_reconstruction_contract
series: arknights-endfield
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Character mission: studies, qualification, monographs, models and tests"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/arknights-endfield/END_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Arknights: Endfield, character and reconstruction contract

## 1. The mission

This contract governs the character mission described in the [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). The mission needs an accepted horizon, with resolved identities for the occurrences used and whole scenes and threads. It does not need the whole story.

Three products stay separate, and none is canon. A **study or monograph** is literary analysis. An **operational model** is a set of conditional expectations derived from it. A **validation record** says what was tested, on which version and under which exposure.

The subjects are people in the fiction: operators and non-player characters on the same terms, and the player character under [method section 5](END_ANALYTICAL_METHOD.md#the-player-character). No person has been assessed, and none has priority. The operator index is neither a reason to begin with someone nor a way to find out who appears.

## 2. Bounded study

A bounded study is a literary analysis of one person, or of one pair with each direction apart, over a fixed and accepted horizon. Its author knows the whole horizon.

### Before it starts

- The context set is `ACCEPTED`. The source agent prepares it. A source reviewer with no other part in the study accepts it by the [tests for context sets](END_SOURCE_AND_INTAKE.md#tests) and records the result, scope and gaps in section 5 of that register. An existing collection or a release lock is not an accepted set by itself. A pair needs two sets, with the exception named there.
- The horizon is a whole bound release or a stated point in the story. An `UNPLACED` occurrence may be used, but never for a claim about order or change.
- Each occurrence used is decided in the crosswalk, including the person behind a message account. The largest share of unresolved lines the study will accept is fixed before screening. Beyond it, the study stops or narrows its question.
- The lock is OPEN, and the owner's instruction names the subject, horizon and surfaces. The study's front matter names that instruction and the accepted scope, because the validator does not recognize a study as a reading.
- A principal, an independent screener and a critical reviewer work in separate contexts.

**Reread test.** If the scenes selected for full reading are most of a continuous stretch of story, or if the study would write one record per unit in sequence, it is a story reading and must be authorized as one. The size of the context set does not count.

### Screening

1. The screener receives the crosswalk and the surface inventory, and neither a thesis nor a list of important scenes.
2. The screener opens every surface in the set and marks what each occurrence could show: ordinary conduct, choice under pressure, treatment of a named person, work beyond or below what the post requires, speech, self-description, another's report, or nothing.
3. The selection is fixed before the principal drafts a thesis. Later additions are dated and explained.
4. Decisive conduct is read in its complete scene, or in its complete thread with all branches.
5. The reviewer samples the excluded material, including every surface from which nothing was used.

Line count, popularity, rarity and an operator record never rank a surface or a person.

### Coverage record

One row for each surface: main, side, event and person-linked missions; each stored thread type; operator record, profile and archive; trust or affinity content; repeatable lines; items and environment text; other people's reports.

| Field | Content |
|---|---|
| Reach | `SEARCHED`, `SEARCHED_IN_PART` with the number of containers whose text is missing, `ABSENT` or `NOT_EXTRACTED`; keys used; lines with an unresolved speaker; withheld containers and the lines they hold |
| Screened, used, excluded | By whom and when, with reasons |
| Condition | Unlock, option path, who else could read it, time window |
| Contexts | Ordinary, at work, in crisis, public, private; with whom |
| Occasion | Whether this surface *could* have shown the trait in question |
| Channel | Text, still image, listening, recorded play |

The study decides whether withheld or unsearched material could change its thesis. An absence is a finding only where the occasion existed and was screened.

### Opening and exposure

A study, monograph or model opens with one line: how many main-story scenes of this person were read, partly available or not available, and how many containers could not be searched. A study also carries `reading_stance: FOCUSED_RETROSPECTIVE` and says:

> This study was written with knowledge of everything in its horizon and selected its scenes for their bearing on one person. It is not a sequential reading, and the story units it uses are not counted as read.

Each participant records story knowledge, earlier analysis seen, and latent knowledge of this game and of other Arknights works, which is `CANNOT_BE_EXCLUDED` by default.

### Acceptance

The critical reviewer, not the principal, records acceptance. The principal then posts the study's rows and updates the state table of the entrypoint.

1. The coverage record is complete, and the reviewer has sampled the exclusions.
2. The reviewer has returned to the source for the decisive scenes and at least one adverse case.
3. Each trait rests on varied occasions and names its strongest rival.
4. Ordinary conduct is covered, or its absence is explained. Conduct a post requires is separated from conduct the person chose.
5. Evidence from an option is stated with that option.
6. In a pair, each direction rests on that person's own conduct.
7. Claims about speech name the language, and claims about performance name an inspected channel.
8. The [transaction record](END_SYNTHESIS_ARCHITECTURE.md#transaction-record) is attached, the handoff section 15.6 check is recorded, and the study's rows carry its ID and horizon.

### What a study may not claim

That a mission, thread or release has been read; that anything was predicted; a "final" character; the content of a missing scene, on the strength of a profile or message; anything about the person from another Arknights work; importance or frequency across the title; a capability grade or a validated model.

## 3. What the evidence has to cover

**Ordinary life.** A person seen only in crises is not yet known. The study looks for initiative without instruction, humour, irritation, taste, leisure and care for things and people. A message is addressed to a particular reader and is read as conduct toward that reader.

**Work and institutions.** Rank and duty explain a great deal. The informative cases are those in which the role left a choice: an order softened, delayed, exceeded or refused; help given outside the remit; a rule applied unevenly.

**Relationships.** A toward B and B toward A are two findings. A person may write in one manner to one recipient and in another where others can read along. Neither is the "real" one until both are explained.

**Speech.** Self-reference, address, register, directness, humour and silence are recorded by recipient and setting in the anchor language. Written register is not voice.

<a id="change"></a>

**Change.** A claim that someone changed needs both occasions read, an order between them that rests on more than `STORAGE_ORDER` or `UNKNOWN`, and a list of the missing main-story sequences between them. While one of those could explain the difference, the claim stays `OPEN`. An account of development across a horizon needs every main-story sequence of that person in it. A trust, affinity or unlock level is a condition, not a time.

## 4. Qualification and monographs

A person qualifies when accepted evidence supports a differentiated portrait under [initiation section 5.5.1](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard): evidence that converges, varies across contexts or recipients, and includes constraints that rule out a generic sketch. Prominence, playability and line count decide nothing. Decisions are due at the specialist-readiness gate at the latest, and again when evidence materially changes.

| Person (identity row) | Boundary | Outcome | Reason and largest gaps | Next review | Monograph |
|---|---|---|---|---|---|
| *No person has been assessed* | | | | | |

Outcomes are `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE` and `REASSESS_AFTER_REVISION`. Someone not listed is unassessed, which is neither qualified nor rejected. A qualified person creates an obligation to write the monograph.

A monograph covers the fourteen responsibilities of section 5.5.1 at one boundary and states what is unknown. Two reviews are recorded separately before acceptance: **self-containment**, whether a reader with only this document could form a faithful account; and **fidelity**, whether its claims hold against the source.

## 5. Operational model

A model (`artifact_type: character_reconstruction_model`) is written when a use needs one, from accepted analysis, in the form of the [editorial standard](../../governance/analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md) and with the rule status and distance scale of the [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md). New interpretation goes into a study, monograph or claim row first. Two things are specific to this game:

- **State selector.** Before it predicts, the model fixes story position, unlock state, recipient, whether others can read along, and whether the person acts in a post.
- **Abstention.** It abstains where identity, time, knowledge, relationship, unlock, option or channel lies outside its evidence, and says which limit applies.

## 6. Tests

Classes of test, exposure facts and judging follow section 10 of the [character pass protocol](../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#103-exposure). Outcomes are those listed in [architecture section 6](END_SYNTHESIS_ARCHITECTURE.md#reading-roles). They are reported as counts with every failure. The project adds:

- **Withholding is planned before the first study.** A custodian who writes no model sets aside whole scenes and whole threads by digest. If one branch of a thread has been seen, the whole thread is used up as a withheld test. A scene bridged to a withheld thread is withheld with it.
- The source reviewer has seen the text, takes no other part in the run or the tests except checking packets, and is named in the exposure record. Such a test is `HELD_OUT`. It is `PROSPECTIVE` only if nobody on the run had read the material, for example when answers are frozen before a later release is opened.
- Tests include ordinary exchanges as well as crises, a change of recipient, a change of who can read along, and questions the model should decline. Each has a comparison: a generic sketch, or no model.

Generated dialogue is labelled synthetic and never counts as evidence.

**Models:** none. **Tests:** none. **Withheld material:** none set aside, because no source is accepted.

## 7. Handover

Discovery of characters belongs to the discovery agent and capability grading to the evaluator. This project supplies accepted documents and leads, and edits neither registry. A finding travels between the missions only by [reconciliation](END_SYNTHESIS_ARCHITECTURE.md#reconciliation).

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | First version. No person assessed |
