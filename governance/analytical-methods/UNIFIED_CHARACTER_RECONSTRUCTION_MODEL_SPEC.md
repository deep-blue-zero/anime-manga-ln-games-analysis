---
title: Unified Character Reconstruction Model (UCRM) Specification
artifact_id: UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC
artifact_type: character_reconstruction_model_specification
artifact_role: repository_level_representation_and_interoperability_standard
version: "1.0"
status: canonical
scope: representation, serialization, organization, retrieval, application records, validation records and maintenance of character reconstruction models, in any medium
authority_scope: representation_of_reconstruction_models_only
adoption: default_for_new_standalone_models_unless_project_architecture_names_an_alternative
project_local_authority: false
created: 2026-12-22
last_updated: 2026-12-23
maintainer: Claude + user
source_boundary: "Representation standard only; no series findings or primary-source evidence"
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: governance/analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md
drafted_against_commit: 5e482e5aea1bdc7ae5729581c04eb0f3917d0302
supersedes: []
superseded_by: []
---

# Unified Character Reconstruction Model (UCRM) authoring guide

A reconstruction model answers a practical question. Given what this character perceives, knows and values at this point in the story, what are they likely to do, and what might change their response? Write the answer at two levels in one Markdown file. A reader gets a short **Character profile**. An AI can retrieve the **Reconstruction records** behind a particular claim, along with its evidence, exceptions and limits.

Use UCRM by default for a newly authored standalone reconstruction model in a new or existing project. A project may use an established alternative if its architecture names the convention, links its definition and briefly explains the choice. Existing models keep their format and standing. Ordinary monographs, sequential readings and project initiation do not require a standalone model. [Adoption and conformance](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#24-conformance-and-adoption)

## Start a model

1. Copy the Markdown block in the template to the project’s model path. Complete the authority front matter for that file. Give the character, continuity and admitted source boundary immediately below the title, so a reader can judge the scope before encountering the portrait. [Single-file template](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_TEMPLATE.md)
2. In **Character profile**, write a few paragraphs someone can read without knowing the record IDs. Name the character, describe conduct a reader could recognize, and give a circumstance or relationship that changes it. If the evidence supports rival explanations, say where the choice between them remains open. [Complete synthetic model](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md#character-profile)
3. Give each paragraph a stable anchor such as `<a id="profile-a"></a>`. Leave a blank line, then write the paragraph as ordinary Markdown. In the structured header, put `key: a` and the supporting record IDs in `executive_profile`. Add the evidence IDs if those occurrences establish the paragraph’s wording. The visible paragraph is its canonical text. It may wrap across lines. Use `tension-a` and `central_tensions` for an optional paragraph about a central tension. [Profile format](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#22-the-document-people-read)
4. In **Reconstruction records**, complete the identity, source boundary, orders, evidence basis and coverage map once. Begin with a developmental state. Add the supported record families under the prescribed headings, in their published order. Keep coverage entries for absent or partial families and omit empty headings. A model of a minor character can consist of a supported profile, one state, its evidence and a revision entry. Declare source details that many evidence entries share once, as [shared fields](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#112-evidence-entry). [Field dictionary](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#9-components)

## Write a claim that can be retrieved

Start from a project claim accepted under its analytical method. Cite the occurrence or reviewed claim by stable ID and locator. For a decision rule, say what the character perceives, what knowledge the response requires, when the rule applies and which responses remain plausible. Give a rival explanation and an observation that could count against the rule. A single occurrence supports a bounded observation. Give an absence marker with the extent examined when the evidence leaves a required field unanswered. [Decision rule fields](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#12-decision-rules)

In the synthetic model, Mio usually goes to inspect the landing lamp before telling anyone that it may be failing. Occurrences on the pier and at her market stall support that sequence. The model identifies the rule as `RULE-01`. The `summary` and `response.likely` name the evidence for those particular words. A note linked to the rule records that, once Ren arrives, Mio tells him what is wrong and accepts help. This distinction matters to a reader who might otherwise infer that Mio dislikes assistance. [Mio’s decision rule](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md#RULE-01) · [Qualifying note](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md#NOTE-01)

The evening when Mio rings for help before inspecting the lamp belongs in its own counterexample, `CTR-01`. Its `against: [RULE-01]` link makes the exception travel with the rule. It cites the occurrence, dates it and records how far the exception qualifies the earlier pattern. A respondent can then distinguish “Mio checked alone in the earlier scenes” from “Mio always checks alone.” Keep a relationship, limit or competing rule separately addressable when the distinction affects a prediction. [Mio’s counterexample](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md#CTR-01)

## Use the model at a point in the story

For a scenario, state **S**, the character’s story position, and **C**, the reader’s evidence cutoff. Select the character’s in-force state, knowledge and relevant rules. Carry their required modifiers, exceptions and limits into the scenario packet. Give the respondent only wording and profile paragraphs warranted by C. If the fog scene lies beyond C, omit its wording from the earlier packet. If later testimony describes an earlier event, preserve both the date of disclosure and what the character could know at S. Record a missing or uncertain premise wherever it limits the answer. [Worked scenario packets](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md) · [Dated selection](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#dated-selection)

Decide behavior and voice permissions separately at the distance of the question from the evidence. If no permission qualifies, use `CONTEXT_ANCHORED` (predict only where the situation overlaps the evidence) and `VOICE_PARAPHRASE_ONLY` (say what the character would convey, without writing their words). A gap in the character’s knowledge can leave several response families plausible. State what would distinguish them or decline that point. [Scenario use and permissions](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#18-applying-a-model-to-a-scenario)

## Check before publication

- Trace each profile paragraph to its records. Trace one claim to its evidence locator and back, checking any exception that qualifies it. Confirm that the project evidence supports the strength and period of the wording.
- Try an earlier cutoff where the boundary permits one. For a single-position model, use its one supported position. Check what the reader could know, what the character could believe and which exceptions the packet must carry. Keep hypothetical answers and validation receipts outside the published model.
- Read each of those packets from start to end as someone who knows nothing later. Titles, names, forms of address and conditions can give a later event away without citing it. Then look for records that are missing from the packet only because `wording_needs` or `explanation_needs` was left out. [Wording and its evidence](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#92-statements)
- Check every evidence entry in two steps. First, compare it with what the project’s ledgers and readings say about the same passage, and look into every difference. Then open the cited passage and confirm who speaks, to whom, what happens and in what order, and that the locator covers all of it. The first step is quick, but ledgers have gaps and can be wrong, so it does not replace the second. Have someone other than the author do the second step if possible. If the source can’t be opened, keep `inspection: PROJECT_RECORD` for those entries and say so in the model. A format check finds none of these errors. [How the author reached the evidence](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#113-how-the-author-reached-the-evidence)
- If the model rests on captions, subtitles or a script, check it against the project’s audiovisual ledgers and readings, or say in the model that this was not done. [Captions and scripts](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#113-how-the-author-reached-the-evidence)
- Verify the authority front matter and project entrypoint, record the model version and revision, and keep stable record IDs. Declare native conformance after checking the complete model. Record who checked it and whether the check was manual. A conformance declaration describes representation. Independent source review and operational tests establish separate claims. [Validation and revision](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#19-three-layers-of-checking)

The Markdown form can be maintained by hand. A model package with generated Markdown requires a separately approved renderer before it can become current. For a specific field or project obligation, consult the field reference. For byte-level extraction, retrieval and validation, use the implementation contract. [Field reference](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md) · [Implementation contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md)
