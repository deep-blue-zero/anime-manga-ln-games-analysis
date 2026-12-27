---
title: "Shoegazer no Kanojo — source inventory"
series: shoegazer-no-kanojo
artifact_id: SGNK_SOURCE_INVENTORY
artifact_type: source_inventory
generation: SGNK-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/shoegazer-no-kanojo/SGNK_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-30 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The propagation manifest reports that each file was verified by local SHA-256, a unique Drive filename in the expected parent folder and a matching byte size; those are import claims, not a narrative inspection rerun here. The live listing shows the same three filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: three Japanese EPUBs, シューゲイザーの彼女（１）–（３）, creator metadata 葉や川いおり, publisher metadata マンガボックス, language metadata `ja`. The import manifest records no packaging warnings for any package and these spine image counts:

| Volume | Embedded title | Spine images |
|---|---|---|
| V01 | シューゲイザーの彼女（１） | 135 |
| V02 | シューゲイザーの彼女（２） | 124 |
| V03 | シューゲイザーの彼女（３） | 134 |

The package metadata carries no publication dates. The manifest records no import-medium field; MANGA is assigned from the image-based packages and the publisher label, and remains subject to the first inspection. Page completeness, apparatus, colour pages, chapter structure, reading order and whether the images are conventional right-to-left pages or a vertical-scroll layout divided into images are unverified. The creator metadata gives one name with no role; whether that person is both writer and artist is unverified. The Drive labels romanize the title as "Shoegazer no Kanojo". Genre and subject were not checked against any source; the title's suggestions of music and romance are recorded in the method as expectations only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| SGNK-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| SGNK-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| SGNK-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | LISTED | NONE / NONE |

Volume 3 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

No adaptation, translation, magazine or app serialization, per-episode release, print edition, soundtrack or other recording, guidebook, interview or outside synopsis is supplied; all are excluded, and whether an adaptation exists was not checked. Real shoegaze music, its bands and records, and the conventions of music or romance stories are outside knowledge that may frame a question but never supply a sound, a meaning or a missing event. Other band and music works analyzed elsewhere in this corpus are not evidence for this work; cross-series comparison belongs under `studies/`, not in this project's readings. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| SGNK-SRC-01 | Three packages listed, content unreviewed | No narrative or completeness claim |
| SGNK-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| SGNK-SRC-03 | Layout (conventional pages or vertical scroll) unverified | Record at first inspection; the first-volume review fixes the locator grammar and the applicable form devices |
| SGNK-SRC-04 | Music subject, relationship frame and genre are unverified title expectations | First-volume review confirms, revises or retires the music and relationship-frame homes |
| SGNK-SRC-05 | Creator role unverified | Record any story or art credit from inspected apparatus before attributing roles |
| SGNK-SRC-06 | Apparatus unclassified | Separate covers, colour inserts, tables of contents, character introductions, author's notes, afterwords, bonus pages and previews, with spoiler horizons |
| SGNK-SRC-07 | Colour pages, spreads and reading order unverified | Verify layout, facing pages and colour before any spread, page-turn, scroll or colour claim |
| SGNK-SRC-08 | Adaptations, translations, serialization, recordings, outside summaries and other corpus works excluded | New witness and comparison scope required; contamination check at every checkpoint |
| SGNK-SRC-09 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering, ruby, Latin-script and handwritten-text inspection |
| SGNK-SRC-10 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout (page or scroll) and colour verification, apparatus classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| SGNK-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-30 import record, import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
