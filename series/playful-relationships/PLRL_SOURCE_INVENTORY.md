---
title: "Playful Relationships — source inventory"
series: playful-relationships
artifact_id: PLRL_SOURCE_INVENTORY
artifact_type: source_inventory
generation: PLRL-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese light-novel volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/playful-relationships/PLRL_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its ebook subfolder. No EPUB was opened. The propagation manifest reports that each file was listed once by its expected name in the target folder, that byte sizes matched the audited local files and that SHA-256 values came from local verification; the import manifest reports passed ZIP CRC and manifest-resource checks and no packaging warnings for each package. Those are import claims, not a narrative inspection rerun here. The live listing showed the four EPUBs in the ebook subfolder with sizes matching the manifests.

One lane is present: four Japanese EPUBs whose package metadata gives publisher 株式会社ＫＡＤＯＫＡＷＡ, language `ja`, and creators 葵　せきな and 深崎　暮人 (metadata strings as recorded; no normalization applied). The import manifest labels the medium "light novel".

| Volume | Package title | Images reported (all / in spine) |
|---|---|---|
| V01 | あそびのかんけい | 16 / 16 |
| V02 | あそびのかんけい２ | 18 / 18 |
| V03 | あそびのかんけい３ | 18 / 18 |
| V04 | あそびのかんけい４ | 17 / 17 |

The package metadata carries no publication dates and no creator roles. That the first creator wrote the prose and the second drew the illustrations is a general bibliographic expectation, not a verified fact; the colophon or credits must confirm it. The imprint or label within the publisher is not recorded and was not checked. The low image counts are consistent with reflowable prose plus a cover, colour inserts and interior illustrations rather than page images, but layout, image classes, chapter structure and completeness are unverified. Genre and premise are unknown at bootstrap; the title's wording is not evidence of either.

"Playful Relationships" is the English label of the Drive folder and file names. Whether it corresponds to any official English title was not checked, and it is not source text. The Calibre library's author sort renders the first creator's name in a romanization that differs from the package creator field; the package field is used here.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| PLRL-JP-V01-W01 | Main | V01 | Japanese light-novel EPUB | LISTED | NONE / NONE |
| PLRL-JP-V02-W01 | Main | V02 | Japanese light-novel EPUB | LISTED | NONE / NONE |
| PLRL-JP-V03-W01 | Main | V03 | Japanese light-novel EPUB | LISTED | NONE / NONE |
| PLRL-JP-V04-W01 | Main | V04 | Japanese light-novel EPUB | LISTED | NONE / NONE |

Volume 4 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

Any adaptation in another medium (manga, anime, audio drama or other; whether any exists was not checked), any English or other translation, web or magazine serialization, store-exclusive bonus stories not in these packages, reviews and web synopses are not supplied and are excluded. The creators' other works are excluded as evidence; expectations about the author's comic style or the illustrator's other characters drawn from those works are a named contamination risk. Each excluded item would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| PLRL-SRC-01 | Four packages listed, content unreviewed | No narrative or completeness claim |
| PLRL-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/section crosswalk |
| PLRL-SRC-03 | Reflowable-prose layout is an unverified expectation | Verify layout before any page claim; locator grammar adjusts if fixed-layout sections exist |
| PLRL-SRC-04 | Images and apparatus unclassified | Separate cover, colour inserts, interior illustrations, character introductions, afterword, bonus stories and previews, with spoiler horizons and placement |
| PLRL-SRC-05 | Creator roles, imprint and publication dates unverified | Confirm from colophon or credits; do not attribute prose or illustration from general knowledge |
| PLRL-SRC-06 | Adaptations, translations, summaries and other works excluded | New witness and comparison scope required; contamination check at every checkpoint |
| PLRL-SRC-07 | Japanese TEXT and STILL_IMAGE inspection capability unprobed | Verify adequate prose, ruby and illustration inspection |
| PLRL-SRC-08 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, unit, language/edition/publisher/imprint, immutable private binding, integrity/transport, ordered spine map with chapter labels, layout verification, image map and classes, apparatus, authorization and actual inspection (prose and illustrations separately). Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| PLRL-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record, import manifest, propagation manifest and live folder listings |

No source lock, spine map or reading exists.
