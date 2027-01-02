---
title: "The Eternal Zero — source inventory"
series: the-eternal-zero
artifact_id: ETZ_SOURCE_INVENTORY
artifact_type: source_inventory
generation: ETZ-G1
version: "1.9"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese manga volumes 01-05 bound and edition-checked; volumes 01-05 admitted and read"
canonical_home: series/the-eternal-zero/ETZ_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record (group 4 of that import), the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values were verified and that the Drive read-back matched each file's ID, filename, size and EPUB type, with each filename appearing once; those are import claims, not a narrative inspection rerun here. The live listing shows the same five filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report. The import record links an outside catalog entry; it was not consulted.

One lane is present: five Japanese EPUBs, embedded titles 永遠の０　1巻 to 永遠の０　5巻 (full-width ０ and an ideographic space; the import record's heading writes 永遠の0 with an ASCII digit), language metadata `ja`, import medium `manga`, no identifiers and no edition value. The creator metadata is one string, 百田尚樹/須本壮一, with no roles; which name is credited for the original story and which for the art is outside knowledge until read from the volumes' own credits. No publisher, label, imprint or publication date is recorded in any manifest record, although the manifest's verification note says publisher and language metadata were checked; the publisher is unverified. The manifest reports a passed ZIP CRC test for each package and these spine document and image resource counts:

| Volume | Embedded title | Spine documents / image resources |
|---|---|---|
| V01 | 永遠の０　1巻 | 208 / 208 |
| V02 | 永遠の０　2巻 | 200 / 200 |
| V03 | 永遠の０　3巻 | 198 / 198 |
| V04 | 永遠の０　4巻 | 198 / 198 |
| V05 | 永遠の０　5巻 | 258 / 258 |

The equal spine and image counts suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages, chapter structure and reading order are unverified. Volume 05 holds 50 to 60 more images than each of the others; whether that reflects longer final chapters, apparatus, bonus material or something else was not checked. No embedded title carries a bonus or special-edition label. The English title The Eternal Zero is the Drive and import label. That the work is set in the Pacific War and concerns naval aviation, and that 0 refers to the Type 0 carrier fighter, are outside associations recorded in the method as expectations only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| ETZ-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | INSPECTED_FOR_DECLARED_SCOPE | Admitted 2026-12-30 / 208 of 208 images |
| ETZ-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | INSPECTED_FOR_DECLARED_SCOPE | Admitted 2026-12-30 / 200 of 200 images |
| ETZ-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | INSPECTED_FOR_DECLARED_SCOPE | Admitted 2026-12-30 / 198 of 198 images |
| ETZ-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | INSPECTED_FOR_DECLARED_SCOPE | Admitted 2026-12-30 / 198 of 198 images |
| ETZ-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | INSPECTED_FOR_DECLARED_SCOPE | Admitted 2026-12-31 / 258 of 258 images |

Volume 05 is the latest supplied volume. Its colophon lists chapters 32 to 40 and a 最終話 (“final chapter”), and an end card reads 完 (“end”), so the edition itself presents the serialization as finished in five volumes. The page sequence was found complete in all five volumes.

## Run authorization

Recorded 2026-12-30 from the owner's instruction of that date. Mode `continuous_sequential`; unit one volume; start V01; terminal boundary V05; no confirmation between ordinary units. The owner authorizes independent receiving review of this foundation, source verification, a legitimate opening of the lock, a complete multi-agent reading of the five supplied volumes as the first of two independent crews, the mandatory first-volume review before V02, semantic checkpoints after V03 and V05, longitudinal and account reconciliation for the first crew's scope, a frozen evidence packet and a separate blind-safe packet for the second crew. Final monographs, a definitive synthesis, reconstruction models, scoring and the second crew's work are outside this run, as are the prose novel, the film, translations, other adaptations, outside history and later acquisitions. No reduced reading configuration is approved. The run `ETZ-RUN-20261230-V01-V05` opened after the project-wide evaluation hold became effective on `main`.

## Witness binding

Each alias is bound in the private evidence plane to one immutable package digest. On 2026-12-30 the bytes and SHA-256 of all five local packages equalled both manifests, and every ZIP member passed its CRC. Each spine document resolves to exactly one image: 1,062 occurrences in all, with no repeated, orphaned or byte-identical image and no text layer. Every page is a 720×1024 JPEG. The packages declare fixed layout, right-to-left progression and publisher 双葉社; the cover stands alone, even image numbers are right-hand pages and odd numbers are left-hand pages. Chapter starts are mapped by position only; the packages' chapter labels stay sealed until the volume concerned is read.

| Alias | Occurrences | Chapters listed in the colophon | First printing | Opened so far |
|---|---|---|---|---|
| ETZ-JP-V01-W01 | 208 | 1–7 | 2010-07-28 | whole volume, i0001–i0208 |
| ETZ-JP-V02-W01 | 200 | 8–15 | 2010-11-27 | whole volume, i0001–i0200 |
| ETZ-JP-V03-W01 | 198 | 16–23 | 2011-07-28 | whole volume, i0001–i0198 |
| ETZ-JP-V04-W01 | 198 | 24–31 | 2011-11-28 | whole volume, i0001–i0198 |
| ETZ-JP-V05-W01 | 258 | 32–40 and a final chapter | 2012-04-28 | whole volume, i0001–i0258 |

Those pages were opened by edition checkers in separate contexts, who do not serve as readers. In every volume i0001 is a colour cover, i0002 is blank, i0003 is a title page, and the last pages are credits and colophon; volume 05 adds an end card and one decorative text page. No advertisement, preview, afterword or bibliography was met in the end matter. The chapter counts explain volume 05's larger page count.

EDITION finding `ETZ-ED-01` (2026-12-30, HIGH): all five volumes are one print edition, label ACTION COMICS, publisher 株式会社双葉社, serialized in 漫画アクション. The credits read 原作 (“original work”) 百田尚樹 and, for 須本壮一, 作画 (“art”) on cover and title page but 漫画 (“manga”) in the colophon. Colophon ruby gives ひゃくた なおき and すもと そういち, and えいえん and ゼロ for the title. The colophons state that the work is fiction and unconnected with real persons or organizations; that is the edition's own statement. No digital-edition line was found.

STILL_IMAGE and Japanese TEXT capability: colophon print, credits and printed ruby were legible at native size or in an enlarged crop. Story lettering was probed on 2026-12-30 by two contexts that do not serve as readers: on volume 01 images i0006–i0016 dialogue and captions were legible at native size (720×1024), printed ruby on i0010 was secure at a threefold crop, and small lettering on objects and handwriting needs a crop and may stay unreadable. OCR is not used as evidence.

## Excluded and related material

A prose novel and a film of the same title exist as outside knowledge; neither is supplied, and both are excluded. No other adaptation, translation, magazine serialization, print edition, guidebook, interview, review or outside synopsis is supplied; all are excluded. No second edition of any volume is supplied, so no comparison between editions is possible. General history of the Pacific War, its units, equipment and people, the work's reception and political debate about it and its author, and the ordinary associations of the title are outside knowledge that may frame a question but never supply an event, motive, outcome, context or correction. If the owner supplies the novel, it needs its own lane (for example `ETZ-NV-` aliases), witness rows and the cross-lane gate the architecture defines. Each other excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| ETZ-SRC-01 | Five packages bound; volumes 01 to 05 read | No narrative claim beyond volume 05 |
| ETZ-SRC-02 | Witness binding and image order VERIFIED 2026-12-30; chapter starts mapped by position; printed chapter labels confirmed in all five volumes (ETZ-SRC-E04 to ETZ-SRC-E08) | Met for the five supplied volumes; applies to any further witness |
| ETZ-SRC-03 | Credited roles, publisher and first printings VERIFIED 2026-12-30 from title pages and colophons (`ETZ-ED-01`) | Read from each volume's credits and colophon on first inspection |
| ETZ-SRC-04 | CLOSED 2026-12-30: volume 01 shows a wartime setting with naval aviation, several time layers and one long account; the [first-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) confirmed the homes that serve them | Later volumes are read for what they add or change |
| ETZ-SRC-05 | What 0 names stays unexplained through volume 05: one printed use of ゼロ in the story of volume 01, many of 零 in volume 02, three in volume 03, always inside the name of an aircraft or its units; volume 04 adds 零 as a number in 十死零生 (ten deaths, zero lives) and ゼロ in "zero risk"; volume 05 has ゼロ of the view through a windscreen (i0176) and, from men of the ship, of the aircraft (i0232), and 永遠 of a forgetting that failed (i0069); no page links any of them to the title | Establish its referent, if any, from inspected pages; never from the outside association |
| ETZ-SRC-06 | Covers, title pages and end matter classified 2026-12-30; volume 05's count explained by its ten chapters; all other apparatus classified in the coverage sections of the five readings | Separate covers, colour inserts, tables of contents, maps, diagrams, character introductions, epigraphs, notes, afterwords, source credits, bonus pages and previews, with spoiler horizons |
| ETZ-SRC-07 | Reading order and facing pages VERIFIED from the packages 2026-12-30; a pixel measurement finds colour only on the five covers; drawn spreads confirmed for volumes 01 to 05 | Verify drawn spreads volume by volume before any spread or page-turn claim |
| ETZ-SRC-08 | Novel, film, other adaptations, translations, serialization, outside summaries, reception and general history excluded | New lane or witness and comparison scope required; contamination and boundary checks at every checkpoint |
| ETZ-SRC-09 | Historical accuracy | OUT_OF_SCOPE; named history is page evidence of the depiction only |
| ETZ-SRC-10 | Print, printed ruby and story lettering VERIFIED legible; handwriting judged page by page | Verify adequate STILL_IMAGE page, lettering, handwritten-text, ruby and period-vocabulary inspection |
| ETZ-SRC-11 | Run active; lock OPEN | Terminal boundary V05; each volume is admitted in order |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus classification, credited roles, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| ETZ-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record (group 4), import manifest, propagation manifest and live folder listings |
| ETZ-SRC-E02 | 2026-12-30 | METADATA_VERIFIED_CONTENT_UNREVIEWED → IDENTITY_BOUND, all five aliases | Local bytes and digests against both manifests, CRC, spine and image map |
| ETZ-SRC-E03 | 2026-12-30 | Edition and end matter checked, all five aliases | Direct inspection of covers, title pages, credits and colophons by non-reader contexts |
| ETZ-SRC-E04 | 2026-12-30 | ETZ-JP-V01-W01: IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; printed labels of chapters 1–7 confirmed at i0005–i0006, i0058, i0085, i0109, i0133, i0158 and i0183 and on the contents page | Direct inspection of all 208 images by the principal's page contexts; independent openings listed in the checkpoint |
| ETZ-SRC-E05 | 2026-12-30 | ETZ-JP-V02-W01: IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; printed labels of chapters 8–15 confirmed at i0005, i0031, i0055, i0079, i0103, i0127, i0151 and i0175 and on the contents page | Direct inspection of all 200 images by the principal's page contexts; independent openings listed in the checkpoint |
| ETZ-SRC-E06 | 2026-12-30 | ETZ-JP-V03-W01: IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; printed labels of chapters 16–23 confirmed at i0005, i0029, i0053, i0077, i0101, i0125, i0149 and i0173 and on the contents page | Direct inspection of all 198 images by the principal's page contexts; independent openings listed in the checkpoint |
| ETZ-SRC-E07 | 2026-12-30 | ETZ-JP-V04-W01: IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; printed labels of chapters 24–31 confirmed at i0005, i0029, i0053, i0077, i0101, i0125, i0149 and i0173 and on the contents page | Direct inspection of all 198 images by the principal's page contexts; independent openings listed in the checkpoint |
| ETZ-SRC-E08 | 2026-12-31 | ETZ-JP-V05-W01: IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; printed labels of chapters 32–40 and of the last chapter confirmed at i0005, i0029, i0053, i0077, i0101, i0125, i0149, i0173, i0197 and i0223 and on the contents page | Direct inspection of all 258 images by the principal's page contexts; independent openings listed in the checkpoint |

Package bindings and a position-only page map exist in the private evidence plane. The [volume 01 reading](readings/ETZ_V01_DEEP_READING.md) is accepted; its [checkpoint](checkpoints/ETZ_V01_CHECKPOINT.md) lists the pages each context opened. Accepted since: [volume 02](readings/ETZ_V02_DEEP_READING.md), with its [checkpoint](checkpoints/ETZ_V02_CHECKPOINT.md); [volume 03](readings/ETZ_V03_DEEP_READING.md), with its [checkpoint](checkpoints/ETZ_V03_CHECKPOINT.md); [volume 04](readings/ETZ_V04_DEEP_READING.md), with its [checkpoint](checkpoints/ETZ_V04_CHECKPOINT.md); [volume 05](readings/ETZ_V05_DEEP_READING.md), with its [checkpoint](checkpoints/ETZ_V05_CHECKPOINT.md).
