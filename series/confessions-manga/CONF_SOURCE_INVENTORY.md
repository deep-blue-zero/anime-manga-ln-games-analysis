---
title: "Confessions (manga) — source inventory"
series: confessions-manga
artifact_id: CONF_SOURCE_INVENTORY
artifact_type: source_inventory
generation: CONF-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese standalone manga adaptation 告白, one EPUB, metadata verified; no narrative admission or inspection"
canonical_home: series/confessions-manga/CONF_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, its import manifest and the Drive propagation manifest in the work's primary-source folder, and the live folder listing. No EPUB was opened. The import manifest reports that Japanese publisher and language metadata, a complete ZIP CRC test and spine/image resource presence were checked, and that interior image text was not audited page by page. The propagation manifest reports that the Drive listing matched a unique filename, parent and byte size for the file. The live listing checked here shows one EPUB in the folder's "Main Series" subfolder with the same byte size. These are import claims and a size match, not a narrative inspection rerun here. No audit manifest or audit report is present in the folder.

One lane is present:

- **Main book** — 告白, a standalone manga adaptation (the import record's wording), one Japanese EPUB. Creator metadata is the combined string 木村まるみ/湊かなえ. The package reports 178 spine documents and 178 image resources, no volume number, no edition statement, no identifiers and language `ja`.

The metadata string does not assign roles. That 湊かなえ wrote the adapted novel and 木村まるみ drew the manga is general bibliographic knowledge, not verified from the book's credits. The import record's source-catalog reference points to the publisher 双葉社 (Futabasha); the manifest does not quote the package's publisher field, and it was not checked here. The package carries no publication date.

The image count suggests one fixed-layout comic volume, but page completeness, apparatus, chapter structure and reading order are unverified. That this one EPUB is the whole manga adaptation, and that the manga keeps the source novel's division into chapters told by different narrators, are unverified expectations from general bibliographic knowledge; the method treats both as hypotheses to settle at the first authorized inspection.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| CONF-JP-V01-W01 | Main | V01 (single book; no volume number in package) | Japanese tankobon EPUB | LISTED | NONE / NONE |

Whether the manga adaptation was ever issued in more than one volume, or in a revised edition, was not checked. The supplied book is not by itself a claim of completeness.

## Excluded and related material

The source novel 告白 by 湊かなえ is not supplied and is excluded. So are the live-action film, any translation of the novel or the manga, magazine serialization, and any anthology, guide or interview material. Because the novel and film are well known, they are the most likely source of contamination: remembered plot, revelations, narrator order or dialogue cannot fill or "correct" manga evidence, and a forecast made by an analyst who already knows an outcome from them earns no prospective credit. Any of these would need a new witness row, its own lane and an explicit comparison scope before an adaptation claim could be made.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds the alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| CONF-SRC-01 | One package listed, content unreviewed | No narrative or completeness claim |
| CONF-SRC-02 | Immutable witness binding, image order and chapter map pending | Bind the alias, actual spine order and chapter/narrated-section crosswalk |
| CONF-SRC-03 | Chapter and narrator structure is an unverified expectation | Verify chapters, title pages, tellers and frames before any unit definition or form claim |
| CONF-SRC-04 | Creator roles and publisher unverified from the book | Confirm credits and colophon from the inspected pages |
| CONF-SRC-05 | Apparatus unclassified | Separate cover, colour pages, credits, afterword, author commentary, advertisements and previews, with spoiler horizons |
| CONF-SRC-06 | Novel, film and translations excluded | New witness, lane and comparison scope required; contamination check at every checkpoint |
| CONF-SRC-07 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, caption and lettering inspection |
| CONF-SRC-08 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| CONF-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record, import manifest, propagation manifest and live folder listing |

No source lock, page map or reading exists.
