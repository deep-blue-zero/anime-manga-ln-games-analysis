---
series: WUWA
artifact_type: story_block_register
scope: SEQUENTIAL_STORY_BLOCKS
source_boundary: "Pinned Wuthering Waves 3.6.0; proposed and accepted story blocks as source, before and after reading"
generation: V0.1
status: active_provisional
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA story block register

> **Closed to the reading team.** This page names quests, people and speaker identities from later parts of the story. Anyone who still has a story block to read inside the 3.6.0 boundary works from the integrator's packet and does not open it. The rule is under [withheld material](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#withheld-material-and-exposure).

**Blocks proposed: 0. Blocks accepted: 0.** No request below has been started.

The register records story blocks as source: what is requested, what came back, who accepted it, and what remains open about speakers and channels. The source agent, the source reviewer and the integrator write here. Results of reading go to the [story ledger](../03%20Longitudinal%20Ledgers/WUWA_STORY_LEDGER.md). Terms are defined in the [source boundary](WUWA_SOURCE_BOUNDARY.md#terms-used-for-story-scopes).

## Request: the first main-story block

The story mission begins at the opening of Chapter I. The opening comes first in the order in which a player learns things, later blocks depend on its exit state, and the heaviest disclosure in this repository concerns Chapter II. Chapter I is not untouched: the Jinhsi and Changli packets cover parts of its earlier quests, and the Shorekeeper packet covers `145000004`. All three stay withheld from the readers.

### What is known about the order of Chapter I

No first block can be named, because this repository has neither an ordered list of the Chapter I quests nor a verified opening unit. The packets and the Chapter II audit hold these leads (`WUWA-OQ-016`).

- The Chapter II audit names `121800001` to `121800005`, `125900000` and `145000004` as Chapter I main-story quests. The Jinhsi crosswalk also counts `139000031` and `140000004`. It includes `125900000`, which the Changli crosswalk calls a handbook reference in one place.
- The Changli and Jinhsi documents name three further quests as candidates for the same flow states: `125000121` beside `121800001`, `125000122` beside `121800003`, and `133000009` beside `121800002`. Why one scene has two quests is not explained.
- The Shorekeeper crosswalk places the side quest `151750001` with Chapter I.
- State labels differ. `flow#/2516/3` and `flow#/1191/3`, both candidates for `139000031`, begin with `剧情_新主线_CE版_第一章_第五幕` ("new main line, CE version, chapter one, act five"). `flow#/584/5` is labelled `剧情_第四章_19_1` ("chapter four") and has no exact quest reference. What `CE` means is not recorded. Taking it for a test label could drop an act of the main story; ignoring it could mix two versions of the same chapter.

### Requests

This is preparation. It authorizes no acquisition of new material and no reading. The source agent begins when the owner asks for it. The owner's instruction says whether official release notices may be looked up for request 7. Without that, request 7 uses only notices already held, and may fail. An analysis agent that finds this request does not open the flow rows.

The source agent's own result is `REPORTED_PASS` and closes nothing. A request passes when the source reviewer has repeated the check from the evidence files. A failure blocks only what the last column says.

| # | Request | Passes when | If it fails |
|---|---|---|---|
| 1 | Bind the release: recompute the hashes of the pinned mirror, and state channel, region and version with the basis of each | The values agree with the lock, or every difference is listed. The relation of labels 3.6.0 and 3.6.6 is stated or left open by name (`WUWA-OQ-018`) | No block is accepted while channel or version is unknown |
| 2 | A story graph for the Chapter II quests, as a positive control | The 9,862 dialogue turns recorded in the Chapter II pass form a valid walk through it, in the order of the recording's timestamps and not in an order taken from the graph, with every exception listed. This tests one path only | The traversal is not trusted for blocks that nobody has seen played |
| 3 | The output for rows with known problems, as a negative control | `584/5` is reported without an invented quest reference; the test-labelled states `6617/2` and `12745/1` are excluded; `flow#/8416` is not reported as silent although its `PlayVoice` flag is false; the four absent states of `145000005` are reported | Correct the traversal and repeat request 2 |
| 4 | A table from quests to flow states | Several quests may point to one state and are all kept; each state is counted once; `125900000` and the three pairs above are classified | Duplicates cannot be ruled out, and no block is offered |
| 5 | An ordered list of Chapter I quests and acts | Each position has a basis from the source boundary; the opening unit is identified from native or runtime evidence; the return says which family of state labels the 3.6.0 client plays, since which release, and what `CE版` means | A reading cannot claim to start at the opening |
| 6 | Branch structure of the proposed block | Choice, condition and next-step fields are counted with their targets, and record types the tool cannot read are listed | Branches cannot be tested, and no block is offered |
| 7 | Release status of each member | Each member cites recorded play, or an official notice that opens its quest, chapter, event or thread in the lock's region by the observation date, and stored data tie the member to it. "Version 3.6.0 is live" is not such a notice | The member is withheld. If it stands on every route, no block is offered |
| 8 | A ruling on the freeze-metadata conflict (`WUWA-OQ-017`) | It says which field governs and why. The source agent proposes it, and the owner decides | Packets keep their qualification; a block may still be proposed |
| 9 | The first Chapter I block | The [manifest](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#block-manifest) is complete and passes the [acceptance test](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#acceptance-test-for-a-proposed-block) | The block is not offered |
| 10 | The [reading copy](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#launch-packet) of the accepted block, prepared outside Git | The source reviewer compares it with the accepted block: every line, option, withheld route and marked gap is there, in the same order, and no key or title reveals the story. The manifest records its digest | No packet-only reading; a retrospective reading remains possible |

Before request 9 the source agent delivers the list of source classes in the block, without counts. The source reviewer fixes the share of missing text allowed for each class, and only then sees the counts.

Request 9 also returns `UNBOUND` rows, the identity status of each speaker, voice states kept apart from text, and counts of items by language witness. A second person, starting at the entry node and using only the returned keys, must be able to follow every option to an exit and find every stop explained. No dialogue text enters Git.

When the block is accepted, the owner decides whether to authorize the run.

**The only bounded alternative on record** is the Chapter II Prologue, quest `114000026` (11 scenes and 197 executed turns on one recorded path). What happens in it is already described in this repository, and it would be [read out of order](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#acceptance-test-for-a-proposed-block).

### Results

| Request | Return | Source agent's result | Reviewer's result | Date |
|---|---|---|---|---|
| 1 to 10 | None | None | None | None |

## Entry contracts

### Proposed and accepted blocks

No entry exists. One entry per block, headed by its ID. Until the reading is accepted, nothing is entered that would show what the block contains; such details stay with the manifest, outside Git.

| Field | Content |
|---|---|
| Manifest | Digest, state and evidence route until the reading is accepted; then the manifest, unless it is too long for this page |
| Proposed position | The preceding block in the player's order, with its basis |
| Boundary and closure | The agent's reason for the boundary; the reviewer's closure state, with a reason for each gap |
| Test results | For each test the agent's and the reviewer's result, with the numbers: fields counted and resolved, lines checked for each join rule, and missing text against the number of eligible lines, with the share allowed and when it was fixed |
| Standing | `ACCEPTED` with release, scope and open gaps, or why not; the reviewer's role and the date. If acceptance is withdrawn, the readings and claims that used the block |
| Reading copy | Digest; the number of segments once the run is authorized |
| Reading | Link to the reading once it is accepted |

### Speaker decisions

The source reviewer decides what acceptance needs. A decision made later, while reading, is entered by the integrator. Each is for a single occurrence: locator; label shown by the game; candidates; status; evidence; and the block in which the story itself discloses the identity, or `NOT_DISCLOSED`.

### Audiovisual questions

ID: `WUWA-AQ-<nnn>`. The question; locator; the claim that waits for it; the channel and language needed; status. A question is answered only by inspecting that channel.

## Revision history

- 2026-12-31: V0.1. Took over the request for the first main-story block from the source boundary and added entry contracts. No block, result, decision or question is recorded.
