---
title: "Makeine — Source register and reconnaissance"
artifact_id: MAKEINE_SOURCE_REGISTER
artifact_type: source_inventory
series: makeine
version: "3.5"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RUN-01
source_boundary: "LOCKED FINITE PROSE BOUNDARY: Japanese V01-V09, V08.5, SSS, and unique held BOOKWALKER prose bonuses (16 sequential units covering all 26 verified EPUB packages; ARTWORKS classified non-narrative paratext; Official Anime Guide withheld; manga excluded)"
canonical_home: series/makeine/source-inventory/MAKEINE_SOURCE_REGISTER.md
created: 2026-12-01
last_updated: 2026-12-03
recommended_reasoning_class: BOUNDED_STANDARD
---

# Makeine — Source register and locked prose inventory

## Current source state

**Preparation status:** `PREPARE_NOVEL_RUN` **COMPLETE (2026-12-03)**. **Run ID:** `MK-NOVEL-RUN-01` (**SEQUENTIAL NOVEL PASS COMPLETE**). **Locked finite prose manifest:** **16 sequential units** (`V01` through `BW_V09`). **Accepted narrative units:** **`16 / 16` COMPLETE** (`V01`, `V02`, `V03`, `V04`, `V05`, `V06`, `SSS`, `V07`, `BW_V07` reconciling `MK-BW-SSS`, `V08`, `BW_V08`, `V08_5`, `BW_V08_5`, `BW_ARTWORKS`, `V09`, `BW_V09` accepted — **all `24 / 26` held prose EPUB packages verified and reconciled + `MK-REF-ARTWORKS` classified non-narrative + `MK-REF-ANIME-GUIDE` withheld = `26 / 26` held packages accounted for**).

Direct verification of `MAKEINE_SOURCE_COLLECTION_01` on 2026-12-03 independently confirmed all **26 EPUB packages** against the local collection root, passing 26/26 ZIP CRC integrity checks, OPF/spine parsing, byte-size and SHA-256 verification (zero mismatches against the retained 2026-11-30 holdings audit), image extraction, colophon dating, and cross-package work-level concordance. The private alias-resolution receipt and extracted working derivatives are retained outside Git in the local evidence plane. No raw acquisition details, local paths, source payloads, or private receipts are published here.

The package count (26 EPUBs) does not equal the narrative work count:

- **10 numbered prose volumes** (`MK-LN-V01` through `MK-LN-V09`, including the separately identified `MK-LN-V08_5`), of which 9 (`V02`–`V09` and `V08.5`) contain a **unique post-afterword short story** verified to have zero overlap with `SSS` or `V08.5` main stories (`V02`–`V06` and illustrated `V08_5` verified print-included base-edition works via their Afterwords; `V07`–`V09` classified `print_vs_ebook_exclusivity: UNRESOLVED` per table below).
- **1 short-story collection** (`MK-SS-SSS`, 2024-07-18), collecting 1st-year-arc (V01–V06) retailer short stories, Nonhoi Park collaborations (1st and 2nd), and two summer-fair stories.
- **7 standalone/archived BOOKWALKER packages reconciled as same-work witness variants of stories collected in `MK-SS-SSS`:** `MK-BW-V01` through `MK-BW-V06` plus archived duplicate `MK-BW-V05-ALT`. All seven share work identity with their corresponding `MK-SS-SSS` reprints; minor orthographic, ruby, and lexical editorial revisions are preserved for variant tracking without double-counting the narrative as independent corroboration.
- **6 standalone BOOKWALKER packages representing 5 unique post-V06 narrative works** not collected in `SSS` or `V08.5`: `MK-BW-V07` (exact text-identical duplicate in `MK-BW-SSS`, differing only in cover banner and colophon title), `MK-BW-V08`, `MK-BW-V08_5`, `MK-BW-ARTWORKS` (standalone prose bonus narrative associated with ARTWORKS), and `MK-BW-V09`.
- **2 companion books outside prose narrative admission:** `MK-REF-ARTWORKS` (126 fixed-layout image pages; directly verified via TOC and colophon/Special Talk inspection to contain **zero embedded prose fiction** — gallery, design sheets, and creator talk only, classified `PARATEXT_CLASSIFIED_NON_NARRATIVE`) and `MK-REF-ANIME-GUIDE` (131 fixed-layout image pages; content uninspected, classified `WITHHELD_UNTIL_ANIME_NATIVE_FREEZE`).
- **Post-colophon publisher advertisements (`ガ報`):** Directly verified via visual inspection of `MK-LN-V01` spine 42 (`ガ報 No. 171`) and positional verification across all numbered volumes and `SSS`. Every post-colophon `ガ報` ad spine/image is excluded from admitted narrative bundles to prevent forward exposure.

**The manga adaptation remains `EXCLUDED`.** The anime phase remains deferred until the novel-boundary checkpoint (`checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md`) is accepted and frozen. Future novel releases and unacquired promotional stories are outside `MK-NOVEL-RUN-01`.

## Verified 26-package witness inventory

All 26 packages passed ZIP CRC verification (`zip_crc_ok: true`) and matched their retained SHA-256 digests on 2026-12-03.

### Numbered prose volumes, collection, and companions (13 packages)

| Package key | Witness ID | Verified Japanese title & edition | Ebook / Print date | Bytes | SHA-256 (prefix / full) | Spines (excl. ads) | Admitted imgs | Plain chars | Disposition |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | --- |
| `MK-LN-V01` | `MK-WIT-LN-V01-JA-EB` | 負けヒロインが多すぎる！ (小学館eBooks / ガガガ文庫) | 2021-07-21 ebook | 4,171,888 | `aaff4ffe1556532fa458578f50f4c9b5a46ba1070c1e725f43fb42994c2b3c6f` | 52 (11 ads) | 20 | 113,294 | Admitted (`V01`) |
| `MK-LN-V02` | `MK-WIT-LN-V02-JA-EB` | 負けヒロインが多すぎる！２ (小学館eBooks / ガガガ文庫) | 2021-11-18 ebook / 2021-11-23 print | 6,235,383 | `fc9da80500b676cf3bd276b3442f9442852a646caaab89b7568689a4628f44f8` | 52 (11 ads) | 21 | 104,587 | Admitted (`V02`, incl. in-volume post-afterword interlude `俺の妹は正直○○かもしれない`) |
| `MK-LN-V03` | `MK-WIT-LN-V03-JA-EB` | 負けヒロインが多すぎる！ ３ (小学館eBooks / ガガガ文庫) | 2022-04-19 ebook / 2022-04-24 print | 2,443,491 | `44460299381d014a10fd01df7ce98606da4795a4dc3aa8cbb2934ee9b123d68c` | 54 (12 ads) | 23 | 124,720 | Admitted (`V03`, incl. in-volume post-afterword interlude `頼むよ☆ティーチャー`) |
| `MK-LN-V04` | `MK-WIT-LN-V04-JA-EB` | 負けヒロインが多すぎる！ ４ (小学館eBooks / ガガガ文庫) | 2022-10-18 ebook / 2022-10-23 print | 2,060,698 | `253185308cf343f92675460795f725d7fda9ad50e714502937c0916250986a2c` | 50 (8 ads) | 21 | 118,406 | Admitted (`V04`, incl. in-volume post-afterword afterstory `安心の全年齢対象です`) |
| `MK-LN-V05` | `MK-WIT-LN-V05-JA-EB-CONV` | 負けヒロインが多すぎる！ ５ (小学館eBooks / ガガガ文庫; repacked 4-spine witness, see note) | 2023-03-17 ebook / 2023-03-22 print | 5,095,667 | `5da570b24be106ba0a0416180ce669c9702d5cc20f4fb0c6f69d4ea311e2b168` | 4 (9 post-colophon ad imgs excl.) | 19 | 115,937 | Admitted (`V05`, incl. in-volume post-afterword interlude `今夜は寝かさない`) |
| `MK-LN-V06` | `MK-WIT-LN-V06-JA-EB` | 負けヒロインが多すぎる！ ６ (小学館eBooks / ガガガ文庫) | 2023-12-18 ebook / 2023-12-23 print | 3,254,352 | `1cfbac2f321f00620fdcfc6934e32c5a67fa7155da17d66f2cf5ec0b7c7eef4f` | 51 (9 ads) | 18 | 122,393 | Admitted (`V06`, incl. in-volume post-afterword interlude `ナイショ×ナイショ`) |
| `MK-SS-SSS` | `MK-WIT-SS-SSS-JA-EB` | 負けヒロインが多すぎる！ ＳＳＳ (小学館eBooks / ガガガ文庫) | 2024-07-18 ebook / 2024-07-23 print | 5,863,856 | `3450c59e2c3ce6222c706b111b718127e2b1ffd70ee03736586177634fecc055` | 108 (12 ads) | 60 | 83,791 | Admitted (`SSS`; reconciles BW V01–V06 reprints) |
| `MK-LN-V07` | `MK-WIT-LN-V07-JA-EB` | 負けヒロインが多すぎる！ ７ (小学館eBooks / ガガガ文庫) | 2024-07-18 ebook / 2024-07-23 print | 4,055,655 | `268714d37200d0e974e0aa6c09805878505365aad047bc063f3eb0a180984faf` | 56 (12 ads) | 18 | 124,610 | Admitted (`V07`, incl. post-afterword short story `似たものどうしはまじわらない` [`print_vs_ebook_exclusivity: UNRESOLVED`]) |
| `MK-LN-V08` | `MK-WIT-LN-V08-JA-EB` | 負けヒロインが多すぎる！ ８ (小学館eBooks / ガガガ文庫) | 2025-05-19 ebook / 2025-05-24 print | 12,587,007 | `a3003266cb0a31b40e780b55218dd33f8976c5b87b4db53abb1cbe1d744c3d69` | 56 (12 ads) | 18 | 113,648 | Admitted (`V08`, incl. post-afterword short story `鈍感なんて言わせない` [`print_vs_ebook_exclusivity: UNRESOLVED`]) |
| `MK-LN-V08_5` | `MK-WIT-LN-V08_5-JA-EB` | 負けヒロインが多すぎる！ ８．５ (小学館eBooks / ガガガ文庫) | 2026-01-26 ebook / 2026-01-31 print | 10,906,909 | `1fc31fb0980f8afed99b0138d118480d67c01766eeb303af567dfae29f7a34b6` | 59 (8 ads) | 17 | 110,597 | Admitted (`V08_5`, 19 TOC original stories + print-included illustrated base-edition `巻末ＳＳ` `ポケットに秘密を詰めこんで`) |
| `MK-LN-V09` | `MK-WIT-LN-V09-JA-EB` | 負けヒロインが多すぎる！ ９ (小学館eBooks / ガガガ文庫) | 2026-07-17 ebook / 2026-07-22 print | 14,224,741 | `edb673d25b094305b612c9492fc8994a372a624e83d1337210763d6f3076c9ff` | 57 (13 ads) | 18 | 118,564 | Admitted (`V09`, incl. post-afterword short story `追憶` [`print_vs_ebook_exclusivity: UNRESOLVED`]) |
| `MK-REF-ARTWORKS` | `MK-WIT-REF-ARTWORKS-JA-EB` | 負けヒロインが多すぎる！ いみぎむる ART WORKS (小学館; ISBN 978-4-09-199094-5) | 2026-01-31 print/ebook | 41,287,722 | `7a85b2868a9997cbd2bd62b3f1ce5edf2cdccc888f823d5a0ca96b0a7756beda` | 126 (fixed img) | 0 (paratext) | 0 | `PARATEXT_CLASSIFIED_NON_NARRATIVE` (gallery, design works, Special Talk interview p.115–119; 0 embedded narrative prose) |
| `MK-REF-ANIME-GUIDE` | `MK-WIT-REF-ANIME-GUIDE-JA-EB` | 負けヒロインが多すぎる！ アニメ公式ガイド (小学館) | Uninspected | 47,316,449 | `3241802851542967c026d59271be7f6f9d3ea1c77b7a4039231492d661b3b39d` | 131 (fixed img) | 0 (withheld) | 0 | `WITHHELD_UNTIL_ANIME_NATIVE_FREEZE` |

**Note on `MK-LN-V05` (`MK-WIT-LN-V05-JA-EB-CONV`):** Direct spine inspection resolved the anomalous 4-spine count flagged in the initial audit. The package is a complete Japanese prose witness (`115,937` plain characters, all 4 main chapters, 3 Intermissions, Epilogue, Afterword, unique base-edition in-volume post-afterword interlude `今夜は寝かさない`, author profile, colophon `ISBN 978-4-09-453118-3`, and 19 admitted JPEGs = 18 interior/cover art plates + 1 inline JIS2004 gaiji bitmap image [`𠮟`] plus 9 excluded post-colophon `ガ報` ad pages) created via fixed-layout/PDF-to-EPUB conversion split across 3 XHTML body spines (`spine:1`–`spine:3`) plus 1 `Document Outline` spine (`spine:4`). **Verified witness defects requiring reader discipline:** (1) zero `<ruby>` tags — vertical furigana glosses were emitted as detached short kana `<p>` lines (with flattened small kana) immediately preceding the base sentence; (2) 21 detached vertical *bouten* (`﹅`) clusters and 3 displaced `𠮟` tokens (1 bitmap + 2 Unicode); (3) hard line wraps split single sentences across multiple `<p>` elements; and (4) 392 stray ASCII spaces occur inside Japanese words. Raw spine/paragraph locators are preserved verbatim; readers must never mistake detached furigana paragraphs for spoken hesitation or dialogue.

### Standalone BOOKWALKER bonus packages and archived alternate (13 packages)

All 13 packages consist of 3 spines: cover image (`spine:1`), Japanese prose bonus (`spine:2`), and image colophon (`spine:3`). Colophon publication dates were visually verified directly from every package's `spine:3` colophon image.

| Package key | Witness ID | Work ID | Verified Story Title | Verified Colophon Date | Bytes | SHA-256 | Plain chars | Work-Level Concordance & Disposition |
| --- | --- | --- | --- | --- | ---: | --- | ---: | --- |
| `MK-BW-V01` | `MK-WIT-BW-V01-JA` | `MK-WK-BW-V01` | 好奇心は男子高校生を殺す | 2020-07-21 (publisher typo for 2021-07-21) | 663,037 | `8bd08c71526ae4c97977b8e3571d661e8d31e13c85226975b5240f605a6580e8` | 3,391 | **Reprinted in `MK-SS-SSS` `s026`** (minor lexical/orthographic edits e.g. シャツ→ブラウス, 頬→頰, added ruby); reconciled in `SSS`, not double-counted |
| `MK-BW-V02` | `MK-WIT-BW-V02-JA` | `MK-WK-BW-V02` | 褐色娘、夜明けを走る | 2021-11-18 | 512,365 | `90e733026f769ce62d5d908d1004183589154724bd1aea83fdbff6d1bfe177ab` | 2,733 | **Reprinted in `MK-SS-SSS` `s038`** (minor edits e.g. 図書館→図書室, 噛→嚙, added ruby); reconciled in `SSS`, not double-counted |
| `MK-BW-V03` | `MK-WIT-BW-V03-JA` | `MK-WK-BW-V03` | 美味いのならそれで良し | 2022-04-19 | 902,184 | `c2aa71f08af2063a7bdd6bf1ec543efc18e864840df6291b54197706f5873dc3` | 2,947 | **Reprinted in `MK-SS-SSS` `s049–s050`** (part 2 `週が明けて月曜日 ～部室にて` split to `s050`; minor kanji/punctuation edits); reconciled in `SSS`, not double-counted |
| `MK-BW-V04` | `MK-WIT-BW-V04-JA` | `MK-WK-BW-V04` | 四捨五入のお年頃 | 2022-10-18 | 794,105 | `bb290c5ccb3ae35a822647354b9b30ee770fcf314ef2958021f3cc13cef70bbc` | 5,472 | **Reprinted in `MK-SS-SSS` `s064`** (minor punctuation/kanji/ruby edits); reconciled in `SSS`, not double-counted |
| `MK-BW-V05` | `MK-WIT-BW-V05-JA` | `MK-WK-BW-V05` | 桃園中学３年２組 出席番号１７番 | 2023-03-17 | 903,800 | `ddd88730cff6bf3d99a4d361a1b84d4bad8302309e81264d203c93dfd6db6747` | 3,996 | **Exact text duplicate of `MK-BW-V05-ALT`** (0 text/ruby diffs; JPEG recompression only) AND **reprinted in `MK-SS-SSS` `s081`** (em-dash normalization/added ruby); reconciled in `SSS`, counted once |
| `MK-BW-V05-ALT` | `MK-WIT-BW-V05-ALT-JA` | `MK-WK-BW-V05` | 桃園中学３年２組 出席番号１７番 | 2023-03-17 | 714,971 | `171513868f435656bf2b346232560d32ff77f5147da444a7762bd7f6872b5f09` | 3,996 | **Archived duplicate witness of `MK-BW-V05`** (identical text, ruby, and colophon date; smaller JPEG recompression only); retained for provenance, never double-counted |
| `MK-BW-V06` | `MK-WIT-BW-V06-JA` | `MK-WK-BW-V06` | 嘘つきさんは誰ですか？ | 2023-12-18 | 836,849 | `bb49cd0eaded5b2dab02ae69551b75e2eb405af9602c1de07c6fcc9ca4f4f5bf` | 3,991 | **Reprinted in `MK-SS-SSS` `s089`** (title glyph variant `嘘`→`噓`, `18才`→`18歳`, added ruby); reconciled in `SSS`, not double-counted |
| `MK-BW-V07` | `MK-WIT-BW-V07-JA` | `MK-WK-BW-V07` | Ｓさんは仲間になりたそうにこちらを見ている | 2024-07-18 | 767,003 | `e3346756cb418d2bb39b255ed6de355ddef0e101b9f65dfb934d5150b38c451f` | 4,319 | **Unique uncollected work** (explicit V07 spoiler disclaimer); **100% text- and ruby-identical to `MK-BW-SSS`**; admitted as `BW_V07` |
| `MK-BW-SSS` | `MK-WIT-BW-SSS-JA` | `MK-WK-BW-V07` | Ｓさんは仲間になりたそうにこちらを見ている | 2024-07-18 | 757,095 | `77c2d4fea93a0cad9540354c647f811208cc59b270897f0eb8b54886f88277e2` | 4,319 | **Duplicate witness of `MK-WK-BW-V07`** (0 text/ruby diffs; differs solely in deep-violet `SSS` cover sash vs magenta `7` cover sash and colophon title `SSS` vs `7`); reconciled in `BW_V07`, never double-counted |
| `MK-BW-V08` | `MK-WIT-BW-V08-JA` | `MK-WK-BW-V08` | 健全すこやか勉強会 | 2025-05-19 | 738,099 | `2682f1e41d930a4bc864dcd0da84119dd70f958e4a1c117d130ab7341b152b81` | 3,982 | **Unique uncollected work** (explicit V08 spoiler disclaimer); admitted as `BW_V08` |
| `MK-BW-V08_5` | `MK-WIT-BW-V08_5-JA` | `MK-WK-BW-V08_5` | 清き一票をお待ちします | 2026-01-26 | 507,143 | `0f5a166d6058bd64d55b25a75cd6bd2b67dbe0220b334d181214c1b0cdf0a5cf` | 11,652 | **Unique uncollected substantial work** (published alongside V08.5); admitted as `BW_V08_5` |
| `MK-BW-ARTWORKS` | `MK-WIT-BW-ARTWORKS-JA` | `MK-WK-BW-ARTWORKS` | 二人きりなら構いませんよ？ | 2026-01-26 | 494,830 | `a85912df3dd968ffd549c65e79d990938209d552b53536eae46b2c17f793d23c` | 2,757 | **Unique uncollected standalone prose narrative** (published 2026-01-26, 6 months prior to V09); admitted as `BW_ARTWORKS` |
| `MK-BW-V09` | `MK-WIT-BW-V09-JA` | `MK-WK-BW-V09` | ツワブキ総選挙結果発表！ | 2026-07-17 | 432,192 | `696a2b924e8136285b7c981e0d3410ac9ac6673a11ad893cecb84dca6861b892` | 7,201 | **Unique uncollected substantial work** (direct sequel to `MK-WK-BW-V08_5`, published with V09); admitted as terminal unit `BW_V09` |

## Locked finite disclosure-safe admission manifest (`MK-NOVEL-RUN-01`)

Admission order follows verified publication order and arc/disclosure boundaries. In particular:
- `MK-SS-SSS` explicitly states in its afterword (`s094`) that it collects 1st-year-arc stories written up through Volume 6 (`１年生編にあたる６巻までに書かせてもらったＳＳ`); placing `SSS` immediately after `V06` and before `V07` guarantees zero V07 contamination while capturing all 6 Volume 1–6 BOOKWALKER variants cleanly in one deduplicated reconciliation.
- `MK-LN-V08_5` (`2026-01-26`), `MK-BW-V08_5` (`2026-01-26`), and `MK-BW-ARTWORKS` (`2026-01-26`) all predate `MK-LN-V09` (`2026-07-17`) by six months and carry verified pre-V09 disclosure boundaries.

| Seq | Unit ID | Primary Package | Reconciled Secondary Witness(es) | Release Date | Multi-Agent Topology | Reading Status |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | `V01` | `MK-LN-V01` | — | 2021-07-21 | Full (Principal + ≥2 Specialists + Distinct Reviewer) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V01_DEEP_READING.md), [checkpoint](../checkpoints/MAKEINE_NOVEL_V01_CHECKPOINT.md)) |
| 2 | `V02` | `MK-LN-V02` | — | 2021-11-18 | Full | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V02_DEEP_READING.md)) |
| 3 | `V03` | `MK-LN-V03` | — | 2022-04-19 | Full | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V03_DEEP_READING.md)) |
| 4 | `V04` | `MK-LN-V04` | — | 2022-10-18 | Full | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V04_DEEP_READING.md)) |
| 5 | `V05` | `MK-LN-V05` | — | 2023-03-17 | Full (with PDF-derived EPUB defect safeguards) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V05_DEEP_READING.md)) |
| 6 | `V06` | `MK-LN-V06` | — | 2023-12-18 | Full | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V06_DEEP_READING.md)) |
| 7 | `SSS` | `MK-SS-SSS` | `MK-BW-V01`, `MK-BW-V02`, `MK-BW-V03`, `MK-BW-V04`, `MK-BW-V05`, `MK-BW-V05-ALT`, `MK-BW-V06` | 2024-07-18 | Full (collection; never auto-reduced) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_SSS_DEEP_READING.md), [checkpoint](../checkpoints/MAKEINE_NOVEL_SSS_CHECKPOINT.md)) |
| 8 | `V07` | `MK-LN-V07` | — | 2024-07-18 | Full | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V07_DEEP_READING.md)) |
| 9 | `BW_V07` | `MK-BW-V07` | `MK-BW-SSS` (exact text duplicate; cover/colophon sash variant) | 2024-07-18 | Reduced permitted (justified: single 4,319-char standalone bonus) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_BW_V07_DEEP_READING.md)) |
| 10 | `V08` | `MK-LN-V08` | — | 2025-05-19 | Full | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V08_DEEP_READING.md)) |
| 11 | `BW_V08` | `MK-BW-V08` | — | 2025-05-19 | Reduced permitted (justified: single 3,982-char standalone bonus) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_BW_V08_DEEP_READING.md)) |
| 12 | `V08_5` | `MK-LN-V08_5` | — | 2026-01-26 | Full (full-length numbered volume; never auto-reduced) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V08_5_DEEP_READING.md)) |
| 13 | `BW_V08_5` | `MK-BW-V08_5` | — | 2026-01-26 | Full (11,652-char substantial standalone narrative) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_BW_V08_5_DEEP_READING.md)) |
| 14 | `BW_ARTWORKS` | `MK-BW-ARTWORKS` | — | 2026-01-26 | Reduced permitted (justified: single 2,757-char standalone bonus) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_BW_ARTWORKS_DEEP_READING.md)) |
| 15 | `V09` | `MK-LN-V09` | — | 2026-07-17 | Full | `ACCEPTED` ([reading](../readings/novel/MAKEINE_V09_DEEP_READING.md)) |
| 16 | `BW_V09` | `MK-BW-V09` | — | 2026-07-17 | Full (7,201-char substantial sequel to `BW_V08_5`) | `ACCEPTED` ([reading](../readings/novel/MAKEINE_BW_V09_DEEP_READING.md)) |

## Reproducible locator contract

All prose locators follow the deterministic witness-qualified grammar paired with human-readable labels:

- **Prose locator:** `<PACKAGE-KEY>@<SHA256[:12]>::spine:<N>::member:<epub-member>::p:<PPPP>` (paired with human-readable `<Unit> <Chapter/Story> [sNNN:pPPPP]`, preserving ruby annotations in working extracts as `base《reading》`).
- **Illustration locator:** `<PACKAGE-KEY>@<SHA256[:12]>::spine:<N>::img:<epub-image-member>` with explicit visual-inspection status (`DIRECTLY_INSPECTED` vs. `INVENTORIED_NOT_INSPECTED`).
- Reflowable ebook display pages are never cited as print page numbers.

## Later anime and companion preparation

`MK-REF-ANIME-GUIDE` remains `WITHHELD_UNTIL_ANIME_NATIVE_FREEZE`. Anime preparation (`PREPARE_ANIME_RUN`) becomes eligible only after `checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` is accepted and frozen, and is explicitly outside the authorization of `MK-NOVEL-RUN-01`.
