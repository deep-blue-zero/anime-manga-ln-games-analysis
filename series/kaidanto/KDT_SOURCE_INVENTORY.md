---
title: "Kaidanto — source inventory"
series: kaidanto
artifact_id: KDT_SOURCE_INVENTORY
artifact_type: source_inventory
generation: KDT-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese prose-novel volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/kaidanto/KDT_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-12-09 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The import manifest reports, for each package, Japanese language metadata, a passed ZIP CRC test and no packaging warnings, with digests taken from the source bytes; unlike some other imports it records no spine image counts and no import medium. The propagation manifest states that source and local SHA-256 values matched and that unique filenames and byte sizes were verified in the expected Drive folders. Those are import claims, not a narrative inspection rerun here. The live listing shows the same six filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: six Japanese EPUBs, author metadata 河野裕 (volume 01 records 河野　裕, with an ideographic space), publisher metadata 新潮社, language metadata `ja`, every package with a `urn:uuid` identifier (volume 01's is not in standard UUID form), no ISBN and no publication date. Each embedded title ends with the label suffix （新潮文庫）, which the table omits:

| Volume (Drive label) | Embedded title | Drive romanization | Package size |
|---|---|---|---|
| V01 | いなくなれ、群青 | Inakunare, Gunjou | 2.9 MB |
| V02 | その白さえ噓だとしても | Sono Shiro sae Uso da to Shitemo | 2.5 MB |
| V03 | 汚れた赤を恋と呼ぶんだ | Yogoreta Aka wo Koi to Yobunda | 3.6 MB |
| V04 | 凶器は壊れた黒の叫び | Kyouki wa Kowareta Kuro no Sakebi | 3.4 MB |
| V05 | 夜空の呪いに色はない | Yozora no Noroi ni Iro wa Nai | 1.0 MB |
| V06 | きみの世界に、青が鳴る | Kimi no Sekai ni Ao ga Naru | 2.3 MB |

The packages carry no volume numbers. The numbering and order above come only from the Drive labels, which the import assigned; they are unverified against publication order and against any series listing or colophon in the books. The import record lists the six files in a different order from the label numbers; that is a listing order, not evidence of reading order. Volume 02's title writes 噓 (U+5653), not the commoner 嘘; quotations preserve it.

The package metadata names no series. "Kaidanto" is the Drive folder and filename label. General knowledge, not checked here, reads it as 階段島, the name of this series and of a place in it; the identification is unverified and is recorded in the method as an outside expectation, not a source fact. The project's Japanese identifier is therefore the first volume's title.

Media is recorded as NOVEL because 新潮文庫 is a general paperback label and nothing in the metadata marks a light-novel imprint. Whether the packages are reflowable or fixed layout, whether any prose is rendered as images, whether they contain illustrations beyond covers, and why volume 05's package is markedly smaller than the others (under 1 MB against 2.3–3.6 MB) are unverified. Genre, narrator, narrative mode and chapter structure were not checked against any source; the titles' wording is recorded in the method as an expectation only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| KDT-JP-V01-W01 | Main | V01 | Japanese prose-novel EPUB | LISTED | NONE / NONE |
| KDT-JP-V02-W01 | Main | V02 | Japanese prose-novel EPUB | LISTED | NONE / NONE |
| KDT-JP-V03-W01 | Main | V03 | Japanese prose-novel EPUB | LISTED | NONE / NONE |
| KDT-JP-V04-W01 | Main | V04 | Japanese prose-novel EPUB | LISTED | NONE / NONE |
| KDT-JP-V05-W01 | Main | V05 | Japanese prose-novel EPUB | LISTED | NONE / NONE |
| KDT-JP-V06-W01 | Main | V06 | Japanese prose-novel EPUB | LISTED | NONE / NONE |

Volume 06 is the latest supplied volume, not a claim that the series is complete. Whether other volumes, side stories or related works exist was not checked.

## Excluded and related material

No adaptation, translation, other edition, magazine or web publication, audiobook, guidebook, interview or outside synopsis is supplied; all are excluded. General knowledge, not checked here, holds that the first title was adapted as a live-action film; whether other adaptations exist was not checked. No other edition of any volume is supplied, so no comparison between editions is possible. A commentary (解説) or afterword inside a package, if present, is paratext with its own horizon, not an outside source. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| KDT-SRC-01 | Six packages listed, content unreviewed | No narrative or completeness claim |
| KDT-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and section crosswalk |
| KDT-SRC-03 | Volume numbering and order rest only on Drive labels | Verify publication and reading order from inspected apparatus before admission; record any change as an owner decision |
| KDT-SRC-04 | Series name absent from metadata; "Kaidanto" identified with 階段島 only by general knowledge | Verify whether and how the text names the series or a place; first-volume review confirms or revises the setting-dependent homes |
| KDT-SRC-05 | Genre and the titles' suggested concerns (absence, deception, something unexplained) are unverified expectations | First-volume architecture review confirms, revises or retires the presence and setting-rule homes |
| KDT-SRC-06 | Layout, image-rendered text and illustrations unverified; volume 05's small package unexplained | Classify spine members and resources; route any image-rendered prose and illustrations to STILL_IMAGE inspection |
| KDT-SRC-07 | Paratext unclassified | Separate covers, title pages, tables of contents, epigraphs, illustrations, afterwords, commentaries, publisher material and previews, with spoiler horizons |
| KDT-SRC-08 | Ruby, emphasis and variant characters (such as 噓) in the extraction route unverified | Verify the route preserves ruby, emphasis marks and exact code points before any wording claim |
| KDT-SRC-09 | Film, translations, other editions, outside summaries and the general-knowledge setting identification excluded | New witness and comparison scope required; contamination check at every checkpoint |
| KDT-SRC-10 | Japanese text inspection capability unprobed | Verify adequate TEXT access with ruby, plus STILL_IMAGE for images |
| KDT-SRC-11 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, verified order position, ordered spine and section map, layout and image classification, paratext classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| KDT-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-09 import record, import manifest, propagation manifest and live folder listings |

No source lock, spine map or reading exists.
