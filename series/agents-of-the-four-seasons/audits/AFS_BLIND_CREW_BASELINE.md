---
title: "Agents of the Four Seasons — Neutral baseline for an independent crew"
artifact_id: AFS_BLIND_CREW_BASELINE
artifact_type: handoff
series: agents-of-the-four-seasons
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "The only project material that a second crew may receive before its own reading is frozen: a neutral commit, the source manifest and the locator rule"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "cbb01b9fc0b09ddef40de71898bb122345173f89"
canonical_home: series/agents-of-the-four-seasons/audits/AFS_BLIND_CREW_BASELINE.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: BOUNDED_STANDARD
---

# Neutral baseline for an independent crew

This page contains no statement about the story. The owner gives it to the second crew as a copy without the front matter, which names a later commit, together with the files of the commit below. A crew that opens the current branch, `main`, the pull requests or the generated indexes of this repository has seen the first crew's conclusions.

## Commit to start from

`d0c73d15625a40c424aaaf136b17b0424fe79df4`, of 2026-12-28 03:13 UTC. It is on `main` and precedes every reading. At this commit the project holds a method, an architecture, a source register, two empty ledgers, a current-state page, a routing descriptor and an entering state for the first book.

**Withhold three files of that commit.** `checkpoints/AFS_SPR1_ENTERING_STATE.md` records what the first crew already knew about the premise. `.repository/series-registry.json` in the project and `governance/MANGA_ANIME_CORPUS_INDEX.md` contain a catalog note that names themes of the series. The links in the source register lead to pages of the publishers that advertise the story; they are not to be opened before the reading is frozen. Withhold also the later history of the repository; `git archive` of the commit, unpacked in an empty folder, gives a tree without it. Files outside this project can mention the series as well, so that only `series/agents-of-the-four-seasons/`, `governance/` and `tools/` should be handed over.

## Source manifest

| Order | Witness | Title: 春夏秋冬代行者 | Bytes | SHA-256 of the EPUB file |
| ---: | --- | --- | ---: | --- |
| 1 | AFS-JP-SPR1-W01 | 春の舞 上 | 14,465,581 | `812740700b1bbc50120af97f0149e0fd61be3ae28ff84e893f16e485db0ca500` |
| 2 | AFS-JP-SPR2-W01 | 春の舞 下 | 15,300,238 | `aef6cfa8d965b05ac53ccfe5c3156d27adaa87fe08c5803996daf1b59e522739` |
| 3 | AFS-JP-SUM1-W01 | 夏の舞 上 | 8,567,060 | `1c2aecc87a6988a2e074843fc82f1ed38e4889aa705a713efa371c152751a9d7` |
| 4 | AFS-JP-SUM2-W01 | 夏の舞 下 | 11,145,231 | `945c74d02f30f8e3088baec51945574746ba977bbc85583d0c62a52a0a495ade` |
| 5 | AFS-JP-DAWN-W01 | 暁の射手 | 9,623,975 | `40d7b4ace27a051d146056396be9986b59be987b30e1f66aa7b3eeb9f25e09a5` |
| 6 | AFS-JP-AUT1-W01 | 秋の舞 上 | 7,401,528 | `7591edb6551783240f75201daddbf4b262f95290d02a3d24cb3d6a6c6b677d5f` |
| 7 | AFS-JP-AUT2-W01 | 秋の舞 下 | 10,199,450 | `a7b582a218cc15744b8ade44e598226273d999d5414d224a60f1cf5ceac6c6cd` |
| 8 | AFS-JP-TWILIGHT-W01 | 黄昏の射手 | 8,217,203 | `2a636261b49db5b36f390babcd0e4fca2314bb0318b3012aa9a3e50e8502130a` |

The order is that of publication, with the first part before the second. The files are supplied by the owner and never enter Git. No translation, adaptation, summary, bonus story or preview belongs to the boundary.

## Locators

`SPR1:s013:p0042` names a unit, the position of a file in the reading order of the EPUB (the *spine*), counted from one, and a numbered paragraph in that file. `SPR1:s016:i-080-081` names an image by its file name. The following rule reproduces the numbers:

1. Take the spine of the package file in order, the cover included, and number its items from `s001`.
2. In each item, a paragraph ends wherever one of the elements `p`, `div`, `h1`–`h6`, `li`, `section`, `body`, `br` or `tr` begins or ends. Leave out the content of `head`, `script` and `style`.
3. Strip spaces, tabs and line breaks at both ends of a paragraph, but not the ideographic space. A paragraph with no characters left receives no number.
4. An image counts as content, so that a paragraph with nothing but an image has a number.
5. Number the remaining paragraphs of each item from `p0001`.

| Witness | Spine items | Items with narrative | Numbered paragraphs in them | Story pictures in them | Check value |
| --- | ---: | --- | ---: | ---: | --- |
| AFS-JP-SPR1-W01 | 53 | s010–s047 | 4,751 | 13 | `ca1e008a710b04d900107b1a13b95a112328521db8078e2207770139cf065e00` |
| AFS-JP-SPR2-W01 | 45 | s010–s039 | 5,582 | 15 | `b6d59aaac1700824d4ce4f5b7de8ce73e5a4db28b30e84c0c79692d47945bbf4` |
| AFS-JP-SUM1-W01 | 66 | s009–s060 | 5,853 | 17 | `219682b6357a1765044bb4e02d5fd107f0622e6a17e534e320325a258636c578` |
| AFS-JP-SUM2-W01 | 62 | s010–s056 | 5,770 | 16 | `d3e8718d92ac24b0bb81a494c101bf916272e85e5b04e6e1e8f73a88aa591a3a` |
| AFS-JP-DAWN-W01 | 49 | s009–s042 | 4,476 | 15 | `97cc41df4363e147b1e60ba8ee51ca21ecbc79b28b7ee5c50d103530612baf0e` |
| AFS-JP-AUT1-W01 | 45 | s009–s038 | 5,159 | 13 | `fe23a77bf9dc9420f8fdda20069cc8562fcc38a15d4984baa06d4e10bff1b35e` |
| AFS-JP-AUT2-W01 | 59 | s009–s052 | 5,544 | 17 | `d48f23e7e933eb1a949267519755459cce5d31139b22b511a0d7abce4041720f` |
| AFS-JP-TWILIGHT-W01 | 42 | s009–s035 | 6,220 | 15 | `d1d37c98e113dd8ee882730ce6f7f89b7a8ea6c2b814f454afab454665ce686c` |

Items outside the narrative range are cover, color plates, title page, notice and contents before it, and afterword, forms and colophon after it. The first crew kept them outside the evidence and looked at covers, color plates and contents only after the prose of each book, since they can disclose later events. A second crew may decide otherwise.

The check value covers the text files of the first crew's extractor (`afs-extract/2`, SHA-256 `2a14ef7a68ffe45e86d74d713f6de51df1ec4ce9343f3b45aa3015aec7ebe3de`). It is the SHA-256 of the lines `sNNN.txt <SHA-256 of that file>`, sorted by name. The extractor contains no story content; the owner can pass it on privately, and a crew that uses it can compare the values. A crew with its own extractor should compare the numbers of paragraphs instead.

## What the crew is asked for

An independent reading of the eight books in the order above, by its own method or by the one in the commit, frozen in a form that carries a date and a digest. After that the owner opens the [handoff](AFS_SECOND_CREW_HANDOFF.md) and everything to which it leads. The crew may then propose corrections and write the final reviewed products. How the two readings are to be compared is for the owner and that crew to decide.
