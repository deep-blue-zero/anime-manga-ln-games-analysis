# Crew A — Work-level concordance and reading order

Method: paragraph-level normalized matching (ruby removed, whitespace removed, paragraphs ≥15 chars) of every
BOOKWALKER package against every admitted volume and SSS; then `difflib` alignment of matched pairs
(`bw_vs_sss_diffs.txt`, 472 lines). Whole-package normalized-text SHA-256 from `01_extraction/<KEY>/meta.json`.

## 1. Standalone bonus ↔ collected witnesses

| Work (standalone title as printed) | Standalone witness | Collected witness | Relationship | Reading witness / placement |
|---|---|---|---|---|
| 好奇心は男子高校生を殺す (BW: "Intermission　好奇心は…") | BW-V01 | SSS s025 ("BOOKWALKER特典ＳＳ") | Same work, revised: 79/98 paragraphs identical; SequenceMatcher 0.829. Variants: orthography (頬→頰, 締める→閉める), wording (シャツ→ブラウス, フレア→プリーツスカート), punctuation/ellipsis reduction in 小鞠's lines | Read BW-V01 at original disclosure (after V01); SSS variant compared in U08 |
| (BW-V02 work) | BW-V02 | SSS s037 褐色娘、夜明けを走る | Same work, revised (0.757) | BW-V02 after V02; variant in U08 |
| (BW-V03 work) | BW-V03 | SSS s048 美味いのならそれで良し + s049 (週が明けて月曜日　～部室にて) | Same work, revised (0.791); SSS s049 is NOT an added coda: it is already present in BW-V03 (p0059–0112) — verified U08 specialist | BW-V03 after V03 |
| (BW-V04 work) | BW-V04 | SSS s063 四捨五入のお年頃 | Same work, revised (0.814) | BW-V04 after V04 |
| (BW-V05 work) | BW-V05 = BW-V05-ALT | SSS s080 (桃園中学３年２組…) | Two standalone packages byte-different, normalized text identical; collected revised (0.751) | BW-V05 after V05 |
| (BW-V06 work) | BW-V06 | SSS s088 噓つきさんは誰ですか？ | Same work, revised (0.854) | BW-V06 after V06 |
| (BW-V07 work) | BW-V07 = BW-SSS | none (no paragraph overlap with SSS, V08.5 or any volume beyond 1 incidental common line) | Two standalone packages, identical normalized text (retailer-reported equivalence now verified at text level; illustrations not compared) | BW-V07 after V07 |
| (BW-V08 work) | BW-V08 | none | Unique | after V08 |
| (BW-V08.5 work) | BW-V08_5 | none | Unique | after V08.5 |
| (BW-V09 work) | BW-V09 | none | Unique | after V09 |
| (BW-ARTWORKS work) | BW-ARTWORKS | none | Unique prose story | U11, after V08.5 (ARTWORKS 2026-01-31, same date as V08.5) |

Distinct editions count once as a narrative work; they are not independent corroboration of fictional events.
Edition differences between standalone and collected versions are recorded as textual variants (including
characterization-relevant speech-punctuation changes) in U08.

## 2. SSS internal composition (from the collection's own section labels)

SSS collects store-bonus short stories for volumes 1–6 (メロンブックス, アニメイト, ゲーマーズ, とらのあな, 精文館書店,
三洋堂書店, TSUTAYA, BOOKWALKER), novel-festival pieces (メロンブックス ノベル祭り), two のんほいパーク植物園 collaboration
pieces (incl. a ▽-marked rally sequence s065–s070), a メロン×ガガガ15周年 piece, a ガガガサマーフェア piece, and an afterword.
Only the six BOOKWALKER pieces have held standalone witnesses. All other SSS works are first held in SSS (2024-07-23);
their original store-bonus disclosure (2021–2023) cannot be verified from held witnesses, so they are read at SSS's
publication position.

## 3. Admitted analytical units and reading order (publication/disclosure order)

| Unit | Content | Published |
|---|---|---|
| U01 | V01 + BW-V01 | 2021-07 |
| U02 | V02 + BW-V02 | 2021-11 |
| U03 | V03 + BW-V03 | 2022-04 |
| U04 | V04 + BW-V04 | 2022-10 |
| U05 | V05 + BW-V05 | 2023-03 |
| U06 | V06 + BW-V06 | 2023-12 |
| U07 | V07 + BW-V07 (=BW-SSS) | 2024-07-23 |
| U08 | SSS (whole collection, incl. variant comparison for BW-V01..06) | 2024-07-23 |
| U09 | V08 + BW-V08 | 2025-05 |
| U10 | V08.5 (19-story collection) + BW-V08_5 | 2026-01-31 |
| U11 | BW-ARTWORKS prose + REF-ARTWORKS component classification (visual) | 2026-01-31 |
| U12 | V09 + BW-V09 | 2026-07 |

V07 and SSS share a release date; V07 is read first (numbered spine; SSS stories are retrospective to V1–V6
periods). Each volume's post-afterword short piece (e.g. V02 s038, V03 s039, V04 s039, V06 s039, V07 s041) is
part of that volume's unit. Excluded: Official Anime Guide, anime, manga, unheld material.
