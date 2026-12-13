---
title: "The Window of Orpheus — source inventory"
series: the-window-of-orpheus
artifact_id: WOO_SOURCE_INVENTORY
artifact_type: source_inventory
generation: WOO-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-18 metadata verified; no narrative admission or inspection"
canonical_home: series/the-window-of-orpheus/WOO_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-22 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that each EPUB matched its Calibre source by SHA-256 and that the Drive listing held exactly one entry at each expected filename and byte size under the recorded parent; those are import claims, not a narrative inspection rerun here. The live listing shows the same eighteen filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: eighteen Japanese EPUBs, embedded titles オルフェウスの窓（１） to オルフェウスの窓（18） (full-width digits for volumes 1–9 and ASCII digits inside full-width parentheses for volumes 10–18), creator metadata 池田理代子, publisher metadata フェアベル, language metadata `ja`, import medium `manga`, a distinct package UUID identifier for each volume and no publication date. The manifest reports passed ZIP CRC and manifest-resource checks and no packaging warnings for each package, and these spine image counts:

| Volume | Spine images | Volume | Spine images | Volume | Spine images |
|---|---|---|---|---|---|
| V01 | 197 | V07 | 201 | V13 | 201 |
| V02 | 193 | V08 | 195 | V14 | 195 |
| V03 | 189 | V09 | 195 | V15 | 183 |
| V04 | 189 | V10 | 189 | V16 | 183 |
| V05 | 187 | V11 | 191 | V17 | 187 |
| V06 | 203 | V12 | 191 | V18 | 191 |

The counts (183–203, 3,460 in all) suggest fixed-layout comic volumes of similar length, but page completeness, apparatus, colour pages, chapter and part structure and reading order are unverified. No embedded title carries a part, bonus or special-edition label. General bibliographic knowledge describes the work as a long shōjo manga by this creator first serialized in the 1970s; the supplied files are a later digital release, and whether their eighteen volumes reproduce an earlier print collected edition (volume division, pagination, chapter breaks, colour pages, apparatus or revisions) has **not** been verified. The English title "The Window of Orpheus" is the Drive and import label. That the work is set in early twentieth-century Europe and involves music and political upheaval is outside knowledge recorded in the method as an expectation only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| WOO-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V06-W01 | Main | V06 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V07-W01 | Main | V07 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V08-W01 | Main | V08 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V09-W01 | Main | V09 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V10-W01 | Main | V10 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V11-W01 | Main | V11 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V12-W01 | Main | V12 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V13-W01 | Main | V13 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V14-W01 | Main | V14 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V15-W01 | Main | V15 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V16-W01 | Main | V16 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V17-W01 | Main | V17 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| WOO-JP-V18-W01 | Main | V18 | Japanese collected-volume EPUB | LISTED | NONE / NONE |

Volume 18 is the latest supplied volume. Whether eighteen volumes are the complete work in this edition, and whether any side story or later material exists outside them, was not checked.

## Excluded and related material

No adaptation of any kind, translation, magazine serialization, other print or digital edition, guidebook, art book, interview, review or outside synopsis is supplied; all are excluded. Whether adaptations exist was not checked. No second edition of any volume is supplied, so no comparison between editions is possible. General history of the period and places the work is expected to depict, music history, recordings and scores of any music it names, the Orpheus myth, the work's reception and outside summaries of its story are outside knowledge that may frame a question but never supply an event, motive, outcome, identity, context, sound or correction. Because the work is widely known, outline knowledge of its story is the most likely source of contamination.

The same creator's おにいさまへ… (`series/dear-brother/`) and ベルサイユのばら (the sibling bootstrap `series/the-rose-of-versailles/`) are analyzed in their own projects. Their sources are not witnesses here and their findings are not evidence here.

Each excluded source would need a new witness row, its own lane where it is a different edition or medium, and an explicit comparison scope. Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| WOO-SRC-01 | Eighteen packages listed, content unreviewed | No narrative or completeness claim |
| WOO-SRC-02 | Immutable witness binding, image order and chapter and part maps pending | Bind each alias, actual spine order and chapter and part crosswalk |
| WOO-SRC-03 | Edition lineage and volume division unverified | Record the supplied edition's relation to earlier print editions only from inspected apparatus or a separately admitted bibliographic source |
| WOO-SRC-04 | European setting, period, depicted languages, music and political upheaval are unverified expectations | First-volume architecture review confirms, revises or simplifies the setting, position, presented-identity, account, tale and music homes |
| WOO-SRC-05 | What the window and Orpheus name in the work is unverified | Establish referents, if any, from inspected pages; never from the myth or outside knowledge of the story |
| WOO-SRC-06 | Apparatus unclassified | Separate covers, colour inserts, tables of contents, character introductions, maps, part title pages, epigraphs, author's notes, afterwords, publisher material and previews, with spoiler horizons |
| WOO-SRC-07 | Colour pages, spreads and reading order unverified | Verify layout, facing pages and colour before any spread, page-turn or colour claim |
| WOO-SRC-08 | Adaptations, translations, serialization, other editions, outside summaries, reception, general history, music history, myth and the creator's other works excluded | New lane or witness and comparison scope required; contamination and boundary checks at every checkpoint |
| WOO-SRC-09 | Historical and musical accuracy | OUT_OF_SCOPE; named history and music are page evidence of the depiction only |
| WOO-SRC-10 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering, handwritten-text, ruby, European-script and drawn-notation inspection |
| WOO-SRC-11 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with part and chapter labels, layout/colour verification, apparatus classification, credited roles, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| WOO-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-22 import record, Calibre import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
