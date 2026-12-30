---
title: "The Rose of Versailles — source inventory"
series: the-rose-of-versailles
artifact_id: ROV_SOURCE_INVENTORY
artifact_type: source_inventory
generation: ROV-G1
version: "1.14"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-09 bound; volumes 01-09 admitted and inspected in full"
canonical_home: series/the-rose-of-versailles/ROV_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-22 Calibre import record (group 2 of that import), the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that each EPUB matched its Calibre source by SHA-256 and that the Drive listing held exactly one entry at each expected filename and byte size under the recorded parent; those are import claims, not a narrative inspection rerun here. The live listing shows the same nine filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: nine Japanese EPUBs, creator metadata 池田理代子, publisher metadata フェアベル, language metadata `ja`, import medium `manga`. Each package carries a UUID identifier, no ISBN and no publication date. The manifest reports passed ZIP CRC and manifest-resource checks and no packaging warnings for each package, and these embedded titles and spine image counts:

| Volume | Embedded title | Spine images | Package size group |
|---|---|---|---|
| V01 | ベルサイユのばら 1巻 | 198 | Smaller (about 32 MB) |
| V02 | ベルサイユのばら 2巻 | 194 | Smaller (about 32 MB) |
| V03 | ベルサイユのばら（３） | 211 | Larger (about 103 MB) |
| V04 | ベルサイユのばら（４） | 199 | Larger (about 98 MB) |
| V05 | ベルサイユのばら（５） | 205 | Larger (about 106 MB) |
| V06 | ベルサイユのばら（６） | 165 | Larger (about 86 MB) |
| V07 | ベルサイユのばら（７） | 193 | Larger (about 107 MB) |
| V08 | ベルサイユのばら（８） | 199 | Larger (about 106 MB) |
| V09 | ベルサイユのばら 9巻 | 210 | Smaller (about 37 MB) |

The nine packages fall into two groups that agree on both measures: volumes 01, 02 and 09 use the title form `N巻` and are between about a third and under half the byte size of volumes 03–08, which use full-width parenthesized numerals, although the image counts are similar. That pattern suggests two packagings, possibly two digital releases or two image resolutions. At the bootstrap it was not verified whether all nine belong to one edition with continuous volume breaks, the same apparatus and adequate resolution for lettering and ruby. The colophons, files and pages have since shown one numbered publisher edition whose volumes join at both changes of page size (`ROV-ED-01`, `ROV-ED-03` to `ROV-ED-06`, `ROV-SRC-11`). Volume 06 holds 28 to 46 fewer images than the others; this was examined when the volume was closed (`ROV-SRC-07` and the volume map of V06).

The image counts suggest fixed-layout comic volumes, but at the bootstrap page completeness, apparatus, colour pages, chapter structure and reading order were unverified. The volume maps have since settled apparatus, colour and reading order and found no printed chapter division in the story; completeness against a printed book stays unverified. General bibliographic knowledge describes the work as a 1970s shōjo manga by this creator, collected in several print editions whose volume counts differ, with side stories and later episode chapters that some editions collect with or after the main story; the supplied files are a later digital release, and which print edition (if any) they reproduce is unverified. No side story or later episode chapter stands in volumes 01–09 (`ROV-SRC-04`, `ROV-ED-06`). The English title The Rose of Versailles is the Drive and import label; it does not indicate a supplied English edition.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| ROV-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |
| ROV-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |
| ROV-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |
| ROV-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |
| ROV-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |
| ROV-JP-V06-W01 | Main | V06 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |
| ROV-JP-V07-W01 | Main | V07 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |
| ROV-JP-V08-W01 | Main | V08 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |
| ROV-JP-V09-W01 | Main | V09 | Japanese collected-volume EPUB | BOUND | ADMITTED / FULL |

Volume 09 is the latest supplied volume. The publisher’s own list counts the main work as nine volumes and sells the side stories apart (`ROV-ED-02`), volume 09 carries the end marks of the work (`ROV-ED-06`), and no side story stands in volumes 01–09. That is a finding about the supplied files and no statement that the work is complete beyond them.

## Excluded and related material

The television anime, live-action and animated films, stage productions (the work is widely known through musical stage adaptations), their scripts, soundtracks, voice and stage performances, translations, magazine serialization, other print or digital editions, separately published side-story and episode collections, guidebooks, interviews, reviews and outside synopses are not supplied and are excluded. The adaptations are widely understood to add, cut, reorder and restage material, so remembered adaptation events, lines, people, costumes or staging are the main contamination risk and cannot fill or "correct" manga evidence. General history of eighteenth-century France, its court, its revolution and its real people, popular anecdotes attached to those people, and the work's reception and critical readings are outside knowledge that may frame a question but never supply an event, motive, outcome, context or correction.

`series/dear-brother/` is a related project whose source carries the same creator and publisher metadata. It is a separate project: no evidence, finding or model crosses between the two roots. The creator's other works are excluded here.

If the owner supplies a separate side-story or episode collection, it needs its own lane (for example `ROV-EP-` aliases), witness rows and the cross-lane gate the architecture defines. Each other excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| ROV-SRC-01 | Nine packages bound; volumes 01–09 read in full | No narrative or completeness claim beyond the accepted volumes |
| ROV-SRC-02 | Binding and image order done for all nine; volumes 01–09 print no chapter division | Bind each alias, actual spine order and chapter crosswalk |
| ROV-SRC-03 | Two packaging groups (V01, V02, V09 against V03–V08) by title form, byte size and page size; compared at file level before V03 (`ROV-ED-03`) and V09 (`ROV-ED-05`) and on the pages of both volumes after their entering freezes (`ROV-ED-04`, `ROV-ED-06`): no overlap and no sign of a gap at either break | Before V03 and V09 are admitted, compare container, page size, colophon and resolution across the groups. After that volume's entering freeze, check the volume break, apparatus, overlap and gaps on its own pages. Record a discontinuity as a witness finding, not a narrative one |
| ROV-SRC-04 | The publisher lists the main work as nine volumes and the side stories apart (`ROV-ED-02`); no side story stands in volumes 01–09; relation to print editions unverified | Record the supplied edition's relation to print editions and classify any side story or later episode chapter only from inspected apparatus or a separately admitted bibliographic source |
| ROV-SRC-05 | Volumes 01–09 confirm the court setting, people the pages name from history, narration captions and an assigned gender role; narration names the French Revolution ahead of its time (V02/i0059, V03/i0167, V06/i0146). To V08/i0195 the narration calls no event of the story a revolution, though the legend of a map names the time so (V08/i0070); from V09/i0010 on it does. Volume 07 shows deputies, soldiers and a crowd who refuse the King's orders or demand a release (V07/i0119, i0121–i0125, i0188–i0190) | First-volume architecture review confirmed, revised or limited the position, presentation, chronology, historical-narration, account and action homes on 2026-12-28 |
| ROV-SRC-06 | What ばら in the title names is UNRESOLVED_AT_BOUNDARY, V09/i0207 (ROV-Q-0001) | Establish its referent, if any, from inspected pages; never from the adaptations or outside association |
| ROV-SRC-07 | Apparatus of volumes 01–09 classified in the volume maps. Volume 06's smaller image count was examined on 2026-12-29: no sign of a missing page on its pages or at the break to volume 07, and no gap in the stored scan numbers up to its last story page; completeness is not claimed | Separate covers, colour inserts, tables of contents, maps, genealogies, character introductions, author's notes, afterwords, publisher material and previews, with spoiler horizons |
| ROV-SRC-08 | Volumes 01–09: right to left, facing pages as declared; colour in V01 on i0001–i0004 and i0195 only, in V02 on i0001–i0005 and i0192 only, in V03 on i0001–i0003 only, in V04 on i0001–i0004 only, in V05 on i0001 and i0003 only, in V06 on i0001 only, in V07 on i0001–i0002 only, in V08 on i0001–i0002 only, in V09 on i0001 and i0208 only | Verify layout, facing pages and colour before any spread, page-turn or colour claim |
| ROV-SRC-09 | Anime, films, stage, translations, serialization, other editions, outside summaries, reception and general history excluded | New lane or witness and comparison scope required; contamination and boundary checks at every checkpoint |
| ROV-SRC-10 | Historical accuracy | OUT_OF_SCOPE; named history is page evidence of the depiction only |
| ROV-SRC-11 | 710×1024 group adequate for dialogue, captions and ruby, with some small sound lettering uncertain; the 1065×1536 group has half as many pixels again in each direction and its colophons are legible; its story lettering is confirmed on the first pages of volume 03, after the freeze | Verify adequate STILL_IMAGE page, lettering, handwritten-text, ruby and katakana inspection for each packaging group |
| ROV-SRC-12 | Owner run ROV-RUN-20261228-V01-V09 authorized | See the run authorization record |

## Run authorization

`ROV-RUN-20261228-V01-V09`, recorded 2026-12-28 from the owner's instruction of that date. Mode `continuous_sequential`; start V01; terminal boundary V09; no confirmation between ordinary units. The owner authorizes a multi-agent reading of the nine supplied volumes, each a single atomic transaction, then terminal closeout, specialist and integrated studies, qualified character and relationship monographs, bounded reconstruction models with labelled tests, and a frozen handoff for a separate crew that will read the same sources blind. Further volumes, separate side-story collections, other editions, translations, adaptations, reception and outside history stay excluded. An in-volume side story or later episode is a separate `/ side` unit behind the side-story gate and does not move the terminal boundary. No reduced reading configuration is approved. Local copies supplied by the owner are the access route.

## Witness binding and admission records

Each alias is bound in the private evidence plane to one immutable package digest. On 2026-12-28 all nine digests equalled those in the import manifest, every ZIP member passed its CRC, and the spine of every package resolved one image per document in the recorded counts, 1,774 occurrences in all. Every package declares right-to-left progression and facing pages: the cover stands alone, even image numbers are right-hand pages and odd numbers are left-hand pages.

| Alias | Occurrences | Page image size | Admission | Inspected |
|---|---|---|---|---|
| ROV-JP-V01-W01 | 198 | 710×1024 | ADMITTED 2026-12-28 | Every image, i0001–i0198 |
| ROV-JP-V02-W01 | 194 | 710×1024 | ADMITTED 2026-12-28 | Every image, i0001–i0194 |
| ROV-JP-V03-W01 | 211 | 1065×1536 | ADMITTED 2026-12-28 | Every image, i0001–i0211 |
| ROV-JP-V04-W01 | 199 | 1065×1536 | ADMITTED 2026-12-28 | Every image, i0001–i0199 |
| ROV-JP-V05-W01 | 205 | 1065×1536 | ADMITTED 2026-12-28 | Every image, i0001–i0205 |
| ROV-JP-V06-W01 | 165 | 1065×1536 | ADMITTED 2026-12-29 | Every image, i0001–i0165 |
| ROV-JP-V07-W01 | 193 | 1065×1536 | ADMITTED 2026-12-29 | Every image, i0001–i0193 |
| ROV-JP-V08-W01 | 199 | 1065×1536 | ADMITTED 2026-12-29 | Every image, i0001–i0199 |
| ROV-JP-V09-W01 | 210 | 710×1024 | ADMITTED 2026-12-30 | Every image, i0001–i0210 |

EDITION finding `ROV-ED-01` (2026-12-28, HIGH): all nine colophons carry the same series imprint フェアベルコミックス (“Fairbell Comics”), the same title lettering, author credit 池田理代子 and publisher 株式会社フェアベル, and number the volumes 第1巻 (“Volume 1”) to 第9巻 (“Volume 9”). The colophons of volumes 03–08 add a named publisher and an address; those of volumes 01, 02 and 09 omit both. No colophon prints a date, an original publication history or a relation to another edition. The two packaging groups are therefore two digital preparations of one numbered publisher edition, at different page resolution. Continuity of story across the breaks, and the reason for volume 06's length, are checked only as each volume is admitted.

EDITION finding `ROV-ED-03` (2026-12-28, HIGH; file level, before the admission of volume 03): every page image of volumes 03–08 measures 1065×1536, without exception, against 710×1024 in volumes 01, 02 and 09, with the same proportions. Colour files stand only at the front: V03 i0001–i0003, V04 i0001–i0004, V05 i0001 and i0003, V06 i0001, V07 and V08 i0001–i0002. Volumes 01, 02 and 09 also have colour files at the end. The numbering of the colophons runs on across the groups (`ROV-ED-01`). Nothing at file level suggests a different edition or a missing part. Whether the story runs on from volume 02 to volume 03 without overlap or gap is checked on the pages after the entering freeze.

EDITION finding `ROV-ED-05` (2026-12-29, HIGH; file level, before the admission of volume 09, no page viewed): volume 09 holds 210 images in unbroken numbering, all 710×1024 like volumes 01 and 02. Colour files are i0001 and i0208. No image is blank, none carries a stored scan number, and none repeats another image of the volume. Two files at the end, i0208 and i0209, are byte for byte those of V01/i0195 (ADVERTISEMENT; the file of V02/i0192 is the same, as a comparison of all files on 2026-12-30 shows) and V01/i0196 (BACKLIST); the colophon numbers the volume 第9巻 (“Volume 9”) in the same series (`ROV-ED-01`). Nothing at file level suggests another edition or a missing part. Whether the story runs on from volume 08 without overlap or gap, and whether lettering and ruby stay legible at the smaller page size, is checked on the pages after the entering freeze.

STILL_IMAGE and Japanese TEXT capability: the 710×1024 group was probed at facing-page scale, where dialogue, captions and ruby were legible. The larger group was probed on the pages of volume 03 (`ROV-ED-04`, `ROV-SRC-11`), and volume 09 again at the smaller size (`ROV-ED-06`). Inspection is by a vision-capable model reading page images. OCR is not used as evidence.

## Volume map: V01

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour |
| i0002–i0003 | TITLE_SPREAD | Colour; printed French title “Les Roses de Versailles I” |
| i0004 | CHARACTER_INTRODUCTIONS | Colour; four entries whose claims reach beyond volume 01 |
| i0005–i0193 | Main story | 189 page images. No contents list, chapter number, chapter title or instalment title page is printed anywhere in the volume, so section names in the reading are the project's own. Many pages print a page number at the lower outer corner; those read agree with the image numbers, 82 at the lower right of i0082 and 193 at the lower left of i0193, so that even images are right-hand pages (HIGH) |
| i0194 | PREVIEW | Volume 02; excluded from volume 01 claims, content held in the volume 02 entering freeze |
| i0195–i0197 | ADVERTISEMENT, BACKLIST, ADVERTISEMENT | i0195 dates a bookshop opening to November 2023, the only date in the end matter. i0196 lists ベルサイユのばら (“The Rose of Versailles”) as complete in nine volumes and lists side-story collections separately. i0197 shows another work and is excluded |
| i0198 | COLOPHON | As in `ROV-ED-01` |

EDITION finding `ROV-ED-02` (2026-12-28, HIGH): the publisher's own backlist (i0196) counts the main work as nine volumes and sells the side stories apart. That supports treating volumes 01–09 as this publisher's complete main series. It does not show that volume 09 holds no side story; its own pages decide that. The packages themselves carry older modification dates: 25 April 2013 in volumes 01, 02 and 09, 8 to 14 May 2013 in volumes 03, 04 and 06, and 7 May 2014 in volumes 05, 07 and 08. The advertisement stands in volumes 01, 02 and 09 only. These three files therefore seem to have been given new end matter near November 2023 without a new date (INFERENCE, MODERATE). None of these dates is a date of the edition or of the work.

## Volume map: V02

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour |
| i0002–i0003 | TITLE_SPREAD | Colour; printed French title “Les Roses de Versailles II” |
| i0004 | CHARACTER_INTRODUCTIONS | Colour; four entries, nothing beyond volume 02 |
| i0005 | OTHER | Colour; a wordless plate of a crowned girl |
| i0006–i0190 | Main story | 185 page images. No contents list, chapter number, chapter title or instalment title page is printed. The volume resumes the scene of V01/i0193 at the same moment |
| i0191 | PREVIEW | Volume 03; excluded from volume 02 claims, content held in the volume 03 entering freeze |
| i0192–i0193 | ADVERTISEMENT, BACKLIST | Colour on i0192; the list again counts nine volumes and sells the side stories apart |
| i0194 | COLOPHON | As in `ROV-ED-01` |

Left and right pages are proved for this volume: i0020 and i0021 form one drawing with the even image on the right.

## Volume map: V03

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour |
| i0002–i0003 | TITLE_SPREAD | Colour; printed French title “Les Roses de Versailles III”; an unnamed masked figure without a counterpart in the volume’s story |
| i0004 | OTHER | Blank page; no character introductions in this volume |
| i0005–i0208 | Main story | 204 page images. No contents list, chapter number, chapter title or instalment title page is printed |
| i0209 | PREVIEW | Volume 04; excluded from volume 03 claims, content held in the volume 04 entering freeze |
| i0210 | ADVERTISEMENT, BACKLIST | The list again counts nine volumes and sells the side stories apart |
| i0211 | COLOPHON | As in `ROV-ED-01` |

EDITION finding `ROV-ED-04` (2026-12-28; page level, after the entering freeze of volume 03): the story runs on from V02/i0190 to V03/i0005 without overlap or visible gap (HIGH). Lettering, ruby and drawn sound words of the larger page images can be read at full-page view, and small handwritten asides after enlargement. Even images are right-hand pages; drawings that cross the join at i0042–i0043 and i0142–i0143 prove it (HIGH). Between i0082 and about i0141 the drawings that leave the page mostly run into the fold instead of the outer edge, so these pages may first have been composed for the opposite sides, or their margins may have been altered for this edition (HYPOTHESIS, LOW to MODERATE). No argument from design rests on a facing pair or page turn in that stretch.

## Volume map: V04

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour |
| i0002–i0003 | TITLE_SPREAD | Colour; printed French title “Les Roses de Versailles IV” |
| i0004 | CHARACTER_INTRODUCTIONS | Colour; four short lives, nothing beyond volume 03 |
| i0005 | OTHER | A wordless illustration; a portrait in it is lettered “OSCAR FRANCOIS”; it belongs to no scene |
| i0006–i0195 | Main story | 190 page images, 58 of them with printed page numbers. No contents list, chapter number, chapter title or instalment title page is printed. The volume opens on the morning after the end of volume 03 |
| i0196 | PREVIEW | Volume 05; excluded from volume 04 claims, content held in the volume 05 entering freeze |
| i0197 | BACKLIST | The list again counts nine volumes and sells the side stories apart |
| i0198 | OTHER | A wordless illustration; it belongs to no scene |
| i0199 | COLOPHON | As in `ROV-ED-01` |

The story runs on from V03/i0208 to V04/i0006 without overlap; the hours in which Oscar and André come home are passed over. The printed page numbers stand at the outer corners and agree with the image numbers, so even images are right-hand pages throughout (HIGH). Whether any pages were first composed for the opposite sides, as suspected for a stretch of volume 03 (`ROV-ED-04`), was not tested on their margins.

## Volume map: V05

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour |
| i0002 | OTHER | A blank page |
| i0003 | CHARACTER_INTRODUCTIONS | Colour; four short lives |
| i0004–i0201 | Main story | 198 page images. No contents list, chapter number, chapter title, instalment title page or page number is printed. The volume opens in the Jarjayes house after an interval that is not stated |
| i0202 | PREVIEW | Volume 06; excluded from volume 05 claims, content held in the volume 06 entering freeze |
| i0203 | BACKLIST | A list of titles by several authors with sales copy |
| i0204 | OTHER | A wordless illustration of one figure; it belongs to no scene |
| i0205 | COLOPHON | As in `ROV-ED-01` |

The story does not run straight on from V04/i0195: V05/i0004 opens after an unstated interval, without overlap. No page number can be read in this volume. Even images are right-hand pages (HIGH), because one face of Fersen's runs across the fold from i0162 to i0163.

## Volume map: V06

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour; a composed picture that no scene of the volume contains |
| i0002–i0162 | Main story | 161 page images. No contents list, chapter number, chapter title or instalment title page is printed, and no page number is legible. The volume opens on a new subject with a date of its own, 1788 |
| i0163 | PREVIEW | Volume 07; excluded from volume 06 claims, content held in the volume 07 entering freeze |
| i0164 | BACKLIST | A list of titles by the author with sales copy |
| i0165 | COLOPHON | As in `ROV-ED-01` |

The story does not run straight on from V05/i0201: V06/i0002 opens on a new subject, without overlap. Even images are right-hand pages (HIGH), because one drawing runs across the fold from i0022 to i0023. The volume has 165 images against 194 to 211 in volumes 01–05. No sign of a missing page was found on its pages, and the scan numbers stored in the image files run on without a gap from V05/i0201 (117) and V06/i0002 (118) to V06/i0162 (278). Volume 07 begins a new count, so that volume 06 may end where an older book ended (INFERENCE from file names, MODERATE). This shows no gap; it does not show that the edition is complete. The [transaction record](checkpoints/ROV_V06_TRANSACTION.md#length-of-the-volume) has the evidence. The break to volume 07 is tested on that volume's own pages.

## Volume map: V07

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour |
| i0002 | CHARACTER_INTRODUCTIONS | Colour; opened by the principal after the last story page |
| i0003–i0190 | Main story | 188 page images. No contents list, chapter number, chapter title or instalment title page is printed; two page numbers are legible, 70 at i0068 and 109 at i0107. The volume opens among shouting men at a place that is neither named nor drawn |
| i0191 | PREVIEW | Volume 08; excluded from volume 07 claims, content held in the volume 08 entering freeze |
| i0192 | BACKLIST | A list of titles with sales copy |
| i0193 | COLOPHON | As in `ROV-ED-01` |

The story does not run straight on from V06/i0162: V07/i0003 opens at another place, without overlap, and no sign of a missing page was found. Even images are right-hand pages (HIGH), because the printed 70 stands in the lower right corner of i0068. The stored scan numbers begin a new count, 005 at i0003, and run to 192 at i0190; the six story images without a number fill exactly the free places. This is evidence of the files, not of print, and does not show that the edition is complete. The [transaction record](checkpoints/ROV_V07_TRANSACTION.md) has the details. The break to volume 08 is tested on that volume's own pages.

## Volume map: V08

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour; a composition, no scene of the volume |
| i0002 | CHARACTER_INTRODUCTIONS | Colour; opened by the principal after the last story page |
| i0003–i0195 | Main story | 193 images, of which three are not story: i0047 and i0048, two plates with the heads of André and of Oscar without lettering, and i0110, a blank white page. No contents list, chapter number, chapter title or page number is printed |
| i0196 | PREVIEW | Volume 09; excluded from volume 08 claims, content held in the volume 09 entering freeze |
| i0197 | BACKLIST | A list of titles by the author with sales copy; it counts the main work as nine volumes and the side stories apart |
| i0198 | OTHER | The drawing of i0045 once more, a little smaller, without words; no evidence for an event |
| i0199 | COLOPHON | As in `ROV-ED-01` |

The story does not run straight on from V07/i0190: V08/i0003 opens elsewhere and later, among the freed men who come home, without overlap, and nothing on its first pages presupposes a scene that is missing. Even images are right-hand pages from i0050 on (HIGH, seven drawings across the fold: i0050–i0051, i0076–i0077, i0106–i0107, i0112–i0113, i0154–i0155, i0176–i0177, i0182–i0183), the blank page counted; for i0003–i0049 this follows from the unbroken numbering (INFERENCE, HIGH). The plates and the blank page most probably mark the bounds of older instalments (INFERENCE, MODERATE to HIGH); nothing is repeated or skipped at them. The stored scan numbers of volume 07 go on with 193 at i0003 and end with 200 at i0010; none is stored for i0011–i0110, and a new count runs from 005 at i0111, directly after the blank page, to 089 at i0195. This is evidence of the files, not of print, and does not show that the edition is complete. The [transaction record](checkpoints/ROV_V08_TRANSACTION.md) has the details. The break to volume 09 is tested on that volume's own pages.

## Volume map: V09

| Images | Class | Content and horizon |
|---|---|---|
| i0001 | COVER | Colour; a composition, no scene of the volume |
| i0002–i0207 | Main story | 206 images without a page that is not story. No contents list, chapter number, chapter title or page number is printed. i0207 prints the births of three persons, 「FIN.」 (“the end”) and 「ベルサイユのばら★完」 (“The Rose of Versailles, the end”) |
| i0208 | ADVERTISEMENT | Colour; the publisher's electronic bookshop, byte for byte V01/i0195 |
| i0209 | BACKLIST | Byte for byte V01/i0196; it counts the main work as nine volumes and the side stories apart |
| i0210 | COLOPHON | As in `ROV-ED-01` |

EDITION finding `ROV-ED-06` (2026-12-30; page level, after the entering freeze of volume 09): the story goes on from V08/i0195 to V09/i0002 elsewhere, in the palace, most naturally in the same night, without overlap, and nothing on the first pages presupposes a scene that is missing (HIGH). No story page of the volume is missing from the numbering or repeated. Even images are right-hand pages: drawings that cross the fold at i0024–i0025 and i0188–i0189 prove it for the pages between them (HIGH), and for i0002–i0023 and i0190–i0207 it follows from the unbroken numbering (INFERENCE, HIGH). At 710×1024 dialogue, captions and ruby can be read at full-page view; the articles of the Declaration (i0012), the letters on the two rings (i0110–i0111, i0158, i0175) and the shouts of the last crowd (i0206) cannot be read as drawn. The volume prints no introductions, no preview, no afterword and no side story. Its last story page carries the end marks of the work. The two packaging groups thus join on their pages at both breaks, as they do in the numbering of the colophons (`ROV-ED-01`). This shows that the nine supplied volumes read on as one main story and does not show that nothing was left out of this edition. The [transaction record](checkpoints/ROV_V09_TRANSACTION.md) has the details.

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, packaging group, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus classification, side-story or episode classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| ROV-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-22 import record (group 2), Calibre import manifest, propagation manifest and live folder listings |
| ROV-SRC-E02 | 2026-12-28 | METADATA_VERIFIED_CONTENT_UNREVIEWED → IDENTITY_BOUND (all nine) | Digest, CRC, spine and colophon checks on the owner's local copies |
| ROV-SRC-E03 | 2026-12-28 | IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED (V01, V02, V09 packaging group) | Legibility probe of one V01 spread |
| ROV-SRC-E04 | 2026-12-28 | V01 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V01_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V01_TRANSACTION.md) |
| ROV-SRC-E05 | 2026-12-28 | V02 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V02_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V02_TRANSACTION.md) |
| ROV-SRC-E06 | 2026-12-28 | IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED (V03–V08 packaging group) | File-level comparison across the groups (`ROV-ED-03`); legibility of the colophons |
| ROV-SRC-E07 | 2026-12-28 | V03 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V03_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V03_TRANSACTION.md) |
| ROV-SRC-E08 | 2026-12-28 | V04 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V04_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V04_TRANSACTION.md) |
| ROV-SRC-E09 | 2026-12-29 | V05 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V05_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V05_TRANSACTION.md) |
| ROV-SRC-E10 | 2026-12-29 | V06 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V06_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V06_TRANSACTION.md) |
| ROV-SRC-E11 | 2026-12-29 | V07 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V07_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V07_TRANSACTION.md) |
| ROV-SRC-E12 | 2026-12-30 | V08 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V08_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V08_TRANSACTION.md) |
| ROV-SRC-E13 | 2026-12-29 | V09 INSPECTION_ROUTE_VERIFIED, confirmed before admission | Second file-level comparison of the packaging groups (`ROV-ED-05`); no page viewed |
| ROV-SRC-E14 | 2026-12-30 | V09 INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | [Entering freeze](checkpoints/ROV_V09_ENTERING_FREEZE.md), full inspection and [transaction record](checkpoints/ROV_V09_TRANSACTION.md) |
| ROV-SRC-E15 | 2026-12-30 | No change of state. Statements corrected: the first image of the new scan count in volume 08, the days of admission of volumes 05 and 08, the dates of the packages, the printed page numbers of volume 01 | [Final validation](audits/ROV_FINAL_VALIDATION.md) |

Private receipts hold the digests, access paths and full image maps.
