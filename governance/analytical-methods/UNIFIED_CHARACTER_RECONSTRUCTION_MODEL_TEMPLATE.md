# Character reconstruction model template

Copy the contents of the Markdown block into the model’s project-local path. Replace angle-bracket prompts with accepted project material. Keep the authority fields accurate for the file you are publishing. Declare native conformance after checking the completed model.

The template shows one state and one occurrence. Add record groups as the evidence warrants them. The coverage map records what remains unknown. For a decision rule with a trigger, responses, rival, counterexample and citations, see [Mio’s rule](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md#RULE-01). The [authoring guide](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md) and [field reference](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#9-components) give the permitted values.

~~~~markdown
---
title: "<Character> through <last admitted unit>"
artifact_id: "<project artifact ID>"
artifact_type: character_reconstruction_model
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
canonical_home: "<repo-relative Markdown path>"
ucrm_schema_version: "ucrm/1.0"
# After checking the completed model, declare both fields:
# ucrm_conformance: NATIVE
# ucrm_conformance_checked_by: MANUAL
---

# <Character> through <last admitted unit>

<Identify the character, continuity and source units covered in one sentence.>

## Character profile

<a id="profile-a"></a>

<Name the character and describe what they do in the situation the source shows. State what remains uncertain if it matters to the reading.>

## Reconstruction records

### Identity, scope and coverage

```yaml ucrm
schema_version: "ucrm/1.0"
identity:
  model_id: "<same value as artifact_id>"
  subject_id: null
  display_name: "<character name>"
  continuity: "<continuity>"
  state: "<Character>@<unit>"
  model_version: "1.0"
  basis_commit: "<full commit of the evidence used>"
  medium_extensions: []
source_boundary:
  admitted: ["<unit>"]
  excluded: []
  temporal: {from: "<unit>", through: "<unit>"}
  witness_register: "<project source register path>"
declarations:
  orders:
    disclosure: {basis: "<how disclosure is ordered>", positions: ["<unit>"]}
    story: {basis: "<how story events are ordered>", positions: ["<unit>"]}
  persons: []
  domains: []
evidence_basis:
  lanes_of_evidence: ["<lane of the cited observation>"]
  lanes_inspected: []
  analyst_exposure: {read_through: "<unit>", note: "<what the author had already seen>"}
  ordinary_life_sample: "<ordinary-life material sampled or scope of gap>"
  source_language: "<language and translation basis>"
  evidence_home: "<path to project evidence>"
  claim_home: "<path to accepted analytical claims>"
  validation_home: "<project location for validation results>"
coverage:
  personal_history: {state: UNKNOWN, note: "<scope examined>"}
  knowledge_and_beliefs: {state: UNKNOWN, note: "<scope examined>"}
  stable_dispositions: {state: UNKNOWN, note: "<scope examined>"}
  motives_and_values: {state: UNKNOWN, note: "<scope examined>"}
  appraisal_mechanisms: {state: UNKNOWN, note: "<scope examined>"}
  decision_rules: {state: UNKNOWN, note: "<scope examined>"}
  directed_relationships: {state: UNKNOWN, note: "<scope examined>"}
  ordinary_life_preferences: {state: UNKNOWN, note: "<scope examined>"}
  abilities_and_willingness: {state: UNKNOWN, note: "<scope examined>"}
  stress_responses: {state: UNKNOWN, note: "<scope examined>"}
  communication_profiles: {state: UNKNOWN, note: "<scope examined>"}
executive_profile:
  - key: a
    records: [STATE-01]
    evidence: [EV-01]
```

### Developmental states and transitions

<a id="STATE-01"></a>
#### STATE-01: <Short title supported at the first occurrence>

```yaml ucrm
developmental_states:
  - id: STATE-01
    title: "<same title as the heading>"
    status: "<epistemic status>"
    summary: "<what the character knows or does in this period>"
    span: {valid_from: "<unit>", valid_until: null}
    evidence: [EV-01]
```

### Evidence navigation

```yaml ucrm
evidence_references:
  - id: EV-01
    kind: OCCURRENCE
    project_ref: "<existing occurrence ID>"
    source_id: "<admitted witness ID>"
    continuity: "<continuity>"
    source_type: "<project source class>"
    edition_or_build: "<edition or build>"
    locator: "<source locator>"
    position: "<disclosure unit>"
    route: "<evidence route>"
    lane: "<inspection lane>"
    inspection: "<how the author accessed the evidence>"
    observation: "<what happens at this locator>"
```

### Validation and revision history

```yaml ucrm
revision_history:
  - id: REV-01
    model_version: "1.0"
    date: "<YYYY-MM-DD>"
    kind: INITIAL
    records: [ALL]
    what: "<initial model scope>"
    why: "<purpose of this first model>"
```
~~~~

For an action you saw in a prose passage, suitable values are `status: DIRECT_OBSERVATION`, `route: DB`, `lane: TEXT` and `inspection: SOURCE_OPENED`. If you used a project reading, choose `PROJECT_RECORD` and give its path, commit and anchor.

Use the curated discovery subject ID when the project has one. Fill `lanes_inspected` with the lanes the model author actually inspected. Include any fields required by that route, lane and medium, such as a narrator or a link to the project record. For an anime, film, game or audio character described from captions, subtitles or a script, add `audiovisual_check: {state, record, note}` to `evidence_basis`.

Once several entries share a source, move the repeated fields to `declarations.evidence_defaults` and give each entry `use: "<name of the set>"`. See [shared fields](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#112-evidence-entry).

For another profile paragraph, give it the next stable key and add its support to `executive_profile`. Place an optional central tension in the same section using a `tension-<key>` anchor and a `central_tensions` entry. Group analytical records under the standard headings in their specified order and omit empty groups.
