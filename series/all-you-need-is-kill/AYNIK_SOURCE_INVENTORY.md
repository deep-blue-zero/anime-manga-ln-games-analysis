---
title: "All You Need Is Kill — source inventory"
series: all-you-need-is-kill
artifact_id: AYNIK_SOURCE_INVENTORY
artifact_type: source_inventory
generation: AYNIK-G1
version: "1.2"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "AYNIK-LN-JP-W01 bound and mapped; title and isolated image probe only. MG 01-02 bound and mapped; title, notice and colophon leaves only."
canonical_home: series/all-you-need-is-kill/AYNIK_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The work is supplied in two primary-source folders, one for the novel and one for the manga, each with a main-series subfolder. The 2026-12-11 bootstrap read, for each folder, the 2026-12-09 Calibre import record, the Calibre import manifest and the Drive propagation manifest, and the live listings of both folders and both main-series subfolders. No other subfolder exists, and no audit manifest or audit report is present in either folder. No EPUB was opened. The import manifests report, for each package, Japanese language metadata, a passed CRC test and no packaging warnings, with digests taken from the source files; unlike some other imports, they report no image or spine counts. The propagation manifests state that source and local SHA-256 values matched and that unique filenames and byte sizes were verified in the expected Drive folders. Those are import claims, not a narrative inspection rerun here. The live listings show the same three EPUB filenames in the recorded subfolders with byte sizes equal to the recorded ones.

## One work in two media

Both lanes carry the Latin-script title "All You Need Is Kill" and share the creator name 桜坂洋 (written 桜坂　洋, with a full-width space, in the novel record). The manga packages add three further creator names. The two folders therefore hold one work supplied as a novel and as a manga adaptation, not separate works, and both lanes are in scope.

The Japanese package title is itself the Latin-script "All You Need Is Kill"; no Japanese-script title is recorded, so the canonical title carries that one form. The title is English-language wording inside a Japanese edition; it is paratext, recorded as such, and is not a translation of anything in the text.

## Novel lane

One Japanese EPUB, titled "All You Need Is Kill" with no volume number, language metadata `ja`, no publication date. Its identifier is a twenty-digit numeric string, not in ISBN form; what it identifies was not checked. Creator metadata lists 桜坂　洋 alone, without a role. Publisher metadata reads 株式会社 集英社 (with a half-width space). No package record names an illustrator, a label or an imprint.

General knowledge, not checked here, holds that the novel was first published in a Shueisha light-novel label, that its illustrations are by 安倍吉俊 (a name that appears in the manga creator metadata but not in the novel's), and that it is complete in one volume. None of this is package metadata. Illustration authorship, label and completeness are recorded only from inspected apparatus or a separately admitted bibliographic source.

The package is about 1.2 MB, which suggests mostly reflowable text with few images, but the manifest gives no image count. Whether the package contains illustrations, image-rendered text, apparatus or bonus material, and whether it reproduces a print edition (pagination, chapter breaks, illustrations or revisions), has not been verified. No title announces bonus material.

## Manga lane

Two Japanese EPUBs, titled "All You Need Is Kill 1" and "All You Need Is Kill 2" and filed as volumes 01 and 02 of the manga, language metadata `ja`, UUID identifiers, no ISBN and no date. Creator metadata is one string on both volumes, 桜坂洋┴竹内良輔┴安倍吉俊┴小畑健, in which ┴ appears to be the import's joining character between four names; the record states no roles. Publisher metadata reads 集英社 on both volumes, the same publisher as the novel's metadata in a shorter form. The packages are about 51 MB and 53 MB, which suggests fixed-layout image volumes, which the [manga map](#manga-map-aynik-mg-map-1) confirms. Completeness against a print edition is unverified.

General knowledge, not checked here, holds that the four names divide original story, composition or scenario, original character design and manga art, and that the manga was serialized in a Shueisha magazine and runs to two volumes. Creator roles, serialization and completeness are recorded only from inspected credits or a separately admitted bibliographic source. The title page of each volume (i0003) credits 桜坂洋 with 原作, 竹内良輔 with 構成, 安倍吉俊 with キャラクター原案 and 小畑健 with 漫画; names are given here in their metadata forms. These credits concern the manga only. Which novel chapters each manga volume adapts, whether the manga adds, omits, compresses or reorders material, and whether further manga volumes exist, was not checked.

The import records' local author-folder names romanize the creators' names by Chinese readings of the characters. They are import artifacts, never name readings, and never evidence for how a name is read.

## Premise as an expectation

The title and package metadata say nothing about the story. General knowledge, not checked here, describes the work as military science fiction in which a soldier in a war against non-human invaders dies in battle and finds the same span of time beginning again, repeatedly, carrying memory and learned skill forward. That description is widely repeated by the adaptations and fan sources excluded below and is the expectation the method and ledgers are prepared for, not a finding. Who repeats, how often, from what point, what is carried across a repetition, who else knows, and how any repetition ends are unknown until the text is inspected.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| AYNIK-LN-JP-W01 | LN | LN (single unnumbered volume) | Japanese light-novel EPUB | INSPECTION_ROUTE_VERIFIED (setup) | No narrative admitted / title and one isolated glyph probed |
| AYNIK-MG-JP-V01-W01 | MG | MG-V01 | Japanese manga-adaptation EPUB | INSPECTION_ROUTE_VERIFIED (setup) | No canonical admission / notice, title page and colophon only |
| AYNIK-MG-JP-V02-W01 | MG | MG-V02 | Japanese manga-adaptation EPUB | INSPECTION_ROUTE_VERIFIED (setup) | No canonical admission / title page only |

The novel lane's unit label LN names the single package; it is not a volume number in the package. Volume 2 is the latest supplied manga volume. Whether either lane is complete as supplied, and whether further volumes, sequels, short stories or extras exist outside the supplied set, was not checked.

## Excluded and related material

The 2014 American live-action film adaptation, released in English as *Edge of Tomorrow*, is not supplied and is excluded. Because it is widely known and has its own names, setting, characters and resolution, it is the most likely source of contamination, followed by any other adaptation that may exist (for example a graphic novel or an animated version), its staging, dialogue, designs and terminology. English or other translations, magazine serialization, other print or digital editions, the creators' other works, and fan reference sites, wikis and their premise summaries, character lists, loop counts, timelines and English terminology are also excluded. Remembered content from any of these cannot fill or "correct" novel or manga evidence. Each would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at each unit and checkpoint.

The manga is a separate adaptation lane, not a supplement to the novel. It cannot supply missing novel scenes, wording, rules or states, cannot correct novel evidence, and cannot resolve a novel ambiguity (see the architecture's adaptation-correspondence gate).

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Novel map: AYNIK-LN-MAP-1

The 2026-12-21 setup matched the supplied novel's byte count and SHA-256 against both December 9 manifests, verified ZIP CRCs and checked the OPF title, creator, publisher and language. All 22 spine references are linear. Page progression is right to left; use document order within each member. Reflow and mixed writing directions preclude fixed print-page claims. The EPUB navigation document, NCX and S07 contents links agree on four targets, in order, with unique fragments. Their labels stay hidden until the appropriate horizon.

`Snn` is the one-based spine position. Each stem below expands to `item/xhtml/<stem>.xhtml`. `P` counts every body `p` in document order from one, including empty, break, image and heading paragraphs. Ranges are inclusive. `I` counts image occurrences across the spine from one. Classifications below describe packaging; check visible content at admission. Use original placement to discuss framing even when inspection was deliberately delayed.

| Spine | Stem | Paragraphs | Component and route |
|---|---|---:|---|
| S01 | p-cover | 1 | Cover I1; hold |
| S02 | p-fmatter-001 | 1 | Image I2; hold |
| S03 | p-titlepage | 2 | Title and creator; T01 |
| S04 | p-caution | 2 | Notice; T01 |
| S05–06 | p-fmatter-002, p-fmatter-003 | 1 each | Images I3, I4; hold |
| S07 | p-toc | 5 | Contents; hold labels |
| S08 | p-tobira-001 | 1 | Front divider; hold |
| S09–10 | p-fmatter-004, p-fmatter-005 | 3 each | Text and I5, I6 at P2 respectively; hold |
| S11 | p-fmatter-006 | 11 | Front text; hold |
| S12 | p-illustrator | 1 | Credit with inline glyph I7; hold in context |
| S13, S15, S17, S19 | p-tobira-002 through p-tobira-005 | 2 each | Chapter openers, fragments id001 through id004; release only with corresponding first section |
| S14, S16, S18, S20 | p-001 through p-004 | 727, 603, 509, 871 | Four bodies; no inline images |
| S21 | p-author | 7 | Author apparatus, glyph I8 at P5; hold |
| S22 | p-colophon | 22 | Colophon; hold |

### Tranches

Chapter numbers below are navigation ordinals. Standalone full-width numerals between break paragraphs mark the sections. Their P positions are S14: 2, 181, 296, 399, 461, 592, 678, 696; S16: 2, 117, 273, 452, 457, 465, 471, 478; S18: 2, 95, 176, 216, 291, 298, 302, 308, 445; S20: 2, 143, 311, 458, 563, 743. Each section includes the break immediately preceding its number. Grouping keeps adjacent short sections together within chapters; the first section stands alone for calibration. These divisions have no presumed story-time significance.

| Operation | Chapter / sections | Exact release | Ruby pairs |
|---|---|---|---:|
| LN-T01 | 1 / 1 | S03, S04, S13, S14 P1–179 | 202 |
| LN-T02 | 1 / 2–3 | S14 P180–397 | 266 |
| LN-T03 | 1 / 4–5 | S14 P398–590 | 162 |
| LN-T04 | 1 / 6–8 | S14 P591–727 | 171 |
| LN-T05 | 2 / 1–2 | S15, S16 P1–271 | 223 |
| LN-T06 | 2 / 3 | S16 P272–450 | 165 |
| LN-T07 | 2 / 4–8 | S16 P451–603 | 154 |
| LN-T08 | 3 / 1–3 | S17, S18 P1–214 | 277 |
| LN-T09 | 3 / 4–7 | S18 P215–306 | 121 |
| LN-T10 | 3 / 8–9 | S18 P307–509 | 175 |
| LN-T11 | 4 / 1–2 | S19, S20 P1–309 | 259 |
| LN-T12 | 4 / 3–4 | S20 P310–561 | 228 |
| LN-T13 | 4 / 5 | S20 P562–741 | 172 |
| LN-T14 | 4 / 6 | S20 P742–871; freeze narrative exit | 92 |
| LN-T15 | Held apparatus | S01–02, S05–12, S21–22, I1–8 in context; verify navigation labels | 0 |

The partition covers 2,779 paragraphs exactly once, including 2,710 in the four bodies. The body count of 126,715 base code points includes headings. The total across the spine is 127,920. T15 completes the bounded apparatus audit. Quarantine any outside-work preview or unexpected narrative supplement at identification and report the gap. Do not retroactively credit information found in T15 to an earlier prediction.

### Inspection and locators

The private receipt binds each member, image and range to the original bytes. Decode UTF-8 XHTML as XML without executing scripts. XML decoding resolves character references and line endings. Count `chars:a-b` as one-based inclusive Unicode code points of the paragraph's text nodes in order, retaining tails and whitespace and excluding `rt`, break and image elements. No Unicode normalization, transliteration or width folding. Pair each ruby base with its own `rt` in order; add `::ruby` to the base span. Cite a break or image by paragraph and occurrence, never an invented character. Expand S/P shorthand with the method's witness and member path. Use the original XHTML and linked CSS for attribution of layout, emphasis or direction.

The reading view adds locator prefixes, `｜base《reading》` and `⟦…⟧` markers for breaks, images and span classes. These marks contribute no source coordinates. The index retains ancestor classes. Original XHTML retains all wrappers, links and IDs. Two XML parsers agreed on every base paragraph and all 2,667 ruby pairs. Byte checks covered all eight image resources. Small ZIP, XML and image checks used CPU processing; acceleration would add transfer overhead. No OCR or model inference was used for indexing.

Setup verified Japanese TEXT on S03 (including the creator's full-width space) and STILL_IMAGE on the isolated 128 × 128 I7 glyph. This disclosed typography, numerical markers and package structure only beyond the metadata and title. The credit line, other imagery, chapter labels and narrative remain for bounded inspection. Recheck the actual participant's route, including Japanese, before assignment. At T15 inspect original images, lettering and glyphs with surrounding text; report unreadable details and any unknown delivery scaling. A verified delivery route establishes no literary findings.

## Manga map: AYNIK-MG-MAP-1

The 2026-12-22 setup matched the byte count and SHA-256 of both supplied manga packages against the December 9 import and propagation manifests, verified ZIP CRCs and read the package and navigation files. Digests stay in the private receipt.

| | MG-V01 | MG-V02 |
|---|---:|---:|
| Spine members, all linear | 219 | 218 |
| Images, one to a spine member, each used once | 219 | 218 |
| Stored size of every image | 764 × 1200 | 764 × 1200 |
| Chapters by navigation order | 7 | 10 |
| Images with measurable colour | i0001, i0219 | i0001, i0218 |

`innnn` is the one-based position in the package spine, apparatus included. Page progression is right to left. The package gives the cover no side; from i0002 on, every even image is a right-hand page and every odd image a left-hand page. Read each pair with the even image first. The EPUB navigation document and the NCX agree on every target. Chapter numbers below are ordinals counted through both volumes. Chapter labels stay hidden until their own horizon. i0002 is the publisher's notice and i0003 the title page in each volume. The notice says that the work was re-edited for digital distribution, so these packages are not evidence of a print edition's pagination or colour.

### Manga tranches

Boundaries follow chapter starts. They were set from navigation targets and page counts and have no presumed story significance.

| Operation | Volume / chapters | Exact release | Images |
|---|---|---|---:|
| MG-T01 | V01 / 1 | i0001–0003, i0005–0074 | 73 |
| MG-T02 | V01 / 2–3 | i0075–0132 | 58 |
| MG-T03 | V01 / 4–5 | i0133–0174 | 42 |
| MG-T04 | V01 / 6–7 | i0175–0219, then held i0004 | 46 |
| MG-T05 | V02 / 8–10 | i0001–0003, i0005–0066 | 65 |
| MG-T06 | V02 / 11–13 | i0067–0130 | 64 |
| MG-T07 | V02 / 14–15 | i0131–0168 | 38 |
| MG-T08 | V02 / 16–17 | i0169–0218, then held i0004 | 51 |

The partition covers all 437 images exactly once. The contents page of each volume (i0004) is held because it prints later chapter titles. `AYNIK-MG-OPUS56-HIGH` used the same boundaries but opened V01 i0004 in its first tranche.

Use the method's manga locator. Some leaves between chapters are reported to quote the novel. Such a leaf is evidence of what the manga chose to print and where; it is never evidence of the novel's wording and cannot be used in the novel lane.

The operator who prepared this map had already audited manga pages for `AYNIK-MG-OPUS56-HIGH` and so was not blind to the story. The map rests on package data. No narrative page was opened for it, and it states no story content.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| AYNIK-SRC-01 | LN and MG structure checked; no narrative reviewed for canonical use | No narrative or completeness claim |
| AYNIK-SRC-02 | LN bound to AYNIK-LN-MAP-1; both MG packages bound to AYNIK-MG-MAP-1 | Verify the private receipt before each release; MG release only within the independent manga stage |
| AYNIK-SRC-03 | Creator roles unstated for the novel and credited on the manga title pages; novel record names no illustrator, label, imprint or date; non-ISBN numeric identifier; manga creator string joined by an import character | Record roles, illustration credit, label, dates and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| AYNIK-SRC-04 | LN 22 members, 6 JPEG images and 2 PNG glyphs mapped | T15 STILL_IMAGE inspection required; MG 219 and 218 images mapped |
| AYNIK-SRC-05 | LN four chapters, 31 sections; narrator structure unknown | Use the common release table; establish focalization at each horizon |
| AYNIK-SRC-06 | Repetition-through-death premise, its count, rules and ending are general-knowledge expectations only | Iteration-placement record from the text before iteration-tagged states; narrated counts recorded as the narrator's statement; memory accounts kept apart from depicted events |
| AYNIK-SRC-07 | Manga lane holds two volumes against one novel volume; adapted span, additions and reordering unknown | Adaptation-correspondence gate marking manga chapters with no novel counterpart; manga never supplies, corrects or overrides the novel; quarantine if read ahead of the novel span it adapts |
| AYNIK-SRC-08 | Live-action film and any other adaptation widely known and excluded | No name, term, event, design or ending from any adaptation; contamination check at every checkpoint |
| AYNIK-SRC-09 | LN base, ruby and script preservation checked mechanically | Verify source forms, emphasis and glosses in context before asserting them |
| AYNIK-SRC-10 | LN apparatus mapped by member; contents pending | Respect delayed horizons; classify actual contents and exclude previews |
| AYNIK-SRC-11 | Repeated death, war violence, injury and any romantic framing | Explicit images and excerpts stay in the evidence plane; Git carries locators and minimal non-explicit descriptions; ages only as the text states them |
| AYNIK-SRC-12 | Translations and fan-reference material excluded | New witness and comparison scope required; contamination check at every checkpoint |
| AYNIK-SRC-13 | LN setup probes passed; participant checks pending; MG title page and notice delivered at stored size | Verify each reader's Japanese TEXT and STILL_IMAGE access independently |
| AYNIK-SRC-14 | Owner authorized independent LN readings with common setup, and one independent manga-only reading | [Current state](CURRENT_STATE_AND_CORPUS_MAP.md) governs the shared boundary; no canonical MG admission, and no further MG reading without a bounded owner instruction |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, image-rendered text, apparatus), ruby preservation, layout verification, authorization and actual inspection; for the manga lane, an ordered image map with chapter labels and layout/colour verification. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| AYNIK-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-09 import records, Calibre import manifests and propagation manifests for both folders, and live folder listings |
| AYNIK-SRC-E02 | 2026-12-21 | LN W01 LISTED → IDENTITY_BOUND; SRC-01/02 | Setup operator: byte count, two digest matches, CRC, OPF and complete spine |
| AYNIK-SRC-E03 | 2026-12-21 | LN W01 IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED for setup; SRC-04/05/09/10/13 | Setup operator: AYNIK-LN-MAP-1, parser cross-check, S03 and isolated I7 probes; participant checks remain |
| AYNIK-SRC-E04 | 2026-12-21 | SRC-14 no run → bounded LN authorization | Owner's dual-reading instruction and explicit shared setup approval; no admission or MG change |
| AYNIK-SRC-E05 | 2026-12-22 | MG V01 and V02 W01 LISTED → IDENTITY_BOUND; SRC-01/02/04 | Setup operator: byte counts, digest matches in two manifests, CRC, complete spine and navigation |
| AYNIK-SRC-E06 | 2026-12-22 | MG V01 and V02 W01 IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED for setup; SRC-03/13 | Setup operator: AYNIK-MG-MAP-1; V01 i0002–0003 and i0219 and V02 i0003 viewed; participant checks remain |
| AYNIK-SRC-E07 | 2026-12-22 | SRC-14 LN only → LN and one independent MG reading | Owner's manga-only instruction of 2026-12-21, recorded after that reading had finished; no canonical admission |

Record actual admission and inspection separately in each campaign's source projection. Keep these setup receipts stable until reconciliation.
