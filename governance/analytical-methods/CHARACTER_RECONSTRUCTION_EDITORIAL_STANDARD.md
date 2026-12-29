---
title: Character Reconstruction Editorial Standard
artifact_id: CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD
artifact_type: editorial_standard
version: "1.0"
status: canonical
scope: presentation of standalone operational character models in series and studies across all media
authority_scope: editorial_presentation_only
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: governance/analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md
drafted_against_commit: 7dcab7fb8160adab04c568745c22354e0e95ba78
supersedes: []
superseded_by: []
---

# Character Reconstruction Editorial Standard

A reader should be able to find a character's likely response, see why it fits this person at this point in the story and identify the circumstances under which it would change.

## Scope and use

[Handoff contract §15.9](../source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#159-register-by-analytical-purpose) sets the analytical voice across the corpus. This standard governs the presentation of standalone operational character models in new and established projects, including work outside a [Multi-Agent Character Reconstruction Pass](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md). The project decides whether and when to produce a model. A monograph's compact profile, a reading, an evidence ledger and an evaluator's assessment each keep their own form.

- **New or fully revised models**, including those awaiting initial acceptance, use the numbered Markdown headings below in order. Full models retain all thirteen headings and address each function. Preserve the standard titles. Add character, medium or project detail in subheadings. The model may span several states if the reader can select each state unambiguously.
- **Models with limited coverage** may use an abbreviated outline. Retain the profile, scope, limits and validation history. Use the other headings where supported, keeping their numbers. Identify omitted or partial coverage and the reason in the scope or limits. A single observation can stand without a prediction. A short statement or precise link can account for a gap without an empty section.
- **Targeted substantive revisions** apply the register and corresponding section or rule conventions within the authorized change. Preserve existing anchors and identifiers. Where a local structure must remain intact, give a short mapping from the affected standard headings to the existing sections. A localized correction never requires conversion of the whole file. Previously accepted work, frozen artifacts and their test histories retain their standing under handoff sections 15.5 and 15.10.
- **Local methods** retain their terminology, stronger evidence requirements, storage arrangements and versioning rules. Keep structured records where useful. Where a project requires an existing machine-readable layout, present the same numbered sections as a readable guide within the authorized model, linking to the underlying records. Maintain one authoritative statement of each rule. Follow the existing exception and preservation provisions of handoff §15.10 if a requirement cannot be reconciled within scope.

The [generic method](GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) supplies the analytical conventions used below. A project with an adapted method keeps its equivalent terms and makes their correspondence clear once. Keep interpretive claims in their established literary homes. Model prose explains how those claims constrain behavior. Generated examples never count as evidence. Capability grades remain with the evaluator.

## Annotated Markdown template

Copy the block into the authorized model home, replacing the prompts and retaining project metadata and applicable review requirements. The example starts as a [noncurrent draft](../../characters/README.md#artifact-authority). Use the project's actual authority and supersession process. The section numbers belong to the presentation. Keep existing state, rule, observation and test IDs stable.

```markdown
---
artifact_id: "<project artifact ID>"
artifact_type: character_reconstruction_model
status: draft_noncurrent
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
supersedes: []
superseded_by: []
subject: "<verified name>"
analysis_subject_id: null
state: "<Character@Unit>"
continuity: "<medium, incarnation or route>"
source_boundary: "<admitted units, language and edition>"
temporal_boundary: "<period covered>"
basis_commit: "<full evidence commit SHA>"
model_version: "<version>"
inspection_lanes: []
excluded_evidence: "<exclusions and reasons>"
---

# <Character name> — Operational Reconstruction Model

## 1. Executive Character Profile

Identify the character, continuity and period immediately. Explain the central
pattern in ordinary language, one circumstance that changes it and the most
consequential uncertainty. Make the profile intelligible without record IDs.

## 2. Scope, Evidence Basis and Model Boundaries

Give the discovery subject ID where one exists. Distinguish direct inspection
from reliance on project records. Explain access to interiority. Link the
evidence ledger and relevant analysis. Identify exclusions and gaps. Show
where the model addresses each applicable dimension and scenario, or link
the crosswalk. Report coverage without assigning grades.

## 3. Stable Dispositions

Explain what recurs across distinct occasions. Contrast ordinary conduct with
conduct under pressure. Identify any narrower explanation tied to role or audience.

## 4. Developmental States

Give each state a stable selector and validity interval. Distinguish what
was true then, what the source had disclosed and what the character knew.
Explain each transition, including where its cause remains unresolved. Locate changes within a unit when they alter the prediction.

## 5. Situational Modifiers

Explain how temporary conditions affect conduct, when the effect ends and
what remains unknown. Keep acute responses distinct from lasting change.

## 6. Values, Motives and Appraisal

Describe what the character notices, what is at stake and which priorities
prevail when they conflict. Distinguish stated reasons from inferred motives.

## 7. Behavioral Decision Rules

### <Stable rule ID> — <Descriptive behavioral heading>

**Applicability.** State, interval, recipient, setting and relevant knowledge.

**Trigger.** What occurs and what the character perceives.

**Appraisal.** Stakes, competing priorities and what appears decisive, if known.

**Expected behavior.** Likely response, what it disfavors and characteristic errors.

**Inhibitors and exceptions.** What changes or reverses that expectation.

**Evidence and alternatives.** Distinct supporting and adverse occasions with
locators, the strongest rival explanation and any missing opportunity.

**Disconfirmation.** What observation under what conditions would weaken the rule.

**Status and limits.** Rule maturity, confidence and distance for the application,
scope of transfer and the applicable validation reference or untested status.

## 8. Speech, Voice and Register

Show how objective, recipient and situation affect speech acts and wording.
Give the source-language register matrix or link its precise home. Separate
thought, spoken or written language and inspected performance. Where evidence
permits, explain why a plausible wording would be out of character.

## 9. Directed Relationship Conditioning

Describe how the subject responds to each relevant person. Identify exceptions
and changes over time. Support any claim about the reverse direction separately.

## 10. Domain-Specific Behavior

Cover supported domains such as ordinary life, work, play, conflict, ethical
deliberation and intimacy. Explain which mechanisms travel and where they stop.
Link the relevant rules instead of repeating them.

## 11. Counterevidence and Competing Interpretations

Test the account against the strongest adverse cases and narrower readings.
State what survives, what changes and what the evidence cannot decide.

## 12. Known Limits and Abstention Conditions

Separate demonstrated limits from missing evidence. Identify the questions
the model should leave open and the narrower conclusions still available.

## 13. Validation and Revision History

Identify the version and rules actually tested, exposure, outcomes, failures
and untested changes. Link applicable prediction registers, adjudications,
audits and prior versions. State explicitly when no validation has occurred.
```

## Writing a rule

Use the labels in §7 of the template for substantial rules. They may appear as short paragraphs or table headings. Use precise links for shared scope, evidence and tests. Keep the explanation readable without decoding a data block. Use present tense for a continuing disposition, past tense for a particular observed event and conditional language for a forecast. Preserve the source's own tense in quotations.

Keep three judgments distinct. An observation or interpretation has an evidentiary basis. A rule has a maturity status (`OBSERVED` for an isolated observation, `CANDIDATE_POLICY` for a recurring or explicitly established mechanism, `PROMOTED_POLICY` only after qualifying validation). A particular application has a distance and confidence. Use [generic method sections 10–11.1](GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md#10-layers) or mapped equivalents. Do not project confidence in a broad response onto exact words, a different recipient or a new domain.

## Worked rule

The following invented rehearsal notes illustrate presentation only. The labels N1–N3 are local to this example.

| Locator | Observation |
|---|---|
| N1 | At rehearsal, the director asked for an opening soloist. After a silence, Nell volunteered. |
| N2 | At a second rehearsal, the players waited for someone to begin. Nell offered to open again. |
| N3 | At a public recital, Nell was scheduled first. She asked to exchange places with the second player. |

### R01 — Volunteering when rehearsal stalls

**Applicability.** Nell during the rehearsal period represented in N1–N2, with the same ensemble and no assigned opener.

**Trigger.** The group is waiting for a volunteer to begin.

**Appraisal.** Nell may value getting the rehearsal underway. Whether she also enjoys opening remains uncertain.

**Expected behavior.** In a similar delay, Nell is likely to offer to play first. Waiting indefinitely for another player appears less likely.

**Inhibitors and exceptions.** An assigned order removes the occasion to volunteer. The model leaves her response to a public request open.

**Evidence and alternatives.** Nell volunteered twice after a delay (N1, N2). Her request to move down the program (N3) weakens a general preference for opening. A preference for playing first *in private* still fits all three cases. The assigned order and the audience changed together.

**Disconfirmation.** Repeatedly leaving comparable delays unresolved when free to volunteer would weaken the forecast. Seeking the opening spot in private rehearsals where nobody is waiting would favor the rival explanation.

**Status and limits.** `CANDIDATE_POLICY`. For another stalled rehearsal, D1, MODERATE confidence in the response and LOW confidence in the motive. Untested. The evidence does not establish a response at a public performance.

## Editorial review

Use the existing [handoff §15.6 check](../source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#156-editorial-verification-before-semantic-acceptance-authority-promotion-or-integration). Check the applicable headings and coverage, then trace a sampled rule from its state and evidence through its forecast, exceptions and validation history. If no rule is supported, check the stated limit against the evidence instead. Record findings in the existing acceptance record. Editorial conformity cannot validate a prediction, promote a draft or certify capability.
