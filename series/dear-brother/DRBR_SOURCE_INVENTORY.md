---
title: "Dear Brother — source inventory"
series: dear-brother
artifact_id: DRBR_SOURCE_INVENTORY
artifact_type: source_inventory
generation: DRBR-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/dear-brother/DRBR_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-22 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values matched and that the Drive listing verified a unique filename, parent and size for each file; those are import claims, not a narrative inspection rerun here. The live listing shows the same three filenames under the main-series subfolder with byte sizes equal to the recorded ones.

One lane is present: three Japanese EPUBs, おにいさまへ…（１）–（３）, creator metadata 池田理代子, publisher metadata フェアベル, language metadata `ja`. The manifest reports passed ZIP CRC and manifest-resource checks and no packaging warnings for each package, and spine image counts of 156, 155 and 163.

The package metadata carries no publication dates. The image counts suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages and reading order are unverified. General bibliographic knowledge describes the work as a 1970s shōjo manga by this creator; the supplied files are a later digital release, and whether they reproduce an earlier print collected edition (pagination, chapter breaks, colour pages, apparatus or revisions) has **not** been verified. The title's address form suggests a letter or addressed-monologue frame; that is an expectation to confirm at the first authorized inspection, not a finding.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| DRBR-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| DRBR-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| DRBR-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | LISTED | NONE / NONE |

Volume 3 is the latest supplied volume. Whether three volumes are the complete work in this edition, and whether any side story or later material exists outside them, was not checked.

## Excluded and related material

The television anime adaptation, its soundtrack and voice performances are not supplied and are excluded. The English title "Dear Brother" in the Drive labels matches the title under which that adaptation is generally known; it does not indicate a supplied English edition. Because the adaptation is widely understood to expand and alter the manga, it is the most likely source of contamination: remembered events, added people, staging or ordering cannot fill or "correct" manga evidence. English or other translations, magazine serialization, other print or digital editions, and the creator's other works are also excluded. Each would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| DRBR-SRC-01 | Three packages listed, content unreviewed | No narrative or completeness claim |
| DRBR-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| DRBR-SRC-03 | Edition lineage unverified | Record the supplied edition's relation to earlier print editions only from inspected apparatus or a separately admitted bibliographic source |
| DRBR-SRC-04 | Addressed or letter frame is an unverified expectation | Verify whether and how letters, diaries or addressed monologue appear before any form claim |
| DRBR-SRC-05 | Apparatus unclassified | Separate covers, colour inserts, tables of contents, author's notes, afterwords and publisher material, with spoiler horizons |
| DRBR-SRC-06 | Colour pages, spreads and reading order unverified | Verify layout, facing pages and colour before any page-turn, spread or colour claim |
| DRBR-SRC-07 | Anime/audio/translation excluded | New witness and comparison scope required; contamination check at every checkpoint |
| DRBR-SRC-08 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering and handwritten-text inspection |
| DRBR-SRC-09 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| DRBR-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-22 import record, Calibre import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
