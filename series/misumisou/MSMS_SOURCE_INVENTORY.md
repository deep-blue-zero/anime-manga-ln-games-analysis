---
title: "Misumisou — source inventory"
series: misumisou
artifact_id: MSMS_SOURCE_INVENTORY
artifact_type: source_inventory
generation: MSMS-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese complete-edition (完全版) volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/misumisou/MSMS_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values were verified and that the Drive read-back matched each file's identity, filename, byte size and EPUB MIME type, with each expected filename appearing once; those are import claims, not a narrative inspection rerun here. The live listing shows the same six filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: six Japanese EPUBs, ミスミソウ 完全版 1–6, creator metadata 押切蓮介, language metadata `ja`, import medium `manga`. The Drive folder is labeled "Misumisou - Complete Edition", and every embedded title carries 完全版, so the supplied witness is the complete edition. The manifest records no publisher, no edition field value and no publication date, and the package identifiers are package UUIDs rather than ISBNs; its verification note says publisher and language metadata were checked, but no publisher value is recorded in it. The import record links an external retail catalog page as its source catalog; that page was not opened and is not source evidence. The manifest reports a passed ZIP CRC test and checked spine and image-resource presence for each package, says interior image text was not audited page by page, and gives these counts:

| Volume | Embedded title | Spine documents / image resources |
|---|---|---|
| V01 | ミスミソウ 完全版 ： 1 | 116 / 116 |
| V02 | ミスミソウ 完全版 ： 2 | 112 / 112 |
| V03 | ミスミソウ 完全版 ： 3 | 104 / 104 |
| V04 | ミスミソウ 完全版 ： 4 | 94 / 94 |
| V05 | ミスミソウ 完全版 ： 5 | 106 / 106 |
| V06 | ミスミソウ 完全版 ： 6 | 122 / 122 |

The equal spine and image counts suggest fixed-layout comic volumes with one image per spine document, but page completeness, apparatus, colour pages, chapter structure and reading order are unverified. The import's coverage note reads "Volumes 01–06". Whether the complete edition adds, revises, redraws or re-divides material relative to any earlier edition, and whether volume 06 ends the work, were not checked; no earlier edition is supplied. Local library folder names in the import record use machine romanizations of the title and creator; they carry no evidentiary weight. Genre was not checked against any source. The commissioning request's content note (possible severe violence and bullying involving minors) is recorded in the method as an unverified expectation that sets content-handling rules only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| MSMS-JP-V01-W01 | Main | V01 | Japanese complete-edition volume EPUB | LISTED | NONE / NONE |
| MSMS-JP-V02-W01 | Main | V02 | Japanese complete-edition volume EPUB | LISTED | NONE / NONE |
| MSMS-JP-V03-W01 | Main | V03 | Japanese complete-edition volume EPUB | LISTED | NONE / NONE |
| MSMS-JP-V04-W01 | Main | V04 | Japanese complete-edition volume EPUB | LISTED | NONE / NONE |
| MSMS-JP-V05-W01 | Main | V05 | Japanese complete-edition volume EPUB | LISTED | NONE / NONE |
| MSMS-JP-V06-W01 | Main | V06 | Japanese complete-edition volume EPUB | LISTED | NONE / NONE |

Volume 06 is the latest supplied volume. The 完全版 label suggests a complete presentation of the work, but that is an expectation, not a verified claim that the work ends at volume 06.

## Excluded and related material

No earlier edition, adaptation, translation, magazine serialization, print edition, guidebook, anthology, interview or outside synopsis is supplied; all are excluded, and whether an earlier edition, a film or any other adaptation exists was not checked. Because only the complete edition is supplied, no comparison between editions is possible and no claim may rest on an assumed difference. Real cases of school bullying or violence, news events, real places and genre conventions are outside knowledge that may frame a question but never supply an event, motive or judgment in the work. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| MSMS-SRC-01 | Six packages listed, content unreviewed | No narrative or completeness claim |
| MSMS-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| MSMS-SRC-03 | Publisher, imprint and publication dates not recorded in supplied metadata | Read them from each volume's colophon at first inspection; no ISBN-based identity claim |
| MSMS-SRC-04 | Relation of the complete edition to any earlier edition unverified; no earlier edition supplied | Classify any material the edition labels as added or revised; EDITION qualification; no variant claim |
| MSMS-SRC-05 | Genre and the commissioning content note are unverified expectations | First-volume architecture review confirms, revises or retires the harm, response and group-affiliation homes; content rules stay in force |
| MSMS-SRC-06 | Apparatus unclassified | Separate covers, colour inserts, tables of contents, character introductions, author's notes, afterwords, bonus pages, previews and colophons, with spoiler horizons |
| MSMS-SRC-07 | Colour pages, spreads and reading order unverified | Verify layout, facing pages and colour before any page-turn, spread or colour claim |
| MSMS-SRC-08 | Earlier editions, adaptations, translations, serialization, outside summaries and real cases excluded | New witness and comparison scope required; contamination check at every checkpoint |
| MSMS-SRC-09 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering, ruby and handwritten-text inspection |
| MSMS-SRC-10 | Content-handling route required for any inspection | Readings, rows and studies follow the method's content-handling rules; no raw page image or graphic description enters Git |
| MSMS-SRC-11 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus and edition-addition classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| MSMS-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record, import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
