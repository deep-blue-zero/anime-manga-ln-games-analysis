---
title: "Natsu o Matsu Bokura to, Uchuuhikoushi no Hakkotsu Shitai — source inventory"
series: natsu-o-matsu-bokura-to
artifact_id: NOMB_SOURCE_INVENTORY
artifact_type: source_inventory
generation: NOMB-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese single-volume prose novel (V01) metadata verified from the 2026-12-26 Calibre import and Drive propagation manifests; no narrative admission or inspection"
canonical_home: series/natsu-o-matsu-bokura-to/NOMB_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the Calibre import manifest and the Drive propagation manifest, both dated 2026-12-26, in the series' primary-source folder, and the live listings of that folder and its `Main Series` subfolder. No EPUB was opened. The folder holds no dated Calibre import record in Markdown, no audit manifest and no audit report.

The import manifest records one item in the category `Novels`, subfolder `Main Series`, with language metadata `ja`, the embedded title 夏を待つぼくらと、宇宙飛行士の白骨死体, a byte size, a source digest, a local copy status of `copied`, and a count of 80,547 Japanese kana characters in the EPUB body. That count is an import-time measurement of script, not a reading: it indicates that the body carries Japanese text, not what the text says, whether any text is rendered as images, or how complete the body is. The propagation manifest states that there is one live Drive entry for the expected filename, that the Drive ID and byte count were verified, and that the SHA-256 values are local source and copy hashes. Those are import claims, not a narrative inspection rerun here. The live listing shows the same single filename under the `Main Series` subfolder, with a byte size equal to the recorded one (9,944,392 bytes, about 9.9 MB).

The import manifest has no author, publisher, label, series, date or ISBN field. The Calibre library folder recorded in its source path carries an automatic transliteration, `Xiao Gu Qiao`, which reads Japanese characters with Chinese readings and cannot reliably recover the Japanese author name or its reading; the held copy's author credit is therefore UNVERIFIED until inspected apparatus (a colophon, title page or package metadata) supplies it. The manifest records no illustrator credit. The publisher's catalog credits for the published work are given separately under the media note below.

| Volume (Drive label) | Embedded title | Drive romanization | Package size |
|---|---|---|---|
| V01 | 夏を待つぼくらと、宇宙飛行士の白骨死体 | Natsu o Matsu Bokura to, Uchuuhikoushi no Hakkotsu Shitai | 9.9 MB |

The Drive labels the file only with the romanized title and `[Japanese]`; the volume number V01 is assigned by this project because exactly one volume is supplied. Whether the work is a standalone novel or the first of several was not checked. The romanized title is a routing label, not supplied text; it cannot establish Japanese wording or readings. The embedded title writes ぼくら in hiragana; quotations preserve that orthography.

Media is recorded as LIGHT_NOVEL (event NOMB-SRC-E02; the bootstrap first recorded NOVEL from the Drive category `Novels`, because the manifests carry no publisher or label metadata). The publisher's own catalog settles the label: [Gagaga Bunko's July 2024 lineup](https://gagagabunko.jp/lineup/202407.html) lists this title under ガガガ文庫 (小学館), author 篠谷巧, illustrator さけハラス, ISBN 978-4-09-453198-5. That is public bibliography about the published work, kept apart from the package metadata above, which stays as recorded. It does not identify the held package's edition, its colophon or its contents, all still unverified. The catalog's synopsis is excluded and is not given to a prospective reader. Whether the package is reflowable or fixed layout, whether any prose is rendered as images, and whether it contains illustrations beyond a cover are unverified; its size is larger than many text-only prose packages, which may reflect images or simply high-resolution cover art, and is recorded as an unexplained fact, not a finding. Genre, narrator, narrative mode and chapter structure were not checked against any source; the title's wording is recorded in the method as an expectation only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| NOMB-JP-V01-W01 | Main | V01 | Japanese prose-novel EPUB | LISTED | NONE / NONE |

The single supplied volume is the whole present corpus. It is not a claim that no other volume, side story or related work exists; that was not checked. Reading units inside the volume are defined by the owner after the first inspection maps the printed parts and chapters (see the method); until then no sub-volume unit exists.

## Excluded and related material

No adaptation, translation, other edition, magazine or web publication, audiobook, guidebook, interview, review or outside synopsis is supplied; all are excluded. Whether any adaptation or translation exists was not checked. No other edition is supplied, so no comparison between editions is possible. A commentary (解説) or afterword inside the package, if present, is paratext with its own horizon, not an outside source. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds the alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| NOMB-SRC-01 | One package listed, content unreviewed | No narrative or completeness claim |
| NOMB-SRC-02 | Immutable witness binding, spine order and chapter map pending | Bind the alias, actual spine order and part/chapter crosswalk |
| NOMB-SRC-03 | Author, publisher, label, date and ISBN absent from the manifests; the published work's author, illustrator, label and ISBN recorded above from the publisher's catalog | Confirm them for the held copy only from inspected apparatus; a colophon that disagrees with the catalog reopens the media value |
| NOMB-SRC-04 | Sub-volume reading units undefined | First inspection maps printed parts and chapters; owner defines units before admission of unit 01 |
| NOMB-SRC-05 | Genre and the title's suggested concerns (a season and waiting, a group speaking as "we", an astronaut, skeletal remains) are unverified expectations | First-unit architecture review confirms, revises or retires the investigation, world-state and remains-handling homes |
| NOMB-SRC-06 | Cast and ages entirely unknown | Ages recorded only as the text states them; age, consent and sensitive-content gate applies from the first unit |
| NOMB-SRC-07 | Layout, image-rendered text and illustrations unverified; package size unexplained | Classify spine members and resources; route any image-rendered prose and illustrations to STILL_IMAGE inspection |
| NOMB-SRC-08 | Paratext unclassified | Separate cover, title page, table of contents, epigraph, illustrations, afterword, commentary, publisher material and previews, with spoiler horizons |
| NOMB-SRC-09 | Ruby, emphasis and exact code points in the extraction route unverified | Verify the route preserves ruby, emphasis marks and exact code points before any wording claim |
| NOMB-SRC-10 | Adaptations, translations, other editions and outside summaries excluded; their existence unchecked | New witness and comparison scope required; contamination check at every checkpoint |
| NOMB-SRC-11 | Japanese text inspection capability unprobed | Verify adequate TEXT access with ruby, plus STILL_IMAGE for images |
| NOMB-SRC-12 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher/label, immutable private binding, integrity/transport, ordered spine and part/chapter map, owner-defined reading units, layout and image classification, paratext classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization, and admission is recorded per owner-defined unit. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| NOMB-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 Calibre import manifest, 2026-12-26 propagation manifest and live folder listings |
| NOMB-SRC-E02 | 2027-01-02 | Media NOVEL → LIGHT_NOVEL; admission route states STILL_IMAGE beside Japanese TEXT with ruby; witness stays LISTED, nothing admitted or inspected | [Gagaga Bunko's July 2024 lineup](https://gagagabunko.jp/lineup/202407.html), checked during pull request review; no EPUB opened |

No source lock, spine map, unit map or reading exists.
