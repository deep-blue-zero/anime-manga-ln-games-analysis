---
title: "Even If You Don't Do It — source inventory"
series: even-if-you-dont-do-it
artifact_id: EYDD_SOURCE_INVENTORY
artifact_type: source_inventory
generation: EYDD-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-14 and Another Story volume 15 metadata verified; no narrative admission or inspection"
canonical_home: series/even-if-you-dont-do-it/EYDD_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No audit manifest or audit report is present in the folder. No EPUB was opened. The import manifest reports, for each package, Japanese language metadata, a passed ZIP CRC test and the presence of spine and image resources, with digests taken from the source bytes; it states that interior image text was not audited page by page. The propagation manifest reports that each Drive file was read back and matched by filename, size and EPUB type. Those are import claims, not a narrative inspection rerun here. The live listing shows the same fifteen filenames under the main-series subfolder with byte sizes equal to the recorded ones.

Fifteen Japanese EPUBs are present, titled あなたがしてくれなくても ： 1 through ： 14 and あなたがしてくれなくても ： 15 Another story, creator metadata ハルノ晴, language metadata `ja`. The manifest records an edition value only for volume 15 ("Another Story"). Every package carries a UUID identifier and no ISBN. Spine and image resource counts are equal within each package, from 168 (volume 09) to 200 (volumes 10 and 11).

The package records carry no publisher field and no publication dates, although the manifest's verification statement says publisher metadata was checked. The import record links a catalog page on a 双葉社 (Futabasha) web domain; that is recorded as an unverified publisher identification, not package metadata. The image counts suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages and reading order are unverified. Whether the supplied files reproduce an earlier print edition (pagination, chapter breaks, colour pages, apparatus or revisions) has **not** been verified. General knowledge, not checked here, describes the work as an adult drama about marriage and intimacy; the title's second-person form suggests an addressed or alternating-viewpoint frame. Both are expectations to confirm or retire at the first authorized inspection, not findings.

## Witness rows

| Source alias | Lane | Unit | Witness class | Images | Present | Admitted / inspected |
|---|---|---|---|---|---|---|
| EYDD-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | 169 | LISTED | NONE / NONE |
| EYDD-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | 178 | LISTED | NONE / NONE |
| EYDD-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | 178 | LISTED | NONE / NONE |
| EYDD-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | 178 | LISTED | NONE / NONE |
| EYDD-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | 184 | LISTED | NONE / NONE |
| EYDD-JP-V06-W01 | Main | V06 | Japanese collected-volume EPUB | 193 | LISTED | NONE / NONE |
| EYDD-JP-V07-W01 | Main | V07 | Japanese collected-volume EPUB | 192 | LISTED | NONE / NONE |
| EYDD-JP-V08-W01 | Main | V08 | Japanese collected-volume EPUB | 184 | LISTED | NONE / NONE |
| EYDD-JP-V09-W01 | Main | V09 | Japanese collected-volume EPUB | 168 | LISTED | NONE / NONE |
| EYDD-JP-V10-W01 | Main | V10 | Japanese collected-volume EPUB | 200 | LISTED | NONE / NONE |
| EYDD-JP-V11-W01 | Main | V11 | Japanese collected-volume EPUB | 200 | LISTED | NONE / NONE |
| EYDD-JP-V12-W01 | Main | V12 | Japanese collected-volume EPUB | 176 | LISTED | NONE / NONE |
| EYDD-JP-V13-W01 | Main | V13 | Japanese collected-volume EPUB | 176 | LISTED | NONE / NONE |
| EYDD-JP-V14-W01 | Main | V14 | Japanese collected-volume EPUB | 192 | LISTED | NONE / NONE |
| EYDD-AS-JP-V15-W01 | Another Story | AS-V15 | Japanese collected-volume EPUB | 184 | LISTED | NONE / NONE |

Volume 14 is the latest supplied main-lane volume. Whether the main lane ends there, and whether further volumes, side stories or extras exist outside the supplied set, was not checked. The Another Story volume keeps its publisher volume number in its alias, but its lane is separate: its continuity relationship to the main lane (continuation, retelling, side story, alternative course of events or something else) is unknown until its own pages and apparatus are inspected.

External catalog note (2026-12-12; routing only). [Futabasha](https://fr.futabasha.co.jp/anataga/) lists volume 15 as *Another story*. [BOOK☆WALKER's digital listing](https://bookwalker.jp/deb384d840-5005-4234-aec2-1860cc917e8b/) describes a special installment about what happens afterward. This is an afterstory lead, not evidence for any scene, its chronology, the supplied package's identity or cross-lane continuity. Keep the main-lane freeze through volume 14 and test each component independently on authorized inspection.

## Excluded and related material

The live-action television adaptation, its performances and music are not supplied and are excluded. Remembered adaptation events, casting, staging, merged or added people and endings cannot fill or "correct" manga evidence; that risk is disclosed and tested at each unit and checkpoint. English or other translations, magazine or web serialization, other print or digital editions, and the creator's other works are also excluded. Each would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| EYDD-SRC-01 | Fifteen packages listed, content unreviewed | No narrative or completeness claim |
| EYDD-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| EYDD-SRC-03 | Publisher and edition lineage unverified; no publisher field in package records | Record publisher, dates and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| EYDD-SRC-04 | Catalog suggests an afterstory; continuity unverified | Keep lanes separate; require an accepted, supported link for each cross-lane use |
| EYDD-SRC-05 | Second-person or alternating-viewpoint frame is an unverified expectation | Verify whether and how an addressed frame, alternating viewpoints, monologue and diegetic messages appear before any form claim |
| EYDD-SRC-06 | Apparatus unclassified | Separate covers, colour inserts, tables of contents, author's notes, afterwords and publisher material, with spoiler horizons |
| EYDD-SRC-07 | Colour pages, spreads and reading order unverified | Verify layout, facing pages and colour before any page-turn, spread or colour claim |
| EYDD-SRC-08 | Adult content handling | Explicit page images and excerpts stay in the evidence plane; Git carries locators and minimal non-explicit descriptions |
| EYDD-SRC-09 | Adaptation/performance/translation excluded | New witness and comparison scope required; contamination check at every checkpoint |
| EYDD-SRC-10 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering, handwritten and on-screen message text inspection |
| EYDD-SRC-11 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| EYDD-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record, Calibre import manifest, propagation manifest and live folder listings |
| EYDD-SRC-E02 | 2026-12-12 | EYDD-SRC-04: no catalog lead recorded → afterstory lead only; continuity and inspection unchanged | External listings above; no package inspected |

No source lock, page map or reading exists.
