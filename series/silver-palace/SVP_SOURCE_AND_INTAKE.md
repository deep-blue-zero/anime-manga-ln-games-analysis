---
title: "Silver Palace, source and intake register"
artifact_id: SVP_SOURCE_AND_INTAKE
artifact_type: source_lock_coverage_and_intake_register
series: silver-palace
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Reported figures, scope register, admission test, source tasks, intake and channel queue"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only, with partial text; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/silver-palace/SVP_SOURCE_AND_INTAKE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Silver Palace, source and intake register

This register answers one question for every part of the game: is this part fit to read, and for what? Scripts, exports, unmatched-line files, media, receipts and storage locations stay outside Git.

**Highest state reached: `REPORTED`.** No scope has been drawn, tested or accepted.

<a id="reported-figures"></a>

## 1. Reported figures

These are a source agent's figures for snapshot 1.0.1.6. They were not verified here. The match rates have no known denominator, so they serve planning only. They are quoted in this section and nowhere else in the project. If SVP-1 fails, they are struck out here with a dated note.

| Item | Reported | Unknown |
|---|---|---|
| Snapshot label | 1.0.1.6 | Whether this is a client version; region, platform, channel |
| Dialogue records | 52,793 | How many hold no text key, or are system, placeholder or test rows |
| Indexed scenes | 8,853, about six records each | What counts as a scene; the source classes |
| Lines with text, Simplified Chinese | About 83% of "scripted lines" | The denominator, and whether scripted lines and records are the same thing |
| Lines with text, English and Japanese | About 65% each | The same, and whether the two miss the same lines |
| Speakers | A large provisional population; no count given | How many are resolved, slots or unknown |
| Order | Derived from a graph for some structures | Which structures have a graph |
| Release status; voice | Not given | Everything |

**What the rates would mean.** The useful number is how many scenes are fully matched. If misses fell at random, a six-line scene would be complete about 33% of the time in Chinese and 8% in English, and a twenty-line scene about 2% and 0.02%. If real misses cluster, many complete blocks may exist. If they are scattered, there may be almost none. SVP-2 decides.

**Reserved alias.** `SVP-1.0.1.6-A` names this extraction. It is not yet bound to a fingerprint. A later extraction of the same snapshot receives a new alias, even if only the text matching improved.

## 2. Scopes

A **scope** is one stored grouping of scenes (a quest, a chapter, a thread, an activity, or whatever the data have), taken whole, in one release. It is the unit of source acceptance. It may be chosen because SVP-2 shows that it is well matched, and the reason is recorded. It is never trimmed to its matched scenes, because that would hide the failures.

**A scope is `ACCEPTED` when** its row is complete, eligible and excluded records add up, every member has a release status, SVP-5 to SVP-9 have been run on it, and the source reviewer has repeated them from the evidence files. Acceptance means that its gaps are known. Only a block or context set that has passed its own test may be read.

**Scope row (`SVP-SCOPE-nn`).** Alias; source class; boundary and why it was chosen; members with digest and release status; eligible and excluded records; matched lines and fully matched scenes by language, with the distribution of misses; provenance by layer; links by order basis; speakers by status; share of missing lines allowed; open gaps; state; reviewer.

| Scope | State | Blocks | Context sets |
|---|---|---|---|
| *None defined* | | | |

Two accepted scopes are not consecutive parts of the story unless a stored link or the text shows it.

**Acceptance states.** The source agent sets the first three, and none of them is an independent check: `REPORTED` allows planning; `BOUND`, with a complete release header, allows citing the release; `PRODUCER_TESTED`, after its own tests on a named scope, offers that scope for review. The **source reviewer** sets `ACCEPTED`. This is someone named by the project who did not produce the extraction and will not read the scope prospectively. Only `ACCEPTED` moves `source_current`, for that scope alone. `ADMITTED` is the owner's instruction naming the scope and one operation. Neither an accepted source nor an OPEN lock is that instruction, and both are needed.

A state is written with release, scope and open gaps, and never carries over to another release or a neighbouring scope. If a test later fails, the state is withdrawn, a gap row says why, and everything that used the scope is listed and marked.

### Terms used in the rows

- **Release header.** Alias, region, platform, channel with its basis, client and resource versions, origin and game version of any layer not read from the client, observation date, tool versions, digests with their algorithm, languages, private receipt reference, and predecessor or `NONE_BOUND`. No scope is accepted while client version or channel is `UNKNOWN`.
- **Order basis.** `EXPLICIT_GRAPH`: a stored pointer to the next unit. `EXPLICIT_SEQUENCE`: a stored position inside one container, shown to control play in a named sample. `DERIVED_GRAPH`: computed from stored fields and tested against stored pointers or recorded play, with no unexplained disagreement. `RUNTIME_OBSERVED`: recorded play, for that path. These four can support order of play. `TEXT_EVIDENCE` supports a stated relation only, and `STORAGE_ORDER`, which includes any untested index or sort field, supports retrieval only. `UNKNOWN` supports nothing. None permits a reading or proves story-world time.
- **Provenance**, by layer: `NATIVE`; `DERIVED` by a stated rule that has passed its test; `INFERRED`, a lead only; `NONE`. A claim takes the weakest among the layers it uses. If a delivery contains a copied layer, the list is extended first.
- **Release status**, with its basis: `OBSERVED_REACHABLE`, `RELEASED_BY_NOTICE`, `UNRELEASED`, `TEST`, `CUT_OR_UNUSED`, `UNRESOLVED`. Presence in the data gives `UNRESOLVED`. `OBSERVED_REACHABLE` means that recorded play in this region and version shows the member itself, or shows its option on offer or its group being entered, and stored links lead from that point to the member with no disabled, test or later-release mark on the way.
- **Text status** of a line: `MATCHED` or `UNMATCHED`, for each language. A record whose key finds no text is unmatched and never "empty".
- **Independent check.** One that would disagree if the join were wrong: a second stored field, a voice file's own name, or recorded play. The same key on both sides is not one.
- **Other material.** Official pages and trailers support titles, release dates and notices only, until they are admitted as a class of their own. Only a participant who heard a recording may write `LISTENED`.

The register may adopt the shared Game Source Intake Contract once that contract is on `main`; until then the register's own terms govern.

<a id="admission-test"></a>

## 3. Admission test for a story block

A block is judged on its own members. No title rate or scope average can admit or reject it.

| Condition | Passes when |
|---|---|
| **Members** | Members, entry, exits and the reason for the boundary are listed. Every scene that an offered path refers to is present. Steps without dialogue are listed in place. A step is a missing scene if its text, choices or conditions were not extracted, or if the tool cannot tell whether it has any. Picture or sound not yet seen or heard is a viewing obligation, and no claim rests on it. If stored data show that such a step carries a consequence, the acceptance state names it as an open gap. A step with no extracted text cannot be the entry or an exit until it is viewed. Each record is counted once |
| **Text** | Every line on an offered path has anchor text, or each missing line is named by position and is peripheral by the test below. None may be an entry, an exit, an option or the first line after an option |
| **Branches** | In the stored records, choice, condition and next-step fields equal those resolved plus those listed as unresolved. Record types the tool cannot read are listed. Each alternative is listed once, where it splits off, as offered or withheld. Every option on offer has its text, target, response and end. "On offer" means offered to the player, not selected by the source agent. A scene that merely reads as if it had no choice has not passed |
| **Links** | Every link on an offered path is one of the four bases that support order of play |
| **Speakers** | Every speaker who acts or decides is `RESOLVED`, or is `GENERIC`, `COMPOUND` or `HIDDEN` on stored or textual evidence that the game presents the speaker that way. Every other line has a status. A decisive act by a slot, an ambiguous or an unbound speaker fails |
| **Joins** | For each join rule used, at least 60 lines are drawn at random, or all if there are fewer, and every option is added. Text and speaker are checked apart by an independent check, and none is wrong. A line that cannot be checked is recorded, not replaced. Drawing continues until 60 lines have been checked, or every line that can be, and the acceptance state gives the number. A rule with no checkable line fails. After an error the rule is corrected and new lines are drawn. A text joined by a stored key inside one client needs only the key and table named; a derived text join, and every computed speaker, needs the check. A speaker read from a stored field in the line's own record needs only that field named |
| **Release** | Every member is `OBSERVED_REACHABLE` or `RELEASED_BY_NOTICE` and can be reached from the entry. Others are withheld and counted |
| **Reproduction** | The reviewer repeats the export and gets the same digest. Ten lines of the reviewer's choice, an option among them, trace back to stored records |

**When is a gap peripheral?** The source reviewer decides, from the block's own members, and records the reason. All of these must hold:

1. its position is known and is none of those named under Text;
2. its contents have been seen, in another official language of the same release or in recorded play. A gap whose contents nobody has seen is load-bearing. The rule concerns text, branches and members, and not an unknown condition at the entry, which is treated below;
3. the reviewer has written down the most damaging ordinary content the anchor line could still hold, and the entry, the exits, every option and the causal turn named in the manifest would stand.

That the conversation reads on smoothly is no evidence, and no profile, recap or other optional text may be used to judge the weight. Text in another language never becomes anchor text. The share of missing lines a block may carry is fixed by the source reviewer for each source class before the counts for that class are delivered. If none was fixed, it is zero.

**A withheld route is a gap.** If its text, a target or a condition is missing, the block is `NOT_CLOSED`, unless stored links show that the route leaves the offered path and never rejoins it. The state then names it, and no claim about "every route" is made there. The exception covers conditional routes. It never covers an option offered to the player.

**An unknown condition** may stand only at the entry of an offered path. It is a named gap and not load-bearing, as long as the reading claims nothing about when or why the block becomes available.

Results: `CLOSED` when nothing is missing; `CLOSED_WITH_PERIPHERAL_GAPS` when every gap has passed or is an unknown condition at the entry; `NOT_CLOSED` otherwise. A `NOT_CLOSED` block is not admitted, however good the rest is.

**Manifest (`SVP-Bnnn`).** Members by stored key; entry, exits and the causal turn; **position**: the preceding block in the player's order with its basis, or `UNRESOLVED_PLACEMENT`; routes offered and withheld; options and targets; gaps with weight; speakers and slots; duplicates; release basis; digest of the block and, once made, of its reading copy. It contains no account of the plot. A key or title that reveals one is replaced by a neutral alias.

### Test for a character context set

A context set is every occurrence **found** of one person, or one form where forms are separate subjects, in accepted scopes and within a stated horizon, delivered as whole scenes. A pair study uses two sets with the same release, scopes, horizon and classes, or the difference is named, and a scene in both counts once. A player character, or anyone present in most of the accepted scopes, needs no full set; the work then makes no general claim about that person. A set passes when:

- it holds at least one `RESOLVED` occurrence in a readable scene. A set that finds only a slot is refused;
- each source class is `SEARCHED`, `SEARCHED_IN_PART` with the number of scenes whose text is missing, `ABSENT` or `NOT_EXTRACTED`, and the keys, labels and slots searched for are listed. The acceptance state gives, for each class, the lines found, delivered, without text and with an unresolved speaker;
- candidate occurrences are delivered and marked. Mentions, and scenes where the person is present but silent, are listed separately;
- each scene passes Members, Branches and Links above, inside itself. One that fails is **withheld from the set**, listed with the reason and the number of the person's lines it holds, and not quoted or used as evidence. The set can still be accepted with that gap named;
- missing text stays within the permitted share, and every join rule used has passed. Withholding cures neither. A scene with missing lines is delivered with each gap marked, and every missing line counts. The source reviewer fixes the share for sets in the same way as for blocks, and may fix it differently. If a gap stands at an entry, an exit, an option or the first line after an option, that scene gives context and supports no claim, and the acceptance state gives, for each class, how many delivered lines lie in such scenes. The missing lines of a withheld scene count too. Only stored lines count towards the share. A step that was not extracted is counted as a missing scene instead;
- the horizon is stated. For the **whole bound release**, every released occurrence in the accepted scopes is delivered, and one whose place in the story is unknown is marked `UNPLACED`. Such a set never goes to a prospective reader of that release. For a **stated point in the story**, such an occurrence is withheld and listed, and later ones are counted and withheld.

A context set never fills a hole in a story block.

### What readers receive

The tests expose the text, so nobody who will read a block prospectively runs them. The access of the source agent and the source reviewer is recorded, is not a reading and yields no finding. For an accepted block the source agent also prepares a **reading copy**, outside Git: the anchor text in play order with every option and every step without dialogue, one file for each segment between stopping points, speakers named as the game shows them, each gap and withheld route marked in place, and no key or title that reveals the story. The source reviewer compares it with the accepted block. Every line, option and step, and the mark for every gap and withheld route, must be there, in the same order. The manifest records its digest. Nothing of it is released until the block is `ADMITTED`. The member list goes to a prospective reader only after the last part, to complete the coverage record. Until then the manifest stays outside Git, and the register records only its digest and state; the other fields of the row follow afterwards.

## 4. Open source tasks

| Task | Export expected | Passes when | If it fails |
|---|---|---|---|
| **SVP-0 Bind the release** | Release header with hashes | The reviewer recomputes the hashes, and 1.0.1.6 maps to one client version, region and channel | Nothing can be accepted. If the channel is `TEST`, all of it is quarantined |
| **SVP-1 Denominator** | First the list of source classes, without counts. After the source reviewer has fixed the permitted share for each class: the association table by class | Eligible plus excluded equals 52,793, excluded rows are exported by reason, and it is stated whether "scripted lines" equals "records" | The rates in section 1 are withdrawn |
| **SVP-2 Clustering** | `fully_matched_containers` by class and language | The count is given with the distribution of misses | No block is offered |
| **SVP-3 Misses by language** | Unmatched IDs for each language | The overlaps are reported, and lines missing in Chinese that have official text elsewhere are listed, since only those gaps can be peripheral | The cause is unknown, and such gaps are load-bearing |
| **SVP-4 Chinese-only lines** | IDs matched only in Chinese | Each class is explained: untranslated, unreleased, test, or a tool gap | The cause is recorded as unknown. Such a line stays out of any block until SVP-8 proves its release status. Once that is proved, it is read like any other line: a missing translation is no defect of the anchor text |
| **SVP-5 Joins** | For each rule, a sample with the independent check and the errors found | Each rule passes the Joins condition of section 3 | Joins by that rule are `INFERRED` |
| **SVP-6 Template slots** | Slot table with the rule that fills each slot | Each slot resolves from a stored field in its context, or stays `TEMPLATE_SLOT` | The lines are kept and unattributed |
| **SVP-7 Derived order** | Derived links with their rule | They agree with stored links or recorded play in the same class, and disagreements are listed | Those structures have `UNKNOWN` order |
| **SVP-8 Release status** | For one proposed scope, each member with its release evidence | Every member is `OBSERVED_REACHABLE` as defined in this file, or cites a notice that opens that chapter, event, thread or character in this region by the observation date, and stored data tie the member to it. "Version X is live" is not such a notice | The members stay `UNRESOLVED` and are withheld |
| **SVP-9 Branch structure** | All choice, condition and next-step fields of one proposed scope, with targets, the record types the tool cannot read, and every scene or step without dialogue that a member refers to | The count of fields equals resolved plus unresolved, and every reference is present or listed missing | No block is offered from that scope |

The source agent owns every task, and SVP-0 to SVP-2 come first, because they decide whether the rest is worth doing. The source agent's own result is `REPORTED_PASS` and closes nothing. A task passes, and a gap closes, when the source reviewer has repeated the test for a named scope; for SVP-6 this is the identity reviewer, who also records the decision in the crosswalk. No task passes when every result is `UNKNOWN`: such rows are counted, named and keep the stated limit. A failed task blocks only what its row says. The owner's instruction for the release task says whether official release notices may be looked up. Without that, only notices already held are used, and the task may fail.

## 5. Coverage

Coverage is never added up into one figure for the game.

| Surface | Reported total | Eligible | Fully matched scenes | In accepted scopes | Read |
|---|---|---|---|---|---|
| All source classes | not divided by class | `NOT_MEASURED` | `NOT_MEASURED` | 0 | 0 |

Rows by source class replace this one when SVP-1 names the classes. Each block and context set then has its own row: closure, gaps, `inventoried`, `screened`, `read`, `integrated`, channels inspected and next obligation. The row of a context set also names the person, horizon, scopes, lines found, delivered, without text and unresolved by class, withheld scenes, result, date and source reviewer. [Method section 7](SVP_ANALYTICAL_METHOD.md#optional-material) governs optional surfaces.

**Gap row (`SVP-Gnnn`).** What is missing and exactly where; scope; languages; whether its contents have been seen; weight `PERIPHERAL` or `LOAD_BEARING`, with reason; blocks and claims exposed to it; the export and pass criterion that would close it; next owner. No gap row exists.

## 6. Later releases and better extractions

The first bound release is a first lock and not a change from anything. Every later delivery gets a new alias and one intake row, and never overwrites 1.0.1.6 rows. Two different things can add text, and they are never recorded as one.

| Cause | Example | Treatment |
|---|---|---|
| `EXTRACTION_CHANGE` | A line of snapshot 1.0.1.6 that had no text is now matched | The game did not change, and nothing was "added to the story". Blocks and claims exposed to that gap are retested |
| `GAME_CHANGE` | A later version contains a new or altered scene | The rows for 1.0.1.6 stay as they are |
| `BOTH`, `UNKNOWN` | Cannot be separated | No claim about change in the story |

Further fields are added with the first intake. No row exists.

## 7. Channel queue

One row for each question that text cannot settle: scene and exact position; claim; channel; recording or asset; inspection status; what is lost without it; owner. Hearing the recording of a missing line shows what was said in that recording. It does not turn the line into matched text. Current rows: none.

## 8. History

| Date | Event |
|---|---|
| 2026-12-31 | Register opened at `REPORTED`. Ten source tasks open. No scope drawn. Nothing inspected |
