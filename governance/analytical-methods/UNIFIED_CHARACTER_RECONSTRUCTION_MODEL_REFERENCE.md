---
title: Unified Character Reconstruction Model (UCRM) Field Reference
artifact_id: UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE
artifact_type: character_reconstruction_model_reference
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
canonical_home: governance/analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md
drafted_against_commit: 5e482e5aea1bdc7ae5729581c04eb0f3917d0302
supersedes: []
superseded_by: []
---

# Unified Character Reconstruction Model (UCRM) field reference

Start with the [authoring guide](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md). Use this reference to look up model fields, record types, use permissions, revisions and conformance. The [implementation contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md) defines the corresponding serialization, retrieval and validation rules.

**This specification** means four documents together: the authoring guide, the [template](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_TEMPLATE.md), this field reference and the implementation contract. The field reference governs what a field means. The implementation contract governs loading, selection and digests. The worked examples and the design record explain the specification and add no requirement.

**MUST**, **MUST NOT**, **SHOULD** and **MAY** denote requirements, prohibitions, recommendations and permissions. Record the reason for departing from a SHOULD. “Required” in a table means MUST.

---

# I. Position in governance

## 1. Responsibilities

| Responsibility | Owner |
|---|---|
| How a character is analyzed: evidence classes, layers, rule maturity, confidence, distance, tests, failure modes | [Generic character reconstruction method](GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) (below, "the Method"), or the project's adapted method |
| How a multi-agent pass is authorized, run, reconciled, tested and accepted | [MACRP protocol](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md) |
| **How a model is represented, serialized, linked, retrieved, applied, versioned and migrated** | **This specification** |
| How well the corpus supports reconstructing a character: tiers, dimension grades, scenario readiness | [Capability specification](../../characters/RECONSTRUCTION_CAPABILITY_SPEC.md) and [its maintenance policy](../policies/CHARACTER_RECONSTRUCTION_MAINTENANCE.md) |
| Which artifact is current | [Artifact authority](../../characters/README.md#artifact-authority) and the [archive authority policy](../source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md) |
| What a source is, who admitted it, which lanes can support which claims | The project's source register, the [initiation policy](../source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md) and the [inspection-lane policy](../source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md) |
| Observations, findings and claim revisions | The project's evidence ledgers and claim-revision ledger |
| The integrated literary portrait | The [character monograph](../source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard) |

A UCRM model is derived use under Method Section 1. It originates no literary claim. A new interpretation is accepted in its analytical home first, and the model follows (MACRP Section 9.3). Scenario outputs, simulated scenes and generated dialogue are derivative and are never evidence.

### 1.1 Who needs which part

The [authoring guide](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md) takes an author from the template through review. The reference sections below are for lookup.

| Other task | Reading |
|---|---|
| Choose the project format | Sections 1, 2, 5 and 24 |
| Convert or revise an existing model | Authoring guide and Section 21, including equivalence review for a migration |
| Audit a model | Sections 8–16 for the affected fields and Sections 19–23 for checks and promotion |
| Assemble a scenario packet | Sections 17–18 and the [selection contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#dated-selection) |
| Answer a scenario | The respondent part of the scenario packet, including the instructions from Section 18 |
| Build a loader, renderer, validator or assembler | Sections 5–16 and 19–24 with the [implementation contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md) |

The operator checks the model’s repository standing, states the query and keeps the operator part. The respondent answers from the respondent part. Record exposure if one agent sees both. Sequential reading and monograph writing acquire this standard only when they also perform a task listed here. [Repository routing](../AGENT_ROUTING.md) governs those tasks.

## 2. Precedence

1. Repository controls, authority rules and the capability specification govern their own subjects. Nothing here changes them.
2. On an analytical question, the project's established method governs, then the Method. On the conduct of a pass, MACRP governs.
3. On representation, this specification governs any model that declares itself native (Section 24). A project may be stricter. A model that departs from a MUST is not native. It may be mapped as `COMPATIBLE`, and the mapping lists what differs.
4. Existing models and new models using the alternative documented under Section 24 follow the project’s convention.
5. If this specification appears to conflict with a document it says governs a subject, that document prevails. Record the conflict through the [checklist's correction procedure](../policies/CHANGE_INTEGRATION_CHECKLIST.md#analytical-corrections-and-procedural-conflicts). Do not resolve it silently.

## 3. Ten things that are recorded separately

Each answers a different question. A value of one MUST NOT be inferred from, or displayed as, a value of another.

| Axis | Question | Values and owner | Where it is recorded |
|---|---|---|---|
| Epistemic status | What kind of proposition is this? | `DIRECT_OBSERVATION`, `SOURCE_ATTRIBUTED`, `ANALYTICAL_INFERENCE`, `HYPOTHESIS`, `UNRESOLVED`, `UNSUPPORTED` (MACRP Section 7.2) | `status` on a statement |
| Rule maturity | How far has the rule been established and tested? | `OBSERVED`, `CANDIDATE_POLICY`, `PROMOTED_POLICY` (Method Section 10; promotion, MACRP Section 7.3) | `maturity` on a rule |
| Distance | How far is the target from the evidence? | `D0` to `D3` (Method Section 11) | `support[].distance` |
| Confidence | How sure is the analysis, at that distance? | `HIGH`, `MODERATE`, `LOW`, `OPEN` (Method Section 11) | `support[].confidence` |
| Evidence sufficiency | What does the evidence cover? | Coverage states (Section 8) | `coverage` |
| Scenario determinacy | How many response families remain, in this scenario? | Section 18 | A scenario application, never a rule |
| Permission | How far does the author allow the model to be used, in this scope? | Section 18 | `PERM` records |
| Capability | How well is the character supported for reconstruction overall? | The evaluator's registry | **Never in a model** |
| Artifact authority | Is this the file to use? | The authority quartet: `status`, `supersedes`, `superseded_by`, `do_not_use_as_current_authority` | `authority` |
| Validation | What was tested, on which version, with what result? | Section 20 | Validation records |

Several codes are reused across these vocabularies: `UNRESOLVED` is a status, a change cause and a test outcome, and `OPEN` is a confidence and a claim transition. A code MUST therefore always be written with its field name.

---

# II. The model as an artifact

## 4. One model, several responsibilities

A model has these logical parts. They are responsibilities, not mandatory filenames.

| Part | Holds | Usual name in package form |
|---|---|---|
| Model content | Every component in Section 9 except validation results | `MODEL.yaml` |
| Reading form | The rendered document (Section 22) | `MODEL.md` |
| Evidence entries | Pointers from the model to occurrences and claims (Section 11) | Inline, or `EVIDENCE.jsonl` |
| Validation records | Results bound to exact content (Section 20) | `VALIDATION.jsonl` |
| Change history | What changed, why and on what evidence (Section 21) | Inline `revision_history`, or `CHANGELOG.md` |

Project-local filenames are kept. Evidence entries SHOULD move to a sidecar when they exceed about 60, or when several models share them. In a sidecar that several models share, write every entry in full, without `use`, so that the same bytes mean the same evidence to each model.

## 5. Two forms, one authority

The repository reads authority only from the first front-matter block of a Markdown file under `series/` or `studies/`. A YAML file can carry content but cannot be current evidence, and supersession links can point only to Markdown. The two permitted forms follow from that.

**Single form.** Use one Markdown file for a new native model. It carries repository authority in its first front matter, followed by a title, a short boundary statement, a **Character profile** and **Reconstruction records** (Section 22). The profile paragraphs and record explanations are authored in place. Fences with the info string `yaml ucrm` hold the structured fields. This form works at any size and can be maintained by hand.

**Model package.** In package form, `MODEL.yaml` is canonical for content. `MODEL.md` is generated from it, carries the authority front matter and is the only file of the model package that can be cited as evidence or named in a supersession link. It MUST carry:

- the quartet, copied from the YAML `authority` component and equal to it;
- `ucrm_schema_version`, `ucrm_conformance`, `ucrm_conformance_checked_by`, `ucrm_renderer` (name and version) and `ucrm_model_digest`;
- `ucrm_evidence_digest` when evidence is in a sidecar. The front matter of a single-form model carries it too in that case.

In single form, front matter also supplies `canonical_home`, `ucrm_schema_version`, `ucrm_conformance`, `ucrm_conformance_checked_by` and optional `ucrm_deviations`. Load the quartet and `canonical_home` as `authority`, mapping the last three UCRM authority fields to `conformance`, `conformance_checked_by` and `deviations`. The front-matter schema version must equal the structured header’s `schema_version`. Store the veto as a boolean in front matter and as a string in restricted YAML. With a sidecar, `ucrm_evidence_digest` is the SHA-256 of its exact bytes.

Both forms obey these rules.

1. **There is one place to edit each fact.** Editing generated Markdown by hand is a defect. If `MODEL.yaml` and `MODEL.md` disagree, that is a defect. It blocks acceptance and promotion, and in a file that is already current it is corrected through the ordinary authority route. No one may choose the more convenient reading. Authority itself is still decided only by the front matter and the authority graph.
2. **A model package MUST NOT be promoted to a current-eligible status** until the owner has approved a renderer that satisfies Section 23. Until then a model package stays `draft_noncurrent`.
3. **Authored prose is part of the canonical content.** In package form it is stored in the YAML and printed unchanged. A renderer MUST NOT compose interpretive sentences from fields.
4. **A record's prose and its fields must agree.** A contradiction is a defect that blocks acceptance. Prose may say what no field can hold, and often should: it is where qualification and argument live. When it makes a claim about the character that no field or linked record carries, it cites its evidence IDs in the sentence. Prose that limits how a record may be used is also given a field, or a `CTR`, `LIMIT` or `NOTE` record, because an undated explanation is withheld whole at an earlier cutoff.
5. **Nothing substantive sits outside the digest.** Text between the records, called section commentary, may only help the reader find things, explain the layout, say how to read the page, or describe presentation in ways that change no meaning. A claim about the character, a qualification, a causal argument, a counterexample, a limit or an interpretive distinction belongs in a record, its explanation, a profile passage, a central tension or a `NOTE` (Section 9.4). The test: does the sentence say something about the character, or limit what a record says about them? A heading above a record gives its ID and title and adds nothing. In package form, commentary is stored in `section_commentary` under the same limit.
6. **Validation results stay outside the content digest.** Results obtained after publication go to the validation home named in `evidence_basis.validation_home`. They MUST NOT be written into the model file, because any change to a cited file makes capability assessments that cite it stale.

An accepted model SHOULD NOT be re-rendered merely for layout, for the same reason.

## 6. Identity, IDs and references

`identity.model_id` is the project's artifact ID. `identity.subject_id` is the discovery subject, `<namespace>:<entity>@<subject>`, when one is curated, or `null`. `identity.model_version` identifies content; it changes whenever a record changes.

**Record IDs** are a type prefix and a number, unique in the model:

```text
STATE  HIST  KNOW  DISP  MOT  APPR  RULE  INT  REL  LIFE  ABIL  STRESS
VOICE  CTR   LIMIT XFER  PERM ABST  READ  NOTE EV   VAL  REV   APP
```

Whole-word prefixes are deliberate: `R1`, `D1`, `V00` and `Y1` already mean different things in different projects. A project with established record IDs MAY keep them by declaring the pattern for each type in `declarations.id_scheme`.

- An ID is never reused, renumbered or given a new meaning.
- From outside the model, write `<model_id>#<record ID>`, with the commit when the reference must be exact.
- A statement that anything else refers to MUST have a `key`, giving the address `RULE-03.a`. List positions are never addresses.
- In the reading form each titled entry has an explicit anchor, `<a id="RULE-03"></a>`, so that changing a title does not break a link.
- Evidence IDs point to the project's existing occurrence, claim or ledger IDs. UCRM creates no evidence registry.

**Discovery.** A model is found through the project's canonical entrypoint and, when curated, the discovery registry. `artifact_type: character_reconstruction_model` and `ucrm_schema_version` make it recognizable. The existing entrypoint and registries provide discovery.

## 7. Serialization

Use UTF-8, NFC and LF. Within each `yaml ucrm` block or canonical YAML file, use one mapping with unique keys. All scalar values are strings or null. Quote scalars that YAML could read as numbers, dates, booleans or clock times. In inline mappings, quote sentences containing commas, braces or other syntax that changes their value. Place project additions under `extensions`. The [serialization contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#serialization-and-digests) defines loading, digests and file identity.

A record’s explanation and the ordinary Markdown character profile are canonical content. Changing their wording counts as a model edit. Until tools are available, cite the commit, path and record ID and record hand checks as such.

## 8. Saying that something is missing

A blank field tells a reader nothing. These seven situations are different, and each has one representation.

| Situation | Meaning | Representation |
|---|---|---|
| Unknown | This model has not established it, whether or not the source could settle it | `{absent: UNKNOWN, note: …}` |
| Unobserved | The declared boundary was examined and does not show it | `{absent: UNOBSERVED, note: …}` |
| Not applicable | The question does not arise for this character, medium or state | `{absent: NOT_APPLICABLE, note: …}` |
| Unsupported | Someone could assert it, but its premises are missing | A statement with `status: UNSUPPORTED` |
| Unresolved | Supported rival readings remain | A statement with `status: UNRESOLVED`, or a `READ` record marked `OPEN` |
| Contradicted | A reading was considered and the evidence is against it | A `READ` record marked `REJECT` |
| Evidence of absence | The source affirmatively shows that the character does not, cannot or would not | A `LIMIT` record of kind `EVIDENCE_BACKED`, with evidence |

- `note` is required and says what was looked at.
- Omitting an **optional** field asserts nothing. **Every required field of an analytical record may hold an absence marker**, and MUST NOT be filled with invention to satisfy a check. The only exceptions are the fields that make it a record at all: its ID, status, period (though `valid_from` may be unknown), evidence and core statement.
- `UNOBSERVED` is never evidence that the character lacks the trait. Only a `LIMIT` with affirmative evidence says that (Method Section 8, MACRP Section 6.3).
- `coverage` gives each component marked "covered" in Section 9 one state, `COVERED`, `PARTIAL`, `UNOBSERVED`, `UNKNOWN` or `NOT_APPLICABLE`, with a note for all but the first. It describes the evidence and grades nothing.

---

# III. The data model

## 9. Components

The table defines the logical components. Section 22 sets their order in Markdown. "Core" components are required in every native model. Those marked "covered" are filled only as the evidence supports, and each has a `coverage` entry, so a compact model with one rule and three evidence entries is valid and still says what it leaves out. For the rest, an absent component means that none is recorded.

| Component | Holds | Records | Requirement |
|---|---|---|---|
| `schema_version` | `ucrm/1.0` | | Core |
| `identity` | Who, which continuity, which version | | Core |
| `authority` | The quartet, conformance, deviations | | Core (front matter in single form) |
| `source_boundary` | What was admitted and excluded | | Core |
| `declarations` | Orders, branches, persons, domains, ID scheme, vocabulary mappings | | Core |
| `evidence_basis` | How the evidence was obtained | | Core |
| `coverage` | What each component covers | | Core |
| `executive_profile` | The authored orientation | | Core |
| `central_tensions` | The contradictions that several records express | | Optional |
| `developmental_states` | Periods and transitions | `STATE` | Core, at least one |
| `personal_history` | Events that matter to later conduct | `HIST` | Covered |
| `knowledge_and_beliefs` | What the character holds true, and when | `KNOW` | Covered |
| `stable_dispositions` | What persists across states | `DISP` | Covered |
| `motives_and_values` | What the character wants and protects | `MOT` | Covered |
| `appraisal_mechanisms` | What the character notices and how it is read | `APPR` | Covered |
| `decision_rules` | Conditional behavior | `RULE` | Covered |
| `rule_interactions` | What happens when rules meet | `INT` | Where known |
| `directed_relationships` | How the character treats a particular person | `REL` | Covered |
| `ordinary_life_preferences` | Tastes, routines, small choices | `LIFE` | Covered |
| `abilities_and_willingness` | What the character can do, and will do | `ABIL` | Covered |
| `stress_responses` | Onset, conduct under strain, recovery | `STRESS` | Covered |
| `communication_profiles` | Speech, thought, performance (Section 15) | `VOICE` | Covered |
| `counterexamples` | Occurrences that do not fit a rule | `CTR` | Where known |
| `negative_constraints` | What must not be asserted or written | `LIMIT` | Where known |
| `domain_transfer` | Reasoned extension to another domain | `XFER` | Where claimed |
| `scenario_permissions` | How far the model may be used, by scope | `PERM` | Optional; Section 18 gives the default |
| `abstention_conditions` | Questions the model declines | `ABST` | Where known |
| `interpretation_history` | Rival, revised and rejected readings | `READ` | Where readings were contested |
| `analytical_notes` | Arguments and qualifications that span several records | `NOTE` | Where needed |
| `dimension_crosswalk` | Which records bear on each evaluator dimension (Method Section 12), without grades | | Optional |
| `evidence_references` | Pointers to occurrences and claims | `EV` | Core, inline or sidecar |
| `validation_records` | Tests and audits | `VAL` | Optional inline before publication, then external |
| `revision_history` | Changes | `REV` | Core |
| `section_commentary` | Package form only: `{section, text}` under the limit in Section 5 | | Optional |

### 9.1 Fields shared by all records

| Field | Type | Rule |
|---|---|---|
| `id` | Record ID | Required |
| `title` | Short text | Required on `STATE`, `RULE`, `REL`; otherwise optional. It says no more than the record does. It MUST NOT reveal anything beyond the record's first support, because it is shown at every cutoff. Name the situation and the usual response, not how the story turns out. Names of persons, meanings of domains and labels of positions obey the same rule |
| `status` | Epistemic status | The default for plain-text statements in the record. Required where the record asserts anything about the character |
| `span` | Period (Section 10) | Required on every record that asserts something about the character |
| `evidence` | List of `EV` IDs | Required, except where the record's own row says otherwise |
| `counterevidence` | List of `EV` IDs | Optional |
| `wording_needs` | List of `EV` IDs | Optional. The default for the record's plain-text statements (Section 9.2). Consider it whenever the record cites entries from more than one position: without it, the text waits for the latest of them |
| `branch` | Branch ID | On records and evidence entries that belong to one branch. If omitted, the record belongs to the main line before any split |
| `depends_on` | List of record IDs | Optional. The records without which this one would be misread or misapplied, where no other field already links them. A record named in this record's prose as a condition of it belongs here. They always travel with it (Section 17.3) |
| `about` | List of record IDs | Optional. Related records that enrich this one. It can be used correctly without them. On a `STATE`, name the `KNOW`, `DISP`, `MOT` and `APPR` records that matter most in that state. A packet starts from them when no rule covers a domain of the question, and they are then required (Section 17.4) |
| `explanation` | Authored prose, or a list of statements | Optional. In single form it is the prose beside the block, or a list of statements in the block, never both. Use the list when one part of the explanation was warranted earlier than another. Plain prose needs every entry the record cites anywhere, including counterevidence and closing evidence, so it is withheld at earlier cutoffs (Section 17.2). `explanation_needs` changes this |
| `explanation_needs` | List of `EV` IDs | Optional, beside a plain explanation. The entries that the prose needs as worded, in place of every entry the record cites. List only entries that the record or its prose cites, and include every entry the prose names. `BOUNDARY` is allowed, as in `wording_needs`. A record that has ended usually needs it: its closing evidence is otherwise required too, and the prose stays hidden for the whole time the record was in force. Leave the ending out of such prose, or write the explanation as a list and give the ending its own statement |
| `presentation_basis` | `{connection, alternatives}` | Required where a statement rests only on presentation (Section 16) |
| `rev` | Quoted integer | Record revision. Omitted until the record is first revised; then `"2"` and up |
| `revises` | `{record, kind, evidence}` | Section 21 |
| `extensions` | Mapping | Section 16 |

### 9.2 Statements

A **statement** is one proposition. It is written as plain text, or in full:

```yaml
key: a
text: He asks who will be hurt before he asks who is to blame.
status: ANALYTICAL_INFERENCE
evidence: [EV-04, EV-11]
wording_needs: [EV-04]
note: Two scenes, different recipients.
```

- Plain text takes the record's `status` and its whole evidence list.
- `wording_needs` names the evidence without which the text, as worded, would not be warranted. Look for it on the statement first, then on the record. A full statement with its own `evidence` does not inherit the record's value. If neither applies, every entry listed for the statement is needed. It is never empty, and names only entries that the statement or record cites, or `BOUNDARY` (below). This is an author's judgment, and dated retrieval depends on it: a rule recorded from V1 to V8 with no `wording_needs` is invisible at V7.
- A sentence about what the source does **not** show, such as "no scene puts them together", describes the whole boundary. Write it with `wording_needs: [BOUNDARY]`, so that it is returned only when the cutoff is the end of the boundary, or as an absence marker.
- **Some fields are evidence-bound**, marked † below. They assert an inner state, a cause or an exception, which is where unsupported wording was most often found. In a native model such a field MUST be a full statement with its own `evidence`, or carry the status `HYPOTHESIS`, `UNRESOLVED` or `UNSUPPORTED`, or hold an absence marker. If the record cites only one evidence entry, plain text is enough, because there is nothing to confuse.
- **Some wording has no evidence list of its own**: titles, names, `applicability`, and the `address`, `register` and `features` of a recipient profile when they are written as plain text without an `evidence` list. At a cutoff it arrives with the rest of its record, and no check can see that it gives a later event away. Word it from what the record's core statement needs. If one item of `applicability`, or one recipient profile, was first shown later, give that item its own `wording_needs`, as in `toward: [PERSON-oda, {value: PERSON-ren, wording_needs: [EV-07]}]`. A `setting` narrows the rule, so before its evidence it reads “not established here” instead of disappearing, and the rule is marked `BASIS_INCOMPLETE`. Write `perceives` or `notices` as a full statement in the same case. In `declarations.persons`, use the name the reader has when the person first appears.
- A full statement may give `about_story_position` in the declared story order when the proposition concerns a different time from its witness. Date the underlying occurrence in the evidence entry. A later witness can describe an earlier event.
- Split a sentence whose parts have different evidence or different dates. "Trusts her until V2, then avoids her" is two statements, and usually two records.

### 9.3 Header components

| Component | Fields (required unless marked optional) |
|---|---|
| `identity` | `model_id`, `subject_id`, `display_name`, `continuity`, `state` (the `Character@Unit` of Method Section 2: the latest state the model represents), `model_version`, `basis_commit` (the full commit at which the evidence was read, or `null` for an explicitly synthetic model), `medium_extensions` (list, may be empty), `incarnation` (optional) |
| `authority` | `status`, `supersedes`, `superseded_by`, `do_not_use_as_current_authority`, `canonical_home`, `conformance`, `conformance_checked_by`, `deviations` (optional) |
| `source_boundary` | `admitted` (list), `excluded` (list of `{what, why}`), `temporal` (`{from, through}`), `witness_register` (path to the project's source register, or an absence marker) |
| `declarations` | `orders`, `branches` (optional), `persons` (`{ref, name, subject_id}`), `domains` (`{ref, meaning}`), `evidence_defaults` (optional, Section 11.2), `id_scheme` (optional), `vocabulary_mappings` (optional) |
| `evidence_basis` | `lanes_of_evidence` (lanes in which the cited observations were made), `lanes_inspected` (lanes in which this model's author opened the source), `analyst_exposure` (`{read_through, note}`), `ordinary_life_sample`, `source_language`, `audiovisual_check` (where Section 11.3 requires it), `evidence_home`, `claim_home`, `validation_home` |
| `executive_profile` | A list of passages with stable `key`, `text`, nonempty `records`, optional `evidence` and optional `about_story_position`. In single form, extract `text` from the anchored paragraph |
| `central_tensions` | A list of passages with the same fields and extraction rule as `executive_profile` |

Write the **executive profile** in a few short paragraphs. Name what the character notices, what they tend to do and the circumstances that change their response. Use a central tension when supported records pull in different directions. Each paragraph names the records that warrant it and includes only claims those records support. Split paragraphs when their claims first become available at different cutoffs. Section 22 defines how to write each paragraph once.

### 9.4 Analytical records

† marks an evidence-bound field.

| Record | Fields beyond the shared ones | Notes |
|---|---|---|
| `STATE` | `summary`, `selectors` (optional: role, resources, control state), `changes` (when recording a transition, a list of `{key, text†, cause, evidence}`) | `cause` uses the Method Section 10 list. Mark `REVEALED_NOT_NEW` only on the evidence MACRP Section 7.4 requires |
| `HIST` | `event`, `meaning_to_character`† | Only events that later conduct depends on. The model is not a plot summary |
| `KNOW` | `proposition`, `stance`, `story_truth`, `accessibility`, `acquired_by`, `reader_learns` (optional), `withheld_from` (optional) | Section 10.4. `accessibility` and `acquired_by` are not needed for `UNAWARE` |
| `DISP` | `statement`†, `holds_across`, `bounds` | Needs recurrence. One occurrence is an observation |
| `MOT` | `statement`†, `yields_to` (optional list of `{record, when†}`) | Omitted if no scene shows this motive giving way. A priority is never guessed |
| `APPR` | `notices`, `reads_as`†, `misreads` (optional)† | May condition several rules |
| `RULE` | Section 12 | |
| `INT` | Section 14 | Core statement: `when` |
| `REL` | Section 13 | |
| `LIFE` | `statement`, `category`, `audience` | `category` uses MACRP Section 6.3. One choice is `SITUATIONAL_CHOICE` |
| `ABIL` | `ability`, `shown` (`SHOWN`, `CLAIMED`, `NOT_SHOWN`), `limits`, `willingness`† | Can and will are separate claims |
| `STRESS` | `conduct`, `onset`†, `recovery` (`{conditions, helped_by, afterwards}`), `rule_modifiers` (optional) | Never the baseline |
| `CTR` | `what_happened`, `against` (rule or disposition IDs), `effect` (`BOUNDS`, `WEAKENS`, `OPEN`) | |
| `LIMIT` | `statement`, `kind` (`EVIDENCE_BACKED`, `EVIDENCE_GAP`, `CARICATURE_GUARD`), `applies_to` (record IDs, domains or `GENERAL`) | The first two are the Method's two kinds of limit. `CARICATURE_GUARD` names a tempting error. Only `EVIDENCE_BACKED` says anything about the character, and it requires `evidence`; the others may name `records` instead |
| `XFER` | `bridge`†, `source_rules`, `target` (`{domains, conditions}`), `supported`, `unsupported`, `rivals`, `support` | The reasoning follows Method Section 11.1. Link the full argument if it lives elsewhere |
| `PERM` | `reason`, `scope` (`{domains, toward, distance_through, states}`, the last two optional), `behavior`, `voice`, `records` | Section 18. No `evidence` or `span` of its own; both come from the `records` it names |
| `ABST` | `question`, `why`, `missing`, `would_resolve`, `scope`, `records` | As `PERM` |
| `READ` | `reading`, `disposition` (`PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT`, `OPEN`), `reason`, `replaced_by`, `claim_record` | Points to the claim-revision ledger. It does not copy it |
| `NOTE` | `records` (those it bears on), `bearing` (`QUALIFIES` or `CONTEXT`) | Authored argument, as long as it needs to be. Its explanation is its core statement. One that `QUALIFIES` travels with every record it names. One that gives `CONTEXT` is optional reading |

**Do not restate.** If a fact already has a record, link to it. Repetition inside an argument in prose is fine; the same fact in two structured records will drift apart.

## 10. Time

### 10.1 Four questions, four clocks

| Clock | Question | Recorded as |
|---|---|---|
| Story | When is this true in the story? | `span`, in the story order |
| Evidence | Where does the source disclose it? | `position` on each `EV`, in the disclosure order |
| Character | When does the character learn it, and can they reach it? | `KNOW` records |
| Analyst | What had the analyst already read? | `evidence_basis.analyst_exposure`, and exposure on each test |

Publication, release and unlock positions are further orders, declared when they differ. Record history is a matter for Git and Section 21.

### 10.2 Orders and branches

`declarations.orders` names each order and lists its positions. A linear work may declare that both orders are the same.

```yaml
orders:
  disclosure: {basis: reading order of the admitted edition, positions: [V1, V2, V3]}
  story: {basis: dated by internal reference, positions: [P0, V1, V2, V3]}
```

- Orders are never assumed to agree. A flashback read in V3 about childhood has the disclosure position `V3` and the story period `P0`.
- A position stands for the end of its unit: "as of V3" means having finished V3.
- Positions are declared as finely as the model needs. If a volume contains both a mistake and its consequences, declare chapters.
- A position outside the declared order is **incomparable**. A tool reports that and does not guess.
- `branches` declares routes, alternative timelines and variant continuities as `{id, from, at, positions, exclusive_with}`. Positions before the split are inherited. Exclusive branches are never pooled.
- A separate adaptation continuity is normally a separate model. It never corroborates the source continuity (MACRP Section 7.1).

### 10.3 Period of a record

```yaml
span: {valid_from: V1, valid_until: V3, closed_by: [EV-19]}
```

| Field | Rule |
|---|---|
| `valid_from` | Story position, or `{at, bound: AT_OR_BEFORE}` when it is in force by then and its start is unknown, or an absence marker |
| `valid_until` | The first story position at which it no longer holds, or `null` while open |
| `closed_by` | Evidence for the ending. Required when `valid_until` is set. That a character stops appearing is not an ending |
| `closures` | Instead of the two fields above, when branches end it differently: a list of `{branch, valid_until, closed_by}` |
| `asserted_through` | Optional. The last story position for which the author claims it, when the analysis was limited to a stretch and nothing shows an ending |

First support, last support and `evidence_through` are **derived** from the positions of the cited evidence. They appear only in generated output and MUST NOT be typed. Hand-typed values were found to exceed the last cited unit, and to hide valid states.

### 10.4 Character knowledge

A `KNOW` record keeps four things apart:

| Field | Values |
|---|---|
| `stance` | `KNOWS`, `BELIEVES`, `SUSPECTS`, `DOUBTS`, `UNAWARE`, `UNRESOLVED` |
| `story_truth` | `TRUE`, `FALSE`, `UNRESOLVED` |
| `accessibility` | `ACCESSIBLE`, `UNATTENDED`, `SUPPRESSED`, `LOST`, `UNRESOLVED` |
| `reader_learns` | The evidence that settles `story_truth` for the reader. Required when that is later than the record's first support |

A false belief is `BELIEVES` with `FALSE`. It can motivate conduct while the character holds it. `KNOWS` requires `TRUE`. Until all the `reader_learns` evidence is disclosed in the query scope, retrieval shows `story_truth` as `UNRESOLVED`, and `KNOWS` as `BELIEVES`: whether a belief is true is often the later revelation itself. Close the old belief when evidence shows it ceased to apply. Open a new `KNOW` when evidence establishes what the character came to believe or know. A boundary limits what evidence the model uses; it never limits what the character knows (MACRP Section 7.4).

### 10.5 Hard cases

| Case | Representation |
|---|---|
| Flashback, recap, retelling | Its own `EV`, with `re_presentation_of`. It dates and may enrich the occurrence, and is not independent support |
| Later revelation of an earlier trait | `span` starts in the earlier period; the evidence keeps its later position |
| Later development | A new record for the new period, `revises.kind: SUCCESSOR_STATE` |
| Retrospective reinterpretation | A new record, `revises.kind: REINTERPRETATION`. The earlier reading stays available for earlier cutoffs |
| Unreliable narrator | `SOURCE_ATTRIBUTED`, with the narrator as `source_voice` on the `EV`. If contradicted, a `KNOW` or `READ` record says so |
| Two witnesses disagree | Both `EV` entries, and `UNRESOLVED` unless the source settles it |
| Live-service update | Source build on the `EV`, with the builds in order under `declarations.orders.build`. A changed text of the same scene is a new entry with `variant_of`. It counts once with the original |
| Undated event or card | `position` holds the release position, which is usually known. The record's `valid_from` holds the absence marker, and the record is `UNPLACED`: it never enters a dated answer as fact |

## 11. Evidence and provenance

### 11.1 The chain

> **occurrence in the source → reviewed analytical claim → record or rule in the model → independent test result**

Each arrow is a link to an ID, and no layer is a substitute for the one before it. An `EV` entry is one of two kinds:

- `OCCURRENCE`: one depicted happening, in one witness, at one locator;
- `CLAIM`: a reviewed finding in the project's ledgers or readings, with `rests_on` naming the occurrences it was drawn from.

### 11.2 Evidence entry

| Field | Rule |
|---|---|
| `id`, `kind` | Required |
| `project_ref` | The project's existing occurrence, claim or ledger ID. Required where one exists |
| `source_id` | The witness, as named in the project's source register |
| `continuity` | Required |
| `source_type` | Source class under the project's admission rules |
| `edition_or_build` | Edition, printing, cut, release or game build |
| `locator` | The project's native locator, in the grammar for its medium (Section 11.4) |
| `position` | Disclosure position, or an absence marker. For a `CLAIM` it is derived: the latest position in `rests_on`. Its continuity, branch and build must also be those of the entries it rests on |
| `story_position` | When the depicted event happens, if that differs from where it is disclosed, as in a flashback |
| `route` | `DS`, `DB`, `NI`, `RB`, `OS`, `PF` or `INF` (Method Section 4), or the project's mapped equivalent. A `NOT_APPLICABLE` marker for a presentational feature that is none of these, such as music, editing or framing (Section 16) |
| `source_voice` | Who speaks, narrates or reports. Required for `NI`, `RB` and `OS` |
| `lane` | The lane in which the cited observation was made: `TEXT`, `STILL_IMAGE`, `BUNDLE_MEDIATED`, `CONTINUOUS_AV` |
| `observed_as` | Required in the audiovisual lanes: `CAV`, `AO`, `AM`, `FRM`, `TXT` or `HL`, the observation classes of the [audiovisual method](GENERIC_CONTINUOUS_AUDIOVISUAL_ANALYTICAL_METHOD.md), or the project's equivalent. A measurement (`AM`) supports a measurement, not a description of how a voice sounds |
| `attribution` | `CHARACTER_CONDUCT`, `PRESENTATION` or `UNRESOLVED` (Section 16). Required for manga and audiovisual entries. Omitted elsewhere, it means that the entry does not rest on presentation |
| `observation` | A short paraphrase of what the source presents at that place. It reaches the respondent, so it mentions nothing disclosed later |
| `inspection` | How this model's author reached it (Section 11.3) |
| `record` | `{path, commit, anchor}` of the analytical record. Required for `CLAIM`, and for `inspection: PROJECT_RECORD` |
| `rests_on` | Occurrence entries. Required for `CLAIM` |
| `re_presentation_of`, `variant_of` | The original occurrence; the same scene in another build or edition |
| `branch` | The branch on which the source presents it |
| `opportunity` | Required when the entry supports an `EVIDENCE_BACKED` limit: what real opportunity the situation gave |
| `review` | Optional before independent review. When recorded, `{by, role, result, record}` of the check, or an absence marker |

**Shared fields.** Most entries in a model repeat the same source details. Declare them once, under a name that says what the source is:

```yaml
declarations:
  evidence_defaults:
    v1-text:
      source_id: LP-V1
      continuity: synthetic-novel
      source_type: Primary text
      edition_or_build: First edition
      lane: TEXT
      inspection: SOURCE_OPENED
```

An entry with `use: v1-text` takes those fields. A value in the entry itself replaces the shared one, and the parts of `record` are filled in one at a time, so an entry can share a path and commit and give its own anchor. `id`, `kind`, `project_ref`, `locator`, `position`, `story_position`, `observation`, `rests_on`, `opportunity` and `review` belong to one entry and are never shared. Use a separate set for each way the evidence was reached, so that `inspection` stays true for every entry that uses it. An entry with shared fields means exactly what the same entry written out in full means.

### 11.3 How the author reached the evidence

| `inspection` | Meaning |
|---|---|
| `SOURCE_OPENED` | The author inspected the cited passage, page or footage, in the stated lane |
| `PROJECT_RECORD` | The author relied on a named project reading or ledger |
| `SECONDARY` | The author relied on something outside the project's accepted analysis |
| `UNVERIFIED` | Not checked, or not recorded |

`lane` describes the observation, and `inspection` describes the author. A text-only author citing a project's audiovisual reading writes `lane: CONTINUOUS_AV` with `inspection: PROJECT_RECORD`. Writing `SOURCE_OPENED` there would misstate what was done. `evidence_basis.lanes_inspected` lists only the lanes of `SOURCE_OPENED` entries.

**Captions and scripts are not the whole source.** They can leave out who is speaking, where the scene takes place and what is seen. A model of an anime, film, game or audio character that rests on captions, subtitles or script text MUST either be checked against the audiovisual evidence, meaning the project's audiovisual ledgers and readings or the recording itself, or say that it was not. Record this in `evidence_basis.audiovisual_check` as `{state, record, note}`. `state` is `CHECKED`, `PARTLY_CHECKED`, `NOT_CHECKED` or `NONE_AVAILABLE`, `record` names what it was checked against, and `note` says which entries were covered. For anything but `CHECKED`, the scope sentence under the title says so too.

### 11.4 Locators

| Medium | A locator normally identifies |
|---|---|
| Prose | Volume, chapter or spine item, passage, edition |
| Manga | Volume, chapter, page, panel, edition |
| Anime, film | Episode, scene, timestamp range, cut or release |
| Audio drama | Track, timestamp range, release |
| Games | Story or event ID, node, route, build |
| Performance media | Performance ID, work, timestamp range, performer or motion source |

UCRM imposes no coordinate grammar. Coordinates that depend on an extraction (paragraph counts, spine offsets, line numbers) shift when the extraction is redone, so an entry SHOULD also carry a stable `project_ref` that resolves to a record of the witness and its digest. New models MUST NOT cite bare line numbers. A repository reference names path, full commit and anchor; a branch name is not a reference.

### 11.5 Counting support

- Support is counted in distinct occurrences. Re-presentations, variants, several documents about one scene and several `CLAIM` entries resting on one occurrence count once.
- `UNSUPPORTED`, `SECONDARY` and `UNVERIFIED` material cannot raise a rule above `OBSERVED`. Neither can presentation (Section 16): a melody that returns in the score is not a second occasion on which the character acted. For the same reason it does not count toward the recurrence that a `DISP` record needs.
- Generated text, model outputs, scenario answers and other reconstruction models, declared or not, are never evidence entries.
- An entry used by several records is listed with all of them in the shared-evidence report ([`audit_model_provenance`](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#tools-and-diagnostics)). When its reading changes, every one of them is reviewed.

### 11.6 What stays out

Observations paraphrase. Quote only where the exact wording is the evidence, and then briefly, within the project's quotation practice (MACRP Section 6.6). A model MUST NOT contain extended source passages, scripts, transcripts, media, private paths or restricted evidence, and it is not a substitute for the source.

## 12. Decision rules

A rule says: *when the character perceives this, in this state, toward this person, these responses become more likely and those less, unless.* It describes a tendency. It is not an instruction, and nothing in it licenses certainty.

| Field | Content | At `OBSERVED` | Above |
|---|---|---|---|
| `title`, `summary` | What the character tends to do, in plain words | Required | Required |
| `applicability` | `{states, domains, toward, setting}`. `toward` is `[GENERAL]` or a list of persons | Required | Required |
| `trigger` | `{perceives, requires_knowledge}`: the condition **as the character perceives it**, and the `KNOW` records whose propositions the character must affirmatively hold | Required | Required |
| `response` | `{likely, also_plausible, unlikely}`, each a list of statements. If order matters, the statement says so | `likely` | `likely`, `unlikely` |
| `maturity` | Method Section 10 | Required | Required |
| `support` | List of `{distance, confidence, part, note}` | Required | Required |
| `appraisal` | What the situation means to the character†, with optional `records` | Optional | Required |
| `priorities` | `{favors, over, when†}`. Items are `MOT` or `DISP` IDs, or a short statement when no record fits | Optional | Required |
| `counterconditions` | What inhibits, overrides or reverses it† | Optional | Required |
| `characteristic_errors` | How the character gets this wrong†, worded as often as it is shown | Optional | Optional |
| `rivals` | List of `{key, explanation, predicts_differently, would_decide, evidence, against}` | Required | Required |
| `disconfirmed_by` | Observations that would count against it, given an opportunity | Required | Required |
| `promoted_by` | `VAL` IDs | | For `PROMOTED_POLICY` |

Method Section 10 asks every rule for an alternative explanation and a disconfirming observation, so these are required at every level. Required fields may hold absence markers (Section 8), so a rule taken from an older model need not have a rival invented for it.

1. **An observation is not a rule.** What was seen once, or in one kind of context, stays `OBSERVED`, takes the short form above, applies to that kind of situation and recipient, and MUST NOT be worded as a disposition.
2. **`CANDIDATE_POLICY`** needs recurrence across distinct occurrences and more than one context, or an explicit establishment in the source. **`PROMOTED_POLICY`** needs a qualifying test under MACRP Section 7.3, or the project's own standard.
3. **A useful rule excludes something.** `unlikely` names a response that a reasonable reader would otherwise expect. If it, `rivals` or `disconfirmed_by` is absent-marked, the rule cannot become `PROMOTED_POLICY`, and the reading form shows the gap.
4. **`also_plausible` is another response. `rivals` is another explanation of the same response.** They are not interchangeable.
5. **Confidence is given per distance.** When one prediction carries different confidences, `part` says what each covers: high that she will notice the injury, low on what she will say about it.
6. **Unknown priority stays unknown.** If the evidence does not show which motive wins, `priorities` says so.
7. **Determinacy is not a rule field.** How many responses remain depends on the scenario. It is judged in Section 18.
8. **A rule reaches no further than the scenes behind it.** Two scenes with low stakes do not show what the character does when much is at stake. Say in `applicability.setting` what the supporting scenes have in common, and in `support` what they leave untested.

## 13. Directed relationships

A `REL` record is about one person's conduct toward another in one period. The reverse direction is another record, normally in the other person's model.

Required: `title`, `toward` (a declared person), `summary`, `span`, `evidence`. Optional statements, used where the evidence supports them: `regard`†, `trust`†, `disclosure`†, `dependence`†, `refusal`†, `role`. There is no obligation to fill a slot, and a relationship better told as a change is told in its explanation.

`rule_modifiers` connects the relationship to the rules it changes. `STATE`, `STRESS` and `VOICE` records may carry modifiers with the same meaning.

```yaml
rule_modifiers:
  - rule: RULE-02
    operation: MODIFY_RESPONSE
    effect: {text: "He says what is wrong instead of checking alone.", status: ANALYTICAL_INFERENCE, evidence: [EV-07]}
    when: {text: "They are alone.", evidence: [EV-07]}
    mediated_by: []
```

| `operation` | Meaning |
|---|---|
| `CONDITION` | Toward this person the rule applies only when `when` holds |
| `MODIFY_RESPONSE` | The trigger and appraisal stand; the response changes to `effect` |
| `SHIFT_THRESHOLD` | The same response comes sooner, later, more or less readily, as `effect` says in words. This includes being prompted into it, or freed from holding back |
| `REORDER_PRIORITIES` | A different motive wins; `effect` says which |
| `SUSPEND` | The rule does not apply while `when` holds |

`mediated_by` names a third person whose presence or act brings the change about. Modifiers inform a reader's judgment. They are not executed, they carry no weights and their list order means nothing.

## 14. When records pull in different directions

An `INT` record states what is known when two or more rules apply together:

`rules` (two or more), `when`, `outcome`, `prevailing` (for `PREVAILS`), `note` (optional).

| `outcome` | Meaning |
|---|---|
| `PREVAILS` | The evidence shows one winning under `when` |
| `JOINT` | Both shape the response, and the note says how |
| `UNRESOLVED` | The evidence does not decide |

- There is no default order. More specific, later or better-supported records do not automatically win.
- Whether two responses are compatible is a reader's judgment. The author reviews rules that share a state, domain and recipient. When two such rules are delivered together without an `INT` record, the scenario packet marks them "interaction not recorded". The same applies to two modifiers of one rule.
- A `LIMIT` of kind `EVIDENCE_BACKED` and an `ABST` condition bound every rule in their scope. If a rule cannot be reconciled with one, the model has a defect to resolve, not a priority to assign.
- A documented exception is never averaged into its rule.

## 15. Communication

Speech follows decision (Method Section 10). These records say how the character speaks once the model has said what they are trying to do.

| `VOICE` field | Content |
|---|---|
| `linguistic_identity` | Self-reference, sentence forms, register, vocabulary, in the source language. For `NONVERBAL`, characteristic expression and movement |
| `layer` | `WRITTEN_SPEECH`, `INTERIOR_NARRATION`, `PERFORMED_VOICE` or `NONVERBAL` |
| `recipient_profiles` | `{toward, during, address, register, features}` by person or audience. `during` (optional) lists `STATE` or `REL` records, and the profile is returned only while one of them is in force, so that an old manner of speaking is not offered for a changed relationship |
| `situational_modifiers` | How it changes with emotion, formality or setting |
| `negative_constraints` | "Would sound wrong if", as statements with evidence |
| `reading_cautions` | Warnings to the interpreter, such as not taking a soft sentence ending for consent |
| `language_basis` | `ORIGINAL`, `TRANSLATION` or `MIXED`, with the edition |

- Each record has one layer. A `PERFORMED_VOICE` record, and any claim about delivery, gesture over time or timing, MUST cite at least one entry made in a lane that [the lane policy](../source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md) allows to support it. A manga or novel supports none. Interior narration is not speech, and the model MUST NOT have a character voice private thought aloud.
- Voice claims rest on the source language. A profile with `language_basis: TRANSLATION` describes the translation, and may not support wording.
- In audiovisual sources, writing, performance and staging are kept apart (Section 16). In song, the lyric belongs to the song unless the source makes it the character's own speech.
- Attested wording is quoted sparingly, with an `EV`. Invented wording appears only in a worked application (Section 18), labeled, and never here.

## 16. Medium extensions

The core is the same for every medium. A model lists the extensions it uses in `identity.medium_extensions`, and extension fields go under `extensions.<name>` on the record they qualify.

| Extension | Fields |
|---|---|
| `prose` | `focalization`, `narrator_reliability`, `thought_speech_gap`, `representation` (direct speech, free indirect, summary) |
| `manga` | `panel_evidence`, `expression`, `attribution_confidence`, `rendering_register` (comic distortion is framing, not event) |
| `av` | `delivery`, `gesture_and_gaze`, `silence_and_timing`, `staging_or_editing` |
| `interactive` | `route`, `variant_or_event`, `agency`, `build`, `mechanic` |

**Conduct, presentation and what they support.** A work characterizes people through what they do and also through how it shows them. This holds in every medium. Four things are kept apart:

| What it is | How it is recorded |
|---|---|
| Conduct that takes place in the story, including how a line is audibly spoken, and a song that the character performs there | An `EV` with `attribution: CHARACTER_CONDUCT`. It can support a `DIRECT_OBSERVATION` of the conduct |
| A feature of the presentation: nondiegetic score and its reprises, the arrangement or editing around a performance, cuts, framing, color, drawn emphasis; in prose, a narrator's irony, juxtaposition, chapter order | An `EV` with `attribution: PRESENTATION`. What is observed directly is that the work does this |
| What that feature suggests about the character | A statement in a record, with the status `ANALYTICAL_INFERENCE` or `HYPOTHESIS`, citing the entry |
| Conduct and presentation that cannot be separated, or sound whose place in or outside the story is unclear | `attribution: UNRESOLVED`. It supports what presentation supports, and no more |

A dream, memory image or imagined conversation that the work gives as the character's own is depicted inner experience. It is recorded like narrated thought: the experience is the character's, and what is imagined did not happen.

**Presentation is not by itself an event in the story, something the character knows, or direct evidence of an inner state. It may support a qualified inference about the character.** A reprise may tie a present moment to an earlier self. A cut may set stated confidence against visible hesitation. A silence may change what a polite line is doing. Such an inference is legitimate when:

1. the observation was made in a lane that [the lane policy](../source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md) allows for it;
2. `presentation_basis.connection` says why this feature bears on this character here. It is a statement, with its own evidence where it asserts a further fact about the work. If no reason can be given, there is no inference to record;
3. `presentation_basis.alternatives` names the serious rivals where the reading matters, and what each would lead one to expect elsewhere in the work: genre or production convention, emphasis for the audience, another character's viewpoint. A motif needs a plausible relation between its occurrences, not mere repetition;
4. the wording says what the work suggests, and the status is never `DIRECT_OBSERVATION`;
5. it stays in the continuity whose presentation it is. An adaptation's score says nothing about the novel's character.

Some records assert that something happened, is known or can be done: `KNOW`, `HIST`, `CTR`, `ABIL` with `SHOWN` and `LIMIT` with `EVIDENCE_BACKED`. Presentation alone supports none of them. It may support any other record about the character, but not a statement in that record that an event took place, such as `STRESS.conduct`. Nondiegetic music, symbolic images, comic distortion, editing and performance conventions are never recorded as literal events. The [continuous audiovisual method](GENERIC_CONTINUOUS_AUDIOVISUAL_ANALYTICAL_METHOD.md) and the project's own method govern the analysis itself.

`interactive.agency` separates `SCRIPTED`, `PLAYER_CHOICE`, `GAME_MECHANIC` and `AMBIENT_REPEAT`. A player's choice, a combat animation or a repeated idle line does not establish what the character prefers. The [game method](GENERIC_GAME_ANALYTICAL_METHOD.md) governs their use.

A project extension is named `x-<project>`. An extension MUST NOT redefine a core field, relax a core rule or carry a claim without a core record. Its text obeys the record's cutoff as an explanation does. A tool that does not know an extension keeps it and reports it.

---

# IV. Use

## 17. Selective retrieval

A **scenario packet** is the text prepared for one question from a model. It has a respondent part and an operator part. Keep the exact delivered text and record whether the respondent also saw any operator material. The [implementation contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#dated-selection) defines the reproducible selection and assembly contract, `ucrm-retrieval/1.0`.

### 17.1 Query

Name the subject, continuity, branch and build where applicable, story position S, evidence cutoff C, persons, domains, situation and mode. State the scenario’s distance from the evidence for each rule used to determine a scoped permission, and for each domain that no rule covers (Section 17.4), or mark it unknown. A single position can serve as S and C only when the two orders agree.

| Mode | What the respondent can use |
|---|---|
| `AS_OF` (default) | Claims in force at S whose wording the admitted evidence supports by C |
| `FORECAST` | Only records whose entire basis is available by C. Record a retrospective masking exercise as masked. A prospective test requires a model frozen before exposure |
| `RETROSPECTIVE` | Claims about S that the source establishes by a separately named C. Identify what the reader learned later, what remained a belief or inference and what the character could access at S |

### 17.2 Which records qualify

Apply continuity, branch and build boundaries first. Resolve corrections and disclosed reinterpretations before checking a rule’s knowledge or state references. Test each claim’s period against S and its evidence and wording against C. A correction can remove an erroneous premise at an early cutoff without making its later replacement available there. A successor state has its own period.

A rule that requires a belief uses the character’s dated stance and access. An accessible false belief can explain conduct. Doubt, suspicion, lost access and lack of disclosure have different consequences. Use the [selection rules](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#eligibility) for the associated marks and withholding.

Apply the same cutoff to the visible profile. Return a paragraph whole, in the author’s words, only when its wording qualifies. In a retrospective packet distinguish a later account of an earlier event from an event that occurred after S. Give the account its source attribution and preserve the claim’s epistemic status. Keep later events outside the evidence for conduct at S.

### 17.3 What must travel with a rule

Select the records for the question, then follow their mandatory links until no more are reached. Keep dated evidence, counterexamples, limits, modifiers, competing rules and unresolved interactions with the claim they qualify. A permission’s basis and state restrictions, and a voice profile’s `during` records, determine whether those items qualify. Register those dependencies for validation even when their full records need not reach the respondent. The [dependency tables](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#dependency-traversal) distinguish delivered records, qualification dependencies, evidence and optional context.

### 17.4 Assembly order

Identify the model and query, then give the qualifying state and profile, relevant knowledge, scenario conditions, rules, modifiers, counterexamples, voice and permissions. Include the short evidence observations that let a respondent judge the distance from what the source shows. If space runs short, remove optional material first, then whole rule groups. If the first rule cannot fit with its required context, report the size needed.

Beside each rule, name the occasions that it rests on and give their number: the scenes, up to S and shown by C, in which the character does what the rule’s summary says. Several entries from one scene count once. An entry cited only for a consequence, an error or an exception does not count. List an occasion that falls after S separately, as later than S.

**Check coverage one domain at a time.** A rule **covers** a domain of the question when it is returned in full and carries none of `KNOWLEDGE_NOT_HELD`, `OUTSIDE_STATED_STATE` and `UNPLACED`, nor `NO_TRANSFER_RECORD` for that domain. A rule that fits one of two domains does apply, to that one. Keep any marked rule with its mark.

For each domain that no rule covers, say so in the packet. For that domain, start from the beliefs, dispositions, motives and appraisals that the state names in `about`, with any others in force that bear on it. Test permissions, abstentions and limits directly against the domain and the persons present, whether or not a transfer record exists, because there is no rule to lead to them. If no permission matches, use the default permissions (Section 18.4). **No rule applies** when no domain of the question is covered.

### 17.5 Two audiences

Give the respondent what could be supported by C, including safe notices where a known exception affects a rule. Give the operator the record IDs and reasons behind withheld material. The respondent’s packet includes Sections 18.1–18.3 and its permission meanings, or access to those instructions. Reading the full model exposes the respondent to its full boundary. For an earlier cutoff, deliver the filtered paragraphs and records. The [assembly contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#assembly-order) specifies the remaining fields and marks.

## 18. Applying a model to a scenario

*Sections 18.1 to 18.3 are written for the respondent and stand alone. A scenario answer is derivative. It is never evidence and never changes the model.*

### 18.1 Answering

1. Answer from the scenario packet and the question. What the scenario packet does not state is not established at that point. If you recognize the work, say so, and do not use what you remember.
2. A rule describes a tendency, seen from the character's side. It is not an instruction, and it fires only if the character would perceive its trigger.
3. An executive-profile passage gives orientation. Predict from the records it names. If the question turns on something that the scenario packet lists and does not contain, such as another rule, answer what holds without it and name what is needed.
4. Take the state, the person present and what the character knows before choosing a rule. Read each rule with its exceptions and modifiers. If the scenario packet says that no rule applies, or that none covers one part of the question, reason about that part from the state, beliefs and motives it gives. Offer the result as a hypothesis, and keep the main alternative.
5. Check the marks on each rule (Section 18.2). Do not fill a marked gap with an assumption, unless you state the assumption and what follows if it is wrong.
6. Give the response families that remain and what separates them, what is unlikely, the determinacy, the distance and confidence, the assumptions, and what would change the answer.
7. Treat behavior and wording separately. Good evidence for what someone would decide is not evidence for how they would phrase it.

A **response family** is a group of answers that come to the same choice. **Distance** is how far the question lies from the evidence shown: `D0` the attested situation, `D1` a close variant, `D2` a new situation in the same world, `D3` another setting, which also needs its chronology, relationships and setting stated (Method Section 11). If the scenario packet gives no confidence, judge the distance from the evidence and report confidence as `OPEN`.

What someone did not do in one scene is not something they do not do.

Look at how many occasions a rule rests on, and at what they have in common. A scenario packet that lists no exception shows only that none was recorded by then. If the question goes beyond what those occasions have in common, for example in what is at stake, in who is present or in what is asked of the character, the rule does not decide between response families by itself. Keep the contrary family, and say what would bring it about.

An evidence entry marked `PRESENTATION` describes how the work shows the character, such as a cut or a line of narration. It is not something the character did or knows. `UNRESOLVED` means that the two could not be told apart.

### 18.2 What a marked rule can still do

These marks come with the scenario packet:

- `KNOWLEDGE_NOT_HELD`: at this point the character does not hold something that the rule needs.
- `OUTSIDE_STATED_STATE`: the rule was stated for another phase of the character's life.
- `BEYOND_ASSERTED_PERIOD`: the author claimed it only up to an earlier point.
- `BASIS_INCOMPLETE`: something that the rule depends on, or a condition that limits it, in the field named, is not established here.
- `NO_TRANSFER_RECORD`: the rule comes from another area of life, and the model gives no reasoning for carrying it over.
- `UNPLACED`: the record has no known date.

A returned rule may **inform** the picture of the character. To **support a prediction** about the character, or to **decide** between response families, it needs more. These are three uses, not grades. The limits below are expressed through the existing permission and determinacy values, and no further label is reported.

| Mark | Can it support a prediction? | Can it decide between families? |
|---|---|---|
| None | Yes, within the permission and distance | Yes, unless the question goes beyond what its occasions have in common (Section 18.1) |
| `KNOWLEDGE_NOT_HELD` | No prediction that assumes the knowledge. It may say what would follow if the character learned it. Nor does it show that the character would act otherwise | No |
| `OUTSIDE_STATED_STATE` | Only as a hypothesis, with a reason from the scenario packet why the mechanism should still hold in this state | No |
| `NO_TRANSFER_RECORD` | Only as a hypothesis that is argued in the answer: what the two situations share, what differs, a rival reading, and what would count against it (Method Section 11.1) | No |
| `BEYOND_ASSERTED_PERIOD` | Yes, on the stated assumption that nothing has changed | Only on that assumption |
| `BASIS_INCOMPLETE` for a field of `applicability` | Yes where the question matches the occasions listed beside the rule in what the field describes, such as place, activity or recipient. Elsewhere only as a hypothesis that says a limit on the rule may be missing | Only where the question matches those occasions in that respect. A missing limit does not mean that there is none |
| `BASIS_INCOMPLETE` for any other field | Yes for what the rule still says. No for anything that rests on the missing field, such as why the character acts, or which motive wins | Not if the choice turns on the missing field |
| An exception or limit is attested, wording not established | Yes | Not if the exception could apply here. It must be assumed to, unless the scenario packet shows otherwise |
| Interaction not recorded, or recorded as `UNRESOLVED` | Yes, each rule for its own response | Not if the two responses exclude each other |
| Confidence not established | Yes. Report the confidence as `OPEN`. A missing grade is never read as a good one | Yes, if the rest decides |
| `UNPLACED` | No. It may inform | No |

**For every mark, ask whether what is missing could reverse the answer.**

- **If it could not**, say why, and answer.
- **If it could**, narrow the claim, or keep the contrary family and name the missing condition (`BRANCHED`), or decline that point (`ABSTAIN_ON_CLOSURE`).

Decline the point and not the whole question. A mark on one rule takes nothing from what other rules or limits support by themselves. It is usually still possible to say what is unlikely, what holds either way and which condition separates the families. Hedging where the evidence is adequate is a failure too (MACRP Section 10.4).

### 18.3 Determinacy

**Determinacy** says how many response families remain once the scenario's conditions are applied:

| Value | Use when |
|---|---|
| `NARROWLY_DETERMINED` | One response family clearly dominates |
| `BRANCHED` | Two or more remain, and the answer names the condition that separates them |
| `OPEN_FIELD` | The model excludes more than it selects |
| `ABSTAIN_ON_CLOSURE` | Answering would settle something the evidence keeps open, or needs evidence that is not here |

It describes one answer, or one part of an answer. It is not confidence, a grade or a property of the rule, and it does not replace the reasoning that Method Section 11.1 asks for in words. An underdetermined scenario MUST return more than one family, or an abstention. The likeliest-sounding single answer is not a default.

### 18.4 Permission

A `PERM` record states in advance how far a model may be used in a scope. Each column runs from the widest to the strictest. These names and those of Section 18.3 come from the [Classroom of the Elite project's behavioral reconstruction protocol](../../series/classroom-of-the-elite/00%20Frameworks%20and%20Methods/COTE_BEHAVIORAL_RECONSTRUCTION_PROTOCOL_THROUGH_Y2.md), the only place in the repository that had defined them.

| `behavior` | | `voice` | |
|---|---|---|---|
| `PORTABLE_BOUNDED` | Character-specific prediction across differing contexts | `VOICE_REALIZATION_BOUNDED` | A conservative line may be written |
| `CONTEXT_ANCHORED` | Only where the situation overlaps the evidence | `VOICE_REGISTER_ONLY` | Register and speech act, no idiolect |
| `STRUCTURAL_ONLY` | Role, obligations and exclusions, no personal motive | `VOICE_PARAPHRASE_ONLY` | What is conveyed, not the words |
| `ABSTAIN_CHARACTER_SPECIFIC` | No character-specific prediction | `VOICE_ABSTAIN` | No line |

**Default permission** is `CONTEXT_ANCHORED` for behavior and `VOICE_PARAPHRASE_ONLY` for voice. Determine permission separately for each domain of the question. Test every selected rule that is not marked `NO_TRANSFER_RECORD` for that domain and, where no rule covers it, also the domain itself. Take the strictest behavior value and the strictest voice value found for the domain. Conduct or wording that falls in two domains follows the stricter of the two.

A `PERM` can grant its stated values only when its domain, recipient, state, basis and any distance ceiling match the query. `distance_through: D2` includes D0, D1 and D2 and excludes D3. Use the assessed distance for this rule in this question, or for the domain where the domain itself is tested. When every qualifying permission is known, take their strictest values in each column. If none qualifies, start from the defaults. When a potentially matching permission has unknown distance or state, or its basis is withheld by C, cap those values at the stricter of that permission and the defaults. A definitely out-of-scope permission has no effect. Give only the effective values to the respondent and the matching decisions to the operator. An applicable `ABST` declines its question even where a `PERM` would allow it. If it matches in everything but an unknown distance, treat it as applicable. It declines its own question and leaves the rest open. Under `CONTEXT_ANCHORED`, offer a cross-domain transfer only as a hypothesis.

Behavior and voice are always given separately. A permission is the author's bound on use, not the evaluator's scenario readiness, and it MUST NOT be reported as one. No mark widens it.

### 18.5 Recording an application

An application (`APP`) is kept outside the model file, normally beside the validation records. It records: the question; the assumptions made, including those the scenario left open; S, C and mode; the records used, by ID, with their marks and how each mark was handled; distance; the response families and what separates them; what is unlikely; determinacy; permission; what would change the answer; and `ground_truth`, normally `NO_GROUND_TRUTH`.

**Worked examples** are allowed when they show how records combine. They are labeled hypothetical, kept in a companion document as applications are, and cite the records they use. Prefer pairs in which one condition changes.

---

# V. Validation and change

## 19. Three layers of checking

| Layer | Asks | Examples | Can a program do it? |
|---|---|---|---|
| Structural | Is it well-formed? | Schema, unique IDs, resolving references, comparable positions, no evidence after a cutoff, closure complete, digests equal | Yes |
| Analytical | Is it right? | Do the passages support the wording? Are occurrences independent? Is counterevidence missing, or a rival ignored? Is a state collapsed, or continuity mixed? | No. A person or agent reads the source |
| Operational | Does it work in use? | The MACRP Section 10.2 test battery, retrieval fidelity, calibration and abstention | Partly |

**Structural conformance MUST NOT be reported as fidelity.** The reverse also holds: a model may pass scenario tests and still cite passages that do not support its sentences. One examined model passed eight of nine sealed questions, and a later reread of its passages still changed 39 of its entries. Report the layers separately.

Analytical checks use the Method Section 17 results per record. Operational tests use MACRP Section 10 as it stands, including its outcome vocabulary, controls and scoring. This specification adds no test and no pass mark. Report counts with denominators, never percentages (Method Section 18).

## 20. Validation records

Keep validation in the named validation home after publication. A `VAL` record identifies the test, exact target, reviewer and exposure, result, scope and limitations. For an operational test, retain the frozen question, delivery mode, selected records, query and exact respondent packet. Record shared context when assessing independence. The [validation contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#validation-records) defines the fields, digests and comparisons for `CURRENT`, `CARRIED`, `HISTORICAL` and `UNBOUND`.

A promoted rule must name a valid qualifying result it survived, with exposure acceptable under MACRP Section 7.3 or the project’s promotion standard. A result can support promotion when current, carried for that rule or shown by comparison with the tested version to cover the same rule and dependencies. If only the closure header changed, the promotion requires a revision entry naming who judged the change immaterial to the rule and why. If a record, qualification dependency, stub or evidence in the rule’s closure changed, return the rule to `CANDIDATE_POLICY` or `OBSERVED` until retested. Recheck structure after editing maturity, promotion links or evidence reviews.

“Independently verified” requires an error-free run of an approved validator on the exact file and a published source audit by someone other than the author. The audit covers all rules above `OBSERVED` and a stated sample of the rest. State what was checked and by whom. A model can be used with no current test result when its validation record makes that clear.

## 21. Revision

### 21.1 What a change does

| Kind of change | Record ID | Claim transition | Earlier results |
|---|---|---|---|
| `INITIAL`: the first version | New | None | None |
| `EVIDENCE_ADDED`: a new occurrence, same proposition | Kept, `rev` raised | `STRENGTHEN`. A second look at an occurrence already cited is `PRESERVE` | Historical |
| `COUNTEREVIDENCE_ADDED`: an occurrence that does not fit | Kept if the proposition stands; a `CTR` is added | `DOWNGRADE`, `REVISE` or `OPEN` | Historical |
| `NARROWED`: the scope or certainty is reduced | Kept if the proposition is the same within narrower bounds; otherwise new | `DOWNGRADE` or `REVISE` | Historical |
| `CORRECTED`: a factual error | Kept for a detail; new with `revises.kind: CORRECTION` if the proposition changes | `REVISE` | Historical |
| `DEVELOPMENT`: the character changed | New record, `SUCCESSOR_STATE`. The old one is closed | None; both stand | Historical for the old record, whose period now ends |
| `PRIOR_STATE_REVEALED`: something already true is disclosed | New record with an early period and late evidence, linked by `REINTERPRETATION` if it replaces a reading | Usually `REVISE` | Historical for what it replaces |
| `REJECTED`: the reading is withdrawn | Record removed, ID retired, `READ` record added | `REJECT` | Historical |
| `RELATIONSHIP_CHANGED` | As `DEVELOPMENT`, on the `REL` record | None; both stand | As `DEVELOPMENT` |
| `DOMAIN_ADDED`: a newly examined area of life | New record. An existing rule is widened only with evidence from the new domain, and the extension is a record of its own, with its own maturity, so that an earlier cutoff does not show it | A new claim | Kept for unchanged records only |
| `MATURITY_REVIEWED`: a rule promoted or returned, or a changed header judged not to bear on it | Kept, `rev` unchanged | None | Unaffected, except structural ones |
| `REPRESENTATION_ONLY`: the same content in another form | Kept, or mapped one to one | `PRESERVE` | Section 21.3 |

A closing date or added counterexample changes a record's closure, so results that depended on it become historical. That is intended: it prompts someone to ask whether they still hold. For a promoted rule, Section 20 says what follows.

The transitions follow MACRP Section 8.1, which governs if this table seems to say otherwise.

### 21.2 Recording it

Each `REV` entry gives `model_version`, `date`, `kind`, `records` (IDs, or `[ALL]`), `what` and `why`. Every entry after the first also gives `evidence`, `claim_record` (the ledger entry that authorized the change) and `also_reviewed`: the records that share the changed evidence or depend on the changed record, and what was concluded about each. A correction that skips this step leaves the same error elsewhere in the model.

- Unaffected records keep their IDs, wording and `rev`. Do not rewrite a model to match the style of one correction.
- **Same boundary, corrected content**: a new `model_version`. **Wider boundary**: a successor model, with prior records kept, closed or revised one by one.
- A model that has been cited is revised by issuing a successor with reciprocal supersession links (Method Section 13, MACRP Section 9.5). Those rules, not this one, decide when an in-place edit is allowed.
- `READ` records keep what was refused and why, so that a later analyst does not propose it again as new.

`model_version` tracks content, `schema_version` tracks this specification, and `authority.status` tracks standing. None of them changes another. A new schema version that alters meaning is a major version, with a written migration.

### 21.3 Representational migration

Rewriting an existing model as UCRM is a representational migration only if it changes no proposition. It then:

- MUST NOT strengthen a claim, add evidence, move a boundary, fill a gap or change a maturity, confidence or authority status;
- MUST list every source passage with its target record, and everything that did not map;
- MUST be compared with the original by someone other than the converter, with the result recorded;
- keeps honest what the original lacks. A model whose evidence is cited by bare line number, or whose rules have no recorded period, can be mapped as `COMPATIBLE`. Making it `NATIVE` takes new citation work, which is analysis and is recorded as such;
- leaves earlier results `HISTORICAL` or `UNBOUND`, citing the original version. Reviewed equivalence may be stated beside them. It never turns them into results for the new file.

Dividing undated prose into dated statements is interpretation. Where the original does not say what its wording depends on, leave the default (all evidence needed) and report the loss of early-period coverage, or do the analysis and record it as analysis.

---

# VI. Reading form

## 22. The document people read

A reading form starts with its authority front matter, an H1 title and a brief scope sentence naming the subject, continuity and source boundary. Keep the sentence within the identity and boundary already declared. Use two H2 headings, in this order.

1. **Character profile.** In ordinary Markdown, tell the reader how this character tends to respond and when that account breaks down. Give the executive profile first, then any central tensions. The optional H3 `Central tensions` may introduce the first tension. Neither a lookup table nor YAML should be needed to read the portrait.
2. **Reconstruction records.** Put the structured header first, followed by populated record groups in the order below. Keep the coverage map complete even for record families that have no section. A reader can distinguish an examined gap from an unexamined one in a single place.

| H3 heading, in display order | Components, in display order |
|---|---|
| Identity, scope and coverage | Header fields in Section 9, including the profile and tension descriptors |
| Developmental states and transitions | `developmental_states`, `personal_history`, `knowledge_and_beliefs` |
| Cognitive and motivational architecture | `stable_dispositions`, `motives_and_values`, `appraisal_mechanisms` |
| Decision mechanisms | `decision_rules`, `rule_interactions` |
| Directed relationships | `directed_relationships` |
| Communication and performance | `communication_profiles` |
| Ordinary life and personal preferences | `ordinary_life_preferences` |
| Competencies, limits and willingness | `abilities_and_willingness` |
| Stress, conflict and recovery | `stress_responses` |
| Scenario application | `domain_transfer`, `scenario_permissions`, `abstention_conditions`, link to worked applications if any |
| Counterexamples and limitations | `counterexamples`, `negative_constraints`, `interpretation_history`, `dimension_crosswalk`, `analytical_notes` |
| Evidence navigation | `evidence_references` or a link to the evidence sidecar |
| Validation and revision history | Validation home and `revision_history` |

Use the literal heading text without a numeric prefix. Within a component, keep the declared record order stable across revisions. Give titled entries an explicit ID anchor and an H4 heading with the ID and title. Write any authored explanation immediately below the heading and above the record block. Short entries within the same H3 group may share a block. Keep stable IDs and name the character and other people in explanatory prose.

**Single-form profile.** Immediately before each paragraph, write a line containing only `<a id="profile-KEY"></a>` for an executive-profile passage or `<a id="tension-KEY"></a>` for a central tension. Follow it with a blank line and one ordinary Markdown paragraph. Soft wrapping is allowed. Use inline prose without lists, headings or hard line breaks inside a passage. Use a lowercase ASCII letter followed by any lowercase letters, digits or hyphens for `KEY`. Within each list the key is unique and retained through revision. Include the matching descriptor in the header in the same order. Give its supporting record IDs and, where needed, evidence IDs or a story position. The descriptor omits `text`. In package form, the YAML passage holds these fields and the authored `text`, which the approved renderer prints at the same anchor.

Use one header block and a fenced `yaml ucrm` mapping per record or run of short records from the same H3 group in single form. The [loading rules](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#single-form-loading) define exactly which text belongs to each paragraph or record. A generated reading form may display record fields as lists and uniform records as tables. Show evidence IDs and nondefault statement status, and in generated output show derived first and last support. Put links to evidence and commits under **Evidence navigation**.

---

# VII. Implementation and adoption

## 23. Implementation contract

The [implementation contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md) defines serialization, digests, dated retrieval, packet assembly, result binding, diagnostics and the proposed tools. This release introduces no executable schema, validator, renderer or CI check.

For a manual check, follow one claim from a profile paragraph through its records to its evidence. Check its period, qualifications and permission at a named cutoff. Record `MANUAL` as the conformance checker. A structural check cannot decide whether the source supports the wording or the model omitted an important counterexample. Review fidelity separately under Method Section 17 before offering a model as mature.

## 24. Conformance and adoption

A native model declares `ucrm_conformance: NATIVE` in its front matter. An existing model may document `COMPATIBLE` in a separate mapping, preserving the accepted file and its citations. Conformance describes representation. Source review, capability assessment, artifact authority and scenario readiness each have a separate owner (Section 1).

| Level | Meaning |
|---|---|
| *(not declared)* | **Legacy.** The project's own convention applies. The model remains fully usable at its existing authority |
| `COMPATIBLE` | Transitional. The model keeps its own format, and a written mapping gives each of its record types, IDs and vocabularies a UCRM equivalent, lists what has none, and states its temporal guarantee: `DATED_STATEMENTS`, `DATED_RECORDS` or `UNDATED` |
| `NATIVE` | The model meets every MUST in this specification, in either form |

Independent verification is not a level. It belongs to one file digest and lives with the validation records (Section 20).

`conformance_checked_by` is `MANUAL` or the tool and version. In a native model, `deviations` lists departures from a SHOULD, with the reason. Size is not a criterion. A minor character with one state, two evidence entries and no rule can be native.

**Adoption**

1. Once this standard is on `main`, use UCRM by default for **newly authored standalone reconstruction models in both new and existing projects**. If the project follows another established format, its architecture names the convention, links its definition and briefly explains the choice. Project initiation, ordinary monographs and sequential readings require no standalone model.
2. Existing models keep their format, authority and validation history. Editing an existing model or issuing a revision under the project’s convention does not by itself require conversion. Convert a specific model only within an explicitly authorized migration under Section 21.3.
3. A MACRP pass issuing a new standalone model follows the project architecture and records the selected convention. A compatible mapping documents existing records and gaps outside the accepted file. Adoption alone changes no assessment, discovery row, source boundary or permission.
4. Use single form until a renderer is separately approved for current model packages. Pilot conversions, tooling, production CI and repository-wide migration each require their own authorization.

## 25. Roadmap

The adoption default in Section 24 takes effect when this standard reaches `main`. Each pilot, tool and CI phase below needs separate approval.

| Phase | Delivers | Done when |
|---|---|---|
| 1 Governance | The specification, synthetic model, worked scenarios, design record and registration | Reviewed and merged by the owner |
| 2 First pilot conversion | One model converted by hand beside its original, as a noncurrent draft | Its costs and losses are reported against the questions below, and the standard is simplified or kept |
| 3 Schemas and validator | JSON Schemas, `validate_character_model`, `audit_model_provenance`, seeded-defect tests | Every error listed in the [implementation contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md#tools-and-diagnostics) is caught by a test, and the synthetic model passes |
| 4 Rendering | `render_character_model`, golden files | Two runs on two platforms give identical bytes. The owner may then approve package form as current |
| 5 Time and context | `resolve_character_state`, `assemble_reconstruction_context` | The cases in Section 10.5 and the closure rules have tests |
| 6 Further pilots | The other conversions, one at a time, with the serialization experiment in the design record | Independent equivalence review and published results, including negative ones |
| 7 Further adoption | Project-specific compatibility mappings and any CI enforcement | Separately approved on the pilot evidence |

**The main open question is whether the added structure is worth its cost.** Everything after phase 1 should be judged by it. The first pilot conversion needs no tool, because the single form can be written and retrieved by hand. It comes before any tool, so that the cost is known before anything is built on the format. It should also try a saving that a reviewer proposed: one line that lists every required field for which nothing is recorded, in place of repeated absence markers.

The [pilot procedure](../reports/UCRM_DESIGN_RECORD_2026-12-22.md#11-authoring-and-adoption-amendment) defines the first comparison and its measures. Recommended pilot order. Each step is approved separately, and an unfavorable result at one step is a reason to simplify the standard before the next:

1. **Yang Wen-li**: compactness, readability, and how well existing tables map.
2. **Ayanokōji Kiyotaka**: long chronology, evidence by statement, dated retrieval, and carrying results across versions.
3. **Nishikigi Chisato**: behavior that depends on information and on the person, and conditional response families.
4. **Shibuya Kanon**: audiovisual characterization, rival explanations, developmental continuity and transfer between domains.

The proposed conversions remain unrun. [Three local trials](../reports/UCRM_DESIGN_RECORD_2026-12-22.md#12-three-local-trials) on other characters led to the last amendment before the first merge. The pilot reports each of these separately, since a gain in one can hide a loss in another:

| Question | Measures |
|---|---|
| What does it cost to store? | Size of the canonical model, by part |
| What does the respondent receive? | Size of the delivered scenario packet for each question; size of each rule's closure |
| What does it cost to make and keep? | Effort to write, to convert, and to make and propagate one specified correction; errors introduced by doing so |
| What does it cost to use? | Effort to retrieve and to answer |
| Can people read it? | Time and accuracy of a reader who finds an answer in it |
| Is it accurate? | Provenance errors found; later facts leaked; meaning lost or sharpened in conversion; promotions lost to changes that did not matter |
| Does it help? | Behavioral fidelity; calibration; abstention, both too much and too little |

**Stored size and delivered size are different things.** A longer canonical model can be justified if retrieval reliably delivers a smaller and more relevant scenario packet. If it does not, it is only longer. If a simpler form does as well at clearly lower cost, that result counts against this specification, and the specification should shrink.

**No claim is made that UCRM improves reconstruction.** That is what the pilot is for.

---



# Repository context

- [Generic character reconstruction method](GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md): the analysis that a model records.
- [MACRP protocol](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md): passes that produce and test models.
- [Capability specification](../../characters/RECONSTRUCTION_CAPABILITY_SPEC.md): what assessments may cite.
- [Artifact authority](../../characters/README.md#artifact-authority): the quartet and its transitions.
- [Synthesis architecture template](GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md), Section 8: where a project declares its model format.
- [Worked examples](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md) and [design record](../reports/UCRM_DESIGN_RECORD_2026-12-22.md).

# Revision history

- **1.0 (2026-12-23):** Initial specification. Amended before its first merge, after external review: complete closure over mandatory links, limits on what a marked rule can support, presentation as evidence, no substantive text outside the digest, results bound to what was delivered, reading by task, and a pilot that measures cost. The pre-merge authoring revision adds a single-form template and complete synthetic model, moves technical contracts into an appendix, and specifies profile extraction, dated selection, permission matching and the adoption default. A last pre-merge amendment follows three local trials: shared evidence fields, `explanation_needs`, wording without its own evidence, packets without a rule, the occasions behind a rule, and the audiovisual check.
