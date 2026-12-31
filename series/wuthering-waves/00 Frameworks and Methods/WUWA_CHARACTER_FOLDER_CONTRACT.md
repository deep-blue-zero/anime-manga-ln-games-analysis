---
series: WUWA
artifact_type: character_folder_contract
scope: CHARACTER_ANALYSIS
source_boundary: "Applies to WUWA Git analytical character packages; evidence remains in the canonical Drive plane"
generation: V0.3
status: canonical
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA character-folder contract

## Governing rule

The contract standardizes **analytical responsibilities**, not an identical mandatory file count. A minor character may need one monograph. A major reconstruction project may warrant the complete package below.

No empty monograph, model, or ledger may be created merely to instantiate a filename.

## Artifact-class topology and first-read routing

Keep genuine character-local routing/control surfaces at the character root. For an owner-adopted/current packet, `WUWA_<CHARACTER>_CURRENT_STATE.md` is the primary current entrypoint; retain its root `ANALYSIS_PACKET_README` when it independently owns the packet manifest, provenance, or navigation. For a `draft_noncurrent` packet without a current router, its root packet README is the bounded entrypoint. Do not invent a current router or generic character README for symmetry.

Populate only the classes warranted by existing work:

| Character-local class | Analytical responsibility |
|---|---|
| `01 Evidence and Source-Facing/` | Source-facing deep dives, specialist profiles, evidence/falsification and claim/counterevidence ledgers, relationship/state evidence, ordinary-life analysis, and non-AV evidence identities |
| `02 Reconstruction/` | Readable models (reconstructive profiles), compiled model packages, decision policies, and bounded unfamiliar-situation models |
| `03 Audiovisual and Voice/` | Visual-design profiles/manifests, speech/performance work, machine-audio interpretation and cohorts, AV retrieval plans/joins, and modality-specific reproduction tooling |
| `04 Validation and Readiness/` | Model checks and tests, source/identity/chronology or comparability audits, claim revisions, prior-generation reconciliation, integrity/readiness records, and packet-wide validators |
| `05 Integrated Synthesis/` | Genuinely integrated character monographs or independently justified synthesis |
| `90 Legacy and Superseded/` | Existing materially distinct retired analysis; preserve its established identity and noncurrent veto |

Classify by actual responsibility, front matter, contents, and dependency role rather than filename alone. A source-facing discussion of performance or a character's own counterfactual judgment is not automatically a modality analysis or a compiled counterfactual model. An audio audit belongs in validation when certification is its principal responsibility. Directory location never establishes or promotes authority.

Do not create empty classes or placeholder artifacts. A minimal packet with only one or two populated classes remains valid. Deeper subdivision is permitted when a large class materially benefits from it: Sigrika's `03 Audiovisual and Voice/` separates `Profiles and Plans/`, `Machine Evidence and Manifests/`, and `Tooling and Reproduction/`; smaller packets need not copy that layer. Keep historical delivery/import member paths and checksums as transaction evidence, and use explicit current-path routing instead of falsifying their original locations.

## Packet authority and generation contract

Substantial owner-accepted character syntheses and profiles are current `active_provisional` authority within their declared text/audio scope. An incomplete audiovisual pass limits AV-dependent claims; it does not make the whole packet noncurrent. Generate the complete quartet:

```yaml
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
```

Retain real supersession links when present. Use `draft_noncurrent` with veto=true for an unaccepted working draft, and `historical_legacy` with veto=true for retired analysis. Local file placement, a pre-AV filename, and optional listening gaps do not decide authority. Current authority becomes effective through governed integration into `main`.

Each packet router must distinguish current authority, actual text/audio review, pending AV questions, model-compilation state, and the class and limits of any check or test. A source-facing deep dive plus profiles can be the current interpretive center before a later integrated AV monograph exists. A current nomination plan governs planned work; it is not completed observation. Do not assign a fixed percentage of fidelity to missing AV without an actual measurement design.

## Canonical responsibilities

### `WUWA_<CHARACTER>_CURRENT_STATE.md`

Recommended when a character has more than one substantive artifact or a live evidence/analysis mismatch. It must identify:

- current analytical authority and generation;
- source generation and Drive evidence route;
- completed artifacts;
- open modalities and unresolved evidence;
- default/current state only when justified;
- recommended first-read order;
- next authorized operation.

### `WUWA_<CHARACTER>_CHARACTER_MONOGRAPH.md`

The canonical interpretive synthesis. It should integrate:

- identity and source boundary;
- developmental/state architecture;
- values, goals, fears, vulnerabilities, contradictions;
- ordinary personality;
- relationships;
- speech and interaction;
- narrative/thematic function;
- rival readings;
- bounded predictions and abstentions.

The monograph should explain how facts cohere. It is not a list of traits.

Until an integrated monograph exists, the deep dive named by the packet router fills this role under its present `artifact_type`. A packet has one current portrait.

### `WUWA_<CHARACTER>_RELATIONSHIP_AND_STATE_LEDGER.md`

Create when state or relationship changes are too complex for reliable monograph-only retrieval. It distinguishes:

- developmental state;
- persona/form;
- operational context;
- relationship state;
- evidence density;
- transition evidence;
- unresolved continuity.

Relationships are directed. State A's conduct toward B and B's conduct toward A as separate claims, each resting on that person's own conduct, or mark the missing direction `NOT_ASSESSED`. Existing entries in the title relationship ledger that describe a pair together remain as they are; a new or revised packet entry states the direction.

### `WUWA_<CHARACTER>_ORDINARY_LIFE_AND_PREFERENCES_PROFILE.md`

Create when mundane evidence is dense enough to materially improve reconstruction. Potential domains:

- food and drink;
- leisure, play, hobbies, art, music, travel, celebration;
- crowds, solitude, rest, sleep, sensory attention;
- gifting and preferred shared activities;
- practical skills and competence bids;
- disliked tasks, boredom, frustration, embarrassment;
- money/shopping/haggling where supported;
- clothing/material/aesthetic taste where supported;
- low-stakes social behavior.

Every entry should separate:

1. source fact;
2. analytical implication;
3. extrapolation limit.

### `WUWA_<CHARACTER>_SPEECH_VOICE_AND_PERFORMANCE_PROFILE.md`

Create when speech or voice is analytically material. It has three authority tiers:

1. **Textual speech findings** — diction, register, disclosure style, terms of address, rhetorical moves, relationship/state conditioning, localization differences.
2. **Machine voice findings** — comprehensive measurements, normalized distributions, clusters, contrasts, outliers, and cohort selection.
3. **Human performance interpretation** — direct listening observations that preserve, revise, or reject machine-generated hypotheses.

The machine tier is a required baseline whenever a sufficiently complete usable voice corpus exists. Human review may remain selectively incomplete, but strong acting claims remain open until heard.

### `WUWA_<CHARACTER>_CLAIM_AND_COUNTEREVIDENCE_LEDGER.json`

Recommended for high-confidence reconstruction. Every material claim should carry stable ID, wording, epistemic status, state/situation/relationship scope, supporting evidence, counterevidence, alternative reading, and extrapolation limit.

### `WUWA_<CHARACTER>_CLAIM_REVISION_LEDGER.md`

Create when a major reread, source update, or multimodal pass materially changes claims. Use the controlled transition vocabulary.

### `WUWA_<CHARACTER>_RECONSTRUCTIVE_PROFILE_PRE_AV.md`

The readable operational model. It says how the character is likely to judge, act and speak, under which conditions, and where the model should abstain. It derives from the portrait, the evidence matrix and the claim ledger, and it introduces no interpretation of its own. A new or generally revised profile follows the thirteen headings of the [Character Reconstruction Editorial Standard](../../../governance/analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md); the [mapping below](#compatibility-with-existing-packets) shows where existing packets already meet them. `PRE_AV` in the name records the evidence generation, not a lesser authority. A new readable model has `artifact_type: character_reconstruction_model`, as in the standard's template. Existing files keep their types, which are [mapped below](#compatibility-with-existing-packets).

### `WUWA_<CHARACTER>_CHARACTER_MODEL_PACKAGE.json`

A compact machine-consumption view compiled from the readable model, or in some earlier packets directly from the accepted analysis. It is subordinate to primary evidence, portrait, claim ledger, specialist analysis and readable model. It should normally include:

- identity and state slices;
- core thesis;
- values, goals, fears, vulnerabilities;
- ordinary personality and preferences;
- behavior rules with exceptions;
- relationship models;
- speech/performance model;
- bounded unfamiliar-situation predictions;
- mandatory abstentions;
- evidence artifact references.

Generated scenarios never feed back into canon.

Existing schema versions remain valid. A later version may add `state`, `recipient`, `appraisal`, `adverse_evidence_ids`, `rival`, `disconfirmation`, `rule_status` and `validation_ref`. A `probability` field stays null.

### Model checks and tests

Existing files are named `WUWA_<CHARACTER>_MODEL_FIDELITY_CHECK.md` or `WUWA_<CHARACTER>_MODEL_FIDELITY_AND_STRESS_TEST_PRE_AV.md`. Each result names its class from [Phase 13 of the reconstruction protocol](WUWA_CHARACTER_RECONSTRUCTION_PROTOCOL.md#phase-13--checking-and-testing). A constraint probe is an adversarial check, not a statistical benchmark. Scenarios should cover:

- state selection;
- ordinary low-stakes behavior and unstructured time: shopping, meals, gifts, boredom;
- praise, embarrassment and minor failure;
- unfamiliar public social settings;
- relationship sensitivity, including disagreement;
- crisis choices that expose contradictions, and whether the contradiction is kept;
- speech/register fit;
- ambiguous romance cues, and leakage from romance or archetype expectations;
- transfer between languages: a trait or manner taken from one dub and applied to the character in general;
- visual presentation: promotional framing mistaken for habitual behavior;
- abstention where source evidence is insufficient. Correct abstention is a pass condition; a good answer is not necessarily decisive.

**How older wording is read.** A document written before version 0.3 of this contract is a constraint probe if it records a verdict for each scenario. If it lists only scenarios and expected answers, it is a set of probes that nobody has recorded running. Cartethyia's V0.2 check also compares the model with known scenes; the index gives its classes. The [character index](../07%20Evidence%20and%20Indexes/WUWA_CHARACTER_INDEX.md#qualification-and-currentness) says which packets are which. Verdicts such as "pass", "pass with risk", "strong pass", "constraint present", "fidelity: strong" and "passes the fidelity gate" all mean that, in the author's own judgment, the model contains the constraint. A "predicted response" is the answer the author expected. No scene was withheld and no prediction about conduct was frozen in any current packet. A `VALIDATION_REPORT.json` is an integrity check: it shows that identifiers, counts, joins and authority fields agree, not that an interpretation is right.

## Order of authority inside a packet

This order holds in every packet. The [corpus manifest](../08%20Audits%20and%20Manifests/WUWA_MANIFEST.md#authority-order) refers to it.

1. Primary evidence.
2. Accepted analysis: portrait, evidence matrix, claim ledger with its revisions, specialist profiles. A dated claim revision that cites the source states the current position, and the portrait is corrected to match it.
3. Readable model.
4. JSON package.
5. Checks and tests. They can call a rule into question; they are not evidence about the character.

Each rule has one authoritative statement, and this is where it stands:

| Packet | Authoritative wording of a rule |
|---|---|
| New or generally revised | The readable model |
| Earlier, with a JSON package | The JSON, until the next general revision; a readable profile explains it |
| Aemeath, Chisa, Denia, Lynae | The readable profile |
| Cartethyia | Two generations with different state labels. The JSON package (V0.2, states `S0` to `S5`) and the readable profile of the rebuild (states `D0` to `D4`) share no rule IDs. Until queue row Q5 is decided, name the generation you use and do not combine them |

For the wording of a rule this table decides, not the order above. If two statements of a rule differ, do not use the rule: follow the claim ledger and add the repair to the [revision queue](../07%20Evidence%20and%20Indexes/WUWA_CHARACTER_INDEX.md#revision-queue).

Never renumber or reuse a rule ID. A withdrawn rule keeps its ID and says that it is withdrawn. Thirteen packets have a `reproduce_validation.py` script. The scripts pin the number of rules, and also claim, evidence and probe counts, some wording and file statuses. Change the script and its report together with the packet. If the source tree is unavailable, say that the source crosscheck was not repeated; do not carry the old result forward.

## Bounded character and relationship studies

A bounded study answers one question about one person, or about how two people treat each other, over a fixed and verified horizon. It needs neither a complete reading of the title nor a full packet. Types: `bounded_character_study`, `bounded_relationship_study`.

**Before it starts**

| Condition | Test |
|---|---|
| Horizon | The *horizon* is the part of the game the study may use: either a whole release or a stated point in the story. With a whole release every released occurrence is used, and one whose place in the story is unknown is marked `UNPLACED`. With a story point it is withheld and listed. Release, regions and languages are named, and missing or unreachable members are listed. A whole-release set is never given to a prospective reader of that release |
| Context set | One set belongs to one person, or to one form where forms are separate subjects: every occurrence found in the named source classes, as whole scenes with options and conditions. A pair uses two sets with the same release, horizon and source classes, or the difference is named; a scene with both people is marked in each and counts once. The player character, or anyone present in most of the game, needs no full set, and the study then makes no general claim about that person |
| Accepted source | The source agent prepares the set. A source reviewer, who did not prepare it and takes no other part in the study, repeats the narrative protocol's [acceptance test](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#acceptance-test-for-a-proposed-block) inside each scene. A container with no internal order, such as a profile or a set of idle lines, is marked `UNORDERED` and needs no entry, exit or order. The order between scenes is tested only where a claim depends on it. The result is entered in the [source-coverage audit](../01%20Source%20Lock%20and%20Inventory/WUWA_SOURCE_COVERAGE_AUDIT.md#accepted-scopes-for-character-studies). Neither the 3.6.0 lock nor an existing packet's collection is an accepted set by itself |
| Identity | Each occurrence used is decided. Compound, hidden and generic speakers are excluded or resolved one by one. The limit on lines with an unresolved speaker is fixed before screening |
| Failing scenes | A scene that fails the test for membership, references, branches or order is withheld whole, listed with the reason and the number of the person's lines it holds, and not used as evidence. The study says whether the loss could change its thesis. Withholding a scene does not cure a failed test for text or joins. A scene with missing text at an entry, an exit, a choice or the first line after a choice is delivered with the gap marked and supports no claim. Its missing lines, and those of a withheld scene, count towards the permitted share, and the result gives, for each source class, how many delivered lines lie in such scenes |
| Authorization | The owner names the subject, horizon and surfaces. Opening text to screen it is already part of the work and needs the same authorization |
| Independence | A principal, a separate screener and a critical reviewer work in separate contexts |

If the scenes selected for full reading cover most units of a contiguous arc, or the study produces one record per unit in sequence, it is a story reading and is authorized as one. The size of the context set does not decide this. Its [order beside a story run](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#two-missions-one-evidence-base) is set in the architecture.

**Screening.** The screener works from the identity crosswalk and the list of surfaces, without the thesis or a list of important scenes. A *surface* is a class of source in which the person can appear: main story, companion or character quest, side story, limited event, profile and archive, affinity content, messages, repeatable lines, items and environment text, and other people's reports. For each surface the screener records:

- whether it was searched; searched in part, with the number of scenes whose text is missing; absent; or not extracted, with the keys used;
- the count and how it was obtained, what was reached and why the rest was not, and the unlock, route or time condition;
- the contexts covered: ordinary, crisis, public, private, and with whom;
- whether the surface could have shown the trait in question, and the channel inspected.

The selection is fixed before a thesis is drafted; later additions are dated. The reviewer samples the excluded material, including every surface from which nothing was used. Absence is a finding only where there was an opportunity and it was screened. New and generally revised packets record the same screening of optional content.

**Opening and front matter.** The front matter says `reading_stance: FOCUSED_RETROSPECTIVE` and names the owner's instruction and the accepted source scope, because repository checks do not treat a study as a sequential reading and will not ask for them. The text opens with one line that counts the person's main-story scenes read, partly available and not available, and the number of scenes that could not be searched. It then says that the study was written with knowledge of its whole horizon, chose its scenes for their bearing on one person and does not count the story units it uses as read. A new or generally revised monograph or model opens with the same count; existing packets are not changed for it.

**A claim that someone changed** needs both occasions read, an order between them that rests on more than `STORAGE_ORDER` or `UNKNOWN`, and a list of the main-story sequences between them that are missing. While a missing sequence could explain the difference, the claim stays `OPEN`. An account of development across a horizon needs every main-story sequence of that person in the horizon. A trust, affinity or unlock level is a condition, not a time, and an `UNPLACED` occurrence supports no claim of change.

**Acceptance.** The critical reviewer, not the principal, records acceptance, and the principal then posts the study's rows. All of this must hold: the coverage record is complete and exclusions were sampled. The reviewer returned to the source for the decisive scenes and at least one adverse case. Each trait claim has a varied basis and names its strongest rival. Ordinary conduct is covered or its absence explained. In a pair, each direction rests on that person's own conduct. Speech claims name the language, and performance claims name an inspected channel. The section 15.6 check of the handoff contract is recorded. An appendix gives, for each participant, the assignment, the source inspected, prior exposure and latent knowledge of the game, the material findings with locators, and the decision on each finding: adopted, qualified, rejected or left open.

**What it may not claim.** That a story unit has been read; that anything was predicted; the absence of a trait on a surface that was not screened; what happened in a missing scene; title-wide importance or frequency; performance qualities from text or acoustic measurement; or a capability grade. The study joins the material withheld from later story readers of the same horizon.

**Where it stands.** Name it `WUWA_<SUBJECT>_BOUNDED_STUDY_<TOPIC>.md`, or `WUWA_<A>_TO_<B>_BOUNDED_STUDY_<TOPIC>.md` for a pair, in `01 Evidence and Source-Facing/` of the person whose conduct it examines. A person without a folder gets one with only this class, and the character index is then the entry point. Until it is accepted, keep the draft directly in `04 Character Analysis/`, beside the packet folders, with `draft_noncurrent`. Most packet validators check `status`, `do_not_use_as_current_authority` and `source_commit` in every file of their packet. Give an accepted study the packet's `source_commit`. The scripts of Augusta and Iuno also demand `status: canonical` and must be changed to admit a study. When the study is added, run the packet's `reproduce_validation.py`. If it fails only because of the new file, change the script and its report in the same commit and say so. The file never goes in the sequential-readings directory, and its `artifact_type` never ends in `_deep_reading`.

## The player character

Rover is present in most relationships and is partly made by the player. Separate four things: what every route shares, what the player chooses, what other characters attribute to Rover, and what the game imposes. Only the first and the last can support a disposition. A chosen line is evidence about the option, not about the person. Affinity-gated intimacy keeps its unlock condition and is not the default relationship.

State labels such as `S0` or `D0` are local to one packet, and in Cartethyia to one generation. Never align them across characters by number.

## Minimal and expanded packages

A legitimate minimal package may be:

```text
<Character>/
└── 05 Integrated Synthesis/
    └── WUWA_<CHARACTER>_CHARACTER_MONOGRAPH.md
```

A reconstruction-oriented package may contain every role above. Split only when the independent document will be maintained as a canonical topical home.

## Evidence boundary

Do not copy into the character folder:

- large scene/evidence JSONL;
- raw or normalized dialogue corpora;
- full text maps or flow states;
- audio files or FLAC shards;
- runtime package trees;
- contact sheets or video clips;
- machine line-level measurement tables too large for public analytical Git.

Store those in Drive. The Git profile synthesizes them and preserves stable pointers.

## Compatibility with existing packets

Existing packets keep their files and headings. This table shows where each responsibility of the editorial standard is already met. It was built from file roles, headings and JSON fields, not from a reading of all the prose, so confirm a row when the packet is next revised. No packet needs its own copy.

| Standard heading | Where current packets hold it | What is commonly missing |
|---|---|---|
| 1 Executive profile | Opening of the deep dive. In JSON: `thesis` (Phoebe, Qiuyuan, Sigrika, Yinlin), `core_thesis` (Cartethyia) | A short profile in the nine packages that carry only `model_purpose` (Augusta, Brant, Cantarella, Changli, Iuno, Jinhsi, Luuk Herssen, Shorekeeper, Zani) |
| 2 Scope and boundaries | Packet router; source census audit; JSON source fields | What the author had already seen. A source census audit in Aemeath, Cartethyia, Chisa, Denia and Lynae |
| 3 Stable dispositions | Deep dive; sections of the Aemeath, Chisa, Denia and Lynae profiles; `persistent_drives`, or `drives` in Sigrika | Separation from current state |
| 4 Developmental states | Relationship and state profile; character-state crosswalk; `state_labels` or `state_slices` | Machine-readable states in the same nine packages |
| 5 Situational modifiers | State-selection section of the profile; `required_scene_inputs` or `required_inputs` | Little |
| 6 Values, motives, appraisal | Deep dive; drives sections (Aemeath, Cartethyia, Chisa, Denia, Lynae, Sigrika) | Appraisal inside each rule |
| 7 Decision rules | JSON `rules` or `behavior_rules`; "Rule map" or decision sections in the profile | Appraisal, disconfirmation, status |
| 8 Speech, voice, register | Speech and machine-voice profile; four-dub ledger | Register by recipient in one table |
| 9 Directed relationships | Relationship profile; recipient modifiers; relationship ledger | The reverse direction as its own claim |
| 10 Domain behavior | Ordinary-life profile; specialist profiles | Little |
| 11 Counterevidence | Evidence and falsification matrix; claim-revision ledger | No claim-revision ledger in Aemeath, Chisa, Denia or Lynae; Sigrika has an audio revision ledger |
| 12 Limits and abstention | JSON abstention lists (`abstentions`, `abstention_triggers`, `knowledge_abstentions`, `mandatory_abstentions`); stop conditions in the profile; audiovisual retrieval plan | Demonstrated limits kept apart from missing evidence |
| 13 Validation and revision | Fidelity test; validation report; revision ledger; router | Test class, exposure, model version tested |

The [character index](../07%20Evidence%20and%20Indexes/WUWA_CHARACTER_INDEX.md#qualification-and-currentness) lists which kinds of model each packet holds. Existing `artifact_type` values are kept and read as follows.

| Role | Existing values | New documents use |
|---|---|---|
| Portrait | `character_monograph` (Cartethyia); `character_deep_dive_pre_av` (Brant, Cantarella, Cartethyia, Changli, Iuno, Jinhsi, Shorekeeper); `character_deep_dive` (Luuk Herssen, Phoebe, Qiuyuan, Yinlin); `source_facing_character_deep_dive` (Aemeath, Denia, Lynae); `continuous_character_deep_dive` (Augusta, Zani); `deep` (Sigrika); `character_deep_reading` (Chisa, see queue row Q9) | `character_monograph` |
| Readable model | `reconstructive_profile` (Aemeath, Denia, Luuk Herssen, Lynae); `reconstructive_profile_pre_av` (Brant, Cantarella, Shorekeeper); `model` (Augusta, Iuno, Qiuyuan, Sigrika, Yinlin, Zani); `prose_reconstructive_model` (Cartethyia); `character_reconstructive_profile` (Chisa) | `character_reconstruction_model` |
| Bounded study | None exist | `bounded_character_study`, `bounded_relationship_study` |

The four packets without a JSON package are not incomplete; compile one when a consumer needs it. The three without a readable model are in the revision queue.

## Editing cost

Before editing a file that a registry row, capability assessment or ethical assessment cites, confirm that the change is analytical. A cosmetic edit makes the assessment stale and buys nothing. Do not convert an accepted packet to new headings, wording or schema for its own sake.

## Required same-change updates

When a character package is created or materially revised, update as applicable:

- character current state;
- `07 Evidence and Indexes/WUWA_CHARACTER_INDEX.md`, including the qualification and currentness row, and a queue row when work is left open;
- `WUWA_CLAIM_EVIDENCE_INDEX.md`;
- title-wide state/relationship/open-question ledgers;
- `CURRENT_STATE_AND_CORPUS_MAP.md`;
- revision ledger;
- corpus manifest/audit.

Changes that follow from a story reading are applied in the checkpoint batch described in the [longitudinal architecture](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#update-transactions).

## Revision history

- 2026-12-31: V0.3. Added the readable-model role, the order of authority inside a packet with the place of each rule, bounded studies, the player-character rule, the compatibility mapping and the editing cost. Retitled the fidelity role "Model checks and tests", stated how older test wording is read, and took over the topic list from Phase 13 of the reconstruction protocol. No packet was changed.
