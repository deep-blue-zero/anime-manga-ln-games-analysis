---
title: "Genshin Impact: series analytical method"
artifact_id: GENSHIN_SERIES_ANALYTICAL_METHOD
artifact_type: project_game_analytical_method
series: GENSHIN
version: "1.0"
generation: SERIES_INITIAL
status: canonical
scope: "How series-level story and character evidence is read and judged; Furina V1 keeps its own method"
authority_scope: source_bounded_initial_design_only
source_boundary: "No source accepted or admitted at series level; Furina V1 locked at 7.0.0; a later 7.2.0 extraction is reported only"
canonical_home: "series/genshin-impact/00 Frameworks and Methods/GENSHIN_SERIES_ANALYTICAL_METHOD.md"
created: 2026-12-31
last_updated: 2026-12-31
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Genshin Impact: series analytical method

## 1. What this method governs

This method governs every new reading and study of Genshin Impact, for both missions of the project.

The [series synthesis architecture](GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md) is its pair and says where results go and when they are finished. Rules for focused character work are in the [character and reconstruction contract](GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md). The [Furina method](GENSHIN_FURINA_ANALYTICAL_METHOD.md) remains the authority for Furina V1 and only for it. Its governing question is about one person, and its categories were developed for her. They are not series categories. Only V1's three rules about the game's data are adopted, in Section 3.

The method adapts the [generic game method](../../../governance/analytical-methods/GENERIC_GAME_ANALYTICAL_METHOD.md), uses the [novel method](../../../governance/analytical-methods/GENERIC_NOVEL_ANALYTICAL_METHOD.md) for close reading of text, and follows the [medium and lane policy](../../../governance/source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md) for anything seen or heard. It opens no lock and authorizes no reading. No unit has been read under it.

Sections 2 to 11 go into the packet of everyone who reads a block. They contain nothing that reveals the story, and changes to them keep it so.

## 2. The surfaces of the game and how each is read

Genshin Impact tells its story across many kinds of material. The table is a starting description to be verified in native data.

| Surface | Read as | What the data must show first | Particular risk |
|---|---|---|---|
| Archon Quest act | Main-story block | Complete member list with all speakers; prerequisites; entry and exit | Treating the act as complete because its main dialogue is present |
| Story quest act | A story block when it changes the world, an institution or a causal thread; always evidence about the people in it | Which act or event it requires or follows | Reading it only for the featured character and losing the rest of the scene |
| Hangout | One block with **all** its endings | Every choice, every ending and the points where branches rejoin | Quoting one ending as what happened |
| World quest or world-quest series | One block for each quest; a whole series is read together when its parts depend on one another | Series membership and order; region; prerequisites | Skipping it as optional |
| Limited event | Its own block, under the release in which it ran | Release, availability and any reruns | Using it to explain the main story when its place is unknown |
| Daily commission and repeatable request | A readable set for one giver or place, including variants | Which variants exist and what selects them | Counting repetition as repeated events |
| Ambient, repeatable and teapot dialogue | A readable set attached to a place, time or unlock condition | The condition, where recorded | Dating a line by its position in a file |
| Books and volumes | A readable set, in the order of its volumes | Volume order; author and date inside the fiction | Taking an in-world author's account as fact |
| Item, equipment and artifact text | Testimony with a speaker or a narrator to identify | Which object it belongs to | Joining fragments into one history because the names match |
| Environment and readable signs | Part of the block that requires them, otherwise a readable set for the place | Location and trigger | Treating them as decoration |
| Character profile, character stories, voice lines | Self-description and authorized narration, kept apart from observed behavior | Unlock condition; whether the line depends on story progress | Letting a profile supply a missing plot event |
| Cutscene, gameplay and timed steps | A listed step, with any text or choice it carries; picture and sound are owed to a viewing lane, and no claim rests on them before that | Position in the block; whether the step carries text, a choice or a condition | Forgetting that something happened there |

Text from a book or an item establishes that someone inside the world says so. It becomes a fact about the world only when other evidence supports it.

## 3. Three rules that hold for every reading

They come from earlier source work on this game, where each prevented an error. They concern the data and not any person.

1. **Quest data leads the sequence.** Where both exist, the `CodexQuest` rendering gives the reading order. `Talk` data adds speakers, scene boundaries and material that exists nowhere else.
2. **A scene stored twice is one scene.** The same exchange may appear in `CodexQuest` and in `Talk`. It is read once and counted once, and both places are recorded. A second copy adds no support to a claim.
3. **`GlobalDialog` is never one scene.** It is a container of unrelated pieces. Two people whose lines appear in it have not thereby met.

Evidence from two releases is never mixed in one count. The [source register](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#4-terms-used-in-this-register) defines provenance, order and release terms. Two consequences bind every reading. A decisive claim about wording, placement or speaker cannot rest on an unconfirmed tie to a mirror. And a line that could not be tied to its text is missing evidence, never proof that something was not said.

## 4. The story reading unit

**Causal block.** The unit is the smallest connected set of story members with a recoverable entering state, at least one causal turn and a recoverable exiting state. It is chosen from the structure of the story, never from the presence of a character. For the main story the expected block is one Archon Quest act. It is joined to a neighbour, or divided, when its own causal structure requires that.

**Membership.** Start at the entry and take every member that can be reached before the exit: each option with its response and the point where it rejoins; each message, readable or cutscene text that the sequence requires; each silent or unvoiced line. Quest number, row, file and package order are not a basis for order. Boundary, closure and manifest are settled in the [register, Section 6.3](../01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#63-boundary-closure-and-manifest) before anyone reads. If a gap that turns out to be load-bearing is found during reading, acceptance stops.

**Size.** The principal and any prospective reader read the whole block in the anchor language, with all options. If that is not possible, the block is divided at a native boundary and the state is frozen there. Material is never sampled, and search results, extracted lines or a context set never stand in for a block.

**Choices.** An option that leads back to the same line is still read. That it has no lasting consequence is a finding, and the rejoin is its evidence. The endings of a hangout are read together and never merged into one history. What they share is stated separately from what only one of them shows.

**A gap that is closed later** receives a dated addendum, and the claims it could affect are retested. The original reading is not rewritten.

## 5. Optional and supplemental material

Optional is a fact about how the game is played, not a judgment of importance. Each optional surface receives one disposition at each release boundary.

| Disposition | Meaning |
|---|---|
| `READ_IN_BLOCK` | Read as part of a named block |
| `OWN_BLOCK` | Read, or to be read, as its own block |
| `ROUTED_TO_CHARACTER_MISSION` | The character mission owns the reading. This does not say that the material is unimportant |
| `SCREENED_NO_STORY_FUNCTION` | Opened and judged to carry none. A title or category is not enough |
| `DEFERRED` | Not yet read, with the event that will bring it back |
| `UNRESOLVED_PLACEMENT` | Its place in the story is unknown. It is not used to explain the main story |
| `UNREACHABLE_OR_UNRELEASED` | Not available to players, or not shown to be |
| `OUT_OF_LOCK` | Outside the accepted release |

Opening text to screen it is a reading operation. It needs an accepted scope and the owner's instruction. Until then the disposition is `DEFERRED`, and only counts, keys and source class are used.

A message, profile or voice line never supplies a missing plot event, and neither does general knowledge of the game. Optional material joins a main-story block only through a stored unlock condition or an explicit reference in the text. A fact known only from optional material is marked as such in an entering state, because a player may not have seen it, and no causal claim about a main-story block rests on it without that link.

## 6. Five orders that are kept apart

For each block and each claim the following are recorded separately where they apply:

1. the **release** in which the material appeared, and any later rerun or revision;
2. the **order of play**, with prerequisites and region;
3. the **time of the event** inside the world;
4. **when a player can first know it**, recorded as `disclosed_at`;
5. **when each person in the story knows it**.

The security of each placement is stated separately. An event with a secure internal order can still have no secure place in the world's history. A claim also names, where relevant, the witness, language, choice or ending, unlock condition and frame, such as a dream or a performance. A later explanation of an earlier event is recorded as a later disclosure. It does not change what could be known when the earlier block was read.

## 7. Reading a story block

A reading begins only after the source for the block is accepted and the owner has [admitted it](GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#9-authorizing-work). Everyone on the reading team works from a [packet](GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#5-who-reads-who-reviews-who-may-know).

**Two stances.** *Prospective* describes a reader who works from the packet alone, does not know the outcome as far as can be established, and records expectations. Every other reading is *retrospective*, is labelled so, and can be accepted. The stance is separate from the exposure class. A prospective reader is `HELD_OUT`, because the source reviewer and the integrator have seen the text; `PROSPECTIVE` as a class would mean that nobody on the run had.

1. Record what each participant has already seen, and note the gaps marked in the reading copy.
2. State the entering situation from the packet.
3. Read the whole block in order, in CHS, following every option. Consult JP and EN where wording matters.
4. The packet marks stopping points. At each one the prospective reader freezes an account of the part just read, and expectations, before going on. The next part is released only then.
5. Check the reading against the member list, which a prospective reader receives only after the last part.
6. Work out what happens, who causes it, who knows it and what it costs, before interpreting it.
7. Interpret. State the strongest rival reading and the passage that would decide between them.
8. Freeze. The specialist's and the reviewer's findings are exchanged only after that, and the principal decides on each.

A character's quest that qualifies as a story block is read once. Both missions use that reading.

## 8. What an accepted story reading contains

**The reading is an essay with a record attached.** It opens with a **current-unit story synopsis** in connected prose: the opening situation, the people and stakes, the decisive actions, turns and disclosures, and the state at the end, for all endings of a branching block. It keeps witnessed events apart from reports and disputed accounts, reveals nothing later than this block, and is written after every expectation is frozen.

One paragraph then states the **thesis**: what this block does and what that means. The rest argues it, and a scene is narrated once. The following topics are covered where the block supplies them. They are not headings to be filled.

- cause and consequence, and how quests, choices, readables, interface and recorded staging carry them;
- the ten [story questions](GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#3-questions-of-the-story-mission): an answer or a dispute; those with no new evidence are listed in the record;
- world rules and institutions, shown, asserted or contradicted, with who says so and with what interest;
- conduct with its occasion: what a person did, said, knew and caused here, and possibly a local motive with a rival. The general trait is left to the character mission;
- people who are unnamed, minor or on the losing side;
- the strongest rival reading, which is always required.

A reviewer who has read only the essay can state its thesis, its best evidence and the strongest objection to it.

**The attached record** holds the identification of the block (witness, release, languages, closure, gaps, stance and exposure), the entering state, frozen expectations with their results, viewing or listening still owed, and the [transaction record](GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#transaction-record). It also holds the evidence passed to the character mission: moments where a disposition could have shown, whether or not it did, and participants not yet assessed, or `NO_DIAGNOSTIC_OPPORTUNITY`. This routes evidence and is not a character finding.

A reading may cite accepted readings of blocks that stand earlier in the story. A comparison with a character study or an earlier analysis of this game never enters it.

## 9. Judging evidence

Each material statement is one of `SOURCE_FACT`, `ATTRIBUTED_REPORT`, `BOUNDED_INFERENCE`, `THEMATIC_INTERPRETATION`, `WORKING_HYPOTHESIS`, `VALUE_JUDGMENT` or `UNKNOWN`. What a character believes is an attributed report. An official-sounding statement by an institution inside the story is testimony with an interest behind it.

Absence is a finding only where the material that could have shown the thing was present, had its text and was actually read or screened.

People are described through what they do in ordinary situations as well as in crises. A relationship from A to B and the one from B to A are two questions with separate evidence. Appearing in the same scene shows neither closeness nor hostility.

**The player character and Paimon.** An option shows what the player may choose, not who the Traveler is, and a line spoken by Paimon is evidence about Paimon. The full rule is in the [contract](GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md#3-the-traveler-and-paimon) and goes into the packet.

## 10. Language and prose

CHS is the anchor for wording. JP and EN are parallel official versions and are compared by name when a difference matters. A difference between versions is a finding about localization, not a change in the person or event. Names use verified official forms.

Analysis is written in English, in an impersonal voice, under [Section 15 of the handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#15-named-subjects-and-referential-clarity-in-analytical-prose). A quotation is brief, names its witness, and is followed at once by an English translation in parentheses if it is not English. Where a conclusion depends on how a phrase is translated, the text says so and gives the alternative. The check in Section 15.6 is recorded before acceptance.

## 11. What text can and cannot show

The evidence known to this project is text. First readings are therefore text readings. They may describe what the text says happens and may not describe acting, timing, music, camera or movement. Those become questions for a later viewing or listening lane. Written register is not a performed voice.

## 12. Questions specific to this game's story

None is recorded. Three to five are added when the first block is proposed, from its verified structure. Written now, they would come from memory. They go into the packet only if they reveal nothing about the block. Otherwise the integrator checks the draft against them after the freeze.

## 13. Changing this method

A change records what evidence called for it, what it alters, which existing readings it affects and who reviewed it. It is agreed with the architecture in the same change. It never alters Furina V1.

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | First series-level method. No reading has used it |
