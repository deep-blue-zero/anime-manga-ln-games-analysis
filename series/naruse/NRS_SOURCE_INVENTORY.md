---
title: "Naruse — source inventory"
series: naruse
artifact_id: NRS_SOURCE_INVENTORY
artifact_type: source_inventory
generation: NRS-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls, edition questions and source gaps only"
source_boundary: "Japanese prose-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/naruse/NRS_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-09 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its `Main Series` subfolder. No EPUB was opened. The import manifest reports, for each package, Japanese language metadata, a passed CRC test and no packaging warnings, with digests taken from the source files; it records no image or spine counts. The propagation manifest states that source and local SHA-256 values matched and that unique filenames and byte sizes were verified in the expected Drive folders. Those are import claims, not a narrative inspection rerun here. The live listing shows the same three filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no other subfolder and no separate audit manifest or audit report.

One lane is present: three Japanese EPUBs, creator metadata 宮島未奈 alone with no role stated, publisher metadata 新潮社, language metadata `ja`, every package with a `urn:uuid` identifier, no ISBN and no publication date:

| Volume (file label) | Embedded title | Drive romanization | Package size |
|---|---|---|---|
| V01 | 成瀬は天下を取りにいく（新潮文庫） | Naruse wa Tenka wo Tori ni Iku | 5.8 MB |
| V02 | 成瀬は信じた道をいく（新潮文庫） | Naruse wa Shinjita Michi wo Iku | 5.9 MB |
| V03 | 成瀬は都を駆け抜ける | Naruse wa Miyako wo Kakenukeru | 0.8 MB |

The packages carry no volume numbers. The numbering comes only from the import's file labels; it is unverified against publication order and against any series listing or colophon in the books. The import record lists the files in the order V02, V01, V03, and the Calibre records are numbered in that same order; that is a listing order, not evidence of reading order.

The import manifest's series label is "Naruse", which is also the Drive folder name; the package metadata names no series. The project's Japanese identifier is therefore the first volume's title, and "Naruse" is a routing label. The Drive romanizations are file labels, not readings taken from the text.

## Edition classes

The embedded titles of volumes 01 and 02 end with the label suffix （新潮文庫）, which marks 新潮社's paperback label. Volume 03's title carries no such suffix. The supplied set may therefore mix paperback editions of the first two volumes with a different edition class of the third; that is an inference from the titles only and is unverified. Volume 03's package is also about one seventh the size of the others (0.8 MB against 5.8 and 5.9 MB). Whether that reflects fewer or smaller images, a different cover treatment, a shorter text or something else is unknown.

A paperback edition can differ from an earlier edition of the same book in its text, its apparatus (a commentary by another writer, an afterword, an added piece) or both. Whether any of the supplied packages contains material absent from another edition is unverified, and no other edition of any volume is supplied, so no comparison is possible. Any commentary, afterword or added piece found at inspection is classified with its own horizon before it is read as part of the volume.

Media is recorded as NOVEL because 新潮文庫 is a general paperback label and nothing in the metadata marks a light-novel imprint. Whether the packages are reflowable or fixed layout, whether any prose is rendered as images, and whether they contain illustrations beyond covers are unverified.

## Premise and setting as expectations

The titles and package metadata say little about the story. Each title makes 成瀬 its grammatical subject with a verb of going or aiming. General knowledge, not checked here, holds that the first two volumes are collections of linked stories (連作短編) told through several different people around a figure surnamed 成瀬, that the stories are set in and around 大津 on 琵琶湖 in 滋賀県 and name real local places and businesses, and that the title figure is first met in school years and followed as time passes. None of this is package metadata. Story structure, narrators, setting, story time, the people and the title figure's identity are recorded only from inspected text.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| NRS-JP-V01-W01 | Main | V01 | Japanese prose-novel EPUB (新潮文庫 title suffix) | LISTED | NONE / NONE |
| NRS-JP-V02-W01 | Main | V02 | Japanese prose-novel EPUB (新潮文庫 title suffix) | LISTED | NONE / NONE |
| NRS-JP-V03-W01 | Main | V03 | Japanese prose-novel EPUB (no label suffix; edition class unverified) | LISTED | NONE / NONE |

Volume 03 is the latest supplied volume, not a claim that the series is complete. Whether other volumes, stories, spin-offs or related works exist was not checked.

## Excluded and related material

No adaptation, translation, other edition, magazine or web publication, audiobook, guidebook, interview, review or outside synopsis is supplied; all are excluded, and none was checked for existence or content. General knowledge, not checked here, holds that the first title was widely reviewed and promoted; reviews, award coverage, publicity, retailer and publisher copy, and local tourism or promotional material about the setting are the most likely contamination routes, followed by any adaptation or translation that may exist. The analyst's own knowledge of the real places, businesses, institutions and dated events the text may name is a further route: it can frame a question but cannot supply a story fact. Each excluded source would need a new witness row and an explicit comparison scope.

A commentary (解説) or afterword inside a package, if present, is paratext with its own horizon, not an outside source.

The import records' local author-folder names romanize the creator's name by Chinese readings of the characters. They are import artifacts, never name readings, and never evidence for how a name is read.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| NRS-SRC-01 | Three packages listed, content unreviewed | No narrative or completeness claim |
| NRS-SRC-02 | Immutable witness binding, spine order and story/section maps pending | Bind each alias, actual spine order and component-story crosswalk |
| NRS-SRC-03 | Volume numbering and order rest only on import file labels; import listing order differs | Verify publication and reading order from inspected apparatus before admission; record any change as an owner decision |
| NRS-SRC-04 | Volumes 01–02 carry a paperback label suffix and volume 03 does not; volume 03's package is markedly smaller | Record each witness's edition class from inspected apparatus; classify any edition-specific commentary, afterword or added piece before reading it as part of the volume |
| NRS-SRC-05 | Series name absent from package metadata; "Naruse" is an import and folder label | Record how the text names the title figure and any series label from inspection |
| NRS-SRC-06 | Linked-story structure, rotating narrators, setting and story time are general-knowledge expectations only | Component-story placement records and narrator records from the text before any merged chronology or person state |
| NRS-SRC-07 | Layout, image-rendered text and illustrations unverified | Classify spine members and resources; route any image-rendered prose and illustrations to STILL_IMAGE inspection |
| NRS-SRC-08 | Paratext unclassified | Separate covers, title pages, tables of contents, story title pages, any illustrations, afterwords, commentaries, publisher material and previews, with spoiler horizons |
| NRS-SRC-09 | Ruby, emphasis, regional spellings and exact code points in the extraction route unverified | Verify the route preserves ruby, emphasis marks, kana/kanji choices and exact code points before any wording or dialect claim |
| NRS-SRC-10 | Adaptations, translations, publicity, reviews, tourism material and real-world knowledge of the setting excluded | New witness and comparison scope required; contamination check at every checkpoint |
| NRS-SRC-11 | Japanese text inspection capability unprobed | Verify adequate TEXT access with ruby, plus STILL_IMAGE for images |
| NRS-SRC-12 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition class/publisher, immutable private binding, integrity/transport, verified order position, ordered spine and component-story map, layout and image classification, paratext classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| NRS-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-09 import record, import manifest, propagation manifest and live folder listings |

No source lock, spine map or reading exists.
