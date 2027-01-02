---
title: "The Neverending Winter, the Land of Broken Dreams — source inventory"
series: the-neverending-winter
artifact_id: TNW_SOURCE_INVENTORY
artifact_type: source_inventory
generation: TNW-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Single Japanese prose-novel EPUB metadata verified; no narrative admission or inspection"
canonical_home: series/the-neverending-winter/TNW_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-26 Calibre import manifest and Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The folder holds no dated Calibre import record in prose, no audit manifest and no audit report; the import manifest records no package metadata beyond title and language, no spine image count and no packaging check. The propagation manifest states that there is one live Drive entry per expected filename, that Drive IDs and byte counts were verified, and that its SHA-256 values are local source and copy hashes. Those are import claims, not a narrative inspection rerun here. The live listing shows one EPUB under the main-series subfolder with the recorded filename and a byte size equal to the recorded one; the series folder holds only that subfolder and the two manifests.

One lane is present: one Japanese EPUB. The import manifest gives:

| Field | Recorded value |
|---|---|
| Title | 終わらない冬、壊れた夢の国 |
| Drive filename | The Neverending Winter, the Land of Broken Dreams [Japanese].epub |
| Language metadata | `ja` |
| Import category / subfolder | Novels / Main Series |
| Package size | 12,529,070 bytes (about 12.5 MB) |
| Japanese kana counted in the EPUB body | 107,470 (import count, not verified here) |
| Author | Not recorded as a field; the import's source path carries only Calibre's ASCII transliteration "Ba Mu Mi" |
| Publisher, label, ISBN, date, volume or series number | Not recorded |

The English title is the owner's Drive folder and filename label. It is not a supplied translation and cannot establish Japanese wording, names or terms. The manifests carry no original-script author name. Calibre's transliteration romanizes each kanji by its Mandarin reading, so "Ba Mu Mi" stands for a three-character Japanese name that cannot be recovered with certainty from the string. General knowledge, not checked here, associates it with 八目迷, a novelist whose other titles appear under a light-novel label and each pair a season with a premise involving time. Other projects' records in this repository mention that name only in publisher advertisements and guest pieces inside other works; none concerns this title. The identification is an outside expectation, not a source fact, and is verified or revised from the book's own title page, colophon or apparatus.

Media is recorded as NOVEL because the import category is Novels, the kana count indicates prose, and nothing in the supplied metadata records a publisher or label. If inspection of the colophon shows a light-novel imprint, the descriptor may be refined to LIGHT_NOVEL by a targeted, recorded edit; that refinement would not change the method. Whether the package is reflowable or fixed layout, whether any prose is rendered as images, whether it contains illustrations beyond a cover, and why it is large for a prose book (about 12.5 MB, against the roughly 1–4 MB prose-novel packages recorded for another project in this repository) are unverified. Genre, narrator, narrative mode, chapter structure, characters and their ages were not checked against any source; the title's wording is recorded in the method as an expectation only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| TNW-JP-V01-W01 | Main | V01 (single supplied volume) | Japanese prose-novel EPUB | LISTED | NONE / NONE |

"V01" is a project unit label for the one supplied volume. It is not a claim that the book is numbered, that it is the first of a series, or that other volumes exist. Whether the book is a standalone novel, part of a series, or accompanied by side stories or related works was not checked.

## Excluded and related material

No adaptation, translation, other edition, magazine or web publication, audiobook, guidebook, interview, review or outside synopsis is supplied; all are excluded. Whether adaptations or translations exist was not checked. The author's other novels, if the general-knowledge identification holds, are separate works: they are not witnesses for this book and cannot supply its setting, premise, people or chronology. A commentary (解説) or afterword inside the package, if present, is paratext with its own horizon, not an outside source. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds the alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| TNW-SRC-01 | One package listed, content unreviewed | No narrative or completeness claim |
| TNW-SRC-02 | Immutable witness binding, spine order and chapter map pending | Bind the alias, actual spine order and section crosswalk |
| TNW-SRC-03 | Author known only as a Calibre transliteration; 八目迷 identification by general knowledge only | Verify author, publisher, label and date from the title page and colophon before admission; record any change |
| TNW-SRC-04 | Standalone or series status, and any related volumes, unchecked | Verify from apparatus; a further volume needs a new witness row and owner scope |
| TNW-SRC-05 | Genre and the title's suggested concerns (an unending winter, a land of broken dreams) are unverified expectations | First-unit architecture review confirms, revises or retires the setting-rule, time/season and reality-frame homes |
| TNW-SRC-06 | Layout, image-rendered text and illustrations unverified; large package size unexplained | Classify spine members and resources; route any image-rendered prose and illustrations to STILL_IMAGE inspection |
| TNW-SRC-07 | Paratext unclassified | Separate cover, title page, table of contents, epigraph, illustrations, afterword, commentary, publisher material and previews, with spoiler horizons |
| TNW-SRC-08 | Ruby, emphasis and exact code points in the extraction route unverified | Verify the route preserves ruby, emphasis marks and exact code points before any wording claim |
| TNW-SRC-09 | Characters' ages unverified | Record ages only as the text states them; apply the method's age and minor-safety gate from the first unit |
| TNW-SRC-10 | Translations, other editions, outside summaries, the author's other works and the general-knowledge identification excluded | New witness and comparison scope required; contamination check at every checkpoint |
| TNW-SRC-11 | Japanese text and image inspection capability unprobed | Verify adequate TEXT access with ruby, plus STILL_IMAGE for images |
| TNW-SRC-12 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher/label, immutable private binding, integrity/transport, ordered spine and section map, layout and image classification, paratext classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| TNW-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 import manifest, propagation manifest and live folder listings |

No source lock, spine map or reading exists.
