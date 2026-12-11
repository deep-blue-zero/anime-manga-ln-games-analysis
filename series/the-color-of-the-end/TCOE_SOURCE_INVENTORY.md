---
title: "The Color of the End — source inventory"
series: the-color-of-the-end
artifact_id: TCOE_SOURCE_INVENTORY
artifact_type: source_inventory
generation: TCOE-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-05 metadata verified; no narrative admission or inspection"
canonical_home: series/the-color-of-the-end/TCOE_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record (batch 2), the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values matched and that the Drive listing verified a unique filename, parent and size for each file; those are import claims, not a narrative inspection rerun here. The live listing shows the same five filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: five Japanese EPUBs, ウスズミの果て 1–5, creator metadata 岩宗　治生 (recorded with an ideographic space; written 岩宗治生 elsewhere in this project), publisher metadata 株式会社ＫＡＤＯＫＡＷＡ, language metadata `ja`, import medium `manga`. The reading of the creator's name is not given in the metadata and was not checked. The manifest reports passed ZIP CRC and manifest-resource checks and no packaging warnings for each package, and these spine image counts:

| Volume | Embedded title | Spine images |
|---|---|---|
| V01 | ウスズミの果て　１ | 231 |
| V02 | ウスズミの果て　２ | 191 |
| V03 | ウスズミの果て　３ | 223 |
| V04 | ウスズミの果て　４ | 199 |
| V05 | ウスズミの果て　５ | 215 |

The package metadata carries no publication dates, label or imprint beyond the publisher name. The image counts suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages, chapter structure and reading order are unverified. No embedded title carries a bonus or special-edition label; whether any volume contains bonus material was not checked. The Drive labels carry the English title The Color of the End: Mission in the Apocalypse; whether that is the title of an English edition was not checked, and it is recorded as a label, not as evidence of the work's content. Genre was not checked against any source; the titles' suggested premise is recorded in the method as an expectation only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| TCOE-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| TCOE-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| TCOE-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| TCOE-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| TCOE-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | LISTED | NONE / NONE |

Volume 05 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

No adaptation, translation, English edition, magazine serialization, print edition, drama CD, guidebook, art book, anthology, interview or outside synopsis is supplied; all are excluded, and whether an adaptation or an English edition exists was not checked. No second edition of any volume is supplied, so no comparison between editions is possible. The ordinary meaning of 薄墨 and its association with condolence writing, the words of the English label, and the conventions of post-apocalyptic and disaster fiction are outside knowledge that may frame a question but never supply the world's history, a rule of its setting, an undertaking or a missing event. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| TCOE-SRC-01 | Five packages listed, content unreviewed | No narrative or completeness claim |
| TCOE-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| TCOE-SRC-03 | Genre, the post-apocalyptic premise and any mission are unverified expectations from the titles | First-volume architecture review confirms, revises or retires the world-state, undertaking and vital-status homes |
| TCOE-SRC-04 | What ウスズミ names in the work is unverified | Establish its referent, if any, from inspected pages; never from the ordinary word 薄墨 or the English label |
| TCOE-SRC-05 | English title is a Drive label; its edition status unchecked | No claim rests on the English title; an English edition would need its own witness row |
| TCOE-SRC-06 | Apparatus unclassified | Separate covers, colour inserts, tables of contents, maps, character or setting introductions, author's notes, afterwords, bonus pages and previews, with spoiler horizons |
| TCOE-SRC-07 | Colour pages, spreads, reading order and tonal render unverified | Verify layout, facing pages, colour and that the render preserves grey values before any spread, page-turn, colour or tone claim |
| TCOE-SRC-08 | Adaptations, translations, English edition, serialization, outside summaries and genre convention excluded | New witness and comparison scope required; contamination check at every checkpoint |
| TCOE-SRC-09 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, tone, lettering, script, ruby and handwritten-text inspection |
| TCOE-SRC-10 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour/tonal-render verification, apparatus classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| TCOE-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record (batch 2), import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
