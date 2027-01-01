---
series: WUWA
artifact_type: synthesis_architecture
scope: LONGITUDINAL_STORY
source_boundary: "Versioned Wuthering Waves releases and source-bounded analytical generations"
generation: V0.2
status: canonical
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA longitudinal story-analysis architecture

## Problem

*Wuthering Waves* is a continuing game. Patch order, fictional chronology, character memory, archive unlock order, retellings, and later revelations can diverge. A single static synthesis will quickly become misleading unless state transitions and claim revisions remain independently retrievable.

## Scope and authority

This architecture says where the results of the project go, what depends on what, and when a stage is complete. It governs the whole Wuthering Waves root at the pinned 3.6.0 boundary and any later boundary added under [Version transition](#version-transition). It depends on the [analytical method](WUWA_ANALYTICAL_METHOD.md). How a story block is read is set by the [narrative protocol](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md); how a character is studied and modelled, by the [reconstruction protocol](WUWA_CHARACTER_RECONSTRUCTION_PROTOCOL.md) and the [folder contract](WUWA_CHARACTER_FOLDER_CONTRACT.md). The [project initiation policy](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md) and the other repository policies apply above all of them. No earlier architecture is superseded.

## Two missions, one evidence base

The project has two missions. They use the same pinned source and the same rules for evidence, but they ask different questions.

| | Story mission | Character mission |
|---|---|---|
| Question | What does this work do and argue, as it unfolds? | Who are these people, how do they judge, act, speak and treat one another, and what bounded expectations follow? |
| Unit | A causal block, read in order | The contexts of one person at one stated horizon. A pair uses one set for each person |
| Stance | Prospective for a packet-only reader; otherwise retrospective, and labelled so | Focused and retrospective, and says so |
| Record | Reading with its attached record, story ledger | Portrait or study, evidence matrix, claim ledger, readable model |
| Products | Reading, checkpoint, chapter synthesis, release story synthesis | Study or portrait, operational model, tests |
| Present state | No block accepted | 18 current packets |

Neither mission waits for the other to cover the whole title. The packets show how far character work can go without a sequential reading. They do not show what the story does in order, and their number is not a measure of story coverage. If the owner has authorized a prospective reading of the same material, a study of it waits until that reading is frozen. Otherwise the study may proceed. It then joins the [withheld list](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#withheld-material-and-exposure), which is what protects a later reader.

## Story questions

The story mission reads the work in order to answer questions about the work. These are questions, not findings. An accepted block says which of them it bears on, and "no new evidence" is a valid answer.

1. *Causality.* What makes each consequential turn happen, and which explanations offered inside the story are later contradicted?
2. *Disclosure.* In what order is the player told things, how does that differ from the order of events, and what does the difference do?
3. *World rules.* What does the world permit, forbid and cost? Which rules are shown, which are asserted by an interested party, and which conflict?
4. *Institutions and power.* Who holds authority, on what claimed basis, with what resources and coercive means, and who disputes it?
5. *Ethics and agency.* Which choices are real, for whom, and who bears the cost?
6. *Form.* How do quests, choices, messages, readables, combat framing, interface and recaps carry meaning? What is lost if the text is read as a script?
7. *Motif and theme.* What recurs, what does each recurrence change, and what resists the pattern?
8. *Peripheral view.* What does the story look like from participants who are unnamed, minor, unplayable or on the losing side?
9. *Rival readings.* What is the strongest account that contradicts ours, and which passage would decide between them?
10. *Release change.* What did a later release add, reframe or contradict, and how did the earlier text read before it?

Version 0.1 of this architecture named recurring dimensions that imply four further questions: how authority is divided or disputed between Sentinels and human institutions; how the text presents Resonators as persons, as holders of a role or as means to an end; how memory, record and reenactment affect what counts as an event; and how the economy and public order of each region are organized and what they rest on. They are open, and packet conclusions do not answer them in advance. Because they hint at what the story contains, a launch packet carries only questions 1 to 10.

## Analytical layers

### Sequential readings

Bounded readings preserve local sequence, scene context, branch structure, and contemporaneous interpretation. Their unit, acceptance test and structure are in the [narrative protocol](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md). A reading contributes an argument about the block and rows for the story ledger. Its attached record holds forecasts, the transaction record and evidence routed to the character mission.

### Longitudinal ledgers

Ledgers accumulate cross-reading state without replacing the readings:

- character-state crosswalk;
- relationship network;
- world/faction state;
- chronology;
- open questions;
- [story ledger](../03%20Longitudinal%20Ledgers/WUWA_STORY_LEDGER.md).

The first five are the title ledgers. They describe the latest known state, partly from character packets and the Chapter II audiovisual reconciliation. The story ledger holds only rows from accepted story blocks, each marked with the point at which a player can first know it. Keeping them apart gives a later reader a clean entering state and keeps the title ledgers stable for the records elsewhere in the repository that cite them. What was asked of the source, and who accepted it, stands in the [story block register](../01%20Source%20Lock%20and%20Inventory/WUWA_STORY_BLOCK_REGISTER.md).

### Character analysis

Character monographs synthesize state-bounded evidence and may be revised as later releases add material. Earlier source-bounded generations remain recoverable through Git history and explicit revision ledgers. Whether a person needs a portrait is decided in the [qualification section of the character index](../07%20Evidence%20and%20Indexes/WUWA_CHARACTER_INDEX.md#qualification-and-currentness). A narrower question about one person, or about how two people treat each other, is a bounded study under the [folder contract](WUWA_CHARACTER_FOLDER_CONTRACT.md#bounded-character-and-relationship-studies).

### Specialist synthesis

Create only after a recurring analytical dimension spans multiple readings or characters—for example Sentinel-human relations, institutional legitimacy, Resonator identity, memory/personhood, regional political economy, or music/performance systems.

A study of a story question may be proposed when the question appears in at least three accepted blocks from at least two quest chains, has evidence that is not simply one character's arc, and cannot be settled inside a reading. The numbers are a starting value, set so that one arc does not become a "theme"; the owner may change them. The proposal names the question, the accepted inputs, the owner and the strongest expected objection. Until then the argument lives in checkpoints, marked provisional.

Anticipated, not mandatory: authority and legitimacy; world rules; personhood, memory and record; retelling and disclosure; regional political economy. A study of music, staging or performance also needs directly inspected audiovisual evidence.

### Full-series/release synthesis

For a live-service work, "full-series" means a declared release boundary, not completion of the franchise. Use versioned scope such as `THROUGH_3_6_0` and never silently roll later material backward.

There are three levels. A **chapter story synthesis** may follow an accepted chapter checkpoint. A **release story synthesis**, for example `WUWA_STORY_SYNTHESIS_THROUGH_3_6_0`, meets the [entry conditions](#entry-conditions-for-a-release-story-synthesis) below. Neither requires complete character coverage, and each says what it does not cover. An **integrated title synthesis** is a separate later work that draws on both missions.

## Chronology dimensions

The chronology ledger should distinguish:

- `release_order`;
- `diegetic_order`;
- `player_epistemic_order`;
- `character_epistemic_state`;
- `retrospective_or_reenacted`;
- `uncertain_or_conflicting`.

The story ledger applies the same distinctions to single rows: `disclosed_at` and the block's `Position` give the player's order, the event ID gives the place in the block, `Told as` gives the place in story time and the manner of telling, and a knowledge row gives what a character knows and how. A retelling is evidence about the teller as well as about the event.

## Standing team for a narrative unit

For a newly authorized quest, event or substantive reread, the principal reads the entire admitted flow and owns the interpretation, [reading closeout](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#closeout) and the content of the block's rows in the [story ledger](../03%20Longitudinal%20Ledgers/WUWA_STORY_LEDGER.md), which are posted in the commit that accepts the reading. The five title ledgers are updated at a [checkpoint](#story-checkpoints). Establish the game version, quest and TalkSequence IDs, option conditions and entering player and character knowledge before distributing evidence. Freeze prospective judgments before opening later states. When the block is to count as prospective, a further participant reads from the [launch packet](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#launch-packet) alone; the [roles and freezes](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#roles-stopping-points-and-freezes) are set in the narrative protocol.

A source-aware specialist independently follows an occurrence through its branch conditions, speaker crosswalk and official text witnesses. Test which choices change an outcome, what a particular interlocutor could know, and whether an apparent trait survives a different relationship or low-stakes exchange. Use the pinned flowState when the selected-quest projection omits the path. Separate ambiguous identity or runtime dispatch from an observed delivery. Where a conclusion depends on tone or staging, assign a listener or viewer with direct access to the matched language render or bounded scene. The zh-Hans text anchor, each dubbed performance, acoustic measurements and selected stills each carry their own evidentiary limits.

A separate critical reviewer directly checks the decisive option, utterance or scene and a material counterexample. Working from the admitted evidence before the principal’s interpretation where practicable, challenge branch conflation, retrospective knowledge, localization overrides and details lost between the source and cumulative account. The principal reconciles both accounts with locators and reasons in the unit closeout. An unresolved path or conflicting account stays open in the existing claim and open-question routes.

Apply [topology §4.1](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading) in independent, frontier-limited contexts. Each reading role starts at `SUBSTANTIVE_ANALYSIS`; escalate a disputed flow, identity or consequential revision in the affected role. For an unusually bounded unit the principal may use one independent contributor/reviewer with a recorded reason and adequate direct inspection. Missing independent access holds acceptance and high-water advance. Retrospective character reconstruction and scene/voice completion follow their specialized protocols and existing authority routes.

## What each mission may say

- A story reading may state what a person does, says, knows and causes in the block, and may offer a local motive with a rival. It does not state a trait, a type or an expectation outside the block.
- A story claim that rests on a person's motive or settled disposition is marked in the field `depends_on_character`. If the character finding changes, the claim is tested again.
- Each reading returns a short handoff to the character mission: evidence found, occasions on which a trait could have shown and did not, participants not yet assessed, or `NO_DIAGNOSTIC_OPPORTUNITY`. This routes evidence; it is not a finding.
- A character study may state what a person does across its horizon. The [folder contract](WUWA_CHARACTER_FOLDER_CONTRACT.md#bounded-character-and-relationship-studies) lists what it may not claim and when it may say that someone changed. It never alters the record of what a player knew at a given point.
- Model output, simulated dialogue and expectations drawn from a character model never enter a story reading or a launch packet.

The [completion gates](#completion-gates) list what each product needs. Two products need the other mission. A study centred on a relationship or on one person's change needs character findings for both parties at the same horizon. A story claim about a stable motive or disposition needs a character finding, or stays limited to conduct in the block.

"Story complete" and "character complete" are separate statements. Neither follows from the other.

## Operating both missions

The entrypoint keeps one admission queue for both missions. Each entry names the scope, the mission that asked for it and what each mission will take from it; the owner sets the order. One block or one authorized range is active at a time. A character study of material that is already accepted and admitted may run beside it and takes no place in the queue. It needs its own authorization, but the `sequential_execution` fields are for a story block only and are not filled in for a study.

An open sequential lock and an accepted source do not authorize a run. Only the owner does. The change that records the authorization is published as a draft PR, names one operation, links the acceptance record in the block register and gives the owner's instruction in the owner's own words. A merge by itself is not that instruction, because the CI agent merges ordinary series PRs. The same holds for reopening the lock if it is ever closed. The change:

- replaces any earlier `sequential_execution` block, since the entrypoint holds only one. The block states `mode` (`single_operation` for one block, `continuous_sequential` for a range), `unit_type: other` (a story block), `authorized_start`, `terminal_boundary`, `committed_high_water_mark`, `next_candidate_operation`, `confirmation_between_units` and `run_state: active`, as the [continuation policy](../../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md) defines them;
- gives `next_permitted_operation` the same value as `next_candidate_operation`;
- reaches `main` before the first reading is published;
- names the participants by role, including the prospective reader if there is one; and
- considers a scoped [`character_evaluation: OPEN` declaration](../../../characters/README.md#evaluation-holds) for subjects whose evidence is settled, because an active run otherwise holds every character assessment for this title. A subject is removed from that list when a reconciliation row proposes a change to its evidence. If the last name leaves the list, remove the whole declaration: an empty list is malformed and holds everyone.

When the last authorized block closes, `run_state` becomes `completed` and both next-operation fields take a `NONE` value. `evaluation_readiness` is `PENDING_ANALYSIS` while any reconciliation row, from this run or an earlier one, still has a change to a character product to be decided or applied. It is `ACCEPTED` once none has and the other closeout conditions in the [evaluation-hold rules](../../../characters/README.md#evaluation-holds) are met. A row whose outcome is `OPEN`, with both accounts recorded, does not keep it pending. While it is pending, every character assessment for this title waits except for people named in the scoped `OPEN` list.

In a range, the high-water mark and both next-operation fields advance when a block closes, not when its reading is accepted.

## Story checkpoints

A story checkpoint (`artifact_type: story_checkpoint`, in `02 Sequential Readings/`) is written at the end of a chapter or region, before a change of source version, when one reading team hands over to another, and before any synthesis. It is not written after every block. It records:

- blocks accepted and blocks missing, and the state at the boundary;
- the causal argument so far, in prose;
- which story questions have gained evidence, and which competing explanations are still alive;
- provisional arguments that may become specialist studies;
- the forecast record, failures included; and
- optional surfaces read, deferred or unplaced.

The principal writes the checkpoint. In the same change the integrator does the work on files that are closed to the reading team: it carries story-ledger rows into the five title ledgers if they change a standing entry or a synthesis will cite them, lists those rows in the [claim-evidence index](../07%20Evidence%20and%20Indexes/WUWA_CLAIM_EVIDENCE_INDEX.md#rows-carried-into-the-title-ledgers), updates the packets and resolves the reconciliation rows. The checkpoint mentions none of this, because later readers may receive it. A checkpoint is frozen on acceptance. Batching has a practical reason: several packet files and two title ledgers are cited by exact bytes in assessments elsewhere in the repository, so a small edit at every block would make those assessments stale again and again.

## Completion gates

| Gate | Requires | Does not require |
|---|---|---|
| Story block accepted | An accepted source scope, an owner authorization, a complete reading, independent specialist and critical review or the recorded exception for an unusually bounded unit, a separate integrator, a complete transaction record, and rows posted in the accepting commit | A packet-only reader, unless the block is labelled prospective |
| Chapter checkpoint and chapter story synthesis | Accepted blocks for the declared chapter, dispositions for its optional surfaces, posted rows, reported forecasts, an independent review | Character monographs, models or character coverage |
| Specialist study | The trigger above | Complete story coverage |
| Release story synthesis | The twelve entry conditions below | Complete character coverage |
| Character study or portrait | The verified sequences its claims cover, coverage of the optional material about that person, a transaction record, and the reviews in the reconstruction protocol | The rest of the main story, unless it gives an account of development across the horizon |
| Operational model | Accepted analysis for its scope | An integrated monograph |
| Integrated title synthesis | Both missions within the declared scope, a review of missing roles, and an audit | Every character of the game |
| Release or freeze | The audit for that product | Any other product |

## Entry conditions for a release story synthesis

Character coverage may be incomplete. These conditions may not.

| # | Condition | Evidence |
|---|---|---|
| 1 | The boundary is an exact lock with a complete list of main-story members | Source boundary; block register |
| 2 | Every main-story block is accepted. A block the source cannot supply may be a named gap only if the reviewer finds it peripheral. A block that is available but unread is not a gap | Story ledger, coverage |
| 3 | No gap is load-bearing. If one is, the product is a chapter or arc synthesis up to the gap | Block register |
| 4 | Every optional surface has a disposition, and those marked `DEFERRED` are listed with the claims they could change | Story ledger, surfaces |
| 5 | Story rows are reconciled to the boundary, and no accepted block has pending rows | Claim-evidence index |
| 6 | Forecasts are adjudicated and reported, failures included | Attached records |
| 7 | Every story question has an answer, a dispute or a statement that the evidence is insufficient | Checkpoints |
| 8 | A review of missing roles covers world, institutions, form and peripheral participants as well as leads | Audit |
| 9 | Claims that depend on a character are listed as supported at this horizon, provisional or unsupported | `depends_on_character` |
| 10 | Proposed packet revisions are resolved, or listed as open with both accounts | Reconciliation rows |
| 11 | Audiovisual questions are answered, or the claim is limited to text | Audiovisual questions in the block register |
| 12 | An independent reader has written the strongest contrary account from the source | Counter-reading |

The synthesis opens with a scope statement: the boundary, the number of accepted blocks, the characters who lack an accepted study at that boundary, and the claims that depend on them. It is not called a full-series, integrated or character-complete synthesis. Profiles, archives and character studies cannot bridge a gap in the main story.

## Update transactions

Three kinds of update replace the single all-at-once rule of version 0.1.

| Transaction | Updates together | Leaves for later |
|---|---|---|
| **Block** | The reading and its attached record; story ledger rows; `story_current` and the block count in the entrypoint; the block register; the manifest or an audit record where the set of artifacts changed. Then, from the integrator: reconciliation rows, and for a `REVISE`, `DOWNGRADE` or `REJECT` outcome a row in the revision queue and `STALE_PENDING_REVIEW` in the dependent fields of the person's row in the character index | Title ledgers and all packet files |
| **Checkpoint** | The checkpoint; the five title ledgers and the list of rows carried into them; resolved reconciliation rows with the affected packets' own claim-revision ledgers and models; character and claim indexes; entrypoint; manifest or audit record where the corpus changed | Nothing |
| **Character** | The packet or study; its claim-revision ledger; the character and claim indexes; title ledgers where a stated relation or state changes; entrypoint where status changes; manifest or audit record where the set of artifacts changed | Story ledger, unless a story claim is affected, in which case a reconciliation row is opened |

The queue row names the claim ID and the reconciliation row, not the story outcome. It is how a user of a packet learns before the checkpoint that a claim is no longer safe. Any other error that would mislead a reader is corrected at once, subject to the [editing cost](WUWA_CHARACTER_FOLDER_CONTRACT.md#editing-cost).

## Reconciliation between the missions

A reconciliation compares a story finding with a character finding when they touch the same evidence. It is needed when an accepted block contains a flow row, text key, event or state that a packet claim cites, or when a character study shows that a reading misread a motive, speaker or relationship. The rows (`WUWA-X-<nnn>`) are kept in the [claim-evidence index](../07%20Evidence%20and%20Indexes/WUWA_CLAIM_EVIDENCE_INDEX.md#reconciliation-between-story-and-character-findings), not in the story ledger, because a row quotes knowledge that a story reader must not see.

| Step | What happens |
|---|---|
| 1 Find | Search the packets for the block's flow rows and text keys. A packet that cites text keys only needs a join from key to flow row first |
| 2 Record | In one line per packet, the claim IDs that the block leaves unchanged, with the passages and the reviewer. A full row only where the accounts differ, the horizon matters, the claim's support changes or a story claim has `depends_on_character: YES` |
| 3 Decide who | An integrator who may see both sides. Never anyone who still has a block to read inside the same boundary |
| 4 Return to source | Read the decisive passage and the adverse case again, then compare the wording of the two accounts. Two documents agreeing is not evidence |
| 5 Name the cause | Source revision, identity or join error, chronology, branch or unlock condition, perspective, localization, or a real disagreement |
| 6 Decide | `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN`. `OPEN` keeps both accounts, each with the observation that would decide between them |
| 7 Apply | In a packet: its claim-revision ledger, then portrait, readable model and JSON package, in the checkpoint batch. In the story mission: a new story-ledger row, but only if passages in accepted blocks support it by themselves; otherwise the difference stays in the reconciliation row. A frozen reading is never edited |
| 8 Mark stale | Tests of any changed rule, the fields below, later readings that used the claim, and assessments that cite a changed file |
| 9 Protect | Keep the outcome from the reading team and out of every file it may open |
| 10 Close | A reviewer who did not make the decision, and who also meets the condition of step 3, checks the source and the list of affected files |

A packet is not wrong because it knew later events; test it at its own horizon. A reading does not overrule a packet by being newer, and a packet does not overrule a reading by being `canonical`. The passage decides. If it does not, both accounts stay. A reading that confirms a packet claim from a scene the packet already cites is confirmation of an interpretation, not new evidence.

Material from a later release is always labelled with its horizon. It may change the current interpretation of an earlier event. It never changes the record of what was known when the block was read.

## Currentness by scope

Record these fields separately, each for a named scope: a person, a pair, a chapter or an arc. The entrypoint holds the title-level values and the [character index](../07%20Evidence%20and%20Indexes/WUWA_CHARACTER_INDEX.md#qualification-and-currentness) holds those for people.

| Field | Records | Moves only when |
|---|---|---|
| `source_current` | Build and lock in force for the scope | A named reviewer accepts that source scope |
| `story_current` | Last accepted reading or checkpoint that covers the scope | A reading or checkpoint is accepted |
| `character_current` | Accepted study or portrait, and its horizon | A study or portrait is accepted |
| `reconstruction_current` | Model version, and the analysis it derives from | A model is accepted |
| `validation` | Class of test, exposure and model version tested, or `NONE` | A test of that version is judged |
| `modality` | Per channel: text, still image, machine audio, listening, runtime | That channel is inspected |

No field advances another. When an upstream field changes, the fields below it are marked `STALE_PENDING_REVIEW` until they are checked; they are not erased. `ANALYSIS_CURRENT` in older or shared text means the pair `story_current` and `character_current`. The capability evaluator's `effective_state` is read from its own tool and is never copied into these fields.

## Claim persistence

Later evidence may preserve, strengthen, revise, downgrade, reject, or reopen a claim. Do not rewrite the historical analytical situation as though the later revelation was always available to the player or character.

An apparent contradiction is typed before it is resolved: later textual revision, a character's deception or ignorance, public account or propaganda, retelling, localization, branch or unlock condition, performance against text, a join or identity error, or a genuine inconsistency. An unexplained contradiction stays `OPEN` with both passages. Predecessor claims stay discoverable by ID in the claim-revision ledgers and in the story ledger.

## Version transition

When a new game/source release becomes analytically active:

1. freeze or identify the prior evidence generation;
2. create a source/release delta and update source boundary;
3. identify affected story units and characters;
4. test earlier claims rather than assuming continuity;
5. record claim transitions;
6. update current authority pointers;
7. preserve the earlier source-bounded analytical state.

A later release may add to a finished chapter. Its story additions become new blocks or dated addenda; earlier readings keep the horizon at which they were made. Material that is present in a client but not shown to be released is not read.

## Evidence routes, reasoning classes and frozen records

Exact locators live in the readings, evidence matrices and claim ledgers. Quotations and translation notes stay with the claim they support. Screenshots, audio and recordings stay outside Git, and their identities are recorded in the audiovisual crosswalks and voice ledgers. The [evidence-routing document](WUWA_EVIDENCE_ROUTING_AND_AUTHORITY.md) and the [Drive/Git crosswalk](../07%20Evidence%20and%20Indexes/WUWA_DRIVE_GIT_CROSSWALK.md) give the retrieval path.

| Work | Reasoning class |
|---|---|
| Manifest checks, launch-packet preparation and check, ledger posting | `BOUNDED_STANDARD` |
| Story reading in every reading role, character study, reconciliation | `SUBSTANTIVE_ANALYSIS` |
| Checkpoint, specialist study, chapter, release and integrated synthesis | `DEEP_SYNTHESIS` |

The [reasoning policy](../../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md) defines the classes and when to escalate.

| Kept mutable | Frozen on acceptance |
|---|---|
| Entrypoint, methods and protocols, all ledgers, indexes, packet routers, the block register, the source-coverage audit, the evidence pointer | The source lock; attached records; the text of a reading; checkpoints; release syntheses; completed reconciliation audits; import and adoption records. Notes about the lock may be appended to the source boundary without changing it |

A frozen item is corrected by an erratum or a successor, never by a silent edit.

## Responsibility matrix

| Dimension | Captured in a reading | Cumulative home | Final destination | State |
|---|---|---|---|---|
| Event, state and knowledge change | Yes | Story ledger; chronology and state crosswalk at checkpoints | Chapter and release story synthesis | Initialized, no rows |
| Directed relationships | Yes | Story ledger; relationship ledger at checkpoints; packet profiles | Portraits; relationship studies | Story ledger empty; packets current |
| Institutions and world rules | Yes | Story ledger; world and faction ledger at checkpoints | Specialist studies; story synthesis | Story ledger empty; bounded entries in the title ledger |
| Themes, motifs and form | Yes | Story ledger | Specialist studies; story synthesis | Initialized, no rows |
| Story claims, questions and forecasts | Yes | Story ledger; attached records | Checkpoints; story synthesis | Initialized, no rows |
| Character claims and rules | Evidence only | Packet claim ledgers, portraits and models | Portraits and models | 18 packets current |
| Differences between the missions | Never in the reading; reconciliation rows, written by the integrator | Claim-evidence index | Checkpoint batch | Contract defined, no rows |
| Optional surfaces | Disposition | Story ledger | Coverage statement of each synthesis | Not measured |
| Voice, music, staging and image | Questions only, unless inspected | Block register for questions; voice ledgers, visual profiles, audiovisual crosswalks for findings | Specialist study with inspected evidence | Partial, recorded by packet |
| Local texture without wider consequence | Yes | None; stays in the reading | None | Intended |

## Where each initiation duty is met

The initiation policy names sixteen responsibilities. Each has a home here.

| Duty | Home |
|---|---|
| 5.1 Purpose, scope, authority | [Scope and authority](#scope-and-authority); front matter |
| 5.2 Source model | [Source boundary](../01%20Source%20Lock%20and%20Inventory/WUWA_SOURCE_BOUNDARY.md); block register; evidence-routing document |
| 5.3 Sequential-reading contract | [Narrative protocol](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md); [Story questions](#story-questions) |
| 5.4 Longitudinal infrastructure | [Longitudinal ledgers](#longitudinal-ledgers); responsibility matrix; story ledger |
| 5.5 Character and relationship synthesis | Reconstruction protocol; folder contract; qualification section of the character index |
| 5.6 Specialist synthesis | [Specialist synthesis](#specialist-synthesis) |
| 5.7 Evidence routing and locators | Evidence-routing document; [Evidence routes](#evidence-routes-reasoning-classes-and-frozen-records) |
| 5.8 Claim revision and supersession | Method, revision vocabulary; [Claim persistence](#claim-persistence); packet claim-revision ledgers; story ledger |
| 5.9 Time, development, knowledge, continuity | [Chronology dimensions](#chronology-dimensions); story ledger rows; method, commitments 3 and 9 |
| 5.10 Contradiction | [Claim persistence](#claim-persistence); [Reconciliation](#reconciliation-between-the-missions) |
| 5.11 Dependencies and order | [What each mission may say](#what-each-mission-may-say); [Completion gates](#completion-gates) |
| 5.12 Amendment | [Amendment and revision history](#amendment-and-revision-history); method, proportionality rule |
| 5.13 Completion gates | [Completion gates](#completion-gates); [entry conditions](#entry-conditions-for-a-release-story-synthesis) |
| 5.14 Reasoning classes | [Evidence routes, reasoning classes and frozen records](#evidence-routes-reasoning-classes-and-frozen-records) |
| 5.15 Mutable and frozen records | The same section; source boundary for the lock |
| 5.16 Entrypoint and retrieval | [Current state and corpus map](../CURRENT_STATE_AND_CORPUS_MAP.md) |

No duty is marked as not applicable.

## Amendment and revision history

A new ledger, specialist responsibility or layer is added when a dimension recurs across blocks, gathers its own evidence, affects later synthesis and has no adequate home. Record the change here and in the entrypoint. A new dimension does not by itself require earlier blocks to be read again.

- 2026-12-31: V0.2. Stated the two missions and the story questions. Added the story ledger, the block register, checkpoints, completion gates, entry conditions for a release story synthesis, reconciliation, currentness fields, responsibility matrix and duty crosswalk. Divided the single update transaction into block, checkpoint and character transactions. The standing team is unchanged except that block results go to the story ledger first and a packet-only reader may take part.
