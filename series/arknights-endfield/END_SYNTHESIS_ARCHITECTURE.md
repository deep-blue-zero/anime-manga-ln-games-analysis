---
title: "Arknights: Endfield, synthesis architecture"
artifact_id: END_SYNTHESIS_ARCHITECTURE
artifact_type: project_synthesis_architecture
series: arknights-endfield
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Governing synthesis architecture"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/arknights-endfield/END_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Arknights: Endfield, synthesis architecture

## 1. Purpose, scope and authority

This is the first (`INITIAL`) architecture for the project. It governs one game, by exact release, and no other Arknights work. It pairs with the [analytical method](END_ANALYTICAL_METHOD.md) and stands under the [initiation policy](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) and the archive, topology and reasoning policies. It replaces no earlier design, states no finding, admits no source and authorizes no run. The [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md) describes the two missions; the [character contract](END_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md) governs the second.

<a id="story-questions"></a>

## 2. What the story mission must be able to answer

None of these questions has been examined. An accepted block says which of them it bears on, and "no new evidence" is a valid answer.

1. *Cause.* What makes each consequential turn happen, and which explanations are later contradicted?
2. *Disclosure.* In what order do missions, messages and readable texts tell the player things, and to what effect?
3. *World rules.* What does the world permit, forbid and cost, and who says so?
4. *Institutions.* Who holds authority, on what basis, whose work sustains it, and who disputes it?
5. *Ethics.* Which choices are real, for whom, and who bears the cost?
6. *Form.* What can a message exchange do that a mission scene cannot, and what do play and interface carry?
7. *Motif and theme.* What recurs, what changes each time, and what resists the pattern?
8. *Peripheral view.* What does the story look like to the unnamed, the unplayable and the losing side?
9. *Rival readings.* What is the strongest contrary account, and which passage would decide?

Three to five questions about this story's own content are added when the first run is proposed, from accepted structure.

## 3. Homes

| Home | Responsibility | Begins with |
|---|---|---|
| The five supporting files | As listed in the [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md#files) | Initialized, no rows |
| `readings/END_<block>_DEEP_READING.md` | One mission or thread block, or a portfolio of short threads. Type `story_block_deep_reading` | First admitted block |
| `readings/END_<block>_PROSPECTIVE_RECORD.md` | Packet contents, exposure, frozen forecasts and their results. Type `story_block_prospective_record` | Only with a prospective reader |
| `checkpoints/END_<boundary>_CHECKPOINT.md` | The story at a chapter, region or release boundary. Type `story_checkpoint` | A real boundary |
| `studies/END_<subject>_<horizon>_CHARACTER_STUDY.md` | One person at one horizon. Type `bounded_character_study` | First admitted context set |
| `studies/END_<A>_AND_<B>_<horizon>_RELATIONSHIP_STUDY.md` | One pair, each direction apart. Type `bounded_relationship_study` | Admitted context sets, by the [rule for pairs](END_SOURCE_AND_INTAKE.md#tests) |
| `studies/END_<subject>_<boundary>_MONOGRAPH.md` | One person's self-contained portrait. Type `character_monograph` | The person qualifies |
| `studies/END_<subject>_<state>_OPERATIONAL_MODEL.md` | Conditional rules from accepted analysis. Type `character_reconstruction_model` | A use needs it |
| `studies/END_<subject>_<state>_VALIDATION.md` | One tested model version | First test |
| `studies/END_<question>_STUDY.md` | One specialist question | The trigger in section 8 |
| `synthesis/END_STORY_SYNTHESIS_THROUGH_<release>.md` | The story to an exact release boundary | Section 9 |
| `synthesis/END_INTEGRATED_SYNTHESIS_THROUGH_<release>.md` | Story and people together | Both missions ready within the scope |
| `audits/END_<boundary>_AUDIT.md` | Coverage, role gaps, fidelity and release decisions | Actual milestones |

No other type may end in `_deep_reading`, because the validator treats that ending as a sequential source reading. No empty folder or placeholder is created. No separate group or voice synthesis is planned: groups are treated in relationship or specialist studies, and speech in each portrait.

## 4. Responsibility matrix

| Dimension | Captured | Accumulates in | Destination |
|---|---|---|---|
| Cause, disclosure, the separate orders | Every block | State, coverage | Checkpoint, story synthesis |
| Institutions, work, world rules | When shown or asserted | State | Checkpoint; specialist study if earned |
| Theme, contradiction, forecast | A proposition with instances or a test | Claims | Story synthesis, with rivals |
| Message form, choice, wording, localization | Every thread; elsewhere where a claim depends on it | Claims and Form | The document that makes the claim; specialist study if earned |
| Conduct and ordinary life | The act, its occasion, a rival explanation | State; coverage record of each study | Study, then a monograph for every qualified person |
| Directed relationships and knowledge | Each direction apart; knowledge with its route | State | Relationship study or monograph; story synthesis where cause depends on them |
| Speaker and account identity | Every uncertain attribution | Identity | Resolved, or carried as a limit |
| Branch and unlock | Every option and condition | Coverage, State | Branch-scoped statements everywhere |
| Sound, image, performance | Only what was inspected | Form; channel queue | A finding in that channel, or a stated limit |
| Release change | Each intake | Source register; retests in Claims | Versioned revision |
| Detail without later consequence | In its reading | Marked `LOCAL_ONLY` | None |

## 5. Order of work

The story lane runs from an admitted block to an accepted reading, a checkpoint, a chapter or specialist study and a release-bounded synthesis. The character lane runs from an admitted context set to a study, a monograph when the person qualifies, a model and an independent test.

**Which block first.** The earliest main-story block that passes its tests is offered. A later one needs the owner's explicit choice. It lists the earlier blocks it presupposes, is labelled as read out of order, and costs its readers prospective credit for those earlier blocks. A thread bridged to a mission is read after the state that unlocks it. A thread with no known trigger is read by a separate crew, or by the same crew after its last mission block inside that boundary. It is read on its own and reported as undated.

**Between the missions.** If the owner has authorized a prospective reading of the same material, a character study of it waits until that reading is frozen. Otherwise the study may proceed, and it joins the withheld list, which protects a later reader. A study of material already accepted and admitted may run beside a story run. It takes no place in the queue and needs its own authorization. The queue of proposed story blocks is ordered by the owner, with one block or authorized range active at a time.

| Result | One mission alone? | Condition |
|---|---|---|
| Reading, bridge, checkpoint, story synthesis | Yes, story | Propositions that depend on a person are marked |
| Study, monograph or model at a stated horizon | Yes, character | Its context set is accepted and admitted |
| Story claim about someone's settled motive or disposition | No | An accepted character finding, or the claim stays with conduct in the block |
| Claim that a person changed | No | The rule on change in [contract section 3](END_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md#change) |
| Relationship as a cause of events | No | Both directions, at the same horizon |
| Integrated synthesis | No | Both missions ready within its scope |

Neither lane fills missing coverage in the other.

<a id="reading-roles"></a>

## 6. Who reads, reviews and records

This is the standing configuration required by [topology section 4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading).

| Role | Sees | Does |
|---|---|---|
| Integrator | Everything. A separate person for the whole block | Builds the packet, releases the reading copy, posts rows, checks that every finding has a decision, writes reconciliation |
| Prospective reader (optional) | The packet, then the block in stages | Freezes forecasts and an account. Posts nothing |
| Principal | The complete block and the entering state | Writes the reading |
| Independent specialist | The complete original block, before any draft | For a mission: branches, cause, institutions and world rules. For a thread: who can answer whom, on which option, under which unlock, and whether the sender is identified |
| Critical reviewer | Diagnostic source first, passages nobody cited among it; then the draft | Challenges attribution, order, the strongest inference and any bridge the argument uses. Repeats the weighing of gaps against the finished argument |

**The whole reading team works from packets.** Prospective reader, principal, specialist and critical reviewer are detached participants under [Agent Routing section 6](../../governance/AGENT_ROUTING.md#6-mandatory-first-read-order). They open no repository content beyond their packet and return their text. The integrator is the principal in the sense of that rule, reads the repository in full and commits their text. Each packet holds what the table gives that role, selected by the rules for the launch packet. The packets of the principal, specialist and reviewer also hold the manifest, with stored links, conditions, speaker status and provenance. Topology section 4.1 normally makes the principal the integrator. Here they are separate, because the integrator must see withheld material.

**Freezes.** The integrator enters every freeze. Nobody on the team opens the attached record before their own findings are frozen. The source reviewer, or someone else outside the team, checks each packet before it is released.

**Decisions.** The principal of the reading decides on each finding from the block alone. The integrator may return a decision only on grounds found inside the block.

Without a prospective reader a block can still be read and accepted, and it is labelled retrospective. If independent contexts are not available, the reading is not accepted and the blocker is recorded in the entrypoint.

**Withheld material.** Later blocks, unbridged threads, character studies and their rows, and the reviewer's notes stay closed to the prospective reader, principal, specialist and critical reviewer for as long as that person still has a block to read inside the same boundary. Freezing one block does not open them. The packet of anyone who drafts or reviews carries the ledgers' field lists and [handoff contract section 15](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Nobody on the team opens the ledger files for them, because later rows stand in the same files. A copied row leaves out any field that shows a later change.

**Launch packet.** It is built by selecting rows, never by handing over a ledger. It holds the block ID, languages, gaps, stopping points at stored boundaries, the method, the accepted readings of blocks that stand earlier in the story (in a long run, their synopses and exiting states with the last checkpoint), and story, theme and claim rows whose `disclosed_at` is a block the reader has finished. Rows from a character study and rows whose `disclosed_at` is `UNKNOWN` or `UNPLACED` are left out. Rows from an optional thread enter only if this block names that thread as a prerequisite. The manifest's position field, not the block number, decides what counts as earlier. The text is the reading copy, released one file at a time. A packet never contains a route to the whole source, and it states an unlock condition without the outcome behind it.

**Forecasts, and the reader's account of the last file,** are frozen before the next file is released. A forecast gives a reason, confidence, what would contradict it and where it should be decided. Outcomes are `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED` or `UNRESOLVED` ([generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md), section 14), and contradicted ones stay in the record.

**Exposure** uses the classes of [section 10.3 of the character pass protocol](../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#103-exposure). The prospective reader is `HELD_OUT`, because the source reviewer and the integrator have seen the text; "prospective" names the stance. A model's own memory of this game, or of other Arknights works, is `CANNOT_BE_EXCLUDED` by default.

**Reduced configuration.** One independent context may combine specialist and reviewer for a portfolio of threads in which no choice changes anything outside its thread, if all of them can be read whole in one session. The list is fixed beforehand and the reason recorded. No other unit is eligible.

<a id="transaction-record"></a>

**Transaction record.** Each reading and each study ends with an appendix naming every participant's assignment, the source inspected, exposure, material findings with locators, and the decision on each finding: adopted, qualified, rejected or left open. Exposure is given as a class and a boundary, never as a description of what was seen. Without the record the work is not accepted.

**Order of acceptance.** The reviewer tests the draft and its locators, and the principal answers. Forecasts are adjudicated and rows drafted. One commit accepts the reading and posts its rows. The integrator then writes reconciliation rows.

## 7. What each mission may say, and how a finding travels

A story reading records what a person does, says, knows and causes, with the occasion, and leaves the general trait to the character mission. It may offer a local motive with a rival. It passes on the evidence found, the occasions on which a trait could have shown and did not, and the participants not yet assessed, or records `NO_DIAGNOSTIC_OPPORTUNITY`.

A character study may state dispositions within its horizon. It may not report story coverage or supply a missing event. Model output and simulated dialogue never enter a reading, a packet or a ledger as evidence.

### Reconciliation

A reconciliation opens when an accepted result in one mission narrows, contradicts or adds to a result in the other. Agreement about a scene both already cite is not new support.

1. The integrator records an `END-Xnnn` row in [Claims and Form](END_CLAIMS_AND_FORM.md#reconciliation-rows), never in the reading, because later readers open that file.
2. The decisive passage and the strongest contrary passage are read again. Two documents agreeing is not evidence.
3. The cause is classified by the kinds of conflict listed there.
4. The outcome is `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN`. `OPEN` keeps both accounts, each with the evidence that would decide it. Neither the newer nor the higher-ranked document wins for that reason.
5. The change is applied to the claim, study, portrait or model concerned. Affected tests and currentness fields become `STALE_PENDING_REVIEW`. A frozen reading is not edited. An error that the block itself shows gets a dated erratum beside the reading at once. Only an erratum that rests on later material waits, in the reconciliation row, until no reader can be harmed by it.
6. Someone who did not make the decision checks the source and the affected files, then closes the row.

## 8. Checkpoints and specialist studies

A **checkpoint** is written at the end of a chapter or region, before a change of source version, at a handover between crews and before any synthesis. In prose it gives the causal argument so far, blocks accepted and missing, open questions and rivals, the forecast record, and provisional specialist arguments.

A **specialist study** may be proposed when its question appears in at least three accepted blocks from at least two separate mission chains or unconnected threads, has evidence beyond one person's arc, and cannot be settled inside a reading. Three is a starting value, and the owner may change it. Anticipated, and required of nobody: institutions and the work that sustains them; world rules; message form and choice.

## 9. Gates

No gate implies the next.

| Gate | Accepted when |
|---|---|
| Design | Method, architecture and the five supporting files exist and agree; the lock is closed |
| Source scope | A named scope of a named release is `ACCEPTED`, with its open gaps listed |
| Admission | The scope is accepted, the lock is OPEN, and the owner's instruction names that scope, the participants and the stopping boundary |
| Block | All members and offered branches read; independent contribution and review; transaction record complete; ledgers updated; gaps still peripheral to the finished argument |
| Bridge | Its evidence type is recorded, and a reviewer has checked both locators |
| State reconciled | Identity, state, claims and coverage agree at the boundary; no accepted block has pending rows |
| Specialist readiness | Section 8 is met; institutions, world, form, message-only and peripheral participants have been considered. Qualification decisions for people are due at the same time; an open one is listed and does not hold back a study that does not rest on that person |
| Release story synthesis | The conditions below |
| Character results | The acceptance rules in the contract, at the stated horizon |
| Integrated synthesis | Both missions ready within the scope; every outstanding monograph listed |
| Validation | Independent return to decisive passages; challenge from the strongest rival; retrieval check from claims to locators |
| Release or freeze | Exact source and analysis boundary, file inventory, review outcome, remaining gaps |

**A release-bounded story synthesis** needs an exact release with a complete list of main-story members, and every main-story block accepted. A block the source cannot supply may be a named gap only if the reviewer finds it peripheral. A block that is available but unread is not a gap. If a gap is load-bearing, the product is a chapter synthesis up to that gap. State and claims are reconciled, the specialist-readiness gate has been passed, every optional surface has a disposition, deferred threads are listed one by one with the claims they could change, and an independent reader has written the strongest contrary account from the source. Complete character coverage is not a condition, and the synthesis opens by saying so:

> This is an account of the story through [release], based on [n] mission blocks and [m] message-thread blocks. It does not claim complete character coverage. These people lack an accepted study at this boundary: [list]. These propositions depend on them: [IDs].

## 10. Revision, releases and freezing

A new delivery gets a new alias and an intake row, and advances no analytical field ([source register](END_SOURCE_AND_INTAKE.md#later-releases)). Claims advance only by retest.

The entrypoint, registers and ledgers change in place, with history appended. Readings, prospective records and checkpoints freeze on acceptance; errata follow section 7. Studies, monographs, models and syntheses are revised by version, and a superseded document names its successor.

This architecture is amended when a dimension recurs across blocks, accumulates evidence, affects later interpretation and has no adequate home. The amendment records the evidence, the changed responsibility and any backfill. The lifecycle then moves from `INITIAL` to `EVOLVING`.

## 11. Ownership and transfer

The source agent owns extraction, exports, reading copies and repairs; the source reviewer owns tests, weight of gaps and acceptance; the identity reviewer owns identity decisions. Section 6 assigns the reading. A character author writes studies, monographs and models, with an independent screener and reviewer. Someone else tests a model, and the repository's evaluator alone grades capability. A synthesis is written in a fresh session with complete readings, ledgers, lock and gaps, never a summary in their place. Sound and picture need a participant with a verified capability for that channel. The owner authorizes operations and opens the lock. Transfers follow the handoff contract. Discovery of characters and global indexes belong to their own repository roles.

## 12. Where each initiation duty is met

| Duty | Home |
|---|---|
| 5.1 Purpose, scope, authority | Section 1; entrypoint |
| 5.2 Source model | Source register; method sections 2 to 4 and 9 |
| 5.3 Sequential-reading contract | Method section 6; transaction record in section 6; block gate in section 9 |
| 5.4 Longitudinal infrastructure | Section 3; row contracts in state, claims and identity |
| 5.5 Character and relationship synthesis | Character contract; sections 3 to 5 |
| 5.6 Specialist responsibilities | Section 8 |
| 5.7 Evidence routing and locators | Method section 11; source register; section 4 |
| 5.8 Claim revision and supersession | Sections 7 and 10; claims and form |
| 5.9 Time, development, knowledge, continuity | Method sections 4, 5 and 9; state ledger; contract section 3 |
| 5.10 Contradictions | Kinds of conflict in claims and form; section 7 |
| 5.11 Dependencies and order | Sections 5 and 9 |
| 5.12 Extension and amendment | Section 10; method section 13 |
| 5.13 Completion gates | Section 9 |
| 5.14 Reasoning classes | Entrypoint, "Working on this project" |
| 5.15 Mutable, archived and frozen files | Section 10 |
| 5.16 Entrypoint and retrieval | Entrypoint; section 3 |

All sixteen duties apply. For duty 5.9, continuity means this game alone.

## 13. Revision history

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | First version |
