---
title: "Agents of the Four Seasons — Reconstruction specification"
artifact_id: AFS_RECONSTRUCTION_SPECIFICATION
artifact_type: character_reconstruction_specification
series: agents-of-the-four-seasons
version: "1.4"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "How operational character models of this project are built, tested and bounded; no finding about a person and no capability grade"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
canonical_home: series/agents-of-the-four-seasons/AFS_RECONSTRUCTION_SPECIFICATION.md
created: 2026-12-28
last_updated: 2026-12-29
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Reconstruction specification

This document adapts the [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) to this project, as section 1 of that method requires. It is named by the [synthesis architecture](AFS_SYNTHESIS_ARCHITECTURE.md). A model is a use of the literary analysis and not a second layer of interpretation. Where a model and a reading disagree, the question is settled in the readings and ledgers, and the model follows. Nothing here grades a capability. Tiers and readiness are assigned by the evaluator who maintains the capability registry.

## Artifacts

| Artifact | Home | Responsibility |
| --- | --- | --- |
| Evidence ledger | The two project ledgers, plus the evidence table in each model | Which observation grounds which rule, with its class, situation, listener and state |
| Operational model | `characters/AFS_<SUBJECT>_RECONSTRUCTION_MODEL.md`, `artifact_type: character_reconstruction_model` | Conditional rules, states, voice, limits |
| Monograph | `characters/AFS_<SUBJECT>_MONOGRAPH.md` | The portrait of the person, readable by itself |
| Validation record | `audits/AFS_RECONSTRUCTION_VALIDATION.md` | Tests, failures and the result of the rule audit |

A model is built only for a person with a monograph. It is built when the evidence allows at least four rules that rest on two or more distinct occasions each, and when at least one ordinary situation and one situation of pressure are attested. A bounded model (`MODEL_BOUNDED` in the register) may be built where the four rules hold but one kind of situation or one side of life is missing. It names what is missing in its first paragraph, says nothing about it, and promotes none of its rules. For other persons the [qualification register](characters/AFS_CHARACTER_QUALIFICATION_REGISTER.md) records why no model exists.

## State binding

Each model is bound to the last book in which the person acts, written `Name@Unit`, for instance `Rōsei@TWILIGHT`. A model may stop earlier where the person's part in the later book is too small to carry a state, or where the scene in question was withheld; the register then names both states and the reason, as it does for Sanekazura, Shirahagi and Eisen. Earlier states appear in a table of states with the book from which and to which each is valid. The cause of each change carries one of the tags `DISPOSITION`, `KNOWLEDGE`, `RELATIONSHIP`, `CONTEXT`, `ROLE`, `RESOURCE`, `REVEALED_NOT_NEW`, `UNRESOLVED`. This series often tells a childhood late. A trait shown for the first time in the fourth book and already present at the age of six is `REVEALED_NOT_NEW`.

## Evidence classes

| Class | Meaning in these books |
| --- | --- |
| `DS` | The person's own words, including letters, messages and telephone calls |
| `DB` | An action that the narration presents as happening |
| `NI` | Thought or feeling given by the narration or from the person's own viewpoint |
| `RB` | What another person says or thinks about the person |
| `OS` | What an institution, a rumor or a report claims |
| `INF` | An inference from several observations |

There is no performed voice. The narration enters several heads in one scene and also judges on its own account, so `NI` has to say whether the thought is the person's or the narrator's comment. Two kinds of passages need a further label. An event that later proves to have been an illusion is evidence only of what those present perceived. An imagined future, such as the one that the seventh book sets out at length, is evidence of nothing that happened.

## Required parts of a model

1. **Header** with the fields of section 9 of the generic method, in a fenced block. `subject` gives the person's name and the stable project identifier; the discovery identifier stays `null` until the discovery role has assigned one. `model_version` counts changes to a rule; `version` in the front matter counts every change to the document.
2. **Access to the inner life:** which routes exist for this person and which do not.
3. **Stable dispositions,** each with the occasions on which it recurs.
4. **States and changes,** with causes.
5. **Values and appraisal:** what the person notices, what counts, and what overrides it.
6. **Decision rules.** Each has the form *trigger, stakes as perceived, state → family of responses, with inhibitors, overrides and named exceptions*. Each gives evidence, counterevidence, another explanation, and the observation that would count against it. Its status is `OBSERVED`, `CANDIDATE_POLICY` or `PROMOTED_POLICY`. A rule that is compatible with every conduct is not a rule.
7. **Voice,** from the Japanese text: a register table by listener and occasion, self-reference, forms of address, endings and habits, silence, and a list of what would sound wrong, with evidence.
8. **Conduct toward particular persons,** directed.
9. **Ordinary life, conflict, ethics, play, and closeness,** as far as attested. For a person under eighteen the last is limited to what the books show, described critically and never extended.
10. **Counterexamples, rivals and abstention:** where the model must decline.
11. **Limits,** each marked as shown by the evidence or as a gap.
12. **Register of tests** and a crosswalk to the twelve dimensions of section 12 of the generic method.

## Tests

Three kinds of test are used and are never added together.

- **Prospective.** Before the seventh and the eighth book the principal froze conditional judgments about named persons (AFS-AUT2-M01 through M15 and AFS-TWILIGHT-M01 through M13). Their outcomes stand in the checkpoints of [the seventh](checkpoints/AFS_AUT2_CHECKPOINT.md) and [the eighth book](checkpoints/AFS_TWILIGHT_CHECKPOINT.md). They tested judgments of the running analysis and not the finished models, and are cited with that limit.
- **Held out, retrospective.** One or two whole scenes for each person, from entry to exit, are taken out of the evidence before a model exists. The procedure is described in the next section. The test is retrospective, because the books were already read when the scenes were chosen, and weighs less than a prospective one.
- **Adversarial.** For each model the validator uses one changed condition, one plausible response that a rule excludes, one question on which the model must abstain, and one wording that would sound wrong.

Outcomes are `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED` or `UNRESOLVED`. Counts are given with denominators and never as percentages. A rule becomes `PROMOTED_POLICY` only if it recurs and has survived a test that could have refuted it; a retrospective test alone promotes a rule to that status only where the held-out scene lies in another book than the evidence. The two volumes of one continuous story do not count as different books for this purpose, and an outcome that any attentive reader would have expected without the model promotes nothing. After validation each rule is marked `PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW` or `INSUFFICIENT_EVIDENCE`.

## Procedure of the held-out test

1. **Designer.** Somebody who will not write the model maps the evidence onto occasions, reserves the scenes, writes for each rule proposed in the register which occasions remain and which reserved scene could contradict it (`NO_DIAGNOSTIC_OPPORTUNITY` where none can), and fixes the outcomes and the standard of judgment. All this is recorded before the model is written and is not changed afterwards.
2. **Occasions.** Two moments of one uninterrupted scene are one occasion, however far apart their locators are. A chapter break is no interruption, and a moment told twice is one occasion. A rule whose occasions all lie in one day or one plan is bound to that day or plan.
3. **Author.** The author of the model works from a copy of the Japanese text and of the two ledgers in which the reserved scenes, the ledger lines that report them and later passages that give their outcome away are removed. The register, the monographs, the readings and the studies are closed, because they retell the scenes. The commands of the author are searched for closed files.
4. **Comparison.** The designer derives from the finished model what it predicts for the opening of each scene and compares it with the text. For selected persons, where a scene in a book of another story reaches at least two central rules, separate readers who have seen neither text nor receipt answer questions with fixed alternatives, one group from the model and one from a page that gives the facts of the same evidence without rules. Their answers are locked one at a time. The difference between the two groups measures what the rules add to the facts.
5. **Audit.** Every rule is compared with its passages in the complete text and with passages that the author has not cited. Triggers and acts are judged separately.
6. **After the test.** A rule that fails is bounded, marked or withdrawn, and the failure stays in the record. What a reserved scene shows may be added only as "learned from the test".

A model may be published without a demonstrated gain in prediction. It then says so in its first paragraph and is offered as an ordered record of attested conduct with its limits. A model that keeps fewer than four rules with two occasions after the audit is not published. A rule that almost anybody in the same place would follow does not count toward the four. An occasion that is only reported counts and is named as a report.

## Distance

A prediction states how far it goes from the text: D0 for a situation that is shown, D1 for a close variant, D2 for a new situation within the world of the books, D3 for another setting. Confidence is `HIGH`, `MODERATE`, `LOW` or `OPEN`. At D3 the chronology, the relationships and the setting are stated first. An office, its powers and its duties are part of the situation and are not carried into another setting without saying so.

## Errors this corpus invites

- The office taken for the person: reverence, formal speech and self-sacrifice are demanded by the role, and each model has to say what remains when nobody demands them.
- A crisis taken for the ordinary: the books tell of raids and rescues at length and of ordinary days in short scenes.
- One listener generalized: most of these persons speak in one way to one person and in another to everybody else.
- A late disclosure taken for a change.
- The narrator's judgment taken for a fact about the person or for the person's own thought.
- A formula of devotion, such as dying for somebody, taken for a prediction of conduct. The books several times show the opposite when the occasion comes.
- The model's own sentences quoted as evidence. They are never evidence.

## Revision history

- 1.0, 2026-12-28: first version, made at the third architecture and ledger review after the last book of the run.
- 1.1, 2026-12-28: the held-out test is described step by step, after a pilot with two models in which the author was kept from the reserved scenes and separate readers answered questions with and without the model. Neither model predicted better than its control. The rule for promotion is narrowed, and publication without a demonstrated gain is regulated.
- 1.2, 2026-12-28: after the audits, what counts toward the four rules is stated: no rule that almost anybody would follow, and a reported occasion only if it is named as one. One finished model was not published for the first reason. The fourth rule of Fugeki Eisen's model depends on the second of these points: one of its two occasions is reported.
- 1.3, 2026-12-28: the exception for a model that stops before the person's last book is stated, and the two version fields are told apart.

- 1.4, 2026-12-29. Corrected the name in the version 1.2 note. The model subject is Fugeki Eisen (DAWN:s028:p0128, s035:p0093).
