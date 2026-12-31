---
title: "Genshin Impact: series source, identity and intake register"
artifact_id: GENSHIN_SERIES_SOURCE_AND_INTAKE
artifact_type: project_source_and_intake_register
series: GENSHIN
version: "1.0"
generation: SERIES_INITIAL
status: canonical
scope: "Series-level source locks, tests, coverage, identity and intake; Furina V1 keeps its own source lock"
authority_scope: source_bounded_initial_design_only
source_boundary: "No source accepted or admitted at series level; Furina V1 locked at 7.0.0; a later 7.2.0 extraction is reported only"
canonical_home: "series/genshin-impact/01 Source Lock and Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md"
created: 2026-12-31
last_updated: 2026-12-31
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Genshin Impact: series source, identity and intake register

## 1. What this register is for

This register says which extractions of the game exist, what may be done with each, who is who in the data, and what has changed between releases. Scripts, transcripts, media, receipts and storage locations stay outside Git.

**Present state.** No source has been accepted or admitted for series-level work, no source reviewer has been named, and nothing has been read. Furina V1 keeps its own [source lock](GENSHIN_FURINA_SOURCE_LOCK.md); what may enter V1 is settled in the [entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md#revision-policy-for-furina-v1).

## 2. The two extractions

| | Furina V1 lock | Later reported extraction |
|---|---|---|
| Witness | Tier-A snapshot `GENSHIN:26df1dfbdf05` | Reserved alias `GENSHIN-GAME-7.2.0` |
| Game version | 7.0.0 | 7.2.0, as reported |
| Derived builds | Text carrier `GENSHIN_2026-08-23_fe06a14ba6`; structural build `GENSHIN_2026-08-23_3f0cd906c8`; same snapshot | Not stated |
| State | Locked by Furina V1 in its own terms | `REPORTED` (Section 4) |
| Supports | Furina V1, within its stated limits | Planning only |
| Series-level admission | None | None |

The alias belongs to this one extraction. A corrected one receives another.

### 2.1 How the later extraction relates to this root

**For Furina V1 a comparison is possible.** V1 cites exact positions in the 7.0.0 snapshot, and the same positions can be looked up in the later release (`GEN-1`). The later release may name the 7.0.0 snapshot as its predecessor only if that snapshot is recovered and its hashes match (`GEN-2`). Otherwise it is a first lock with no predecessor.

**Evidence from 7.0.0 stays valid at 7.0.0.** Furina V1 is `VALID_AT_7.0.0`, not `STALE`. A difference found by `GEN-1` has one of two causes, unless its cause stays unknown:

- *The game changed.* V1 remains correct for 7.0.0.
- *An extraction was wrong.* If the 7.0.0 text or placement was at fault, the V1 claim is retested by [reconciliation](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#62-reconciliation).

## 3. The central source problem: tying words to scenes

In the sources described by Furina V1, a dialogue record gives a position in a quest or conversation, and its words sit apart in text tables (`TextMap`). A key connects the two. When the key is missing or its target is unproven, there is a scene without words or a sentence without a scene. At 7.0.0 the full build already had 522 continuation gaps and many unresolved text references. For 7.2.0 the source agent reports the following. **None of it has been verified here.**

| Reported for 7.2.0 | What is missing before it can be used |
|---|---|
| 85,327 dialogue records are tied to text | The size of the full inventory, described only as much larger. No rate can be stated |
| Tying the remaining records is still a major blocker | A list of the unmatched records by source class |
| Some ties and some speaker roles combine native data with a mirror repository. The source agent calls this tier verified | Which rows these are, and a check that could have shown them to be wrong |

**A wrong tie is worse than a missing one.** It puts a fluent line into the wrong scene or mouth, and nothing looks broken.

## 4. Terms used in this register

The register may adopt the shared Game Source Intake Contract once that contract is on `main`. Until then the terms below govern.

### 4.1 States of a source

| State | Set by | Meaning |
|---|---|---|
| `REPORTED` | Source agent | A statement has been made |
| `BOUND` | Source agent | Version, region, platform, channel, languages, tools, mirror revisions and the game version each represents, hashes, and a digest of the list of members are recorded |
| `PRODUCER_TESTED` | Source agent | The source agent ran the tests in Section 6 on a named scope and offers it for review |
| `ACCEPTED` | Source reviewer, named by the owner and recorded in this register, who did not produce the extraction and will not read the scope | From the evidence files, not from the report, the reviewer recomputed the hashes, repeated the tests and drew a fresh sample |
| `ADMITTED` | Owner only | An owner instruction names this accepted scope while the lock is OPEN ([architecture, Section 9](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#9-authorizing-work)). Only now may it be read |

`BOUND` and `PRODUCER_TESTED` are the producer's own statements and do not make a source independently verified. From `PRODUCER_TESTED` on, a state names the release, the scope and every open gap, including withheld routes, members and containers, unplaced containers and classes not extracted. There is no accepted release as a whole. No scope is accepted while the channel or client version is unknown. If a test later fails, acceptance is withdrawn for that scope and every reading and claim that used it is listed. Only `ACCEPTED` can move `source_current`, for its own scope.

### 4.2 Provenance by layer

Provenance is recorded for each source class and layer: structure, text in each language, the tie between record and text, speaker, order and release status.

| Value | Meaning | Can support |
|---|---|---|
| `NATIVE` | Read from the client's own files | Claims at that layer |
| `DERIVED` | Computed by a stated and tested rule from a named source | What that source can support, never more |
| `MIRROR_PINNED` | Taken from an upstream repository at a fixed revision | The same, once the source reviewer has recorded in this register the mirror's revision, the game version it represents and the T7 result. A mirror of another game version is a separate witness and never fills this release's text. Wording that a claim depends on is also checked against native data or the rendered game, or is marked as resting on the mirror |
| `HYBRID` | Native on one side, mirror on the other | Only a scope that passes T7 |
| `INFERRED` | Guessed from names, proximity or a model | Finding material |
| `NONE` | Not available | Nothing. It is listed as a gap |

A claim takes the weakest provenance among the layers it uses.

### 4.3 Order, release, identity and voice

**Order** is recorded for each link between two units.

| Value | Meaning | Can support |
|---|---|---|
| `EXPLICIT_GRAPH` | A stored pointer to the next unit | Order of play |
| `EXPLICIT_SEQUENCE` | A stored number or list position inside one container, shown to control play by a sample of the same source class | Order of play inside that container |
| `DERIVED_GRAPH` | Computed links, tested against stored pointers or recorded play, with every disagreement listed | Order of play where tested |
| `RUNTIME_OBSERVED` | Seen in recorded play | That one path |
| `TEXT_EVIDENCE` | The words themselves show the link | A stated link, open to challenge |
| `STORAGE_ORDER` | Any other file, row, index, quest number or list position | Finding material |
| `UNKNOWN` | No basis | Nothing |

An index or sort field is `STORAGE_ORDER` until it is shown to control play. Quest numbers are identifiers. None of these values gives the order of events inside the story world.

**Release status**, with its basis: `OBSERVED_REACHABLE`, `RELEASED_BY_NOTICE`, `UNRELEASED`, `TEST`, `CUT_OR_UNUSED` or `UNRESOLVED`. Presence in the data gives only `UNRESOLVED`, because a live client can hold scenes not yet open to players. `OBSERVED_REACHABLE` means that recorded play in this region and version shows the member itself, or shows its option on offer or its group being entered, with stored links from there to the member and no disabled, test or later-release mark on the way. Reuse is a separate field, `reuse_of`.

**Identity:** `RESOLVED`, `AMBIGUOUS`, `COMPOUND`, `GENERIC`, `HIDDEN`, `TEMPLATE_SLOT` or `UNBOUND`, with stored key, displayed label and evidence. A matching label is not enough for `RESOLVED`.

**Voice:** `NO_LINK`, `LINK_ONLY`, `PAYLOAD_PRESENT`, `LANGUAGE_OR_SHARING_UNRESOLVED` or `DISPATCH_RESOLVED`. `LISTENED` is added only by a lane that can hear the recording.

**Languages.** The series starts from the order Furina V1 uses: Chinese (CHS) controls wording, and Japanese (JP) and English (EN) are parallel witnesses. The languages of a later release are confirmed for each accepted scope. A missing cell is never filled from another language.

**Official material outside the client** supports titles, release dates and notices only, until it is admitted as its own source class.

## 5. Coverage

### 5.1 Series coverage by surface

The list of surfaces is to be verified. `NOT_MEASURED` means that no count from a verified source exists. It does not mean zero. At series level **nothing has been read on any surface, and every native inventory is `NOT_MEASURED`**.

| Surface | Used by Furina V1, for scenes concerning her |
|---|---|
| Archon Quest acts | Quests 4002, 4004 to 4006, 4010 to 4011, 4021 to 4022 and 4024; and 5000, whose type V1 does not state |
| Story quests and other character quests | Quests 14010 to 14012 and 14031 to 14034 |
| Hangouts | Not named as a surface; V1 lists `Coop` Talk records |
| World quests and world-quest series | Not named |
| Limited events | Quests 40244 to 40247 |
| Daily commissions | Not named |
| Ambient, repeatable and teapot dialogue | Records from several `Talk` families |
| Character profiles, voice lines and character stories | 79 profile records |
| Books, item and equipment text, environment text | Not named |
| Cutscenes and steps without dialogue | Text of cutscene Talk only; nothing viewed |

V1's tranche numbers give its reading order. Which act each quest belongs to, and whether a tranche holds a whole act, is `UNRESOLVED`.

### 5.2 Coverage and acceptance row

One row for each story block (`GEN-B<nnn>`), context set (`GEN-K<nnn>`) or other unit: ID, which implies no order; surface; release; **position**, meaning the preceding block in the player's order with its basis, or `UNRESOLVED_PLACEMENT`; region, prerequisites and event availability; closure; tests with results; source reviewer, date and acceptance state; open gaps; digests of the accepted export, the manifest and the reading copy; disposition as an optional surface; `inventoried`, `accepted`, `admitted`, `read`, `reconciled`; viewing still owed. **This row is where an acceptance is recorded, for both missions.** An existing collection, a release lock or V1's Furina package is not an accepted scope by itself. No rows exist.

## 6. Tests before a scope can be accepted

### 6.1 Two kinds of deliverable

- A **story block** is one connected piece of story with a recoverable beginning and end ([method, Section 4](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_ANALYTICAL_METHOD.md#4-the-story-reading-unit)).
- A **context set** belongs to one person. It holds the occurrences of that person found in the named source classes up to a stated horizon, as whole scenes. It is never described as complete, because lines with an unresolved speaker may be theirs too.

Accepting one says nothing about the other.

**Pairs.** Work on a pair uses one set for each person, with the same release, horizon and classes, or the difference is named. A scene in both is marked and counts once. Shared scenes are never delivered as a set of their own. The player character, or anyone present in most of the game, needs no full set; the work then makes no general claim about that person.

**Horizon.** A *whole bound release* delivers every released occurrence found, and one whose place in the story is unknown or rests on `STORAGE_ORDER` is marked `UNPLACED`. Such a set never goes to a prospective reader of that release. A *stated point in the story* delivers occurrences up to that point. Later ones are counted and withheld, and unplaced ones are withheld and listed.

### 6.2 The tests

The source agent runs every test first. The source reviewer repeats every test from the evidence files. Nobody who will read a block takes part, because the tests expose the text.

| Test | Passes when | Listed gap allowed? |
|---|---|---|
| T1 Membership | Members, entry and exit are listed, with the reason for the boundary. A story block is built from story structure, never from one character's presence | No |
| T2 References | Every container (a stored scene, conversation or readable) that is referred to is present or listed as missing | Not on a path offered for reading |
| T3 Branches | Every choice, condition and next-step field is resolved or listed as unresolved, and record types the tool cannot read are listed. Each alternative is listed once, at the choice where it splits off, as offered or withheld. For a hangout, every ending is reached | Only an unknown condition at the entry of an offered path |
| T4 Duplicates | A scene stored as both `CodexQuest` and `Talk` is counted once, and both places are listed. `GlobalDialog` is divided into its components first | No |
| T5 Order | Every link on an offered path is an explicit link, a tested derived link with no unexplained disagreement, or recorded play for that path. A profile or set of idle lines has no internal order and is marked `UNORDERED`; an unknown order is not `UNORDERED` | No |
| T6 Text | Every eligible line has CHS text | By position, up to a share the source reviewer fixed for the source class before seeing its counts. **None has been fixed, so no text may be missing.** Never at an entry, an exit, a choice or the first line after a choice; for a context set, see below |
| T7 Join | For **each** rule that ties a record to its text or its speaker, random lines are drawn until 60 have been checked against an independent signal, or every line that can be, and every choice is checked as well. The acceptance state gives the number. None is wrong. A drawn line that cannot be checked is recorded, not replaced, and its kind is named as a gap. A rule with no checkable line fails. After an error the rule is corrected, not only the line, and new lines are drawn | Only kinds of line that cannot be checked |
| T8 Speakers | Every line has an identity state. A speaker whom the game presents as hidden, compound or generic is a valid result | Yes |
| T9 Release | Every member is `OBSERVED_REACHABLE` or `RELEASED_BY_NOTICE`. A notice covers only the quest, event or character it opens, in that region, by the date of observation, and stored data tie the member to it. "Version 7.2 is live" is not such a notice | No. Other members are withheld and counted |
| T10 Without dialogue | Cutscene, timed and gameplay steps are listed in place. A step is a missing container if its text, choices or conditions were not extracted, or if the tool cannot tell whether it has any. Picture or sound not yet viewed or heard is a viewing obligation, and no claim rests on it. If stored data show that such a step carries a consequence, the state names it as an open gap. A step with no extracted text cannot be the entry or exit of a story block until it is viewed | Picture and sound only, within these limits |
| T11 Reproduction | A second export from the same files gives the same digest, and ten lines chosen by the tester trace back to their records | No |

**Independent signal.** A check is independent only if it would disagree when the tie is wrong. A voice file's own name, a quest record that carries the speaker, a language held natively that can be compared with the mirror's copy, or recorded play can serve. The same key on both sides cannot. A tie of text by stored key, inside the client's own files, needs only its key and table named, and a speaker read from a stored field in the client's own record needs only that field named. Neither excuses a speaker that was computed. If any part of the tie comes from a mirror, T7 applies in full. Sixty clean lines still leave room for roughly one wrong tie in twenty, so a claim that rests on a single line checks that line itself.

**Context sets.** T1, T2, T3 and T5 apply inside each container. A container that fails one of them is withheld from the set, listed with the reason and the number of the person's lines it holds, and is not quoted or used as evidence. The set can still be accepted with that gap named. Withholding does not cure a failed T6 or T7. A container with a text gap at an entry, an exit, a choice or the first line after a choice is delivered with the gap marked and supports no claim. Its missing lines count towards the share in T6, and so do those of a withheld container. Only stored lines count towards the share. A step that was not extracted is counted as a missing container instead. A set must also pass:

| Test | Passes when |
|---|---|
| C1 Classes | Every surface in Section 5.1 is `SEARCHED`; `SEARCHED_IN_PART`, with the number of containers whose text is missing; `ABSENT`; or `NOT_EXTRACTED`. The keys and labels searched are listed. For each class the acceptance state gives the lines found, delivered and unresolved, and how many delivered lines lie in containers that support no claim |
| C2 Uncertain lines | A line that some evidence ties to the person without settling it is delivered as a candidate |
| C3 Context | Scenes arrive whole, with the other speakers' lines |
| C4 Mentions | Mentions, and scenes where the person is present but silent, are listed separately |
| C5 Horizon | The rule in Section 6.1 was applied |

A match rate is not used without its eligible count.

### 6.3 Boundary, closure and manifest

The source agent proposes a block's boundary from stored structure. The source reviewer confirms it, sets the weight of each gap with a reason, and decides closure. What the two saw of the text is recorded. It is not a reading and yields no finding.

| State | Meaning |
|---|---|
| `CLOSED` | Every member is resolved |
| `CLOSED_WITH_PERIPHERAL_GAPS` | Every gap is named and judged peripheral. The gaps are repeated in the reading |
| `NOT_CLOSED` | At least one gap is load-bearing: it carries the entry, the exit or the consequence of a choice, or nobody has seen what it contains. The block is not admitted |

- A gap is weighed from the block's own members, not from a message, profile or other optional text, and not from the fact that the text reads smoothly.
- "Seen" means seen in another official language of the same release or in recorded play. The rule concerns text, branches and members. An unknown condition at the entry is a named gap and not load-bearing, as long as the reading claims nothing about when or why the block becomes available.
- A withheld route, meaning a branch that is not offered for reading, is a gap. If its text, a target or a condition is missing, the block is `NOT_CLOSED`, unless stored links show that the route leaves and never rejoins.

**Manifest.** The fields of Section 5.2, plus members by stored key, the places where each is used, stored links with their basis, conditions, choices with every target, speaker status, provenance, duplicates, exclusions, and gaps with their weight. It contains no plot description. A stored title or key that reveals the story is replaced with a neutral alias.

### 6.4 Reading copy

For an accepted block the source agent also prepares a reading copy, outside Git: the CHS text in play order with every option, one file for each segment between stopping points, speakers named as the game shows them, each gap and withheld route marked in place, and no key or title that reveals the story. The source reviewer sets the stopping points at stored boundaries and compares the copy with the accepted block: every line, option, withheld route and marked gap is there, in the same order. Its digest is recorded in Section 5.2. How it is released is settled in the [architecture, Section 5](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#5-who-reads-who-reviews-who-may-know).

## 7. Open gaps and source tasks

This list ranks work and authorizes none of it, including preparation. An analysis agent that finds a request here does not open the text itself. The owner's instruction for a task says whether official release notices may be looked up. Without that, `GEN-6` and `GEN-8` use only notices already held, and may fail.

A gap closes for a named scope, when the source reviewer has repeated the test from the evidence files. A success reported by the source agent is `REPORTED_PASS` and closes nothing. No task passes when every result is `UNKNOWN`.

| Task | Export expected | Passes when | Until it passes, or if it fails |
|---|---|---|---|
| `GEN-0` Bind the release | Everything `BOUND` requires (Section 4.1) | The source reviewer recomputed the hashes and digest, and they match | 7.2.0 stays `REPORTED`. It cannot be cited, and no scope of it is accepted |
| `GEN-1` Regression against Furina V1 | For each position V1 names, and each position inside a range it cites: the 7.0.0 text and placement from V1's evidence package, and the later release's result | Each is reported as same, changed, moved or absent, and all of them are accounted for with a cause, or with `UNKNOWN` and the reason; not all are `UNKNOWN` | Furina V1 is unaffected. A difference that points to an extraction error blocks every scope that uses the same rule or source class until it is explained. A difference of unknown cause is a named gap for the scopes that contain it. If V1's evidence package cannot be recovered, the task is `NOT_RUN` and blocks no scope, because each scope passes its own tests. It can then show only whether a position still exists |
| `GEN-2` Predecessor | The fingerprint of `GENSHIN:26df1dfbdf05` | The snapshot is recoverable and its hashes match | 7.2.0 is a first lock without a predecessor. `GEN-1` then depends on V1's evidence package alone |
| `GEN-3` Denominator | First the list of source classes, without counts. After the source reviewer has fixed the share for T6: records by class, total, excluded by reason, eligible, matched. A record whose text key finds nothing is unmatched and is never excluded as empty | 85,327 is stated as a share of the eligible inventory of each class, and the unmatched records are exported as a list | The figure is not quoted as coverage, and nothing is claimed to be absent |
| `GEN-4` Ties between dialogue and text | Every rule that ties a dialogue record to its text, with its provenance, and the rows whose tie needs the mirror | They pass T7 against a native signal, such as a voice or quest record | Those rows help to find material and prove nothing about wording or placement |
| `GEN-5` Speaker roles | Speaker rows divided by provenance | Hybrid roles are separated from native ones, and each rule that yields one passes T7. A role whose rule fails stays `AMBIGUOUS` | Hybrid roles prove nothing about who spoke. They enter a context set only as uncertain candidates (C2) |
| `GEN-6` One whole act | The complete member list, with all speakers, of the earliest Archon Quest act in order of play that the data can supply; every choice, condition and next-step field with its target, and the record types the tool cannot read; the steps without dialogue; with, for each member, the recorded play or the notice that opens that quest or event, and the stored data that tie the member to it. Once the act is `ACCEPTED`, the reading copy of Section 6.4 follows under the same instruction | It passes T1 to T5, T9 and T10, and Furina's presence was not used to select members. Any earlier act that could not be supplied is named with the reason | That act is not offered. Later blocks bring the same export with their proposal |
| `GEN-7` Aggregate container | The rule that divides `Quest/GlobalDialog.json` into its components | It is never treated as one scene, and its overlaps with `Talk` are resolved | T4 fails for any scope that uses it |
| `GEN-8` One context set | For a person and a horizon named by the owner: the set, with the evidence for C1 to C5 and, for each container, for T1 to T5, T9 and T10 | The set passes, with withheld containers listed | No study of that person at that horizon is proposed |

Every task goes from the source agent to the source reviewer, who for `GEN-5` also records the decision in Section 9. For an offered scope, T6 rests on `GEN-3`, T7 on `GEN-4` and `GEN-5`, and T8 on `GEN-5`; T11 is the reviewer's own export. `GEN-6` and `GEN-8` do not depend on each other, and the owner may ask for either first.

`GEN-0` comes first. `GEN-1` comes early because V1 names exact positions whose 7.0.0 text should be recoverable from its evidence package. That text is not in this repository. V1 writes out 50 dialogue and 14 profile locators, many shortened with `...`, and also cites ranges with "through". The [locator index](../06%20Evidence%20and%20Indexes/GENSHIN_FURINA_LOCATOR_INDEX.md) omits two of the 50, which stand in `TR06` (`4024/6/100/0`) and in the monograph (`4022/0/14/0`). The list is therefore built from the whole V1 corpus.

## 8. Locators

V1's locators are described as found and are not rewritten.

| Form | Shape | Open question |
|---|---|---|
| Dialogue | `hoyo://GENSHIN/7.0.0/dialogue/<quest>/<n>/<n>/<n>` | What the three numbers mean, and whether counting starts at zero |
| Profile | `hoyo://GENSHIN/7.0.0/profile/GENSHIN:AVATAR:<avatar>/<id>/voice_line` or `/character_story` | Whether `<id>` is stable between versions |
| Profile variant, used once, in the public and private self ledger | `hoyo://GENSHIN/7.0.0/profile/voice-atlas/<id>/voice_line` | Whether it names the same record as the profile form, in which V1 cites the same number, 89032 |

A series locator names the witness alias, source class, container, line position and language. Its grammar is fixed when the first release is `BOUND` and the source agent has explained the numbers. Until then none is issued.

## 9. Identity

A stored speaker key, a displayed name, a profile entry, a playable version, an outfit and a person are different things. They are joined only on evidence.

| Case to expect | Rule |
|---|---|
| The player character (the Traveler) | Type `PLAYER_CHARACTER`. Lines the player picks, lines the character always says and lines others report are recorded separately ([contract, Section 3](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md#3-the-traveler-and-paimon)) |
| Paimon | Own identity row. A line spoken for the player character is recorded as Paimon's speech |
| A name chosen by the player | `TEMPLATE_SLOT` |
| Minor speakers with the same displayed name | `GENERIC` or `AMBIGUOUS` until a stored key separates them |
| Several speakers on one line | `COMPOUND` |
| A speaker whose name the game conceals | `HIDDEN`. The later identification is a new row with its own `disclosed_at` |
| A profile entry and a speaker in a quest | Joined only by stored evidence, not by the shared name |
| A speaker role that depends on the mirror | Never better than `AMBIGUOUS` until it has passed T7 |

**Identity row.** Stored key; displayed label in each language; source class and witness; candidates; identity state; evidence and its provenance; type (`PERSON`, `PLAYER_CHARACTER`, `ROLE_OR_GROUP`, `SYSTEM`); variant, frame or form where the source shows one; `disclosed_at`; who decided and when. A changed decision adds a row.

**No identity has been decided at series level.** Furina V1 uses the profile key `GENSHIN:AVATAR:10000089` for Furina inside its own boundary.

## 10. Intake and change

**Intake row**, one for each source event, written by the integrator or the source agent. An analysis agent that is handed an extraction records it as `REPORTED` and does not open its text. Fields: date; source; state; relevance for each scope (`PRIMARY`, `SECONDARY`, `CROSS_GROUP`, `INCIDENTAL`, `NONE` or `UNRESOLVED`); impact (`I0 RECORD_ONLY`, `I1 CHARACTERIZATION_INCREMENT`, `I2 INTERPRETIVE_REFINEMENT`, `I3 STATE_CHANGING`, or `DEFERRED_PENDING_FOUNDATION` where no accepted analysis exists to be affected); next step.

| Recorded | Source event | State | Series missions | Furina V1 | Next step |
|---|---|---|---|---|---|
| 2026-12-31 | The source agent reports an extraction of game version 7.2.0 | `REPORTED` | Relevance `UNRESOLVED`; impact `DEFERRED_PENDING_FOUNDATION`. Not an update: no series source exists to compare it with | Relevance and impact `UNRESOLVED` until `GEN-1` | `GEN-0`, then `GEN-1` |

**Change row**, one for each source unit that differs between two bound releases: old and new identity; hash of the raw record and of the normalized text; order digest; locators; cause (`GAME_CHANGE`, `EXTRACTION_CHANGE`, `BOTH`, `UNKNOWN`); result (`UNCHANGED`, `TEXT_CHANGED`, `ORDER_CHANGED`, `ADDED`, `REMOVED`, `UNRESOLVED`); claims to retest. A difference in bytes alone is not a change of text. No rows exist.

## 11. Viewing and listening still owed

Row: ID; block and position; channel (`STILL`, `MACHINE_AUDIO`, `LISTENING`, `RUNTIME`); question; the claim that waits for it; state. No rows exist. A later voice link or file does not change V1's `NOT_READY` for performance without inspection.

## 12. History

| Date | Change |
|---|---|
| 2026-12-31 | Register created. Nothing bound, accepted or admitted at series level |
