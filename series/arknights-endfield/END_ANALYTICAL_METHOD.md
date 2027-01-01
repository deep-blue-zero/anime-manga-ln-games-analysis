---
title: "Arknights: Endfield, analytical method"
artifact_id: END_ANALYTICAL_METHOD
artifact_type: project_game_analytical_method
series: arknights-endfield
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Governing analytical method"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/arknights-endfield/END_ANALYTICAL_METHOD.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Arknights: Endfield, analytical method

## 1. What this method governs

This document says how the project reads its source and judges evidence. The [synthesis architecture](END_SYNTHESIS_ARCHITECTURE.md) says where results go and what depends on what. The method adapts the [generic game method](../../governance/analytical-methods/GENERIC_GAME_ANALYTICAL_METHOD.md), and for prose and dialogue the [generic novel method](../../governance/analytical-methods/GENERIC_NOVEL_ANALYTICAL_METHOD.md). Inspection channels follow the [inspection-lane policy](../../governance/source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md). No reading is authorized.

## 2. What the reported source already implies

The extraction has not been verified. Its reported shape still settles some of the design.

| Reported | Consequence |
|---|---|
| About eight dialogue records in each indexed scene | A "scene" is a small container. A causal unit joins many of them, so the links between scenes matter more than the scenes. |
| Joins validated for the declared dataset | A valid join attaches text to a record. It says nothing about which scene comes first. |
| Social (SNS) and private messages, with branches, beside missions | Two kinds of story unit are needed from the first day. Which thread types exist was not reported. |
| 35 indexed operators | Mission and message participants may lie mostly outside this index. |

## 3. Two units

A story unit is a **causal block**: the smallest connected set of story members with a recoverable entering state, at least one causal turn and a recoverable exiting state. It is chosen from story structure, never because a particular person appears in it.

**A mission block** starts at an entry node and takes every node that can be reached up to the exits: every option, its response and its rejoin; every readable, message or cutscene text that a node requires or presents; every silent or gameplay step, listed in place. Main, side, event and operator-linked missions are all mission blocks. A mission too large to read whole is split at a stored boundary, never sampled.

**A message-thread block** is one complete thread: every message, option, reply and end, with its participants, unlock condition and arrival. Its entering state is the state in which a player can first receive it. Branches are read together and never joined into one conversation. A thread may contain no causal turn. It is then reported as an exchange without a plot consequence. Short threads may share one portfolio reading if each keeps its own conditions and branches.

The [source register](END_SOURCE_AND_INTAKE.md#tests) holds the tests, the closure rule and the manifest for both.

### Neither unit repairs the other

| If this is missing | This may not fill it |
|---|---|
| A mission node, an option or its consequence | A message that seems to refer to the event |
| A message branch or its trigger | A mission scene with the same people |
| The order of two missions | The arrival order of messages |
| The reason for a person's act in a mission | A profile, an archive entry or a later message, except as a later account of the act |

Nor may it be used to judge how much the missing part matters.

A message that a mission node requires is a member of that mission block. It is read there with all its branches, and its thread row points to that block, so it is counted once.

### Bridges between missions and messages

A bridge is a recorded relation between a mission and a thread. It exists only on evidence.

| Bridge | Evidence required | What it establishes | What it does not |
|---|---|---|---|
| `UNLOCK` | A stored condition key naming both sides | The thread, or the mission step, becomes available only after a stated state | That the exchange happens at that moment, or because of the event |
| `REQUIRED` | A mission node that presents or demands the thread | The thread is part of the mission block | That its unchosen branches occurred |
| `TEXT_REFERENCE` | Wording in one that identifies a specific event or statement in the other, with both locators | The later text refers to the earlier event | Any order beyond that reference |

Shared participants, similar topics, similar names and nearby unlock times are not evidence. A pair without evidence is no bridge, and the thread stays `UNRESOLVED_PLACEMENT`. It may be read as its own block, but it explains nothing in a mission.

## 4. Orders that stay apart

| Order | What it is |
|---|---|
| Mission order | Which node or mission follows which, by stored or tested links |
| Message order | The sequence inside one thread and one branch |
| Unlock and arrival | What must be true before a mission or thread can appear, and when a message then reaches the player. A trust or unlock level is a condition, not a time |
| Release order | Which version or event shipped the content |
| Story-world time | When something happens in the fiction, by what the text says, with its uncertainty |
| Knowledge | What the player, and each person, can know at a point |

The [source register](END_SOURCE_AND_INTAKE.md#terms) defines the basis recorded for each link. If a thread has several participants, each of them *could* have read a message. That someone *did* read it needs a reply, a reaction or a later reference.

<a id="the-player-character"></a>

## 5. Choices, branches and the player character

- What appears on one option happened only for a player who chose it. A claim that ignores the option may use only what every branch contains.
- A reply is conditional evidence: addressed in this way, this person answers in this way.
- A line reused on several branches is one observation. Branches are never averaged or added together into one history.
- An option that returns to the same line is still read. "It makes no lasting difference" is a finding and needs the rejoin as its evidence.

This rule applies if the game has a figure whose words or acts the player selects. Neither the report nor an accepted source has described one. Four kinds of material are kept apart, in both missions:

| Material | Supports a statement about the player character's disposition? |
|---|---|
| What every route shares | Yes |
| What the player chooses, in a mission or a message | No. It is evidence about the option offered |
| What others attribute to the player character | No. It is evidence about the speaker and about a reputation |
| What the game imposes: acts, silences and lines that no option can change | Yes |

A relationship with the player character is studied from the other person's side first. The reverse direction may use shared and imposed conduct only. Warmth that depends on an option or an unlock is reported with that condition. A placeholder for a name stays unfilled in quotations and characterizes nobody.

## 6. Reading a block

The principal reads the complete block, all options included, in the anchor language, and recovers events, conditions and consequences before interpreting them. A search result or a file filtered by person is not a reading.

**A mission block** is read for the [story questions](END_SYNTHESIS_ARCHITECTURE.md#story-questions). The reader follows cause, authority and world rule through the block and attends to participants who are unnamed or never playable. Gameplay, objectives and interface text count only where the source binds them to the sequence.

**A thread block** is read option by option: who opens the exchange and who can answer, who else can see it, what each option invites, how the reply differs, what stays unanswered, and what the form allows that a scene does not. Delay, silence, read marks and stickers count only when the stored record or an inspected display shows them.

### The reading is an essay with a record attached

Two sentences first say where the block begins and what the reader already knows. A **synopsis** in connected prose follows: what happens, to whom, in what order, through which choices, and how things stand at the end ([initiation policy section 5.3](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#53-sequential-reading-contract)). Outcomes that depend on an option are marked. A thread without a plot gets a short account of the exchange. The synopsis is written after every forecast is frozen.

One paragraph then states the **thesis**: what this block does and what that means. The rest argues it. A scene is narrated once. These topics are covered where the block supplies them, and they are not headings to be filled:

- cause and consequence, with the exiting state by branch;
- order of disclosure, viewpoint, choice, and mission or message form;
- world rules and institutions: what is shown, what is claimed and by whom;
- ethics, agency and theme;
- conduct and directed change among the people present, the unnamed included, with its occasion and no general trait;
- ordinary life, dealings between people, and work;
- counterevidence and the strongest rival reading, which is always required.

A reviewer who has read only the essay must be able to state its thesis, its best evidence and the strongest objection to it.

The **attached record** holds the receipt (alias, manifest, closure, languages, channels, exposure), the entering state, the forecast results, the rows posted, limits, channel questions, evidence passed to the character mission, and the transaction record of [architecture section 6](END_SYNTHESIS_ARCHITECTURE.md#transaction-record).

A reading cites this block, accepted readings of blocks that stand earlier in the story, and rows disclosed at or before its entry. It never cites withheld or later material. Its prose follows [section 15 of the handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#15-analytical-language-quotations-register-and-referential-clarity), and the section 15.6 check is recorded.

## 7. Optional surfaces

At each release boundary every optional surface receives one disposition: `READ_IN_BLOCK`, `OWN_BLOCK`, `ROUTED_TO_CHARACTER_MISSION`, `SCREENED_NO_STORY_FUNCTION`, `DEFERRED` with a trigger, `UNRESOLVED_PLACEMENT`, `UNREACHABLE_OR_UNRELEASED` or `OUT_OF_LOCK`.

Opening text to screen it is a reading operation. It needs an accepted scope and the owner's instruction. Until then the disposition is `DEFERRED`, and only counts, keys and source class are used. A title is never screened in place of the text.

A thread is `OWN_BLOCK` or `READ_IN_BLOCK` once it is admitted. It is routed to the character mission alone only after it has been opened and shown to carry no change in the world, an institution or a thread of action. An event is read under the release in which it ran.

## 8. Ordinary life, relations and institutions

Ordinary life, dealings between particular people, and work or institutions may matter here, and none is assumed. Each is `NOT_SCREENED` until an admitted block has been read for it, then `EVIDENCED` or `SCREENED_NONE` for that scope.

- Conduct that a post requires shows the post, not the person ([contract section 3](END_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md)).
- An official statement or briefing is evidence of what an institution says. Whether it is so needs something shown, or a source without that interest.
- Friendliness in a message holds under that thread's unlock state. It is never projected back to an earlier state or out to other people.
- Being mentioned, being present and sharing a thread do not establish a relationship. Statistics, rarity, tutorials and skill text are not story facts unless the story makes them so.

## 9. No canon shared with other Arknights works

Knowledge of other Arknights works is not evidence here. A shared name or term is recorded as an outside reference and explains nothing until this title's own text does. A character who carries a familiar name is identified, aged and characterized from this game alone. References are logged in the [identity crosswalk](END_IDENTITY_CROSSWALK.md#outside-references). A comparison between the works would be a separate study with its own authorization. Each participant's prior knowledge of those works is recorded as exposure.

## 10. Language, image, sound

Simplified Chinese is the proposed anchor. The proposal rests on the Chinese title and holds only if the release header confirms that title and that text. Official versions in other languages are separate witnesses, and a difference between them is a finding about localization until the text shows more. Quotations give the inspected wording with an English translation (handoff section 15.8). If only a localization is available, it is named and the claim is limited to it.

Text supports what is written, and an inspected image what it shows. A voice link, file or measurement never shows delivery. Delivery needs listening, and staging needs recorded play. The source agent works from data and cannot listen, so such questions go to the channel queue. The [audiovisual reconciliation protocol](../../governance/source-policies/MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md) governs later comparison. Direct listening and viewing so far: none.

## 11. Locators

No locator form has been verified, and none is invented. A usable one carries the alias, source class, mission or thread key, node or message key, line or field, language and, where the line depends on a choice, the option path. A thread locator also names the thread type and its unlock condition. The source agent supplies one worked example for each class, traced to the stored record. The grammar and index base are then fixed together.

## 12. Claims

Evidence is labelled `SOURCE_FACT`, attributed report, `BOUNDED_INFERENCE`, `THEMATIC_INTERPRETATION`, `WORKING_HYPOTHESIS`, `VALUE_JUDGMENT` or `UNKNOWN`. A speaker's belief is a fact about the speaker. The [claims register](END_CLAIMS_AND_FORM.md) lists what each claim must name and how it may change. Absence is reported as "not found in the scope read". It becomes a finding only where the material offered an occasion and was read.

## 13. Changing this method

An amendment names the evidence that prompted it, the rule it changes and the records to revisit. Accepted readings are not rewritten to match a new rule. Questions about this story's own content are added when a first block is proposed from accepted structure.

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | First version |
