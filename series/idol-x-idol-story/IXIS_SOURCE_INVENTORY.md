---
title: "IDOL x IDOL STORY! — source inventory"
series: idol-x-idol-story
artifact_id: IXIS_SOURCE_INVENTORY
artifact_type: source_inventory
generation: IXIS-G1
version: "1.1"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Run IXIS-RUN-20261228-V01-V12: Japanese collected volumes V01-V12; each volume admitted at its own frontier; see the entrypoint for the committed high-water mark"
canonical_home: series/idol-x-idol-story/IXIS_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-12-10 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values matched and that the Drive listing verified a unique filename, parent and size for each file; those are import claims, not a narrative inspection rerun here. The live listing shows the same twelve filenames under the main-series subfolder with byte sizes equal to the recorded ones, and no other narrative files or subfolders.

One lane is present: twelve Japanese EPUBs, ＩＤＯＬ×ＩＤＯＬ ＳＴＯＲＹ！ volumes 1–12 (package titles in full-width characters with a 巻 volume number), creator metadata 得能正太郎, publisher metadata 芳文社 (Houbunsha), language metadata `ja`. The manifest records no packaging warnings for any package. It reports 217 package images for volume 2 and 203 for each of the other eleven volumes.

The package metadata carries no publication dates. The image counts suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages and reading order are unverified. Volume 2's fourteen extra images are unexplained; they may be apparatus, colour pages or an edition variant, and are not interpreted until binding. Many works from this publisher are four-panel strip manga; whether these volumes use that format, and whether they mix strips with full-page sequences, has **not** been verified. The title makes idol work the declared subject; nothing else about the story was checked.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| IXIS-JP-V01-W01 | Main | V01 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / NONE |
| IXIS-JP-V02-W01 | Main | V02 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V03-W01 | Main | V03 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V04-W01 | Main | V04 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V05-W01 | Main | V05 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V06-W01 | Main | V06 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V07-W01 | Main | V07 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V08-W01 | Main | V08 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V09-W01 | Main | V09 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V10-W01 | Main | V10 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V11-W01 | Main | V11 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V12-W01 | Main | V12 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |

Volume 12 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming, and whether any spin-off or anthology exists, was not checked.

## Excluded and related material

Whether this work has an anime, game, stage, voice-drama or music adaptation was not checked. Any such adaptation, recording or tie-in is excluded; remembered staging, voice acting, song audio or lyrics from a recording cannot fill or "correct" manga evidence. English or other translations, magazine serialization, anthology or guest material and the creator's other works are also excluded. Each would need a new witness row and an explicit comparison scope.

The corpus holds other idol projects (for example Gakuen Idolmaster, IDOLY PRIDE and the Cinderella Girls roots). They are separate works with separate roots. Because their industry models, unit structures and performance conventions are familiar inside this corpus, they and general idol-genre templates are the most likely sources of contamination here, alongside web summaries and the creator's other works.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| IXIS-SRC-01 | Twelve packages bound; content reviewed volume by volume | No claim beyond the inspected volumes; no completeness claim |
| IXIS-SRC-02 | Digest, spine order, facing pages and image occurrences bound for all twelve; chapter maps made at each volume's inspection | Chapter crosswalk recorded in each reading |
| IXIS-SRC-03 | Probe pages show continuous-page layout; whole-volume format settled at the V01 checkpoint | Verify panel/strip structure, full-page sequences, colour pages and spreads before any form claim |
| IXIS-SRC-04 | Volume 02 reports 217 images against 203 elsewhere | Identify the extra images at binding; record any edition variant before comparing volumes |
| IXIS-SRC-05 | Apparatus unclassified | Separate covers, colour inserts, character or unit profiles, afterwords, bonus strips, guest pages and previews, with spoiler horizons |
| IXIS-SRC-06 | Adaptations, recordings, translations and other idol works excluded | New witness and comparison scope required; contamination check at every checkpoint |
| IXIS-SRC-07 | Principal and foundation reviewer each read lettering and furigana on the probe pages; every later participant is probed by its own page transcriptions | Verify adequate STILL_IMAGE page, lettering and lyric inspection |
| IXIS-SRC-08 | Owner run IXIS-RUN-20261228-V01-V12 active | Scope V01–V12 only |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with strip/chapter labels, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| IXIS-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-10 import record, Calibre import manifest, propagation manifest and live folder listings |

| IXIS-SRC-E02 | 2026-12-28 | V01–V12 LISTED → IDENTITY_BOUND | Principal bound each EPUB to a private SHA-256 and archive check; right-to-left progression; ordered spine equals image occurrences (203 per volume, 217 for V02; 2,450 total); all pages 1350×1920; facing-page properties read from the package. Package modified dates are not publication dates |
| IXIS-SRC-E03 | 2026-12-28 | STILL_IMAGE + Japanese TEXT route verified for principal and foundation reviewer | Probe pages V01 i0001–i0003 and i0010–i0011, read independently in separate contexts |
| IXIS-SRC-E04 | 2026-12-28 | V01 IDENTITY_BOUND → ADMITTED | Owner run IXIS-RUN-20261228-V01-V12; independent foundation review completed; lock OPEN |

Private digests, renders and paths remain in the evidence plane.
