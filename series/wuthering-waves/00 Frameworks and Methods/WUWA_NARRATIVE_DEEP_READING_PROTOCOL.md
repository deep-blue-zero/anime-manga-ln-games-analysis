---
series: WUWA
artifact_type: narrative_deep_reading_protocol
scope: QUEST_ARC_EVENT
source_boundary: "Versioned Wuthering Waves story evidence with exact flow, text, localization, voice, and audiovisual routing where available"
generation: V0.2
status: canonical
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA narrative deep-reading protocol

## Purpose and stance

This protocol governs the story mission: reading the game in order, one bounded unit at a time, to answer the [story questions](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#story-questions) in the longitudinal architecture. It covers main story, companion stories, regional quests, events and message threads.

A reading is **prospective** only for a participant who formed and froze its judgments before learning what the block contains. Any other reading is **retrospective** and says so. Both are useful; they answer different questions, and one is never presented as the other.

The character packets and the [Chapter II audiovisual reconciliation](../08%20Audits%20and%20Manifests/WUWA_RINASCITA_CH2_SHARED_AV_RECONCILIATION_AUDIT.md) are not sequential readings and give no story coverage. The packets select scenes for the people they study. The reconciliation follows one path of an English-language recording.

## Story unit: the causal block

The reading unit is a **causal block**: a contiguous set of story members with a recoverable entering state, at least one causal turn and a recoverable exiting state. It is chosen from the structure of the story, never from a character's presence. A quest wrapper is not automatically one coherent dramatic scene, and several quests can wrap one flow state.

### Building a block

The source agent builds the block from the pinned `flowState` in this order.

1. *Quest frame.* List the quest or quests and their nodes from the native quest records, using the links between nodes. Quest numbers and flow-row numbers do not give order.
2. *Flow rows.* Join each node to its flow row and record the native state key beside the row number. A row of the same flow family without a node join is recorded as `UNBOUND`, with its locator.
3. *Row contents.* In every joined row keep every action and every TalkItem, including unvoiced items; TalkSequence order; sequence transitions; and each option with its jump target and its rejoin. Mark a looping menu once.
4. *Required documents.* Add a message, readable or cutscene text when a node requires or presents it.
5. *Prerequisites.* Name the earlier quests and optional stories that the block assumes. Do not absorb them.
6. *Recaps.* Type quest-tree summaries and handbook entries as retellings. They are withheld from the reading team; the integrator compares them after acceptance.
7. *Quarantine.* List test, placeholder and absent states. Never treat them as story.

For each link between members record its order basis, in the terms defined in the [source boundary](../01%20Source%20Lock%20and%20Inventory/WUWA_SOURCE_BOUNDARY.md#terms-used-for-story-scopes). A passage that names another member can support membership; it is not an order basis.

### Closure

The source agent proposes the boundary from stored structure. The source reviewer confirms it and decides the closure state, with a reason for each gap. Closure is judged against the block's own entry, choices and exit.

| State | Meaning | Effect |
|---|---|---|
| `CLOSED` | Every member is resolved | May be offered |
| `CLOSED_WITH_PERIPHERAL_GAPS` | Every gap is named. None carries the entering state, the exiting state, the consequence of a choice or a causal link between members | May be offered; the reading's limits repeat the gaps |
| `NOT_CLOSED` | At least one gap in text, branches or members carries one of these, or may carry it because its contents were never seen in recorded play or in another official language of the same release | Not offered. If the gap is found during reading, acceptance stops |

A withheld route is a gap. If its text, a target or a condition is missing, the block is `NOT_CLOSED` unless stored links show that the route leaves and never rejoins. An unknown condition at the entry is a peripheral gap as long as the reading claims nothing about when or why the block becomes available. Neither smooth reading across a gap nor a message, profile or other optional text shows how much the gap matters.

A missing member found later receives a dated addendum, and the claims it could affect are tested again.

### Size

Everyone who must read the whole block has to be able to do so, all options included, in the zh-Hans anchor. Do not sample. Measure each proposed block: recorded segments of Chapter II run from 197 to 1,334 turns on one path, without the unchosen options.

The default block is one act. Join acts when a quest or an unresolved causal turn runs across them. If that would make the block too long to read whole, split inside the quest at a flow-row boundary where the state can be stated, and freeze the state there. Recording segments never define a block.

### Block manifest

Until the reading is accepted, the manifest stays with the evidence outside Git, and the [block register](../01%20Source%20Lock%20and%20Inventory/WUWA_STORY_BLOCK_REGISTER.md) records only its digest and state. It gives: block ID; source lock; members by native key, with their quest wrappers; entry and exit; the basis of each link; choices with every target, conditions and rejoins; attached optional surfaces; duplicates and which copy is counted; exclusions with reasons; missing members; prerequisites; provenance by layer; counts of flow rows, TalkItems and options by language witness; and the digests of the export and the reading copy. It holds identifiers and counts only. A neutral alias replaces any native key or title that reveals the story.

A *path offered for reading* is one complete route from entry to exit. The manifest lists each alternative once, at the choice where it splits off, as offered or withheld.

### Acceptance test for a proposed block

The source agent runs every test first. Its result is `REPORTED_PASS` and closes nothing. A source reviewer, who did not produce the extraction and will not read the block prospectively, then repeats each test from the evidence files; "the tester" below is whichever of the two is running it. Their access to the text is recorded. It is not a reading and yields no finding. No test passes when every result is `UNKNOWN`: unknown rows are counted, named and carry their limit.

| Test | Passes when | Listed gap allowed? |
|---|---|---|
| Membership | Members, entry and exit are explicit, with the reason for the boundary | No |
| References | Every referenced container is present or listed missing | Not on a path offered for reading |
| Branches | In the stored records, the number of choice, condition and next-step fields equals the number resolved plus the number listed as unresolved. Record types the tool cannot read are listed. Every condition is given; an unknown one may stand only at the entry of an offered path and is named as a gap. Every unreachable node has a reason | Not on a path offered for reading, except an unknown condition at its entry |
| Duplicates | Each stored record is counted once, and every quest or other place that uses it is listed | No |
| Order | Every link on an offered path is `EXPLICIT_GRAPH`, `EXPLICIT_SEQUENCE` inside one container, a tested `DERIVED_GRAPH` with no unexplained disagreement, or `RUNTIME_OBSERVED` for the path recorded | No |
| Text | Every eligible line has zh-Hans text. A line whose key finds nothing is unmatched, not empty | By exact position, up to a share that the source reviewer fixed for each source class before seeing its counts, or none if no share was fixed; none at an entry, an exit, a choice or the first line after a choice. Only stored lines count towards the share; a step that was not extracted is a missing container |
| Joins | Each join rule and its provenance are stated, and the sample described below contains no wrong line. No sample is needed for text joined by a stored text key inside the pinned mirror revision, or for a speaker read from a stored field in the line's own record; the key and table, or the field, are named. A computed speaker is always sampled | Only kinds of line that cannot be checked |
| Speakers | Every line has an identity status. A speaker the game itself presents as hidden, compound or generic is a valid result | Yes |
| Release | Every member is `OBSERVED_REACHABLE` or `RELEASED_BY_NOTICE`, with its basis, and can be reached from the entry. Any other member is withheld and counted | No |
| Steps without dialogue | Cutscene, timeline and gameplay steps are listed in place. A step is a missing container under "References" if its text, choices or conditions were not extracted, or if the tool cannot tell whether it has any. Picture or sound not yet viewed or heard is a viewing obligation, and no claim rests on it. If stored data show that such a step carries a consequence, the acceptance state names it as an open gap. A step with no extracted text cannot be the entry or exit until it is viewed | Picture and sound only, within these limits |
| Reproduction | The tester exports the block again from the same stored files and gets the same digest. Ten lines the tester chooses, or all if there are fewer, trace back to the stored records, including a choice if the block has one | No |

**Sample for joins.** For each join rule that needs a sample, the tester draws at least 60 lines at random, or all if there are fewer, adds every choice, and checks the text and speaker of each line against a signal that would disagree if the join were wrong. A drawn line that cannot be checked is recorded, not replaced, and its kind is named as a gap. Drawing continues until 60 lines have been checked, or every line that can be, and the result gives the number. A rule with no line that can be checked counts as `INFERRED` and fails. After an error the rule is corrected, not just the line, and new lines are drawn.

A block that passes is `ACCEPTED` for its named release, scope and open gaps, and the block register records the result. Acceptance does not authorize a reading.

**Which block is offered.** The earliest main-story block that passes. A later one needs the owner's explicit choice. It lists the earlier blocks it presupposes, is labelled as read out of order, and costs its readers prospective credit for those earlier blocks.

### Identifiers

`WUWA-<CLASS>-<PLACE>-B<nn>`, with class `MS` (main story), `CS` (companion story), `RQ` (regional quest), `EV` (event) or `MT` (message thread). `<PLACE>` is a short neutral code for a chapter or region and discloses nothing. `<nn>` is a stable registration number, not a claim about order; the block's place in the order of play is its `Position` in the story ledger. Events inside a block are `<block>-E001` onward. Every ID keeps its native quest, row, action and item keys.

### Blocks outside the main story

- **An event** is read under the release in which it ran. If its place in the story is unknown, it is `UNRESOLVED_PLACEMENT` and does not explain main story.
- **A message thread** joins a main-story block only through a native unlock or an explicit textual reference. Similar subject matter is not enough. All branches of a thread are read together.
- **A choice** that returns to the same line is still read. "No lasting consequence" is a finding, and the rejoin is its evidence.
- **A character's quest** can be a story block when it changes the world, an institution or a causal thread. The source is then read once and used by both missions.

## Optional and supplemental surfaces

A surface is a native container, such as a quest, a thread, an event or an archive set, not a single line or item. Each optional surface receives one disposition for each release boundary, recorded in the [story ledger](../03%20Longitudinal%20Ledgers/WUWA_STORY_LEDGER.md#optional-and-supplemental-surfaces), which also defines the values. Optional does not mean minor.

Screening means opening the material, not judging its title. That is a reading operation: it needs an accepted scope and the owner's instruction. Until then the disposition is `DEFERRED`, and only counts, keys and source class are used.

A message, profile or voice line never supplies a missing plot event. A fact known only from optional material is marked as such, because a player may not have seen it, and no causal claim about a main-story block rests on it without a demonstrated link.

## Launch packet

A prospective reader works from a launch packet, not from the live corpus map, ledgers or indexes. The **integrator** prepares it: a separate person for the whole block, with full access and no reading role. The packet contains:

- the block ID, languages, provenance by layer and modality limits, without titles that disclose an outcome;
- the segments of the reading copy, released one at a time;
- rows of the story ledger, selected by `disclosed_at` and block position as the [ledger's rules](../03%20Longitudinal%20Ledgers/WUWA_STORY_LEDGER.md#what-belongs-here) direct;
- the *earlier readings*: the accepted readings of blocks that come earlier by `Position`, and of optional blocks named as prerequisites; in a long run their synopses and exit states with the last checkpoint;
- names and aliases as disclosed by the entering point;
- prerequisites that are missing or unread, stated as gaps; and
- a one-page extract for the reader (stopping points, forecasts, freezes, how to report), story questions 1 to 10 and the writing standard.

Every statement carries a locator at or before the entering point. A statement without one is removed. Someone outside the reading team, such as the source reviewer, checks the packet before release and records the result. For the first block the packet says that no earlier story state has been accepted, and leaves that space empty.

**Reading copy.** From the accepted export the source agent generates, outside Git, the zh-Hans text in the order of play, with each option under its choice and condition, steps without dialogue in place, speakers named as the game shows them, and no native key or title that reveals the story. Each line has a neutral number, which the integrator can turn into the native locator. A gap is marked where it occurs, a withheld route at the choice where it splits off. The source reviewer checks the copy against the accepted block. Once the block is `ADMITTED`, the integrator cuts it into segments at the stopping points; nothing is released before that. The reader never receives a route to the whole source or the source reviewer's notes, and receives the list of members only after the last segment, to complete the coverage record.

**Everyone reads from a packet.** Every member of the reading team works as a detached participant under [Agent Routing, section 6](../../../governance/AGENT_ROUTING.md#6-mandatory-first-read-order): from a packet, with the integrator as its principal in the sense of that rule. The topology policy, section 4.1, normally makes the principal the integrator; here they are separate, because the integrator must see withheld material. The packets of the principal, specialist and reviewer also hold the manifest and the files listed as open below. The integrator commits their text. A participant who works in the repository instead follows its full reading order and records what that disclosed. Start the reader outside the repository, because an agent started inside it is shown recent history and file names that describe outcomes. The same reader may continue from block to block as long as it has received nothing beyond each packet.

## Withheld material and exposure

The following stay closed to each member of the reading team (prospective reader, principal, specialist and reviewer) for as long as that person still has a block to read inside the 3.6.0 boundary. Freezing one block does not open them.

| Withheld | Reason |
|---|---|
| `04 Character Analysis/`: every packet, study, visual profile and model | Describes people at the end of their horizon |
| The five title ledgers, including the character-state crosswalk | No disclosure field; contain Chapter II and later material |
| The Chapter II audiovisual reconciliation audit, manifest, four-dub ledger and restricted dataset | A retrospective account of the whole chapter |
| `07 Evidence and Indexes/` and the entrypoint below its opening notice | Name later quests, states and claims |
| The block register, source boundary, coverage audit and evidence pointer | Name later quests, people and identities |
| Character registry pages, capability assessments and ethical assessments elsewhere in this repository | Describe people at their latest known state |
| Quest summaries and handbook text for the block or later | Retellings |
| The reading, synopsis or ledger rows of any later block | Later horizon |

Open to the team are the method, this protocol, the architecture, the story ledger's row contracts, the rows selected for the entering point, the earlier readings, the lock identifiers, the block itself and the repository's general policies. Copies of the row contracts and of section 15 of the handoff contract go into the packet of anyone who drafts or reviews; nobody on the team opens the ledger file for them, because later rows stand in it. Any other file about this title is closed.

The attached record states for each participant:

- **what it opened** before its freeze;
- **exposure class**, in the terms of the [reconstruction pass protocol, section 10.3](../../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#103-exposure). The prospective reader is `HELD_OUT`, not `PROSPECTIVE`, because the source reviewer and the integrator have read the block. A participant who knows the outcome is `SOURCE_KNOWN_RETROSPECTIVE`;
- **latent knowledge** of the game. The default is `CANNOT_BE_EXCLUDED`.

A reader who meets later material by accident reports it at once to the integrator. The attached record says that it happened and which forecasts lose credit. What was seen goes in the [claim-evidence index](../07%20Evidence%20and%20Indexes/WUWA_CLAIM_EVIDENCE_INDEX.md#accidental-exposure). Later knowledge is never passed to an earlier reader, not even as a question.

## Roles, stopping points and freezes

The [standing team](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#standing-team-for-a-narrative-unit) defines the independent roles.

| Role | Sees | Produces |
|---|---|---|
| Prospective reader | The launch packet, one segment of the block at a time | Forecasts and a frozen account. Posts nothing to the ledgers and adjudicates nothing |
| Principal | The entire block; the ledger rows and earlier readings that the packet carries | The reading and its draft rows |
| Independent specialist | The entire block from source, before any draft | Findings on branches, speakers, language witnesses and world rules |
| Critical reviewer | The block with its options, including passages outside the claim list, before the draft where practicable; then the draft | Challenges, a check of every locator in the reading, and confirmation of each forecast outcome |
| Integrator | Everything | The launch packet, the segments, the forecast check, the posted rows and, after acceptance, the comparison with existing findings as [reconciliation rows](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#reconciliation-between-the-missions) |

**Order of work.**

1. The block is accepted as source, and the owner authorizes the run.
2. The launch packet is prepared and checked.
3. The prospective reader freezes an entering forecast, or records that it has no basis for one.
4. The integrator releases one segment at a time. The next follows only after the reader has frozen its account of the last, with a short forecast.
5. The prospective account of the whole block is frozen.
6. Specialist, reviewer and principal freeze their findings independently.
7. The principal drafts the reading.
8. The reviewer tests the draft and its locators. The principal decides on every finding and challenge from the block alone. The integrator checks that each has a decision, and may return one only on grounds found inside the block.
9. Forecasts are adjudicated and ledger rows are drafted.
10. The integrator commits the accepted reading and its rows together.
11. The integrator writes the reconciliation rows. The reading team does not see them.

**Stopping points** are native boundaries, such as the end of a quest or flow row, fixed before any source is released. They are never placed "before the reveal", which would tell the reader that something is coming.

**A freeze is a commit.** The integrator enters every freeze in the attached record, unchanged, and commits it before more source is released. The reading cites the commit. Nobody on the team opens the record before their own findings are frozen. A frozen entry or accepted reading is not edited. An error that the block itself shows gets a dated erratum beside it at once; one that rests on later material stays in the reconciliation row.

**Forecasts.** Each states a proposition, its reason, its confidence, what would refute it, where in the story it should be decided, and the exposure class of its author. Outcomes use the shared vocabulary of the [generic character method, section 14](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md#14-prospective-freeze): `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED`, `UNRESOLVED`. At each block the integrator checks every open forecast, including those from earlier blocks, and the reviewer confirms the outcome. Failed forecasts stay in the record.

**Without a prospective reader** the block may still be read and accepted. It is labelled retrospective throughout and earns no prospective credit. The other roles stay.

## Required front matter

Record:

- series and artifact type (`story_block_deep_reading` for a reading, `story_block_prospective_record` for its attached record);
- stable scope and technical IDs, including the block ID;
- reading stance: prospective or retrospective;
- source generation/commit;
- release and diegetic chronology status;
- languages/modalities reviewed;
- authority and revision state;
- supersession fields.

The attached record carries `draft_noncurrent` with `do_not_use_as_current_authority: true`. It documents the work and is never evidence about the story.

## Reading sequence

1. Resolve the accepted block manifest and source locators.
2. Reconstruct scene order and branching without forcing unresolved nodes.
3. Identify participants through occurrence-level identity decisions.
4. Read the complete local context before extracting claims.
5. Compare high-value semantic lines across official textual witnesses.
6. Route to voice and visual evidence only where the modality is available and directly reviewed.
7. Record character-state, knowledge, relationship, world/faction, chronology, and open-question deltas in the terms of the [story ledger](../03%20Longitudinal%20Ledgers/WUWA_STORY_LEDGER.md). Record conduct with its occasion; the general trait is left to the character mission.
8. Distinguish narrative fact, focalization, public myth, summary, inference, and speculation.

## Analytical lenses

Use only lenses warranted by the unit, potentially including:

- narrative architecture and causal sequence;
- character agency and constrained choice;
- identity, memory, role, and personhood;
- relationship-state change;
- institution, faction, legitimacy, and political economy;
- worldbuilding and metaphysics;
- rhetoric, localization, and speech;
- voice, music, staging, framing, animation, and editing;
- ordinary-life/coda material;
- rival interpretations and unresolved contradictions.

## Audiovisual honesty boundary

Text timing, subtitles, and clip existence are not visual review. Mark camera, gesture, gaze, blocking, lighting, music, editing, and acting claims `OPEN` until directly observed.

## The reading and its attached record

Each block has two files in `02 Sequential Readings/Main Story/` or the matching sibling folder, created when the first block is read: `WUWA_MS_<PLACE>_B<nn>_DEEP_READING.md` and `WUWA_MS_<PLACE>_B<nn>_PROSPECTIVE_RECORD.md`. The second name is fixed for all titles and does not claim that the reading was prospective.

**The reading is an essay.** It argues in connected prose under [section 15 of the handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). It begins with the state at entry and a **story synopsis of this block**, written after the freezes, in which outcomes that depend on an option are marked. Then it states its **thesis** in one paragraph: what this block does and what that means.

The argument follows. The lenses above and the story questions are topics to be covered, not headings to be filled. Order, merge and name them as the argument requires. A scene is narrated once, where the argument needs it, and referred to afterwards. A topic on which the block has nothing to say is named in one line at the end. Tables may support the argument, not replace it. Four things may not be missing:

- what is shown, kept apart from what is claimed and by whom;
- what peripheral participants do and want, not only the leads;
- the strongest rival reading with the passages that favor it, answered or left standing; and
- the state at exit: what is now true that was not true at entry, with open and closed threads. "No supported change" is a valid result.

The reading cites this block, earlier readings, and ledger rows disclosed at or before its entry. The reviewer tests each locator against that rule. It contains no comparison with packets, the Chapter II audit or later material, because later readers of the arc open this file. One closing line points to the claim-evidence index.

**The attached record** holds what would interrupt the essay:

- the receipt: lock, manifest, closure state and gaps, languages, and channels inspected;
- the contents list of the launch packet and the result of its check;
- the exposure of each participant, the freezes, and the forecasts with their outcomes;
- the transaction record: each participant's assignment, the source it inspected, its material findings with locators, and the decision on each finding (adopted, qualified, rejected or left open); and
- the rows posted, the evidence routed to the character mission, and the next block, named without authorizing it.

## Closeout

Apply the [standing narrative team](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#standing-team-for-a-narrative-unit), and run the editorial check in section 15.6 of the handoff contract. A reading is accepted only when it:

- lets a reviewer who has read only the essay state its thesis, its best evidence and the strongest objection to it;
- states the exact covered and missing source surfaces;
- has a complete transaction record;
- has its rows in the [story ledger](../03%20Longitudinal%20Ledgers/WUWA_STORY_LEDGER.md), including new or revised claims, open questions, and "no supported change" where that is the result;
- preserves branch/identity uncertainty;
- provides exact evidence routes;
- updates `story_current` and the count of accepted blocks in the entrypoint;
- identifies the next sequential unit without silently authorizing it.

The block closes when the integrator has also written the reconciliation rows and entered audiovisual questions and speaker decisions in the block register. What else is updated, and when, is set by the [update transactions](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#update-transactions).

## Revision history

- 2026-12-31: V0.2. Replaced the open list of units with the causal block and its acceptance test. Added optional surfaces, launch packet, withheld material, roles and freezes, and the form of a reading. Closeout posts to the story ledger and leaves the title ledgers to checkpoints. No reading existed under V0.1.
