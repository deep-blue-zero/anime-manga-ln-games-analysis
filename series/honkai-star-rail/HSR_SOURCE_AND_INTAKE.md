---
title: "Honkai: Star Rail — Source, intake and channel register"
artifact_id: HSR_SOURCE_AND_INTAKE
artifact_type: source_lock_coverage_and_intake_register
series: honkai-star-rail
version: "1.1"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Source, intake and channel register"
authority_scope: source_bounded_initial_design_only
source_boundary: "Historical target-projection metadata, plus an unverified report of a later 4.7.0 extraction; native source lock unbound; no narrative or AV inspection and no admitted units"
canonical_home: series/honkai-star-rail/HSR_SOURCE_AND_INTAKE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Honkai: Star Rail — source, coverage and intake

## Observed source versus admitted source

Reserved public alias `HSR-TARGET-20260823` refers to the metadata-described March 7th form-family and a March 7th–Dan Heng relationship projection; it is **not yet bound to an independently verified native fingerprint**. Historical version label: 4.4.0; observation date: 2026-11-07. Native/build manifest references appear in the reports, but their existence and byte identity were not verified in the listed subtree. The metadata reports CHS primary text with aligned parallel localizations. No native records, normalized narrative nodes, audio or runtime images were substantively inspected.

The source layer reports readiness `PARTIAL` for a requested behavioral profile with main-story dialogue blocking. Preserve its exact narrow scope. These counts are historical reported units, not present independent measurements; classes overlap and must not be summed into a corpus size:

| Reported class | Count | Reported status | Meaning / limit stated by prior report |
|---|---|---|---|
| main_story_dialogue | 76 | PARTIAL | Direct mission tasks and MainMission classes are parsed, but PlayTimeline transcript assets are absent from the source snapshot. |
| character_story_dialogue | 3 | PARTIAL | Companion missions are source-classified; timeline-backed dialogue remains unavailable. |
| private_messages | 344 | PARTIAL | Root-reachable text messages are ingested with sender and participant identities; invalid-section, unreachable, non-text, and unresolved semantic fields remain explicit findings. |
| visitor_dialogue | 0 | ABSENT_NOT_INGESTED | Materialized Express visitor conversations are ingested. |
| profiles | 126 | COMPLETE_FOR_DECLARED_SCOPE | Materialized VoiceAtlas and StoryAtlas profile text is ingested with multilingual alignment. |
| profile_voice | 119 | COMPLETE_FOR_DECLARED_SCOPE | Materialized archive and battle voice text is ingested; audio assets remain separate. |
| audio_metadata | 102 | PARTIAL | Tier-A archive voice paths are joined to profile text, but audio files are not materialized. |
| spoken_dialogue | 466 | PRESENT | Character-attributed canonical nodes. |
| context_preserved | 466 | PRESENT | Adjacent graph or same-scene context exists. |
| multiple_situational_contexts | 118 | PRESENT | Distinct source StoryUnits provide non-interpretive situational boundaries. |

Projection “spoken dialogue” means attributed text nodes, not audio heard. Source-order coordinates do not establish diegetic chronology. Declared-scope completeness of profiles is not subject or full-game completeness. The report's advice on possible safe uses is not an analytical run approval. Full restricted locations and technical receipts remain in governed private source records.

## Later reported extraction (4.7.0)

The source agent reports a second, wider extraction under version label **4.7.0**. Everything in this section is reported and unverified. No file, hash, receipt or native record from it was seen here.

| Item | Reported or known value |
|---|---|
| Reserved alias | `HSR-GAME-4.7.0`, for this extraction only. Another build or mirror revision, or a second extraction of the same build, receives another alias |
| State | `REPORTED` |
| Size | 248,801 dialogue records in 19,300 scenes, about thirteen to a scene, which may be only a storage container. This is the size of the extraction, not a census of the game |
| English text | Reported as read from the local client: `NATIVE` |
| Chinese (zh-Hans) and Japanese text | Reported as supplied by a version-matched mirror: `MIRROR_PINNED`. The mirror revision is not stated here |
| Hash agreement | Reported between client and mirror. It does not merge their provenance, and what the compared hash covers is not stated (`HSR-2`) |
| Order | Scene order, asset-bundle (CAB) order and rank are reported not to be verified quest chronology. They are `STORAGE_ORDER` |
| Predecessor | `NONE_BOUND`. This would be a first lock, not a delta, because `HSR-TARGET-20260823` was never bound. That alias keeps its own target |
| Still missing | Region, channel, client and resource versions, tool versions, hashes, member digest, provenance of joins, speakers and release status |

The change matters for language. The 4.4.0 metadata reported Chinese as primary text. In the 4.7.0 report the project's anchor language is the less directly witnessed one. The [language rule](HSR_ANALYTICAL_METHOD.md#which-language-witness-supports-which-claim) in the method says what may be claimed meanwhile.

## Terms used in this register

The terms and tests below follow the shared Game Source Intake Contract. They govern until that contract is on `main`, and a link can then replace them.

**Words used here.** A *projection* is what an extraction selected for one target label. A *fingerprint* is a set of hashes that identifies exact files. A *first lock* is the first release bound in this way, so it shows no change. The *anchor* is the language whose wording governs, here Chinese (CHS, `zh-Hans`). A *container* is one native scene, thread or profile, and a *member* is a container included in a block. A *join* connects a record to its text or speaker. A *mirror* is someone else's published copy of the game's data. *CAB* is an asset-bundle name in the client's files. *MACRP* is the character reconstruction pass protocol.

**Acceptance states.** From `PRODUCER_TESTED` on, a state always names the release, the scope and the open gaps. A withheld route or member, an unplaced container and a class not extracted are open gaps. No release is "accepted" as a whole, and no state implies the next one.

| State | Set by | Meaning |
|---|---|---|
| `REPORTED` | Source agent | A statement. It supports planning only |
| `BOUND` | Source agent | Version, region, platform, channel, languages, tools, any mirror revision, hashes and member digest are recorded, with a reference to the private receipt. The release can be cited. This is not the independent verification `HSR-SRC-01` asks for |
| `PRODUCER_TESTED` | Source agent | The agent ran the tests below on a named scope and offers it for review |
| `ACCEPTED` | Source reviewer: named by the project, not the producer, and not a prospective reader of the scope | From the evidence files, the reviewer recomputed the hashes, repeated the tests and drew a fresh sample. Only this state moves `source_current`, and only for that scope. If a test later fails, it is withdrawn, and every reading and claim that used the scope is listed |
| `ADMITTED` | Owner | The scope is accepted, the lock is open and an owner instruction names the scope. Neither of the first two is that instruction |

**Provenance** is recorded for each source class and layer: structure, text in each language, the join between text and line, speaker, order and release status. The values are `NATIVE` (read from the client's own files), `DERIVED` (computed by a stated and tested rule from a named source, and never stronger than that source), `MIRROR_PINNED` (from an upstream repository at a fixed revision), `HYBRID` (native on one side, mirror on the other), `INFERRED` (a retrieval lead only) and `NONE`. A claim takes the weakest provenance among the layers it uses.

**Independent check of a join.** A check counts only if it would disagree when the join is wrong: a second stored field that carries the speaker or the text, a natively held language compared with the mirror's copy of the same line, a voice file's own name, or recorded play. Finding the same key on both sides, or running the join twice, is not independent. Two joins need no such check: a text join by a stored key inside one client or one mirror revision, which needs only its key and table named, and a speaker read from a stored field in the line's own record, which needs only that field named. The first does not excuse a computed speaker.

**Order basis** is recorded for each link and describes order of play. It never permits reading by itself, and none of the values establishes story-world chronology.

| Value | Meaning |
|---|---|
| `EXPLICIT_GRAPH` | A stored pointer to the next unit |
| `EXPLICIT_SEQUENCE` | A stored number or list position inside one container, shown to control play because it matches stored pointers or recorded play in a named sample of the same source class. A field merely called index or sort is `STORAGE_ORDER` until that is shown |
| `DERIVED_GRAPH` | Computed from stored fields and tested against stored pointers or recorded play in the same source class, with the number tested and every disagreement listed |
| `RUNTIME_OBSERVED` | Seen in recorded play, for that path only |
| `TEXT_EVIDENCE` | The text itself shows that one unit refers to another. It can attach a supporting member, not order a path. This value is a project addition |
| `STORAGE_ORDER` | Any other position, here including scene, CAB, rank, row and file order. Retrieval only |
| `UNKNOWN` | No basis |

**Release status** is stated with its basis: `OBSERVED_REACHABLE`, `RELEASED_BY_NOTICE`, `UNRELEASED`, `TEST`, `CUT_OR_UNUSED` or `UNRESOLVED`. Presence in the data gives `UNRESOLVED`, even in a live client, which can hold scenes not yet open to players. In a test release every member is `TEST`. `OBSERVED_REACHABLE` means that recorded play in this region and version shows the member itself, or shows its option on offer or its group being entered, and stored links lead from there to the member with no disabled, test or later-release mark on the way. Only the first two can be part of an accepted scope. Other members are withheld and counted. Official material outside the client supports titles, release dates and notices only, until it is admitted as a class of its own.

**Zero counts** say which of three things they mean: the class was not extracted, it was extracted and holds nothing for the target, or the game has none.

**Voice.** A voice link, a stored file and playback in a scene are separate facts (`NO_LINK`, `LINK_ONLY`, `PAYLOAD_PRESENT`, `LANGUAGE_OR_SHARING_UNRESOLVED`, `DISPATCH_RESOLVED`), and none of them is listening. First readings are text readings. The viewing and listening they leave undone stays in the queue below.

## Acceptance tests

The project uses two kinds of deliverable. Accepting one says nothing about the other, and a context set never fills a hole in a story block. A context set belongs to one person. In a form family it belongs to one form, and occurrences of the other forms are listed, not delivered. A pair study uses two context sets with the same release, horizon and classes, or with the difference named. Scenes that contain both people are marked in each set, count once, and are never delivered as a set of their own. The player character, or anyone present in most of the game, needs no full set; the work then makes no general claim about that person.

A *path offered for reading* is one complete route from entry to exit. The manifest lists each alternative once, at the choice where it splits off, as offered or withheld. A *horizon* is either a whole bound release or a stated point in the story. The source agent runs every test first; the source reviewer then repeats it from the evidence files.

| Test | Story block | Context set for one person or form |
|---|---|---|
| Membership | Members, entry and exit are explicit, with the reason for the boundary. The source agent proposes the boundary from stored structure and the source reviewer confirms it. Their access to the text is recorded, is not a reading and yields no finding | Every occurrence found in the named source classes within the horizon, delivered as whole scenes with the other speakers' lines |
| Classes searched | Not applicable | Each surface in the [entrypoint's list](CURRENT_STATE_AND_CORPUS_MAP.md#story-coverage-by-surface) is marked searched, searched in part (with the number of containers whose text is missing), absent or not extracted. The keys, labels and forms searched for are listed |
| References | Every referenced container is present or listed missing, and none is missing on a path offered for reading | The same, inside each scene |
| Branches | Stored choice, condition and next-step fields equal those resolved plus those listed as unresolved. Record types the tool cannot read are listed, and every unreachable node has a reason. Nothing is unresolved on a path offered for reading, except that an unknown condition may stand at its entry, named as a gap | The same, inside each scene |
| Duplicates | Each record counts once, and every place that uses it is listed | The same |
| Order | Every link on a path offered for reading is `EXPLICIT_GRAPH`, `EXPLICIT_SEQUENCE` inside one container, a tested `DERIVED_GRAPH` with no unexplained disagreement, or `RUNTIME_OBSERVED` for the path recorded | Required inside each scene, not across the set. A container without internal order, such as a profile, is marked `UNORDERED`. Unknown order is not `UNORDERED` |
| Text | Every eligible line has text in the anchor language. The source reviewer may fix an allowed share of missing text for a source class in this register, before seeing the counts for that class. None is fixed, so none may be missing. An allowed gap is listed by position and never falls at an entry, an exit, a choice or the first line after a choice. A key that finds no text is unmatched, not empty | The same share applies. A scene with a gap at an entry, an exit, a choice or the first line after a choice is delivered with the gap marked and supports no claim. Its missing lines, and those of a withheld scene, count towards the share. Only stored lines count towards the share. A step that was not extracted is counted as a missing container instead. Elsewhere, a decisive line without anchor text supports no claim about speech |
| Text and speaker joins | For each join rule used, its provenance is stated. Unless the rule needs only its field named, at least 60 lines drawn at random, or all if there are fewer, and every choice are checked independently, for text and for speaker separately. None is wrong. A drawn line that cannot be checked is recorded, not replaced, and its kind is named as a gap. Drawing continues until 60 lines have been checked, or every line that can be, and the acceptance state gives the number. A rule none of whose lines can be checked fails. After an error the rule is corrected and new lines are drawn | The same |
| Speakers | Every line has an identity status. `HIDDEN`, `COMPOUND` and `GENERIC` are valid results where the game itself presents the speaker so. Unresolved lines are allowed only within the [closure rule](HSR_ANALYTICAL_METHOD.md#causal-blocks-membership-and-closure) | A line that evidence links to the person without settling it is delivered as a candidate. Mentions, and scenes where the person is present but silent, are listed separately |
| Closure | The reviewer records the [closure state](HSR_ANALYTICAL_METHOD.md#causal-blocks-membership-and-closure) and a reason for each gap | Not applicable |
| Release | Every member is `OBSERVED_REACHABLE` or `RELEASED_BY_NOTICE`. A notice covers only what it opens, in this region, by the date the release was observed, and only members that stored data tie to it | The same |
| Steps without dialogue | Listed in place. A step is a missing container if its text, choices or conditions were not extracted, or if the tool cannot tell whether it has any. Picture or sound not yet viewed or heard is a viewing obligation, and no claim rests on it. If stored data show that such a step carries a consequence, the state names it as an open gap. A step with no extracted text cannot be the entry or exit until it is viewed | The same, except the rule on entry and exit |
| Reproduction | The reviewer exports the scope again and gets the same digest. Ten lines of the reviewer's choice, or all if there are fewer, trace back to stored records | The same |
| Horizon | Entry and exit state it | For a whole release, every released occurrence is delivered unless its scene is withheld as stated below, and one whose place in the story rests on `STORAGE_ORDER` or `UNKNOWN` is marked `UNPLACED`. For a point in the story, such an occurrence is withheld and listed as unplaced, and later ones are counted but withheld |

A match rate is given with its eligible count or is not used. No scope is accepted while the channel, the client version or, for mirrored text, the game version the mirror represents is unknown. A claim that rests on a single line checks that line's join itself.

A scene that fails the membership, references, branches or order test is withheld from a context set. It is listed with the reason and the number of the person's lines it holds, is never used as evidence, and makes its surface count as searched in part. The set can still be accepted with that gap named, and the study says whether the loss could change its thesis. Withholding does not cure a failed text or join test. The acceptance state of a set gives, for each class, the lines found, delivered and unresolved, and how many delivered lines lie in scenes that support no claim.

Three additions apply to this title. Every text row names its language witness and that witness's provenance. Each delivered line of a form family names the form, or is delivered as ambiguous. Until `HSR-3` has passed for a source class, its lines are delivered in mirror Chinese and local English side by side, in the reading copy as well.

Nobody who will read the scope prospectively runs the tests, because they expose the text. A manifest holds IDs, counts, digests and states, with no plot description. A stored key or title that reveals the story is replaced by a neutral alias.

**Reading copy.** For an accepted block the source agent also prepares, outside Git, the anchor text in play order with every option under its choice and condition, and steps without dialogue in place, one file for each segment between stopping points. Each line has a neutral locator, and each gap and withheld route is marked in place. The language witness is named, speakers are named as the game shows them, and no key or title reveals the story. The source reviewer compares the copy with the accepted block: every line, option, withheld route and marked gap is there, in the same order. The manifest records its digest.

Nothing of the copy is released until the block is `ADMITTED`. The integrator then releases one file at a time, the next only after the reader has frozen the account of the last. The reader receives the member list after the last file, to complete the coverage record. Until then the manifest stays outside Git, and the coverage row holds only its digest and state. A packet never contains a route to the whole source.

## Admission blockers and next evidence

| ID | Gap | Required next operation | What it blocks |
|---|---|---|---|
| HSR-SRC-01 | Native source/build identity unbound | Locate approved immutable manifest, native hashes, region/platform/language and extraction/normalization lineage; verify alias binding | Acceptance and admission of any scope, in both missions |
| HSR-SRC-02 | Main-story foundation incomplete | Recover missing timeline/graph sources and full-unit context for proposed horizon; classify remaining exclusions explicitly | Story blocks, and character claims that rest on the missing sequences |
| HSR-SRC-03 | Form-family memberships and technical IDs are reported but not independently adjudicated; no unified analytical person or chronology is asserted. | Adjudicate native keys/joins and graph reachability; preserve unknown candidates | Context sets, any claim that joins one form or technical ID to another, and any story block in which a link between entry, choices and exit depends on two forms being one person |
| HSR-SRC-04 | Visitor coverage contradicts its own note (zero ABSENT_NOT_INGESTED versus materialized conversations); source-set reconciliation is required. | Compare exact target-specific source sets and earlier report logic; append correction without overwriting provenance | Statements about Express visitors only |
| HSR-SRC-05 | Native locator grammar and branch coverage unverified | Verify resolver/index conventions and crosswalk every admitted projection to native records/all choice paths | Any scope whose lines or branches cannot be traced to native records |
| HSR-SRC-06 | Audio/runtime channels uninspected or unavailable | Bind actual assets and playback/runtime contexts for any proposed performance claim; otherwise keep those claims unavailable | Claims about voice, staging or performance only |

Metadata is sufficient to design this CLOSED bootstrap. Each gap blocks what its last column says, not architectural review. No character-first reading is authorized as a workaround. A bounded character study is not one: it has its own admission, coverage and acceptance rules ([contract](HSR_RECONSTRUCTION_CONTRACT.md#bounded-character-and-relationship-studies)), and it may not supply story coverage or bypass an open identity or graph gap.

### Source tasks

These tasks are requests to the source agent. They rank work and authorize none of it, including preparation. The owner passes a task on, and names it by its ID. No other role commissions source work. An analysis agent that finds a request here does not open the text itself. Gaps open and close for a named scope, not for the title. A failed task blocks only what its last column says.

| Task | Gap | Evidence requested | Passes when | If it fails |
|---|---|---|---|---|
| `HSR-0` Bind the release | `HSR-SRC-01` | First the list of source classes, without counts, so that a share of missing text can be fixed. Then the missing items of the 4.7.0 table above, with provenance for each source class and layer | The items are supplied, and the reviewer recomputes the same hashes and member digest | Without the items the release stays `REPORTED`. If the hashes differ, no scope of it can be accepted |
| `HSR-1` Timeline dialogue | `HSR-SRC-02` | The number of lines reached through `PlayTimeline`, by class | For the block to be proposed, the lines are present in the export and joined to missions. The share present is stated by mission type with its eligible count, and timeline steps whose text was not extracted, or where the tool cannot tell whether it has any, are counted | No story block can be offered. Context sets are unaffected unless their claims need the missing scenes |
| `HSR-2` Meaning of parity | None. Sets the wording qualifier | The definition of the compared hash, and the mirror's English beside the local English for the same lines, if the mirror holds English | The hash is shown to cover the text, and the line-by-line English comparison finds no wrong join. A hash that covers only the key is a failed result | Agreement is not cited as evidence about wording or about joins. If the mirror holds no English, its joins need another independent check before a scope can pass |
| `HSR-3` Chinese readback | None. Sets the wording qualifier | Native Chinese text for a sample the reviewer draws from each source class, at the size the join test requires. The owner decides whether the Chinese language pack is obtained | For the source class sampled, every sampled line matches, except differences shown to be formatting only. A pass lifts the qualifier for that source class only | The `mirror anchor` qualifier stays on the whole class, including every line whose wording differs |
| `HSR-4` Order | `HSR-SRC-02`, `HSR-SRC-05` | Links from mission to task to dialogue for the earliest main-story block that can be offered, beside CAB and rank order | Links that meet the Order test cover the whole proposed block | The block is refused |
| `HSR-5` Mirror version | `HSR-SRC-01` | The mirror revision and its mapping to a client build | Client and mirror are the same build, not merely the same version label | Chinese and Japanese from the mirror become historical witnesses. They cannot supply this release's text, so no scope has text in the anchor language |
| `HSR-6` Forms | `HSR-SRC-03` | Identity rows for each form family | Forms are separate, and any link between them cites evidence other than a shared family key or label | Forms stay unlinked |
| `HSR-7` Visitors | `HSR-SRC-04` | A class count and sample IDs | The result says which meaning of zero applies | Statements about Express visitors stay blocked |
| `HSR-8` Release status | None. It supplies the Release test | For each member to be offered, recorded play or a notice that opens that mission, chapter, event, thread or character, with the stored data that tie the member to it. The owner's instruction for this task says whether official release notices may be looked up. Without that, only notices already held are used, and the task may fail | Every member offered cites one of the two. That version 4.7.0 is live is not such a notice | Members without it are withheld and counted |
| `HSR-9` Branch structure | `HSR-SRC-05` | For the scope to be offered, the stored choice, condition and next-step fields with their targets, and the record types the tool cannot read | Fields resolved and fields listed as unresolved add up to the fields stored | The scope is refused, because some branches are not listed. After a pass, every route with an unresolved field is withheld and is a gap of the scope |

The manifest of an offered scope supplies the evidence for the tests no task names. The next owner of every task is the source agent, then the source reviewer. The source agent's own result is recorded as `REPORTED_PASS` and closes nothing. A task passes, a gap closes and a `NOT_RETESTED` cell changes only when the source reviewer has repeated the test from the evidence files. For `HSR-6` that reviewer also records the crosswalk decision, and is called the identity reviewer. No task passes when every result is `UNKNOWN`: unknown rows are counted and named, and they carry the stated limit.

The [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md#next-bootstrap-operation-and-future-admission) gives the order of the tasks and the reason for it. Closing `HSR-SRC-01` for a scope needs `HSR-0` and `HSR-5`. `HSR-2` and `HSR-3` do not by themselves block a scope.

### Statements bound to 4.4.0

Each statement below remains the record for its own label. A retest adds a result for the new alias and does not edit the 4.4.0 row. A further extraction gets its own section and its own column here, and earlier reported figures stay.

| Statement made for 4.4.0 | Retested by | State for 4.7.0 |
|---|---|---|
| `PlayTimeline` transcript assets are absent from the snapshot | `HSR-1` | `NOT_RETESTED` |
| Timeline-backed companion dialogue is unavailable | `HSR-1` | `NOT_RETESTED` |
| Chinese is the primary text, with aligned localizations | `HSR-3`, `HSR-5` | `NOT_RETESTED`; the 4.7.0 report describes a different arrangement |
| Form-family membership and technical IDs are reported, not adjudicated | `HSR-6` | `NOT_RETESTED` |
| Express visitors are zero, against a note that conversations were ingested | `HSR-7` | `NOT_RETESTED` |
| Voice paths are joined to profile text, but audio files are not materialized | `HSR-0`, from its provenance by class and layer | `NOT_RETESTED` |

## Lock, coverage and source-delta contracts

**Lock row unit:** immutable native witness plus a versioned projection. Fields: public alias, game/build/region/platform/language, native fingerprint and private receipt reference, upstream or mirror revision and the client build it matches, normalization/tool versions, transformations, source classes, provenance by layer, exact member-set digest, locator grammar version, admitted scope and limitations. A changed native corpus receives a new alias/version and predecessor crosswalk before citation changes. No current bound lock rows exist.

**Coverage row unit:** one native script/story unit or independently bounded graph, not each target view. Fields: unit ID, lock, source class and narrative function, membership/choice-path manifest, dedup identities, ordering basis for each link, preceding block in the player's order with its basis or `UNRESOLVED_PLACEMENT`, acceptance state with its reviewer and date, closure state, disposition of an optional surface at the release boundary ([method](HSR_ANALYTICAL_METHOD.md#optional-and-supplemental-surfaces)), state selectors, `inventoried`, `admitted`, `screened`, `narratively_reconstructed`, `closely_analyzed`, `integrated`, `av_review`, missing members and next obligation. Update on actual inspection/admission/accepted reading; record gaps as sets, not highest-number frontier. The preceding-block field, not the block number, decides what a packet may contain, and an optional block's rows enter another block's packet only if that block names it as a prerequisite. An offered context set has one row of its own, with its person or form, horizon, acceptance state, counts and gaps; it counts no story unit as covered. Current narrative unit rows: **none**. Current context-set rows: **none**.

**Source delta row unit:** one addition/removal/revision/reupload/rerun. Fields: old/new identity, byte/semantic change basis, impacted source units and locators, dependent claims, new verification duties and disposition. A rename or byte-identical rerun adds no narrative evidence. Preserve historical rows and source receipts.

## Relevance, impact and freshness

**Intake row unit:** one release with exact source membership and scope routing. Fields: release/lock, represented scopes, source functions, relevance `PRIMARY/SECONDARY/CROSS_GROUP/INCIDENTAL/NONE/UNRESOLVED`, native locators and exclusions; separate impact `DEFERRED_PENDING_FOUNDATION` or I0/I1/I2/I3 only after baseline exists; required reading/claim/state/model updates, responsible reviewer and disposition. Screen a complete release once, reuse that record for later target retrieval, and record any scope not screened. Current release screening: **not performed**.

**Freshness row unit:** one analytical scope/artifact. Track the fields of the [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md#two-missions-and-their-current-state), with pending I2/I3, last actual retest and source lock. Advances require completed affected work, not new source arrival. Every field is EMPTY for every scope, and `validation` is `NONE`.

## AV and missing-channel queue

**Queue row unit:** one claim-relevant scene/channel need. Fields: source lock/unit/state, exact cue/native reference, proposed claim, required lane, resolved asset/runtime witness, inspection status, gap consequence, priority and next owner. Update when a text reading raises a question or the asset is actually inspected; resolved text or metadata never marks AV done. No claim-driven rows exist before reading. The source-level HSR-SRC-06 gap is open; direct listening/viewing none.

## Control history

| Date | Event | Consequence |
|---|---|---|
| 2026-11-07 | Historical target metadata and immediate source hierarchy reconciled | Six source admission obligations open; no narrative, audio or runtime admission; lock CLOSED |
| 2026-12-31 | A later 4.7.0 extraction recorded as `REPORTED`; terms, tests, source tasks and retest rows added. Narrowed on purpose: "these gaps block source admission" now reads that each gap blocks what its last column says, for a named scope; and a coverage row holds only the digest and state of a manifest until a prospective reader has finished the block; and "not each target view" has one exception, the acceptance row of a context set | No lock bound and no source admitted; historical alias, counts and gap IDs unchanged; lock CLOSED |
