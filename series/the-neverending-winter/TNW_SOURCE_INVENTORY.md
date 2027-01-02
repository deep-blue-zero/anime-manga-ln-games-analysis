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

The English title is the owner's Drive folder and filename label. It is not a supplied translation and cannot establish Japanese wording, names or terms. The manifests carry no original-script author name. Calibre's transliteration romanizes each kanji by its Mandarin reading, so "Ba Mu Mi" stands for a three-character Japanese name that cannot be recovered with certainty from the string. The string stays recorded exactly as imported; it is an import artifact, never a name reading. The publisher's catalog, recorded separately below (TNW-SRC-E02), credits the published work of this title to 八目迷; that is public bibliography about the published work, not a reading of the held package, whose own author credit stays unverified until its title page, colophon or package metadata is inspected. At the bootstrap baseline, other projects' records in this repository mentioned that name only in publisher advertisements and guest pieces inside other works; none concerned this title. Two later-integrated projects cover other books credited to this author, [The Mimosa Confessions](../the-mimosa-confessions/CURRENT_STATE_AND_CORPUS_MAP.md) and [Wait For Me Yesterday in Spring](../wait-for-me-yesterday-in-spring/CURRENT_STATE_AND_CORPUS_MAP.md); they are separate works and supply nothing here. General knowledge, not checked here, holds that the same author's other novels each pair a season with a premise involving time. Any publisher grouping of this title with those season titles is publication paratext, not evidence of shared fictional continuity, setting, people or premise.

Media is recorded as LIGHT_NOVEL (event TNW-SRC-E02). The bootstrap first recorded NOVEL from the import category `Novels`, because the manifests carry no publisher or label metadata. The publisher's own catalog settles the classification of the published work independently of the held package: [Gagaga Bunko's April 2025 lineup](https://gagagabunko.jp/lineup/202504.html) lists 終わらない冬、壊れた夢の国 with author 八目迷, illustrator くっか and ISBN 978-4-09-453228-9, and [Shogakukan's catalog entry](https://shogakukan-comic.jp/book?isbn=9784094532289) gives the same title under the label ガガガ文庫, publisher 小学館, release date (発売日) 2025-04-18, ISBN 9784094532289, bunko format, 390 pages. The Shogakukan entry credits both 八目迷 and くっか with 著 and has no illustrator field; the lineup page gives くっか the illustrator role. This public bibliography is kept apart from the package metadata above, which stays as recorded, including the raw Calibre string and the fields the manifests do not record. It does not identify the held package's edition or printing, its colophon or its contents, and it does not bind the alias to that edition; all remain unverified, as does image coverage. Any synopsis or marketing copy on those pages is excluded, was not imported and is not given to a prospective reader; only the bibliographic fields above were taken. The method is unchanged by the refinement. Whether the package is reflowable or fixed layout, whether any prose is rendered as images, whether it contains illustrations beyond a cover, and why it is large for a prose book (about 12.5 MB, against the roughly 1–4 MB prose-novel packages recorded for another project in this repository) are unverified. Genre, narrator, narrative mode, chapter structure, characters and their ages were not checked against any source; the title's wording is recorded in the method as an expectation only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| TNW-JP-V01-W01 | Main | V01 (single supplied volume) | Japanese prose-novel EPUB | LISTED | NONE / NONE |

"V01" is a project unit label for the one supplied volume. It is not a claim that the book is numbered, that it is the first of a series, or that other volumes exist. Whether the book is a standalone novel, part of a series, or accompanied by side stories or related works was not checked.

## Excluded and related material

No adaptation, translation, other edition, magazine or web publication, audiobook, guidebook, interview, review or outside synopsis is supplied; all are excluded. Whether adaptations or translations exist was not checked. The author's other novels are separate works: they are not witnesses for this book and cannot supply its setting, premise, people or chronology, whatever grouping the publisher gives them. Publisher catalog pages are bibliographic sources for the published work only; their copy is not a witness. A commentary (解説) or afterword inside the package, if present, is paratext with its own horizon, not an outside source. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds the alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| TNW-SRC-01 | One package listed, content unreviewed | No narrative or completeness claim |
| TNW-SRC-02 | Immutable witness binding, spine order and chapter map pending | Bind the alias, actual spine order and section crosswalk |
| TNW-SRC-03 | Manifests carry the author only as the Calibre string "Ba Mu Mi" and record no publisher, label, date or ISBN; the published work's author 八目迷, illustrator くっか, label ガガガ文庫 (小学館), release date and ISBN recorded from the publisher's catalog (TNW-SRC-E02); the held copy's edition and colophon unverified | Confirm author, illustrator, publisher, label, date and edition for the held copy only from the inspected title page and colophon before admission; a colophon that disagrees with the catalog reopens the media value and is recorded as a new event |
| TNW-SRC-04 | Standalone or series status, and any related volumes, unchecked; any publisher grouping with the author's other season titles is publication paratext, not shared fictional continuity | Verify from the held copy's apparatus; a further volume needs a new witness row and owner scope; no other book supplies this book's setting, people, premise or chronology |
| TNW-SRC-05 | Genre and the title's suggested concerns (an unending winter, a land of broken dreams) are unverified expectations | First-unit architecture review confirms, revises or retires the setting-rule, time/season and reality-frame homes |
| TNW-SRC-06 | Layout, image-rendered text and illustrations unverified; large package size unexplained | Classify spine members and resources; route any image-rendered prose and illustrations to STILL_IMAGE inspection |
| TNW-SRC-07 | Paratext unclassified | Separate cover, title page, table of contents, epigraph, illustrations, afterword, commentary, publisher material and previews, with spoiler horizons |
| TNW-SRC-08 | Ruby, emphasis and exact code points in the extraction route unverified | Verify the route preserves ruby, emphasis marks and exact code points before any wording claim |
| TNW-SRC-09 | Characters' ages unverified | Record ages only as the text states them; apply the method's age and minor-safety gate from the first unit |
| TNW-SRC-10 | Translations, other editions, outside summaries, publisher catalog copy, the author's other works and general knowledge of them excluded | New witness and comparison scope required; contamination check at every checkpoint |
| TNW-SRC-11 | Japanese text and image inspection capability unprobed | Verify adequate TEXT access with ruby, plus STILL_IMAGE for images |
| TNW-SRC-12 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher/label, immutable private binding, integrity/transport, ordered spine and section map, layout and image classification, paratext classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| TNW-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 import manifest, propagation manifest and live folder listings |
| TNW-SRC-E02 | 2027-01-02 | Media NOVEL → LIGHT_NOVEL; published-work bibliography (author 八目迷, illustrator くっか, ガガガ文庫, 小学館, release date 2025-04-18, ISBN 9784094532289) recorded as public metadata; raw Calibre string and absent import fields unchanged; witness stays LISTED, held edition, colophon, image coverage and source binding unverified, nothing admitted or inspected | [Gagaga Bunko's April 2025 lineup](https://gagagabunko.jp/lineup/202504.html) and [Shogakukan's catalog entry](https://shogakukan-comic.jp/book?isbn=9784094532289), checked during pull request review; no synopsis imported; no EPUB opened |

No source lock, spine map or reading exists.
