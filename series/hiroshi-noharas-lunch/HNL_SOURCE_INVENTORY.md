---
title: "Style of Hiroshi Nohara's Lunch — source inventory"
series: hiroshi-noharas-lunch
artifact_id: HNL_SOURCE_INVENTORY
artifact_type: source_inventory
generation: HNL-G1
version: "1.22"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01 identity-bound; V01 to V15 inspected; per-volume admission below"
canonical_home: series/hiroshi-noharas-lunch/HNL_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values matched and that the Drive listing verified a unique filename, parent and size for each file; those are import claims, not a narrative inspection rerun here. The live listing shows the same fifteen filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: fifteen Japanese EPUBs, 野原ひろし 昼メシの流儀 1–15, language metadata `ja`, import medium `manga`, edition field empty for every package. The import manifest reports a passed ZIP CRC test and present spine and image resources for each package, and states that interior image text was not audited page by page.

Creator metadata names 塚原洋一 and 臼井儀人 in every package, but the order and separator vary: volumes 1–3 read 塚原洋一：臼井儀人, volume 4 臼井儀人/塚原洋一, volumes 5–8 塚原洋一/臼井儀人, volumes 9–14 塚原洋一;臼井儀人 and volume 15 臼井儀人;塚原洋一. The metadata states no roles; which name is the original-work credit and which the artist is unverified here. The manifest says publisher metadata was checked but does not record its value; the import record's catalog reference points to 双葉社 (Futabasha), so the publisher is recorded as indicated, not verified. Both points were settled on 2026-12-28; see HNL-SRC-05.

| Volume | Embedded title | Spine images |
|---|---|---|
| V01 | 野原ひろし 昼メシの流儀 ： 1 | 162 |
| V02 | 野原ひろし 昼メシの流儀 ： 2 | 162 |
| V03 | 野原ひろし 昼メシの流儀 ： 3 | 162 |
| V04 | 野原ひろし 昼メシの流儀 ： 4 | 162 |
| V05 | 野原ひろし 昼メシの流儀 ： 5 | 162 |
| V06 | 野原ひろし 昼メシの流儀 ： 6 | 162 |
| V07 | 野原ひろし 昼メシの流儀 ： 7 | 168 |
| V08 | 野原ひろし 昼メシの流儀 ： 8 | 168 |
| V09 | 野原ひろし 昼メシの流儀 ： 9 | 168 |
| V10 | 野原ひろし 昼メシの流儀 ： 10 | 168 |
| V11 | 野原ひろし 昼メシの流儀 ： 11 | 168 |
| V12 | 野原ひろし 昼メシの流儀 ： 12 | 168 |
| V13 | 野原ひろし 昼メシの流儀 ： 13 | 168 |
| V14 | 野原ひろし 昼メシの流儀 ： 14 | 168 |
| V15 | 野原ひろし 昼メシの流儀 ： 15 | 168 |

On 2026-12-28 a supplied local copy of all fifteen packages was opened for binding. Every digest and byte size equals the import manifest's record, every archive passes its integrity test, every spine document resolves to exactly one distinct page image, page progression is right to left, and each package names 双葉社 as publisher. The first image is declared as a centred single page and the rest alternate right and left, which fixes the facing pairs (i0002–i0003, i0004–i0005 and so on). Page rasters measure 844×1200 pixels in V01–V06 (one V01 page is 843 wide) and 1125×1600 in V07–V15.

The package metadata carries no publication dates. The image counts suggest fixed-layout comic volumes. Page completeness, apparatus, colour pages, chapter structure and reading order are verified for V01 to V15. The step from 162 to 168 images at volume 07 is apparatus: volume 07 adds a colour gallery of its own covers, i0162–i0167, before the colophon (HNL-SRC-E11). The readings of V07 to V15 confirm that the chapters keep their sixteen pages, and V08 to V15 have the same gallery at the same images. No embedded title carries a digital-bonus or special-edition label.

The work is understood bibliographically to be a spin-off of クレヨンしんちゃん, built around lunches eaten out by its title character during the working day. That understanding comes from general bibliographic knowledge and from the title's own words, not from the supplied pages; the episodic one-meal-per-chapter format and the weight of inner monologue were expectations for the first inspection. V01 to V15 confirm both for their one hundred and thirty-five chapters, except that the meal and the monologue of chapter 54 belong to Haruka and the lunches of chapters 80 and 111 are eaten at home. In 132 most of the thoughts are Haruka's and in 135 all that can be assigned are Kawaguchi's, while the lunch is Hiroshi's.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| HNL-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0162 |
| HNL-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0162 |
| HNL-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0162 |
| HNL-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0162 |
| HNL-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0162 |
| HNL-JP-V06-W01 | Main | V06 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0162 |
| HNL-JP-V07-W01 | Main | V07 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |
| HNL-JP-V08-W01 | Main | V08 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |
| HNL-JP-V09-W01 | Main | V09 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |
| HNL-JP-V10-W01 | Main | V10 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |
| HNL-JP-V11-W01 | Main | V11 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |
| HNL-JP-V12-W01 | Main | V12 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |
| HNL-JP-V13-W01 | Main | V13 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |
| HNL-JP-V14-W01 | Main | V14 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |
| HNL-JP-V15-W01 | Main | V15 | Japanese collected-volume EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE, i0001–i0168 |

### V01 image map

| Images | Content | Use |
|---|---|---|
| i0001–i0003 | Cover and front matter, including the inner title page | Bibliographic only |
| i0004 | Contents, nine chapter titles with start pages | Bibliographic; exposes titles |
| i0005–i0148 | Chapters 1–9, sixteen images each; openings at i0005, i0021, i0037, i0053, i0069, i0085, i0101, i0117 and i0133 | Main narrative |
| i0149 | End card announcing volume 2 | Apparatus |
| i0150–i0151 | Preview of volume 2 | SPOILER for V02; content not used |
| i0152 | Divider for the bonus story | Apparatus |
| i0153–i0156 | Four-page story from 新クレヨンしんちゃん, vol. 110 | EXCLUDED: another series with other credits |
| i0157–i0161 | Advertisements | Apparatus |
| i0162 | Colophon | Bibliographic only |

The colophon states first publication in the magazine 月刊まんがタウン, January to September 2016 issues, a first printing of 22 October 2016, 双葉社 as publisher and ISBN 978-4-575-84866-3, with a notice that persons and organisations are fictional. Nine issues for nine chapters suggest one chapter per issue; the page does not map them. Only i0001 is in colour. Image number and printed folio agree on every story page that prints a folio.

### V02 image map

| Images | Content | Use |
|---|---|---|
| i0001 | Colour cover | Bibliographic only |
| i0002–i0003 | Blank page and inner title page | Bibliographic only |
| i0004 | Contents, nine chapter titles with start pages | Bibliographic; exposes titles |
| i0005–i0154, without the leaves below | Chapters 10–18, sixteen images each; openings at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139 | Main narrative |
| i0037–i0038, i0071–i0072, i0105–i0106 | Three leaves after chapters 11, 13 and 15: a roundel with the series title, then a wordless picture | Apparatus; no story event |
| i0155 | End card announcing volume 3 | Apparatus |
| i0156–i0157 | Preview of volume 3 | SPOILER for V03; content not used |
| i0158–i0161 | Advertisements | Apparatus |
| i0162 | Colophon | Bibliographic only |

The colophon states first publication in 月刊まんがタウン, October 2016 to April 2017 issues, in 「特選!!俺たちの野郎めし! 美味との遭遇編」 ("Specially Selected!! Our Guys' Grub! Encounters with Good Food") and in 月刊アクション, May 2017 issue, without assigning chapters. It gives a first printing of 12 May 2017 and, for this copy, a third printing of 26 August 2025, ISBN 978-4-575-84971-4, the same credits and publisher as V01, and a notice that persons and organisations are fictional. Seven issues of the first magazine and one item in each of the others would fit nine chapters; the page does not say so. There is no bonus story. Only i0001 is in colour, and image number and printed folio agree wherever a folio is printed.

### V03 image map

| Images | Content | Use |
|---|---|---|
| i0001 | Colour cover | Bibliographic only |
| i0002–i0003 | Blank page and inner title page | Bibliographic only |
| i0004 | Contents, nine chapter titles with start pages | Bibliographic; exposes titles |
| i0005–i0154, without the leaves below | Chapters 19–27, sixteen images each; openings at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139 | Main narrative |
| i0037–i0038, i0071–i0072, i0105–i0106 | Three leaves after chapters 20, 22 and 24: a roundel with the series title, then a picture under an English heading, "Innovation", "Globalization" and "Dream" | Apparatus; no story event |
| i0155 | End card announcing volume 4 | Apparatus |
| i0156–i0157 | Preview of volume 4 | SPOILER for V04; content not used |
| i0158–i0161 | Advertisements | Apparatus |
| i0162 | Colophon | Bibliographic only |

The colophon states first publication in 月刊まんがタウン, May to November 2017 issues, and in 月刊アクション, September and December 2017 issues, without assigning chapters. It gives a first printing of 12 December 2017, lists no later printing, and prints ISBN 978-4-575-85076-5, the same credits and publisher as the earlier volumes, and a notice that the work is fiction. Seven issues of the first magazine and two of the second would fit nine chapters; the page does not say so. There is no bonus story and no erratum. Only i0001 is in colour, and image number and printed folio agree wherever a folio is printed.

### V04 image map

| Images | Content | Use |
|---|---|---|
| i0001 | Colour cover | Bibliographic only |
| i0002–i0003 | Blank page and inner title page | Bibliographic only |
| i0004 | Contents, nine chapter titles with start pages | Bibliographic; exposes titles |
| i0005–i0154, without the leaves below | Chapters 28–36, sixteen images each; openings at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139 | Main narrative |
| i0037–i0038, i0071–i0072, i0105–i0106 | Three leaves after chapters 29, 31 and 33: a roundel with the series title, then a wordless picture of a man with Hiroshi's features eating somewhere else | Apparatus; no story event |
| i0155 | End card announcing volume 5 | Apparatus |
| i0156–i0157 | Preview of volume 5 | SPOILER for V05; content not used |
| i0158–i0161 | Advertisements | Apparatus |
| i0162 | Colophon | Bibliographic only |

The colophon states first publication in 月刊まんがタウン, December 2017 to July 2018 issues, and in 月刊アクション, June 2018 issue, without assigning chapters. It gives a first printing of 12 July 2018, lists no later printing, and prints ISBN 978-4-575-85186-1, the same credits and publisher as the earlier volumes, and a notice that the work is fiction. Eight issues of the first magazine and one of the second would fit nine chapters; the page does not say so. There is no bonus story and no erratum. Only i0001 is in colour, and image number and printed folio agree wherever a folio is printed.

### V05 image map

| Images | Content | Use |
|---|---|---|
| i0001 | Colour cover | Bibliographic only |
| i0002–i0003 | Blank page and inner title page | Bibliographic only |
| i0004 | Contents, nine chapter titles with start pages | Bibliographic; exposes titles |
| i0005–i0154, without the leaves below | Chapters 37–45, sixteen images each; openings at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139 | Main narrative |
| i0037–i0038, i0071–i0072, i0105–i0106 | Three leaves after chapters 38, 40 and 42: a roundel with the series title, then a wordless picture of a man with Hiroshi's features in a scene that belongs to no chapter of the volume | Apparatus; no story event |
| i0155 | End card announcing volume 6 | Apparatus |
| i0156–i0157 | Preview of volume 6 | SPOILER for V06; content not used |
| i0158–i0161 | Advertisements | Apparatus |
| i0162 | Colophon | Bibliographic only |

The colophon states first publication in 月刊まんがタウン, August 2018 to January 2019 issues, and in 月刊アクション, August 2018, January 2019 and February 2019 issues, without assigning chapters. It gives a first printing of 12 February 2019 and a second printing of 26 August 2025, which is therefore the state of the images; whether anything was altered between them is not stated. It prints ISBN 978-4-575-85271-4, the same credits and publisher as the earlier volumes, and a notice that the work is fiction. Six issues of the first magazine and three of the second would fit nine chapters; the page does not say so. There is no bonus story and no erratum. Only i0001 is in colour, and image number and printed folio agree wherever a folio is printed.

**Image maps from V06.** If the apparatus of a volume agrees in kind with V05, one sentence and the opening images of the chapters replace the table. Every preview is still marked SPOILER. In the readings of V04 to V08 the headings of fifteen chapters (29, 31, 33, 38, 40, 42, 47, 49, 51, 56, 58, 60, 65, 67, 69) give a range that takes in the two leaves after the chapter. The chapter itself has sixteen pages in each case, as the chapter table of the same reading states.

**V06.** The apparatus agrees in kind with V05, page for page: chapters 46–54 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 47, 49 and 51 with a roundel and a wordless picture of a man with Hiroshi's features in a scene that belongs to no chapter; i0155 announces volume 7, i0156–i0157 preview it (SPOILER for V07; content not used), i0158–i0161 are advertisements and i0162 is the colophon. The colophon states first publication in 月刊まんがタウン, February to September 2019 issues, and in 月刊アクション, September 2019 issue, without assigning chapters. It gives a first printing of 12 September 2019 and, for these images, a second printing of 26 August 2025, ISBN 978-4-575-85350-6, the credits and publisher of the earlier volumes, and a notice that the work is fiction. There is no bonus story and no erratum.

**V07.** The apparatus agrees in kind with V06 up to i0161: chapters 55–63 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 56, 58 and 60 with a roundel and a wordless picture of a man with Hiroshi's features at sport, which belongs to no chapter; i0155 announces volume 8, i0156–i0157 preview it (SPOILER for V08; content not used) and i0158–i0161 are advertisements. New are six colour pages, i0162–i0167, which show the printed volume's jacket and boards: front flap, front, back with spine, back flap, front board, back board. They tell no story. They print all nine chapter titles, and the front flap names, in very small type, メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals"; the name read with MODERATE to HIGH confidence) and the book designer 竹内亮輔 [crazy force]. Since the chapters are not coloured, the first credit may concern the cover pictures alone; whether the meals inside are by the same hand is not stated. The colophon, i0168, states first publication in 月刊まんがタウン, October 2019 to April 2020 issues, and in 月刊アクション, October 2019 and March 2020 issues, without assigning chapters. It gives a first printing of 20 August 2020 and, for these images, a second printing of 26 August 2025, the credits and publisher of the earlier volumes, and a notice that the work is fiction; the ISBN 978-4-575-85484-8 stands on the back cover in the gallery. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

**V08.** The apparatus agrees in kind with V07, image for image: chapters 64–72 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 65, 67 and 69 with a roundel and a wordless picture that belongs to no chapter; i0155 announces volume 9, i0156–i0157 preview it (SPOILER for V09; content not used), i0158–i0161 are advertisements, i0162–i0167 the colour gallery of the jacket and boards, and i0168 is the colophon. The gallery tells no story. It prints all nine chapter titles and a publicity text on regional set meals that Hiroshi has never eaten; the front flap repeats the credits メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals"; the name read with MODERATE to HIGH confidence) and, for the book design, 竹内亮輔 [crazy force], and again does not say whether the first covers the meals inside the chapters. The colophon states first publication in 月刊まんがタウン alone, May 2020 to January 2021 issues, without assigning chapters. It gives a first printing of 12 April 2021 and, for these images, a second printing of 26 August 2025, ISBN 978-4-575-85564-7, the credits and publisher of the earlier volumes, and a notice that the work is fiction. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

**V09.** The apparatus agrees in kind with V08, image for image: chapters 73–81 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 74, 76 and 78 with a roundel and a wordless picture that belongs to no chapter; i0155 announces volume 10, i0156–i0157 preview it (SPOILER for V10; content not used), i0158–i0161 are advertisements, i0162–i0167 the colour gallery of the jacket and boards, and i0168 is the colophon. The 168 images are thus four of front matter, 150 from the first chapter page to the last, the three leaves included, and fourteen of end matter. The gallery tells no story. It prints all nine chapter titles and a publicity text on noodles as a quick lunch; the front flap repeats the credits メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals"; the name read with MODERATE to HIGH confidence) and, for the book design, 竹内亮輔 [crazy force], and again does not say whether the first covers the meals inside the chapters. The colophon states first publication in 月刊まんがタウン alone, February to October 2021 issues, without assigning chapters. It gives a first printing of 9 December 2021 and, for these images, a second printing of 26 August 2025, ISBN 978-4-575-85667-5, the credits and publisher of the earlier volumes, and a notice that the work is fiction. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

**V10.** The apparatus agrees in kind with V09, image for image: chapters 82–90 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 83, 85 and 87 with a roundel and a wordless picture that belongs to no chapter; i0155 announces volume 11, i0156–i0157 preview it (SPOILER for V11; content not used), i0158–i0161 are advertisements, i0162–i0167 the colour gallery of the jacket and boards, and i0168 is the colophon. The gallery tells no story. It prints all nine chapter titles and a publicity text on unusual dishes from Japan and abroad, which is no evidence for the chapters; the front flap repeats the credits メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals"; the name read with MODERATE to HIGH confidence) and, for the book design, 竹内亮輔 [crazy force], and again does not say whether the first covers the meals inside the chapters. The colophon states first publication in 月刊まんがタウン alone, November 2021 to July 2022 issues, without assigning chapters. It gives a first printing of 12 September 2022 and, for these images, a second printing of 26 August 2025, ISBN 978-4-575-85757-3, the credits and publisher of the earlier volumes, and a notice that the work is fiction. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

**V11.** The apparatus agrees in kind with V10, image for image: chapters 91–99 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 92, 94 and 96 with a roundel and a wordless picture that belongs to no chapter; i0155 announces volume 12, i0156–i0157 preview it (SPOILER for V12; content not used), i0158–i0161 are advertisements, i0162–i0167 the colour gallery of the jacket and boards, and i0168 is the colophon. The gallery tells no story. It prints all nine chapter titles and a publicity text on tight finances and cheap dishes, which is no evidence for the chapters; the front flap repeats the credits メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals"; the name read with MODERATE to HIGH confidence) and, for the book design, 竹内亮輔 [crazy force], and again does not say whether the first covers the meals inside the chapters. The colophon states first publication in 月刊まんがタウン alone, August 2022 to April 2023 issues, without assigning chapters. It gives a first printing of 12 June 2023 and, for these images, a second printing of 26 August 2025, ISBN 978-4-575-85852-5, the credits and publisher of the earlier volumes, and a notice that the work is fiction. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

**V12.** The apparatus agrees in kind with V11, image for image: chapters 100–108 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 101, 103 and 105 with a roundel and a wordless picture that belongs to no chapter; i0155 announces volume 13, i0156–i0157 preview it (SPOILER for V13; content not used), i0158–i0161 are advertisements, i0162–i0167 the colour gallery of the jacket and boards, and i0168 is the colophon. One advertisement (i0161) calls this series a popular spin-off, which is the publisher's assertion. The gallery tells no story. It prints all nine chapter titles and a publicity text on unusual places to eat, which is no evidence for the chapters; the front flap repeats the credits メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals"; the character 裕 read with MODERATE confidence) and, for the book design, 竹内亮輔 [crazy force], and again does not say whether the first covers the meals inside the chapters. The colophon states first publication in 月刊まんがタウン alone, May 2023 to January 2024 issues, without assigning chapters. It gives a first printing of 10 May 2024 and lists no later one, ISBN 978-4-575-85965-2, the credits and publisher of the earlier volumes, and a notice that the work is fiction. Its copyright line is dated 2016, which does not date the chapters. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

**V13.** The apparatus agrees in kind with V12, image for image: chapters 109–117 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 110, 112 and 114 with a roundel and a wordless picture that belongs to no chapter; i0155 announces volume 14, i0156–i0157 preview it (SPOILER for V14; content not used), i0158–i0161 are advertisements, i0162–i0167 the colour gallery of the jacket and boards, and i0168 is the colophon. One advertisement (i0161) again calls this series a popular spin-off, which is the publisher's assertion. The gallery tells no story. It prints all nine chapter titles and a publicity text on outsize portions, which is no evidence for the chapters; the front flap repeats the credits メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals"; the character 裕 read with MODERATE confidence) and, for the book design, 竹内亮輔 [crazy force], and again does not say whether the first covers the meals inside the chapters. The colophon names a new place of first publication, the website まんがクレヨンしんちゃん.com, January to September 2024, without assigning chapters; the monthly named in V12 also has January 2024 as its last issue. It gives a first printing of 13 March 2025 and, for these images, a second printing of 26 August 2025, ISBN 978-4-575-86069-6, the credits and publisher of the earlier volumes, and a notice that the work is fiction. Its copyright line is dated 2015, which does not date the chapters. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

**V14.** The apparatus agrees in kind with V13, image for image: chapters 118–126 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 119, 121 and 123 with a roundel and a wordless picture that belongs to no chapter; i0155 announces volume 15, i0156–i0157 preview it (SPOILER for V15; content not used), i0158–i0161 are advertisements, i0162–i0167 the colour gallery of the jacket and boards, and i0168 is the colophon. One advertisement (i0160) announces a broadcast adaptation of this series from October 2025; picture, slogan and credits of that page are excluded as evidence. Another (i0161) again calls this series a popular spin-off, which is the publisher's assertion, and reproduces one panel of it without a source; since the panel may come from a later volume, it is set aside with the preview. The gallery tells no story. It prints all nine chapter titles and a publicity text on diversity, generative AI and compliance as new values, which is no evidence for the chapters; the front flap repeats the credits メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals"; read on an enlargement) and, for the book design, 竹内亮輔 [crazy force], and again does not say whether the first covers the meals inside the chapters. The colophon names the website まんがクレヨンしんちゃん.com as the place of first publication, October 2024 to June 2025, without assigning chapters. It gives a first printing of 11 September 2025 and lists no later one, ISBN 978-4-575-86135-8, the credits and publisher of the earlier volumes, and a notice that the work is fiction. Its copyright line is dated 2015, which does not date the chapters. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

**V15.** The apparatus agrees in kind with V14, image for image: chapters 127–135 open at i0005, i0021, i0039, i0055, i0073, i0089, i0107, i0123 and i0139; the leaves i0037–i0038, i0071–i0072 and i0105–i0106 follow chapters 128, 130 and 132 with a roundel and a wordless picture that belongs to no chapter; i0155 is the end card, i0156–i0157 preview the next volume (SPOILER for a volume that is not supplied; content not used), i0158–i0161 are advertisements, i0162–i0167 the colour gallery of the jacket and boards, and i0168 is the colophon. The end card announces a continuation, 「⑯巻に続く!!」 ("Continues in volume 16!!"), and the preview adds 「2027年春頃発売予定!!」 ("Scheduled for release around spring 2027!!"); this date is the only thing reported from the preview pages. Nothing in the end matter says that the series ends. Two advertisements concern the parent series (i0158, i0159). One announces a card game based on this series (i0160). One, for the publisher's website (i0161), again calls this series a popular spin-off, which is the publisher's assertion. No advertisement is used as evidence for the story. No advertisement mentions a screen adaptation of this series. The gallery tells no story. It prints all nine chapter titles and a publicity text, which is no evidence for the chapters; the front flap repeats the credits メシ作画・彩色 猪狩裕喜 ("drawing and colouring of the meals") and, for the book design, 竹内亮輔 [crazy force], and again does not say whether the first covers the meals inside the chapters. The colophon names the website まんがクレヨンしんちゃん.com as the place of first publication, July 2025 to March 2026, without assigning chapters. It gives a first printing of 24 July 2026 and lists no later one, ISBN 978-4-575-86244-7, the credits and publisher of the earlier volumes, and a notice that the work is fiction. Its copyright line is dated 2015, which does not date the chapters. Colour is found on i0001 and in the gallery only. There is no bonus story and no erratum.

Volume 15 is the latest supplied volume, not a claim that the series is complete. Its own end matter announces a volume 16, which is not in the project; beyond what the fifteen volumes print, nothing about later volumes was looked up.

## Excluded and related material

The parent manga クレヨンしんちゃん, its television anime, its films and other spin-offs are not supplied and are excluded. Because the parent work and its anime are widely known, they are the most likely source of contamination: remembered family members, workplace, finances, habits, catchphrases, voice performance or events cannot fill or "correct" this work's evidence. This repository holds no クレヨンしんちゃん root; if one is created later, it is related context only, never a source for this project. The publisher announces a broadcast adaptation of this work in an advertisement of V14 (i0160); it was not looked up, and any adaptation is excluded. Translations, magazine or web serialization, print editions, guidebooks, interviews and outside synopses are also excluded.

Real restaurants, chains, convenience stores, products and dishes that the pages name or show are page evidence only. Restaurant guides, menus, maps, reviews, price lists, corporate information and general culinary knowledge are outside material that may frame a question but never supply what the work presents; no establishment is looked up or verified. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| HNL-SRC-01 | V01 to V15 content inspected in full | No narrative claim beyond V15, and no claim that the series is complete |
| HNL-SRC-02 | Digest binding, spine order and right-to-left direction verified for all fifteen packages; V01 to V15 chapter maps confirmed from title pages, contents and folios | Confirm each volume's printed chapter boundaries against its pages |
| HNL-SRC-03 | Episodic one-lunch-per-chapter format and the lunch premise confirmed for V01 to V15 | The [first-volume architecture review](audits/HNL_V01_ARCHITECTURE_REVIEW.md) passed with amendments on 2026-12-28: it confirmed the meal home and narrowed the venue and stated-principle homes. Check format and premise in any volume admitted later |
| HNL-SRC-04 | Image count changes from 162 (V01–06) to 168 (V07–15), and page raster size changes at the same volume. CLOSED FOR V07 TO V15: in all nine volumes the six additional images are the publisher's colour gallery of the covers (i0162–i0167) and hold no story; the pages are 1125x1600 and no longer 844x1200, in the same proportions | V07 was admitted on this footing, and the readings of V07 to V15 confirm the classification, for V08 to V15 class by class at the same images. The gallery and the end matter were opened only after the last chapter, because i0156–i0157 preview the next volume and the gallery prints chapter titles. No duty remains |
| HNL-SRC-05 | Verified from the V01 cover and title page and unchanged in V02 to V15: キャラクター原作 臼井儀人 (original characters), 漫画 塚原洋一 (manga), アクションコミックス / ACTION COMICS, 双葉社. The cover galleries of V07 to V15 also name 猪狩裕喜 for the drawing and colouring of the meals, perhaps for the covers alone | Record any later change of credit. No claim about who drew the dishes of the chapters rests on that credit |
| HNL-SRC-06 | V01 to V15 apparatus classified above | Separate covers, colour inserts, tables of contents, character introductions, printed menus or maps, author's notes, afterwords, bonus pages and previews, with spoiler horizons |
| HNL-SRC-07 | Reading order and facing pages verified from package page-spread metadata and printed folios; V01 to V06 have colour on the cover only, V07 to V15 on the cover and in the gallery i0162–i0167 | Facing-page claims refer to this digital edition's landscape pairing |
| HNL-SRC-08 | Parent work, adaptations, translations, serialization and outside restaurant information excluded | New witness and comparison scope required; contamination check at every checkpoint |
| HNL-SRC-09 | Native-resolution route used for every page of V01 to V15 | Each participant checks dialogue, ruby, handwriting and menu text; illegible regions are recorded as gaps |
| HNL-SRC-10 | Owner run HNL-RUN-20261228-V01-V15 authorized 2026-12-28; lock OPEN; V01 to V15 read; the semantic checkpoints after V10 and V15 passed with amendments on 2026-12-29 and 2026-12-30; the first pass closed and frozen on 2026-12-30; publication by the owner next | No further volume is supplied. A volume admitted later needs its own witness row, binding and authorization |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| HNL-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record, import manifest, propagation manifest and live folder listings |
| HNL-SRC-E02 | 2026-12-28 | V01–V15 METADATA_VERIFIED → IDENTITY_BOUND | All fifteen packages re-hashed against the import manifest with matching digests and sizes, archive integrity test passed, single-image spine documents and right-to-left progression confirmed; digests and paths retained in the private evidence plane |
| HNL-SRC-E03 | 2026-12-28 | Inspection route UNPROBED → VERIFIED | Facing-page composites generated from the bound images without resampling, with a locator strip outside the page area; the V01 cover and inner title were read at native resolution, including the small vertical credits. Each reading session repeats the check on dialogue, ruby and handwriting |
| HNL-SRC-E04 | 2026-12-28 | HNL-JP-V01-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 162 images opened by the integrating session (i0001–i0003) and the principal analyst (i0004–i0162), in order except that i0004–i0005 followed i0006–i0021; chapter map, apparatus and colour recorded above; participation and exposure in the [V01 checkpoint](checkpoints/HNL_V01_CHECKPOINT.md) |
| HNL-SRC-E05 | 2026-12-28 | HNL-SRC-03: review announced → review passed with amendments | [First-volume architecture review](audits/HNL_V01_ARCHITECTURE_REVIEW.md); wording of the control only, with no change of witness or evidence |
| HNL-SRC-E06 | 2026-12-28 | HNL-JP-V02-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 162 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0162 by a session that takes no part in V03; image map, apparatus and colour recorded above; participation and exposure in the [V02 checkpoint](checkpoints/HNL_V02_CHECKPOINT.md) |
| HNL-SRC-E07 | 2026-12-28 | HNL-JP-V03-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 162 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0162 by a session that takes no part in V04; image map, apparatus and colour recorded above; participation and exposure in the [V03 checkpoint](checkpoints/HNL_V03_CHECKPOINT.md) |
| HNL-SRC-E08 | 2026-12-28 | HNL-JP-V04-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 162 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0162 by a session that takes no part in V05; image map, apparatus and colour recorded above; participation and exposure in the [V04 checkpoint](checkpoints/HNL_V04_CHECKPOINT.md) |
| HNL-SRC-E09 | 2026-12-28 | HNL-JP-V05-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 162 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0162 by a session that takes no part in V06; image map, apparatus and colour recorded above; participation and exposure in the [V05 checkpoint](checkpoints/HNL_V05_CHECKPOINT.md) |
| HNL-SRC-E10 | 2026-12-28 | HNL-JP-V06-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 162 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0162 by a session that takes no part in V07; image map, apparatus and colour recorded above; participation and exposure in the [V06 checkpoint](checkpoints/HNL_V06_CHECKPOINT.md) |
| HNL-SRC-E11 | 2026-12-28 | HNL-SRC-04: cause unresolved → CLASSIFIED FOR V07 | Package metadata shows the chapters of V06 and V07 opening at the same images. One separate session opened V07 i0155–i0168 once each and no story page: end card, preview of volume 08 (SPOILER), four advertisement pages, six colour pages of the cover gallery, colophon. That session takes no other part in V07 or V08. The witness stays IDENTITY_BOUND; no chapter was read |
| HNL-SRC-E12 | 2026-12-29 | HNL-JP-V07-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a session that takes no part in V08; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V07 checkpoint](checkpoints/HNL_V07_CHECKPOINT.md) |
| HNL-SRC-E13 | 2026-12-29 | HNL-JP-V08-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; HNL-SRC-04: CLASSIFIED FOR V07 → CLASSIFIED FOR V07 AND V08 | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a session that takes no part in V09; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V08 checkpoint](checkpoints/HNL_V08_CHECKPOINT.md) |
| HNL-SRC-E14 | 2026-12-29 | HNL-JP-V09-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; HNL-SRC-04: CLASSIFIED FOR V07 AND V08 → CLASSIFIED FOR V07 TO V09 | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a session that takes no part in V10; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V09 checkpoint](checkpoints/HNL_V09_CHECKPOINT.md) |
| HNL-SRC-E15 | 2026-12-29 | HNL-JP-V10-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; HNL-SRC-04: CLASSIFIED FOR V07 TO V09 → CLASSIFIED FOR V07 TO V10 | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a session that takes no part in V11; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V10 checkpoint](checkpoints/HNL_V10_CHECKPOINT.md) |
| HNL-SRC-E16 | 2026-12-29 | HNL-SRC-10: semantic checkpoint after V10 due → passed; V11 may be admitted | [Semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md); wording of the control only, with no change of witness or evidence |
| HNL-SRC-E17 | 2026-12-29 | HNL-JP-V11-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; HNL-SRC-04: CLASSIFIED FOR V07 TO V10 → CLASSIFIED FOR V07 TO V11 | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a session that takes no part in V12; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V11 checkpoint](checkpoints/HNL_V11_CHECKPOINT.md) |
| HNL-SRC-E18 | 2026-12-29 | HNL-JP-V12-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; HNL-SRC-04: CLASSIFIED FOR V07 TO V11 → CLASSIFIED FOR V07 TO V12 | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a session that takes no part in V13; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V12 checkpoint](checkpoints/HNL_V12_CHECKPOINT.md) |
| HNL-SRC-E19 | 2026-12-29 | HNL-JP-V13-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; HNL-SRC-04: CLASSIFIED FOR V07 TO V12 → CLASSIFIED FOR V07 TO V13 | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a session that takes no part in V14; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V13 checkpoint](checkpoints/HNL_V13_CHECKPOINT.md) |
| HNL-SRC-E20 | 2026-12-30 | HNL-JP-V14-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; HNL-SRC-04: CLASSIFIED FOR V07 TO V13 → CLASSIFIED FOR V07 TO V14 | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a session that takes no part in V15; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V14 checkpoint](checkpoints/HNL_V14_CHECKPOINT.md) |
| HNL-SRC-E21 | 2026-12-30 | HNL-JP-V15-W01 IDENTITY_BOUND → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE; HNL-SRC-04: CLASSIFIED FOR V07 TO V14 → CLOSED FOR V07 TO V15 | All 168 images opened by successive sessions of the principal analyst: i0001–i0005 by the mapping session, i0005–i0154 in chapter order, i0155–i0168 by a separate session after the exit state had been settled; image map, apparatus, colour and the credits of the gallery recorded above; participation and exposure in the [V15 checkpoint](checkpoints/HNL_V15_CHECKPOINT.md) |
| HNL-SRC-E22 | 2026-12-30 | HNL-SRC-10: semantic checkpoint after V15 due → passed; the first-pass closeout may begin | [Semantic checkpoint after V15](checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#9-source-completion-audit), with the source completion audit; wording of the control only, with no change of witness or evidence |
| HNL-SRC-E23 | 2026-12-30 | HNL-SRC-10: first-pass closeout next → first pass closed and frozen | [First-pass closeout](audits/HNL_FIRST_PASS_CLOSEOUT.md); wording of the control only, with no change of witness or evidence |
