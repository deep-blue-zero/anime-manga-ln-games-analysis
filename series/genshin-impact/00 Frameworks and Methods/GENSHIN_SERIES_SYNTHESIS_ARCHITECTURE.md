---
title: "Genshin Impact: series synthesis architecture"
artifact_id: GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE
artifact_type: project_synthesis_architecture
series: GENSHIN
version: "1.0"
generation: SERIES_INITIAL
status: canonical
scope: "Series-level accumulation, products, gates and authority; Furina V1 keeps its own architecture"
authority_scope: source_bounded_initial_design_only
source_boundary: "No source accepted or admitted at series level; Furina V1 locked at 7.0.0; a later 7.2.0 extraction is reported only"
canonical_home: "series/genshin-impact/00 Frameworks and Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md"
created: 2026-12-31
last_updated: 2026-12-31
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Genshin Impact: series synthesis architecture

## 1. Purpose, scope and authority

This document says what the series-level project produces, where each result is kept, who may do what, and when something is finished. It is paired with the [series analytical method](GENSHIN_SERIES_ANALYTICAL_METHOD.md). Its lifecycle state is `INITIAL`: it was designed from source reconnaissance, before any series-level reading.

The root also holds Furina V1, an independent generation with its own [method](GENSHIN_FURINA_ANALYTICAL_METHOD.md) and [architecture](GENSHIN_FURINA_SYNTHESIS_ARCHITECTURE.md). The [entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md#scope-and-authority) says which pair governs what. This architecture supersedes nothing in V1. Who may update V1 and who reviews an update is settled in the [revision policy](../CURRENT_STATE_AND_CORPUS_MAP.md#revision-policy-for-furina-v1). The packet rules below do not apply to it.

Higher policies apply: [initiation and architecture](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [execution topology](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md), [continuation](../../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md), [handoff](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) and [archive authority](../../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md).

## 2. Two missions, one evidence base

Both missions use the same source register, identity decisions and ledger. Each has its own question, unit, evidence duty, record, acceptance gate and products.

| | Story mission | Character mission |
|---|---|---|
| Question | What does this work do and argue? (Section 3) | Who are these people, and what can be expected of them within stated limits? |
| Unit | A **causal block**, chosen from story structure ([method](GENSHIN_SERIES_ANALYTICAL_METHOD.md#4-the-story-reading-unit)) | A **context set** for one person at one horizon; two sets for work on a pair ([register](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#61-two-kinds-of-deliverable)) |
| Evidence duty | Read every member and every option of the block | Screen every named surface for the person and account for what was left out ([contract](GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md#4-bounded-studies)) |
| Products, in order | Reading, checkpoint, specialist or regional synthesis, story synthesis bounded to a release | Study, monograph where the person qualifies, operational model from accepted analysis, independent test |

**Order between them.** Neither mission waits for the other to cover the whole game. If the owner has authorized a prospective reading of the same material, a character study of it waits until that reading is frozen. The reason is blindness and not rank. Otherwise the study may proceed, and it joins the material withheld from later readers. Material from one mission never fills missing coverage in the other.

**Conflicts between sources.** The first question is technical: same release, same language, same scene, sound tie between record and text? Only a disagreement that survives this check is a disagreement inside the work. It then stays visible in the ledger as rival accounts, each with its speaker and interest. The game's own later explanation does not silently replace an earlier account.

## 3. Questions of the story mission

These are questions, not findings. An accepted block says which of them it bears on. "No new evidence" is a valid answer.

1. **Causality.** What makes each consequential turn happen, and which explanations given inside the story are later contradicted?
2. **Disclosure.** In what order is the player told things, and what does the difference from the order of events do?
3. **World rules.** What does the world permit, forbid and cost? Which rules are shown, and which are only asserted?
4. **Institutions and power.** Who holds authority, on what basis and by what means, and who disputes it?
5. **Ethics and agency.** Which choices are real, for whom, and who bears the cost?
6. **Form.** How do quests, choices, books, item text, interface and the split between required and optional material carry meaning?
7. **Motif and theme.** What recurs, what changes with each recurrence, and what resists the pattern?
8. **Peripheral view.** What does the story look like to those who are unnamed, minor or on the losing side?
9. **Rival readings.** What is the strongest contrary account, and which passage would decide?
10. **Release change.** What did a later release add, reframe or contradict?

Questions about the content of this particular story are added when a first block is proposed ([method, Section 12](GENSHIN_SERIES_ANALYTICAL_METHOD.md#12-questions-specific-to-this-games-story)).

## 4. Where results are kept

### 4.1 Files

Folders `00` to `08` hold Furina V1 and the series frameworks, register and ledger. New series products go into three new folders, so that nobody has to guess which generation a file belongs to. **No new folder exists yet.** Each is created with its first accepted file. Of the files below, only the first three exist.

| Home | Holds | `artifact_type` |
|---|---|---|
| [`GENSHIN_SERIES_SOURCE_AND_INTAKE.md`](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md) | Locks, tests, coverage, acceptance, identity, intake, changes, viewing owed | `project_source_and_intake_register` |
| [`GENSHIN_SERIES_LEDGER.md`](../03%20Longitudinal%20Ledgers/GENSHIN_SERIES_LEDGER.md) | State, claims and reconciliation rows | `project_state_claims_and_reconciliation_ledger` |
| [`GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md`](GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md) | Rules and qualification record of the character mission | `project_character_and_reconstruction_contract` |
| `10 Story Mission/GENSHIN_STORY_<block>_READING.md` | One accepted story reading: the essay | `story_block_deep_reading` |
| `10 Story Mission/GENSHIN_STORY_<block>_RECORD.md` | The record attached to that reading, with the frozen accounts and expectations | `story_block_record` |
| `10 Story Mission/GENSHIN_STORY_<boundary>_CHECKPOINT.md` | What is understood at a real boundary | `story_checkpoint` |
| `10 Story Mission/GENSHIN_STORY_<question>_SPECIALIST.md` | One recurring question (Section 7) | `story_specialist_synthesis` |
| `10 Story Mission/GENSHIN_STORY_<region-or-release>_SYNTHESIS.md` | Regional or release-bounded story synthesis | `story_synthesis` |
| `11 Character Mission/GENSHIN_CHARACTER_<subject>_<horizon>_STUDY.md` | One person at one horizon | `bounded_character_study` |
| `11 Character Mission/GENSHIN_CHARACTER_<A>_TO_<B>_<horizon>_STUDY.md` | One directed relationship | `bounded_relationship_study` |
| `11 Character Mission/GENSHIN_CHARACTER_<subject>_<horizon>_MONOGRAPH.md` | Self-contained portrait of a qualified person | `character_monograph` |
| `11 Character Mission/GENSHIN_CHARACTER_<subject>_<horizon>_MODEL.md` | Operational model derived from accepted analysis | `character_reconstruction_model` |
| `11 Character Mission/GENSHIN_CHARACTER_<subject>_<horizon>_VALIDATION.md` | Tests of one model version | `model_validation_record` |
| `12 Integrated Synthesis/GENSHIN_<scope>_INTEGRATED_SYNTHESIS.md` | Both missions at the same horizon | `integrated_synthesis` |
| `08 Audits and Manifests/GENSHIN_SERIES_<boundary>_AUDIT.md` | Coverage, role gaps, review results | `project_audit` |

Only a story reading may carry a type that ends in `_deep_reading`, and `soma_character_reading` is not used. The repository treats both as sequential readings. A character study is not one. The check does not test the attached record, which is entered only during an authorized run.

New work on Furina uses these paths and names. A later portrait that replaces V1's declares the supersession. V1's ledgers, claim IDs and specialists are not extended to other people.

### 4.2 Responsibility matrix

| Dimension | Captured in every reading or study? | Cumulative home | Final destination |
|---|---|---|---|
| Causes, consequences and disclosure | Yes | Ledger: state and claims | Story synthesis |
| World rules; institutions, factions and regional order | When shown or asserted | Ledger: `WORLD_RULE` and `INSTITUTION` rows | Specialist, then story synthesis |
| Themes and motifs | When recurring | Ledger: `THEME` rows. A motif seen in one block stays in that reading | Story synthesis |
| Form: quest design, choice, optional material | Yes | Ledger claims | Specialist on form |
| Character conduct and ordinary life | Action, context, possible motive, alternatives | Ledger: `CHARACTER` rows; coverage record in the study | Monograph for each qualified person; operational model as a separate product |
| Relationships | A to B and B to A separately | Ledger: `RELATION` rows | Relationship study, monographs |
| Who knows what, and when | Yes | Ledger: `KNOWLEDGE` rows; `disclosed_at` on every row | All syntheses |
| Choices, endings and unlock conditions | Yes | Register coverage; selectors on ledger rows | Statements limited to a branch |
| Speech and wording by language | When it carries a claim | Ledger claims with witness | Character study or monograph |
| Staging, voice, music | Only as a question while evidence is text | Register, viewing and listening list | Later media work |
| Expectations and forecasts | Prospective readings only | Attached record; `FORECAST` rows | Checkpoint |
| Contradictions and corrections | Yes | Ledger: reconciliation rows | The claim they concern |
| Release changes | At each intake | Register: change rows | Affected claims |
| Local detail with no later consequence | Yes | The reading itself, marked `LOCAL_ONLY` | None |

Every home is initialized and empty, apart from one reported intake. Staging, voice and music are deferred, because no channel for them is admitted.

A part of the ledger becomes its own file when one file hinders work. IDs do not change.

## 5. Who reads, who reviews, who may know

This is the standing configuration for a story block under [topology Section 4.1](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading).

| Role | Receives | Does |
|---|---|---|
| Integrator, a separate person for the whole block | Everything | Builds the packets, releases the reading copy, enters every freeze, commits the team's text, posts ledger rows and writes reconciliation |
| Principal | The packet with the whole block. May already know the outcome, and then says so | Writes the reading and decides on each finding |
| Independent specialist | The packet with the whole block, before any draft | Contributes source-based work on an assigned dimension |
| Critical reviewer | The packet with the whole block. Before the draft, reads the passages that look decisive; then the draft; then passages the draft does not cite | Challenges attribution, placement, inference and lost evidence, from the source |
| Prospective reader, added when that label is wanted | The packet, then the block in parts | Freezes accounts and expectations. Posts nothing |

The specialist's dimension is chosen for the block. Likely choices are duplicate renderings and routes, wherever `CodexQuest` and `Talk` overlap; world rules and institutions as told by competing sources; and CHS wording with its JP and EN versions. Without a prospective reader a block can still be read and accepted, labelled retrospective. Without independent contexts it is not accepted, and the blocker is recorded in the entrypoint.

**The whole team works from packets.** Prospective reader, principal, specialist and critical reviewer are detached participants under [Agent Routing, Section 6](../../../governance/AGENT_ROUTING.md#6-mandatory-first-read-order). They open nothing in this repository beyond their packet and return their text. The entrypoint, V1's file names and the ledger reveal outcomes. In the terms of that rule the integrator is the principal, and reads the repository in full. Topology Section 4.1 normally makes the principal the integrator. Here they are separate, because the integrator must see withheld material. The principal still writes the reading and decides on every finding.

**Packet.** Someone outside the team, such as the source reviewer, checks it before release. It holds:

- the block ID, languages, stopping points, and the position and kind of each marked gap;
- Sections 2 to 11 of the method, the ten story questions, and the [contract's rule for the Traveler and Paimon](GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md#3-the-traveler-and-paimon). Repository policies and the register's terms (its Sections 4.2 and 4.3) may be added;
- for anyone who drafts or reviews, the ledger's row contracts (its Sections 2 to 4) and handoff contract Section 15. Nobody on the team opens the ledger file for them, because later rows stand in the same file;
- accepted readings of blocks that stand earlier in the story or, in a long run, their synopses and exit states with the last checkpoint;
- an entering state, built by **selecting** story, theme and claim rows whose `disclosed_at` is a block this reader has finished. It is never a copy of the ledger up to some point. Rows from a character study, reconciliation rows, rows with `disclosed_at: UNKNOWN` and the reviewer's notes are left out. Rows from an optional block enter only if this block names it as a prerequisite. The packet's copy of a row leaves out fields that show a later change, such as `validated_through` and `last_retested`.

"Earlier" follows the position field in the [register, Section 5.2](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#52-coverage-and-acceptance-row), not the block number. An unlock condition is stated without the outcome behind it. A packet never contains a route to the source beyond its block.

**Reading copy and manifest.** Nothing of either is released until the block is `ADMITTED`. The packets of the principal, specialist and reviewer also hold the whole block in every accepted language, and its manifest, with stored links, conditions, speaker status and provenance. In that copy, a use of a member outside the block is left out. A prospective reader receives the [reading copy](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#64-reading-copy) one part at a time, each after freezing the account of the one before, and the member list only after the last part. Until then the manifest stays outside Git, and the register holds only its digest and the row of Section 5.2, which names no member.

**Withheld material.** Later blocks, unplaced material, character studies and their rows, Furina V1, reconciliation rows and the reviewer's notes stay closed to everyone on the team who still has a block to read inside the same boundary. Freezing one block does not open them. Nobody on the team opens the attached record before their own findings are frozen.

**Decisions.** Decisions rest on the block alone. The integrator checks that every finding has a decision, and may return one only on grounds found inside the block.

**Exposure** uses the classes of [Section 10.3 of the reconstruction protocol](../../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#103-exposure) and is given as a class and a boundary, never as a description of what was seen. Prior knowledge of the game is `CANNOT_BE_EXCLUDED` unless shown otherwise.

**Reduced configuration.** One separate context may act as both specialist and reviewer for a very short unit: one repeatable request with its variants, one short readable, or one small set of ambient lines. Each use records its reason. An Archon Quest act, a story quest act and a hangout never qualify.

### Transaction record

Each reading and each study ends with a record that names every participant's assignment, the source inspected, exposure, material findings with locators, and the decision on each finding: adopted, qualified, rejected or left open. For a reading it stands in the attached record. **Without it the work is not accepted.**

### Order of acceptance

1. The principal drafts. The reviewer tests the draft and its locators, and the principal answers.
2. Forecasts are judged, and ledger rows are drafted.
3. When the gate in Section 8.1 is met, the integrator accepts the reading in one commit that also posts its rows.
4. The integrator then writes reconciliation rows.

## 6. What each mission may say, and how findings travel

The limits of each mission are in the [method, Section 8](GENSHIN_SERIES_ANALYTICAL_METHOD.md#8-what-an-accepted-story-reading-contains), and the [contract, Section 4.7](GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md#47-what-a-study-may-not-claim). Model output, simulated dialogue and forecasts from a model never enter a story reading or a packet. A model is not evidence for the analysis it came from.

### 6.1 Routes between accepted results

| Direction | Route | What never happens |
|---|---|---|
| Story to character | Reconciliation row, return to the source, then a revised claim or a successor | A portrait is edited to match a reading's wording |
| Character to story | A reconciliation row that names the story row and the character claim. The integrator returns to the source and records an outcome | The accepted reading or an earlier row is rewritten, or a comparison is written into them, because later readers open them |
| Series to Furina V1 | A `SERIES_TO_FURINA_V1` row names the V1 claim and the evidence. What may change in V1 follows its [revision policy](../CURRENT_STATE_AND_CORPUS_MAP.md#revision-policy-for-furina-v1) | A series document edits a V1 file, or treats V1 as wrong because it is older |
| Furina V1 to series | V1 may point to a question or a passage. The series returns to accepted source and forms its own finding | A V1 conclusion is copied into a series row |

### 6.2 Reconciliation

1. **Open** a `GEN-X` row when an accepted result disagrees with, narrows or adds to an accepted claim ([ledger, Section 5](../03%20Longitudinal%20Ledgers/GENSHIN_SERIES_LEDGER.md#5-reconciliation-and-contradictions)). The integrator writes and decides it.
2. **Return to the source.** Read the decisive scene and the strongest contrary case again. Agreement between two documents is not evidence, and a claim confirmed by a scene it already cites has no new support.
3. **Name the cause** and **decide**, with the values listed in the ledger. If the disagreement is not resolved, both accounts stay, each with the evidence that would decide it.
4. **Apply** the change to the claims concerned, and mark models, tests, checkpoints and assessments that used them as stale. A frozen document is corrected by erratum or successor. An error that the block itself shows gets a dated erratum beside the reading at once. One that rests on later material stays in the reconciliation row.
5. **Close.** A reviewer who did not make the decision checks the source and the list of affected files.

## 7. Specialist studies

A specialist study answers one question that recurs, gathers evidence across blocks, changes later interpretation, and has no adequate home elsewhere. Three are anticipated, from starting descriptions that native data must verify. None is mandatory, and none exists.

- **Regional political order.** The game is organized by region, so institutions may recur across main, side and event material.
- **World rules and history as told by competing sources.** Books, item text and quest testimony are separate kinds of witness.
- **Quest form and optional material.** A player can finish the main story without the side material, so what the work says may depend on what was played.

As a starting value, a study is proposed when three accepted blocks from at least two separate quest chains bear on the question. The integrator may propose one earlier or later with a reason.

## 8. Completion

### 8.1 Gates

No gate opens the next one.

| Gate | Passed when |
|---|---|
| Foundation | Method, architecture, contract, register and ledger exist, agree and are routed from the entrypoint. The lock stays CLOSED |
| Source accepted for a scope | The source reviewer repeated the tests in the [register, Section 6](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#6-tests-before-a-scope-can-be-accepted) for that scope |
| Admission | The owner's act described in Section 9, for one accepted scope of either mission |
| Block or study accepted | Every requirement of the method, or of the contract, is met, the transaction record is complete and ledger rows are drafted |
| Ledger reconciled at a boundary | No accepted block or study has pending rows. Open contradictions are listed |
| Story synthesis readiness | Section 8.3 |
| Character readiness, per person | The person qualifies, and the evidence that the portrait's **own claims** need has been accepted and read. The rest of the main story is not required |
| Integrated synthesis readiness | Both of the above within the same declared scope, after a role-gap review |
| Validation | Independent return to decisive sources, and a contrary account |
| Release or freeze | Exact scope and file list recorded, remaining gaps stated |

### 8.2 Milestones that need the other mission

| Milestone | Condition |
|---|---|
| Specialist study centred on a relationship or a person's change | Character findings for the people concerned, at the same horizon |
| Story claim about a stable motive or disposition | A character finding. Without one, the claim is limited to conduct in the block, or marks the motive it assumes as `UNASSESSED` |

### 8.3 Story synthesis bounded to a release

It may begin while character coverage is incomplete. These conditions may not be incomplete.

1. The boundary is one bound release with a complete list of main-story members.
2. **Every main-story block is accepted as read.** A block that the source cannot supply may be a named gap only if the reviewer finds it peripheral. A block that is available but unread is not a gap.
3. Every optional surface has a disposition, and deferred ones are listed with the claims they could change.
4. The ledger is reconciled to the boundary, and forecasts are judged and reported, failures included.
5. Each story question has an answer, a dispute or a statement that evidence is insufficient.
6. A role-gap review has covered world, institutions, form and minor participants as well as leading characters.
7. An independent reader has written the strongest contrary account from the source.

The synthesis opens with its boundary, the number of accepted blocks, the statement that it does not claim complete character coverage, the characters without an accepted study at that boundary, and the claims that depend on them.

It is not called a full-series, integrated or character-complete synthesis. If a gap in the main story carries weight, the product is a synthesis of an act, a region or an arc up to the gap. Profiles, item text and character studies cannot bridge it.

## 9. Authorizing work

**Only the owner opens the lock.** The change that opens it is published as a draft pull request. It names one operation, which may be a character study, and it links the acceptance record of the scope and the owner's instruction in the owner's own words. A merge by itself is not that instruction, because the CI agent merges ordinary pull requests of this branch. The same holds for authorizing a further run while the lock is OPEN. An accepted source, an open lock, a list of next steps and an entry in the queue are none of them permission to read or to prepare.

**The queue** in the entrypoint orders story blocks and ranges. Each entry names the scope and what both missions will take from it, and the owner sets the order. One story block or story range is active at a time. A character study of admitted material may run beside it and takes no place in the queue, unless a prospective reading of the same material is authorized and not yet frozen. It records the owner's instruction and accepted scope in its own front matter, also when it is the first work of the project. When a study is accepted and no story run is active, `next_permitted_operation` returns to `NONE_AWAITING_RUN_AUTHORIZATION`.

**Which main-story block comes first.** The earliest one in the order of play that passes its tests is offered first. A later one needs the owner's explicit choice. A block read before its predecessors, also when they exist but did not pass, is labelled as read out of order, and its packet lists the ones nobody has read. It costs its readers prospective credit for those earlier blocks.

**Run record.** Before a story run begins, the entrypoint records the `sequential_execution` fields required by the [continuation policy](../../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md#5-high-water-mark-and-checkpoint-contract). They are filled in for story work only. `unit_type` is `other`, with "story block" given in words. In a range, the high-water mark and the next operation advance when a block closes. At the end, `evaluation_readiness` is `PENDING_ANALYSIS` while any reconciliation row still has a change to a character product to be decided or applied. It is `ACCEPTED` once none has and the other closeout conditions in the [characters README](../../../characters/README.md) are met. A row decided as `OPEN`, with both accounts recorded, does not keep it pending. No run record exists now.

**Evaluation holds.** While a run is active, the repository holds evaluation of every subject of this game by default. The change that admits a run therefore also considers a scoped `character_evaluation: OPEN` list of people whose evidence the run does not revise, for example `genshin-impact:furina@game`. A person leaves the list when a reconciliation row proposes a change to that evidence.

**Reasoning classes**, under the [reasoning policy](../../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md):

| Work | Class |
|---|---|
| Source inventory, locators, mechanical checks | `BOUNDED_STANDARD`; disputed identity or joins move up |
| Block readings, character screening, ledger transactions | `SUBSTANTIVE_ANALYSIS` |
| Checkpoints, reconciliation, studies, specialists, monographs, models | `DEEP_SYNTHESIS` |
| Changes to this architecture, integrated synthesis | `PREMIUM_QUALITY_FIRST` |

## 10. New releases

A release event is assessed separately for each scope it touches, because one release may matter to one person and not to another. For the impacts `I2` and `I3` ([register, Section 10](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#10-intake-and-change)), the affected claims are retested before their boundary advances. The generic game method's `ANALYSIS_CURRENT` means the pair `story_current` and `character_current`.

## 11. What changes, what freezes, and how this architecture is amended

| Document | Behavior |
|---|---|
| Entrypoint, register, contract tables | Updated in place, with a dated history line |
| Ledger | Rows are added. An earlier row is not rewritten |
| Frozen accounts and expectations | Fixed when the integrator enters them |
| Accepted reading, study, checkpoint | Frozen at acceptance. Corrected by erratum or successor |
| Monograph, model, synthesis | Revised by version. A replaced version names its successor |
| Furina V1 | Follows its own [revision policy](../CURRENT_STATE_AND_CORPUS_MAP.md#revision-policy-for-furina-v1) |

The architecture moves from `INITIAL` to `EVOLVING` after reviewed use in real readings, and to `STABILIZED` or `FROZEN` only at a real milestone. An amendment records the evidence that called for it, its effect on existing rows and files, and the review. The method changes in the same step when the two would otherwise disagree. The first review point is the acceptance of the first block or study.

## 12. Where the sixteen initiation duties are met

| Duty | Home |
|---|---|
| 5.1 Purpose, scope, authority | Section 1; [entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md) |
| 5.2 Source model | Section 2; register Sections 2 to 6; method Section 2 |
| 5.3 Sequential-reading contract | Method Sections 4 to 8, with the synopsis in 8; Section 5 here |
| 5.4 Longitudinal infrastructure | Section 4; ledger |
| 5.5 Character and relationship responsibility | Contract; 5.5.1 in its Section 5 |
| 5.6 Specialist responsibilities | Section 7 |
| 5.7 Evidence routing and locators | Register Section 8 |
| 5.8 Claim revision and supersession | Section 6.2; ledger Sections 4 and 5 |
| 5.9 Time, development, knowledge and continuity | Method Section 6; contract Section 4.5; ledger Section 2 |
| 5.10 Cross-source conflict | Section 2, last paragraph; ledger Section 5 |
| 5.11 Dependency and integration order | Sections 2, 8.2, 8.3 and 9 |
| 5.12 Extension and amendment | Section 11; method Section 13 |
| 5.13 Completion gates | Section 8 |
| 5.14 Reasoning classes | Section 9 |
| 5.15 Mutable state and freezing | Section 11 |
| 5.16 Entrypoint and retrieval | Entrypoint, "Where to start" |

All sixteen apply. The audiovisual side of 5.2 and 5.4 is deferred.

## 13. History

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | First series-level architecture. No series reading, study, model or synthesis exists |
