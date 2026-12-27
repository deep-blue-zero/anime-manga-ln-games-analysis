---
title: "Otaku Doryo to Giso Kekkon — source inventory"
series: otaku-doryo-to-giso-kekkon
artifact_id: ODGK_SOURCE_INVENTORY
artifact_type: source_inventory
generation: ODGK-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese main-series volumes 01-04 import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/otaku-doryo-to-giso-kekkon/ODGK_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, its import manifest and the Drive propagation manifest in the series' primary-source folder, and the live folder listing. No EPUB was opened. The import manifest reports, for each package, a passed archive CRC check, passed manifest-resource check, no packaging warnings and an image count equal to its spine image count. The propagation manifest reports that each file was listed once by its expected name in the target folder and that byte sizes matched the audited local files. Those are import claims, not a narrative inspection rerun here. The live listing at bootstrap showed the four EPUBs in the folder's main-series subfolder with byte sizes matching the manifests. No separate audit manifest or audit report was present in the folder.

One lane is present: Japanese EPUBs whose package metadata gives the publisher as 株式会社ＫＡＤＯＫＡＷＡ (KADOKAWA) and the language as Japanese.

- **Main series** — オタク同僚と偽装結婚した結果、毎日がメッチャ楽しいんだけど！ volumes 1–4, embedded titles numbered （１）–（４）. Each package lists the same three creator strings, 「七十　ななそ」, 「コイル」 and 「雪子」 (the first with a full-width space as embedded), with no roles. The packages report 171, 185, 169 and 185 images for volumes 1–4 respectively.

The package metadata carries no publication dates. The image counts suggest fixed-layout comic volumes, but page completeness, apparatus, chapter structure and reading order are unverified. General bibliographic knowledge suggests that the comic adapts a prose original by one of the credited names, with character designs by another, and is drawn by the third; the metadata does not say so and this has **not** been checked. The method treats every role assignment as unverified until the volumes' own credits are inspected.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| ODGK-JP-V01-W01 | Main | V01 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ODGK-JP-V02-W01 | Main | V02 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ODGK-JP-V03-W01 | Main | V03 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ODGK-JP-V04-W01 | Main | V04 | Japanese tankobon EPUB | LISTED | NONE / NONE |

Volume 4 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

The prose original, if one exists as expected, is not supplied and is excluded. It is the most likely source of contamination: remembered narration, interior monologue, scene order or events that the comic omits or alters cannot fill or "correct" manga evidence. The alias prefix `ODGK-LN-` is reserved for a prose witness; supplying one would open a separate lane with its own horizon and a comparison scope, never a supplement to the manga lane. Any other adaptation (none was checked), English or other translations, magazine or web serialization, retailer or publisher blurbs, web synopses and fan wikis are also excluded. Each would need a new witness row and an explicit comparison scope.

The title is paratext. Its premise (a pretended marriage between otaku coworkers) is recorded as an expectation for the first inspection to confirm or revise, not as a source fact.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| ODGK-SRC-01 | Four packages listed, content unreviewed | No narrative or completeness claim |
| ODGK-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| ODGK-SRC-03 | Chapter structure, layout, colour pages and spreads unverified | Verify before any form claim; confirm or revise the locator grammar |
| ODGK-SRC-04 | Apparatus unclassified | Separate covers, colour inserts, character introductions, afterwords, bonus pages, notices and previews, with spoiler horizons |
| ODGK-SRC-05 | Creator roles unassigned in metadata; adaptation relationship an unverified expectation | Record roles only from the volumes' own credits; no claim about the prose original from metadata |
| ODGK-SRC-06 | Prose original, other adaptations, translations and synopses excluded | New witness, separate lane and comparison scope required; contamination check at every checkpoint |
| ODGK-SRC-07 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page and lettering inspection |
| ODGK-SRC-08 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus, credits as printed, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| ODGK-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record and manifest, propagation manifest and live folder listing |

No source lock, page map or reading exists.
