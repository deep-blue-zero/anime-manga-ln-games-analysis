---
title: Game Source Intake Contract
artifact_id: GAME_SOURCE_INTAKE_CONTRACT
artifact_type: game_source_intake_specification
version: "1.0"
status: canonical
generation: V1
scope: "acceptance of externally produced game extractions as evidence for analytical projects"
adoption: opt_in
created: 2026-12-31
last_updated: 2026-12-31
maintainer: Claude + user
source_boundary: "Evidence-handover specification only; no series findings or primary-source evidence"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Game Source Intake Contract

## 1. Purpose and limits

Game projects increasingly work from extractions made elsewhere: by another agent, in another workspace, sometimes with parts supplied by a mirror repository. The shared rules say how to cite extracted data. They do not say when an outside extraction is good enough to use. This contract fills that gap: what the handover carries, which tests decide whether a named part of it may be used, and who decides.

It specializes the [handoff contract](MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) for game evidence and relies on the [generic game method](../analytical-methods/GENERIC_GAME_ANALYTICAL_METHOD.md) for how extracted data is read. A project adopts it by naming it in its source register, and a stricter register governs.

It is not an extraction pipeline or a data schema. A producer keeps its native formats and supplies a short note mapping its fields to the names below. Identity decisions, chronology, disclosure rules, choice of reading unit and narrative importance stay with each project. Everything supplied for Git consists of identifiers, counts, digests and states.

**Terms.** A *container* is one native scene, message thread or profile. A *wrapper* is a quest or menu entry that uses it. A *member* is a container included in a block. A *join* connects a record to its text or speaker. A *mirror* is someone else's published copy of the game's data. A *digest* is a hash that identifies a list or file. The *anchor* is the language whose wording governs. The *evidence plane* is the private store outside Git. The *horizon* is how far a deliverable reaches: either a whole release or a stated point in the story.

## 2. Acceptance states

| State | Set by | Requires | Allows |
|---|---|---|---|
| `REPORTED` | Producer | A statement | Planning only |
| `BOUND` | Producer | A complete release header (Section 3) with hashes | Citing the release's identity. It does not meet a project's requirement for an independently verified source |
| `PRODUCER_TESTED` | Producer | A layer table and the tests of Section 7, run by the producer on a named scope | Offering that scope for review |
| `ACCEPTED` | A reviewer named by the project, who did not produce the extraction and will not read the scope prospectively | From the evidence files, not the producer's report: hashes recomputed, tests repeated, a fresh sample drawn | Entry in the project's source register |
| `ADMITTED` | Owner only | `ACCEPTED`, an OPEN lock, and an owner instruction that names this scope. Neither an accepted source nor an OPEN lock is that instruction | The reading that instruction names |

From `PRODUCER_TESTED` on, a state always names the release, the scope and any open gaps: "release R, block X, text and order, `ACCEPTED` with gaps G1 and G2". A withheld route or member, an unplaced container and a class not extracted are open gaps. The state does not carry over to another release. If a test later fails, the state is withdrawn for that scope, a gap row records why, and the project lists every reading and claim that used it. Only `ACCEPTED` can move a project's `SOURCE_CURRENT`, and only for that scope. `ACCEPTED` here concerns evidence; it approves no interpretation.

## 3. Release header

One per extraction release.

| Field | Content |
|---|---|
| `release_id`, `witness_alias` | Stable names. An alias never changes its target |
| `game`, `region`, `platform`, `channel` | `channel` is `LIVE`, `TEST` or `UNKNOWN` |
| `client_version`, `resource_version` | Both, or `UNKNOWN`. A resource or file-system number alone does not identify a version |
| `upstream` | For each layer taken from a mirror: repository, revision and the game version it represents, or `NONE` |
| `observed_on` | Date the client or mirror was observed |
| `tool_version`, `normalizer_version` | A changed tool produces a new extraction release |
| `member_set_digest`, `file_hashes` | Digest of the sorted member identifiers, and the file hashes, with the hash algorithm and list format |
| `languages`, `anchor` | Named individually. The producer proposes an anchor and the project chooses it; a match rate is not a reason |
| `receipt_ref` | Opaque identifier of the private validation receipt |
| `predecessor` | An alias that was itself `BOUND`, or `NONE_BOUND`. Without a bound predecessor the release is a first lock, not a delta |

No scope can be `ACCEPTED` while the channel, the client version or, for a mirrored layer, the upstream game version is `UNKNOWN`. A project that works from a mirror alone reads "client version" as the game version that mirror states it represents, and says that the mirror is the source of that version. A version number does not show that the build was live, so `channel` needs its own basis. A mirror from a different game version is a separate witness and does not fill this release's text.

## 4. Provenance by layer

Text, joins, speakers, order and release status can each come from a different place. Record provenance for each source class and layer: `structure`, `text[language]`, `text_join`, `speaker`, `order`, `release`. From strongest to weakest:

| Provenance | Meaning | Can support |
|---|---|---|
| `NATIVE` | Read from the client's own files | Claims at that layer |
| `DERIVED` | Computed by a stated rule from a named source, and never stronger than that source | The same, once the rule passes its test |
| `MIRROR_PINNED` | Taken from an upstream repository at a fixed revision | The same, once the project accepts that mirror. Wording that a claim depends on is still checked against native data or the rendered game, or carries a `mirror anchor` qualifier, which says that the wording was not checked |
| `HYBRID` | Native on one side and mirror on the other | Only blocks that pass T7 |
| `INFERRED` | Guessed from names, proximity or a model | Retrieval leads only |
| `NONE` | Not available | Nothing; list it as a gap |

**A claim takes the weakest provenance among the layers it uses.** A wrong join is worse than outdated text: outdated text misquotes a line, while a wrong join puts a fluent line in the wrong scene or mouth and nothing looks broken. Agreement of hashes or line counts between two witnesses does not merge their provenance. The producer states whether a compared hash covers the text or only its key.

## 5. Order, release, identity and voice

**Order basis**, recorded for each link between units:

| Value | Meaning | Can support |
|---|---|---|
| `EXPLICIT_GRAPH` | Stored pointers to the next unit | Order of play |
| `EXPLICIT_SEQUENCE` | A stored number or list position inside one container, shown to control play because it matches stored pointers or recorded play in a named sample of the same source class | Order of play inside that container |
| `DERIVED_GRAPH` | Links computed from stored fields and tested against stored pointers or recorded play in the same source class | Order of play where tested |
| `RUNTIME_OBSERVED` | Seen in recorded play | That one path |
| `STORAGE_ORDER` | Any other file, bundle, rank, row, index or list position | Retrieval only |
| `UNKNOWN` | No basis | Nothing |

For `EXPLICIT_SEQUENCE` and `DERIVED_GRAPH`, list the number tested and every disagreement. These values describe the kind of link. The `order` layer says whether it was read from the client or a mirror. None of them establishes story-world chronology.

**Release status**, always with its basis: `OBSERVED_REACHABLE`, `RELEASED_BY_NOTICE`, `UNRELEASED`, `TEST`, `CUT_OR_UNUSED` or `UNRESOLVED`. Presence in the data gives `UNRESOLVED`, even in a live client, which can hold scenes not yet open to players. In a `TEST` release every member is `TEST`. `OBSERVED_REACHABLE` means that recorded play in this region and version shows the member itself, or shows its option on offer or its group being entered, and stored links lead from that point to the member with no disabled, test or later-release mark on the way. Reuse is a separate field, `reuse_of`, because reused material may also be released.

**Identity:** the stored key, the displayed label, the candidates, and one of `RESOLVED`, `AMBIGUOUS`, `COMPOUND`, `GENERIC`, `HIDDEN`, `TEMPLATE_SLOT` or `UNBOUND`. `RESOLVED` names the evidence used. A matching label is not enough.

**Voice:** `NO_LINK`, `LINK_ONLY`, `PAYLOAD_PRESENT`, `LANGUAGE_OR_SHARING_UNRESOLVED` or `DISPATCH_RESOLVED`. Only an inspection lane that can hear the recording may add `LISTENED`. A playback flag that is off does not prove silence.

## 6. Association of text with scenes

A match rate means nothing without its denominator. Report for each source class:

- `total_records`; `excluded` by reason (empty, system, placeholder, test); and `eligible`, which is the difference. A record whose text key finds nothing is unmatched, never `empty`;
- `matched[language]` against `eligible`, and `matched_all_languages` as a counted intersection;
- `fully_matched_containers[language]`: scenes in which every eligible line is matched, with the distribution of misses;
- `unmatched_ids` and `excluded_ids`, exported as files with digests;
- `join_check`: size, sampling rule, the independent signal used and errors found.

A check is independent only if it would disagree when the join is wrong. Examples are a second stored field that carries the speaker or the text, a language held natively that can be compared with the mirror's copy of the same line, a voice file's own name, or recorded play. Finding the same key on both sides, or running the join twice, is not independent.

A corpus-wide rate never stands in for a block's own test. Matching counts do not prove correct wording, and a missing row does not prove that an event did not happen.

## 7. Two kinds of deliverable

| Kind | Content | Used for |
|---|---|---|
| `STORY_BLOCK` | One connected causal block, with recoverable entry and exit | Story readings |
| `CONTEXT_SET` | Every occurrence found of one identity in the named source classes and within a stated horizon, delivered as whole containers. Work on a pair uses one set for each person, never a set of their shared scenes alone. Both sets use the same release, horizon and classes, or the difference is named, and a scene in both counts once. The player character, or anyone present in most of the game, needs no full set; the work then makes no general claim about that person | Character and relationship work |

Accepting one says nothing about the other, and a `CONTEXT_SET` never fills a hole in a `STORY_BLOCK`.

Each manifest gives: block ID and kind; release; members with their containers and wrappers; entry and exit; the basis of each link; choices with every target; conditions and unlocks; the layer table for this block; speakers with status; release status with basis; missing members; steps without dialogue; voice states; and an output digest. It contains no plot description, and it replaces a stored key or title that reveals the story with a neutral alias; the key stays in the evidence plane.

A *path offered for reading* is one complete route from entry to exit. The manifest lists each alternative once, at the choice where it splits off, not every combination. Each is offered or withheld, and message threads follow the same rule.

### 7.1 Tests

The producer runs every test first, and the reviewer then repeats them; "the tester" below is whichever of the two is running it. For a `CONTEXT_SET`, T1, T2, T3 and T5 apply inside each container. A container with no internal order, such as a profile or a set of idle lines, is marked `UNORDERED` and skips entry, exit and T5. Unknown order is not `UNORDERED`. In a `CONTEXT_SET`, a container that fails T1, T2, T3 or T5 is withheld whole, listed with the reason and the number of lines it holds for this identity, and not used as evidence. The set can still be accepted with that gap named. Withholding a container does not cure a failed T6 or T7. The missing lines of a withheld container still count towards the T6 share.

| Test | Passes when | Listed gap allowed? |
|---|---|---|
| T1 Membership | Members, entry and exit are explicit, with the reason for the boundary | No |
| T2 References | Every referenced container is present or listed missing | Not on a path offered for reading |
| T3 Branches | In the stored records, the number of choice, condition and next-step fields equals the number resolved plus the number listed as unresolved. Record types the tool cannot read are listed. Every condition is given; an unknown one may stand only at the entry of an offered path and is named as a gap. Every unreachable node has a reason | Not on a path offered for reading, except an unknown condition at its entry |
| T4 Duplicates | Each source record is counted once, and every place that uses it is listed | No |
| T5 Order | Every link on a path offered for reading is `EXPLICIT_GRAPH`, `EXPLICIT_SEQUENCE` inside one container, a tested `DERIVED_GRAPH` with no unexplained disagreement, or `RUNTIME_OBSERVED` for the path recorded | No |
| T6 Text | Every eligible line has text in the anchor language | Yes, by exact position, up to a share the project fixed for each source class before the block was offered, or none if it fixed no share; none at an entry, an exit, a choice or the first line after a choice. In a `CONTEXT_SET`, a container with a gap at one of those places is delivered with the gap marked and supports no claim. Its missing lines count towards the share, and the state gives, for each class, how many delivered lines lie in such containers. Only stored lines count towards the share. A step that was not extracted is counted as a missing container instead. |
| T7 Join | The join rule and its provenance are stated. For each join rule used, the tester draws at least 60 lines at random, or all if there are fewer, adds every choice, and checks each line's text and speaker independently (Section 6). None is wrong. A drawn line that cannot be checked is recorded, not replaced, and that kind of line is named as a gap. Drawing continues until 60 lines have been checked, or every line that can be, and the state gives the number. A rule with no line that can be checked counts as `INFERRED` and fails. After an error the rule is corrected, not just the line, and new lines are drawn. A join by a stored text key, into a text table from the same client or the same mirror revision, needs only its key and table named. This applies to text and speaker separately: a stored text key does not excuse a computed speaker, while a speaker read from a stored field in the line's own record needs only that field named | Only kinds of line that cannot be checked |
| T8 Speakers | Every line has an identity status | Yes; `AMBIGUOUS` and `HIDDEN` are valid results |
| T9 Release | Every member is `OBSERVED_REACHABLE` or `RELEASED_BY_NOTICE`. A notice for a quest, chapter, event or character covers only what it opens in this region on or before `observed_on`, and only members that stored data tie to it. Story members must also be reachable from the entry. Any other member is withheld and counted | No |
| T10 Without dialogue | Cutscene, timeline and gameplay steps are listed in place. A step is a missing container under T2 if its text, choices or conditions were not extracted, or if the tool cannot tell whether it has any. Picture or sound not yet viewed or heard is a viewing obligation, and no claim rests on it. If stored data show that such a step carries a consequence, the state names it as an open gap. A step with no extracted text cannot be the entry or exit of a `STORY_BLOCK` until it is viewed | Picture and sound only, within these limits |
| T11 Reproduction | The tester exports the block again from the same stored files and gets the same digest. Ten lines the tester chooses, or all if there are fewer, trace back to the records named in the layer table, including a choice if the block has one | No |

A `CONTEXT_SET` must also pass:

| Test | Passes when |
|---|---|
| C1 Class coverage | Every class on the project's own list is marked `SEARCHED`, `ABSENT` or `NOT_EXTRACTED`, and the manifest lists the keys, labels and forms searched for. The acceptance state gives, for each class searched, the lines found, the lines delivered and the lines whose speaker is still unresolved, and names the classes not extracted |
| C2 Uncertain occurrences | A line that evidence links to this identity without settling it is delivered as a candidate, whatever its status. Other unresolved lines are counted under C1, not delivered |
| C3 Context | Containers arrive whole, including other speakers' lines |
| C4 Mentions | Mentions, and scenes where the character is present but silent, are listed separately |
| C5 Horizon | The project chooses the horizon and the manifest states it. For a whole release, every released occurrence is delivered unless its container is withheld under this section. A container whose place in the story rests on `STORAGE_ORDER` or `UNKNOWN` is marked `UNPLACED` and supports no claim about change over time. Such a set never goes to a prospective reader of that release. For a point in the story, an unplaced container is withheld and listed, and later occurrences are counted but withheld |

Sixty checked lines without an error still leave room for roughly one wrong join in twenty at the usual confidence level. A claim that rests on a single line therefore checks that line itself.

### 7.2 What a prospective reader receives

The tests expose the text, so nobody who will read the block prospectively runs them.

For an `ACCEPTED` story block the producer also prepares a *reading copy*, outside Git: the anchor text in order of play, with each offered option under its choice and condition, steps without dialogue in place, speakers named as the game shows them, a neutral locator for each line, and no key or title that reveals the story. Each gap is marked where it occurs, and a withheld route at the choice where it splits off. The copy is generated from the accepted export. The reviewer checks it against that export and records its digest.

Nothing is released until the block is `ADMITTED`. Someone other than the reader sets the stopping points under the project's method. The next part is released only after the reader has frozen the account of the last one.

The prospective reader receives those parts and the layer table, and the member list only after the last part, to complete the coverage record. Until then the manifest stays in the evidence plane, and Git holds only its digest and the state. The reader never receives the reviewer's notes or the contents of withheld routes.

A prospective reader of a `CONTEXT_SET` receives only a set that ends at a point in the story: its containers, the layer table and the position of each gap, but not the C5 lists. For containers withheld as unplaced, the reader is told only that there were some.

## 8. Changes, gaps and rejection

Changes between releases follow generic game method Section 5 and the project's own delta row. State whether the game, the extraction or both changed. A byte difference alone is not a text change, and an unchanged source in a new release is not new corroboration.

A gap row gives its ID, what it blocks, the exact diagnostic, the pass criterion and the next owner.

Reject the whole release if it points an alias at changed bytes, describes a mirror as native, or puts scripts, local paths or credentials in anything meant for Git. Otherwise return only the affected scope for repair if it names no anchor language, mixes source classes in one count, gives a rate without its eligible count, reports unmatched rows without exporting them, or presents `STORAGE_ORDER` as narrative order.

## Changelog

### v1.0 - 2026-12-31 - Initial contract

Defines the acceptance states, provenance by layer, order and release bases, reporting of text association, and separate completeness tests for story blocks and character context sets. Each project declares its own adoption. This document accepts and admits no source.
