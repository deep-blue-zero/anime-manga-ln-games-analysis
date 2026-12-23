---
title: Unified Character Reconstruction Model (UCRM) Specification
artifact_id: UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC
artifact_type: character_reconstruction_model_specification
artifact_role: repository_level_representation_and_interoperability_standard
version: "1.0"
status: canonical
scope: representation, serialization, organization, retrieval, application records, validation records and maintenance of character reconstruction models, in any medium
authority_scope: representation_of_reconstruction_models_only
adoption: recommended_for_new_reconstruction_architectures_optional_for_existing_projects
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

# Unified Character Reconstruction Model (UCRM) Specification

> **A UCRM model states what a character is likely to notice, value, do, say and avoid, under which conditions, at which point in the story, and on what evidence. It is written once, in a form meant to be read by a person, used by a language model and checked by a program.**

This specification defines how a reconstruction model is written down, addressed, dated, retrieved, tested and revised. It does not say how to analyze a character. A model that conforms is well-formed. It is not thereby accurate, insightful or validated: in the review behind this document, a model that parsed cleanly, had every required field and was marked as reviewed still needed 41 changes of wording once someone reread its passages.

**MUST**, **MUST NOT**, **SHOULD** and **MAY** mark requirement, prohibition, recommendation and permission. A SHOULD is departed from only for a stated reason. In tables, "required" means MUST. "Never" means MUST NOT. Anything listed as an error in Section 23 breaks a MUST.

Companions, neither of them normative: [worked examples](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md), all synthetic, and the [design record](../reports/UCRM_DESIGN_RECORD_2026-12-22.md), which holds the comparative findings, the reasons for each decision, the review dispositions and the open questions.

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

| Task | What to read here |
|---|---|
| Sequential reading of a source, or writing a character monograph | Nothing, by default |
| Choosing a model format for an architecture or a run | Sections 1 to 5, 24 and 25 |
| Writing, converting or revising a model | All of it |
| Checking structure or provenance | Sections 3 to 17, 18.4 and 19 to 24 |
| Preparing context from an existing model (the **operator**) | Sections 8 to 10, 12 to 15, 17 and 18, and Method Section 11 on distance |
| Answering a scenario from prepared context (the **respondent**) | The package, which carries the parts of Section 18 that a respondent needs |
| Building tools | All of it, with the worked examples |

The operator finds the model, confirms its standing through the repository's own authority rules, states the query, assembles the package and keeps the operator part. The respondent answers from the respondent part. If one agent does both jobs, its answer is recorded as given with sight of the operator part. This table removes nothing that [agent routing](../AGENT_ROUTING.md) requires, and adds no reading to any other task.

## 2. Precedence

1. Repository controls, authority rules and the capability specification govern their own subjects. Nothing here changes them.
2. On an analytical question, the project's established method governs, then the Method. On the conduct of a pass, MACRP governs.
3. On representation, this specification governs any model that declares itself native (Section 24). A project may be stricter. A model that departs from a MUST is not native. It may be mapped as `COMPATIBLE`, and the mapping lists what differs.
4. A model that declares no conformance is governed by its project's own convention, unchanged.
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

Project-local filenames are kept. Evidence entries SHOULD move to a sidecar when they exceed about 60, or when several models share them.

## 5. Two forms, one authority

The repository reads authority only from the first front-matter block of a Markdown file under `series/` or `studies/`. A YAML file can carry content but cannot be current evidence, and supersession links can point only to Markdown. The two permitted forms follow from that.

**Single form.** One Markdown file is both the canonical content and the authority carrier. Structured records sit in fenced blocks opened with the info string `yaml ucrm`, and each record's authored prose sits beside its block. Nothing is generated. This form suits compact models, and it is the form to use at any size until the owner has approved a renderer (Section 23).

**Package form.** `MODEL.yaml` is canonical for content. `MODEL.md` is generated from it, carries the authority front matter and is the only file of the package that can be cited as evidence or named in a supersession link. It MUST carry:

- the quartet, copied from the YAML `authority` component and equal to it;
- `ucrm_schema_version`, `ucrm_conformance`, `ucrm_renderer` (name and version) and `ucrm_model_digest`;
- `ucrm_evidence_digest` when evidence is in a sidecar. The front matter of a single-form model carries it too in that case.

In both forms:

1. **There is one place to edit each fact.** Editing generated Markdown by hand is a defect. If `MODEL.yaml` and `MODEL.md` disagree, that is a defect. It blocks acceptance and promotion, and in a file that is already current it is corrected through the ordinary authority route. No one may choose the more convenient reading. Authority itself is still decided only by the front matter and the authority graph.
2. **A package MUST NOT be promoted to a current-eligible status** until the owner has approved a renderer that satisfies Section 23. Until then a package stays `draft_noncurrent`.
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

**Discovery.** A model is found through the project's canonical entrypoint and, when curated, the discovery registry. `artifact_type: character_reconstruction_model` and `ucrm_schema_version` make it recognizable. This specification adds no registry and no index.

## 7. Serialization

Content is YAML restricted to what JSON can express, using the profile that the repository's existing evidence digest already uses:

1. **Every scalar is a string or `null`.** Numbers and booleans are not used. Counts are quoted.
2. **Every string that a YAML parser would read as another type MUST be quoted.** With the repository's pinned parser, unquoted `12:06` becomes `726`, `04.5` becomes `4.5`, `NO` becomes false and `2026-12-22` becomes a date. A file conforms only if a string-only loader and an ordinary safe loader give the same result.
   Quote every sentence inside an inline `{…}` mapping. An unquoted comma there ends the value, and the rest of the sentence is silently lost or becomes a stray key.
3. No anchors, aliases, merge keys, explicit tags or duplicate keys. One document per block or file.
4. UTF-8 without a byte-order mark, NFC, LF line endings.
5. Unknown keys are an error in the core and are allowed only under `extensions` (Section 16).

Front matter follows the repository's existing rules, including its boolean veto flag. In package form the flag is stored as `"true"` or `"false"` and printed as a boolean.

**Digests** are SHA-256 over the canonical JSON of the existing [evidence-set digest](../../tools/character_index_core.py) (its restricted RFC 8785 profile). The objects hashed are:

| Digest | Object |
|---|---|
| Record | The record as loaded, with its explanation, without `maturity`, `promoted_by`, `rev` and an evidence entry's `review`. Those record what was concluded about the content, so changing them must not void the test that led to the change |
| Closure | `{canonicalization: "ucrm-closure/1.0", records, stubs, provenance, header}`, for the static closure of Section 17.3. The first three are lists of `{id, digest}` in ID order. `header` holds `continuity`, `source_boundary`, `orders`, `branches` (or `null`), and the declared `persons` and `domains` whose `ref` is a value in any of its records or stubs, in declared order |
| Model | `{canonicalization: "ucrm-model/1.0", header, records}`. `header` holds every component that is not a list of records, except `authority` and `section_commentary`, and without `identity.model_version`, which changes even when only a maturity does. `records` lists `{id, digest}` in ID order for all records except `VAL` and `REV` |
| Passages | `{canonicalization: "ucrm-passages/1.0", passages}`: the `{key, text}` of each profile passage and central tension delivered, in document order |
| Commentary | The list of section-commentary texts, as defined below |
| Package | SHA-256 of the exact bytes given to the respondent. It says what was tested. It is never recomputed from a later version |
| File | SHA-256 of the exact bytes of the model file. For a package, the list of `{name, digest}` for each of its files. This one leaves nothing out |

In single form, a record's explanation is the text between its level-three heading line and its fenced block, without leading and trailing blank lines. Prose elsewhere is section commentary. It is never retrieved and is not in the model digest, which is why Section 5 limits what it may say. Its digest, where one is needed, is over the list of those text runs in document order, each without leading and trailing blank lines.

Before tools exist, a commit, path and record ID identify the content.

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

Components appear in this order. "Core" components are required in every native model. Those marked "covered" are filled only as the evidence supports, and each has a `coverage` entry, so a compact model with one rule and three evidence entries is valid and still says what it leaves out. For the rest, an absent component means that none is recorded.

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
| `title` | Short text | Required on `STATE`, `RULE`, `REL`; otherwise optional. It says no more than the record does. It MUST NOT reveal anything beyond the record's first support, because it is shown at every cutoff. Names of persons, meanings of domains and labels of positions obey the same rule |
| `status` | Epistemic status | The default for plain-text statements in the record. Required where the record asserts anything about the character |
| `span` | Period (Section 10) | Required on every record that asserts something about the character |
| `evidence` | List of `EV` IDs | Required, except where the record's own row says otherwise |
| `counterevidence` | List of `EV` IDs | Optional |
| `wording_needs` | List of `EV` IDs | Optional. The default for the record's plain-text statements (Section 9.2) |
| `branch` | Branch ID | On records and evidence entries that belong to one branch. If omitted, the record belongs to the main line before any split |
| `depends_on` | List of record IDs | Optional. The records without which this one would be misread or misapplied, where no other field already links them. A record named in this record's prose as a condition of it belongs here. They always travel with it (Section 17.3) |
| `about` | List of record IDs | Optional. Related records that enrich this one. It can be used correctly without them |
| `explanation` | Authored prose, or a list of statements | Optional. In single form it is the prose beside the block, or a list of statements in the block, never both. Use the list when one part of the explanation was warranted earlier than another. Plain prose needs every entry the record cites anywhere, including counterevidence and closing evidence, so it is withheld at earlier cutoffs (Section 17.2) |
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
- `wording_needs` names the evidence without which the text, as worded, would not be warranted. It may be given once on the record, for all of its plain-text statements, or on a single statement. If it is omitted, every listed entry is needed. It is never empty, and names only entries that the statement or record cites, or `BOUNDARY` (below). This is an author's judgment, and dated retrieval depends on it: a rule recorded from V1 to V8 with no `wording_needs` is invisible at V7.
- A sentence about what the source does **not** show, such as "no scene puts them together", describes the whole boundary. Write it with `wording_needs: [BOUNDARY]`, so that it is returned only when the cutoff is the end of the boundary, or as an absence marker.
- **Some fields are evidence-bound**, marked † below. They assert an inner state, a cause or an exception, which is where unsupported wording was most often found. In a native model such a field MUST be a full statement with its own `evidence`, or carry the status `HYPOTHESIS`, `UNRESOLVED` or `UNSUPPORTED`, or hold an absence marker. If the record cites only one evidence entry, plain text is enough, because there is nothing to confuse.
- Split a sentence whose parts have different evidence or different dates. "Trusts her until V2, then avoids her" is two statements, and usually two records.

### 9.3 Header components

| Component | Fields (required unless marked optional) |
|---|---|
| `identity` | `model_id`, `subject_id`, `display_name`, `continuity`, `state` (the `Character@Unit` of Method Section 2: the latest state the model represents), `model_version`, `basis_commit` (the full commit at which the evidence was read, or `null` for an explicitly synthetic model), `medium_extensions` (list, may be empty), `incarnation` (optional) |
| `authority` | `status`, `supersedes`, `superseded_by`, `do_not_use_as_current_authority`, `canonical_home`, `conformance`, `conformance_checked_by`, `deviations` (optional) |
| `source_boundary` | `admitted` (list), `excluded` (list of `{what, why}`), `temporal` (`{from, through}`), `witness_register` (path to the project's source register, or an absence marker) |
| `declarations` | `orders`, `branches` (optional), `persons` (`{ref, name, subject_id}`), `domains` (`{ref, meaning}`), `id_scheme` (optional), `vocabulary_mappings` (optional) |
| `evidence_basis` | `lanes_of_evidence` (lanes in which the cited observations were made), `lanes_inspected` (lanes in which this model's author opened the source), `analyst_exposure` (`{read_through, note}`), `ordinary_life_sample`, `source_language`, `evidence_home`, `claim_home`, `validation_home` |
| `executive_profile` | A list of passages, `{key, text, records, evidence}`, with `evidence` optional |
| `central_tensions` | List of `{key, text, records, evidence}`, with `evidence` optional |

The **executive profile** is authored prose of up to a few hundred words, printed as consecutive paragraphs. It names what the character attends to first, the contradiction that makes the character hard to predict and what keeps the rules together. In the comparison behind this document, these were what a purely structured model most often left out. Each passage is traceable to the records or evidence it names, and says no more than they do. Dividing it by period lets an earlier cutoff keep the part that was already warranted.

### 9.4 Analytical records

† marks an evidence-bound field.

| Record | Fields beyond the shared ones | Notes |
|---|---|---|
| `STATE` | `summary`, `selectors` (optional: role, resources, control state), `changes` (list of `{key, text†, cause, evidence}`) | `cause` uses the Method Section 10 list. Mark `REVEALED_NOT_NEW` only on the evidence MACRP Section 7.4 requires |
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

A false belief is `BELIEVES` with `FALSE`. `KNOWS` requires `TRUE`. Before the `reader_learns` evidence, retrieval shows `story_truth` as `UNRESOLVED`, and `KNOWS` as `BELIEVES`: whether a belief is true is often the later revelation itself. When a belief is corrected, the old record is closed and a new one opened. A boundary limits what evidence the model uses; it never limits what the character knows (MACRP Section 7.4).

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
| `review` | `{by, role, result, record}` of an independent check, or an absence marker |

### 11.3 How the author reached the evidence

| `inspection` | Meaning |
|---|---|
| `SOURCE_OPENED` | The author inspected the cited passage, page or footage, in the stated lane |
| `PROJECT_RECORD` | The author relied on a named project reading or ledger |
| `SECONDARY` | The author relied on something outside the project's accepted analysis |
| `UNVERIFIED` | Not checked, or not recorded |

`lane` describes the observation, and `inspection` describes the author. A text-only author citing a project's audiovisual reading writes `lane: CONTINUOUS_AV` with `inspection: PROJECT_RECORD`. Writing `SOURCE_OPENED` there would misstate what was done. `evidence_basis.lanes_inspected` lists only the lanes of `SOURCE_OPENED` entries.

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
- An entry used by several records is listed with all of them in the shared-evidence report (Section 23). When its reading changes, every one of them is reviewed.

### 11.6 What stays out

Observations paraphrase. Quote only where the exact wording is the evidence, and then briefly, within the project's quotation practice (MACRP Section 6.6). A model MUST NOT contain extended source passages, scripts, transcripts, media, private paths or restricted evidence, and it is not a substitute for the source.

## 12. Decision rules

A rule says: *when the character perceives this, in this state, toward this person, these responses become more likely and those less, unless.* It describes a tendency. It is not an instruction, and nothing in it licenses certainty.

| Field | Content | At `OBSERVED` | Above |
|---|---|---|---|
| `title`, `summary` | What the character tends to do, in plain words | Required | Required |
| `applicability` | `{states, domains, toward, setting}`. `toward` is `[GENERAL]` or a list of persons | Required | Required |
| `trigger` | `{perceives, requires_knowledge}`: the condition **as the character perceives it**, and the `KNOW` records it depends on | Required | Required |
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
- Whether two responses are compatible is a reader's judgment. The author reviews rules that share a state, domain and recipient. When two such rules are delivered together without an `INT` record, the package marks them "interaction not recorded". The same applies to two modifiers of one rule.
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

A long model should not have to be read whole for every question, and a partial reading must not lose the exceptions. This section defines both, as contract `ucrm-retrieval/1.0`.

### 17.1 Query

`{subject, continuity, branch, build, story_position S, evidence_cutoff C, mode, persons, domains, situation}`

| Mode | Returns |
|---|---|
| `AS_OF` (default) | The character at S, as the source had shown them by C |
| `FORECAST` | Only records untouched by anything after C, whole or not at all |
| `RETROSPECTIVE` | The character at S, as understood from C later than S |

If only one position B is given, S and C are both B. In a nonlinear work both MUST be given.

### 17.2 Which records qualify

**Records are judged as stored.** Links to records that do not qualify are removed only at step 12, so that a missing dependency is noticed and not erased.

**Scope comes first, in every mode.** Discard every record and evidence entry of another continuity, of a branch that is neither the queried one nor an ancestor of it, or of a later build than the one asked about. A discarded entry counts as later than C in the steps below, and a record supported only by discarded entries is discarded too. Discarded records go to the operator's list. They are never `UNPLACED`, and the respondent is not told of them.

**`AS_OF`**

1. **Period.** `valid_from` ≤ S, and S comes before `valid_until`. An ending counts only if a `closed_by` entry is ≤ C. Otherwise the record is still open, and is flagged `REOPENED` for the operator. A record with the bound `AT_OR_BEFORE` is `UNPLACED` for any earlier S. Past `asserted_through`, a record is returned with the flag `BEYOND_ASSERTED_PERIOD`. A `CTR` that has begun is returned with its period even after that period ends.
2. **Support.** At least one entry in the record's `evidence` is ≤ C.
3. **Statements.** A statement is returned only if everything it needs is ≤ C. If the core statement is withheld, so is the record. `priorities` is returned whole or not at all, judged by its `when` or, if that is absent-marked, by the record's default. The core statement is `summary` for `STATE`, `RULE` and `REL`, `when` for `INT`, the explanation for `NOTE`, and for other records the first field listed in Section 9.4 or 15. A `RULE` is also withheld if its trigger, or every `likely` response, is withheld. A rival or a modifier is returned whole or not at all, judged by the evidence it cites or, if it cites none, by the record's default.
4. **Everything that is not a statement is dated too.**
   - A code that states a conclusion (`outcome` with `prevailing`, `effect`, `category`, `shown`, `disposition` with `replaced_by`) needs every entry the record cites. Otherwise it reads "not established".
   - The `stance` and `accessibility` of a `KNOW` record are dated by the record's `wording_needs`, like its plain text. If they are withheld they read `UNRESOLVED`, and step 9 uses that value. If access changes later, that is a new record.
   - `helped_by` goes with the `conditions` of recovery, and `mediated_by` with its modifier. Scopes such as `applicability` go with the core statement.
   - Evidence entries later than C are removed from every list and shown only to the operator.
5. **What longer text needs.** A plain explanation or an extension needs every entry the record cites anywhere, and every entry it names. A profile passage or tension needs its own `evidence` or, if it has none, every entry cited by the records it names. `PERM` and `ABST` need every entry cited by the records they name, and one of those records must be in force at S. A `LIMIT` without evidence is treated in the same way if it names records. If it names none, it MUST give `wording_needs`.
6. **Exceptions are never silently lost.** These limit a rule or a claim: counterconditions, `CTR`, `LIMIT`, a `NOTE` that `QUALIFIES`, `bounds`, `yields_to`, modifiers, and an `INT` whose outcome is not `UNRESOLVED`. If one of them has some entry ≤ C but is withheld for its wording, the respondent is told, beside each record that it limits: "an exception or limit is attested at" those entries, "and its wording is not established here". If no entry is ≤ C, nothing had yet been shown, and only the operator is told. An item of `yields_to` is returned whole or not at all. The notice is itself a small piece of hindsight. It is accepted, because the alternative is a rule that looks unqualified.
7. **Strength.** If any support or counterevidence was removed, `support` is withheld as well, because it was judged on more. `maturity` is capped at `OBSERVED` when one occurrence remains, and at `CANDIDATE_POLICY` when the promoting test used later material. The operator sees `REASSESS_STRENGTH`. The capped maturity is delivered with the rule. That `support` is missing tells an attentive respondent that something later bears on the rule. This too is accepted.
8. **Absence markers** describe the whole boundary. Before its end, each reads `{absent: UNKNOWN, note: not established here}`, whatever its kind.
9. **Knowledge.** Each `KNOW` record in `requires_knowledge` is tested.
   - Not disclosed at C (steps 2 to 5 withhold the record), or discarded by scope: the rule is withheld, and the operator is told why.
   - Disclosed, but not held at S: the rule is returned with `KNOWLEDGE_NOT_HELD` and the proposition concerned. It is not held if the record is not in force at S, if its `stance` is `UNAWARE`, or if its `accessibility` is `UNATTENDED`, `SUPPRESSED` or `LOST`.
   - Its stance or accessibility is `UNRESOLVED` or absent-marked, or the record is `UNPLACED`: the rule is marked `BASIS_INCOMPLETE`.

   A rule that depends on the character *not* knowing something says so in `perceives`, and names the record in `depends_on`.
10. **Revisions.** `CORRECTION` replaces the older record at every cutoff, even one at which the new record is itself withheld: an error is not shown because its correction came late. `REINTERPRETATION` replaces it only when its own evidence is ≤ C. With `SUCCESSOR_STATE`, each record is judged by its own period.
11. **States.** A rule is flagged `OUTSIDE_STATED_STATE` if none of its `applicability.states` is returned as in force at S. If no state qualifies, the package says that the state is not established at C. It does not borrow a neighboring one.
12. **Links.** Only now are links to records that do not qualify removed. An `INT` that is left with fewer than two rules is withheld, and step 6 applies to it. The exception is a rule that has been disclosed and is missing only because S lies outside its period. An `INT` that has lost its prevailing rule, or one of its `JOINT` rules, keeps its other rules and has the outcome "not established". An `XFER` that has lost a source rule is withheld too. Repeat this step until nothing changes. A link inside something that steps 3 to 6 withheld is not a removed link, since those steps have dealt with it. If a removed link is mandatory (Section 17.3), its field reads "not established here", or "not in force at this point" if the target was disclosed and S lies outside its period. Targets that remain are kept, and so is the `when` of an item. Every rule whose closure contains that field is marked `BASIS_INCOMPLETE`. The respondent learns which field is affected. The operator also learns which record and why. `applicability.states` and `requires_knowledge` are exempt, because steps 9 and 11 deal with them. If a record has been replaced under step 10, a link to it leads to the replacement. A `SUCCESSOR_STATE` is different: the character has changed, so the rule's basis may have too. If one list names both the earlier and the later record, one that qualifies is enough.

This is deliberately not the strict rule "all evidence at or before C". One project has compared the two. The strict rule declined seven of sixteen questions. A rule close to this one, without `wording_needs`, declined one. No answer stated a later fact, though one under the looser rule tied a feeling to a cause the story gives only later. The looser rule was written after the strict answers had been seen, and one agent wrote and scored the questions. That supports a default. It proves nothing about leaks.

**`FORECAST`** returns a record only if everything it cites is ≤ C: support, counterevidence, `closed_by`, modifiers, statements and any `BOUNDARY`. Records that a later event closed are therefore absent, sometimes including the state itself, and the package says so. This filter reduces hindsight. It does not remove it, because the author chose and worded the records after reading on. A result obtained this way is `MASKED` at best (MACRP Section 10.3). Only a model frozen before the material was read supports a prospective claim.

**`RETROSPECTIVE`** applies the same rules with C later than S, labels each item "true at S, disclosed at *position*", and returns the relevant `KNOW` records beside it, so that nothing is presented as known to the character merely because it was true.

**In every mode, when C is later than S**, a statement or passage that needs an entry whose story position is after S describes a later event. It is labeled "later than S" and is not offered as true then.

A record whose start is unknown or incomparable is `UNPLACED`. If it passes every other step at C, the respondent sees it in a separate list, not as fact at S. Otherwise only the operator does.

### 17.3 What must travel with a rule

The unit of retrieval is a rule with its **closure**: everything needed to read it and apply it correctly. Any other record that the assembler selects, such as a relationship or a voice record, brings its closure in the same way. The field that makes a link decides what kind of link it is.

| Link | Fields | Followed |
|---|---|---|
| **Mandatory**: without the target, the record is misread or misapplied | Those in the next table | To the end |
| **Provenance**: what the evidence is, and what it rests on | Every evidence ID cited anywhere in a record or stub, then `rests_on`, `re_presentation_of` and `variant_of` | To the end |
| **Optional**: enriches, but is not needed | `about`, links in prose, `revises` (toward the older record), `replaced_by`, `during`, a `NOTE` that gives `CONTEXT`, and `records` on a passage, `PERM`, `ABST`, `LIMIT` or `NOTE` | Never. The operator may add a record one step away, marked as context |

| Each of these in the closure | Brings into the closure |
|---|---|
| `RULE` | The records in `applicability.states`, `requires_knowledge`, `appraisal.records`, `priorities.favors` and `priorities.over`; every `PERM` and `ABST` whose scope covers it, and every `LIMIT` that applies to it; every `INT` that names it; every `REL`, `STATE`, `STRESS` or `VOICE` record with a modifier of it that applies |
| `INT` | With `PREVAILS`, the prevailing rule. With `JOINT`, all its rules. Any other rule that it names comes as a **stub** |
| `MOT` | The `record` of each `yields_to` |
| `XFER` | Its `source_rules`; every `PERM`, `ABST` and `LIMIT` whose scope or `applies_to` includes one of its `target.domains` |
| Any record | Its `depends_on`; every `CTR` against it; every `LIMIT` whose `applies_to` names it; every `NOTE` that names it and `QUALIFIES`; every `CORRECTION` or `REINTERPRETATION` of it |

**The closure is the smallest set that contains the starting records and satisfies this table.** Each record is taken once, and one already taken is not followed again. A cycle therefore ends, nothing is lost by it, and the order of work does not matter. Nothing outside the table expands the set. If a motive yields to a second and that one to a third, all three are delivered. A preference that shares a scene with the rule is not.

Terms used in the table:

- A `PERM` or `ABST` scope **covers** a rule if they share a domain and a recipient. `GENERAL` on either side matches every recipient, and a dimension that the scope omits matches everything. If the scope lists `states`, one must be in force at S. In a query the scope must also fit the question: if persons are named, it covers one of them; and a domain asked about counts as the rule's own, so that a limit on the new domain is not lost in a transfer. A `LIMIT` **applies** to a rule if `applies_to` names the rule, one of its domains or `GENERAL`.
- A modifier **applies** if its `REL` record is `toward` someone present or is `mediated_by` them, if its `VOICE` record has a profile for someone present, or if its `STATE` or `STRESS` record is in force. Whether `when` holds is left to the respondent. A modifier whose rule is not delivered, in full or as a stub, is left out.
- A **stub** is `{id, title, applicability, trigger, likely, counterconditions, lines}`, with `likely` taken from the response. `lines` names every `CTR` against the rule, every `EVIDENCE_BACKED` limit that applies to it, every `NOTE` that names it and `QUALIFIES`, every record with a modifier of it that applies, and every `INT` that names it. The delivered stub adds the rule's maturity and marks, and one sentence for each line. A stub shows what the other rule would say and what might stop it. It is not followed, and it cannot support a prediction. To use that rule, select it. A rule that is in the closure is never also a stub.

**Use in another domain.** If the question concerns a domain that is not in the rule's `applicability.domains`, the rule is being transferred. This holds for each rule delivered in full. Every `XFER` record that has it among its `source_rules` and that domain in `target.domains` then joins the starting records. If none qualifies, the rule is marked `NO_TRANSFER_RECORD`.

**What is delivered, and what is only hashed.** Every record in the closure is delivered with all its returned fields: the whole of each rival, the `part` of each confidence and its explanation included. Evidence entries are delivered in short form: ID, kind, locator, position, route, `source_voice`, `attribution`, inspection and `observation`, with the IDs that a claim rests on and any `re_presentation_of`. Without the observations, a respondent could not judge how close the question is to the evidence. The full entries stay with the operator. Their complete content still counts in the digest below, so provenance is exact without filling the respondent's context.

**The static closure**, used for digests, applies the same tables to the whole model without a query. Every modifier applies, `states` in a scope are ignored, and stored outcomes are used. `records` holds the closure without evidence entries, `stubs` holds the stubs with a `{id, digest}` for each line, and `provenance` holds every entry reached by provenance links from the records, the stubs and the records on their lines. A change to a second motive, to an exception to it or to an occurrence beneath a claim therefore changes the digest of every rule that depends on it. A change to an unrelated record does not. The static closure of a record on one branch leaves out records of branches exclusive with it. A closure with an unresolved link has no digest. For a transfer, the starting record is the `XFER`.

### 17.4 Assembly order

1. Model identity, version, authority and conformance.
2. Continuity, branch, S, C and mode.
3. The state at S, with any passage of the executive profile that qualifies.
4. What the character knows, believes and cannot reach at S, where relevant.
5. The domains and circumstances of the scenario, including what the scenario leaves unstated.
6. Applicable rules and appraisals.
7. Relationship, stress and situational modifiers for those present.
8. Counterconditions, counterexamples, limits and interactions.
9. Voice records for the recipient, and the voice permission.
10. Permission, distance, support and abstentions for this use.
11. The package, with the ID and provenance of each item.

The assembler starts from the rules selected for the question, every `STATE` in force at S, every `REL` toward someone present, the `VOICE` and `STRESS` records in force, every `KNOW` record withheld from someone present, and any other record the operator selects. It delivers the closure of them all. Apart from what the operator added, none of this is optional.

Steps 1 to 4, 8 and 10 are mandatory, and so is the closure of every record delivered. Text that the assembler writes itself, such as a list of what the question leaves open, names only circumstances found in the question or in the records returned.

**When the package is too large**, in the unit that the operator names, optional context goes first, and then other records that the operator added. Then whole rule groups go, a group being a selected rule with whatever only its closure needs, in the reverse of the operator's order of relevance. A rule that another closure still needs stays. The package names each rule removed. Nothing mandatory is dropped, shortened or replaced by a stub to save space. If the first rule's group does not fit with the mandatory steps, assembly fails, and reports the size it needed. It does not return a misleading subset.

**What withheld content looks like.** A required field that is withheld, or a required list that becomes empty, reads `{absent: UNKNOWN, note: not established here}`. For a rule, "required" follows its stored maturity. An optional one is left out. An ending not disclosed at C is delivered as `valid_until: null`. `wording_needs`, `closed_by`, `reader_learns`, `revises`, `rev`, `review` and `promoted_by` go only to the operator, because each can show that something changes later. So does `asserted_through`, until S has passed it.

**The respondent part must also contain**, where they apply: the permission, as the strictest value that Section 18.4 gives for any selected rule; the states in force, or that none is established; records with no known date, in a list of their own; the marks on every record and stub, each with its field, and for `KNOWLEDGE_NOT_HELD` the proposition; notices of attested exceptions, identical ones once; pairs of rules, or of modifiers of one rule, whose interaction is not recorded; the label "later than S"; the capped maturity of each rule and stub; rules removed for size; and the IDs and titles of other records that qualified.

**Keep the text that was delivered**, with its digest. The specification fixes what a package contains and not its layout, so two assemblers may word the same package differently.

**Giving the whole model is allowed**, and is often simplest when it fits and C is the end of the boundary. It is not a substitute for an earlier cutoff: a respondent who holds the whole file and is told to answer as of V2 has been exposed to the rest, and the result is recorded that way. Shorter is not assumed to be better, nor longer harmless. Record what was delivered.

**By hand, until tools exist:** list the records in force at S; strike everything whose evidence or wording is later than C; take the rules for the situation; follow the tables in Section 17.3 until nothing new appears; mark what is missing; read the result once looking only for later events. Record who did it.

### 17.5 Two audiences

A package has a **respondent part** and an **operator part**.

- **Both** receive the marks `KNOWLEDGE_NOT_HELD`, `OUTSIDE_STATED_STATE`, `BEYOND_ASSERTED_PERIOD`, `BASIS_INCOMPLETE` (with the field), `NO_TRANSFER_RECORD` and `UNPLACED`, "interaction not recorded", notices of an attested exception or limit, records that qualified but were not selected (IDs and titles), and anything omitted for size.
- **Only the operator** receives `REOPENED`, `REASSESS_STRENGTH`, discarded branches, and the counts, IDs and reasons for content withheld by the cutoff, including missing dependencies. Attached to a record, each of these tells the reader that something about it changes later.
- The respondent is told, once and for the whole package, that it is bounded at C and that anything not stated is not established at C.
- The respondent part carries Sections 18.1 to 18.3, and the meaning of the permission values that apply, printed in full. A link will do for a respondent who also works in the repository.
- The respondent part uses names and plain words beside every code and ID: what a motive is, not only its number.

## 18. Applying a model to a scenario

*Sections 18.1 to 18.3 are written for the respondent and stand alone. A scenario answer is derivative. It is never evidence and never changes the model.*

### 18.1 Answering

1. Answer from the package and the question. What the package does not state is not established at that point. If you recognize the work, say so, and do not use what you remember.
2. A rule describes a tendency, seen from the character's side. It is not an instruction, and it fires only if the character would perceive its trigger.
3. An executive-profile passage gives orientation. Predict from the records it names. If the question turns on something that the package lists and does not contain, such as another rule, answer what holds without it and name what is needed.
4. Take the state, the person present and what the character knows before choosing a rule. Read each rule with its exceptions and modifiers.
5. Check the marks on each rule (Section 18.2). Do not fill a marked gap with an assumption, unless you state the assumption and what follows if it is wrong.
6. Give the response families that remain and what separates them, what is unlikely, the determinacy, the distance and confidence, the assumptions, and what would change the answer.
7. Treat behavior and wording separately. Good evidence for what someone would decide is not evidence for how they would phrase it.

A **response family** is a group of answers that come to the same choice. **Distance** is how far the question lies from the evidence shown: `D0` the attested situation, `D1` a close variant, `D2` a new situation in the same world, `D3` another setting, which also needs its chronology, relationships and setting stated (Method Section 11). If the package gives no confidence, judge the distance from the evidence and report confidence as `OPEN`.

What someone did not do in one scene is not something they do not do.

An evidence entry marked `PRESENTATION` describes how the work shows the character, such as a cut or a line of narration. It is not something the character did or knows. `UNRESOLVED` means that the two could not be told apart.

### 18.2 What a marked rule can still do

These marks come with the package:

- `KNOWLEDGE_NOT_HELD`: at this point the character does not hold something that the rule needs.
- `OUTSIDE_STATED_STATE`: the rule was stated for another phase of the character's life.
- `BEYOND_ASSERTED_PERIOD`: the author claimed it only up to an earlier point.
- `BASIS_INCOMPLETE`: something that the rule depends on, in the field named, is not established here.
- `NO_TRANSFER_RECORD`: the rule comes from another area of life, and the model gives no reasoning for carrying it over.
- `UNPLACED`: the record has no known date.

A returned rule may **inform** the picture of the character. To **support a prediction** about the character, or to **decide** between response families, it needs more. These are three uses, not grades. The limits below are expressed through the existing permission and determinacy values, and no further label is reported.

| Mark | Can it support a prediction? | Can it decide between families? |
|---|---|---|
| None | Yes, within the permission and distance | Yes |
| `KNOWLEDGE_NOT_HELD` | No prediction that assumes the knowledge. It may say what would follow if the character learned it. Nor does it show that the character would act otherwise | No |
| `OUTSIDE_STATED_STATE` | Only as a hypothesis, with a reason from the package why the mechanism should still hold in this state | No |
| `NO_TRANSFER_RECORD` | Only as a hypothesis that is argued in the answer: what the two situations share, what differs, a rival reading, and what would count against it (Method Section 11.1) | No |
| `BEYOND_ASSERTED_PERIOD` | Yes, on the stated assumption that nothing has changed | Only on that assumption |
| `BASIS_INCOMPLETE` | Yes for what the rule still says. No for anything that rests on the missing field, such as why the character acts, or which motive wins | Not if the choice turns on the missing field |
| An exception or limit is attested, wording not established | Yes | Not if the exception could apply here. It must be assumed to, unless the package shows otherwise |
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

**When no `PERM` record qualifies, the default is `CONTEXT_ANCHORED` and `VOICE_PARAPHRASE_ONLY`**, and the package says so. Silence is not permission. If several qualify, or if one that the cutoff withholds is stricter than the default, the strictest value holds. The respondent is given the value and no reason. Under `CONTEXT_ANCHORED`, a transfer to another domain can be offered only as a hypothesis.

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

| Field | Content |
|---|---|
| `id`, `layer`, `method` | `method` names the check: a tool and version, `FIDELITY_AUDIT`, `ADVERSARIAL_REVIEW`, or `MACRP_TEST_A` to `MACRP_TEST_G` (not to be confused with the modes MACRP-R, -T and -F) |
| `target` | `model_id`, `model_version`, `commit`, `file_digest`, `model_digest`, `bound_to` (one or more of `FILE`, `MODEL`, `CLOSURE`), and either `records` (each with its `closure_digest` and, for a rule, the `maturity` it had) or `WHOLE_MODEL` |
| `delivery` | For operational tests: retrieval contract; assembler and version, or `BY_HAND`; query; starting records; any size limit; passages digest; package digest; and where the delivered text is kept. For a whole model given as it stands: `FULL_MODEL`, the package digest and the commentary digest |
| `performed_by` | Role; `AUTHOR` or `NON_AUTHOR`; what the person or agent had already seen, including the draft and the author's conclusions |
| `exposure` | The three facts of MACRP Section 10.3: outcome, latent knowledge, probe |
| `question` | Link to the frozen question or audit scope |
| `result`, `calibration` | In the owning vocabulary. For `NO_GROUND_TRUTH`, `result` holds the judgment in words and is never `SUPPORTED` or `PASS` |
| `validity` | `VALID`, or `INVALID_QUESTION` or `UNDERDETERMINED_QUESTION` with the reason. Such questions stay in the denominator report |
| `scope`, `exclusions`, `limitations` | What was sampled, what was not, and what the result cannot show |
| `record` | The full record's path, commit and anchor |

`id`, `layer`, `method`, `target`, `performed_by`, `result`, `validity` and `limitations` are always required. The others are required for operational tests and audits. A structural check omits them.

Reviewers who share a model, a context or the author's conclusions are not independent merely because they are separate sessions. Record what was shared.

**What a result is bound to** is stated in `target.bound_to`, and depends on what was tested. At least:

| Result | Bound to |
|---|---|
| Structural, and any finding about authority, conformance, maturity, promotion or evidence review | `FILE`: the file digest |
| Analytical, on named records | `CLOSURE`: the closure digest of each |
| Operational, on an assembled package | `CLOSURE`: the list of starting records and the closure digest of each, the passages digest, the query, and the contract and assembler |
| Operational, on `FULL_MODEL` | `MODEL`: the model digest and the commentary digest |
| Any other `WHOLE_MODEL` result | `MODEL`: the model digest |

**When a result still applies** is computed from digests, never typed:

| State | Condition |
|---|---|
| `CURRENT` | Everything it is bound to is unchanged, and the model digest is the one tested |
| `CARRIED` | The model digest has changed, and everything the result is bound to has not |
| `HISTORICAL` | Something it is bound to has changed, including the assembler. The result describes the earlier version only |
| `UNBOUND` | The result does not give every digest that its kind requires, as with most existing records |

- A structural result, and any `WHOLE_MODEL` result, therefore never carries.
- **Maturity, promotion links and evidence reviews are outside every digest except the file digest**, so that entering a conclusion does not void the test it came from. The price is that no earlier result vouches for them. After any change to one, the structural check is run again.
- **A promotion needs a qualifying result**: one that `promoted_by` names, that is `VALID`, that the rule survived, whose exposure MACRP Section 7.3 or the project's own promotion standard accepts, and that is `CURRENT` or `CARRIED` for this rule. If it has become `HISTORICAL`, recompute the closure at the tested commit and compare:
  - the closure is identical, and only something else that was delivered or hashed has changed: the rule is unchanged and the promotion stands;
  - only the header differs, for example because the boundary was widened or a volume that no entry in the closure uses was divided into chapters: the rule is unchanged under MACRP Section 7.3. The promotion stands if a `REV` entry records who judged that the change does not bear on the rule, and why;
  - a record or evidence entry differs: the rule is changed. It returns to `CANDIDATE_POLICY` or `OBSERVED` until it is retested. This is strict, and it includes changes that turn out not to matter. The pilot reports how often it happens.
- A changed date is a change. It alters what an `AS_OF` query returns.
- For a native model, a rule counts as "unchanged" under MACRP Section 7.3 only if the records and evidence in its closure are unchanged too. A change to the header alone is the case above.
- **Independently verified** is a statement about one file digest, made in the validation home and never in the model. It requires an error-free run of an approved validator and a published source audit by someone other than the author. The audit covers every rule above `OBSERVED` and a stated sample of the rest. It says who checked what. It is not a conformance level, a grade or a claim of accuracy beyond what was checked.
- Retest when a result is needed for a use and is `HISTORICAL`. A model without current results is usable, and says so.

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

Both forms use these section headings, in this order and with this wording. In single form the author writes the sections directly.

| Section | Draws on |
|---|---|
| 1. Identity, authority and scope | `identity`, `authority`, `source_boundary`, `declarations`, `evidence_basis`, `coverage` |
| 2. Executive profile | `executive_profile` |
| 3. Central tensions | `central_tensions` |
| 4. Developmental states and transitions | `developmental_states`, `personal_history`, `knowledge_and_beliefs` |
| 5. Cognitive and motivational architecture | `stable_dispositions`, `motives_and_values`, `appraisal_mechanisms` |
| 6. Decision mechanisms | `decision_rules`, `rule_interactions` |
| 7. Directed relationships | `directed_relationships` |
| 8. Communication and performance | `communication_profiles` |
| 9. Ordinary life and personal preferences | `ordinary_life_preferences` |
| 10. Competencies, limits and willingness | `abilities_and_willingness` |
| 11. Stress, conflict and recovery | `stress_responses` |
| 12. Scenario application | `domain_transfer`, `scenario_permissions`, `abstention_conditions`, and a link to any worked applications |
| 13. Counterexamples and limitations | `counterexamples`, `negative_constraints`, `interpretation_history`, `dimension_crosswalk`, `analytical_notes` |
| 14. Evidence navigation | `evidence_references`, or a link to the sidecar |
| 15. Validation and revision history | A link to the validation home, `revision_history` |

- Section 3 may be empty. Any other section with no records prints its coverage state and note. It is not omitted, because an absent heading looks like an oversight.
- Rules, relationships and states are presented as titled entries: authored explanation first, then the fields as a short list or compact table. Uniform short records (evidence, preferences, knowledge) are presented as tables.
- A `NOTE` may stand beside the records it bears on. A renderer prints it in the section of the first record it names.
- Statements show their evidence IDs and any status other than the record's default. Generated output also shows the derived first and last support.
- Names are written out. IDs support the prose and never replace it, so that a reader can follow the argument without a lookup table.
- The reading form MUST NOT be a single long YAML block. In single form, a block holds one record, or a run of short records belonging to that section.
- Rendered links to evidence and commits belong in Section 14, not in the running text.

---

# VII. Implementation and adoption

## 23. Implementation contract

No tool, schema file or CI check is introduced by version 1.0. This section fixes what they must do. It names no language or model provider.

**Schemas**, in a future `governance/schemas/character-reconstruction/`: model, decision rule, developmental state, relationship, communication, evidence, validation, and `extensions/`. They cover shape and closed vocabularies. Reference resolution, time and closure are code, not schema.

| Tool | Input | Output | Must |
|---|---|---|---|
| `validate_character_model` | A model in either form, with sidecars | A report listing errors and warnings by code and record ID | Load single-form blocks in document order and join list components; reject a header component given twice; reject every field these tables do not list; apply Sections 7 to 16; exit nonzero on any error |
| `render_character_model` | `MODEL.yaml` and sidecars | `MODEL.md` | Be deterministic: the same bytes for the same input and version, with no dates, paths or environment in the output. Print authored prose unchanged. Emit the front matter in Section 5 |
| `resolve_character_state` | A model and a query | The qualifying records, with flags | Implement Section 17.2 exactly, judge records as stored, and never guess at an incomparable position |
| `assemble_reconstruction_context` | A model, a query, a size limit | A package with respondent and operator parts, and the digests that Section 20 needs | Implement Sections 17.3 to 17.5. Report every missing mandatory link. Fail rather than break closure |
| `audit_model_provenance` | A model and a repository snapshot | A provenance report | Check that paths, commits and anchors exist, count distinct occurrences, list shared evidence, list evidence-bound fields without their own evidence, report the size of each rule's closure, and compute validation states |

**Errors** (nonconforming): invalid serialization; missing required field without an absence marker; unknown vocabulary value or core key; duplicate or unresolved ID; evidence-bound field without evidence; `valid_until` without `closed_by`; typed derived date; `KNOWS` with a truth other than `TRUE`; maturity above `OBSERVED` on one occurrence without explicit establishment; `PROMOTED_POLICY` without `promoted_by`, or with a result that does not qualify under Section 20 (a header change that no one has judged is only a warning); empty `wording_needs`, or one that names an entry the statement does not cite; a typed `CLAIM` position that differs from the derived one, or a `CLAIM` that mixes branches or continuities; a record named in a `REV` entry without the matching `rev`, except under `MATURITY_REVIEWED`; a `LIMIT` with no evidence, records or `wording_needs`; `PERFORMED_VOICE` without an entry in a permitted lane and observation class; a `DIRECT_OBSERVATION` about the character, or one of the records that Section 16 excludes, that rests only on `PRESENTATION` and `UNRESOLVED` entries; a statement that rests only on them in a record without `presentation_basis.connection`; an explanation given both beside the block and in it; an empty `route` marker on an entry not attributed to `PRESENTATION` or `UNRESOLVED`; a `NOTE` without an explanation; a missing `coverage` entry; `CLAIM` without `rests_on`; `EVIDENCE_BACKED` limit without evidence; rendered file that differs from its source; quartet mismatch.

**Warnings** (a person decides): text that names a position later than the record's cited evidence; a record whose wording needs all of a long evidence list; evidence shared by records that were not reviewed together; one paraphrase reused for many locators; a rule with no counterexample, rival or excluded response of substance; a model whose evidence is all crisis; unbound validation; an unplaced record; section commentary that cites evidence, names a declared person together with a claim, or runs past a short paragraph; `presentation_basis` without `alternatives`; a promotion whose closure header has changed without a recorded judgment; a record ID named in prose and in no link field; a heading that says more than the record's title; a required `KNOW` record with `stance: UNAWARE`; in a model of ten or more rules, a closure that holds more than half of the records.

**Existing tools.** Reuse the restricted YAML loader, canonical serializer and authority parser in `tools/character_index_core.py`. The repository validator already checks links, encoding, secrets, publication hazards and the authority graph; do not duplicate it. A UCRM check should enter CI as a warning for declared native models, become an error only by a separate governance change, and never run against models that declare no conformance.

**Enforceable now, by reading:** forms, authority, IDs, the separation of axes, absence states, evidence entries, permissions, revision entries and hand-assembled packages. **Needs tools before it can be relied on:** package form as current authority, computed digests and validation states, automated retrieval and independent verification.

**Never enforceable by a program:** that a passage supports its sentence, that wording owes nothing to later reading, that a rival is a serious one, that commentary is free of substance, that an author has declared every dependency, or that a model is worth having. A vague model can satisfy every check here. That is why fidelity review is separate and is not optional before a model is offered as mature (Method Section 17).

## 24. Conformance and adoption

Conformance has one declared level. A native model declares it as `ucrm_conformance` in its front matter. A `COMPATIBLE` model declares it only in its mapping document, so that an accepted file, and the assessments that cite it, do not change. It describes representation. **It says nothing about accuracy, capability, authority or readiness.**

| Level | Meaning |
|---|---|
| *(not declared)* | **Legacy.** The project's own convention applies. The model remains fully usable at its existing authority |
| `COMPATIBLE` | Transitional. The model keeps its own format, and a written mapping gives each of its record types, IDs and vocabularies a UCRM equivalent, lists what has none, and states its temporal guarantee: `DATED_STATEMENTS`, `DATED_RECORDS` or `UNDATED` |
| `NATIVE` | The model meets every MUST in this specification, in either form |

Independent verification is not a level. It belongs to one file digest and lives with the validation records (Section 20).

`conformance_checked_by` is `MANUAL` or the tool and version. In a native model, `deviations` lists departures from a SHOULD, with the reason. Size is not a criterion. A minor character with one state, two evidence entries and no rule can be native.

**Adoption**

1. Once this specification is on `main`, it is recommended for a **new architecture** that includes reconstruction. That is not a condition of initiation, and choosing otherwise needs no justification under this document. A project that already has an architecture and no model convention MAY adopt it for new models.
2. Projects with an established convention keep it, and their models keep their authority, until the project explicitly decides to migrate. **No mass migration is authorized.**
3. A MACRP run that issues models in a project with no model convention SHOULD consider UCRM and record the choice (MACRP Section 9.5). Other runs may. It is never a reason to rewrite a model outside the run's scope.
4. A compatibility mapping is documentation. It changes no model and no assessment, and it adds no condition to how the model's existing results are kept.
5. No assessment, discovery row or source boundary changes because a model adopted or did not adopt UCRM.

## 25. Roadmap

Each phase needs its own approval. None starts because this document exists.

| Phase | Delivers | Done when |
|---|---|---|
| 1 Governance | This specification, examples, registration | Reviewed and merged by the owner |
| 2 First pilot conversion | One model converted by hand beside its original, as a noncurrent draft | Its costs and losses are reported against the questions below, and the standard is simplified or kept |
| 3 Schemas and validator | JSON Schemas, `validate_character_model`, `audit_model_provenance`, seeded-defect tests | Every error above is caught by a test, and the synthetic model passes |
| 4 Rendering | `render_character_model`, golden files | Two runs on two platforms give identical bytes. The owner may then approve package form as current |
| 5 Time and context | `resolve_character_state`, `assemble_reconstruction_context` | The cases in Section 10.5 and the closure rules have tests |
| 6 Further pilots | The other conversions, one at a time, with the serialization experiment in the design record | Independent equivalence review and published results, including negative ones |
| 7 Adoption | Compatibility mappings, project decisions, CI promotion | Decided from the pilot's results |

**The main open question is whether the added structure is worth its cost.** Everything after phase 1 should be judged by it. The first pilot conversion needs no tool, because the single form can be written and retrieved by hand. It comes before any tool, so that the cost is known before anything is built on the format. It should also try two savings that a reviewer proposed: one line that lists every required field for which nothing is recorded, in place of repeated absence markers, and model-level defaults for the evidence fields that rarely vary.

Recommended pilot order. Each step is approved separately, and an unfavorable result at one step is a reason to simplify the standard before the next:

1. **Yang Wen-li**: compactness, readability, and how well existing tables map.
2. **Ayanokōji Kiyotaka**: long chronology, evidence by statement, dated retrieval, and carrying results across versions.
3. **Nishikigi Chisato**: behavior that depends on information and on the person, and conditional response families.
4. **Shibuya Kanon**: audiovisual characterization, rival explanations, developmental continuity and transfer between domains.

This specification converts none of them. The pilot reports each of these separately, since a gain in one can hide a loss in another:

| Question | Measures |
|---|---|
| What does it cost to store? | Size of the canonical model, by part |
| What does the respondent receive? | Size of the delivered package, for each question; size of each rule's closure |
| What does it cost to make and keep? | Effort to write, to convert, and to make and propagate one specified correction; errors introduced by doing so |
| What does it cost to use? | Effort to retrieve and to answer |
| Can people read it? | Time and accuracy of a reader who finds an answer in it |
| Is it accurate? | Provenance errors found; later facts leaked; meaning lost or sharpened in conversion; promotions lost to changes that did not matter |
| Does it help? | Behavioral fidelity; calibration; abstention, both too much and too little |

**Stored size and delivered size are different things.** A longer canonical model can be justified if retrieval reliably delivers a smaller and more relevant package. If it does not, it is only longer. If a simpler form does as well at clearly lower cost, that result counts against this specification, and the specification should shrink.

**No claim is made that UCRM improves reconstruction.** That is what the pilot is for.

---

# Governing rules

1. **The model is derived. The source and the literary analysis come first.**
2. **One place to edit each fact, one file that carries authority.**
3. **Attach evidence to the claim, not just to the record.**
4. **Say what is missing, and say which kind of missing.**
5. **Dates come from evidence. Never type a derived one.**
6. **True at S, shown at C and known to the character are three different things.**
7. **A rule never travels without its exceptions, or without what it depends on.**
8. **When the evidence does not decide, neither does the model.** What is missing is marked, and the answer is no wider than what remains.
9. **A result belongs to the exact content that was tested.**
10. **Well-formed is not the same as true.**

# Repository context

- [Generic character reconstruction method](GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md): the analysis that a model records.
- [MACRP protocol](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md): passes that produce and test models.
- [Capability specification](../../characters/RECONSTRUCTION_CAPABILITY_SPEC.md): what assessments may cite.
- [Artifact authority](../../characters/README.md#artifact-authority): the quartet and its transitions.
- [Synthesis architecture template](GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md), Section 8: where a project declares its model format.
- [Worked examples](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md) and [design record](../reports/UCRM_DESIGN_RECORD_2026-12-22.md).

# Revision history

- **1.0 (2026-12-23):** Initial specification. Amended before its first merge, after external review: complete closure over mandatory links, limits on what a marked rule can support, presentation as evidence, no substantive text outside the digest, results bound to what was delivered, reading by task, and a pilot that measures cost.
