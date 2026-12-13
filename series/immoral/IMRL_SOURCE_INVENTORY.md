---
title: "Immoral — source inventory"
series: immoral
artifact_id: IMRL_SOURCE_INVENTORY
artifact_type: source_inventory
generation: IMRL-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-28 metadata verified; no narrative admission or inspection"
canonical_home: series/immoral/IMRL_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values matched and that the Drive read-back found each expected filename once with matching file ID, size and EPUB type; those are import claims, not a narrative inspection rerun here. The live listing shows the same twenty-eight filenames under the main-series subfolder, each with a byte size equal to the recorded one, and no other files.

One lane is present: twenty-eight Japanese EPUBs, package titles "Immoral ： 1" through "Immoral ： 28", language metadata `ja`, medium recorded as manga. The manifest reports a passed ZIP CRC test for each package and equal spine and image-resource counts per volume, from 95 to 108 (2,842 images in all; 2,010 in volumes 01–20 and 832 in volumes 21–28). The manifest records no edition for any volume.

Title. The manifest's Japanese title field and every embedded title use the Latin-script "Immoral"; no Japanese-script form is recorded. The project's canonical title is therefore "Immoral" alone.

Creators. Volumes 01–20 carry two creator names, 稲垣あゆみ and 梨里緒; volumes 21–28 add a third, アオイセイ. The separator between names varies across packages, and no package records which person wrote, drew or originated the work, so no role is assigned. The romanized folder names Calibre generated for these creators are machine transliterations and are not name readings.

Publisher and dates. The manifest's verification note says publisher metadata was checked, but no publisher value is recorded in any record, and the packages carry no publication dates. Publisher, label and dates are therefore unrecorded, not merely unverified.

Volume form. About a hundred images per volume suggests short digital volumes rather than standard print collected volumes, but page completeness, chapter structure, apparatus, colour pages and reading order are unverified, as is any relation to a print edition or a serialization. Volumes 08 and 09 are about 37 MB each against 17–29 MB for the others at similar image counts; the cause (resolution, colour or packaging) is unverified. The import record names a store catalog page as its source catalog; it was not followed and is not evidence.

Content. The work may contain sexual content. No package rating or age category is recorded, and nothing about content was observed; the expectation comes from the owner's routing note and the title only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| IMRL-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V06-W01 | Main | V06 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V07-W01 | Main | V07 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V08-W01 | Main | V08 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V09-W01 | Main | V09 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V10-W01 | Main | V10 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V11-W01 | Main | V11 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V12-W01 | Main | V12 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V13-W01 | Main | V13 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V14-W01 | Main | V14 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V15-W01 | Main | V15 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V16-W01 | Main | V16 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V17-W01 | Main | V17 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V18-W01 | Main | V18 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V19-W01 | Main | V19 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V20-W01 | Main | V20 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V21-W01 | Main | V21 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V22-W01 | Main | V22 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V23-W01 | Main | V23 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V24-W01 | Main | V24 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V25-W01 | Main | V25 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V26-W01 | Main | V26 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V27-W01 | Main | V27 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| IMRL-JP-V28-W01 | Main | V28 | Japanese collected-volume EPUB | LISTED | NONE / NONE |

Volume 28 is the latest supplied volume. Whether twenty-eight volumes are the complete work in this edition, and whether any side story, extra or later material exists outside them, was not checked.

## Excluded and related material

Any adaptation (audio drama, live action, animation or other), translations, magazine or app serialization instalments, other print or digital editions, store and catalog pages, publisher blurbs, reader reviews, outside synopses and the creators' other works are not supplied and are excluded. None was checked for existence. Because the title invites expectations of transgression and the work may belong to a category with strong genre conventions, outside synopses and genre expectations are the most likely source of contamination: they cannot fill or "correct" manga evidence. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| IMRL-SRC-01 | Twenty-eight packages listed, content unreviewed | No narrative or completeness claim |
| IMRL-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk, including chapters that cross volume boundaries |
| IMRL-SRC-03 | Creator roles unrecorded; third name from volume 21 | Assign roles only from inspected credits pages; record what the volume 21 credits state |
| IMRL-SRC-04 | Publisher, label and dates unrecorded | Record only from inspected apparatus or a separately admitted bibliographic source |
| IMRL-SRC-05 | Edition lineage and volume form unverified | Record any relation to print or serialization from inspected apparatus only |
| IMRL-SRC-06 | Apparatus unclassified | Separate covers, colour pages, tables of contents, credits, author's notes, afterwords and publisher material, with spoiler horizons |
| IMRL-SRC-07 | Colour pages, spreads, reading order and the larger volumes 08–09 unverified | Verify layout, facing pages, colour and resolution before any page-turn, spread or colour claim |
| IMRL-SRC-08 | Possible sexual content; no rating recorded | Apply the method's content-handling rules from first inspection; age-concern stop |
| IMRL-SRC-09 | Adaptations, translations, catalog pages and outside synopses excluded | New witness and comparison scope required; contamination check at every checkpoint |
| IMRL-SRC-10 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering and handwritten-text inspection |
| IMRL-SRC-11 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, credits as printed, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| IMRL-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record, Calibre import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
