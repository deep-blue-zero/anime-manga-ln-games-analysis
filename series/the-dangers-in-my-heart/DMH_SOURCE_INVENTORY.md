---
title: "The Dangers in My Heart — source inventory"
series: the-dangers-in-my-heart
artifact_id: DMH_SOURCE_INVENTORY
artifact_type: source_inventory
generation: DMH-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls, two-part split map and source gaps only"
source_boundary: "Japanese main-series volumes 01-14 Calibre import and Drive propagation metadata verified (V01 and V12 whole EPUBs; twelve volumes as two-part CBZ page-image derivatives); no narrative admission or inspection"
canonical_home: series/the-dangers-in-my-heart/DMH_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-26 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its `Main Series` subfolder. No EPUB or CBZ was opened. The import record states that each copy passed a ZIP integrity check and matched its Calibre source by SHA-256; the propagation manifest states that Drive filenames, uniqueness and byte counts were verified, that its SHA-256 values were computed locally, and that the CBZ files preserve all original page images byte for byte in EPUB spine order. Those are import claims, not an inspection rerun here. The live listing shows twenty-six files under the main-series subfolder, each name and byte size equal to the propagation manifest's record, and no other files; the series folder holds only that subfolder and the three metadata files.

One lane is present: the main series, fourteen Japanese collected volumes.

Title. The Calibre manifest records each volume's original title as 僕の心のヤバイやつ followed by its number (full-width digits for volumes 1–9, half-width for 10–14), and the series field as "The Dangers in My Heart". Drive filenames use "The Dangers in My Heart - Volume NN [Japanese]". The canonical title is therefore The Dangers in My Heart / 僕の心のヤバイやつ. The English title is the library's label; no English edition is supplied.

Creator. Every record carries the single author value "Norio Sakurai" in Latin script. No Japanese-script creator name is recorded, and no package records whether that person wrote, drew or originated the work, so no role is assigned. The Calibre library folder name generated for the creator is a machine transliteration, not a name reading.

Publisher, dates and edition. No publisher, label, publication date or edition value is recorded in any manifest. They are unrecorded, not merely unverified. The Calibre records were added on 2026-12-24; that is an import date, not a publication date.

Language and medium. The import record describes the set as Japanese manga and every filename carries "[Japanese]"; no language metadata field is recorded. The original EPUBs range from about 100.0 MB to 135.6 MB.

Content. The routing instruction for this bootstrap states that the main characters are middle-school students. No package rating or age category is recorded, and nothing about content or characters was observed. Ages and school status are UNVERIFIED; the method's minor-protection content gate applies from first inspection as a precaution.

## Drive form and the two-part split

On Drive, volumes 01 and 12 are whole EPUBs whose recorded byte size and SHA-256 equal those of the Calibre source. Volumes 02–11 and 13–14 are each supplied as two CBZ files, "Part 1 of 2" and "Part 2 of 2", page-image derivatives of the original EPUB; the propagation manifest states that the full original EPUBs are stored locally. The import record's sentence that the original EPUBs are in `Main Series` is therefore accurate only of the local folder: on Drive, twelve of the fourteen volumes are present only in their CBZ form. Which form an alias is bound to is a binding decision recorded per witness.

The propagation manifest records, for each split volume, the page-image range each part holds. Part 2 begins on the page after part 1 ends in every case, so no gap or overlap is recorded; this is a manifest claim until verified.

| Source alias | Part 1 images | Part 2 images | Recorded total |
|---|---|---|---|
| DMH-JP-V01-W01 | whole EPUB | — | not recorded |
| DMH-JP-V02-W01 | 1–81 | 82–168 | 168 |
| DMH-JP-V03-W01 | 1–85 | 86–168 | 168 |
| DMH-JP-V04-W01 | 1–84 | 85–168 | 168 |
| DMH-JP-V05-W01 | 1–83 | 84–168 | 168 |
| DMH-JP-V06-W01 | 1–80 | 81–168 | 168 |
| DMH-JP-V07-W01 | 1–91 | 92–185 | 185 |
| DMH-JP-V08-W01 | 1–93 | 94–184 | 184 |
| DMH-JP-V09-W01 | 1–94 | 95–184 | 184 |
| DMH-JP-V10-W01 | 1–73 | 74–152 | 152 |
| DMH-JP-V11-W01 | 1–81 | 82–168 | 168 |
| DMH-JP-V12-W01 | whole EPUB | — | not recorded |
| DMH-JP-V13-W01 | 1–93 | 94–186 | 186 |
| DMH-JP-V14-W01 | 1–93 | 94–184 | 184 |

The recorded totals (2,083 page images across the twelve split volumes) suggest fixed-layout comic volumes, but page completeness, chapter structure, apparatus, colour pages and reading order are unverified. Whether the CBZ parts hold every image the EPUB spine references, and nothing else, is unverified. The variation in counts (152 in volume 10, 185–186 in volumes 07 and 13) is unexplained and carries no story inference. A CBZ carries no EPUB navigation document, so chapter labels for split volumes must come from the pages or from the bound original.

## Witness rows

| Source alias | Lane | Unit | Witness class | Drive form | Present | Admitted / inspected |
|---|---|---|---|---|---|---|
| DMH-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | Whole EPUB | LISTED | NONE / NONE |
| DMH-JP-V02-W01 | Main | V02 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V03-W01 | Main | V03 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V04-W01 | Main | V04 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V05-W01 | Main | V05 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V06-W01 | Main | V06 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V07-W01 | Main | V07 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V08-W01 | Main | V08 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V09-W01 | Main | V09 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V10-W01 | Main | V10 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V11-W01 | Main | V11 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V12-W01 | Main | V12 | Japanese collected-volume EPUB | Whole EPUB | LISTED | NONE / NONE |
| DMH-JP-V13-W01 | Main | V13 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |
| DMH-JP-V14-W01 | Main | V14 | Japanese collected-volume page images | Two CBZ parts; original EPUB local | LISTED | NONE / NONE |

Volume 14 is the latest supplied volume. Whether fourteen volumes are the complete work in this edition, and whether any side story, extra or later material exists outside them, was not checked.

## Excluded and related material

Any adaptation (general knowledge, not checked here, holds that an anime adaptation exists), translations, magazine or app serialization instalments, other print or digital editions, store and catalog pages, publisher blurbs, reader reviews, outside synopses and the creator's other works are not supplied and are excluded. Because an adaptation would be widely seen, remembered adaptation scenes are the most likely source of contamination, followed by outside synopses and expectations drawn from the title; none can fill or "correct" manga evidence. Each excluded source would need a new witness row and an explicit comparison scope.

A preview of a later volume, if a package contains one, is unadmitted later-horizon apparatus. It cannot supply earlier-volume evidence or establish a later state.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| DMH-SRC-01 | Fourteen volumes listed as twenty-six Drive files, content unreviewed | No narrative or completeness claim |
| DMH-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias to a named form (local original EPUB or Drive form), its actual order and a chapter crosswalk, including chapters that cross a part or volume boundary |
| DMH-SRC-03 | Twelve volumes on Drive only as two-part CBZ derivatives; byte-preservation is an import claim | Part-pair integrity before admission: both parts present, numbering contiguous, no gap or overlap, count matched to the original EPUB where available |
| DMH-SRC-04 | Witness form differs: volumes 01 and 12 whole EPUBs, the rest CBZ pairs | Confirm render basis and image quality match before any cross-volume form comparison |
| DMH-SRC-05 | Import record places originals in `Main Series`; Drive holds CBZ parts for twelve volumes | Read as the local folder; record the form actually bound |
| DMH-SRC-06 | Creator recorded only as Latin-script "Norio Sakurai"; roles unrecorded | Assign roles and script forms only from inspected credits pages |
| DMH-SRC-07 | Publisher, label, dates and edition unrecorded | Record only from inspected apparatus or a separately admitted bibliographic source |
| DMH-SRC-08 | Page-image counts vary (152–186); none recorded for volumes 01 and 12 | Establish actual counts at binding; no story inference from counts |
| DMH-SRC-09 | Apparatus unclassified | Separate covers, colour pages, tables of contents, character introductions, credits, author's notes, afterwords, bonus pages, publisher material and previews, with spoiler horizons |
| DMH-SRC-10 | Characters' ages and school status unverified; routing instruction states the main characters are middle-school students | Minor-protection content gate from first inspection; ages recorded only as the pages state them |
| DMH-SRC-11 | Adaptation, translations, catalog pages and outside synopses excluded | New witness and comparison scope required; contamination check at every checkpoint |
| DMH-SRC-12 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering and handwritten-text inspection |
| DMH-SRC-13 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, bound form (EPUB or CBZ pair), immutable private binding, integrity/transport, part map where split, ordered image map with chapter labels, credits as printed, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → PART_PAIR_VERIFIED (split volumes only) → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes, forms or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| DMH-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 import record, Calibre import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
