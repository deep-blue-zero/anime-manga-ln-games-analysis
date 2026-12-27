---
title: "LOGH Japanese witness lock and reversible locator map"
artifact_id: LOGH-SR1-EDITION
artifact_type: source_inventory
series: legend-of-the-galactic-heroes
version: "1.0"
authority_generation: LOGH-SR1
authority_scope: "Structural verification and retrieval only. Participant inspection belongs to the unit receipts."
source_boundary: "Japanese EPUBs M01–M10 and G01–G05 in WITNESSES.tsv, including the separately classified interview. Structural scope only."
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Japanese witnesses and retrieval, mapping SR1.1

[WITNESSES.tsv](WITNESSES.tsv) lists the authorized order, internal title, actual basename, bytes, SHA-256 and edition information. [SPINE.tsv](SPINE.tsv) indexes all members, including cover containers. Together these UTF-8 tables are a range index of every textual block. They inherit the authority and version of this inventory. They confer zero reading credit. The sequential participants receive navigation only at the relevant frontier.

## Provenance and limits

The designated extraction directory became visible during reconnaissance. Its installed set has ten books under Main Series and five under Gaiden. These local files are the reading source. Every filename, byte count, section and digest agrees with the installation manifest. Each file is byte-identical to both its recorded local original and the witness retained from the earlier authorized character project. All fifteen match the release checksum list and corpus index. Repeating the full map construction from the installed volumes reproduced both tables exactly. The source audit and release carry identical inventory and checksum files. The installation manifest, prior source receipt, online archive metadata and sidecar agree on the outer archive digest. Individual loose online files alone would have been insufficient. No substitute edition was used.

| Object | SHA-256 | Role |
|---|---|---|
| Installed source manifest | `5e1513f1d996a093547776988bc9996f4066e2fc7e2484c514a495ae65ffc10d` | Section, order, basename, length, archive name and original file verified for each local copy |
| Registered original archive | `b1554645afd1dfae0b14152053be54247e40967804f8ee233b4d1d57dcbb8785` | Provider record and existing checksum route |
| Frozen synthesis package v1 | `56688a1f5f08d9afc1ad6bb982abb2f52c0a9a79406a1b4e3cfcf20878731a73` | Local copy, 486,192 bytes, package CRC and all 27 listed payloads checked |
| CORPUS_INVENTORY_AND_LOCATOR_MAP.md | `9b7ce44cf368cb30d17c6e00b3b9a7f7c777a4a381fc350d13c5409c177d6fb3` | Package root under the enclosing directory. Same bytes in retained audit. No corresponding standalone file in the baseline series tree |
| SOURCE_CHECKSUMS.txt | `61c30558eb4f1a650d2d5fb30b381f6fc52079d4ac9106ad888a5f4769b8469d` | Release and audit |
| support/corpus_index.json | `823f166e2cdc01dfd95672c3d1187e2e763f6c8239d80deb5a56dc53fa410889` | Release, original member identities and metadata |
| support/CORPUS_CHAPTER_MAP.md | `4d90414db4e39dbedc421ecdde3360f86e29f1cf64537d3badcefb137647c75c` | Historical chapter route |
| Legacy extraction manifest | `337afe02dc6fdfce6c4c3c1aa614b06dd9d12277310b427e0548fd3d327187b3` | 149 chapter files with the aliases below |

All 3,682,101 EPUB bytes in aggregate belong to files passing individual CRC, duplicate-name, mimetype, container, OPF manifest, spine, XHTML and navigation checks. The package is `content.opf`, language `ja`, creator 田中芳樹 (Tanaka Yoshiki). Edition dates come from the colophons of 有限会社らいとすたっふ (Right Stuff). Fourteen OPF dates read year 0101. G05 gives 4 September 2014 in the OPF and May 2014 in the colophon. The first-edition column reports the colophon's year for the earlier book, or the 2009 basis for a retitled collection. Those years do not date every constituent work. The commissioned main-first reading order differs from strict issue chronology.

M03, M04, M05 and G02 have shortened filenames. G03 has a comma and space variation. The OPF titles, bytes and checksum rows resolve them. M03 lacks a title line in its colophon. M05 uses a Roman numeral there and M10 omits the volume number. None changes the sequence.

## Reproduce a position

1. Check the file and member digests. Follow the first container rootfile, its spine in document order, and each idref through the manifest. Use the one-based spine number. Parse namespace-aware XML. Compare ordered NCX targets and resolved inline navigation links, stripping fragments for the member comparison. The 149 targets follow the spine. Every XHTML or HTML content member is represented.
2. Under each body take every `p` and every outermost `div` that has neither a `div` ancestor nor a `p` descendant, in document order. There are 37,197 such elements. Verify that their combined descendant text equals the body's after whitespace removal. Keep nested running heads inside their containing block. Count nonblank base-text blocks and inline glyph blocks. Omit whitespace and break-only spacers from ordinals. Preserve the unmodified member for spacing and layout queries.
3. Preserve Unicode without folding. Read text and child tails in order, distinguish a break from an ordinary character, remove `rp` fallback delimiters from the base, store `rt` separately against its base and retain emphasis spans. Each of the 8,602 ruby elements has one direct reading. In the private display, ⟦ ⟧ mark ruby, ⟪ ⟫ mark named spans, ↵ indicates a break or embedded line feed and ⟬gaiji⟭ indicates an inline image character. These markers were absent in source text. Some literal double angle brackets are original punctuation. Check the XML for exact punctuation, span boundaries or line layout before inferring from typography.
4. Read `unit-code.ordinal`. Find the row whose inclusive `first` and `last` contain the ordinal. The local nonempty member block is `ordinal − first + 1`. G05-MORNING.329, for example, is local block 1 of spine 7, following blocks 1–328 in spine 6. No bare number is a printed page. The private index also retains original element position, XML path, raw base, annotation offsets and image references. A fresh parse from the locked bytes remains decisive.
5. To address the earlier character run, use `legacy_chapter` at one-based physical line `first_L + stride × (ordinal − first)` including blank lines. Where present `paired_L` belongs to the same initial block as `first_L`. A dash indicates no such route. For M01 and M06 the extraction manifest says C00. The actual files and published key are PRO. Keep both aliases. X02 joined CAST and COL joined the final chapter or interview in the older files. The earlier textual route does not separately represent NAV.
6. All 33,905 non-NAV text blocks join by comparison of mechanically aligned bases with whitespace removed, allowing for old fallback delimiters, omitted image characters and 42 paired headings. The 33,947 joined physical lines exclude 134 single-line file labels and fifteen six-line header fragments in the first file of each book. The old view often loses the ruby reading. A correct join proves a position, never the accuracy of an inherited scene label. Check the scene, voice, dates and boundaries afresh, preserving the previous claim-revision ledger and all disputed labels.

## What requires inspection

There are 197 members. Fifteen SVG cover containers have no body text. The covers are excluded from the prose analysis and visually uninspected. No cover identity claim follows. The 182 text-bearing members give 34,069 blocks, including 164 NAV, 626 CAST and 89 COL. The remaining 33,190 include two short unlisted members, headings, the interview and the continuation of MORNING. This last count is a structural grouping. X02 denotes the three-block member after CAST in M07 and G01. Its significance requires local inspection. No other separate afterword, advertisement, appendix, table or illustration file was found. Inspect embedded material where it occurs. Fifteen image files supply covers. One additional glyph image occurs twice in M01, C04.156 and C05.197. Direct inspection supports 斐 (the written character conventionally read *hi*). The reader checks it in context. No identity inference rests on alt text.

Navigation and body headings are both indexed. Differences include M01-C01, M05-C02, M05-C05, G01-C09 and G03-C03. In M03-C02 and M04-C05, C06 and C08 compare ruby with the expanded navigation forms. Distinguish cast headings and numbered chapters. The long interview has distinct navigation and display labels. Check every actual heading, section and embedded attribution locally. The index records isolated Roman divisions separately. Dates, letters, other divisions and embedded records retain block addresses. Narrative and interview classification is a reading responsibility.

The independent bootstrap review caught a shadowed private metadata variable. After correction the private titles derive from the OPF-verified index. All prepared display files were regenerated with explicit ruby and emphasis. The two public tables remained byte-identical. No reading relied on the earlier derivative.
