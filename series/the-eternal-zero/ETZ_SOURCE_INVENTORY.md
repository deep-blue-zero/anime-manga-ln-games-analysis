---
title: "The Eternal Zero — source inventory"
series: the-eternal-zero
artifact_id: ETZ_SOURCE_INVENTORY
artifact_type: source_inventory
generation: ETZ-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese manga volumes 01-05 metadata verified; no narrative admission or inspection"
canonical_home: series/the-eternal-zero/ETZ_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record (group 4 of that import), the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values were verified and that the Drive read-back matched each file's ID, filename, size and EPUB type, with each filename appearing once; those are import claims, not a narrative inspection rerun here. The live listing shows the same five filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report. The import record links an outside catalog entry; it was not consulted.

One lane is present: five Japanese EPUBs, embedded titles 永遠の０　1巻 to 永遠の０　5巻 (full-width ０ and an ideographic space; the import record's heading writes 永遠の0 with an ASCII digit), language metadata `ja`, import medium `manga`, no identifiers and no edition value. The creator metadata is one string, 百田尚樹/須本壮一, with no roles; which name is credited for the original story and which for the art is outside knowledge until read from the volumes' own credits. No publisher, label, imprint or publication date is recorded in any manifest record, although the manifest's verification note says publisher and language metadata were checked; the publisher is unverified. The manifest reports a passed ZIP CRC test for each package and these spine document and image resource counts:

| Volume | Embedded title | Spine documents / image resources |
|---|---|---|
| V01 | 永遠の０　1巻 | 208 / 208 |
| V02 | 永遠の０　2巻 | 200 / 200 |
| V03 | 永遠の０　3巻 | 198 / 198 |
| V04 | 永遠の０　4巻 | 198 / 198 |
| V05 | 永遠の０　5巻 | 258 / 258 |

The equal spine and image counts suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages, chapter structure and reading order are unverified. Volume 05 holds 50 to 60 more images than each of the others; whether that reflects longer final chapters, apparatus, bonus material or something else was not checked. No embedded title carries a bonus or special-edition label. The English title The Eternal Zero is the Drive and import label. That the work is set in the Pacific War and concerns naval aviation, and that 0 refers to the Type 0 carrier fighter, are outside associations recorded in the method as expectations only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| ETZ-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| ETZ-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| ETZ-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| ETZ-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| ETZ-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | LISTED | NONE / NONE |

Volume 05 is the latest supplied volume, not a claim that the manga is complete. Whether further volumes exist was not checked.

## Excluded and related material

A prose novel and a film of the same title exist as outside knowledge; neither is supplied, and both are excluded. No other adaptation, translation, magazine serialization, print edition, guidebook, interview, review or outside synopsis is supplied; all are excluded. No second edition of any volume is supplied, so no comparison between editions is possible. General history of the Pacific War, its units, equipment and people, the work's reception and political debate about it and its author, and the ordinary associations of the title are outside knowledge that may frame a question but never supply an event, motive, outcome, context or correction. If the owner supplies the novel, it needs its own lane (for example `ETZ-NV-` aliases), witness rows and the cross-lane gate the architecture defines. Each other excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| ETZ-SRC-01 | Five packages listed, content unreviewed | No narrative or completeness claim |
| ETZ-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| ETZ-SRC-03 | Credited roles and publisher not in metadata | Read from each volume's credits and colophon on first inspection |
| ETZ-SRC-04 | Pacific War setting, naval aviation, time layers and account structure are unverified expectations | First-volume architecture review confirms, revises or simplifies the affiliation, time-layer, account and action homes |
| ETZ-SRC-05 | What 0 names in the work is unverified | Establish its referent, if any, from inspected pages; never from the outside association |
| ETZ-SRC-06 | Apparatus unclassified; volume 05's larger image count unexplained | Separate covers, colour inserts, tables of contents, maps, diagrams, character introductions, epigraphs, notes, afterwords, source credits, bonus pages and previews, with spoiler horizons |
| ETZ-SRC-07 | Colour pages, spreads and reading order unverified | Verify layout, facing pages and colour before any spread, page-turn or colour claim |
| ETZ-SRC-08 | Novel, film, other adaptations, translations, serialization, outside summaries, reception and general history excluded | New lane or witness and comparison scope required; contamination and boundary checks at every checkpoint |
| ETZ-SRC-09 | Historical accuracy | OUT_OF_SCOPE; named history is page evidence of the depiction only |
| ETZ-SRC-10 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering, handwritten-text, ruby and period-vocabulary inspection |
| ETZ-SRC-11 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus classification, credited roles, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| ETZ-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record (group 4), import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
