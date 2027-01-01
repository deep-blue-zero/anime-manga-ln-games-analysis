---
title: "Arknights: Endfield, source and intake register"
artifact_id: END_SOURCE_AND_INTAKE
artifact_type: source_lock_coverage_and_intake_register
series: arknights-endfield
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Source state, tests, coverage, intake and channel queue"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/arknights-endfield/END_SOURCE_AND_INTAKE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Arknights: Endfield, source and intake register

This register records what source exists, how far it can be trusted, what has been accepted and what is missing. Scripts, exports, media, receipts and storage locations stay outside Git.

## 1. Source state

**Highest state reached: `REPORTED`.** Nothing is bound, tested, accepted or admitted.

The figures below are a source agent's report of one extraction. They were not verified here, no exported file was seen, and they describe the extraction, not the game.

| Reported item | Value | What is missing |
|---|---|---|
| Snapshot date | 2026-12-22 | Whether it dates the client, the download or the export |
| Snapshot label | VFS 26781849 | Client version, region, platform and channel. The number is taken here to be a resource number, which END-1 must confirm. It does not identify a client version |
| Dialogue records | 29,670 | Division by source class; excluded rows and rows without text |
| Indexed scenes | 3,655 | What the index counts as a scene |
| Indexed operators | 35 | What qualifies a record for the index. It is not a list of participants |
| Languages | Three | Their names and the anchor |
| Social (SNS) and private messages | Branching; no count given | Which thread types exist; participants, options, unlock conditions |
| Joins | Reported as validated for the declared dataset | Which joins, over how many rows, with how many failures |
| Mission order | Not established | Links between missions and their basis |
| Identity of non-player characters | Not established | A list of speaker keys with status |
| Release status | Not given | Which members are open to players, and on what evidence |
| Voice | Not given | Whether recordings are linked at all |

**Reserved alias.** `END-20261222-VFS26781849` names this extraction. It is not yet bound to a fingerprint. Once bound, an alias never changes its target, and a changed extraction receives a new one.

<a id="terms"></a>

## 2. Terms

The register may adopt the shared Game Source Intake Contract once that contract is on `main`; until then the register's own terms govern.

| Acceptance state | Set by | What it allows |
|---|---|---|
| `REPORTED` | Source agent | Planning |
| `BOUND` | Source agent, with a complete release header | Citing the release identity. Not an independent check |
| `PRODUCER_TESTED` | Source agent, after running the tests of section 4 on a named scope | Offering that scope for review. Not an independent check |
| `ACCEPTED` | The **source reviewer**: named by this project, did not produce the extraction, will not read the scope prospectively, works from the evidence files | Entry here. Only this moves `source_current`, for that scope alone |
| `ADMITTED` | Owner, by an instruction naming the scope | The reading or study that instruction names. An accepted source and an OPEN lock are both needed, and neither is that instruction |

A state is written with release, scope and open gaps: "alias A, block `END-MBnnn`, text and order, `ACCEPTED` with gaps G1 and G2". It does not carry over to another release. If a test later fails, the state is withdrawn for that scope, a gap row says why, and every reading and claim that used it is listed.

**Release header.** Alias; region, platform and channel (`LIVE`, `TEST` or `UNKNOWN`) with its basis; client and resource versions; origin and game version of any layer not read from the client; observation date; tool versions; digests with their algorithm; languages; private receipt reference; predecessor, or `NONE_BOUND`. No scope is accepted while client version or channel is `UNKNOWN`.

**Provenance** is recorded apart for structure, text in each language, text join, speaker, order and release: `NATIVE`; `DERIVED` by a stated rule that has passed its test; `INFERRED`, a lead only; `NONE`. A claim takes the weakest among the layers it uses. If a delivery contains a copied layer, this list is extended before that layer is tested.

**Independent check.** A check counts only if it would disagree when the join is wrong: a second stored field that carries the speaker or the text, a voice file's own name, or recorded play. The same key on both sides, or a repeated run, is not independent.

**Order basis**, for each link between units:

| Value | Meaning | Supports |
|---|---|---|
| `EXPLICIT_GRAPH` | A stored pointer to the next unit | Order of play |
| `EXPLICIT_SEQUENCE` | A stored position inside one container, shown to control play by a match with pointers or recorded play in a named sample of that source class | Order of play inside that container |
| `DERIVED_GRAPH` | Computed from stored fields and tested against pointers or recorded play, with every disagreement listed | Order of play where tested |
| `RUNTIME_OBSERVED` | Seen in recorded play | That one path |
| `TEXT_EVIDENCE` | The text itself shows the link | A stated relation, never order of play |
| `STORAGE_ORDER` | Any other file, row, index, sort or list position | Retrieval only |
| `UNKNOWN` | No basis | Nothing |

None of them permits a reading or proves story-world time.

**Release status**, always with its basis: `OBSERVED_REACHABLE`, `RELEASED_BY_NOTICE`, `UNRELEASED`, `TEST`, `CUT_OR_UNUSED` or `UNRESOLVED`. Presence in the data gives `UNRESOLVED`, because a live client can hold scenes and messages not yet open to players. `OBSERVED_REACHABLE` means that recorded play in this region and version shows the member itself, or shows its option on offer or its group being entered, and stored links lead from that point to the member with no disabled, test or later-release mark on the way.

**Other material.** Official profiles, trailers and web pages support titles, release dates and notices only, until they are admitted as a class of their own. A voice link or file shows that a recording exists. Only a participant who heard it may write `LISTENED`.

## 3. Open source tasks

| Task | Export expected | Passes when | If it fails |
|---|---|---|---|
| **END-1 Bind the release** | Release header with hashes | The reviewer recomputes the hashes, and VFS 26781849 maps to one client version, region and channel | Nothing can be accepted. If the channel is `TEST`, all of it is quarantined |
| **END-2 Joins** | First the list of source classes, without counts. After the source reviewer has fixed the permitted share of missing text for each class: the join report by class, with rules, eligible and excluded rows, lines with and without text in each language, independent signal, failures | Totals reconcile with 29,670, a record whose key finds no text counts as unmatched and never as empty, and each rule has passed the join test in section 4 | Joins by that rule are `INFERRED` |
| **END-3 Mission order and branches** | Links between mission nodes with basis; every choice, condition, response and rejoin; every scene, readable, message or step without dialogue that a node refers to; the record types the tool cannot read | The share of main-path links is given by basis; explicit links contain no unexplained cycle; the count of choice, condition and next-step fields equals resolved plus unresolved; every reference is present or listed missing | No mission block is offered from the affected sequence |
| **END-4 Identity** | Speaker keys with status | Every key is accounted for against the 35 indexed operators, non-player characters, system speakers and unresolved speakers | Context sets are blocked. A story block may proceed with typed unknown speakers |
| **END-5 Threads** | Thread graph: type as stored, participants, options, targets, unlock condition, arrival | Every option resolves to a reply or a stated end | A thread that fails only on its trigger is listed as undated. A thread with an unresolved option is `NOT_CLOSED` |
| **END-6 Bridges** | Mission and thread pairs with the key that joins them | Every pair cites a stored key. No pair rests on similar names or topics | The pair is removed |
| **END-7 Release status** | For one proposed scope, each member with its release evidence | Every member is `OBSERVED_REACHABLE` as defined in this file, or cites a notice that opens that mission, chapter, event, thread or character in this region by the observation date, and stored data tie the member to it. "Version X is live" is not such a notice | The members stay `UNRESOLVED` and are withheld |

The source agent owns every task. Its own result is `REPORTED_PASS` and closes nothing. A task passes, and a gap closes, when the source reviewer has repeated the test for a named scope; for END-4 this is the identity reviewer, who also records the decision in the crosswalk. No task passes when every result is `UNKNOWN`: such rows are counted, named and keep the stated limit. A failed task blocks only what its row says. The owner's instruction for the release task says whether official release notices may be looked up. Without that, only notices already held are used, and the task may fail.

END-6 covers `UNLOCK` and `REQUIRED` bridges. A `TEXT_REFERENCE` bridge is found by reading, so a reader proposes it and the reviewer checks it.

<a id="tests"></a>

## 4. Completeness tests

Passing one kind of test says nothing about another, and a context set never fills a hole in a story block.

### Story blocks

| Test | Passes when | Listed gap allowed? |
|---|---|---|
| Members | Every member is listed, with entry, exits and the reason for the boundary. A thread's members are all its messages, options and ends | No |
| References | Every scene, readable or message a member refers to is present or listed missing | Not on an offered path |
| Branches | In the stored records, choice, condition and next-step fields equal those resolved plus those listed as unresolved. Record types the tool cannot read are listed. Each alternative is listed once, at the choice where it splits off, as offered or withheld | Only an unknown condition at the entry of an offered path, such as a thread's trigger |
| Order | Every link on an offered path is `EXPLICIT_GRAPH`, `EXPLICIT_SEQUENCE` inside one container, a tested `DERIVED_GRAPH` with no unexplained disagreement, or `RUNTIME_OBSERVED` for that path | No |
| Text | Every eligible line has anchor text | By exact position, up to a share the source reviewer fixed for the source class before seeing its counts. If none was fixed, no text may be missing. Never at an entry, an exit, a choice or the first line after a choice |
| Join | For each join rule used, at least 60 lines are drawn at random, or all if there are fewer, and every choice is added. Text and speaker are checked apart, by an independent signal, and none is wrong. A line that cannot be checked is recorded, not replaced. Drawing continues until 60 lines have been checked, or every line that can be, and the acceptance state gives the number. A rule with no checkable line fails. After an error the rule is corrected and new lines are drawn. A text joined by a stored key inside one client needs only key and table named, which does not excuse a computed speaker. A speaker read from a stored field in the line's own record needs only that field named | Only kinds of line that cannot be checked |
| Speakers | Every line, sender and participant has a status | `AMBIGUOUS`, `COMPOUND`, `GENERIC` and `HIDDEN` are valid results |
| Release | Every member is `OBSERVED_REACHABLE` or `RELEASED_BY_NOTICE` and can be reached from the entry. Others are withheld and counted | No |
| Without dialogue | Cutscene, gameplay, objective and image steps are listed in place. A step is a missing reference if its text, choices or conditions were not extracted, or if the tool cannot tell whether it has any. Picture or sound not yet seen or heard is a viewing obligation, and no claim rests on it. If stored data show that such a step carries a consequence, the acceptance state names it as an open gap. A step with no extracted text cannot be the entry or an exit until it is viewed | Picture and sound only, within these limits |
| Duplicates | Each stored record is counted once, with every place that uses it | No |
| Reproduction | The reviewer exports the block again and gets the same digest. Ten lines of the reviewer's choice, a choice among them, trace back to stored records | No |

**Closure.** The source agent proposes the boundary from stored structure. The source reviewer confirms it, sets the weight of each gap with a reason and decides:

- `CLOSED`: every member is resolved.
- `CLOSED_WITH_PERIPHERAL_GAPS`: every gap is named and judged peripheral.
- `NOT_CLOSED`: at least one gap is load-bearing. The block is not admitted.

A gap is judged against the block's own entry, choices, exits and the causal turn named in its manifest. A gap whose contents nobody has seen is load-bearing. Seen means seen in another official language of the same release, or in recorded play. The rule concerns text, branches and members. An unknown condition at the entry is a named gap and not load-bearing, as long as the reading claims nothing about when or why the block becomes available. No message, profile or other optional text may be used to judge how much a missing part matters, and that the text reads smoothly is no evidence. A withheld route is a gap. If its text, a target or a condition is missing, the block is `NOT_CLOSED`, unless stored links show that the route leaves the offered path and never rejoins it. The state then names it, and no claim about "every route" is made there. A thread is offered with every branch or not at all.

**Manifest.** Block ID (`END-MBnnn` or `END-TBnnn`; the number implies no order); position, as in section 5; alias, languages, routes offered and withheld; members by stored key with the basis of each link; entry, exits and the causal turn; options, targets and rejoins; prerequisites; for a thread its type, participants, unlock condition, arrival and ends; bridges; duplicates; exclusions; gaps with weight; digest of the block and, once made, of its reading copy. It contains no account of the plot. A key or title that reveals the story is replaced by a neutral alias.

### Context sets

A context set holds every occurrence found of **one person**, or one form where forms are separate subjects, in the named source classes and within a stated horizon. It is delivered as whole scenes and whole threads. A pair study uses two sets with the same release, horizon and classes, or the difference is named. A scene in both is marked and counts once. A player character, or anyone present in most of the game, needs no full set; the work then makes no general claim about that person.

| Test | Passes when |
|---|---|
| Classes | Each class is `SEARCHED`; `SEARCHED_IN_PART`, with the number of containers whose text is missing; `ABSENT`; or `NOT_EXTRACTED`. The keys, labels and forms searched for are listed. The acceptance state gives, for each class, the lines found, delivered and with an unresolved speaker |
| Containers | Each one passes Members, References, Branches and Order above, inside itself. One that fails is **withheld from the set**, listed with the reason and the number of this person's lines it holds, and not quoted or used as evidence. The set can still be accepted with that gap named. A profile or other list without internal order is marked `UNORDERED` |
| Text and joins | Withholding cures neither. A container with missing lines is delivered with each gap marked, and every missing line counts towards the permitted share. If a gap stands at an entry, an exit, a choice or the first line after a choice, that container gives context and supports no claim, and the acceptance state gives, for each class, how many delivered lines lie in such containers. The missing lines of a withheld container count too. Only stored lines count towards the share. A step that was not extracted is counted as a missing container instead. Every join rule used has passed |
| Uncertain lines | A line that evidence links to this person without settling it is delivered as a candidate. Mentions, and scenes where the person is present but silent, are listed separately |
| Horizon | For a **whole bound release**, every released occurrence is delivered, and one whose place in the story is unknown is marked `UNPLACED`. Such a set never goes to a prospective reader of that release. For a **stated point in the story**, such an occurrence is withheld and listed, and later ones are counted and withheld |

### What readers receive

The tests expose the text, so nobody who will read a block prospectively runs them. The access of the source agent and the source reviewer is recorded, is not a reading and yields no finding.

For an accepted block the source agent also prepares a **reading copy**, outside Git: the anchor text in play order with every option and every step without dialogue, one file for each segment between stopping points, speakers named as the game shows them, each gap and withheld route marked in place, and no key or title that reveals the story. The source reviewer compares it with the accepted block. Every line, option and step, and the mark for every gap and withheld route, must be there, in the same order. The manifest records its digest. Nothing of it is released until the block is `ADMITTED`. The member list goes to a prospective reader only after the last part, to complete the coverage record. Until then the manifest stays outside Git, and the register records only its digest and state; the other fields of the row follow afterwards. Readers are never told what the reviewer thinks a gap or a withheld route contains.

## 5. Coverage registers

Missions and messages have separate registers, and their totals are never added together.

**Mission row.** Block ID; alias; keys; class as the data name it, which is no judgment of importance; digest; **position**: the preceding block in the player's order with its basis, or `UNRESOLVED_PLACEMENT`; prerequisites; release status; gaps; closure; acceptance; `inventoried`, `screened`, `read`, `integrated`; channels inspected; next obligation.

**Thread row.** The same fields, with the thread type as the stored data name it or `UNKNOWN`, participants, unlock condition, arrival, ends, disposition (method section 7) and bridges.

**Context-set row (`END-CSnnn`).** Subject by identity row; alias; horizon; source classes; digest; lines found, delivered and unresolved by class; withheld containers; gaps; result, date and source reviewer.

**Bridge row (`END-BRnnn`).** Both keys; type; stored key or both text locators; direction; use; reviewer; `PROPOSED`, `ACCEPTED` or `REMOVED`.

| Register | Reported total | Measured total | Accepted rows | Read |
|---|---|---|---|---|
| Missions | Not given separately | `NOT_MEASURED` | 0 | 0 |
| Message threads | Not given separately | `NOT_MEASURED` | 0 | 0 |
| Bridges | None reported | `NOT_MEASURED` | 0 | 0 |
| Context sets | None offered | `NOT_MEASURED` | 0 | 0 |
| Other optional surfaces | Not given separately | `NOT_MEASURED` | 0 | 0 |

**Gap row.** ID; scope; what is missing and where; what it blocks; weight with reason; the export and pass criterion that would close it; next owner. A coverage gap is a named set, never "read up to number n".

<a id="later-releases"></a>

## 6. Later releases

The first bound release is a first lock and not a change from anything. After it, every new delivery gets a new alias and one intake row before any locator moves. The row says whether the game, the extraction or both changed, or that this is unknown. A better extraction adds nothing to the story. A changed unlock condition is a change even if no word differs. Material removed or limited in time stays evidence for the builds that contained it. Further fields are added with the first intake. No row exists.

## 7. Channel queue

One row for each question that text cannot answer: block and exact position; the claim that needs it; channel; recording or asset; inspection status; what is lost without it; owner. A file or a link never closes a row. Current rows: none.

## 8. History

| Date | Event |
|---|---|
| 2026-12-31 | Register opened at `REPORTED`. Seven source tasks open. Nothing inspected |
