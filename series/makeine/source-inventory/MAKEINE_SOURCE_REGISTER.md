---
title: "Makeine — Source register and reconnaissance"
artifact_id: MAKEINE_SOURCE_REGISTER
artifact_type: source_inventory
series: makeine
version: "4.10"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-ANIME-S01-RUN-01
source_boundary: "LOCKED FINITE PROSE BOUNDARY COMPLETE (16/16 units, 26 EPUBs) + LOCKED FINITE ANIME S01 BOUNDARY COMPLETE (12 episodes S01E01-S01E12, 12/12 accepted: S01E01-S01E12); ARTWORKS non-narrative paratext; Official Anime Guide withheld until anime-native freeze; manga excluded"
canonical_home: series/makeine/source-inventory/MAKEINE_SOURCE_REGISTER.md
created: 2026-12-01
last_updated: 2026-12-20
recommended_reasoning_class: BOUNDED_STANDARD
---

# Makeine — Source register and locked prose inventory

## Current source state

**Preparation status:** `PREPARE_NOVEL_RUN` **COMPLETE (2026-12-03)**. **Run ID:** `MK-NOVEL-RUN-01` (**SEQUENTIAL NOVEL PASS COMPLETE**). **Locked finite prose manifest:** **16 sequential units** (`V01` through `BW_V09`). **Accepted narrative units:** **`16 / 16` COMPLETE** (`V01`, `V02`, `V03`, `V04`, `V05`, `V06`, `SSS`, `V07`, `BW_V07` reconciling `MK-BW-SSS`, `V08`, `BW_V08`, `V08_5`, `BW_V08_5`, `BW_ARTWORKS`, `V09`, `BW_V09` accepted — **all `24 / 26` held prose EPUB packages verified and reconciled + `MK-REF-ARTWORKS` classified non-narrative + `MK-REF-ANIME-GUIDE` withheld = `26 / 26` held packages accounted for**).

Direct verification of `MAKEINE_SOURCE_COLLECTION_01` on 2026-12-03 independently confirmed all **26 EPUB packages** against the local collection root, passing 26/26 ZIP CRC integrity checks, OPF/spine parsing, byte-size and SHA-256 verification (zero mismatches against the retained 2026-11-30 holdings audit), image extraction, colophon dating, and cross-package work-level concordance. The private alias-resolution receipt and extracted working derivatives are retained outside Git in the local evidence plane. No raw acquisition details, local paths, source payloads, or private receipts are published here.

The package count (26 EPUBs) does not equal the narrative work count:

- **10 numbered prose volumes** (`MK-LN-V01` through `MK-LN-V09`, including the separately identified `MK-LN-V08_5`), of which 9 (`V02`–`V09` and `V08.5`) contain a **unique post-afterword short story** verified to have zero overlap with `SSS` or `V08.5` main stories (`V02`–`V06` and illustrated `V08_5` verified print-included base-edition works via their Afterwords; `V07`–`V09` classified `print_vs_ebook_exclusivity: UNRESOLVED` per table below). *[Reconciliation 2026-12-06: a TOC's omission of the afterword and post-afterword story is the house pattern from V04 on (V04 and V06–V09 omit both; V01–V03 list them), so TOC omission is not a distinctive signal and is no evidence for eBook exclusivity; the `UNRESOLVED` classification stands (`RC-ADJ-B15-06`). See* Reconciliation witness and calendar notes *below.]*
- **1 short-story collection** (`MK-SS-SSS`, 2024-07-18), collecting 1st-year-arc (V01–V06) retailer short stories, Nonhoi Park collaborations (1st and 2nd), and two summer-fair stories.
- **7 standalone/archived BOOKWALKER packages reconciled as same-work witness variants of stories collected in `MK-SS-SSS`:** `MK-BW-V01` through `MK-BW-V06` plus archived duplicate `MK-BW-V05-ALT`. All seven share work identity with their corresponding `MK-SS-SSS` reprints; minor orthographic, ruby, and lexical editorial revisions are preserved for variant tracking without double-counting the narrative as independent corroboration. *[Reconciliation 2026-12-06: reconciliation in `SSS` does not move disclosure dates. Facts first published in a BOOKWALKER bonus are disclosed at that bonus's co-publication date, not at `SSS` (2024-07-18); among disclosed facts, the `SSS` revision changes only one clothing detail in `MK-BW-V01`. Example: Komari's `１‐Ａ` is first explicit in `MK-BW-V02` (`BW_V02 [s002:p0007]`, 2021-11-18), five months before the first main-volume statement (`V03 [s014:p0783]`, 2022-04-19) (`RC-ADJ-B19-01`, `RC-ADJ-B19-02`).]*
- **6 standalone BOOKWALKER packages representing 5 unique post-V06 narrative works** not collected in `SSS` or `V08.5`: `MK-BW-V07` (exact text-identical duplicate in `MK-BW-SSS`, differing only in cover banner and colophon title), `MK-BW-V08`, `MK-BW-V08_5`, `MK-BW-ARTWORKS` (standalone prose bonus narrative associated with ARTWORKS), and `MK-BW-V09`.
- **2 companion books outside prose narrative admission:** `MK-REF-ARTWORKS` (126 fixed-layout image pages; directly verified via TOC and colophon/Special Talk inspection to contain **zero embedded prose fiction** — gallery, design sheets, and creator talk only, classified `PARATEXT_CLASSIFIED_NON_NARRATIVE`) and `MK-REF-ANIME-GUIDE` (131 fixed-layout image pages; content uninspected, classified `WITHHELD_UNTIL_ANIME_NATIVE_FREEZE`).
- **Post-colophon publisher advertisements (`ガ報`):** Directly verified via visual inspection of `MK-LN-V01` spine 42 (`ガ報 No. 171`) and positional verification across all numbered volumes and `SSS`. Every post-colophon `ガ報` ad spine/image is excluded from admitted narrative bundles to prevent forward exposure.

**The manga adaptation remains `EXCLUDED`.** Following the frozen novel-boundary checkpoint (`checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md`) and V2 reconciliation (`MAKEINE-NOVEL-RECONCILIATION-01`), the Season 1 anime-native pass (`MK-ANIME-S01-RUN-01`, `S01E01`–`S01E12`, `12 / 12` episodes) is now complete and frozen (`checkpoints/MAKEINE_ANIME_S01_BOUNDARY_CHECKPOINT.md`). Comparative adaptation reconciliation (`MAKEINE_ADAPTATION_CROSSWALK.md`) and `MK-REF-ANIME-GUIDE` admission remain deferred until separate owner authorization. Future novel releases and unacquired promotional stories remain outside the locked runs.

## Drama CDs

**In scope since 2026-12-20 · Pending owner acquisition.** The [Season 1 exclusion](../checkpoints/MAKEINE_ANIME_S01_BOUNDARY_CHECKPOINT.md) applies to that completed run. The separate `DRAMA_CD` stream has no verified inventory, admitted tracks or readings yet.

When the owner supplies the recordings, record the release title, edition, date, disc and track numbers, titles, durations and source checksums. Identify which tracks tell a story and which contain cast talk or other extras. Check for reissues and adaptations of existing stories before counting distinct works. Record release order and any spoiler dependencies before admitting tracks for analysis.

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
- `MK-SS-SSS` explicitly states in its afterword (`s094`) that it collects 1st-year-arc stories written up through Volume 6 (`１年生編にあたる６巻までに書かせてもらったＳＳ`); placing `SSS` immediately after `V06` and before `V07` guarantees zero V07 contamination while capturing all 6 Volume 1–6 BOOKWALKER variants cleanly in one deduplicated reconciliation. *[Reconciliation 2026-12-06: this is a disclosure-safe admission order, not a dating of first disclosure. BW-witnessed facts date from each bonus's colophon (`RC-ADJ-B19-01`); for `SSS` stories without a held BW witness the first-publication position relative to the numbered volumes is unestablished, so an `SSS` occurrence cannot anchor an earlier vocabulary boundary (`RC-ADJ-B20-07`).]*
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

## Locked Anime Season 1 Witness Inventory & Admission Manifest (`MK-ANIME-S01-RUN-01`, Prepared 2026-12-09)

**Preparation status:** `PREPARE_ANIME_RUN` **COMPLETE (2026-12-09)** — see [anime preparation receipt](../audits/MAKEINE_ANIME_RUN_PREPARATION_RECEIPT.md). **Run ID:** `MK-ANIME-S01-RUN-01` (`continuous_sequential`, `S01E01`–`S01E12`, `source_stream: ANIME`). **Logical source collection alias:** `MAKEINE_ANIME_SOURCE_COLLECTION_01` (private local path mapping retained outside Git). **Installment identity:** Television anime Season 1 (*Makeine: Too Many Losing Heroines!* / 負けヒロインが多すぎる！, 12 episodes, Blu-ray 1080p `HEVC` 10-bit `yuv420p10le` `24000/1001 fps` dual-audio `MKV` sources with Japanese `Opus 48 kHz` 2-channel audio stream #2, paired with independently audited synchronized episode bundles, PCM-verified `48 kHz 16-bit` stereo Japanese `FLAC` audio, byte-identical AT-X Japanese broadcast closed-caption `SRT`/`ASS` subtitles, and embedded Blu-ray English `ASS` secondary reference).

**Duplicate/secondary remux reconciliation:** A local single-audio Japanese remux mirror directory (12 `MKV` files containing video stream #0, Japanese `Opus` stream #1, and English dialogue `ASS` stream #2) was audited and classified as a secondary convenience remux of the primary dual-audio Blu-ray `MKV` masters; it is never double-counted. No hidden OVAs, specials, or additional episodes exist inside the source collection. `MK-REF-ANIME-GUIDE` remains strictly **`WITHHELD_UNTIL_ANIME_NATIVE_FREEZE`**, adaptation comparison (`MAKEINE_ADAPTATION_CROSSWALK.md`) remains deferred until the whole Season 1 anime-native run is frozen, and the **manga adaptation remains permanently `EXCLUDED`**.

### Verified 12-Episode Anime Witness Table (`S01E01`–`S01E12`)

| Seq | Unit ID | Primary Witness ID | Source MKV Bytes | Source MKV `SHA-256[:12]` | Video / JP Audio Dur (`s`) | JP FLAC `SHA-256[:12]` | Primary JP AT-X SRT `SHA-256[:12]` | JP Cues / EN Ref | Clean Frames / Sheets / Shots | 3-Window Timing Peaks (`s`) | Bundle / SRT Integrity | Reading Status |
| ---: | :--- | :--- | ---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `S01E01` | `MK-WIT-AN-S01E01-BD-JA` | 377,375,607 | `5edf23ff597f` | `1441.107` / `1441.118` | `77aaef8773d7` | `7b9e15edc7a2` | `380` / `348` | `877` / `44` / `425` | `+0.2`, `+0.1`, `0.0` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-09) |
| 2 | `S01E02` | `MK-WIT-AN-S01E02-BD-JA` | 334,155,709 | `1c20ce1811c6` | `1441.107` / `1441.118` | `06e593820a08` | `9e62d969b85b` | `388` / `478` | `720` / `36` / `320` | `0.0`, `0.0`, `+0.1` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 3 | `S01E03` | `MK-WIT-AN-S01E03-BD-JA` | 374,746,720 | `1295b5ca81a3` | `1441.107` / `1441.118`\* | `15b13eb2f601` | `e5db3c60800d` | `372` / `357` | `833` / `42` / `378` | `0.0`, `0.0`, `0.0` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 4 | `S01E04` | `MK-WIT-AN-S01E04-BD-JA` | 370,994,381 | `d53080499764` | `1501.000` / `1501.008`\* | `d525b93c7cfb` | `976ca9558d9a` | `359` / `337` | `750` / `38` / `334` | `+0.1`, `+0.1`, `0.0` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 5 | `S01E05` | `MK-WIT-AN-S01E05-BD-JA` | 316,631,570 | `0fbbeb1c669b` | `1441.107` / `1441.118`\* | `2b3eb4669af9` | `9d2879da97e9` | `341` / `354` | `771` / `39` / `391` | `+0.2`, `+0.2`, `+0.2` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 6 | `S01E06` | `MK-WIT-AN-S01E06-BD-JA` | 344,688,362 | `91d7b4efaeb8` | `1441.107` / `1441.118`\* | `25748443c042` | `df0e9ad956c4` | `352` / `350` | `728` / `37` / `330` | `0.0`, `+0.1`, `0.0` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 7 | `S01E07` | `MK-WIT-AN-S01E07-BD-JA` | 310,493,522 | `6f7e03021a40` | `1441.107` / `1441.118` | `122dc6019913` | `d5b43016d10a` | `335` / `306` | `616` / `31` / `220` | `+0.2`, `+0.1`, `+0.1` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 8 | `S01E08` | `MK-WIT-AN-S01E08-BD-JA` | 285,652,559 | `0b8c6f846df5` | `1441.107` / `1441.118` | `9b64c9ebd51b` | `8d285b4e8525` | `367` / `359` | `651` / `33` / `317` | `0.0`, `+0.1`, `+0.1` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 9 | `S01E09` | `MK-WIT-AN-S01E09-BD-JA` | 269,978,965 | `c8a7ee9b7a2e` | `1441.107` / `1441.118` | `3e291b19e7bb` | `f3204f3031a9` | `320` / `307` | `662` / `34` / `311` | `0.0`, `+0.1`, `+0.1` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 10 | `S01E10` | `MK-WIT-AN-S01E10-BD-JA` | 275,735,290 | `b48826326fe8` | `1441.107` / `1441.118` | `0d27ca276524` | `2e0006387859` | `343` / `336` | `672` / `34` / `300` | `0.0`, `0.0`, `+0.2` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-10) |
| 11 | `S01E11` | `MK-WIT-AN-S01E11-BD-JA` | 219,122,535 | `6a2131ec5e2f` | `1440.981` / `1440.993` | `1e8a88909129` | `4836a0582355` | `350` / `326` | `550` / `28` / `231` | `0.0`, `0.0`, `0.0` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-11) |
| 12 | `S01E12` | `MK-WIT-AN-S01E12-BD-JA` | 270,166,039 | `983dfc5b5ad8` | `1441.107` / `1441.118` | `24bad308c303` | `3ce82f156444` | `380` / `360` | `650` / `33` / `265` | `0.0`, `-0.1`, `-0.1` | `VALID` / `IDENTICAL` | `ACCEPTED` (2026-12-11) |

*\*Container-header vs. stream duration note (`S01E03`–`S01E06`):* Container format duration tags report `1441.750 s` (`E03`), `1502.020 s` (`E04`, extended 25-minute episode), `1442.960 s` (`E05`), and `1443.000 s` (`E06`) due to MKV mux/subtitle tail padding; video stream #0 and Japanese audio stream #2 durations agree within `0.008–0.012 s` across all 12 episodes (`0.000 s` timing offset applied). On `E04`–`E06`, bundle frame extraction logged 1–2 trailing-frame single-pass mismatches (`1163→1162`, `1272→1270`, `1157→1155`) and automatically completed via `cuda` `seek-per-frame` with `0` corrupt images. `S01E08`'s 8 Japanese subtitle cues at `>=23:30` were directly inspected and verified as part of a genuine post-credits narrative C-part inside `生徒会室` (`22:24`–`24:00`, `C340`–`C367`; zero next-episode preview).

### Reproducible Anime Locator Contract

All anime-native locators pair a verified witness prefix with calibrated episode-bundle coordinates and explicit evidence-channel tags:

- **Continuous AV / Audio locator:** `MK-WIT-AN-S01E<NN>-BD-JA@<SHA256[:12]>::t:<HH:MM:SS.ss>-<HH:MM:SS.ss>` (with continuous working derivative `CAV [1.0 fps]` and/or PCM FLAC `AO`, calibrated at `0.000 s` offset).
- **Japanese Subtitle (`TXT`) locator:** `MK-WIT-AN-S01E<NN>-ATX-JA-SUB@<SHA256[:12]>::C<NNN>::<HH:MM:SS.ss>-<HH:MM:SS.ss>` (distinguishing spoken dialogue, `《...》` in-scene internal monologue, `＜...＞` extradiegetic voiceover/sent-text reading, and `((...))` offscreen/embedded dialogue; secondary Blu-ray English `ASS` always marked `EN_REF`).
- **Clean Frame (`FRM`) locator:** `MK-BND-AN-S01E<NN>::<exact_bundle_frame_filename.jpg>` (`1920x1080` unoverlaid JPEG, with contact sheet used for overview navigation only).
- **Deterministic Measurement (`AM`) locator:** `MK-BND-AN-S01E<NN>::AM::<metric>@<HH:MM:SS.ss>`.

## Later anime and companion preparation

`MK-REF-ANIME-GUIDE` remains **`WITHHELD_UNTIL_ANIME_NATIVE_FREEZE`**. `PREPARE_ANIME_RUN` succeeded on 2026-12-09 following the frozen novel-boundary checkpoint (`checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md`), opening `MK-ANIME-S01-RUN-01` (`S01E01`–`S01E12`). Adaptation comparison (`MAKEINE_ADAPTATION_CROSSWALK.md`) remains locked until the complete 12-episode anime-native pass is frozen.

## Reconciliation witness and calendar notes (`MAKEINE-NOVEL-RECONCILIATION-01`, 2026-12-06)

These notes record witness-level and calendar facts confirmed by the frozen reconciliation adjudications and re-verified in the Japanese source. Locators use the human-readable repository form (`<Unit> [sNNN:pPPPP]`). They change no package holding, digest, admission or reading status.

### Disclosure dating across witnesses

- **BW-first facts:** dated by each bonus's colophon, not by `SSS` reconciliation; `久遠ウサギ` is a V02 disclosure (`V02 [s016:p0072]`–`p0073`), not an `SSS` one (`RC-ADJ-B19-01`).
- **Komari's homeroom `1-A`:** first explicit in `MK-BW-V02` (`BW_V02 [s002:p0007]`, gym-uniform label, 2021-11-18); first in a main volume at `V03 [s014:p0783]` (2022-04-19); V01 names no class (`RC-ADJ-B19-02`).
- **`SSS` first-publication positions:** unestablished for stories without a held BW witness (`RC-ADJ-B20-07`).
- **TOC pattern:** V04 and V06–V09 omit the afterword and post-afterword story from the TOC; V01–V03 list them. `追憶` occurs 5 times in the corpus; the explicit proleptic `後々` occurs once (`V02 [s014:p0024]`) (`RC-ADJ-B15-06`).

### Cross-witness and cross-volume inconsistencies (author-side; cause unestablished unless stated)

- **Club room:** the main volumes place it in the `西校舎` (`V01 [s014:p0331]`; `V03 [s012:p0002]`); one `SSS` line, set in the summer holidays of year 1, says `旧校舎の奥` (`SSS [s037:p0008]`; `[s037:p0003]`). The `旧校舎` is a different building (`V03 [s036:p0650]`–`p0651`; `V08_5 [s022:p0073]`). A local inconsistency; a move between years is unsupported (`RC-ADJ-B19-03`).
- **Riko's homeroom:** `1-E` six times, `1-F` nine times across V07, V08 and V09, with no class change narrated; `1-F` is the majority and paratext working default; neither class is settled (`RC-ADJ-B11-01`).
- **Amanatsu's age:** 26 at `V03 [s040:p0008]` (31 October, year 1) and 28 at `V07 [s028:p0023]` and `V08 [s021:p0015]`; impossible within one school year; cause unestablished (`RC-ADJ-B19-04`).
- **Riko–Kaju contact exchange:** claimed as recent in V08 (`V08 [s017:p0186]`) but narrated as a first in V08.5 (`V08_5 [s039:p0013]`); a continuity inconsistency (`RC-ADJ-B11-07`).
- **Riko's council membership:** presupposed before the election in V08.5 (`V08_5 [s021:p0056]`) but announced afterwards in V08 (`V08 [s040:p0196]`); a continuity inconsistency (`RC-ADJ-B11-08`).
- **Speech-tag convention:** the verbless 'participial clause + name + 。' tag after dialogue is an established series convention (at least 21 main-volume instances); `BW_V08 [s002:p0123]` is an ordinary instance, not a slip (`RC-ADJ-B19-06`).
- **`まだも`:** 11 adverbial occurrences across V01–V09 and `BW_V08_5`, never in dialogue; an authorial narrative habit, not a witness error (`RC-ADJ-B18-08`).
- **Witness-slip rate:** a sampled main-volume rate (2 errors in 24,020 characters) does not establish under-logging (95% interval about 13–376 per 1.25M characters, containing the 31 logged); a structural late-bonus pattern is not established (`RC-ADJ-B19-05`).

### Calendar

- **No absolute year is stated for the story present.** `V01 [s019:p0014]` breaks off before computing a year; `V04 [s014:p0468]` entails a Reiwa-era present and `V09 [s021:p0159]` a present after the early 2010s. No Olympic Games is named or implied; V09's late fireworks have the diegetic reason `準備の都合` (`V09 [s033:p0023]`) (`RC-ADJ-B19-09`).
- **Weekday-date passages** in V03–V08.5 are mutually consistent but fit a recurring set of years (year 1 beginning 2020 or 2026 within the Reiwa range; 2021 and 2027 share a calendar). '2020–21' is one admissible assignment, not a textual fact; V07's Mon 5 Apr–Thu 13 May span is 39 days and rests on no date-weekday pair stated in V07 (`RC-ADJ-B19-10`).
- **Banknotes (`V08 [s025:p0004]`–`p0005`)** are named by portrait without denominations or issue dates; an anachronism is conditional on an unfixed year. The V08 store is a `大型ディスカウントストア` about ten minutes by bus from Toyohashi Station (`V08 [s023:p0149]`–`p0150`); any brand is extra-textual (`RC-ADJ-B19-09`).
- **`V08_5` `s017` (New Year's Eve):** states only `大みそか` and the coldest night; year 1 is strongly implied (`V04 [s034:p0229]`; `V08_5 [s017:p0042]`); weekday and year are computed. `V08_5` `s037`–`s039` is internally a Sunday on or after 13 June of year 2, in conflict with V08 (`RC-ADJ-B19-11`).

## Reconciliation Change Log (`MAKEINE-NOVEL-RECONCILIATION-01`, 2026-12-06)

- **Transaction:** `MAKEINE-NOVEL-RECONCILIATION-01`, ledger package `L01`; frozen adjudications as published in `audits/MAKEINE_PR777_RECONCILIATION/MAKEINE_PR777_RECONCILIATION_ADJUDICATIONS.tsv`.
- **Changes:** front matter (`version` 3.5 → 4.0; `last_updated`; `authority_generation`); dated notes added to the post-afterword, BOOKWALKER reconciliation and `SSS` placement paragraphs; new section *Reconciliation witness and calendar notes*. No package row, digest, count, disposition or admission status changed; earlier text is retained unaltered.
- **Locator precision:** the speech tag cited for `RC-ADJ-B19-06` (Crew A `BW-V08:s001:p0121`) is the next paragraph, `BW_V08 [s002:p0123]`; the claim ledger's slip #14 locator was already correct.
- **RC-ADJ IDs applied in this file:** `RC-ADJ-B11-01`, `RC-ADJ-B11-07`, `RC-ADJ-B11-08`, `RC-ADJ-B15-06`, `RC-ADJ-B18-08`, `RC-ADJ-B19-01`, `RC-ADJ-B19-02`, `RC-ADJ-B19-03`, `RC-ADJ-B19-04`, `RC-ADJ-B19-05`, `RC-ADJ-B19-06`, `RC-ADJ-B19-09`, `RC-ADJ-B19-10`, `RC-ADJ-B19-11`, `RC-ADJ-B20-07`.
- **Content-boundary sweep (D-07/D-08) applied 2026-12-06:** 1 edit (D-07 content-boundary wording pass).
- **Phase VI audit corrections (VI-A6; routed VI-A9 item) applied 2026-12-06:** 1 applied, 1 adapted, 0 dissents.
