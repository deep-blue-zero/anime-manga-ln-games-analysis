---
title: "Daijoubu no Uta — source inventory"
series: daijoubu-no-uta
artifact_id: DJU_SOURCE_INVENTORY
artifact_type: source_inventory
generation: DJU-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese main-series volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/daijoubu-no-uta/DJU_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-30 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live folder listing. No EPUB was opened. The propagation manifest reports that local source SHA-256 values matched and that each file had a unique filename in the expected parent folder and a matching byte size; those are import claims, not a narrative inspection rerun here. The live listing shows the four packages in the folder's main-series subfolder at the byte sizes the manifests record.

One lane is present: Japanese EPUBs of 大丈夫の唄, package titles 大丈夫の唄（１）–（４）, creator metadata 日下直子, publisher metadata マンガボックス, language `ja`. The packages report 152, 152, 150 and 176 spine images for volumes 1–4, and the import recorded no packaging warnings. The package metadata carries no publication dates.

The image-only packages and the publisher's identity as a manga platform support classifying the work as manga. Page completeness, apparatus, reading order, release format and colour are unverified. The larger image count of volume 4 is recorded, not interpreted.

## Edition and title questions

- **Release format.** マンガボックス is a digital publisher. Whether these volumes present conventional pages or images derived from a vertical-scroll release, and whether a print edition corresponds to them, was not checked. The method's locator grammar depends on the answer.
- **Colour.** Monochrome, full colour or mixed is unknown.
- **Title.** The romanization "Daijoubu no Uta" is the import's label. 大丈夫 has more than one conventional reading and sense, and its reading in this title is unverified until ruby, cover or colophon evidence in the witness settles it. The stable slug does not change if the verified reading differs. The original Calibre filenames transliterate the title and creator name with non-Japanese readings, so they are not evidence of either romanization.
- **Genre and subject.** Unknown. Nothing in the metadata states them, and none is assumed.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| DJU-JP-V01-W01 | Main | V01 | Japanese EPUB, format unverified | LISTED | NONE / NONE |
| DJU-JP-V02-W01 | Main | V02 | Japanese EPUB, format unverified | LISTED | NONE / NONE |
| DJU-JP-V03-W01 | Main | V03 | Japanese EPUB, format unverified | LISTED | NONE / NONE |
| DJU-JP-V04-W01 | Main | V04 | Japanese EPUB, format unverified | LISTED | NONE / NONE |

Volume 4 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

Platform chapter pages and their numbering, store and platform descriptions, reviews, English or other translations and any adaptation are not supplied and are excluded. Whether an adaptation exists was not checked. Outside descriptions of the story are the most likely contamination route because they can supply a premise, cast or outcome before the pages do; they cannot fill or "correct" manga evidence. Each excluded class would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| DJU-SRC-01 | Four packages listed, content unreviewed | No narrative or completeness claim |
| DJU-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| DJU-SRC-03 | Release format (page or scroll-derived) unverified | Verify before any form claim; record the locator grammar in use |
| DJU-SRC-04 | Colour state unverified | Record monochrome, colour or mixed per volume before any colour claim |
| DJU-SRC-05 | Title reading and sense unverified | Settle from witness ruby, cover or colophon; no thematic premise from the title |
| DJU-SRC-06 | Apparatus unclassified | Separate covers, colour inserts, introductions, afterwords, bonus pages and previews, with spoiler horizons |
| DJU-SRC-07 | Platform chapters, descriptions, translations and adaptations excluded | New witness and comparison scope required; contamination check at every checkpoint |
| DJU-SRC-08 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page and lettering inspection |
| DJU-SRC-09 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, format and colour verification, title-reading evidence, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| DJU-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-30 import record, import manifest, propagation manifest and live folder listing |

No source lock, page map or reading exists.
