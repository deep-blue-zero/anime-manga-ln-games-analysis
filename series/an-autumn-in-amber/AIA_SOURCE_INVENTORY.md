---
title: "An Autumn in Amber, a Zero-Second Journey — source inventory"
series: an-autumn-in-amber
artifact_id: AIA_SOURCE_INVENTORY
artifact_type: source_inventory
generation: AIA-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/an-autumn-in-amber/AIA_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-26 Calibre import manifest and the 2026-12-26 Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its one subfolder, "Main Series". No EPUB was opened. The folder holds no Markdown Calibre import record, no audit manifest and no audit report. The propagation manifest reports one live Drive entry for the expected filename, Drive IDs and byte counts verified, and SHA-256 values taken from the local source and copy. Those are import claims, not an integrity check rerun here. The live listing showed the one EPUB in the "Main Series" subfolder, with a byte count matching both manifests (7,024,833 bytes).

One lane is present: one Japanese EPUB. The Calibre record gives the title 琥珀の秋、０秒の旅, language `ja`, category "Novels" and subcategory "Main Series", and records 93,007 kana characters in the EPUB body. That count is an import measurement consistent with a substantial Japanese prose text; it is not a reading. Neither manifest records package metadata beyond title and language: no creator string, creator role, publisher, label or imprint, identifier, publication date, image count or packaging check.

| Unit | Calibre record title | Drive filename label | Package size |
|---|---|---|---|
| V01 | 琥珀の秋、０秒の旅 | An Autumn in Amber, a Zero-Second Journey [Japanese] | 7,024,833 bytes |

V01 is the project's label for the single supplied package. The import records no volume number, and the title carries none.

The recorded title writes the numeral as a full-width ０ (U+FF10). The project keeps that form wherever it quotes the record. Whether the book's own title page, cover or colophon uses the same character or a half-width 0 is unverified, and no compatibility normalization is applied to settle it.

The Calibre library path gives the author-sort folder only as the Latin string "Ba Mu Mi", and the file stem as "Hu Po noQiu , 0Miao noLu". Both come from the library's ASCII transliteration, which renders kanji by Chinese readings. They are not creator metadata and are not used as a name. General knowledge, not checked here, gives the author as 八目迷 and the publisher as 小学館 in its ガガガ文庫 light-novel label. None of this appears in any record read, and no illustrator or date is recorded or assumed. Author, illustrator, publisher, label and date are recorded only from inspected colophon or credits, or from a separately admitted bibliographic source.

Media is recorded as LIGHT_NOVEL on the strength of that unchecked label expectation. The Drive category "Novels" does not distinguish light novels from general fiction. The project method is a prose method (TEXT lane, with STILL_IMAGE for any illustrations) either way. If the colophon shows a general-fiction label, the routing descriptor's media value is corrected through the descriptor.

The package is about 7 MB. That is more than reflowable prose alone needs and may reflect illustrations, image-rendered pages or embedded fonts, but layout, image classes and counts, chapter structure and completeness are all unverified. Genre, premise, narrator, narrative mode, the people in the story and their ages were not checked against any source. The title's wording is recorded in the method as an expectation only.

"An Autumn in Amber, a Zero-Second Journey" is the English label of the Drive folder and filename. Whether it corresponds to an official English title was not checked, and it is not source text.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| AIA-JP-V01-W01 | Main | V01 | Japanese light-novel EPUB (single package) | LISTED | NONE / NONE |

One supplied volume is not a claim that the work is complete in one volume, or that no sequel, short story or side material exists. The "Main Series" subfolder name is the import's filing slot, not evidence that other series components exist or do not.

## Excluded and related material

Any adaptation in another medium (manga, film, audio drama or other; whether any exists was not checked), any English or other translation, serialization or web versions, store-exclusive bonus stories not in this package, publisher or retailer blurbs, reviews and web synopses are not supplied and are excluded. The author's other works are excluded as evidence, including any that have their own project roots in this repository. Expectations drawn from them (recurring settings, premises, seasonal titling or character types) are a named contamination risk. Each excluded item would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| AIA-SRC-01 | One package listed; content unreviewed | No narrative, premise or completeness claim |
| AIA-SRC-02 | Immutable witness binding, spine order and chapter map pending | Bind the alias, the actual spine order and the chapter/section crosswalk |
| AIA-SRC-03 | Layout unverified; package size leaves reflowable prose, image-rendered sections or heavy images all open | Verify layout before any page claim; the locator grammar adjusts if fixed-layout or image-rendered sections exist |
| AIA-SRC-04 | Images and apparatus unclassified; image count not recorded by the import | Separate cover, colour inserts, interior illustrations, maps, character introductions, afterword, bonus material and previews, with spoiler horizons and placement |
| AIA-SRC-05 | No creator, role, publisher, label, identifier or date in any record read; Calibre path romanization set aside | Confirm from colophon or credits; do not attribute prose or illustration, or fix the label, from general knowledge |
| AIA-SRC-06 | Descriptor media LIGHT_NOVEL rests on an unchecked label expectation | Confirm the label at first inspection; correct the descriptor if the expectation fails |
| AIA-SRC-07 | Recorded title uses a full-width numeral; the book's own form unverified | Record the title-page and colophon forms exactly at first inspection; no normalization |
| AIA-SRC-08 | No import-level packaging check (ZIP CRC, manifest resources) recorded for this package | Verify package integrity at binding |
| AIA-SRC-09 | Adaptations, translations, summaries and other works excluded | New witness and comparison scope required; contamination check at every checkpoint |
| AIA-SRC-10 | Japanese TEXT and STILL_IMAGE inspection capability unprobed | Verify adequate prose, ruby and illustration inspection |
| AIA-SRC-11 | Ages of any people in the story unknown; possible sensitive content unassessed | Method age, consent and sensitive-content gate applies from the first inspected passage |
| AIA-SRC-12 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, unit, language/edition/publisher/label, immutable private binding, integrity/transport, ordered spine map with chapter labels, layout verification, image map and classes, apparatus, authorization and actual inspection (prose and illustrations separately). Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| AIA-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 Calibre import manifest, 2026-12-26 Drive propagation manifest and live folder listings |

No source lock, spine map or reading exists.
