---
title: "Shitto Tantei no Hebiya-san — source inventory"
series: shitto-tantei-no-hebiya-san
artifact_id: STH_SOURCE_INVENTORY
artifact_type: source_inventory
generation: STH-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese light-novel volumes 01-03 import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/shitto-tantei-no-hebiya-san/STH_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-26 Calibre import manifest and the 2026-12-26 Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. The folder holds no dated Calibre import record, audit manifest or audit report. No EPUB was opened. The import manifest reports, for each package, Japanese language metadata, a count of kana found in the EPUB body, the byte size and a digest, and that the local copy was made; unlike some other imports it records no creator, publisher, identifier, date, spine image count, ZIP CRC result or packaging-warning field. The propagation manifest states that there is one live Drive entry per expected filename, that Drive IDs and byte counts were verified, and that its SHA-256 values are local source and copy hashes. Those are import claims, not a narrative inspection rerun here. The live listing shows the same three filenames in the main-series subfolder with byte sizes equal to the recorded ones.

One lane is present: three Japanese EPUBs, language metadata `ja`, filed by the import under its "Novels" category and "Main Series" subfolder. Titles are given as the manifest text renders them:

| Volume | Package title | Package size | Import-reported kana in body |
|---|---|---|---|
| V01 | 嫉妬探偵の蛇谷さん | 11.8 MB | 91,383 |
| V02 | 嫉妬探偵の蛇谷さん ２ | 10.8 MB | 96,030 |
| V03 | 嫉妬探偵の蛇谷さん ３ | 10.5 MB | 98,099 |

The kana counts are an import-time language check, not a text inspection or a word count; they are recorded only to show that each package holds Japanese prose of similar extent. The volume numbers come from the package titles and the Drive labels; publication order and dates are unverified.

The supplied manifests name no creator, illustrator, publisher or label. The Calibre library path embedded in the import manifest files the books under an author folder whose name is a Chinese-pinyin transliteration of a kanji name rather than a Japanese reading; it is not a package creator field, it is not used as the author's name, and the creator's name in its own script is unverified. Creator roles, the publisher and the imprint must come from the colophon or credits at binding.

Media is recorded as LIGHT_NOVEL provisionally. The import's "Novels" category does not distinguish light novels from general fiction, and no label is recorded. Package sizes of 10.5–11.8 MB are large for text-only Japanese prose packages of this extent and suggest substantial image content (cover, colour inserts or interior illustrations), which is typical of light-novel packaging but not proof of it. Whether the packages are reflowable or fixed layout, whether any prose is rendered as images, what the images are, and the chapter structure are unverified. Genre and premise are unknown at bootstrap; the title's wording (嫉妬 "jealousy", 探偵 "detective", a person named 蛇谷 with さん) is not evidence of either.

"Shitto Tantei no Hebiya-san" is the romanized label of the Drive folder and file names. Whether an official English title exists was not checked, and the label is not source text.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| STH-JP-V01-W01 | Main | V01 | Japanese light-novel EPUB (classification provisional) | LISTED | NONE / NONE |
| STH-JP-V02-W01 | Main | V02 | Japanese light-novel EPUB (classification provisional) | LISTED | NONE / NONE |
| STH-JP-V03-W01 | Main | V03 | Japanese light-novel EPUB (classification provisional) | LISTED | NONE / NONE |

Volume 3 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

Any adaptation in another medium (manga, anime, audio drama or other; whether any exists was not checked), any English or other translation, web or magazine serialization, store-exclusive bonus stories not in these packages, reviews and web synopses are not supplied and are excluded. The creators' other works are excluded as evidence; expectations drawn from them, from detective or romantic-comedy genre convention, or from the title's wording are a named contamination risk. Each excluded item would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| STH-SRC-01 | Three packages listed, content unreviewed | No narrative or completeness claim |
| STH-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/section crosswalk |
| STH-SRC-03 | Reflowable-prose layout and image content are unverified expectations | Verify layout and image content before any page or illustration claim; locator grammar adjusts if fixed-layout sections exist |
| STH-SRC-04 | Images and apparatus unclassified | Separate cover, colour inserts, interior illustrations, character introductions, afterword, bonus stories and previews, with spoiler horizons and placement |
| STH-SRC-05 | Creator, illustrator, publisher, imprint and dates absent from the supplied manifests; LIGHT_NOVEL classification provisional | Confirm from colophon or credits; do not attribute prose or illustration from general knowledge; revise media through the routing descriptor if the classification is wrong |
| STH-SRC-06 | Adaptations, translations, summaries and other works excluded | New witness and comparison scope required; contamination check at every checkpoint |
| STH-SRC-07 | Japanese TEXT and STILL_IMAGE inspection capability unprobed | Verify adequate prose, ruby and illustration inspection |
| STH-SRC-08 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |
| STH-SRC-09 | No import record, audit manifest or audit report in the folder; package integrity checks (ZIP, manifest resources) not recorded by the import | Verify package integrity and digest at binding before admission |

## Update and history

Required witness fields: alias, unit, language/edition/publisher/imprint, immutable private binding, integrity/transport, ordered spine map with chapter labels, layout verification, image map and classes, apparatus, authorization and actual inspection (prose and illustrations separately). Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| STH-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 import manifest, 2026-12-26 propagation manifest and live folder listings |

No source lock, spine map or reading exists.
