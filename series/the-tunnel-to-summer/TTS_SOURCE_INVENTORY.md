---
title: "The Tunnel to Summer, the Exit of Goodbyes — source inventory"
series: the-tunnel-to-summer
artifact_id: TTS_SOURCE_INVENTORY
artifact_type: source_inventory
generation: TTS-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-tunnel-to-summer/TTS_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-26 Calibre import manifest and the 2026-12-26 Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its one subfolder, "Main Series". No EPUB was opened. The folder holds no Markdown Calibre import record, no audit manifest and no audit report. The propagation manifest reports one live Drive entry for the expected filename, Drive IDs and byte counts verified, and SHA-256 values taken from the local source and copy. Those are import claims, not an integrity check rerun here. The live listing showed the one EPUB in the "Main Series" subfolder, with a byte count matching both manifests (8,392,777 bytes).

One lane is present: one Japanese EPUB. The Calibre record gives the title 夏へのトンネル、さよならの出口, language `ja`, category "Novels" and subcategory "Main Series", and records 91,095 kana characters in the EPUB body. That count is an import measurement consistent with a substantial Japanese prose text; it is not a reading. Neither manifest records package metadata beyond title and language: no creator string, creator role, publisher, label or imprint, identifier, publication date, image count or packaging check.

| Unit | Calibre record title | Drive filename label | Package size |
|---|---|---|---|
| V01 | 夏へのトンネル、さよならの出口 | The Tunnel to Summer, the Exit of Goodbyes [Japanese] | 8,392,777 bytes |

V01 is the project's label for the single supplied package. The import records no volume number, and the title carries none.

The Calibre library path gives the author-sort folder only as the Latin string "Ba Mu Mi", and the file stem as "Xia henotonneru, sayonaranoChu". Both come from the library's ASCII transliteration, which renders kanji by Chinese readings. They are not creator metadata and are not used as a name. General knowledge, not checked here, gives the author as 八目迷, the publisher as 小学館 in its ガガガ文庫 light-novel label, the illustrator as くっか, and first publication in 2019. None of this appears in any record read. Author, illustrator, publisher, label and date are recorded only from inspected colophon or credits, or from a separately admitted bibliographic source.

Media is recorded as LIGHT_NOVEL on the strength of that unchecked label expectation. The Drive category "Novels" does not distinguish light novels from general fiction. The project method is a prose method (TEXT lane, with STILL_IMAGE for any illustrations) either way. If the colophon shows a general-fiction label, the routing descriptor's media value is corrected through the descriptor.

The package is about 8.4 MB. That is large for a reflowable prose EPUB alone and may reflect illustrations, image-rendered pages or embedded fonts, but layout, image classes and counts, chapter structure and completeness are all unverified. Genre, premise, narrator, narrative mode, the people in the story and their ages were not checked against any source. The title's wording and a general-knowledge premise expectation are recorded in the method as expectations only.

"The Tunnel to Summer, the Exit of Goodbyes" is the English label of the Drive folder and filename. Whether it corresponds to an official English title was not checked, and it is not source text.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| TTS-JP-V01-W01 | Main | V01 | Japanese light-novel EPUB (single package) | LISTED | NONE / NONE |

One supplied volume is not a claim that the work is complete in one volume, or that no sequel, short story or side material exists. The "Main Series" subfolder name is the import's filing slot, not evidence that other series components exist or do not.

## Excluded and related material

General knowledge, not checked here, holds that the novel was adapted as an animated feature film and as a manga, and that translations exist. None of these is supplied. Any adaptation in another medium, any English or other translation, serialization or web versions, store-exclusive bonus stories not in this package, publisher or retailer blurbs, award commentary not printed in the package, reviews and web synopses are excluded. The film is the most widely known of these and the most likely contamination route: its staging, casting, dialogue, music, tunnel design and ending cannot fill or correct the prose. The author's other works are excluded as evidence; expectations drawn from them (recurring settings, premises or character types) are a named contamination risk. Legends or folklore about places where time runs differently are external context only. Each excluded item would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| TTS-SRC-01 | One package listed; content unreviewed | No narrative, premise or completeness claim |
| TTS-SRC-02 | Immutable witness binding, spine order and chapter map pending | Bind the alias, the actual spine order and the chapter/section crosswalk |
| TTS-SRC-03 | Layout unverified; package size leaves reflowable prose, image-rendered sections or heavy images all open | Verify layout before any page claim; the locator grammar adjusts if fixed-layout or image-rendered sections exist |
| TTS-SRC-04 | Images and apparatus unclassified; image count not recorded by the import | Separate cover, colour inserts, interior illustrations, character introductions, afterword, award notes, bonus material and previews, with spoiler horizons and placement |
| TTS-SRC-05 | No creator, role, publisher, label, identifier or date in any record read; Calibre path romanization set aside | Confirm from colophon or credits; do not attribute prose or illustration, or fix the label, from general knowledge |
| TTS-SRC-06 | Descriptor media LIGHT_NOVEL rests on an unchecked label expectation | Confirm the label at first inspection; correct the descriptor if the expectation fails |
| TTS-SRC-07 | No import-level packaging check (ZIP CRC, manifest resources) recorded for this package | Verify package integrity at binding |
| TTS-SRC-08 | Film and manga adaptations (unchecked), translations, summaries and other works excluded | New witness and comparison scope required; film-contamination check at every tranche and checkpoint |
| TTS-SRC-09 | Japanese TEXT and STILL_IMAGE inspection capability unprobed | Verify adequate prose, ruby and illustration inspection |
| TTS-SRC-10 | Ages of any people in the story unknown; possible sensitive content unassessed | Method age, consent and sensitive-content gate applies from the first inspected passage |
| TTS-SRC-11 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, unit, language/edition/publisher/label, immutable private binding, integrity/transport, ordered spine map with chapter labels, layout verification, image map and classes, apparatus, authorization and actual inspection (prose and illustrations separately). Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| TTS-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 Calibre import manifest, 2026-12-26 Drive propagation manifest and live folder listings |

No source lock, spine map or reading exists.
